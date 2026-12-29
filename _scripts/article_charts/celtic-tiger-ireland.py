"""The charts of /articles/celtic-tiger-ireland.

Writes assets/data/article-charts/celtic-tiger-ireland.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, all of it from the
Global Macro Database, yearly from 1980 to 2025. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/celtic-tiger-ireland.py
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

SLUG = "celtic-tiger-ireland"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(frame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame


def charts() -> dict:
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Government debt, % of GDP, 1980 to 2007
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries="Ireland")).loc[1980:2007]
    out["cel-debt"] = {
        **line(
            "Government debt of Ireland",
            debt,
            {"Ireland": "Government debt"},
            "percent",
            area=True,
            markers=markers(("1987", "Spending cuts")),
        ),
        "subtitle": "% of GDP, yearly, 1980 to 2007",
        "note": [
            "General government debt as a share of nominal GDP. It peaked at about 110% of GDP in 1987 and was about 36% in 2000.",
           
        ],
        "source": GMD,
    }

    # 2. Exports, % of GDP, Ireland and the United Kingdom, 1980 to 2007
    exports = yearly(economics.get_exports_to_gdp_ratio(countries=["Ireland", "United Kingdom"])).loc[1980:2007]
    out["cel-exports"] = {
        **line(
            "Exports of Ireland and the United Kingdom",
            exports,
            {"Ireland": "Ireland", "United Kingdom": "United Kingdom"},
            "percent",
            markers=markers(("1989", "Intel"), ("1993", "Single market")),
        ),
        "subtitle": "Exports of goods and services, % of GDP, yearly, 1980 to 2007",
        "note": [
            "Exports of goods and services against nominal GDP. The ratio can pass 100% because exports are counted at their full value, while GDP only counts the value added in the country: much of what Irish plants exported was made from imported parts.",
            "Irish exports were about 52% of GDP in 1987 and about 94% in 2000.",
        ],
        "source": GMD,
    }

    # 3. Unemployment rate, Ireland and the United Kingdom, and the population of Ireland, 1980 to 2007
    unemployment = yearly(
        economics.get_unemployment_rate(countries=["Ireland", "United Kingdom"], gmdb_source=True)
    ).loc[1980:2007]
    population = yearly(economics.get_population_statistics(countries="Ireland", gmdb_source=True)).loc[1980:2007]
    out["cel-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and population of Ireland",
        "subtitle": "Yearly, 1980 to 2007",
        "note": [
            "The unemployment rate is the share of the labour force without work and looking for it. In Ireland it was about 19% in 1987 and 4.4% in 2000.",
            "Population in millions. It fell from 1987 to 1989, when emigration was larger than the excess of births over deaths, and grew from about 3.5 million in 1990 to 4.4 million in 2007.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Unemployment",
                {
                    **line(
                        "Unemployment rate",
                        unemployment,
                        {"Ireland": "Ireland", "United Kingdom": "United Kingdom"},
                        "percent",
                        markers=markers(("1987", "Spending cuts")),
                    ),
                    "subtitle": "% of the labour force, yearly, 1980 to 2007",
                },
            ),
            tab(
                "Population",
                {
                    **line(
                        "Population of Ireland",
                        population,
                        {"Ireland": "Population"},
                        "number",
                        3,
                        markers=markers(("1987", "Spending cuts")),
                    ),
                    "subtitle": "Millions of people, yearly, 1980 to 2007",
                },
            ),
        ],
    }

    # 4. Real GDP per person, Ireland, the United Kingdom and Germany, 1985 to 2008 and 1985 to 2025
    countries = ["Ireland", "United Kingdom", "Germany"]
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries=countries, usd=True)).loc[1985:2025]
    names = {country: country for country in countries}
    out["cel-gdp"] = {
        "type": "tabs",
        "title": "Real GDP per person",
        "subtitle": "US dollars at constant prices, yearly, 1985 to 2008, and 1985 to 2025",
        "note": [
            "Gross domestic product per resident at constant prices, converted to US dollars by the Global Macro Database. Ireland's output per person was about 66% of the United Kingdom's in 1987 and passed it in 1999.",
            "From 2015 Irish GDP includes large profits and assets of foreign multinationals that were moved to Ireland, so the second tab overstates what Irish residents earn. In 2025 it was about $104,600 per person, against about $48,300 in the United Kingdom.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1985 to 2008",
                line(
                    "Real GDP per person",
                    per_person.loc[1985:2008],
                    names,
                    "number",
                    0,
                    markers=markers(("1987", "Spending cuts"), ("1999", "Passes the UK")),
                ),
            ),
            tab(
                "1985 to 2025",
                line(
                    "Real GDP per person",
                    per_person,
                    names,
                    "number",
                    0,
                    markers=markers(("1999", "Passes the UK"), ("2008", "Crash"), ("2015", "Assets move in")),
                ),
            ),
        ],
    }

    # 5. Then and Now: real GDP growth, Ireland and the United Kingdom, 2005 to 2025
    growth = yearly(
        economics.get_gross_domestic_product(countries=["Ireland", "United Kingdom"], inflation_adjusted=True, growth=True)
    ).loc[2005:2025]
    out["cel-growth"] = {
        **line(
            "Real GDP growth of Ireland and the United Kingdom",
            growth,
            {"Ireland": "Ireland", "United Kingdom": "United Kingdom"},
            "percent",
            kind="bar",
            markers=markers(("2015", "Assets move in")),
        ),
        "subtitle": "Change of real GDP on the year before, yearly, 2005 to 2025",
        "note": [
            "Growth of GDP at constant prices on the year before. Irish GDP grew about 25% in 2015, the year multinationals moved intellectual property and other assets worth many billions to Ireland.",
            "Ireland's Central Statistics Office publishes modified gross national income (GNI*) to leave out most of these effects; it is not in this chart.",
        ],
        "source": GMD,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
    for key, chart in data["charts"].items():
        print(key)


if __name__ == "__main__":
    main()
