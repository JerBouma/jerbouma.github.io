"""The charts of /articles/nokia-decline-smartphones.

Writes assets/data/article-charts/nokia-decline-smartphones.json and nothing else. The daily prices
of Nokia, the Euro Stoxx 50, Fossil and the S&P 500 and the yearly statements come through the
Finance Toolkit and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).
Sales, profit and units of the phone division aren't in that source, so they are taken from Nokia's
annual reports (Form 20-F) for 2006 to 2013, and iPhone units from Apple's Form 10-K for 2010 and 2012.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nokia-decline-smartphones.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "nokia-decline-smartphones"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

YEARS = [str(year) for year in range(2006, 2014)]
# Devices & Services in millions of euros; 2013 is the part sold to Microsoft
PHONES = pd.DataFrame(
    {
        "sales": [33684, 37705, 35099, 27853, 29134, 23943, 15686, 10735],
        "profit": [4865, 7584, 5816, 3314, 3540, 884, -1100, -590],
        "units": [347.5, 437.1, 468.4, 431.8, 452.9, 417.1, 335.6, np.nan],
    },
    index=YEARS,
)
# smartphones sold in millions, Nokia per calendar year and Apple per fiscal year to September
SMART = pd.DataFrame(
    {"nokia": [60.6, 67.8, 100.3, 77.3, 35.1], "iphone": [11.627, 20.731, 39.989, 72.293, 125.046]},
    index=[str(year) for year in range(2008, 2013)],
)
NOKIA_REPORTS = "Nokia annual reports (Form 20-F) for 2006 to 2013"

PEAK = pd.Timestamp("2007-11-07")
LOW = pd.Timestamp("2012-07-18")
SALE = pd.Timestamp("2014-04-25")
WATCH = pd.Timestamp("2015-04-24")
LATEST = pd.Timestamp("2025-12-31")
FOSSIL_END = pd.Timestamp("2024-12-31")


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def days(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [str(d.date()) for d in frame.index]
    return frame


def weekly(frame) -> pd.DataFrame:
    return frame.groupby(frame.index.to_period("W-FRI")).tail(1)


def closes(toolkit, names) -> pd.DataFrame:
    prices = toolkit.get_historical_data()["Close"].astype(float).rename(columns=names).dropna()
    prices.index = pd.to_datetime(prices.index.astype(str))
    return prices


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    toolkit = Toolkit(["NOKIA.HE"], api_key=key, start_date="2003-01-01", end_date="2014-12-31", benchmark_ticker="^STOXX50E", convert_currency=False, enforce_source="FinancialModelingPrep")

    # 1. the share price, with its own download to the end of 2025 for the third tab
    long = Toolkit(["NOKIA.HE"], api_key=key, start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker="^STOXX50E", convert_currency=False, enforce_source="FinancialModelingPrep")
    since = closes(long, {"NOKIA.HE": "nokia", "Benchmark": "index"})
    since_rebased = since / since.loc[PEAK] * 100
    prices = closes(toolkit, {"NOKIA.HE": "nokia", "Benchmark": "index"})
    rebased = prices / prices.loc[PEAK] * 100
    names = {"nokia": "Nokia", "index": "Euro Stoxx 50"}
    out["nok-price"] = {
        "type": "tabs",
        "title": "Share price of Nokia and the Euro Stoxx 50",
        "subtitle": "Closing prices in euros, 7 November 2007 = 100, weekly from January 2007 to April 2014, daily for 2011 and, in the third tab, weekly to December 2025",
        "note": [
            "Both lines are set to 100 on 7 November 2007, Nokia's highest close after 2001. Its record of €64.88 dates from June 2000. Dividends are left out.",
            "The first tab ends on 25 April 2014, the day Nokia handed its phone business to Microsoft.",
        ],
        "source": "Daily closing prices in Helsinki and of the Euro Stoxx 50 via FinancialModelingPrep",
        "tabs": [
            tab("2007 to 2014", chart("line", "Weekly closing prices", days(weekly(rebased.loc["2007-01-01":SALE])), names, "number", 1)),
            tab("2011", chart("line", "Daily closing prices", days(rebased.loc["2011-01-01":"2011-12-31"]), names, "number", 1)),
            tab("2007 to 2025", chart("line", "Weekly closing prices to 2025", days(weekly(since_rebased.loc["2007-01-01":LATEST])), names, "number", 1)),
        ],
    }

    # 2. units and the average price
    phones = PHONES.copy()
    phones["price"] = phones["sales"] / phones["units"]
    phones["margin"] = phones["profit"] / phones["sales"]
    out["nok-units"] = {
        "type": "tabs",
        "title": "Nokia phones sold and their average price",
        "subtitle": "Millions of phones per year, and net sales of the phone division divided by that number, in euros, 2006 to 2012",
        "note": [
            "The phone division is Devices & Services, which Nokia formed in 2008 and restated back to 2006. Its sales include services and patent income, so the average price is up to €2 above the one Nokia reports.",
            "Phones made by partners under licence aren't included. Nokia stopped publishing yearly units when it agreed to sell the division, so 2012 is the last year.",
        ],
        "source": NOKIA_REPORTS,
        "tabs": [
            tab("Phones sold", chart("bar", "Phones sold", phones.loc["2006":"2012"], {"units": "Phones sold"}, "number", 1)),
            tab("Average price", chart("bar", "Average price per phone", phones.loc["2006":"2012"], {"price": "Average price"}, "number", 1)),
        ],
    }

    # 3. smartphones
    out["nok-smartphones"] = {
        "type": "line",
        "title": "Smartphones sold by Nokia and Apple",
        "subtitle": "Millions per year, 2008 to 2012, Nokia per calendar year and Apple per fiscal year to the end of September",
        "x": list(SMART.index),
        "series": [{"name": "Nokia", "data": values(SMART["nokia"], 1)}, {"name": "iPhone", "data": values(SMART["iphone"], 1)}],
        "format": "number",
        "note": [
            "Until 2010 Nokia counted 'converged mobile devices', which are smartphones and mobile computers. From 2011 it counted the Smart Devices unit, which would have sold 103.6 million in 2010 where the older definition gives 100.3 million.",
            "Apple's fiscal year ends in the last week of September, so its figures run three months ahead of Nokia's.",
        ],
        "source": "Nokia annual reports (Form 20-F) for 2009 to 2012; Apple annual reports (Form 10-K) for 2010 and 2012",
    }

    # 4. sales and profit of the division
    out["nok-division"] = {
        "type": "tabs",
        "title": "Net sales and operating profit of Nokia's phone division",
        "subtitle": "Billions of euros per year, 2006 to 2013, and operating profit as a share of net sales",
        "note": [
            "2006 to 2012 are Devices & Services as Nokia reported it in the following year. 2013 is the part sold to Microsoft, which leaves out the patent income. On that basis 2012 would be €15.2 billion instead of €15.7 billion.",
        ],
        "source": NOKIA_REPORTS,
        "tabs": [
            tab("Net sales", chart("bar", "Net sales", phones / 1000, {"sales": "Net sales"}, "number", 2)),
            tab("Operating profit", chart("bar", "Operating profit", phones / 1000, {"profit": "Operating profit"}, "number", 2)),
            tab("Operating margin", chart("bar", "Operating margin", phones, {"margin": "Operating margin"}, "percent")),
        ],
    }

    # 5. the cash
    income = statement(toolkit.get_income_statement())
    balance = statement(toolkit.get_balance_sheet_statement()) / 1e9
    cash_flow = statement(toolkit.get_cash_flow_statement()) / 1e9
    cash = pd.DataFrame(
        {
            "bought": cash_flow["Common Stock Purchased"].abs(),
            "dividends": cash_flow["Common Dividends Paid"].abs(),
            "fcf": cash_flow["Free Cash Flow"],
            "cash": balance["Cash and Short Term Investments"],
            "debt": balance["Total Debt"],
        }
    ).loc["2003":"2013"]
    out["nok-cash"] = {
        "type": "tabs",
        "title": "Nokia's payments to shareholders, cash flow and debt",
        "subtitle": "Billions of euros, whole company, per year and at the end of the year, 2003 to 2013",
        "note": [
            "These are the figures of the whole group, including the network business Nokia shared with Siemens from 2007. Free cash flow is the cash from operations minus capital spending.",
            "Cash includes short-term investments that can be sold quickly.",
        ],
        "source": "Nokia yearly statements via FinancialModelingPrep",
        "tabs": [
            tab("Paid to shareholders", chart("bar", "Share buybacks and dividends", cash, {"bought": "Shares bought back", "dividends": "Dividends"}, "number", 2, stack=True)),
            tab("Free cash flow", chart("bar", "Free cash flow", cash, {"fcf": "Free cash flow"}, "number", 2)),
            tab("Cash and debt", chart("bar", "Cash and debt at the end of the year", cash, {"cash": "Cash and short-term investments", "debt": "Debt"}, "number", 2)),
        ],
    }

    # 6. then and now: Fossil
    fossil = Toolkit(["FOSL"], api_key=key, start_date="2012-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    f_prices = closes(fossil, {"FOSL": "fossil", "Benchmark": "index"})
    f_rebased = f_prices / f_prices.loc[WATCH] * 100
    f_income = statement(fossil.get_income_statement())
    accounts = pd.DataFrame(
        {
            "revenue": f_income["Revenue"] / 1e9,
            "operating": f_income["Operating Income"] / 1e6,
            "gross": f_income["Gross Profit"] / f_income["Revenue"],
        }
    ).loc["2012":"2024"]
    out["nok-then-now"] = {
        "type": "tabs",
        "title": "Fossil Group: share price, revenue and operating income",
        "subtitle": "Weekly closing prices, 24 April 2015 = 100, January 2014 to December 2024; revenue in billions and operating income in millions of dollars per fiscal year, 2012 to 2024",
        "note": [
            "Both lines in the first tab are set to 100 on 24 April 2015, the day the Apple Watch went on sale. Dividends are left out; Fossil paid none.",
            "Fossil's fiscal year ends on the Saturday closest to 31 December. The operating loss of 2017 includes large write-downs of goodwill and brand names.",
        ],
        "source": "Daily closing prices on Nasdaq and of the S&P 500, and Fossil's yearly statements, via FinancialModelingPrep",
        "tabs": [
            tab("Share price", chart("line", "Fossil and the S&P 500", days(weekly(f_rebased.loc["2014-01-01":FOSSIL_END])), {"fossil": "Fossil", "index": "S&P 500"}, "number", 1)),
            tab("Revenue", chart("bar", "Revenue", accounts, {"revenue": "Revenue"}, "number", 2)),
            tab("Operating income", chart("bar", "Operating income", accounts, {"operating": "Operating income"}, "number", 0)),
        ],
    }

    # the numbers the text uses
    n = prices["nokia"]
    log = np.log

    def split(a, b):
        total = log(phones["sales"][b] / phones["sales"][a])
        return {"sales": phones["sales"][b] / phones["sales"][a] - 1, "units": phones["units"][b] / phones["units"][a] - 1, "price": phones["price"][b] / phones["price"][a] - 1, "share_price": log(phones["price"][b] / phones["price"][a]) / total}

    eps = income["Net Income"] / income["Weighted Average Shares Diluted"]
    eps_2007 = (income["Net Income"]["2007"] - 1.879e9) / income["Weighted Average Shares Diluted"]["2007"]
    p07, p10 = n.loc["2007-12-28"], n.loc["2010-12-30"]
    summary = {
        "2025": {"close": since["nokia"].iloc[-1], "date": str(since.index[-1].date()), "rebased": since_rebased.iloc[-1].round(1).tolist()},
        "price": {d: [n.loc[d], *rebased.loc[d].round(1).tolist()] for d in ["2007-01-09", "2007-11-07", "2007-12-28", "2010-12-30", "2011-02-10", "2011-02-11", "2012-07-18", "2013-09-02", "2013-09-03", "2014-04-25"]},
        "moves": n.pct_change().loc[["2011-02-11", "2011-05-31", "2013-09-03"]].round(4).tolist(),
        "peak_low": [n.loc["2002":].idxmax(), n.loc["2007":].idxmin()],
        "before_memo": (n.loc[PEAK] - n.loc["2011-02-10"]) / (n.loc[PEAK] - n.loc[LOW]),
        "eps": [eps["2007"], eps_2007, eps["2010"]],
        "pe": [p07 / eps["2007"], p07 / eps_2007, p10 / eps["2010"]],
        "eps_share": log(eps["2010"] / eps_2007) / log(p10 / p07),
        "07-10": split("2007", "2010"), "10-12": split("2010", "2012"),
        "phones": phones.round(3).to_dict(),
        "cash": cash.round(2).to_dict(),
        "paid": cash.loc["2003":"2008", ["bought", "dividends", "fcf"]].sum().to_dict(),
        "bought0708": cash.loc["2007":"2008", "bought"].sum(),
        "avgprice0708": n.loc["2007":"2008"].mean(),
        "fossil": {d: [f_prices.loc[d, "fossil"], *f_rebased.loc[d].round(1).tolist()] for d in ["2014-09-09", "2015-04-24", "2024-01-26", "2024-12-31"]},
        "fossil_accounts": accounts.round(3).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, default=str))
