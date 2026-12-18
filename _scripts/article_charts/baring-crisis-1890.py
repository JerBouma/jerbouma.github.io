"""The charts of /articles/baring-crisis-1890.

Writes assets/data/article-charts/baring-crisis-1890.json and nothing else.
The index prices of 1995 need FINANCIAL_MODELING_PREP_KEY in the environment; every other
series comes from the Finance Toolkit's Economics module without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/baring-crisis-1890.py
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

SLUG = "baring-crisis-1890"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1800-01-01", end_date="2016-12-31")
    out = {}

    # Britain: the yearly headline series of the Bank of England's dataset
    millennium = years(economics.get_millennium_of_macroeconomic_data())
    britain = pd.DataFrame(
        {
            "Current account": millennium["Current account (as a % of nominal GDP)"],
            "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
            "Consols": millennium["Consols / long-term government bond yields"],
            "Corporate bonds": millennium["Corporate bond yields"],
            "Share prices": millennium["Share prices"] / millennium["Share prices"].loc["1890"] * 100,
            "Monetary base": millennium["Monetary base"],
        }
    )

    # Argentina: trade, public debt and output from the Global Macro Database
    argentina = pd.DataFrame(
        {
            "Imports": years(economics.get_imports_to_gdp_ratio())["Argentina"],
            "Exports": years(economics.get_exports_to_gdp_ratio())["Argentina"],
            "Debt to GDP": years(economics.get_government_debt_to_gdp_ratio())["Argentina"],
            "Output per person": years(economics.get_real_gross_domestic_product_per_capita())["Argentina"],
        }
    )
    argentina["Output per person"] = argentina["Output per person"] / argentina["Output per person"].loc["1889"] * 100

    out["bar-boom"] = {
        "type": "tabs",
        "title": "British lending abroad and Argentina's trade",
        "subtitle": "Current account surplus of the United Kingdom as a share of GDP, yearly, 1870 to 1900; imports and exports of Argentina as a share of GDP, yearly, 1880 to 1900",
        "note": [
            "A current account surplus is what a country earns abroad above what it spends there. Before 1914 Britain invested nearly all of it abroad again, so the surplus is a measure of how much it lent to other countries in a year.",
            "Argentina's GDP in the 19th century is a reconstruction, and trade was recorded in gold pesos while the economy ran on paper pesos. Read the shares for their direction and for the gap between imports and exports and not to the percentage point. The export share of 1891 is high because the paper peso had lost most of its value against gold.",
        ],
        "source": BOE + "; " + GMD,
        "tabs": [
            tab("British lending", line("Current account surplus of the United Kingdom as a share of GDP", britain.loc["1870":"1900"], {"Current account": "Current account surplus"}, "percent", kind="bar")),
            tab("Argentina's trade", line("Imports and exports of Argentina as a share of GDP", argentina.loc["1880":"1900"], {"Imports": "Imports", "Exports": "Exports"}, "percent")),
        ],
    }

    out["bar-argentina"] = {
        "type": "tabs",
        "title": "Argentina's public debt and output per person",
        "subtitle": "Government debt as a share of GDP, yearly, 1880 to 1905; real GDP per person, yearly, 1880 to 1900, 1889 = 100",
        "note": [
            "Most of the debt was owed in pounds or gold, and GDP is measured in paper pesos. When the paper peso fell against gold from 1889, the same debt became larger against the economy, which explains most of the rise to 1891.",
            "Both series are reconstructions that the database combines from several historical sources. The jump of the debt ratio in 1888 is in part a change of source.",
        ],
        "source": GMD,
        "tabs": [
            tab("Debt to GDP", line("Government debt of Argentina as a share of GDP", argentina.loc["1880":"1905"], {"Debt to GDP": "Debt to GDP"}, "percent", area=True)),
            tab("Output per person", line("Real GDP per person in Argentina", argentina.loc["1880":"1900"], {"Output per person": "Real GDP per person"}, "number", 1)),
        ],
    }

    city = britain.loc["1880":"1896"]
    out["bar-city"] = {
        "type": "tabs",
        "title": "London's rates, yields and share prices",
        "subtitle": "United Kingdom, yearly, 1880 to 1896: the average of Bank Rate over the year, the yields on consols and on corporate bonds, share prices with 1890 = 100, and the monetary base in millions of pounds",
        "note": [
            "These are yearly figures, so they show how much of the year 1890 and the years after it the crisis took and not the days of November. Bank Rate stood at 6% from 7 November to 4 December 1890, and its average over the year was 4.52%.",
            "Consols are British government bonds without a maturity date. The share price index is the dataset's yearly index of share prices in London, which joins several historical indices.",
            "The monetary base is the notes and coin in circulation together with the deposits of banks at the Bank of England.",
        ],
        "source": BOE,
        "tabs": [
            tab("Share prices", line("Share prices in the United Kingdom", city, {"Share prices": "Share prices"}, "number", 1)),
            tab("Bank Rate", line("Bank Rate, average over the year", city, {"Bank Rate": "Bank Rate"}, "percent", kind="bar")),
            tab("Bond yields", line("Yields on consols and on corporate bonds", city, {"Corporate bonds": "Corporate bonds", "Consols": "Consols"}, "percent")),
            tab("Monetary base", line("Monetary base of the United Kingdom in millions of pounds", city, {"Monetary base": "Monetary base"}, "number", 1, kind="bar")),
        ],
    }

    crises = years(economics.get_sovereign_debt_crisis()).loc["1800":"2014", ["Argentina"]]
    crises["Count"] = crises["Argentina"].cumsum()
    out["bar-defaults"] = {
        "type": "line",
        "title": "Argentina's sovereign debt crises",
        "subtitle": "Running count of the sovereign debt crises that started in Argentina, yearly, 1800 to 2014",
        "note": [
            "The database marks the first year of a sovereign debt crisis and not how long it lasts. It takes the dates from Laeven and Valencia from 1970 and from Reinhart and Rogoff before that. Each step in the line is a year in which a crisis started: 1828, 1890, 1951, 1956, 1965, 1982, 1989, 1993, 2001, 2005 and 2014.",
            "Authors date these events differently. Reinhart and Rogoff put the first default in 1827, and some of the later years in the database are restructurings of a default that was already running and not a new one.",
        ],
        "source": GMD,
        "x": list(crises.index),
        "series": [{"name": "Debt crises since 1800", "data": [int(v) for v in crises["Count"]], "area": True}],
        "format": "amount",
    }

    # 1995: the FTSE 100 and the Nikkei 225 around the collapse of Barings, and up to 2025.
    # One request per index and per window: a single request over 31 years cuts the first year.
    api_key = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    columns = {}
    for ticker in ("^FTSE", "^N225"):
        parts = []
        for start, end in (("1995-01-04", "2009-12-31"), ("2010-01-01", "2025-12-31")):
            toolkit = Toolkit([ticker], api_key=api_key, start_date=start, end_date=end, benchmark_ticker=None)
            part = toolkit.get_historical_data()["Close"].squeeze().astype(float)
            part.index = part.index.astype(str)
            parts.append(part.loc[start:end])
        series = pd.concat(parts)
        columns[ticker] = series[~series.index.duplicated()]
    close = pd.DataFrame(columns).sort_index()
    indexed = close.ffill() / close.loc["1995-02-24"] * 100
    first_half = indexed.loc["1995-01-04":"1995-06-30"]
    monthly = indexed.copy()
    monthly.index = pd.to_datetime(monthly.index)
    monthly = monthly.resample("ME").last()
    monthly.index = monthly.index.strftime("%Y-%m")
    out["bar-1995"] = {
        "type": "tabs",
        "title": "FTSE 100 and Nikkei 225 around the collapse of Barings",
        "note": [
            "24 February 1995 was the last trading day before Barings was placed in administration on Sunday 26 February. Both indices are price indices in their own currency, without dividends.",
            "Days on which only one of the two markets was open keep the last close of the other. The second tab shows the last close of each month, to December 2025.",
        ],
        "source": "Daily index prices via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            {
                "type": "line",
                "label": "1995",
                "title": "FTSE 100 and Nikkei 225 in the first half of 1995",
                "subtitle": "Daily close, 4 January to 30 June 1995, 24 February 1995 = 100",
                "x": list(first_half.index),
                "series": [
                    {"name": "FTSE 100", "data": values(first_half["^FTSE"], 2)},
                    {"name": "Nikkei 225", "data": values(first_half["^N225"], 2)},
                ],
                "format": "number",
            },
            {
                "type": "line",
                "label": "1995 to 2025",
                "title": "FTSE 100 and Nikkei 225 since 1995",
                "subtitle": "Close at the end of each month, January 1995 to December 2025, 24 February 1995 = 100",
                "x": list(monthly.index),
                "series": [
                    {"name": "FTSE 100", "data": values(monthly["^FTSE"], 2)},
                    {"name": "Nikkei 225", "data": values(monthly["^N225"], 2)},
                ],
                "format": "number",
            },
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
