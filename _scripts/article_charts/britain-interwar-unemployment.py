"""The charts of /articles/britain-interwar-unemployment.

Writes assets/data/article-charts/britain-interwar-unemployment.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the Bank of England's
"A millennium of macroeconomic data for the UK" (v3.1) for exports, pay, prices and output,
and the yearly unemployment rate of the Global Macro Database, which follows the Bank of
England's series up to 2016 and runs on to 2025. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/britain-interwar-unemployment.py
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

SLUG = "britain-interwar-unemployment"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), from the Bank of England's millennium dataset before 2017"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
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

    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")
    unemployment = as_text(economics.get_unemployment_rate(countries=["United Kingdom"], gmdb_source=True))
    boe = as_text(
        economics.get_millennium_of_macroeconomic_data(
            series=["Export volumes", "Real consumption wages", "Earnings per head", "Consumer price index", "Real UK GDP at market prices, geographically"]
        )
    )
    gdp_column = [c for c in boe.columns if c.startswith("Real UK GDP at market prices")][0]

    # 1. Unemployment, 1900 to 1950 and 1900 to 2025
    names = {"United Kingdom": "Unemployment rate"}
    events = markers(("1921", "Slump"), ("1925", "Back on gold"), ("1931", "Off gold"), ("1939", "War"))
    out["iwu-unemployment"] = {
        "type": "tabs",
        "title": "Unemployment in the United Kingdom",
        "subtitle": "Share of the workforce out of work, yearly, 1900 to 1950 and 1900 to 2025",
        "note": [
            "This is the whole workforce, as rebuilt by Charles Feinstein for the years before 1948 from trade union returns and the unemployment insurance records. It averaged 5.3% from 1900 to 1913 and 9.9% from 1921 to 1938.",
            "The count published in the 1920s and 1930s covered only the workers in the unemployment insurance scheme, mostly manual workers in industry, where most jobs were lost. That rate was higher than the one shown here, because it left out the office, shop and public jobs that were safest.",
        ],
        "source": GMD,
        "tabs": [
            tab("1900 to 1950", line("Unemployment rate", unemployment.loc["1900":"1950"], names, "percent", area=True, markers=events)),
            tab("1900 to 2025", line("Unemployment rate", unemployment.loc["1900":"2025"], names, "percent", area=True, markers=events)),
        ],
    }

    # 2. Export volumes, 1913 = 100
    exports = boe[["Export volumes"]] / boe.loc["1913", "Export volumes"] * 100
    out["iwu-exports"] = {
        **line(
            "British export volumes",
            exports.loc["1900":"1938"],
            {"Export volumes": "Export volumes"},
            "number",
            1,
            area=True,
            markers=markers(("1914", "War"), ("1925", "Back on gold"), ("1931", "Off gold")),
        ),
        "subtitle": "Volume of goods and services sold abroad, yearly, 1900 to 1938, 1913 = 100",
        "note": [
            "Export volumes are exports at constant prices, so a fall is fewer goods sold abroad and not lower prices. 1913, the last full year before the First World War, is set to 100.",
        ],
        "source": BOE,
    }

    # 3. Real wages, earnings and prices, 1913 = 100
    pay = boe[["Real consumption wages", "Earnings per head", "Consumer price index"]]
    pay = pay / pay.loc["1913"] * 100
    yearly = markers(("1921", "Slump"), ("1929", "Wall Street crash"), ("1931", "Off gold"))
    out["iwu-wages"] = {
        "type": "tabs",
        "title": "Pay and prices in the United Kingdom",
        "subtitle": "Yearly, 1913 to 1938, 1913 = 100",
        "note": [
            "Real consumption wages are average weekly wages divided by consumer prices: what a week's pay bought. Earnings per head are average yearly earnings in money, before prices are taken into account.",
            "These are averages for the people in work. They say nothing about the income of a family whose earner had lost his job.",
        ],
        "source": BOE,
        "tabs": [
            tab("Real wages", line("Real wages", pay.loc["1913":"1938"], {"Real consumption wages": "Real wages"}, "number", 1, area=True, markers=yearly)),
            tab(
                "Pay and prices",
                line("Pay and prices", pay.loc["1913":"1938"], {"Earnings per head": "Earnings in money", "Consumer price index": "Consumer prices"}, "number", 1, markers=yearly),
            ),
        ],
    }

    # 4. Real GDP, 1929 = 100, next to unemployment
    gdp = boe[[gdp_column]] / boe.loc["1929", gdp_column] * 100
    recovery = markers(("1931", "Off gold"), ("1932", "Bank Rate 2%"), ("1936", "Jarrow March"))
    out["iwu-gdp"] = {
        "type": "tabs",
        "title": "Output and unemployment in the United Kingdom",
        "subtitle": "Yearly, 1924 to 1938, real GDP with 1929 = 100",
        "note": [
            "Real GDP is total output at constant prices, for the borders of the United Kingdom after 1922. 1929, the last year before the slump, is set to 100.",
        ],
        "source": f"{BOE}; {GMD}",
        "tabs": [
            tab("Real GDP", line("Real GDP", gdp.loc["1924":"1938"], {gdp_column: "Real GDP"}, "number", 1, area=True, markers=recovery)),
            tab("Unemployment", line("Unemployment rate", unemployment.loc["1924":"1938"], names, "percent", area=True, markers=recovery)),
        ],
    }

    # 5. Then and Now: years from 1920 and from 1979
    years = range(19)
    side = pd.DataFrame(
        {
            "1920": unemployment.loc["1920":"1938", "United Kingdom"].values,
            "1979": unemployment.loc["1979":"1997", "United Kingdom"].values,
        },
        index=[str(y) for y in years],
    )
    out["iwu-then"] = {
        **line("Unemployment after 1920 and after 1979", side, {"1920": "From 1920", "1979": "From 1979"}, "percent"),
        "subtitle": "Share of the workforce out of work, by years from 1920 (1920 to 1938) and from 1979 (1979 to 1997)",
        "note": [
            "Year 0 is 1920 for the first line and 1979 for the second. Both are rates for the whole workforce, but they are counted in different ways: the interwar rate is a reconstruction from union and insurance records, the later one comes from surveys of households.",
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
