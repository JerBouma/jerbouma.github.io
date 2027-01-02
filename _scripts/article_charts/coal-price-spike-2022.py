"""The charts of /articles/coal-price-spike-2022.

Writes assets/data/article-charts/coal-price-spike-2022.json and nothing else. Monthly
commodity prices (World Bank Pink Sheet, nominal and deflated with US consumer prices) come from
the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/coal-price-spike-2022.py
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

SLUG = "coal-price-spike-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

AUSTRALIA = "Coal Australian"
SOUTH_AFRICA = "Coal South African"
GAS = "Natural gas Europe"
WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
WORLD_BANK_REAL = "World Bank, Commodity Price Data (The Pink Sheet); US Bureau of Labor Statistics, consumer price index"

# a tonne of coal of 6,000 kilocalories per kilogram holds about 23.8 million British thermal units
MMBTU_PER_TONNE = 6000 * 4.1868 / 1.055056 / 1000


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if v is None or pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

    prices = economics.get_commodity_prices(commodity=[AUSTRALIA, SOUTH_AFRICA, GAS])
    prices.index = prices.index.astype(str)
    coal = prices[AUSTRALIA]

    # 1. The real price of Australian coal, 1970 to 2020 and 1970 to 2025
    real = economics.get_commodity_prices(commodity=AUSTRALIA, deflate_with="United States")
    real.index = real.index.astype(str)
    real = real.loc["1970-01":"2025-12"]
    real_coal = real[AUSTRALIA]
    facts["real max"] = (real_coal.idxmax(), round(real_coal.max(), 1))
    facts["real 2008 high"] = (real_coal.loc[:"2020-12"].idxmax(), round(real_coal.loc[:"2020-12"].max(), 1))
    facts["real max / 2008 high"] = round(real_coal.max() / real_coal.loc[:"2020-12"].max(), 2)
    facts["real 1970s-80s high"] = (real_coal.loc[:"1989-12"].idxmax(), round(real_coal.loc[:"1989-12"].max(), 1))
    facts["real Jan 2011"] = round(real_coal["2011-01"], 1)
    facts["real 2016 low"] = (real_coal.loc["2015-01":"2016-12"].idxmin(), round(real_coal.loc["2015-01":"2016-12"].min(), 1))
    facts["real 2020 low"] = (real_coal.loc["2020-01":"2020-12"].idxmin(), round(real_coal.loc["2020-01":"2020-12"].min(), 1))
    facts["real Dec 2025"] = round(real_coal["2025-12"], 1)
    facts["nominal Jan 2011"] = coal["2011-01"]
    facts["nominal Jan 2016"] = coal["2016-01"]
    facts["nominal Jan 2016 / Jan 2011"] = round(coal["2016-01"] / coal["2011-01"], 3)
    facts["nominal 2008 high"] = (coal.loc[:"2020-12"].idxmax(), coal.loc[:"2020-12"].max())
    facts["nominal Dec 2025"] = coal["2025-12"]
    facts["nominal average 2015 to 2019"] = round(coal.loc["2015-01":"2019-12"].mean(), 1)
    facts["Dec 2025 / average 2015 to 2019"] = round(coal["2025-12"] / coal.loc["2015-01":"2019-12"].mean(), 2)
    facts["real average 2015 to 2019"] = round(real_coal.loc["2015-01":"2019-12"].mean(), 1)
    facts["real Dec 2025 / real average 2015 to 2019"] = round(real_coal["2025-12"] / real_coal.loc["2015-01":"2019-12"].mean(), 2)
    facts["Dec 2025 / record"] = round(coal["2025-12"] / coal.max(), 3)
    early = [{"x": "2008-07", "label": "High of 2008"}]
    out["cps-real"] = {
        "type": "tabs",
        "title": "Real price of Australian coal",
        "subtitle": "Monthly average price in US dollars per tonne, in dollars of December 2025",
        "source": WORLD_BANK_REAL,
        "note": [
            "The World Bank's price of thermal coal shipped from Newcastle in Australia, multiplied by the US consumer price index of December 2025 and divided by that of each month. October 2025 is left empty, as the US statistics office published no consumer prices for that month. The grade changed twice: 6,667 kilocalories per kilogram before 2002, 6,300 from 2002 to 2014 and 6,000 from 2015, so the earlier prices are for slightly richer coal.",
            f"In dollars of December 2025 the high of July 2008 was ${real_coal.loc[:'2020-12'].max():.0f} a tonne, the low of August 2020 ${real_coal.loc['2020-01':'2020-12'].min():.0f} and the record of September 2022 ${real_coal.max():.0f}. In December 2025 a tonne cost ${coal['2025-12']:.0f}.",
        ],
        "tabs": [
            tab("1970 to 2020", line("Real price of Australian coal", real.loc[:"2020-12"], {AUSTRALIA: "Australian coal, real"}, "number", 1, area=True, markers=early)),
            tab(
                "1970 to 2025",
                line(
                    "Real price of Australian coal",
                    real,
                    {AUSTRALIA: "Australian coal, real"},
                    "number",
                    1,
                    area=True,
                    markers=early + [{"x": "2022-09", "label": "Record"}],
                ),
            ),
        ],
    }

    # 2. The rise, January 2020 to December 2022
    spike = prices.loc["2020-01":"2022-12", [AUSTRALIA]]
    facts["Sep 2020"] = coal["2020-09"]
    facts["record"] = (coal.idxmax(), coal.max())
    facts["record / Sep 2020"] = round(coal.max() / coal["2020-09"], 2)
    facts["record / 2008 high"] = round(coal.max() / coal.loc[:"2020-12"].max(), 2)
    facts["Oct 2021"] = coal["2021-10"]
    facts["Nov 2021"] = coal["2021-11"]
    facts["Jan 2022"] = coal["2022-01"]
    facts["Feb 2022"] = coal["2022-02"]
    facts["Mar 2022"] = coal["2022-03"]
    facts["Mar 2022 / Feb 2022"] = round(coal["2022-03"] / coal["2022-02"], 3)
    out["cps-spike"] = line(
        "Price of Australian coal",
        spike,
        {AUSTRALIA: "Australian coal"},
        "number",
        1,
        area=True,
        subtitle="Monthly average price in US dollars per tonne, January 2020 to December 2022",
        source=WORLD_BANK,
        markers=[
            {"x": "2021-09", "label": "Power cuts in China"},
            {"x": "2022-02", "label": "Invasion of Ukraine"},
            {"x": "2022-08", "label": "EU coal ban"},
        ],
        note=[
            "The World Bank's monthly price of thermal coal shipped from Newcastle in Australia (6,000 kilocalories per kilogram), in US dollars of the day. Daily prices went higher than the monthly averages.",
            f"A tonne cost ${coal['2020-09']:.0f} in September 2020, ${coal['2021-10']:.0f} in October 2021, ${coal['2022-03']:.0f} in March 2022 and ${coal.max():.0f} in September 2022.",
        ],
    )

    # 3. Coal and European gas per unit of energy, 2015 to 2023
    energy = pd.DataFrame({"Coal": coal / MMBTU_PER_TONNE, "Gas": prices[GAS]}).loc["2016-01":"2023-12"]
    ratio = energy["Gas"] / energy["Coal"]
    facts["gas / coal average 2016 to 2019"] = round(ratio.loc["2016-01":"2019-12"].mean(), 2)
    facts["gas / coal max"] = (ratio.idxmax(), round(ratio.max(), 2))
    facts["gas / coal Aug 2022"] = round(ratio["2022-08"], 2)
    facts["gas max"] = (energy["Gas"].idxmax(), round(energy["Gas"].max(), 1))
    facts["coal per MMBtu Aug 2022"] = round(energy.loc["2022-08", "Coal"], 1)
    facts["gas / coal Dec 2023"] = round(ratio["2023-12"], 2)
    out["cps-gas"] = line(
        "Prices of Australian coal and European gas per unit of energy",
        energy,
        {"Coal": "Australian coal", "Gas": "European gas"},
        "number",
        2,
        subtitle="Monthly average prices in US dollars per million British thermal units, January 2016 to December 2023",
        source=WORLD_BANK,
        markers=[{"x": "2021-09", "label": "Power cuts in China"}, {"x": "2022-08", "label": "Gas peak"}],
        note=[
            "The coal price per tonne is divided by 23.8, the million British thermal units in a tonne of coal of 6,000 kilocalories per kilogram. European gas is the World Bank's price at the Dutch TTF hub, the main European benchmark. The coal price is the Newcastle benchmark for Asian buyers; power stations in Europe paid prices for coal delivered to Rotterdam, Amsterdam and Antwerp, which moved with it. Both are what the fuel costs as heat; a gas plant turns more of that heat into electricity than a coal plant, and coal plants in Europe also pay more for carbon permits.",
            f"From 2016 to 2019 gas cost on average {ratio.loc['2016-01':'2019-12'].mean():.1f} times as much as coal for the same heat. In August 2022 it was {ratio['2022-08']:.1f} times: ${energy.loc['2022-08', 'Gas']:.0f} against ${energy.loc['2022-08', 'Coal']:.0f}.",
        ],
    )

    # 5. Then and Now: coal and gas when gas rose, from January 2021 and from July 2024
    def indexed(start, end):
        window = pd.DataFrame({"Coal": coal, "Gas": prices[GAS]}).loc[start:end]
        return window / window.iloc[0] * 100

    first, second = indexed("2021-01", "2021-06"), indexed("2024-07", "2025-02")
    facts["Jan to Jun 2021 gas, coal"] = (round(first["Gas"].iloc[-1], 1), round(first["Coal"].iloc[-1], 1))
    facts["Jul 2024 to Feb 2025 gas, coal"] = (round(second["Gas"].iloc[-1], 1), round(second["Coal"].iloc[-1], 1))
    facts["coal Jul 2024, Feb 2025"] = (coal["2024-07"], coal["2025-02"])
    facts["gas Jan, Jun 2021"] = (prices.loc["2021-01", GAS], prices.loc["2021-06", GAS])
    facts["coal Jan, Jun 2021"] = (coal["2021-01"], coal["2021-06"])
    out["cps-then-now"] = {
        "type": "tabs",
        "title": "Prices of Australian coal and European gas when gas rose",
        "subtitle": "Monthly average prices in US dollars, first month = 100",
        "source": WORLD_BANK,
        "note": [
            "The World Bank's monthly prices of Australian thermal coal (Newcastle) and European gas (Dutch TTF) in US dollars, each divided by its own price in the first month shown and multiplied by 100.",
            f"From January to June 2021 gas rose from ${prices.loc['2021-01', GAS]:.1f} to ${prices.loc['2021-06', GAS]:.1f} per million British thermal units and coal from ${coal['2021-01']:.0f} to ${coal['2021-06']:.0f} a tonne. From July 2024 to February 2025 gas rose from ${prices.loc['2024-07', GAS]:.1f} to ${prices.loc['2025-02', GAS]:.1f} and coal fell from ${coal['2024-07']:.0f} to ${coal['2025-02']:.0f}.",
        ],
        "tabs": [
            tab("January to June 2021", line("Prices of Australian coal and European gas", first, {"Coal": "Australian coal", "Gas": "European gas"}, "number", 1)),
            tab("July 2024 to February 2025", line("Prices of Australian coal and European gas", second, {"Coal": "Australian coal", "Gas": "European gas"}, "number", 1)),
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, separators=(",", ":")) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value}")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
