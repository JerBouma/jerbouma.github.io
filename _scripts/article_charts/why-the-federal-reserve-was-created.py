"""The charts of /articles/why-the-federal-reserve-was-created.

Writes assets/data/article-charts/why-the-federal-reserve-was-created.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/why-the-federal-reserve-was-created.py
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

SLUG = "why-the-federal-reserve-was-created"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def by_year(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [int(str(year)) for year in frame.index]
    return frame


def line(title, frame, names, fmt, digits=1, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def years_after(series: pd.Series, start: int, years: int = 6) -> pd.Series:
    """A yearly series from a start year onwards, by year since then, with the start year = 100."""
    after = series.loc[start : start + years]
    return pd.Series((after / after.iloc[0] * 100).values, index=range(len(after)))


def charts() -> dict:
    economics = Economics(start_date="1800-01-01", end_date="1940-12-31")
    countries = ["United States", "United Kingdom", "Canada"]
    out = {}

    # its own period: the second tab runs to 2025
    crises = by_year(Economics(start_date="1800-01-01", end_date="2025-12-31").get_banking_crisis(countries=countries))
    count = crises.cumsum()
    names = {country: country for country in countries}
    title = "Banking crises in the United States, the United Kingdom and Canada"
    out["fed-crises"] = {
        "type": "tabs",
        "title": title,
        "subtitle": "Number of years with a banking crisis since 1800, running total, yearly, 1800 to 1940 and, in the second tab, to 2025",
        "note": [
            "A year counts when the Global Macro Database marks it as a banking crisis. For the United States those years are 1814, 1825, 1837, 1841, 1857, 1861, 1873, 1884, 1890, 1907, 1930, 1984, 1990 and 2007.",
            "The panic of 1893 is not marked, although most histories count it among the three panics that spread across the whole country, with 1873 and 1907. Counting it makes eleven years up to 1907 instead of ten.",
            "A crisis that lasted several years, such as the one that began in 1930, is marked in its first year only. The series for Canada ends in 2020.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("1800 to 1940", line(f"{title}, 1800 to 1940", count.loc[1800:1940], names, "plain", 0)),
            tab("1800 to 2025", line(f"{title}, 1800 to 2025", count.loc[1800:2025], names, "plain", 0)),
        ],
    }

    money = by_year(economics.get_money_supply(countries=["United States"]))
    money.columns = [column[0] for column in money.columns]
    money["ratio"] = money["M2"] / money["M0"]
    before = money.loc[1880:1913]
    index = before[["M0", "M2"]] / before[["M0", "M2"]].loc[1880] * 100
    out["fed-money"] = {
        "type": "tabs",
        "title": "Money and cash in the United States",
        "subtitle": "Broad money (M2) per dollar of cash (M0), and both as an index (1880 = 100), yearly, 1880 to 1913",
        "note": [
            "M0 is the narrowest measure of money: notes and coin, including what banks keep as reserves. M2 adds the deposits people hold at banks. The ratio says how many dollars of money rest on one dollar of cash.",
            "The Global Macro Database joins several historical sources into one series, so single years are estimates. The rise over three decades is the part to read.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Money per dollar of cash", line("Broad money per dollar of cash in the United States", before, {"ratio": "M2 divided by M0"}, "ratio", 2, area=True)),
            tab("Money and cash", line("Broad money and cash in the United States", index, {"M2": "Broad money (M2)", "M0": "Cash (M0)"}, "number", 1)),
        ],
    }

    rates = by_year(economics.get_short_term_interest_rate(countries=["United States", "United Kingdom"], period="yearly")).loc[1870:1929]
    out["fed-rates"] = line(
        "Short-term interest rates in the United States and the United Kingdom", rates,
        {"United States": "United States", "United Kingdom": "United Kingdom"}, "percent", 4,
        subtitle="Average rate of each year, 1870 to 1929",
        note=[
            "The swing of a rate is measured as the average size of its change from one year to the next, up or down, in percentage points. From 1870 to 1913 that was 1.1 points for the United States and 0.6 points for the United Kingdom.",
            "These are yearly averages, so a few weeks of very expensive money barely show. In October 1907 the rate on overnight loans to stockbrokers reached 100%, in a year whose average here is 7.0%.",
        ],
        source=GMDB_SOURCE)

    shiller = Economics(start_date="1871-01-01", end_date="1940-12-31").get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shares = shiller.loc["1905-01":"1910-12", ["Price"]]
    unemployment = by_year(economics.get_unemployment_rate(countries=["United States"], period="yearly")).loc[1900:1913]
    out["fed-1907"] = {
        "type": "tabs",
        "title": "US share prices and unemployment around the panic of 1907",
        "subtitle": "S&P Composite index, monthly average of daily closes, January 1905 to December 1910; unemployment rate, yearly, 1900 to 1913",
        "note": [
            "The index is the S&P Composite as Robert Shiller carried it back to 1871 with the Cowles Commission's indices. Each month is the average of its daily closing prices, so the lowest single day was lower than the lowest month shown. From September 1906 the index had fallen 25.7% by September 1907, the month before the run, and 37.7% by November 1907.",
            "Unemployment before 1929 is an estimate made afterwards from employment and labour force figures, not a survey.",
        ],
        "source": f"{SHILLER_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("Share prices", line("US share prices", shares, {"Price": "S&P Composite"}, "number", 2)),
            tab("Unemployment", line("Unemployment rate of the United States", unemployment, {"United States": "United States"}, "percent", 4, area=True)),
        ],
    }

    broad = pd.DataFrame({"1907": years_after(money["M2"], 1907), "1929": years_after(money["M2"], 1929)})
    ratio = pd.DataFrame({"1907": money["ratio"].loc[1907:1913].values, "1929": money["ratio"].loc[1929:1935].values}, index=range(7))
    out["fed-then-now"] = {
        "type": "tabs",
        "title": "US money after the banking crises of 1907 and 1930",
        "subtitle": "Broad money (M2) with 1907 and 1929 set to 100, and broad money per dollar of cash (M0), yearly, six years from 1907 and from 1929",
        "note": [
            "Year 0 is 1907 for one line and 1929 for the other, the last year before the banking crisis that the database dates to 1930.",
            "Cash (M0) grew 20.1% between 1929 and 1933 while broad money fell 33.5%. The fall came from deposits: banks failed and people held notes instead.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Broad money", line("US broad money after 1907 and 1929", broad, {"1907": "From 1907", "1929": "From 1929"}, "number", 1, xname="Years after 1907 and 1929")),
            tab("Money per dollar of cash", line("US broad money per dollar of cash after 1907 and 1929", ratio, {"1907": "From 1907", "1929": "From 1929"}, "ratio", 2, xname="Years after 1907 and 1929")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
