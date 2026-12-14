"""The charts of /articles/great-debasement-henry-viii.

Writes assets/data/article-charts/great-debasement-henry-viii.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/great-debasement-henry-viii.py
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

SLUG = "great-debasement-henry-viii"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BASE = ("1534", "1543")  # the ten years before the first debased coins were issued
BASE_TEXT = "average of 1534 to 1543 = 100"

COIN = "Coin in circulation outside the Bank of England"
PRICES = "Consumer price index"
INFLATION = "Consumer price inflation"
EARNINGS = "Earnings per head"
REAL_WAGE = "Real consumption wages"
DEFLATOR = "GDP deflator at market prices"
REAL_GDP = "Real GDP of England at market prices"
NOMINAL_GDP = "Nominal GDP of England at market prices"
POPULATION = "Population (England)"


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


def rebase(frame: pd.DataFrame) -> pd.DataFrame:
    """As an index with the average of the base years at 100."""
    return frame / frame.loc[BASE[0] : BASE[1]].mean() * 100


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[COIN, PRICES, INFLATION, EARNINGS, REAL_WAGE, DEFLATOR, REAL_GDP, NOMINAL_GDP, POPULATION]
    )
    data.index = data.index.astype(str)
    data = data[[column for column in data.columns if "growth rate" not in column]]
    # coin is in millions of pounds and the population in thousands: shillings of coin per person
    data["Coin per head"] = data[COIN] * 1_000_000 / (data[POPULATION] * 1_000) * 20
    data["Velocity"] = data[NOMINAL_GDP] / data[COIN]
    return data


def prices_to_2025(prices: pd.Series) -> pd.Series:
    """The Bank of England's index, which ends in 2016, continued with the yearly changes of the
    United Kingdom's consumer price index in the Global Macro Database."""
    economics = Economics(start_date="2015-01-01", end_date="2025-12-31")
    recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
    recent.index = recent.index.astype(str)
    prices = prices.dropna()
    last = prices.index[-1]
    return pd.concat([prices, recent.loc[str(int(last) + 1) :] / recent.loc[last] * prices.loc[last]])


