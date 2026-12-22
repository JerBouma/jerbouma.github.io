"""The charts of /articles/xerox-copier-monopoly.

Writes assets/data/article-charts/xerox-copier-monopoly.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/xerox-copier-monopoly.py

Daily prices of Xerox (XRX) and the S&P 500 come from Yahoo Finance through the Toolkit, those
of iRobot (IRBT) from FinancialModelingPrep (Yahoo Finance no longer has them). Yearly
statements come from FinancialModelingPrep. Xerox's statements start in 1985, but those before
1995 are on another basis (revenue jumps in 1988, a year without cost figures), so the revenue
and margin chart starts in 1995.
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

SLUG = "xerox-copier-monopoly"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
ADJUSTED = "The prices are adjusted by Yahoo Finance for later share splits, the spin-off of Conduent at the end of 2016 and the reverse split of 2017, so the line shows the percentage changes of the time, not the prices traded. Neither line includes dividends."


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def prices(tickers, key, start, end, source="YahooFinance") -> pd.DataFrame:
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source=source)
    close = toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long charts light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    return out


def snap(index, day: str) -> str:
    """The first date on or after an event in a weekly series, so its marker sits on the axis."""
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. the monopoly years and the fall: 2 January 1962 to 31 December 1982, both = 100 at the start
    early = prices(["XRX"], key, "1962-01-02", "1982-12-31")
    early_r = early / early.iloc[0] * 100
    early_w = weekly(early_r)
    out["xrx-monopoly"] = {
        "type": "line",
        "title": "Share price of Xerox against the S&P 500",
        "subtitle": "Weekly close, 2 January 1962 = 100, to 31 December 1982, log scale",
        "note": [
            "The scale is logarithmic, so an equal distance up or down is an equal percentage change. " + ADJUSTED,
        ],
        "source": PRICES,
        "x": list(early_w.index),
        "series": [
            {"name": "Xerox", "data": values(early_w["XRX"], 2)},
            {"name": "S&P 500", "data": values(early_w["Benchmark"], 2)},
        ],
        "format": "number",
        "log": True,
        "markers": [
            {"x": snap(early_w.index, "1972-08-08"), "label": "Record"},
            {"x": snap(early_w.index, "1981-12-14"), "label": "Low"},
        ],
    }
    for day in ["1962-01-02", "1972-08-08", "1972-12-29", "1974-12-31", "1975-12-31", "1981-12-14", "1982-12-31"]:
        row = early.loc[:day].iloc[-1]
        facts[f"early close {day} ({row.name})"] = row.round(3).to_dict()
        facts[f"early rebased {day}"] = early_r.loc[:day].iloc[-1].round(1).to_dict()
    facts["record 1972 to low 1981 %"] = round((early.loc["1981-12-14", "XRX"] / early.loc["1972-08-08", "XRX"] - 1) * 100, 1)
    facts["S&P 1972-08-08 to 1981-12-14 %"] = round((early.loc["1981-12-14", "Benchmark"] / early.loc["1972-08-08", "Benchmark"] - 1) * 100, 1)
    facts["end 1972 to end 1982 %"] = {c: round((early.loc["1982-12-31", c] / early.loc["1972-12-29", c] - 1) * 100, 1) for c in early.columns}

    # 2. the quality years, the record and the fall: 31 December 1982 = 100, to 29 December 2000,
    # and the same line to 31 December 2025
    late = prices(["XRX"], key, "1982-12-31", "2025-12-31")
    late_r = late / late.iloc[0] * 100
    short = late_r.loc[:"2000-12-29"]
    long_w = weekly(late_r)
    marks = [{"x": "1999-05-03", "label": "Record"}]
    out["xrx-peak"] = {
        "type": "tabs",
        "title": "Share price of Xerox against the S&P 500",
        "subtitle": "31 December 1982 = 100, daily close to 2000, weekly close to 2025, log scale",
        "note": [
            "The scale is logarithmic, so an equal distance up or down is an equal percentage change. " + ADJUSTED,
            "The record close was on 3 May 1999. On 8 October 1999 Xerox warned that its third-quarter profit would fall.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1982 to 2000", "x": list(short.index), "series": [
                {"name": "Xerox", "data": values(short["XRX"], 2)},
                {"name": "S&P 500", "data": values(short["Benchmark"], 2)},
            ], "format": "number", "log": True, "markers": marks},
            {"type": "line", "label": "1982 to 2025", "x": list(long_w.index), "series": [
                {"name": "Xerox", "data": values(long_w["XRX"], 2)},
                {"name": "S&P 500", "data": values(long_w["Benchmark"], 2)},
            ], "format": "number", "log": True, "markers": [{"x": snap(long_w.index, m["x"]), "label": m["label"]} for m in marks]},
        ],
    }
    for day in ["1982-12-31", "1989-12-29", "1990-10-26", "1994-12-30", "1998-12-31", "1999-05-03", "1999-10-07", "1999-10-08", "1999-12-31", "2000-12-07", "2000-12-29", "2025-12-31"]:
        row = late.loc[:day].iloc[-1]
        facts[f"late close {day} ({row.name})"] = row.round(3).to_dict()
        facts[f"late rebased {day}"] = late_r.loc[:day].iloc[-1].round(1).to_dict()
    x = late["XRX"]
    facts["record 1999 to low 2000 %"] = round((x.loc["2000-12-07"] / x.loc["1999-05-03"] - 1) * 100, 1)
    facts["record 1999 to end 2025 %"] = round((x.loc["2025-12-31"] / x.loc["1999-05-03"] - 1) * 100, 1)
    facts["warning day %"] = round((x.loc["1999-10-08"] / x.loc["1999-10-07"] - 1) * 100, 1)
    facts["1982 to 1998 multiple"] = {c: round(late.loc["1998-12-31", c] / late.loc["1982-12-31", c], 2) for c in late.columns}
    facts["1982 to 1999 record multiple"] = {c: round(late.loc["1999-05-03", c] / late.loc["1982-12-31", c], 2) for c in late.columns}

    # 3. revenue and gross margin of the copier and printer business, 1995 to 2025
    toolkit = Toolkit(["XRX"], api_key=key, start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    frame = pd.DataFrame({
        "revenue": income["Revenue"] / 1e9,
        "gross": income["Gross Profit"] / 1e9,
        "net": income["Net Income"] / 1e9,
    }).loc["1995":"2025"]
    frame["gm"] = frame["gross"] / frame["revenue"]
    early_years = frame.loc["1995":"2002"]
    out["xrx-margin"] = {
        "type": "tabs",
        "title": "Revenue and gross margin of Xerox",
        "subtitle": "Yearly, 1995 to 2002 and 1995 to 2025",
        "note": [
            "Gross margin is revenue minus the cost of the machines, supplies, service and rentals sold, as a share of revenue. The figures start in 1995: the data before it is on another basis, with a jump in revenue in 1988 and no cost figures for that year. Xerox restated 1997 to 2000 in 2002, after its settlement with the SEC; the figures are those in the data.",
            "In the longer view, revenue jumps in 2010 with the purchase of Affiliated Computer Services and falls in 2016, when that business was spun off as Conduent at the end of the year. The 2025 figures include Lexmark from 1 July 2025, when Xerox completed its purchase.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Gross margin, 1995 to 2002", "title": "Gross profit as a share of revenue", "x": list(early_years.index), "series": [{"name": "Gross margin", "data": values(early_years["gm"], 4)}], "format": "percent"},
            {"type": "line", "label": "Gross margin, 1995 to 2025", "title": "Gross profit as a share of revenue", "x": list(frame.index), "series": [{"name": "Gross margin", "data": values(frame["gm"], 4)}], "format": "percent"},
            {"type": "bar", "label": "Revenue, 1995 to 2025", "title": "Revenue, billions of dollars", "x": list(frame.index), "series": [{"name": "Revenue", "data": values(frame["revenue"], 2)}], "format": "number"},
        ],
    }
    facts["revenue bn"] = frame["revenue"].round(2).to_dict()
    facts["gm %"] = (frame["gm"] * 100).round(1).to_dict()
    facts["net bn"] = frame["net"].round(2).to_dict()

    # 4. Then and Now: iRobot from its record close of 27 January 2021 to 19 December 2025
    robot = prices(["IRBT"], key, "2021-01-27", "2025-12-19", source="FinancialModelingPrep")
    robot_r = robot / robot.iloc[0] * 100
    toolkit = Toolkit(["IRBT"], api_key=key, start_date="2017-01-01", end_date="2024-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    ri = toolkit.get_income_statement().T.astype(float)
    ri.index = ri.index.astype(str)
    ri = ri.loc["2017":"2024"]
    rev = ri["Revenue"] / 1e9
    rgm = ri["Gross Profit"] / ri["Revenue"]
    out["xrx-irobot"] = {
        "type": "tabs",
        "title": "iRobot after its record",
        "subtitle": "Share price against the S&P 500 and yearly gross margin",
        "note": [
            "The share prices are daily closes, both set to 100 at iRobot's record close of 27 January 2021, to 19 December 2025, the last close in the data, a few days after iRobot filed for Chapter 11 on 14 December 2025. Neither line includes dividends.",
            "Gross margin is gross profit as a share of revenue, for the years 2017 to 2024; the data has no accounts for 2025.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price", "title": "Daily close, 27 January 2021 = 100, to 19 December 2025, log scale", "x": list(robot_r.index), "series": [
                {"name": "iRobot", "data": values(robot_r["IRBT"], 3)},
                {"name": "S&P 500", "data": values(robot_r["Benchmark"], 2)},
            ], "format": "number", "log": True, "markers": [
                {"x": "2022-08-05", "label": "Amazon deal"},
                {"x": "2024-01-29", "label": "Deal dropped"},
            ]},
            {"type": "line", "label": "Gross margin", "title": "Gross profit as a share of revenue, 2017 to 2024", "x": list(rgm.index), "series": [{"name": "Gross margin", "data": values(rgm, 4)}], "format": "percent"},
        ],
    }
    for day in ["2021-01-27", "2022-08-04", "2022-08-05", "2024-01-26", "2024-01-29", "2024-12-31", "2025-12-12", "2025-12-15", "2025-12-19"]:
        row = robot.loc[:day].iloc[-1]
        facts[f"irobot close {day} ({row.name})"] = row.round(4).to_dict()
        facts[f"irobot rebased {day}"] = robot_r.loc[:day].iloc[-1].round(2).to_dict()
    facts["irobot revenue bn"] = rev.round(3).to_dict()
    facts["irobot gm %"] = (rgm * 100).round(1).to_dict()
    facts["irobot net bn"] = (ri["Net Income"] / 1e9).round(3).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1, default=str))
