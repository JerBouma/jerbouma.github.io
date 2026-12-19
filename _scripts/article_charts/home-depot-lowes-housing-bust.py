"""The charts of /articles/home-depot-lowes-housing-bust.

Writes assets/data/article-charts/home-depot-lowes-housing-bust.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/home-depot-lowes-housing-bust.py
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

SLUG = "home-depot-lowes-housing-bust"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
# The fiscal years end around 31 January: the year to January 2026 needs an end date after it
STATEMENTS_END = "2026-03-31"
PRICES_END = "2025-12-31"
SOURCE = {"enforce_source": "FinancialModelingPrep", "convert_currency": False}
NAMES = {"HD": "Home Depot", "LOW": "Lowe's"}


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


def per_ticker(frame, tickers) -> dict:
    out = {}
    for ticker in tickers:
        part = (frame.loc[ticker] if len(tickers) > 1 else frame).T.astype(float)
        part.index = part.index.astype(str)
        out[ticker] = part
    return out


def ratio(frame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def history(tickers, key, first_year, last_year) -> pd.DataFrame:
    """Daily closes with the S&P 500, fetched ten years at a time."""
    parts = []
    for first in range(first_year, last_year + 1, 10):
        toolkit = Toolkit(tickers, api_key=key, start_date=f"{first}-01-01", end_date=f"{min(first + 9, last_year)}-12-31", benchmark_ticker="^GSPC", **SOURCE)
        parts.append(toolkit.get_historical_data()["Close"][tickers + ["Benchmark"]])
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()].dropna().loc[:PRICES_END]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts > 240).all(), f"missing days {counts[counts <= 240].to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    toolkit = Toolkit(["HD", "LOW"], api_key=key, start_date="1985-01-01", end_date=STATEMENTS_END, **SOURCE)
    income = per_ticker(toolkit.get_income_statement(), ["HD", "LOW"])
    cash = per_ticker(toolkit.get_cash_flow_statement(), ["HD", "LOW"])
    balance = per_ticker(toolkit.get_balance_sheet_statement(), ["HD", "LOW"])

    # 1. revenue in billions of dollars per fiscal year (February to January, labelled by the year it starts)
    revenue = pd.DataFrame({ticker: income[ticker]["Revenue"] / 1e9 for ticker in income}).loc["1985":"2025"]
    passed = [{"x": "1989", "label": "Home Depot ahead"}]
    out["hdl-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Home Depot and Lowe's",
        "subtitle": "Billions of dollars per fiscal year from February to January, shown under the year in which it starts",
        "note": [
            "Both fiscal years end on a weekend day close to 31 January: 1989 is February 1989 to January 1990, and 2025 is the year to the end of January 2026.",
            "Home Depot's figures from 2006 leave out HD Supply, its wholesale arm for builders and contractors, which it sold in 2007; 2005 and earlier include it. The accounts in the data start with the year to January 1986.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "1985 to 2010", revenue.loc["1985":"2010"], NAMES, "number", 1, markers=passed), "label": "1985 to 2010"},
            {**chart("bar", "1985 to 2025", revenue, NAMES, "number", 1, markers=passed), "label": "1985 to 2025"},
        ],
    }
    facts["revenue bn"] = revenue.round(2).to_dict(orient="index")
    facts["revenue growth %"] = (revenue.pct_change() * 100).round(1).loc["1990":"2010"].to_dict(orient="index")

    # 2. operating margin, 1990 to 2010
    margin = pd.DataFrame({ticker: income[ticker]["Operating Income"] / income[ticker]["Revenue"] for ticker in income})
    gross = pd.DataFrame({ticker: income[ticker]["Gross Profit"] / income[ticker]["Revenue"] for ticker in income})
    margin_marks = [{"x": "2000", "label": "Nardelli arrives"}, {"x": "2006", "label": "Nardelli leaves"}]
    out["hdl-margin"] = {
        "type": "line",
        "title": "Operating margin of Home Depot and Lowe's",
        "subtitle": "Operating income as a percentage of revenue per fiscal year from February to January, shown under the year in which it starts, 1990 to 2010",
        "note": [
            "Operating income is revenue minus the cost of the goods sold and the costs of running the stores and the head office, before interest and tax.",
            "Robert Nardelli became Home Depot's chief executive in December 2000, in its fiscal year 2000, and left in January 2007, at the end of its fiscal year 2006.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        **chart("line", "", margin.loc["1990":"2010"], NAMES, "percent", 4, markers=margin_marks),
    }
    out["hdl-margin"]["title"] = "Operating margin of Home Depot and Lowe's"
    facts["operating margin %"] = (margin * 100).round(1).loc["1990":"2025"].to_dict(orient="index")
    facts["gross margin %"] = (gross * 100).round(1).loc["1995":"2010"].to_dict(orient="index")
    facts["net income bn"] = pd.DataFrame({t: income[t]["Net Income"] / 1e9 for t in income}).round(2).loc["1999":"2012"].to_dict(orient="index")

    # 3. share prices against the S&P 500, 2 January 1990 = 100
    daily = history(["HD", "LOW"], key, 1990, 2025)
    base = daily.index[0]
    rebased = daily / daily.loc[base] * 100
    price_names = {"HD": "Home Depot", "LOW": "Lowe's", "Benchmark": "S&P 500"}
    price_marks = [{"x": "2000-12-05", "label": "Nardelli arrives"}, {"x": "2007-01-03", "label": "Nardelli leaves"}, {"x": "2009-03-09", "label": "Market low"}]
    out["hdl-price"] = {
        "type": "tabs",
        "title": "Share price of Home Depot, Lowe's and the S&P 500",
        "subtitle": "Daily closing price, 2 January 1990 = 100, log scale",
        "note": [
            "Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.",
            "From 4 December 2000, the last close before Robert Nardelli was named chief executive, to 3 January 2007, the day he left, Home Depot's share price rose 1% and that of Lowe's 3.2 times.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "January 1990 to December 2010", rebased.loc[:"2010-12-31"], price_names, "number", 1, markers=price_marks, log=True), "label": "1990 to 2010"},
            {**chart("line", "January 1990 to December 2025", rebased, price_names, "number", 1, markers=price_marks, log=True), "label": "1990 to 2025"},
        ],
    }
    facts["price base"] = base
    for start, end in [("2000-12-04", "2007-01-03"), ("2000-12-04", "2006-12-29"), ("2006-12-29", "2009-03-09"), ("2007-01-03", "2010-12-31"), ("1990-01-02", "1999-12-31"), ("2010-12-31", "2025-12-31"), ("1990-01-02", "2025-12-31"), ("2009-03-09", "2025-12-31")]:
        a, b = daily.loc[:start].iloc[-1], daily.loc[:end].iloc[-1]
        facts[f"price ratio {start} to {end}"] = (b / a).round(3).to_dict()
    for ticker in ["HD", "LOW"]:
        s = daily[ticker]
        peak = s.loc["2004":"2007"].idxmax()
        low = s.loc[peak:"2010"].idxmin()
        facts[f"{ticker} boom peak and bust low"] = {"peak": peak, "low": low, "fall %": round((s[low] / s[peak] - 1) * 100, 1)}
        top = s.loc[:"2000"].idxmax()
        facts[f"{ticker} 1990s peak"] = {"day": top, "first close above": s.loc["2001":][s.loc["2001":] > s[top]].index[0]}

    # 4. capital spending and return on invested capital
    capex = pd.DataFrame({ticker: -cash[ticker]["Capital Expenditure"] / 1e9 for ticker in cash}).loc["2000":"2012"]
    roic = ratio(toolkit.ratios.get_return_on_invested_capital())
    out["hdl-capex"] = {
        "type": "tabs",
        "title": "Capital spending and return on invested capital of Home Depot and Lowe's",
        "subtitle": "Per fiscal year from February to January, shown under the year in which it starts",
        "note": [
            "Capital spending is the money spent on land, buildings, stores and equipment, from the cash flow statement. Return on invested capital is operating income after tax as a percentage of the average of shareholders' equity and debt at the start and end of the year.",
            "From 2019 debt includes the leases of stores and warehouses, which the accounting rules then brought onto the balance sheet. Large share buybacks left both companies with little or negative equity in some later years, which raises the return.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Capital spending, billions of dollars, 2000 to 2012", capex, NAMES, "number", 2), "label": "Capital spending"},
            {**chart("line", "Return on invested capital, 2000 to 2025", roic.loc["2000":"2025"], NAMES, "percent", 4), "label": "Return on invested capital"},
        ],
    }
    facts["capex bn"] = capex.round(2).to_dict(orient="index")
    facts["roic %"] = (roic * 100).round(1).loc["2000":"2025"].to_dict(orient="index")
    facts["debt bn"] = pd.DataFrame({t: balance[t]["Total Debt"] / 1e9 for t in balance}).round(2).loc["2004":"2010"].to_dict(orient="index")
    facts["equity bn"] = pd.DataFrame({t: balance[t]["Total Equity"] / 1e9 for t in balance}).round(2).loc["2004":"2010"].to_dict(orient="index")
    facts["cash flow columns"] = [c for c in cash["HD"].columns if "tock" in c or "ividend" in c]

    # 5. Then and Now: RH and Williams-Sonoma
    pair = Toolkit(["RH", "WSM"], api_key=key, start_date="2016-01-01", end_date=STATEMENTS_END, **SOURCE)
    pair_income = per_ticker(pair.get_income_statement(), ["RH", "WSM"])
    pair_cash = per_ticker(pair.get_cash_flow_statement(), ["RH", "WSM"])
    pair_balance = per_ticker(pair.get_balance_sheet_statement(), ["RH", "WSM"])
    pair_margin = pd.DataFrame({t: pair_income[t]["Operating Income"] / pair_income[t]["Revenue"] for t in pair_income}).loc["2017":"2025"]
    pair_daily = history(["RH", "WSM"], key, 2019, 2025).loc["2019-12-31":]
    pair_rebased = pair_daily / pair_daily.iloc[0] * 100
    pair_names = {"RH": "RH", "WSM": "Williams-Sonoma"}
    out["hdl-then-now"] = {
        "type": "tabs",
        "title": "Operating margin and share price of RH and Williams-Sonoma",
        "subtitle": "Operating margin per fiscal year from February to January, shown under the year in which it starts, 2017 to 2025; daily closing price, 31 December 2019 = 100",
        "note": [
            "Both fiscal years end close to 31 January, so 2025 is the year to the end of January 2026. Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.",
        ],
        "source": "Company filings and daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Operating margin, 2017 to 2025", pair_margin, pair_names, "percent", 4), "label": "Operating margin"},
            {**chart("line", "Share price, December 2019 to December 2025", pair_rebased, {**pair_names, "Benchmark": "S&P 500"}, "number", 1, log=True), "label": "Share price"},
        ],
    }
    facts["pair revenue bn"] = pd.DataFrame({t: pair_income[t]["Revenue"] / 1e9 for t in pair_income}).round(2).loc["2017":"2025"].to_dict(orient="index")
    facts["pair margin %"] = (pair_margin * 100).round(1).to_dict(orient="index")
    facts["pair debt bn"] = pd.DataFrame({t: pair_balance[t]["Total Debt"] / 1e9 for t in pair_balance}).round(2).loc["2019":"2025"].to_dict(orient="index")
    facts["pair cash flow"] = {t: pair_cash[t].loc["2020":"2025", [c for c in pair_cash[t].columns if "tock" in c]].div(1e9).round(2).to_dict(orient="index") for t in pair_cash}
    for t in ["RH", "WSM"]:
        s = pair_daily[t]
        top = s.idxmax()
        facts[f"{t} peak"] = {"day": top, "low after": s.loc[top:].idxmin(), "fall %": round((s.loc[top:].min() / s[top] - 1) * 100, 1)}
    facts["pair end"] = pair_rebased.iloc[-1].round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
