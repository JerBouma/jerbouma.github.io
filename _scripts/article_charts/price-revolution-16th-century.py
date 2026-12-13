"""The charts of /articles/price-revolution-16th-century.

Writes assets/data/article-charts/price-revolution-16th-century.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/price-revolution-16th-century.py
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

SLUG = "price-revolution-16th-century"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BASE = ("1450", "1499")  # the half century before prices started to rise
BASE_TEXT = "average of 1450 to 1499 = 100"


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


def per_decade(series: pd.Series) -> pd.Series:
    """The yearly rate at which the average of a decade changed on the decade before it."""
    decades = series.groupby(lambda year: f"{year[:3]}0s").mean()
    return (decades / decades.shift(1)) ** (1 / 10) - 1


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[
            "Consumer price index",
            "Earnings per head",
            "Real consumption wages",
            "Coin in circulation outside the Bank of England",
            "Nominal GDP of England at market prices",
            "Real GDP of England at market prices",
            "GDP deflator at market prices",
            "Population (England)",
        ]
    )
    data.index = data.index.astype(str)
    data = data[[column for column in data.columns if "growth rate" not in column]]
    data["Velocity"] = data["Nominal GDP of England at market prices"] / data["Coin in circulation outside the Bank of England"]
    return data


def purchasing_power() -> pd.Series:
    economics = Economics(start_date="1500-01-01", end_date="1650-12-31")
    power = economics.get_purchasing_power(countries="United Kingdom", period="yearly")
    power.index = power.index.astype(str)
    return power["United Kingdom"]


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

    decades = per_decade(data["Consumer price index"]).loc["1450s":"1690s"].to_frame("rate")
    power = purchasing_power().to_frame("power")
    long_run = rebase(prices_to_2025(data["Consumer price index"])).loc["1450":"2025"].to_frame("prices")
    out["pr-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in England",
        "subtitle": f"The price level as an index ({BASE_TEXT}), 1450 to 1700 and, in the second tab, to 2025 on a logarithmic scale, its yearly rate of change per decade, and what £100 of 1500 bought in each year to 1650",
        "note": [
            "The index follows a basket of what a household bought, most of it food, so single years move with the harvest. That is why the text compares averages of ten or fifty years.",
            "The rate per decade is the yearly rate at which the average price level of a decade changed on the average of the decade before it.",
            "The value of £100 starts from the single year 1500 and ends in 1650, a year of high prices. Between the averages of 1500 to 1509 and 1640 to 1649 the loss is 81.0%.",
            "The Bank of England's index ends in 2016. From 2017 it follows the yearly changes of the United Kingdom's consumer price index in the Global Macro Database. That database has lower price rises between 1770 and 1870, and on its own series the index of 2025 is 713 times the average of 1450 to 1499 instead of 942 times.",
        ],
        "source": f"{SOURCE}; Global Macro Database for 2017 to 2025 and the value of £100",
        "tabs": [
            tab("1450 to 1700", line("Consumer price index of England", index.loc["1450":"1700"], {"Consumer price index": "Consumer prices"}, "number", 1)),
            tab("1450 to 2025", line("Consumer price index of England and, later, the United Kingdom", long_run, {"prices": "Consumer prices"}, "number", 1, log=True, min=50)),
            tab("Per decade", line("Change of consumer prices in England per decade, at a yearly rate", decades, {"rate": "Yearly rate of change"}, "percent", 4, kind="bar")),
            tab("Value of £100", line("What £100 of 1500 bought in England", power, {"power": "Purchasing power of £100 of 1500"}, "number", 1, area=True)),
        ],
    }

    population = (data[["Population (England)"]] / 1000).loc["1450":"1700"]
    out["pr-wages"] = {
        "type": "tabs",
        "title": "Real wages, pay and prices in England",
        "subtitle": f"Real consumption wage, and earnings per head next to consumer prices, as an index ({BASE_TEXT}), and the population in millions, yearly, 1450 to 1700",
        "note": [
            "The real consumption wage is the day wage of a labourer divided by the price of the basket. It assumes the same number of paid days in every year, so it shows what a day of work bought and not what a household earned.",
            "The population is estimated for benchmark years and interpolated between them before parish registers start in 1541.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real wage", line("Real consumption wages in England", index.loc["1450":"1700"], {"Real consumption wages": "Real consumption wage"}, "number", 1, area=True)),
            tab("Pay and prices", line("Earnings per head and consumer prices in England", index.loc["1450":"1700"], {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1)),
            tab("Population", line("Population of England", population, {"Population (England)": "Population"}, "ratio", 2, area=True)),
        ],
    }

    out["pr-money"] = {
        "type": "tabs",
        "title": "Coin, output and prices in England",
        "subtitle": f"Coin in circulation, real GDP and the GDP deflator as an index ({BASE_TEXT}) on a logarithmic scale, and nominal GDP divided by the coin in circulation, yearly, 1450 to 1700",
        "note": [
            "Coin in circulation is an estimate of the face value of all gold and silver coin in England, built from mint output and a few benchmark counts. It is the least certain series of the article, and its jump in the 1640s rests on the heavy mint output of those years.",
            "Velocity is nominal GDP divided by the coin in circulation: how many times a year the average coin paid for final output. Credit, which grew in this period, is not in the coin stock and shows up as higher velocity.",
            "The GDP deflator is the price of everything produced, where the consumer price index is the price of a household's basket. Between the averages of 1450 to 1499 and 1640 to 1649 the deflator rose 4.4 times and consumer prices 5.4 times.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Coin, output and prices", line(
                "Coin in circulation, real GDP and the GDP deflator of England", index.loc["1450":"1700"],
                {"Coin in circulation outside the Bank of England": "Coin in circulation", "GDP deflator at market prices": "GDP deflator", "Real GDP of England at market prices": "Real GDP"},
                "number", 1, log=True, min=50, max=2000)),
            tab("Velocity", line("Nominal GDP of England divided by the coin in circulation", data.loc["1450":"1700"], {"Velocity": "Velocity of coin"}, "ratio", 2)),
        ],
    }

    debasement = data[["Coin in circulation outside the Bank of England", "Consumer price index"]]
    debasement = (debasement / debasement.loc["1543"] * 100).loc["1535":"1565"]
    out["pr-debasement"] = line(
        "Coin in circulation and consumer prices in England", debasement,
        {"Coin in circulation outside the Bank of England": "Coin in circulation", "Consumer price index": "Consumer prices"}, "number", 1,
        subtitle="Index, 1543 = 100, yearly, 1535 to 1565",
        note=[
            "Coin is counted at face value. From 1544 the mint struck more coins from the same silver, so the face value of the coin stock doubled while the silver in it did not.",
            "1543 is the last year before the first debased coins were issued.",
        ],
        source=SOURCE)

    later = data[["Consumer price index", "Earnings per head", "Real consumption wages"]]
    later = (later / later.loc["1963"] * 100).loc["1963":"1982"]
    out["pr-then-now"] = {
        "type": "tabs",
        "title": "Prices, pay and the real wage in the United Kingdom",
        "subtitle": "Consumer prices, earnings per head and the real consumption wage as an index, 1963 = 100, yearly, 1963 to 1982",
        "note": [
            "Consumer prices in 1982 were 5.4 times those of 1963, the same multiple as between the averages of 1450 to 1499 and 1640 to 1649.",
            "Earnings per head and the real consumption wage are the same series as in the earlier charts, which the dataset continues for the United Kingdom.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Pay and prices", line("Earnings per head and consumer prices in the United Kingdom", later, {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1)),
            tab("Real wage", line("Real consumption wages in the United Kingdom", later, {"Real consumption wages": "Real consumption wage"}, "number", 1, area=True)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
