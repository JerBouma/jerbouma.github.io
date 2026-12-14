"""The charts of /articles/commodity-supercycle-2000s.

Writes assets/data/article-charts/commodity-supercycle-2000s.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/commodity-supercycle-2000s.py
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

SLUG = "commodity-supercycle-2000s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
OECD_SOURCE = "OECD, Quarterly National Accounts"
OECD_FX_SOURCE = "OECD, monthly exchange rates"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_SOURCE = "Bank for International Settlements"
COPPER, IRON, OIL = "Copper", "Iron ore cfr spot", "Crude oil average"
THREE = {COPPER: "Copper", IRON: "Iron ore", OIL: "Crude oil"}
METALS = {"Copper": "Copper", "Aluminum": "Aluminium", "Nickel": "Nickel", "Zinc": "Zinc", "Lead": "Lead", "Tin": "Tin"}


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


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2016-12-31")
    out = {}

    prices = economics.get_commodity_prices(commodity=[*METALS, IRON, OIL])
    prices.index = prices.index.astype(str)
    indexed = prices / prices.loc["2002-01":"2002-12"].mean() * 100
    window = slice("2000-01", "2016-12")

    out["cs-prices"] = {
        "type": "tabs",
        "title": "Copper, iron ore and crude oil prices",
        "subtitle": "Monthly average price, January 2000 to December 2016, with the average of 2002 = 100 and in US dollars",
        "note": [
            "In the first tab each line is the monthly price divided by the average price of that commodity in 2002, times 100. The averages of 2002 were $1,560 a tonne for copper, $29.30 a dry tonne for iron ore and $24.93 a barrel for crude oil.",
            "Iron ore moves in yearly steps until 2005, because its price was then set once a year in contracts between the miners and the steel mills. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Against 2002", line("Copper, iron ore and crude oil prices against 2002", indexed.loc[window], THREE, "number", 1)),
            tab("Copper", line("Copper price in US dollars per tonne", prices.loc[window], {COPPER: "Copper"}, "price", 0)),
            tab("Iron ore", line("Iron ore price in US dollars per dry tonne", prices.loc[window], {IRON: "Iron ore"}, "price", 2)),
            tab("Crude oil", line("Crude oil price in US dollars per barrel", prices.loc[window], {OIL: "Crude oil"}, "price", 2)),
        ],
    }

    countries = ["China", "United States"]
    growth = economics.get_gross_domestic_product_growth(countries=countries, year_over_year=True)
    growth.index = growth.index.astype(str)
    investment = economics.get_investment_to_gdp_ratio(countries=countries)
    investment.index = [int(str(year)) for year in investment.index]
    out["cs-china"] = {
        "type": "tabs",
        "title": "Economic growth and investment in China and the United States",
        "subtitle": "Real GDP against the same quarter a year earlier, 1993 to 2016; and investment as a share of GDP, yearly, 1990 to 2016",
        "note": [
            "Growth is the change in real GDP on the same quarter of the year before. Investment is gross capital formation, which is what a country spends on buildings, infrastructure, machines and inventories, divided by GDP.",
            "China's quarterly growth figures start in 1993.",
        ],
        "source": f"{OECD_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("GDP growth", line("Real GDP growth on a year earlier", growth.loc["1993Q1":"2016Q4"], {c: c for c in countries}, "percent")),
            tab("Investment", line("Investment as a share of GDP", investment.loc[1990:2016], {c: c for c in countries}, "percent")),
        ],
    }

    metals = indexed[list(METALS)].copy()
    metals["Average"] = metals.mean(axis=1)
    out["cs-metals"] = {
        "type": "tabs",
        "title": "Base metal prices against 2002",
        "subtitle": "Monthly average price, January 2000 to December 2016, average of 2002 = 100",
        "note": [
            "The average is the plain mean of the six lines: copper, aluminium, nickel, zinc, lead and tin each count for one sixth, whatever the size of their market. It is my own index and not one the World Bank publishes.",
            "The six metals peaked in six different months: zinc in December 2006, nickel in May 2007, lead in October 2007, aluminium in July 2008, copper in February 2011 and tin in April 2011.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("Average of six", line("Average of six base metals", metals.loc[window], {"Average": "Average of six base metals"}, "number", 1)),
            tab("Lead, tin and nickel", line("Lead, tin and nickel", metals.loc[window], {"Lead": "Lead", "Tin": "Tin", "Nickel": "Nickel"}, "number", 1)),
            tab("Copper, zinc and aluminium", line("Copper, zinc and aluminium", metals.loc[window], {"Copper": "Copper", "Zinc": "Zinc", "Aluminum": "Aluminium"}, "number", 1)),
        ],
    }

    real = economics.get_commodity_prices(commodity=[COPPER, OIL], deflate_with="United States", rounding=2)
    real.index = real.index.astype(str)

    def both(column, digits):
        frame = pd.DataFrame({"real": real[column], "nominal": prices[column]}).loc["1962-01":"2016-12"]
        return line(f"{THREE[column]} price in real terms", frame,
                    {"real": "In dollars of December 2016", "nominal": "In dollars of the day"}, "price", digits, directLabels=False)

    out["cs-real"] = {
        "type": "tabs",
        "title": "Copper and crude oil prices in real terms",
        "subtitle": "Copper in US dollars per tonne and crude oil in US dollars per barrel, monthly average, January 1962 to December 2016, deflated with US consumer prices",
        "note": [
            "The real price is each month's price multiplied by the US consumer price index of December 2016 and divided by the index of that month. Both lines therefore meet in December 2016.",
            "The series starts in 1962 because the consumer price index has gaps before that.",
        ],
        "source": f"{WB_SOURCE}; US consumer prices via the {BIS_SOURCE}",
        "tabs": [tab("Copper", both(COPPER, 0)), tab("Crude oil", both(OIL, 2))],
    }

    exporters = {"Australia": "Australian dollar", "Brazil": "Brazilian real", "Chile": "Chilean peso"}
    rates = economics.get_exchange_rates(countries=list(exporters), period="monthly")
    rates.index = rates.index.astype(str)
    in_dollars = 1 / rates
    currencies = (in_dollars / in_dollars.loc["2002-01":"2002-12"].mean() * 100).loc[window]
    out["cs-currencies"] = line(
        "Currencies of three commodity exporters against the US dollar", currencies, exporters, "number", 1,
        subtitle="Value of the currency in US dollars, monthly average, January 2000 to December 2016, average of 2002 = 100",
        note=[
            "Each line is the number of US dollars one unit of the currency bought, divided by its average of 2002, times 100. A value of 200 means the currency bought twice as many dollars as in 2002.",
            "Australia is the largest exporter of iron ore, Chile the largest miner of copper and Brazil a large exporter of iron ore, soybeans and oil.",
        ],
        source=OECD_FX_SOURCE)

    later = Economics(start_date="1960-01-01", end_date="2025-12-31")
    recent = later.get_commodity_prices(commodity=[COPPER, IRON, OIL])
    recent.index = recent.index.astype(str)
    recent_indexed = (recent / recent.loc["2019-01":"2019-12"].mean() * 100).loc["2019-01":"2023-12"]

    def path(start, months=44):
        after = recent.loc[start:, COPPER].iloc[: months + 1]
        return pd.Series((after / after.iloc[0] * 100).values)

    paths = pd.DataFrame({"from2001": path("2001-10"), "from2020": path("2020-04")})
    out["cs-then-now"] = {
        "type": "tabs",
        "title": "Commodity prices from 2019 to 2023, and copper to 2025",
        "subtitle": "Monthly average price, January 2019 to December 2023, average of 2019 = 100; and the copper price in the 44 months after October 2001 and April 2020, starting month = 100; and, in the last tab, copper in US dollars per tonne, January 2000 to December 2025",
        "note": [
            "October 2001 and April 2020 are the months with the lowest copper price before each rise: $1,377 and $5,058 a tonne. April 2020 to December 2023 is 44 months, so the line from October 2001 stops in June 2005.",
            "The last tab is in dollars of the day, not adjusted for inflation.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("2019 to 2023", line("Copper, iron ore and crude oil prices against 2019", recent_indexed, THREE, "number", 1)),
            tab("Copper after each low", line("Copper price after October 2001 and April 2020", paths,
                                              {"from2001": "From October 2001", "from2020": "From April 2020"},
                                              "number", 1, xname="Months after the starting month")),
            tab("2000 to 2025", line("Copper price in US dollars per tonne, 2000 to 2025", recent.loc["2000-01":"2025-12"],
                                    {COPPER: "Copper"}, "price", 0)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
