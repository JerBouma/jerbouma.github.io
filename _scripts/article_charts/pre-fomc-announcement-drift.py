"""The charts of /articles/pre-fomc-announcement-drift.

Writes assets/data/article-charts/pre-fomc-announcement-drift.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance (FMP key from the environment, never written); Kenneth French's daily factors come
through the Finance Toolkit without a key. The FOMC dates are the last day of each scheduled meeting in the Federal
Reserve's meeting calendars (federalreserve.gov/monetarypolicy/fomccalendars.htm and fomchistorical<year>.htm);
conference calls, unscheduled meetings, notation votes, the cancelled March 2020 meeting and the 15 September 2003
meeting on communication (no policy decision released that day) are left out.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pre-fomc-announcement-drift.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset
from financetoolkit.technicals.seasonality import seasonality_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "pre-fomc-announcement-drift"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance; Federal Reserve, FOMC meeting calendars; data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); Federal Reserve, FOMC meeting calendars; data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, TMX, FTSE Russell, Deutsche Börse, Euronext, BME, SIX, Nikkei) via Yahoo Finance, daily closing prices; Federal Reserve, FOMC meeting calendars; data to 31 December 2025"
MARKETS = {
    "^GSPC": "S&P 500", "^GSPTSE": "S&P/TSX", "^FTSE": "FTSE 100", "^GDAXI": "DAX",
    "^FCHI": "CAC 40", "^IBEX": "IBEX 35", "^SSMI": "SMI", "^N225": "Nikkei 225",
}

# the last day of every scheduled FOMC meeting, as month and day per year
FOMC = {
    1980: "0109 0205 0318 0422 0520 0709 0812 0916 1021 1118 1219",
    1981: "0203 0331 0518 0707 0818 1006 1117 1222",
    1982: "0202 0330 0518 0701 0824 1005 1116 1221",
    1983: "0209 0329 0524 0713 0823 1004 1115 1220",
    1984: "0131 0327 0522 0717 0821 1002 1107 1218",
    1985: "0213 0326 0521 0710 0820 1001 1105 1217",
    1986: "0212 0401 0520 0709 0819 0923 1105 1216",
    1987: "0211 0331 0519 0707 0818 0922 1103 1216",
    1988: "0210 0329 0517 0630 0816 0920 1101 1214",
    1989: "0208 0328 0516 0706 0822 1003 1114 1219",
    1990: "0207 0327 0515 0703 0821 1002 1113 1218",
    1991: "0206 0326 0514 0703 0820 1001 1105 1217",
    1992: "0205 0331 0519 0701 0818 1006 1117 1222",
    1993: "0203 0323 0518 0707 0817 0921 1116 1221",
    1994: "0204 0322 0517 0706 0816 0927 1115 1220",
    1995: "0201 0328 0523 0706 0822 0926 1115 1219",
    1996: "0131 0326 0521 0703 0820 0924 1113 1217",
    1997: "0205 0325 0520 0702 0819 0930 1112 1216",
    1998: "0204 0331 0519 0701 0818 0929 1117 1222",
    1999: "0203 0330 0518 0630 0824 1005 1116 1221",
    2000: "0202 0321 0516 0628 0822 1003 1115 1219",
    2001: "0131 0320 0515 0627 0821 1002 1106 1211",
    2002: "0130 0319 0507 0626 0813 0924 1106 1210",
    2003: "0129 0318 0506 0625 0812 0916 1028 1209",
    2004: "0128 0316 0504 0630 0810 0921 1110 1214",
    2005: "0202 0322 0503 0630 0809 0920 1101 1213",
    2006: "0131 0328 0510 0629 0808 0920 1025 1212",
    2007: "0131 0321 0509 0628 0807 0918 1031 1211",
    2008: "0130 0318 0430 0625 0805 0916 1029 1216",
    2009: "0128 0318 0429 0624 0812 0923 1104 1216",
    2010: "0127 0316 0428 0623 0810 0921 1103 1214",
    2011: "0126 0315 0427 0622 0809 0921 1102 1213",
    2012: "0125 0313 0425 0620 0801 0913 1024 1212",
    2013: "0130 0320 0501 0619 0731 0918 1030 1218",
    2014: "0129 0319 0430 0618 0730 0917 1029 1217",
    2015: "0128 0318 0429 0617 0729 0917 1028 1216",
    2016: "0127 0316 0427 0615 0727 0921 1102 1214",
    2017: "0201 0315 0503 0614 0726 0920 1101 1213",
    2018: "0131 0321 0502 0613 0801 0926 1108 1219",
    2019: "0130 0320 0501 0619 0731 0918 1030 1211",
    2020: "0129 0429 0610 0729 0916 1105 1216",
    2021: "0127 0317 0428 0616 0728 0922 1103 1215",
    2022: "0126 0316 0504 0615 0727 0921 1102 1214",
    2023: "0201 0322 0503 0614 0726 0920 1101 1213",
    2024: "0131 0320 0501 0612 0731 0918 1107 1218",
    2025: "0129 0319 0507 0618 0730 0917 1029 1210",
}
FOMC_DATES = pd.to_datetime([f"{year}-{day[:2]}-{day[2:]}" for year, days in FOMC.items() for day in days.split()])
EUROPE = ["FTSE 100", "DAX", "CAC 40", "IBEX 35", "SMI"]
PERIODS = {"1980 to 1993": ("1980", "1993"), "1994 to 2011": ("1994", "2011"), "2012 to 2025": ("2012", "2025")}


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt, subtitle, source, note=None, **extra):
    spec = {"type": kind, "title": title, "x": list(x), "series": series, "format": fmt, **extra, "subtitle": subtitle}
    if note:
        spec["note"] = note
    spec["source"] = source
    return spec


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return float((1 + returns).prod() ** (1 / years) - 1)


def pooled_gap(daily):
    """The average gap between FOMC days and other days over several indices, with errors that cluster by date."""
    data = pd.concat([pd.DataFrame({"r": r, "fomc": r.index.isin(FOMC_DATES).astype(float), "index": name}) for name, r in daily.items()])
    regressors = pd.get_dummies(data["index"], dtype=float).assign(fomc=data["fomc"])
    fit = sm.OLS(data["r"], regressors).fit(cov_type="cluster", cov_kwds={"groups": data.index.factorize()[0]})
    return {"fomc": float(data.loc[data["fomc"] == 1, "r"].mean()), "other": float(data.loc[data["fomc"] == 0, "r"].mean()),
            "gap": float(fit.params["fomc"]), "t": float(fit.tvalues["fomc"])}


def sp500():
    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1979-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    historical = toolkit.get_historical_data(period="daily")
    close, volume = historical["Close"], historical["Volume"]
    if isinstance(close, pd.DataFrame):
        close, volume = close["^GSPC"], volume["^GSPC"]
    close.index = close.index.to_timestamp()
    volume.index = close.index
    close = close[~((close.diff() == 0) & (volume == 0))]
    return close.pct_change().dropna().loc["1980":"2025"]


def charts():
    out, numbers = {}, {}
    returns = sp500()
    fomc = pd.Series(returns.index.isin(FOMC_DATES).astype(float), index=returns.index)
    assert fomc.sum() == len(FOMC_DATES), "an FOMC date is missing from the price data"

    # 1. FOMC days and other days per period
    numbers["periods"] = {}
    for name, (start, end) in PERIODS.items():
        r, m = returns.loc[start:end], fomc.loc[start:end]
        effect = seasonality_model.get_calendar_effect(r, m, name="FOMC")
        years = (r.index[-1] - r.index[0]).days / 365.25
        largest = r[m == 1].sort_values()
        numbers["periods"][name] = {
            "fomc": effect.loc["FOMC", "Average Return"], "other": effect.loc["Other Days", "Average Return"],
            "t": effect.loc["Difference", "Test Statistic"], "n": int(effect.loc["FOMC", "Observations"]),
            "n_other": int(effect.loc["Other Days", "Observations"]),
            "per_year": per_year(r), "per_year_without": float(np.exp(np.log1p(r[m == 0]).sum() / years) - 1),
            "share_of_gain": float(np.log1p(r[m == 1]).sum() / np.log1p(r).sum()),
            "share_up_fomc": float((r[m == 1] > 0).mean()), "share_up_other": float((r[m == 0] > 0).mean()),
            "fomc_without_top5": float(largest.iloc[:-5].mean()),
            "top5": {d.strftime("%Y-%m-%d"): round(float(v), 4) for d, v in largest.tail(5).items()},
        }
    early = returns.loc["1994":"2011"]
    numbers["periods"]["1994 to 2011"]["fomc_without_2008"] = float(early[(fomc.loc["1994":"2011"] == 1) & (early.index.year != 2008)].mean())
    later = returns.loc["1994":"2025"]
    both = pd.DataFrame({"const": 1.0, "fomc": fomc.loc["1994":"2025"], "late": (later.index.year >= 2012).astype(float)}, index=later.index)
    both["change"] = both["fomc"] * both["late"]
    fit = sm.OLS(later, both).fit(cov_type="HAC", cov_kwds={"maxlags": 11})
    numbers["change"] = {"change": float(fit.params["change"]), "t": float(fit.tvalues["change"])}
    p = numbers["periods"]
    out["pfd-periods"] = chart(
        "bar", "The S&P 500 on FOMC days and on other days", list(PERIODS),
        [{"name": "FOMC day", "data": values([p[k]["fomc"] for k in PERIODS])},
         {"name": "Other days", "data": values([p[k]["other"] for k in PERIODS])}],
        "percent",
        subtitle="Average daily price return of the S&P 500 on the last day of each scheduled FOMC meeting and on all other trading days, 1980 to 1993, 1994 to 2011 and 2012 to 2025",
        note=[
            f"From 1980 to 1993 the {p['1980 to 1993']['n']} meeting days averaged {p['1980 to 1993']['fomc']:.2%} (t-statistic of the difference {p['1980 to 1993']['t']:.1f}); the Fed did not announce its decisions then. From 1994 to 2011 the {p['1994 to 2011']['n']} announcement days averaged {p['1994 to 2011']['fomc']:.2%} (t {p['1994 to 2011']['t']:.1f}) and from 2012 to 2025 the {p['2012 to 2025']['n']} days {p['2012 to 2025']['fomc']:.2%} (t {p['2012 to 2025']['t']:.1f}).",
            "The returns run from close to close, so from 1994 the FOMC day includes the market's reaction to the announcement in the afternoon as well as the hours before it. The t-statistics use Newey-West standard errors.",
            f"The gap itself fell by {-numbers['change']['change'] * 100:.2f} percentage points between the last two periods, with a t-statistic of {-numbers['change']['t']:.1f}.",
            "Returns are price changes without dividends.",
        ],
        source=SOURCE_SP,
    )

    # 2. the trading days around the announcement
    position = pd.Series(np.arange(len(returns)), index=returns.index)
    relative = pd.Series(np.nan, index=returns.index)
    for day in FOMC_DATES:
        at = position[day]
        for k in range(-5, 6):
            if 0 <= at + k < len(returns) and np.isnan(relative.iloc[at + k]):
                relative.iloc[at + k] = k
    window = pd.DataFrame({name: returns.loc[s:e].groupby(relative.loc[s:e]).mean() for name, (s, e) in list(PERIODS.items())[1:]})
    numbers["window"] = window.round(5).to_dict()
    labels = [f"{k}" if k < 0 else ("FOMC" if k == 0 else f"+{k}") for k in range(-5, 6)]
    out["pfd-window"] = chart(
        "bar", "The S&P 500 in the days around an FOMC announcement", labels,
        [{"name": name, "data": values(window[name])} for name in window.columns], "percent",
        subtitle="Average daily price return of the S&P 500 on the five trading days before a scheduled FOMC announcement, the day itself and the five days after, 1994 to 2011 and 2012 to 2025",
        note=[
            "FOMC is the day of the announcement, -1 the trading day before it and +1 the day after. When two meetings are less than eleven trading days apart, a day between them counts once, for the earlier meeting.",
            f"From 2012 to 2025 the day before the announcement averaged {window.loc[-1, '2012 to 2025']:.2%} and the day after {window.loc[1, '2012 to 2025']:.2%}.",
        ],
        source=SOURCE_SP,
    )

    # 3. eight stock markets
    toolkit = Toolkit(list(MARKETS), api_key=KEY, start_date="1993-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Close"][list(MARKETS)]
    close.index = close.index.to_timestamp()
    assert close.dropna(how="all").index[-1] >= pd.Timestamp("2025-12-30"), "the index prices stop before the end of 2025"
    table, daily = {}, {}
    for ticker in MARKETS:
        prices = close[ticker].dropna()
        r = prices[prices.diff() != 0].pct_change().dropna()
        daily[MARKETS[ticker]] = r
        m = pd.Series(r.index.isin(FOMC_DATES).astype(float), index=r.index)
        row = {}
        for name, (s, e) in list(PERIODS.items())[1:]:
            effect = seasonality_model.get_calendar_effect(r.loc[s:e], m.loc[s:e], name="FOMC")
            row[name] = {"fomc": effect.loc["FOMC", "Average Return"], "other": effect.loc["Other Days", "Average Return"], "t": effect.loc["Difference", "Test Statistic"]}
        table[MARKETS[ticker]] = row
    numbers["markets"] = table
    europe = {f"{s} to {e}": pooled_gap({k: daily[k].loc[s:e] for k in EUROPE}) for s, e in (("1994", "2011"), ("2012", "2025"), ("2012", "2018"), ("2019", "2025"))}
    numbers["europe"] = europe
    out["pfd-markets"] = chart(
        "bar", "Eight stock markets on FOMC days", list(table),
        [{"name": name, "data": values([table[k][name]["fomc"] for k in table])} for name in list(PERIODS)[1:]],
        "percent",
        subtitle="Average daily price return of eight stock indices on the day of a scheduled FOMC announcement, 1994 to 2011 and 2012 to 2025, each in its own currency",
        note=[
            "European markets close before the Fed announces, at 2 pm or 2:15 pm in New York, and Tokyo closes before New York opens, so their returns on the FOMC day are all from before the decision. The S&P 500 and the S&P/TSX close after it.",
            "On the other days every index averaged between -0.01% and 0.05% in both periods. "
            + "t-statistics of the difference from 2012 to 2025: " + ", ".join(f"{k} {table[k]['2012 to 2025']['t']:.1f}" for k in table) + ".",
            f"Over the five European indices together the FOMC day beat the other days by {europe['1994 to 2011']['gap'] * 100:.2f} percentage points from 1994 to 2011 (t-statistic {europe['1994 to 2011']['t']:.1f}) and by {europe['2012 to 2025']['gap'] * 100:.2f} from 2012 to 2025 (t-statistic {europe['2012 to 2025']['t']:.1f}), with errors that cluster by date because the markets move together. From 2012 to 2018 alone the t-statistic is {europe['2012 to 2018']['t']:.1f}.",
        ],
        source=SOURCE_MARKETS,
    )

    # 4. holding the market only on FOMC days
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
    factors = factors.loc["1994-01-01":"2025-12-31"]
    factors.index = factors.index.to_timestamp()
    assert factors.index[-1] == pd.Timestamp("2025-12-31"), "French's factors stop before the end of 2025"
    market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]
    on_fomc = market.index.isin(FOMC_DATES)
    rule = pd.Series(np.where(on_fomc, market, bills), index=market.index)
    numbers["rule"] = {}
    for name, (s, e) in {"1994 to 2025": ("1994", "2025"), **dict(list(PERIODS.items())[1:])}.items():
        held, ruled, bill = per_year(market.loc[s:e]), per_year(rule.loc[s:e]), per_year(bills.loc[s:e])
        wealth_m, wealth_r = (1 + market.loc[s:e]).cumprod(), (1 + rule.loc[s:e]).cumprod()
        numbers["rule"][name] = {
            "held": held, "rule": ruled, "bills": bill,
            "vol_held": float(market.loc[s:e].std() * 252 ** 0.5), "vol_rule": float(rule.loc[s:e].std() * 252 ** 0.5),
            "max_fall_held": float((wealth_m / wealth_m.cummax() - 1).min()), "max_fall_rule": float((wealth_r / wealth_r.cummax() - 1).min()),
            "break_even_vs_bills": float(((1 + ruled) / (1 + bill)) ** (1 / 16) - 1),
        }
    growth = pd.DataFrame({
        "Held every day": (1 + market).cumprod(),
        "FOMC days only": (1 + rule).cumprod(),
        "Bills": (1 + bills).cumprod(),
    }).resample("ME").last()
    a, b = numbers["rule"]["1994 to 2011"], numbers["rule"]["2012 to 2025"]
    out["pfd-rule"] = chart(
        "line", "FOMC days against holding the US market", growth.index.strftime("%Y-%m-%d"),
        [{"name": name, "data": values(growth[name], 3)} for name in growth.columns], "price",
        subtitle="Value of one dollar in the US stock market held every trading day, or held only on the day of each scheduled FOMC announcement with Treasury bills on all other days, and in Treasury bills, with dividends and interest reinvested, January 1994 to December 2025",
        note=[
            f"From 1994 to 2011 holding returned {a['held']:.1%} a year and the FOMC-day rule {a['rule']:.1%}, with a yearly volatility of {a['vol_held']:.1%} against {a['vol_rule']:.1%}; from 2012 to 2025 holding returned {b['held']:.1%} and the rule {b['rule']:.1%}. All before costs.",
            f"The rule buys and sells eight times a year. Against bills it broke even at a cost of {a['break_even_vs_bills']:.2%} per trade from 1994 to 2011 and {b['break_even_vs_bills']:.2%} from 2012 to 2025.",
        ],
        source=SOURCE_FRENCH, log=True,
    )
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
