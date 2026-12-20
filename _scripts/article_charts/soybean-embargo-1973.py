"""The charts of /articles/soybean-embargo-1973.

Writes assets/data/article-charts/soybean-embargo-1973.json and nothing else.
The US food and core price indices before the last three years need a FRED API key in
the environment (FRED_API_KEY); every series comes from the Finance Toolkit's Economics
module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/soybean-embargo-1973.py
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

SLUG = "soybean-embargo-1973"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
BLS = "US Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers"

SOYBEANS, MEAL, OIL, WHEAT, MAIZE = "Soybeans", "Soybean meal", "Soybean oil", "Wheat US HRW", "Maize"
PALM, SUNFLOWER = "Palm oil", "Sunflower oil"
MEAL_SHARE, OIL_SHARE = 0.80, 0.18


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


def since(series: pd.Series, start: str, steps: int) -> list:
    """The series from a starting month as an index with that month at 100."""
    position = series.index.get_loc(start)
    return list(series.iloc[position : position + steps + 1] / series.loc[start] * 100)


def data() -> dict:
    """Monthly prices in dollars, the real soybean price and US inflation by component."""
    economics = Economics(start_date="1960-01-01", end_date="2023-12-31", fred_api_key=os.environ["FRED_API_KEY"])
    prices = economics.get_commodity_prices(commodity=[SOYBEANS, MEAL, OIL, WHEAT, MAIZE, PALM, SUNFLOWER]).astype(float)
    prices.index = prices.index.astype(str)

    # the soybean price in the dollars of December 2023
    real = economics.get_commodity_prices(commodity=[SOYBEANS], deflate_with="United States", rounding=2)[SOYBEANS].astype(float)
    real.index = real.index.astype(str)

    inflation = pd.DataFrame(
        {
            name: economics.get_inflation_rate("United States", measure=measure)["United States"]
            for name, measure in {"All items": "all", "Food": "food", "Core": "core"}.items()
        }
    ).astype(float)
    inflation.index = inflation.index.astype(str)

    # the same soybean price up to December 2025, in the dollars of December 2025
    recent = Economics(start_date="1960-01-01", end_date="2025-12-31")
    nominal_2025 = recent.get_commodity_prices(commodity=[SOYBEANS]).astype(float)[SOYBEANS]
    nominal_2025.index = nominal_2025.index.astype(str)
    real_2025 = recent.get_commodity_prices(commodity=[SOYBEANS], deflate_with="United States", rounding=2)[SOYBEANS].astype(float)
    real_2025.index = real_2025.index.astype(str)
    return {"prices": prices, "real": real, "inflation": inflation, "nominal_2025": nominal_2025, "real_2025": real_2025}


def charts() -> dict:
    source = data()
    prices, real, inflation = source["prices"], source["real"], source["inflation"]
    out = {}

    dollars = prices.loc["1970-01":"1976-12"]
    index = dollars / dollars.loc["1972-06"] * 100
    out["soy-prices"] = {
        "type": "tabs",
        "title": "Prices of soybeans, wheat and maize",
        "subtitle": "Monthly average, January 1970 to December 1976: soybeans in US dollars per tonne, and soybeans, wheat and maize with June 1972 = 100",
        "note": [
            "Soybeans are US soybeans delivered in Rotterdam, the price a European buyer paid including freight. Wheat is US hard red winter and maize US No. 2 yellow, both as export prices at the US Gulf.",
            "The figures are averages of a month. Within June 1973 the price moved more than the average shows: the embargo of 27 June fell in the last days of the month with the highest average.",
        ],
        "source": PINK,
        "tabs": [
            tab("Soybeans", line("Price of soybeans", dollars, {SOYBEANS: "Soybeans"}, "number", 1, area=True)),
            tab("Soybeans, wheat and maize", line("Prices of soybeans, wheat and maize, June 1972 = 100", index, {SOYBEANS: "Soybeans", WHEAT: "Wheat", MAIZE: "Maize"}, "number", 1)),
        ],
    }

    products = prices[[SOYBEANS, MEAL, OIL]].loc["1973-01":"1974-12"].copy()
    # what the meal and the oil of a tonne of beans sold for
    products["Products"] = MEAL_SHARE * products[MEAL] + OIL_SHARE * products[OIL]
    out["soy-products"] = {
        "type": "tabs",
        "title": "Prices of soybeans, soybean meal and soybean oil",
        "subtitle": "Monthly average in US dollars per tonne, January 1973 to December 1974: the three prices, and a tonne of soybeans next to the meal and oil it yields",
        "note": [
            "A crushed soybean gives about four fifths meal, which is fed to animals, and just under one fifth oil. The second tab values the products of a tonne of beans at 0.80 tonnes of meal and 0.18 tonnes of oil, before the cost of crushing.",
            "The beans and the meal are quoted delivered in Rotterdam and the oil at the mill in the Netherlands, so these are the prices a European buyer paid and not the prices on a farm in the United States.",
        ],
        "source": PINK,
        "tabs": [
            tab("Beans, meal and oil", line("Prices of soybeans, soybean meal and soybean oil", products, {SOYBEANS: "Soybeans", MEAL: "Soybean meal", OIL: "Soybean oil"}, "number", 1)),
            tab("Beans and their products", line("A tonne of soybeans and the meal and oil it yields", products, {SOYBEANS: "Soybeans", "Products": "Meal and oil from a tonne"}, "number", 1)),
        ],
    }

    months = inflation.loc["1972-01":"1975-12"]
    out["soy-food"] = {
        **line("Consumer price inflation in the United States", months, {"Food": "Food", "All items": "All items", "Core": "All items less food and energy"}, "percent", directLabels=False),
        "subtitle": "Change in consumer prices on the same month a year earlier, January 1972 to December 1975: food, all items, and all items less food and energy",
        "note": [
            "Food is the food index of the consumer price index for all urban consumers: food bought for use at home and food eaten out.",
            "Prices were frozen for 60 days from 13 June 1973. The freeze on food other than beef ended on 18 July, which moved part of the rise in food prices into August.",
        ],
        "source": BLS,
    }

    long = pd.DataFrame({"Real": real, "Nominal": prices[SOYBEANS]}).loc["1962-01":"2023-12"]
    longer = pd.DataFrame({"Real": source["real_2025"], "Nominal": source["nominal_2025"]}).loc["1962-01":"2025-12"]
    first = line("Price of soybeans in dollars and after inflation", long, {"Real": "After inflation", "Nominal": "In dollars"}, "number", 1, directLabels=False)
    first["subtitle"] = "Monthly average in US dollars per tonne, January 1962 to December 2023, in dollars of the day and in dollars of December 2023"
    second = line("Price of soybeans in dollars and after inflation", longer, {"Real": "After inflation", "Nominal": "In dollars"}, "number", 1, directLabels=False)
    second["subtitle"] = "Monthly average in US dollars per tonne, January 1962 to December 2025, in dollars of the day and in dollars of December 2025"
    out["soy-real"] = {
        "type": "tabs",
        "title": "Price of soybeans in dollars and after inflation",
        "subtitle": "Monthly average in US dollars per tonne, in dollars of the day and after US inflation, January 1962 to December 2023 and to December 2025",
        "note": [
            "The real price is the dollar price divided by the US consumer price index of the same month and multiplied by the index of the last month, December 2023 or December 2025, so both lines end at the same value. The chart starts in January 1962 because the monthly consumer price index behind it has gaps in 1960 and 1961, and the real line has a gap in October 2025, a month the source has no consumer price index for.",
            "The soybeans are US soybeans delivered in Rotterdam. A price in another country's currency, or after another country's inflation, has a different history.",
        ],
        "source": f"{PINK}, and {BLS} via the Bank for International Settlements",
        "tabs": [tab("1962 to 2023", first), tab("1962 to 2025", second)],
    }

    steps = 20
    bans = pd.DataFrame({"1973": since(prices[SOYBEANS], "1973-06", steps), "2022": since(prices[PALM], "2022-04", steps)}, index=range(steps + 1))
    oils = prices[[PALM, OIL, SUNFLOWER]].loc["2021-01":"2023-12"]
    out["soy-then-now"] = {
        "type": "tabs",
        "title": "Two export bans: soybeans in 1973 and palm oil in 2022",
        "subtitle": "Price of soybeans by months since June 1973 and of palm oil by months since April 2022, month of the ban = 100, to February 1975 and December 2023, and vegetable oils in US dollars per tonne, January 2021 to December 2023",
        "note": [
            "Month 0 is the month in which the ban started: June 1973 for the US embargo on soybeans of 27 June, and April 2022 for Indonesia's ban on exports of palm oil of 28 April, which ended on 23 May.",
            "Palm oil is Malaysian palm oil delivered in north-west Europe, so it is the price outside Indonesia. Soybean oil and sunflower oil are quoted in north-west Europe as well.",
        ],
        "source": PINK,
        "tabs": [
            tab("Months since the ban", line("Price by months since the ban", bans, {"1973": "Soybeans from June 1973", "2022": "Palm oil from April 2022"}, "number", 1, xname="Months since June 1973 and April 2022", directLabels=False)),
            tab("Vegetable oils in 2022", line("Prices of palm oil, soybean oil and sunflower oil", oils, {PALM: "Palm oil", OIL: "Soybean oil", SUNFLOWER: "Sunflower oil"}, "number", 0)),
        ],
    }
    # the numbers used in the text
    s, m, o, w, c, pa = (prices[k] for k in (SOYBEANS, MEAL, OIL, WHEAT, MAIZE, PALM))
    f = inflation
    ys = s.groupby(s.index.str[:4]).mean()
    facts = {
        "soy jun72, jun73, ratio": (s["1972-06"], s["1973-06"], s["1973-06"] / s["1972-06"]),
        "soy avg 1970-1971, 1960s": (s["1970-01":"1971-12"].mean(), s["1960-01":"1969-12"].mean(), s["1970-01":"1972-06"].min(), s["1970-01":"1972-06"].max()),
        "soy jul73 / jun73, sep73/jun73, nov73": (s["1973-07"] / s["1973-06"] - 1, s["1973-09"] / s["1973-06"] - 1, s["1973-11"], s["1973-11"] / s["1973-06"] - 1),
        "soy may73/apr73, jun73/may73": (s["1973-05"] / s["1973-04"] - 1, s["1973-06"] / s["1973-05"] - 1),
        "soy first month above 470": [k for k in s["1973-07":].index if s[k] > s["1973-06"]][:1],
        "soy max to 2023": (s.idxmax(), s.max()),
        "soy yearly 1970-1977": ys["1970":"1977"].round(0).to_dict(),
        "soy avg 1974-1976": s["1974-01":"1976-12"].mean(),
        "index jun73": index.loc["1973-06"].round(1).to_dict(),
        "index peaks": {k: (index[k].idxmax(), round(index[k].max(), 1)) for k in (SOYBEANS, WHEAT, MAIZE)},
        "wheat jul72, jan73, jul73, aug73, feb74": (w["1972-07"], w["1973-01"], w["1973-07"], w["1973-08"], w["1974-02"], w["1973-08"] / w["1973-07"] - 1),
        "maize jun72, jun73, peak": (c["1972-06"], c["1973-06"], c["1970-01":"1976-12"].idxmax(), c["1970-01":"1976-12"].max()),
        "meal jun72, jun73, jul73, sep73": (m["1972-06"], m["1973-06"], m["1973-07"], m["1973-09"], m["1973-07"] / m["1972-06"], m["1973-09"] / m["1973-07"] - 1),
        "oil jun73, jul73, oct74": (o["1973-06"], o["1973-07"], o["1974-10"], o["1970-01":"1976-12"].idxmax()),
        "products jan73..dec73": products.loc["1973-01":"1973-12"].round(0).to_dict(),
        "products minus beans": (products["Products"] - products[SOYBEANS]).round(0).to_dict(),
        "food, all, core": f.loc[["1972-06", "1972-12", "1973-03", "1973-06", "1973-07", "1973-08", "1973-12", "1974-02", "1974-12"]].round(4).to_dict(),
        "food max": (f["Food"]["1972-01":"1975-12"].idxmax(), f["Food"]["1972-01":"1975-12"].max()),
        "food max since 1948..2023": (f["Food"].idxmax(), f["Food"].max(), f["Food"].dropna().index[0]),
        "food months above 13.6% after jun73": [k for k in f["1973-07":"1976-12"].index if f["Food"][k] > f["Food"]["1973-06"]],
        "food minus core jun73": f["Food"]["1973-06"] - f["Core"]["1973-06"],
        "real jun73, record, later max": (real["1973-06"], real.idxmax(), real.max(), real["1973-07":].idxmax(), real["1973-07":].max()),
        "real avg 1960s, 1980s, 2000-2023, dec2023, jun72": (real["1962-01":"1969-12"].mean(), real["1980-01":"1989-12"].mean(), real["2000-01":"2023-12"].mean(), real["2023-12"], real["1972-06"]),
        "real 2012 peak": (real["2008-01":"2014-12"].idxmax(), real["2008-01":"2014-12"].max(), s["2008-01":"2014-12"].idxmax(), s["2008-01":"2014-12"].max()),
        "real later max / jun73": real["1973-07":].max() / real["1973-06"] - 1,
        "real min": (real.idxmin(), real.min()),
        "palm 2021-01..2023-12": pa["2021-01":"2023-12"].round(0).to_dict(),
        "palm apr22, may22, jul22, sep22, dec23": (pa["2022-07"] / pa["2022-04"] - 1, pa["2022-09"] / pa["2022-04"] - 1, pa["2023-12"] / pa["2022-04"] - 1, pa["2022-03"]),
        "palm record": (pa.idxmax(), pa.max()),
        "palm avg 2019": pa["2019-01":"2019-12"].mean(),
        "palm mar22 / jan21": pa["2022-03"] / pa["2021-01"],
        "soyoil & sunflower jul22 / apr22": (prices[OIL]["2022-07"] / prices[OIL]["2022-04"] - 1, prices[SUNFLOWER]["2022-07"] / prices[SUNFLOWER]["2022-04"] - 1),
        "bans": bans.round(1).to_dict(),
        "2025: dec25 nominal, real jun73, dec25/jun73 real, avg 2025": (source["nominal_2025"]["2025-12"], source["real_2025"]["1973-06"], source["real_2025"]["2025-12"] / source["real_2025"]["1973-06"], source["nominal_2025"]["2025-01":"2025-12"].mean()),
    }
    for name, value in facts.items():
        print(f"{name:44s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
