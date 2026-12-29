"""The charts of /articles/china-reform-and-opening.

Writes assets/data/article-charts/china-reform-and-opening.json and nothing else.
Real GDP, real GDP per person and exports as a share of GDP come from the Global Macro
Database, inflation from the Toolkit's yearly inflation series, all through the Finance
Toolkit's Economics module (no key needed).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/china-reform-and-opening.py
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

SLUG = "china-reform-and-opening"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen)"
COUNTRIES = ["China", "India", "Vietnam"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, fmt, digits=4, **extra) -> dict:
    """A line chart of every column of frame."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": str(column), "data": values(frame[column], digits)} for column in frame.columns],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str).str[:4]
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    out = {}

    per_person = years(economics.get_real_gross_domestic_product_per_capita(countries=COUNTRIES))
    gdp = years(economics.get_gross_domestic_product(countries="China", inflation_adjusted=True, gmdb_source=True))["China"]
    exports = years(economics.get_exports_to_gdp_ratio(countries=["China", "India"]))
    inflation = years(economics.get_inflation_rate(countries="China", period="yearly"))["China"]

    # 1. Real GDP per person, China and India, 1978 = 100, log axis
    rebased = per_person[["China", "India"]] / per_person.loc["1978", ["China", "India"]] * 100
    china = per_person["China"]
    events = [
        {"x": "1959", "label": "Famine"},
        {"x": "1978", "label": "Reform"},
        {"x": "1992", "label": "Southern Tour"},
    ]
    out["cro-output"] = {
        "type": "tabs",
        "title": "Real GDP per person in China and India",
        "subtitle": "Yearly, in constant local prices, 1978 = 100, log scale",
        "note": [
            f"China's output per person fell {1 - china.loc['1962'] / china.loc['1959']:.0%} from 1959 to 1962, the years of the famine after the Great Leap Forward, "
            f"and was {china.loc['1978'] / china.loc['1952']:.1f} times its level of 1952 in 1978.",
            f"From 1978 to 2008 it rose {china.loc['2008'] / china.loc['1978']:.1f} times, against {per_person.loc['2008', 'India'] / per_person.loc['1978', 'India']:.1f} times in India. "
            f"In 2025 it was {china.loc['2025'] / china.loc['1978']:.0f} times its level of 1978.",
            "The figures for China rest on its official statistics, and several economists estimate that growth after 1978 was slower than they show. Each country is measured in its own prices, so the chart compares growth, not living standards.",
        ],
        "source": GMD,
        "tabs": [
            tab("1952 to 2008", line("Real GDP per person", rebased.loc["1952":"2008"], "number", 1, log=True, markers=events)),
            tab(
                "1952 to 2025",
                line("Real GDP per person", rebased.loc["1952":"2025"], "number", 1, log=True, markers=events + [{"x": "2001", "label": "WTO"}]),
            ),
        ],
    }

    # 2. Exports as a share of GDP, China and India, 1970 to 2008
    share = exports.loc["1970":"2008"]
    out["cro-exports"] = {
        **line(
            "Exports as a share of GDP in China and India",
            share,
            "percent",
            4,
            markers=[
                {"x": "1980", "label": "Shenzhen"},
                {"x": "1992", "label": "Southern Tour"},
                {"x": "2001", "label": "WTO"},
            ],
        ),
        "subtitle": "Exports of goods and services as a share of GDP, yearly, 1970 to 2008",
        "note": [
            f"China's exports were {exports.loc['1978', 'China']:.0%} of GDP in 1978, {exports.loc['1990', 'China']:.0%} in 1990 and {exports.loc['2007', 'China']:.0%} in 2007.",
            f"Part of the jump from {exports.loc['1993', 'China']:.0%} in 1993 to {exports.loc['1994', 'China']:.0%} in 1994 comes from the exchange rate: on 1 January 1994 China merged its official rate with the market rate, "
            "and the yuan fell from about 5.8 to about 8.7 per dollar, which raised the value of exports in yuan.",
        ],
        "source": GMD,
    }

    # 3. Inflation in China, 1978 to 2000
    prices = pd.DataFrame({"Inflation": inflation.loc["1978":"2000"]})
    out["cro-prices"] = {
        **line(
            "Inflation in China",
            prices,
            "percent",
            4,
            area=True,
            markers=[
                {"x": "1988", "label": "Price reform"},
                {"x": "1992", "label": "Southern Tour"},
                {"x": "1994", "label": "Peak"},
            ],
        ),
        "subtitle": "Change in consumer prices from the year before, yearly, 1978 to 2000",
        "note": [
            f"Inflation was {inflation.loc['1988']:.1%} in 1988 and {inflation.loc['1989']:.1%} in 1989, fell to {inflation.loc['1990']:.1%} in 1990 "
            f"and rose to {inflation.loc['1994']:.1%} in 1994, before prices fell from 1998 to 2000.",
        ],
        "source": GMD,
    }

    # 4. Real GDP growth of China, 1978 to 2008 and 1978 to 2025
    growth = pd.DataFrame({"Real GDP growth": gdp.pct_change().loc["1978":"2025"]})
    average = (gdp.loc["2008"] / gdp.loc["1978"]) ** (1 / 30) - 1
    growth_events = [{"x": "1989", "label": "Tiananmen"}, {"x": "1992", "label": "Southern Tour"}]
    out["cro-growth"] = {
        "type": "tabs",
        "title": "Real GDP growth in China",
        "subtitle": "Growth of real GDP from the year before, yearly, 1978 to 2008 and 1978 to 2025",
        "note": [
            f"From 1978 to 2008 real GDP grew by {average:.1%} a year on average. Growth was {growth.loc['1989', 'Real GDP growth']:.1%} in 1989, "
            f"{growth.loc['1990', 'Real GDP growth']:.1%} in 1990 and {growth.loc['1992', 'Real GDP growth']:.1%} in 1992.",
            f"In 2025 it was {growth.loc['2025', 'Real GDP growth']:.1%}. The figures for China rest on its official statistics.",
        ],
        "source": GMD,
        "tabs": [
            tab("1978 to 2008", line("Real GDP growth", growth.loc["1978":"2008"], "percent", 4, markers=growth_events)),
            tab(
                "1978 to 2025",
                line("Real GDP growth", growth.loc["1978":"2025"], "percent", 4, markers=growth_events + [{"x": "2020", "label": "Pandemic"}]),
            ),
        ],
    }

    # 5. Then and Now: real GDP per person by years from 1978 (China) and 1986 (Vietnam)
    def path(country, start, length=30):
        part = per_person[country].loc[str(start) : str(start + length)]
        return (part / part.iloc[0] * 100).to_numpy()

    paths = pd.DataFrame(
        {"China from 1978": path("China", 1978), "Vietnam from 1986": path("Vietnam", 1986)},
        index=[str(i) for i in range(31)],
    )
    out["cro-then"] = {
        **line("Real GDP per person after reform in China and Vietnam", paths, "number", 1, xname="Years after 1978 and 1986", log=True),
        "subtitle": "Yearly, in constant local prices, year of reform = 100, 30 years, log scale",
        "note": [
            f"In 30 years China's output per person rose {paths['China from 1978'].iloc[-1] / 100:.1f} times (1978 to 2008) and Vietnam's {paths['Vietnam from 1986'].iloc[-1] / 100:.1f} times (1986 to 2016).",
            f"In 2025 Vietnam's output per person was {per_person.loc['2025', 'Vietnam'] / per_person.loc['1986', 'Vietnam']:.1f} times its level of 1986.",
        ],
        "source": GMD,
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
