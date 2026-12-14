"""The charts of /articles/food-price-crisis-2008.

Writes assets/data/article-charts/food-price-crisis-2008.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/food-price-crisis-2008.py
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

SLUG = "food-price-crisis-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_SOURCE = "Bank for International Settlements"
RICE, WHEAT, MAIZE = "Rice Thai 5%", "Wheat US HRW", "Maize"
GRAINS = {RICE: "Rice", WHEAT: "Wheat", MAIZE: "Maize"}
FERTILIZERS = {"DAP": "DAP", "Urea": "Urea", "Potassium chloride": "Potash"}
OIL = "Crude oil average"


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


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2012-12-31")
    out = {}

    prices = economics.get_commodity_prices(commodity=[*GRAINS, *FERTILIZERS, OIL])
    prices.index = prices.index.astype(str)
    real = economics.get_commodity_prices(commodity=[RICE, WHEAT], deflate_with="United States", rounding=2)
    real.index = real.index.astype(str)

    # the second tab of the first chart runs the same series to December 2025
    later = Economics(start_date="1960-01-01", end_date="2025-12-31").get_commodity_prices(commodity=list(GRAINS))
    later.index = later.index.astype(str)

    out["fp-grains"] = {
        "type": "tabs",
        "title": "Rice, wheat and maize prices",
        "subtitle": "US dollars per tonne, monthly average, January 2005 to December 2010 and, in the second tab, to December 2025",
        "note": [
            "Rice is Thai white rice with 5% broken grains, the usual benchmark of the export market. Wheat is US hard red winter wheat and maize is US No. 2 yellow, both priced at the Gulf of Mexico.",
            "Prices are in dollars of the day and not adjusted for inflation.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("2005 to 2010", line("Rice, wheat and maize prices, 2005 to 2010", prices.loc["2005-01":"2010-12"], GRAINS, "price", 2)),
            tab("2005 to 2025", line("Rice, wheat and maize prices, 2005 to 2025", later.loc["2005-01":"2025-12"], GRAINS, "price", 2)),
        ],
    }

    out["fp-inputs"] = {
        "type": "tabs",
        "title": "Fertilizer and crude oil prices",
        "subtitle": "Fertilizers in US dollars per tonne and crude oil in US dollars per barrel, monthly average, January 2005 to December 2010",
        "note": [
            "DAP is diammonium phosphate, the most traded phosphate fertilizer. Urea is the most used nitrogen fertilizer and is made from natural gas. Potash is potassium chloride.",
            "Potash is sold under contracts that are renegotiated a few times a year, so its line moves in steps. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Fertilizers", line("Fertilizer prices", prices.loc["2005-01":"2010-12"], FERTILIZERS, "price", 2)),
            tab("Crude oil", line("Crude oil price", prices.loc["2005-01":"2010-12"], {OIL: "Crude oil"}, "price", 2)),
        ],
    }

    base = prices.loc["2006-01":"2006-12", list(GRAINS)].mean()
    indexed = (prices[list(GRAINS)] / base * 100).loc["2007-01":"2008-12"]
    out["fp-sequence"] = line(
        "Rice, wheat and maize prices against 2006", indexed, GRAINS, "number", 1,
        subtitle="Monthly average price, January 2007 to December 2008, average of 2006 = 100",
        note=[
            "Each line is the monthly price divided by the average price of that grain in 2006, times 100. A value of 200 means twice the price of 2006.",
            "The averages of 2006 were $305 a tonne for rice, $192 for wheat and $122 for maize.",
        ],
        source=WB_SOURCE)

    def both(column):
        frame = pd.DataFrame({"real": real[column], "nominal": prices[column]}).loc["1962-01":"2012-12"]
        return line(f"{GRAINS[column]} price in real terms", frame,
                    {"real": "In dollars of December 2012", "nominal": "In dollars of the day"}, "price", 2, directLabels=False)

    out["fp-real"] = {
        "type": "tabs",
        "title": "Rice and wheat prices in real terms",
        "subtitle": "US dollars per tonne, monthly average, January 1962 to December 2012, deflated with US consumer prices",
        "note": [
            "The real price is each month's price multiplied by the US consumer price index of December 2012 and divided by the index of that month. Both lines therefore meet in December 2012.",
            "US consumer prices measure what a dollar bought in the United States. For a household that earns another currency, the exchange rate and local inflation change the picture.",
        ],
        "source": f"{WB_SOURCE}; US consumer prices via the {BIS_SOURCE}",
        "tabs": [tab("Rice", both(RICE)), tab("Wheat", both(WHEAT))],
    }

    countries = ["Egypt", "Philippines", "United States"]
    inflation = economics.get_inflation_rate(countries=countries, period="yearly")
    inflation.index = [int(str(year)) for year in inflation.index]
    out["fp-inflation"] = line(
        "Consumer price inflation in Egypt, the Philippines and the United States", inflation.loc[2003:2012],
        {country: country for country in countries}, "percent",
        subtitle="Change in the yearly average of consumer prices, 2003 to 2012",
        note=[
            "Inflation is the change in the average consumer price index of a year on the year before. It covers everything a household buys, with food as one part of it.",
        ],
        source=GMDB_SOURCE)

    def path(column, start, months=24):
        after = prices.loc[start:, column].iloc[: months + 1]
        return pd.Series((after / after.iloc[0] * 100).values)

    paths = pd.DataFrame({"rice2007": path(RICE, "2007-10"), "rice2010": path(RICE, "2010-06"), "wheat2010": path(WHEAT, "2010-06")})
    out["fp-then-now"] = {
        "type": "tabs",
        "title": "Grain prices around Russia's export ban of 2010",
        "subtitle": "US dollars per tonne, monthly average, January 2010 to December 2012, and in the second tab the price in the 24 months after October 2007 and June 2010, starting month = 100",
        "note": [
            "October 2007 is the month in which India first restricted its rice exports, and June 2010 the last month before the drought in Russia moved the wheat price.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Prices", line("Rice, wheat and maize prices", prices.loc["2010-01":"2012-12"], GRAINS, "price", 2)),
            tab("Against 2007", line("Grain prices after October 2007 and June 2010", paths,
                                      {"rice2007": "Rice from October 2007", "wheat2010": "Wheat from June 2010", "rice2010": "Rice from June 2010"},
                                      "number", 1, xname="Months after the starting month")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
