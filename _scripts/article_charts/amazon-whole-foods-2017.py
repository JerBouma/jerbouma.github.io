"""The charts of /articles/amazon-whole-foods-2017.

Writes assets/data/article-charts/amazon-whole-foods-2017.json and nothing else. Prices,
statements and revenue segments come through the Finance Toolkit and need a FinancialModelingPrep
key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/amazon-whole-foods-2017.py

Amazon (AMZN) buying Whole Foods Market, announced on 16 June 2017: the shares of Amazon, Kroger
(KR) and Costco (COST) around the announcement and to 2025 against the S&P 500 (^GSPC), Amazon's
revenue from physical stores, and Kroger's and Costco's revenue and operating margin. CVS and
Walgreens (WBA) after Amazon bought PillPack on 28 June 2018 are the Then and Now.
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

SLUG = "amazon-whole-foods-2017"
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

    # 1. Amazon, Kroger and Costco around the deal, 15 June 2017 = 100
    p = toolkit(["AMZN", "KR", "COST", "WMT", "TGT"], key, "2017-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2017-01-03":"2025-12-31"]
    names = {"AMZN": "Amazon", "KR": "Kroger", "COST": "Costco", "WMT": "Walmart", "TGT": "Target", "Benchmark": "S&P 500"}
    rebased = (close / close.loc["2017-06-15"] * 100).rename(columns=names)
    short = rebased.loc["2017-06-01":"2017-09-29"]
    long = keep(weekly(rebased.loc["2017-06-01":]), rebased, ["2017-06-15", "2017-06-16"])
    marks = [{"x": "2017-06-16", "label": "Deal"}, {"x": "2017-08-24", "label": "Price cuts"}]
    out["wfm-day"] = {
        "type": "tabs",
        "title": "Share prices of Amazon, Kroger and Costco",
        "subtitle": "Closing prices, 15 June 2017 = 100",
        "note": [
            "Each line is set to 100 at its close on 15 June 2017, the day before Amazon announced the deal. Kroger had cut its profit forecast that morning and closed 19% lower, which is why its line starts above 100.",
            "On 24 August 2017 Amazon said the deal would close four days later and that Whole Foods would cut prices from that day. Prices are adjusted for share splits and leave out dividends; the long tab shows the last close of each week, on a log scale, where equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "June to September 2017", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in ["Amazon", "Kroger", "Costco"]
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2017 to 2025", "x": list(long.index), "series": [
                {"name": n, "data": values(long[n], 1)} for n in ["Amazon", "Kroger", "Costco", "S&P 500"]
            ], "format": "number", "log": True, "markers": [marks[0]]},
        ],
    }
    ret = close.pct_change().rename(columns=names)
    facts["15 Jun 2017 %"] = (ret.loc["2017-06-15"] * 100).round(2).to_dict()
    facts["16 Jun 2017 %"] = (ret.loc["2017-06-16"] * 100).round(2).to_dict()
    facts["24 Aug 2017 %"] = (ret.loc["2017-08-24"] * 100).round(2).to_dict()
    for d in ["2017-08-23", "2017-09-29", "2017-12-29", "2025-12-31"]:
        facts[f"rebased {d}"] = rebased.loc[:d].iloc[-1].round(1).to_dict()

    # market value moved on 16 June 2017: diluted shares of the quarter to June 2017 times the change in price
    q = toolkit(["AMZN", "KR", "COST", "WMT", "TGT"], key, "2016-01-01", "2018-12-31", quarterly=True)
    qi = q.get_income_statement()
    moved = {}
    for t in ["AMZN", "KR", "COST", "WMT", "TGT"]:
        x = qi.loc[t].astype(float)
        x.columns = [str(c) for c in x.columns]
        shares = x.loc["Weighted Average Shares Diluted", "2017Q2"]
        moved[t] = round(float(shares * (close.loc["2017-06-16", t] - close.loc["2017-06-15", t]) / 1e9), 1)
    facts["value moved 16 Jun bn"] = moved
    base14 = close / close.loc["2017-06-14"] * 100
    facts["14 Jun base 2025-12-31"] = base14.iloc[-1].round(1).to_dict()
    facts["14 Jun base 2017-09-29"] = base14.loc["2017-09-29"].round(1).to_dict()
    facts["14 Jun base low"] = {t: [base14[t].loc["2017-06-14":"2017-12-31"].idxmin(), round(float(base14[t].loc["2017-06-14":"2017-12-31"].min()), 1)] for t in ["KR", "COST"]}

    # 2. Amazon's revenue from physical stores
    a = toolkit(["AMZN"], key, "2014-01-01", "2025-12-31")
    prod = a.get_revenue_product_segmentation().astype(float)
    prod.columns = [str(c) for c in prod.columns]
    ai = a.get_income_statement().astype(float)
    ai.columns = [str(c) for c in ai.columns]
    years = [str(y) for y in range(2017, 2026)]
    stores = prod.loc["Physical Stores", years] / 1e9
    share = prod.loc["Physical Stores", years] / ai.loc["Revenue", years]
    out["wfm-stores"] = {
        "type": "tabs",
        "title": "Amazon's revenue from physical stores",
        "note": [
            "Physical stores are Amazon's sales of goods in its own shops, almost all of them Whole Foods Market; orders placed online and picked up or delivered from a store count as online sales. 2017 holds only the four months after the deal closed on 28 August 2017.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Revenue, 2017 to 2025", "subtitle": "Revenue from physical stores per year, billions of US dollars, 2017 to 2025", "x": years, "series": [
                {"name": "Physical stores", "data": values(stores, 1)},
            ], "format": "number"},
            {"type": "line", "label": "Share of Amazon's revenue, 2018 to 2025", "subtitle": "Revenue from physical stores as a share of Amazon's revenue, 2018 to 2025", "x": years[1:], "series": [
                {"name": "Physical stores", "data": values(share.loc[years[1:]])},
            ], "format": "percent", "min": 0, "area": True},
        ],
    }
    facts["physical stores bn"] = stores.round(2).to_dict()
    facts["physical stores share %"] = (share * 100).round(1).to_dict()
    facts["amazon revenue bn"] = (ai.loc["Revenue", years] / 1e9).round(1).to_dict()
    facts["online stores bn"] = (prod.loc["Online Stores", years] / 1e9).round(1).to_dict()

    # 3. Kroger and Costco: revenue and operating margin per fiscal year
    g = toolkit(["KR", "COST"], key, "2012-01-01", "2025-12-31")
    gi = g.get_income_statement()
    fy = [str(y) for y in range(2013, 2025)]
    margin, revenue = {}, {}
    for t, n in [("KR", "Kroger"), ("COST", "Costco")]:
        x = gi.loc[t].astype(float)
        x.columns = [str(c) for c in x.columns]
        margin[n] = x.loc["Operating Income", fy] / x.loc["Revenue", fy]
        revenue[n] = x.loc["Revenue", fy] / 1e9
    out["wfm-grocers"] = {
        "type": "tabs",
        "title": "Operating margin and revenue of Kroger and Costco",
        "note": [
            "The years are fiscal years named by the calendar year in which most of their months fall: Kroger's 2017 ran to 3 February 2018, Costco's to 3 September 2017. Operating margin is operating profit as a share of revenue, as reported, including one-off charges.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Operating margin", "subtitle": "Operating profit as a share of revenue, fiscal years 2013 to 2024", "x": fy, "series": [
                {"name": n, "data": values(margin[n])} for n in ["Kroger", "Costco"]
            ], "format": "percent", "min": 0, "markers": [{"x": "2017", "label": "Deal"}]},
            {"type": "bar", "label": "Revenue", "subtitle": "Revenue per fiscal year, billions of US dollars, 2013 to 2024", "x": fy, "series": [
                {"name": n, "data": values(revenue[n], 1)} for n in ["Kroger", "Costco"]
            ], "format": "number"},
        ],
    }
    facts["op margin %"] = {n: (margin[n] * 100).round(2).to_dict() for n in margin}
    facts["revenue bn"] = {n: revenue[n].round(1).to_dict() for n in revenue}

    # 4. Then and Now: CVS and Walgreens after Amazon bought PillPack on 28 June 2018
    e = toolkit(["CVS", "WBA"], key, "2018-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    ec = e.get_historical_data()["Close"][["CVS", "WBA", "Benchmark"]].astype(float)
    ec.index = ec.index.astype(str)
    ec = ec.loc["2018-06-01":"2025-12-31"]
    er = (ec / ec.loc["2018-06-27"] * 100).rename(columns={"WBA": "Walgreens", "Benchmark": "S&P 500"})
    es = er.loc["2018-06-01":"2018-07-31"]
    ew = keep(weekly(er), er, ["2018-06-27", "2018-06-28"])
    out["wfm-then-now"] = {
        "type": "tabs",
        "title": "Share prices of CVS and Walgreens",
        "subtitle": "Closing prices, 27 June 2018 = 100",
        "note": [
            "Each line is set to 100 at its close on 27 June 2018, the day before Amazon said it would buy PillPack. Walgreens was taken private on 28 August 2025, so its line ends there. Prices are adjusted for share splits and leave out dividends.",
            "The long tab shows the last close of each week to 31 December 2025, on a log scale, where equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "June and July 2018", "x": list(es.index), "series": [
                {"name": n, "data": values(es[n], 1)} for n in ["CVS", "Walgreens", "S&P 500"]
            ], "format": "number", "markers": [{"x": "2018-06-28", "label": "PillPack"}]},
            {"type": "line", "label": "2018 to 2025", "x": list(ew.index), "series": [
                {"name": n, "data": values(ew[n], 1)} for n in ["CVS", "Walgreens", "S&P 500"]
            ], "format": "number", "log": True, "markers": [{"x": "2018-06-28", "label": "PillPack"}]},
        ],
    }
    facts["28 Jun 2018 %"] = (ec.pct_change().loc["2018-06-28"] * 100).round(2).to_dict()
    facts["then-now last"] = {c: [er[c].dropna().index[-1], round(float(er[c].dropna().iloc[-1]), 1)] for c in er.columns}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))
