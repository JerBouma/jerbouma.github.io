"""The charts of /articles/barber-boom-1972.

Writes assets/data/article-charts/barber-boom-1972.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (the Bank of England's millennium
dataset, the Global Macro Database and the OECD's house prices), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/barber-boom-1972.py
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

SLUG = "barber-boom-1972"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

UK = "United Kingdom"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
OECD = "OECD, Analytical house price indicators"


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


def yearly(frame):
    frame = frame.copy()
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    unemployment = yearly(economics.get_unemployment_rate(countries=UK, period="yearly", gmdb_source=True))[UK]
    balance = yearly(economics.get_government_deficit_to_gdp_ratio(countries=UK))[UK]
    money = yearly(economics.get_millennium_of_macroeconomic_data(series=["Broad Money", "Credit"]))
    gdp = yearly(economics.get_gross_domestic_product(countries=UK, inflation_adjusted=True))[UK]
    inflation = yearly(economics.get_inflation_rate(countries=UK, period="yearly"))[UK]
    houses = economics.get_house_prices(countries=UK, quarterly=True, inflation_adjusted=True)[UK]
    houses.index = houses.index.astype(str)

    # 1. Unemployment and the budget balance, 1965 to 1980
    jobs = pd.DataFrame({"Unemployment": unemployment, "Balance": balance}).loc[1965:1980]
    out["brb-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and the government budget in the United Kingdom",
        "subtitle": "Yearly, 1965 to 1980",
        "note": [
            "The unemployment rate is the share of the labour force without work, as reconstructed in the Global Macro Database. The count of registered unemployed that passed a million in January 1972 is a different measure.",
            "The budget balance is government revenue minus spending as a share of GDP. Below zero means a deficit.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Unemployment",
                line(
                    "Unemployment rate",
                    jobs,
                    {"Unemployment": "United Kingdom"},
                    "percent",
                    markers=markers(("1972", "Barber budget"), ("1974", "Heath loses election")),
                ),
            ),
            tab(
                "Budget balance",
                line(
                    "Government budget balance against GDP",
                    jobs,
                    {"Balance": "United Kingdom"},
                    "percent",
                    kind="bar",
                    markers=markers(("1972", "Barber budget"), ("1974", "Heath loses election")),
                ),
            ),
        ],
    }

    # 2. Growth of broad money and credit, 1963 to 1980
    growth = money.pct_change().loc[1963:1980]
    out["brb-money"] = {
        **line(
            "Growth of broad money and bank credit in the United Kingdom",
            growth,
            {"Broad Money": "Broad money", "Credit": "Bank credit"},
            "percent",
            markers=markers(("1971", "Credit ceilings dropped"), ("1972", "Pound floats")),
        ),
        "subtitle": "Change from the end of one year to the end of the next, 1963 to 1980",
        "note": [
            "Broad money is the money households and companies hold, mostly bank deposits. Credit is what banks lend to them.",
            "Both are amounts in pounds at the end of the year, so the growth includes inflation.",
        ],
        "source": BOE,
    }

    # 3. Real GDP growth, 1960 to 1980, and house prices after inflation, 1968 to 1980
    output = pd.DataFrame({"GDP": gdp.pct_change()}).loc[1960:1980]
    homes = houses.loc["1968Q2":"1980Q4"]
    homes = pd.DataFrame({"Homes": homes / homes.loc["1971Q4"] * 100})
    out["brb-growth"] = {
        "type": "tabs",
        "title": "Growth and house prices in the United Kingdom",
        "subtitle": "Real GDP growth, yearly, 1960 to 1980; house prices after inflation, quarterly, 1968 to 1980, fourth quarter of 1971 = 100",
        "note": [
            "Real GDP growth is the change in output after inflation from one year to the next.",
            "House prices after inflation are the OECD's nominal index divided by the price index of consumer spending.",
        ],
        "source": f"{GMD}; {OECD}",
        "tabs": [
            tab(
                "Growth",
                line(
                    "Real GDP growth",
                    output,
                    {"GDP": "United Kingdom"},
                    "percent",
                    kind="bar",
                    markers=markers(("1972", "Barber budget"), ("1973", "Oil shock")),
                ),
            ),
            tab(
                "House prices",
                line(
                    "House prices after inflation",
                    homes,
                    {"Homes": "United Kingdom"},
                    "number",
                    1,
                    markers=markers(("1972Q1", "Barber budget"), ("1973Q4", "Credit curbs")),
                ),
            ),
        ],
    }

    # 4. Inflation and broad money growth, 1965 to 1980, and inflation 1965 to 2025
    prices = pd.DataFrame({"Inflation": inflation, "Money": money["Broad Money"].pct_change()})
    out["brb-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United Kingdom",
        "subtitle": "Yearly, 1965 to 1980 and 1965 to 2025",
        "note": [
            "Inflation is the rise in consumer prices over each year. Broad money growth is from the Bank of England's millennium dataset, which ends in 2016, so the longer tab shows inflation only.",
        ],
        "source": f"{GMD}; {BOE}",
        "tabs": [
            tab(
                "1965 to 1980",
                line(
                    "Inflation and broad money growth",
                    prices.loc[1965:1980],
                    {"Inflation": "Consumer price inflation", "Money": "Broad money growth"},
                    "percent",
                    markers=markers(("1972", "Barber budget"), ("1973", "Oil shock")),
                ),
            ),
            tab(
                "1965 to 2025",
                line(
                    "Consumer price inflation",
                    prices.loc[1965:2025],
                    {"Inflation": "United Kingdom"},
                    "percent",
                    markers=markers(("1972", "Barber budget"), ("1988", "Lawson budget")),
                ),
            ),
        ],
    }

    # 5. Then and Now: house prices after inflation by quarters from the budgets of 1972 and 1988
    def from_quarter(start, length=21):
        i = list(houses.index).index(start)
        part = houses.iloc[i : i + length]
        return pd.Series((part / part.iloc[0] * 100).values, index=range(length))

    budgets = pd.DataFrame({"1972": from_quarter("1972Q1"), "1988": from_quarter("1988Q1")})
    budgets.index = [str(i) for i in budgets.index]
    lawson = pd.DataFrame({"Inflation": inflation}).loc[1984:1994]
    out["brb-lawson"] = {
        "type": "tabs",
        "title": "The Barber and Lawson booms",
        "subtitle": "House prices after inflation by quarters from the budget, budget quarter = 100; inflation yearly, 1984 to 1994",
        "note": [
            "Quarter 0 is the quarter of the budget: the first quarter of 1972 for Barber and the first quarter of 1988 for Lawson. The line runs 20 quarters, five years, from there.",
            "House prices after inflation are the OECD's nominal index divided by the price index of consumer spending.",
        ],
        "source": f"{OECD}; {GMD}",
        "tabs": [
            tab(
                "House prices",
                line(
                    "House prices after inflation, by quarters from the budget",
                    budgets,
                    {"1972": "Barber, from March 1972", "1988": "Lawson, from March 1988"},
                    "number",
                    1,
                ),
            ),
            tab(
                "Inflation, 1984 to 1994",
                line(
                    "Consumer price inflation",
                    lawson,
                    {"Inflation": "United Kingdom"},
                    "percent",
                    markers=markers(("1988", "Lawson budget"), ("1990", "Pound joins the ERM")),
                ),
            ),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
