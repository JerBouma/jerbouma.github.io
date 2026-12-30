"""The charts of /articles/south-korea-economic-miracle.

Writes assets/data/article-charts/south-korea-economic-miracle.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, all of it from the
Global Macro Database, yearly from 1950 to 2025. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/south-korea-economic-miracle.py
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

SLUG = "south-korea-economic-miracle"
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
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Real GDP per person, South Korea, Ghana and the Philippines, 1950 to 1975
    poor = ["South Korea", "Ghana", "Philippines"]
    per_person_poor = yearly(economics.get_real_gross_domestic_product_per_capita(countries=poor, usd=True)).loc[1950:1975]
    out["skm-start"] = {
        **line(
            "Real GDP per person of South Korea, Ghana and the Philippines",
            per_person_poor,
            {country: country for country in poor},
            "number",
            0,
            markers=markers(("1953", "Armistice"), ("1961", "Coup")),
        ),
        "subtitle": "US dollars at constant prices, yearly, 1950 to 1975",
        "note": [
            "Gross domestic product per resident at constant prices, converted to US dollars at market exchange rates by the Global Macro Database. In 1960 South Korea produced about $1,040 per person, Ghana about $1,100 and the Philippines about $1,160.",
            "At market exchange rates these levels are a rough comparison: a dollar bought more in Seoul or Accra than in New York. The growth of each line is the more reliable part.",
        ],
        "source": GMD,
    }

    # 2. Exports and imports of South Korea, % of GDP, 1955 to 1996
    exports = yearly(economics.get_exports_to_gdp_ratio(countries="South Korea")).loc[1955:1996]
    imports = yearly(economics.get_imports_to_gdp_ratio(countries="South Korea")).loc[1955:1996]
    trade = pd.DataFrame({"Exports": exports["South Korea"], "Imports": imports["South Korea"]})
    out["skm-trade"] = {
        **line(
            "Exports and imports of South Korea",
            trade,
            {"Exports": "Exports", "Imports": "Imports"},
            "percent",
            markers=markers(("1964", "Devaluation")),
        ),
        "subtitle": "Goods and services, % of GDP, yearly, 1955 to 1996",
        "note": [
            "Exports and imports of goods and services against nominal GDP. Exports were about 3% of GDP in 1960, about a quarter in 1976 and about a third at their peak in 1987.",
            "Imports were larger than exports every year until 1983. The gap was paid for with foreign aid, Japanese grants and loans after 1965, and borrowing abroad.",
        ],
        "source": GMD,
    }

    # 3. Investment of South Korea, % of GDP, 1955 to 1996
    investment = yearly(economics.get_investment_to_gdp_ratio(countries="South Korea")).loc[1955:1996]
    out["skm-invest"] = {
        **line(
            "Investment of South Korea",
            investment,
            {"South Korea": "Investment"},
            "percent",
            area=True,
            markers=markers(("1973", "Heavy industry drive"), ("1980", "Recession")),
        ),
        "subtitle": "Gross capital formation, % of GDP, yearly, 1955 to 1996",
        "note": [
            "Gross capital formation (factories, machines, buildings, roads and stocks) as a share of nominal GDP. It was about 10% of GDP in 1960, about a third from 1978 and about 40% in the early 1990s.",
        ],
        "source": GMD,
    }

    # 4. Real GDP per person, South Korea, Japan and the United States, 1960 to 1996 and 1960 to 2025
    rich = ["South Korea", "Japan", "United States"]
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries=rich, usd=True)).loc[1960:2025]
    names = {country: country for country in rich}
    out["skm-catchup"] = {
        "type": "tabs",
        "title": "Real GDP per person",
        "subtitle": "US dollars at constant prices, log scale, yearly, 1960 to 1996, and 1960 to 2025",
        "note": [
            "Gross domestic product per resident at constant prices, converted to US dollars by the Global Macro Database, on a log scale, so that equal steps up are equal rates of growth. South Korea's output per person was about 17% of Japan's in 1960, 47% in 1996 and 97% in 2025.",
            "In 2025 South Korea produced about $37,400 per person, about 36 times its level of 1960, against about $38,600 in Japan and $67,900 in the United States.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1960 to 1996",
                line(
                    "Real GDP per person",
                    per_person.loc[1960:1996],
                    names,
                    "number",
                    0,
                    log=True,
                    markers=markers(("1980", "Recession"), ("1987", "Democracy"), ("1996", "OECD")),
                ),
            ),
            tab(
                "1960 to 2025",
                line(
                    "Real GDP per person",
                    per_person,
                    names,
                    "number",
                    0,
                    log=True,
                    markers=markers(("1980", "Recession"), ("1996", "OECD"), ("1998", "IMF crisis")),
                ),
            ),
        ],
    }

    # 5. Then and Now: South Korea from 1962 next to Bangladesh from 1978, 47 years
    pair = ["South Korea", "Bangladesh"]
    per_person_pair = yearly(economics.get_real_gross_domestic_product_per_capita(countries=pair, usd=True))
    exports_pair = yearly(economics.get_exports_to_gdp_ratio(countries=pair))
    starts = {"South Korea": 1962, "Bangladesh": 1978}
    years = 47
    index = pd.DataFrame(
        {
            f"{country} from {start}": per_person_pair[country].loc[start : start + years].values
            / per_person_pair[country].loc[start]
            for country, start in starts.items()
        },
        index=range(years + 1),
    )
    export_share = pd.DataFrame(
        {
            f"{country} from {start}": exports_pair[country].loc[start : start + years].values
            for country, start in starts.items()
        },
        index=range(years + 1),
    )
    labels = {column: column for column in index.columns}
    out["skm-bangladesh"] = {
        "type": "tabs",
        "title": "South Korea from 1962 and Bangladesh from 1978",
        "subtitle": "Yearly, by years from the start, 47 years",
        "note": [
            "Years from the start of each country's turn to exports: South Korea's first five-year plan of 1962 and the training of the first Desh Garments workers at Daewoo in 1978. Year 47 is 2009 for South Korea and 2025 for Bangladesh.",
            "Real GDP per person in US dollars at constant prices, as a multiple of its level in the first year. After 47 years South Korea's was about 23 times its level of 1962 and Bangladesh's almost five times its level of 1978.",
            "Exports of goods and services as a share of nominal GDP.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Real GDP per person",
                {
                    **line(
                        "Real GDP per person",
                        index,
                        labels,
                        "multiple",
                        3,
                        log=True,
                        xname="Years from the start",
                    ),
                    "subtitle": "Multiple of the first year, log scale, by years from the start",
                },
            ),
            tab(
                "Exports",
                {
                    **line(
                        "Exports",
                        export_share,
                        labels,
                        "percent",
                        xname="Years from the start",
                    ),
                    "subtitle": "Goods and services, % of GDP, by years from the start",
                },
            ),
        ],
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
