"""The charts of /articles/south-sea-bubble-1720.

Writes assets/data/article-charts/south-sea-bubble-1720.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/south-sea-bubble-1720.py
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

SLUG = "south-sea-bubble-1720"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"

SHARES = "Share prices"
YIELD = "Consols / long-term government bond yields"
BANK_RATE = "Bank Rate"
DEBT = "UK Public sector debt"
DEBT_TO_GDP = "UK Public sector debt (as a % of nominal GDP: measure 1)"
CPI = "Consumer price index"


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
    """Share prices, yields, Bank Rate and public debt of the United Kingdom per year, 1700 to 2016."""
    economics = Economics(start_date="1700-01-01", end_date="2016-12-31")
    data = economics.get_millennium_of_macroeconomic_data(series=[SHARES, YIELD, BANK_RATE, DEBT, DEBT_TO_GDP]).astype(float)
    data.index = data.index.astype(str)
    return data[[SHARES, YIELD, BANK_RATE, DEBT, DEBT_TO_GDP]]


def real_shares() -> pd.Series:
    """Share prices after consumer prices, 1719 = 100, yearly from 1700 to 2025.

    The millennium dataset runs to 2016. After that the share prices go on with the
    OECD index for the United Kingdom in December of each year (the dataset's own index
    is taken at the end of each year in this period) and consumer prices with the OECD
    yearly index, each chained to the level of 2016.
    """
    old = Economics(start_date="1700-01-01", end_date="2016-12-31").get_millennium_of_macroeconomic_data(series=[SHARES, CPI]).astype(float)
    old.index = old.index.astype(str)
    recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
    shares = recent.get_share_prices(period="monthly")["United Kingdom"].astype(float)
    shares.index = shares.index.astype(str)
    december = pd.Series({month[:4]: value for month, value in shares.items() if month.endswith("-12")})
    cpi = recent.get_consumer_price_index(period="yearly")["United Kingdom"].astype(float)
    cpi.index = cpi.index.astype(str)
    share_level = pd.concat([old[SHARES], old[SHARES].loc["2016"] * december.loc["2017":] / december.loc["2016"]])
    price_level = pd.concat([old[CPI], old[CPI].loc["2016"] * cpi.loc["2017":"2025"] / cpi.loc["2016"]])
    real = share_level / price_level
    return (real / real.loc["1719"] * 100).loc["1700":"2025"]


def prices() -> pd.DataFrame:
    """Consumer price index of France, the United Kingdom and the Netherlands per year, 1714 to 1725."""
    economics = Economics(start_date="1714-01-01", end_date="1725-12-31")
    cpi = economics.get_consumer_price_index(period="yearly")[["France", "United Kingdom", "Netherlands"]].astype(float)
    cpi.index = cpi.index.astype(str)
    return cpi.loc["1714":"1725"]


def since(series: pd.Series, start: str, years: int, index: bool = True) -> list:
    """The series from a starting year, as an index with that year at 100 or as it is."""
    position = series.index.get_loc(start)
    part = series.iloc[position : position + years + 1]
    return list(part / series.loc[start] * 100 if index else part)


def charts() -> dict:
    uk = millennium()
    cpi = prices()
    out = {}

    shares = pd.DataFrame({"Share prices": uk[SHARES] / uk[SHARES].loc["1719"] * 100})
    real = pd.DataFrame({"Share prices": real_shares()})
    out["ssb-shares"] = {
        "type": "tabs",
        "title": "Share prices in Britain",
        "subtitle": "Index of share prices, 1719 = 100, yearly, 1715 to 1725 and 1700 to 1850, and after consumer prices from 1700 to 2025",
        "note": [
            "Until 1810 the index is the unweighted average of the shares of six companies (Mirowski), with the South Sea Company, the Bank of England and the East India Company among them, as the average over each year. The peak within 1720 was far above the yearly average: in the monthly index of three companies in the same dataset the level of June 1720 is three times that of January.",
            "It is a price index without dividends. These companies paid most of their profit out, so a flat line between 1722 and 1800 still means that a shareholder was paid every year.",
            "From 1811 the dataset uses broader indices with other companies, so the level of 1840 is not the same six shares back at their price of 1720.",
            "The tab to 2025 divides share prices by consumer prices, on a logarithmic scale. The dataset ends in 2016; after that the line follows the OECD share price index for the United Kingdom in December of each year and the OECD consumer price index. Before inflation, share prices in December 2025 were about 2,200 times their average of 1720, and consumer prices about 200 times.",
        ],
        "source": BOE,
        "tabs": [
            tab("1715 to 1725", line("Share prices in Britain", shares.loc["1715":"1725"], {"Share prices": "Share prices"}, "number", 1)),
            tab("1700 to 1850", line("Share prices in Britain", shares.loc["1700":"1850"], {"Share prices": "Share prices"}, "number", 1, area=True)),
            tab("1700 to 2025", line("Share prices in Britain after inflation", real, {"Share prices": "Share prices"}, "number", 1, subtitle="Index of share prices divided by consumer prices, 1719 = 100, logarithmic scale, yearly, 1700 to 2025", log=True)),
        ],
    }

    debt = uk.loc["1700":"1730"]
    out["ssb-debt"] = {
        "type": "tabs",
        "title": "Public debt of Britain",
        "subtitle": "Public sector debt in millions of pounds and as a share of GDP, yearly, 1700 to 1730",
        "note": [
            "The share of GDP divides the debt by an estimate of nominal GDP that moves by 10% or more from one year to the next in this period, so the small ups and downs after 1712 come from the GDP estimate and the debt in pounds is the steadier line.",
            "The War of the Spanish Succession ran from 1701 to 1714.",
        ],
        "source": BOE,
        "tabs": [
            tab("In pounds", line("Public debt of Britain", debt, {DEBT: "Public debt"}, "number", 1, area=True)),
            tab("Share of GDP", line("Public debt of Britain as a share of GDP", debt, {DEBT_TO_GDP: "Public debt to GDP"}, "percent", 4, area=True)),
        ],
    }

    level = (cpi / cpi.loc["1717"] * 100).loc["1715":"1725"]
    inflation = cpi.pct_change().loc["1715":"1725"]
    countries = {"France": "France", "United Kingdom": "Britain", "Netherlands": "Netherlands"}
    out["ssb-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in France, Britain and the Netherlands",
        "subtitle": "Consumer price index, 1717 = 100, and its yearly change, 1715 to 1725",
        "note": [
            "Price indices of this period are built from a small basket in which grain weighs heavily, so one harvest moves them by 10% or more. French prices fell 31.3% in 1715 and 24.9% in 1717, before John Law's bank was large, which makes 1717 a low starting point.",
            "The three countries shared much of the same weather, so the gap between France and the other two says more than the French line alone.",
        ],
        "source": GMD,
        "tabs": [
            tab("Price level", line("Consumer prices in France, Britain and the Netherlands", level, countries, "number", 1, directLabels=False)),
            tab("Yearly change", line("Consumer price inflation in France and Britain", inflation, {"France": "France", "United Kingdom": "Britain"}, "percent", 4, kind="bar")),
        ],
    }

    rates = uk.loc["1703":"1740"]
    out["ssb-yields"] = line(
        "Long-term government bond yield and Bank Rate in Britain",
        rates,
        {YIELD: "Long-term yield", BANK_RATE: "Bank Rate"},
        "percent",
        4,
        subtitle="Yield on long-term government debt and Bank Rate, yearly, 1703 to 1740",
        note=[
            "From 1703 to 1726 the long-term yield is the rate at which the government sold its new long-term loans, which is why it moves in steps of half a percentage point and is the same for years in a row. From 1727 it is the market yield on the 3% perpetual annuities, as the average over the year.",
            "Bank Rate is the rate at which the Bank of England lent, at the end of each year.",
        ],
        source=BOE,
    )

    years = 10
    names = {"From 1719": "From 1719", "From 1842": "From 1842"}
    index = pd.DataFrame(
        {"From 1719": since(uk[SHARES], "1719", years), "From 1842": since(uk[SHARES], "1842", years)}, index=range(years + 1)
    )
    yields = pd.DataFrame(
        {"From 1719": since(uk[YIELD], "1719", years, index=False), "From 1842": since(uk[YIELD], "1842", years, index=False)},
        index=range(years + 1),
    )
    out["ssb-then-now"] = {
        "type": "tabs",
        "title": "Two share price booms in Britain",
        "subtitle": "Index of share prices with year 0 = 100, and the yield on long-term government debt, by years since 1719 and since 1842, yearly, to 1729 and 1852",
        "note": [
            "Year 0 is 1719 for the first line and 1842 for the second, the last year before share prices started to rise quickly.",
            "The two indices are built differently. The first is the average of six companies over each year. The second covers several hundred companies, weighted by their market value, at the end of each year, and railways are only a part of it. Railway shares alone rose and fell more than the line shows.",
        ],
        "source": BOE,
        "tabs": [
            tab("Share prices", line("Share prices in Britain, by years since the start", index, names, "number", 1, xname="Years since the start")),
            tab("Long-term yield", line("Long-term government bond yield, by years since the start", yields, names, "percent", 4, xname="Years since the start")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
