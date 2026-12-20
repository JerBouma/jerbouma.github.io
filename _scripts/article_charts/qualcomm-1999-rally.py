"""The charts of /articles/qualcomm-1999-rally.

Writes assets/data/article-charts/qualcomm-1999-rally.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/qualcomm-1999-rally.py

Daily prices come from Yahoo Finance through the Toolkit, statements from FinancialModelingPrep.
Qualcomm's fiscal year ends on the last Sunday of September; FinancialModelingPrep labels its
quarters by calendar quarter ("1999Q4" is the quarter to late December 1999), so the script
relabels them by the month they end. Prices are adjusted for the share splits of 1999 and 2004.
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

SLUG = "qualcomm-1999-rally"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
MONTHS = {"Q1": "Mar", "Q2": "Jun", "Q3": "Sep", "Q4": "Dec"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def prices(ticker, key, start, end, benchmark) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "adj": history["Adj Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame.dropna().loc[:end]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"missing days {counts[counts <= 240].to_dict()}"
    return frame


def income_statement(ticker, key, start, end, quarterly=False) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, quarterly=quarterly, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    return income


def quarter_end(label: str) -> str:
    """'1999Q4' -> 'Dec 1999': the month the quarter ended."""
    return f"{MONTHS[label[4:]]} {label[:4]}"


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Qualcomm's share price against the S&P 500, 31 December 1998 = 100
    daily = prices("QCOM", key, "1995-01-03", END, "^GSPC")
    start = "1998-12-31"
    peak = daily.loc["1999-01-01":"2000-12-31", "close"].idxmax()
    rebased = daily.loc[start:, ["close", "bench"]] / daily.loc[start, ["close", "bench"]] * 100
    after = daily.loc[peak:]
    back = after.index[after["close"] > daily.loc[peak, "close"]][0]
    back_with_dividends = after.index[after["adj"] > daily.loc[peak, "adj"]][0]
    low = daily.loc[peak:"2003-12-31", "close"].idxmin()
    names = {"close": "Qualcomm", "bench": "S&P 500"}
    marks = [{"x": "1999-03-25", "label": "Ericsson deal"}, {"x": peak, "label": "Record"}]
    out["qcm-price"] = {
        "type": "tabs",
        "title": "Share price of Qualcomm and the S&P 500",
        "subtitle": "Daily closing price, 31 December 1998 = 100, log scale",
        "note": [
            "Both lines are prices without dividends, adjusted for Qualcomm's share splits of 1999 and 2004.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "December 1998 to December 2002", rebased.loc[:"2002-12-31"], names, "number", 1, markers=marks, log=True), "label": "1999 to 2002"},
            {**chart("line", "December 1998 to December 2025", rebased, names, "number", 1, markers=marks + [{"x": back, "label": "Back at the record"}], log=True), "label": "1999 to 2025"},
        ],
    }
    facts["1999 x"] = (daily.loc["1999-12-31", ["close", "bench"]] / daily.loc[start, ["close", "bench"]]).round(3).to_dict()
    facts["29 Dec 1999 day %"] = round((daily.loc["1999-12-29", "close"] / daily.loc["1999-12-28", "close"] - 1) * 100, 1)
    facts["peak"] = {"day": peak, "close": daily.loc[peak, "close"], "x vs end 1998": round(daily.loc[peak, "close"] / daily.loc[start, "close"], 1)}
    facts["low"] = {"day": low, "close": daily.loc[low, "close"], "fall %": round((daily.loc[low, "close"] / daily.loc[peak, "close"] - 1) * 100, 1), "sp500 %": round((daily.loc[low, "bench"] / daily.loc[peak, "bench"] - 1) * 100, 1)}
    facts["end 2000 vs peak %"] = round((daily.loc["2000-12-29", "close"] / daily.loc[peak, "close"] - 1) * 100, 1)
    facts["back at record"] = {"day": back, "close": daily.loc[back, "close"]}
    facts["back with dividends"] = back_with_dividends
    facts["end 2025 vs peak x"] = (daily.iloc[-1][["close", "adj", "bench"]] / daily.loc[peak, ["close", "adj", "bench"]]).round(2).to_dict()
    facts["end 2025 close"] = daily.iloc[-1]["close"]

    # 2. quarterly revenue and gross margin, quarters ended March 1997 to December 2003
    q = income_statement("QCOM", key, "1997-01-01", "2003-12-31", quarterly=True)
    quarters = pd.DataFrame({"revenue": q["Revenue"] / 1e9, "margin": q["Gross Profit"] / q["Revenue"] * 100}).loc["1997Q1":"2003Q4"]
    quarters.index = [quarter_end(label) for label in quarters.index]
    q_marks = [{"x": "Mar 1999", "label": "Ericsson deal"}, {"x": "Mar 2000", "label": "Phones sold"}]
    out["qcm-quarters"] = {
        "type": "tabs",
        "title": "Revenue and gross margin of Qualcomm",
        "subtitle": "Quarters ended March 1997 to December 2003; revenue in billions of dollars, gross margin in % of revenue",
        "note": [
            "Quarters are labelled by the month they ended; Qualcomm's fiscal year runs to late September. The network equipment business went to Ericsson in May 1999 and the phone business to Kyocera in February 2000, so their sales drop out of revenue from those quarters.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Revenue per quarter", quarters, {"revenue": "Revenue"}, "number", 3, markers=q_marks), "label": "Revenue"},
            {**chart("line", "Gross margin per quarter", quarters, {"margin": "Gross margin"}, "percent", 1, markers=q_marks), "label": "Gross margin"},
        ],
    }
    facts["quarters"] = quarters.round(3).to_dict()
    q_eps = (q["Net Income"] / q["Weighted Average Shares Diluted"]).loc["1999Q1":"1999Q4"]
    facts["trailing eps to Dec 1999"] = round(q_eps.sum(), 4)
    facts["pe at end 1999"] = round(daily.loc["1999-12-31", "close"] / q_eps.sum(), 0)

    # 3. yearly revenue and net income, fiscal 1995 to 2025
    income = income_statement("QCOM", key, "1995-01-01", END)
    years = pd.DataFrame({"revenue": income["Revenue"], "net": income["Net Income"]}).loc["1995":"2025"] / 1e9
    y_marks = [{"x": "2000", "label": "Phones sold"}]
    out["qcm-years"] = {
        "type": "tabs",
        "title": "Revenue and net income of Qualcomm",
        "subtitle": "Billions of dollars per fiscal year (to late September)",
        "note": [
            "Fiscal 2018 holds a one-off tax charge after the US tax reform of December 2017, and fiscal 2025 a non-cash tax charge of about $5.7 billion on deferred tax assets, which roughly halved its net income.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Fiscal 1995 to 2005", years.loc[:"2005"], {"revenue": "Revenue", "net": "Net income"}, "number", 3, markers=y_marks), "label": "1995 to 2005"},
            {**chart("bar", "Fiscal 1995 to 2025", years, {"revenue": "Revenue", "net": "Net income"}, "number", 3, markers=y_marks), "label": "1995 to 2025"},
        ],
    }
    facts["years bn"] = years.round(3).to_dict()
    eps = (income["Net Income"] / income["Weighted Average Shares Diluted"]).loc["1995":"2025"]
    facts["eps"] = eps.round(3).to_dict()
    facts["pe end 2025 on fy2025 eps"] = round(daily.iloc[-1]["close"] / eps["2025"], 1)
    facts["pe end 2025 on fy2024 eps"] = round(daily.iloc[-1]["close"] / eps["2024"], 1)
    facts["gross margin fy"] = (income["Gross Profit"] / income["Revenue"] * 100).loc["1997":"2025"].round(1).to_dict()

    # 4. Then and Now: Moderna after its vaccine, 31 December 2019 = 100
    mr = prices("MRNA", key, "2019-01-02", END, "^GSPC")
    mr_start = "2019-12-31"
    mr_rebased = mr.loc[mr_start:, ["close", "bench"]] / mr.loc[mr_start, ["close", "bench"]] * 100
    mr_peak = mr["close"].idxmax()
    mr_low = mr.loc[mr_peak:, "close"].idxmin()
    mr_income = income_statement("MRNA", key, "2019-01-01", END)
    mr_years = pd.DataFrame({"revenue": mr_income["Revenue"], "net": mr_income["Net Income"]}).loc["2019":"2025"] / 1e9
    mr_marks = [{"x": "2020-12-18", "label": "Vaccine authorised"}, {"x": mr_peak, "label": "Record"}]
    out["qcm-then-now"] = {
        "type": "tabs",
        "title": "Moderna: share price, revenue and net income",
        "subtitle": "Share price against the S&P 500, 31 December 2019 = 100, log scale; revenue and net income in billions of dollars per year, 2019 to 2025",
        "note": [
            "Prices are closing prices without dividends; Moderna pays none. Revenue is almost all from sales of its COVID-19 vaccine from 2021 on.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Share price, December 2019 to December 2025", mr_rebased, {"close": "Moderna", "bench": "S&P 500"}, "number", 1, log=True, markers=mr_marks), "label": "Share price"},
            {**chart("bar", "Revenue and net income, 2019 to 2025", mr_years, {"revenue": "Revenue", "net": "Net income"}, "number", 3), "label": "Revenue and net income"},
        ],
    }
    facts["mr 2020 x"] = (mr.loc["2020-12-31", ["close", "bench"]] / mr.loc[mr_start, ["close", "bench"]]).round(2).to_dict()
    facts["mr peak"] = {"day": mr_peak, "close": mr.loc[mr_peak, "close"], "x vs end 2019": round(mr.loc[mr_peak, "close"] / mr.loc[mr_start, "close"], 1)}
    facts["mr low"] = {"day": mr_low, "fall %": round((mr.loc[mr_low, "close"] / mr.loc[mr_peak, "close"] - 1) * 100, 1)}
    facts["mr end 2025 vs peak"] = (mr.iloc[-1][["close", "bench"]] / mr.loc[mr_peak, ["close", "bench"]]).round(3).to_dict()
    facts["mr end 2025 vs end 2019"] = round(mr.iloc[-1]["close"] / mr.loc[mr_start, "close"], 2)
    facts["mr years bn"] = mr_years.round(3).to_dict()
    mr_eps = mr_income["Net Income"] / mr_income["Weighted Average Shares Diluted"]
    facts["mr pe at peak on 2021 eps"] = round(mr.loc[mr_peak, "close"] / mr_eps["2021"], 1)
    mr_q = income_statement("MRNA", key, "2020-01-01", "2021-12-31", quarterly=True)
    mr_q_eps = (mr_q["Net Income"] / mr_q["Weighted Average Shares Diluted"]).loc["2020Q3":"2021Q2"]
    facts["mr trailing pe at peak (four quarters to June 2021)"] = round(mr.loc[mr_peak, "close"] / mr_q_eps.sum(), 1)
    facts["5 Jun 2000 vs record %"] = round((daily.loc["2000-06-05", "close"] / daily.loc[peak, "close"] - 1) * 100, 1)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
