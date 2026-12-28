"""The charts of /articles/sugar-price-spike-1974.

Writes assets/data/article-charts/sugar-price-spike-1974.json and nothing else.
All series come from the Finance Toolkit's Economics module (World Bank Pink Sheet), which
needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sugar-price-spike-1974.py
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

SLUG = "sugar-price-spike-1974"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK_SHEET = "World Bank, Commodity Price Data (The Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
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


def after(series: pd.Series, month: str, length: int = 36) -> pd.Series:
    """The series from a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + length + 1]
    return (window / series.loc[month] * 100).reset_index(drop=True).reindex(range(length + 1))


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    prices = months(
        economics.get_commodity_prices(commodity=["Sugar world", "Sugar US", "Wheat US HRW", "Crude oil average"])
    )
    real = months(economics.get_commodity_prices(commodity=["Sugar world"], deflate_with="United States"))
    sugar = prices["Sugar world"]
    # no US consumer price index was published for October 2025: the middle of September and November
    deflator = (sugar / real["Sugar world"]).loc["1970-01":].interpolate()
    real_sugar = (sugar.loc["1970-01":] / deflator).rename("Sugar")

    # 1. The rise and the fall, world price 1972 to 1976
    out["sg74-price"] = line(
        "World sugar price",
        prices.loc["1972-01":"1976-12"],
        {"Sugar world": "World sugar"},
        "ratio",
        2,
        area=True,
        subtitle="Average price of each month in US dollars per kilogram, January 1972 to December 1976",
        markers=[{"x": "1974-11", "label": "Ford's appeal"}],
        note=[
            "Each point is the average of a month, so the highs of single trading days are not in it. The world price is the International Sugar Agreement price of raw sugar, delivered free on board at Caribbean ports.",
            "Sugar averaged $0.22 a kilogram in November 1973, $1.24 in November 1974 and $0.30 in November 1975. The World Bank gives these prices to the cent, so small moves in the early 1970s show as steps.",
        ],
        source=PINK_SHEET,
    )

    # 2. The US price against the world price, 1965 to 1979
    out["sg74-us"] = line(
        "Sugar prices in the United States and the world market",
        prices.loc["1965-01":"1979-12"],
        {"Sugar US": "United States", "Sugar world": "World market"},
        "ratio",
        2,
        subtitle="Average price of each month in US dollars per kilogram, January 1965 to December 1979",
        markers=[{"x": "1975-01", "label": "US quotas end"}],
        note=[
            "The US price is the price of raw sugar delivered to New York, set under the quota system of the Sugar Act until the quotas ended on 31 December 1974. The world price is raw sugar free on board at Caribbean ports.",
            "From 1965 to 1971 the US price averaged about two and a half times the world price. In 1974 both averaged about $0.65 a kilogram.",
        ],
        source=PINK_SHEET,
    )

    # 3. Sugar against wheat and oil, 1972 to 1977
    index = prices / prices.loc["1972-01":"1972-12"].mean() * 100
    out["sg74-boom"] = line(
        "Prices of sugar, wheat and crude oil",
        index.loc["1972-01":"1977-12"],
        {"Sugar world": "Sugar", "Wheat US HRW": "Wheat", "Crude oil average": "Crude oil"},
        "number",
        1,
        subtitle="Average price of each month in US dollars, January 1972 to December 1977, average of 1972 = 100",
        markers=[{"x": "1973-10", "label": "Oil embargo"}],
        note=[
            "Each price is set to 100 at its own average of 1972, in dollars of the day. Wheat is US hard red winter wheat and crude oil the average of Brent, Dubai and West Texas Intermediate.",
            "At their highs, sugar stood at about 7.7 times its average of 1972 (November 1974), wheat at about 3.2 times (February 1974) and crude oil at about 7 times (January 1974). In December 1977 sugar was back at about 1.1 times, wheat at 1.6 and oil at 6.9.",
        ],
        source=PINK_SHEET,
    )

    # 4. The real price, 1970 to 1985 and 1970 to 2025
    real_frame = real_sugar.to_frame()
    out["sg74-real"] = {
        "type": "tabs",
        "title": "World sugar price in dollars of December 2025",
        "subtitle": "Average price of each month in US dollars per kilogram of December 2025",
        "note": [
            "The monthly prices are corrected for the rise in US consumer prices and shown in dollars of December 2025. No US consumer price index was published for October 2025, so that month is corrected with the middle of the index of September and November.",
            "In dollars of December 2025, sugar cost $7.80 a kilogram in November 1974, $3.40 in October 1980, $0.96 in January 2011 and $0.32 in December 2025.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab(
                "1970 to 1985",
                line(
                    "World sugar price in dollars of December 2025",
                    real_frame.loc["1970-01":"1985-12"],
                    {"Sugar": "World sugar, real"},
                    "ratio",
                    2,
                    area=True,
                    markers=[{"x": "1974-11", "label": "1974 high"}, {"x": "1980-10", "label": "1980 high"}],
                ),
            ),
            tab(
                "1970 to 2025",
                line(
                    "World sugar price in dollars of December 2025",
                    real_frame.loc["1970-01":"2025-12"],
                    {"Sugar": "World sugar, real"},
                    "ratio",
                    2,
                    area=True,
                    markers=[{"x": "1974-11", "label": "1974 high"}, {"x": "2011-01", "label": "2011 high"}],
                ),
            ),
        ],
    }

    # 5. Then and Now: the rise of 2009 to 2011 against 1974
    compare = pd.DataFrame({"1973": after(real_sugar, "1973-12"), "2008": after(real_sugar, "2008-12")})
    compare.index.name = "months"
    out["sg74-2009"] = line(
        "Real world sugar price after December 1973 and December 2008",
        compare,
        {"1973": "From December 1973", "2008": "From December 2008"},
        "number",
        1,
        subtitle="Price corrected for US consumer prices, month before the rise = 100, 36 months",
        xname="Months after the month before the rise",
        note=[
            "Both series are the monthly world price of raw sugar corrected with US consumer prices, each set to 100 in the month before its rise began: December 1973 and December 2008.",
            "The real price rose to about 4.3 times its level of December 1973 by November 1974, and to about 2.4 times its level of December 2008 by January 2011.",
        ],
        source=PINK_SHEET,
    )
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
