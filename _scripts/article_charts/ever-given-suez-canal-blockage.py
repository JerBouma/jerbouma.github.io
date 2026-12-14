"""The charts of /articles/ever-given-suez-canal-blockage.

Writes assets/data/article-charts/ever-given-suez-canal-blockage.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ever-given-suez-canal-blockage.py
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

SLUG = "ever-given-suez-canal-blockage"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PORTWATCH = "IMF PortWatch, Daily Chokepoint Transit Calls and Trade Volume Estimates"
GSCPI = "Federal Reserve Bank of New York, Global Supply Chain Pressure Index"
BASE_START, BASE_END = "2021-01-01", "2021-03-22"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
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


def per_day(frame: pd.DataFrame) -> pd.DataFrame:
    """The average number of transits per day in each month."""
    return frame.groupby(frame.index.str[:7]).mean()


def charts() -> dict:
    economics = Economics(start_date="2019-01-01", end_date="2024-12-31")
    out = {}

    suez = economics.get_chokepoint_transits(chokepoints="Suez Canal")
    suez.index = suez.index.astype(str)
    out["eg-transits"] = {
        "type": "tabs",
        "title": "Ships through the Suez Canal",
        "subtitle": "Number of ships passing the canal per day, 1 March to 30 April 2021",
        "note": [
            "A ship is counted on the day it crosses the boundary PortWatch draws around the canal, read from the position signals ships broadcast. Days are in UTC, two hours behind Egyptian time.",
            "The count never reaches zero during the blockage, because the Ever Given lay in the southern stretch of the canal, and a few ships still crossed the boundary on each of those days.",
            "From 1 January to 22 March 2021 the canal averaged 55 ships a day.",
        ],
        "source": PORTWATCH,
        "tabs": [
            tab("All ships", line("Ships through the Suez Canal", suez.loc["2021-03-01":"2021-04-30"], {"Total": "All ships"}, "number", 0)),
            tab("By type", line("Ships through the Suez Canal by type", suez.loc["2021-03-01":"2021-04-30"], {"Container": "Container ships", "Tanker": "Tankers", "Dry Bulk": "Dry bulk carriers"}, "number", 0)),
        ],
    }

    volume = economics.get_chokepoint_transits(chokepoints="Suez Canal", measure="trade_volume")
    volume.index = volume.index.astype(str)
    tonnes = (volume["Total"] / 1e6).to_frame("tonnes")
    gaps = pd.DataFrame({
        "ships": (suez["Total"] - suez["Total"].loc[BASE_START:BASE_END].mean()).loc["2021-03-23":"2021-04-30"].cumsum(),
        "tonnes": (tonnes["tonnes"] - tonnes["tonnes"].loc[BASE_START:BASE_END].mean()).loc["2021-03-23":"2021-04-30"].cumsum(),
    })
    out["eg-backlog"] = {
        "type": "tabs",
        "title": "Cargo and ships held up at the Suez Canal",
        "subtitle": "Estimated cargo through the canal per day in millions of tonnes, 1 March to 30 April 2021; and the running shortfall since 23 March 2021 against the daily average of 1 January to 22 March 2021",
        "note": [
            "The shortfall adds up, day by day from 23 March 2021, the difference between what passed the canal and the daily average of 1 January to 22 March 2021: 55 ships and 2.5 million tonnes. At zero, as much has passed since 23 March as in an ordinary period of the same length.",
            "Cargo is PortWatch's estimate: a ship's carrying capacity times a load factor derived from its draft. It is not a customs figure.",
            "The average of the eleven weeks before the blockage is one choice of normal. Daily counts swung between 40 and 69 ships in those weeks, so a shortfall of a few dozen ships is within the noise.",
        ],
        "source": PORTWATCH,
        "tabs": [
            tab("Cargo per day", line("Estimated cargo through the Suez Canal", tonnes.loc["2021-03-01":"2021-04-30"], {"tonnes": "Cargo"}, "number", 2)),
            tab("Shortfall in cargo", line("Running shortfall in cargo since 23 March 2021", gaps, {"tonnes": "Millions of tonnes"}, "number", 1)),
            tab("Shortfall in ships", line("Running shortfall in ships since 23 March 2021", gaps, {"ships": "Ships"}, "number", 0)),
        ],
    }

    routes = economics.get_chokepoint_transits(chokepoints=["Suez Canal", "Cape of Good Hope"]).xs("Total", axis=1, level=1)
    routes.index = routes.index.astype(str)
    monthly = per_day(routes)
    both = {"Suez Canal": "Suez Canal", "Cape of Good Hope": "Cape of Good Hope"}
    out["eg-monthly"] = line(
        "Ships through the Suez Canal and around the Cape of Good Hope", monthly.loc["2019-01":"2022-12"], both, "number", 1,
        subtitle="Average number of ships per day in each month, January 2019 to December 2022",
        note=[
            "Each point is the month's transits divided by its number of days, so that February can be compared with March.",
            "The Cape of Good Hope is the route around Africa that ships take when they avoid the canal.",
        ],
        source=PORTWATCH)

    long_run = Economics(start_date="1998-01-01", end_date="2024-12-31").get_supply_chain_pressure_index()
    long_run.index = long_run.index.astype(str)
    pressure = {"World": "Supply chain pressure"}
    out["eg-pressure"] = {
        "type": "tabs",
        "title": "Global Supply Chain Pressure Index",
        "subtitle": "Standard deviations from the average, monthly, January 2019 to December 2023 and January 1998 to December 2023",
        "note": [
            "The index combines 27 series: the cost of shipping by sea and air, and the delivery times, backlogs and purchased stocks that manufacturers report in seven economies. Zero is the average and 1 is one standard deviation above it.",
            "The New York Fed estimates the whole history again with every release, so a month's value can differ slightly between releases. These are the values of the release that ran to the end of 2024.",
        ],
        "source": GSCPI,
        "tabs": [
            tab("2019 to 2023", line("Global Supply Chain Pressure Index", long_run.loc["2019-01":"2023-12"], pressure, "ratio", 2)),
            tab("Since 1998", line("Global Supply Chain Pressure Index", long_run.loc["1998-01":"2023-12"], pressure, "ratio", 2)),
        ],
    }

    # the same routes up to the end of 2025, for the longer tab of the Then and Now chart
    later = Economics(start_date="2019-01-01", end_date="2025-12-31").get_chokepoint_transits(
        chokepoints=["Suez Canal", "Cape of Good Hope"]).xs("Total", axis=1, level=1)
    later.index = later.index.astype(str)

    out["eg-then-now"] = {
        "type": "tabs",
        "title": "Shipping routes and supply chain pressure during the Red Sea attacks",
        "subtitle": "Average number of ships per day in each month, January 2023 to December 2024 and January 2019 to December 2025; and the Global Supply Chain Pressure Index in standard deviations from the average, January 2023 to December 2024",
        "note": [
            "The attacks on ships in the Red Sea began in November 2023. Ships that avoid the Red Sea skip the Suez Canal and sail around the Cape of Good Hope.",
        ],
        "source": f"{PORTWATCH}; {GSCPI}",
        "tabs": [
            tab("2023 and 2024", line("Ships through the Suez Canal and around the Cape of Good Hope", monthly.loc["2023-01":"2024-12"], both, "number", 1)),
            tab("2019 to 2025", line("Ships through the Suez Canal and around the Cape of Good Hope", per_day(later).loc["2019-01":"2025-12"], both, "number", 1)),
            tab("Supply chain pressure", line("Global Supply Chain Pressure Index", long_run.loc["2023-01":"2024-12"], pressure, "ratio", 2)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
