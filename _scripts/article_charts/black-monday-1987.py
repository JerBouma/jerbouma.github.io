"""The charts of /articles/black-monday-1987.

Writes assets/data/article-charts/black-monday-1987.json and nothing else.
The index closes need a FinancialModelingPrep key in the environment; Shiller's data
comes through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/black-monday-1987.py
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

SLUG = "black-monday-1987"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
WORLD_SOURCE = "Index providers, daily closes via FinancialModelingPrep"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
ERRORS = ["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"]
MARKETS = {
    "^GSPC": "United States (S&P 500)",
    "^FTSE": "United Kingdom (FTSE 100)",
    "^N225": "Japan (Nikkei 225)",
    "^HSI": "Hong Kong (Hang Seng)",
    "^AORD": "Australia (All Ordinaries)",
    "^GSPTSE": "Canada (S&P/TSX Composite)",
}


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


def closes(ticker: str, start: str = "1927-12-30", end: str = "2024-12-31") -> pd.Series:
    """The daily closes of one index, loaded on its own so that no other calendar fills its holidays."""
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date=start, end_date=end, benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    close = close.dropna()
    close.index = close.index.astype(str)
    return close


def day_label(day: str) -> str:
    return pd.Timestamp(day).strftime("%-d %b %Y")


def data() -> dict:
    """Everything the charts and the text use."""
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    world = {ticker: closes(ticker) for ticker in MARKETS}
    # five closes that jump 6% to 10% and are back the next day: errors in the series
    sp500 = world["^GSPC"].drop(ERRORS)
    world["^GSPC"] = sp500
    # the same index up to the end of 2025, for where it stands
    sp500_2025 = closes("^GSPC", "1986-12-01", "2025-12-31")

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller = shiller[["Price", "Dividend", "Earnings", "Long Interest Rate", "P/E", "CAPE"]].astype(float)

    econometrics = Econometrics(data=sp500.to_frame("S&P 500"))
    moves = econometrics.get_move_significance(rounding=6)
    moves.index = moves.index.astype(str)
    return {"world": world, "sp500": sp500, "sp500_2025": sp500_2025, "shiller": shiller, "moves": moves}


def bear_markets(sp500: pd.Series) -> pd.DataFrame:
    """Every fall of 20% or more from a record close, with the years to the next record."""
    days = list(sp500.index)
    highest = sp500.cummax()
    falls = []
    start, below = 0, False
    for position, level in enumerate(sp500.to_numpy()):
        if level >= highest.iloc[position]:
            if below:
                low = int(sp500.iloc[start : position + 1].to_numpy().argmin()) + start
                if sp500.iloc[low] / sp500.iloc[start] - 1 <= -0.20:
                    falls.append({
                        "Record": days[start], "Low": days[low], "Next record": days[position],
                        "Fall": sp500.iloc[low] / sp500.iloc[start] - 1,
                        "Trading days to the low": low - start,
                        "Years from record to record": (pd.Timestamp(days[position]) - pd.Timestamp(days[start])).days / 365.25,
                    })
            start, below = position, False
        else:
            below = True
    return pd.DataFrame(falls)


def charts(d: dict) -> dict:
    out = {}
    world, sp500, shiller, moves = d["world"], d["sp500"], d["shiller"], d["moves"]
    days = list(sp500.index)

    # 1. the run-up: the index, and what shares earned next to the long-term interest rate
    index = sp500.loc["1986-01-02":"1987-10-16"].to_frame("close")
    yields = pd.DataFrame({"earnings": 1 / shiller["P/E"], "bonds": shiller["Long Interest Rate"]}).loc["1982-01":"1987-10"]
    out["bm-runup"] = {
        "type": "tabs",
        "title": "US shares before the crash",
        "subtitle": "Daily close of the S&P 500, 2 January 1986 to 16 October 1987, and the earnings yield of the S&P Composite next to the long-term US government bond yield, monthly, January 1982 to October 1987",
        "note": [
            "The index closed at a record 336.77 on 25 August 1987, 39.1% above its close of 31 December 1986, and at 282.70 on Friday 16 October.",
            "The earnings yield is the earnings per share of the previous twelve months divided by the price, the inverse of the price-to-earnings ratio. Shiller's price is the average of the daily closes in a month and his long-term interest rate is the yield on 10-year Treasury bonds.",
        ],
        "source": f"{INDEX_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Index", chart("line", "S&P 500, daily close", index, {"close": "S&P 500"}, "number", 2)),
            tab("Shares against bonds", chart("line", "Earnings yield of shares and long-term bond yield", yields, {"earnings": "Earnings yield of shares", "bonds": "Long-term bond yield"}, "percent", 4)),
        ],
    }

    # 2. the day: the closes of the autumn, each move in units of volatility, and the largest of the series
    autumn = sp500.loc["1987-08-03":"1987-12-31"].to_frame("close")
    multiple = moves["Volatility Multiple"]["S&P 500"].astype(float)
    in_1987 = multiple.loc["1987-07-01":"1987-12-31"].to_frame("multiple")
    largest = multiple.sort_values().head(12).to_frame("multiple")
    largest.index = [day_label(day) for day in largest.index]
    out["bm-day"] = {
        "type": "tabs",
        "title": "The crash of October 1987",
        "subtitle": "Daily close of the S&P 500, 3 August to 31 December 1987, its daily change in units of the volatility of the year before, 1 July to 31 December 1987, and the 12 largest falls by that measure between 1929 and 2024",
        "note": [
            "The index closed at 282.70 on Friday 16 October 1987 and at 224.84 on Monday 19 October, a fall of 20.5%.",
            "A move in units of volatility is the change in the close divided by the standard deviation of the 252 daily changes before it. On 19 October 1987 that standard deviation was 1.05% a day and the fall was 19.4 times as large.",
            "Five closes (7 January 1931, 16 April, 16 May and 16 August 1935 and 10 October 1938) jump 6% to 10% and are back the next day. I read them as errors in the series and left them out.",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Autumn of 1987", chart("line", "S&P 500, daily close", autumn, {"close": "S&P 500"}, "number", 2)),
            tab("In units of volatility", chart("bar", "Daily change of the S&P 500 in units of volatility", in_1987, {"multiple": "Change in standard deviations"}, "number", 1)),
            tab("Largest of the series", chart("bar", "Largest falls of the S&P 500 in units of volatility, 1929 to 2024", largest, {"multiple": "Change in standard deviations"}, "number", 1)),
        ],
    }

    # 3. the other markets: each index against its last close before 19 October 1987
    calendar = sorted(set().union(*[set(series.loc["1987-10-01":"1987-12-31"].index) for series in world.values()]))
    rebased, to_low = {}, {}
    for ticker, series in world.items():
        before = series.loc[:"1987-10-16"].iloc[-1]
        rebased[ticker] = (series / before * 100).reindex(calendar).ffill()
        to_low[MARKETS[ticker].split(" (")[0]] = series.loc["1987-10-19":"1988-12-31"].min() / before - 1
    rebased = pd.DataFrame(rebased)
    rebased.index = [day_label(day)[:-5] for day in rebased.index]
    to_low = pd.Series(to_low).sort_values().to_frame("fall")
    out["bm-world"] = {
        "type": "tabs",
        "title": "Stock markets in October 1987",
        "subtitle": "Six share indices in local currency with the last close before 19 October 1987 at 100, daily, 1 October to 31 December 1987, and the fall of each from that close to its lowest close before the end of 1988",
        "note": [
            "Each index is in its own currency and a price index without dividends. On a day without trading in a market the line stays at its last close.",
            "London did not publish an index on Friday 16 October 1987 because of the storm of that day, so the FTSE 100 starts from its close of 15 October. The Hong Kong exchange was closed from 20 to 23 October and the Hang Seng fell 33.3% on the day it reopened.",
            "The lows came on 28 October 1987 in Canada, 9 November in the United Kingdom, 11 November in Japan and Australia, 4 December in the United States and 7 December in Hong Kong.",
        ],
        "source": WORLD_SOURCE,
        "tabs": [
            tab("United States, United Kingdom, Japan", chart("line", "Share indices, last close before 19 October 1987 = 100", rebased, {t: MARKETS[t] for t in ("^GSPC", "^FTSE", "^N225")}, "number", 1)),
            tab("Hong Kong, Australia, Canada", chart("line", "Share indices, last close before 19 October 1987 = 100", rebased, {t: MARKETS[t] for t in ("^HSI", "^AORD", "^GSPTSE")}, "number", 1)),
            tab("Fall to the low", chart("bar", "Fall from the last close before 19 October 1987 to the low", to_low, {"fall": "Fall to the lowest close"}, "percent", 4)),
        ],
    }

    # 4. the way back: distance to the record, price against earnings, and every fall of 20% or more
    below = (sp500 / sp500.cummax() - 1).loc["1987-08-25":"1989-07-26"].to_frame("below")
    parts = shiller.loc["1987-08":"1989-07", ["Price", "Earnings", "P/E"]]
    parts = parts / parts.loc["1987-08"] * 100
    falls = bear_markets(sp500)
    round_trips = falls.set_index(falls["Record"].str[:4])[["Years from record to record"]]
    out["bm-recovery"] = {
        "type": "tabs",
        "title": "The recovery after October 1987",
        "subtitle": "Distance of the S&P 500 to its record close of 25 August 1987, daily to 26 July 1989, the price, twelve-month earnings and their ratio with August 1987 at 100, monthly to July 1989, and the years from record to record for every fall of 20% or more between 1928 and 2024",
        "note": [
            "The low of 4 December 1987, at 223.92, was 33.5% below the record of 336.77. The index first closed above that record on 26 July 1989, 485 trading days after it.",
            "In the second tab the price is Shiller's monthly average of daily closes and earnings are the reported earnings per share of the previous twelve months.",
            "The third tab counts a fall from a record close to the lowest close before the next record and names each by the year of the record it started from. The fall that started in 1929 took 25.0 years.",
        ],
        "source": f"{INDEX_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("From its record", chart("line", "S&P 500, distance to its record close", below, {"below": "Below the record"}, "percent", 4, area="down")),
            tab("Price and earnings", chart("line", "Price, earnings and their ratio, August 1987 = 100", parts, {"Price": "Price", "Earnings": "Earnings", "P/E": "Price-to-earnings ratio"}, "number", 1)),
            tab("Record to record", chart("bar", "Years from a record to the next record after a fall of 20% or more", round_trips, {"Years from record to record": "Years"}, "number", 1, xname="Year of the record before the fall")),
        ],
    }

    # 5. then and now: the falls of 19 October 1987 and 27 October 1997, by trading day
    paths = {}
    for label, day in (("1987", "1987-10-19"), ("1997", "1997-10-27")):
        position = days.index(day)
        paths[label] = pd.Series((sp500.iloc[position - 21 : position + 61] / sp500.iloc[position - 1] * 100).to_numpy(), index=range(-20, 62))
    paths = pd.DataFrame(paths)
    # and the index from the year of the crash to the end of 2025, month-end closes
    since_1987 = d["sp500_2025"].loc["1987-01-01":"2025-12-31"]
    since_1987 = since_1987.groupby(since_1987.index.str[:7]).last().to_frame("close")
    out["bm-then-now"] = {
        "type": "tabs",
        "title": "The S&P 500 around two one-day falls",
        "subtitle": "Daily close of the S&P 500 with the close before the fall at 100, from 20 trading days before to 61 trading days after: 16 October 1987 = 100 and 24 October 1997 = 100, and the month-end close from January 1987 to December 2025",
        "note": [
            "Day 0 is the last close before the fall and day 1 the fall itself: 20.5% on 19 October 1987 and 6.9% on 27 October 1997.",
            "On 27 October 1997 trading on the New York Stock Exchange was halted twice under the circuit breakers adopted after 1987, and the session ended half an hour early. The index closed at a record again on 5 December 1997, day 29.",
            "The second tab shows the last close of each month. The index closed at 282.70 on 16 October 1987, the Friday before the crash, and at %s on 31 December 2025, a price index without dividends." % f"{d['sp500_2025'].loc['2025-12-31']:,.2f}",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("1987 and 1997", chart("line", "The S&P 500 around two one-day falls", paths, {"1987": "Around 19 October 1987", "1997": "Around 27 October 1997"}, "number", 1, xname="Trading days from the close before the fall")),
            tab("1987 to 2025", chart("line", "S&P 500, month-end close, 1987 to 2025", since_1987, {"close": "S&P 500"}, "number", 2)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts(data())}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
