"""The charts of /articles/uk-house-prices-history.

Writes assets/data/article-charts/uk-house-prices-history.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/uk-house-prices-history.py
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

SLUG = "uk-house-prices-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BUILD_NOTE = (
    "The house price index is a splice: an index of building costs stands in for house prices from 1845 to 1894, "
    "an index for London covers 1895 to 1938, the years 1939 to 1942 are interpolated, and national indices "
    "follow from 1943."
)


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=1, area=False, **extra) -> dict:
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
            series["area"] = area
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=["House price index", "Consumer price index", "Earnings per head", "Mortgage rates"]
    )
    data.index = data.index.astype(str)
    data = data[[column for column in data.columns if "growth rate" not in column]].loc["1845":"2016"]
    data["Real house prices"] = data["House price index"] / data["Consumer price index"]
    data["House prices against earnings"] = data["House price index"] / data["Earnings per head"]
    return data


def after_2016() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    economics = Economics(start_date="2016-01-01", end_date="2025-12-31")
    nominal = economics.get_house_prices(countries="United Kingdom", quarterly=True)["United Kingdom"]
    real = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)["United Kingdom"]
    to_2025 = pd.DataFrame({"House prices": nominal, "Real house prices": real}).loc["2016Q4":"2025Q4"]
    to_2025 = to_2025 / to_2025.loc["2022Q1"] * 100
    to_2025.index = [f"Q{period.quarter} {period.year}" for period in to_2025.index]
    # the original period of the article, to the fourth quarter of 2024
    prices = to_2025.loc[:"Q4 2024"]

    rate = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"]
    rate.index = pd.PeriodIndex(rate.index.astype(str), freq="D").to_timestamp()
    rate = rate.loc["2016-12-01":"2024-12-31"].resample("ME").last().to_frame("Bank Rate")
    rate.index = rate.index.strftime("%b %Y")
    return prices, to_2025, rate


def charts() -> dict:
    data = millennium()
    out = {}

    index = data[["House price index", "Consumer price index", "Earnings per head", "Real house prices", "House prices against earnings"]]
    index = index / index.loc["1845"] * 100

    out["hp-real"] = {
        "type": "tabs",
        "title": "House prices in the United Kingdom",
        "subtitle": "Index, 1845 = 100, yearly, 1845 to 2016, on a logarithmic scale: house prices divided by consumer prices, and both in money",
        "note": [
            "Real house prices are the house price index divided by the consumer price index, so they show the price of a house against the price of a household's basket.",
            BUILD_NOTE,
            "With 1895, the first year of an index made from sales, as the start, real house prices in 1960 stood 3.2% higher.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real", line("Real house prices in the United Kingdom", index, {"Real house prices": "Real house prices"}, "number", 1, log=True, min=20, max=1000)),
            tab("In money", line(
                "House prices and consumer prices in the United Kingdom", index,
                {"House price index": "House prices", "Consumer price index": "Consumer prices"}, "number", 1, log=True, min=50, max=100000)),
        ],
    }

    out["hp-earnings"] = {
        "type": "tabs",
        "title": "House prices and earnings in the United Kingdom",
        "subtitle": "Index, 1845 = 100, yearly, 1845 to 2016: house prices divided by earnings per head, and both in money on a logarithmic scale",
        "note": [
            "A value of 50 means that a house cost half as many years of average earnings as in 1845. The index says nothing about how many years that was, only how the number changed.",
            BUILD_NOTE,
        ],
        "source": SOURCE,
        "tabs": [
            tab("House prices against earnings", line(
                "House prices divided by earnings per head", index, {"House prices against earnings": "House prices against earnings"}, "number", 1, area=True)),
            tab("In money", line(
                "House prices and earnings per head in the United Kingdom", index,
                {"House price index": "House prices", "Earnings per head": "Earnings per head"}, "number", 1, log=True, min=50, max=200000)),
        ],
    }

    mortgage = data.loc["1853":, ["Mortgage rates"]]
    cost = (data["House prices against earnings"] * data["Mortgage rates"]).loc["1853":]
    cost = (cost / cost.loc["1853"] * 100).to_frame("Interest")
    out["hp-mortgage"] = {
        "type": "tabs",
        "title": "Mortgage rates and the interest on a house in the United Kingdom",
        "subtitle": "Yearly, 1853 to 2016: the average mortgage rate of the year, and the interest on the price of a house against earnings per head (1853 = 100)",
        "note": [
            "The second tab multiplies house prices divided by earnings per head by the mortgage rate. It is the interest on a loan for the full price of a house, set against earnings, as an index with 1853 at 100.",
            "It leaves out the deposit, the repayment of the loan and tax relief on mortgage interest, so it shows the direction of the yearly cost and not a household's budget.",
            "The mortgage rate is the midpoint of the Halifax Building Society's range of rates up to 1922, with some years interpolated in the dataset.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Mortgage rate", line("Mortgage rates in the United Kingdom", mortgage, {"Mortgage rates": "Mortgage rate"}, "percent", 4, area=True)),
            tab("Interest against earnings", line(
                "Interest on the price of a house against earnings per head", cost, {"Interest": "Interest against earnings"}, "number", 1, area=True)),
        ],
    }

    falls = pd.DataFrame({
        "Real": data["Real house prices"] / data["Real house prices"].cummax() - 1,
        "Money": data["House price index"] / data["House price index"].cummax() - 1,
    })
    out["hp-falls"] = {
        "type": "tabs",
        "title": "House prices below their earlier high in the United Kingdom",
        "subtitle": "Distance of house prices from their highest earlier year, yearly, 1845 to 2016: after consumer prices, and in money",
        "note": [
            "Zero means that house prices were at their highest level up to that year. Both lines start at their own high of 1845.",
            "The fall of 1899 to 1918 is measured on the index for London, and the First World War doubled consumer prices in its last four years.",
            "After 1945 real house prices fell by more than a fifth four times: 38.1% between 1948 and 1958, 28.8% between 1973 and 1977, 26.8% between 1989 and 1995 and 22.5% between 2007 and 2012. In money the largest fall was 13.0%, between 2007 and 2009.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real", line("Real house prices below their earlier high", falls, {"Real": "Real house prices"}, "percent", 4, area="down")),
            tab("In money", line("House prices below their earlier high", falls, {"Money": "House prices"}, "percent", 4, area="down")),
        ],
    }

    prices, to_2025, rate = after_2016()
    out["hp-then-now"] = {
        "type": "tabs",
        "title": "House prices and Bank Rate in the United Kingdom",
        "subtitle": "House prices in money and after inflation, quarterly, fourth quarter of 2016 to fourth quarter of 2024 and to fourth quarter of 2025 (first quarter of 2022 = 100), and Bank Rate at the end of each month, December 2016 to December 2024",
        "note": [
            "The OECD's real index is its nominal house price index divided by the deflator of consumer spending from the national accounts. Both are seasonally adjusted.",
            "This is a different index from the Bank of England's dataset, which ends in 2016, so the two aren't joined into one series.",
        ],
        "source": "OECD, Analytical house price indicators; Bank for International Settlements, central bank policy rates",
        "tabs": [
            tab("2016 to 2024", line(
                "House prices in the United Kingdom", prices, {"House prices": "House prices", "Real house prices": "Real house prices"}, "number", 1)),
            tab("2016 to 2025", line(
                "House prices in the United Kingdom", to_2025, {"House prices": "House prices", "Real house prices": "Real house prices"}, "number", 1)),
            tab("Bank Rate", line("Bank Rate", rate, {"Bank Rate": "Bank Rate"}, "percent", 4, area=True)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
