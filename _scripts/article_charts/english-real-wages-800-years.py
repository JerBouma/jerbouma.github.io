"""The charts of /articles/english-real-wages-800-years.

Writes assets/data/article-charts/english-real-wages-800-years.json and nothing else.
No key needed: every series comes from the Finance Toolkit, the earnings after 2016 through
its loader of Office for National Statistics series.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/english-real-wages-800-years.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics
from financetoolkit.economics.sources import ons_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "english-real-wages-800-years"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BASE = ("1209", "1299")  # the thirteenth century, as far as the data goes back
BASE_TEXT = "average of 1209 to 1299 = 100"
OUTPUT_BASE = ("1270", "1299")  # real GDP starts in 1270
END = "2025"  # the latest complete year of the longer real wage series
# average weekly earnings of Great Britain, total pay, seasonally adjusted (KAB9)
EARNINGS = "employmentandlabourmarket/peopleinwork/earningsandworkinghours/timeseries/kab9/lms"
CENTURIES = {
    "1209 to 1299": ("1209", "1299"),
    "1300 to 1399": ("1300", "1399"),
    "1400 to 1499": ("1400", "1499"),
    "1500 to 1599": ("1500", "1599"),
    "1600 to 1699": ("1600", "1699"),
    "1700 to 1799": ("1700", "1799"),
    "1800 to 1899": ("1800", "1899"),
    "1900 to 1999": ("1900", "1999"),
    "2000 to 2016": ("2000", "2016"),
}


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


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[
            "Real consumption wages",
            "Earnings per head",
            "Consumer price index",
            "Average weekly hours worked",
            "Real GDP of England at market prices",
            "Population (England)",
        ]
    )
    data.index = data.index.astype(str)
    data = data[[column for column in data.columns if "growth rate" not in column]]
    data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]
    return data.loc["1209":"2016"]


def longer_wage(data) -> pd.Series:
    """The real wage from 2000 to END, 2007 = 100: the dataset to 2016, then pay over prices."""
    earnings = ons_model.collect_ons_series(EARNINGS, "UK average weekly earnings")["United Kingdom"]
    months = earnings.groupby(earnings.index.year).count()
    assert months.loc[int(END)] == 12
    earnings = earnings.groupby(earnings.index.year).mean()
    earnings.index = earnings.index.astype(str)
    prices = Economics(start_date="1998-01-01").get_consumer_price_index(countries="United Kingdom", period="yearly")
    prices = prices["United Kingdom"]
    prices.index = prices.index.astype(str)
    ratio = earnings / prices
    wage = data["Real consumption wages"].loc["2000":"2016"]
    after = wage.loc["2016"] * ratio.loc["2017":END] / ratio.loc["2016"]
    wage = pd.concat([wage, after])
    return wage / wage.loc["2007"] * 100


def charts() -> dict:
    data = millennium()
    out = {}

    index = data[["Real consumption wages", "Earnings per head", "Consumer price index"]]
    index = index / index.loc[BASE[0] : BASE[1]].mean() * 100
    centuries = pd.DataFrame(
        {"wage": {label: index["Real consumption wages"].loc[start:end].mean() for label, (start, end) in CENTURIES.items()}}
    )
    out["ew-wage"] = {
        "type": "tabs",
        "title": "Real consumption wages in England",
        "subtitle": f"What the pay of a worker bought, as an index ({BASE_TEXT}): yearly from 1209 to 2016 on a logarithmic scale, yearly from 1209 to 1850, and the average of each century",
        "note": [
            "The real consumption wage is earnings per head divided by the consumer price index. Before the middle of the nineteenth century the earnings are day wages, so the series shows what a day of work bought. It doesn't say what a household earned in a year.",
            "Single years move with the harvest: 1316, in the Great Famine, is the lowest of the series at 50. That is why the text compares averages of ten years or a century.",
            "The last bar covers 2000 to 2016, where the data ends.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1209 to 2016", line("Real consumption wages in England", index, {"Real consumption wages": "Real consumption wage"}, "number", 1, log=True, min=40, max=2500)),
            tab("1209 to 1850", line("Real consumption wages in England", index.loc[:"1850"], {"Real consumption wages": "Real consumption wage"}, "number", 1, area=True)),
            tab("Per century", line("Real consumption wages in England per century", centuries, {"wage": "Average real consumption wage"}, "number", 1, kind="bar")),
        ],
    }

    later = data[["Earnings per head", "Consumer price index"]].loc["1800":]
    later = later / later.loc["1800":"1809"].mean() * 100
    out["ew-pay-prices"] = {
        "type": "tabs",
        "title": "Earnings per head and consumer prices in England",
        "subtitle": f"Index on a logarithmic scale, yearly: 1209 to 1809 ({BASE_TEXT}) and 1800 to 2016 (average of 1800 to 1809 = 100)",
        "note": [
            "The real consumption wage of the first chart is the first line divided by the second.",
            "The years 1800 to 1809 fall in the wars with France, when prices were high. From the average of 1820 to 1829 to that of 2007 to 2016, earnings rose 936 times and prices 75 times.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1209 to 1809", line(
                "Earnings per head and consumer prices in England", index.loc[:"1809"],
                {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1, log=True, min=40, max=3000)),
            tab("1800 to 2016", line(
                "Earnings per head and consumer prices in the United Kingdom", later,
                {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1, log=True, min=40, max=200000)),
        ],
    }

    hours = data[["Average weekly hours worked"]].loc["1260":]
    out["ew-hours"] = line(
        "Average weekly hours worked in England", hours, {"Average weekly hours worked": "Hours a week"}, "number", 1, area=True,
        subtitle="Hours of work a week per worker, averaged over the year, yearly, 1260 to 2016",
        note=[
            "There are no surveys of working hours for most of this period, so the early part of the series is a reconstruction. It moves smoothly between a small number of estimates and stays at 47.9 hours from 1600 to 1649.",
            "It is an average over the whole year, so a low number can stand for fewer working days as well as for shorter days.",
        ],
        source=SOURCE)

    output = data[["Real GDP per head", "Real consumption wages"]].loc["1270":]
    output = output / output.loc[OUTPUT_BASE[0] : OUTPUT_BASE[1]].mean() * 100
    out["ew-output"] = {
        "type": "tabs",
        "title": "Real GDP per head and real consumption wages in England",
        "subtitle": "Index, average of 1270 to 1299 = 100, yearly: 1270 to 1850, and 1270 to 2016 on a logarithmic scale",
        "note": [
            "Real GDP per head is the real GDP of England at market prices divided by the population of England, both from the same dataset. Before 1700 output is rebuilt per sector from manorial, tithe, trade and probate records.",
            "The population is estimated for benchmark years and interpolated between them before parish registers start in 1541.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1270 to 1850", line(
                "Real GDP per head and real consumption wages in England", output.loc[:"1850"],
                {"Real GDP per head": "Real GDP per head", "Real consumption wages": "Real consumption wage"}, "number", 1)),
            tab("1270 to 2016", line(
                "Real GDP per head and real consumption wages in England", output,
                {"Real GDP per head": "Real GDP per head", "Real consumption wages": "Real consumption wage"}, "number", 1, log=True, min=40, max=5000)),
        ],
    }

    recent = data[["Earnings per head", "Consumer price index", "Real consumption wages", "Real GDP per head"]]
    recent = (recent / recent.loc["2007"] * 100).loc["2000":"2016"]
    out["ew-then-now"] = {
        "type": "tabs",
        "title": "Pay, prices, the real wage and output per head in the United Kingdom",
        "subtitle": "Index, 2007 = 100, yearly: earnings per head and consumer prices, and the real consumption wage next to real GDP per head, 2000 to 2016, and in the third tab the real consumption wage to 2025",
        "note": [
            "2007 is the highest year of the real consumption wage in the dataset, which ends in 2016.",
            "Real GDP per head is that of England in the dataset, as in the chart before.",
            "The third tab carries the real wage on after 2016 with the change in average weekly earnings of Great Britain (Office for National Statistics) divided by the consumer price index of the United Kingdom. From 2000 to 2016 that ratio stays within 0.4 index points of the dataset.",
        ],
        "source": f"{SOURCE}; Office for National Statistics and Global Macro Database for the years after 2016",
        "tabs": [
            tab("Pay and prices", line(
                "Earnings per head and consumer prices in the United Kingdom", recent,
                {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"}, "number", 1)),
            tab("Real wage and output", line(
                "Real consumption wages and real GDP per head", recent,
                {"Real consumption wages": "Real consumption wage", "Real GDP per head": "Real GDP per head"}, "number", 1)),
            tab("2000 to 2025", line(
                "Real consumption wages in the United Kingdom, 2000 to 2025", longer_wage(data).to_frame("wage"),
                {"wage": "Real consumption wage"}, "number", 1)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
