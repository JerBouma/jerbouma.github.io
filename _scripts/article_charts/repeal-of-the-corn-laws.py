"""The charts of /articles/repeal-of-the-corn-laws.

Writes assets/data/article-charts/repeal-of-the-corn-laws.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/repeal-of-the-corn-laws.py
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

SLUG = "repeal-of-the-corn-laws"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BASE = ("1841", "1845")  # the five years before repeal
BASE_TEXT = "average of 1841 to 1845 = 100"
PERIOD = ("1830", "1870")
LATER_BASE = "1873"
LATER = ("1870", "1896")

SERIES = [
    "Consumer price index",
    "Wholesale/producer price index",
    "Import prices",
    "Export prices",
    "Terms of Trade",
    "Import volumes",
    "Export volumes",
    "Earnings per head",
    "Real consumption wages",
]


def values(series, digits: int = 1) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column])} for column, name in names.items()],
        "format": "number",
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def charts() -> dict:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(series=SERIES)
    data.index = data.index.astype(str)
    out = {}

    index = (data / data.loc[BASE[0] : BASE[1]].mean() * 100).loc[PERIOD[0] : PERIOD[1]]
    later = (data / data.loc[LATER_BASE] * 100).loc[LATER[0] : LATER[1]]

    out["cl-prices"] = {
        "type": "tabs",
        "title": "Consumer and wholesale prices in the United Kingdom",
        "subtitle": f"Consumer price index and wholesale price index ({BASE_TEXT}), yearly, 1830 to 1870",
        "note": [
            "The consumer price index follows the basket of a household, in which bread and flour weigh heavily. The wholesale index leans on traded goods and raw materials.",
            "The peaks of 1847, 1854 to 1856 and 1867 follow poor harvests and, in the middle case, the Crimean War, which cut off Russian grain.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Consumer prices", line("Consumer price index", index, {"Consumer price index": "Consumer prices"}, area=True)),
            tab("Wholesale prices", line("Wholesale price index", index, {"Wholesale/producer price index": "Wholesale prices"}, area=True)),
        ],
    }

    out["cl-trade"] = {
        "type": "line",
        "title": "Import and export volumes of the United Kingdom",
        "subtitle": f"Volume of goods imported and exported ({BASE_TEXT}), yearly, 1830 to 1870",
        "note": [
            "The volumes cover all goods, not grain alone. Cotton, timber, sugar and tea are in the imports next to wheat and flour.",
            "A volume index leaves prices out: it measures how much came in and went out, not what it cost.",
        ],
        "source": SOURCE,
        "x": [str(label) for label in index.index],
        "series": [
            {"name": "Import volumes", "data": values(index["Import volumes"])},
            {"name": "Export volumes", "data": values(index["Export volumes"])},
        ],
        "format": "number",
    }

    out["cl-terms"] = {
        "type": "tabs",
        "title": "Import prices, export prices and the terms of trade of the United Kingdom",
        "subtitle": f"Price of imported and of exported goods, and the terms of trade as the ratio of the two ({BASE_TEXT}), yearly, 1830 to 1870",
        "note": [
            "The terms of trade are export prices divided by import prices. A fall means a given amount of exports pays for fewer imports.",
            "Export prices were falling long before 1846, because cotton cloth and iron got cheaper to make. The terms of trade of the base years were already 17% below those of 1820.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Terms of trade", line("Terms of trade", index, {"Terms of Trade": "Terms of trade"})),
            tab("Import and export prices", line("Import and export prices", index, {"Import prices": "Import prices", "Export prices": "Export prices"})),
        ],
    }

    out["cl-wages"] = {
        "type": "tabs",
        "title": "Real wages, pay and prices in the United Kingdom",
        "subtitle": f"Real consumption wage, and earnings per head next to consumer prices ({BASE_TEXT}), yearly, 1830 to 1870",
        "note": [
            "The real consumption wage is pay divided by the consumer price index. It is the wage of someone in work.",
            "The base years include 1843 to 1845, three cheap years with good harvests, so the base is not a low one.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Real wage", line("Real consumption wage", index, {"Real consumption wages": "Real consumption wage"}, area=True)),
            tab("Pay and prices", line("Earnings per head and consumer prices", index, {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices"})),
        ],
    }

    out["cl-then-now"] = {
        "type": "tabs",
        "title": "Prices, wages and import volumes of the United Kingdom after 1873",
        "subtitle": "Import and consumer prices, the real consumption wage with earnings per head, and import volumes (1873 = 100), yearly, 1870 to 1896",
        "note": [
            "1873 is the year in which consumer prices reached their high. The lines end in 1896, the year in which they reached their low.",
            "Prices fell across the board in these years, not only for grain: the wholesale index of the same dataset fell 45.1% between 1873 and 1896.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Prices", line("Import prices and consumer prices", later, {"Import prices": "Import prices", "Consumer price index": "Consumer prices"})),
            tab("Real wage and pay", line("Real consumption wage and earnings per head", later, {"Real consumption wages": "Real consumption wage", "Earnings per head": "Earnings per head"})),
            tab("Import volumes", line("Import volumes", later, {"Import volumes": "Import volumes"}, area=True)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
