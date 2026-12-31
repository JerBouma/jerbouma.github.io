"""The charts of /articles/germany-unemployment-1930s.

Writes assets/data/article-charts/germany-unemployment-1930s.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the yearly unemployment rate,
real GDP, consumer price inflation, fixed investment and exports of the Global Macro Database,
and the monthly unemployment rate from Eurostat for December 2025. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/germany-unemployment-1930s.py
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

SLUG = "germany-unemployment-1930s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1913-01-01", end_date="2025-12-31")
    countries = ["Germany", "United States", "United Kingdom"]
    unemployment = as_text(economics.get_unemployment_rate(countries=countries, gmdb_source=True))
    gdp = as_text(economics.get_gross_domestic_product(countries=["Germany"], inflation_adjusted=True, gmdb_source=True))
    inflation = as_text(economics.get_inflation_rate(countries=["Germany"], period="yearly"))
    investment = as_text(economics.get_fixed_investment_to_gdp_ratio(countries=["Germany"]))
    exports = as_text(economics.get_exports_to_gdp_ratio(countries=["Germany"]))

    # 1. Unemployment, 1925 to 1938 and 1925 to 2025
    names = {"Germany": "Unemployment rate"}
    events = markers(("1929", "Wall Street crash"), ("1931", "Bank crisis"), ("1933", "Hitler chancellor"))
    out["gu3-unemployment"] = {
        "type": "tabs",
        "title": "Unemployment in Germany",
        "subtitle": "Share of the workforce out of work, yearly, 1925 to 1938 and 1925 to 2025",
        "note": [
            "This is the source's estimate of the share of the workforce out of work. The counts of the time were higher: about six million people were registered as unemployed in early 1932, a much larger share of the people who worked for a wage.",
            "The war years 1940 to 1945 are missing in the source. The rate of December 2025 in the text is Eurostat's seasonally adjusted monthly rate.",
        ],
        "source": GMD,
        "tabs": [
            tab("1925 to 1938", line("Unemployment rate", unemployment.loc["1925":"1938"], names, "percent", area=True, markers=events)),
            tab(
                "1925 to 2025",
                line("Unemployment rate", unemployment.loc["1925":"2025"], names, "percent", area=True, markers=markers(("1933", "Hitler chancellor"))),
            ),
        ],
    }

    # 2. Real GDP and consumer prices, 1929 = 100
    output = gdp[["Germany"]] / gdp.loc["1929", "Germany"] * 100
    prices = (1 + inflation[["Germany"]].loc["1925":"1938"]).cumprod()
    prices = prices / prices.loc["1929"] * 100
    slump = markers(("1930", "Brüning chancellor"), ("1931", "Bank crisis"), ("1933", "Hitler chancellor"))
    out["gu3-output"] = {
        "type": "tabs",
        "title": "Output and prices in Germany",
        "subtitle": "Yearly, 1925 to 1938, 1929 = 100",
        "note": [
            "Real GDP is total output at constant prices. Consumer prices are built from the yearly inflation rate in the source: each year is the year before times one plus that year's inflation. Both are set to 100 in 1929, the year of the Wall Street crash; German output had already stopped growing in 1928.",
            "Germany annexed Austria in March 1938, so I read the recovery up to 1937, where a change of borders cannot play a part.",
        ],
        "source": GMD,
        "tabs": [
            tab("Real GDP", line("Real GDP", output.loc["1925":"1938"], {"Germany": "Real GDP"}, "number", 1, area=True, markers=slump)),
            tab("Consumer prices", line("Consumer prices", prices, {"Germany": "Consumer prices"}, "number", 1, area=True, markers=slump)),
        ],
    }

    # 3. Unemployment in Germany and the United Kingdom, 1929 to 1938
    out["gu3-compare"] = {
        **line(
            "Unemployment in Germany and the United Kingdom",
            unemployment.loc["1929":"1938"],
            {"Germany": "Germany", "United Kingdom": "United Kingdom"},
            "percent",
            markers=markers(("1933", "Hitler chancellor"), ("1935", "Conscription")),
        ),
        "subtitle": "Share of the workforce out of work, yearly, 1929 to 1938",
        "note": [
            "Each country's rate is built from its own records, so a gap of a point or two between them says little. From 1935 the German rate is also lowered by the young men taken into the army and the labour service, who no longer counted as unemployed.",
        ],
        "source": GMD,
    }

    # 4. Fixed investment and exports as a share of GDP, 1925 to 1938
    shares = pd.concat([investment["Germany"].rename("Investment"), exports["Germany"].rename("Exports")], axis=1)
    out["gu3-spending"] = {
        **line(
            "Investment and exports in Germany",
            shares.loc["1925":"1938"],
            {"Investment": "Fixed investment", "Exports": "Exports"},
            "percent",
            markers=markers(("1933", "Work programmes"), ("1935", "Conscription")),
        ),
        "subtitle": "Share of GDP, yearly, 1925 to 1938",
        "note": [
            "Fixed investment is spending on buildings, roads, machines and equipment, by firms and by the state. Exports are goods and services sold abroad.",
        ],
        "source": GMD,
    }

    # 5. Then and Now: Germany from 1932 and the United States from 1939, seven years each
    side = pd.DataFrame(
        {
            "Germany": unemployment.loc["1932":"1938", "Germany"].values,
            "United States": unemployment.loc["1939":"1945", "United States"].values,
        },
        index=[str(y) for y in range(7)],
    )
    out["gu3-then"] = {
        **line(
            "Unemployment in Germany from 1932 and in the United States from 1939",
            side,
            {"Germany": "Germany from 1932", "United States": "United States from 1939"},
            "percent",
        ),
        "subtitle": "Share of the workforce out of work, yearly, by years from 1932 (1932 to 1938) and from 1939 (1939 to 1945)",
        "note": [
            "Year 0 is 1932 for Germany and 1939 for the United States. In this US series the people on the emergency work programmes of the New Deal count as unemployed, which puts the American rate of 1939 several points above a count that treats them as employed (Darby, 1976).",
        ],
        "source": GMD,
    }

    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
