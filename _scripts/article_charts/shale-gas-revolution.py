"""The charts of /articles/shale-gas-revolution.

Writes assets/data/article-charts/shale-gas-revolution.json and nothing else. Monthly gas and oil
prices (World Bank Pink Sheet) come from the Finance Toolkit's Economics module, Cheniere's share
price and the daily Henry Hub and TTF futures from its Toolkit class (FinancialModelingPrep and
Yahoo Finance, key in FINANCIAL_MODELING_PREP_API_KEY).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/shale-gas-revolution.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "shale-gas-revolution"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
CHENIERE = "Cheniere Energy share price via FinancialModelingPrep"
FUTURES = "Henry Hub natural gas futures via FinancialModelingPrep and Dutch TTF natural gas futures via Yahoo Finance"

GAS = {
    "Natural gas US": "United States (Henry Hub)",
    "Natural gas Europe": "Europe",
    "Liquefied natural gas Japan": "Japan (LNG imports)",
}
# a barrel of crude oil holds about 5.8 million British thermal units
MMBTU_PER_BARREL = 5.8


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
    prices = economics.get_commodity_prices(commodity=list(GAS) + ["Crude oil average"])
    prices.index = prices.index.astype(str)
    us = prices["Natural gas US"]
    yearly = prices.loc["2000-01":"2025-12"].groupby(lambda month: month[:4]).mean()

    # 1. The US price, 2000 to 2016 and 2000 to 2025
    facts["US max 2000-2016"] = (us.loc["2000-01":"2016-12"].idxmax(), us.loc["2000-01":"2016-12"].max())
    facts["US Jun 2008"] = us["2008-06"]
    facts["US Apr 2012"] = us["2012-04"]
    facts["US Apr 2012 / Jun 2008"] = round(us["2012-04"] / us["2008-06"], 3)
    facts["US min 2009-2016"] = (us.loc["2009-01":"2016-12"].idxmin(), us.loc["2009-01":"2016-12"].min())
    facts["US 2000-2008 average"] = round(us.loc["2000-01":"2008-12"].mean(), 2)
    facts["US 2010-2016 average"] = round(us.loc["2010-01":"2016-12"].mean(), 2)
    facts["US Dec 2025"] = us["2025-12"]
    facts["US 2025 average"] = round(yearly.loc["2025", "Natural gas US"], 2)
    facts["US max 2009-2025"] = (us.loc["2009-01":"2025-12"].idxmax(), us.loc["2009-01":"2025-12"].max())
    us_markers = [
        {"x": "2005-10", "label": "Hurricanes Katrina and Rita"},
        {"x": "2008-06", "label": "Peak before the crisis"},
        {"x": "2012-04", "label": "Low of 2012"},
    ]
    out["sgr-us"] = {
        "type": "tabs",
        "title": "Price of natural gas in the United States",
        "subtitle": "Henry Hub, monthly average in US dollars per million British thermal units",
        "source": WORLD_BANK,
        "note": [
            "The World Bank's price of natural gas at Henry Hub in Louisiana, the delivery point of the main US gas futures contract, as the average of each month in US dollars per million British thermal units (MMBtu), in dollars of the day. A million British thermal units is roughly the gas a household in a cold climate burns for heating in a week or two.",
            f"The price was ${us['2008-06']:.2f} in June 2008, ${us['2012-04']:.2f} in April 2012 and ${us['2025-12']:.2f} in December 2025. The highest month since 2009 was {pd.Timestamp(us.loc['2009-01':'2025-12'].idxmax() + '-01'):%B %Y}, at ${us.loc['2009-01':'2025-12'].max():.2f}.",
        ],
        "tabs": [
            tab(
                "2000 to 2016",
                line("Price of natural gas in the United States", prices.loc["2000-01":"2016-12"], {"Natural gas US": GAS["Natural gas US"]}, "price", 2, area=True, markers=us_markers),
            ),
            tab(
                "2000 to 2025",
                line(
                    "Price of natural gas in the United States",
                    prices.loc["2000-01":"2025-12"],
                    {"Natural gas US": GAS["Natural gas US"]},
                    "price",
                    2,
                    area=True,
                    markers=us_markers + [{"x": "2022-08", "label": "Europe's gas crisis"}],
                ),
            ),
        ],
    }

    # 2. The three regions, 2005 to 2016 and 2005 to 2025
    for year in ["2005", "2008", "2009", "2010", "2012", "2014", "2016", "2025"]:
        facts[f"{year} averages"] = yearly.loc[year, list(GAS)].round(2).to_dict()
    facts["2012 Europe / US"] = round(yearly.loc["2012", "Natural gas Europe"] / yearly.loc["2012", "Natural gas US"], 2)
    facts["2012 Japan / US"] = round(yearly.loc["2012", "Liquefied natural gas Japan"] / yearly.loc["2012", "Natural gas US"], 2)
    facts["2016 Europe / US"] = round(yearly.loc["2016", "Natural gas Europe"] / yearly.loc["2016", "Natural gas US"], 2)
    facts["2016 Japan / US"] = round(yearly.loc["2016", "Liquefied natural gas Japan"] / yearly.loc["2016", "Natural gas US"], 2)
    facts["Japan max 2005-2016"] = (prices.loc["2005-01":"2016-12", "Liquefied natural gas Japan"].idxmax(), prices.loc["2005-01":"2016-12", "Liquefied natural gas Japan"].max())
    facts["Japan Feb 2011"] = prices.loc["2011-02", "Liquefied natural gas Japan"]
    facts["Japan Jan 2010"] = prices.loc["2010-01", "Liquefied natural gas Japan"]
    facts["Dec 2025"] = prices.loc["2025-12", list(GAS)].to_dict()
    region_markers = [
        {"x": "2011-03", "label": "Fukushima"},
        {"x": "2016-02", "label": "First US LNG export"},
    ]
    out["sgr-regions"] = {
        "type": "tabs",
        "title": "Natural gas prices in the United States, Europe and Japan",
        "subtitle": "Monthly average in US dollars per million British thermal units",
        "source": WORLD_BANK,
        "note": [
            "Henry Hub for the United States. For Europe the World Bank uses the average price at which gas was imported across Europe's borders until March 2015, much of it bought on long contracts tied to the oil price, and the Dutch TTF hub from April 2015. For Japan it is the average price of the liquefied natural gas (LNG) the country imports, including the cost of shipping it there.",
            f"In 2012 the year's average was ${yearly.loc['2012', 'Natural gas US']:.2f} in the United States, ${yearly.loc['2012', 'Natural gas Europe']:.2f} in Europe and ${yearly.loc['2012', 'Liquefied natural gas Japan']:.2f} in Japan. In December 2025 it was ${prices.loc['2025-12', 'Natural gas US']:.2f}, ${prices.loc['2025-12', 'Natural gas Europe']:.2f} and ${prices.loc['2025-12', 'Liquefied natural gas Japan']:.2f}.",
        ],
        "tabs": [
            tab("2005 to 2016", line("Natural gas prices in the United States, Europe and Japan", prices.loc["2005-01":"2016-12"], GAS, "price", 2, markers=region_markers)),
            tab(
                "2005 to 2025",
                line(
                    "Natural gas prices in the United States, Europe and Japan",
                    prices.loc["2005-01":"2025-12"],
                    GAS,
                    "price",
                    2,
                    markers=region_markers + [{"x": "2022-08", "label": "Europe's gas crisis"}],
                ),
            ),
        ],
    }

    # 3. Gas against oil: the price of the same energy as gas, as a share of its price as oil
    oil = prices["Crude oil average"] / MMBTU_PER_BARREL
    share = prices[["Natural gas US", "Liquefied natural gas Japan"]].div(oil, axis=0)
    share_yearly = share.loc["2000-01":"2016-12"].groupby(lambda month: month[:4]).mean()
    for year in ["2000", "2005", "2008", "2010", "2012", "2014", "2016"]:
        facts[f"gas/oil {year}"] = share_yearly.loc[year].round(3).to_dict()
    facts["gas/oil 2000-2005 average"] = share.loc["2000-01":"2005-12"].mean().round(3).to_dict()
    facts["gas/oil 2005-2016 Japan range"] = (round(share_yearly.loc["2005":"2016", "Liquefied natural gas Japan"].min(), 3), round(share_yearly.loc["2005":"2016", "Liquefied natural gas Japan"].max(), 3))
    facts["gas/oil US Apr 2012"] = round(share.loc["2012-04", "Natural gas US"], 3)
    out["sgr-oil"] = line(
        "Price of gas as a share of the price of oil",
        share.loc["2000-01":"2016-12"],
        {"Natural gas US": "United States (Henry Hub)", "Liquefied natural gas Japan": "Japan (LNG imports)"},
        "percent",
        4,
        subtitle="Monthly, price per unit of energy as gas divided by the price of the same energy as crude oil, 2000 to 2016",
        source=WORLD_BANK,
        markers=[{"x": "2008-06", "label": "Peak before the crisis"}, {"x": "2012-04", "label": "Low of 2012"}],
        note=[
            "The gas price in US dollars per million British thermal units divided by the World Bank's average crude oil price (Brent, Dubai and WTI) per barrel over 5.8, the energy in a barrel of oil in million British thermal units. At 100% the same heat cost as much as gas as it did as oil.",
            f"US gas cost {share_yearly.loc['2005', 'Natural gas US']:.0%} of the oil price in 2005 and {share_yearly.loc['2012', 'Natural gas US']:.0%} in 2012, taking the average of each year. Japan's LNG stayed between {share_yearly.loc['2005':'2016', 'Liquefied natural gas Japan'].min():.0%} and {share_yearly.loc['2005':'2016', 'Liquefied natural gas Japan'].max():.0%} in every year from 2005 to 2016.",
        ],
    )

    # 4. Cheniere, which built an import terminal and turned it around
    toolkit = Toolkit(["LNG"], api_key=API_KEY, start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)
    cheniere = toolkit.get_historical_data(period="monthly")["Close"].astype(float)
    if isinstance(cheniere, pd.DataFrame):
        cheniere = cheniere.iloc[:, 0]
    cheniere.index = cheniere.index.astype(str)
    cheniere = cheniere.sort_index().rename("Cheniere").to_frame()
    c = cheniere["Cheniere"]
    facts["Cheniere max 2005-2008"] = (c.loc[:"2008-12"].idxmax(), c.loc[:"2008-12"].max())
    facts["Cheniere min 2008-2010"] = (c.loc["2008-01":"2010-12"].idxmin(), c.loc["2008-01":"2010-12"].min())
    facts["Cheniere max 2011-2016"] = (c.loc["2011-01":"2016-12"].idxmax(), c.loc["2011-01":"2016-12"].max())
    facts["Cheniere fall to low"] = round(c.loc["2008-01":"2010-12"].min() / c.loc[:"2008-12"].max() - 1, 3)
    facts["Cheniere low to 2014 max"] = round(c.loc["2011-01":"2016-12"].max() / c.loc["2008-01":"2010-12"].min(), 1)
    facts["Cheniere Feb 2016"] = c["2016-02"]
    facts["Cheniere Dec 2025"] = c["2025-12"]
    cheniere_markers = [
        {"x": "2008-04", "label": "Import terminal opens"},
        {"x": "2011-05", "label": "Export permit"},
        {"x": "2016-02", "label": "First export cargo"},
    ]
    out["sgr-cheniere"] = {
        "type": "tabs",
        "title": "Share price of Cheniere Energy",
        "subtitle": "Monthly closing price in US dollars, log scale",
        "source": CHENIERE,
        "note": [
            "The closing price of Cheniere Energy (ticker LNG) on the last trading day of each month, in US dollars, without dividends, which the company only started paying in 2021. The axis is a log scale, so the same distance up or down is the same percentage change.",
            f"The share closed at ${c.loc[:'2008-12'].max():.2f} at its high of {pd.Timestamp(c.loc[:'2008-12'].idxmax() + '-01'):%B %Y}, at ${c.loc['2008-01':'2010-12'].min():.2f} at its low of {pd.Timestamp(c.loc['2008-01':'2010-12'].idxmin() + '-01'):%B %Y} and at ${c['2025-12']:.2f} in December 2025.",
        ],
        "tabs": [
            tab("2005 to 2016", line("Share price of Cheniere Energy", cheniere.loc["2005-01":"2016-12"], {"Cheniere": "Cheniere Energy"}, "price", 2, markers=cheniere_markers, log=True)),
            tab("2005 to 2025", line("Share price of Cheniere Energy", cheniere.loc["2005-01":"2025-12"], {"Cheniere": "Cheniere Energy"}, "price", 2, markers=cheniere_markers, log=True)),
        ],
    }

    # 5. Then and Now: the Freeport LNG fire of 8 June 2022, daily futures with 7 June = 100
    futures = Toolkit(["NGUSD", "TTF=F"], api_key=API_KEY, start_date="2022-05-02", end_date="2022-08-31", benchmark_ticker=None)
    daily = futures.get_historical_data()["Close"].astype(float)
    daily.index = daily.index.astype(str)
    daily = daily.sort_index().dropna()
    indexed = daily / daily.loc["2022-06-07"] * 100
    facts["NG 7 Jun"] = daily.loc["2022-06-07", "NGUSD"]
    facts["TTF 7 Jun"] = daily.loc["2022-06-07", "TTF=F"]
    facts["NG 14 Jun change"] = round(daily.loc["2022-06-14", "NGUSD"] / daily.loc["2022-06-13", "NGUSD"] - 1, 3)
    facts["index 30 Jun"] = indexed.loc["2022-06-30"].round(1).to_dict()
    facts["NG min after"] = (indexed["NGUSD"].loc["2022-06-08":].idxmin(), round(indexed["NGUSD"].loc["2022-06-08":].min(), 1))
    facts["TTF max after"] = (indexed["TTF=F"].loc["2022-06-08":].idxmax(), round(indexed["TTF=F"].loc["2022-06-08":].max(), 1))
    facts["index 31 Aug"] = indexed.iloc[-1].round(1).to_dict()
    out["sgr-then-now"] = line(
        "Gas futures in the United States and Europe after the Freeport fire",
        indexed,
        {"NGUSD": "United States (Henry Hub)", "TTF=F": "Europe (Dutch TTF)"},
        "number",
        1,
        subtitle="Daily closing price of the front-month future, 7 June 2022 = 100, 2 May to 31 August 2022",
        source=FUTURES,
        markers=[
            {"x": "2022-06-08", "label": "Freeport fire"},
            {"x": "2022-06-14", "label": "Long shutdown announced"},
        ],
        note=[
            "Closing prices of the nearest Henry Hub natural gas future in New York (US dollars per million British thermal units) and of the nearest Dutch TTF future in Amsterdam (euros per megawatt-hour), each divided by its close of 7 June 2022, the last trading day before the fire, and multiplied by 100.",
            f"Henry Hub closed at ${daily.loc['2022-06-07', 'NGUSD']:.2f} on 7 June and TTF at €{daily.loc['2022-06-07', 'TTF=F']:.0f}. Europe's price also rose because Gazprom cut deliveries through the Nord Stream pipeline from 14 June, so the TTF line carries two shocks at once.",
        ],
    )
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
