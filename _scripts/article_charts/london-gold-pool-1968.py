"""The charts of /articles/london-gold-pool-1968.

Writes assets/data/article-charts/london-gold-pool-1968.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (the World Bank's monthly commodity
prices, the Global Macro Database's consumer prices and the BIS daily exchange rates), so no key
is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/london-gold-pool-1968.py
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

SLUG = "london-gold-pool-1968"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

US = "United States"
WB = "World Bank, Commodity Price Data (The Pink Sheet)"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS = "Bank for International Settlements, daily exchange rates"
MARK_PER_EURO = 1.95583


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
    economics = Economics(start_date="1925-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. What the fixed price of $35 bought, 1934 to 1968, and US inflation, 1955 to 1975
    prices = economics.get_consumer_price_index(countries=US, period="yearly")[US]
    prices.index = [int(str(i)[:4]) for i in prices.index]
    value = (35 * prices.loc[1934] / prices).loc[1934:1968]
    inflation = economics.get_inflation_rate(countries=US, period="yearly")[US]
    inflation.index = [int(str(i)[:4]) for i in inflation.index]
    out["glp-value"] = {
        "type": "tabs",
        "title": "The official gold price after US inflation",
        "subtitle": "$35 an ounce in dollars of 1934, yearly, 1934 to 1968; US consumer price inflation, yearly, 1955 to 1975",
        "note": [
            "The official price stayed at $35 a troy ounce from 1934 to 1971. In dollars of 1934 it is $35 times the US consumer price index of 1934 divided by that of each year.",
            "Inflation is the change in the yearly average of US consumer prices from one year to the next.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "$35 in dollars of 1934",
                line(
                    "What $35 an ounce was worth in dollars of 1934",
                    pd.DataFrame({"Value": value}),
                    {"Value": "Official gold price"},
                    "price",
                    2,
                    area=True,
                    markers=markers(("1961", "Gold pool")),
                ),
            ),
            tab(
                "US inflation, 1955 to 1975",
                line(
                    "US consumer price inflation",
                    pd.DataFrame({"Inflation": inflation}).loc[1955:1975],
                    {"Inflation": "United States"},
                    "percent",
                    kind="bar",
                    markers=markers(("1961", "Gold pool"), ("1968", "Pool ends"), ("1971", "Gold window closed")),
                ),
            ),
        ],
    }

    # 2. Total reserves of the United States and France, end of year, 1960 to 1967
    reserves = economics.get_foreign_exchange_reserves(countries=[US, "France"]) / 1000
    reserves.index = [int(str(i)[:4]) for i in reserves.index]
    out["glp-reserves"] = {
        **line(
            "Total reserves including gold of the United States and France",
            reserves.loc[1960:1967],
            {US: "United States", "France": "France"},
            "number",
            2,
            kind="bar",
            markers=markers(("1961", "Gold pool")),
        ),
        "subtitle": "End of year, billions of US dollars, 1960 to 1967",
        "note": [
            "Total reserves are monetary gold, foreign currency, special drawing rights and the reserve position in the IMF. For these years gold was most of the American total.",
            "The chart stops in 1967, the last year with one price of gold. From 1968 the value of the gold in the totals depends on which of the two prices is used.",
        ],
        "source": "World Bank, World Development Indicators (from the IMF's International Financial Statistics)",
    }

    # 3. The pound and the D-mark against the dollar, daily, 1960 to 1971
    rates = economics.get_exchange_rates(countries=["United Kingdom", "Germany"], period="daily")
    rates.index = pd.to_datetime(rates.index.astype(str))
    rates = rates.loc["1960-01-01":"1971-12-31"].dropna(how="all")
    fx = pd.DataFrame({"Pound": 1 / rates["United Kingdom"], "Mark": rates["Germany"] * MARK_PER_EURO})
    fx.index = fx.index.strftime("%Y-%m-%d")
    pound_marks = markers(("1967-11-20", "Pound devalued"))
    out["glp-pound"] = {
        "type": "tabs",
        "title": "The pound and the D-mark against the dollar",
        "subtitle": "Daily, 2 January 1960 to 31 December 1971",
        "note": [
            "The BIS gives the D-mark as euros per dollar; times 1.95583, the rate at which marks became euros, it is D-marks per dollar.",
            "The pound is turned around from pounds per dollar to dollars per pound. The gap on 15 March 1968 is the day the London markets were shut.",
        ],
        "source": BIS,
        "tabs": [
            tab(
                "Dollars per pound",
                line("US dollars per pound", fx, {"Pound": "Pound"}, "ratio", 4, markers=pound_marks),
            ),
            tab(
                "D-marks per dollar",
                line(
                    "D-marks per US dollar",
                    fx,
                    {"Mark": "D-mark"},
                    "ratio",
                    4,
                    markers=markers(
                        ("1961-03-06", "Mark revalued"),
                        ("1969-09-30", "Mark floated"),
                    ),
                ),
            ),
        ],
    }

    # 4. The gold price, monthly, 1960 to 1975, and after US inflation to December 2025
    gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
    gold.index = gold.index.astype(str)
    real = economics.get_commodity_prices(commodity="Gold", deflate_with=US)["Gold"].astype(float)
    real.index = real.index.astype(str)
    events = markers(("1968-03", "Pool ends"), ("1971-08", "Gold window closed"))
    out["glp-price"] = {
        "type": "tabs",
        "title": "Gold price in the London market",
        "subtitle": "Monthly average, US dollars per troy ounce, 1960 to 1975 and, after US inflation, 1960 to 2025",
        "note": [
            "The World Bank's monthly averages are in whole dollars for these years. The run of 20 October 1960, when the price touched $40 for a day, does not show in the October average of $35. January and February 1968, at $36, are months in which the pool was still selling but the price already slipped above $35.",
            "From March 1968 this is the private market price. Central banks kept dealing with each other at $35, raised to $38 in December 1971 and to $42.22 in February 1973.",
            "After inflation means in dollars of December 2025: each month's price times the US consumer price index of December 2025 divided by that of the month. In December 2025 gold averaged $4,309, and $35 of March 1968 was worth about $331 in dollars of December 2025. Months without a US consumer price index in the data are left blank: eight months of 1960 and 1961, and October 2025, for which the Bureau of Labor Statistics published no index.",
        ],
        "source": f"{WB}; US consumer prices from the Bureau of Labor Statistics",
        "tabs": [
            tab(
                "1960 to 1975",
                line("Gold price", pd.DataFrame({"Gold": gold.loc["1960-01":"1975-12"]}), {"Gold": "Gold"}, "price", 2, markers=events),
            ),
            tab(
                "After inflation, 1960 to 2025",
                line(
                    "Gold in dollars of December 2025",
                    pd.DataFrame({"Real": real.loc["1960-01":"2025-12"]}),
                    {"Real": "Gold after inflation"},
                    "price",
                    2,
                    log=True,
                    markers=markers(("1968-03", "Pool ends"), ("1980-01", "Peak of 1980"), ("2011-09", "Peak of 2011")),
                ),
            ),
        ],
    }

    # 5. Then and Now: the Washington Agreement on Gold, monthly, 1997 to 2001
    agreement = pd.DataFrame({"Gold": gold.loc["1997-01":"2001-12"]})
    out["glp-1999"] = {
        **line(
            "Gold price around the Washington Agreement",
            agreement,
            {"Gold": "Gold"},
            "price",
            2,
            markers=markers(("1999-05", "UK sales announced"), ("1999-09", "Washington Agreement")),
        ),
        "subtitle": "Monthly average, US dollars per troy ounce, January 1997 to December 2001",
        "note": [
            "In the Washington Agreement of 26 September 1999 fifteen European central banks said they would sell no more than 400 tonnes of gold a year for five years.",
        ],
        "source": WB,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
