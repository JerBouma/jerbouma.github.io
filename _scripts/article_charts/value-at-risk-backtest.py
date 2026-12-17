"""The charts of /articles/value-at-risk-backtest.

Writes assets/data/article-charts/value-at-risk-backtest.json and nothing else. Daily closes of the S&P 500, DAX,
FTSE 100 and Nikkei 225 come from FinancialModelingPrep through the Finance Toolkit, which also gives the rolling
historical and GARCH Value at Risk and the RiskMetrics EWMA volatility:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/value-at-risk-backtest.py

Every Value at Risk is shifted one trading day, so the estimate a day is tested against only uses the returns
before it. Holidays that the data fills with an unchanged close (a return of exactly zero) are dropped.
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

SLUG = "value-at-risk-backtest"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P Dow Jones Indices, S&P 500 daily closes via FinancialModelingPrep, data to 31 December 2025"
MARKETS_SOURCE = (
    "S&P 500, DAX, FTSE 100 and Nikkei 225 daily closes via FinancialModelingPrep, data to 31 December 2025"
)
ALPHA = 0.01
Z = norm.ppf(ALPHA)
MODELS = {
    "Historical": "Historical simulation",
    "Normal": "Normal, past year",
    "EWMA": "RiskMetrics EWMA",
    "GARCH": "GARCH(1,1)",
}
SHORT = {"Historical": "historical simulation", "Normal": "normal model", "EWMA": "RiskMetrics EWMA", "GARCH": "GARCH(1,1)"}
NAMES = {"^GSPC": "S&P 500", "^GDAXI": "DAX", "^FTSE": "FTSE 100", "^N225": "Nikkei 225"}


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def sp500_paths() -> pd.DataFrame:
    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns = toolkit.get_historical_data(period="daily")["Return"]
    historical = toolkit.risk.get_value_at_risk(period="daily", alpha=ALPHA, rolling=250, method="historic")
    garch = toolkit.risk.get_value_at_risk(period="daily", alpha=ALPHA, rolling=504, method="garch")
    ewma = toolkit.risk.get_ewma_volatility(lambda_=0.94)
    data = pd.DataFrame({
        "Return": returns,
        "Historical": historical.iloc[:, 0].shift(1),
        "Normal": (returns.rolling(250).mean() + Z * returns.rolling(250).std()).shift(1),
        # the EWMA volatility of a day already uses only the returns before it
        "EWMA": Z * ewma.iloc[:, 0],
        "GARCH": garch.iloc[:, 0].shift(1),
    })
    return data[data["Return"] != 0].loc["1990-01-01":"2025-12-31"].dropna()


def market_paths() -> dict:
    tickers = list(NAMES)
    toolkit = Toolkit(tickers, api_key=KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns = toolkit.get_historical_data(period="daily")["Return"]
    historical = toolkit.risk.get_value_at_risk(period="daily", alpha=ALPHA, rolling=250, method="historic")
    ewma = toolkit.risk.get_ewma_volatility(lambda_=0.94)
    out = {}
    for ticker in tickers:
        ret = returns[ticker].dropna()
        ret = ret[ret != 0]
        data = pd.DataFrame({
            "Return": ret,
            "Historical": historical[ticker].reindex(ret.index).shift(1),
            "EWMA": Z * ewma[ticker].reindex(ret.index),
        })
        out[ticker] = data.loc["2001-01-01":"2025-12-31"].dropna()
    return out


def kupiec(hit: pd.Series) -> float:
    n, x = len(hit), int(hit.sum())
    p = x / n
    return -2 * ((n - x) * np.log(1 - ALPHA) + x * np.log(ALPHA) - (n - x) * np.log(1 - p) - x * np.log(p))


def christoffersen(hit: pd.Series) -> float:
    h = hit.astype(int).to_numpy()
    before, after = h[:-1], h[1:]
    n00, n01 = ((before == 0) & (after == 0)).sum(), ((before == 0) & (after == 1)).sum()
    n10, n11 = ((before == 1) & (after == 0)).sum(), ((before == 1) & (after == 1)).sum()
    p01, p11, p = n01 / (n00 + n01), n11 / (n10 + n11), (n01 + n11) / len(after)

    def loglik(q, hits, misses):
        return misses * np.log(1 - q) + (hits * np.log(q) if hits else 0)

    return -2 * (loglik(p, n01 + n11, n00 + n10) - loglik(p01, n01, n00) - loglik(p11, n11, n10))


def next_day(hit: pd.Series) -> float:
    return float(hit[hit.shift(1, fill_value=False)].mean())


def breaches(data: pd.DataFrame, models) -> pd.DataFrame:
    return pd.DataFrame({m: data["Return"] < data[m] for m in models})


def main() -> None:
    sp = sp500_paths()
    hits = breaches(sp, MODELS)
    # the larger of the two estimates each day: the lower of the two returns
    larger = sp["Return"] < sp[["Historical", "EWMA"]].min(axis=1)
    larger_250 = larger.rolling(250).sum()
    n = len(hits)
    rolling = hits.rolling(250).sum()
    charts = {}

    # 1. the whole period and three crises, per model
    windows = {
        "September to December 2008": ("2008-09-01", "2008-12-31"),
        "Mid-February to April 2020": ("2020-02-15", "2020-04-30"),
        "2022": ("2022-01-01", "2022-12-31"),
    }
    expected = {k: round(len(hits.loc[a:b]) * ALPHA, 1) for k, (a, b) in windows.items()}
    charts["vbt-models"] = {
        "type": "tabs",
        "title": "Breaches of a one-day 99% Value at Risk of the S&P 500, by model",
        "source": SOURCE,
        "note": [
            f"A breach is a day on which the S&P 500 fell by more than the Value at Risk set the trading day before. "
            f"From 1990 to 2025 there are {n:,} trading days, so a correct 99% model has about {n * ALPHA:.0f} breaches.",
            "Historical simulation takes the 1% quantile of the past 250 daily returns, the normal model the average and "
            "standard deviation of the same 250 days, RiskMetrics EWMA a volatility that weighs recent days most "
            "(decay factor 0.94) with a normal distribution, and GARCH(1,1) a volatility model with normal shocks fitted "
            "on the past 504 days and refitted every 21 days.",
            "Kupiec's test of the number of breaches rejects all four models over 1990 to 2025 (likelihood ratios "
            + ", ".join(f"{kupiec(hits[m]):.0f}" for m in MODELS)
            + ", against 3.8 at the 5% level). Christoffersen's test of whether breaches follow each other ("
            + ", ".join(f"{christoffersen(hits[m]):.1f}" for m in MODELS)
            + ") finds bunching in all four, strongest for historical simulation: after one of its breaches, the chance "
            f"of another the next day was {next_day(hits['Historical']):.1%}, against 1% for a correct model.",
        ],
        "tabs": [
            {
                "label": "1990 to 2025",
                "type": "bar",
                "subtitle": "Number of breaches as a multiple of the number expected (1% of days), daily, 1990 to 2025",
                "format": "multiple",
                "x": list(MODELS.values()),
                "series": [{"name": "Breaches against expected", "data": [r(hits[m].mean() / ALPHA, 2) for m in MODELS]}],
            },
            {
                "label": "In three crises",
                "type": "bar",
                "subtitle": (
                    f"Number of breaches; expected about {expected['September to December 2008']} in September to "
                    f"December 2008, {expected['Mid-February to April 2020']} in mid-February to April 2020 and "
                    f"{expected['2022']} in 2022"
                ),
                "format": "number",
                "x": list(MODELS.values()),
                "series": [
                    {"name": k, "data": [int(hits[m].loc[a:b].sum()) for m in MODELS]} for k, (a, b) in windows.items()
                ],
            },
        ],
    }

    # 2. the two crises day by day
    def crisis(label, start, end, markers):
        part = sp.loc[start:end]
        return {
            "label": label,
            "type": "line",
            "subtitle": f"Daily return and the one-day 99% Value at Risk set the day before, {label}",
            "format": "percent",
            "x": [str(d) for d in part.index],
            "series": [
                {"name": "Daily return", "dots": True, "color": "#94a3b8", "data": [r(v) for v in part["Return"]]},
                {"name": MODELS["Historical"], "data": [r(v) for v in part["Historical"]]},
                {"name": MODELS["EWMA"], "data": [r(v) for v in part["EWMA"]]},
            ],
            "markers": markers,
        }

    charts["vbt-crisis"] = {
        "type": "tabs",
        "title": "S&P 500 daily returns and their Value at Risk",
        "source": SOURCE,
        "note": [
            "A dot below a line is a breach of that model. Historical simulation moves only when a new loss enters the "
            "worst 1% of the past 250 days; the EWMA volatility moves with every day's return.",
            "On 12 September 2008, the last trading day before Lehman Brothers filed for bankruptcy, historical "
            f"simulation put the 99% one-day loss at {-sp.loc['2008-09-12', 'Historical']:.1%} and RiskMetrics EWMA at "
            f"{-sp.loc['2008-09-12', 'EWMA']:.1%}. On 21 February 2020 they stood at "
            f"{-sp.loc['2020-02-21', 'Historical']:.1%} and {-sp.loc['2020-02-21', 'EWMA']:.1%}.",
        ],
        "tabs": [
            crisis("July 2008 to June 2009", "2008-07-01", "2009-06-30", [{"x": "2008-09-15", "label": "Lehman"}]),
            crisis("January to June 2020", "2020-01-02", "2020-06-30", [{"x": "2020-03-11", "label": "Pandemic declared"}]),
        ],
    }

    # 3. the Basel traffic light: breaches in the past 250 trading days, weekly
    weekly = rolling.dropna().groupby(rolling.dropna().index.asfreq("W")).last()
    weekly_dates = [str(rolling.dropna().index[rolling.dropna().index.asfreq("W") == w][-1]) for w in weekly.index]
    charts["vbt-basel"] = {
        "type": "line",
        "title": "Breaches of a one-day 99% Value at Risk of the S&P 500 in the past 250 trading days",
        "subtitle": "Number of breaches, end of each week, December 1990 to December 2025; 10 or more is the Basel red zone",
        "source": SOURCE,
        "note": [
            "The Basel Committee's backtesting framework of January 1996 counts the breaches of a bank's one-day 99% "
            "Value at Risk over the past 250 trading days: 0 to 4 is the green zone, 5 to 9 the yellow zone and 10 or "
            "more the red zone, which raises the multiplier on the bank's market risk capital from 3 to 4.",
            "Share of days in the red zone, 1990 to 2025: "
            + ", ".join(f"{SHORT[m]} {(rolling[m].dropna() >= 10).mean():.1%}" for m in MODELS)
            + ".",
            f"Taking the larger of the historical and EWMA estimates each day gives {larger.mean() / ALPHA:.2f} times the "
            f"expected number of breaches over 1990 to 2025 and at most {int(larger_250.max())} in any 250 days, with an "
            f"average Value at Risk of {-sp[['Historical', 'EWMA']].min(axis=1).mean():.1%}, against "
            f"{-sp['Historical'].mean():.1%} for historical simulation and {-sp['EWMA'].mean():.1%} for EWMA.",
        ],
        "format": "number",
        "x": weekly_dates,
        "series": [
            {"name": MODELS["Historical"], "data": [int(v) for v in weekly["Historical"]]},
            {"name": MODELS["EWMA"], "data": [int(v) for v in weekly["EWMA"]]},
            {"name": "Larger of the two", "dashed": True, "data": [int(v) for v in larger_250.dropna().groupby(larger_250.dropna().index.asfreq("W")).last()]},
            {"name": "Red zone", "reference": True, "data": [10] * len(weekly)},
        ],
        "markers": [
            {"x": next(d for d in weekly_dates if d >= "2008-09-15"), "label": "Lehman"},
            {"x": next(d for d in weekly_dates if d >= "2020-03-11"), "label": "Pandemic"},
            {"x": next(d for d in weekly_dates if d >= "2022-03-16"), "label": "Fed hikes"},
            {"x": next(d for d in weekly_dates if d >= "2025-04-02"), "label": "Tariffs"},
        ],
    }

    # 4. four markets, 2001 to 2025
    markets = market_paths()
    mhits = {t: breaches(d, ["Historical", "EWMA"]) for t, d in markets.items()}
    charts["vbt-markets"] = {
        "type": "tabs",
        "title": "Breaches of a one-day 99% Value at Risk in four stock markets",
        "source": MARKETS_SOURCE,
        "note": [
            "Each index in its own currency, price returns. The Nikkei 225 data start in March 2000, so the comparison "
            "runs from 2001, the first year all four have a full year of history behind them.",
            "Breaches as a multiple of the number expected, 2001 to 2025: "
            + "; ".join(
                f"{NAMES[t]} {h['Historical'].mean() / ALPHA:.1f} (historical) and {h['EWMA'].mean() / ALPHA:.1f} (EWMA)"
                for t, h in mhits.items()
            )
            + ".",
        ],
        "tabs": [
            {
                "label": label,
                "type": "bar",
                "subtitle": f"Number of breaches in {label}, daily; about 2.5 expected",
                "format": "number",
                "x": [NAMES[t] for t in mhits],
                "series": [
                    {"name": MODELS[m], "data": [int(h[m].loc[label].sum()) for h in mhits.values()]}
                    for m in ("Historical", "EWMA")
                ],
            }
            for label in ("2008", "2020")
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, separators=(",", ":")) + "\n")

    # numbers for the text
    print("days", n, "expected", n * ALPHA)
    print("multiple", (hits.mean() / ALPHA).round(2).to_dict())
    for k, (a, b) in windows.items():
        print(k, hits.loc[a:b].sum().to_dict(), "expected", expected[k])
    print("max in 250 days", rolling.max().to_dict())
    print("red share", (rolling.dropna() >= 10).mean().round(3).to_dict())
    print("larger", larger.mean() / ALPHA, larger_250.max(), {k: int(larger.loc[a:b].sum()) for k, (a, b) in windows.items()})
    print("2007-07 to 2009-06", hits.loc["2007-07":"2009-06"].sum().to_dict())
    for m in MODELS:
        x = sp.loc[hits[m]]
        print(m, "loss on breach days / VaR", round((x["Return"] / x[m]).mean(), 2))
    for t, h in mhits.items():
        print(NAMES[t], (h.mean() / ALPHA).round(2).to_dict(), "2008", h.loc["2008"].sum().to_dict(), "2020", h.loc["2020"].sum().to_dict())


if __name__ == "__main__":
    main()
