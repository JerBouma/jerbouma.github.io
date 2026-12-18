"""The charts of /articles/soviet-grain-deal-1972.

Writes assets/data/article-charts/soviet-grain-deal-1972.json and nothing else.
The US food, energy and core price indices before the last three years need a FRED API
key in the environment (FRED_API_KEY); every series comes from the Finance Toolkit's
Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/soviet-grain-deal-1972.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "soviet-grain-deal-1972"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
BLS = "US Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers"

WHEAT, MAIZE, SOYBEANS, OIL = "Wheat US HRW", "Maize", "Soybeans", "Crude oil average"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def since(series: pd.Series, start: str, steps: int, index: bool = False) -> list:
    """The series from a starting month, as it is or as an index with the start at 100."""
    position = series.index.get_loc(start)
    part = series.iloc[position : position + steps + 1]
    return list(part / series.loc[start] * 100 if index else part)


def data() -> dict:
    """Monthly prices in dollars, the real wheat price and US inflation by component."""
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31", fred_api_key=os.environ["FRED_API_KEY"])
    prices = economics.get_commodity_prices(commodity=[WHEAT, MAIZE, SOYBEANS, OIL]).astype(float)
    prices.index = prices.index.astype(str)

    # the wheat price in the dollars of December 1977
    until_1977 = Economics(start_date="1960-01-01", end_date="1977-12-31")
    real = until_1977.get_commodity_prices(commodity=[WHEAT], deflate_with="United States", rounding=2)[WHEAT].astype(float)
    real.index = real.index.astype(str)

    # the same up to December 2025, for the tab on where the price stands
    real_2025 = economics.get_commodity_prices(commodity=[WHEAT], deflate_with="United States", rounding=2)[WHEAT].astype(float)
    real_2025.index = real_2025.index.astype(str)

    inflation = pd.DataFrame(
        {
            name: economics.get_inflation_rate("United States", measure=measure)["United States"]
            for name, measure in {"All items": "all", "Food": "food", "Energy": "energy", "Core": "core"}.items()
        }
    ).astype(float)
    inflation.index = inflation.index.astype(str)
    return {"prices": prices, "real": real, "real_2025": real_2025, "inflation": inflation}


def charts() -> dict:
    source = data()
    prices, real, real_2025, inflation = source["prices"], source["real"], source["real_2025"], source["inflation"]
    out = {}

    dollars = prices.loc["1970-01":"1977-12"]
    index = dollars / dollars.loc["1972-07"] * 100
    out["ggr-grains"] = {
        "type": "tabs",
        "title": "Prices of wheat, maize and soybeans",
        "subtitle": "Monthly average, January 1970 to December 1977: wheat in US dollars per tonne, and wheat, maize and soybeans with July 1972 = 100",
        "note": [
            "Wheat is US hard red winter, the type the Soviet Union bought most of, as an export price at the US Gulf. Maize is US No. 2 yellow at the Gulf and soybeans are US soybeans delivered in Rotterdam.",
            "These are prices of new sales. The Soviet contracts of July and August 1972 had fixed prices and were delivered until August 1973, so that wheat left the country at about the price of July 1972.",
            "The Soviet Union bought about 440 million bushels of wheat (about 12 million tonnes) for roughly 700 million dollars, at 1.63 to 1.65 dollars a bushel (about 60 dollars a tonne). That was half of the 865 million bushels the United States had in stock on 1 July 1972. The export subsidy, at its highest 47 cents a bushel, cost about 300 million dollars for the year (GAO, 1973).",
        ],
        "source": PINK,
        "tabs": [
            tab("Wheat", line("Price of wheat", dollars, {WHEAT: "Wheat"}, "number", 1, area=True)),
            tab("Wheat, maize and soybeans", line("Prices of wheat, maize and soybeans, July 1972 = 100", index, {WHEAT: "Wheat", MAIZE: "Maize", SOYBEANS: "Soybeans"}, "number", 1)),
        ],
    }

    months = inflation.loc["1971-01":"1976-12"]
    out["ggr-food"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United States",
        "subtitle": "Change in consumer prices on the same month a year earlier, January 1971 to December 1976: food, all items, and all items less food and energy",
        "note": [
            "Food is the food index of the consumer price index for all urban consumers: food bought for use at home and food eaten out. Energy is petrol, heating oil, gas and electricity.",
            "The United States had price controls in these years, and in the summer of 1973 the retail prices of meat, poultry and eggs were frozen for a time while grain prices rose. The food index went up 6.0% in August 1973 alone.",
        ],
        "source": BLS,
        "tabs": [
            tab("Food and all items", line("Inflation of food, all items and all items less food and energy", months, {"Food": "Food", "All items": "All items", "Core": "All items less food and energy"}, "percent")),
            tab("Food and energy", line("Inflation of food and energy", months, {"Food": "Food", "Energy": "Energy"}, "percent")),
        ],
    }

    both = prices[[WHEAT, OIL]].loc["1970-01":"1977-12"]
    both = both / both.loc["1972-07"] * 100
    out["ggr-oil"] = {
        "type": "line",
        "title": "Prices of wheat and crude oil",
        "subtitle": "Monthly average in US dollars, July 1972 = 100, January 1970 to December 1977, log scale",
        "note": [
            "Crude oil is the World Bank's average of Brent, Dubai and West Texas Intermediate. For the early 1970s the source has posted prices that change a few times a year, so the oil line moves in steps.",
            "On a log scale equal distances are equal percentage changes: a doubling is the same step at 100 as at 300.",
        ],
        "source": PINK,
        "x": [str(label) for label in both.index],
        "series": [{"name": "Wheat", "data": values(both[WHEAT], 1)}, {"name": "Crude oil", "data": values(both[OIL], 1)}],
        "format": "number",
        "log": True,
    }

    real_index = real / real.loc["1960-01":"1971-12"].mean() * 100
    frame = pd.DataFrame({"Real": real_index, "Nominal": prices[WHEAT] / prices[WHEAT].loc["1960-01":"1971-12"].mean() * 100}).loc["1960-01":"1977-12"]
    long_index = real_2025 / real_2025.loc["1960-01":"1971-12"].mean() * 100
    long_frame = pd.DataFrame({"Real": long_index, "Nominal": prices[WHEAT] / prices[WHEAT].loc["1960-01":"1971-12"].mean() * 100}).loc["1960-01":"2025-12"]
    names = {"Real": "After inflation", "Nominal": "In dollars"}
    out["ggr-real"] = {
        "type": "tabs",
        "title": "Price of wheat in dollars and after inflation",
        "subtitle": "US hard red winter wheat, monthly, January 1960 to December 1977 and January 1960 to December 2025, in US dollars and deflated with US consumer prices, average of 1960 to 1971 = 100",
        "note": [
            "The real price is the dollar price divided by the US consumer price index of the same month. Both lines are set to 100 at their own average of 1960 to 1971.",
            "From January 1960 to June 1972 the dollar price stayed between 52 and 71 dollars a tonne. The US government supported the price farmers got, paid them to leave about 50 million acres a year unplanted and held the surplus in storage: from 1953 to 1972 the wheat in store at the start of a season was on average 75% of a year's use.",
            "In December 2025 a tonne cost 242.8 dollars, 4.0 times its price of July 1972 in dollars and about half of it after inflation. October 2025 has no value after inflation because the consumer price index in the data has no reading for that month.",
        ],
        "source": f"{PINK}, and {BLS} via the Bank for International Settlements",
        "tabs": [
            tab("1960 to 1977", {"type": "line", "title": "Price of wheat in dollars and after inflation, 1960 to 1977", "x": [str(label) for label in frame.index], "series": [{"name": "After inflation", "data": values(frame["Real"], 1)}, {"name": "In dollars", "data": values(frame["Nominal"], 1)}], "format": "number"}),
            tab("1960 to 2025", line("Price of wheat in dollars and after inflation, 1960 to 2025", long_frame, names, "number", 1)),
        ],
    }

    steps = 23
    wheat = pd.DataFrame(
        {"1972": since(prices[WHEAT], "1972-07", steps, index=True), "2022": since(prices[WHEAT], "2022-01", steps, index=True)},
        index=range(steps + 1),
    )
    food = pd.DataFrame(
        {"1972": since(inflation["Food"], "1972-07", steps), "2022": since(inflation["Food"], "2022-01", steps)},
        index=range(steps + 1),
    )
    names = {"1972": "From July 1972", "2022": "From January 2022"}
    out["ggr-then-now"] = {
        "type": "tabs",
        "title": "Two wheat shocks: 1972 and 2022",
        "subtitle": "Price of US hard red winter wheat by months since July 1972 and since January 2022, first month = 100, and US food inflation in the same months, to June 1974 and December 2023",
        "note": [
            "Month 0 is the last month before each shock reached the price: July 1972, in which the Soviet buying started, and January 2022, the month before Russia invaded Ukraine.",
            "Food inflation is the change in the US food price index on the same month a year earlier.",
        ],
        "source": f"{PINK}, and {BLS}",
        "tabs": [
            tab("Wheat price", line("Price of wheat by months since the start", wheat, names, "number", 1, xname="Months since July 1972 and January 2022")),
            tab("US food inflation", line("US food inflation by months since the start", food, names, "percent", xname="Months since July 1972 and January 2022")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
