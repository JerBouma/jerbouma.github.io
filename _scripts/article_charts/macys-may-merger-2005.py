"""The charts of /articles/macys-may-merger-2005.

Writes assets/data/article-charts/macys-may-merger-2005.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/macys-may-merger-2005.py

Daily prices of Macy's (M), Kohl's (KSS) and the S&P 500 come from Yahoo Finance through the
Toolkit (FinancialModelingPrep has Macy's prices only from 2007). Yearly statements come from
FinancialModelingPrep and start with the fiscal year to January 1993, the first after Federated
came out of bankruptcy. Both companies end their fiscal year around the end of January; the data
labels each year by the calendar year it mostly covers (2025 is the year to 31 January 2026).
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

SLUG = "macys-may-merger-2005"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
FISCAL = "Macy's fiscal year ends on the Saturday nearest the end of January; each year is labelled by the calendar year it mostly covers, so 2025 is the year to 31 January 2026. Until 1 June 2007 the company was called Federated Department Stores."


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def prices(tickers, key, start, end) -> pd.DataFrame:
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def statements(ticker, key, start, end) -> tuple[pd.DataFrame, pd.DataFrame]:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance.index = balance.index.astype(str)
    return income, balance


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day: str) -> str:
    """The first date on or after an event in a weekly series, so its marker sits on the axis."""
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    income, balance = statements("M", key, "1992-01-01", "2026-06-30")
    years = [str(y) for y in range(1992, 2026)]
    frame = pd.DataFrame({
        "revenue": income["Revenue"] / 1e9,
        "operating": income["Operating Income"] / 1e9,
        "net": income["Net Income"] / 1e9,
        "goodwill": balance["Goodwill"] / 1e9,
    }).loc[years]
    frame["om"] = frame["operating"] / frame["revenue"] * 1e0

    # 1. revenue: Federated grew by buying Macy's (1994) and May (2005)
    to_2007 = frame.loc["1992":"2007"]
    marks = [{"x": "1994", "label": "Macy's"}, {"x": "2005", "label": "May"}]
    out["mcy-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Federated and Macy's",
        "subtitle": "Fiscal years, billions of dollars",
        "note": [
            FISCAL,
            "R.H. Macy & Co. joined in December 1994, so 1995 is its first full year in the figures. May Department Stores joined on 30 August 2005, so 2005 holds five months of May and 2006 is the first full year.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1992 to 2007", "x": list(to_2007.index), "series": [{"name": "Revenue", "data": values(to_2007["revenue"], 2)}], "format": "number", "markers": marks},
            {"type": "bar", "label": "1992 to 2025", "x": list(frame.index), "series": [{"name": "Revenue", "data": values(frame["revenue"], 2)}], "format": "number", "markers": marks},
        ],
    }
    facts["revenue bn"] = frame["revenue"].round(2).to_dict()

    # 2. goodwill and net income: the price paid for May, written down in 2008 and 2020
    out["mcy-goodwill"] = {
        "type": "tabs",
        "title": "Goodwill and net income of Federated and Macy's",
        "subtitle": "Fiscal years 1992 to 2025, billions of dollars",
        "note": [
            "Goodwill is the part of a purchase price above the value of the assets bought. It is shown at the end of each fiscal year. " + FISCAL,
            "The losses of 2008 and 2020 are mostly write-downs of goodwill and of store values, which cost no cash in the year they were booked.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Goodwill", "x": list(frame.index), "series": [{"name": "Goodwill", "data": values(frame["goodwill"], 2)}], "format": "number", "markers": [{"x": "2005", "label": "May"}, {"x": "2008", "label": "Write-down"}]},
            {"type": "bar", "label": "Net income", "x": list(frame.index), "series": [{"name": "Net income", "data": values(frame["net"], 2)}], "format": "number", "markers": [{"x": "2008", "label": "Write-down"}]},
        ],
    }
    facts["goodwill bn"] = frame["goodwill"].round(2).to_dict()
    facts["net bn"] = frame["net"].round(2).to_dict()

    # 3. share price from the day the May deal closed, 30 August 2005 = 100
    close = prices(["M"], key, "2005-08-30", "2025-12-31")
    rebased = close / close.iloc[0] * 100
    short = rebased.loc[:"2015-12-31"]
    long_w = weekly(rebased)
    pmarks = [{"x": "2008-11-20", "label": "Crisis low"}, {"x": "2015-07-16", "label": "Record"}]
    out["mcy-price"] = {
        "type": "tabs",
        "title": "Share price of Macy's against the S&P 500",
        "subtitle": "30 August 2005 = 100, daily close to 2015, weekly close to 31 December 2025",
        "note": [
            "Both lines start on 30 August 2005, the day Federated completed its purchase of May. The prices are adjusted for the share split of 2006. Neither line includes dividends, which Macy's paid until it suspended them in 2020 and started again in 2022.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2005 to 2015", "x": list(short.index), "series": [
                {"name": "Macy's", "data": values(short["M"], 2)},
                {"name": "S&P 500", "data": values(short["Benchmark"], 2)},
            ], "format": "number", "markers": pmarks},
            {"type": "line", "label": "2005 to 2025", "x": list(long_w.index), "series": [
                {"name": "Macy's", "data": values(long_w["M"], 2)},
                {"name": "S&P 500", "data": values(long_w["Benchmark"], 2)},
            ], "format": "number", "markers": [{"x": snap(long_w.index, m["x"]), "label": m["label"]} for m in pmarks]},
        ],
    }
    for day in ["2005-08-30", "2006-09-08", "2007-03-23", "2008-11-20", "2015-07-16", "2015-12-31", "2016-08-11", "2020-04-01", "2023-12-08", "2023-12-11", "2024-07-08", "2024-07-09", "2025-12-31"]:
        row = close.loc[:day].iloc[-1]
        facts[f"close {day} ({row.name})"] = row.round(2).to_dict()
        facts[f"rebased {day}"] = rebased.loc[:day].iloc[-1].round(1).to_dict()
    facts["record to end 2025 %"] = round((close.loc["2025-12-31", "M"] / close.loc["2015-07-16", "M"] - 1) * 100, 1)

    # 4. operating margin, 1992 to 2025
    out["mcy-margin"] = {
        "type": "line",
        "title": "Operating margin of Federated and Macy's",
        "subtitle": "Operating income as a share of revenue, fiscal years 1992 to 2025",
        "note": [
            "Operating income is revenue minus the cost of goods, selling and administrative costs, and write-downs. The two deep losses, 2008 and 2020, are mostly write-downs of goodwill and store values. " + FISCAL,
        ],
        "source": SOURCE,
        "x": list(frame.index),
        "series": [{"name": "Operating margin", "data": values(frame["om"], 4)}],
        "format": "percent",
        "markers": [{"x": "2014", "label": "Peak"}, {"x": "2020", "label": "Pandemic"}],
    }
    facts["operating margin %"] = (frame["om"] * 100).round(1).to_dict()

    # 5. Then and Now: Kohl's after the Franchise Group talks ended on 1 July 2022
    kohl = prices(["KSS"], key, "2022-06-30", "2025-12-31")
    kohl_r = kohl / kohl.iloc[0] * 100
    ki, _ = statements("KSS", key, "2015-01-01", "2026-06-30")
    ki = ki.loc[[str(y) for y in range(2015, 2026)]]
    kom = ki["Operating Income"] / ki["Revenue"]
    out["mcy-kohls"] = {
        "type": "tabs",
        "title": "Kohl's after the buyout talks",
        "subtitle": "Share price against the S&P 500, and operating margin",
        "note": [
            "The share prices are daily closes, both set to 100 at the close of 30 June 2022, the day before Kohl's ended its talks with Franchise Group, to 31 December 2025. Neither line includes dividends.",
            "Operating margin is operating income as a share of revenue. Kohl's fiscal year ends on the Saturday nearest the end of January; 2025 is the year to 31 January 2026.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price", "title": "Daily close, 30 June 2022 = 100, to 31 December 2025", "x": list(kohl_r.index), "series": [
                {"name": "Kohl's", "data": values(kohl_r["KSS"], 2)},
                {"name": "S&P 500", "data": values(kohl_r["Benchmark"], 2)},
            ], "format": "number", "markers": [{"x": "2022-07-01", "label": "Talks ended"}]},
            {"type": "line", "label": "Operating margin", "title": "Operating income as a share of revenue, fiscal years 2015 to 2025", "x": list(kom.index), "series": [{"name": "Operating margin", "data": values(kom, 4)}], "format": "percent"},
        ],
    }
    for day in ["2022-06-30", "2022-07-01", "2023-12-29", "2024-12-31", "2025-04-08", "2025-12-31"]:
        row = kohl.loc[:day].iloc[-1]
        facts[f"kohl close {day} ({row.name})"] = row.round(2).to_dict()
        facts[f"kohl rebased {day}"] = kohl_r.loc[:day].iloc[-1].round(1).to_dict()
    facts["kohl revenue bn"] = (ki["Revenue"] / 1e9).round(2).to_dict()
    facts["kohl operating margin %"] = (kom * 100).round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1, default=str))
