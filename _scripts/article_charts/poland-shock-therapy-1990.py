"""The charts of /articles/poland-shock-therapy-1990.

Writes assets/data/article-charts/poland-shock-therapy-1990.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/poland-shock-therapy-1990.py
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

SLUG = "poland-shock-therapy-1990"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
OECD = "OECD, consumer price indices"
BIS = "Bank for International Settlements, bilateral exchange rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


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


def month_names(frame):
    """Month labels as Jan 90 instead of 1990-01."""
    frame = frame.copy()
    frame.index = [pd.Period(label, freq="M").strftime("%b %y") for label in frame.index]
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1985-01-01", end_date="2000-12-31")

    monthly_prices = text_index(economics.get_consumer_price_index(period="monthly", oecd_source=True)["Poland"])
    yearly_prices = text_index(economics.get_consumer_price_index(period="yearly")["Poland"])
    zloty = text_index(economics.get_exchange_rates(period="monthly")["Poland"])
    real_rate = text_index(economics.get_real_effective_exchange_rate()["Poland"])
    exports = text_index(economics.get_exports_to_gdp_ratio()["Poland"])
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio()["Poland"])
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()[["Poland", "Hungary", "Czech Republic", "Russia", "Ukraine"]])
    unemployment = text_index(economics.get_unemployment_rate(period="yearly")[["Poland", "Hungary", "Czech Republic"]])
    debt = text_index(economics.get_government_debt_to_gdp_ratio()["Poland"])
    inflation = text_index(economics.get_inflation_rate(period="yearly")[["Czech Republic"]])

    # the same monthly index up to December 2025, fetched on its own so the charts of 1985 to 2000 stay as they are
    long_economics = Economics(start_date="1985-01-01", end_date="2025-12-31")
    long_prices = text_index(long_economics.get_consumer_price_index(period="monthly", oecd_source=True)["Poland"])

    # 1. prices per month, over twelve months and the price level per year
    per_month = monthly_prices.pct_change()
    over_twelve = monthly_prices.pct_change(12)
    level = yearly_prices / yearly_prices.loc["1988"] * 100
    out["pst-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Poland",
        "subtitle": "Change in consumer prices on the month before, January 1990 to June 1991, change over twelve months, December 1990 to December 1996 and December 1990 to December 2025, and the price level per year, 1988 = 100, log scale, 1985 to 1996",
        "note": [
            "The monthly index of these years is published in whole steps of a small number, so a month of 1990 can be about one percentage point off and the first months of 1990 a few points. Official figures of the time put January 1990 at close to 80% as well.",
            "The change over twelve months starts in December 1990, since the index of 1989 is too coarse to divide by. The price level per year is the average of the year, so 1990 holds the jump of January and the months after it.",
            "From 1990 to 2025 the change over twelve months was 18.6% in December 1996 and 8.4% in December 1998, rose to 19.2% in February 2023 after the energy prices of the war in Ukraine, and was 2.4% in December 2025.",
        ],
        "source": f"{OECD}; {GMD}",
        "tabs": [
            tab("Per month", line("Change in consumer prices in Poland on the month before", month_names(pd.DataFrame({"Change": per_month}).loc["1990-01":"1991-06"]), {"Change": "Change on the month before"}, "percent", kind="bar")),
            tab("Over twelve months", line("Change in consumer prices in Poland over twelve months", pd.DataFrame({"Change": over_twelve}).loc["1990-12":"1996-12"], {"Change": "Change over twelve months"}, "percent", area=True)),
            tab("1990 to 2025", line("Change in consumer prices in Poland over twelve months", pd.DataFrame({"Change": long_prices.pct_change(12)}).loc["1990-12":"2025-12"], {"Change": "Change over twelve months"}, "percent", area=True)),
            tab("Price level", line("Consumer price level in Poland", pd.DataFrame({"Level": level}).loc["1985":"1996"], {"Level": "Consumer prices, 1988 = 100"}, "number", 1, log=True)),
        ],
    }

    # 2. the zloty: nominal, real, and what the rate did to trade
    old_zloty = zloty * 10000
    trade = pd.DataFrame({"Exports": exports, "Current account": current_account})
    out["pst-zloty"] = {
        "type": "tabs",
        "title": "The zloty, exports and the current account of Poland",
        "subtitle": "Zloty per US dollar in the zloty of the time, monthly average, log scale, January 1988 to December 1994, the real effective exchange rate, yearly, 1985 to 1996, and exports and the current account balance as a share of GDP, yearly, 1985 to 1996",
        "note": [
            "The Bank for International Settlements gives the rate in the zloty of 1995, which took four zeros off. I multiplied it by 10,000 to get the zloty people paid with in these years, so 0.95 becomes 9,500. It is the official rate: before 1990 the dollar cost far more on the street.",
            "The real effective exchange rate sets the zloty against the currencies of the trading partners and corrects for the difference in inflation. A higher figure means Polish goods have become dearer abroad.",
        ],
        "source": f"{BIS}; {GMD}",
        "tabs": [
            tab("Zloty per dollar", line("Zloty per US dollar", pd.DataFrame({"Zloty": old_zloty}).loc["1988-01":"1994-12"], {"Zloty": "Zloty per dollar"}, "number", 0, log=True)),
            tab("Real exchange rate", line("Real effective exchange rate of the zloty", pd.DataFrame({"Real": real_rate}).loc["1985":"1996"], {"Real": "Real effective exchange rate"}, "number", 1, kind="bar")),
            tab("Exports and current account", line("Exports and the current account balance of Poland as a share of GDP", trade.loc["1985":"1996"], {"Exports": "Exports", "Current account": "Current account"}, "percent")),
        ],
    }

    # 3. output per person next to three other countries
    index = per_person / per_person.loc["1989"] * 100
    growth = per_person["Poland"].pct_change()
    out["pst-output"] = {
        "type": "tabs",
        "title": "Output per person in Poland, Hungary, Russia and Ukraine",
        "subtitle": "Real GDP per person, 1989 = 100, yearly, 1989 to 2000, and its change per year in Poland, 1986 to 2000",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population. The figures for the first years of the 1990s are later reconstructions, made when the statistical offices were still set up to count state firms.",
            "Russia and Ukraine were part of the Soviet Union until December 1991, and their figures before that are estimates for the republics.",
        ],
        "source": GMD,
        "tabs": [
            tab("Four countries", line("Real GDP per person in Poland, Hungary, Russia and Ukraine", index.loc["1989":"2000"], {"Poland": "Poland", "Hungary": "Hungary", "Russia": "Russia", "Ukraine": "Ukraine"}, "number", 1)),
            tab("Growth per year", line("Change in real GDP per person in Poland per year", pd.DataFrame({"Growth": growth}).loc["1986":"2000"], {"Growth": "Change on the year before"}, "percent", kind="bar")),
        ],
    }

    # 4. unemployment
    out["pst-jobs"] = {
        "type": "tabs",
        "title": "Unemployment in Poland and Hungary",
        "subtitle": "Unemployment as a share of the labour force, yearly, Poland 1990 to 2000, and Poland and Hungary, 1990 to 2000",
        "note": [
            "The database has no unemployment figure for Poland before 1990, when open unemployment officially did not exist. State firms kept more people on the payroll than they had work for.",
            "The fall to 11.4% in 1994 is larger than the registered figures of the time show, and probably holds a change in the underlying source. The rise to 1993 and the level of the later 1990s are the parts to read.",
        ],
        "source": GMD,
        "tabs": [
            tab("Poland", line("Unemployment in Poland", unemployment.loc["1990":"2000"], {"Poland": "Unemployment"}, "percent", kind="bar")),
            tab("Poland and Hungary", line("Unemployment in Poland and Hungary", unemployment.loc["1990":"2000"], {"Poland": "Poland", "Hungary": "Hungary"}, "percent")),
        ],
    }

    # 5. government debt
    out["pst-debt"] = {
        "type": "bar",
        "title": "Government debt of Poland",
        "subtitle": "Government debt as a share of GDP, yearly, 1986 to 2000",
        "note": [
            "Most of the debt of 1990 was owed abroad and in foreign currency, so the share moved with the exchange rate as well as with the debt: a cheaper zloty made the same dollars a larger part of GDP.",
        ],
        "source": GMD,
        "x": list(debt.loc["1986":"2000"].index),
        "series": [{"name": "Government debt", "data": values(debt.loc["1986":"2000"])}],
        "format": "percent",
    }

    # 6. Czechoslovakia frees its prices on 1 January 1991
    out["pst-then-now"] = {
        "type": "tabs",
        "title": "The Czech lands after the price liberalisation of 1991",
        "subtitle": "Change in consumer prices per year, Czech lands, 1989 to 1996, real GDP per person, 1989 = 100, Czech lands and Poland, 1989 to 1996, and unemployment as a share of the labour force, yearly, Czech lands and Poland, 1990 to 1996",
        "note": [
            "The database gives the Czech lands as one series: the Czech part of Czechoslovakia to 1992 and the Czech Republic from 1 January 1993. Slovakia, the other part of the federation, is not in these figures, and its unemployment was three times as high.",
            "The yearly inflation figure compares the average price level of one year with that of the year before. The rise of 1993 holds the new value added tax of 1 January 1993.",
        ],
        "source": GMD,
        "tabs": [
            tab("Inflation", line("Consumer price inflation in the Czech lands per year", inflation.loc["1989":"1996"], {"Czech Republic": "Inflation"}, "percent", kind="bar")),
            tab("Output per person", line("Real GDP per person in the Czech lands and Poland", index.loc["1989":"1996"], {"Czech Republic": "Czech lands", "Poland": "Poland"}, "number", 1)),
            tab("Unemployment", line("Unemployment in the Czech lands and Poland", unemployment.loc["1990":"1996"], {"Czech Republic": "Czech lands", "Poland": "Poland"}, "percent")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
