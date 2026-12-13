"""The charts of /articles/dot-com-bubble-2000.

Writes assets/data/article-charts/dot-com-bubble-2000.json and nothing else.
The Nasdaq Composite and S&P 500 closes need a FinancialModelingPrep key in the environment;
the other series (Shiller, BIS) come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dot-com-bubble-2000.py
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

SLUG = "dot-com-bubble-2000"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

NASDAQ_SOURCE = "Nasdaq, daily closes of the Nasdaq Composite via FinancialModelingPrep"
BOTH_SOURCE = "Nasdaq and S&P Dow Jones Indices, daily closes via FinancialModelingPrep"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
BIS_SOURCE = "Bank for International Settlements, central bank policy rates"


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

    toolkit = Toolkit(["^IXIC", "^GSPC"], api_key=API_KEY, start_date="1971-02-05", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    closes = toolkit.get_historical_data()["Close"].astype(float)
    closes.index = closes.index.astype(str)
    nasdaq = closes["^IXIC"].dropna()
    sp500 = closes["^GSPC"].dropna()
    days = list(nasdaq.index)

    # 1. the Nasdaq Composite from 1995 to 2003, and next to the S&P 500
    index = pd.DataFrame({"nasdaq": nasdaq, "sp500": sp500}).loc["1995-01-03":"2003-12-31"].dropna()
    rebased = index / index.loc["1995-03-10"] * 100
    out["dc-index"] = {
        "type": "tabs",
        "title": "Nasdaq Composite",
        "subtitle": "Daily close of the Nasdaq Composite, and the Nasdaq Composite and the S&P 500 with 10 March 1995 at 100, 3 January 1995 to 31 December 2003",
        "note": [
            "Both are price indices, without dividends. The Nasdaq Composite holds every share listed on the Nasdaq exchange, weighted by market value, so its largest companies set most of its course.",
            "The Nasdaq closed at 802.22 on 10 March 1995, at a record 5,048.62 on 10 March 2000 and at 1,114.11 on 9 October 2002.",
        ],
        "source": BOTH_SOURCE,
        "tabs": [
            tab("Index", chart("line", "Nasdaq Composite, daily close", index, {"nasdaq": "Nasdaq Composite"}, "number", 2)),
            tab("Against the S&P 500", chart("line", "Nasdaq Composite and S&P 500, 10 March 1995 = 100", rebased, {"nasdaq": "Nasdaq Composite", "sp500": "S&P 500"}, "number", 1)),
        ],
    }

    # 2. the valuation of the S&P 500: ten-year earnings, and price against twelve-month earnings
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller = shiller[["Price", "Earnings", "P/E", "CAPE"]].astype(float)
    cape = shiller.loc["1881-01":"2003-12", ["CAPE"]]
    parts = shiller.loc["1994-12":"2003-12", ["Price", "Earnings", "P/E"]]
    indexed = parts / parts.loc["1994-12"] * 100
    out["dc-cape"] = {
        "type": "tabs",
        "title": "Valuation of the S&P 500",
        "subtitle": "Price of the S&P 500 divided by its average real earnings of the previous ten years, monthly, January 1881 to December 2003, and price, twelve-month earnings and their ratio with December 1994 at 100",
        "note": [
            "The cyclically adjusted price-to-earnings ratio divides the real price by the average of ten years of real earnings, which evens out the business cycle. It was 44.2 in December 1999. The highest reading before the 1990s was 32.6, in September 1929, and the average of 1881 to 1994 was 14.8.",
            "The ratio is for the S&P 500, or the S&P Composite before 1957. Shiller's data has no earnings series for the Nasdaq Composite.",
            "In the second tab the price is the average of the daily closes in a month and earnings are the reported earnings per share of the previous twelve months, interpolated between quarters.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Ten-year earnings", chart("line", "Cyclically adjusted price-to-earnings ratio", cape, {"CAPE": "Price to ten-year earnings"}, "number", 1, area=True)),
            tab("December 1994 = 100", chart("line", "Price, earnings and their ratio, December 1994 = 100", indexed, {"Price": "Price", "Earnings": "Earnings", "P/E": "Price-to-earnings ratio"}, "number", 1)),
        ],
    }

    # 3. the fall: distance to the record, large daily moves per year and the policy rate
    below = (nasdaq / nasdaq.cummax() - 1).loc["2000-01-03":"2002-12-31"].to_frame("below")
    econometrics = Econometrics(data=nasdaq.to_frame("Nasdaq"))
    moves = econometrics.get_move_significance(rounding=6)
    change = moves["Return"]["Nasdaq"].astype(float)
    change.index = change.index.astype(str)
    large = pd.DataFrame({
        "down": {str(year): int((change.loc[f"{year}-01-01":f"{year}-12-31"] <= -0.03).sum()) for year in range(1995, 2004)},
        "up": {str(year): int((change.loc[f"{year}-01-01":f"{year}-12-31"] >= 0.03).sum()) for year in range(1995, 2004)},
    })
    policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
    policy.index = policy.index.astype(str)
    policy = policy.reindex(nasdaq.index).ffill().loc["1999-01-04":"2002-12-31"].to_frame("rate")
    out["dc-fall"] = {
        "type": "tabs",
        "title": "The fall of the Nasdaq Composite",
        "subtitle": "Distance of the Nasdaq Composite to its highest earlier close, daily, 3 January 2000 to 31 December 2002, the number of trading days per year with a move of 3% or more, 1995 to 2003, and the federal funds target, 1999 to 2002",
        "note": [
            "The first tab shows each close as a percentage below the highest close up to that day, which is zero on the day of a record. The low of 9 October 2002 was 77.9% below the record of 10 March 2000, 647 trading days earlier.",
            "A move is the change in the close on the previous close. The Nasdaq moved 3% or more on 75 trading days in 2000, against one in 1995.",
            "The Bank for International Settlements records the federal funds target on the day a change took effect.",
        ],
        "source": f"{NASDAQ_SOURCE}; {BIS_SOURCE}",
        "tabs": [
            tab("From its record", chart("line", "Nasdaq Composite, distance to its record close", below, {"below": "Below the record"}, "percent", 4, area="down")),
            tab("Days of 3% or more", chart("bar", "Trading days with a move of 3% or more", large, {"down": "Falls of 3% or more", "up": "Rises of 3% or more"}, "amount", 0, stack=True)),
            tab("Policy rate", chart("line", "Federal funds target", policy, {"rate": "Federal funds target"}, "percent", 5)),
        ],
    }

    # 4. the way back to the level of March 2000, in dollars and after consumer prices
    cpi = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)
    cpi.index = cpi.index.astype(str)
    deflator = pd.Series(nasdaq.index.str[:7].map(cpi).to_numpy(), index=nasdaq.index) / cpi.loc["2000-03"]
    record = nasdaq.loc["2000-03-10"]
    since = pd.DataFrame({"nominal": nasdaq / record - 1, "real": nasdaq / deflator / record - 1}).loc["2000-03-10":"2025-12-31"]

    def weekly(frame):
        """The last close of each week."""
        out_frame = frame.copy()
        out_frame.index = pd.to_datetime(out_frame.index)
        out_frame = out_frame.groupby(out_frame.index.to_period("W-FRI")).tail(1)
        out_frame.index = out_frame.index.strftime("%Y-%m-%d")
        return out_frame

    names = {"nominal": "In dollars", "real": "After consumer prices"}
    title = "The Nasdaq Composite against its record of March 2000"
    out["dc-recovery"] = {
        "type": "tabs",
        "title": title,
        "subtitle": "Nasdaq Composite as a percentage above or below its close of 10 March 2000, in dollars and adjusted for US consumer prices, last close of each week, 10 March 2000 to 31 January 2018 and to 31 December 2025",
        "note": [
            "The index first closed above its record of 10 March 2000 on 23 April 2015, 3,802 trading days later. Adjusted for consumer prices, which rose 38.2% between March 2000 and April 2015, the first close above it came on 19 January 2018.",
            "The adjusted line divides each close by the consumer price index of its month, with March 2000 at 1. The chart shows the last close of each week, so the daily low of 9 October 2002 (77.9% below the record) falls between two points.",
            "The index is a price index without dividends, and its members changed over these years: companies that failed left it and new listings entered.",
        ],
        "source": f"{NASDAQ_SOURCE}; consumer prices from {SHILLER_SOURCE}",
        "tabs": [
            tab("2000 to 2018", chart("line", title, weekly(since.loc[:"2018-01-31"]), names, "percent")),
            tab("2000 to 2025", chart("line", title, weekly(since), names, "percent")),
        ],
    }

    # 5. the falls from the records of 2000 and 2021, with the earnings and valuation of the S&P 500
    paths = {}
    for label, start, last in (("2000", "2000-03-10", None), ("2021", "2021-11-19", "2024-02-29")):
        position = days.index(start)
        path = (nasdaq.iloc[position : position + 1001] / nasdaq.iloc[position] - 1).to_numpy().copy()
        if last:
            path[days.index(last) - position + 1 :] = np.nan
        paths[label] = pd.Series(path)
    paths = pd.DataFrame(paths)
    months = list(shiller.index)
    after = {}
    for label, start in (("2000", "2000-03"), ("2021", "2021-11")):
        position = months.index(start)
        after[f"earnings {label}"] = (shiller["Earnings"].iloc[position : position + 37] / shiller["Earnings"].iloc[position] * 100).to_numpy()
        after[f"cape {label}"] = shiller["CAPE"].iloc[position : position + 37].to_numpy()
    after = pd.DataFrame(after)
    names = {"2000": "From March 2000", "2021": "From November 2021"}
    out["dc-then-now"] = {
        "type": "tabs",
        "title": "Two falls of the Nasdaq Composite",
        "subtitle": "Change in the Nasdaq Composite over the 1,000 trading days after its record closes of 10 March 2000 and 19 November 2021, and the twelve-month earnings (record month = 100) and price to ten-year earnings of the S&P 500 over the 36 months after each record",
        "note": [
            "Day 0 is the record close before each fall. The line of 2021 ends on day 570, 29 February 2024, the day of the next record close. On day 1,000 after the record of 2000 the index was 59.4% below it.",
            "Earnings and the valuation are those of the S&P 500 from Shiller's data, with the month of the Nasdaq's record as month 0: March 2000 and November 2021.",
        ],
        "source": f"{NASDAQ_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Nasdaq Composite", chart("line", "Change in the Nasdaq Composite since its record close", paths, {"2000": "From 10 March 2000", "2021": "From 19 November 2021"}, "percent", xname="Trading days since the record close")),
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
