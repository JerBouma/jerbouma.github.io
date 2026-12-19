"""The charts of /articles/berkshire-hathaway-long-record.

Writes assets/data/article-charts/berkshire-hathaway-long-record.json and nothing else. Prices
and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/berkshire-hathaway-long-record.py

Daily prices come from Yahoo Finance through the Toolkit: FinancialModelingPrep's BRK-A history
has a stretch of identical closes in 1990 and 1991 and most of 2000 to 2006 missing, and the S&P
500 with dividends (^SP500TR) starts on 4 January 1988 there. Statements come from
FinancialModelingPrep.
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

SLUG = "berkshire-hathaway-long-record"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"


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


def prices(ticker, key, start) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, benchmark_ticker="^SP500TR", convert_currency=False, enforce_source="YahooFinance")
    frame = toolkit.get_historical_data()["Close"][[ticker, "Benchmark"]].astype(float)
    frame.index = frame.index.astype(str)
    frame = frame.dropna().loc[:END]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"missing days {counts[counts <= 240].to_dict()}"
    return frame


def statements(ticker, key, start) -> tuple[pd.DataFrame, pd.DataFrame]:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    income.index = income.index.astype(str)
    balance.index = balance.index.astype(str)
    return income, balance


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Berkshire's A share against the S&P 500 with dividends, 4 January 1988 = 100
    daily = prices("BRK-A", key, "1988-01-04")
    base = daily.index[0]
    rebased = daily / daily.loc[base] * 100
    names = {"BRK-A": "Berkshire Hathaway", "Benchmark": "S&P 500 with dividends"}
    peak = rebased.loc["1998":"1999-12-31", "BRK-A"].idxmax()
    low = rebased.loc["1999":"2000-12-31", "BRK-A"].idxmin()
    marks = [{"x": peak, "label": "General Re deal"}, {"x": low, "label": "Low"}]
    out["brk-price"] = {
        "type": "tabs",
        "title": "Share price of Berkshire Hathaway and the S&P 500",
        "subtitle": "Daily closing price of the A share and the S&P 500 total return index, 4 January 1988 = 100, log scale",
        "note": [
            "Berkshire has paid no dividend since 1967, so its share price is all a shareholder earned. The S&P 500 line includes reinvested dividends, so the two lines compare like with like. That index starts in January 1988 in the data.",
            "The A share is used because it has traded through the whole period. The B share, worth 1/1,500 of an A share since the split of January 2010, was first sold in May 1996. After its close of 19 June 1998, the A share first closed higher on 14 November 2003.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "January 1988 to December 2003", rebased.loc[:"2003-12-31"], names, "number", 1, markers=marks, log=True), "label": "1988 to 2003"},
            {**chart("line", "January 1988 to December 2025", rebased, names, "number", 1, markers=marks, log=True), "label": "1988 to 2025"},
        ],
    }
    year_end = daily.groupby(daily.index.str[:4]).last()
    facts["base"] = base
    facts["peak"] = {"day": peak, "price": daily.loc[peak, "BRK-A"], "rebased": rebased.loc[peak].round(0).to_dict()}
    facts["low"] = {"day": low, "price": daily.loc[low, "BRK-A"], "fall %": round((daily.loc[low, "BRK-A"] / daily.loc[peak, "BRK-A"] - 1) * 100, 1), "sp500 change %": round((daily.loc[low, "Benchmark"] / daily.loc[peak, "Benchmark"] - 1) * 100, 1)}
    later = daily.loc[low:, "BRK-A"]
    facts["first close above 1998 peak"] = later[later > daily.loc[peak, "BRK-A"]].index[0]
    facts["end"] = {"price": daily["BRK-A"].iloc[-1], "rebased": rebased.iloc[-1].round(0).to_dict()}

    def yearly(start_day, end_day):
        years = (pd.Timestamp(end_day) - pd.Timestamp(start_day)).days / 365.25
        growth = (daily.loc[end_day] / daily.loc[start_day]) ** (1 / years) - 1
        return (growth * 100).round(1).to_dict()

    facts["a year, 1988 to 1998 peak"] = yearly(base, peak)
    facts["a year, 1998 peak to 2025"] = yearly(peak, daily.index[-1])
    facts["a year, 1988 to 2025"] = yearly(base, daily.index[-1])
    facts["a year, end 2014 to 2025"] = yearly(daily.loc[:"2014-12-31"].index[-1], daily.index[-1])
    facts["a year, end 2018 to 2025"] = yearly(daily.loc[:"2018-12-31"].index[-1], daily.index[-1])

    # 2. book value per A share and the year-end price of an A share
    income, balance = statements("BRK-A", key, "1990-01-01")
    shares = income["Weighted Average Shares"].copy()
    # the General Re shares were issued on 21 December 1998 and hardly count in that year's average
    shares.loc["1998"] = shares.loc["1999"]
    book = (balance["Total Shareholder Equity"] / shares).loc["1990":"2025"]
    book_frame = pd.DataFrame({"book": book, "price": year_end["BRK-A"].reindex(book.index)})
    book_marks = [{"x": "1998", "label": "General Re"}, {"x": "2018", "label": "Last book value table"}]
    out["brk-book"] = {
        "type": "tabs",
        "title": "Book value per share and share price of Berkshire Hathaway",
        "subtitle": "Dollars per A share at the end of each year, log scale",
        "note": [
            "Book value per share is shareholders' equity divided by the average number of shares in A-share equivalents (a B share counts as 1/1,500 of an A share). The General Re shares were issued on 21 December 1998, so for 1998 the 1999 share count is used.",
            "Most yearly changes are within a few tenths of a percentage point of those in Buffett's own table. 1995 to 1997 differ by up to 6 points because of the shares issued for Blue Chip Stamps and GEICO and the B shares, which an average count spreads over the year. The accounts in the data start in 1990.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "1990 to 2018", book_frame.loc[:"2018"], {"book": "Book value per share", "price": "Share price"}, "usd", 0, markers=book_marks, log=True), "label": "1990 to 2018"},
            {**chart("line", "1990 to 2025", book_frame, {"book": "Book value per share", "price": "Share price"}, "usd", 0, markers=book_marks, log=True), "label": "1990 to 2025"},
        ],
    }
    facts["book value per share"] = book.round(0).to_dict()
    facts["book growth %"] = (book.pct_change() * 100).round(1).to_dict()
    for first, last in [("1990", "2000"), ("2000", "2010"), ("2010", "2018"), ("1990", "2018"), ("2018", "2025"), ("1990", "2025")]:
        n = int(last) - int(first)
        facts[f"book a year {first}-{last} %"] = round(((book[last] / book[first]) ** (1 / n) - 1) * 100, 1)
        facts[f"price a year {first}-{last} %"] = round(((book_frame.loc[last, "price"] / book_frame.loc[first, "price"]) ** (1 / n) - 1) * 100, 1)
        facts[f"book times {first}-{last}"] = round(float(book[last] / book[first]), 1)

    # 3. price to book and the shares Berkshire bought back
    ratio = pd.DataFrame({"ratio": book_frame["price"] / book_frame["book"]})
    treasury = pd.DataFrame({"treasury": -balance["Treasury Stock"].loc["2013":"2025"] / 1e9 + 0.0})
    out["brk-pb"] = {
        "type": "tabs",
        "title": "Price to book value and share buybacks of Berkshire Hathaway",
        "subtitle": "Year-end price of an A share divided by book value per share, 1990 to 2025; shares bought back, cost in billions of dollars at the end of each year, 2013 to 2025",
        "note": [
            "Shares bought back are the treasury stock on the balance sheet: what Berkshire paid for its own shares since it started buying them, less any it issued again.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "Price to book value, 1990 to 2025", ratio, {"ratio": "Price to book value"}, "multiple", 2, markers=[{"x": "2018", "label": "Last book value table"}]), "label": "Price to book value"},
            {**chart("bar", "Shares bought back, 2013 to 2025", treasury, {"treasury": "Shares bought back"}, "number", 1), "label": "Shares bought back"},
        ],
    }
    facts["price to book"] = ratio["ratio"].round(2).to_dict()
    facts["treasury bn"] = treasury["treasury"].round(1).to_dict()
    facts["equity bn"] = (balance["Total Shareholder Equity"] / 1e9).round(1).loc["1997":"2025"].to_dict()

    # 4. Then and Now: AutoZone's equity and its share price against the S&P 500 with dividends
    az_income, az_balance = statements("AZO", key, "2000-01-01")
    equity = pd.DataFrame({"equity": az_balance["Total Equity"].loc["2000":"2025"] / 1e9})
    az_daily = prices("AZO", key, "2008-01-02")
    az_base = "2008-08-29"
    az_rebased = (az_daily / az_daily.loc[az_base] * 100).loc[az_base:]
    out["brk-then-now"] = {
        "type": "tabs",
        "title": "Shareholders' equity and share price of AutoZone",
        "subtitle": "Shareholders' equity in billions of dollars per fiscal year to August, 2000 to 2025; daily closing price against the S&P 500 total return index, 29 August 2008 = 100, to 31 December 2025",
        "note": [
            "AutoZone's fiscal year ends on the last Saturday of August. Its equity first fell below zero in the year to August 2009. In 22 of the 26 fiscal years from 2000 to 2025 it spent more on its own shares than its net income.",
            "AutoZone pays no dividend, so its share price is all a shareholder earned; the S&P 500 line includes reinvested dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("bar", "Shareholders' equity, 2000 to 2025", equity, {"equity": "Shareholders' equity"}, "number", 2), "label": "Shareholders' equity"},
            {**chart("line", "29 August 2008 to 31 December 2025", az_rebased, {"AZO": "AutoZone", "Benchmark": "S&P 500 with dividends"}, "number", 1), "label": "Share price"},
        ],
    }
    facts["azo equity bn"] = equity["equity"].round(2).to_dict()
    facts["azo shares m"] = (az_income["Weighted Average Shares"] / 1e6).round(1).loc["2000":"2025"].to_dict()
    facts["azo net income bn"] = (az_income["Net Income"] / 1e9).round(2).loc["2000":"2025"].to_dict()
    facts["azo end"] = az_rebased.iloc[-1].round(0).to_dict()
    facts["azo market value end 2025 bn"] = round(float(az_daily["AZO"].iloc[-1] * az_income["Weighted Average Shares"].loc["2025"] / 1e9), 1)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
