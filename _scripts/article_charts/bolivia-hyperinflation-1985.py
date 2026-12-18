"""The charts of /articles/bolivia-hyperinflation-1985.

Writes assets/data/article-charts/bolivia-hyperinflation-1985.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bolivia-hyperinflation-1985.py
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

SLUG = "bolivia-hyperinflation-1985"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
WORLD_BANK = "World Bank, Commodity Price Data (the Pink Sheet)"
BIS = "Bank for International Settlements, consumer prices"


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


def yearly() -> dict:
    """Yearly series of Bolivia and Peru, 1970 to 2006."""
    economics = Economics(start_date="1970-01-01", end_date="2006-12-31")
    data = {
        "inflation": economics.get_inflation_rate(period="yearly"),
        "deficit": economics.get_government_deficit_to_gdp_ratio(),
        "spending": economics.get_government_expenditure_to_gdp_ratio(),
        "revenue": economics.get_government_revenue_to_gdp_ratio(),
        "taxes": economics.get_government_tax_revenue_to_gdp_ratio(),
        "gdp per capita": economics.get_real_gross_domestic_product_per_capita(),
        "money": economics.get_money_supply()["M0"],
    }
    out = {}
    for name, frame in data.items():
        frame = frame[["Bolivia", "Peru"]].astype(float)
        frame.index = frame.index.astype(str)
        out[name] = frame
    return out


def inflation_to_2025() -> pd.Series:
    """Yearly inflation of Bolivia, 1975 to 2025, for where it stands."""
    economics = Economics(start_date="1975-01-01", end_date="2025-12-31")
    inflation = economics.get_inflation_rate(period="yearly")["Bolivia"].astype(float)
    inflation.index = inflation.index.astype(str)
    return inflation.loc["1975":"2025"]


def tin_price() -> pd.Series:
    """Tin in US dollars per tonne, per month, 1980 to 1990."""
    economics = Economics(start_date="1980-01-01", end_date="1990-12-31")
    tin = economics.get_commodity_prices()["Tin"].astype(float)
    tin.index = tin.index.astype(str)
    return tin.loc["1980-01":"1990-12"]


def peru_monthly() -> pd.DataFrame:
    """Change in the consumer price index of Peru on the month before, 1990 to 1992."""
    economics = Economics(start_date="1989-01-01", end_date="1992-12-31")
    cpi = economics.get_consumer_price_index(period="monthly")["Peru"].astype(float)
    cpi.index = cpi.index.astype(str)
    return pd.DataFrame({"Change": cpi.pct_change()}).loc["1990-01":"1992-12"]


def since(series: pd.Series, start: str, before: int, after: int, index: bool = False) -> list:
    """The series around a starting year, as it is or as an index with that year at 100."""
    position = series.index.get_loc(start)
    part = series.iloc[position - before : position + after + 1]
    return list(part / series.loc[start] * 100 if index else part)


def charts() -> dict:
    year = yearly()
    out = {}

    inflation = year["inflation"]["Bolivia"]
    level = (1 + inflation).cumprod()
    level = level / level.loc["1980"] * 100
    prices = pd.DataFrame({"Inflation": inflation, "Price level": level}).loc["1975":"1995"]
    out["bol-inflation"] = {
        "type": "tabs",
        "title": "Consumer prices in Bolivia",
        "subtitle": "Change in consumer prices per year on a log scale, and the price level with 1980 = 100 on a log scale, 1975 to 1995, and the change per year from 1975 to 2025",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. That is why 1986 shows 273.6% although prices were stable for most of that year: the average of 1985 was still far below the level at which prices came to rest.",
            "On a log scale every step up is the same multiple. A value of 100% means prices doubled in a year, and 10,000% that they became 101 times as high.",
            "The average price level of 1985 was about 118 times that of 1984, the same as a rise of 48.8% a month for twelve months, and the price level of 1986 was about 68,500 times that of 1980.",
        ],
        "source": GMD,
        "tabs": [
            tab("Per year", line("Consumer price inflation in Bolivia per year", prices, {"Inflation": "Inflation"}, "percent", log=True)),
            tab("Price level", line("Consumer price level in Bolivia", prices, {"Price level": "Price level, 1980 = 100"}, "number", 0, log=True)),
            tab("1975 to 2025", line("Consumer price inflation in Bolivia per year", pd.DataFrame({"Inflation": inflation_to_2025()}), {"Inflation": "Inflation"}, "percent", log=True)),
        ],
    }

    budget = pd.DataFrame(
        {
            "Deficit": -year["deficit"]["Bolivia"],
            "Spending": year["spending"]["Bolivia"],
            "Revenue": year["revenue"]["Bolivia"],
            "Taxes": year["taxes"]["Bolivia"],
        }
    )
    out["bol-budget"] = {
        "type": "tabs",
        "title": "Government budget of Bolivia",
        "subtitle": "Government deficit and tax revenue as a share of GDP, yearly, 1975 to 1995, and spending and revenue, 1982 to 1995",
        "note": [
            "The deficit is shown as a positive number: spending minus revenue, as a share of GDP.",
            "Spending and revenue start in 1982 because the database's figures for the years before are on a wider definition of government, with the state companies in it, and can't be compared with the later ones. Tax revenue is on one definition for the whole period.",
            "In a year with inflation of several thousand percent a ratio to GDP is rough, so the direction and the size of the change are the part to read.",
        ],
        "source": GMD,
        "tabs": [
            tab("Deficit", line("Government deficit of Bolivia as a share of GDP", budget.loc["1975":"1995"], {"Deficit": "Deficit"}, "percent", kind="bar")),
            tab("Tax revenue", line("Tax revenue of Bolivia as a share of GDP", budget.loc["1975":"1995"], {"Taxes": "Tax revenue"}, "percent", area=True)),
            tab("Spending and revenue", line("Government spending and revenue of Bolivia as a share of GDP", budget.loc["1982":"1995"], {"Spending": "Spending", "Revenue": "Revenue"}, "percent")),
        ],
    }

    money = year["money"]["Bolivia"]
    money_index = money / money.loc["1980"] * 100
    cash = pd.DataFrame({"Money": money_index, "Prices": level, "Money growth": money.pct_change(), "Inflation": inflation}).loc["1980":"1990"]
    out["bol-money"] = {
        "type": "tabs",
        "title": "Money and prices in Bolivia",
        "subtitle": "Base money (M0) and the consumer price level, 1980 = 100, and the change of both per year, on a log scale, yearly, 1980 to 1990",
        "note": [
            "Base money is the notes and coins in circulation plus the deposits of banks at the central bank: the money the central bank itself creates.",
            "Base money is measured at the end of the year and the price level is the average of the year, so the two lines are not counted at the same moment. In a year like 1985 that matters, and the comparison over several years is the part to read.",
        ],
        "source": GMD,
        "tabs": [
            tab("Level", line("Base money and consumer prices in Bolivia", cash, {"Money": "Base money", "Prices": "Consumer prices"}, "number", 0, log=True)),
            tab("Change per year", line("Change in base money and consumer prices in Bolivia per year", cash.loc["1981":], {"Money growth": "Base money", "Inflation": "Consumer prices"}, "percent", log=True)),
        ],
    }

    per_person = year["gdp per capita"]["Bolivia"]
    economy = pd.DataFrame({"Level": per_person / per_person.loc["1977"] * 100, "Growth": per_person.pct_change()})
    tin = pd.DataFrame({"Tin": tin_price()})
    out["bol-economy"] = {
        "type": "tabs",
        "title": "Output per person in Bolivia and the price of tin",
        "subtitle": "Real GDP per person, 1977 = 100, yearly, 1970 to 2006, its change per year, 1976 to 1995, and tin in US dollars per tonne, monthly, January 1980 to December 1990",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out growth that only comes from more people. 1977 is the highest year before the crisis.",
            "The tin price is a monthly average in US dollars of the day, not corrected for inflation.",
        ],
        "source": f"{GMD} (GDP per person) and {WORLD_BANK}",
        "tabs": [
            tab("Level", line("Real GDP per person in Bolivia", economy.loc["1970":"2006"], {"Level": "Real GDP per person, 1977 = 100"}, "number", 1)),
            tab("Change per year", line("Change in real GDP per person in Bolivia", economy.loc["1976":"1995"], {"Growth": "Real GDP per person"}, "percent", kind="bar")),
            tab("Tin price", line("Price of tin", tin, {"Tin": "Tin, US dollars per tonne"}, "number", 0)),
        ],
    }

    names = {"Bolivia, from 1985": "Bolivia, from 1985", "Peru, from 1990": "Peru, from 1990"}
    then_now = pd.DataFrame(
        {
            "Bolivia, from 1985": since(year["inflation"]["Bolivia"], "1985", 2, 7),
            "Peru, from 1990": since(year["inflation"]["Peru"], "1990", 2, 7),
        },
        index=range(-2, 8),
    )
    output = pd.DataFrame(
        {
            "Bolivia, from 1985": since(year["gdp per capita"]["Bolivia"], "1985", 5, 10, index=True),
            "Peru, from 1990": since(year["gdp per capita"]["Peru"], "1990", 5, 10, index=True),
        },
        index=range(-5, 11),
    )
    out["bol-then-now"] = {
        "type": "tabs",
        "title": "Two shock programmes: Bolivia and Peru",
        "subtitle": "Consumer price inflation per year on a log scale, from two years before to seven years after 1985 and 1990, real GDP per person with the year of the programme = 100, from five years before to ten years after, and the change in consumer prices in Peru per month, January 1990 to December 1992",
        "note": [
            "Year 0 is the year of the programme: 1985 for Bolivia, where the decree is dated 29 August, and 1990 for Peru, where prices were freed on 8 August. Both lines end at a fixed year: the inflation of Bolivia in 1992 and of Peru in 1997, output per person in 1995 and 2000.",
            "Yearly inflation compares the average price level of two years, so the year after each programme still shows a high figure.",
        ],
        "source": f"{GMD} (yearly) and {BIS} (monthly)",
        "tabs": [
            tab("Inflation", line("Consumer price inflation by years since the programme", then_now, names, "percent", log=True, xname="Years since the year of the programme")),
            tab("Output per person", line("Real GDP per person by years since the programme", output, names, "number", 1, xname="Years since the year of the programme")),
            tab("Peru per month", line("Consumer price inflation in Peru per month", peru_monthly(), {"Change": "Change on the month before"}, "percent", kind="bar")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
