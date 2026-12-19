"""The charts of /articles/plano-real-brazil-1994.

Writes assets/data/article-charts/plano-real-brazil-1994.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/plano-real-brazil-1994.py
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

SLUG = "plano-real-brazil-1994"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS_PRICES = "Bank for International Settlements, consumer prices"
BIS_ALL = "Bank for International Settlements, US dollar exchange rates, central bank policy rates and consumer prices"

# one real replaced 2,750 cruzeiros reais on 1 July 1994
CRUZEIROS_REAIS_PER_REAL = 2750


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


def text_index(series):
    series = series.astype(float)
    series.index = series.index.astype(str)
    return series


def month_end(daily: pd.Series) -> pd.Series:
    """The last value of each month of a daily series with dates as text."""
    return daily.groupby(daily.index.str[:7]).last()


def charts() -> dict:
    # rounding=12 keeps the price index and the exchange rate of the years before July 1994,
    # which are tiny numbers in reais
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31", rounding=12)
    inflation = text_index(economics.get_inflation_rate(period="yearly")["Brazil"])
    cpi = text_index(economics.get_consumer_price_index(period="monthly")["Brazil"]).dropna()
    dollar = text_index(economics.get_exchange_rates(period="daily")["Brazil"]).dropna()
    policy = text_index(economics.get_central_bank_policy_rate()["Brazil"]).dropna()
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()["Brazil"])

    monthly = cpi.pct_change()
    twelve_months = cpi.pct_change(12)

    out = {}

    yearly = pd.DataFrame({"Inflation": inflation}).loc["1950":"2000"]
    out["brl-inflation"] = {
        **line("Consumer price inflation in Brazil per year", yearly, {"Inflation": "Inflation"}, "percent", log=True),
        "subtitle": "Change in consumer prices per year on a log scale, 1950 to 2000",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. That is why 1994 shows 2,075.9% although prices almost stopped rising in July: the average of 1994 is set against the average of 1993.",
            "On a log scale every step up is the same multiple. A value of 100% means prices doubled in a year, and 2,947.7% that they became 30.5 times as high.",
        ],
        "source": GMD,
    }

    months = pd.DataFrame({"Change": monthly}).loc["1985-01":"1996-12"]
    out["brl-monthly"] = {
        **line("Consumer price inflation in Brazil per month", months, {"Change": "Change on the month before"}, "percent", area=True),
        "subtitle": "Change in the consumer price index on the month before, January 1985 to December 1996",
        "note": [
            "The five plans before the real started on 28 February 1986 (Cruzado), 12 June 1987 (Bresser), 15 January 1989 (Verão), 16 March 1990 (Collor) and 31 January 1991 (Collor II). The real came on 1 July 1994.",
            "A plan that starts in the middle or at the end of a month shows up in the figure of the month after.",
        ],
        "source": BIS_PRICES,
    }

    cruzeiros_reais = pd.DataFrame({"Dollar": dollar.loc["1994-01-03":"1994-06-30"] * CRUZEIROS_REAIS_PER_REAL})
    around = pd.DataFrame({"Change": monthly}).loc["1993-01":"1995-12"]
    out["brl-urv"] = {
        "type": "tabs",
        "title": "The dollar and consumer prices in Brazil around the start of the real",
        "subtitle": "Price of a US dollar in cruzeiros reais per day, 3 January to 30 June 1994, and the change in the consumer price index on the month before, January 1993 to December 1995",
        "note": [
            "The Bank for International Settlements publishes the whole series in reais. The first tab multiplies it by 2,750, the number of cruzeiros reais that one real replaced on 1 July 1994.",
            "The unidade real de valor (URV) existed from 1 March to 30 June 1994. Its value in cruzeiros reais was set every day and followed the dollar closely: it started at 647.50 and ended at 2,750.",
        ],
        "source": "Bank for International Settlements, US dollar exchange rates and consumer prices",
        "tabs": [
            tab("Dollar in cruzeiros reais", line("Price of a US dollar in cruzeiros reais", cruzeiros_reais, {"Dollar": "Cruzeiros reais per dollar"}, "number", 1)),
            tab("Inflation per month", line("Consumer price inflation in Brazil per month", around, {"Change": "Change on the month before"}, "percent", kind="bar")),
        ],
    }

    reais = pd.DataFrame({"Dollar": dollar.loc["1994-07-01":"1999-12-31"]})
    rates = pd.DataFrame({"Policy": month_end(policy), "Inflation": twelve_months}).loc["1996-01":"1999-12"]
    out["brl-real"] = {
        "type": "tabs",
        "title": "The real against the dollar, the policy rate and inflation",
        "subtitle": "Price of a US dollar in reais per day, 1 July 1994 to 31 December 1999, and the central bank's policy rate at the end of the month next to the change in consumer prices over 12 months, January 1996 to December 1999",
        "note": [
            "A higher line on the first tab is a weaker real: more reais for one dollar.",
            "The policy rate is the one in the Bank for International Settlements' database, in percent per year. Its figures for the years before 1996 are not comparable and are left out.",
        ],
        "source": BIS_ALL,
        "tabs": [
            tab("Reais per dollar", line("Price of a US dollar in reais", reais, {"Dollar": "Reais per dollar"}, "ratio")),
            tab("Policy rate and inflation", line("Policy rate and consumer price inflation in Brazil", rates, {"Policy": "Policy rate", "Inflation": "Inflation over 12 months"}, "percent")),
        ],
    }

    economy = pd.DataFrame({"Level": per_person / per_person.loc["1980"] * 100, "Growth": per_person.pct_change()}).loc["1980":"2000"]
    out["brl-output"] = {
        "type": "tabs",
        "title": "Output per person in Brazil",
        "subtitle": "Real GDP per person, 1980 = 100, and its change per year, yearly, 1980 to 2000",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out growth that only comes from more people.",
            "1980 is the base because it is the last year before the foreign debt crisis of the 1980s and the first year in which prices rose about 90%.",
        ],
        "source": GMD,
        "tabs": [
            tab("Level", line("Real GDP per person in Brazil", economy, {"Level": "Real GDP per person, 1980 = 100"}, "number", 1)),
            tab("Change per year", line("Change in real GDP per person in Brazil", economy.loc["1981":], {"Growth": "Real GDP per person"}, "percent", kind="bar")),
        ],
    }

    later = pd.DataFrame({"Dollar": dollar.loc["2000-01-03":"2017-12-29"]})
    to_2025 = pd.DataFrame({"Policy": month_end(policy), "Inflation": twelve_months}).loc["2000-01":"2025-12"]
    later_rates = to_2025.loc["2000-01":"2017-12"]
    out["brl-then-now"] = {
        "type": "tabs",
        "title": "The real, inflation and the policy rate after the float",
        "subtitle": "Price of a US dollar in reais per day, 3 January 2000 to 29 December 2017, and the change in consumer prices over 12 months next to the central bank's policy rate at the end of the month, January 2000 to December 2017, and to December 2025 on the third tab",
        "note": [
            "A higher line on the first tab is a weaker real. The two highs are 3.97 reais on 22 October 2002 and 4.21 reais on 24 September 2015.",
            "Inflation is the change in the consumer price index on the same month a year before. The inflation target was 4.5% from 2005 to 2018, with a band of 2 percentage points on each side from 2006 to 2016.",
            "On the third tab inflation over 12 months peaked at 12.1% in April 2022, after the pandemic.",
        ],
        "source": BIS_ALL,
        "tabs": [
            tab("Reais per dollar", line("Price of a US dollar in reais", later, {"Dollar": "Reais per dollar"}, "ratio")),
            tab("Inflation and policy rate, 2000 to 2017", line("Consumer price inflation and the policy rate in Brazil", later_rates, {"Inflation": "Inflation over 12 months", "Policy": "Policy rate"}, "percent")),
            tab("Inflation and policy rate, 2000 to 2025", line("Consumer price inflation and the policy rate in Brazil", to_2025, {"Inflation": "Inflation over 12 months", "Policy": "Policy rate"}, "percent")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
