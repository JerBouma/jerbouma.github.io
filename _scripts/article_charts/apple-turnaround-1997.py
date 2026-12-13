"""The charts of /articles/apple-turnaround-1997.

Writes assets/data/article-charts/apple-turnaround-1997.json and nothing else. The annual
statements and daily prices of Apple and Nintendo and the S&P 500 come through the Finance
Toolkit and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/apple-turnaround-1997.py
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

SLUG = "apple-turnaround-1997"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "Apple annual reports (Form 10-K) via FinancialModelingPrep"
PRICES = "Daily closing prices via FinancialModelingPrep"
NINTENDO = "Nintendo annual reports via FinancialModelingPrep"

FISCAL_NOTE = "Apple's fiscal year ends on the last Saturday of September, so 1997 is the year to 26 September 1997."


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    apple = Toolkit(["AAPL"], api_key=key, start_date="1990-01-01", end_date="2007-12-31", benchmark_ticker="^GSPC")
    income = apple.get_income_statement().T.astype(float)
    balance = apple.get_balance_sheet_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance.index = balance.index.astype(str)
    income = income.loc["1990":"2007"]
    balance = balance.loc["1990":"2007"]

    # the same revenue up to the latest complete fiscal year, for the paragraph on where it stands
    recent = Toolkit(["AAPL"], api_key=key, start_date="1990-01-01", end_date="2026-12-31", benchmark_ticker=None)
    recent = recent.get_income_statement().T.astype(float)
    recent.index = recent.index.astype(str)
    recent = recent.loc["1990":"2026", ["Revenue", "Net Income"]]

    # 1. revenue and net income
    sales = pd.DataFrame({"revenue": income["Revenue"], "net": income["Net Income"]})
    out["aap-sales"] = {
        "type": "tabs",
        "title": "Revenue and net income of Apple",
        "subtitle": "Fiscal years 1990 to 2007 and, in the third tab, revenue to fiscal 2026 on a logarithmic axis, in US dollars",
        "note": [
            FISCAL_NOTE,
            "Net income is after tax and includes restructuring charges and other one-off items.",
            "The third tab has a logarithmic axis, on which equal distances are equal percentage changes.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", sales, {"revenue": "Revenue"}, "usd", 0)),
            tab("Net income", chart("bar", "Net income", sales, {"net": "Net income"}, "usd", 0)),
            tab("Revenue, 1990 to 2026", chart("line", "Revenue, 1990 to 2026", recent, {"Revenue": "Revenue"}, "usd", 0, log=True)),
        ],
    }

    # 2. margins and inventory
    margins = pd.DataFrame(
        {
            "gross": income["Gross Profit"] / income["Revenue"],
            "operating": income["Operating Income"] / income["Revenue"],
            "costs": (income["Gross Profit"] - income["Operating Income"]),
            "inventory": balance["Inventory"],
            "days": balance["Inventory"] / income["Cost of Goods Sold"] * 365,
        }
    )
    out["aap-margins"] = {
        "type": "tabs",
        "title": "Margins and inventory of Apple",
        "subtitle": "Apple Computer, fiscal years 1990 to 2007: gross and operating profit as a share of revenue; inventory at the end of the year in days of cost of sales",
        "note": [
            "Gross margin is revenue less the cost of the products sold, as a share of revenue. Operating margin also takes off research, selling and administrative costs and restructuring charges.",
            "Days of inventory is the inventory on the balance sheet at the end of the fiscal year divided by the cost of sales of that year, times 365.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Margins", chart("line", "Gross and operating margin", margins, {"gross": "Gross margin", "operating": "Operating margin"}, "percent", 4)),
            tab("Inventory", chart("bar", "Inventory in days of cost of sales", margins, {"days": "Days of inventory"}, "number", 1)),
        ],
    }

    # 3. cash and debt
    cash = pd.DataFrame({"cash": balance["Cash and Short Term Investments"], "debt": balance["Total Debt"]})
    out["aap-cash"] = chart(
        "line",
        "Cash and debt of Apple",
        cash,
        {"cash": "Cash and short-term investments", "debt": "Debt"},
        "usd",
        0,
        subtitle="Apple Computer, end of fiscal years 1990 to 2007, in US dollars",
        note=[
            FISCAL_NOTE,
            "Debt is short-term and long-term borrowing together.",
        ],
        source=FILINGS,
    )

    # 4. the share price against the S&P 500
    history = apple.get_historical_data()["Close"].astype(float)
    history.index = history.index.astype(str)
    prices = history.rename(columns={"AAPL": "apple", "Benchmark": "index"}).loc["1995-01-03":"2007-12-31"].dropna()
    rebased = prices.loc["1997-08-05":] / prices.loc["1997-08-05"] * 100
    out["aap-shares"] = {
        "type": "tabs",
        "title": "Share price of Apple and the S&P 500",
        "subtitle": "Daily closing prices without dividends, 5 August 1997 = 100: to the end of 2003, and to the end of 2007 on a logarithmic axis",
        "note": [
            "Both lines are set to 100 on 5 August 1997, the last close before the agreement with Microsoft was announced. Apple paid no dividend in these years, and the S&P 500 is shown without dividends.",
            "The second tab has a logarithmic axis, on which equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            tab("1997 to 2003", chart("line", "Apple and the S&P 500", rebased.loc[:"2003-12-31"], {"apple": "Apple", "index": "S&P 500"}, "number", 1)),
            tab("1997 to 2007", chart("line", "Apple and the S&P 500", rebased, {"apple": "Apple", "index": "S&P 500"}, "number", 1, log=True)),
        ],
    }

    # 5. then and now: Nintendo between the Wii and the Switch
    nintendo = Toolkit(["7974.T"], api_key=key, start_date="2005-01-01", end_date="2019-12-31", benchmark_ticker=None, convert_currency=False)
    n_income = nintendo.get_income_statement().T.astype(float)
    n_balance = nintendo.get_balance_sheet_statement().T.astype(float)
    # the statements are labelled with the calendar year in which the fiscal year starts: 2008 is the year to 31 March 2009
    n_income.index = [str(int(str(year)) + 1) for year in n_income.index]
    n_balance.index = [str(int(str(year)) + 1) for year in n_balance.index]
    japan = pd.DataFrame(
        {
            "revenue": n_income["Revenue"] / 1e9,
            "operating": n_income["Operating Income"] / 1e9,
            "cash": n_balance["Cash and Short Term Investments"] / 1e9,
        }
    ).loc["2006":"2019"]
    japan["months"] = japan["cash"] / japan["revenue"] * 12
    out["aap-then-now"] = {
        "type": "tabs",
        "title": "Revenue, operating income and cash of Nintendo",
        "subtitle": "Nintendo, fiscal years to 31 March of 2006 to 2019, in billions of Japanese yen",
        "note": [
            "Nintendo's fiscal year ends on 31 March, so 2017 is the year to 31 March 2017, the month in which the Switch went on sale.",
            "Cash is cash, deposits and short-term securities at the end of the fiscal year.",
        ],
        "source": NINTENDO,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", japan, {"revenue": "Revenue"}, "count", 1)),
            tab("Operating income", chart("bar", "Operating income", japan, {"operating": "Operating income"}, "count", 1)),
            tab("Cash", chart("bar", "Cash and short-term investments", japan, {"cash": "Cash and short-term investments"}, "count", 1)),
        ],
    }

    # the numbers the text uses
    close = prices["apple"]
    index = prices["index"]
    change = close.pct_change()
    r = income["Revenue"]
    n = income["Net Income"]

    def move(series, start, end):
        return round(series.loc[end] / series.loc[start] - 1, 4)

    to_date = recent["Revenue"]
    summary = {
        "revenue and net income 2026": (to_date["2026"] / 1e6, recent.loc["2026", "Net Income"] / 1e6),
        "revenue 2026 as a multiple of 1995": round(to_date["2026"] / to_date["1995"], 1),
        "years with lower revenue after 2005": [y for y in to_date.index if y > "2005" and to_date[y] < to_date[str(int(y) - 1)]],
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "revenue": (r / 1e6).round(0).to_dict(),
        "net income": (n / 1e6).round(0).to_dict(),
        "revenue 1995 to 1998, 1995 to 2001, 1998 to 2003, 2003 to 2007, 1995 to 2007": (move(r, "1995", "1998"), move(r, "1995", "2001"), move(r, "1998", "2003"), move(r, "2003", "2007"), move(r, "1995", "2007")),
        "revenue first above 1995": [y for y in r.index if y > "1995" and r[y] > r["1995"]][:1],
        "losses 1996+1997": n.loc["1996":"1997"].sum() / 1e6,
        "net margin": (n / r).round(4).to_dict(),
        "gross margin": margins["gross"].round(4).to_dict(),
        "operating margin": margins["operating"].round(4).to_dict(),
        "gross profit": (income["Gross Profit"] / 1e6).round(0).to_dict(),
        "operating income": (income["Operating Income"] / 1e6).round(0).to_dict(),
        "costs between gross and operating": (margins["costs"] / 1e6).round(0).to_dict(),
        "cost of sales": (income["Cost of Goods Sold"] / 1e6).round(0).to_dict(),
        "inventory": (margins["inventory"] / 1e6).round(0).to_dict(),
        "days of inventory": margins["days"].round(1).to_dict(),
        "cash": (cash["cash"] / 1e6).round(0).to_dict(),
        "debt": (cash["debt"] / 1e6).round(0).to_dict(),
        "equity": (balance["Total Shareholder Equity"] / 1e6).round(0).to_dict(),
        "150 as share of cash 1997": round(150e6 / cash.loc["1997", "cash"], 4),
        "cash in months of revenue 1997": round(cash.loc["1997", "cash"] / r["1997"] * 12, 2),
        "cash in months of revenue all": (cash["cash"] / r * 12).round(1).to_dict(),
        "close 5, 6 Aug 1997, change": (close.loc["1997-08-05"], close.loc["1997-08-06"], round(change.loc["1997-08-06"], 4)),
        "largest one-day rises and falls 1995-2007": (change.sort_values().tail(3).round(4).to_dict(), change.sort_values().head(3).round(4).to_dict()),
        "low 1995-2007": (close.min(), close.idxmin()),
        "rebased: low, 1997-12-23, 1998-12-31, 1999-12-31, 2000-03-22, 2000-09-28, 2000-09-29, 2003-04-17, 2003-12-31, 2007-12-31": {d: (round(rebased.loc[d, "apple"], 1), round(rebased.loc[d, "index"], 1)) for d in ["1997-12-23", "1998-12-31", "1999-12-31", "2000-03-22", "2000-09-28", "2000-09-29", "2003-04-17", "2003-12-31", "2007-12-31"]},
        "rebased max to 2003, date": (round(rebased["apple"].loc[:"2003-12-31"].max(), 1), rebased["apple"].loc[:"2003-12-31"].idxmax()),
        "rebased min after 2000-09-29 to 2003": (round(rebased["apple"].loc["2000-09-29":"2003-12-31"].min(), 1), rebased["apple"].loc["2000-09-29":"2003-12-31"].idxmin()),
        "20 Dec 1996 to 23 Dec 1997": (move(close, "1996-12-20", "1997-12-23"), move(index, "1996-12-20", "1997-12-23")),
        "end 1995 to 23 Dec 1997": (move(close, "1995-12-29", "1997-12-23"), move(index, "1995-12-29", "1997-12-23")),
        "6 Aug 1997 close to 23 Dec 1997": move(close, "1997-08-06", "1997-12-23"),
        "23 Dec 1997 to 22 Mar 2000, multiple": round(close.loc["2000-03-22"] / close.loc["1997-12-23"], 2),
        "22 Mar 2000 to 17 Apr 2003": (move(close, "2000-03-22", "2003-04-17"), move(index, "2000-03-22", "2003-04-17")),
        "17 Apr 2003 to 31 Dec 2007, multiple": (round(close.loc["2007-12-31"] / close.loc["2003-04-17"], 1), move(index, "2003-04-17", "2007-12-31")),
        "5 Aug 1997 to 31 Dec 2007, multiple": (round(close.loc["2007-12-31"] / close.loc["1997-08-05"], 1), round(index.loc["2007-12-31"] / index.loc["1997-08-05"], 2)),
        "5 Aug 1997 to 17 Apr 2003": (move(close, "1997-08-05", "2003-04-17"), move(index, "1997-08-05", "2003-04-17")),
        "cash from operations 1998 (m)": float(apple.get_cash_flow_statement().T.astype(float)["Cash Flow from Operations"].iloc[8]) / 1e6,
        "net cash in months of revenue 1997": round((cash.loc["1997", "cash"] - cash.loc["1997", "debt"]) / r["1997"] * 12, 2),
        "costs below gross profit as a share of gross profit 1997, 1998": (round(margins.loc["1997", "costs"] / income.loc["1997", "Gross Profit"], 4), round(margins.loc["1998", "costs"] / income.loc["1998", "Gross Profit"], 4)),
        "inventory released 1995 to 1998 (m)": (margins.loc["1995", "inventory"] - margins.loc["1998", "inventory"]) / 1e6,
        "ipod share of revenue 2007, of the rise 2003 to 2007": (round(8305e6 / r["2007"], 4), round((8305e6 - 345e6) / (r["2007"] - r["2003"]), 4)),
        "nintendo revenue (bn yen)": japan["revenue"].round(1).to_dict(),
        "nintendo operating (bn yen)": japan["operating"].round(1).to_dict(),
        "nintendo cash (bn yen)": japan["cash"].round(1).to_dict(),
        "nintendo cash in months of revenue": japan["months"].round(1).to_dict(),
        "nintendo revenue 2009 to 2017, 2017 to 2018, 2017 to 2019": (move(japan["revenue"], "2009", "2017"), round(japan.loc["2018", "revenue"] / japan.loc["2017", "revenue"], 2), round(japan.loc["2019", "revenue"] / japan.loc["2017", "revenue"], 2)),
        "nintendo operating losses 2012-2014": japan["operating"].loc["2012":"2014"].sum(),
        "nintendo debt max (bn yen)": n_balance["Total Debt"].max() / 1e9,
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
