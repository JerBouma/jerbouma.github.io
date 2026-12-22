"""The charts of /articles/walmart-wage-rise-2015.

Writes assets/data/article-charts/walmart-wage-rise-2015.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/walmart-wage-rise-2015.py

Walmart (WMT) raising its starting pay on 19 February 2015 and warning on profits on 14 October
2015: the share price in 2015 and to 2025 against the S&P 500 (^GSPC), gross margin and running
costs as a share of sales, operating margin and revenue for fiscal 2010 to 2026. Dollar General
(DG) adding store hours in 2023 is the Then and Now.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "walmart-wage-rise-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, progress_bar=False, **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def keep(frame: pd.DataFrame, full: pd.DataFrame, days: list) -> pd.DataFrame:
    for day in days:
        if day not in frame.index and day in full.index:
            frame = pd.concat([frame, full.loc[[day]]]).sort_index()
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    marks = [{"x": "2015-02-19", "label": "Pay rise"}, {"x": "2015-10-14", "label": "Profit warning"}]

    # 1. Walmart's share price in 2015 and to 2025, 31 December 2014 = 100
    p = toolkit(["WMT", "COST", "TGT"], key, "2014-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2014-12-31":"2025-12-31"]
    names = {"WMT": "Walmart", "COST": "Costco", "TGT": "Target", "Benchmark": "S&P 500"}
    rebased = (close / close.loc["2014-12-31"] * 100).rename(columns=names)
    year = rebased.loc[:"2015-12-31"]
    long = keep(weekly(rebased), rebased, ["2015-02-19", "2015-10-13", "2015-10-14"])
    out["wwr-price"] = {
        "type": "tabs",
        "title": "Share price of Walmart against the S&P 500",
        "subtitle": "Closing prices, 31 December 2014 = 100",
        "note": [
            "Both lines are set to 100 at the close of 31 December 2014. Walmart raised its starting pay on 19 February 2015 and gave its profit warning at its meeting with investors on 14 October 2015.",
            "Prices are adjusted for share splits (three for one in February 2024) and leave out dividends. The long tab shows the last close of each week, on a log scale, where equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2015", "x": list(year.index), "series": [
                {"name": n, "data": values(year[n], 1)} for n in ["Walmart", "S&P 500"]
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2015 to 2025", "x": list(long.index), "series": [
                {"name": n, "data": values(long[n], 1)} for n in ["Walmart", "S&P 500"]
            ], "format": "number", "log": True, "markers": [marks[1]]},
        ],
    }
    ret = close.pct_change().rename(columns=names)
    for d in ["2015-02-19", "2015-10-14", "2015-10-15"]:
        facts[f"{d} %"] = (ret.loc[d] * 100).round(2).to_dict()
    facts["worst WMT days"] = (ret["Walmart"].nsmallest(5) * 100).round(2).to_dict()
    for d in ["2015-02-18", "2015-10-13", "2015-10-14", "2015-11-13", "2015-12-31", "2016-12-30", "2017-12-29", "2025-12-31"]:
        facts[f"rebased {d}"] = rebased.loc[:d].iloc[-1].round(1).to_dict()
    facts["low 2015"] = [rebased["Walmart"].loc[:"2015-12-31"].idxmin(), round(float(rebased["Walmart"].loc[:"2015-12-31"].min()), 1)]
    since = close.loc["2015-10-14":] / close.loc["2015-10-13"]
    facts["back above 13 Oct 2015 close (Walmart)"] = since["WMT"][since["WMT"] >= 1].index[0]
    facts["from 13 Oct 2015 to 2025"] = (close.loc["2025-12-31"] / close.loc["2015-10-13"]).round(2).to_dict()

    # market value lost on 14 October 2015: diluted shares of the quarter to October 2015 times the change in price
    q = toolkit(["WMT"], key, "2015-01-01", "2016-03-31", quarterly=True)
    shares = q.get_income_statement().loc["Weighted Average Shares Diluted"].astype(float)
    shares.index = [str(c) for c in shares.index]
    facts["value lost 14 Oct bn"] = round(float(shares["2015Q3"] * (close.loc["2015-10-14", "WMT"] - close.loc["2015-10-13", "WMT"]) / 1e9), 1)

    # 2 and 3. Walmart's accounts per fiscal year (February to January, shown under the year in which it starts)
    s = toolkit(["WMT"], key, "2008-01-01", "2026-06-30")
    inc = s.get_income_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    fy = [str(y) for y in range(2009, 2026)]
    revenue = inc.loc["Revenue", fy]
    gross = inc.loc["Gross Profit", fy] / revenue
    costs = inc.loc["Selling, General and Administrative Expenses", fy] / revenue
    operating = inc.loc["Operating Income", fy] / revenue
    fiscal = [{"x": "2015", "label": "Pay rise"}]
    out["wwr-costs"] = {
        "type": "line",
        "title": "Walmart's gross margin and running costs",
        "subtitle": "Gross profit and operating expenses as a share of revenue, fiscal years 2009 to 2018",
        "note": [
            "Walmart's fiscal year runs from February to January and is shown under the year in which it starts: 2015 is February 2015 to January 2016, the year of the first pay rise.",
            "Running costs are operating expenses (selling, general and administrative), which hold wages, benefits and the costs of running the stores. Operating profit is gross profit less these costs.",
        ],
        "source": SOURCE,
        "x": fy[:10],
        "series": [
            {"name": "Gross margin", "data": values(gross.loc[fy[:10]])},
            {"name": "Running costs", "data": values(costs.loc[fy[:10]])},
        ],
        "format": "percent", "markers": fiscal,
    }
    out["wwr-margin"] = {
        "type": "tabs",
        "title": "Walmart's operating margin and revenue",
        "note": [
            "Walmart's fiscal year runs from February to January and is shown under the year in which it starts: 2025 is February 2025 to January 2026. Operating margin is operating profit as a share of revenue, as reported, including one-off charges.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Operating margin", "subtitle": "Operating profit as a share of revenue, fiscal years 2009 to 2025", "x": fy, "series": [
                {"name": "Operating margin", "data": values(operating)},
            ], "format": "percent", "min": 0, "area": True, "markers": fiscal},
            {"type": "bar", "label": "Revenue", "subtitle": "Revenue per fiscal year, billions of US dollars, 2009 to 2025", "x": fy, "series": [
                {"name": "Revenue", "data": values(revenue / 1e9, 1)},
            ], "format": "number"},
        ],
    }
    facts["gross %"] = (gross * 100).round(2).to_dict()
    facts["costs %"] = (costs * 100).round(2).to_dict()
    facts["operating %"] = (operating * 100).round(2).to_dict()
    facts["revenue bn"] = (revenue / 1e9).round(1).to_dict()
    facts["operating income bn"] = (inc.loc["Operating Income", fy] / 1e9).round(2).to_dict()
    facts["eps diluted (split adjusted)"] = inc.loc["EPS Diluted", fy].round(2).to_dict()
    facts["net income bn"] = (inc.loc["Net Income", fy] / 1e9).round(2).to_dict()

    # 4. Then and Now: Dollar General in 2023, 30 December 2022 = 100, and its operating margin
    d = toolkit(["DG"], key, "2018-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    dc = d.get_historical_data()["Close"][["DG", "Benchmark"]].astype(float)
    dc.index = dc.index.astype(str)
    dr = (dc.loc["2022-12-30":"2025-12-31"] / dc.loc["2022-12-30"] * 100).rename(columns={"DG": "Dollar General", "Benchmark": "S&P 500"})
    dy = dr.loc[:"2023-12-29"]
    dw = keep(weekly(dr), dr, ["2023-03-16", "2023-06-01", "2023-08-31"])
    di = toolkit(["DG"], key, "2017-01-01", "2026-06-30").get_income_statement().astype(float)
    di.columns = [str(c) for c in di.columns]
    dfy = [str(y) for y in range(2018, 2026)]
    dm = di.loc["Operating Income", dfy] / di.loc["Revenue", dfy]
    dmarks = [{"x": "2023-03-16", "label": "More store hours"}, {"x": "2023-06-01", "label": "Outlook cut"}, {"x": "2023-08-31", "label": "Second cut"}]
    out["wwr-then-now"] = {
        "type": "tabs",
        "title": "Dollar General's share price and operating margin",
        "note": [
            "The share prices are set to 100 at the close of 30 December 2022. Dollar General announced its extra store hours with its yearly results on 16 March 2023 and cut its outlook on 1 June and 31 August 2023. Prices leave out dividends; the long tab shows the last close of each week.",
            "Dollar General's fiscal year ends on the Friday nearest to 31 January and is named after the year in which it starts: fiscal 2023 ran to 2 February 2024. Operating margin is operating profit as a share of revenue.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "2023", "subtitle": "Closing prices, 30 December 2022 = 100", "x": list(dy.index), "series": [
                {"name": n, "data": values(dy[n], 1)} for n in ["Dollar General", "S&P 500"]
            ], "format": "number", "markers": dmarks},
            {"type": "line", "label": "2023 to 2025", "subtitle": "Closing prices, 30 December 2022 = 100", "x": list(dw.index), "series": [
                {"name": n, "data": values(dw[n], 1)} for n in ["Dollar General", "S&P 500"]
            ], "format": "number", "markers": [dmarks[0]]},
            {"type": "line", "label": "Operating margin", "subtitle": "Operating profit as a share of revenue, fiscal years 2018 to 2025", "x": dfy, "series": [
                {"name": "Dollar General", "data": values(dm)},
            ], "format": "percent", "min": 0, "area": True, "markers": [{"x": "2023", "label": "More store hours"}]},
        ],
    }
    dret = dc.pct_change()
    facts["DG days %"] = {x: round(float(dret.loc[x, "DG"] * 100), 2) for x in ["2023-03-16", "2023-06-01", "2023-08-31", "2023-10-13"]}
    for x in ["2023-03-15", "2023-05-31", "2023-10-12", "2023-12-29", "2024-12-31", "2025-12-31"]:
        facts[f"DG rebased {x}"] = dr.loc[:x].iloc[-1].round(1).to_dict()
    facts["DG from 31 Dec 2022 to 2023-12-29"] = round(float(dc.loc["2023-12-29", "DG"] / dc.loc[:"2022-12-30", "DG"].iloc[-1]), 3)
    facts["DG op margin %"] = (dm * 100).round(2).to_dict()
    facts["DG revenue bn"] = (di.loc["Revenue", dfy] / 1e9).round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))
