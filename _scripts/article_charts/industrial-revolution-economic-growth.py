"""The charts of /articles/industrial-revolution-economic-growth.

Writes assets/data/article-charts/industrial-revolution-economic-growth.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/industrial-revolution-economic-growth.py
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

SLUG = "industrial-revolution-economic-growth"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
SOURCE_GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
END = "2025"  # the latest complete year of the longer real GDP per head series
GDP = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
BASE_TEXT = "average of 1760 to 1769 = 100"
PERIODS = [(1700, 1760), (1760, 1800), (1800, 1830), (1830, 1860), (1860, 1890)]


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


def decade(series, year: int) -> float:
    """The average of the ten years that start in year."""
    return series.loc[str(year) : str(year + 9)].mean()


def growth(series, start: int, end: int) -> float:
    """The yearly growth rate from the decade that starts in start to the one that starts in end."""
    return (decade(series, end) / decade(series, start)) ** (1 / (end - start)) - 1


def label(start: int, end: int) -> str:
    return f"{start}s to {end}s"


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[
            "Real UK GDP at market prices, geographically-consistent",
            "Real GDP of England at market prices",
            "Population (GB+NI)",
            "Population (England)",
            "Employment",
            "Average weekly hours worked",
            "Capital Services",
            "TFP growth",
            "Labour productivity",
            "Export volumes",
        ]
    )
    data.index = data.index.astype(str)
    data = data.rename(columns={GDP: "Real GDP", "Capital Services, whole economy": "Capital services"})
    data["Real GDP per head"] = data["Real GDP"] / data["Population (GB+NI)"]
    data["Real GDP per head (England)"] = data["Real GDP of England at market prices"] / data["Population (England)"]
    data["Hours worked"] = data["Employment"] * data["Average weekly hours worked"]
    data["Output per hour"] = data["Real GDP"] / data["Hours worked"]
    # total factor productivity as a level: 1760 = 1, then each year's published growth
    data["Total factor productivity"] = (1 + data["TFP growth"].loc["1761":]).cumprod()
    data.loc["1760", "Total factor productivity"] = 1.0
    return data


def to_2025(data: pd.DataFrame) -> pd.DataFrame:
    """Population and real GDP per head of the UK from 1700 to 2025: the Bank of England's series up to 2016,
    carried forward with the yearly change of the Global Macro Database's series for 2017 to 2025."""
    economics = Economics(start_date="2000-01-01", end_date=f"{END}-12-31")
    per_head = economics.get_real_gross_domestic_product_per_capita(countries="United Kingdom")["United Kingdom"]
    population = economics.get_population_statistics(countries="United Kingdom")["United Kingdom"]
    per_head.index = per_head.index.astype(str)
    population.index = population.index.astype(str)
    frame = data[["Population (GB+NI)", "Real GDP per head"]].loc["1700":"2016"].copy()
    later = pd.DataFrame(
        {
            "Population (GB+NI)": frame.loc["2016", "Population (GB+NI)"] * population.loc["2017":END] / population.loc["2016"],
            "Real GDP per head": frame.loc["2016", "Real GDP per head"] * per_head.loc["2017":END] / per_head.loc["2016"],
        }
    )
    frame = pd.concat([frame, later])
    return frame / frame.loc["1760":"1769"].mean() * 100


