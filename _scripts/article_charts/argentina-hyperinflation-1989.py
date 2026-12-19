"""The charts of /articles/argentina-hyperinflation-1989.

Writes assets/data/article-charts/argentina-hyperinflation-1989.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/argentina-hyperinflation-1989.py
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

SLUG = "argentina-hyperinflation-1989"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS_PRICES = "Bank for International Settlements, consumer prices"
BIS_RATES = "Bank for International Settlements, US dollar exchange rates"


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


def text_index(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def since(series: pd.Series, start: str, before: int, after: int) -> pd.Series:
    """The series around a starting period, by periods since that start."""
    position = series.index.get_loc(start)
    part = series.iloc[position - before : position + after + 1]
    return pd.Series(part.to_numpy(), index=range(-before, after + 1))


def charts() -> dict:
    # rounding=12 keeps the price index and the exchange rate of the years before 1985,
    # which are tiny numbers in the pesos of 1992
    economics = Economics(start_date="1970-01-01", end_date="1998-12-31", rounding=12)
    inflation = text_index(economics.get_inflation_rate(period="yearly")[["Argentina", "Brazil"]])
    cpi = text_index(economics.get_consumer_price_index(period="monthly")[["Argentina", "Brazil"]])
    dollar = text_index(economics.get_exchange_rates(period="monthly")[["Argentina", "Brazil"]])
    money = text_index(economics.get_money_supply()["M0"][["Argentina"]])["Argentina"]
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()[["Argentina"]])["Argentina"]
    monthly = cpi.pct_change()

    power = Economics(start_date="1974-01-01", end_date="1995-12-31", rounding=12).get_purchasing_power(
        countries="Argentina", period="yearly"
    )
    power = text_index(power)
    # the price level with 1974 at 1: what cost one peso in 1974 costs in each later year
    power["Level"] = 100 / power["Argentina"]

    # where it stands: the same yearly series after the peg, up to 2025
    later = text_index(Economics(start_date="1990-01-01", end_date="2025-12-31").get_inflation_rate(period="yearly")[["Argentina"]])
    after_peg = pd.DataFrame({"Inflation": later["Argentina"]}).loc["1992":"2025"]

    out = {}

    yearly = pd.DataFrame({"Inflation": inflation["Argentina"]}).loc["1970":"1995"]
    out["arh-inflation"] = {
        "type": "tabs",
        "title": "Consumer prices in Argentina",
        "subtitle": "Change in consumer prices per year on a log scale, 1970 to 1995, the consumer price level with 1974 = 1 on a log scale, 1974 to 1995, and the change per year from 1992 to 2025",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. From December 1988 to December 1989 prices rose 4,923.6%, which is more than the 3,079.5% between the two yearly averages, because most of the rise came in the second half of 1989.",
            "On a log scale every step up is the same multiple. A value of 100% means prices doubled in a year, and 3,079.5% that they became 31.8 times as high.",
            "The price level is 100 divided by the purchasing power of 100 pesos of 1974, so it says what something that cost one peso in 1974 cost in each later year. The currency changed three times in these years, and the series counts through those changes as if the zeros had stayed.",
            "The tab 1992 to 2025 has a normal scale and starts after the hyperinflation, because the years 1989 to 1991 would flatten everything else. Prices fell slightly from 1999 to 2001, which a log scale can't show. Yearly inflation was 134.0% in 2023, 223.0% in 2024 and 42.8% in 2025. The highest monthly rise after 1991 was 25.1%, in December 2023, half of Cagan's line of 50%.",
            "From 1975 to 1991 prices more than doubled in every year but 1986, the first full year of the Austral plan, with 90.1%. The figure of 3,079.5% for 1989 is the same as a rise of 33.4% a month, twelve months in a row.",
        ],
        "source": GMD,
        "tabs": [
            tab("Per year", line("Consumer price inflation in Argentina per year", yearly, {"Inflation": "Inflation"}, "percent", log=True)),
            tab("Price level", line("Consumer price level in Argentina", power, {"Level": "Price level, 1974 = 1"}, "number", 1, log=True)),
            tab("1992 to 2025", line("Consumer price inflation in Argentina per year, 1992 to 2025", after_peg, {"Inflation": "Inflation"}, "percent")),
        ],
    }

    months = pd.DataFrame({"Change": monthly["Argentina"]}).loc["1988-01":"1991-12"]
    out["arh-monthly"] = {
        "type": "bar",
        "title": "Consumer price inflation in Argentina per month",
        "subtitle": "Change in the consumer price index on the month before, January 1988 to December 1991",
        "note": [
            "Phillip Cagan's definition of a hyperinflation is a rise in prices of more than 50% in a month. Six months in this chart are above that line: May, June and July 1989 and January, February and March 1990.",
            "The six months above 50% rose 78.5%, 114.5% and 196.6% (May to July 1989) and 79.2%, 61.6% and 95.5% (January to March 1990). In March 1990 the price level was 204 times that of March 1989, and in the twelve months to March 1991 prices rose another 287.3%.",
            "The index is that of Greater Buenos Aires, the consumer price index Argentina published in these years.",
        ],
        "source": BIS_PRICES,
        "x": list(months.index),
        "series": [{"name": "Change on the month before", "data": values(months["Change"])}],
        "format": "percent",
    }

    argentina = monthly["Argentina"]
    plans = pd.DataFrame(
        {
            "Austral": since(argentina, "1985-06", 6, 30),
            "Primavera": since(argentina, "1988-08", 6, 30),
            "Convertibility": since(argentina, "1991-04", 6, 30),
        }
    )
    out["arh-plans"] = {
        "type": "line",
        "title": "Consumer price inflation per month after three stabilisation plans in Argentina",
        "subtitle": "Change in the consumer price index on the month before, from six months before to 30 months after the month of each plan",
        "note": [
            "Month 0 is June 1985 for the Austral plan, August 1988 for the Primavera plan and April 1991 for the Convertibility plan. The lines end in December 1987, February 1991 and October 1993.",
            "The Primavera line runs through the hyperinflation of 1989 and 1990: month 11 is July 1989, with 196.6%.",
            "The Austral plan fixed the dollar at 0.80 australes and the Convertibility law at 10,000 australes, which became one peso in 1992. After April 1991 no month in this chart is above 3.1%.",
        ],
        "source": BIS_PRICES,
        "x": [str(m) for m in plans.index],
        "xname": "Months since the month of the plan",
        "series": [
            {"name": "Austral, June 1985", "data": values(plans["Austral"])},
            {"name": "Primavera, August 1988", "data": values(plans["Primavera"])},
            {"name": "Convertibility, April 1991", "data": values(plans["Convertibility"])},
        ],
        "format": "percent",
    }

    december = lambda series: pd.Series({i[:4]: v for i, v in series.items() if i.endswith("-12")})  # noqa: E731
    prices_december = december(cpi["Argentina"])
    dollar_december = december(dollar["Argentina"])
    cash = pd.DataFrame({"Money": money, "Prices": prices_december, "Dollar": dollar_december}).loc["1985":"1995"]
    index = cash / cash.loc["1985"] * 100
    index["Real"] = index["Money"] / index["Prices"] * 100
    out["arh-money"] = {
        "type": "tabs",
        "title": "Base money, prices and the dollar in Argentina",
        "subtitle": "Base money (M0) at the end of the year, the consumer price index of December and the price of a US dollar in December, 1985 = 100, on a log scale, and base money divided by prices, 1985 = 100, yearly, 1985 to 1995",
        "note": [
            "Base money is the notes and coins in circulation plus the deposits of banks at the central bank: the money the central bank itself creates.",
            "Real base money is base money divided by the price index of December. It measures how much buying power people and banks were willing to keep in the national currency.",
            "Base money grew 5,169.2% in 1989, and prices rose 4,923.6% from December 1988 to December 1989. Real base money at the end of 1990 was 60.3% below the end of 1985, and at the end of 1994 it was 84.2% above the end of 1990.",
            "The dollar is the rate the Bank for International Settlements reports per month, which follows the official market. On the street the dollar cost more than that in several of these years, so the rise of 1989 in this series includes the official rate catching up.",
        ],
        "source": f"{GMD} (base money), {BIS_PRICES} and {BIS_RATES}",
        "tabs": [
            tab("Level", line("Base money, consumer prices and the dollar in Argentina", index, {"Money": "Base money", "Prices": "Consumer prices", "Dollar": "Price of a dollar"}, "number", 0, log=True)),
            tab("Real base money", line("Base money divided by consumer prices in Argentina", index, {"Real": "Real base money, 1985 = 100"}, "number", 1, area=True)),
        ],
    }

    economy = pd.DataFrame({"Level": per_person / per_person.loc["1980"] * 100, "Growth": per_person.pct_change()})
    out["arh-output"] = {
        "type": "tabs",
        "title": "Output per person in Argentina",
        "subtitle": "Real GDP per person, 1980 = 100, yearly, 1970 to 1998, and its change per year, 1975 to 1998",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out growth that only comes from more people.",
            "1980 is the base because it is the last year before the foreign debt crisis of the 1980s. The level of 1979 is the same within 0.1%.",
        ],
        "source": GMD,
        "tabs": [
            tab("Level", line("Real GDP per person in Argentina", economy.loc["1970":"1998"], {"Level": "Real GDP per person, 1980 = 100"}, "number", 1)),
            tab("Change per year", line("Change in real GDP per person in Argentina", economy.loc["1975":"1998"], {"Growth": "Real GDP per person"}, "percent", kind="bar")),
        ],
    }

    names = {"Argentina": "Argentina, from April 1991", "Brazil": "Brazil, from July 1994"}
    then_now = pd.DataFrame({"Argentina": since(monthly["Argentina"], "1991-04", 12, 53), "Brazil": since(monthly["Brazil"], "1994-07", 12, 53)})
    rates = pd.DataFrame({"Argentina": since(dollar["Argentina"], "1991-04", 0, 53), "Brazil": since(dollar["Brazil"], "1994-07", 0, 53)})
    rates = rates / rates.loc[0] * 100
    out["arh-then-now"] = {
        "type": "tabs",
        "title": "Two exchange rate anchors: Argentina and Brazil",
        "subtitle": "Change in consumer prices on the month before, from 12 months before to 53 months after the month of each plan, and the price of a US dollar in local currency with the month of the plan = 100",
        "note": [
            "Month 0 is April 1991 for Argentina's Convertibility plan and July 1994 for Brazil's Real plan. Both lines end at a fixed month: September 1995 for Argentina and December 1998 for Brazil.",
            "A dollar cost 0.979 pesos in April 1991 and 0.933 reais in July 1994, as monthly figures of the Bank for International Settlements.",
        ],
        "source": f"{BIS_PRICES} and {BIS_RATES}",
        "tabs": [
            tab("Inflation per month", line("Consumer price inflation per month by months since the plan", then_now, names, "percent", xname="Months since the month of the plan")),
            tab("Price of a dollar", line("Price of a US dollar by months since the plan", rates, names, "number", 1, xname="Months since the month of the plan")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
