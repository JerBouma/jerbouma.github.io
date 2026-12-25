"""The charts of /articles/india-demonetisation-2016.

Writes assets/data/article-charts/india-demonetisation-2016.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (Global Macro Database,
OECD and the national consumer price index), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/india-demonetisation-2016.py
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

SLUG = "india-demonetisation-2016"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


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


def fiscal_years(series):
    """The database's year t for India is the fiscal year from April t to March t+1."""
    series = series.copy()
    series.index = [f"{int(str(year)[:4])}-{(int(str(year)[:4]) + 1) % 100:02d}" for year in series.index]
    return series


def as_str(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="2005-01-01", end_date="2025-12-31")
    out = {}

    cash = fiscal_years(economics.get_money_supply(countries=["India"], measure="M0")["India"])
    cash_to_gdp = fiscal_years(
        economics.get_money_supply(countries=["India"], measure="M0", method="velocity", transform="reciprocal")["India"]
    )
    growth = as_str(economics.get_gross_domestic_product_growth(countries=["India"], year_over_year=True))["India"]
    inflation = as_str(economics.get_inflation_rate(countries=["India"], period="monthly"))["India"]

    # 1. Cash held by the public at the end of each fiscal year, 2010-11 to 2019-20, trillions of rupees
    out["dmn-cash"] = {
        **line(
            "Cash held by the public in India",
            pd.DataFrame({"Cash": cash.loc["2010-11":"2019-20"] / 1_000_000}),
            {"Cash": "Cash held by the public"},
            "number",
            2,
            kind="bar",
            markers=markers(("2016-17", "Demonetisation"),),
            yname="Trillions of rupees",
        ),
        "subtitle": "Currency with the public at the end of each fiscal year (March), trillions of rupees, 2010-11 to 2019-20",
        "note": [
            "Each bar is the cash held by households and companies at the end of India's fiscal year, which runs from April to March: the 2016-17 bar is the end of March 2017, almost five months after the old notes were cancelled.",
            "The low came earlier, in the weeks around the turn of 2017, before the new notes reached the banks and cash machines. A yearly figure does not show it.",
        ],
        "source": GMD,
    }

    # 2. Real GDP growth on the same quarter a year before, 2014 to 2019
    out["dmn-growth"] = {
        **line(
            "Real GDP growth in India",
            pd.DataFrame({"Growth": growth.loc["2014Q1":"2019Q4"]}),
            {"Growth": "Real GDP on a year before"},
            "percent",
            markers=markers(("2016Q4", "Demonetisation"), ("2017Q3", "GST")),
        ),
        "subtitle": "Real GDP on the same quarter a year before, calendar quarters, 2014 to 2019",
        "note": [
            "The quarters are calendar quarters: the fourth quarter of 2016 is October to December, the quarter in which the notes were cancelled.",
            "The official national accounts measure the informal economy, where most payments were in cash, mostly from indicators of the formal one, so they may show the effect of the cash shortage later or less than it was.",
            "The goods and services tax (GST) replaced most indirect taxes on 1 July 2017, so the quarters from then on also carry its effect.",
        ],
        "source": "OECD, Quarterly National Accounts",
    }

    # 3. Inflation over 12 months, monthly, 2015 to 2018
    out["dmn-inflation"] = {
        **line(
            "Inflation in India",
            pd.DataFrame({"Inflation": inflation.loc["2015-01":"2018-12"]}),
            {"Inflation": "Inflation over 12 months"},
            "percent",
            markers=markers(("2016-11", "Demonetisation"), ("2017-07", "GST")),
        ),
        "subtitle": "Consumer prices on the same month a year before, monthly, January 2015 to December 2018",
        "note": [
            "Inflation is the rise in the national consumer price index over the previous 12 months. It was 4.2% in October 2016 and 1.5% in June 2017, the lowest of these four years.",
            "The Reserve Bank of India's target, set in 2016, is 4% with a band of 2% to 6%.",
        ],
        "source": "National consumer price index via the Bank for International Settlements",
    }

    # 4. Cash to GDP, 2005-06 to 2019-20 and to 2024-25
    pandemic = ("2020-21", "Pandemic")
    note_withdrawn = ("2023-24", "2,000-rupee note withdrawn")
    out["dmn-cash-gdp"] = {
        "type": "tabs",
        "title": "Cash held by the public in India against GDP",
        "subtitle": "Currency with the public at the end of each fiscal year (March) as a share of that year's nominal GDP, 2005-06 to 2019-20 and to 2024-25",
        "note": [
            "The share is the cash held by the public at the end of March divided by the GDP of the fiscal year that ends then, both in current rupees. It was 11.9% in March 2016, 8.5% in March 2017 and 11.4% in March 2025.",
            "The data ends with the fiscal year 2024-25, the last one that closed before December 2025.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "2005-06 to 2019-20",
                line(
                    "Cash held by the public in India against GDP",
                    pd.DataFrame({"Cash": cash_to_gdp.loc["2005-06":"2019-20"]}),
                    {"Cash": "Cash held by the public, share of GDP"},
                    "percent",
                    markers=markers(("2016-17", "Demonetisation"),),
                ),
            ),
            tab(
                "2005-06 to 2024-25",
                line(
                    "Cash held by the public in India against GDP",
                    pd.DataFrame({"Cash": cash_to_gdp.loc["2005-06":"2024-25"]}),
                    {"Cash": "Cash held by the public, share of GDP"},
                    "percent",
                    markers=markers(("2016-17", "Demonetisation"), pandemic, note_withdrawn),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
