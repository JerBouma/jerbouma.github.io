"""The charts of /articles/supply-chain-crisis-2021.

Writes assets/data/article-charts/supply-chain-crisis-2021.json and nothing else.
The full history of the US goods and services price indices needs a FRED API key in
the environment (FRED_API_KEY); every series comes from the Finance Toolkit's
Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/supply-chain-crisis-2021.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "supply-chain-crisis-2021"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GSCPI = "Federal Reserve Bank of New York, Global Supply Chain Pressure Index"
BLS = "US Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers"
CENSUS = "US Census Bureau, Advance Monthly Sales for Retail and Food Services"
FED = "Federal Reserve Board, G.17 Industrial Production and Capacity Utilization"
PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
PORTWATCH = "IMF PortWatch, Daily Chokepoint Transit Calls and Trade Volume Estimates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def months(frame):
    """The same data with the index as YYYY-MM text."""
    frame = frame.copy()
    frame.index = frame.index.astype(str).str[:7]
    return frame


def charts() -> dict:
    economics = Economics(start_date="1957-01-01", end_date="2025-12-31")
    out = {}

    pressure = months(economics.get_supply_chain_pressure_index())
    index_name = {"World": "Supply chain pressure"}
    out["sc-pressure"] = {
        "type": "tabs",
        "title": "Global Supply Chain Pressure Index",
        "subtitle": "Standard deviations from the average, monthly, January 1998 to December 2024, January 2019 to December 2023 and January 1998 to December 2025",
        "note": [
            "The index combines 27 series: the cost of shipping by sea and air, and the delivery times, backlogs and purchased stocks that manufacturers report in seven economies. The part of each series that follows demand is taken out first. Zero is the average and 1 is one standard deviation above it.",
            "The New York Fed estimates the whole history again with every release, so a month's value can differ slightly between releases. These are the values of the release that ran to the end of 2025; up to December 2024 they are the same as in the release before it.",
        ],
        "source": GSCPI,
        "tabs": [
            tab("1998 to 2024", line("Global Supply Chain Pressure Index", pressure.loc["1998-01":"2024-12"], index_name, "ratio", 2)),
            tab("2019 to 2023", line("Global Supply Chain Pressure Index", pressure.loc["2019-01":"2023-12"], index_name, "ratio", 2)),
            tab("1998 to 2025", line("Global Supply Chain Pressure Index", pressure.loc["1998-01":"2025-12"], index_name, "ratio", 2)),
        ],
    }

    demand = pd.DataFrame({
        "sales": months(economics.get_retail_sales(inflation_adjusted=True))["United States"],
        "output": months(economics.get_industrial_production_index())["United States"],
    })
    demand = demand / demand.loc["2020-02"] * 100
    out["sc-demand"] = line(
        "Retail sales and industrial production in the United States", demand.loc["2019-01":"2022-12"],
        {"sales": "Real retail sales", "output": "Industrial production"}, "number", 1,
        subtitle="February 2020 = 100, monthly, January 2019 to December 2022; retail sales adjusted for consumer prices",
        note=[
            "Retail sales are the Census Bureau's sales of shops and restaurants, seasonally adjusted, divided by the consumer price index for all items of the same month. They measure what Americans bought, wherever it was made.",
            "Industrial production is the Federal Reserve's index of the real output of manufacturing, mining and utilities in the United States. It stands in here for supply, although a large share of the goods was made in Asia.",
            "February 2021 is low in both series because of a winter storm in Texas.",
        ],
        source=f"{CENSUS}; {BLS}; {FED}")

    metals = months(economics.get_commodity_prices(commodity=["Tin", "Aluminum", "Copper"]))
    metals = metals / metals.loc["2019-01":"2019-12"].mean() * 100
    out["sc-inputs"] = line(
        "Prices of tin, aluminium and copper", metals.loc["2019-01":"2023-12"],
        {"Tin": "Tin", "Aluminum": "Aluminium", "Copper": "Copper"}, "number", 0,
        subtitle="Monthly average price in US dollars per tonne, average of 2019 = 100, January 2019 to December 2023",
        note=[
            "Tin is the solder in every circuit board, aluminium goes into cars, cans and packaging, and copper into wiring and motors.",
            "The highest months, February and March 2022, came after Russia invaded Ukraine on 24 February 2022. Russia is a large producer of aluminium, so those two months are not about supply chains alone.",
        ],
        source=PINK)

    inflation = pd.DataFrame({
        measure: months(economics.get_inflation_rate("United States", measure=measure))["United States"]
        for measure in ["goods", "services"]
    })
    both = {"goods": "Goods", "services": "Services"}
    out["sc-inflation"] = {
        "type": "tabs",
        "title": "Goods and services inflation in the United States",
        "subtitle": "Change in consumer prices on the same month a year earlier, January 2019 to December 2024 and January 1957 to December 2024",
        "note": [
            "Goods are the 'commodities' of the consumer price index: everything a household buys that is a thing, including food and petrol. Services include rents, the largest item.",
            "Petrol is part of goods, so the highest month, March 2022, also carries the rise in the oil price after Russia invaded Ukraine on 24 February 2022.",
        ],
        "source": BLS,
        "tabs": [
            tab("2019 to 2024", line("Goods and services inflation in the United States", inflation.loc["2019-01":"2024-12"], both, "percent")),
            tab("Since 1957", line("Goods and services inflation in the United States", inflation.loc["1957-01":"2024-12"], both, "percent")),
        ],
    }

    canals = economics.get_chokepoint_transits(chokepoints=["Panama Canal", "Suez Canal"]).xs("Total", axis=1, level=1)
    canals.index = canals.index.astype(str)
    per_day = canals.groupby(canals.index.str[:7]).mean()
    out["sc-then-now"] = {
        "type": "tabs",
        "title": "Canal traffic, supply chain pressure and goods inflation",
        "subtitle": "Average number of ships per day in each month; the Global Supply Chain Pressure Index in standard deviations from the average; and US goods inflation on a year earlier, January 2023 to December 2024",
        "note": [
            "The Panama Canal Authority cut the number of daily passages from the summer of 2023 because a drought had lowered the lake that feeds the locks. Attacks on ships in the Red Sea began in November 2023, and ships that avoid the Red Sea skip the Suez Canal.",
            "A ship is counted on the day it crosses the boundary PortWatch draws around a canal, read from the position signals ships broadcast.",
        ],
        "source": f"{PORTWATCH}; {GSCPI}; {BLS}",
        "tabs": [
            tab("Ships per day", line("Ships through the Panama Canal and the Suez Canal", per_day.loc["2023-01":"2024-12"], {"Panama Canal": "Panama Canal", "Suez Canal": "Suez Canal"}, "number", 1)),
            tab("Supply chain pressure", line("Global Supply Chain Pressure Index", pressure.loc["2023-01":"2024-12"], index_name, "ratio", 2)),
            tab("Goods inflation", line("Goods inflation in the United States", inflation.loc["2023-01":"2024-12"], {"goods": "Goods"}, "percent")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
