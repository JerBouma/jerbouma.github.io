"""The charts of /articles/stock-market-crash-1929.

Writes assets/data/article-charts/stock-market-crash-1929.json and nothing else.
The S&P 500 closes need a FinancialModelingPrep key in the environment; Shiller's data
comes through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-crash-1929.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-crash-1929"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
SATURDAYS = "The series has a close for Monday to Friday only. The exchange also traded on Saturday mornings until 1952, so the change on a Monday includes the Saturday before it."


def values(series, digits: int = 5) -> list:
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
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None, progress_bar=False)
    sp500 = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(sp500, pd.DataFrame):
        sp500 = sp500.iloc[:, 0]
    sp500 = sp500.dropna()
    sp500.index = sp500.index.astype(str)
    # five closes that jump 6% to 10% and are back the next day: errors in the series
    sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])
    days = list(sp500.index)

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller = shiller[["Price", "Dividend", "Earnings", "Real Price", "Real Total Return Price", "P/E", "CAPE"]].astype(float)
    months = list(shiller.index)

    # 1. the valuation before the crash: ten-year earnings, and price against twelve-month earnings
    cape = shiller.loc["1881-01":"1940-12", ["CAPE"]]
    parts = shiller.loc["1924-12":"1932-12", ["Price", "Earnings", "P/E"]]
    indexed = parts / parts.loc["1924-12"] * 100
    out["c29-cape"] = {
        "type": "tabs",
        "title": "Valuation of US shares",
        "subtitle": "Price of the S&P Composite divided by its average real earnings of the previous ten years, monthly, January 1881 to December 1940, and price, twelve-month earnings and their ratio with December 1924 at 100, to December 1932",
        "note": [
            "The cyclically adjusted price-to-earnings ratio divides the real price by the average of ten years of real earnings, which evens out the business cycle. It was 32.6 in September 1929. The highest reading before that was 25.2, in June 1901, and the average of 1881 to 1928 was 14.6.",
            "In the second tab the price is the average of the daily closes in a month and earnings are the reported earnings per share of the previous twelve months, interpolated between yearly figures for these years.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Ten-year earnings", chart("line", "Cyclically adjusted price-to-earnings ratio", cape, {"CAPE": "Price to ten-year earnings"}, "number", 1, area=True)),
            tab("December 1924 = 100", chart("line", "Price, earnings and their ratio, December 1924 = 100", indexed, {"Price": "Price", "Earnings": "Earnings", "P/E": "Price-to-earnings ratio"}, "number", 1)),
        ],
    }

    # 2. the crash: the closes of the autumn of 1929, the largest daily falls and the large moves per year
    autumn = sp500.loc["1929-09-03":"1929-12-31"].to_frame("close")
    econometrics = Econometrics(data=sp500.to_frame("S&P 500"))
    moves = econometrics.get_move_significance(rounding=6)
    change = moves["Return"]["S&P 500"].astype(float)
    change.index = change.index.astype(str)
    largest = change.sort_values().head(15).to_frame("fall")
    largest.index = [pd.Timestamp(day).strftime("%-d %b %Y") for day in largest.index]
    large = pd.DataFrame({
        "down": {str(year): int((change.loc[f"{year}-01-01":f"{year}-12-31"] <= -0.03).sum()) for year in range(1928, 1941)},
        "up": {str(year): int((change.loc[f"{year}-01-01":f"{year}-12-31"] >= 0.03).sum()) for year in range(1928, 1941)},
    })
    out["c29-crash"] = {
        "type": "tabs",
        "title": "The crash of October 1929",
        "subtitle": "Daily close of the S&P 500, 3 September to 31 December 1929, its 15 largest falls on one day between 1928 and 2024, and the number of trading days per year with a move of 3% or more, 1928 to 1940",
        "note": [
            "Before 1957 the S&P 500 is its predecessor of 90 shares. The index closed at a record 31.86 on 16 September 1929, at 20.43 on 29 October and at 17.66 on 13 November.",
            SATURDAYS,
            "A move is the change in the close on the previous close. Five closes (7 January 1931, 16 April, 16 May and 16 August 1935 and 10 October 1938) jump 6% to 10% and are back the next day. I read them as errors in the series and left them out.",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Autumn of 1929", chart("line", "S&P 500, daily close", autumn, {"close": "S&P 500"}, "number", 2)),
            tab("Largest daily falls", chart("bar", "Largest falls of the S&P 500 on one day, 1928 to 2024", largest, {"fall": "Change on the day"}, "percent", 4)),
            tab("Days of 3% or more", chart("bar", "Trading days with a move of 3% or more", large, {"down": "Falls of 3% or more", "up": "Rises of 3% or more"}, "amount", 0, stack=True)),
        ],
    }

    # 3. the long fall: the index, its distance to the record, and earnings and dividends
    index = sp500.loc["1928-01-03":"1932-12-31"].to_frame("close")
    below = (sp500 / sp500.cummax() - 1).loc["1929-09-16":"1932-12-31"].to_frame("below")
    income = shiller.loc["1929-09":"1933-12", ["Earnings", "Dividend"]]
    income = income / income.loc["1929-09"] * 100
    out["c29-fall"] = {
        "type": "tabs",
        "title": "The fall of 1929 to 1932",
        "subtitle": "Daily close of the S&P 500, 3 January 1928 to 30 December 1932, its distance to the record close of 16 September 1929, and the twelve-month earnings and dividends per share of the index with September 1929 at 100, to December 1933",
        "note": [
            "The second tab shows each close as a percentage below the record of 16 September 1929. The low of 1 June 1932, at 4.40, was 86.2% below it. On 10 April 1930 the index was 18.6% below the record.",
            "Earnings and dividends are those of the previous twelve months from Shiller's data, interpolated between yearly figures. Earnings fell 74.5% between December 1929 and December 1932.",
            SATURDAYS,
        ],
        "source": f"{INDEX_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Index", chart("line", "S&P 500, daily close", index, {"close": "S&P 500"}, "number", 2)),
            tab("From its record", chart("line", "S&P 500, distance to its record close", below, {"below": "Below the record"}, "percent", 4, area="down")),
            tab("Earnings and dividends", chart("line", "Earnings and dividends per share, September 1929 = 100", income, {"Earnings": "Earnings", "Dividend": "Dividends"}, "number", 1)),
        ],
    }

    # 4. the way back to the level of September 1929: price, after consumer prices, and with dividends
    # (to December 1958, and as an index to December 2025 for where it stands)
    long_shiller = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data()
    long_shiller.index = long_shiller.index.astype(str)
    long_shiller = long_shiller[["Price", "Real Price", "Real Total Return Price"]].astype(float)
    names = {"Price": "In dollars", "Real Price": "After consumer prices", "Real Total Return Price": "After consumer prices, with dividends"}
    since = shiller.loc["1929-09":"1958-12", ["Price", "Real Price", "Real Total Return Price"]]
    since = since / since.loc["1929-09"] - 1
    to_2025 = long_shiller.loc["1929-09":"2025-12"] / long_shiller.loc["1929-09"] * 100
    out["c29-recovery"] = {
        "type": "tabs",
        "title": "US shares against their level of September 1929",
        "subtitle": "S&P Composite against its level of September 1929: the price in dollars, the price adjusted for US consumer prices, and the adjusted price with dividends reinvested, monthly, as a percentage above or below that level to December 1958 and as an index with September 1929 at 100 to December 2025",
        "note": [
            "Monthly values are averages of the daily closes, so the daily record of 16 September 1929 and the daily low of 1 June 1932 (86.2% below it) fall inside a month. On daily closes the index first passed its record on 22 September 1954.",
            "Consumer prices fell 27.2% between September 1929 and March 1933, which makes the fall smaller after prices than in dollars. By September 1954 they were 54.9% above their level of September 1929, which is why the adjusted price was back only in November 1958.",
            "The third line is Shiller's real total return price, which reinvests dividends every month and leaves out taxes and costs.",
            "The second tab is an index on a log scale, with September 1929 at 100. In December 2025 the price was about 219 times its level of September 1929, the price after consumer prices about 12 times and the price after consumer prices with dividends about 372 times.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("1929 to 1958", chart("line", "US shares against their level of September 1929", since, names, "percent")),
            tab("1929 to 2025", chart("line", "US shares, September 1929 = 100", to_2025, names, "number", 3, log=True)),
        ],
    }

    # 5. the falls after the records of 1929 and 1987, with earnings and valuation after each
    paths = {}
    for label, start in (("1929", "1929-09-16"), ("1987", "1987-08-25")):
        position = days.index(start)
        paths[label] = pd.Series((sp500.iloc[position : position + 501] / sp500.iloc[position] - 1).to_numpy())
    paths = pd.DataFrame(paths)
    after = {}
    for label, start in (("1929", "1929-09"), ("1987", "1987-08")):
        position = months.index(start)
        after[f"earnings {label}"] = (shiller["Earnings"].iloc[position : position + 37] / shiller["Earnings"].iloc[position] * 100).to_numpy()
        after[f"cape {label}"] = shiller["CAPE"].iloc[position : position + 37].to_numpy()
    after = pd.DataFrame(after)
    names = {"1929": "From September 1929", "1987": "From August 1987"}
    out["c29-then-now"] = {
        "type": "tabs",
        "title": "Two crashes of the S&P 500",
        "subtitle": "Change in the S&P 500 over the 500 trading days after its record closes of 16 September 1929 and 25 August 1987, and the twelve-month earnings (record month = 100) and price to ten-year earnings of the index over the 36 months after each record",
        "note": [
            "Day 0 is the record close before each crash. The index fell 20.5% on 19 October 1987, day 38, and first closed above the record of August 1987 on 26 July 1989, day 485. On day 485 after the record of 1929 it was 56.8% below it.",
            "Days are the trading days in the series, which has no Saturday sessions for 1929 to 1931.",
            "Earnings and the valuation come from Shiller's data, with the month of the record as month 0: September 1929 and August 1987.",
        ],
        "source": f"{INDEX_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("S&P 500", chart("line", "Change in the S&P 500 since its record close", paths, {"1929": "From 16 September 1929", "1987": "From 25 August 1987"}, "percent", xname="Trading days since the record close")),
            tab("Earnings", chart("line", "Twelve-month earnings of the S&P 500, record month = 100", after, {f"earnings {k}": v for k, v in names.items()}, "number", 1, xname="Months since the record close")),
            tab("Ten-year earnings", chart("line", "Price to ten-year earnings of the S&P 500", after, {f"cape {k}": v for k, v in names.items()}, "number", 1, xname="Months since the record close")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
