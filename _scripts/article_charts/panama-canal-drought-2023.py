"""The charts of /articles/panama-canal-drought-2023.

Writes assets/data/article-charts/panama-canal-drought-2023.json and nothing else.
No key needed: every series is IMF PortWatch's daily chokepoint transits, read with the Finance
Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panama-canal-drought-2023.py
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

SLUG = "panama-canal-drought-2023"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "IMF PortWatch, Daily Chokepoint Transit Calls and Trade Volume Estimates"
PANAMA = "Panama Canal"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def values(series, digits: int = 1) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def per_day(monthly: pd.DataFrame) -> pd.DataFrame:
    """Monthly totals divided by the number of days in each month."""
    days = pd.PeriodIndex(monthly.index.astype(str), freq="M").days_in_month
    return monthly.div(np.asarray(days), axis=0)


def charts() -> dict:
    economics = Economics(start_date="2019-01-01", end_date="2026-11-30")
    out = {}
    stats = {}

    week = economics.get_chokepoint_transits(chokepoints=PANAMA, transform="sma:7")
    week.index = week.index.astype(str)
    monthly = economics.get_chokepoint_transits(chokepoints=PANAMA, period="monthly")
    monthly.index = monthly.index.astype(str)
    cargo = economics.get_chokepoint_transits(chokepoints=PANAMA, period="monthly", measure="trade_volume")
    cargo.index = cargo.index.astype(str)
    month_day = per_day(monthly)
    base = month_day.loc["2022-01":"2022-12"].mean()

    # 1. Ships per day through the canal, 7-day average, January 2022 to December 2024
    daily = week["Total"].loc["2022-01-01":"2024-12-31"]
    stats["before"] = base["Total"]
    stats["low_7d"] = daily.min()
    stats["low_7d_date"] = daily.idxmin()
    stats["jan24"] = month_day.loc["2024-01", "Total"]
    out["pcd-ships"] = {
        "type": "line",
        "title": "Ships through the Panama Canal",
        "subtitle": "Ships passing the canal per day, 7-day average, January 2022 to December 2024",
        "note": [
            f"In 2022 an average of {stats['before']:.0f} ships a day passed the canal. In January 2024 it was {stats['jan24']:.0f}, and the lowest 7-day average was {stats['low_7d']:.0f}.",
            "PortWatch counts ships by their position signals, collected by satellite. The canal authority counts in its own way, with 34 to 36 transits on a normal day, so its numbers run a few ships above these.",
        ],
        "source": SOURCE,
        "x": list(daily.index),
        "series": [{"name": "Ships per day", "data": values(daily)}],
        "format": "number",
        "markers": markers(("2023-07-30", "Limit of 32 a day"), ("2023-11-03", "Deeper cuts"), ("2024-01-16", "Raised to 24")),
    }

    # 2. Ship types, ships per day in each month, 2022 average = 100
    types = {"Container": "Container ships", "Tanker": "Tankers", "Dry Bulk": "Bulk carriers"}
    typed = pd.DataFrame({t: month_day[t].loc["2022-01":"2024-12"] / base[t] * 100 for t in types})
    stats["types_jan24"] = typed.loc["2024-01"]
    stats["types_low"] = typed.loc["2023-11":"2024-03"].min()
    cargo_day = per_day(cargo)
    stats["cargo_jan24"] = cargo_day.loc["2024-01", "Total"] / cargo_day.loc["2022-01":"2022-12", "Total"].mean() * 100
    stats["ships_jan24"] = month_day.loc["2024-01", "Total"] / base["Total"] * 100
    out["pcd-types"] = {
        "type": "line",
        "title": "Ships through the Panama Canal by type",
        "subtitle": "Ships per day in each month, 2022 average = 100, January 2022 to December 2024",
        "note": [
            f"In 2022 about {base['Container']:.0f} container ships, {base['Tanker']:.0f} tankers and {base['Dry Bulk']:.0f} bulk carriers passed the canal on an average day. In January 2024 container ships were at {stats['types_jan24']['Container']:.0f}, tankers at {stats['types_jan24']['Tanker']:.0f} and bulk carriers at {stats['types_jan24']['Dry Bulk']:.0f}.",
            f"Tankers include the gas carriers. The cargo that passed fell about as much as the number of ships: in January 2024 it was {stats['cargo_jan24']:.0f} on the same scale, against {stats['ships_jan24']:.0f} for ships of all types.",
        ],
        "source": SOURCE,
        "x": list(typed.index),
        "series": [{"name": name, "data": values(typed[t], 0)} for t, name in types.items()],
        "format": "number",
        "markers": markers(("2023-08", "Limit of 32 a day"), ("2023-11", "Deeper cuts")),
    }

    # 3. Where it stands: all ships and bulk carriers per day, January 2019 to December 2025
    stands = month_day[["Total", "Dry Bulk"]].loc["2019-01":"2025-12"]
    stats["dec25"] = month_day.loc["2025-12"]
    stats["y2025"] = month_day.loc["2025-01":"2025-12"].mean()
    out["pcd-stands"] = {
        "type": "line",
        "title": "Ships through the Panama Canal, all ships and bulk carriers",
        "subtitle": "Ships per day in each month, January 2019 to December 2025",
        "note": [
            f"In 2022 the canal saw {base['Total']:.0f} ships a day and {base['Dry Bulk']:.1f} bulk carriers. In December 2025 it was {stats['dec25']['Total']:.1f} ships a day, of which {stats['dec25']['Dry Bulk']:.1f} bulk carriers; over all of 2025 {stats['y2025']['Total']:.1f} and {stats['y2025']['Dry Bulk']:.1f}.",
            "The jump in January 2020 is most likely a quirk of the count: the cargo that passed that month did not rise with it. Each month's count is divided by its number of days, so that short and long months compare.",
        ],
        "source": SOURCE,
        "x": list(stands.index),
        "series": [
            {"name": "All ships", "data": values(stands["Total"])},
            {"name": "Bulk carriers", "data": values(stands["Dry Bulk"])},
        ],
        "format": "number",
        "markers": markers(("2023-08", "Limit of 32 a day")),
    }

    # 4. Then and Now: 2023 against 2026, by month of the year
    def year(column, y, last="11"):
        s = month_day[column].loc[f"{y}-01":f"{y}-{last}"].reset_index(drop=True)
        return s

    stats["bulk_2026_sep_nov"] = month_day["Dry Bulk"].loc["2026-09":"2026-11"].mean()
    stats["bulk_2025_sep_nov"] = month_day["Dry Bulk"].loc["2025-09":"2025-11"].mean()
    stats["total_2026_sep_nov"] = month_day["Total"].loc["2026-09":"2026-11"].mean()
    stats["total_2025_sep_nov"] = month_day["Total"].loc["2025-09":"2025-11"].mean()
    stats["box_2026_sep_nov"] = month_day["Container"].loc["2026-09":"2026-11"].mean()
    stats["box_2025_sep_nov"] = month_day["Container"].loc["2025-09":"2025-11"].mean()
    stats["tanker_2026_apr_may"] = month_day["Tanker"].loc["2026-04":"2026-05"].mean()
    stats["tanker_2025_apr_may"] = month_day["Tanker"].loc["2025-04":"2025-05"].mean()
    stats["bulk_2026_apr_may"] = month_day["Dry Bulk"].loc["2026-04":"2026-05"].mean()
    stats["bulk_2025_apr_may"] = month_day["Dry Bulk"].loc["2025-04":"2025-05"].mean()

    def tab(label, column):
        return {
            "type": "line",
            "label": label,
            "title": f"{label} through the Panama Canal",
            "x": MONTHS[:11],
            "series": [
                {"name": "2023", "data": values(year(column, "2023"))},
                {"name": "2025", "data": values(year(column, "2025"))},
                {"name": "2026", "data": values(year(column, "2026"))},
            ],
            "format": "number",
        }

    out["pcd-again"] = {
        "type": "tabs",
        "title": "Ships through the Panama Canal in 2023, 2025 and 2026",
        "subtitle": "Ships per day in each month, January to November",
        "note": [
            f"From September to November 2026 about {stats['bulk_2026_sep_nov']:.1f} bulk carriers a day passed the canal, against {stats['bulk_2025_sep_nov']:.1f} in the same months of 2025, and {stats['box_2026_sep_nov']:.1f} container ships against {stats['box_2025_sep_nov']:.1f}. All ships together: {stats['total_2026_sep_nov']:.0f} a day against {stats['total_2025_sep_nov']:.0f}.",
            f"Tankers, which include the gas carriers, came first: in April and May 2026 about {stats['tanker_2026_apr_may']:.0f} passed a day, against {stats['tanker_2025_apr_may']:.0f} a year earlier. November 2026 is the last full month in the data, so every year ends there.",
        ],
        "source": SOURCE,
        "tabs": [tab("Bulk carriers", "Dry Bulk"), tab("Container ships", "Container"), tab("Tankers", "Tanker"), tab("All ships", "Total")],
    }

    for key, value in stats.items():
        print(key, value if not hasattr(value, "round") else value.round(2))
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
