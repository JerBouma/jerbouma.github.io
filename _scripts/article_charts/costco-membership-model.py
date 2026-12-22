"""The charts of /articles/costco-membership-model.

Writes assets/data/article-charts/costco-membership-model.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/costco-membership-model.py

Costco (COST) and its membership model: gross margin and running costs against Walmart (WMT)
for fiscal 1994 to 2025, membership fees against operating profit for fiscal 2019 to 2025 and
the share price against Walmart and the S&P 500 (^GSPC) from 1994 to 2020 and to 2025. BJ's
Wholesale Club (BJ) after its listing of 28 June 2018 is the Then and Now.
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

SLUG = "costco-membership-model"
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


def segment(frame: pd.DataFrame, name: str) -> pd.Series:
    row = frame.loc[name].astype(float)
    row.index = [str(c) for c in row.index]
    return row


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Gross margin and running costs of Costco and Walmart, fiscal years 1994 to 2025
    s = toolkit(["COST", "WMT"], key, "1990-01-01", "2026-06-30")
    inc = s.get_income_statement().astype(float)
    fy = [str(y) for y in range(1994, 2026)]
    margins = {}
    for ticker, name in [("COST", "Costco"), ("WMT", "Walmart")]:
        c = inc.loc[ticker]
        c.columns = [str(x) for x in c.columns]
        revenue = c.loc["Revenue", fy]
        margins[name] = {
            "revenue": revenue,
            "gross": c.loc["Gross Profit", fy] / revenue,
            "costs": c.loc["Selling, General and Administrative Expenses", fy] / revenue,
            "operating": c.loc["Operating Income", fy] / revenue,
            "operating income": c.loc["Operating Income", fy],
        }
    out["cmm-margins"] = {
        "type": "tabs",
        "title": "Gross margin and running costs of Costco and Walmart",
        "note": [
            "Fiscal years. Costco's year ends on the Sunday nearest to 31 August and carries the name of the calendar year in which it ends; Walmart's runs from February to January and is shown under the year in which it starts. Costco's revenue and gross profit include its membership fees.",
            "Running costs are selling, general and administrative expenses: wages, benefits, rent and the other costs of the warehouses or stores and the head office. Costco's figures start with fiscal 1994, the first full year after the merger with the Price Company.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Gross margin", "subtitle": "Gross profit as a share of revenue, fiscal years 1994 to 2025", "x": fy, "series": [
                {"name": n, "data": values(margins[n]["gross"])} for n in ["Costco", "Walmart"]
            ], "format": "percent", "min": 0},
            {"type": "line", "label": "Running costs", "subtitle": "Operating expenses as a share of revenue, fiscal years 1994 to 2025", "x": fy, "series": [
                {"name": n, "data": values(margins[n]["costs"])} for n in ["Costco", "Walmart"]
            ], "format": "percent", "min": 0},
            {"type": "line", "label": "Operating margin", "subtitle": "Operating profit as a share of revenue, fiscal years 1994 to 2025", "x": fy, "series": [
                {"name": n, "data": values(margins[n]["operating"])} for n in ["Costco", "Walmart"]
            ], "format": "percent", "min": 0},
        ],
    }
    for n in ["Costco", "Walmart"]:
        for m in ["gross", "costs", "operating"]:
            facts[f"{n} {m} %"] = (margins[n][m] * 100).round(2).to_dict()
        facts[f"{n} revenue bn"] = (margins[n]["revenue"] / 1e9).round(1).to_dict()
    for period in [("1996", "2005"), ("2006", "2015"), ("2016", "2025"), ("1996", "2025")]:
        facts[f"avg {period}"] = {n: {m: round(float(margins[n][m].loc[period[0]:period[1]].mean() * 100), 2) for m in ["gross", "costs", "operating"]} for n in ["Costco", "Walmart"]}

    # 2. Membership fees against operating profit, fiscal years 2019 to 2025
    seg = s.get_revenue_product_segmentation()
    seg = seg.loc["COST"] if isinstance(seg.index, pd.MultiIndex) else seg
    fees = segment(seg, "Membership")
    sfy = [str(y) for y in range(2019, 2026)]
    fees = fees.loc[sfy]
    operating_income = margins["Costco"]["operating income"].loc[sfy]
    share = fees / operating_income
    goods_margin = (inc.loc["COST"].rename(columns=str).loc["Gross Profit", sfy] - fees) / (margins["Costco"]["revenue"].loc[sfy] - fees)
    out["cmm-fees"] = {
        "type": "tabs",
        "title": "Costco's membership fees and operating profit",
        "note": [
            "Fiscal years ending on the Sunday nearest to 31 August. Membership fees are the fees for the yearly cards, booked over the year of the membership. Operating profit is as reported, after all running costs.",
            "The split of revenue that shows membership fees starts with fiscal 2019 in this data. Costco raised its fees in the United States and Canada in 2017 and on 1 September 2024.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Billions of dollars", "subtitle": "Membership fees and operating profit, billions of US dollars, fiscal years 2019 to 2025", "x": sfy, "series": [
                {"name": "Membership fees", "data": values(fees / 1e9, 2)},
                {"name": "Operating profit", "data": values(operating_income / 1e9, 2)},
            ], "format": "number"},
            {"type": "line", "label": "Fees as a share of profit", "subtitle": "Membership fees as a share of operating profit, fiscal years 2019 to 2025", "x": sfy, "series": [
                {"name": "Fees / operating profit", "data": values(share)},
            ], "format": "percent", "min": 0, "area": True},
        ],
    }
    facts["fees bn"] = (fees / 1e9).round(3).to_dict()
    facts["operating income bn"] = (operating_income / 1e9).round(2).to_dict()
    facts["fees / operating %"] = (share * 100).round(1).to_dict()
    facts["fees / revenue %"] = (fees / margins["Costco"]["revenue"].loc[sfy] * 100).round(2).to_dict()
    facts["goods margin ex fees %"] = (goods_margin * 100).round(2).to_dict()
    facts["operating ex fees %"] = ((operating_income - fees) / (margins["Costco"]["revenue"].loc[sfy] - fees) * 100).round(2).to_dict()

    # 3. Share price of Costco, Walmart and the S&P 500, 31 December 1993 = 100
    p = toolkit(["COST", "WMT"], key, "1993-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["1993-12-31":"2025-12-31"]
    names = {"COST": "Costco", "WMT": "Walmart", "Benchmark": "S&P 500"}
    rebased = (close / close.loc["1993-12-31"] * 100).rename(columns=names)
    marks = [{"x": "2004-03-03", "label": "March 2004 results"}]
    w = keep(weekly(rebased), rebased, ["2004-03-03"])
    to2020 = w.loc[:"2020-12-31"]
    out["cmm-price"] = {
        "type": "tabs",
        "title": "Share price of Costco against Walmart and the S&P 500",
        "subtitle": "Closing prices, 31 December 1993 = 100, log scale",
        "note": [
            "All three lines are set to 100 at the close of 31 December 1993, the last trading day before Costco's first full year after the merger with the Price Company. The charts show the last close of each week on a log scale, where equal distances are equal percentage changes.",
            "Prices are adjusted for share splits and leave out dividends, including Costco's special dividends of 2012, 2015, 2020 and 2024. The S&P 500 is a price index.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1994 to 2020", "x": list(to2020.index), "series": [
                {"name": n, "data": values(to2020[n], 1)} for n in ["Costco", "Walmart", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks},
            {"type": "line", "label": "1994 to 2025", "x": list(w.index), "series": [
                {"name": n, "data": values(w[n], 1)} for n in ["Costco", "Walmart", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks},
        ],
    }
    for d in ["2003-12-31", "2004-03-02", "2004-03-03", "2004-12-31", "2007-12-31", "2009-03-09", "2020-12-31", "2025-12-31"]:
        facts[f"rebased {d}"] = rebased.loc[:d].iloc[-1].round(1).to_dict()
    ret = close.pct_change().rename(columns=names)
    facts["2004-03-03 %"] = (ret.loc["2004-03-03"] * 100).round(2).to_dict()
    facts["2004 to 2025 x"] = (close.loc["2025-12-31"] / close.loc["2003-12-31"]).round(2).to_dict()
    facts["2004-03-02 to 2025 x"] = (close.loc["2025-12-31"] / close.loc["2004-03-02"]).round(2).to_dict()
    facts["COST close 2025-12-31"] = round(float(close.loc["2025-12-31", "COST"]), 2)

    # 4. Then and Now: BJ's Wholesale Club from its listing, membership fees and operating profit
    b = toolkit(["BJ"], key, "2018-06-28", "2025-12-31", benchmark_ticker="^GSPC")
    bc = b.get_historical_data()["Close"][["BJ", "Benchmark"]].astype(float)
    bc.index = bc.index.astype(str)
    bc = bc.loc["2018-06-28":"2025-12-31"]
    br = (bc / bc.iloc[0] * 100).rename(columns={"BJ": "BJ's", "Benchmark": "S&P 500"})
    bw = keep(weekly(br), br, [br.index[0]])
    bs = toolkit(["BJ"], key, "2017-01-01", "2026-06-30")
    bi = bs.get_income_statement().astype(float)
    bi.columns = [str(c) for c in bi.columns]
    bseg = bs.get_revenue_product_segmentation()
    bseg = bseg.loc["BJ"] if isinstance(bseg.index, pd.MultiIndex) else bseg
    bfy = [str(y) for y in range(2018, 2026)]
    bfees = segment(bseg, "Membership").loc[bfy]
    bop = bi.loc["Operating Income", bfy]
    out["cmm-then-now"] = {
        "type": "tabs",
        "title": "BJ's Wholesale Club: membership fees, operating profit and share price",
        "note": [
            "BJ's fiscal year ends on the Saturday nearest to 31 January and is shown under the year in which it starts: 2025 is the year to January 2026. Membership fees are the fees for the yearly cards; operating profit is as reported.",
            "BJ's listed on the New York Stock Exchange on 28 June 2018. The share prices are set to 100 at the close of that first day and leave out dividends; the chart shows the last close of each week.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "bar", "label": "Fees and profit", "subtitle": "Membership fees and operating profit, billions of US dollars, fiscal years 2018 to 2025", "x": bfy, "series": [
                {"name": "Membership fees", "data": values(bfees / 1e9, 3)},
                {"name": "Operating profit", "data": values(bop / 1e9, 3)},
            ], "format": "number"},
            {"type": "line", "label": "Share price", "subtitle": "Closing prices, 28 June 2018 = 100", "x": list(bw.index), "series": [
                {"name": n, "data": values(bw[n], 1)} for n in ["BJ's", "S&P 500"]
            ], "format": "number"},
        ],
    }
    facts["BJ fees bn"] = (bfees / 1e9).round(3).to_dict()
    facts["BJ operating bn"] = (bop / 1e9).round(3).to_dict()
    facts["BJ fees / operating %"] = (bfees / bop * 100).round(1).to_dict()
    facts["BJ operating margin %"] = (bop / bi.loc["Revenue", bfy] * 100).round(2).to_dict()
    facts["BJ gross margin %"] = (bi.loc["Gross Profit", bfy] / bi.loc["Revenue", bfy] * 100).round(2).to_dict()
    facts["BJ first close"] = [bc.index[0], round(float(bc.iloc[0]["BJ"]), 2)]
    for d in ["2019-12-31", "2020-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        facts[f"BJ rebased {d}"] = br.loc[:d].iloc[-1].round(1).to_dict()
    facts["BJ max"] = [br["BJ's"].idxmax(), round(float(br["BJ's"].max()), 1)]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))
