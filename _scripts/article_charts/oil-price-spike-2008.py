"""The charts of /articles/oil-price-spike-2008.

Writes assets/data/article-charts/oil-price-spike-2008.json and nothing else.
The daily futures prices need a FinancialModelingPrep key in the environment; the World Bank's
monthly prices, the exchange rate and the inflation rates come through the Finance Toolkit
without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oil-price-spike-2008.py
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

SLUG = "oil-price-spike-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

FUTURES_SOURCE = "NYMEX front-month futures, daily prices via FinancialModelingPrep"
WORLD_BANK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
BIS_SOURCE = "Bank for International Settlements, exchange rates"
INFLATION_SOURCE = "US Bureau of Labor Statistics, CPI-U; Eurostat, HICP"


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


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    # 1. the monthly average of WTI over twelve years
    economics = Economics(start_date="1998-01-01", end_date="2009-12-31")
    dollars = economics.get_commodity_prices(commodity=["Crude oil WTI"], rounding=2)["Crude oil WTI"].astype(float)
    dollars.index = dollars.index.astype(str)
    # where it stands: the same monthly average up to December 2025
    later = Economics(start_date="1998-01-01", end_date="2025-12-31").get_commodity_prices(commodity=["Crude oil WTI"], rounding=2)["Crude oil WTI"].astype(float)
    later.index = later.index.astype(str)
    later = later.loc["1998-01":"2025-12"]
    out["o08-decade"] = {
        "type": "tabs",
        "title": "WTI crude oil",
        "subtitle": "Monthly average spot price of West Texas Intermediate, US dollars per barrel, logarithmic scale, January 1998 to December 2009 and, in the second tab, to December 2025",
        "note": [
            "A monthly average is lower than the highest day of the month: July 2008 averaged $133.40, and the nearest futures contract closed at $145.29 on 3 July.",
            "On a logarithmic scale equal distances are equal percentage changes, so the rise of 1999 and the rise of 2007 to 2008 can be compared by their slope.",
            "Prices are in dollars of the day, not adjusted for inflation.",
        ],
        "source": WORLD_BANK_SOURCE,
        "tabs": [
            tab("1998 to 2009", chart("line", "WTI crude oil", dollars.to_frame("wti"), {"wti": "WTI"}, "price", 2, log=True)),
            tab("1998 to 2025", chart("line", "WTI crude oil", later.to_frame("wti"), {"wti": "WTI"}, "price", 2, log=True)),
        ],
    }

    # 2. the same barrel in dollars and in euros
    euros = economics.get_commodity_prices(commodity=["Crude oil WTI"], currency="EUR", rounding=2)["Crude oil WTI"].astype(float)
    euros.index = euros.index.astype(str)
    both = pd.DataFrame({"usd": dollars, "eur": euros}).loc["2002-01":"2009-12"]
    indexed = both / both.loc["2002-01"] * 100
    out["o08-euro"] = chart(
        "line", "WTI crude oil in dollars and in euros", indexed, {"usd": "In US dollars", "eur": "In euros"}, "number", 1,
        subtitle="Monthly average spot price of West Texas Intermediate in each currency, January 2002 = 100, to December 2009",
        note=[
            "The euro price is the World Bank's dollar price converted at the average exchange rate of each month, as published by the Bank for International Settlements.",
            "In January 2002 the barrel cost $19.70 or €22.31, and in June 2008 $133.90 or €86.10.",
        ],
        source=f"{WORLD_BANK_SOURCE}; {BIS_SOURCE}")

    # 3. the nearest futures contract by day
    toolkit = Toolkit(["CLUSD"], api_key=API_KEY, start_date="2006-03-22", end_date="2023-03-31", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    change = close.pct_change()
    daily = pd.DataFrame({"close": close, "change": change}).loc["2008-01-02":"2009-06-30"]
    out["o08-daily"] = {
        "type": "tabs",
        "title": "WTI crude oil, front-month futures contract",
        "subtitle": "Daily close of the nearest NYMEX contract in US dollars per barrel, and its change from the previous close, 2 January 2008 to 30 June 2009",
        "note": [
            "The series follows the contract nearest to delivery and changes contract around each expiry. The rise of 15.7% on 22 September 2008 came on the last trading day of the October contract, and the close of $33.87 on 19 December 2008 on the last trading day of the January contract.",
            "The highest trade, $147.27 on 11 July 2008, came within the day. The highest close was $145.29, on 3 July.",
        ],
        "source": FUTURES_SOURCE,
        "tabs": [
            tab("Close", chart("line", "Daily close", daily, {"close": "Close"}, "price", 2)),
            tab("Daily change", chart("bar", "Change from the previous close", daily, {"change": "Daily change"}, "percent", 4)),
        ],
    }

    # 4. consumer prices in the United States and the euro area
    economics = Economics(start_date="2007-01-01", end_date="2023-06-30")
    countries = ["United States", "Euro Area"]
    headline = economics.get_inflation_rate(countries=countries, measure="all").astype(float)
    core = economics.get_inflation_rate(countries=countries, measure="core").astype(float)
    energy = economics.get_inflation_rate(countries=countries, measure="energy").astype(float)
    for frame in (headline, core, energy):
        frame.index = frame.index.astype(str)

    def prices(country, start, end) -> pd.DataFrame:
        return pd.DataFrame({"all": headline[country], "core": core[country]}).loc[start:end]

    names = {"all": "All items", "core": "Without food and energy"}
    out["o08-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation",
        "subtitle": "Change in consumer prices from the same month a year earlier, January 2007 to December 2009",
        "note": [
            "All items is the full consumer price index: the CPI for the United States and the harmonised index (HICP) for the euro area. The second line leaves out food and energy, and the energy tab shows the energy part of each index on its own.",
        ],
        "source": INFLATION_SOURCE,
        "tabs": [
            tab("United States", chart("line", "United States", prices("United States", "2007-01", "2009-12"), names, "percent", 4)),
            tab("Euro area", chart("line", "Euro area", prices("Euro Area", "2007-01", "2009-12"), names, "percent", 4)),
            tab("Energy prices", chart("line", "Energy", energy.loc["2007-01":"2009-12"], {"United States": "United States", "Euro Area": "Euro area"}, "percent", 4)),
        ],
    }

    # 5. the 250 trading days after the highest close of 2008 and of 2022
    def path(peak) -> pd.Series:
        start = close.index.get_loc(peak)
        after = close.iloc[start:start + 251]
        return pd.Series((after / after.iloc[0] * 100).to_numpy(), index=range(len(after)))

    paths = pd.DataFrame({"2008": path("2008-07-03"), "2022": path("2022-03-08")})
    out["o08-then-now"] = {
        "type": "tabs",
        "title": "WTI crude oil after two highs, and US inflation",
        "subtitle": "Daily close of the nearest NYMEX contract over the 250 trading days after 3 July 2008 and after 8 March 2022, close of that day = 100; US consumer price inflation, January 2021 to June 2023",
        "note": [
            "Day 0 is the highest close of each year: $145.29 on 3 July 2008 and $123.70 on 8 March 2022. Day 250 is 1 July 2009 in the first path and 7 March 2023 in the second.",
        ],
        "source": f"{FUTURES_SOURCE}; {INFLATION_SOURCE}",
        "tabs": [
            tab("Oil price by trading day", chart("line", "Close after the high", paths, {"2008": "After 3 July 2008", "2022": "After 8 March 2022"}, "number", 1, xname="Trading days after the highest close")),
            tab("US inflation", chart("line", "United States", prices("United States", "2021-01", "2023-06"), names, "percent", 4)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
