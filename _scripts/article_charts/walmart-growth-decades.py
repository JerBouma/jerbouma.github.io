"""The charts of /articles/walmart-growth-decades.

Writes assets/data/article-charts/walmart-growth-decades.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/walmart-growth-decades.py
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

SLUG = "walmart-growth-decades"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
# Walmart's fiscal year ends on 31 January: the year to January 2026 needs an end date after it
STATEMENTS_END = "2026-01-31"
PRICES_END = "2025-12-31"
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


def statements(tickers, key, start="1985-01-01") -> tuple[dict, dict]:
    """Income statement and balance sheet per ticker by fiscal year, as the Toolkit labels it."""
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=STATEMENTS_END, convert_currency=False, **SOURCE)
    out = []
    for frame in [toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()]:
        parts = {tickers[0]: frame.T} if len(tickers) == 1 else {ticker: frame.loc[ticker].T for ticker in tickers}
        for part in parts.values():
            part.index = part.index.astype(str)
        out.append({ticker: part.astype(float) for ticker, part in parts.items()})
    return out[0], out[1]


def history(key) -> pd.DataFrame:
    """Daily closes of Walmart and the S&P 500, fetched ten years at a time (a window that starts in 1981 comes back short)."""
    parts = []
    for first in range(1976, 2026, 10):
        toolkit = Toolkit(["WMT"], api_key=key, start_date=f"{first}-01-01", end_date=f"{first + 9}-12-31", benchmark_ticker="^GSPC", convert_currency=False, **SOURCE)
        parts.append(toolkit.get_historical_data()["Close"][["WMT", "Benchmark"]])
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna().loc[:PRICES_END]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts > 240).all(), f"missing days {counts[counts <= 240].to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    income, balance = statements(["WMT", "TGT"], key)
    walmart, target = income["WMT"], income["TGT"]

    # 1. Walmart's revenue in billions of dollars per fiscal year (February to January, labelled by the year it starts)
    revenue = pd.DataFrame({"revenue": walmart["Revenue"] / 1e9})
    events = [{"x": "1990", "label": "Past Sears"}]
    out["wmt-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Walmart",
        "subtitle": "Billions of dollars per fiscal year from February to January, shown under the year in which it starts",
        "note": [
            "Sales of the whole company, including Sam's Club and, from 1991, the stores abroad. Walmart's fiscal year ends on 31 January: 1990 is February 1990 to January 1991, the year Walmart passed Sears, and 2025 is the year to January 2026.",
            "The accounts in the data start with the year to January 1986, so the years before are not shown.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "1985 to 2000", revenue.loc["1985":"2000"], {"revenue": "Revenue"}, "number", 1, markers=events), "label": "1985 to 2000"},
            {**chart("bar", "1985 to 2025", revenue.loc["1985":"2025"], {"revenue": "Revenue"}, "number", 1, markers=events), "label": "1985 to 2025"},
        ],
    }
    facts["walmart revenue bn"] = revenue["revenue"].round(2).to_dict()
    facts["walmart revenue growth %"] = (walmart["Revenue"].pct_change() * 100).round(1).loc["1986":"2001"].to_dict()
    facts["walmart operating margin %"] = (walmart["Operating Income"] / walmart["Revenue"] * 100).round(1).to_dict()
    facts["walmart net income bn"] = (walmart["Net Income"] / 1e9).round(2).to_dict()

    # 2. gross margin and return on equity of Walmart and Dayton Hudson (Target)
    ratios = Toolkit(["WMT", "TGT"], api_key=key, start_date="1985-01-01", end_date=STATEMENTS_END, convert_currency=False, **SOURCE).ratios
    gross = ratios.get_gross_margin().T.astype(float)
    roe = ratios.get_return_on_equity().T.astype(float)
    for frame in (gross, roe):
        frame.index = frame.index.astype(str)
    turnover = pd.DataFrame({ticker: income[ticker]["Revenue"] / balance[ticker]["Total Assets"] for ticker in income})
    names = {"WMT": "Walmart", "TGT": "Dayton Hudson (Target)"}
    out["wmt-margin"] = {
        "type": "tabs",
        "title": "Gross margin and return on equity of Walmart and Dayton Hudson",
        "subtitle": "Percentages per fiscal year from February to January, shown under the year in which it starts, 1985 to 2000",
        "note": [
            "Gross margin is revenue minus the cost of the goods sold, as a percentage of revenue. Return on equity is net income as a percentage of the average of shareholders' equity at the start and end of the year, so it starts in 1986.",
            "Dayton Hudson renamed itself Target Corporation in 2000. Until then it also owned department stores (Dayton's, Hudson's, Marshall Field's) and Mervyn's, which charge more and sell more slowly than a discount chain. Its gross margin jumps in 1998 because of how its costs are split in the accounts: its operating margin went from 6.3% to 6.4% that year.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Gross margin, 1985 to 2000", gross.loc["1985":"2000"], names, "percent", 4), "label": "Gross margin"},
            {**chart("line", "Return on equity, 1985 to 2000", roe.loc["1985":"2000"], names, "percent", 4), "label": "Return on equity"},
        ],
    }
    facts["gross margin %"] = (gross * 100).round(1).loc["1985":"2001"].to_dict(orient="index")
    facts["roe %"] = (roe * 100).round(1).loc["1985":"2001"].to_dict(orient="index")
    facts["sales per dollar of assets"] = turnover.round(2).loc["1985":"2001"].to_dict(orient="index")
    for ticker in ["WMT", "TGT"]:
        facts[f"{ticker} averages 1985-2000"] = {
            "gross margin": round(float(gross.loc["1985":"2000", ticker].mean()) * 100, 1),
            "roe": round(float(roe.loc["1985":"2000", ticker].mean()) * 100, 1),
            "turnover": round(float(turnover.loc["1985":"2000", ticker].mean()), 2),
        }
    facts["walmart gross margin 2025"] = round(float(gross.loc["2025", "WMT"]) * 100, 1)
    facts["walmart debt bn"] = (balance["WMT"]["Total Debt"] / 1e9).round(2).loc["1985":"2001"].to_dict()
    facts["walmart equity bn"] = (balance["WMT"]["Total Equity"] / 1e9).round(2).loc["1985":"2001"].to_dict()

    # 3. Walmart's share price against the S&P 500, 2 January 1976 = 100
    daily = history(key)
    base = daily.index[0]
    rebased = daily / daily.loc[base] * 100
    price_names = {"WMT": "Walmart", "Benchmark": "S&P 500"}
    price_marks = [{"x": "1992-04-06", "label": "Walton dies"}, {"x": "1999-12-28", "label": "Peak"}]
    out["wmt-price"] = {
        "type": "tabs",
        "title": "Share price of Walmart and the S&P 500",
        "subtitle": "Daily closing price in dollars, 2 January 1976 = 100, log scale",
        "note": [
            "Walmart went public in 1970; the daily prices in the data start in January 1976. Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.",
            "After its close of 28 December 1999, Walmart's share price first closed higher on 29 June 2012.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 1976 to December 2000", rebased.loc[:"2000-12-31"], price_names, "number", 1, markers=price_marks, log=True), "label": "1976 to 2000"},
            {**chart("line", "January 1976 to December 2025", rebased, price_names, "number", 1, markers=price_marks, log=True), "label": "1976 to 2025"},
        ],
    }
    year_end = rebased.groupby(rebased.index.str[:4]).last()
    facts["price base"] = base
    facts["price year end"] = year_end.round(0).to_dict(orient="index")
    peak_day = rebased.loc[:"2000-12-31", "WMT"].idxmax()
    facts["peak"] = {"day": peak_day, "walmart": round(float(rebased.loc[peak_day, "WMT"]), 0), "sp500": round(float(rebased.loc[peak_day, "Benchmark"]), 0)}
    early = rebased.loc["1992":"1996", "WMT"]
    high_1993 = rebased.loc["1992":"1993", "WMT"]
    facts["1993 high"] = {"day": high_1993.idxmax(), "value": round(float(high_1993.max()), 0)}
    after = early.loc[high_1993.idxmax():]
    facts["low after 1993 high"] = {"day": after.idxmin(), "value": round(float(after.min()), 0), "fall %": round((float(after.min()) / float(high_1993.max()) - 1) * 100, 1)}
    later = daily.loc["2000":, "WMT"]
    facts["first close above 1999 peak"] = later[later > daily.loc[peak_day, "WMT"]].index[0]
    facts["1990 end"] = rebased.loc[:"1990-12-31"].iloc[-1].round(0).to_dict()
    facts["2025 end"] = rebased.iloc[-1].round(0).to_dict()
    facts["rise 1996 end to peak"] = round(float(rebased.loc[peak_day, "WMT"] / year_end.loc["1996", "WMT"]), 1)

    # 4. Then and Now: Amazon and Walmart revenue, 2015 to 2025
    amazon = Toolkit(["AMZN"], api_key=key, start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, **SOURCE).get_income_statement().T.astype(float)
    amazon.index = amazon.index.astype(str)
    race = pd.DataFrame({"AMZN": amazon["Revenue"] / 1e9, "WMT": walmart["Revenue"] / 1e9}).loc["2015":"2025"]
    out["wmt-then-now"] = {
        "type": "bar",
        "title": "Revenue of Amazon and Walmart",
        "subtitle": "Billions of dollars per fiscal year, 2015 to 2025",
        "note": [
            "Amazon's fiscal year is the calendar year. Walmart's runs from February to January and is shown under the year in which it starts, so 2025 is the year to 31 January 2026. Both include all their businesses: Amazon's cloud computing arm, Walmart's stores abroad and Sam's Club.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        **chart("bar", "", race, {"AMZN": "Amazon", "WMT": "Walmart"}, "number", 1),
    }
    out["wmt-then-now"]["title"] = "Revenue of Amazon and Walmart"
    facts["race"] = race.round(1).to_dict(orient="index")
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
