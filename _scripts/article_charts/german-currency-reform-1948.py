"""The charts of /articles/german-currency-reform-1948.

Writes assets/data/article-charts/german-currency-reform-1948.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/german-currency-reform-1948.py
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

SLUG = "german-currency-reform-1948"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"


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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1930-01-01", end_date="1960-12-31")
    four = ["Germany", "France", "United Kingdom", "Italy"]
    three = ["Germany", "France", "United Kingdom"]

    money = text_index(economics.get_money_supply().xs("Germany", axis=1, level=1)[["M0", "M1", "M2"]])
    prices = text_index(economics.get_consumer_price_index(period="yearly")["Germany"])
    inflation = text_index(economics.get_inflation_rate(period="yearly")[four])
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()[four])
    unemployment = text_index(economics.get_unemployment_rate(period="yearly")["Germany"])
    investment = text_index(economics.get_investment_to_gdp_ratio()["Germany"])
    exports = text_index(economics.get_exports_to_gdp_ratio()["Germany"])
    debt = text_index(economics.get_government_debt_to_gdp_ratio()[three])

    # 1. money against the official prices, and the money stock around the reform
    repressed = pd.DataFrame({"Money": money["M0"] / money["M0"].loc["1936"] * 100, "Prices": prices / prices.loc["1936"] * 100})
    stock = money / 1000
    out["dm-money"] = {
        "type": "tabs",
        "title": "Money and consumer prices in Germany",
        "subtitle": "Money issued by the central bank (M0) and official consumer prices, 1936 = 100, yearly, 1936 to 1945, and the money stock M0, M1 and M2 in billions at one Deutsche Mark per Reichsmark, 1936 to 1955",
        "note": [
            "M0 is the notes and coins in circulation plus the balances that banks hold at the central bank. M1 adds the deposits that can be paid out on demand and M2 the savings and time deposits. Prices are the official ones: most were frozen by the price stop of 1936, and what people paid on the black market is not in the index.",
            "The database has no M0 for 1946 and 1947 and no M1 or M2 from 1944 to 1947. It expresses German money in euros, which I converted back at 1.95583 marks per euro, so a Reichsmark and a Deutsche Mark count as one unit and the fall in 1948 is the conversion itself.",
            "Wages, prices and rents went over at one Deutsche Mark for one Reichsmark and debts at one for ten. Each person got 40 Deutsche Marks in cash on 20 June 1948. Bank balances were converted at ten to one with half blocked, and in October 1948 seven tenths of the blocked half was cancelled, so a saver kept 6.50 Deutsche Marks for every 100 Reichsmarks. The money stock M2, which includes savings deposits, was 85.5% smaller in 1948 than in 1943, the last year before the reform that the database has.",
            "The figures to 1945 cover the German Reich and those from 1948 the three western zones and then the Federal Republic, so the fall also holds the smaller territory.",
        ],
        "source": GMD,
        "tabs": [
            tab("Money and prices", line("Money and official consumer prices in Germany", repressed.loc["1936":"1945"], {"Money": "Money (M0)", "Prices": "Consumer prices"}, "number", 1)),
            tab("Money stock", line("Money stock of Germany", stock.loc["1936":"1955"] * 1.95583, {"M0": "M0", "M1": "M1", "M2": "M2"}, "number", 1, kind="bar")),
        ],
    }

    # 2. inflation after the price controls, and up to 2025
    long_run = Economics(start_date="1946-01-01", end_date="2025-12-31")
    inflation_to_2025 = text_index(long_run.get_inflation_rate(period="yearly")["Germany"])
    out["dm-prices"] = {
        "type": "tabs",
        "title": "Consumer price inflation in West Germany",
        "subtitle": "Change in consumer prices per year, West Germany 1946 to 1960, West Germany, France, the United Kingdom and Italy, 1946 to 1960, and Germany, 1946 to 2025",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. The average of 1948 still holds the controlled prices of the first half of that year, so most of the rise after the controls were lifted on 24 June 1948 shows up in the figure for 1949.",
            "The figures to 1949 are those of the western zones of occupation, and they measure official prices. Before the reform a large part of trade went through the black market and barter at prices that no index recorded.",
            "From 1952 to 1960 inflation averaged 1.3% a year in West Germany, 3.9% in the United Kingdom and 4.9% in France. The long series is West Germany to 1990 and unified Germany after it. The euro replaced the Deutsche Mark in 1999, at 1.95583 marks per euro, and in 2022 inflation was 8.7%, the highest since 1949.",
        ],
        "source": GMD,
        "tabs": [
            tab("West Germany", line("Consumer price inflation in West Germany per year", inflation.loc["1946":"1960"], {"Germany": "Inflation"}, "percent", kind="bar")),
            tab("Four countries", line("Consumer price inflation in West Germany, France, the United Kingdom and Italy", inflation.loc["1946":"1960"], {"Germany": "West Germany", "France": "France", "United Kingdom": "United Kingdom", "Italy": "Italy"}, "percent")),
            tab("1946 to 2025", line("Consumer price inflation in Germany per year", pd.DataFrame({"Inflation": inflation_to_2025}).loc["1946":"2025"], {"Inflation": "Inflation"}, "percent", kind="bar")),
        ],
    }

    # 3. output per person and jobs
    level = per_person / per_person.loc["1948"] * 100
    growth = per_person.pct_change()
    out["dm-output"] = {
        "type": "tabs",
        "title": "Output per person and unemployment in West Germany",
        "subtitle": "Real GDP per person, 1948 = 100, West Germany, France, the United Kingdom and Italy, yearly, 1946 to 1960, its change per year in West Germany, 1947 to 1960, and unemployment in West Germany as a share of the labour force, yearly average, 1946 to 1960",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out the growth that came from the millions of refugees and expellees who arrived after 1945.",
            "The figures for 1946 to 1949 are reconstructions for the zones of occupation, made at a time when a large part of output was bartered and never reported. Part of the growth of 1948 and 1949 is output that became visible, which the series can't separate from output that was new.",
            "Output per person grew 16.2% in 1947, 17.6% in 1948 and 18.4% in 1949. The index of industrial production of the American and British zones rose to 78% of its 1936 level in December 1948 from 51% in June, and absenteeism fell to 4.2 hours a week by October from 9.5 hours in May (figures from Henderson). Unemployment went to 8.2% in 1950 from 3.4% in 1948 and was back at that level in 1956.",
        ],
        "source": GMD,
        "tabs": [
            tab("Four countries", line("Real GDP per person in West Germany, France, the United Kingdom and Italy", level.loc["1946":"1960"], {"Germany": "West Germany", "France": "France", "United Kingdom": "United Kingdom", "Italy": "Italy"}, "number", 1)),
            tab("Growth per year", line("Change in real GDP per person in West Germany per year", growth.loc["1947":"1960"], {"Germany": "Change on the year before"}, "percent", kind="bar")),
            tab("Unemployment", line("Unemployment in West Germany", pd.DataFrame({"Unemployment": unemployment}).loc["1946":"1960"], {"Unemployment": "Unemployment"}, "percent", kind="bar")),
        ],
    }

    # 4. investment and exports as a share of GDP
    shares = pd.DataFrame({"Investment": investment, "Exports": exports})
    out["dm-shares"] = {
        "type": "line",
        "title": "Investment and exports of West Germany",
        "subtitle": "Investment and exports of goods and services as a share of GDP, yearly, 1948 to 1960",
        "note": [
            "Investment is what firms, households and the government spend on machines, buildings and stocks in a year. Both series start in 1948 for the western zones.",
            "The Deutsche Mark was devalued to 4.20 per dollar from 3.33 in September 1949 and kept that rate through the 1950s.",
        ],
        "source": GMD,
        "x": list(shares.loc["1948":"1960"].index),
        "series": [
            {"name": "Investment", "data": values(shares["Investment"].loc["1948":"1960"])},
            {"name": "Exports", "data": values(shares["Exports"].loc["1948":"1960"])},
        ],
        "format": "percent",
    }

    # 5. government debt before and after
    out["dm-debt"] = {
        "type": "tabs",
        "title": "Government debt of Germany, France and the United Kingdom",
        "subtitle": "Government debt as a share of GDP, yearly, Germany 1930 to 1960, and Germany, France and the United Kingdom, 1946 to 1960",
        "note": [
            "The database has no debt figure for Germany from 1944 to 1949. The figures to 1943 are the debt of the German Reich and those from 1950 the debt of the Federal Republic.",
            "The figure of 1950 holds the equalisation claims that banks received for their cancelled claims on the Reich. It leaves out the pre-war and post-war foreign debts, which were settled in the London Agreement of 27 February 1953.",
        ],
        "source": GMD,
        "tabs": [
            tab("Germany", line("Government debt of Germany as a share of GDP", debt.loc["1930":"1960"], {"Germany": "Government debt"}, "percent", kind="bar")),
            tab("Three countries", line("Government debt of West Germany, France and the United Kingdom as a share of GDP", debt.loc["1946":"1960"], {"Germany": "West Germany", "France": "France", "United Kingdom": "United Kingdom"}, "percent")),
        ],
    }

    # 6. Poland frees its prices on 1 January 1990
    later = Economics(start_date="1985-01-01", end_date="1996-12-31")
    pl_inflation = text_index(later.get_inflation_rate(period="yearly")["Poland"])
    pl_output = text_index(later.get_real_gross_domestic_product_per_capita()["Poland"])
    pl_output = pl_output / pl_output.loc["1989"] * 100
    pl_unemployment = text_index(later.get_unemployment_rate(period="yearly")["Poland"])
    out["dm-then-now"] = {
        "type": "tabs",
        "title": "Poland after the price liberalisation of 1990",
        "subtitle": "Change in consumer prices per year, 1987 to 1996, real GDP per person, 1989 = 100, 1987 to 1996, and unemployment as a share of the labour force, yearly, 1990 to 1996",
        "note": [
            "The yearly inflation figure compares the average price level of one year with that of the year before, so the figure for 1989 holds the price rises of the autumn of that year and the one for 1990 the jump of January 1990.",
            "The database has no unemployment figure for Poland before 1990, when open unemployment officially did not exist.",
            "On 1 January 1990 the zloty was fixed at 9,500 to the dollar. Consumer prices were on average 567.9% higher in 1990 than in 1989, and real GDP per person fell 8.9% from 1989 to 1991.",
        ],
        "source": GMD,
        "tabs": [
            tab("Inflation", line("Consumer price inflation in Poland per year", pd.DataFrame({"Inflation": pl_inflation}).loc["1987":"1996"], {"Inflation": "Inflation"}, "percent", kind="bar")),
            tab("Output per person", line("Real GDP per person in Poland", pd.DataFrame({"Output": pl_output}).loc["1987":"1996"], {"Output": "Real GDP per person, 1989 = 100"}, "number", 1, area=True)),
            tab("Unemployment", line("Unemployment in Poland", pd.DataFrame({"Unemployment": pl_unemployment}).loc["1990":"1996"], {"Unemployment": "Unemployment"}, "percent", kind="bar")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
