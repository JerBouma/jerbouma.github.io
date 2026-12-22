"""The charts of /articles/foxconn-apple-supply-chain.

Writes assets/data/article-charts/foxconn-apple-supply-chain.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/foxconn-apple-supply-chain.py

Hon Hai Precision Industry (2317.TW, Foxconn) in Taiwan dollars against Apple (AAPL) in US
dollars: Hon Hai's revenue and operating profit (2007 = 100), the operating and gross margins of
both, and the share prices of both against the TAIEX (^TWII) from the day the iPhone went on sale.
Quanta Computer (2382.TW) against Nvidia (NVDA) during the AI server boom is the Then and Now.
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

SLUG = "foxconn-apple-supply-chain"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts of Hon Hai (years to 31 December) and Apple (years to late September)
    s = toolkit(["2317.TW", "AAPL"], key, "2002-01-01", "2025-12-31")
    income = s.get_income_statement()
    hh = income.loc["2317.TW"].T.astype(float)
    ap = income.loc["AAPL"].T.astype(float)
    hh.index = [str(i) for i in hh.index]
    ap.index = [str(i) for i in ap.index]

    # 1. Hon Hai's revenue and operating profit, 2007 = 100, 2003 to 2020
    years = [str(y) for y in range(2003, 2021)]
    growth = pd.DataFrame({
        "Revenue": hh["Revenue"].loc[years] / hh.loc["2007", "Revenue"] * 100,
        "Operating profit": hh["Operating Income"].loc[years] / hh.loc["2007", "Operating Income"] * 100,
    })
    out["fox-growth"] = {
        "type": "line",
        "title": "Revenue and operating profit of Foxconn",
        "subtitle": "Yearly, in Taiwan dollars, 2007 = 100, 2003 to 2020",
        "note": [
            "Hon Hai Precision Industry is the listed parent of the Foxconn group. Its year ends on 31 December, and its accounts include the companies it controls, such as Sharp from August 2016.",
            "Operating profit is revenue minus the cost of the goods sold and the running costs, before interest and tax. Revenue was 1.7 trillion Taiwan dollars in 2007 and 5.4 trillion in 2020; operating profit 94 billion and 111 billion.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Revenue", "data": values(growth["Revenue"], 1)},
            {"name": "Operating profit", "data": values(growth["Operating profit"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2007", "label": "iPhone"}, {"x": "2010", "label": "Wage rises"}],
    }
    facts["hh revenue bn"] = (hh["Revenue"].loc["2003":"2025"] / 1e9).round(0).to_dict()
    facts["hh op bn"] = (hh["Operating Income"].loc["2003":"2025"] / 1e9).round(1).to_dict()
    facts["hh net bn"] = (hh["Net Income"].loc["2003":"2025"] / 1e9).round(1).to_dict()
    facts["growth 2007=100"] = growth.round(0).to_dict()
    facts["hh revenue 2020/2007 x"] = round(float(hh.loc["2020", "Revenue"] / hh.loc["2007", "Revenue"]), 2)
    facts["hh net 2020/2007 x"] = round(float(hh.loc["2020", "Net Income"] / hh.loc["2007", "Net Income"]), 2)
    facts["2008 base: revenue x, op x to 2020"] = [round(float(hh.loc["2020", "Revenue"] / hh.loc["2008", "Revenue"]), 2), round(float(hh.loc["2020", "Operating Income"] / hh.loc["2008", "Operating Income"]), 2)]
    facts["hh revenue 2025/2007 x"] = round(float(hh.loc["2025", "Revenue"] / hh.loc["2007", "Revenue"]), 2)

    # 2. operating and gross margins of Hon Hai and Apple, 2003 to 2020 and 2003 to 2025
    long_years = [str(y) for y in range(2003, 2026)]
    op = pd.DataFrame({"Apple": ap["Operating Income"] / ap["Revenue"], "Foxconn": hh["Operating Income"] / hh["Revenue"]}).loc[long_years]
    gross = pd.DataFrame({"Apple": ap["Gross Profit"] / ap["Revenue"], "Foxconn": hh["Gross Profit"] / hh["Revenue"]}).loc[long_years]
    marks = [{"x": "2007", "label": "iPhone"}, {"x": "2010", "label": "Wage rises"}]
    out["fox-margins"] = {
        "type": "tabs",
        "title": "Margins of Apple and Foxconn",
        "subtitle": "Profit as a share of revenue, yearly",
        "note": [
            "The operating margin is operating profit, before interest and tax, divided by revenue; the gross margin is revenue minus the cost of the goods sold, divided by revenue. Both companies report in their own currency, which doesn't affect a ratio.",
            "Apple's year ends in late September and Hon Hai's on 31 December, so Apple's 2007 runs to 29 September 2007 and includes only the first three months of iPhone sales.",
            "Hon Hai makes products for many brands besides Apple, so its margins are those of its whole business, not of the iPhone alone.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Operating margin, 2003 to 2020", "x": years, "series": [
                {"name": "Apple", "data": values(op["Apple"].loc[years])},
                {"name": "Foxconn", "data": values(op["Foxconn"].loc[years])},
            ], "format": "percent", "min": 0, "markers": marks},
            {"type": "line", "label": "Gross margin, 2003 to 2020", "x": years, "series": [
                {"name": "Apple", "data": values(gross["Apple"].loc[years])},
                {"name": "Foxconn", "data": values(gross["Foxconn"].loc[years])},
            ], "format": "percent", "min": 0, "markers": marks},
            {"type": "line", "label": "Operating margin, 2003 to 2025", "x": long_years, "series": [
                {"name": "Apple", "data": values(op["Apple"])},
                {"name": "Foxconn", "data": values(op["Foxconn"])},
            ], "format": "percent", "min": 0, "markers": marks},
        ],
    }
    facts["op margin %"] = (op * 100).round(1).to_dict()
    facts["gross margin %"] = (gross * 100).round(1).to_dict()
    facts["apple revenue bn"] = (ap["Revenue"].loc[long_years] / 1e9).round(1).to_dict()
    facts["apple op bn"] = (ap["Operating Income"].loc[long_years] / 1e9).round(1).to_dict()

    # 3. share prices from the day the iPhone went on sale, 29 June 2007 = 100
    p = toolkit(["2317.TW", "AAPL"], key, "2007-06-01", "2025-12-31", benchmark_ticker="^TWII")
    h = p.get_historical_data()
    close = h["Close"][["2317.TW", "AAPL", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2007-06-29":].dropna()
    rebased = close / close.iloc[0] * 100
    rebased.columns = ["Foxconn", "Apple", "TAIEX"]
    short = weekly(rebased.loc[:"2020-12-31"])
    long = weekly(rebased)
    if "2007-06-29" not in short.index:
        short = pd.concat([rebased.loc[["2007-06-29"]], short]).sort_index()
    if "2007-06-29" not in long.index:
        long = pd.concat([rebased.loc[["2007-06-29"]], long]).sort_index()
    short_markers = [{"x": snap(short.index, "2010-06-01"), "label": "Wage rises"}]
    out["fox-price"] = {
        "type": "tabs",
        "title": "Share prices of Foxconn and Apple against the TAIEX",
        "subtitle": "Weekly closes, 29 June 2007 = 100, log scale",
        "note": [
            "Each line is set to 100 at its close on 29 June 2007, the day the iPhone went on sale in the United States. Hon Hai and the TAIEX, the main index of the Taiwan stock exchange, are in Taiwan dollars; Apple is in US dollars. Prices are adjusted for share splits and Hon Hai's dividends paid in shares, and they leave out cash dividends.",
            "With cash dividends added back, Hon Hai's shares returned about 13% from 29 June 2007 to 31 December 2020, against a fall of about a fifth in the price alone.",
            "The scale is logarithmic, so equal distances are equal percentage changes. The chart shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2007 to 2020", "x": list(short.index), "series": [
                {"name": "Apple", "data": values(short["Apple"], 1)},
                {"name": "TAIEX", "data": values(short["TAIEX"], 1)},
                {"name": "Foxconn", "data": values(short["Foxconn"], 1)},
            ], "format": "number", "log": True, "markers": short_markers},
            {"type": "line", "label": "2007 to 2025", "x": list(long.index), "series": [
                {"name": "Apple", "data": values(long["Apple"], 1)},
                {"name": "TAIEX", "data": values(long["TAIEX"], 1)},
                {"name": "Foxconn", "data": values(long["Foxconn"], 1)},
            ], "format": "number", "log": True},
        ],
    }
    adj = h["Adj Close"][["2317.TW", "AAPL"]].astype(float)
    adj.index = adj.index.astype(str)
    adj = adj.loc["2007-06-29":].dropna()
    for d in ["2007-06-29", "2007-10-31", "2008-12-31", "2010-12-31", "2012-09-28", "2015-12-31", "2017-12-29", "2018-12-28", "2020-12-31", "2025-12-31"]:
        i = rebased.loc[:d].index[-1]
        facts[f"price {d}"] = [i, rebased.loc[i].round(1).to_dict(), close.loc[i].round(2).to_dict()]
    facts["hh total return 2007-06-29 to 2020-12-31 %"] = round(float((adj["2317.TW"].loc[:"2020-12-31"].iloc[-1] / adj["2317.TW"].iloc[0] - 1) * 100), 1)
    facts["hh total return 2007-06-29 to 2025-12-31 %"] = round(float((adj["2317.TW"].iloc[-1] / adj["2317.TW"].iloc[0] - 1) * 100), 1)
    facts["hh max before 2021"] = [rebased["Foxconn"].loc[:"2020-12-31"].idxmax(), round(float(rebased["Foxconn"].loc[:"2020-12-31"].max()), 1)]
    facts["hh min"] = [rebased["Foxconn"].idxmin(), round(float(rebased["Foxconn"].min()), 1)]
    facts["hh record close"] = [close["2317.TW"].idxmax(), float(close["2317.TW"].max())]

    # 4. Then and Now: Quanta Computer and Nvidia, operating margins 2019 to 2024
    q = toolkit(["2382.TW", "NVDA"], key, "2018-01-01", "2025-12-31")
    qi = q.get_income_statement()
    qc = qi.loc["2382.TW"].T.astype(float)
    nv = qi.loc["NVDA"].T.astype(float)
    qc.index = [str(i) for i in qc.index]
    nv.index = [str(i) for i in nv.index]
    tn_years = [str(y) for y in range(2019, 2025)]
    tn = pd.DataFrame({
        "Nvidia": (nv["Operating Income"] / nv["Revenue"]).reindex(tn_years),
        "Quanta": (qc["Operating Income"] / qc["Revenue"]).reindex(tn_years),
    })
    out["fox-then-now"] = {
        "type": "line",
        "title": "Operating margins of Nvidia and Quanta Computer",
        "subtitle": "Operating profit as a share of revenue, yearly, 2019 to 2024",
        "note": [
            "Nvidia's year ends in late January, and each year is shown under the calendar year it mostly covers: 2024 is the year to 26 January 2025. Quanta's year ends on 31 December.",
            "Quanta assembles servers, laptops and other products for many brands, so its margin is that of the whole company, not of Nvidia's servers alone.",
        ],
        "source": SOURCE,
        "x": tn_years,
        "series": [
            {"name": "Nvidia", "data": values(tn["Nvidia"])},
            {"name": "Quanta", "data": values(tn["Quanta"])},
        ],
        "format": "percent",
        "min": 0,
        "markers": [{"x": "2023", "label": "AI boom"}],
    }
    facts["quanta 2025"] = [round(float(qc.loc["2025", "Revenue"] / 1e9)), round(float(qc.loc["2025", "Operating Income"] / qc.loc["2025", "Revenue"] * 100), 1)]
    facts["tn op margin %"] = (tn * 100).round(1).to_dict()
    facts["quanta revenue bn"] = (qc["Revenue"].reindex(tn_years) / 1e9).round(0).to_dict()
    facts["quanta op bn"] = (qc["Operating Income"].reindex(tn_years) / 1e9).round(1).to_dict()
    facts["nvda revenue bn"] = (nv["Revenue"].reindex(tn_years) / 1e9).round(1).to_dict()
    facts["nvda dates"] = [str(c) for c in qi.columns]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
