"""The charts of /articles/year-without-a-summer-1816.

Writes assets/data/article-charts/year-without-a-summer-1816.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/year-without-a-summer-1816.py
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

SLUG = "year-without-a-summer-1816"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
SOURCE_GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BASE = "1815"  # the last year before the cold summer
BASE_TEXT = "1815 = 100"
PERIOD = ("1810", "1822")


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


def years_around(series: pd.Series, year: int, before: int = 2, after: int = 5) -> pd.Series:
    """A yearly series by year around a given year, with that year = 100."""
    window = series.loc[str(year - before) : str(year + after)]
    return pd.Series((window / series.loc[str(year)] * 100).values, index=range(-before, after + 1))


def charts() -> dict:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[
            "Consumer price inflation",
            "Consumer price index",
            "Earnings per head",
            "Real consumption wages",
            "Real GDP of England at market prices",
            "Unemployment rate",
            "Import volumes",
        ]
    )
    data.index = data.index.astype(str)
    out = {}

    # inflation up to 2025: the Bank of England's series ends in 2016, so the years after are the
    # Global Macro Database's for the United Kingdom
    recent = Economics(start_date="1086-01-01", end_date="2025-12-31").get_inflation_rate(
        countries=["United Kingdom"], period="yearly"
    )["United Kingdom"]
    recent.index = recent.index.astype(str)
    long_run = pd.concat([data.loc["1810":"2016", "Consumer price inflation"], recent.loc["2017":"2025"]])
    long_run = long_run.to_frame("Consumer price inflation")

    index = (data / data.loc[BASE] * 100).loc[PERIOD[0] : PERIOD[1]]
    window = data.loc[PERIOD[0] : PERIOD[1]]

    out["yws-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in England",
        "subtitle": f"Change on a year earlier, and the price level as an index ({BASE_TEXT}), yearly, 1810 to 1822 and, in the third tab, inflation to 2025",
        "note": [
            "The index follows the basket of a household, in which bread grain weighs heavily. The wholesale price index of the same dataset, which leans on traded goods, fell 8.7% in 1816.",
            "The years to 1815 are war years, which is why prices start so far above their level of 1815.",
            "In the third tab the years up to 2016 are the Bank of England's and those from 2017 are the Global Macro Database's for the United Kingdom. The two differ by less than 0.1 percentage points in 2010 to 2016.",
        ],
        "source": f"{SOURCE}; {SOURCE_GMD}",
        "tabs": [
            tab("Inflation", line("Consumer price inflation in England", window, {"Consumer price inflation": "Consumer price inflation"}, "percent", 4, kind="bar")),
            tab("Price level", line("Consumer price index of England", index, {"Consumer price index": "Consumer prices"}, "number", 1)),
            tab("Inflation to 2025", line("Consumer price inflation in England, 1810 to 2025", long_run, {"Consumer price inflation": "Consumer price inflation"}, "percent", 4)),
        ],
    }

    out["yws-wages"] = {
        "type": "tabs",
        "title": "Real wages, pay and prices in England",
        "subtitle": f"Real consumption wage, and earnings per head next to consumer prices, all as an index ({BASE_TEXT}), yearly, 1810 to 1822",
        "note": [
            "The real consumption wage is nominal pay divided by the consumer price index. It is the wage of someone in work, so it leaves out the people who lost their job in these years.",
            "1815 is a high base: prices had fallen 23.1% in two years. Against the average of 1805 to 1814 the real wage of 1817 is 3.7% lower.",
            "The navy went from some 147,000 men in 1813 to about 79,000 by the end of 1815, according to the historian Janet Hartley.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real wage", line("Real consumption wages in England", index, {"Real consumption wages": "Real consumption wage"}, "number", 1, area=True)),
            tab("Pay and prices", line("Earnings per head and consumer prices in England", index, {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1)),
        ],
    }

    out["yws-output"] = {
        "type": "tabs",
        "title": "Real GDP and unemployment in England",
        "subtitle": f"Real GDP at market prices as an index ({BASE_TEXT}), and the unemployment rate, yearly, 1810 to 1822",
        "note": [
            "Real GDP is rebuilt per sector from output records, with farming as one of the large sectors, so a harvest shows up in the total.",
            "The unemployment rate of these years is a reconstruction, not a count. Read it for its direction.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real GDP", line("Real GDP of England", index, {"Real GDP of England at market prices": "Real GDP"}, "number", 1)),
            tab("Unemployment", line("Unemployment rate", window, {"Unemployment rate": "Unemployment rate"}, "percent", 4, kind="bar")),
        ],
    }

    countries = ["United Kingdom", "France", "Germany"]
    inflation = economics.get_inflation_rate(countries=countries, period="yearly")
    inflation.index = inflation.index.astype(str)
    inflation = inflation[countries].loc["1811":"1822"]
    level = (1 + inflation).cumprod()
    level = level / level.loc[BASE] * 100
    names = {country: country for country in countries}
    out["yws-europe"] = {
        "type": "tabs",
        "title": "Consumer prices in the United Kingdom, France and Germany",
        "subtitle": f"Price level as an index ({BASE_TEXT}), built from yearly inflation, and the change on a year earlier, yearly, 1811 to 1822",
        "note": [
            "The database joins the price series of historians per country. For these years they are short baskets dominated by bread grain, in a few towns, so they move far more than a modern consumer price index would.",
            "Germany did not exist as a state in 1816: the series stands for prices in the German states. The French series moves in steps and shows no change in several years, so its single years are rough.",
            "The United Kingdom series differs a little from the Bank of England's index used in the other charts: 9.9% in 1816 against 9.5%.",
        ],
        "source": SOURCE_GMD,
        "tabs": [
            tab("Price level", line("Consumer price level", level, names, "number", 1)),
            tab("Inflation", line("Consumer price inflation", inflation.loc[PERIOD[0] :], names, "percent", 4, kind="bar")),
        ],
    }

    pairs = {"1815": 1815, "1845": 1845}
    labels = {"1815": "From 1815", "1845": "From 1845"}
    xname = "Years from 1815 and from 1845"
    views = {
        "Consumer prices": ("Consumer price index", "Consumer prices from 1815 and from 1845"),
        "Real wage": ("Real consumption wages", "Real consumption wage from 1815 and from 1845"),
        "Imports": ("Import volumes", "Import volumes from 1815 and from 1845"),
        "Real GDP": ("Real GDP of England at market prices", "Real GDP from 1815 and from 1845"),
    }
    out["yws-then-now"] = {
        "type": "tabs",
        "title": "Two failed harvests in England: 1816 and 1846",
        "subtitle": "Consumer prices, the real consumption wage, import volumes and real GDP with 1815 and 1845 set to 100, yearly, from two years before to five years after",
        "note": [
            "Year 0 is the last year before the harvest failed: 1815 for one line and 1845 for the other. The lines end in 1820 and in 1850.",
            "Import volumes are those of all goods, not of grain alone. Real GDP is that of England in both episodes.",
            "Ireland is not in the wage and output series. The potato blight of 1845 to 1849 hit it far harder than England.",
        ],
        "source": SOURCE,
        "tabs": [
            tab(label, line(title, pd.DataFrame({k: years_around(data[column], y) for k, y in pairs.items()}), labels, "number", 1, xname=xname))
            for label, (column, title) in views.items()
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