def charts() -> dict:
    data = millennium()
    out = {}

    def index(columns, start, end, base):
        frame = data[columns].loc[str(start) : str(end)]
        return frame / data[columns].loc[str(base) : str(base + 9)].mean() * 100

    # 1. output
    per_period = pd.DataFrame(
        {
            "Real GDP": {label(a, b): growth(data["Real GDP"], a, b) for a, b in PERIODS},
            "Real GDP per head": {label(a, b): growth(data["Real GDP per head"], a, b) for a, b in PERIODS},
        }
    )
    out["ir-output"] = {
        "type": "tabs",
        "title": "Real GDP of the United Kingdom",
        "subtitle": f"Yearly, 1700 to 1900, as an index on a logarithmic scale ({BASE_TEXT}), and the growth a year between ten-year averages, in total and per head",
        "note": [
            "Real GDP at market prices for Great Britain and Northern Ireland, the borders of the United Kingdom after 1922, so that Ireland's famine and partition do not move the series.",
            "Single years move with the harvest and with wars: output fell 15.3% in 1706 and rose in the years after. The growth rates therefore compare the average of ten years with the average of ten years, for example 1760 to 1769 with 1860 to 1869.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1700 to 1900", line("Real GDP of the United Kingdom", index(["Real GDP"], 1700, 1900, 1760), {"Real GDP": "Real GDP"}, "number", 1, log=True, min=50, max=2000)),
            tab("Growth per period", line(
                "Growth a year of real GDP and real GDP per head", per_period,
                {"Real GDP": "Real GDP", "Real GDP per head": "Real GDP per head"}, "percent", 4, kind="bar", cards=False)),
        ],
    }

    # 2. population and output per head
    england = data[["Population (England)", "Real GDP per head (England)"]].loc["1500":"1700"]
    england = england / england.loc["1500":"1509"].mean() * 100
    out["ir-per-head"] = {
        "type": "tabs",
        "title": "Population and real GDP per head",
        "subtitle": f"Index, yearly: the United Kingdom from 1700 to 1900 ({BASE_TEXT}), England from 1500 to 1700 (average of 1500 to 1509 = 100) and, in the third tab, the United Kingdom from 1700 to 2025 on a logarithmic scale",
        "note": [
            "Real GDP per head is real GDP divided by the population, both from the same dataset: Great Britain and Northern Ireland on the first tab, England on the second.",
            "Before the first census of 1801 the population is an estimate from parish registers, and before 1541 it is interpolated between benchmark years.",
            "The Bank of England's dataset ends in 2016. In the third tab the years from 2017 to 2025 carry its series forward with the yearly change in the Global Macro Database's real GDP per head and population of the United Kingdom, which grew at about the same pace from 2010 to 2016.",
            "In people, the population of Great Britain and Northern Ireland went from 8.3 million in the 1760s to 25.6 million in the 1860s and about 70 million in 2025, and that of England from 2.2 million in the 1500s to 5.3 million in the 1650s.",
        ],
        "source": f"{SOURCE}; Global Macro Database for the years after 2016",
        "tabs": [
            tab("United Kingdom, 1700 to 1900", line(
                "Population and real GDP per head of the United Kingdom", index(["Population (GB+NI)", "Real GDP per head"], 1700, 1900, 1760),
                {"Population (GB+NI)": "Population", "Real GDP per head": "Real GDP per head"}, "number", 1)),
            tab("England, 1500 to 1700", line(
                "Population and real GDP per head of England", england,
                {"Population (England)": "Population", "Real GDP per head (England)": "Real GDP per head"}, "number", 1)),
            tab("United Kingdom, 1700 to 2025", line(
                "Population and real GDP per head of the United Kingdom, 1700 to 2025", to_2025(data),
                {"Population (GB+NI)": "Population", "Real GDP per head": "Real GDP per head"}, "number", 1, log=True, min=50, max=2000)),
        ],
    }

    # 3. hours, capital and productivity
    sources = pd.DataFrame(
        {
            column: {label(a, b): growth(data[column], a, b) for a, b in PERIODS[1:]}
            for column in ["Hours worked", "Capital services", "Total factor productivity"]
        }
    )
    out["ir-productivity"] = {
        "type": "tabs",
        "title": "Hours worked and output per hour in the United Kingdom",
        "subtitle": f"Yearly, 1760 to 1900, as an index ({BASE_TEXT}), and the growth a year of hours worked, capital services and total factor productivity between ten-year averages",
        "note": [
            "Hours worked is employment times the average weekly hours worked, and output per hour is real GDP divided by it. Employment and capital services start in 1760 in the dataset.",
            "The weekly hours before the nineteenth century are a reconstruction that moves between a small number of estimates, so output per hour before 1800 says more about the direction than about single years.",
            "Between the 1760s and the 1800s employment rose 32% and the average working week went from 52.8 to 66.4 hours, so hours worked rose 66% while output per hour fell 1.9%.",
            "Total factor productivity is the growth in output that the growth in labour and capital does not explain. I turned the dataset's yearly growth rate into a level with 1760 at 1 and compared ten-year averages of it.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Hours and output per hour", line(
                "Hours worked and output per hour in the United Kingdom", index(["Hours worked", "Output per hour"], 1760, 1900, 1760),
                {"Hours worked": "Hours worked", "Output per hour": "Output per hour"}, "number", 1)),
            tab("Sources of growth", line(
                "Growth a year of hours worked, capital services and total factor productivity", sources,
                {"Hours worked": "Hours worked", "Capital services": "Capital services", "Total factor productivity": "Total factor productivity"},
                "percent", 4, kind="bar", cards=False)),
        ],
    }

    # 4. exports
    out["ir-exports"] = line(
        "Export volumes and real GDP of the United Kingdom", index(["Export volumes", "Real GDP"], 1700, 1900, 1760),
        {"Export volumes": "Export volumes", "Real GDP": "Real GDP"}, "number", 1, log=True, min=20, max=10000,
        subtitle=f"Index on a logarithmic scale, yearly, 1700 to 1900 ({BASE_TEXT})",
        note=[
            "Export volumes are the value of exports with the change in prices taken out, so the line follows the quantity of goods sold abroad.",
            "The early part of the series comes from customs records, which valued goods at fixed official prices. Wars interrupt it more than once, and exports fell 22.0% in 1811.",
        ],
        source=SOURCE)

    # 5. then and now
    modern = data[["Labour productivity", "Total factor productivity"]].loc["1950":"2007"]
    modern = modern / modern.loc["1973"] * 100
    spans = [(1950, 1973), (1973, 1995), (1995, 2007)]
    per_span = pd.DataFrame(
        {
            column: {
                f"{a} to {b}": (data[column].loc[str(b)] / data[column].loc[str(a)]) ** (1 / (b - a)) - 1
                for a, b in spans
            }
            for column in ["Labour productivity", "Total factor productivity"]
        }
    )
    out["ir-then-now"] = {
        "type": "tabs",
        "title": "Output per hour and total factor productivity in the United Kingdom",
        "subtitle": "Yearly, 1950 to 2007, as an index on a logarithmic scale (1973 = 100), and the growth a year from 1950 to 1973, 1973 to 1995 and 1995 to 2007",
        "note": [
            "Output per hour is the dataset's own labour productivity series, real GDP per hour worked, which starts in 1856. Total factor productivity is its yearly growth rate turned into a level.",
            "These growth rates run from year to year (1950, 1973, 1995 and 2007), because yearly output moves far less after 1950 than in the eighteenth century.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1950 to 2007", line(
                "Output per hour and total factor productivity in the United Kingdom", modern,
                {"Labour productivity": "Output per hour", "Total factor productivity": "Total factor productivity"}, "number", 1, log=True, min=40, max=200)),
            tab("Growth per period", line(
                "Growth a year of output per hour and total factor productivity", per_span,
                {"Labour productivity": "Output per hour", "Total factor productivity": "Total factor productivity"}, "percent", 4, kind="bar", cards=False)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
