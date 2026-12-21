"""The charts of /articles/starbucks-reset-2008.

Writes assets/data/article-charts/starbucks-reset-2008.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/starbucks-reset-2008.py

Starbucks' fiscal year ends on the Sunday closest to 30 September. The yearly statements from
FinancialModelingPrep label each fiscal year by the calendar year in which it ends (fiscal 2008
is the year to 28 September 2008), so no relabelling is needed. The quarterly statements are
labelled by the calendar quarter in which each quarter ends (2008Q2 is the quarter to 29 June
2008, Starbucks' third fiscal quarter of 2008); the chart names them by the month in which they
end. Daily prices come from Yahoo Finance through the Toolkit.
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

SLUG = "starbucks-reset-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
FISCAL = "Starbucks' fiscal year ends on the Sunday closest to 30 September, so fiscal 2008 is the year from October 2007 to 28 September 2008."
MONTH = {"Q1": "Mar", "Q2": "Jun", "Q3": "Sep", "Q4": "Dec"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, **kwargs)


def prices(tickers, key, start, end) -> pd.DataFrame:
    tk = toolkit(tickers, key, start, end, benchmark_ticker="^GSPC", enforce_source="YahooFinance")
    close = tk.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end].dropna()


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. share price against the S&P 500, 4 January 2008 (last close before Schultz came back) = 100
    close = prices(["SBUX"], key, "2006-01-03", "2025-12-31")
    rebased = close / close.loc["2008-01-04"] * 100
    w = weekly(rebased)
    w_short = w.loc[:"2010-12-31"]

    def snap(day):
        """The first weekly date on or after an event, so the marker sits on a value of the axis."""
        return next(d for d in w.index if d >= day)

    c = close["SBUX"]
    record = c.loc[:"2007-12-31"].idxmax()
    low = c.loc["2008-01-01":"2010-12-31"].idxmin()
    out["sbx-price"] = {
        "type": "tabs",
        "title": "Share price of Starbucks against the S&P 500",
        "subtitle": "4 January 2008 = 100",
        "note": [
            "Both lines are set to 100 on 4 January 2008, the last close before Howard Schultz came back as chief executive, and show the last close of each week. Starbucks' price is adjusted for share splits, and neither line includes dividends.",
            "The longer tab uses a logarithmic scale, so the same distance up or down is the same percentage change.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2006 to 2010", "x": list(w_short.index), "series": [
                {"name": "Starbucks", "data": values(w_short["SBUX"], 1)},
                {"name": "S&P 500", "data": values(w_short["Benchmark"], 1)},
            ], "format": "number", "markers": [
                {"x": snap(record), "label": "Record"},
                {"x": snap("2008-01-07"), "label": "Schultz back"},
                {"x": snap("2008-07-01"), "label": "600 closures"},
            ]},
            {"type": "line", "label": "2006 to 2025", "x": list(w.index), "log": True, "series": [
                {"name": "Starbucks", "data": values(w["SBUX"], 1)},
                {"name": "S&P 500", "data": values(w["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": snap("2008-01-07"), "label": "Schultz back"}]},
        ],
    }
    facts["sbux record"] = [record, round(float(c.loc[record]), 3)]
    facts["sbux low 2008-10"] = [low, round(float(c.loc[low]), 3)]
    facts["record to end 2007 %"] = round(float(c.loc["2007-12-31"] / c.loc[record] - 1) * 100, 1)
    facts["sp500 record day to end 2007 %"] = round(float(close["Benchmark"].loc["2007-12-31"] / close["Benchmark"].loc[record] - 1) * 100, 1)
    facts["record to low %"] = round(float(c.loc[low] / c.loc[record] - 1) * 100, 1)
    facts["first day after return %"] = round(float(c.loc["2008-01-08"] / c.loc["2008-01-07"] - 1) * 100, 1)
    days = ["2006-12-29", "2007-12-31", "2008-07-01", low, "2009-12-31", "2010-12-31", "2012-12-31", "2019-12-31", "2025-12-31"]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in days}
    facts["sbux close"] = {d: round(float(c.loc[d]), 2) for d in ["2008-01-04", "2010-12-31", "2025-12-31"]}

    # 2. quarterly net income, quarters ending December 2006 to December 2010
    q = toolkit(["SBUX"], key, "2006-01-01", "2011-06-30", quarterly=True, enforce_source="FinancialModelingPrep")
    qi = q.get_income_statement().T.astype(float)
    qi.index = qi.index.astype(str)
    qi = qi.loc["2006Q4":"2010Q4"]
    labels = [f"{MONTH[i[-2:]]} {i[:4]}" for i in qi.index]
    out["sbx-quarters"] = {
        "type": "bar",
        "title": "Quarterly net income of Starbucks",
        "subtitle": "Quarters ending December 2006 to December 2010, millions of dollars",
        "note": [
            "Each quarter is named by the month in which it ends. Starbucks' fiscal year starts in October, so the quarter to June 2008 is the third quarter of fiscal 2008.",
            "Net income in the quarters to June and September 2008 and to March 2009 carries the costs of closing stores and cutting jobs.",
        ],
        "source": SOURCE,
        "x": labels,
        "series": [{"name": "Net income", "data": values(qi["Net Income"] / 1e6, 1)}],
        "format": "number",
        "markers": [{"x": "Mar 2008", "label": "Schultz back"}, {"x": "Jun 2008", "label": "600 closures"}],
    }
    facts["quarterly m"] = (qi[["Revenue", "Operating Income", "Net Income"]] / 1e6).round(1).set_axis(labels).to_dict()

    # 3 and 4. yearly accounts, fiscal 2003 to 2025
    y = toolkit(["SBUX"], key, "2002-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = y.get_income_statement().T.astype(float)
    cf = y.get_cash_flow_statement().T.astype(float)
    inc.index = inc.index.astype(str)
    cf.index = cf.index.astype(str)
    years = [str(i) for i in range(2003, 2026)]
    short = [str(i) for i in range(2003, 2013)]
    inc, cf = inc.loc[years], cf.loc[years]

    cash = pd.DataFrame({
        "Cash from operations": cf["Cash Flow from Operations"] / 1e9,
        "Capital expenditure": -cf["Capital Expenditure"] / 1e9,
    })
    out["sbx-cash"] = {
        "type": "bar",
        "title": "Cash from operations and capital expenditure of Starbucks",
        "subtitle": "Fiscal years 2003 to 2012, billions of dollars",
        "note": [
            "Capital expenditure is the money spent on new stores, refits, roasting plants and equipment. What is left of the cash from operations after it is the free cash flow. " + FISCAL,
        ],
        "source": SOURCE,
        "x": short,
        "series": [
            {"name": "Cash from operations", "data": values(cash.loc[short, "Cash from operations"], 3)},
            {"name": "Capital expenditure", "data": values(cash.loc[short, "Capital expenditure"], 3)},
        ],
        "format": "number",
        "markers": [{"x": "2008", "label": "Schultz back"}],
    }
    facts["cash bn"] = cash.round(3).to_dict()
    facts["free cash flow bn"] = (cash["Cash from operations"] - cash["Capital expenditure"]).round(3).to_dict()

    margin = inc["Operating Income"] / inc["Revenue"]
    out["sbx-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Starbucks",
        "subtitle": "Fiscal years, operating income as a share of revenue",
        "note": [
            "Operating margin is what is left of revenue after the cost of the coffee, the staff, the rent and the other costs of running the stores and the company. " + FISCAL,
            "Fiscal 2008 and 2009 carry the costs of the store closures and job cuts. Fiscal 2013 is negative because of a charge of about $2.8 billion after an arbitration ruling in favour of Kraft, which had sold Starbucks coffee in shops; fiscal 2020 shows the closures of the pandemic, and fiscal 2025 the costs of closing stores and cutting jobs again.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2003 to 2012", "x": short, "series": [{"name": "Operating margin", "data": values(margin.loc[short])}], "format": "percent",
             "markers": [{"x": "2008", "label": "Schultz back"}]},
            {"type": "line", "label": "2003 to 2025", "x": years, "series": [{"name": "Operating margin", "data": values(margin)}], "format": "percent",
             "markers": [{"x": "2008", "label": "Schultz back"}]},
        ],
    }
    facts["margin"] = margin.round(4).to_dict()
    facts["revenue bn"] = (inc["Revenue"] / 1e9).round(3).to_dict()
    facts["net income bn"] = (inc["Net Income"] / 1e9).round(3).to_dict()

    # 5. Then and Now: Under Armour after Kevin Plank came back, 13 March 2024 = 100
    ua = prices(["UAA"], key, "2024-01-02", "2025-12-31")
    ur = ua / ua.loc["2024-03-13"] * 100
    out["sbx-then-now"] = {
        "type": "line",
        "title": "Share price of Under Armour against the S&P 500",
        "subtitle": "13 March 2024 = 100, to 31 December 2025",
        "note": [
            "Both lines are set to 100 on 13 March 2024, the last close before the news that Kevin Plank would come back as chief executive. The prices are daily closes of the class A shares and leave out dividends.",
        ],
        "source": PRICES,
        "x": list(ur.index),
        "series": [
            {"name": "Under Armour", "data": values(ur["UAA"], 1)},
            {"name": "S&P 500", "data": values(ur["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2024-03-14", "label": "Plank named"}],
    }
    u = ua["UAA"]
    facts["uaa"] = {"2024-03-13": round(float(u.loc["2024-03-13"]), 2), "2024-03-14": round(float(u.loc["2024-03-14"]), 2),
                    "high": [u.loc["2024-03-14":].idxmax(), round(float(u.loc["2024-03-14":].max()), 2)],
                    "low": [u.loc["2024-03-14":].idxmin(), round(float(u.loc["2024-03-14":].min()), 2)],
                    "end": round(float(u.iloc[-1]), 2)}
    facts["uaa rebased"] = {d: ur.loc[d].round(1).to_dict() for d in ["2024-03-14", facts["uaa"]["high"][0], facts["uaa"]["low"][0], "2025-12-31"]}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
