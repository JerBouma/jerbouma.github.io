"""The charts of /articles/inflation-after-ww2.

Writes assets/data/article-charts/inflation-after-ww2.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/inflation-after-ww2.py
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

SLUG = "inflation-after-ww2"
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


def monthly(end_date: str = "1953-12-31") -> pd.DataFrame:
    """Consumer prices, the bond yield, share prices and earnings per month."""
    economics = Economics(start_date="1871-01-01", end_date=end_date)
    columns = {
        "Consumer Price Index": "Consumer prices",
        "Long Interest Rate": "Yield",
        "Price": "Share prices",
        "Real Price": "Real share prices",
        "Earnings": "Earnings",
        "Real Earnings": "Real earnings",
        "P/E": "P/E",
    }
    data = economics.get_shiller_stock_market_data()[list(columns)].astype(float)
    data.index = data.index.astype(str)
    data.columns = list(columns.values())
    data["Inflation"] = data["Consumer prices"] / data["Consumer prices"].shift(12) - 1
    data["Real yield"] = data["Yield"] - data["Inflation"]
    return data


def yearly() -> pd.DataFrame:
    """Money, output, prices and the federal budget per year."""
    economics = Economics(start_date="1935-01-01", end_date="1953-12-31")
    data = pd.DataFrame(
        {
            "Money": economics.get_money_supply(countries=COUNTRY, measure="M2")[COUNTRY],
            "Consumer prices": economics.get_consumer_price_index(countries=COUNTRY, period="yearly")[COUNTRY],
            "Nominal GDP": economics.get_gross_domestic_product(countries=COUNTRY)[COUNTRY],
            "Real GDP": economics.get_gross_domestic_product(countries=COUNTRY, inflation_adjusted=True)[COUNTRY],
            "Balance": economics.get_government_deficit_to_gdp_ratio(countries=COUNTRY, level="central")[COUNTRY],
        }
    ).astype(float)
    data.index = data.index.astype(str)
    data["Money per unit of output"] = data["Money"] / data["Real GDP"]
    data["Money growth"] = data["Money"].pct_change()
    data["Inflation"] = data["Consumer prices"].pct_change()
    return data


def since(series: pd.Series, start: str, months: int) -> list:
    """The series from a starting month, for a number of months after it."""
    position = series.index.get_loc(start)
    return list(series.iloc[position : position + months + 1])


def charts() -> dict:
    months = monthly()
    years = yearly()
    out = {}

    spike = months.loc["1941-01":"1949-12"].copy()
    # where it stands: the same series up to December 2025
    long_run = monthly("2025-12-31").loc["1941-01":"2025-12"]
    level = months.loc["1945-01":"1949-12"].copy()
    level["Index"] = level["Consumer prices"] / level["Consumer prices"].loc["1946-06"] * 100
    out["pwi-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United States",
        "subtitle": "Change in the consumer price index on the same month a year earlier, monthly, January 1941 to December 1949; the index itself with June 1946 = 100, January 1945 to December 1949; and the same inflation, January 1941 to December 2025",
        "note": [
            "Shiller's consumer price index is the index of the US Bureau of Labor Statistics, published with one decimal for these years. One step of the index is about 0.5%, so a single month can show no change or a change twice the real one. Over twelve months that matters little.",
            "The wartime index measured the official prices. Goods sold above the ceiling, goods of lower quality at the same price and goods that were not for sale are not in it, so part of the jump of 1946 is the index catching up with prices that had already risen.",
            "Inflation was 3.3% in June 1946, the last month of the wartime controls, and 19.7% in March 1947, the highest since June 1920. The index rose 31.0% from June 1946 to its peak in August 1948, and from 1950 to 2025 inflation was highest in March 1980, at 14.8%.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Inflation", line("Consumer price inflation in the United States", spike, {"Inflation": "Inflation"}, "percent", 4, area=True)),
            tab("Price level", line("Consumer price index of the United States", level, {"Index": "Consumer prices"}, "number", 1)),
            tab("1941 to 2025", line("Consumer price inflation in the United States", long_run, {"Inflation": "Inflation"}, "percent", 4, area=True)),
        ],
    }

    index = years[["Money", "Money per unit of output", "Consumer prices", "Real GDP"]]
    index = (index / index.loc["1939"] * 100).loc["1939":"1949"]
    growth = years.loc["1940":"1949"]
    out["pwi-money"] = {
        "type": "tabs",
        "title": "Money, output and consumer prices in the United States",
        "subtitle": "The money supply (M2) divided by real GDP, and the consumer price index, as an index with 1939 = 100, yearly, 1939 to 1949; the money supply and real GDP on the same base; and the yearly growth of the money supply against consumer price inflation, 1940 to 1949",
        "note": [
            "Money per unit of output is M2, which is cash, current accounts and savings deposits, divided by GDP at constant prices. When it rises faster than prices, people hold more money against every dollar they spend.",
            "Real GDP of the war years values tanks and aircraft at their controlled prices, and its fall of 11.6% in 1946 is the end of military production. The comparison of 1939 with 1948 does not depend on those years.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Money and prices", line("Money per unit of output and consumer prices in the United States", index, {"Money per unit of output": "Money per unit of output", "Consumer prices": "Consumer prices"}, "number", 1)),
            tab("Money and output", line("Money supply and real GDP of the United States", index, {"Money": "Money supply (M2)", "Real GDP": "Real GDP"}, "number", 1)),
            tab("Yearly growth", line("Growth of the money supply and consumer price inflation in the United States", growth, {"Money growth": "Money supply (M2)", "Inflation": "Consumer prices"}, "percent", 4, kind="bar")),
        ],
    }

    rates = months.loc["1945-01":"1949-12"]
    out["pwi-policy"] = {
        "type": "tabs",
        "title": "Federal budget balance and the bond yield in the United States",
        "subtitle": "Federal budget balance as a share of GDP, yearly, 1940 to 1949; and the yield on long-term US government bonds against consumer price inflation, monthly, January 1945 to December 1949",
        "note": [
            "The budget balance is the revenue of the central government minus its spending, interest included, so a positive value is a surplus.",
            "The yield is the long interest rate in Robert Shiller's data. Before 1953 it is interpolated from yearly values, so it moves more smoothly than the market did. From 1942 to March 1951 the Federal Reserve bought whatever was needed to keep the yield on the longest Treasury bonds at or below 2.5%.",
        ],
        "source": f"{GMD_SOURCE} (budget balance); {SHILLER_SOURCE}",
        "tabs": [
            tab("Budget balance", line("Federal budget balance of the United States", years.loc["1940":"1949"], {"Balance": "Budget balance"}, "percent", 4, kind="bar")),
            tab("Bond yield", line("Long-term government bond yield and inflation in the United States", rates, {"Inflation": "Inflation", "Yield": "Bond yield"}, "percent", 4, directLabels=False)),
        ],
    }

    shares = months.loc["1945-01":"1949-12", ["Real share prices", "Real earnings", "P/E"]].copy()
    for column in ("Real share prices", "Real earnings"):
        shares[column] = shares[column] / shares[column].loc["1946-05"] * 100
    out["pwi-shares"] = {
        "type": "tabs",
        "title": "Share prices and earnings in the United States",
        "subtitle": "S&P Composite share prices and earnings per share, both after inflation, as an index with May 1946 = 100; and the price divided by the earnings of the past twelve months, monthly, January 1945 to December 1949",
        "note": [
            "The share price is the monthly average of the S&P Composite, the forerunner of the S&P 500, so the highest and lowest daily prices lie outside it. Dividends are not included.",
            "Earnings are those of the past twelve months, interpolated from quarterly values. The price to earnings ratio divides the price by those earnings and is not the ratio on ten years of earnings that Shiller is known for.",
            "Between May 1946 and June 1949 real share prices fell 42.2% and real earnings rose 116%. The price to earnings ratio went from 21.7 to 5.8, its lowest since January 1918.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Prices and earnings", line("Real share prices and real earnings in the United States", shares, {"Real earnings": "Real earnings", "Real share prices": "Real share prices"}, "number", 1)),
            tab("Price to earnings", line("Price to earnings ratio of the S&P Composite", shares, {"P/E": "Price to earnings"}, "ratio", 2, area=True)),
        ],
    }

    length = 36
    compare = pd.DataFrame(
        {
            "From June 1946": since(months["Inflation"], "1946-06", length),
            "From June 1950": since(months["Inflation"], "1950-06", length),
        },
        index=range(length + 1),
    )
    prices = pd.DataFrame(
        {
            "From June 1946": since(months["Consumer prices"] / months["Consumer prices"].loc["1946-06"] * 100, "1946-06", length),
            "From June 1950": since(months["Consumer prices"] / months["Consumer prices"].loc["1950-06"] * 100, "1950-06", length),
        },
        index=range(length + 1),
    )
    stocks = pd.DataFrame(
        {
            "From June 1946": since(months["Real share prices"] / months["Real share prices"].loc["1946-06"] * 100, "1946-06", length),
            "From June 1950": since(months["Real share prices"] / months["Real share prices"].loc["1950-06"] * 100, "1950-06", length),
        },
        index=range(length + 1),
    )
    names = {"From June 1946": "From June 1946", "From June 1950": "From June 1950"}
    out["pwi-then-now"] = {
        "type": "tabs",
        "title": "Two bursts of inflation in the United States",
        "subtitle": "Consumer price inflation on a year earlier, the consumer price index and real share prices (both with month 0 = 100), by months since June 1946 and since June 1950, monthly, to June 1949 and June 1953",
        "note": [
            "Month 0 is June 1946, the last month of the wartime price controls, for the first line, and June 1950, the month the Korean War began, for the second.",
            "The share price is the monthly average of the S&P Composite after inflation, without dividends.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Inflation", line("Consumer price inflation, by months since the start", compare, names, "percent", 4, xname="Months since the start")),
            tab("Price level", line("Consumer price index, by months since the start", prices, names, "number", 1, xname="Months since the start")),
            tab("Real share prices", line("Real share prices, by months since the start", stocks, names, "number", 1, xname="Months since the start")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
