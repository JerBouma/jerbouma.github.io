"""The charts of /articles/hurricane-katrina-gas-prices.

Writes assets/data/article-charts/hurricane-katrina-gas-prices.json and nothing else.
The daily futures prices need a FinancialModelingPrep key; the rest comes from the
Finance Toolkit's Economics module.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hurricane-katrina-gas-prices.py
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

SLUG = "hurricane-katrina-gas-prices"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
FUTURES = "NYMEX futures via FinancialModelingPrep"
BLS = "US Bureau of Labor Statistics, consumer price index (CPI-U)"

# US market holidays on which the futures series repeats the previous close
HOLIDAYS = ["2005-09-05", "2017-09-04"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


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


def futures(tickers, start, end) -> pd.DataFrame:
    toolkit = Toolkit(tickers, api_key=API_KEY, start_date=start, end_date=end, benchmark_ticker=None)
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    return close.drop(index=[day for day in HOLIDAYS if day in close.index]).sort_index()


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    # 1. Crude oil and gasoline futures around Katrina, 26 August 2005 = 100
    daily = futures(["CLUSD", "RBUSD", "NGUSD"], "2005-08-01", "2005-10-31")
    base = daily.loc["2005-08-26"]
    rebased = daily / base * 100
    facts["oil peak"] = (rebased["CLUSD"].idxmax(), round(rebased["CLUSD"].max() - 100, 1))
    facts["gasoline peak"] = (rebased["RBUSD"].idxmax(), round(rebased["RBUSD"].max() - 100, 1))
    after = rebased.loc["2005-08-30":]
    facts["oil back below 26 Aug"] = after.index[after["CLUSD"] < 100][0]
    facts["gasoline back below 26 Aug"] = after.index[after["RBUSD"] < 100][0]
    facts["26 Aug closes"] = base.round(4).to_dict()
    out["hk-futures"] = line(
        "Crude oil and gasoline futures",
        rebased,
        {"RBUSD": "Gasoline", "CLUSD": "Crude oil (WTI)"},
        "number",
        1,
        subtitle="Daily closing prices, 26 August 2005 = 100, 1 August to 31 October 2005",
        source=FUTURES,
        markers=[{"x": "2005-08-29", "label": "Katrina"}, {"x": "2005-09-23", "label": "Rita"}],
        note=[
            "Closing prices of the nearest New York (NYMEX) futures contracts: light sweet crude oil (WTI) and gasoline for delivery in New York Harbor, both on 26 August 2005, the last trading day before Katrina came ashore in Louisiana, set to 100. Labor Day, 5 September, when the exchange was closed, is left out.",
            f"On 26 August crude oil closed at ${base['CLUSD']:.2f} a barrel and gasoline at ${base['RBUSD']:.2f} a gallon. Hurricane Rita came ashore on the Texas and Louisiana coast on 24 September, a Saturday; the marker sits on the Friday before.",
        ],
    )

    # 2. Natural gas, monthly, 2004 to 2007 and 2004 to 2025
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    gas = economics.get_commodity_prices(commodity=["Natural gas US", "Crude oil WTI"]).astype(float)
    gas.index = gas.index.astype(str)
    first = gas["Natural gas US"].first_valid_index()
    facts["natural gas record month"] = (gas["Natural gas US"].idxmax(), gas["Natural gas US"].max(), "since", first)
    real = economics.get_commodity_prices(commodity="Natural gas US", deflate_with="United States")["Natural gas US"].astype(float)
    real.index = real.index.astype(str)
    facts["natural gas real record month"] = (real.idxmax(), round(real.max(), 2))
    facts["natural gas Jan-Jul 2005 average"] = round(gas.loc["2005-01":"2005-07", "Natural gas US"].mean(), 2)
    facts["natural gas Aug, Oct, Dec 2005, Feb 2006"] = gas.loc[["2005-07", "2005-08", "2005-10", "2005-12", "2006-02"], "Natural gas US"].to_dict()
    facts["natural gas December 2025"] = gas.loc["2025-12", "Natural gas US"]
    facts["natural gas 2025 average"] = round(gas.loc["2025-01":"2025-12", "Natural gas US"].mean(), 2)
    facts["natural gas Dec 2025 vs Oct 2005 real"] = round(real.loc["2025-12"] / real.loc["2005-10"] - 1, 3)
    short = gas.loc["2004-01":"2007-12"]
    long = gas.loc["2004-01":"2025-12"]
    out["hk-natural-gas"] = {
        "type": "tabs",
        "title": "US natural gas price",
        "subtitle": "Henry Hub, US dollars per million British thermal units, monthly average, 2004 to 2007 and 2004 to 2025",
        "source": WORLD_BANK,
        "note": [
            "The World Bank's US natural gas price is the monthly average spot price at Henry Hub in Louisiana, where the main US pipelines meet and the New York futures contract is delivered.",
            f"October 2005, at ${gas.loc['2005-10', 'Natural gas US']:.2f}, is the highest monthly price in the series, which starts in {pd.Period(first, freq='M').strftime('%B %Y')}. The highest daily futures close came later, on 13 December 2005, at $15.38, as the heating season began.",
        ],
        "tabs": [
            {
                **line("US natural gas price", short, {"Natural gas US": "Natural gas"}, "price", 2,
                       markers=[{"x": "2005-09", "label": "Katrina and Rita"}]),
                "label": "2004 to 2007",
            },
            {
                **line("US natural gas price", long, {"Natural gas US": "Natural gas"}, "price", 2,
                       markers=[{"x": "2005-08", "label": "Katrina"}, {"x": "2017-08", "label": "Harvey"}]),
                "label": "2004 to 2025",
            },
        ],
    }

    # 3. US inflation: energy and all items, 2003 to 2007
    energy = economics.get_inflation_rate(countries="United States", period="monthly", measure="energy")["United States"].astype(float)
    energy.index = energy.index.astype(str)
    headline = economics.get_inflation_rate(countries="United States", period="monthly")["United States"].astype(float)
    headline.index = headline.index.astype(str)
    core = economics.get_inflation_rate(countries="United States", period="monthly", measure="core")["United States"].astype(float)
    core.index = core.index.astype(str)
    inflation = pd.DataFrame({"Energy": energy, "All items": headline, "Core": core}).loc["2003-01":"2007-12"]
    facts["energy inflation Jul, Aug, Sep, Oct 2005"] = inflation.loc[["2005-07", "2005-08", "2005-09", "2005-10"], "Energy"].round(4).to_dict()
    facts["all items Sep 2005"] = round(inflation.loc["2005-09", "All items"], 4)
    facts["core Sep 2005"] = round(inflation.loc["2005-09", "Core"], 4)
    facts["energy inflation peak 2003-2007"] = (inflation["Energy"].idxmax(), round(inflation["Energy"].max(), 4))
    facts["energy inflation Dec 2025"] = round(energy.loc["2025-12"], 4) if "2025-12" in energy.index else None
    out["hk-inflation"] = line(
        "US inflation: energy and all items",
        inflation,
        {"Energy": "Energy", "All items": "All items"},
        "percent",
        4,
        subtitle="Change in consumer prices over 12 months, monthly, 2003 to 2007",
        source=BLS,
        markers=[{"x": "2005-09", "label": "Katrina and Rita"}],
        note=[
            "Energy in the consumer price index covers gasoline and other motor fuel, heating oil, and the gas and electricity that households buy from utilities.",
            f"Without food and energy (core inflation) prices rose {inflation.loc['2005-09', 'Core']:.1%} in the twelve months to September 2005.",
        ],
    )

    # 4. Then and Now: Katrina and Harvey, by trading days from the last close before landfall
    katrina = futures(["RBUSD", "NGUSD"], "2005-08-01", "2005-11-30").loc["2005-08-26":]
    harvey = futures(["RBUSD", "NGUSD"], "2017-08-01", "2017-11-30").loc["2017-08-25":]
    days = 31
    k = (katrina / katrina.iloc[0] * 100).iloc[:days].reset_index(drop=True)
    h = (harvey / harvey.iloc[0] * 100).iloc[:days].reset_index(drop=True)
    facts["Katrina window ends"] = katrina.index[days - 1]
    facts["Harvey window ends"] = harvey.index[days - 1]
    facts["Katrina gasoline max"] = round(k["RBUSD"].max() - 100, 1)
    facts["Harvey gasoline max"] = (harvey.index[h["RBUSD"].idxmax()], round(h["RBUSD"].max() - 100, 1))
    facts["Katrina natural gas max (30 days)"] = round(k["NGUSD"].max() - 100, 1)
    facts["Harvey natural gas max (30 days)"] = round(h["NGUSD"].max() - 100, 1)
    facts["Harvey 25 Aug closes"] = harvey.iloc[0].round(4).to_dict()
    gasoline = pd.DataFrame({"Katrina, 2005": k["RBUSD"], "Harvey, 2017": h["RBUSD"]})
    natgas = pd.DataFrame({"Katrina, 2005": k["NGUSD"], "Harvey, 2017": h["NGUSD"]})
    names = {"Katrina, 2005": "Katrina, 2005", "Harvey, 2017": "Harvey, 2017"}
    out["hk-then-now"] = {
        "type": "tabs",
        "title": "Gasoline and natural gas futures after Katrina and Harvey",
        "subtitle": "Daily closing prices by trading days from the last close before landfall (26 August 2005 and 25 August 2017 = 100)",
        "source": FUTURES,
        "note": [
            "Day 0 is the last close before each storm reached land: Friday 26 August 2005 for Katrina, which came ashore in Louisiana on 29 August, and Friday 25 August 2017 for Harvey, which came ashore in Texas that night. Labor Day, when the exchange was closed, is left out of both. The chart runs 30 trading days after day 0.",
            f"On 25 August 2017 gasoline futures closed at ${harvey.iloc[0]['RBUSD']:.2f} a gallon and natural gas at ${harvey.iloc[0]['NGUSD']:.2f} per million British thermal units.",
        ],
        "tabs": [
            {**line("Gasoline futures", gasoline, names, "number", 1, xname="Trading days from the last close before landfall"), "label": "Gasoline"},
            {**line("Natural gas futures", natgas, names, "number", 1, xname="Trading days from the last close before landfall"), "label": "Natural gas"},
        ],
    }
    for chart in out["hk-then-now"]["tabs"]:
        chart["x"] = [str(i) for i in range(days)]
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
