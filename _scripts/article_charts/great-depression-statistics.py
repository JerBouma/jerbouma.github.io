"""The charts of /articles/great-depression-statistics.

Writes assets/data/article-charts/great-depression-statistics.json and nothing else.
All data comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/great-depression-statistics.py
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

SLUG = "great-depression-statistics"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
WORLD = ["United States", "United Kingdom", "France", "Netherlands"]


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def yearly(frame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

    per_person = yearly(economics.get_real_gross_domestic_product_per_capita(countries=WORLD))
    nominal = yearly(economics.get_gross_domestic_product(countries=["United States"]))["United States"]
    real = yearly(economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True))["United States"]
    prices_yearly = yearly(economics.get_consumer_price_index(countries=WORLD, period="yearly"))
    unemployment = yearly(economics.get_unemployment_rate(countries=["United States"], period="yearly", gmdb_source=True))["United States"]
    money = yearly(economics.get_money_supply(countries=["United States"]))
    money.columns = [column[0] for column in money.columns]
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    consumer_prices = shiller["Consumer Price Index"].astype(float)

    # 1. output: real GDP per person, and GDP in dollars split into volume and prices
    output = (per_person["United States"].loc["1925":"1945"] / per_person["United States"].loc["1929"] * 100).to_frame("per person")
    # the same series up to 2025, the latest full year in the database
    recent = Economics(start_date="1900-01-01", end_date="2025-12-31")
    per_person_2025 = yearly(recent.get_real_gross_domestic_product_per_capita(countries=["United States"]))["United States"]
    output_2025 = (per_person_2025.loc["1925":"2025"] / per_person_2025.loc["1929"] * 100).to_frame("per person")
    split = pd.DataFrame({"dollars": nominal, "volume": real, "prices": nominal / real}).loc["1929":"1941"]
    split = split / split.loc["1929"] * 100
    out["dep-output"] = {
        "type": "tabs",
        "title": "Output of the United States",
        "subtitle": "Real GDP per person, yearly, 1925 to 1945 and 1925 to 2025 (log scale), and GDP in dollars, real GDP and the GDP price level, 1929 to 1941, all with 1929 at 100",
        "note": [
            "Real GDP per person is output at constant prices divided by the population. It was 28.6% lower in 1933 than in 1929 and passed the level of 1929 again in 1939. In 1937 it stood at 99.7.",
            "In the second tab GDP in dollars is split into its volume (real GDP) and its price level, which is GDP in dollars divided by real GDP. Total real GDP was back at its level of 1929 in 1936, three years before output per person, because the population kept growing.",
            "The figures are yearly, so a peak or a low inside a year does not show. From 1942 the rise is war production.",
            "The third tab runs the same series to 2025 on a log scale, on which equal distances are equal percentage changes. In 2025 real GDP per person was 713.5 with 1929 at 100, about seven times its level of 1929.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("1925 to 1945", chart("line", "Real GDP per person, 1929 = 100", output, {"per person": "Real GDP per person"}, "number", 1)),
            tab("Dollars, volume and prices", chart("line", "GDP in dollars, real GDP and the price level, 1929 = 100", split, {"dollars": "GDP in dollars", "volume": "Real GDP", "prices": "Price level"}, "number", 1)),
            tab("1925 to 2025", chart("line", "Real GDP per person, 1929 = 100", output_2025, {"per person": "Real GDP per person"}, "number", 1, log=True)),
        ],
    }

    # 2. prices: monthly consumer prices, and the money held by the public next to the money base
    monthly = (consumer_prices.loc["1925-01":"1941-12"] / consumer_prices.loc["1929-09"] * 100).to_frame("prices")
    stock = money.loc["1925":"1941", ["M2", "M0"]]
    stock = stock / stock.loc["1929"] * 100
    out["dep-prices"] = {
        "type": "tabs",
        "title": "Consumer prices and money in the United States",
        "subtitle": "Consumer price index, monthly, January 1925 to December 1941, with September 1929 at 100, and the money supply M2 and the monetary base M0, yearly, 1925 to 1941, with 1929 at 100",
        "note": [
            "The monthly index is the consumer price index in Shiller's data, which comes from the Bureau of Labor Statistics. Its low was March 1933, 27.2% below September 1929. On yearly averages the fall from 1929 to 1933 is 24.6%.",
            "M2 is currency plus the deposits of the public at banks. M0, the monetary base, is currency plus the reserves of banks at the Federal Reserve. Between 1929 and 1933 M2 fell 33.5% while M0 rose 20.1%.",
            "At the low of March 1933 a debt fixed in dollars weighed 37.3% more in goods than in September 1929, and against GDP in dollars it was 83% larger in 1933 than in 1929. The long-term interest rate stayed between 3.3% and 3.7%, which with prices falling about 10% a year is a real rate of about 14%.",
        ],
        "source": f"{SHILLER_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("Consumer prices", chart("line", "Consumer prices, September 1929 = 100", monthly, {"prices": "Consumer prices"}, "number", 1)),
            tab("Money", chart("line", "Money supply and monetary base, 1929 = 100", stock, {"M2": "Money supply (M2)", "M0": "Monetary base (M0)"}, "number", 1)),
        ],
    }

    # 3. jobs: the unemployment rate
    jobs = unemployment.loc["1925":"1945"].to_frame("rate")
    out["dep-jobs"] = chart(
        "line", "Unemployment rate of the United States", jobs, {"rate": "Unemployment rate"}, "percent", 4, area=True,
        subtitle="Unemployed as a share of the labour force, yearly average, 1925 to 1945",
        note=[
            "There was no monthly labour force survey before 1940. The rates for these years are estimates made afterwards from censuses and employment records, so they are less exact than later figures.",
            "People on the emergency work programmes of the government from 1933 are counted as unemployed in this series. Counting them as employed gives lower rates for 1934 to 1941.",
        ],
        source=GMDB_SOURCE)

    # 4. four countries: output per person and consumer prices against 1929
    names = {"United Kingdom": "UK", "United States": "US", "France": "France", "Netherlands": "Netherlands"}
    world_output = per_person.loc["1929":"1939"] / per_person.loc["1929"] * 100
    world_prices = prices_yearly.loc["1929":"1939"] / prices_yearly.loc["1929"] * 100
    out["dep-world"] = {
        "type": "tabs",
        "title": "Four countries in the depression",
        "subtitle": "Real GDP per person and consumer prices of the United Kingdom, the United States, France and the Netherlands, yearly, 1929 to 1939, with 1929 at 100",
        "note": [
            "The United Kingdom left the gold standard on 21 September 1931 and the United States suspended it on 20 April 1933. France and the Netherlands kept their gold parity until the autumn of 1936.",
            "Each country is measured in its own currency at constant prices, so the lines compare the course of output and not its level.",
            "The Dutch consumer price index for 1934 repeats its value of 1933 in the database.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Output per person", chart("line", "Real GDP per person, 1929 = 100", world_output, names, "number", 1)),
            tab("Consumer prices", chart("line", "Consumer prices, 1929 = 100", world_prices, names, "number", 1)),
        ],
    }

    # 5. the ten years after 1929 and after 2007
    labels = {"1929": "From 1929", "2007": "From 2007"}
    after = {}
    for start in labels:
        years = [str(int(start) + step) for step in range(11)]
        after[f"output {start}"] = (per_person["United States"].loc[years] / per_person["United States"].loc[start] * 100).to_numpy()
        after[f"jobs {start}"] = unemployment.loc[years].to_numpy()
        after[f"prices {start}"] = (prices_yearly["United States"].loc[years] / prices_yearly["United States"].loc[start] * 100).to_numpy()
        after[f"money {start}"] = (money["M2"].loc[years] / money["M2"].loc[start] * 100).to_numpy()
    after = pd.DataFrame(after)
    xname = "Years since 1929 and since 2007"
    out["dep-then-now"] = {
        "type": "tabs",
        "title": "The United States after 1929 and after 2007",
        "subtitle": "Real GDP per person, consumer prices and the money supply M2 with the starting year at 100, and the unemployment rate, yearly, over the ten years after 1929 and after 2007 (to 2017)",
        "note": [
            "Year 0 is 1929 for one line and 2007 for the other, the last year before output per person fell. Year 10 is 1939 and 2017.",
            "After 2007 output per person was lowest in 2009, at 4.2% below 2007, and unemployment was highest in 2010, at 9.6%. Consumer prices fell in one year, by 0.3% in 2009.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Output per person", chart("line", "Real GDP per person, starting year = 100", after, {f"output {k}": v for k, v in labels.items()}, "number", 1, xname=xname)),
            tab("Unemployment", chart("line", "Unemployment rate", after, {f"jobs {k}": v for k, v in labels.items()}, "percent", 4, xname=xname)),
            tab("Consumer prices", chart("line", "Consumer prices, starting year = 100", after, {f"prices {k}": v for k, v in labels.items()}, "number", 1, xname=xname)),
            tab("Money", chart("line", "Money supply (M2), starting year = 100", after, {f"money {k}": v for k, v in labels.items()}, "number", 1, xname=xname)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
