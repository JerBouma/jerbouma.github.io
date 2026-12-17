"""The charts of /articles/mcdonalds-turnaround-2003.

Writes assets/data/article-charts/mcdonalds-turnaround-2003.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/mcdonalds-turnaround-2003.py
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

SLUG = "mcdonalds-turnaround-2003"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
COMMON = {"convert_currency": False, "enforce_source": "FinancialModelingPrep"}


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


def history(ticker, benchmark, first, last, key) -> pd.DataFrame:
    """Daily close of one ticker with the close of the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit([ticker], api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        data = toolkit.get_historical_data()
        parts.append(pd.DataFrame({"close": data["Close"][ticker], "index": data["Close"]["Benchmark"]}))
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna()
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{ticker}: missing days {counts.to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. the share price from the end of 1999 to the end of 2007
    mcd = history("MCD", "^GSPC", "1998-01-01", "2007-12-31", key)
    price = mcd.loc["1999-12-31":"2007-12-31"]
    price = price / price.iloc[0] * 100
    out["mcd-price"] = {
        **chart("line", "Share price of McDonald's", price, {"close": "McDonald's", "index": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price, 31 December 1999 = 100, to 31 December 2007",
        "markers": [
            {"x": "2002-12-05", "label": "Greenberg retires"},
            {"x": "2003-04-07", "label": "New plan"},
            {"x": "2004-04-19", "label": "Cantalupo dies"},
        ],
        "note": [
            "Prices leave out dividends and are adjusted for share splits. The S&P 500 is the price index, also without dividends.",
            "McDonald's closed at $12.38 on 12 March 2003, its lowest close of those years, 74% below its record close of $48.38 on 12 November 1999. The S&P 500 fell 42% between the same two days.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    peak_day = mcd["close"].loc[:"2002-12-31"].idxmax()
    low_day = mcd["close"].loc["2002":"2004"].idxmin()
    facts["peak"] = [peak_day, round(float(mcd.loc[peak_day, "close"]), 2)]
    facts["low"] = [low_day, round(float(mcd.loc[low_day, "close"]), 2)]
    facts["fall peak to low"] = round(float(mcd.loc[low_day, "close"] / mcd.loc[peak_day, "close"] - 1), 3)
    facts["index fall same dates"] = round(float(mcd.loc[low_day, "index"] / mcd.loc[peak_day, "index"] - 1), 3)
    for day in ["2002-12-04", "2002-12-31", "2003-01-22", "2003-01-23", "2003-03-12", "2003-12-31", "2004-04-16", "2004-12-31", "2006-12-29", "2007-12-31"]:
        facts[f"price {day}"] = price.loc[:day].iloc[-1].round(1).to_dict()
    facts["low to end 2007"] = round(float(mcd.loc["2007-12-31", "close"] / mcd.loc[low_day, "close"]), 2)
    facts["close 2007-12-31"] = round(float(mcd.loc["2007-12-31", "close"]), 2)

    # 2. quarterly net income, 2001 to 2005
    toolkit = Toolkit(["MCD"], api_key=key, start_date="2001-01-01", end_date="2005-12-31", quarterly=True, **COMMON)
    quarters = toolkit.get_income_statement().T.astype(float)
    quarters.index = quarters.index.astype(str)
    quarters = quarters.loc["2001Q1":"2005Q4"]
    table = pd.DataFrame({"net": quarters["Net Income"] / 1e9})
    out["mcd-quarters"] = {
        **chart("bar", "Quarterly net income of McDonald's", table, {"net": "Net income"}, "billions", 3),
        "subtitle": "Net income per quarter in billions of dollars, 2001 to 2005",
        "markers": [{"x": "2002Q4", "label": "First loss"}],
        "note": [
            "The loss of the fourth quarter of 2002 comes from $810 million of charges before tax for closing restaurants, leaving three countries in Latin America, restructuring and writing off a technology project. The fourth quarter of 2003 also carries charges for restaurants and the sale of businesses, which is why it dips.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    facts["quarterly net income (millions)"] = (quarters["Net Income"] / 1e6).round(0).to_dict()

    # 3. capital expenditure, free cash flow and payouts, 1995 to 2010
    toolkit = Toolkit(["MCD"], api_key=key, start_date="1985-01-01", end_date=END, **COMMON)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    cash.index = cash.index.astype(str)
    flows = pd.DataFrame({
        "capex": -cash["Capital Expenditure"] / 1e9,
        "fcf": cash["Free Cash Flow"] / 1e9,
        "payout": -(cash["Dividends Paid"] + cash["Common Stock Purchased"]) / 1e9,
    }).loc["1995":"2010"]
    out["mcd-cash"] = {
        **chart("bar", "Spending, free cash flow and payouts of McDonald's", flows, {"capex": "Capital spending", "fcf": "Free cash flow", "payout": "Payouts"}, "billions", 2),
        "subtitle": "Billions of dollars per year, 1995 to 2010",
        "markers": [{"x": "2003", "label": "New plan"}],
        "note": [
            "Free cash flow is cash from operations minus capital expenditure. Payouts are dividends paid plus shares bought back. Capital spending is mostly new restaurants and the rebuilding of existing ones.",
        ],
        "source": "Company filings via FinancialModelingPrep",
    }
    facts["flows"] = flows.round(2).loc[["2000", "2001", "2002", "2003", "2004", "2005", "2007"]].to_dict(orient="index")
    facts["dividends"] = (-cash["Dividends Paid"] / 1e9).round(2).loc[["2002", "2003", "2004", "2007"]].to_dict()

    # 4. operating margin and revenue, 1985 to 2025
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    table = pd.DataFrame({
        "margin": income["Operating Income"] / income["Revenue"],
        "revenue": income["Revenue"] / 1e9,
    }).loc["1985":"2025"]
    marks = [{"x": "2003", "label": "New plan"}]
    out["mcd-margin"] = {
        "type": "tabs",
        "title": "Operating margin and revenue of McDonald's",
        "subtitle": "Operating income as a share of revenue, and revenue in billions of dollars, 1985 to 2025",
        "note": [
            "Revenue is the sales of the restaurants McDonald's runs itself plus the rent, royalties and fees from franchisees. When a restaurant is sold to a franchisee, its sales leave revenue and only the rent and royalties stay, which lowers revenue and raises the margin.",
            "Operating income in 2002 and 2007 is lowered by charges for closing restaurants and, in 2007, for selling the restaurants in Latin America to a franchisee.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Operating margin", table, {"margin": "Operating margin"}, "percent", 4, markers=marks), "label": "Operating margin"},
            {**chart("bar", "Revenue", table, {"revenue": "Revenue"}, "billions", 2, markers=marks), "label": "Revenue"},
        ],
    }
    facts["margin"] = table["margin"].round(3).loc[["1999", "2001", "2002", "2003", "2004", "2007", "2008", "2013", "2017", "2025"]].to_dict()
    facts["revenue"] = table["revenue"].round(2).loc[["2002", "2003", "2004", "2007", "2013", "2020", "2025"]].to_dict()
    facts["net income 2025"] = round(float(income.loc["2025", "Net Income"] / 1e9), 2)

    # 5. Then and Now: Starbucks after Howard Schultz came back on 7 January 2008
    sbux = history("SBUX", "^GSPC", "2007-01-01", "2012-12-31", key)
    then = sbux.loc["2007-07-02":"2012-12-31"]
    then = then / then.loc["2008-01-04"] * 100
    out["mcd-then-now"] = {
        **chart("line", "Share price of Starbucks", then, {"close": "Starbucks", "index": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price, 4 January 2008 = 100, July 2007 to December 2012",
        "markers": [{"x": "2008-01-07", "label": "Schultz returns"}, {"x": "2008-07-01", "label": "600 stores to close"}],
        "note": [
            "Prices leave out dividends, which Starbucks first paid in 2010, and are adjusted for share splits. 4 January 2008 is the last close before Howard Schultz came back as chief executive.",
            "Starbucks' fiscal year ends around 30 September. Its capital expenditure fell from $1.08 billion in fiscal 2007 to $0.45 billion in fiscal 2009, and its operating margin went from 4.9% in fiscal 2008 to 15.0% in fiscal 2012.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
    }
    low = then["close"].loc["2008-01-04":].idxmin()
    facts["sbux low"] = [low, then.loc[low].round(1).to_dict()]
    facts["sbux 2012-12-31"] = then.iloc[-1].round(1).to_dict()
    toolkit = Toolkit(["SBUX"], api_key=key, start_date="2006-01-01", end_date="2012-12-31", **COMMON)
    sb_income = toolkit.get_income_statement().T.astype(float)
    sb_cash = toolkit.get_cash_flow_statement().T.astype(float)
    sb_income.index = sb_income.index.astype(str)
    sb_cash.index = sb_cash.index.astype(str)
    facts["sbux capex"] = (-sb_cash["Capital Expenditure"] / 1e9).round(2).to_dict()
    facts["sbux margin"] = (sb_income["Operating Income"] / sb_income["Revenue"]).round(3).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1))
