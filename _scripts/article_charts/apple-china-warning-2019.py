"""The charts of /articles/apple-china-warning-2019.

Writes assets/data/article-charts/apple-china-warning-2019.json and nothing else. Prices,
statements and revenue segments come through the Finance Toolkit and need a FinancialModelingPrep
key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/apple-china-warning-2019.py

Apple (AAPL) around its revenue warning of 2 January 2019: the share price against the S&P 500
(^GSPC) from its record close of 3 October 2018, quarterly revenue in Greater China against the
rest of the world, and iPhone against Services revenue by fiscal year. Estée Lauder (EL) after its
cut outlook of 1 November 2023 is the Then and Now.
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

SLUG = "apple-china-warning-2019"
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


def quarter_label(q: str) -> str:
    """'2018Q4' (the calendar quarter the period ends in) to 'Dec 2018'."""
    months = {"Q1": "Mar", "Q2": "Jun", "Q3": "Sep", "Q4": "Dec"}
    return f"{months[q[4:]]} {q[:4]}"


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Apple against the S&P 500, record close of 3 October 2018 = 100
    p = toolkit(["AAPL"], key, "2018-06-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["AAPL", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2018-07-02":"2025-12-31"].dropna()
    rebased = close / close.loc["2018-10-03"] * 100
    rebased.columns = ["Apple", "S&P 500"]
    short = rebased.loc[:"2019-12-31"]
    long = weekly(rebased)
    for day in ["2018-10-03", "2019-01-03"]:
        if day not in long.index:
            long = pd.concat([long, rebased.loc[[day]]]).sort_index()
    marks = [
        {"x": "2018-10-03", "label": "Record"},
        {"x": "2018-11-02", "label": "Results"},
        {"x": "2019-01-03", "label": "Warning"},
    ]
    out["acw-price"] = {
        "type": "tabs",
        "title": "Share price of Apple against the S&P 500",
        "subtitle": "Closing prices, 3 October 2018 = 100",
        "note": [
            "Each line is set to 100 at its close on 3 October 2018, Apple's record close before the warning. Prices are adjusted for share splits and leave out dividends.",
            "Apple sent its letter after the market closed on 2 January 2019, so the fall shows on 3 January. The long tab shows the last close of each week, on a log scale, where equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2019", "x": list(short.index), "series": [
                {"name": "Apple", "data": values(short["Apple"], 1)},
                {"name": "S&P 500", "data": values(short["S&P 500"], 1)},
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2018 to 2025", "x": list(long.index), "series": [
                {"name": "Apple", "data": values(long["Apple"], 1)},
                {"name": "S&P 500", "data": values(long["S&P 500"], 1)},
            ], "format": "number", "log": True, "markers": [marks[2]]},
        ],
    }
    ret = close.pct_change()
    facts["3 Jan 2019 change %"] = (ret.loc["2019-01-03"] * 100).round(2).to_dict()
    facts["2 Nov 2018 change %"] = (ret.loc["2018-11-02"] * 100).round(2).to_dict()
    facts["record to low"] = [close["AAPL"].loc[:"2019-06-30"].idxmax(), close["AAPL"].loc["2018-10-03":"2019-06-30"].idxmin(), round(float(close["AAPL"].loc["2019-01-03"] / close["AAPL"].loc["2018-10-03"] * 100 - 100), 1)]
    facts["s&p 3 Oct 2018 to 3 Jan 2019 %"] = round(float(close["Benchmark"].loc["2019-01-03"] / close["Benchmark"].loc["2018-10-03"] * 100 - 100), 1)
    after = close["AAPL"].loc["2019-01-03":]
    facts["first close above record"] = after[after > close["AAPL"].loc["2018-10-03"]].index[0]
    for d in ["2018-12-31", "2019-12-31", "2020-12-31", "2025-12-31"]:
        i = rebased.loc[:d].index[-1]
        facts[f"rebased {d}"] = rebased.loc[i].round(1).to_dict()
    facts["2019 calendar return %"] = round(float(close["AAPL"].loc["2019-12-31"] / close["AAPL"].loc["2018-12-31"] * 100 - 100), 1)

    # 2. Quarterly revenue in Greater China against the rest of the world, change on a year earlier
    q = toolkit(["AAPL"], key, "2016-01-01", "2025-12-31", quarterly=True)
    geo = q.get_revenue_geographic_segmentation().astype(float)
    geo.columns = [str(c) for c in geo.columns]
    qi = q.get_income_statement().astype(float)
    qi.columns = [str(c) for c in qi.columns]
    china = geo.loc["Greater China"]
    total = qi.loc["Revenue"].reindex(china.index)
    rest = total - china
    yoy = pd.DataFrame({"Greater China": china / china.shift(4) - 1, "Rest of the world": rest / rest.shift(4) - 1})
    quarters = [c for c in yoy.index if "2017Q1" <= c <= "2019Q4"]
    labels = [quarter_label(c) for c in quarters]

    a = toolkit(["AAPL"], key, "2014-01-01", "2025-12-31")
    ygeo = a.get_revenue_geographic_segmentation().astype(float)
    ygeo.columns = [str(c) for c in ygeo.columns]
    fy = [str(y) for y in range(2015, 2026)]
    out["acw-china"] = {
        "type": "tabs",
        "title": "Apple's revenue in Greater China and the rest of the world",
        "note": [
            "Quarters are named by the month they end in: Dec 2018 is the quarter to 29 December 2018, Apple's first quarter of its 2019 fiscal year and the one the warning was about. Greater China is mainland China, Hong Kong and Taiwan; the rest of the world is Apple's total revenue minus Greater China.",
            "Apple's fiscal year ends in late September: 2019 runs from 30 September 2018 to 28 September 2019.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "By quarter, 2017 to 2019", "subtitle": "Quarterly revenue, change on the same quarter a year earlier, 2017 to 2019", "x": labels, "series": [
                {"name": "Greater China", "data": values(yoy["Greater China"].loc[quarters])},
                {"name": "Rest of the world", "data": values(yoy["Rest of the world"].loc[quarters])},
            ], "format": "percent", "markers": [{"x": "Dec 2018", "label": "Warning"}]},
            {"type": "bar", "label": "Greater China by fiscal year, 2015 to 2025", "subtitle": "Revenue in Greater China per fiscal year, billions of US dollars, 2015 to 2025", "x": fy, "series": [
                {"name": "Greater China", "data": values(ygeo.loc["Greater China", fy] / 1e9, 1)},
            ], "format": "number"},
        ],
    }
    facts["yoy % by quarter"] = (yoy.loc[quarters] * 100).round(1).to_dict()
    facts["dec 2018 quarter bn"] = {"total": total["2018Q4"] / 1e9, "china": china["2018Q4"] / 1e9, "rest": rest["2018Q4"] / 1e9, "total yr before": total["2017Q4"] / 1e9, "china yr before": china["2017Q4"] / 1e9, "rest yr before": rest["2017Q4"] / 1e9}
    facts["china change dec 2018 bn"] = round(float((china["2018Q4"] - china["2017Q4"]) / 1e9), 2)
    facts["total change dec 2018 bn"] = round(float((total["2018Q4"] - total["2017Q4"]) / 1e9), 2)
    facts["china fy bn"] = (ygeo.loc["Greater China", fy] / 1e9).round(1).to_dict()
    facts["china fy share %"] = (ygeo.loc["Greater China", fy] / ygeo.loc[:, fy].sum() * 100).round(1).to_dict()

    # 3. iPhone against Services, revenue per fiscal year
    prod = a.get_revenue_product_segmentation().astype(float)
    prod.columns = [str(c) for c in prod.columns]
    short_fy = [str(y) for y in range(2015, 2020)]
    mix = pd.DataFrame({"iPhone": prod.loc["iPhone", fy] / 1e9, "Services": prod.loc["Service", fy] / 1e9})
    out["acw-mix"] = {
        "type": "tabs",
        "title": "Apple's revenue from the iPhone and from services",
        "subtitle": "Revenue per fiscal year, billions of US dollars",
        "note": [
            "Apple's fiscal year ends in late September: 2019 runs from 30 September 2018 to 28 September 2019 and includes the quarter of the warning.",
            "From fiscal 2019 Apple counts part of the price of a device as services revenue, for services such as Maps and Siri that come with it, and in its 2019 annual report it restated 2018 that way: Services $39.7 billion and iPhone $164.9 billion instead of the $37.2 billion and $166.7 billion shown here. On that basis services grew 16% in fiscal 2019 and iPhone revenue fell 14%. The years before 2018 are as first reported.",
            "Services are the App Store, iCloud, Apple Music, AppleCare, Apple Pay, licensing and advertising, including the payments Google makes to be the default search engine.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2015 to 2019", "x": short_fy, "series": [
                {"name": "iPhone", "data": values(mix["iPhone"].loc[short_fy], 1)},
                {"name": "Services", "data": values(mix["Services"].loc[short_fy], 1)},
            ], "format": "number", "min": 0, "markers": [{"x": "2019", "label": "Warning"}]},
            {"type": "line", "label": "2015 to 2025", "x": fy, "series": [
                {"name": "iPhone", "data": values(mix["iPhone"], 1)},
                {"name": "Services", "data": values(mix["Services"], 1)},
            ], "format": "number", "min": 0, "markers": [{"x": "2019", "label": "Warning"}]},
        ],
    }
    ai = a.get_income_statement().astype(float)
    ai.columns = [str(c) for c in ai.columns]
    facts["mix bn"] = mix.round(1).to_dict()
    facts["services share %"] = (prod.loc["Service", fy] / ai.loc["Revenue", fy] * 100).round(1).to_dict()
    facts["iphone share %"] = (prod.loc["iPhone", fy] / ai.loc["Revenue", fy] * 100).round(1).to_dict()
    facts["revenue fy bn"] = (ai.loc["Revenue", fy] / 1e9).round(1).to_dict()
    facts["gross margin fy %"] = (ai.loc["Gross Profit", fy] / ai.loc["Revenue", fy] * 100).round(1).to_dict()
    facts["net income fy bn"] = (ai.loc["Net Income", fy] / 1e9).round(1).to_dict()
    facts["iphone fy2019 change %"] = round(float(prod.loc["iPhone", "2019"] / prod.loc["iPhone", "2018"] * 100 - 100), 1)
    facts["services fy2019 change %"] = round(float(prod.loc["Service", "2019"] / prod.loc["Service", "2018"] * 100 - 100), 1)
    facts["services dec 2018 quarter bn"] = None
    try:
        qprod = q.get_revenue_product_segmentation().astype(float)
        qprod.columns = [str(c) for c in qprod.columns]
        facts["services dec 2018 quarter bn"] = round(float(qprod.loc["Service", "2018Q4"] / 1e9), 2)
        facts["iphone dec 2018 quarter bn"] = round(float(qprod.loc["iPhone", "2018Q4"] / 1e9), 2)
    except Exception as error:  # quarterly segments are not always available
        facts["quarterly segments"] = str(error)

    # 4. Then and Now: Estée Lauder after it cut its outlook on 1 November 2023
    e = toolkit(["EL"], key, "2019-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    eh = e.get_historical_data()["Close"][["EL", "Benchmark"]].astype(float)
    eh.index = eh.index.astype(str)
    eh = eh.loc["2023-01-03":"2025-12-31"].dropna()
    er = eh / eh.loc["2023-10-31"] * 100
    er.columns = ["Estée Lauder", "S&P 500"]
    ew = weekly(er)
    for day in ["2023-10-31", "2023-11-01"]:
        if day not in ew.index:
            ew = pd.concat([ew, er.loc[[day]]]).sort_index()
    ei = e.get_income_statement().astype(float)
    ei.columns = [str(c) for c in ei.columns]
    eyears = [str(y) for y in range(2019, 2026)]
    out["acw-then-now"] = {
        "type": "tabs",
        "title": "Share price and operating profit of Estée Lauder",
        "note": [
            "The share prices are set to 100 at their close on 31 October 2023, the day before Estée Lauder cut its outlook, and show the last close of each week to 31 December 2025, adjusted for splits and without dividends.",
            "Estée Lauder's fiscal year ends on 30 June: 2025 is the year to 30 June 2025. Operating profit is after the write-downs of brands and the restructuring costs it booked in those years.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price, 2023 to 2025", "subtitle": "Weekly closes against the S&P 500, 31 October 2023 = 100", "x": list(ew.index), "series": [
                {"name": "Estée Lauder", "data": values(ew["Estée Lauder"], 1)},
                {"name": "S&P 500", "data": values(ew["S&P 500"], 1)},
            ], "format": "number", "markers": [{"x": "2023-11-01", "label": "Warning"}]},
            {"type": "bar", "label": "Operating profit, fiscal 2019 to 2025", "subtitle": "Operating profit per fiscal year to 30 June, billions of US dollars", "x": eyears, "series": [
                {"name": "Operating profit", "data": values(ei.loc["Operating Income", eyears] / 1e9, 2)},
            ], "format": "number"},
        ],
    }
    facts["EL 1 Nov 2023 %"] = round(float(eh["EL"].loc["2023-11-01"] / eh["EL"].loc["2023-10-31"] * 100 - 100), 1)
    facts["EL rebased 2025-12-31"] = er.iloc[-1].round(1).to_dict()
    facts["EL low"] = [er["Estée Lauder"].idxmin(), round(float(er["Estée Lauder"].min()), 1)]
    facts["EL op bn"] = (ei.loc["Operating Income", eyears] / 1e9).round(2).to_dict()
    facts["EL revenue bn"] = (ei.loc["Revenue", eyears] / 1e9).round(2).to_dict()
    eg = e.get_revenue_geographic_segmentation().astype(float)
    eg.columns = [str(c) for c in eg.columns]
    facts["EL geo bn"] = (eg / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))
