"""The charts of /articles/us-debt-after-second-world-war.

Writes assets/data/article-charts/us-debt-after-second-world-war.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/us-debt-after-second-world-war.py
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

SLUG = "us-debt-after-second-world-war"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD_SOURCE = "Global Macro Database"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
COUNTRY = "United States"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=1, area=False, kind="line", **extra) -> dict:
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


def yearly() -> pd.DataFrame:
    """The federal debt, the budget balance, GDP and prices per year."""
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")
    data = pd.DataFrame(
        {
            "Debt to GDP": economics.get_government_debt_to_gdp_ratio(countries=COUNTRY, level="central")[COUNTRY],
            "Debt": economics.get_government_debt(countries=COUNTRY, level="central")[COUNTRY],
            "Balance": economics.get_government_deficit_to_gdp_ratio(countries=COUNTRY, level="central")[COUNTRY],
            "Nominal GDP": economics.get_gross_domestic_product(countries=COUNTRY)[COUNTRY],
            "Real GDP": economics.get_gross_domestic_product(countries=COUNTRY, inflation_adjusted=True)[COUNTRY],
            "Deflator": economics.get_gross_domestic_product_deflator(countries=COUNTRY)[COUNTRY],
        }
    ).astype(float)
    data.index = data.index.astype(str)
    data["GDP growth"] = data["Nominal GDP"].pct_change()
    return data


def monthly() -> pd.DataFrame:
    """The long-term government bond yield, consumer price inflation and the yield after inflation per month."""
    economics = Economics(start_date="1871-01-01", end_date="2001-12-31")
    data = economics.get_shiller_stock_market_data()[["Long Interest Rate", "Consumer Price Index"]].astype(float)
    data.index = data.index.astype(str)
    data.columns = ["Yield", "Consumer prices"]
    data["Inflation"] = data["Consumer prices"] / data["Consumer prices"].shift(12) - 1
    data["Real yield"] = data["Yield"] - data["Inflation"]
    return data


def since_peak(series: pd.Series, peak: str, end: str, length: int) -> list:
    """The series from its peak year, padded with gaps to the same length."""
    part = list(series.loc[peak:end])
    return part + [np.nan] * (length - len(part))


def charts() -> dict:
    data = yearly()
    months = monthly()
    out = {}

    first = data.loc["1940":"1980"].copy()
    first["Debt in dollars"] = first["Debt"] * 1e6
    out["wd-debt"] = {
        "type": "tabs",
        "title": "Federal debt of the United States",
        "subtitle": "Central government debt as a share of nominal GDP and in dollars, yearly, 1940 to 1980, and the share of GDP up to 2025",
        "note": [
            "The series is the central government debt of the Global Macro Database, which is the federal government without the states and municipalities. Its level differs from the debt held by the public that the US budget office reports, which was 106% of GDP in 1946 and leaves out the debt held by federal trust funds.",
            "The database's default series switches from central to general government in 1960 and jumps there, which is why the central government series is used for the whole period.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Share of GDP", line("Federal debt of the United States as a share of GDP", first, {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
            tab("In dollars", line("Federal debt of the United States in dollars", first, {"Debt in dollars": "Federal debt"}, "usd", 0, area=True)),
            tab("1940 to 2025", line("Federal debt of the United States as a share of GDP", data.loc["1940":"2025"], {"Debt to GDP": "Debt to GDP"}, "percent", 4, area=True)),
        ],
    }

    growth = data[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
    growth = (growth / growth.loc["1946"] * 100).loc["1946":"1974"]
    out["wd-growth"] = {
        "type": "tabs",
        "title": "Debt, output and prices in the United States",
        "subtitle": "Federal debt and nominal GDP, and nominal GDP split into output at constant prices and the GDP deflator, as an index with 1946 = 100 on a logarithmic scale, yearly, 1946 to 1974; and the federal budget balance as a share of GDP, 1940 to 1974",
        "note": [
            "1946 is the year in which the debt was largest against GDP, at 110.7%. With the debt as it actually grew and no rise in prices after 1946, the ratio would still have been 68% in 1974, against the 27.5% it was.",
            "In logarithms, where the parts add up, output accounts for 73% of the fall in the ratio and prices for 65%, while the growth of the debt took 38% back.",
            "The budget balance is the revenue of the central government minus its spending, interest included, so a positive value is a surplus.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Debt and GDP", line("Federal debt and nominal GDP of the United States", growth, {"Nominal GDP": "Nominal GDP", "Debt": "Debt"}, "number", 1, log=True, min=50, max=1000)),
            tab("Output and prices", line("Real GDP and the GDP deflator of the United States", growth, {"Real GDP": "Real GDP", "Deflator": "GDP deflator"}, "number", 1, log=True, min=50, max=1000)),
            tab("Budget balance", line("Federal budget balance of the United States", data.loc["1940":"1974"], {"Balance": "Budget balance"}, "percent", 4, kind="bar")),
        ],
    }

    out["wd-yields"] = {
        "type": "line",
        "title": "Long-term government bond yield and inflation in the United States",
        "subtitle": "Yield on long-term US government bonds and the change in the consumer price index on a year earlier, monthly, January 1940 to December 1980",
        "note": [
            "The yield is the long interest rate in Robert Shiller's data, a monthly yield on long-term US government bonds. Before 1953 it is interpolated from yearly values, so it moves more smoothly than the market did.",
        ],
        "source": SHILLER_SOURCE,
        "x": list(months.loc["1940-01":"1980-12"].index),
        "series": [
            {"name": "Inflation", "data": values(months["Inflation"].loc["1940-01":"1980-12"])},
            {"name": "Bond yield", "data": values(months["Yield"].loc["1940-01":"1980-12"])},
        ],
        "format": "percent",
        # the two lines end close together, so the legend names them
        "directLabels": False,
    }

    average_yield = months["Yield"].groupby(months.index.str[:4]).mean()
    against = pd.DataFrame({"Yield": average_yield, "GDP growth": data["GDP growth"]}).loc["1947":"1974"]
    out["wd-real"] = {
        "type": "tabs",
        "title": "Real bond yield in the United States",
        "subtitle": "Yield on long-term US government bonds minus the change in consumer prices on a year earlier, monthly, January 1940 to December 1980; and the yearly average yield against the growth of nominal GDP, 1947 to 1974",
        "note": [
            "This is the yield minus the inflation of the twelve months before, which is known at the time. It is not the return a bondholder made, which also depends on the price of the bond.",
            "From January 1946 to December 1974 the real yield was below zero in 78 of the 348 months, and 41 of those fell before April 1951.",
        ],
        "source": f"{SHILLER_SOURCE}; {GMD_SOURCE} (nominal GDP)",
        "tabs": [
            tab("Real yield", line("Long-term government bond yield minus inflation", months.loc["1940-01":"1980-12"], {"Real yield": "Real yield"}, "percent", 4, area=True)),
            tab("Yield against growth", line("Long-term government bond yield and the growth of nominal GDP", against, {"GDP growth": "Nominal GDP growth", "Yield": "Bond yield"}, "percent", 4)),
        ],
    }

    length = 1974 - 1946 + 1
    years = pd.DataFrame(
        {
            "After 1946": since_peak(data["Debt to GDP"], "1946", "1974", length),
            "After 1993": since_peak(data["Debt to GDP"], "1993", "2001", length),
        },
        index=range(length),
    )
    later = data[["Debt", "Real GDP", "Deflator"]]
    later = (later / later.loc["1993"] * 100).loc["1993":"2001"]
    out["wd-then-now"] = {
        "type": "tabs",
        "title": "Federal debt of the United States after two peaks",
        "subtitle": "Central government debt as a share of GDP by years since the peak (1946 to 1974 and 1993 to 2001); debt, real GDP and the GDP deflator as an index with 1993 = 100, yearly, 1993 to 2001; and the long-term bond yield minus inflation, monthly, January 1993 to December 2001",
        "note": [
            "Year 0 is 1946 for the first line and 1993 for the second. The second line stops at year 8, which is 2001.",
            "1993 is the highest value of the central government debt ratio between 1956 and 2001.",
        ],
        "source": f"{GMD_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Years since the peak", line("Federal debt as a share of GDP, by years since the peak", years, {"After 1946": "After 1946", "After 1993": "After 1993"}, "percent", 4)),
            tab("Debt, output and prices", line("Federal debt, real GDP and the GDP deflator of the United States", later, {"Real GDP": "Real GDP", "Deflator": "GDP deflator", "Debt": "Debt"}, "number", 1)),
            tab("Real yield", line("Long-term government bond yield minus inflation", months.loc["1993-01":"2001-12"], {"Real yield": "Real yield"}, "percent", 4, area=True)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
