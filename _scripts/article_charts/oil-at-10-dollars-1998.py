"""The charts of /articles/oil-at-10-dollars-1998.

Writes assets/data/article-charts/oil-at-10-dollars-1998.json and nothing else.
All series come from the Finance Toolkit's Economics module (World Bank Pink Sheet), which
needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oil-at-10-dollars-1998.py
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

SLUG = "oil-at-10-dollars-1998"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK_SHEET = "World Bank, Commodity Price Data (The Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, **extra) -> dict:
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

    prices = months(economics.get_commodity_prices(commodity=["Crude oil Brent", "Copper", "Aluminum"]))
    real = months(economics.get_commodity_prices(commodity=["Crude oil Brent"], deflate_with="United States"))
    brent = prices["Crude oil Brent"]
    # no US consumer price index was published for October 2025: the middle of September and November
    deflator = (brent / real["Crude oil Brent"]).interpolate()
    real_brent = (brent / deflator).rename("Brent")

    # 1. The fall, Brent 1996 to 1998
    out["o98-fall"] = line(
        "Price of Brent crude oil",
        prices.loc["1996-01":"1998-12"],
        {"Crude oil Brent": "Brent"},
        "usd",
        2,
        area=True,
        subtitle="Average price of each month in US dollars per barrel, January 1996 to December 1998",
        markers=[{"x": "1997-07", "label": "Thai baht floated"}, {"x": "1997-11", "label": "OPEC in Jakarta"}],
        note=[
            "Each point is the average of a month, so the lows of single trading days are not in it. Brent is crude oil from the North Sea, the price most oil outside North America is traded against.",
            "Brent averaged $24.20 a barrel in October 1996, $19.00 in November 1997, when OPEC met in Jakarta, and $9.80 in December 1998.",
        ],
        source=PINK_SHEET,
    )

    # 2. Oil, copper and aluminium in the Asian crisis, 1997 to 1998
    base = prices.loc["1997-01":"1997-06"].mean()
    index = prices / base * 100
    out["o98-asia"] = line(
        "Prices of crude oil, copper and aluminium",
        index.loc["1997-01":"1998-12"],
        {"Crude oil Brent": "Brent crude oil", "Copper": "Copper", "Aluminum": "Aluminium"},
        "number",
        1,
        subtitle="Average price of each month in US dollars, January 1997 to December 1998, average of January to June 1997 = 100",
        markers=[{"x": "1997-07", "label": "Thai baht floated"}],
        note=[
            "Each price is set to 100 at its own average of the first half of 1997, before the crisis began, in dollars of the day. Copper and aluminium are London Metal Exchange prices, of grade A copper and of high-grade primary aluminium.",
            "In December 1998 Brent stood at 50, copper at 60 and aluminium at 78.",
        ],
        source=PINK_SHEET,
    )

    # 3. The recovery after the low, 1999 to 2000
    from_low = prices / prices.loc["1998-12"] * 100
    out["o98-cut"] = line(
        "Prices of crude oil, copper and aluminium after December 1998",
        from_low.loc["1998-12":"2000-12"],
        {"Crude oil Brent": "Brent crude oil", "Copper": "Copper", "Aluminum": "Aluminium"},
        "number",
        1,
        subtitle="Average price of each month in US dollars, December 1998 to December 2000, December 1998 = 100",
        markers=[{"x": "1999-04", "label": "OPEC cut"}],
        note=[
            "Each price is set to 100 in December 1998, the month Brent reached its low, in dollars of the day. OPEC agreed on 23 March 1999 to produce about 1.7 million barrels a day less from 1 April 1999, and Mexico, Norway, Oman and Russia pledged another 0.4 million.",
            "In December 1999 Brent stood at 261, copper at 120 and aluminium at 124.",
        ],
        source=PINK_SHEET,
    )

    # 4. The real price, 1970 to 2005 and 1970 to 2025
    real_frame = real_brent.to_frame()
    out["o98-real"] = {
        "type": "tabs",
        "title": "Price of Brent crude oil in dollars of December 2025",
        "subtitle": "Average price of each month in US dollars per barrel of December 2025",
        "note": [
            "The monthly prices are corrected for the rise in US consumer prices and shown in dollars of December 2025. No US consumer price index was published for October 2025, so that month is corrected with the middle of the index of September and November.",
            "In dollars of December 2025, Brent cost $19.40 a barrel in December 1998. The last months that were cheaper came before the oil embargo of October 1973. Brent cost $29.40 in April 2020 and $62.70 in December 2025.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab(
                "1970 to 2005",
                line(
                    "Price of Brent crude oil in dollars of December 2025",
                    real_frame.loc["1970-01":"2005-12"],
                    {"Brent": "Brent, real"},
                    "usd",
                    2,
                    area=True,
                    markers=[{"x": "1973-10", "label": "Oil embargo"}, {"x": "1986-07", "label": "1986 low"}, {"x": "1998-12", "label": "1998 low"}],
                ),
            ),
            tab(
                "1970 to 2025",
                line(
                    "Price of Brent crude oil in dollars of December 2025",
                    real_frame.loc["1970-01":"2025-12"],
                    {"Brent": "Brent, real"},
                    "usd",
                    2,
                    area=True,
                    markers=[{"x": "1998-12", "label": "1998 low"}, {"x": "2020-04", "label": "April 2020"}],
                ),
            ),
        ],
    }

    # 5. Then and Now: after OPEC's decision of November 2014 against November 1997
    compare = pd.DataFrame({"1997": after(real_brent, "1997-11"), "2014": after(real_brent, "2014-11")})
    compare.index.name = "months"
    out["o98-2014"] = line(
        "Real Brent price after November 1997 and November 2014",
        compare,
        {"1997": "From November 1997", "2014": "From November 2014"},
        "number",
        1,
        subtitle="Price corrected for US consumer prices, month of the OPEC meeting = 100, 36 months",
        xname="Months after the OPEC meeting",
        note=[
            "Both series are the monthly price of Brent corrected with US consumer prices, each set to 100 in the month OPEC decided to keep pumping: November 1997 in Jakarta and November 2014 in Vienna.",
            "The real price fell to about half by December 1998 and to about two fifths by January 2016. It was back above its level of November 1997 by August 1999, and in November 2017 it was still about a quarter below its level of November 2014.",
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
