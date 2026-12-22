"""The charts of /articles/cisco-dot-com-bubble.

Writes assets/data/article-charts/cisco-dot-com-bubble.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cisco-dot-com-bubble.py

Daily prices come from Yahoo Finance through the Toolkit, statements from FinancialModelingPrep.
Cisco's fiscal year ends on the last Saturday of July and its quarters end in late October,
January, April and July. FinancialModelingPrep labels each quarter by the calendar quarter
before the month it ends in (the quarter to 27 January 2001 is "2000Q4"), so the script relabels
the quarters by the month they end. Share counts before fiscal 1996 are inconsistent in the
data, so the yearly accounts start in 1996.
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

SLUG = "cisco-dot-com-bubble"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
MONTHS = {"Q1": ("Apr", 0), "Q2": ("Jul", 0), "Q3": ("Oct", 0), "Q4": ("Jan", 1)}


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


def statements(ticker, key, start, end, quarterly=False) -> tuple[pd.DataFrame, pd.DataFrame]:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, quarterly=quarterly, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance.index = balance.index.astype(str)
    return income, balance


def quarter_end(label: str) -> str:
    """'2000Q4' -> 'Jan 2001': the month Cisco's fiscal quarter ended."""
    month, shift = MONTHS[label[4:]]
    return f"{month} {int(label[:4]) + shift}"


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Cisco's share price against the S&P 500, 27 March 2000 = 100
    daily = prices("CSCO", key, "1995-01-03", END, "^GSPC")
    peak = daily.loc["2000-01-01":"2000-12-31", "close"].idxmax()
    rebased = daily[["close", "bench"]] / daily.loc[peak, ["close", "bench"]] * 100
    after = daily.loc[peak:]
    back = after.index[after["close"] > daily.loc[peak, "close"]][0]
    back_with_dividends = after.index[after["adj"] > daily.loc[peak, "adj"]][0]
    low = daily.loc[peak:"2003-12-31", "close"].idxmin()
    names = {"close": "Cisco", "bench": "S&P 500"}
    marks = [{"x": peak, "label": "Record"}, {"x": "2001-04-16", "label": "Write-down"}]
    out["csc-price"] = {
        "type": "tabs",
        "title": "Share price of Cisco and the S&P 500",
        "subtitle": "Daily closing price, 27 March 2000 = 100, log scale",
        "note": [
            "Both lines are prices without dividends. Cisco paid its first dividend in 2011; with its dividends reinvested, a Cisco share was back above its value of 27 March 2000 in August 2021, four years before the price alone.",
            "Prices are adjusted for share splits. Cisco has not split its shares since March 2000, so the record close of $80.06 is the price quoted on the day.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "January 1995 to December 2003", rebased.loc[:"2003-12-31"], names, "number", 1, markers=marks, log=True), "label": "1995 to 2003"},
            {**chart("line", "January 1995 to December 2025", rebased, names, "number", 1, markers=marks + [{"x": back, "label": "Back at the record"}], log=True), "label": "1995 to 2025"},
        ],
    }
    facts["peak"] = {"day": peak, "close": daily.loc[peak, "close"]}
    facts["1995 to peak x"] = (daily.loc[peak, ["close", "bench"]] / daily.iloc[0][["close", "bench"]]).round(2).to_dict()
    facts["low"] = {"day": low, "close": daily.loc[low, "close"], "fall %": round((daily.loc[low, "close"] / daily.loc[peak, "close"] - 1) * 100, 1), "sp500 %": round((daily.loc[low, "bench"] / daily.loc[peak, "bench"] - 1) * 100, 1)}
    facts["16 April 2001 vs peak %"] = round((daily.loc["2001-04-16", "close"] / daily.loc[peak, "close"] - 1) * 100, 1)
    facts["back at record"] = {"day": back, "close": daily.loc[back, "close"]}
    facts["back with dividends"] = back_with_dividends
    facts["end 2025 vs peak x"] = (daily.iloc[-1][["close", "adj", "bench"]] / daily.loc[peak, ["close", "adj", "bench"]]).round(2).to_dict()
    facts["end 2025 close"] = daily.iloc[-1]["close"]

    # 2. quarterly revenue and inventory, quarters ended April 1998 to October 2003
    q_income, q_balance = statements("CSCO", key, "1998-01-01", "2003-12-31", quarterly=True)
    quarters = pd.DataFrame({"revenue": q_income["Revenue"], "net": q_income["Net Income"], "inventory": q_balance["Inventory"]}).loc["1998Q1":"2003Q3"] / 1e9
    quarters.index = [quarter_end(label) for label in quarters.index]
    q_marks = [{"x": "Apr 2001", "label": "Write-down"}]
    out["csc-quarters"] = {
        "type": "tabs",
        "title": "Revenue and inventory of Cisco",
        "subtitle": "Billions of dollars, fiscal quarters ended April 1998 to October 2003",
        "note": [
            "Quarters are labelled by the month they ended: Cisco's fiscal year runs to late July. Inventory is the value on the last day of each quarter, after write-downs.",
            "The quarter to April 2001 holds the charge of about $2.2 billion for excess inventory, which is why inventory falls in that quarter while revenue had only just started to drop.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Revenue per quarter", quarters, {"revenue": "Revenue"}, "number", 3, markers=q_marks), "label": "Revenue"},
            {**chart("bar", "Inventory at the end of each quarter", quarters, {"inventory": "Inventory"}, "number", 3, markers=q_marks), "label": "Inventory"},
        ],
    }
    facts["quarters bn"] = quarters.round(3).to_dict()

    # trailing price to earnings at the record: the four quarters to January 2000
    q_eps = (q_income["Net Income"] / q_income["Weighted Average Shares Diluted"]).loc["1999Q1":"1999Q4"]
    facts["trailing eps at record"] = round(q_eps.sum(), 4)
    facts["pe at record"] = round(daily.loc[peak, "close"] / q_eps.sum(), 0)
    facts["market value at record bn (basic shares Q to Jan 2000)"] = round(daily.loc[peak, "close"] * q_income.loc["1999Q4", "Weighted Average Shares"] / 1e9, 0)

    # 3. yearly revenue and net income, fiscal 1996 to 2025
    income, balance = statements("CSCO", key, "1996-01-01", END)
    years = pd.DataFrame({"revenue": income["Revenue"], "net": income["Net Income"]}).loc["1996":"2025"] / 1e9
    y_marks = [{"x": "2001", "label": "Write-down"}]
    out["csc-years"] = {
        "type": "tabs",
        "title": "Revenue and net income of Cisco",
        "subtitle": "Billions of dollars per fiscal year (to late July)",
        "note": [
            "Fiscal 2001 holds the charges for excess inventory and job cuts, and fiscal 2018 a one-off tax charge of about $10 billion on profits held abroad after the US tax reform of December 2017, which is why net income almost disappears that year.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Fiscal 1996 to 2005", years.loc[:"2005"], {"revenue": "Revenue", "net": "Net income"}, "number", 3, markers=y_marks), "label": "1996 to 2005"},
            {**chart("bar", "Fiscal 1996 to 2025", years, {"revenue": "Revenue", "net": "Net income"}, "number", 3, markers=y_marks), "label": "1996 to 2025"},
        ],
    }
    facts["years bn"] = years.round(3).to_dict()
    eps = (income["Net Income"] / income["Weighted Average Shares Diluted"]).loc["1996":"2025"]
    facts["eps"] = eps.round(3).to_dict()
    facts["pe end 2025 on fy2025 eps"] = round(daily.iloc[-1]["close"] / eps["2025"], 1)
    facts["market value end 2025 bn (fy2025 basic shares)"] = round(daily.iloc[-1]["close"] * income.loc["2025", "Weighted Average Shares"] / 1e9, 0)

    # 4. Then and Now: Micron after the memory glut of 2022 and 2023
    mu = prices("MU", key, "2021-01-04", END, "^GSPC")
    mu_peak = mu.loc[:"2022-12-31", "close"].idxmax()
    mu_rebased = mu[["close", "bench"]] / mu.loc[mu_peak, ["close", "bench"]] * 100
    mu_low = mu.loc[mu_peak:"2023-12-31", "close"].idxmin()
    mu_after = mu.loc[mu_peak:]
    mu_back = mu_after.index[mu_after["close"] > mu.loc[mu_peak, "close"]][0]
    mu_income, mu_balance = statements("MU", key, "2020-01-01", END)
    mu_years = pd.DataFrame({"revenue": mu_income["Revenue"], "net": mu_income["Net Income"], "inventory": mu_balance["Inventory"]}).loc["2020":"2025"] / 1e9
    out["csc-then-now"] = {
        "type": "tabs",
        "title": "Micron: share price, revenue and net income",
        "subtitle": "Share price against the S&P 500, 14 January 2022 = 100; revenue and net income in billions of dollars per fiscal year",
        "note": [
            "Micron's fiscal year ends at the end of August or early September: fiscal 2023 ran from September 2022 to 31 August 2023. Its quarter to 2 March 2023 holds a write-down of inventory of $1.43 billion.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Share price, January 2021 to December 2025", mu_rebased, {"close": "Micron", "bench": "S&P 500"}, "number", 1, markers=[{"x": mu_peak, "label": "Record"}, {"x": mu_back, "label": "Back at the record"}]), "label": "Share price"},
            {**chart("bar", "Revenue and net income, fiscal 2020 to 2025", mu_years, {"revenue": "Revenue", "net": "Net income"}, "number", 3), "label": "Revenue and net income"},
        ],
    }
    facts["mu peak"] = {"day": mu_peak, "close": mu.loc[mu_peak, "close"]}
    facts["mu low"] = {"day": mu_low, "fall %": round((mu.loc[mu_low, "close"] / mu.loc[mu_peak, "close"] - 1) * 100, 1), "sp500 %": round((mu.loc[mu_low, "bench"] / mu.loc[mu_peak, "bench"] - 1) * 100, 1)}
    facts["mu back"] = mu_back
    facts["mu end 2025 vs peak x"] = (mu.iloc[-1][["close", "bench"]] / mu.loc[mu_peak, ["close", "bench"]]).round(2).to_dict()
    facts["mu years bn"] = mu_years.round(3).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
