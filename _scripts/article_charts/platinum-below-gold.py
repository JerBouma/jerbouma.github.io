"""The charts of /articles/platinum-below-gold.

Writes assets/data/article-charts/platinum-below-gold.json and nothing else.
The monthly platinum and gold prices come from the World Bank's Commodity Price Data (the Pink
Sheet), the rand per dollar from the Bank for International Settlements and South African consumer
prices from the Finance Toolkit's Economics module. The daily prices of 2015 are platinum and gold
futures from FinancialModelingPrep, which need the key in FINANCIAL_MODELING_PREP_API_KEY.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/platinum-below-gold.py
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

SLUG = "platinum-below-gold"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
RAND = "World Bank, Commodity Price Data (The Pink Sheet); Bank for International Settlements, daily exchange rates; South African consumer prices"
FUTURES = "Platinum and gold futures via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

    prices = economics.get_commodity_prices(commodity=["Platinum", "Gold"])
    prices.index = prices.index.astype(str)
    prices["Ratio"] = prices["Platinum"] / prices["Gold"]

    # 1. Platinum and gold, monthly, 2000 to 2021 and 2000 to 2025
    events = markers(("2008-01", "Power cuts"), ("2011-09", "Gold record"), ("2015-01", "Below gold"), ("2015-09", "Dieselgate"))
    out["ptg-prices"] = {
        "type": "tabs",
        "title": "Platinum and gold prices",
        "subtitle": "US dollars per troy ounce, monthly average, 2000 to 2021 and 2000 to 2025",
        "note": [
            "Monthly averages of the London prices in US dollars, not adjusted for inflation. The best single days were higher: platinum traded above $2,000 on several days in the spring of 2008.",
            "Platinum's monthly average was below gold's from September 2011 to January 2013 and in March 2013, above it again from April 2013 to December 2014, and below it in every month from January 2015 to December 2025.",
        ],
        "source": WORLD_BANK,
        "tabs": [
            tab("2000 to 2021", chart("Platinum and gold prices", prices.loc["2000-01":"2021-12"], {"Platinum": "Platinum", "Gold": "Gold"}, "price", 0, markers=events)),
            tab("2000 to 2025", chart("Platinum and gold prices", prices.loc["2000-01":"2025-12"], {"Platinum": "Platinum", "Gold": "Gold"}, "price", 0, markers=events)),
        ],
    }

    # 2. The price of platinum in ounces of gold, monthly, 1960 to 2025
    out["ptg-ratio"] = chart(
        "Price of platinum in ounces of gold",
        prices.loc["1960-01":"2025-12"],
        {"Ratio": "Platinum / gold"},
        "ratio",
        3,
        markers=markers(("1971-08", "Dollar leaves gold"), ("2008-05", "Twice gold"), ("2015-01", "Below gold")),
        hlines=[{"value": 1, "label": "Same price"}],
        subtitle="Monthly average price of platinum divided by that of gold, 1960 to 2025",
        source=WORLD_BANK,
        note=[
            "Until 1971 gold was held close to the official price of $35 an ounce, so the ratio of the 1960s mostly follows the platinum price.",
            "From 1960 to 2014 platinum cost more than gold in about nine of every ten months, about 1.7 times as much on average. It was briefly below gold in 1975 and 1977, for long spells from 1981 to 1985, briefly in 1991 and 1992, and from September 2011 to early 2013.",
            "The lowest month was May 2025, when an ounce of platinum cost 0.30 ounces of gold. In December 2025 it was 0.44.",
        ],
    )

    # 3. Platinum in dollars and in rand, monthly, 2011 to 2019, January 2011 = 100
    rates = economics.get_exchange_rates(countries="South Africa", period="daily")["South Africa"].dropna()
    rates.index = pd.PeriodIndex(rates.index).to_timestamp()
    rand = rates.resample("ME").mean()
    rand.index = rand.index.strftime("%Y-%m")

    consumer_prices = economics.get_consumer_price_index(countries="South Africa", period="monthly")["South Africa"]
    consumer_prices.index = consumer_prices.index.astype(str)

    frame = pd.DataFrame({"Dollars": prices["Platinum"], "Rand": prices["Platinum"] * rand})
    frame["Real rand"] = frame["Rand"] / consumer_prices
    frame = frame.loc["2011-01":"2019-12"]
    frame = frame / frame.loc["2011-01"] * 100
    out["ptg-rand"] = chart(
        "Platinum price in dollars and in rand",
        frame,
        {"Dollars": "Dollars", "Rand": "Rand", "Real rand": "Rand after inflation"},
        "number",
        1,
        markers=markers(("2014-01", "Strike"), ("2015-09", "Dieselgate")),
        hlines=[{"value": 100, "label": "January 2011"}],
        subtitle="Monthly average, January 2011 = 100, 2011 to 2019",
        source=RAND,
        note=[
            "The rand price is the World Bank's dollar price times the average rand per dollar of the month. The real rand price divides that by South Africa's consumer price index.",
            "The rand went from about 6.9 per dollar in January 2011 to about 16.4 in January 2016.",
        ],
    )

    # 4. Platinum and gold futures around the EPA's notice to Volkswagen, 17 September 2015 = 100
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    toolkit = Toolkit(["PLUSD", "GCUSD"], api_key=key, start_date="2015-08-03", end_date="2015-12-31", benchmark_ticker=None)
    futures = toolkit.get_historical_data()["Close"][["PLUSD", "GCUSD"]]
    futures.index = pd.PeriodIndex(futures.index).to_timestamp().strftime("%Y-%m-%d")
    futures = futures / futures.loc["2015-09-17"] * 100
    out["ptg-diesel"] = chart(
        "Platinum and gold futures prices",
        futures,
        {"PLUSD": "Platinum", "GCUSD": "Gold"},
        "number",
        1,
        markers=markers(("2015-09-18", "EPA notice")),
        hlines=[{"value": 100, "label": "17 September"}],
        subtitle="Daily close, 17 September 2015 = 100, 3 August to 31 December 2015",
        source=FUTURES,
        note=[
            "The Environmental Protection Agency sent its notice of violation to Volkswagen on Friday 18 September 2015. The futures are the nearest contracts traded in New York, which differ a little from the London prices of the other charts.",
        ],
    )

    # 5. Then and Now: platinum and gold in 2024 and 2025, December 2024 = 100
    frame = prices[["Platinum", "Gold"]].loc["2024-01":"2025-12"]
    frame = frame / frame.loc["2024-12"] * 100
    out["ptg-2025"] = chart(
        "Platinum and gold prices",
        frame,
        {"Platinum": "Platinum", "Gold": "Gold"},
        "number",
        1,
        hlines=[{"value": 100, "label": "December 2024"}],
        subtitle="Monthly average in US dollars, December 2024 = 100, 2024 and 2025",
        source=WORLD_BANK,
        note=[
            "In December 2025 platinum cost $1,893 an ounce on average and gold $4,309.",
        ],
    )
    return out


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
