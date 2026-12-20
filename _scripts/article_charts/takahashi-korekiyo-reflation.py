"""The charts of /articles/takahashi-korekiyo-reflation.

Writes assets/data/article-charts/takahashi-korekiyo-reflation.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/takahashi-korekiyo-reflation.py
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

SLUG = "takahashi-korekiyo-reflation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"

FIVE = ["Japan", "United States", "United Kingdom", "Germany", "France"]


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


def from_start(series, start, years):
    """A series set to 100 in its start year, by the number of years after it."""
    part = series.loc[str(start) : str(start + years)]
    part = part / part.iloc[0] * 100
    part.index = range(len(part))
    return part


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

    # the index is a small number in these years, so it is read with eight decimals
    prices = text_index(economics.get_consumer_price_index(period="yearly", rounding=8)["Japan"])
    inflation = prices.pct_change()
    rates = text_index(economics.get_exchange_rates(period="yearly")[["Japan", "United Kingdom"]])
    exports = text_index(economics.get_exports()["Japan"])
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()[FIVE])
    gdp = text_index(economics.get_gross_domestic_product()["Japan"])
    unemployment = text_index(economics.get_unemployment_rate(period="yearly")["Japan"])
    long_rate = text_index(economics.get_long_term_interest_rate(period="yearly")[["Japan", "United Kingdom"]])
    debt = text_index(economics.get_government_debt()["Japan"])
    debt_ratio = text_index(economics.get_government_debt_to_gdp_ratio()["Japan"])
    money = economics.get_money_supply()
    base = text_index(money["M0"]["Japan"])

    # 1. prices under the gold standard and after it
    level = prices / prices.loc["1929"] * 100
    out["tkr-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Japan",
        "subtitle": "Consumer price level per year, 1929 = 100, 1925 to 1936, and its change on the year before, 1925 to 1936",
        "note": [
            "The figure of a year is the average price level of that year. Japan was on the gold standard from January 1930 to 13 December 1931, so 1930 and 1931 are the two years on gold.",
            "It is a consumer price index. Wholesale prices, which the literature of the time mostly quotes, fell and rose more than these.",
        ],
        "source": GMD,
        "tabs": [
            tab("Price level", line("Consumer price level in Japan", pd.DataFrame({"Level": level}).loc["1925":"1936"], {"Level": "Consumer prices, 1929 = 100"}, "number", 1)),
            tab("Change per year", line("Change in consumer prices in Japan per year", pd.DataFrame({"Change": inflation}).loc["1925":"1936"], {"Change": "Change on the year before"}, "percent", kind="bar")),
        ],
    }

    # 2. the yen against the dollar and the pound, and exports
    yen_per_pound = rates["Japan"] / rates["United Kingdom"]
    export_index = exports / exports.loc["1929"] * 100
    out["tkr-yen"] = {
        "type": "tabs",
        "title": "The yen and the exports of Japan",
        "subtitle": "Yen per US dollar and yen per pound sterling, average of the year, 1925 to 1936, and exports in yen, 1929 = 100, 1925 to 1936",
        "note": [
            "A higher figure is a cheaper yen. The rates are averages of a year, so the low of November 1932, about five yen per dollar, does not show. The database's figure for 1931 is higher than the gold parity of 2.006 yen per dollar that held until December, so I compare 1932 with 1930.",
            "Yen per pound is the yen per dollar divided by the pounds per dollar. The dollar itself was devalued in 1933 and 1934, which is why the yen rose against it again while it stayed cheap against the pound.",
            "Exports are in yen at the prices of each year, so part of the rise after 1931 is the higher yen price of the same goods.",
        ],
        "source": GMD,
        "tabs": [
            tab("Yen per dollar", line("Yen per US dollar", pd.DataFrame({"Rate": rates["Japan"]}).loc["1925":"1936"], {"Rate": "Yen per dollar"}, "number", 2)),
            tab("Yen per pound", line("Yen per pound sterling", pd.DataFrame({"Rate": yen_per_pound}).loc["1925":"1936"], {"Rate": "Yen per pound"}, "number", 2)),
            tab("Exports", line("Exports of Japan in yen", pd.DataFrame({"Exports": export_index}).loc["1925":"1936"], {"Exports": "Exports, 1929 = 100"}, "number", 1, kind="bar")),
        ],
    }

    # 3. output per person next to four other countries, and unemployment
    index = per_person / per_person.loc["1929"] * 100
    out["tkr-output"] = {
        "type": "tabs",
        "title": "Output per person in Japan, the United States, the United Kingdom, Germany and France",
        "subtitle": "Real GDP per person, 1929 = 100, yearly, 1929 to 1936, and unemployment in Japan as a share of the labour force, yearly, 1930 to 1938",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population. The Japanese figures of these years are reconstructions made long afterwards, and the older estimates of Ohkawa and others show a smaller fall of output in 1930 and 1931, with nearly all of the fall in prices.",
            "The database has no unemployment figure for Japan for 1929. Many of the people who lost a factory job went back to the family farm and were not counted, so the level is low next to the other countries.",
        ],
        "source": GMD,
        "tabs": [
            tab("Five countries", line("Real GDP per person in five countries", index.loc["1929":"1936"], {country: country for country in FIVE}, "number", 1)),
            tab("Unemployment", line("Unemployment in Japan", pd.DataFrame({"Unemployment": unemployment}).loc["1930":"1938"], {"Unemployment": "Unemployment"}, "percent", kind="bar")),
        ],
    }

    # 4. what the borrowing did to the debt, the money and the interest rate
    since_1931 = pd.DataFrame({"Debt": debt, "GDP": gdp, "Base": base}).loc["1931":"1936"]
    since_1931 = since_1931 / since_1931.loc["1931"] * 100
    out["tkr-debt"] = {
        "type": "tabs",
        "title": "Government debt, money and interest rates in Japan",
        "subtitle": "Government debt, GDP in yen and the monetary base, 1931 = 100, 1931 to 1936, government debt as a share of GDP, 1925 to 1936, and the long-term interest rate in Japan and the United Kingdom, yearly, 1925 to 1936",
        "note": [
            "GDP in yen is at the prices of each year, so it holds the rise in prices as well as the rise in output. The monetary base is the notes and coin in circulation and the deposits of banks at the Bank of Japan.",
            "The Bank of Japan took new government bonds straight from the government from 25 November 1932. How much of them stayed on its books shows in the monetary base and not in the debt.",
        ],
        "source": GMD,
        "tabs": [
            tab("Debt, GDP and money", line("Government debt, GDP in yen and the monetary base of Japan", since_1931, {"Debt": "Government debt", "GDP": "GDP in yen", "Base": "Monetary base"}, "number", 1)),
            tab("Debt to GDP", line("Government debt of Japan as a share of GDP", pd.DataFrame({"Debt": debt_ratio}).loc["1925":"1936"], {"Debt": "Government debt"}, "percent", kind="bar")),
            tab("Long-term rate", line("Long-term interest rate in Japan and the United Kingdom", long_rate.loc["1925":"1936"], {"Japan": "Japan", "United Kingdom": "United Kingdom"}, "percent")),
        ],
    }

    # 5. after February 1936
    after = pd.DataFrame({"Debt": debt, "Base": base}).loc["1931":"1940"]
    after = after / after.loc["1931"] * 100
    out["tkr-after"] = {
        "type": "tabs",
        "title": "Prices, government debt and money in Japan to 1940",
        "subtitle": "Change in consumer prices on the year before, 1932 to 1940, and government debt and the monetary base, 1931 = 100, 1931 to 1940",
        "note": [
            "The change per year is calculated from the consumer price index. The database's own inflation series gives 10.4% for 1937 where the index gives 7.8%, and the same figures in the other years.",
            "Japan was at war with China from July 1937, so the last years are those of a war economy.",
        ],
        "source": GMD,
        "tabs": [
            tab("Inflation", line("Change in consumer prices in Japan per year", pd.DataFrame({"Change": inflation}).loc["1932":"1940"], {"Change": "Change on the year before"}, "percent", kind="bar")),
            tab("Debt and money", line("Government debt and the monetary base of Japan", after, {"Debt": "Government debt", "Base": "Monetary base"}, "number", 1)),
        ],
    }

    # 6. the Bank of Japan's easing of April 2013
    modern = Economics(start_date="2008-01-01", end_date="2025-12-31")
    yen = text_index(modern.get_exchange_rates(period="yearly")["Japan"])
    modern_inflation = text_index(modern.get_inflation_rate(period="yearly")["Japan"])
    modern_gdp = text_index(modern.get_gross_domestic_product()["Japan"])
    modern_base = text_index(modern.get_money_supply()["M0"]["Japan"])

    gdp_years = pd.DataFrame({"1931": from_start(gdp, 1931, 5), "2012": from_start(modern_gdp, 2012, 5)})
    base_years = pd.DataFrame({"1931": from_start(base, 1931, 5), "2012": from_start(modern_base, 2012, 5)})
    out["tkr-then-now"] = {
        "type": "tabs",
        "title": "Japan after the monetary easing of 2013",
        "subtitle": "Yen per US dollar, average of the year, 2010 to 2019, change in consumer prices on the year before, 2010 to 2019 and 2010 to 2025, and GDP in yen and the monetary base by years after 1931 and after 2012, start year = 100",
        "note": [
            "The consumption tax went to 8% from 5% on 1 April 2014 and to 10% on 1 October 2019. The inflation of 2014 holds the first of those rises.",
            "In the last two tabs year 0 is 1931 or 2012, the last full year before each policy, and year 5 is 1936 or 2017. GDP in yen is at the prices of each year.",
        ],
        "source": GMD,
        "tabs": [
            tab("Yen per dollar", line("Yen per US dollar", pd.DataFrame({"Rate": yen}).loc["2010":"2019"], {"Rate": "Yen per dollar"}, "number", 1)),
            tab("Inflation", line("Change in consumer prices in Japan per year", pd.DataFrame({"Change": modern_inflation}).loc["2010":"2019"], {"Change": "Change on the year before"}, "percent", kind="bar")),
            tab("Inflation to 2025", line("Change in consumer prices in Japan per year", pd.DataFrame({"Change": modern_inflation}).loc["2010":"2025"], {"Change": "Change on the year before"}, "percent", kind="bar")),
            tab("GDP in yen", line("GDP of Japan in yen by years after 1931 and after 2012", gdp_years, {"1931": "From 1931", "2012": "From 2012"}, "number", 1)),
            tab("Monetary base", line("Monetary base of Japan by years after 1931 and after 2012", base_years, {"1931": "From 1931", "2012": "From 2012"}, "number", 1)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
