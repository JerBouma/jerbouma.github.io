"""The charts of /articles/bank-restriction-act-1797.

Writes assets/data/article-charts/bank-restriction-act-1797.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bank-restriction-act-1797.py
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

SLUG = "bank-restriction-act-1797"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"

NAMES = {
    "Bank of England Balance sheet (% of nominal GDP)": "Balance sheet to GDP",
    "Nominal UK GDP at market prices": "Nominal GDP",
    "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders": "Real GDP",
    "GDP deflator at market prices": "Deflator",
    "Coin in circulation outside the Bank of England": "Coin",
    "Consumer price index": "Consumer prices",
    "Consumer price inflation": "Inflation",
    "Earnings per head": "Earnings",
    "Consols / long-term government bond yields": "Consol yield",
    "Bank Rate (%, calendar year average)": "Bank Rate",
    "$/£ exchange rate": "Dollars per pound",
}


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


def millennium() -> pd.DataFrame:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(series=list(NAMES))
    data.index = data.index.astype(str)
    data = data[list(NAMES)].rename(columns=NAMES)
    # the share is published against the nominal GDP of Great Britain and Northern Ireland,
    # so multiplying by that GDP gives the balance sheet back in millions of pounds
    data["Balance sheet"] = data["Balance sheet to GDP"] * data["Nominal GDP"]
    return data


def since(series: pd.Series, start: str, end: str, length: int) -> list:
    """The series as an index with its first year at 100, padded with gaps to the same length."""
    part = list(series.loc[start:end] / series.loc[start] * 100)
    return part + [np.nan] * (length - len(part))


def to_2025(prices: pd.Series) -> pd.Series:
    """The millennium consumer price index, which ends in 2016, continued with the yearly
    changes of the United Kingdom's consumer prices in the Global Macro Database."""
    economics = Economics(start_date="2015-01-01", end_date="2025-12-31")
    recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
    recent.index = recent.index.astype(str)
    return pd.concat([prices.loc[:"2016"], recent.loc["2017":] / recent.loc["2016"] * prices.loc["2016"]])


