"""The charts of /articles/tesla-first-profitable-year.

Writes assets/data/article-charts/tesla-first-profitable-year.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY). The regulatory credits are from Tesla's annual reports and quarterly updates,
as the statements don't list them separately.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tesla-first-profitable-year.py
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

SLUG = "tesla-first-profitable-year"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END = "2019-12-31", "2025-12-31"
CARVANA_LOW = "2022-12-27"

# automotive regulatory credits in millions of dollars
CREDITS = {"2017": 360, "2018": 419, "2019": 594, "2020": 1580, "2021": 1465, "2022": 1776, "2023": 1790, "2024": 2763, "2025": 1993}
QUARTERLY_CREDITS = {"2019Q3": 134, "2019Q4": 133, "2020Q1": 354, "2020Q2": 428, "2020Q3": 397, "2020Q4": 401, "2021Q1": 518, "2021Q2": 354, "2021Q3": 279, "2021Q4": 314}
# what Tesla reported as net income in 2020, before the $31 million it paid to buy out minority investors
REPORTED = 721
REPORTED_QUARTERS = {"2020Q3": 331, "2020Q4": 270}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def statement(frame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def last_of(frame, period) -> pd.DataFrame:
    """The first row and the last close of each week or month after it."""
    rest = frame.iloc[1:]
    return pd.concat([frame.iloc[:1], rest.groupby(pd.to_datetime(rest.index).to_period(period)).tail(1)])


def quarters(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [f"Q{label[-1]} {label[:4]}" for label in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "enforce_source": "FinancialModelingPrep"}

    yearly = Toolkit(["TSLA", "CVNA"], start_date="2010-01-01", end_date=END, benchmark_ticker="^GSPC", **common)
    income, cash_flow = yearly.get_income_statement(), yearly.get_cash_flow_statement()
    tesla, flows = statement(income.loc["TSLA"]), statement(cash_flow.loc["TSLA"])
    quarterly = Toolkit(["TSLA"], start_date="2016-01-01", end_date=END, quarterly=True, **common)
    q_income, q_flows, q_sheet = (statement(f().loc["TSLA"] if "TSLA" in f().index.get_level_values(0) else f()) for f in (quarterly.get_income_statement, quarterly.get_cash_flow_statement, quarterly.get_balance_sheet_statement))

    # 1. free cash flow and cash per quarter
    cash = pd.DataFrame({"fcf": q_flows["Free Cash Flow"], "cash": q_sheet["Cash and Short Term Investments"]}) / 1e9
    shown = quarters(cash.loc["2017Q1":"2020Q4"])
    out["tes-cash"] = {
        "type": "tabs",
        "title": "Tesla's free cash flow and cash",
        "subtitle": "Billions of dollars per quarter, and at the end of each quarter, Q1 2017 to Q4 2020",
        "note": ["Free cash flow is the cash from operations minus capital expenditure. Tesla's own figure for 2020 is $2.8 billion instead of $2.7 billion, as it leaves out the purchases of solar energy systems."],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            tab("Free cash flow", chart("bar", "Free cash flow", shown, {"fcf": "Free cash flow"}, "number", 3)),
            tab("Cash", chart("line", "Cash", shown, {"cash": "Cash and short-term investments"}, "number", 3, area=True)),
        ],
    }

    # 2. net income and regulatory credits
    profit = pd.DataFrame({"net": tesla["Net Income"] / 1e6, "credits": pd.Series(CREDITS, dtype=float)})
    profit.loc["2020", "net"] = REPORTED
    profit = profit.loc["2017":"2025"] / 1e3
    q_profit = pd.DataFrame({"net": q_income["Net Income"] / 1e6, "credits": pd.Series(QUARTERLY_CREDITS, dtype=float)}).loc["2019Q3":"2021Q4"]
    for quarter, amount in REPORTED_QUARTERS.items():
        q_profit.loc[quarter, "net"] = amount
    names = {"net": "Net income", "credits": "Regulatory credits"}
    out["tes-credits"] = {
        "type": "tabs",
        "title": "Tesla's net income and its sales of regulatory credits",
        "subtitle": "Billions of dollars per year, 2017 to 2021 and to 2025, and millions of dollars per quarter, Q3 2019 to Q4 2021",
        "note": [
            "The net income of 2020 is the $721 million that Tesla reported. Data providers often show $690 million, which is after $31 million for buying out minority investors.",
            "In 2020 Tesla earned $1.15 billion before tax, after an $838 million charge for Musk's stock options, which cost no cash. Without the credits that would have been a loss of about $0.4 billion, and without both the credits and that charge a profit of about $0.4 billion.",
            "The net income of 2023 includes a one-off, non-cash tax benefit of $5.9 billion.",
            "Regulatory credits are part of automotive revenue. They are shown before tax, so the two bars can't be subtracted exactly.",
        ],
        "source": "Tesla's annual reports and quarterly updates, company filings via FinancialModelingPrep, data to fiscal 2025",
        "tabs": [
            tab("2017 to 2021", chart("bar", "Per year", profit.loc[:"2021"], names, "number", 3)),
            tab("Per quarter", chart("bar", "Per quarter", quarters(q_profit), names, "number", 0)),
            tab("2017 to 2025", chart("bar", "Per year", profit, names, "number", 3)),
        ],
    }

    # 3. share price, and new shares against free cash flow
    frame = yearly.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "INDEX"})
    frame.index = frame.index.astype(str)
    prices = frame[["TSLA", "INDEX"]].dropna()
    rebased = (prices / prices.loc[START] * 100).loc[START:]
    funding = pd.DataFrame({"stock": flows["Common Stock Issued"], "fcf": flows["Free Cash Flow"]}).loc["2015":"2021"] / 1e9
    lines = {"TSLA": "Tesla", "INDEX": "S&P 500"}
    out["tes-price"] = {
        "type": "tabs",
        "title": "Tesla's share price, the S&P 500, and Tesla's sales of new shares",
        "subtitle": "Closing prices, 31 December 2019 = 100, to December 2020 and (log scale) to December 2025; billions of dollars per year, 2015 to 2021",
        "note": [
            "Prices are adjusted for share splits and leave out dividends; Tesla didn't pay any. Each point is the last close of a week, or of a month in the long tab.",
            "The sales of new shares of 2018 and 2021 are what employees paid for their options. Those of 2020 are the three public offerings.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Price in 2020", chart("line", "Share price and index", last_of(rebased.loc[:"2020-12-31"], "W-FRI"), lines, "number", 1)),
            tab("New shares and free cash flow", chart("bar", "New shares and free cash flow", funding, {"stock": "New shares sold", "fcf": "Free cash flow"}, "number", 3)),
            tab("Price to 2025", chart("line", "Share price and index", last_of(rebased, "M"), lines, "number", 1, log=True)),
        ],
    }

    # 4. operating margin, revenue and operating expenses
    results = pd.DataFrame({
        "margin": tesla["Operating Income"] / tesla["Revenue"],
        "without": (tesla["Operating Income"] - pd.Series(CREDITS, dtype=float) * 1e6) / (tesla["Revenue"] - pd.Series(CREDITS, dtype=float) * 1e6),
        "revenue": tesla["Revenue"] / 1e9, "gross": tesla["Gross Profit"] / 1e9, "operating": tesla["Operating Income"] / 1e9,
        "expenses": (tesla["Gross Profit"] - tesla["Operating Income"]) / 1e9,
    }).loc["2017":"2025"]
    out["tes-margin"] = {
        "type": "tabs",
        "title": "Tesla's operating margin and revenue",
        "subtitle": "Operating income as a share of revenue, with and without regulatory credits, and billions of dollars, 2017 to 2025",
        "note": ["For the line without credits, the credits are taken off both revenue and operating income. Credits cost Tesla next to nothing to make, as they come with cars that it sells anyway.", "Tesla delivered 499,647 cars in 2020 and 936,222 in 2021."],
        "source": "Tesla's annual reports, company filings via FinancialModelingPrep, data to fiscal 2025",
        "tabs": [
            tab("Operating margin", chart("line", "Operating margin", results, {"margin": "As reported", "without": "Without credits"}, "percent")),
            tab("Revenue", chart("bar", "Revenue", results, {"revenue": "Revenue"}, "number", 3)),
        ],
    }

    # 5. then and now: Carvana
    carvana = pd.DataFrame({"net": statement(cash_flow.loc["CVNA"])["Net Income"] / 1e9})
    carvana["without"] = carvana["net"]
    carvana.loc["2023", "without"] -= 0.878
    carvana = carvana.loc["2017":"2025"]
    used = frame[["CVNA", "INDEX"]].dropna()
    cars = (used / used.loc[CARVANA_LOW] * 100).loc[CARVANA_LOW:]
    out["tes-then-now"] = {
        "type": "tabs",
        "title": "Carvana's net income and share price",
        "subtitle": "Billions of dollars per year, 2017 to 2025; closing prices, 27 December 2022 = 100 (log scale), to 31 December 2025",
        "note": [
            "Net income is for the whole company, including the part that belongs to the holders of its other class of units. The second bar only leaves out the gain of $878 million on the exchange of debt in 2023.",
            "The share price starts at its lowest close. Prices are adjusted for the split of five for one of 8 May 2026, so the low of $3.72 is $0.74 in the data. Each point is the last close of a month.",
        ],
        "source": "Company filings and daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Net income", chart("bar", "Net income", carvana, {"net": "Net income", "without": "Without the gain on debt"}, "number", 3)),
            tab("Share price", chart("line", "Share price and index", last_of(cars, "M"), {"CVNA": "Carvana", "INDEX": "S&P 500"}, "number", 1, log=True)),
        ],
    }

    t = prices["TSLA"]
    c = used["CVNA"]
    year = cash.groupby(cash.index.str[:4])["fcf"].sum()
    shares = tesla["Weighted Average Shares Diluted"] / 1e9
    summary = {
        "cash": cash.round(3).to_dict("index"),
        "fcf": {**year.round(3).to_dict(), "2017Q1-2018Q2": cash.loc["2017Q1":"2018Q2", "fcf"].sum(), "2018Q3-2020Q2": cash.loc["2018Q3":"2020Q2", "fcf"].sum()},
        "profit": profit.round(3).assign(share=profit["credits"] / profit["net"]).to_dict("index"),
        "q_profit": q_profit.round(0).to_dict("index"),
        "four quarters to June 2020": q_profit.loc["2019Q3":"2020Q2"].sum().to_dict(),
        "results": results.round(4).to_dict("index"),
        "funding": funding.round(3).to_dict("index"),
        "prices": t.loc[[START, "2020-07-22", "2020-08-31", "2020-09-04", "2020-09-08", "2020-11-16", "2020-11-17", "2020-12-18", "2020-12-21", "2020-12-31", "2021-12-31", "2022-12-30", "2024-12-31", END]].to_dict(),
        "tops": {"to 2021": (t.loc[:"2021-12-31"].idxmax(), t.loc[:"2021-12-31"].max()), "low 2023": (t.loc["2021-12-31":].idxmin(), t.loc["2021-12-31":].min()), "all": (t.idxmax(), t.max()), "low 2019": (t.loc["2019"+"-01-01":"2019-12-31"].idxmin(), t.loc["2019-01-01":"2019-12-31"].min())},
        "rebased": rebased.loc[["2020-07-22", "2020-11-16", "2020-12-18", "2020-12-31", "2021-12-31", "2022-12-30", END]].round(0).to_dict("index"),
        "price to sales": {"2019": t[START] / (results["revenue"]["2019"] / shares["2019"]), "2020": t["2020-12-31"] / (results["revenue"]["2020"] / shares["2020"]), "sales per share": (results["revenue"]["2020"] / shares["2020"]) / (results["revenue"]["2019"] / shares["2019"]), "shares": shares.loc["2019":"2021"].to_dict()},
        "carvana": carvana.round(3).to_dict("index"),
        "carvana revenue": (statement(income.loc["CVNA"])["Revenue"] / 1e9).round(2).to_dict(),
        "carvana price": {**c.loc[[CARVANA_LOW, "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-05", "2025-12-08", "2025-12-19", "2025-12-22", END]].to_dict(), "low": (c.idxmin(), c.min()), "high to 2021": (c.loc[:"2021-12-31"].idxmax(), c.loc[:"2021-12-31"].max())},
        "carvana rebased": cars.loc[["2023-12-29", "2024-12-31", END]].round(0).to_dict("index"),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    for key, value in numbers.items():
        print(key)
        for row in value.items():
            print("  ", row)
