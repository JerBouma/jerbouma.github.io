"""The charts of /articles/greek-hyperinflation-1944.

Writes assets/data/article-charts/greek-hyperinflation-1944.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/greek-hyperinflation-1944.py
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

SLUG = "greek-hyperinflation-1944"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"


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


def yearly(start: str, end: str, countries: list, rounding: int | None = None) -> dict:
    """Yearly series of the countries from the Global Macro Database."""
    economics = Economics(start_date=f"{start}-01-01", end_date=f"{end}-12-31", rounding=rounding)
    data = {
        "inflation": economics.get_inflation_rate(period="yearly"),
        "balance": economics.get_government_deficit_to_gdp_ratio(),
        "spending": economics.get_government_expenditure_to_gdp_ratio(),
        "revenue": economics.get_government_revenue_to_gdp_ratio(),
        "debt": economics.get_government_debt_to_gdp_ratio(),
        "gdp per capita": economics.get_real_gross_domestic_product_per_capita(),
    }
    out = {}
    for name, frame in data.items():
        frame = frame[countries].astype(float)
        frame.index = frame.index.astype(str)
        out[name] = frame
    return out


def since(series: pd.Series, start: str, before: int, after: int, index: bool = False) -> list:
    """The series around a starting year, as it is or as an index with that year at 100."""
    position = series.index.get_loc(start)
    part = series.iloc[position - before : position + after + 1]
    return list(part / series.loc[start] * 100 if index else part)


def charts() -> dict:
    war = yearly("1925", "1960", ["Greece", "France", "Netherlands"])
    modern = yearly("2005", "2023", ["Venezuela"], rounding=10)
    out = {}

    inflation = war["inflation"]["Greece"]
    level = (1 + inflation.loc["1940":]).cumprod()
    level.loc["1939"] = 1.0
    level = level.sort_index()
    prices = pd.DataFrame({"Inflation": inflation, "Price level": level})
    out["grd-inflation"] = {
        "type": "tabs",
        "title": "Consumer prices in Greece",
        "subtitle": "Change in consumer prices per year on a log scale, 1940 to 1950, and the price level with 1939 = 1 on a log scale, 1939 to 1950",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. The fastest weeks of the inflation were in October and November 1944, at the end of the year, so they count for little in the average of 1944 and in full in that of 1945. That is why the largest yearly figure is the one for 1945, although prices rose fastest in 1944.",
            "On a log scale every step up is the same multiple. A value of 100% means prices doubled in a year, and 10,000% that they became 101 times as high.",
            "The figures for 1941 to 1945 are rough, and the order of size is the part to read. With 1939 = 1 the price level of 1946 is about 8.3 trillion.",
        ],
        "source": GMD,
        "tabs": [
            tab("Per year", line("Consumer price inflation in Greece per year", prices.loc["1940":"1950"], {"Inflation": "Inflation"}, "percent", log=True, min=0.01, max=10000000)),
            tab("Price level", line("Consumer price level in Greece", prices.loc["1939":"1950"], {"Price level": "Price level, 1939 = 1"}, "compact", 2, log=True, min=1, max=100000000000000)),
        ],
    }

    budget = pd.DataFrame(
        {
            "Revenue": war["revenue"]["Greece"],
            "Spending": war["spending"]["Greece"],
            "Deficit": -war["balance"]["Greece"],
        }
    ).loc["1932":"1960"]
    out["grd-budget"] = {
        "type": "tabs",
        "title": "Government budget of Greece",
        "subtitle": "Government revenue and spending as a share of GDP, yearly, 1932 to 1960, and the deficit as a share of GDP, 1948 to 1960",
        "note": [
            "The database has no budget figures for Greece from 1940 to 1947. The gap in the lines is the war, the occupation and the first years after it, for which no national accounts exist.",
            "The deficit is shown as a positive number: spending minus revenue, as a share of GDP.",
            "Revenue and spending of 1956 both stand at about 29% of GDP in the database, far above the years around it. I read that as a break in the source and not as a change in the budget.",
        ],
        "source": GMD,
        "tabs": [
            tab("Revenue and spending", line("Government revenue and spending of Greece as a share of GDP", budget, {"Revenue": "Revenue", "Spending": "Spending"}, "percent")),
            tab("Deficit", line("Government deficit of Greece as a share of GDP", budget.loc["1948":], {"Deficit": "Deficit"}, "percent", kind="bar")),
        ],
    }

    per_person = war["gdp per capita"]
    output = (per_person / per_person.loc["1939"] * 100).loc["1930":"1960"]
    out["grd-output"] = {
        "type": "tabs",
        "title": "Output per person in Greece and two other occupied countries",
        "subtitle": "Real GDP per person, 1939 = 100, yearly, Greece 1930 to 1960, and Greece, France and the Netherlands 1938 to 1960",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out growth that only comes from more people.",
            "The figures for the war years are reconstructions made afterwards from harvests, industrial output and trade, and are rough for all three countries. The size of the fall in Greece is the part to read, and the single years less so.",
        ],
        "source": GMD,
        "tabs": [
            tab("Greece", line("Real GDP per person in Greece", output, {"Greece": "Real GDP per person, 1939 = 100"}, "number", 1, area=True)),
            tab("Three occupied countries", line("Real GDP per person in Greece, France and the Netherlands", output.loc["1938":], {"Greece": "Greece", "France": "France", "Netherlands": "Netherlands"}, "number", 1)),
        ],
    }

    after = pd.DataFrame({"Inflation": inflation, "Debt": war["debt"]["Greece"]})
    later = Economics(start_date="1947-01-01", end_date="2025-12-31").get_inflation_rate(period="yearly")["Greece"].astype(float)
    later.index = later.index.astype(str)
    to_2025 = pd.DataFrame({"Inflation": later.loc["1947":"2025"]})
    out["grd-after"] = {
        "type": "tabs",
        "title": "Greece after the hyperinflation",
        "subtitle": "Change in consumer prices per year, 1947 to 1960 and 1947 to 2025, and government debt as a share of GDP, yearly, 1927 to 1960",
        "note": [
            "The inflation of 1946 is left out of the bars. The yearly figure for that year is 1,138.5%, because the average price level of 1945 still held the months before the second and third stabilisation, and it would flatten every bar after it.",
            "The database has no debt figure for Greece from 1940 to 1947. Greece had stopped paying on its foreign bonds in 1932 and reached a settlement with the bondholders in 1964, and the source does not say how that debt is counted in the figures after the war, so the fall is an order of size.",
            "On the second tab the drachma gave way to the euro on 1 January 2001, and the series runs on through that change. The figure for 2025 is the database's latest yearly figure.",
        ],
        "source": GMD,
        "tabs": [
            tab("1947 to 1960", line("Consumer price inflation in Greece per year", after.loc["1947":"1960"], {"Inflation": "Inflation"}, "percent", kind="bar")),
            tab("1947 to 2025", line("Consumer price inflation in Greece per year, 1947 to 2025", to_2025, {"Inflation": "Inflation"}, "percent", area=True)),
            tab("Government debt", line("Government debt of Greece as a share of GDP", after.loc["1927":"1960"], {"Debt": "Government debt"}, "percent")),
        ],
    }

    names = {"Greece": "Greece, from 1944", "Venezuela": "Venezuela, from 2018"}
    venezuela = modern["inflation"]["Venezuela"]
    by_year = pd.DataFrame(
        {"Greece": since(inflation, "1944", 4, 5), "Venezuela": since(venezuela, "2018", 4, 5)},
        index=range(-4, 6),
    )
    peak = {"Greece": "Greece, from 1939", "Venezuela": "Venezuela, from 2013"}
    by_peak = pd.DataFrame(
        {
            "Greece": since(per_person["Greece"], "1939", 0, 10, index=True),
            "Venezuela": since(modern["gdp per capita"]["Venezuela"], "2013", 0, 10, index=True),
        },
        index=range(0, 11),
    )
    budget_venezuela = pd.DataFrame({"Revenue": modern["revenue"]["Venezuela"], "Spending": modern["spending"]["Venezuela"]}).loc["2008":"2023"]
    out["grd-then-now"] = {
        "type": "tabs",
        "title": "Two hyperinflations: Greece and Venezuela",
        "subtitle": "Consumer price inflation per year on a log scale, from four years before to five years after 1944 and 2018, real GDP per person with 1939 and 2013 = 100 over the ten years after, and government revenue and spending of Venezuela as a share of GDP, 2008 to 2023",
        "note": [
            "Year 0 of the inflation lines is the year with a yearly figure of about 62,000% to 65,000%: 1944 for Greece and 2018 for Venezuela. The lines end in 1949 and 2023. For Greece the largest yearly figure is the one of 1945, because the fastest weeks fell at the end of 1944.",
            "Output per person is counted from the highest year before the fall, 1939 for Greece and 2013 for Venezuela, and both lines end ten years later, in 1949 and 2023.",
            "Venezuela published few official statistics between 2015 and 2019. The figures for those years are estimates collected by the database from international organisations, and ratios to GDP are rough in years with inflation of this size.",
        ],
        "source": GMD,
        "tabs": [
            tab("Inflation", line("Consumer price inflation by years since 1944 and 2018", by_year, names, "percent", log=True, min=0.01, max=10000000, xname="Years since 1944 (Greece) and 2018 (Venezuela)")),
            tab("Output per person", line("Real GDP per person by years since the peak", by_peak, peak, "number", 1, xname="Years since 1939 (Greece) and 2013 (Venezuela)")),
            tab("Venezuela's budget", line("Government revenue and spending of Venezuela as a share of GDP", budget_venezuela, {"Revenue": "Revenue", "Spending": "Spending"}, "percent")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
