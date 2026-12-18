"""The charts of /articles/smoot-hawley-tariff-act.

Writes assets/data/article-charts/smoot-hawley-tariff-act.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/smoot-hawley-tariff-act.py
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

SLUG = "smoot-hawley-tariff-act"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Global Macro Database"
COUNTRY = "United States"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=1, area=False, kind="line", **extra) -> dict:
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


def united_states() -> pd.DataFrame:
    """Exports, imports, GDP and prices of the United States per year, 1900 to 2025."""
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")
    data = pd.DataFrame(
        {
            "Exports": economics.get_exports(countries=COUNTRY)[COUNTRY],
            "Imports": economics.get_imports(countries=COUNTRY)[COUNTRY],
            "GDP": economics.get_gross_domestic_product(countries=COUNTRY)[COUNTRY],
            "Real GDP": economics.get_gross_domestic_product(countries=COUNTRY, inflation_adjusted=True)[COUNTRY],
            "Consumer prices": economics.get_consumer_price_index(countries=COUNTRY, period="yearly")[COUNTRY],
            "Deflator": economics.get_gross_domestic_product_deflator(countries=COUNTRY)[COUNTRY],
            "Exports to GDP": economics.get_exports_to_gdp_ratio(countries=COUNTRY)[COUNTRY],
            "Imports to GDP": economics.get_imports_to_gdp_ratio(countries=COUNTRY)[COUNTRY],
        }
    ).astype(float)
    data.index = data.index.astype(str)
    data["Inflation"] = data["Consumer prices"].pct_change()
    data["Real exports"] = data["Exports"] / data["Deflator"]
    data["Real imports"] = data["Imports"] / data["Deflator"]
    return data


def world() -> pd.DataFrame:
    """Exports in US dollars of every country with a value in each year from 1925 to 1938."""
    economics = Economics(start_date="1925-01-01", end_date="1938-12-31")
    exports = economics.get_exports(usd=True).astype(float)
    exports.index = exports.index.astype(str)
    return exports.loc["1925":"1938"].dropna(axis=1)


def since(series: pd.Series, start: str, years: int) -> list:
    """The series from a starting year as an index with that year at 100."""
    position = series.index.get_loc(start)
    return list(series.iloc[position : position + years + 1] / series.loc[start] * 100)


def charts() -> dict:
    us = united_states()
    exports = world()
    out = {}

    period = us.loc["1925":"1940"].copy()
    period["Exports bn"] = period["Exports"] / 1000
    period["Imports bn"] = period["Imports"] / 1000
    index = us[["Exports", "Imports", "GDP"]]
    index = (index / index.loc["1929"] * 100).loc["1925":"1940"]
    out["sh-trade"] = {
        "type": "tabs",
        "title": "Exports and imports of the United States",
        "subtitle": "Exports and imports of goods and services in billions of dollars, yearly, 1925 to 1940; and exports, imports and GDP at current prices as an index with 1929 = 100",
        "note": [
            "Exports and imports are goods and services together, at the prices of each year. Because prices fell by about a quarter between 1929 and 1933, the fall in dollars is larger than the fall in the amount of goods shipped.",
            "The Tariff Act of 1930 took effect in June 1930, so 1930 is half a year under the old duties and half a year under the new ones.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("In dollars", line("Exports and imports of the United States", period, {"Exports bn": "Exports", "Imports bn": "Imports"}, "number", 3)),
            tab("Against GDP", line("Exports, imports and GDP of the United States", index, {"GDP": "GDP", "Imports": "Imports", "Exports": "Exports"}, "number", 1)),
        ],
    }

    share = {"Exports to GDP": "Exports", "Imports to GDP": "Imports"}
    out["sh-share"] = {
        "type": "tabs",
        "title": "Trade as a share of GDP in the United States",
        "subtitle": "Exports and imports of goods and services as a share of GDP, yearly, 1925 to 1940, 1900 to 1975 and 1900 to 2025",
        "note": [
            "Both the trade values and GDP are at current prices, so a fall in the share means that trade fell more than the income of the country, whatever happened to prices.",
            "The export peaks of 1916 to 1920 and 1946 to 1947 are war supplies and post-war aid to Europe.",
            "2025 is the latest year in the database. In that year exports were 10.8% of GDP and imports 13.8%.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1925 to 1940", line("Exports and imports as a share of GDP in the United States", us.loc["1925":"1940"], share, "percent", 4)),
            tab("1900 to 1975", line("Exports and imports as a share of GDP in the United States", us.loc["1900":"1975"], share, "percent", 4)),
            tab("1900 to 2025", line("Exports and imports as a share of GDP in the United States", us.loc["1900":"2025"], share, "percent", 4)),
        ],
    }

    prices = us[["Consumer prices", "Deflator"]]
    prices = (prices / prices.loc["1929"] * 100).loc["1925":"1940"]
    real = us[["Exports", "Real exports"]]
    real = (real / real.loc["1929"] * 100).loc["1925":"1940"]
    out["sh-prices"] = {
        "type": "tabs",
        "title": "Prices in the United States",
        "subtitle": "Yearly change in the consumer price index, 1925 to 1940; the consumer price index and the GDP deflator as an index with 1929 = 100; and exports in dollars and after dividing by the GDP deflator, 1929 = 100",
        "note": [
            "The GDP deflator is the price of everything the country produces. The goods the United States exported and imported, with many farm products and raw materials among them, fell more in price than that, so exports after inflation fell less than the line shows.",
            "A duty in cents per pound or per yard stays the same when the price of the product falls, so it becomes a larger share of that price.",
            "The database repeats the consumer price index of 1928 in 1929, so the inflation of 0% in 1929 is a value carried forward and not a measurement.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Inflation", line("Consumer price inflation in the United States", us.loc["1925":"1940"], {"Inflation": "Inflation"}, "percent", 4, kind="bar")),
            tab("Price level", line("Consumer prices and the GDP deflator of the United States", prices, {"Consumer prices": "Consumer prices", "Deflator": "GDP deflator"}, "number", 1)),
            tab("Exports after inflation", line("Exports of the United States in dollars and after inflation", real, {"Real exports": "After inflation", "Exports": "In dollars"}, "number", 1)),
        ],
    }

    indexed = (exports / exports.loc["1929"] * 100).loc["1925":"1938"]
    out["sh-world"] = {
        "type": "tabs",
        "title": "Exports of six countries in US dollars",
        "subtitle": "Exports of goods and services converted to US dollars, as an index with 1929 = 100, yearly, 1925 to 1938",
        "note": [
            "The values are converted to dollars at the exchange rate of each year. The pound left gold in September 1931 and fell against the dollar, so British exports are 62.0% lower in 1932 than in 1929 in dollars and 47.2% lower in pounds. The dollar itself was devalued in 1933 and 1934, which lifts every other country's line from 1933.",
            "Of the 65 countries with a value for every year from 1925 to 1938, 48 had lost more than half of their dollar exports by 1932.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("United States, United Kingdom, Germany", line("Exports in US dollars", indexed, {"United States": "United States", "United Kingdom": "United Kingdom", "Germany": "Germany"}, "number", 1)),
            tab("Canada, France, Netherlands", line("Exports in US dollars", indexed, {"Canada": "Canada", "France": "France", "Netherlands": "Netherlands"}, "number", 1)),
        ],
    }

    years = 8
    names = {"From 1929": "From 1929", "From 2008": "From 2008"}
    compare = {}
    for column in ("Exports", "Imports", "Exports to GDP"):
        compare[column] = pd.DataFrame(
            {"From 1929": since(us[column], "1929", years), "From 2008": since(us[column], "2008", years)},
            index=range(years + 1),
        )
    out["sh-then-now"] = {
        "type": "tabs",
        "title": "Two falls in the trade of the United States",
        "subtitle": "Exports and imports of goods and services in dollars, and exports as a share of GDP, as an index with year 0 = 100, by years since 1929 and since 2008, yearly, to 1937 and 2016",
        "note": [
            "Year 0 is 1929 for the first line and 2008 for the second, the last full year before each fall. The values are at current prices.",
            "Prices fell by about a quarter in the first episode and hardly at all in the second, so part of the gap between the lines in dollars is deflation. The share of GDP on the third tab does not have that problem.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Exports", line("Exports of the United States, by years since the peak", compare["Exports"], names, "number", 1, xname="Years since the peak")),
            tab("Imports", line("Imports of the United States, by years since the peak", compare["Imports"], names, "number", 1, xname="Years since the peak")),
            tab("Exports to GDP", line("Exports as a share of GDP, by years since the peak", compare["Exports to GDP"], names, "number", 1, xname="Years since the peak")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
