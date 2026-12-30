"""The charts of /articles/english-inflation-history.

Writes assets/data/article-charts/english-inflation-history.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the consumer price index of the
Bank of England's millennium of macroeconomic data (1209 to 2016), the yearly consumer price
index of the United Kingdom in the Global Macro Database (to continue it to 2025) and the monthly
inflation rate of the United Kingdom (2013 to 2025). None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/english-inflation-history.py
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

SLUG = "english-inflation-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BOE_GMD = "Bank of England, A millennium of macroeconomic data (v3.1); Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) from 2017"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if extra.pop("area", False):
        for series in out["series"]:
            series["area"] = True
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def by_year(frame):
    frame = frame.copy()
    frame.index = frame.index.year if hasattr(frame.index, "year") else frame.index.astype(int)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1086-01-01")
    prices = by_year(economics.get_millennium_of_macroeconomic_data(series="Consumer price index"))["Consumer price index"]

    # the index ends in 2016: continue it with the yearly consumer price index of the United Kingdom
    recent_economics = Economics(start_date="2015-01-01", end_date="2025-12-31")
    recent = by_year(recent_economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly"))["United Kingdom"]
    level = pd.concat([prices.loc[:2016], recent.loc[2017:] / recent.loc[2016] * prices.loc[2016]])
    change = level.pct_change().dropna()

    # 1. Yearly change in prices, 1210 to 1500 and 1210 to 1913
    yearly = change.to_frame("Change")
    famine = markers(("1316", "Great Famine"), ("1348", "Black Death"))
    out["eih-harvest"] = {
        "type": "tabs",
        "title": "Yearly change in English consumer prices",
        "subtitle": "Change in the consumer price index on the year before, 1210 to 1500 and 1210 to 1913",
        "note": [
            "The index for these centuries is rebuilt by historians from the prices that estates, colleges and hospitals paid, for a basket that is mostly food. Bread and ale weigh far more in it than in a modern index, so a bad harvest moves it much more than it would move today's consumer price index.",
            "From 1210 to 1913 prices fell in 328 of the 704 years, and in about one year in four they moved by more than 10% up or down.",
        ],
        "source": BOE,
        "tabs": [
            tab("1210 to 1500", chart("Change in prices", yearly.loc[1210:1500], {"Change": "Change in prices"}, "percent", kind="bar", markers=famine)),
            tab(
                "1210 to 1913",
                chart("Change in prices", yearly.loc[1210:1913], {"Change": "Change in prices"}, "percent", kind="bar", markers=markers(("1316", "Great Famine"), ("1556", "Debased coin"), ("1800", "French wars"))),
            ),
        ],
    }

    # 2. Average yearly change in prices per decade, 1220s to 2010s
    decades = level.loc[1210:2019].groupby(level.loc[1210:2019].index // 10 * 10).mean()
    per_decade = ((decades / decades.shift(1)) ** (1 / 10) - 1).dropna()
    per_decade.index = [f"{decade}s" for decade in per_decade.index]
    out["eih-decades"] = {
        **chart(
            "Inflation in England by decade",
            per_decade.to_frame("Rate"),
            {"Rate": "Average yearly change in prices"},
            "percent",
            kind="bar",
            markers=markers(("1550s", "Price revolution"), ("1800s", "French wars"), ("1910s", "First World War"), ("1970s", "Oil shocks")),
        ),
        "subtitle": "Average yearly change in consumer prices from one decade to the next, 1220s to 2010s",
        "note": [
            "Each bar compares the average price level of a decade with that of the decade before and spreads the change over ten years. Averages of ten years take out most of the harvest swings of single years.",
            "From the 1220s to the 1890s six of the 68 decades averaged more than 2% a year, and in 21 prices fell. From the 1910s to the 2010s nine of the eleven decades averaged more than 2%.",
        ],
        "source": BOE_GMD,
    }

    # 3. The price level, 1209 to 1913 and 1209 to 2025, log axis
    index = (level / level.loc[1209] * 100).to_frame("Prices")
    wars = markers(("1316", "Great Famine"), ("1797", "Gold suspended"), ("1873", "Long deflation"))
    out["eih-level"] = {
        "type": "tabs",
        "title": "Consumer prices in England",
        "subtitle": "Consumer price index, 1209 = 100, log scale, 1209 to 1913 and 1209 to 2025",
        "note": [
            "On a log scale the same distance means the same percentage change, so a doubling looks the same in 1300 as in 1970.",
            "The index covers England up to the eighteenth century and the United Kingdom after that. From 2017 it moves with the yearly consumer price index of the United Kingdom.",
        ],
        "source": BOE_GMD,
        "tabs": [
            tab("1209 to 1913", chart("Consumer prices", index.loc[1209:1913], {"Prices": "Consumer prices"}, "number", 1, log=True, markers=wars)),
            tab(
                "1209 to 2025",
                chart("Consumer prices", index.loc[1209:2025], {"Prices": "Consumer prices"}, "number", 1, log=True, markers=markers(("1316", "Great Famine"), ("1797", "Gold suspended"), ("1931", "Gold left"))),
            ),
        ],
    }

    # 4. Yearly change in prices, 1900 to 2025
    out["eih-last"] = {
        **chart(
            "Yearly change in UK consumer prices",
            yearly.loc[1900:2025],
            {"Change": "Change in prices"},
            "percent",
            kind="bar",
            markers=markers(("1914", "First World War"), ("1931", "Gold left"), ("1975", "Oil shock")),
        ),
        "subtitle": "Change in the consumer price index on the year before, 1900 to 2025",
        "note": [
            "Prices fell in every year from 1926 to 1933, were flat in 1934 and rose in every calendar year from 1935 to 2025. Within a year the twelve-month rate did turn negative for a few months, in 1960 and in 2015.",
            "From 2017 the bars are the yearly change in the consumer price index of the United Kingdom in the Global Macro Database.",
        ],
        "source": BOE_GMD,
    }

    # 5. Then and Now: the twelve-month rate of UK consumer prices, monthly
    monthly_economics = Economics(start_date="2013-01-01", end_date="2025-12-31")
    monthly = monthly_economics.get_inflation_rate(countries=["United Kingdom"], period="monthly")
    monthly.index = [str(period) for period in monthly.index]
    monthly = monthly.astype(float)
    letters = markers(("2015-04", "First fall since 1960"))
    out["eih-2015"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United Kingdom",
        "subtitle": "Change in consumer prices on the same month a year earlier, monthly, 2013 to 2016 and 2013 to 2025",
        "note": [
            "This is the twelve-month rate of the consumer price index of the Office for National Statistics, the measure behind the Bank of England's 2% target. The Governor writes an open letter to the Chancellor when it is more than one percentage point away from the target.",
        ],
        "source": "Office for National Statistics, CPI annual rate, all items (D7G7)",
        "tabs": [
            tab("2013 to 2016", chart("Inflation", monthly.loc["2013-01":"2016-12"], {"United Kingdom": "Inflation"}, "percent", area=True, markers=letters)),
            tab("2013 to 2025", chart("Inflation", monthly.loc["2013-01":"2025-12"], {"United Kingdom": "Inflation"}, "percent", area=True, markers=markers(("2015-04", "First fall since 1960"), ("2022-10", "Energy prices")))),
        ],
    }

    return out


def main() -> None:
    out = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {len(out)} charts to {OUTPUT}")


if __name__ == "__main__":
    main()
