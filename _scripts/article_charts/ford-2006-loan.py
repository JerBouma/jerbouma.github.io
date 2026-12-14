"""The charts of /articles/ford-2006-loan.

Writes assets/data/article-charts/ford-2006-loan.json and nothing else. Prices, statements and bond yields
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY). The cash, debt and cash flow of Ford's Automotive sector are from its annual
reports, as the statements also include the loans of Ford Credit.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ford-2006-loan.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "ford-2006-loan"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END = "2006-11-24", "2025-12-31"  # the last close before the loan was announced
UNITED_START = "2019-12-31"

# Automotive sector, billions of dollars, as first reported in the annual reports for 2006 to 2012
YEARS = ["2005", "2006", "2007", "2008", "2009", "2010", "2011", "2012"]
CASH = dict(zip(YEARS, [25.1, 33.9, 34.6, 13.4, 25.5, 20.5, 22.9, 24.3]))
DEBT = dict(zip(YEARS, [17.9, 30.0, 26.9, 25.8, 34.4, 19.1, 13.1, 14.3]))
CASH_FLOW = {"2004": 1.2, "2005": -1.3, "2006": -5.6, "2007": 0.4, "2008": -19.5, "2009": -0.3, "2010": 4.4, "2011": 5.6}
RESTATED = {"2004": 3.038, "2005": 1.440}  # net income as restated in the annual report for 2006
DEBT_GAIN = 4.663  # gains on the debt reduction of 2009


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


def closes(ticker, start, blocks, common) -> pd.DataFrame:
    """Daily closes of the ticker and the S&P 500, fetched in blocks of years."""
    parts = []
    for first, last in blocks:
        toolkit = Toolkit([ticker], start_date=first, end_date=last, benchmark_ticker="^GSPC", **common)
        parts.append(toolkit.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "INDEX"}))
    frame = pd.concat(parts)
    frame.index = frame.index.astype(str)
    return frame[[ticker, "INDEX"]].dropna().loc[start:]


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "enforce_source": "FinancialModelingPrep"}
    toolkit = Toolkit(["F", "UAL"], start_date="2004-01-01", end_date=END, **common)
    income, sheet = toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()
    ford, ford_sheet = statement(income.loc["F"]) / 1e9, statement(sheet.loc["F"]) / 1e9

    # 1. the price of borrowing when Ford did it
    bonds = FixedIncome(start_date="2004-01-01", end_date="2010-12-31").get_moodys_corporate_bond_yields(period="monthly", spread=True, rounding=8)
    spread = bonds[["Baa"]].copy()
    spread.index = spread.index.astype(str).str[:7]
    spread = spread.loc["2004-01":"2010-12"]
    if spread["Baa"].abs().max() > 1:
        spread /= 100
    out["f06-spread"] = {
        **chart("line", "Extra yield on Baa corporate bonds", spread, {"Baa": "Baa over the 10-year Treasury"}, "percent", 4, area=True),
        "subtitle": "Moody's Baa corporate bond yield minus the 10-year US Treasury yield, percentage points, monthly averages, 2004 to 2010",
        "note": ["Baa is the lowest rating that counts as investment grade. Ford was rated well below that in 2006 and paid more, so the line shows how the market as a whole moved and not what Ford paid."],
        "source": "Moody's and Federal Reserve, via FRED",
    }

    # 2. cash, debt and cash flow of the carmaker
    sector = pd.DataFrame({"cash": CASH, "debt": DEBT})
    flow = pd.DataFrame({"flow": CASH_FLOW})
    out["f06-cash"] = {
        "type": "tabs",
        "title": "Cash, debt and cash flow of Ford's car business",
        "subtitle": "Automotive sector, billions of dollars, at the end of 2005 to 2012 and per year from 2004 to 2011",
        "note": [
            "Only the car business. Ford Credit borrows to lend to buyers and dealers, and with it Ford's total debt was $153 billion at the end of 2008. Cash includes securities that can be sold quickly and, up to 2007, part of a fund for retiree health care.",
            "The figures are the ones Ford first reported for each year. It later changed some of them by up to $1.6 billion, as it sold parts of the company and changed which joint ventures it counts.",
            "Operating cash flow is Ford's own measure. It is after investments in factories, and before the cost of job cuts, pension contributions and debt.",
        ],
        "source": "Ford Motor Company, annual reports for 2006 to 2012",
        "tabs": [
            tab("Cash and debt", chart("bar", "Cash and debt", sector, {"cash": "Cash", "debt": "Debt"}, "number", 1)),
            tab("Cash flow", chart("bar", "Operating cash flow", flow, {"flow": "Operating cash flow"}, "number", 1)),
        ],
    }

    # 3. net income
    profit = pd.DataFrame({"net": ford["Net Income before Deductions"]})
    for year, amount in RESTATED.items():
        profit.loc[year, "net"] = amount
    profit["without"] = profit["net"]
    profit.loc["2009", "without"] -= DEBT_GAIN
    out["f06-profit"] = {
        "type": "tabs",
        "title": "Ford's net income",
        "subtitle": "Billions of dollars per year, 2004 to 2012 and to 2025",
        "note": [
            "The whole company, including Ford Credit. 2004 and 2005 are as restated in the annual report for 2006, and the losses of 2007 and 2008 are as first reported; Ford later made them $0.1 billion larger.",
            "The second bar leaves out the gains of $4.7 billion on paying off debt in 2009. They are before tax, and Ford paid hardly any tax that year.",
            "The profit of 2011 includes a tax benefit of $12.4 billion, from tax losses that Ford expected to be able to use again.",
        ],
        "source": "Ford's annual reports, company filings via FinancialModelingPrep, data to fiscal 2025",
        "tabs": [
            tab("2004 to 2012", chart("bar", "Net income", profit.loc[:"2012"], {"net": "Net income", "without": "Without the gains on debt"}, "number", 3)),
            tab("2004 to 2025", chart("bar", "Net income", profit, {"net": "Net income"}, "number", 3)),
        ],
    }

    # 4. share price, number of shares and equity
    prices = closes("F", START, [("2006-01-01", "2010-12-31"), ("2011-01-01", "2017-12-31"), ("2018-01-01", END)], common)
    rebased = prices / prices.loc[START] * 100
    owners = pd.DataFrame({"shares": ford["Weighted Average Shares"], "equity": ford_sheet["Total Shareholder Equity"]})
    lines = {"F": "Ford", "INDEX": "S&P 500"}
    out["f06-price"] = {
        "type": "tabs",
        "title": "Ford's share price and number of shares",
        "subtitle": "Closing prices, 24 November 2006 = 100, to December 2010 and to December 2025; billions of shares, average per year, 2005 to 2012",
        "note": [
            "Prices leave out dividends. Ford paid none from 2007 to 2011 and has paid them since March 2012, so a shareholder earned more than the long tab shows. Each point is the last close of a week, or of a month in the long tab.",
            "The number of shares is the average over the year, without the shares that bonds could be converted into.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Price to 2010", chart("line", "Share price and index", last_of(rebased.loc[:"2010-12-31"], "W-FRI"), lines, "number", 1)),
            tab("Number of shares", chart("bar", "Number of shares", owners.loc["2005":"2012"], {"shares": "Shares"}, "ratio", 3)),
            tab("Price to 2025", chart("line", "Share price and index", last_of(rebased, "M"), lines, "number", 1)),
        ],
    }

    # 5. then and now: United Airlines
    united = pd.DataFrame({"cash": statement(sheet.loc["UAL"])["Cash and Short Term Investments"], "debt": statement(sheet.loc["UAL"])["Total Debt"]}).loc["2017":"2025"] / 1e9
    planes = closes("UAL", UNITED_START, [("2019-01-01", END)], common)
    flights = planes / planes.loc[UNITED_START] * 100
    out["f06-then-now"] = {
        "type": "tabs",
        "title": "United Airlines' cash, debt and share price",
        "subtitle": "Billions of dollars at the end of each year, 2017 to 2025; closing prices, 31 December 2019 = 100, to 31 December 2025",
        "note": ["Debt includes leases. Cash includes short-term investments. Each point of the share price is the last close of a month; United didn't pay a dividend in these years."],
        "source": "Company filings and daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Cash and debt", chart("bar", "Cash and debt", united, {"cash": "Cash", "debt": "Debt"}, "number", 3)),
            tab("Share price", chart("line", "Share price and index", last_of(flights, "M"), {"UAL": "United Airlines", "INDEX": "S&P 500"}, "number", 1)),
        ],
    }

    f, u = prices["F"], planes["UAL"]
    shares = owners["shares"]
    rise = f["2010-12-31"] / f[START]
    summary = {
        "spread": spread["Baa"].loc[["2006-11", "2006-12", "2008-09", "2008-11", "2008-12", "2009-02", "2010-12"]].to_dict() | {"max": (spread["Baa"].idxmax(), spread["Baa"].max()), "min": (spread["Baa"].idxmin(), spread["Baa"].min())},
        "cash": {"2008 without the 2006 borrowing": CASH["2008"] - 4.95 - 7.0, "net debt 2009": DEBT["2009"] - CASH["2009"]},
        "profit": profit.round(3).to_dict("index"),
        "three years": {"2006-2008": profit.loc["2006":"2008", "net"].sum()},
        "revenue": ford["Revenue"].round(1).to_dict(),
        "owners": owners.round(3).to_dict("index"),
        "prices": f.loc[[START, "2006-11-27", "2008-11-19", "2008-12-31", "2009-12-31", "2010-12-31", END]].to_dict() | {"low": (f.loc[:"2010"].idxmin(), f.min())},
        "rebased": rebased.loc[["2006-11-27", "2008-11-19", "2008-12-31", "2009-12-31", "2010-12-31", END]].round(1).to_dict("index"),
        "value": {"price": rise, "shares": shares["2010"] / shares["2006"], "value": rise * shares["2010"] / shares["2006"], "shares 2025": shares["2025"]},
        "united": united.round(2).to_dict("index"),
        "united price": u.loc[[UNITED_START, "2020-02-19", "2020-06-12", "2020-12-31", "2023-12-29", "2024-12-31", END]].to_dict() | {"low": (u.idxmin(), u.min())},
        "united rebased": flights.loc[["2020-06-12", "2020-12-31", "2023-12-29", END]].round(1).to_dict("index"),
        "united net income": (statement(income.loc["UAL"])["Net Income"] / 1e9).loc["2017":].round(2).to_dict(),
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
