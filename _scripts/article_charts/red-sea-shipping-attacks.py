"""The charts of /articles/red-sea-shipping-attacks.

Writes assets/data/article-charts/red-sea-shipping-attacks.json and nothing else.
No key needed: every series is IMF PortWatch's daily chokepoint transits, read with the Finance
Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/red-sea-shipping-attacks.py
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

SLUG = "red-sea-shipping-attacks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "IMF PortWatch, Daily Chokepoint Transit Calls and Trade Volume Estimates"
BAB, SUEZ, CAPE, HORMUZ = "Bab el-Mandeb Strait", "Suez Canal", "Cape of Good Hope", "Strait of Hormuz"


def values(series, digits: int = 1) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def line(title, frame, names, fmt="number", digits=1, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def per_day(monthly: pd.DataFrame) -> pd.DataFrame:
    """Monthly totals divided by the number of days in each month."""
    days = pd.PeriodIndex(monthly.index.astype(str), freq="M").days_in_month
    return monthly.div(np.asarray(days), axis=0)


def charts() -> dict:
    economics = Economics(start_date="2019-01-01", end_date="2026-12-31")
    out = {}

    daily = economics.get_chokepoint_transits(chokepoints=[BAB, SUEZ, CAPE, HORMUZ])
    daily.index = daily.index.astype(str)
    week = economics.get_chokepoint_transits(chokepoints=[BAB, SUEZ, CAPE, HORMUZ], transform="sma:7")
    week.index = week.index.astype(str)
    monthly = economics.get_chokepoint_transits(chokepoints=[BAB, SUEZ, CAPE], period="monthly")
    monthly.index = monthly.index.astype(str)
    month_day = per_day(monthly)

    base = month_day.loc["2023-01":"2023-10"].mean()
    stats = {}

    # 1. Ships through the Bab el-Mandeb, 7-day average, September 2023 to June 2024
    attacks = pd.DataFrame({"Total": week[(BAB, "Total")].loc["2023-09-01":"2024-06-30"]})
    before = daily[(BAB, "Total")].loc["2023-01-01":"2023-10-31"].mean()
    low = attacks["Total"].loc["2024-01-01":].min()
    stats["bab_before"] = before
    stats["bab_feb24"] = daily[(BAB, "Total")].loc["2024-02-01":"2024-02-29"].mean()
    out["rsa-attacks"] = {
        "type": "line",
        "title": "Ships through the Bab el-Mandeb Strait",
        "subtitle": "Ships passing the strait per day, 7-day average, September 2023 to June 2024",
        "note": [
            f"From January to October 2023 an average of {before:.0f} ships a day passed the strait. In February 2024 it was {stats['bab_feb24']:.0f}, and the lowest 7-day average in the first half of 2024 was {low:.0f}.",
            "PortWatch counts a ship when its position signal, collected by satellite, crosses the line drawn around the strait. Ships that switch off their signal in a war zone, as some did here, are missed, so the count can be a little too low.",
        ],
        "source": SOURCE,
        "x": list(attacks.index),
        "series": [{"name": "Ships per day", "data": values(attacks["Total"])}],
        "format": "number",
        "markers": markers(("2023-11-19", "Galaxy Leader seized"), ("2023-12-15", "Maersk pauses"), ("2024-01-12", "US and UK strikes")),
    }

    # 2. Ship types through the Bab el-Mandeb, ships per day each month, January to October 2023 = 100
    types = {"Container": "Container ships", "Tanker": "Tankers", "Dry Bulk": "Bulk carriers"}
    typed = pd.DataFrame({t: month_day[(BAB, t)].loc["2023-01":"2024-12"] / base[(BAB, t)] * 100 for t in types})
    stats["types_2024"] = typed.loc["2024-02":"2024-12"].mean()
    stats["types_jan24"] = typed.loc["2024-01"]
    stats["types_dec23"] = typed.loc["2023-12"]
    out["rsa-types"] = {
        "type": "line",
        "title": "Ships through the Bab el-Mandeb Strait by type",
        "subtitle": "Ships per day in each month, January to October 2023 = 100, January 2023 to December 2024",
        "note": [
            f"From January to October 2023 about {base[(BAB, 'Container')]:.0f} container ships, {base[(BAB, 'Tanker')]:.0f} tankers and {base[(BAB, 'Dry Bulk')]:.0f} bulk carriers passed the strait on an average day. From February to December 2024 container ships were at {stats['types_2024']['Container']:.0f}, tankers at {stats['types_2024']['Tanker']:.0f} and bulk carriers at {stats['types_2024']['Dry Bulk']:.0f}.",
            "Each month's count is divided by its number of days, so that short and long months compare.",
        ],
        "source": SOURCE,
        "x": list(typed.index),
        "series": [{"name": name, "data": values(typed[t])} for t, name in types.items()],
        "format": "number",
        "markers": markers(("2023-11", "First attacks")),
    }

    # 3. The detour: container ships at both ends, and all ships through Suez and around the Cape
    boxes = pd.DataFrame(
        {
            "Bab": month_day[(BAB, "Container")].loc["2023-01":"2024-12"],
            "Cape": month_day[(CAPE, "Container")].loc["2023-01":"2024-12"],
        }
    )
    routes = pd.DataFrame(
        {
            "Suez": week[(SUEZ, "Total")].loc["2023-01-01":"2024-12-31"],
            "Cape": week[(CAPE, "Total")].loc["2023-01-01":"2024-12-31"],
        }
    )
    stats["box_bab_drop"] = base[(BAB, "Container")] - boxes["Bab"].loc["2024-02":"2024-12"].mean()
    stats["box_cape_rise"] = boxes["Cape"].loc["2024-02":"2024-12"].mean() - base[(CAPE, "Container")]
    stats["suez_before"] = daily[(SUEZ, "Total")].loc["2023-01-01":"2023-10-31"].mean()
    stats["suez_2024"] = daily[(SUEZ, "Total")].loc["2024-02-01":"2024-12-31"].mean()
    stats["cape_before"] = daily[(CAPE, "Total")].loc["2023-01-01":"2023-10-31"].mean()
    stats["cape_2024"] = daily[(CAPE, "Total")].loc["2024-02-01":"2024-12-31"].mean()
    out["rsa-detour"] = {
        "type": "tabs",
        "title": "Container ships through the Bab el-Mandeb Strait and around the Cape of Good Hope",
        "subtitle": "Container ships per day in each month, and all ships per day through the Suez Canal and around the Cape (7-day average), January 2023 to December 2024",
        "note": [
            f"From February to December 2024 about {stats['box_bab_drop']:.0f} fewer container ships a day passed the Bab el-Mandeb than in January to October 2023, and about {stats['box_cape_rise']:.0f} more went around the Cape of Good Hope.",
            f"All ships together: the Suez Canal went from {stats['suez_before']:.0f} a day in January to October 2023 to {stats['suez_2024']:.0f} from February to December 2024, the Cape from {stats['cape_before']:.0f} to {stats['cape_2024']:.0f}. Bulk carriers already made up most of the ships around the Cape before the attacks, and their number moves with the seasons of the grain and ore trades.",
        ],
        "source": SOURCE,
        "tabs": [
            tab(
                "Container ships",
                line(
                    "Container ships per day, by month",
                    boxes,
                    {"Bab": "Bab el-Mandeb Strait", "Cape": "Cape of Good Hope"},
                    markers=markers(("2023-11", "First attacks")),
                ),
            ),
            tab(
                "All ships",
                line(
                    "All ships per day, 7-day average",
                    routes,
                    {"Suez": "Suez Canal", "Cape": "Cape of Good Hope"},
                    markers=markers(("2023-11-19", "First attacks")),
                ),
            ),
        ],
    }

    # 4. Where it stands: ships per day each month, January 2019 to December 2025
    long_run = month_day.loc["2019-01":"2025-12"]
    stands = pd.DataFrame({"Bab": long_run[(BAB, "Total")], "Cape": long_run[(CAPE, "Total")]})
    stats["bab_dec25"] = stands["Bab"].loc["2025-12"]
    stats["cape_dec25"] = stands["Cape"].loc["2025-12"]
    stats["bab_base_m"] = base[(BAB, "Total")]
    stats["bab_box_dec25"] = long_run[(BAB, "Container")].loc["2025-12"]
    stats["bab_2025"] = stands["Bab"].loc["2025-01":"2025-12"].mean()
    out["rsa-stands"] = {
        "type": "line",
        "title": "Ships through the Bab el-Mandeb Strait and around the Cape of Good Hope",
        "subtitle": "Ships per day in each month, January 2019 to December 2025",
        "note": [
            f"In December 2025 {stats['bab_dec25']:.0f} ships a day passed the Bab el-Mandeb, against {stats['bab_base_m']:.0f} from January to October 2023, and {stats['cape_dec25']:.0f} went around the Cape of Good Hope. Of the ships through the strait, {stats['bab_box_dec25']:.0f} a day were container ships.",
            "Each month's count is divided by its number of days.",
        ],
        "source": SOURCE,
        "x": list(stands.index),
        "series": [
            {"name": "Bab el-Mandeb Strait", "data": values(stands["Bab"])},
            {"name": "Cape of Good Hope", "data": values(stands["Cape"])},
        ],
        "format": "number",
        "markers": markers(("2023-11", "First attacks"), ("2025-07", "Two ships attacked")),
    }

    # 5. Then and Now: the Red Sea from 19 November 2023 and Hormuz from 28 February 2026, 90 days
    def path(chokepoint, start, days=90):
        series = daily[(chokepoint, "Total")]
        start_at = series.index.get_loc(start)
        before = daily[(chokepoint, "Total")].iloc[start_at - 60 : start_at].mean()
        return (series.iloc[start_at : start_at + days + 1] / before * 100).reset_index(drop=True), before

    red, red_before = path(BAB, "2023-11-19")
    hormuz, hormuz_before = path(HORMUZ, "2026-02-28")
    compare = pd.DataFrame({"Red": red, "Hormuz": hormuz})
    compare.index = range(len(compare))
    stats["red_90"] = red.iloc[81:].mean()
    stats["hormuz_90"] = hormuz.iloc[81:].mean()
    stats["hormuz_10"] = hormuz.iloc[10]
    stats["red_10"] = red.iloc[10]
    stats["hormuz_before"] = hormuz_before
    stats["red_before"] = red_before
    out["rsa-hormuz"] = {
        "type": "line",
        "title": "Ships through the Bab el-Mandeb Strait and the Strait of Hormuz after the attacks began",
        "subtitle": "Ships per day, by days from 19 November 2023 (Bab el-Mandeb) and 28 February 2026 (Hormuz), average of the 60 days before = 100",
        "note": [
            f"In the 60 days before, {red_before:.0f} ships a day passed the Bab el-Mandeb and {hormuz_before:.0f} the Strait of Hormuz. Over the last ten of the 90 days the Bab el-Mandeb averaged {stats['red_90']:.0f} and Hormuz {stats['hormuz_90']:.0f}.",
            "Day 90 is 17 February 2024 for the Bab el-Mandeb and 29 May 2026 for Hormuz. The Hormuz count leaves out ships that sailed with their position signal switched off.",
        ],
        "source": SOURCE,
        "xname": "Days from the start",
        "x": [str(day) for day in compare.index],
        "series": [
            {"name": "Bab el-Mandeb, from 2023", "data": values(compare["Red"])},
            {"name": "Hormuz, from 2026", "data": values(compare["Hormuz"])},
        ],
        "format": "number",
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
