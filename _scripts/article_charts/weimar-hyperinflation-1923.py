"""The charts of /articles/weimar-hyperinflation-1923.

Writes assets/data/article-charts/weimar-hyperinflation-1923.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/weimar-hyperinflation-1923.py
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

SLUG = "weimar-hyperinflation-1923"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
# the database expresses German and Bulgarian money in euros: 1.95583 marks or leva per euro,
# a trillion paper marks per Reichsmark and 1,000 old leva per new lev
MARKS_PER_UNIT = 1.95583e12
LEVA_PER_UNIT = 1955.83


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if pd.isna(v) or np.isinf(v):
            out.append(None)
        elif digits < 0:  # significant digits, for series that span many powers of ten
            out.append(float(f"{float(v):.{-digits}g}"))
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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1900-01-01", end_date="1935-12-31", rounding=25)
    countries = ["Germany", "France", "United Kingdom"]

    inflation = text_index(economics.get_inflation_rate(period="yearly")[countries])
    prices = text_index(economics.get_consumer_price_index(period="yearly")["Germany"])
    dollar = text_index(economics.get_exchange_rates(period="yearly", gmdb_source=True)["Germany"]) * MARKS_PER_UNIT
    money = text_index(economics.get_money_supply()[("M0", "Germany")])
    debt = text_index(economics.get_government_debt_to_gdp_ratio()[countries])
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()[countries])
    unemployment = text_index(economics.get_unemployment_rate(period="yearly")["Germany"])
    short_rate = text_index(economics.get_short_term_interest_rate(period="yearly", gmdb_source=True)["Germany"])
    long_rate = text_index(economics.get_long_term_interest_rate(period="yearly", gmdb_source=True)["Germany"])

    purchasing_power = text_index(
        Economics(start_date="1913-01-01", end_date="1925-12-31", rounding=25).get_purchasing_power(period="yearly")["Germany"]
    )

    level = prices / prices.loc["1913"]
    table = pd.DataFrame({"Inflation": inflation["Germany"], "Price level": level, "Purchasing power": purchasing_power})
    out["wm-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Germany",
        "subtitle": "Change in consumer prices per year on a log scale, 1915 to 1925, the price level with 1913 = 1 on a log scale, 1913 to 1925, and what 100 marks of 1913 buy, 1913 to 1923",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. The fastest months were October and November 1923, at the end of the year, so part of that rise falls in the yearly figure of 1924, although prices were stable from late November 1923.",
            "On a log scale every step up is the same multiple. A value of 100% means prices doubled in a year, and 10,000% that they became 101 times as high.",
            "Purchasing power is 100 divided by the price level, so it shows what 100 marks of 1913 buy in each later year at the prices of 1913. The figures for 1914 to 1923 are reconstructions and the order of size is the part to read. The database repeats the index of 1913 in 1914.",
        ],
        "source": GMD,
        "tabs": [
            tab("Per year", line("Consumer price inflation in Germany per year", table.loc["1915":"1925"], {"Inflation": "Inflation"}, "percent", -6, log=True, min=0.01, max=10000000000)),
            tab("Price level", line("Consumer price level in Germany", table.loc["1913":"1925"], {"Price level": "Price level, 1913 = 1"}, "compact", -4, log=True, min=1, max=10000000000000)),
            tab("100 marks", line("Purchasing power of 100 marks of 1913", table.loc["1913":"1923"], {"Purchasing power": "What 100 marks of 1913 buy"}, "number", 2, area=True)),
        ],
    }

    three = pd.DataFrame({"Notes": money / money.loc["1913"], "Prices": level, "Dollar": dollar / dollar.loc["1913"]})
    out["wm-money"] = {
        "type": "tabs",
        "title": "Money, prices and the dollar in Germany",
        "subtitle": "Money issued by the Reichsbank (M0), consumer prices and the price of a dollar in marks, 1913 = 1, on a log scale, yearly, 1913 to 1922 and 1913 to 1923, and marks per dollar on a log scale, 1913 to 1923",
        "note": [
            "M0 is the notes and coins in circulation plus the balances that banks hold at the central bank. Prices and the dollar are averages over the year. The database does not say on which day of the year the money figure is taken, so the three lines can be read for their order of size and not for the gap between them in a single year.",
            "The database expresses German money in euros. I converted the dollar rate back to the paper marks of the time, at 1.95583 marks per euro and a trillion paper marks per Reichsmark.",
        ],
        "source": GMD,
        "tabs": [
            tab("To 1922", line("Money, consumer prices and the dollar in Germany", three.loc["1913":"1922"], {"Notes": "Money (M0)", "Prices": "Consumer prices", "Dollar": "Dollar in marks"}, "compact", -4, log=True, min=1, max=1000)),
            tab("To 1923", line("Money, consumer prices and the dollar in Germany", three.loc["1913":"1923"], {"Notes": "Money (M0)", "Prices": "Consumer prices", "Dollar": "Dollar in marks"}, "compact", -4, log=True, min=1, max=1000000000000)),
            tab("Marks per dollar", line("Marks per US dollar, yearly average", pd.DataFrame({"Dollar": dollar}).loc["1913":"1923"], {"Dollar": "Marks per dollar"}, "compact", -4, log=True, min=1, max=1000000000000)),
        ],
    }

    output = per_person / per_person.loc["1913"] * 100
    out["wm-output"] = {
        "type": "tabs",
        "title": "Output per person and unemployment in Germany",
        "subtitle": "Real GDP per person, 1913 = 100, yearly, Germany and Germany, France and the United Kingdom, 1913 to 1929, and unemployment in Germany as a share of the labour force, yearly average, 1913 to 1929",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out growth that only comes from more people.",
            "The figures for 1914 to 1924 are reconstructions made afterwards, and they are rough in years in which prices changed by the day. The borders of Germany and France changed in 1919, which a figure per person only partly corrects for.",
            "Unemployment from before the labour surveys of later decades covers a part of the workforce, so the change from year to year says more than the level.",
        ],
        "source": GMD,
        "tabs": [
            tab("Germany", line("Real GDP per person in Germany", output.loc["1913":"1929"], {"Germany": "Real GDP per person, 1913 = 100"}, "number", 1, area=True)),
            tab("Three countries", line("Real GDP per person in Germany, France and the United Kingdom", output.loc["1913":"1929"], {"Germany": "Germany", "France": "France", "United Kingdom": "United Kingdom"}, "number", 1)),
            tab("Unemployment", line("Unemployment in Germany", pd.DataFrame({"Unemployment": unemployment}).loc["1913":"1929"], {"Unemployment": "Unemployment"}, "percent", kind="bar")),
        ],
    }

    after = pd.DataFrame(
        {
            "Inflation": inflation["Germany"],
            "Short rate": short_rate,
            "Long rate": long_rate,
            "Money": money / money.loc["1924"] * 100,
            "Prices": prices / prices.loc["1924"] * 100,
        }
    )
    # the same yearly series up to the latest complete year
    since_1925 = text_index(
        Economics(start_date="1920-01-01", end_date="2025-12-31", rounding=25).get_inflation_rate(period="yearly")["Germany"]
    ).loc["1925":"2025"]

    out["wm-after"] = {
        "type": "tabs",
        "title": "Germany after the Rentenmark",
        "subtitle": "Change in consumer prices per year, 1925 to 1929 and 1925 to 2025, short-term and long-term interest rates, yearly averages, 1924 to 1929, and money issued by the Reichsbank (M0) and consumer prices with 1924 = 100, 1924 to 1929",
        "note": [
            "The inflation of 1924 is left out of the bars. The yearly figure for that year is 722.8%, because the average price level of 1923 still held the months before the fastest rise, and it would flatten every bar after it. Prices in marks were stable from late November 1923.",
            "From 1925 to 2025 the series runs through very different Germanies. Price controls during the Second World War held down the measured prices of those years, and the currency reform of June 1948 replaced the Reichsmark with the Deutsche Mark. Inflation averaged 2.3% a year from 1926 to 2025, and its highest year after 1950 was 2022, at 8.7%.",
            "The short-term rate is a money market rate and the long-term rate a bond yield. The database has no bond yield for 1922 and 1923, when no long-term loans in marks were made.",
            "M0 is the notes and coins in circulation plus the balances that banks hold at the central bank.",
        ],
        "source": GMD,
        "tabs": [
            tab("1925 to 1929", line("Consumer price inflation in Germany per year", after.loc["1925":"1929"], {"Inflation": "Inflation"}, "percent", kind="bar")),
            tab("1925 to 2025", line("Consumer price inflation in Germany per year", pd.DataFrame({"Inflation": since_1925}), {"Inflation": "Inflation"}, "percent", kind="bar")),
            tab("Interest rates", line("Short-term and long-term interest rates in Germany", after.loc["1924":"1929"], {"Short rate": "Short-term rate", "Long rate": "Long-term rate"}, "percent")),
            tab("Money and prices", line("Money and consumer prices in Germany", after.loc["1924":"1929"], {"Money": "Money (M0)", "Prices": "Consumer prices"}, "number", 1)),
        ],
    }

    out["wm-debt"] = {
        "type": "tabs",
        "title": "Government debt of Germany, France and the United Kingdom",
        "subtitle": "Government debt as a share of GDP, yearly, Germany 1900 to 1935, and Germany, France and the United Kingdom 1910 to 1930",
        "note": [
            "The database has no debt figure for Germany from 1914 to 1924 and none for France from 1914 to 1919. The gap in the German line is the war and the inflation.",
            "The German figure of 1925 leaves out what Germany owed in reparations, which was a claim of other governments and not a bond in the hands of savers.",
        ],
        "source": GMD,
        "tabs": [
            tab("Germany", line("Government debt of Germany as a share of GDP", debt.loc["1900":"1935"], {"Germany": "Government debt"}, "percent")),
            tab("Three countries", line("Government debt of Germany, France and the United Kingdom as a share of GDP", debt.loc["1910":"1930"], {"Germany": "Germany", "France": "France", "United Kingdom": "United Kingdom"}, "percent")),
        ],
    }

    later = Economics(start_date="1991-01-01", end_date="2003-12-31", rounding=10)
    lev_prices = later.get_consumer_price_index()["Bulgaria"].astype(float).loc["1996-12":"1998-12"]
    lev_prices = lev_prices / lev_prices.loc["1996-12"] * 100
    lev_prices.index = lev_prices.index.astype(str)
    lev = later.get_exchange_rates()["Bulgaria"].dropna().astype(float).loc["1996-01-01":"1998-12-31"] * LEVA_PER_UNIT
    lev.index = lev.index.astype(str)
    balance = text_index(later.get_government_deficit_to_gdp_ratio()["Bulgaria"]).loc["1991":"2003"]
    out["wm-then-now"] = {
        "type": "tabs",
        "title": "Bulgaria's hyperinflation and currency board",
        "subtitle": "Consumer prices, December 1996 = 100, monthly to December 1998, leva per US dollar, daily, 2 January 1996 to 30 December 1998, and the government balance as a share of GDP, yearly, 1991 to 2003",
        "note": [
            "The currency board started on 1 July 1997 and fixed the lev at 1,000 per Deutsche Mark. The lev kept moving against the dollar after that date because the Deutsche Mark did.",
            "The source expresses the lev in euros. I converted it back to the leva of the time at 1,955.83 old leva per euro. The monthly price index of the source starts in December 1996.",
            "A positive government balance is a surplus and a negative one a deficit.",
        ],
        "source": "Global Macro Database (budget), Bank for International Settlements (exchange rate), Eurostat (consumer prices)",
        "tabs": [
            tab("Prices", line("Consumer prices in Bulgaria", pd.DataFrame({"Prices": lev_prices}), {"Prices": "Consumer prices, December 1996 = 100"}, "number", 1, area=True)),
            tab("Lev per dollar", line("Leva per US dollar", pd.DataFrame({"Lev": lev}), {"Lev": "Leva per dollar"}, "amount", 1)),
            tab("Government balance", line("Government balance of Bulgaria as a share of GDP", pd.DataFrame({"Balance": balance}), {"Balance": "Government balance"}, "percent", kind="bar")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