def charts() -> dict:
    data = millennium()
    index = rebase(data)
    out = {}

    out["gd-coin"] = {
        "type": "tabs",
        "title": "Coin in circulation in England",
        "subtitle": "Face value of the gold and silver coin in circulation in millions of pounds, and in shillings per head of the population, yearly, 1530 to 1570",
        "note": [
            "Coin is counted at face value: a shilling counts as a shilling whatever silver it holds. From 1544 the mint struck more coins from the same silver, so the face value of the coin stock doubled while the silver in it did not.",
            "The series is an estimate, built from mint output and a few benchmark counts of the coin stock. It is the least certain series of the article.",
            "A pound was 20 shillings. The population is interpolated between benchmark years before parish registers start in 1541.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Coin in circulation", line("Coin in circulation in England", data.loc["1530":"1570"], {COIN: "Coin in circulation (£ million)"}, "ratio", 3, area=True)),
            tab("Per head", line("Coin in circulation per head in England", data.loc["1530":"1570"], {"Coin per head": "Coin per head (shillings)"}, "number", 2, area=True)),
        ],
    }

    long_run = rebase(prices_to_2025(data[PRICES]).to_frame(PRICES)).loc["1530":"2025"]
    out["gd-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in England",
        "subtitle": f"The price level as an index ({BASE_TEXT}), yearly, 1530 to 1570 and, in the second tab, to 2025 on a logarithmic scale, and its change on the year before, 1530 to 1570",
        "note": [
            "The index follows a basket of what a household bought, most of it food, so single years move with the harvest: prices fell 26.0% in 1547 and 31.2% in 1558, and rose 21.7% in 1556 after two failed harvests. That is why the text compares averages of ten years.",
            "The base is the average of 1534 to 1543, the ten years before the first debased coins were issued in 1544.",
            "The Bank of England's index ends in 2016. From 2017 it follows the yearly changes of the United Kingdom's consumer price index in the Global Macro Database. On that database's own series, the index of 2025 is 550 times the average of 1534 to 1543 instead of 725 times.",
        ],
        "source": f"{SOURCE}; Global Macro Database for 2017 to 2025",
        "tabs": [
            tab("1530 to 1570", line("Consumer price index of England", index.loc["1530":"1570"], {PRICES: "Consumer prices"}, "number", 1)),
            tab("1530 to 2025", line("Consumer price index of England and, later, the United Kingdom", long_run, {PRICES: "Consumer prices"}, "number", 1, log=True, min=50)),
            tab("Yearly change", line("Change of consumer prices in England on the year before", data.loc["1530":"1570"], {INFLATION: "Consumer price inflation"}, "percent", 4, kind="bar")),
        ],
    }

    out["gd-quantity"] = {
        "type": "tabs",
        "title": "Coin, output and prices in England",
        "subtitle": f"Coin in circulation, real GDP and the GDP deflator as an index ({BASE_TEXT}), and nominal GDP divided by the coin in circulation, yearly, 1530 to 1570",
        "note": [
            "The GDP deflator is the price of everything produced, where the consumer price index is the price of a household's basket. In the 1550s the deflator averaged 164 and consumer prices 172.",
            "Velocity is nominal GDP divided by the coin in circulation: how many times a year the average coin paid for final output. Credit is not in the coin stock and shows up as higher velocity.",
            "Real GDP is rebuilt per sector from manorial, tithe, trade and probate records, and moves with the harvest from year to year.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Coin, output and prices", line(
                "Coin in circulation, real GDP and the GDP deflator of England", index.loc["1530":"1570"],
                {COIN: "Coin in circulation", DEFLATOR: "GDP deflator", REAL_GDP: "Real GDP"}, "number", 1)),
            tab("Velocity", line("Nominal GDP of England divided by the coin in circulation", data.loc["1530":"1570"], {"Velocity": "Velocity of coin"}, "ratio", 2)),
        ],
    }

    out["gd-wages"] = {
        "type": "tabs",
        "title": "Real wages, pay and prices in England",
        "subtitle": f"Real consumption wage, and earnings per head next to consumer prices, as an index ({BASE_TEXT}), yearly, 1530 to 1570",
        "note": [
            "The real consumption wage is the day wage of a labourer divided by the price of the basket. It assumes the same number of paid days in every year, so it shows what a day of work bought and not what a household earned.",
            "Single years move with the harvest, in both directions. The text compares averages of ten years.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real wage", line("Real consumption wages in England", index.loc["1530":"1570"], {REAL_WAGE: "Real consumption wage"}, "number", 1, area=True)),
            tab("Pay and prices", line("Earnings per head and consumer prices in England", index.loc["1530":"1570"], {EARNINGS: "Earnings per head", PRICES: "Consumer prices"}, "number", 1)),
        ],
    }

    later = data[[COIN, PRICES, "Velocity"]]
    later = (later / later.loc["1695"] * 100).loc["1690":"1705"]
    out["gd-then-now"] = {
        "type": "tabs",
        "title": "Coin in circulation and consumer prices in England",
        "subtitle": "Coin in circulation and consumer prices as an index, 1695 = 100, and nominal GDP divided by the coin in circulation, yearly, 1690 to 1705",
        "note": [
            "1695 is the last year before the clipped silver coin was called in. Coin is counted at face value, so a clipped shilling counts as a full shilling until it is handed in and melted.",
            "Velocity is nominal GDP divided by the coin in circulation. Bank notes, Exchequer bills and other paper are not in the coin stock, so paying with them shows up as higher velocity.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Coin and prices", line("Coin in circulation and consumer prices in England", later, {COIN: "Coin in circulation", PRICES: "Consumer prices"}, "number", 1)),
            tab("Velocity", line("Nominal GDP of England divided by the coin in circulation", data.loc["1690":"1705"], {"Velocity": "Velocity of coin"}, "ratio", 2)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
