"""The charts of /articles/coffee-price-spike-1977.

Writes assets/data/article-charts/coffee-price-spike-1977.json and nothing else.
All series come from the Finance Toolkit's Economics module (World Bank Pink Sheet), which
needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/coffee-price-spike-1977.py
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

SLUG = "coffee-price-spike-1977"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK_SHEET = "World Bank, Commodity Price Data (The Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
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


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def around(series: pd.Series, month: str, after: int = 60) -> pd.Series:
    """The series from a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + after + 1]
    window = (window / series.loc[month] * 100).reset_index(drop=True)
    return window.reindex(range(after + 1))


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    prices = months(economics.get_commodity_prices(commodity=["Coffee Arabica", "Coffee Robusta", "Tea avg 3 auctions"]))
    real = months(economics.get_commodity_prices(commodity=["Coffee Arabica"], deflate_with="United States"))
    arabica = prices["Coffee Arabica"]
    # no US consumer price index was published for October 2025: the middle of September and November
    deflator = (arabica / real["Coffee Arabica"]).interpolate()
    real_arabica = arabica / deflator

    frost = [{"x": "1975-07", "label": "Frost"}]

    # 1. The frost and the price
    out["cf77-price"] = line(
        "Coffee prices",
        prices.loc["1974-01":"1979-12"],
        {"Coffee Arabica": "Arabica", "Coffee Robusta": "Robusta"},
        "ratio",
        2,
        subtitle="Average price of each month in US dollars per kilogram, January 1974 to December 1979",
        markers=frost,
        note=[
            "Each point is the average of a month, so the highs of single trading days are not in it. Arabica is the International Coffee Organization's price of other mild arabicas, mostly from Central America, and robusta its price of robusta, mostly from Africa and Asia.",
            "Arabica averaged $1.23 a kilogram in June 1975, the month before the frost, and $7.00 in April 1977. Robusta went from $1.09 to $6.88 over the same months.",
        ],
        source=PINK_SHEET,
    )

    # 2. Coffee against tea
    index = prices / prices.loc["1975-01":"1975-06"].mean() * 100
    out["cf77-tea"] = line(
        "Prices of coffee and tea",
        index.loc["1974-01":"1979-12"],
        {"Coffee Arabica": "Arabica coffee", "Tea avg 3 auctions": "Tea"},
        "number",
        1,
        subtitle="Average price of each month in US dollars, January 1974 to December 1979, average of January to June 1975 = 100",
        markers=frost,
        note=[
            "Each price is set to 100 at its own average of the first half of 1975, before the frost. The prices are in dollars of the day.",
            "Tea is the average of the auctions in Colombo, Kolkata and Mombasa.",
        ],
        source=PINK_SHEET,
    )

    # 3. The fall: real arabica 1970 to 1990
    real_frame = pd.DataFrame({"Arabica": real_arabica})
    out["cf77-real"] = line(
        "Arabica price in dollars of December 2025",
        real_frame.loc["1970-01":"1990-12"],
        {"Arabica": "Arabica"},
        "ratio",
        2,
        area=True,
        subtitle="Average price of each month in US dollars per kilogram of December 2025, January 1970 to December 1990",
        markers=frost + [{"x": "1980-10", "label": "Quotas return"}, {"x": "1986-02", "label": "Quotas suspended"}, {"x": "1989-07", "label": "Quotas end"}],
        note=[
            "The monthly prices are corrected for the rise in US consumer prices and shown in dollars of December 2025.",
            "The International Coffee Agreement's export quotas were suspended from 1 October 1972 to 30 September 1980, so through the whole boom no country was held to a quota. They were suspended again from 18 February 1986 to 5 October 1987 and ended on 4 July 1989.",
        ],
        source=PINK_SHEET,
    )

    # 4. Then and Now: the frost of 2021, and the real price up to December 2025
    compare = pd.DataFrame({"1975": around(real_arabica, "1975-06"), "2021": around(real_arabica, "2021-06")})
    compare.index.name = "months"
    long_run = real_frame.loc["1960-01":"2025-12"]
    out["cf77-2021"] = {
        "type": "tabs",
        "title": "Arabica after the frosts of 1975 and 2021",
        "subtitle": "Real price, month before the frost = 100, to December 2025; and since 1960 in dollars of December 2025",
        "note": [
            "Both series are corrected for the rise in US consumer prices. June 1975 and June 2021 are the last months before the frosts of 18 July 1975 and 20 July 2021. No US consumer price index was published for October 2025, so that month is corrected with the middle of the index of September and November.",
            "In dollars of December 2025, arabica cost $37.81 a kilogram in April 1977, $9.19 in February 2025 and $8.40 in December 2025.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab(
                "From the frost",
                line(
                    "Real arabica price after the frosts",
                    compare,
                    {"1975": "From June 1975", "2021": "From June 2021"},
                    "number",
                    1,
                    xname="Months after the month before the frost",
                ),
            ),
            tab(
                "1960 to 2025, real",
                line(
                    "Arabica price in dollars of December 2025",
                    long_run,
                    {"Arabica": "Arabica"},
                    "ratio",
                    2,
                    area=True,
                    markers=[{"x": "1975-07", "label": "Frost 1975"}, {"x": "2021-07", "label": "Frost 2021"}],
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
