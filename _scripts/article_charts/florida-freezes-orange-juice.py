"""The charts of /articles/florida-freezes-orange-juice.

Writes assets/data/article-charts/florida-freezes-orange-juice.json and nothing else.
The US consumer price index comes from the Finance Toolkit's Economics module. The average
retail price of frozen concentrated orange juice (Bureau of Labor Statistics, series
APU0000713111) is not in the Toolkit yet (requested in .claude/automation/toolkit-gaps.md as
economics.get_average_prices), so until then this script reads it from FRED, with the key in
FRED_API_KEY.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/florida-freezes-orange-juice.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "florida-freezes-orange-juice"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BLS = "US Bureau of Labor Statistics, Average Price Data (series APU0000713111)"
BLS_CPI = "US Bureau of Labor Statistics, Average Price Data (series APU0000713111) and consumer price index"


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


def orange_juice() -> pd.Series:
    """US city average price of a 12-ounce can of frozen orange juice concentrate, per 16 ounces."""
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": "APU0000713111", "api_key": os.environ["FRED_API_KEY"], "file_type": "json"},
        timeout=90,
    )
    response.raise_for_status()
    observations = response.json()["observations"]
    price = pd.Series(
        {row["date"][:7]: (float(row["value"]) if row["value"] != "." else np.nan) for row in observations}
    )
    return price.loc["1980-01":"2025-12"]


def after(series: pd.Series, month: str, length: int) -> pd.Series:
    """The series from a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + length + 1]
    return (window / series.loc[month] * 100).reset_index(drop=True).reindex(range(length + 1))


def charts() -> dict:
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31")
    out = {}

    price = orange_juice()
    cpi = economics.get_consumer_price_index(countries="United States", period="monthly")["United States"]
    cpi.index = cpi.index.astype(str)
    # no price or consumer price index was published for October 2025: the middle of September and November
    price = price.interpolate()
    cpi = cpi.loc["1980-01":"2025-12"].interpolate()
    real = (price * cpi.loc["2025-12"] / cpi).rename("Real")
    frame = pd.DataFrame({"Price": price, "Real": real})

    freezes = [
        {"x": "1981-01", "label": "Freeze"},
        {"x": "1983-12", "label": "Christmas freeze"},
        {"x": "1985-01", "label": "Freeze"},
        {"x": "1989-12", "label": "Christmas freeze"},
    ]

    # 1. The price after the freezes, 1980 to 1991
    out["oj-freeze"] = line(
        "Retail price of frozen orange juice in the United States",
        frame.loc["1980-01":"1991-12"],
        {"Price": "Frozen orange juice concentrate"},
        "ratio",
        2,
        area=True,
        subtitle="US city average price in US dollars per 16 ounces, January 1980 to December 1991",
        markers=freezes,
        note=[
            "The Bureau of Labor Statistics collects the price of a 12-ounce can of frozen concentrated orange juice in shops across the United States every month and publishes it per 16 ounces. Prices are in dollars of the day.",
            "The can cost $1.12 in December 1980 and $1.47 in October 1981, $1.38 in December 1983 and $1.82 in December 1985, and $1.80 in December 1989 and $2.29 in July 1990.",
        ],
        source=BLS,
    )

    # 2. The real price, 1980 to 2000 and 1980 to 2025
    out["oj-real"] = {
        "type": "tabs",
        "title": "Retail price of frozen orange juice in dollars of December 2025",
        "subtitle": "US city average price per 16 ounces, corrected for US consumer prices, dollars of December 2025",
        "note": [
            "The monthly price is corrected for the rise in US consumer prices and shown in dollars of December 2025. No price and no consumer price index were published for October 2025, so that month uses the middle of September and November.",
            "In dollars of December 2025 the can cost $5.69 in July 1990, $3.14 in February 1998 and $4.82 in December 2025.",
        ],
        "source": BLS_CPI,
        "tabs": [
            tab(
                "1980 to 2000",
                line(
                    "Retail price of frozen orange juice in dollars of December 2025",
                    frame.loc["1980-01":"2000-12"],
                    {"Real": "Frozen orange juice concentrate, real"},
                    "ratio",
                    2,
                    area=True,
                    markers=[{"x": "1990-07", "label": "1990 high"}],
                ),
            ),
            tab(
                "1980 to 2025",
                line(
                    "Retail price of frozen orange juice in dollars of December 2025",
                    frame.loc["1980-01":"2025-12"],
                    {"Real": "Frozen orange juice concentrate, real"},
                    "ratio",
                    2,
                    area=True,
                    markers=[{"x": "1990-07", "label": "1990 high"}, {"x": "2022-09", "label": "Hurricane Ian"}],
                ),
            ),
        ],
    }

    # 3. Then and Now: after the Christmas freeze of 1989 and after Hurricane Ian
    compare = pd.DataFrame({"1989": after(real, "1989-12", 39), "2022": after(real, "2022-09", 39)})
    compare.index.name = "months"
    out["oj-2022"] = line(
        "Real retail price of frozen orange juice after December 1989 and September 2022",
        compare,
        {"1989": "From December 1989 (freeze)", "2022": "From September 2022 (Hurricane Ian)"},
        "number",
        1,
        subtitle="Price corrected for US consumer prices, month of the shock = 100, 39 months",
        xname="Months after the shock",
        note=[
            "Both lines are the monthly US city average price of frozen orange juice concentrate, corrected with US consumer prices and set to 100 in the month of the shock: December 1989, the month of the Christmas freeze, and September 2022, when Hurricane Ian crossed Florida's citrus belt. The second line ends in December 2025, 39 months later.",
            "After the freeze the real price rose to about 123 within seven months and was back below 100 two years later. After the hurricane it kept rising, to about 159 in December 2025.",
        ],
        source=BLS_CPI,
    )
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
