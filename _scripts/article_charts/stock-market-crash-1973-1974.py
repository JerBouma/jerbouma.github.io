"""The charts of /articles/stock-market-crash-1973-1974.

Writes assets/data/article-charts/stock-market-crash-1973-1974.json and nothing else.
The daily closes need a FinancialModelingPrep key in the environment; Shiller's data
comes through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-crash-1973-1974.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-crash-1973-1974"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
SHARES_SOURCE = "Exchange closing prices via FinancialModelingPrep"
SHILLER_SOURCE = "Robert Shiller, US stock market data"

# 21 shares from the Nifty Fifty lists of 1972 that have traded under the same listing since
SHARES = {
    "DIS": "Walt Disney", "AXP": "American Express", "KO": "Coca-Cola", "MCD": "McDonald's", "PEP": "PepsiCo",
    "XRX": "Xerox", "BAX": "Baxter", "BMY": "Bristol-Myers", "GE": "General Electric",
    "IFF": "International Flavors & Fragrances", "IBM": "IBM", "PFE": "Pfizer", "MRK": "Merck", "MMM": "3M",
    "MO": "Philip Morris", "PG": "Procter & Gamble", "JNJ": "Johnson & Johnson", "TXN": "Texas Instruments",
    "HAL": "Halliburton", "LLY": "Eli Lilly", "SLB": "Schlumberger",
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


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    sp500 = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(sp500, pd.DataFrame):
        sp500 = sp500.iloc[:, 0]
    sp500 = sp500.dropna()
    sp500.index = sp500.index.astype(str)
    days = list(sp500.index)

    companies = Toolkit(list(SHARES), api_key=API_KEY, start_date="1972-12-01", end_date="1982-12-31", benchmark_ticker=None, progress_bar=False)
    shares = companies.get_historical_data()["Close"].astype(float)
    shares.index = shares.index.astype(str)
    shares = shares[list(SHARES)].ffill()

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller = shiller[["Price", "Dividend", "Earnings", "Consumer Price Index", "Long Interest Rate", "Real Price", "Real Total Return Price", "P/E", "CAPE"]].astype(float)
    months = list(shiller.index)

    # 1. the valuation of the index: ten-year and twelve-month earnings
    valuation = shiller.loc["1950-01":"1985-12", ["CAPE", "P/E"]]
    out["nf-valuation"] = {
        "type": "tabs",
        "title": "Valuation of US shares",
        "subtitle": "Price of the S&P Composite divided by its average real earnings of the previous ten years, and by its earnings of the previous twelve months, monthly, January 1950 to December 1985",
        "note": [
            "The cyclically adjusted price-to-earnings ratio divides the real price by the average of ten years of real earnings, which evens out the business cycle. It was 18.7 in January 1973, against a high of 24.1 in January 1966 and an average of 15.2 between 1881 and 1972.",
            "The index is weighted by market value. The 41.9 times earnings of the Nifty Fifty in December 1972 is an average over 50 shares from Jeremy Siegel's study and is not in this chart.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Ten-year earnings", chart("line", "Cyclically adjusted price-to-earnings ratio", valuation, {"CAPE": "Price to ten-year earnings"}, "number", 1, area=True)),
            tab("Twelve-month earnings", chart("line", "Price-to-earnings ratio", valuation, {"P/E": "Price to twelve-month earnings"}, "number", 1, area=True)),
        ],
    }

    # 2. the fall: the daily closes and the distance to the record of 11 January 1973
    index = sp500.loc["1972-01-03":"1975-12-31"].to_frame("close")
    below = (sp500 / sp500.loc["1973-01-11"] - 1).loc["1973-01-11":"1980-07-17"].to_frame("below")
    # the closes up to the end of 2025 are only for the longer tab: the last close of each month
    since_1972 = sp500.loc["1972-01-03":"2025-12-31"]
    since_1972 = since_1972.groupby(since_1972.index.str[:7]).last().to_frame("close")
    events = [{"x": "1973-10-19", "label": "Oil embargo"}, {"x": "1974-08-09", "label": "Nixon resigns"}]
    out["nf-fall"] = {
        "type": "tabs",
        "title": "The fall of 1973 and 1974",
        "subtitle": "Daily close of the S&P 500, 3 January 1972 to 31 December 1975, its distance to the record close of 11 January 1973, to the next record on 17 July 1980, and its close at the end of each month from January 1972 to December 2025",
        "note": [
            "The index closed at a record 120.24 on 11 January 1973 and at 62.28 on 3 October 1974, which is 48.2% lower, 436 trading days later. The 20% mark below the record was passed on 27 November 1973, and from the low the index rose 44.8% by the end of 1975, still 25.0% below the record.",
            "The S&P 500 is a price index: dividends are not in it. On 31 December 2025 it closed at 6,845.50, about 57 times the record of 1973. On Robert Shiller's monthly data, consumer prices were 7.6 times their level of January 1973 in December 2025, and the index after consumer prices 7.6 times its level of that month.",
            "The third tab has a log scale, so equal distances are equal percentage changes.",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Index", chart("line", "S&P 500, daily close", index, {"close": "S&P 500"}, "number", 2, markers=events)),
            tab("From its record", chart("line", "S&P 500, distance to its record close", below, {"below": "Against the record of 11 January 1973"}, "percent", 4, area="down", markers=events)),
            tab("1972 to 2025", chart("line", "S&P 500, close at the end of each month, 1972 to 2025", since_1972, {"close": "S&P 500"}, "number", 2, log=True)),
        ],
    }

    # 3. the favourites: 21 shares between the record and the low of the index, and held to 1982
    change = (shares.loc["1974-10-03"] / shares.loc["1973-01-11"] - 1).rename(SHARES)
    change["S&P 500"] = sp500.loc["1974-10-03"] / sp500.loc["1973-01-11"] - 1
    change = change.sort_values()
    held = (shares.loc["1973-01-11":"1982-12-31"] / shares.loc["1973-01-11"]).mean(axis=1) * 100
    basket = pd.DataFrame({"basket": held, "index": sp500.loc["1973-01-11":"1982-12-31"] / sp500.loc["1973-01-11"] * 100}).dropna()
    out["nf-shares"] = {
        "type": "tabs",
        "title": "Nifty Fifty shares in the bear market",
        "subtitle": "Change in the price of 21 Nifty Fifty shares and the S&P 500 between the closes of 11 January 1973 and 3 October 1974, and equal amounts in the 21 shares next to the index, 11 January 1973 = 100, daily to 31 December 1982",
        "note": [
            "The 21 shares are the Nifty Fifty names with a daily price history under the same listing from 1972. The ones that were taken over or went bankrupt later are missing, among them Polaroid, Avon Products and Eastman Kodak, so the group looks better than the full list did.",
            "Prices are adjusted for share splits and leave out dividends, like the index. The two dates are the record close and the lowest close of the S&P 500. Each share had its own high and low: Disney fell 85.7% from its high of 2 January 1973 to its low of 17 December 1974.",
            "The second tab puts an equal amount in each share on 11 January 1973 and never trades.",
        ],
        "source": f"{SHARES_SOURCE}; {INDEX_SOURCE}",
        "tabs": [
            tab("Record to low", {"type": "hbar", "title": "Change in price, 11 January 1973 to 3 October 1974", "x": list(change.index), "series": [{"name": "Change in price", "data": values(change, 4)}], "format": "percent", "highlight": list(change.index).index("S&P 500")}),
            tab("Held to 1982", chart("line", "21 Nifty Fifty shares and the S&P 500, 11 January 1973 = 100", basket, {"basket": "21 shares, equal amounts", "index": "S&P 500"}, "number", 1)),
        ],
    }

    # 4. why: price, earnings and the multiple, and inflation next to what shares and bonds yielded
    parts = shiller.loc["1973-01":"1976-12", ["Price", "Earnings", "P/E"]]
    parts = parts / parts.loc["1973-01"] * 100
    rates = pd.DataFrame({
        "inflation": shiller["Consumer Price Index"].pct_change(12),
        "bond": shiller["Long Interest Rate"],
        "earnings": 1 / shiller["P/E"],
    }).loc["1968-01":"1982-12"]
    out["nf-split"] = {
        "type": "tabs",
        "title": "Earnings, the multiple and inflation",
        "subtitle": "Price, twelve-month earnings and their ratio of the S&P Composite with January 1973 at 100, monthly to December 1976, and US consumer price inflation over twelve months next to the 10-year government bond yield and the earnings yield of shares, January 1968 to December 1982",
        "note": [
            "The price is the average of the daily closes in a month and earnings are the reported earnings per share of the previous twelve months, interpolated between quarterly figures. Between January 1973 and September 1974 the price fell 42.5%, earnings rose 39.2% and the ratio went to 7.5 from 18.1.",
            "The earnings yield is twelve-month earnings divided by the price, the inverse of the price-to-earnings ratio.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("January 1973 = 100", chart("line", "Price, earnings and their ratio, January 1973 = 100", parts, {"Price": "Price", "Earnings": "Earnings", "P/E": "Price-to-earnings ratio"}, "number", 1)),
            tab("Inflation and yields", chart("line", "Inflation, bond yield and earnings yield", rates, {"inflation": "Inflation over twelve months", "bond": "10-year bond yield", "earnings": "Earnings yield of shares"}, "percent", 4)),
        ],
    }

    # 5. after inflation: the level of January 1973 in dollars, after consumer prices and with dividends
    since = shiller.loc["1973-01":"1992-12", ["Price", "Real Price", "Real Total Return Price"]]
    since = since / since.loc["1973-01"] - 1
    out["nf-real"] = chart(
        "line", "US shares against their level of January 1973", since,
        {"Price": "In dollars", "Real Price": "After consumer prices", "Real Total Return Price": "After prices, with dividends"}, "percent",
        subtitle="S&P Composite as a percentage above or below its level of January 1973: the price in dollars, the price adjusted for US consumer prices, and the adjusted price with dividends reinvested, monthly, January 1973 to December 1992",
        note=[
            "Monthly values are averages of the daily closes, so the fall in dollars to December 1974 is 43.4% here and 48.2% between the daily record and the daily low.",
            "Consumer prices rose 21.8% between January 1973 and December 1974 and were 2.3 times their level of January 1973 in July 1982.",
            "The third line is Shiller's real total return price, which reinvests dividends every month and leaves out taxes and costs.",
        ],
        source=SHILLER_SOURCE)

    # 6. the falls after the records of January 1973 and March 2000
    paths = {}
    for label, start in (("1973", "1973-01-11"), ("2000", "2000-03-24")):
        position = days.index(start)
        paths[label] = pd.Series((sp500.iloc[position : position + 701] / sp500.iloc[position] - 1).to_numpy())
    paths = pd.DataFrame(paths)
    after = {}
    for label, start in (("1973", "1973-01"), ("2000", "2000-08")):
        position = months.index(start)
        after[f"real {label}"] = (shiller["Real Price"].iloc[position : position + 181] / shiller["Real Price"].iloc[position] - 1).to_numpy()
        after[f"earnings {label}"] = (shiller["Earnings"].iloc[position : position + 181] / shiller["Earnings"].iloc[position] * 100).to_numpy()
    after = pd.DataFrame(after)
    out["nf-then-now"] = {
        "type": "tabs",
        "title": "Two falls of the S&P 500 by half",
        "subtitle": "Change in the S&P 500 over the 700 trading days after its record closes of 11 January 1973 and 24 March 2000, the price of the S&P Composite adjusted for consumer prices over the 180 months after its monthly highs of January 1973 and August 2000, and its twelve-month earnings over the first 48 of those months (month of the high = 100)",
        "note": [
            "Day 0 is the record close before each fall. The index was 48.2% below the record of 1973 on day 436 and 49.1% below the record of 2000 on day 637, which was 9 October 2002.",
            "In the other two tabs month 0 is the month with the highest monthly average price: January 1973 and August 2000. Month 180 is January 1988 and August 2015.",
            "Earnings are the reported earnings per share of the previous twelve months from Shiller's data.",
        ],
        "source": f"{INDEX_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("S&P 500", chart("line", "Change in the S&P 500 since its record close", paths, {"1973": "From 11 January 1973", "2000": "From 24 March 2000"}, "percent", xname="Trading days since the record close")),
            tab("After inflation", chart("line", "Real price of the S&P Composite since its monthly high", after, {"real 1973": "From January 1973", "real 2000": "From August 2000"}, "percent", xname="Months since the high")),
            tab("Earnings", chart("line", "Twelve-month earnings of the S&P Composite, month of the high = 100", after.iloc[:49], {"earnings 1973": "From January 1973", "earnings 2000": "From August 2000"}, "number", 1, xname="Months since the high")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