def charts() -> dict:
    data = millennium()
    out = {}

    bank = data.loc["1790":"1825"]
    out["br-bank"] = {
        "type": "tabs",
        "title": "Balance sheet of the Bank of England",
        "subtitle": "Total assets in millions of pounds and as a share of nominal GDP, end of February of each year, 1790 to 1825",
        "note": [
            "The dataset publishes the balance sheet as a share of the nominal GDP of Great Britain and Northern Ireland. The amount in pounds is that share times the same GDP series.",
            "It is the consolidated balance sheet, without the Bank's own notes that lay in its tills, and it is drawn up at the end of February. The figure for 1797 is therefore the position in the days around the suspension.",
            "Country banks issued notes of their own, which are not on this balance sheet.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("In pounds", line("Balance sheet of the Bank of England in millions of pounds", bank, {"Balance sheet": "Balance sheet (£ million)"}, "number", 1, area=True)),
            tab("Share of GDP", line("Balance sheet of the Bank of England as a share of GDP", bank, {"Balance sheet to GDP": "Balance sheet to GDP"}, "percent", 4, area=True)),
        ],
    }

    index = data[["Consumer prices", "Deflator", "Earnings"]]
    index = (index / index.loc["1797"] * 100).loc["1790":"1825"]
    out["br-prices"] = {
        "type": "tabs",
        "title": "Prices and earnings in the United Kingdom",
        "subtitle": "Consumer price index, GDP deflator and earnings per head as an index with 1797 = 100, and consumer price inflation per year, 1790 to 1825",
        "note": [
            "1797 is the year the Bank stopped paying gold. Consumer prices had fallen 10.0% in that year after the poor harvest of 1795, so measured from 1796 the rise to 1813 is 56% and not 73%.",
            "The consumer price index of these years is mostly food, which is why the harvests of 1799 and 1800 show so strongly. The GDP deflator covers everything produced and moves less.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Price level", line("Consumer price index and GDP deflator", index, {"Consumer prices": "Consumer prices", "Deflator": "GDP deflator"}, "number", 1)),
            tab("Yearly inflation", line("Consumer price inflation", data.loc["1790":"1825"], {"Inflation": "Consumer price inflation"}, "percent", 4, kind="bar")),
            tab("Earnings and prices", line("Earnings per head and the consumer price index", index, {"Consumer prices": "Consumer prices", "Earnings": "Earnings per head"}, "number", 1)),
        ],
    }

    out["br-yields"] = {
        "type": "line",
        "title": "Consol yield and Bank Rate",
        "subtitle": "Yield on 3% consols and the Bank of England's discount rate, yearly average, 1790 to 1825",
        "note": [
            "Consols were perpetual government bonds: they paid a fixed coupon and had no redemption date. The yield is the coupon divided by the market price.",
            "Bank Rate is the rate at which the Bank of England discounted bills. It stood at 5% in every year from 1720 to 1821.",
        ],
        "source": SOURCE,
        **{k: v for k, v in line("", data.loc["1790":"1825"], {"Consol yield": "Consol yield", "Bank Rate": "Bank Rate"}, "percent", 4).items() if k in ("x", "series", "format")},
    }

    after = data[["Consumer prices", "Earnings", "Real GDP"]]
    after = (after / after.loc["1813"] * 100).loc["1813":"1825"]
    long_run = to_2025(data["Consumer prices"])
    long_run = (long_run / long_run.loc["1797"] * 100).loc["1790":"2025"].to_frame("Consumer prices")
    out["br-return"] = {
        "type": "tabs",
        "title": "The return to gold in the United Kingdom",
        "subtitle": "Consumer price index, earnings per head and real GDP as an index with 1813 = 100, 1813 to 1825, and coin in circulation outside the Bank of England in millions of pounds at year end, 1790 to 1830; consumer prices with 1797 = 100, on a log scale, 1790 to 2025",
        "note": [
            "1813 is the year with the highest consumer prices of the period.",
            "Coin in circulation is an estimate. The gold coinage was renewed from 1817, the year the sovereign was introduced.",
            "The millennium dataset ends in 2016. From 2017 the consumer price index follows the yearly changes of the United Kingdom's consumer prices in the Global Macro Database.",
        ],
        "source": SOURCE + "; Global Macro Database",
        "tabs": [
            tab("Prices, earnings and output", line("Consumer price index, earnings per head and real GDP", after, {"Real GDP": "Real GDP", "Earnings": "Earnings per head", "Consumer prices": "Consumer prices"}, "number", 1)),
            tab("Coin in circulation", line("Coin in circulation outside the Bank of England", data.loc["1790":"1830"], {"Coin": "Coin (£ million)"}, "number", 1, area=True)),
            tab("1790 to 2025", line("Consumer price index, 1797 = 100", long_run, {"Consumer prices": "Consumer prices"}, "number", 1, log=True)),
        ],
    }

    length = 1822 - 1797 + 1
    years = pd.DataFrame(
        {
            "After 1797": since(data["Consumer prices"], "1797", "1822", length),
            "After 1914": since(data["Consumer prices"], "1914", "1931", length),
        },
        index=range(length),
    )
    later = data.loc["1914":"1931"]
    out["br-then-now"] = {
        "type": "tabs",
        "title": "Consumer prices after two suspensions of gold payments",
        "subtitle": "Consumer price index by years since the suspension, with 1797 = 100 (to 1822) and 1914 = 100 (to 1931); dollars per pound and the consol yield, yearly average, 1914 to 1931",
        "note": [
            "Year 0 is 1797 for the first line and 1914 for the second. The second line stops at year 17, which is 1931, the year the United Kingdom left gold again.",
            "The exchange rate is a yearly average, so 1925 and 1931 each mix months on gold and months off it.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Years since the suspension", line("Consumer price index, by years since the suspension", years, {"After 1797": "After 1797", "After 1914": "After 1914"}, "number", 1)),
            tab("Dollars per pound", line("Dollars per pound", later, {"Dollars per pound": "Dollars per pound"}, "ratio", 4, min=3)),
            tab("Consol yield", line("Yield on consols", later, {"Consol yield": "Consol yield"}, "percent", 4)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
