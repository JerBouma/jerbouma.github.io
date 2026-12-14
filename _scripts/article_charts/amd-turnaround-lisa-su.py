"""The charts of /articles/amd-turnaround-lisa-su.

Writes assets/data/article-charts/amd-turnaround-lisa-su.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

Rolls-Royce's statements come back in pence, so they are divided by 100 to get pounds.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/amd-turnaround-lisa-su.py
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

SLUG = "amd-turnaround-lisa-su"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
LOW, TOP, END = "2015-07-27", "2021-11-29", "2025-12-31"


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


def weekly(frame) -> pd.DataFrame:
    """The first row and the last close of each week after it."""
    rest = frame.iloc[1:]
    return pd.concat([frame.iloc[:1], rest.groupby(pd.to_datetime(rest.index).to_period("W-FRI")).tail(1)])


def monthly(frame) -> pd.DataFrame:
    rest = frame.iloc[1:]
    return pd.concat([frame.iloc[:1], rest.groupby(rest.index.str[:7]).tail(1)])


def quarters(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [f"Q{p.quarter} {p.year}" for p in frame.index]
    return frame


def closes(tickers, start, benchmark, common) -> pd.DataFrame:
    toolkit = Toolkit(tickers, start_date=start, end_date=END, benchmark_ticker=benchmark, **common)
    frame = toolkit.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "INDEX"}).dropna()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "enforce_source": "FinancialModelingPrep"}

    years = Toolkit(["AMD", "INTC"], start_date="2010-01-01", end_date=END, **common)
    income, balance = years.get_income_statement(), years.get_balance_sheet_statement()
    amd, intel = statement(income.loc["AMD"]), statement(income.loc["INTC"])
    sheet = statement(balance.loc["AMD"])
    for frame in (amd, intel, sheet):
        frame.index = frame.index.astype(str)

    # 1. equity, cash and debt
    health = pd.DataFrame({"equity": sheet["Total Equity"], "cash": sheet["Cash and Short Term Investments"], "debt": sheet["Total Debt"]}) / 1e9
    shown = health.loc["2010":"2021"]
    out["amd-balance"] = {
        "type": "tabs",
        "title": "AMD's equity, cash and debt",
        "subtitle": "Billions of dollars at the end of each fiscal year, 2010 to 2021",
        "note": [
            "Equity is what the company owns minus what it owes, at the values in the accounts. AMD's fiscal years end on the last Saturday of December. Cash includes short-term investments.",
            "The chart stops in 2021, as equity went from $7.5 billion to $54.8 billion in 2022, when AMD paid for Xilinx with new shares.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            tab("Equity", chart("bar", "Equity", shown, {"equity": "Equity"}, "number", 3)),
            tab("Cash and debt", chart("line", "Cash and debt", shown, {"cash": "Cash", "debt": "Debt"}, "number", 3)),
        ],
    }

    # 2. gross margin, revenue and operating income
    results = pd.DataFrame({
        "revenue": amd["Revenue"] / 1e9, "operating": amd["Operating Income"] / 1e9, "net": amd["Net Income"] / 1e9,
        "research": amd["Research and Development Expenses"] / 1e9, "intel research": intel["Research and Development Expenses"] / 1e9,
        "gross": amd["Gross Profit"] / amd["Revenue"], "intel gross": intel["Gross Profit"] / intel["Revenue"],
    })
    shown = results.loc["2012":"2025"]
    out["amd-margin"] = {
        "type": "tabs",
        "title": "Gross margin of AMD and Intel, and AMD's revenue and operating income",
        "subtitle": "Gross profit as a share of revenue, and billions of dollars, fiscal years 2012 to 2025",
        "note": [
            "AMD's margin includes a charge of $340 million in 2016 for changing its contract with GlobalFoundries, its former factories. Without it the margin of that year would have been 31%.",
            "From 2022 AMD writes off what it paid for Xilinx's technology and customers. That lowered operating income by $3.5 billion in 2022, of which $1.4 billion is in the gross margin.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to fiscal 2025",
        "tabs": [
            tab("Gross margin", chart("line", "Gross margin", shown, {"gross": "AMD", "intel gross": "Intel"}, "percent")),
            tab("Revenue", chart("bar", "Revenue", shown, {"revenue": "Revenue"}, "number", 3)),
            tab("Operating income", chart("bar", "Operating income", shown, {"operating": "Operating income"}, "number", 3)),
        ],
    }

    # 3. share price and price-to-sales
    quarterly = Toolkit(["AMD", "INTC"], start_date="2013-01-01", end_date=END, quarterly=True, **common)
    accounts = statement(quarterly.get_income_statement().loc["AMD"])
    breakdown = quarterly.models.get_enterprise_value_breakdown()
    cap = pd.DataFrame({t: statement(breakdown.loc[t])["Market Capitalization"] for t in ("AMD", "INTC")}) / 1e9
    sales = accounts["Revenue"].rolling(4).sum() / 1e9
    profit = accounts["Net Income"].rolling(4).sum() / 1e9
    shares = accounts["Weighted Average Shares Diluted"] / 1e9
    worth = cap.assign(multiple=cap["AMD"] / sales).loc["2014Q4":"2025Q4"]
    prices = closes(["AMD", "INTC"], "1988-03-07", "^GSPC", common)
    rebased = (prices / prices.loc[LOW] * 100).loc[LOW:]
    out["amd-price"] = {
        "type": "tabs",
        "title": "AMD's share price, the S&P 500 and AMD's price-to-sales ratio",
        "subtitle": "Closing prices, 27 July 2015 = 100 (log scale), to 31 December 2021 and to 31 December 2025; market value divided by the revenue of the last four quarters",
        "note": [
            "Prices are adjusted for share splits and leave out dividends; AMD didn't pay any. The first point is the close of 27 July 2015, the lowest since at least 1988, where the data starts. After that each point is the last close of a week, or of a month in the second tab.",
            "The price-to-sales ratio is at the end of each quarter, with diluted shares. The ratios of 0.27 and 13.4 in the text are those on the two days themselves, with the last quarter that had ended by then.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("To December 2021", chart("line", "Share price and index", weekly(rebased.loc[:"2021-12-31"]), {"AMD": "AMD", "INDEX": "S&P 500"}, "number", 1, log=True)),
            tab("To December 2025", chart("line", "Share price and index", monthly(rebased), {"AMD": "AMD", "INDEX": "S&P 500"}, "number", 1, log=True)),
            tab("Price-to-sales", chart("line", "Price-to-sales ratio", quarters(worth), {"multiple": "Price-to-sales ratio"}, "multiple", 2)),
        ],
    }

    # 4. market value against Intel
    out["amd-value"] = {
        "type": "tabs",
        "title": "Market value of AMD and Intel",
        "subtitle": "Billions of dollars at the end of each quarter, Q4 2014 to Q4 2022 and to Q4 2025",
        "note": [
            "Market value is the share price times the average number of diluted shares in the quarter. The new shares for Xilinx came halfway through the first quarter of 2022, so they only count in full from the second quarter.",
            "The values on single days in the text use the number of shares that had been issued on that day.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("2014 to 2022", chart("line", "Market value", quarters(worth.loc[:"2022Q4"]), {"AMD": "AMD", "INTC": "Intel"}, "number", 1)),
            tab("2014 to 2025", chart("line", "Market value", quarters(worth), {"AMD": "AMD", "INTC": "Intel"}, "number", 1)),
        ],
    }

    # 5. then and now: Rolls-Royce
    british = Toolkit(["RR.L"], start_date="2017-01-01", end_date=END, benchmark_ticker="^FTSE", **common)
    earned, owned = statement(british.get_income_statement()), statement(british.get_balance_sheet_statement())
    rolls = pd.DataFrame({
        "revenue": earned["Revenue"] / 1e11, "gross": earned["Gross Profit"] / earned["Revenue"], "net": earned["Net Income"] / 1e11,
        "equity": owned["Total Equity"] / 1e11, "shares": earned["Weighted Average Shares Diluted"] / 1e9,
    })
    rolls.index = rolls.index.astype(str)
    engine = closes(["RR.L"], "2021-01-04", "^FTSE", common)
    flight = engine / engine.iloc[0] * 100
    out["amd-then-now"] = {
        "type": "tabs",
        "title": "Rolls-Royce's share price, gross margin and equity",
        "subtitle": "Weekly closing prices, 4 January 2021 = 100, to 31 December 2025; gross profit as a share of revenue and equity in billions of pounds, 2017 to 2025",
        "note": ["The chart of the share price starts after the sale of new shares of October and November 2020, as that changed the number of shares from 1.9 billion to 8.4 billion. Prices leave out dividends. The figures are the reported ones, and not the 'underlying' profit that Rolls-Royce also publishes."],
        "source": "Company filings and daily prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Share price", chart("line", "Share price and index", weekly(flight), {"RR.L": "Rolls-Royce", "INDEX": "FTSE 100"}, "number", 1)),
            tab("Gross margin", chart("line", "Gross margin", rolls, {"gross": "Gross margin"}, "percent")),
            tab("Equity", chart("bar", "Equity", rolls, {"equity": "Equity"}, "number", 2)),
        ],
    }

    def split(day_from, day_to, price, per_share):
        """The change of the price as that of the sales per share times that of the price-to-sales ratio."""
        multiple = {d: price[d] / s for d, s in zip((day_from, day_to), per_share)}
        return {"price": price[day_to] / price[day_from], "sales per share": per_share[1] / per_share[0], "multiple": multiple, "multiple change": multiple[day_to] / multiple[day_from]}

    per_share = sales / shares
    after = prices["AMD"].loc[LOW:]
    rolls_share = rolls["revenue"] / rolls["shares"] * 100
    amd_price = prices["AMD"]
    summary = {
        "health": health.round(3).to_dict("index"),
        "results": results.round(3).to_dict("index"),
        "2016 without charge": {"gross": results.loc["2016", "gross"] + 0.340 / results.loc["2016", "revenue"]},
        "split to 2021": split(LOW, TOP, amd_price, (per_share["2015Q2"], per_share["2021Q3"])),
        "sales, shares": {"sales": (sales["2015Q2"], sales["2021Q3"], sales["2021Q3"] / sales["2015Q2"]), "shares": (shares["2015Q2"], shares["2021Q3"], shares["2021Q3"] / shares["2015Q2"]), "PE": amd_price[TOP] * shares["2021Q3"] / profit["2021Q3"], "value": (amd_price[LOW] * shares["2015Q2"], amd_price[TOP] * shares["2021Q3"])},
        "split to 2025": split(TOP, END, amd_price, (per_share["2021Q3"], per_share["2025Q4"])),
        "2025": {"PE": amd_price[END] * shares["2025Q4"] / profit["2025Q4"], "sales": sales["2025Q4"] / sales["2021Q3"], "shares": shares["2025Q4"] / shares["2021Q3"]},
        "prices": prices.loc[["2014-10-08", LOW, "2015-12-31", "2016-12-30", "2017-03-01", "2018-12-31", TOP, "2022-02-14", "2022-02-15", "2022-07-29", "2022-12-30", END]].round(2).to_dict("index"),
        "rebased": rebased.loc[["2016-09-09", "2016-12-30", "2017-03-01", "2017-12-29", "2018-12-31", TOP, "2021-12-31", "2022-12-30", END]].round(0).to_dict("index"),
        "extremes": {"low to 2015": (amd_price.loc[:LOW].idxmin(), amd_price.min()), "first": amd_price.index[0], "top to 2022": (amd_price.loc[:"2022-12-31"].idxmax(), amd_price.loc[:"2022-12-31"].max()), "low after top": (amd_price.loc[TOP:].idxmin(), amd_price.loc[TOP:].min(), amd_price.loc[TOP:].min() / amd_price[TOP] - 1), "top": (amd_price.idxmax(), amd_price.max()), "above old top": after[after > 47.5].index[0], "old top": (amd_price.loc[:"2010-12-31"].idxmax(), amd_price.loc[:"2010-12-31"].max())},
        "15 Feb 2022": {"AMD": amd_price["2022-02-15"] * 1.628, "AMD old shares": amd_price["2022-02-15"] * 1.1993},
        "worth": worth.round(2).to_dict("index"),
        "rolls": rolls.round(3).to_dict("index"),
        "rolls prices": engine["RR.L"].loc[["2021-01-04", "2022-10-12", "2022-12-30", "2023-12-29", "2024-12-31", END]].to_dict(),
        "rolls low": {"day": engine["RR.L"].idxmin()},
        "rolls split": split("2022-12-30", END, engine["RR.L"], (rolls_share["2022"], rolls_share["2025"])),
        "rolls index": flight.loc[["2022-12-30", "2023-12-29", END]].round(0).to_dict("index"),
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
