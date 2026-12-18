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
            "In the yearly averages that Curtler reprints, a quarter of wheat cost 54s 9d from 1841 to 1845 and 54s 8d from 1866 to 1870. It fell to 38s 6d in 1851 and rose to 74s 8d in 1855, higher than in any year of the 1840s.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Consumer prices", line("Consumer price index", index, {"Consumer price index": "Consumer prices"}, area=True)),
            tab("Wholesale prices", line("Wholesale price index", index, {"Wholesale/producer price index": "Wholesale prices"}, area=True)),
        ],
    }

    # imports as a share of GDP from the Global Macro Database, up to 2025
    recent = Economics(start_date="1800-01-01", end_date="2025-12-31")
    share = recent.get_imports_to_gdp_ratio(countries="United Kingdom")["United Kingdom"].astype(float)
    share.index = share.index.astype(str)
    share = share.loc[PERIOD[0] : "2025"]

    out["cl-trade"] = {
        "type": "tabs",
        "title": "Imports and exports of the United Kingdom",
        "subtitle": f"Volume of goods imported and exported ({BASE_TEXT}), yearly, 1830 to 1870, and imports of goods and services as a share of GDP, yearly, 1830 to 2025",
        "note": [
            "The volumes cover all goods, not grain alone. Cotton, timber, sugar and tea are in the imports next to wheat and flour. A volume index leaves prices out: it measures how much came in and went out, not what it cost.",
            "Curtler gives an average of 2.2 million quarters of imported wheat and flour a year from 1837 to 1846, and 4.4 million from 1848 to 1853. Import volumes grew 3.8% a year between 1820 and 1845 and 4.4% a year between 1845 and 1870.",
            f"The share of GDP is from the Global Macro Database, at current prices. Imports were 15.1% of GDP on average from 1841 to 1845, 28.7% from 1866 to 1870 and {share.loc['2025'] * 100:.1f}% in 2025, the latest year in the database.",
        ],
        "source": "Bank of England, A millennium of macroeconomic data (v3.1); Global Macro Database",
        "tabs": [
            tab(
                "1830 to 1870",
                {
                    "type": "line",
                    "title": "Import and export volumes of the United Kingdom",
                    "x": [str(label) for label in index.index],
                    "series": [
                        {"name": "Import volumes", "data": values(index["Import volumes"])},
                        {"name": "Export volumes", "data": values(index["Export volumes"])},
                    ],
                    "format": "number",
                },
            ),
            tab(
                "1830 to 2025",
                {
                    "type": "line",
                    "title": "Imports as a share of GDP in the United Kingdom",
                    "x": [str(label) for label in share.index],
                    "series": [{"name": "Imports", "data": values(share, 4), "area": True}],
                    "format": "percent",
                },
            ),
        ],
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
            "In Curtler's yearly averages, a quarter of wheat cost 58s 8d in 1873 and 22s 10d in 1894.",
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
