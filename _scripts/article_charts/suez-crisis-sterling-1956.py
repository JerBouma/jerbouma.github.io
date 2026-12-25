"""The charts of /articles/suez-crisis-sterling-1956.

Writes assets/data/article-charts/suez-crisis-sterling-1956.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key: the Bank for
International Settlements' daily exchange rates and central bank policy rates, and the Bank of
England's "A millennium of macroeconomic data for the UK" for the current account.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/suez-crisis-sterling-1956.py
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

SLUG = "suez-crisis-sterling-1956"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"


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


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    # 1. Dollars per pound, daily 1956 to 1957, and monthly 1953 to 2025
    economics = Economics(start_date="1956-01-01", end_date="1957-12-31")
    pound = as_text(economics.get_exchange_rates(countries=["United Kingdom"], period="daily", transform="reciprocal", rounding=6))
    pound = pound.dropna()
    pound["Parity"] = 2.80
    pound["Floor"] = 2.78
    economics_long = Economics(start_date="1953-01-01", end_date="2025-12-31")
    pound_long = as_text(economics_long.get_exchange_rates(countries=["United Kingdom"], period="monthly", transform="reciprocal", rounding=6))
    pound_long = pound_long.loc["1957-01":"2025-12"].dropna()
    crisis = markers(
        ("1956-07-26", "Canal nationalised"),
        ("1956-11-06", "Ceasefire"),
        ("1956-12-10", "IMF loan"),
    )
    out["suz-pound"] = {
        "type": "tabs",
        "title": "US dollars per pound",
        "subtitle": "Daily, 1956 to 1957, with the $2.80 parity and the $2.78 floor; monthly, January 1957 to December 2025",
        "note": [
            "The first tab zooms in on a range of about 3 cents around the $2.80 parity: under the Bretton Woods rules the pound could move 1% either side of it, and the Bank of England had promised to keep it between $2.78 and $2.82.",
            "The BIS series is the price of a dollar in pounds, turned around here into dollars per pound. On some days early in 1956 and on most days from July to September 1957 it sits a fraction of a cent under $2.78, still inside the 1% margin of the IMF rules; it may be taken at another time of day or in another market than the rate the Bank defended.",
            "The pound was devalued to $2.40 in November 1967 and let float in June 1972. In December 2025 it was worth about $1.34 on average.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "1956 to 1957",
                line(
                    "US dollars per pound",
                    pound,
                    {"United Kingdom": "Dollars per pound", "Parity": "Parity", "Floor": "Floor"},
                    "fx",
                    4,
                    markers=crisis,
                    directLabels=False,
                ),
            ),
            tab(
                "1957 to 2025",
                line(
                    "US dollars per pound",
                    pound_long,
                    {"United Kingdom": "Dollars per pound"},
                    "fx",
                    4,
                    markers=markers(("1967-11", "Devaluation"), ("1972-06", "Pound floats")),
                ),
            ),
        ],
    }

    # 2. Current account of the UK as a share of GDP, 1950 to 1962
    economics_boe = Economics(start_date="1946-01-01", end_date="1965-12-31")
    current = economics_boe.get_millennium_of_macroeconomic_data(series="Current account (as a % of nominal GDP)")
    current = as_text(current)
    current = current.loc["1950":"1962"]
    column = current.columns[0]
    out["suz-current"] = {
        **line(
            "Current account of the United Kingdom",
            current,
            {column: "Current account"},
            "percent",
            4,
            kind="bar",
            markers=markers(("1956", "Suez")),
        ),
        "subtitle": "Balance of trade in goods, services and income with the rest of the world, share of GDP, yearly, 1950 to 1962",
        "note": [
            "A positive value means that Britain earned more abroad than it spent there. The run on the pound in 1956 did not come from a deficit: the surplus that year was £244 million, and £267 million in 1957.",
        ],
        "source": BOE,
    }

    # 3. Bank Rate, daily 1955 to 1958
    economics = Economics(start_date="1955-01-01", end_date="1958-12-31")
    rate = as_text(economics.get_central_bank_policy_rate(countries=["United Kingdom"], period="daily"))
    rate = rate.loc["1955-01-01":"1958-12-31"].dropna()
    out["suz-rate"] = {
        **line(
            "Bank Rate",
            rate,
            {"United Kingdom": "Bank Rate"},
            "percent",
            4,
            markers=markers(("1956-11-06", "Ceasefire"), ("1957-09-19", "Raised to 7%")),
        ),
        "subtitle": "Bank of England policy rate, daily, January 1955 to December 1958",
        "note": [
            "Bank Rate went to 5.5% on 16 February 1956 and stayed there through the whole Suez crisis. It was cut to 5% on 7 February 1957 and raised to 7% on 19 September 1957, when money left the pound again.",
        ],
        "source": BIS_RATES,
    }

    # 4. Argentine pesos per dollar, daily 2025
    economics = Economics(start_date="2025-01-01", end_date="2025-12-31")
    peso = as_text(economics.get_exchange_rates(countries=["Argentina"], period="daily", rounding=6)).dropna()
    out["suz-peso"] = {
        **line(
            "Argentine pesos per US dollar",
            peso,
            {"Argentina": "Pesos per dollar"},
            "number",
            1,
            markers=markers(("2025-10-09", "US buys pesos"), ("2025-10-27", "Election")),
        ),
        "subtitle": "Daily, 2 January to 30 December 2025; a higher line is a weaker peso",
        "note": [
            "The midterm election was held on Sunday 26 October 2025, so the first trading day after it is Monday 27 October. The BIS figure for that day catches the peso near its best level of the day; it had given most of the gain back by the close, and on 28 October the peso was hardly stronger than before the vote.",
            "The US Treasury did not say how many pesos it bought. In January 2026 it said that Argentina had repaid the swap in full.",
        ],
        "source": BIS_FX,
    }

    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
