"""The charts of /articles/toyota-lean-decades.

Writes assets/data/article-charts/toyota-lean-decades.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/toyota-lean-decades.py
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

SLUG = "toyota-lean-decades"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = {"enforce_source": "FinancialModelingPrep"}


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


def statements(tickers, key, start="1985-01-01", convert=False) -> dict:
    """Income statement per ticker by fiscal year, as the Toolkit labels it."""
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=END, convert_currency=convert, **SOURCE)
    income = toolkit.get_income_statement()
    frames = {tickers[0]: income.T} if len(tickers) == 1 else {ticker: income.loc[ticker].T for ticker in tickers}
    for frame in frames.values():
        frame.index = frame.index.astype(str)
    return {ticker: frame.astype(float) for ticker, frame in frames.items()}


def toyota_fix(toyota, key) -> pd.DataFrame:
    """The annual data repeats the year from April 2004 for the year from April 2003: rebuild that year from its four quarters."""
    assert toyota.loc["2003", "Revenue"] == toyota.loc["2004", "Revenue"]
    toolkit = Toolkit(["7203.T"], api_key=key, start_date="2003-01-01", end_date="2004-12-31", quarterly=True, convert_currency=False, **SOURCE)
    quarters = toolkit.get_income_statement().T.astype(float)
    quarters.index = quarters.index.astype(str)
    toyota = toyota.copy()
    for column in ["Revenue", "Operating Income", "Net Income"]:
        toyota.loc["2003", column] = quarters.loc["2003Q2":"2004Q1", column].sum()
    return toyota


def history(tickers, first, last, key) -> pd.DataFrame:
    """Daily closes of the tickers and the S&P 500, fetched one year at a time."""
    parts = []
    for year in range(int(first[:4]), int(last[:4]) + 1):
        toolkit = Toolkit(tickers, api_key=key, start_date=f"{year}-01-01", end_date=f"{year}-12-31", benchmark_ticker="^GSPC", convert_currency=False, **SOURCE)
        parts.append(toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]])
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna().loc[first:last]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts > 240).all(), f"missing days {counts.to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Toyota's revenue in trillions of yen per fiscal year (April to March, labelled by the year it starts)
    income = statements(["7203.T", "F", "GM"], key)
    toyota = toyota_fix(income["7203.T"], key)
    income["7203.T"] = toyota
    revenue = pd.DataFrame({"revenue": toyota["Revenue"] / 1e12})
    events = [{"x": "2008", "label": "Ahead of GM"}]
    out["tld-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Toyota",
        "subtitle": "Trillions of yen per fiscal year from April to March, shown under the year in which it starts",
        "note": [
            "Sales of the whole group, including financial services. Toyota's fiscal year runs from 1 April to 31 March: 2008 is April 2008 to March 2009, the year of its first operating loss since the 1930s.",
            "The year from April 2003 is the sum of its four quarters, because the annual data repeats the figures of the following year for it (the MCP answer shows that repeated figure).",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "1989 to 2010", revenue.loc["1989":"2010"], {"revenue": "Revenue"}, "number", 2, markers=events), "label": "1989 to 2010"},
            {**chart("bar", "1989 to 2024", revenue.loc["1989":"2024"], {"revenue": "Revenue"}, "number", 2, markers=events), "label": "1989 to 2024"},
        ],
    }
    facts["toyota revenue"] = revenue["revenue"].round(2).to_dict()
    facts["toyota net income bn"] = (toyota["Net Income"] / 1e9).round(1).to_dict()

    # 2. operating margin of Toyota, Ford and General Motors
    margin = pd.DataFrame({ticker: frame["Operating Income"] / frame["Revenue"] for ticker, frame in income.items()})
    names = {"7203.T": "Toyota", "F": "Ford", "GM": "General Motors"}
    marks = [{"x": "1995", "label": "Yen at 80"}, {"x": "2008", "label": "Financial crisis"}]
    out["tld-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Toyota, Ford and General Motors",
        "subtitle": "Operating income as a percentage of revenue per fiscal year; Toyota's year from April to March under the year in which it starts",
        "note": [
            "Operating income is what is left of revenue after the cost of making and selling the cars and running the company, before interest and tax. Ford's and GM's years are calendar years; Toyota's 2008 is April 2008 to March 2009. All three include their lending arms, which finance the cars they sell.",
            "General Motors starts in 2008: the company that went bankrupt in June 2009 is not in the data, and the figures for 2008 and 2009 are those reported by the new company. Toyota's last year is April 2024 to March 2025; its year from April 2003 is the sum of its four quarters, because the annual data repeats the following year.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "1989 to 2010", margin.loc["1989":"2010"], names, "percent", 4, markers=marks), "label": "1989 to 2010"},
            {**chart("line", "1989 to 2025", margin.loc["1989":"2025"], names, "percent", 4, markers=marks), "label": "1989 to 2025"},
        ],
    }
    facts["margin"] = (margin * 100).round(1).to_dict(orient="index")
    facts["toyota margin avg 2001-2007"] = round(float(margin.loc["2001":"2007", "7203.T"].mean()) * 100, 1)
    facts["ford margin avg 2001-2007"] = round(float(margin.loc["2001":"2007", "F"].mean()) * 100, 1)
    facts["toyota margin avg 1991-1995"] = round(float(margin.loc["1991":"1995", "7203.T"].mean()) * 100, 1)
    facts["ford net income bn"] = (income["F"]["Net Income"] / 1e9).round(1).loc["2000":"2010"].to_dict()

    # 3. share prices in New York: Toyota (TM) and Ford against the S&P 500, 29 December 1989 = 100
    daily = history(["TM", "F"], "1989-01-01", END, key)
    base = "1989-12-29"
    rebased = daily / daily.loc[base] * 100
    price_names = {"TM": "Toyota", "F": "Ford", "Benchmark": "S&P 500"}
    price_marks = [{"x": "2009-01-21", "label": "Ahead of GM"}]
    out["tld-price"] = {
        "type": "tabs",
        "title": "Share prices of Toyota and Ford",
        "subtitle": "Daily closing price in dollars in New York, 29 December 1989 = 100, log scale",
        "note": [
            "Toyota is its American depositary share (TM), which stands for a fixed number of its Tokyo shares, so it moves with both the Tokyo price and the yen. Toyota listed these shares on the New York Stock Exchange in 1999; the years before follow FinancialModelingPrep's history of the same ticker. Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 1990 to December 2010", rebased.loc["1989-12-29":"2010-12-31"], price_names, "number", 1, markers=price_marks, log=True), "label": "1990 to 2010"},
            {**chart("line", "January 1990 to December 2025", rebased.loc["1989-12-29":], price_names, "number", 1, markers=price_marks, log=True), "label": "1990 to 2025"},
        ],
    }
    for day in ["1995-04-19", "1999-12-31", "2007-02-26", "2007-12-31", "2008-12-31", "2009-01-21", "2009-03-09", "2010-12-31", "2025-12-31"]:
        facts[f"price {day}"] = rebased.loc[:day].iloc[-1].round(1).to_dict()
    facts["toyota max to 2010"] = [rebased.loc[:"2010-12-31", "TM"].idxmax(), round(float(rebased.loc[:"2010-12-31", "TM"].max()), 1)]
    facts["ford min"] = [rebased["F"].idxmin(), round(float(rebased["F"].min()), 1)]

    # 4. Then and Now: BYD and Tesla, revenue and net income in billions of dollars
    byd = statements(["BYDDY"], key, start="2017-01-01", convert=True)["BYDDY"]
    tesla = statements(["TSLA"], key, start="2017-01-01")["TSLA"]
    money = pd.DataFrame(
        {
            "byd revenue": byd["Revenue"] / 1e9,
            "tesla revenue": tesla["Revenue"] / 1e9,
            "byd net": byd["Net Income"] / 1e9,
            "tesla net": tesla["Net Income"] / 1e9,
        }
    ).loc["2019":"2025"]
    out["tld-then-now"] = {
        "type": "tabs",
        "title": "BYD and Tesla",
        "subtitle": "Billions of dollars per calendar year, 2019 to 2025",
        "note": [
            "BYD reports in Chinese yuan; its figures are converted to dollars at the exchange rates of each year. BYD's revenue includes its business making parts and phones for other companies, about a fifth of the total in 2024.",
            "Net income is attributable to shareholders.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Revenue, 2019 to 2025", money, {"byd revenue": "BYD", "tesla revenue": "Tesla"}, "number", 1), "label": "Revenue"},
            {**chart("bar", "Net income, 2019 to 2025", money, {"byd net": "BYD", "tesla net": "Tesla"}, "number", 2), "label": "Net income"},
        ],
    }
    facts["byd tesla"] = money.round(2).to_dict(orient="index")
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
