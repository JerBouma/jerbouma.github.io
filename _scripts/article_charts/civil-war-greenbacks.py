"""The charts of /articles/civil-war-greenbacks.

Writes assets/data/article-charts/civil-war-greenbacks.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: US federal debt, deficits,
consumer prices, inflation and real GDP from the Global Macro Database, the dollar-pound rate
from the Bank of England's millennium dataset and the franc from the Global Macro Database.
None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/civil-war-greenbacks.py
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

SLUG = "civil-war-greenbacks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"

# the gold parity of the dollar and the pound before the war and after 1879
PARITY = 4.8665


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
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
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
    war = markers(("1861", "War begins"), ("1865", "War ends"))

    # 1. Federal debt and deficit to GDP, 1855 to 1880
    economics = Economics(start_date="1855-01-01", end_date="1880-12-31")
    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries=["United States"]))
    deficit = as_text(economics.get_government_deficit_to_gdp_ratio(countries=["United States"]))
    out["gbk-debt"] = {
        "type": "tabs",
        "title": "US federal debt and deficit",
        "subtitle": "Share of GDP, yearly, 1855 to 1880",
        "note": [
            "Federal government debt and the federal budget balance as a share of the economy's output in the same year. A negative balance is a deficit.",
            "The figures are for the Union, the states that stayed in the United States. The Confederacy's own debts and paper money are not in them.",
        ],
        "source": GMD,
        "tabs": [
            tab("Debt", line("Federal debt, share of GDP", debt.loc["1855":"1880"], {"United States": "Federal debt"}, "percent", area=True, markers=war)),
            tab("Budget balance", line("Federal budget balance, share of GDP", deficit.loc["1855":"1880"], {"United States": "Budget balance"}, "percent", kind="bar", markers=war)),
        ],
    }

    # 2. Dollars per pound, 1855 to 1880
    millennium = Economics(start_date="1850-01-01", end_date="2016-12-31")
    fx = as_text(millennium.get_millennium_of_macroeconomic_data(series="$/£ exchange rate"))
    pound = fx.loc["1855":"1880", ["$/£ exchange rate"]].copy()
    pound["Parity"] = PARITY
    out["gbk-pound"] = {
        **line(
            "US dollars per pound sterling",
            pound,
            {"$/£ exchange rate": "Dollars per pound", "Parity": "Gold parity"},
            "price",
            markers=markers(("1862", "Legal Tender Act"), ("1875", "Resumption Act"), ("1879", "Gold again")),
        ),
        "subtitle": "Yearly average, 1855 to 1880, with the gold parity of $4.87",
        "note": [
            "The pound could be exchanged for gold throughout, so the price of a pound in dollars measures how far the paper dollar stood below gold. At the gold parity a pound cost $4.87.",
            "These are yearly averages. In the worst weeks of the summer of 1864 a gold dollar cost more than $2.50 in greenbacks, and the pound far more than its 1864 average of about $10.",
        ],
        "source": BOE,
    }

    # 3. Consumer prices and inflation
    long_run = Economics(start_date="1850-01-01", end_date="2025-12-31")
    cpi = as_text(long_run.get_consumer_price_index(countries=["United States"], period="yearly"))
    inflation = as_text(long_run.get_inflation_rate(countries=["United States"], period="yearly"))
    level = cpi / cpi.loc["1860"] * 100
    names = {"United States": "Consumer prices"}
    events = markers(("1862", "Greenbacks"), ("1865", "War ends"), ("1879", "Gold again"))
    out["gbk-prices"] = {
        "type": "tabs",
        "title": "US consumer prices",
        "subtitle": "Price level with 1860 = 100, and yearly inflation, 1855 to 1880 and 1855 to 2025",
        "note": [
            "Inflation is the change in the average level of consumer prices against the year before. For the war years the index is built mainly from prices in the Northern states.",
            "The database repeats the index of the year before in 1860, 1872 and 1879, so the inflation of those years shows as 0. 1860, the base year, is therefore the level of 1859.",
            "In 2025 consumer prices were about 32 times their level of 1879, the year the dollar became exchangeable for gold again.",
        ],
        "source": GMD,
        "tabs": [
            tab("Price level, 1855 to 1880", line("Consumer prices, 1860 = 100", level.loc["1855":"1880"], names, "number", 1, area=True, markers=events)),
            tab("Inflation, 1855 to 1880", line("Inflation", inflation.loc["1855":"1880"], {"United States": "Inflation"}, "percent", kind="bar", markers=events)),
            tab("Inflation, 1855 to 2025", line("Inflation", inflation.loc["1855":"2025"], {"United States": "Inflation"}, "percent", area=True, markers=events)),
        ],
    }

    # 4. Output and prices on the way back, 1865 to 1880
    gdp = as_text(economics.get_gross_domestic_product(inflation_adjusted=True, countries=["United States"]))
    back = pd.DataFrame(
        {
            "gdp": gdp.loc["1865":"1880", "United States"] / gdp.loc["1865", "United States"] * 100,
            "cpi": cpi.loc["1865":"1880", "United States"] / cpi.loc["1865", "United States"] * 100,
        }
    )
    out["gbk-growth"] = {
        **line(
            "US real GDP and consumer prices",
            back,
            {"gdp": "Real GDP", "cpi": "Consumer prices"},
            "number",
            1,
            markers=markers(("1868", "Contraction stops"), ("1875", "Resumption Act"), ("1879", "Gold again")),
        ),
        "subtitle": "Yearly, 1865 to 1880, 1865 = 100",
        "note": [
            "Real GDP is the total output of the economy at constant prices, not output per person. Both series are set to 100 in 1865, the last year of the war.",
        ],
        "source": GMD,
    }

    # 5. The dollar from 1860 and the French franc from 1913, by years from the year before the war
    franc = as_text(Economics(start_date="1913-01-01", end_date="1932-12-31").get_exchange_rates(countries=["France"], period="yearly", gmdb_source=True, rounding=8))
    dollar = PARITY / fx.loc["1860":"1879", "$/£ exchange rate"] * 100
    french = franc.loc["1913", "France"] / franc.loc["1913":"1932", "France"] * 100
    side = pd.DataFrame({"us": dollar.values, "fr": french.values}, index=[str(year) for year in range(20)])
    out["gbk-franc"] = {
        **line(
            "Paper money against gold",
            side,
            {"us": "US dollar from 1860", "fr": "French franc from 1913"},
            "number",
            1,
            xname="Years from the year before the war",
        ),
        "subtitle": "Value against a currency tied to gold, yearly, by years from 1860 and 1913, year 0 = 100",
        "note": [
            "The dollar's value is the gold parity of $4.87 per pound divided by the price of a pound in dollars. The franc's value is the price of a dollar in francs in 1913 divided by its price in each year. Both are 100 when the currency is worth its pre-war amount of gold.",
            "Year 0 is 1860 for the United States and 1913 for France, the last year before each war. France fixed the franc at about a fifth of its old gold value in practice from late 1926 and by law on 25 June 1928.",
        ],
        "source": f"{BOE}; {GMD}",
    }
    return out


def main():
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT} ({len(data['charts'])} charts)")


if __name__ == "__main__":
    main()
