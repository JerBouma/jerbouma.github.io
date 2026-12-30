"""The charts of /articles/russia-wheat-export-ban-2010.

Writes assets/data/article-charts/russia-wheat-export-ban-2010.json and nothing else. Monthly
commodity prices (World Bank Pink Sheet) and Russian inflation come from the Finance Toolkit's
Economics module, the daily Kansas City wheat futures from its Toolkit class
(FinancialModelingPrep, key in FINANCIAL_MODELING_PREP_API_KEY).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/russia-wheat-export-ban-2010.py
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

SLUG = "russia-wheat-export-ban-2010"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
FUTURES = "Kansas City Board of Trade hard red winter wheat futures via FinancialModelingPrep"
INFLATION = "Bank for International Settlements, consumer prices (Rosstat)"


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


def after(series: pd.Series, month: str, length: int) -> pd.Series:
    """The series from a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + length + 1]
    return (window / series.loc[month] * 100).reset_index(drop=True).reindex(range(length + 1))


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    # 1. Daily Kansas City wheat futures, June to September 2010
    toolkit = Toolkit(["KEUSX"], api_key=API_KEY, start_date="2010-06-01", end_date="2010-09-30", benchmark_ticker=None)
    daily = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(daily, pd.DataFrame):
        daily = daily.iloc[:, 0]
    daily.index = daily.index.astype(str)
    daily = daily.sort_index().rename("Wheat")
    june_low_day = daily.loc[:"2010-06-30"].idxmin()
    facts["june low"] = (june_low_day, daily[june_low_day])
    facts["4 Aug"] = daily["2010-08-04"]
    facts["5 Aug"] = daily["2010-08-05"]
    facts["5 Aug day change"] = round(daily["2010-08-05"] / daily["2010-08-04"] - 1, 4)
    facts["rise June low to 4 Aug"] = round(daily["2010-08-04"] / daily[june_low_day] - 1, 4)
    facts["rise June low to 5 Aug"] = round(daily["2010-08-05"] / daily[june_low_day] - 1, 4)
    facts["max"] = (daily.idxmax(), daily.max())
    facts["16 Aug"] = daily["2010-08-16"]
    facts["30 Sep"] = daily.iloc[-1]
    facts["share of rise to 5 Aug before 4 Aug"] = round(
        (daily["2010-08-04"] - daily[june_low_day]) / (daily["2010-08-05"] - daily[june_low_day]), 3
    )
    out["rwb-daily"] = line(
        "Hard red winter wheat futures in Kansas City",
        daily.to_frame(),
        {"Wheat": "Wheat futures, nearest contract"},
        "number",
        2,
        subtitle="Daily closing price in US cents per bushel, 1 June to 30 September 2010",
        source=FUTURES,
        markers=[
            {"x": "2010-08-05", "label": "Ban announced"},
            {"x": "2010-08-16", "label": "Ban in force"},
            {"x": "2010-09-02", "label": "Ban extended"},
        ],
        note=[
            "Closing prices of the nearest hard red winter wheat futures contract on the Kansas City Board of Trade, in US cents per bushel (a bushel of wheat is about 27 kilograms). The series moves to the next contract before one expires, which can add a small step on the day it switches.",
            f"The price closed at {daily[june_low_day]:.0f} cents on {pd.Timestamp(june_low_day):%-d %B}, at {daily['2010-08-04']:.0f} cents on 4 August and at {daily['2010-08-05']:.0f} cents on 5 August, the day the ban was announced. The ban took effect on Sunday 15 August, so its marker sits on the Monday after.",
        ],
    )

    # 2. Monthly wheat price, 2008 to 2012 and 2008 to 2025
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    prices = economics.get_commodity_prices(commodity=["Wheat US HRW", "Maize", "Rice Thai 5%"])
    prices.index = prices.index.astype(str)
    wheat = prices["Wheat US HRW"]
    facts["wheat Jun 2010"] = wheat["2010-06"]
    facts["wheat Jul 2010"] = wheat["2010-07"]
    facts["wheat Aug 2010"] = wheat["2010-08"]
    facts["wheat max 2010-2012"] = (wheat.loc["2010-01":"2012-12"].idxmax(), wheat.loc["2010-01":"2012-12"].max())
    facts["wheat max 2008"] = (wheat.loc["2008-01":"2008-12"].idxmax(), wheat.loc["2008-01":"2008-12"].max())
    facts["wheat Feb 2011 / Jun 2010"] = round(wheat["2011-02"] / wheat["2010-06"], 3)
    facts["wheat Jun 2011"] = wheat["2011-06"]
    facts["wheat Jul 2011"] = wheat["2011-07"]
    facts["wheat Dec 2011"] = wheat["2011-12"]
    facts["wheat Dec 2025"] = wheat["2025-12"]
    facts["wheat 2025 average"] = round(wheat.loc["2025-01":"2025-12"].mean(), 1)
    ban = [{"x": "2010-08", "label": "Export ban"}, {"x": "2011-07", "label": "Ban lifted"}]
    out["rwb-monthly"] = {
        "type": "tabs",
        "title": "Price of US hard red winter wheat",
        "subtitle": "Monthly average export price in US dollars per tonne",
        "source": WORLD_BANK,
        "note": [
            "The World Bank's price of US No. 1 hard red winter wheat, the grade traded in Kansas City, as the average of each month in US dollars per tonne, in dollars of the day.",
            f"A tonne cost ${wheat['2010-06']:.0f} in June 2010, ${wheat['2011-02']:.0f} in February 2011 and ${wheat['2025-12']:.0f} in December 2025. The high of 2008 was ${wheat.loc['2008-01':'2008-12'].max():.0f} in March 2008.",
        ],
        "tabs": [
            tab(
                "2008 to 2012",
                line(
                    "Price of US hard red winter wheat",
                    prices.loc["2008-01":"2012-12"],
                    {"Wheat US HRW": "Wheat, US hard red winter"},
                    "number",
                    1,
                    area=True,
                    markers=ban,
                ),
            ),
            tab(
                "2008 to 2025",
                line(
                    "Price of US hard red winter wheat",
                    prices.loc["2008-01":"2025-12"],
                    {"Wheat US HRW": "Wheat, US hard red winter"},
                    "number",
                    1,
                    area=True,
                    markers=ban + [{"x": "2022-02", "label": "Invasion of Ukraine"}],
                ),
            ),
        ],
    }

    # 3. Wheat, maize and rice, June 2010 = 100
    indexed = prices.loc["2010-01":"2011-12"] / prices.loc["2010-06"] * 100
    for column in ["Wheat US HRW", "Maize", "Rice Thai 5%"]:
        facts[f"{column} max index 2010-2011"] = (indexed[column].idxmax(), round(indexed[column].max(), 1))
        facts[f"{column} Feb 2011 index"] = round(indexed.loc["2011-02", column], 1)
        facts[f"{column} Dec 2011 index"] = round(indexed.loc["2011-12", column], 1)
    out["rwb-grains"] = line(
        "Prices of wheat, maize and rice",
        indexed,
        {"Wheat US HRW": "Wheat", "Maize": "Maize", "Rice Thai 5%": "Rice"},
        "number",
        1,
        subtitle="Monthly average export prices, June 2010 = 100, January 2010 to December 2011",
        source=WORLD_BANK,
        markers=ban,
        note=[
            "Each price is divided by its own average of June 2010, the last month before the drought pushed wheat up, and multiplied by 100. Wheat is US hard red winter wheat, maize US No. 2 yellow maize and rice Thai white rice with 5% broken grains, all export prices in US dollars per tonne.",
        ],
    )

    # 4. Russian inflation, 2009 to 2012
    inflation = economics.get_inflation_rate(countries="Russia", period="monthly")
    inflation.index = inflation.index.astype(str)
    russia = inflation["Russia"]
    facts["Russia Jul 2010"] = russia["2010-07"]
    facts["Russia peak 2010-2011"] = (russia.loc["2010-01":"2011-12"].idxmax(), russia.loc["2010-01":"2011-12"].max())
    facts["Russia Dec 2011"] = russia["2011-12"]
    facts["Russia Apr 2012"] = russia["2012-04"]
    facts["Russia Dec 2025"] = russia["2025-12"]
    out["rwb-inflation"] = line(
        "Consumer price inflation in Russia",
        inflation.loc["2009-01":"2012-12"],
        {"Russia": "Russia, all items"},
        "percent",
        4,
        area=True,
        subtitle="Change in consumer prices over twelve months, January 2009 to December 2012",
        source=INFLATION,
        markers=ban,
        note=[
            "The rise of the consumer price index of the Russian statistics office over the twelve months to each month, as republished by the Bank for International Settlements. It covers all items, so the line also moves with energy, services and everything else people buy, not only with bread and other food.",
            f"Inflation was {russia['2010-07']:.1%} in July 2010 and {russia.loc['2010-01':'2011-12'].max():.1%} at its high in {pd.Timestamp(russia.loc['2010-01':'2011-12'].idxmax() + '-01'):%B %Y}.",
        ],
    )

    # 5. Then and Now: wheat after July 2010 and rice after June 2023, 30 months
    compare = pd.DataFrame(
        {
            "Wheat": after(prices["Wheat US HRW"], "2010-07", 30),
            "Rice": after(prices["Rice Thai 5%"], "2023-06", 30),
        }
    )
    compare.index.name = "months"
    facts["rice Jun 2023"] = prices.loc["2023-06", "Rice Thai 5%"]
    facts["rice max after"] = (
        prices.loc["2023-06":"2025-12", "Rice Thai 5%"].idxmax(),
        prices.loc["2023-06":"2025-12", "Rice Thai 5%"].max(),
    )
    facts["rice index max"] = (int(compare["Rice"].idxmax()), round(compare["Rice"].max(), 1))
    facts["wheat index max"] = (int(compare["Wheat"].idxmax()), round(compare["Wheat"].max(), 1))
    facts["rice index month 15 (Sep 2024)"] = round(compare.loc[15, "Rice"], 1)
    facts["rice index month 30 (Dec 2025)"] = round(compare.loc[30, "Rice"], 1)
    facts["wheat index month 12 (Jul 2011)"] = round(compare.loc[12, "Wheat"], 1)
    facts["wheat index month 30 (Jan 2013)"] = round(compare.loc[30, "Wheat"], 1)
    facts["rice Dec 2025"] = prices.loc["2025-12", "Rice Thai 5%"]
    out["rwb-then-now"] = line(
        "Wheat after Russia's ban and rice after India's ban",
        compare,
        {"Wheat": "Wheat from July 2010 (Russia)", "Rice": "Rice from June 2023 (India)"},
        "number",
        1,
        subtitle="Monthly average export price, last month before the ban = 100, 30 months",
        xname="Months after the last month before the ban",
        source=WORLD_BANK,
        markers=[{"x": "12", "label": "Russia lifts its ban"}, {"x": "15", "label": "India lifts its ban"}],
        note=[
            "Wheat is US hard red winter wheat with July 2010 at 100, the month before Russia announced its ban on 5 August 2010. Rice is Thai white rice with 5% broken grains with June 2023 at 100, the month before India banned exports of ordinary white rice on 20 July 2023. Both are export prices in US dollars per tonne.",
            f"Russia lifted its ban on 1 July 2011, month 12. India allowed sales again at the end of September 2024, month 15, first with a minimum price and from October without one. The rice line ends in December 2025, at ${prices.loc['2025-12', 'Rice Thai 5%']:.0f} a tonne.",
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
