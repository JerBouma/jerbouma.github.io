"""The charts of /articles/cotton-price-record-2011.

Writes assets/data/article-charts/cotton-price-record-2011.json and nothing else. Monthly
commodity prices (World Bank Pink Sheet, nominal and deflated with US consumer prices) come from
the Finance Toolkit's Economics module, the daily ICE cotton futures from its Toolkit class
(FinancialModelingPrep, key in FINANCIAL_MODELING_PREP_API_KEY).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cotton-price-record-2011.py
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

SLUG = "cotton-price-record-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

COTTON = "Cotton A Index"
WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
WORLD_BANK_REAL = "World Bank, Commodity Price Data (The Pink Sheet); US Bureau of Labor Statistics, consumer price index"
FUTURES = "ICE Futures US cotton No. 2 futures via FinancialModelingPrep"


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

    # 1. Daily ICE cotton futures, June 2010 to June 2011
    toolkit = Toolkit(["CTUSX"], api_key=API_KEY, start_date="2010-06-01", end_date="2011-06-30", benchmark_ticker=None)
    daily = toolkit.get_historical_data()["Close"].astype(float)
    if isinstance(daily, pd.DataFrame):
        daily = daily.iloc[:, 0]
    daily.index = daily.index.astype(str)
    daily = daily.sort_index().rename("Cotton")
    facts["futures 1 Jun 2010"] = daily.iloc[0]
    facts["futures 30 Jul 2010"] = daily.loc[:"2010-07-30"].iloc[-1]
    facts["futures 1 Oct 2010"] = daily["2010-10-01"]
    facts["futures first close above 200"] = daily[daily > 200].index[0]
    facts["futures max"] = (daily.idxmax(), daily.max())
    facts["futures max / 30 Jul 2010"] = round(daily.max() / daily.loc[:"2010-07-30"].iloc[-1], 3)
    facts["futures 30 Jun 2011"] = daily.iloc[-1]
    facts["futures 30 Jun 2011 / max"] = round(daily.iloc[-1] / daily.max(), 3)
    out["cot-daily"] = line(
        "Cotton futures in New York",
        daily.to_frame(),
        {"Cotton": "Cotton No. 2 futures, nearest contract"},
        "number",
        2,
        subtitle="Daily closing price in US cents per pound, 1 June 2010 to 30 June 2011",
        source=FUTURES,
        markers=[
            {"x": "2010-08-02", "label": "Floods in Pakistan"},
            {"x": "2010-10-01", "label": "India's export cap"},
            {"x": "2011-02-17", "label": "Above $2"},
            {"x": "2011-03-07", "label": "High"},
        ],
        note=[
            "Closing prices of the nearest cotton No. 2 futures contract on ICE Futures US in New York, in US cents per pound (a pound is about 0.45 kilograms). The series moves to the next contract before one expires, which can add a step on the day it switches. A single contract can trade higher in its last weeks than this series shows.",
            f"The price closed at {daily.loc[:'2010-07-30'].iloc[-1]:.0f} cents on 30 July 2010, first above 200 cents on 17 February 2011 and at its high of {daily.max():.0f} cents on 7 March 2011. India's cap on exports for the 2010/11 season applied from 1 October 2010.",
        ],
    )

    # 2. Cotton against maize and oil, August 2010 = 100
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    prices = economics.get_commodity_prices(commodity=[COTTON, "Maize", "Crude oil Brent"])
    prices.index = prices.index.astype(str)
    cotton = prices[COTTON]
    indexed = prices.loc["2010-01":"2011-12"] / prices.loc["2010-08"] * 100
    for column in [COTTON, "Maize", "Crude oil Brent"]:
        facts[f"{column} Mar 2011 index"] = round(indexed.loc["2011-03", column], 1)
        facts[f"{column} max index"] = (indexed[column].idxmax(), round(indexed[column].max(), 1))
    out["cot-others"] = line(
        "Prices of cotton, maize and Brent crude oil",
        indexed,
        {COTTON: "Cotton", "Maize": "Maize", "Crude oil Brent": "Brent crude oil"},
        "number",
        1,
        subtitle="Monthly average prices in US dollars, August 2010 = 100, January 2010 to December 2011",
        source=WORLD_BANK,
        markers=[{"x": "2011-03", "label": "Cotton's high"}],
        note=[
            "Each price is divided by its own average of August 2010, the month the floods in Pakistan reached the cotton fields, and multiplied by 100. Cotton is the Cotlook A Index of cotton delivered to Far Eastern ports, maize US No. 2 yellow maize and oil the price of a barrel of Brent crude, all in US dollars.",
            f"By March 2011 cotton stood at {indexed.loc['2011-03', COTTON]:.0f}, maize at {indexed.loc['2011-03', 'Maize']:.0f} and oil at {indexed.loc['2011-03', 'Crude oil Brent']:.0f}.",
        ],
    )

    # 3. The real price, 1960 to 2015 and 1960 to 2025
    real = economics.get_commodity_prices(commodity=COTTON, deflate_with="United States")
    real.index = real.index.astype(str)
    real_cotton = real[COTTON]
    facts["real max"] = (real_cotton.idxmax(), round(real_cotton.max(), 2))
    facts["real Mar 2011"] = round(real_cotton["2011-03"], 2)
    facts["real Mar 2011 / max"] = round(real_cotton["2011-03"] / real_cotton.max(), 3)
    facts["real 1960 average"] = round(real_cotton.loc["1960-01":"1960-12"].mean(), 2)
    facts["real min"] = (real_cotton.idxmin(), round(real_cotton.min(), 2))
    facts["real Dec 2025"] = round(real_cotton["2025-12"], 2)
    facts["nominal Mar 2011"] = cotton["2011-03"]
    facts["nominal max before 2010"] = (cotton.loc[:"2009-12"].idxmax(), cotton.loc[:"2009-12"].max())
    facts["nominal Mar 2011 / Aug 2010"] = round(cotton["2011-03"] / cotton["2010-08"], 3)
    facts["nominal Dec 2025"] = cotton["2025-12"]
    facts["nominal Dec 2025 cents per pound"] = round(cotton["2025-12"] / 2.20462 * 100, 1)
    events = [{"x": "1974-01", "label": "High of 1974"}, {"x": "2011-03", "label": "Record of 2011"}]
    out["cot-real"] = {
        "type": "tabs",
        "title": "Real price of cotton",
        "subtitle": "Monthly average price in US dollars per kilogram, in dollars of December 2025",
        "source": WORLD_BANK_REAL,
        "note": [
            "The World Bank's monthly Cotlook A Index, the average offering price of cotton delivered to Far Eastern ports, multiplied by the US consumer price index of December 2025 and divided by that of each month. October 2025 is left empty, as the US statistics office published no consumer prices for that month.",
            f"In dollars of the day the price of March 2011, ${cotton['2011-03']:.2f} a kilogram, was twice the earlier high of ${cotton.loc[:'2009-12'].max():.2f} in May 1995. In dollars of December 2025 it was ${real_cotton['2011-03']:.2f}, against ${real_cotton.max():.2f} in January 1974 and ${real_cotton.min():.2f} at the low of October 2001.",
        ],
        "tabs": [
            tab(
                "1960 to 2015",
                line("Real price of cotton", real.loc["1960-01":"2015-12"], {COTTON: "Cotton, real"}, "number", 2, area=True, markers=events),
            ),
            tab(
                "1960 to 2025",
                line("Real price of cotton", real.loc["1960-01":"2025-12"], {COTTON: "Cotton, real"}, "number", 2, area=True, markers=events),
            ),
        ],
    }

    # 4. The fall and China's reserve, 2011 to 2016
    fall = prices.loc["2010-01":"2016-12", [COTTON]]
    facts["nominal Dec 2011"] = cotton["2011-12"]
    facts["nominal average Jan 2012 to Jun 2014"] = round(cotton.loc["2012-01":"2014-06"].mean(), 2)
    facts["nominal Nov 2014"] = cotton["2014-11"]
    facts["nominal average 2015"] = round(cotton.loc["2015-01":"2015-12"].mean(), 2)
    out["cot-reserve"] = line(
        "Price of cotton",
        fall,
        {COTTON: "Cotton, Cotlook A Index"},
        "number",
        2,
        area=True,
        subtitle="Monthly average price in US dollars per kilogram, January 2010 to December 2016",
        source=WORLD_BANK,
        markers=[
            {"x": "2011-03", "label": "Record"},
            {"x": "2011-09", "label": "China's reserve buying"},
            {"x": "2014-04", "label": "Reserve buying ends"},
        ],
        note=[
            "The World Bank's Cotlook A Index in US dollars per kilogram, in dollars of the day.",
            f"From January 2012 to June 2014, while China bought for its reserve, the price averaged ${cotton.loc['2012-01':'2014-06'].mean():.2f} a kilogram. In 2015, the first full year without the reserve buying, it averaged ${cotton.loc['2015-01':'2015-12'].mean():.2f}.",
        ],
    )

    # 5. Then and Now: from the high of March 2011 and of May 2022
    compare = pd.DataFrame({"2011": after(cotton, "2011-03", 57), "2022": after(cotton, "2022-05", 57)})
    compare.index.name = "months"
    facts["May 2022"] = cotton["2022-05"]
    facts["May 2022 / Mar 2011"] = round(cotton["2022-05"] / cotton["2011-03"], 3)
    for month in [6, 12, 24, 43]:
        facts[f"month {month}"] = (round(compare.loc[month, "2011"], 1), round(compare.loc[month, "2022"], 1))
    out["cot-then-now"] = line(
        "Price of cotton after the highs of 2011 and 2022",
        compare,
        {"2011": "From March 2011", "2022": "From May 2022"},
        "number",
        1,
        subtitle="Monthly average price in US dollars, month of the high = 100, 57 months",
        xname="Months after the high",
        source=WORLD_BANK,
        note=[
            "The World Bank's Cotlook A Index in US dollars of the day, divided by its average in the month of each high (March 2011 and May 2022) and multiplied by 100. The line from May 2022 ends in December 2025, month 43.",
            f"A kilogram cost ${cotton['2011-03']:.2f} in March 2011, ${cotton['2022-05']:.2f} in May 2022 and ${cotton['2025-12']:.2f} in December 2025.",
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
