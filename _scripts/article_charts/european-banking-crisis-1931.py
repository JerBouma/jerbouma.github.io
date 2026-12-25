"""The charts of /articles/european-banking-crisis-1931.

Writes assets/data/article-charts/european-banking-crisis-1931.json and nothing else.
The 1931 series come from the Finance Toolkit's Economics module (the Global Macro Database's
yearly series by country), which needs no key. The 2023 share prices come from
Toolkit.get_historical_data, which needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/european-banking-crisis-1931.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "european-banking-crisis-1931"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
THREE = {"Austria": "Austria", "Germany": "Germany", "United Kingdom": "United Kingdom"}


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
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(frame):
    frame = frame.copy()
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame.astype(float)


def rebase(frame, base):
    return frame / frame.loc[base] * 100


def charts() -> dict:
    economics = Economics(start_date="1920-01-01", end_date="2025-12-31")
    out = {}

    gdp = yearly(economics.get_gross_domestic_product(inflation_adjusted=True))
    exports = yearly(economics.get_exports())
    inflation = yearly(economics.get_inflation_rate(period="yearly"))
    unemployment = yearly(economics.get_unemployment_rate(period="yearly", gmdb_source=True))
    crisis = yearly(economics.get_banking_crisis())

    # 1. Exports of Austria, Germany and the UK, 1926 to 1936, 1929 = 100
    trade = rebase(exports[list(THREE)].loc[1926:1936], 1929)
    out["ebc-exports"] = {
        **line(
            "Exports of Austria, Germany and the United Kingdom",
            trade,
            {"Austria": "Austria", "Germany": "Germany", "United Kingdom": "United Kingdom"},
            "number",
            1,
            markers=markers(("1929", "Wall Street crash"), ("1931", "Creditanstalt fails")),
        ),
        "subtitle": "Yearly, 1926 to 1936, in each country's own currency, 1929 = 100",
        "note": [
            "Exports are in schillings, Reichsmarks and pounds at the prices of the day, so the fall includes the fall in export prices as well as in the amounts sold.",
        ],
        "source": GMD,
    }

    # 2. Number of countries where a banking crisis began, 1925 to 1938
    started = crisis.loc[1925:1938].fillna(0)
    counted = pd.DataFrame({"Countries": started.sum(axis=1)})
    europe = [
        "Austria", "Belgium", "Finland", "France", "Germany", "Greece", "Hungary", "Iceland", "Italy",
        "Netherlands", "Norway", "Poland", "Portugal", "Romania", "Spain", "Switzerland", "United Kingdom",
    ]
    in_europe = pd.DataFrame({"Countries": started[[c for c in europe if c in started.columns]].sum(axis=1)})
    out["ebc-crises"] = {
        "type": "tabs",
        "title": "Countries where a banking crisis began",
        "subtitle": "Number of countries per year, 1925 to 1938",
        "note": [
            "A country counts in the year the database dates the start of its banking crisis. The database dates the start of the German crisis to 1930, a year before the run of July 1931 that most histories describe, and the American one to 1930, the first of its waves of bank failures.",
            "The European tab counts the European countries in the database, the United Kingdom among them, which had no banking crisis in these years.",
        ],
        "source": GMD,
        "tabs": [
            tab("World", line("Countries where a banking crisis began", counted, {"Countries": "Countries"}, "number", 0, kind="bar", markers=markers(("1931", "Creditanstalt fails")))),
            tab("Europe", line("European countries where a banking crisis began", in_europe, {"Countries": "Countries"}, "number", 0, kind="bar", markers=markers(("1931", "Creditanstalt fails")))),
        ],
    }

    # 3. Inflation and unemployment in Germany and the UK, 1926 to 1938
    prices = inflation[["Austria", "Germany", "United Kingdom"]].loc[1926:1938]
    jobless = unemployment[["Germany", "United Kingdom"]].loc[1926:1938]
    out["ebc-germany"] = {
        "type": "tabs",
        "title": "Consumer prices and unemployment in Germany and the United Kingdom",
        "subtitle": "Yearly, 1926 to 1938",
        "note": [
            "Unemployment in the 1930s is an estimate made by economic historians, in different ways in each country, so compare the movement over the years more than the levels. Counts of the time, such as the share of trade union members out of work, were far higher in Germany.",
            "Inflation is the change in consumer prices from the year before, as a yearly average.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Consumer prices",
                line(
                    "Consumer price inflation",
                    prices,
                    THREE,
                    "percent",
                    kind="bar",
                    markers=markers(("1931", "Bank crisis"), ("1933", "Hitler in power")),
                ),
            ),
            tab(
                "Unemployment",
                line(
                    "Unemployment rate",
                    jobless,
                    {"Germany": "Germany", "United Kingdom": "United Kingdom"},
                    "percent",
                    markers=markers(("1931", "Bank crisis"), ("1933", "Hitler in power")),
                ),
            ),
        ],
    }

    # 4. Real GDP, 1925 to 1938 and 1929 to 2025, 1929 = 100
    output = rebase(gdp[list(THREE)].loc[1925:1938], 1929)
    long_run = rebase(gdp[list(THREE)].loc[1929:2025], 1929)
    out["ebc-output"] = {
        "type": "tabs",
        "title": "Real GDP of Austria, Germany and the United Kingdom",
        "subtitle": "Yearly, 1925 to 1938 and 1929 to 2025, 1929 = 100",
        "note": [
            "Real GDP before 1950 is a reconstruction by economic historians. Germany's series covers its borders of each time and is joined to the united country from 1991; the ratios between years carry the point.",
            "The long tab uses a log scale, so equal steps on the axis are equal rates of growth.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1925 to 1938",
                line(
                    "Real GDP",
                    output,
                    THREE,
                    "number",
                    1,
                    markers=markers(("1931", "Bank crisis"), ("1933", "Hitler in power")),
                ),
            ),
            tab(
                "1929 to 2025",
                line(
                    "Real GDP",
                    long_run,
                    THREE,
                    "number",
                    1,
                    log=True,
                    markers=markers(("1931", "Bank crisis"), ("1945", "End of the war")),
                ),
            ),
        ],
    }

    # 5. Then and now: Credit Suisse, UBS and bank shares in March 2023, 8 March 2023 = 100
    key = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]
    toolkit = Toolkit(["CS", "UBS", "EUFN", "KRE"], api_key=key, start_date="2023-03-01", end_date="2023-06-30", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Adj Close"]
    close.index = close.index.astype(str)
    close = close.loc["2023-03-01":"2023-06-30"]
    close = close / close.loc["2023-03-08"] * 100
    out["ebc-2023"] = {
        "type": "tabs",
        "title": "Shares of Credit Suisse, UBS and banks in Europe and the United States",
        "subtitle": "Daily, 1 March to 30 June 2023, closing price of 8 March 2023 = 100",
        "note": [
            "Prices of the shares listed in New York, adjusted for dividends. Credit Suisse stopped trading on 9 June 2023, when UBS took it over.",
            "European banks are an exchange-traded fund of European financial shares (EUFN), US regional banks the SPDR S&P Regional Banking ETF (KRE).",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            tab(
                "Credit Suisse and UBS",
                line(
                    "Credit Suisse and UBS",
                    close,
                    {"CS": "Credit Suisse", "UBS": "UBS"},
                    "number",
                    1,
                    markers=markers(("2023-03-10", "SVB closed"), ("2023-03-20", "UBS takeover")),
                ),
            ),
            tab(
                "Banks",
                line(
                    "European banks and US regional banks",
                    close,
                    {"EUFN": "European banks", "KRE": "US regional banks"},
                    "number",
                    1,
                    markers=markers(("2023-03-10", "SVB closed"), ("2023-03-20", "UBS takeover")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
