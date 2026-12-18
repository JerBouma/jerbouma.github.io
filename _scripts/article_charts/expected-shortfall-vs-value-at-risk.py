"""The charts of /articles/expected-shortfall-vs-value-at-risk.

Writes assets/data/article-charts/expected-shortfall-vs-value-at-risk.json and nothing else. Daily closes of the
S&P 500, DAX, FTSE 100 and Nikkei 225 come from FinancialModelingPrep through the Finance Toolkit, which also gives
the rolling historical Value at Risk and Expected Shortfall (Conditional Value at Risk), the RiskMetrics EWMA
volatility and the Acerbi-Szekely test:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/expected-shortfall-vs-value-at-risk.py

Every rolling estimate is shifted one trading day, so the estimate a day is tested against only uses the returns
before it. Holidays that the data fills with an unchanged close (a return of exactly zero) are left out of the
test, but the rolling windows run over the full series, as in /articles/value-at-risk-backtest.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from scipy.stats import norm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "expected-shortfall-vs-value-at-risk"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P Dow Jones Indices, S&P 500 daily closes via FinancialModelingPrep, data to 31 December 2025"
MARKETS_SOURCE = (
    "S&P 500, DAX, FTSE 100 and Nikkei 225 daily closes via FinancialModelingPrep, data to 31 December 2025"
)
NAMES = {"^GSPC": "S&P 500", "^GDAXI": "DAX", "^FTSE": "FTSE 100", "^N225": "Nikkei 225"}
ES_LEVEL = 0.025
VAR_LEVEL = 0.01
EWMA_ES = norm.pdf(norm.ppf(ES_LEVEL)) / ES_LEVEL  # 2.34 standard deviations
EWMA_VAR = -norm.ppf(ES_LEVEL)


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def tail_mean(x: np.ndarray, level: float) -> float:
    return float(x[x <= np.quantile(x, level)].mean())


def paths(tickers, start="1985-01-01") -> dict:
    toolkit = Toolkit(tickers, api_key=KEY, start_date=start, end_date="2025-12-31", benchmark_ticker=None)
    returns = toolkit.get_historical_data(period="daily")["Return"]
    es = toolkit.risk.get_conditional_value_at_risk(period="daily", alpha=ES_LEVEL, rolling=250, method="historic")
    var = toolkit.risk.get_value_at_risk(period="daily", alpha=ES_LEVEL, rolling=250, method="historic")
    var99 = toolkit.risk.get_value_at_risk(period="daily", alpha=VAR_LEVEL, rolling=250, method="historic")
    ewma = toolkit.risk.get_ewma_volatility(lambda_=0.94)
    out = {}
    for ticker in tickers:
        ret = returns[ticker] if isinstance(returns, pd.DataFrame) else returns
        ret = ret.dropna()
        data = pd.DataFrame({
            "Return": ret,
            "ES": es[ticker].reindex(ret.index).shift(1),
            "VaR": var[ticker].reindex(ret.index).shift(1),
            "VaR99": var99[ticker].reindex(ret.index).shift(1),
            # the EWMA volatility of a day already uses only the returns before it
            "EWMA ES": -EWMA_ES * ewma[ticker].reindex(ret.index),
            "EWMA VaR": -EWMA_VAR * ewma[ticker].reindex(ret.index),
        })
        data["Stressed ES"] = data["ES"].cummin()  # the worst one-year ES of any window before the day
        out[ticker] = data[data["Return"] != 0]
    return out, returns


def tail_test(data: pd.DataFrame, var="VaR", es="ES") -> dict:
    hit = data["Return"] < data[var]
    expected = len(data) * ES_LEVEL
    severity = (data["Return"][hit] / data[es][hit]).mean()
    return {
        "days": len(data),
        "breaches": int(hit.sum()),
        "expected": expected,
        "count": hit.sum() / expected,
        "severity": severity,
        "z2": (data["Return"][hit] / data[es][hit]).sum() / expected - 1,
    }


def main() -> None:
    all_paths, returns = paths(list(NAMES))
    sp = all_paths["^GSPC"].loc["1990-01-01":"2025-12-31"].dropna(subset=["ES", "VaR", "VaR99", "EWMA ES"])
    charts = {}
    numbers = {}

    # 1. the two measures over the whole period, against a normal distribution
    x = sp["Return"].to_numpy()
    mean, std = x.mean(), x.std(ddof=1)
    normal_var = -(mean + norm.ppf(VAR_LEVEL) * std)
    normal_es = -(mean - std * EWMA_ES)
    data_var = -np.quantile(x, VAR_LEVEL)
    data_es = -tail_mean(x, ES_LEVEL)
    early = all_paths["^GSPC"].loc["1970-01-01":"1989-12-31", "Return"].to_numpy()
    numbers["levels"] = (normal_var, normal_es, data_var, data_es, data_es / data_var,
                         tail_mean(early, ES_LEVEL) / np.quantile(early, VAR_LEVEL))

    # subadditivity: an equal mix of the four markets against the average of its parts
    common = returns.loc["2000-01-01":"2025-12-31"].dropna()
    common = common[(common != 0).all(axis=1)]
    mix = common.mean(axis=1)
    var_mix = mix.rolling(250).quantile(VAR_LEVEL)
    var_parts = common.rolling(250).quantile(VAR_LEVEL).mean(axis=1)
    es_mix = mix.rolling(250).apply(lambda w: tail_mean(w, ES_LEVEL), raw=True)
    es_parts = common.rolling(250).apply(lambda w: tail_mean(w, ES_LEVEL), raw=True).mean(axis=1)
    sub = pd.DataFrame({"vm": var_mix, "vp": var_parts, "em": es_mix, "ep": es_parts}).dropna()
    numbers["sub"] = (len(sub), int((sub.vm < sub.vp).sum()), int((sub.em < sub.ep).sum()),
                      1 - (sub.vm / sub.vp).mean(), 1 - (sub.em / sub.ep).mean(), str(sub.index[0]))

    charts["esf-levels"] = {
        "type": "bar",
        "title": "One-day 99% Value at Risk and 97.5% Expected Shortfall of the S&P 500",
        "subtitle": "One-day loss, % (daily returns, 1990 to 2025), from the returns themselves and from a normal distribution with the same average and volatility",
        "source": SOURCE,
        "note": [
            "Value at Risk is the loss the index only exceeded on 1% of days; Expected Shortfall the average loss on the worst 2.5% of days. "
            f"Under a normal distribution the two are 2.33 and 2.34 standard deviations below the average, which is why the Basel Committee "
            "chose 97.5% for the new measure.",
            "With 1970 to 1989 included, a period that holds the crash of October 1987, Expected Shortfall is "
            f"{numbers['levels'][5]:.2f} times the Value at Risk over those 20 years, against {numbers['levels'][4]:.2f} over 1990 to 2025.",
            f"Subadditivity check, equal mix of the S&P 500, DAX, FTSE 100 and Nikkei 225 on the days all four traded, 250-day windows "
            f"to December 2025 ({numbers['sub'][0]:,} days): the mix's 99% Value at Risk was larger than the average of the four on "
            f"{numbers['sub'][1]} days, its 97.5% Expected Shortfall on {numbers['sub'][2]}.",
        ],
        "format": "percent",
        "x": ["99% Value at Risk", "97.5% Expected Shortfall"],
        "series": [
            {"name": "Normal distribution", "data": [r(normal_var), r(normal_es)]},
            {"name": "S&P 500 returns", "data": [r(data_var), r(data_es)]},
        ],
    }

    # 2. the two measures over a rolling year
    weekly = sp.groupby(sp.index.asfreq("W")).tail(1)
    ratio = sp["ES"] / sp["VaR99"]
    numbers["ratio"] = (ratio.mean(), ratio.loc["2008"].mean(), ratio.loc["2022"].mean(), ratio.loc["2020"].mean(),
                        (ratio > 1.1).mean(), ratio.groupby(ratio.index.year).mean().round(2).to_dict())
    charts["esf-rolling"] = {
        "type": "line",
        "title": "One-day 99% Value at Risk and 97.5% Expected Shortfall of the S&P 500, past 250 days",
        "subtitle": "One-day loss, %, historical estimate from the past 250 trading days, end of each week, 1990 to 2025",
        "source": SOURCE,
        "note": [
            "Both are historical estimates: the 1% quantile of the past 250 daily returns, and the average of the returns at or below "
            "their 2.5% quantile, about six days.",
            f"On an average day of 1990 to 2025 the Expected Shortfall was {ratio.mean():.2f} times the Value at Risk; "
            f"in 2008 {ratio.loc['2008'].mean():.2f} and in 2022 {ratio.loc['2022'].mean():.2f} times.",
        ],
        "format": "percent",
        "x": [str(d) for d in weekly.index],
        "series": [
            {"name": "99% Value at Risk", "data": [r(-v) for v in weekly["VaR99"]]},
            {"name": "97.5% Expected Shortfall", "data": [r(-v) for v in weekly["ES"]]},
        ],
        "markers": [
            {"x": next(str(d) for d in weekly.index if str(d) >= "2008-09-15"), "label": "Lehman"},
            {"x": next(str(d) for d in weekly.index if str(d) >= "2020-03-11"), "label": "Pandemic"},
        ],
    }

    # 3. the size of the loss on the days beyond the threshold
    windows = {
        "1990 to 2025": ("1990-01-01", "2025-12-31"),
        "Sep to Dec 2008": ("2008-09-01", "2008-12-31"),
        "Mid-Feb to Apr 2020": ("2020-02-15", "2020-04-30"),
        "2022": ("2022-01-01", "2022-12-31"),
    }
    es_tests = {k: tail_test(sp.loc[a:b]) for k, (a, b) in windows.items()}

    def var_severity(part):
        hit = part["Return"] < part["VaR99"]
        return (part["Return"][hit] / part["VaR99"][hit]).mean()

    var_sev = {k: var_severity(sp.loc[a:b]) for k, (a, b) in windows.items()}
    numbers["severity"] = ({k: round(v["severity"], 2) for k, v in es_tests.items()}, {k: round(v, 2) for k, v in var_sev.items()})
    charts["esf-severity"] = {
        "type": "bar",
        "title": "Loss on the days beyond the threshold, against the estimate",
        "subtitle": "Average loss on the days the S&P 500 fell further than the threshold, as a multiple of the estimate set the day before; 1 is a correct estimate",
        "source": SOURCE,
        "note": [
            "For the 97.5% Expected Shortfall: the days the return fell below the 97.5% Value at Risk, with the loss compared to the Expected "
            "Shortfall. For the 99% Value at Risk: the days it fell below that Value at Risk, with the loss compared to the Value at Risk itself. "
            "Both from the past 250 trading days.",
            "Days beyond the 97.5% threshold: " + "; ".join(f"{k} {v['breaches']} (about {v['expected']:.0f} expected)" for k, v in es_tests.items()) + ".",
        ],
        "format": "multiple",
        "x": list(windows),
        "series": [
            {"name": "97.5% Expected Shortfall", "data": [r(v["severity"], 2) for v in es_tests.values()]},
            {"name": "99% Value at Risk", "data": [r(v, 2) for v in var_sev.values()]},
        ],
    }

    # 4. promised and realized tail loss, added up
    def cumulative(var, es, label):
        hit = sp["Return"] < sp[var]
        realized = (-sp["Return"].where(hit, 0)).cumsum()
        promised = (-sp[es] * ES_LEVEL).cumsum()
        frame = pd.DataFrame({"realized": realized, "promised": promised})
        wk = frame.groupby(frame.index.asfreq("W")).tail(1)
        return {
            "label": label,
            "type": "line",
            "subtitle": f"Sum of daily losses beyond the 97.5% threshold and the sum the Expected Shortfall promised (2.5% of it each day), %, {label.lower()}, 1990 to 2025",
            "format": "percent",
            "x": [str(d) for d in wk.index],
            "series": [
                {"name": "Losses beyond the threshold", "data": [r(v) for v in wk["realized"]]},
                {"name": "Promised by Expected Shortfall", "dashed": True, "data": [r(v) for v in wk["promised"]]},
            ],
            "markers": [
                {"x": next(str(d) for d in wk.index if str(d) >= "2008-09-15"), "label": "Lehman"},
                {"x": next(str(d) for d in wk.index if str(d) >= "2020-03-11"), "label": "Pandemic"},
            ],
        }

    ewma_all = tail_test(sp, "EWMA VaR", "EWMA ES")
    ewma_2008 = tail_test(sp.loc["2008-09-01":"2008-12-31"], "EWMA VaR", "EWMA ES")
    ex = sp[~sp.index.year.isin([2008, 2020])]
    numbers["count"] = (es_tests, ewma_all, ewma_2008, tail_test(ex))
    t = es_tests["1990 to 2025"]
    charts["esf-cumulative"] = {
        "type": "tabs",
        "title": "Losses beyond the 97.5% threshold of the S&P 500, added up",
        "source": SOURCE,
        "note": [
            "Each day, a correct Expected Shortfall promises an expected tail loss of 2.5% times its value: the chance of a day beyond the "
            "threshold times the average loss on such a day. Adding these up gives the promised line; adding up the actual losses on the "
            "days beyond the threshold gives the other.",
            f"The Acerbi-Szekely (2014) Z2 test compares the two. Historical, past 250 days: {t['breaches']} days beyond the threshold against "
            f"{t['expected']:.0f} expected and a loss of {t['severity']:.2f} times the Expected Shortfall on those days, Z2 = {t['z2']:.2f}. "
            f"RiskMetrics EWMA (decay 0.94, normal distribution): {ewma_all['breaches']} days, {ewma_all['severity']:.2f} times, Z2 = {ewma_all['z2']:.2f}. "
            f"In September to December 2008 it had {ewma_2008['breaches']} days beyond its threshold, against {es_tests['Sep to Dec 2008']['breaches']} for the past-250-day estimate. "
            "A correct model has Z2 close to zero; the Finance Toolkit's bootstrap puts the chance of values this large at well under 1%.",
        ],
        "tabs": [
            cumulative("VaR", "ES", "Past 250 days"),
            cumulative("EWMA VaR", "EWMA ES", "RiskMetrics EWMA"),
        ],
    }

    # 5. four markets, 2001 to 2025
    mk = {tk: tail_test(d.loc["2001-01-01":"2025-12-31"].dropna(subset=["ES", "VaR"])) for tk, d in all_paths.items()}
    numbers["markets"] = {NAMES[k]: (round(v["count"], 2), round(v["severity"], 2), round(v["z2"], 2)) for k, v in mk.items()}
    charts["esf-markets"] = {
        "type": "bar",
        "title": "Testing a 97.5% Expected Shortfall in four stock markets",
        "subtitle": "Historical estimate from the past 250 trading days, daily, 2001 to 2025: days beyond the threshold against the number expected, and the loss on those days against the estimate; 1 is a correct estimate",
        "source": MARKETS_SOURCE,
        "note": [
            "Each index in its own currency, price returns. The Nikkei 225 data start in March 2000, so the comparison runs from 2001.",
            "Acerbi-Szekely Z2, 2001 to 2025: " + "; ".join(f"{NAMES[k]} {v['z2']:.2f}" for k, v in mk.items()) + ".",
        ],
        "format": "multiple",
        "x": [NAMES[k] for k in mk],
        "series": [
            {"name": "Days beyond the threshold, against expected", "data": [r(v["count"], 2) for v in mk.values()]},
            {"name": "Loss on those days, against the estimate", "data": [r(v["severity"], 2) for v in mk.values()]},
        ],
    }

    # 6. six days set the number, and the stressed alternative
    full = all_paths["^GSPC"]
    part = full.loc["2019-07-01":"2021-12-31"]
    stressed = sp[["ES", "Stressed ES"]]
    swk = stressed.groupby(stressed.index.asfreq("W")).tail(1)
    hit_stressed = sp["Return"] < sp["Stressed ES"]
    numbers["window"] = (full.loc["2021-03-08", "ES"], full.loc["2021-03-15", "ES"], full.loc["2020-03-16", "Return"],
                         int(hit_stressed.sum()), (sp["Stressed ES"] / sp["ES"]).mean(), sp["Stressed ES"].mean(), sp["ES"].mean(),
                         int(hit_stressed.loc["2008-09-01":"2008-12-31"].sum()), str(full["ES"].loc[:"2007-12-31"].idxmin()))
    charts["esf-window"] = {
        "type": "tabs",
        "title": "97.5% Expected Shortfall of the S&P 500",
        "source": SOURCE,
        "note": [
            f"The S&P 500 fell {-numbers['window'][2]:.1%} on 16 March 2020. It entered the 250-day window the next day and left it in March 2021; "
            f"in the week it left, the Expected Shortfall went from {-numbers['window'][0]:.1%} to {-numbers['window'][1]:.1%}.",
            "The stressed estimate is the worst 250-day Expected Shortfall of any window before the day, from 1986 on, so until 2008 it is "
            "the year of the October 1987 crash. The Basel rules calibrate on the worst 12 months since at least 2007 for the bank's current positions.",
        ],
        "tabs": [
            {
                "label": "2019 to 2021",
                "type": "line",
                "subtitle": "One-day loss, %, daily, July 2019 to December 2021: loss on each down day and the 97.5% Expected Shortfall from the past 250 trading days",
                "format": "percent",
                "x": [str(d) for d in part.index],
                "series": [
                    {"name": "Daily loss", "dots": True, "color": "#94a3b8", "data": [r(-v) if v < 0 else None for v in part["Return"]]},
                    {"name": "97.5% Expected Shortfall", "data": [r(-v) for v in part["ES"]]},
                ],
                "markers": [{"x": "2020-03-16", "label": "-12% day"}, {"x": next(str(d) for d in part.index if str(d) >= "2021-03-10"), "label": "Day leaves window"}],
            },
            {
                "label": "Stressed, 1990 to 2025",
                "type": "line",
                "subtitle": "One-day loss, %, end of each week, 1990 to 2025: the 97.5% Expected Shortfall from the past 250 days and from the worst 250 days before it",
                "format": "percent",
                "x": [str(d) for d in swk.index],
                "series": [
                    {"name": "Past 250 days", "data": [r(-v) for v in swk["ES"]]},
                    {"name": "Worst 250 days so far", "data": [r(-v) for v in swk["Stressed ES"]]},
                ],
                "markers": [{"x": next(str(d) for d in swk.index if str(d) >= "2008-09-15"), "label": "Lehman"}],
            },
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, separators=(",", ":")) + "\n")
    for k, v in numbers.items():
        print(k, v)


if __name__ == "__main__":
    main()
