"""The charts of /articles/citigroup-2008-bailout.

Writes assets/data/article-charts/citigroup-2008-bailout.json and nothing else. Prices and statements come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/citigroup-2008-bailout.py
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

SLUG = "citigroup-2008-bailout"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SPLIT = 10  # ten old shares became one on 6 May 2011, and the data is adjusted for it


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


def month_ends(frame) -> pd.DataFrame:
    """The last close of each month."""
    return frame.groupby(frame.index.str[:7]).last()


def closes(tickers, benchmark, blocks, common) -> pd.DataFrame:
    """Daily closes of the tickers and the index, fetched in blocks of years."""
    parts = []
    for first, last in blocks:
        toolkit = Toolkit(tickers, start_date=first, end_date=last, benchmark_ticker=benchmark, **common)
        parts.append(toolkit.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "INDEX"}))
    frame = pd.concat(parts)
    frame.index = frame.index.astype(str)
    return frame[[*tickers, "INDEX"]].dropna()


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "convert_currency": False, "enforce_source": "FinancialModelingPrep"}

    blocks = [("2006-01-01", "2012-12-31"), ("2013-01-01", "2019-12-31"), ("2020-01-01", END)]
    prices = closes(["C", "JPM"], "^GSPC", blocks, common)
    months = month_ends(prices)
    rebased = months.loc["2006-12":] / months.loc["2006-12"] * 100
    names = {"C": "Citigroup", "JPM": "JPMorgan Chase", "INDEX": "S&P 500"}

    # 1. the share price into the crisis
    out["citi-price"] = {
        **chart("line", "Share prices of Citigroup and JPMorgan Chase", rebased.loc[:"2010-12"], names, "number", 1),
        "subtitle": "Last close of each month, December 2006 = 100, to December 2010",
        "note": ["Prices are adjusted for splits and leave out dividends."],
        "source": "Daily prices via FinancialModelingPrep",
    }

    # 2. the weeks of the rescue, in the dollars of the time
    weeks = pd.DataFrame({"C": prices["C"] / SPLIT}).loc["2008-09-15":"2009-03-31"]
    out["citi-weeks"] = {
        **chart("line", "Citigroup's share price in the months of the rescue", weeks, {"C": "Citigroup"}, "price", 2),
        "subtitle": "Daily closing price in dollars, as quoted at the time, 15 September 2008 to 31 March 2009",
        "note": [
            "Citigroup swapped every ten shares for one in May 2011. Price data is adjusted for that, so I divided it by ten to get the prices that people saw on the screen in 2008 and 2009.",
            "These are closing prices. On 5 March 2009 the shares fell to $0.97 during the day and closed at $1.02.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }

    # 3. the result and whose money it was
    toolkit = Toolkit(["C", "JPM", "BAC", "WFC"], start_date="2000-01-01", end_date=END, **common)
    income = statement(toolkit.get_income_statement().loc["C"])
    sheets = toolkit.get_balance_sheet_statement()
    balance = statement(sheets.loc["C"])
    result = income[["Net Income before Deductions"]] / 1e9
    equity = pd.DataFrame(
        {
            "common": (balance["Total Shareholder Equity"] - balance["Preferred Stock"]) / 1e9,
            "preferred": balance["Preferred Stock"] / 1e9,
        }
    )
    line = {"Net Income before Deductions": "Net income"}
    out["citi-result"] = {
        "type": "tabs",
        "title": "Citigroup's net income and equity",
        "subtitle": "Billions of dollars per year, 2003 to 2010 and 2003 to 2025; equity at the end of each year, 2005 to 2010",
        "note": [
            "Net income is what Citigroup reported for all its shareholders, before dividends on preferred stock. The Finance Toolkit calls it net income before deductions.",
            "Preferred stock is capital with a fixed dividend that is paid before the owners of ordinary shares get anything. In 2008 most of it came from the US government, the rest from private investors, among them the state funds of Singapore and Kuwait.",
            "The loss of 2017 comes from a one-off charge of about $22 billion, mostly because lower US tax rates made the tax credits that Citigroup had built up worth less.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to 2025",
        "tabs": [
            tab("Net income", chart("bar", "Net income", result.loc["2003":"2010"], line, "number", 1)),
            tab("Equity", chart("bar", "Equity", equity.loc["2005":"2010"], {"common": "Ordinary shareholders", "preferred": "Preferred stock"}, "number", 1)),
            tab("Net income to 2025", chart("bar", "Net income", result.loc["2003":"2025"], line, "number", 1)),
        ],
    }

    # 4. the number of shares
    shares = pd.DataFrame({"shares": income["Weighted Average Shares"] / 1e9})
    out["citi-shares"] = {
        "type": "tabs",
        "title": "Number of Citigroup shares",
        "subtitle": "Average per year in billions, adjusted for the reverse split of 2011, 2005 to 2012 and 2005 to 2025",
        "note": [
            "These are averages over the year, so the shares that came in the second half of 2009 only count in full from 2010.",
            "Ten old shares became one in May 2011 and the whole series is adjusted for it. Multiply by ten to get the numbers of the time: at the end of 2007 there were 5.0 billion shares, at the end of 2008 5.5 billion and at the end of 2009 28.5 billion, according to the annual report for 2009.",
        ],
        "source": "Company filings via FinancialModelingPrep, data to 2025",
        "tabs": [
            tab("2005 to 2012", chart("bar", "Shares", shares.loc["2005":"2012"], {"shares": "Shares"}, "ratio", 2)),
            tab("2005 to 2025", chart("bar", "Shares", shares.loc["2005":"2025"], {"shares": "Shares"}, "ratio", 2)),
        ],
    }

    # 5. the long run
    out["citi-long"] = {
        **chart("line", "Share prices of Citigroup and JPMorgan Chase over the longer run", rebased, names, "number", 1),
        "subtitle": "Last close of each month, December 2006 = 100, to December 2025",
        "note": ["Prices are adjusted for splits and leave out dividends, so shareholders earned somewhat more than the lines show."],
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2025",
    }

    # 6. then and now: Lufthansa
    airline = month_ends(closes(["LHA.DE"], "^GDAXI", [("2019-06-01", "2022-12-31"), ("2023-01-01", END)], common)).loc["2019-12":]
    flight = airline / airline.loc["2019-12"] * 100
    lines = {"LHA.DE": "Lufthansa", "INDEX": "DAX"}
    group = statement(Toolkit(["LHA.DE"], start_date="2016-01-01", end_date=END, **common).get_income_statement())
    profit = group[["Net Income"]].loc["2017":"2025"] / 1e9
    out["citi-then-now"] = {
        "type": "tabs",
        "title": "Lufthansa's share price and net income",
        "subtitle": "Last close of each month in Frankfurt, December 2019 = 100, to December 2022 and to December 2025; net income in billions of euros, 2017 to 2025",
        "note": [
            "Lufthansa's share price is adjusted for the sale of new shares at a discount in 2021, and leaves out dividends.",
            "The DAX counts dividends as if they were reinvested, so part of its lead over Lufthansa comes from that.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 30 December 2025",
        "tabs": [
            tab("Price to 2022", chart("line", "Share price and index", flight.loc[:"2022-12"], lines, "number", 1)),
            tab("Net income", chart("bar", "Net income", profit, {"Net Income": "Net income"}, "number", 1)),
            tab("Price to 2025", chart("line", "Share price and index", flight, lines, "number", 1)),
        ],
    }

    assets = sheets.xs("Total Assets", level=1).astype(float) / 1e9
    assets.columns = assets.columns.astype(str)
    value = {y: float(months.loc[f"{y}-12", "C"] * shares.loc[y, "shares"]) for y in ("2006", "2025")}
    summary = {
        "rebased": rebased.loc[["2007-12", "2008-12", "2009-02", "2010-12", "2025-12"]].round(1).to_dict("index"),
        "weeks": weeks["C"].loc[["2008-10-01", "2008-11-03", "2008-11-14", "2008-11-21", "2008-11-24", "2009-03-05"]].to_dict(),
        "week": {"change": weeks["C"]["2008-11-21"] / weeks["C"]["2008-11-14"] - 1, "monday": weeks["C"]["2008-11-24"] / weeks["C"]["2008-11-21"] - 1},
        "march": {"C": prices["C"]["2009-03-05"] / prices["C"]["2006-12-29"] - 1, "JPM": prices["JPM"]["2009-03-05"] / prices["JPM"]["2006-12-29"] - 1},
        "result": result["Net Income before Deductions"].round(1).to_dict(),
        "equity": equity.loc["2005":"2010"].round(1).to_dict("index"),
        "assets 2007": assets["2007"].round(0).to_dict(),
        "leverage": {"2007": assets.loc["C", "2007"] / equity.loc["2007"].sum()},
        "shares": shares["shares"].round(2).to_dict(),
        "market value": value | {"ratio": value["2025"] / value["2006"]},
        "lufthansa": flight.loc[["2020-10", "2021-12", "2022-09", "2022-12", "2025-12"]].round(1).to_dict("index"),
        "lufthansa profit": profit["Net Income"].round(2).to_dict(),
        "points": {k: [len(t["x"]) for t in v.get("tabs", [v])] for k, v in out.items()},
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False) + "\n")
    for key, value in numbers.items():
        print(key)
        for row in value.items():
            print("  ", row)
