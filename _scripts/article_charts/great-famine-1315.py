"""The charts of /articles/great-famine-1315.

Writes assets/data/article-charts/great-famine-1315.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/great-famine-1315.py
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

SLUG = "great-famine-1315"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BASE = ("1300", "1314")  # the fifteen years before the rain
BASE_TEXT = "average of 1300 to 1314 = 100"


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
            "Population (England)",
        ]
    )
    data.index = data.index.astype(str)
    data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]
    out = {}

    index = rebase(data)
    out["gf-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in England",
        "subtitle": f"Change on a year earlier, 1300 to 1330 and 1300 to 2016, and the price level as an index ({BASE_TEXT}), yearly",
        "note": [
            "The index follows a basket of what a household bought, most of it food and above all grain, so it moves with the harvest far more than a modern consumer price index does.",
            "The inflation series starts in 1210. Only 1225, with 49.7%, has a higher yearly rate than the 41.6% of 1316.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Inflation, 1300 to 1330", line("Consumer price inflation in England", data.loc["1300":"1330"], {"Consumer price inflation": "Consumer price inflation"}, "percent", 4, kind="bar")),
            tab("Inflation, 1300 to 2016", line("Consumer price inflation in England", data.loc["1300":"2016"], {"Consumer price inflation": "Consumer price inflation"}, "percent", 4)),
            tab("Price level", line("Consumer price index of England", index.loc["1300":"1330"], {"Consumer price index": "Consumer prices"}, "number", 1)),
        ],
    }

    out["gf-wages"] = {
        "type": "tabs",
        "title": "Real wages, pay and prices in England",
        "subtitle": f"Real consumption wage, and earnings per head next to consumer prices, all as an index ({BASE_TEXT}), yearly, 1300 to 1330",
        "note": [
            "The real consumption wage is the day wage of a labourer divided by the price of the basket. It assumes the labourer found paid work, which in a failed harvest is the first thing to go.",
            "The wage series starts in 1209 and ends in 2016. The 1316 value is the lowest of all those years, 34.8% below the average of 1300 to 1314.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real wage", line("Real consumption wages in England", index.loc["1300":"1330"], {"Real consumption wages": "Real consumption wage"}, "number", 1, area=True)),
            tab("Pay and prices", line("Earnings per head and consumer prices in England", index.loc["1300":"1330"], {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1)),
        ],
    }

    out["gf-output"] = line(
        "Real GDP and real GDP per head of England", index.loc["1300":"1330"],
        {"Real GDP of England at market prices": "Real GDP", "Real GDP per head": "Real GDP per head"}, "number", 1,
        subtitle=f"Index, {BASE_TEXT}, yearly, 1300 to 1330",
        note=[
            "Output is rebuilt from the records of manors, tithes and trade, sector by sector. Farming was the largest sector, so the yearly swings are mostly harvests.",
            "Real GDP per head divides output by a population that is itself interpolated between benchmark years, so its year-to-year moves follow output.",
        ],
        source=SOURCE)

    population = (data[["Population (England)"]] / 1000).loc["1290":"1348"]
    out["gf-population"] = line(
        "Population of England", population, {"Population (England)": "Population"}, "ratio", 2,
        subtitle="Millions of people, yearly, 1290 to 1348",
        note=[
            "The population is estimated for benchmark years and interpolated between them, which is why the fall between 1315 and 1325 is a straight slope. The deaths were concentrated in the famine years themselves.",
            "The estimates rest on manorial records of tenants and on the poll tax returns of 1377, worked backwards. Other reconstructions put the population before the famine higher.",
        ],
        source=SOURCE)

    cpi, wage, gdp = data["Consumer price index"], data["Real consumption wages"], data["Real GDP of England at market prices"]
    pairs = {"1314": 1314, "1798": 1798}
    names = {"1314": "From 1314", "1798": "From 1798"}
    xname = "Years from 1314 and from 1798"
    out["gf-then-now"] = {
        "type": "tabs",
        "title": "Two harvest failures in England: 1315 to 1316 and 1799 to 1800",
        "subtitle": "Consumer prices, the real consumption wage and real GDP with 1314 and 1798 set to 100, yearly, from two years before to five years after",
        "note": [
            "Year 0 is the last year before prices started to rise: 1314 for one line and 1798 for the other.",
            "Real GDP is that of England in both episodes, at market prices.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Consumer prices", line("Consumer prices from 1314 and from 1798", pd.DataFrame({k: years_around(cpi, y) for k, y in pairs.items()}), names, "number", 1, xname=xname)),
            tab("Real wage", line("Real consumption wage from 1314 and from 1798", pd.DataFrame({k: years_around(wage, y) for k, y in pairs.items()}), names, "number", 1, xname=xname)),
            tab("Real GDP", line("Real GDP from 1314 and from 1798", pd.DataFrame({k: years_around(gdp, y) for k, y in pairs.items()}), names, "number", 1, xname=xname)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
