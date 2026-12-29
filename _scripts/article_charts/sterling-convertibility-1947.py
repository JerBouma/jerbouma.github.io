"""The charts of /articles/sterling-convertibility-1947.

Writes assets/data/article-charts/sterling-convertibility-1947.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the Bank of England's
millennium dataset for the United Kingdom up to 2016, the yearly exchange rate of the pound
(1941 to 2025, Global Macro Database) and the daily rates of the Bank for International
Settlements for the Icelandic krona and the euro (2016 and 2017). No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sterling-convertibility-1947.py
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

SLUG = "sterling-convertibility-1947"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
BIS = "Bank for International Settlements, US dollar exchange rates"
GMD = "Global Macro Database, exchange rates"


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


def charts() -> dict:
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31", rounding=None)
    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = [int(str(i)[:4]) for i in millennium.index]
    out = {}

    # 1. Export and import volumes, 1935 to 1955, 1938 = 100
    trade = millennium.loc[1935:1955, ["Export volumes", "Import volumes"]].astype(float)
    trade = trade / trade.loc[1938] * 100
    out["cv47-trade"] = {
        **line(
            "Export and import volumes of the United Kingdom",
            trade,
            {"Export volumes": "Exports", "Import volumes": "Imports"},
            "number",
            1,
            markers=markers(("1945", "Lend-Lease ends"), ("1947", "Convertibility"), ("1949", "Devaluation")),
        ),
        "subtitle": "Volumes of goods and services, yearly, 1935 to 1955, 1938 = 100",
        "note": [
            "Volumes are the amounts traded at constant prices, so a rise in prices does not show up as more trade. Both series are rebased to 1938, the last full year before the Second World War.",
            "In 1945 exports were about 56% of their 1938 volume and imports about 84%. By 1950 exports were about 45% above 1938.",
        ],
        "source": BOE,
    }

    # 2. Public sector debt, % of GDP, 1900 to 1960
    debt = millennium.loc[1900:1960, ["UK Public sector debt (as a % of nominal GDP: measure 1)"]].astype(float)
    out["cv47-debt"] = {
        **line(
            "Public sector debt of the United Kingdom",
            debt,
            {"UK Public sector debt (as a % of nominal GDP: measure 1)": "Debt"},
            "percent",
            area=True,
            markers=markers(("1918", "First World War ends"), ("1945", "Second World War ends")),
        ),
        "subtitle": "% of GDP, yearly, 1900 to 1960",
        "note": [
            "Public sector debt as a share of nominal GDP, the first of the two measures in the millennium dataset. It peaked at about 259% of GDP in 1946. Most of it was owed to British savers and banks in pounds; the claims that could be turned into dollars in 1947 were the sterling balances held abroad.",
        ],
        "source": BOE,
    }

    # 3. Current account, % of GDP, 1938 to 1955
    current = millennium.loc[1938:1955, ["Current account (as a % of nominal GDP)"]].astype(float)
    out["cv47-current"] = {
        **line(
            "Current account of the United Kingdom",
            current,
            {"Current account (as a % of nominal GDP)": "Current account"},
            "percent",
            kind="bar",
            markers=markers(("1947", "Convertibility"), ("1949", "Devaluation")),
        ),
        "subtitle": "Balance of trade, services, income and transfers, % of GDP, yearly, 1938 to 1955",
        "note": [
            "The current account is what a country earns abroad from exports, services and income, minus what it pays abroad. A deficit has to be paid from reserves or with borrowed money.",
            "The deficit was about 2.9% of GDP in 1947 and turned into a small surplus in 1948.",
        ],
        "source": BOE,
    }

    # 4. Dollars per pound, yearly, 1941 to 1960 and 1941 to 2025
    pounds_per_dollar = economics.get_exchange_rates(countries="United Kingdom", period="yearly")["United Kingdom"]
    pound = 1 / pounds_per_dollar.astype(float)
    pound.index = [int(str(i)[:4]) for i in pound.index]
    pound = pound.loc[1941:2025]
    out["cv47-pound"] = {
        "type": "tabs",
        "title": "US dollars per pound",
        "subtitle": "Yearly average, 1941 to 1960, and 1941 to 2025",
        "note": [
            "The yearly rates are quoted in pounds per dollar; the chart shows the inverse, dollars per pound. Yearly averages: the year of a devaluation shows a value between the old and the new rate, as in 1949 and 1967.",
            "The pound was fixed at $4.03 from the first months of the war (in 1940 the yearly average was lower, so the chart starts in 1941) and at $2.80 from 18 September 1949. In 2025 it averaged about $1.32.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "1941 to 1960",
                line(
                    "US dollars per pound",
                    pd.DataFrame({"Pound": pound.loc[1941:1960]}),
                    {"Pound": "Dollars per pound"},
                    "number",
                    3,
                    markers=markers(("1947", "Convertibility"), ("1949", "Devaluation")),
                ),
            ),
            tab(
                "1941 to 2025",
                line(
                    "US dollars per pound",
                    pd.DataFrame({"Pound": pound}),
                    {"Pound": "Dollars per pound"},
                    "number",
                    3,
                    markers=markers(("1949", "Devaluation"), ("1967", "1967"), ("1972", "Float")),
                ),
            ),
        ],
    }

    # 5. Then and Now: Iceland lifts its capital controls, kronur per euro, daily, 2016 and 2017
    rates = Economics(start_date="2016-01-01", end_date="2017-12-31", rounding=None).get_exchange_rates(
        countries=["Iceland", "Euro Area"], period="daily"
    ).astype(float).dropna()
    # the BIS quotes both per US dollar: kronur per dollar divided by euros per dollar is kronur per euro
    krona = rates["Iceland"] / rates["Euro Area"]
    krona.index = [str(i)[:10] for i in krona.index]
    out["cv47-iceland"] = {
        **line(
            "Icelandic kronur per euro",
            pd.DataFrame({"Krona": krona}),
            {"Krona": "Kronur per euro"},
            "number",
            1,
            markers=markers(("2017-03-14", "Controls lifted")),
        ),
        "subtitle": "Daily, 4 January 2016 to 29 December 2017",
        "note": [
            "Iceland put capital controls in place in November 2008, after its three large banks failed. Most of them were lifted on 14 March 2017.",
            "A higher number is a weaker krona. The Bank for International Settlements quotes both currencies per US dollar; the euro rate is the krona rate divided by the euro rate.",
        ],
        "source": BIS,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
    for key, chart in data["charts"].items():
        print(key)


if __name__ == "__main__":
    main()
