"""The charts of /articles/nvidia-crypto-crash-2018.

Writes assets/data/article-charts/nvidia-crypto-crash-2018.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

The quarters of the Toolkit follow the calendar: 2018Q1 is Nvidia's quarter to 29 April 2018 and
2018Q4 the one to 27 January 2019. Ether trades in the weekend, so it has its own Toolkit object:
together with shares the weekend days would be filled with the price of Friday.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nvidia-crypto-crash-2018.py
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

SLUG = "nvidia-crypto-crash-2018"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
MONTHS = {1: "Apr", 2: "Jul", 3: "Oct", 4: "Jan"}
START, TOP, LOW = "2018-01-02", "2018-10-01", "2018-12-24"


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
    return frame.T.astype(float)


def named(frame) -> pd.DataFrame:
    """Quarters by the month in which Nvidia's quarter ends: 2018Q1 is Apr 2018, 2018Q4 is Jan 2019."""
    frame = frame.copy()
    frame.index = [f"{MONTHS[p.quarter]} {p.year + (p.quarter == 4)}" for p in frame.index]
    return frame


def weekly(frame) -> pd.DataFrame:
    return frame.groupby(pd.to_datetime(frame.index).to_period("W-FRI")).tail(1)


def closes(tickers, start, end, common) -> pd.DataFrame:
    toolkit = Toolkit(tickers, start_date=start, end_date=end, benchmark_ticker="^GSPC", **common)
    frame = toolkit.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "SP500"}).dropna()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "enforce_source": "FinancialModelingPrep"}

    nvidia = Toolkit(["NVDA"], start_date="2016-01-01", end_date="2026-01-31", quarterly=True, **common)
    income = statement(nvidia.get_income_statement())
    balance = statement(nvidia.get_balance_sheet_statement())
    days = statement(nvidia.ratios.get_days_of_inventory_outstanding())
    days = days[days.columns[0]]

    # 1. revenue and net income
    results = pd.DataFrame({"revenue": income["Revenue"] / 1e9, "net": income["Net Income"] / 1e9, "gross": income["Gross Profit"] / income["Revenue"]})
    period = results.loc["2017Q1":"2019Q4"]
    out["n18-revenue"] = {
        "type": "tabs",
        "title": "Nvidia's revenue, net income and gross margin",
        "subtitle": "Billions of dollars per quarter and gross profit as a share of revenue, quarters ending April 2017 to January 2020",
        "note": [
            "Nvidia's quarters end on the last Sunday of April, July, October and January. The months on the axis are those end dates.",
            "The cost of sales includes a charge of $57 million for older products in the quarter to October 2018 and write-downs of about $128 million in the quarter to January 2019. Net income in the quarter to October 2018 was helped by a tax benefit.",
        ],
        "source": "Company filings via FinancialModelingPrep; Nvidia's earnings calls for the notes",
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", named(period), {"revenue": "Revenue"}, "number", 3)),
            tab("Net income", chart("bar", "Net income", named(period), {"net": "Net income"}, "number", 3)),
            tab("Gross margin", chart("line", "Gross margin", named(period), {"gross": "Gross margin"}, "percent")),
        ],
    }

    # 2. ether against the shares
    shares = closes(["NVDA"], "2018-01-02", "2025-12-31", common)
    coin = Toolkit(["ETHUSD"], start_date="2018-01-01", end_date="2019-12-31", benchmark_ticker=None, **common)
    ether = coin.get_historical_data()["Close"].astype(float)
    ether = ether["ETHUSD"] if isinstance(ether, pd.DataFrame) else ether
    ether.index = ether.index.astype(str)
    both = pd.DataFrame({"NVDA": shares["NVDA"], "ETH": ether.reindex(shares.index)}).loc[START:"2018-12-31"]
    from_start = both / both.loc[START] * 100
    from_start = pd.concat([from_start.iloc[:1], weekly(from_start.iloc[1:])])
    from_top = (shares / shares.loc[TOP] * 100).loc[TOP:]
    out["n18-ether"] = {
        "type": "line",
        "title": "Price of ether and Nvidia's share price",
        "subtitle": "Weekly closing prices, 2 January 2018 = 100, to 31 December 2018",
        "note": ["Ether is the coin of the Ethereum network. Its price says something about what mining paid, but not all of it, as that also depended on how many others were mining and on the price of electricity."],
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2018",
        **{k: v for k, v in chart("line", "", from_start, {"ETH": "Ether", "NVDA": "Nvidia"}, "number", 1).items() if k != "title"},
    }

    # 3. inventory
    stock = pd.DataFrame({"inventory": balance["Inventory"] / 1e9, "days": days})
    out["n18-inventory"] = {
        "type": "tabs",
        "title": "Nvidia's inventory and days of inventory",
        "subtitle": "Billions of dollars at the end of each quarter, and days of sales at cost; quarters ending April 2017 to January 2020, and to January 2026 in the third tab",
        "note": [
            "Days of inventory is the average of the inventory at the start and the end of the quarter, divided by the cost of sales of that quarter and multiplied by the number of days.",
            "This is Nvidia's own inventory. Cards that were already sold to card makers and shops are not on its balance sheet. A part of the rise in 2018 comes from the start of production of the Turing chips.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to 25 January 2026",
        "tabs": [
            tab("Inventory", chart("bar", "Inventory", named(stock.loc["2017Q1":"2019Q4"]), {"inventory": "Inventory"}, "number", 3)),
            tab("Days", chart("line", "Days of inventory", named(stock.loc["2017Q1":"2019Q4"]), {"days": "Days of inventory"}, "number", 1)),
            tab("Days, 2017 to 2026", chart("line", "Days of inventory", named(stock.loc["2017Q1":"2025Q4"]), {"days": "Days of inventory"}, "number", 1)),
        ],
    }

    # 4. the share price against the index, and the price-to-earnings ratio
    value = statement(nvidia.models.get_enterprise_value_breakdown())
    trailing = income["Net Income"].rolling(4).sum()
    worth = pd.DataFrame({"cap": value["Market Capitalization"], "profit": trailing})
    worth["pe"] = worth["cap"] / worth["profit"]
    worth = worth.loc["2017Q1":"2019Q4"]
    out["n18-price"] = {
        "type": "tabs",
        "title": "Nvidia's share price, the S&P 500 and the price-to-earnings ratio",
        "subtitle": "Weekly closing prices, 1 October 2018 = 100, to 28 February 2020 and to 31 December 2025 (log scale); price-to-earnings ratio at the end of each quarter to January 2020",
        "note": [
            "Prices are adjusted for share splits and leave out dividends. The first point is the close of 1 October 2018, after that each point is the last close of the week. The second tab has a point per month.",
            "The price-to-earnings ratio is the market value at the end of Nvidia's quarter, with diluted shares, divided by the net income of the last four quarters. The ratios of 42 and 17 in the text are those on 1 October and 24 December 2018, with the last quarter that had ended by then, so they are further apart than the quarters in the chart.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("To February 2020", chart("line", "Share price and index", pd.concat([from_top.iloc[:1], weekly(from_top.loc[:"2020-02-28"].iloc[1:])]), {"NVDA": "Nvidia", "SP500": "S&P 500"}, "number", 1)),
            tab("To December 2025", chart("line", "Share price and index", from_top.groupby(from_top.index.str[:7]).tail(1), {"NVDA": "Nvidia", "SP500": "S&P 500"}, "number", 1, log=True)),
            tab("Price-to-earnings", chart("line", "Price-to-earnings ratio", named(worth), {"pe": "Price-to-earnings ratio"}, "multiple", 1)),
        ],
    }

    # 5. then and now: Enphase
    solar = Toolkit(["ENPH"], start_date="2021-01-01", end_date="2025-12-31", quarterly=True, **common)
    sales = statement(solar.get_income_statement())
    sun_days = statement(solar.ratios.get_days_of_inventory_outstanding())
    enphase = pd.DataFrame({"revenue": sales["Revenue"] / 1e6, "gross": sales["Gross Profit"] / sales["Revenue"], "net": sales["Net Income"] / 1e6, "days": sun_days[sun_days.columns[0]]}).loc["2022Q1":"2025Q4"]
    enphase.index = [f"Q{p.quarter} {p.year}" for p in enphase.index]
    sun = closes(["ENPH"], "2022-01-03", "2025-12-31", common)
    sun_index = (sun / sun.loc["2022-12-02"] * 100).loc["2022-12-02":]
    out["n18-then-now"] = {
        "type": "tabs",
        "title": "Enphase's revenue and share price",
        "subtitle": "Millions of dollars per quarter, 2022 to 2025; weekly closing prices, 2 December 2022 = 100, to 31 December 2025",
        "note": ["2 December 2022 had the highest closing price of Enphase's shares. Prices leave out dividends; Enphase didn't pay any."],
        "source": "Company filings and daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", enphase, {"revenue": "Revenue"}, "number", 1)),
            tab("Share price", chart("line", "Share price and index", weekly(sun_index), {"ENPH": "Enphase", "SP500": "S&P 500"}, "number", 1)),
        ],
    }

    daily = shares.pct_change()
    later = shares["NVDA"].loc["2018-12-26":]
    summary = {
        "results": results.loc["2017Q1":"2025Q4"].round(3).to_dict("index"),
        "stock": stock.loc["2017Q1":"2025Q4"].round(3).to_dict("index"),
        "receivables": (balance["Accounts Receivable"] / 1e9).loc["2018Q1":"2018Q4"].to_dict(),
        "worth": (worth / [1e9, 1e9, 1]).round(2).to_dict("index"),
        "top of 2018": {"NVDA": shares["NVDA"].loc[:"2018-12-31"].idxmax(), "ether": ether.loc[:"2018-12-31"].idxmax(), "ether low": ether.idxmin()},
        "ether change": {d: ether[d] / ether["2018-01-13"] - 1 for d in ["2018-08-16", TOP, "2018-12-31", ether.loc[:"2018-12-31"].idxmin()]},
        "shares since 2 Jan": {d: both.loc[d, "NVDA"] / both.loc[START, "NVDA"] - 1 for d in ["2018-01-12", "2018-08-16", TOP, "2018-12-31"]},
        "since top": from_top.loc[["2018-11-15", "2018-11-16", LOW, "2018-12-31", "2019-01-28", "2020-02-14", "2025-12-31"]].round(1).to_dict("index"),
        "low": {c: (from_top[c].loc[:"2019-12-31"].idxmin(), from_top[c].loc[:"2019-12-31"].min()) for c in from_top},
        "days": daily.loc[["2018-08-17", "2018-11-16", "2018-11-19", "2019-01-28"]].round(4).to_dict("index"),
        "back": {"day": later[later >= shares.loc[TOP, "NVDA"]].index[0]},
        "PE at top and low": {"top": shares.loc[TOP, "NVDA"] / value.loc["2018Q2", "Share Price"] * value.loc["2018Q2", "Market Capitalization"] / trailing["2018Q2"], "low": shares.loc[LOW, "NVDA"] / value.loc["2018Q3", "Share Price"] * value.loc["2018Q3", "Market Capitalization"] / trailing["2018Q3"]},
        "trailing profit": (trailing / 1e9).loc["2018Q1":"2020Q1"].to_dict(),
        "enphase": enphase.round(3).to_dict("index"),
        "enphase years": (sales[["Revenue", "Net Income"]].groupby(sales.index.year).sum() / 1e6).round(0).to_dict("index"),
        "enphase price": sun_index.loc[["2023-04-26", "2023-10-27", "2024-12-31", "2025-12-31"]].round(1).to_dict("index"),
        "enphase day": sun.pct_change().loc[["2023-04-26", "2023-10-27"]].round(4).to_dict("index"),
        "enphase top": {"day": sun["ENPH"].idxmax()},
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
