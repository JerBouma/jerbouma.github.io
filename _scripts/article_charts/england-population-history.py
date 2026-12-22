"""The charts of /articles/england-population-history.

Writes assets/data/article-charts/england-population-history.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/england-population-history.py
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

SLUG = "england-population-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"

# the periods of the growth bars: first year, last year
PERIODS = [(1086, 1348), (1348, 1450), (1450, 1650), (1650, 1750), (1750, 1800), (1800, 1850), (1850, 1900), (1900, 1950), (1950, 2016)]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1086-01-01", end_date="2016-12-31")
    data = economics.get_millennium_of_macroeconomic_data()
    data.index = data.index.astype(str).astype(int)

    # the dataset counts people in thousands and GDP in millions of pounds
    population = data["Population (England)"].astype(float) / 1000
    real_gdp = data["Real GDP of England at market prices"].astype(float)
    nominal_gdp = data["Nominal GDP of England at market prices"].astype(float)
    real_per_person = real_gdp / population
    nominal_per_person = nominal_gdp / population

    # the whole United Kingdom, 1900 to 2025, where the England series of the Bank of England stops
    uk = Economics(start_date="1900-01-01", end_date="2025-12-31")
    uk_population = uk.get_population_statistics()["United Kingdom"].astype(float)
    uk_population.index = uk_population.index.astype(str).astype(int)
    uk_population = uk_population.loc[1900:2025]

    growth = pd.DataFrame(
        {"Growth": [(population[last] / population[first]) ** (1 / (last - first)) - 1 for first, last in PERIODS]},
        index=[f"{first} to {last}" for first, last in PERIODS],
    )
    out["pop-long"] = {
        "type": "tabs",
        "title": "Population of England",
        "subtitle": "Millions of people on a log scale, yearly, 1086 to 2016, the growth of the population a year per period, and the population of the United Kingdom in millions, 1900 to 2025",
        "note": [
            "The first census was held in 1801. Before that the figures are reconstructions: from the Domesday survey of 1086, the poll tax returns of 1377, manorial records and, from 1541, parish registers of baptisms and burials. Between those benchmarks the dataset fills in the years at a steady rate, which is why the line is smooth before 1541.",
            "On a log scale the same slope is the same growth rate, so the steep part of the line after 1750 is faster growth and not just a larger number of people.",
            "The bars show the growth rate a year between the first and the last year of each period.",
            "The Bank of England's series for England stops in 2016. The third tab is the population of the whole United Kingdom (England, Wales, Scotland and Northern Ireland) from the Global Macro Database, up to 2025. In 2016 it had 65.6 million people, against 55.2 million in England alone, so the two lines are not joined. The Bank of England's own figure for Great Britain and Northern Ireland in 2016, 65.6 million, is about the same.",
        ],
        "source": f"{BOE}; Global Macro Database (United Kingdom)",
        "tabs": [
            tab("1086 to 2016", line("Population of England", pd.DataFrame({"Population": population}), {"Population": "Population, millions"}, "number", 3, log=True, min=1, max=100)),
            tab("Growth per period", line("Growth of the population of England a year", growth, {"Growth": "Growth a year"}, "percent", 5, kind="bar")),
            tab("United Kingdom, 1900 to 2025", line("Population of the United Kingdom", pd.DataFrame({"Population": uk_population}), {"Population": "Population, millions"}, "number", 3, min=30, max=75)),
        ],
    }

    recovery = pd.DataFrame({"Population": population, "Level of 1348": population[1348]}).loc[1300:1650]
    out["pop-recovery"] = {
        "type": "line",
        "title": "Population of England after the Black Death",
        "x": [str(year) for year in recovery.index],
        "series": [
            {"name": "Population, millions", "data": values(recovery["Population"], 3), "area": True},
            {"name": "Level of 1348", "data": values(recovery["Level of 1348"], 3)},
        ],
        "format": "number",
        "subtitle": "Millions of people, yearly, 1300 to 1650, with the level of 1348",
        "note": [
            "The benchmarks in these years are the poll tax returns of 1377, a muster and tax survey of 1522 and the parish registers from 1541. The years in between are filled in at a steady rate, so the low of 1450 and the year in which the line passes the level of 1348 are estimates and could each be off by years.",
            "The fall of 1315 to 1325 is the Great Famine and the cattle plague that followed it.",
        ],
        "source": BOE,
    }

    base = slice(1340, 1347)
    medieval = pd.DataFrame(
        {
            "Population": population / population.loc[base].mean() * 100,
            "Output per person": real_per_person / real_per_person.loc[base].mean() * 100,
        }
    )
    modern = pd.DataFrame(
        {
            "Population": population / population.loc[1700:1709].mean() * 100,
            "Output per person": real_per_person / real_per_person.loc[1700:1709].mean() * 100,
        }
    )
    out["pop-output"] = {
        "type": "tabs",
        "title": "Population and output per person in England",
        "subtitle": "Population and real GDP per person, average of 1340 to 1347 = 100, yearly, 1270 to 1700, and average of 1700 to 1709 = 100 on a log scale, 1700 to 2016",
        "note": [
            "Real GDP per person is the real GDP of England divided by its population. Before 1700 output is built up from estimates of farming, industry and services, and a single year can swing with one harvest, so I compare averages of ten years (eight for 1340 to 1347, the years before the plague).",
        ],
        "source": BOE,
        "tabs": [
            tab("1270 to 1700", line("Population and real GDP per person in England", medieval.loc[1270:1700], {"Population": "Population", "Output per person": "Real GDP per person"}, "number", 1)),
            tab("1700 to 2016", line("Population and real GDP per person in England", modern.loc[1700:2016], {"Population": "Population", "Output per person": "Real GDP per person"}, "amount", 1, log=True, min=50, max=5000)),
        ],
    }

    per_person = pd.DataFrame({"Nominal": nominal_per_person, "Real": real_per_person}).loc[1270:2016]
    index = per_person / per_person.loc[1270] * 100
    out["pop-per-person"] = {
        "type": "tabs",
        "title": "Nominal and real GDP per person in England",
        "subtitle": "GDP per person at the prices of each year and at the prices of 2013, 1270 = 100, on a log scale, yearly, 1270 to 2016, and real GDP per person in pounds of 2013 on a log scale",
        "note": [
            "Nominal GDP per person is the output of a year at the prices of that year, divided by the population. Real GDP per person is the same output at the prices of 2013, so the gap between the two lines is the rise in prices.",
            "The dataset has one figure for nominal GDP before 1270, the Domesday year 1086, so the chart starts in 1270.",
            "Pounds of 2013 for the thirteenth century say how much was produced, measured with the prices of 2013. They can't say what such an income felt like: most of what 2013 produced did not exist.",
        ],
        "source": BOE,
        "tabs": [
            tab("Nominal and real", line("Nominal and real GDP per person in England", index, {"Nominal": "Nominal GDP per person", "Real": "Real GDP per person"}, "compact", 1, log=True, min=10, max=10000000)),
            tab("Real, in pounds", line("Real GDP per person in England", per_person, {"Real": "Real GDP per person, pounds of 2013"}, "amount", 0, log=True, min=100, max=100000)),
        ],
    }

    later = Economics(start_date="1990-01-01", end_date="2024-12-31")
    japan_population = later.get_population_statistics()["Japan"].astype(float)
    japan_per_person = later.get_real_gross_domestic_product_per_capita()["Japan"].astype(float)
    japan = pd.DataFrame({"Population": japan_population, "Per person": japan_per_person})
    japan.index = japan.index.astype(str).astype(int)
    japan["Output"] = japan["Per person"] * japan["Population"]
    since = japan[["Per person", "Output", "Population"]].loc[2000:2024]
    since = since / since.loc[2008] * 100
    out["pop-then-now"] = {
        "type": "tabs",
        "title": "Population and output of Japan",
        "subtitle": "Population in millions, yearly, 1990 to 2024, and real GDP, real GDP per person and population, 2008 = 100, 2000 to 2024",
        "note": [
            "Real GDP is real GDP per person multiplied by the population, both from the same database.",
            "The index is set to 100 in 2008, the year with the largest population. Output fell in 2009 with the financial crisis, so the level of 2008 is a high starting point.",
        ],
        "source": GMD,
        "tabs": [
            tab("Population", line("Population of Japan", japan.loc[1990:2024], {"Population": "Population, millions"}, "number", 3, min=120, max=130)),
            tab("Output", line("Real GDP, real GDP per person and population of Japan", since, {"Per person": "Real GDP per person", "Output": "Real GDP", "Population": "Population"}, "number", 1)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
