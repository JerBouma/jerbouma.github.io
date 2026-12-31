"""The charts of /articles/brazil-economic-miracle.

Writes assets/data/article-charts/brazil-economic-miracle.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, all of it from the
Global Macro Database, yearly from 1955 to 2025. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/brazil-economic-miracle.py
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

SLUG = "brazil-economic-miracle"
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
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Inflation, 1955 to 1973
    inflation = yearly(economics.get_inflation_rate(countries="Brazil", period="yearly"))
    out["bem-inflation"] = {
        **line(
            "Inflation in Brazil",
            inflation.loc[1955:1973],
            {"Brazil": "Inflation"},
            "percent",
            area=True,
            markers=markers(("1964", "Coup"), ("1967", "Delfim Netto")),
        ),
        "subtitle": "Consumer prices, % change on the year before, yearly, 1955 to 1973",
        "note": [
            "Yearly change of consumer prices. Inflation was about 91% in 1964, the year of the coup, about 29% in 1967 and about 13% in 1973.",
            "The official price index of 1973 was later found to understate inflation that year, so the low point of 1973 is probably too low.",
        ],
        "source": GMD,
    }

    # 2. Real GDP growth, 1955 to 1985
    growth = yearly(economics.get_gross_domestic_product(countries="Brazil", inflation_adjusted=True, growth=True))
    out["bem-growth"] = {
        **line(
            "Real GDP growth of Brazil",
            growth.loc[1956:1985],
            {"Brazil": "Real GDP growth"},
            "percent",
            kind="bar",
            markers=markers(("1964", "Coup"), ("1968", "Miracle"), ("1973", "Oil shock"), ("1981", "Recession")),
        ),
        "subtitle": "GDP at constant prices, % change on the year before, yearly, 1956 to 1985",
        "note": [
            "Growth of gross domestic product at constant prices. From 1968 to 1973 it averaged about 11% a year, against about 4% from 1956 to 1967, with a high of 14% in 1973.",
        ],
        "source": GMD,
    }

    # 3. Government debt and the current account, 1964 to 1990
    debt = yearly(economics.get_government_debt_to_gdp_ratio(countries="Brazil")).loc[1964:1990]
    account = yearly(economics.get_current_account_balance_to_gdp_ratio(countries="Brazil")).loc[1975:1990]
    out["bem-debt"] = {
        "type": "tabs",
        "title": "Government debt and the current account of Brazil",
        "subtitle": "% of GDP, yearly",
        "note": [
            "Government debt is the gross debt of the general government against nominal GDP, in reais and in foreign currency. It was about 14% of GDP in 1967, 22% in 1973, 40% in 1980 and 56% in 1984.",
            "The current account is the balance of trade, income and transfers with the rest of the world. A deficit had to be paid with borrowing or with money from abroad. The database has it for Brazil from 1975.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Government debt, 1964 to 1990",
                {
                    **line(
                        "Government debt of Brazil",
                        debt,
                        {"Brazil": "Government debt"},
                        "percent",
                        area=True,
                        markers=markers(("1973", "Oil shock"), ("1979", "Second oil shock"), ("1983", "Default")),
                    ),
                    "subtitle": "Gross general government debt, % of GDP, yearly, 1964 to 1990",
                },
            ),
            tab(
                "Current account, 1975 to 1990",
                {
                    **line(
                        "Current account balance of Brazil",
                        account,
                        {"Brazil": "Current account balance"},
                        "percent",
                        kind="bar",
                        markers=markers(("1979", "Second oil shock"), ("1983", "Default")),
                    ),
                    "subtitle": "% of GDP, yearly, 1975 to 1990",
                },
            ),
        ],
    }

    # 4. The 1980s: real GDP per person 1960 to 2000 and inflation 1973 to 1994
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries="Brazil", usd=True))
    out["bem-lost"] = {
        "type": "tabs",
        "title": "Real GDP per person and inflation in Brazil",
        "subtitle": "Yearly",
        "note": [
            "Real GDP per person is GDP at constant prices per resident, converted to US dollars by the Global Macro Database. It was about $6,500 in 1980 and about $6,100 in 1990, and it stayed above its level of 1980 only from 1995.",
            "Inflation is the yearly change of consumer prices, on a log scale, so that equal steps up are equal multiples. It was about 90% in 1980, about 2,950% in 1990 and about 2,080% in 1994, the year of the Real plan.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Real GDP per person, 1960 to 2000",
                {
                    **line(
                        "Real GDP per person in Brazil",
                        per_person.loc[1960:2000],
                        {"Brazil": "Real GDP per person"},
                        "number",
                        0,
                        markers=markers(("1973", "Oil shock"), ("1980", "Peak"), ("1983", "Default")),
                    ),
                    "subtitle": "US dollars at constant prices, yearly, 1960 to 2000",
                },
            ),
            tab(
                "Inflation, 1973 to 1994",
                {
                    **line(
                        "Inflation in Brazil",
                        inflation.loc[1973:1994],
                        {"Brazil": "Inflation"},
                        "percent",
                        log=True,
                        markers=markers(("1983", "Default"), ("1986", "Cruzado plan"), ("1994", "Real plan")),
                    ),
                    "subtitle": "Consumer prices, % change on the year before, log scale, yearly, 1973 to 1994",
                },
            ),
        ],
    }

    # 5. Then and Now: real GDP from 1967 next to 2003, 22 years, and real GDP per person to 2025
    gdp = yearly(economics.get_gross_domestic_product(countries="Brazil", inflation_adjusted=True))["Brazil"]
    years = 22
    booms = pd.DataFrame(
        {
            "From 1967": (gdp.loc[1967 : 1967 + years] / gdp.loc[1967] * 100).values,
            "From 2003": (gdp.loc[2003 : 2003 + years] / gdp.loc[2003] * 100).values,
        },
        index=range(years + 1),
    )
    out["bem-then"] = {
        "type": "tabs",
        "title": "Brazil's two booms",
        "subtitle": "Yearly",
        "note": [
            "Real GDP at constant prices, set to 100 in the year before each boom, 1967 and 2003, by years from that year. Year 22 is 1989 for the first line and 2025 for the second. After ten years the economy was about 2.5 times its size of 1967, and about 1.5 times its size of 2003.",
            "Real GDP per person in US dollars at constant prices. It was about $9,300 in 2013, about $8,500 in 2016 and about $9,500 in 2025. The figures for 2025 are the database's first estimates.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Real GDP, two booms",
                {
                    **line(
                        "Real GDP of Brazil",
                        booms,
                        {"From 1967": "1967 to 1989", "From 2003": "2003 to 2025"},
                        "number",
                        1,
                        xname="Years from the start",
                    ),
                    "subtitle": "GDP at constant prices, first year = 100, by years from 1967 and 2003, 22 years",
                },
            ),
            tab(
                "Real GDP per person, 2000 to 2025",
                {
                    **line(
                        "Real GDP per person in Brazil",
                        per_person.loc[2000:2025],
                        {"Brazil": "Real GDP per person"},
                        "number",
                        0,
                        markers=markers(("2014", "Recession"), ("2020", "Pandemic")),
                    ),
                    "subtitle": "US dollars at constant prices, yearly, 2000 to 2025",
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
