"""The charts of /articles/bank-holiday-1933.

Writes assets/data/article-charts/bank-holiday-1933.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bank-holiday-1933.py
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

SLUG = "bank-holiday-1933"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"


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


def by_year(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def since(series: pd.Series, start: str, end: str, base: str | None = None) -> list:
    """The series from start to end as an index with its base (default: start) at 100."""
    return list(series.loc[start:end] / series.loc[base or start] * 100)


def charts() -> dict:
    economics = Economics(start_date="1900-01-01")
    out = {}

    money = by_year(economics.get_money_supply(countries=["United States"]))
    money.columns = [column[0] for column in money.columns]
    money = money[["M0", "M2"]]
    money_index = (money / money.loc["1929"] * 100).loc["1925":"1937"]
    money_change = money.pct_change().loc["1925":"1937"]
    out["bh-money"] = {
        "type": "tabs",
        "title": "Money supply of the United States",
        "subtitle": "Broad money (M2) and base money (M0) as an index with 1929 = 100, and the change of M2 per year, 1925 to 1937",
        "note": [
            "M2 is the money people and companies hold: notes and coin plus their deposits at banks. M0 is the money the central bank makes: notes and coin plus the reserves banks keep.",
            "The Global Macro Database joins several historical sources into one yearly series, so the weeks around the bank holiday are not visible in it.",
            "The FDIC counts about 1,350 banks that suspended payments in 1930, 2,300 in 1931, 1,450 in 1932 and 4,000 in 1933.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Index", line("Broad money and base money", money_index, {"M2": "Broad money (M2)", "M0": "Base money (M0)"}, "number", 1)),
            tab("Change per year", line("Change of broad money per year", money_change, {"M2": "Broad money (M2)"}, "percent", 4, kind="bar")),
        ],
    }

    shiller = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data()
    shiller = by_year(shiller).loc[:"2025-12"]
    price = shiller["Price"]
    cpi = shiller["Consumer Price Index"]
    real = price / cpi
    shares = pd.DataFrame({"Price": price, "Real": real / real.loc["1929-09"] * 100, "Nominal": price / price.loc["1929-09"] * 100})
    long_shares = shares.loc["1929-01":"2025-12"]
    shares = shares.loc["1929-01":"1937-12"]
    out["bh-shares"] = {
        "type": "tabs",
        "title": "US share prices",
        "subtitle": "S&P Composite, monthly average of daily closes, January 1929 to December 1937; in index points, and as an index with September 1929 = 100 before and after consumer prices, and in the third tab the same index to December 2025 on a log scale",
        "note": [
            "Each point is the average of the daily closing prices of a month. The New York Stock Exchange was closed from 4 to 14 March 1933, so the figure for March 1933 mixes the three days before the holiday with the days from 15 March.",
            "The rise of 80.3% between March and July 1933 is the largest over four months in this dataset, which starts in 1871 and is read here to December 2025. The next largest that does not overlap with it is the 49.9% to September 1932.",
            "After consumer prices: the share price divided by the consumer price index of the same month.",
            "The index is a price index, so dividends are not in it.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Index points", line("S&P Composite", shares, {"Price": "S&P Composite"}, "ratio", 2, area=True)),
            tab("Against September 1929", line("S&P Composite against its peak of September 1929", shares, {"Nominal": "Share prices", "Real": "After consumer prices"}, "number", 1)),
            tab("1929 to 2025", line("S&P Composite against September 1929, 1929 to 2025", long_shares, {"Nominal": "Share prices", "Real": "After consumer prices"}, "number", 1, log=True)),
        ],
    }

    prices = pd.DataFrame({"Level": cpi / cpi.loc["1929-09"] * 100, "Change": cpi / cpi.shift(12) - 1}).loc["1929-01":"1937-12"]
    out["bh-prices"] = {
        "type": "tabs",
        "title": "US consumer prices",
        "subtitle": "Consumer price index by month as an index with September 1929 = 100, and its change on the same month a year earlier, January 1929 to December 1937",
        "note": [
            "The index is the consumer price index of the Bureau of Labor Statistics as Robert Shiller publishes it, rounded to one decimal. The lowest value, 12.6, stands in March, April and May 1933.",
            "The United States stopped paying gold for dollars on 20 April 1933, six weeks after the bank holiday. Both happened while prices turned, and a monthly price index cannot tell them apart.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Price level", line("Consumer price index", prices, {"Level": "Consumer prices"}, "number", 1, min=60)),
            tab("Change on a year earlier", line("Change of consumer prices on a year earlier", prices, {"Change": "Consumer prices"}, "percent", 4, kind="bar")),
        ],
    }

    unemployment = by_year(economics.get_unemployment_rate(countries=["United States"], period="yearly"))["United States"]
    gdp = by_year(economics.get_gross_domestic_product(countries=["United States"]))["United States"]
    deflator = by_year(economics.get_gross_domestic_product_deflator(countries=["United States"]))["United States"]
    real_gdp = gdp / deflator
    economy = pd.DataFrame(
        {
            "Unemployment": unemployment,
            "Real GDP": real_gdp / real_gdp.loc["1929"] * 100,
            "Nominal GDP": gdp / gdp.loc["1929"] * 100,
        }
    ).loc["1925":"1941"]
    out["bh-economy"] = {
        "type": "tabs",
        "title": "Unemployment and output in the United States",
        "subtitle": "Unemployment rate as a share of the labour force, and GDP in dollars and at constant prices as an index with 1929 = 100, yearly, 1925 to 1941",
        "note": [
            "The unemployment rate of these years is an estimate made afterwards, as the monthly survey behind the modern rate started in 1940. People on public relief work count as unemployed in it.",
            "GDP at constant prices is GDP in dollars divided by the GDP deflator of the same database.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Unemployment", line("Unemployment rate", economy, {"Unemployment": "Unemployment rate"}, "percent", 4, area=True)),
            tab("Output", line("GDP at constant prices and in dollars", economy, {"Real GDP": "At constant prices", "Nominal GDP": "In dollars"}, "number", 1)),
        ],
    }

    years = pd.DataFrame(
        {
            "After 1929": since(money["M2"], "1929", "1935"),
            "After 2007": since(money["M2"], "2007", "2013"),
            "Unemployment after 1929": list(unemployment.loc["1929":"1935"]),
            "Unemployment after 2007": list(unemployment.loc["2007":"2013"]),
        },
        index=range(7),
    )
    months = pd.DataFrame(
        {
            "After September 1929": since(price, "1929-09", "1935-09"),
            "After October 2007": since(price, "2007-10", "2013-10"),
        },
        index=range(73),
    )
    out["bh-then-now"] = {
        "type": "tabs",
        "title": "Two US banking crises, before and after deposit insurance",
        "subtitle": "Broad money (M2) by years since 1929 and since 2007, first year = 100; S&P Composite by months since its peaks of September 1929 and October 2007, peak = 100; unemployment rate by years since 1929 and 2007",
        "note": [
            "Year 0 is 1929 for one line and 2007 for the other, the last year before each banking crisis in the Global Macro Database. Both lines run for six years, to 1935 and to 2013.",
            "Share prices are monthly averages of daily closes, so the fall from the highest to the lowest month is smaller than the fall between the highest and lowest day.",
        ],
        "source": f"{GMDB_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Broad money", line("Broad money by years since the crisis began", years, {"After 1929": "After 1929", "After 2007": "After 2007"}, "number", 1, xname="Years")),
            tab("Share prices", line("S&P Composite by months since its peak", months, {"After September 1929": "After September 1929", "After October 2007": "After October 2007"}, "number", 1, xname="Months")),
            tab("Unemployment", line("Unemployment rate by years since the crisis began", years, {"Unemployment after 1929": "After 1929", "Unemployment after 2007": "After 2007"}, "percent", 4, xname="Years")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
