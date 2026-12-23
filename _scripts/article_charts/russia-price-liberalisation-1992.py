"""The charts of /articles/russia-price-liberalisation-1992.

Writes assets/data/article-charts/russia-price-liberalisation-1992.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/russia-price-liberalisation-1992.py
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

SLUG = "russia-price-liberalisation-1992"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
OECD = "OECD, consumer price indices"
BIS_FX = "Bank for International Settlements, bilateral exchange rates"
BIS_RATE = "Bank for International Settlements, central bank policy rates"
BIS_CPI = "Bank for International Settlements, consumer prices"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt, digits=4, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def text_index(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def month_names(frame):
    """Month labels as Feb 92 instead of 1992-02."""
    frame = frame.copy()
    frame.index = [pd.Period(label, freq="M").strftime("%b %y") for label in frame.index]
    return frame


def daily(series):
    series = series.astype(float).dropna()
    series.index = pd.to_datetime(series.index.astype(str))
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

    # yearly inflation, policy rates, output and the real exchange rate of the Global Macro Database
    inflation = text_index(economics.get_inflation_rate(period="yearly", rounding=8)["Russia"])
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()["Russia"])
    unemployment = text_index(economics.get_unemployment_rate(period="yearly")["Russia"])
    real_rate = text_index(economics.get_real_effective_exchange_rate()["Russia"])

    # monthly consumer prices of the OECD (from January 1992) and the BIS policy rate
    monthly_prices = text_index(economics.get_consumer_price_index(period="monthly", oecd_source=True, rounding=10)["Russia"]).dropna()
    policy = text_index(economics.get_central_bank_policy_rate(period="monthly")["Russia"])

    # daily rouble and peso per dollar of the BIS
    fx = economics.get_exchange_rates(period="daily")
    rouble = daily(fx["Russia"]) * 1000  # the BIS gives roubles of 1998, which took three zeros off
    peso = daily(fx["Argentina"])

    # monthly consumer prices of Argentina of the BIS
    argentina_prices = text_index(economics.get_consumer_price_index(period="monthly", rounding=10)["Argentina"]).dropna()

    freed = [{"x": "1992", "label": "Prices freed"}]

    # 1. prices: per month in 1992 to 1995, per year 1985 to 2000 and 1985 to 2025
    per_month = monthly_prices.pct_change().loc["1992-02":"1995-12"]
    out["rpl-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Russia",
        "subtitle": "Change in consumer prices on the month before, February 1992 to December 1995, and consumer price inflation per year, log scale, 1985 to 2000 and 1985 to 2025",
        "note": [
            "The monthly index starts in January 1992, the month the prices were freed, so the jump of that month itself is not in it. Official figures of the time put it at about 245%.",
            "The yearly figure compares the average price level of a year with that of the year before: 1,592% for 1992.",
            "Russia's yearly inflation was 8.7% in 2025.",
        ],
        "source": f"{OECD}; {GMD}",
        "tabs": [
            tab("Per month", line("Change in consumer prices in Russia on the month before", month_names(pd.DataFrame({"Change": per_month})), {"Change": "Change on the month before"}, "percent", area=True,
                markers=[{"x": "Jul 92", "label": "New central bank head"}, {"x": "Oct 94", "label": "Black Tuesday"}])),
            tab("1985 to 2000", line("Consumer price inflation in Russia per year", pd.DataFrame({"Inflation": inflation}).loc["1985":"2000"], {"Inflation": "Inflation"}, "percent", log=True, markers=freed)),
            tab("1985 to 2025", line("Consumer price inflation in Russia per year", pd.DataFrame({"Inflation": inflation}).loc["1985":"2025"], {"Inflation": "Inflation"}, "percent", log=True, markers=freed)),
        ],
    }

    # 2. the central bank's rate against inflation over twelve months
    over_twelve = monthly_prices.pct_change(12)
    rates = pd.DataFrame({"Policy rate": policy, "Inflation": over_twelve}).loc["1993-01":"1997-12"]
    real = ((1 + rates["Policy rate"]) / (1 + rates["Inflation"]) - 1).to_frame("Real rate")
    yearly_rates = pd.DataFrame({"Policy rate": text_index(economics.get_central_bank_policy_rate(period="yearly")["Russia"]), "Inflation": inflation}).loc["1992":"2000"]
    out["rpl-rate"] = {
        "type": "tabs",
        "title": "The central bank's rate and inflation in Russia",
        "subtitle": "Refinancing rate of the Central Bank of Russia and the change in consumer prices over twelve months, monthly, January 1993 to December 1997, the real rate after inflation, and both per year, 1992 to 2000",
        "note": [
            "The rate is the Central Bank of Russia's refinancing rate, a yearly rate, at the end of each month. Inflation over twelve months starts in January 1993, the first month that can be compared with a month a year earlier.",
            "The real rate is (1 + rate) / (1 + inflation) - 1. In the yearly tab the rate is the one at the end of the year and inflation the change in the average price level, so 1992 compares a rate of 80% with inflation of 1,592%.",
        ],
        "source": f"{BIS_RATE}; {OECD}; {GMD}",
        "tabs": [
            tab("Rate and inflation", line("Refinancing rate and inflation over twelve months in Russia", rates, {"Policy rate": "Refinancing rate", "Inflation": "Inflation over twelve months"}, "percent")),
            tab("Real rate", line("Refinancing rate after inflation in Russia", real, {"Real rate": "Real refinancing rate"}, "percent", area=True)),
            tab("Per year", line("Refinancing rate and inflation in Russia per year", yearly_rates, {"Policy rate": "Refinancing rate at the end of the year", "Inflation": "Inflation"}, "percent", log=True)),
        ],
    }

    # 3. what cash of 1991 bought later: the price level chained from the yearly inflation rates
    level = (1 + inflation.loc["1986":"2000"]).cumprod()
    level = level / level.loc["1991"]
    buys = (1000 / level).loc["1988":"2000"]
    out["rpl-savings"] = {
        "type": "tabs",
        "title": "What 1,000 roubles of 1991 bought later",
        "subtitle": "What 1,000 roubles bought at the average prices of each year, in roubles of 1991, log scale, 1988 to 2000, and the consumer price level, 1991 = 1, log scale, 1988 to 2000",
        "note": [
            "The price level is chained from the yearly inflation rates, so it uses the average prices of each year. At the prices of 1992, 1,000 roubles of 1991 bought as much as 59 roubles had bought in 1991. At the prices of 1993 it was 6 roubles, and at those of 1995 half a rouble.",
            "It is the value of cash, before interest. Savings accounts paid interest far below inflation in these years, so a deposit lost nearly as much. The rouble lost three zeros on 1 January 1998, which is not in these figures: they are in roubles of the time throughout.",
        ],
        "source": GMD,
        "tabs": [
            tab("1,000 roubles", line("What 1,000 roubles of 1991 bought later", pd.DataFrame({"Buys": buys}), {"Buys": "Roubles of 1991"}, "number", 2, log=True, markers=freed)),
            tab("Price level", line("Consumer price level in Russia, 1991 = 1", pd.DataFrame({"Level": level.loc["1988":"2000"]}), {"Level": "Price level"}, "number", 3, log=True, markers=freed)),
        ],
    }

    # 4. the rouble per dollar, daily, July 1992 to December 1996, and the real exchange rate
    rouble_window = rouble.loc["1992-07-01":"1996-12-31"]
    rouble_frame = pd.DataFrame({"Rouble": rouble_window})
    rouble_frame.index = rouble_frame.index.strftime("%Y-%m-%d")
    out["rpl-rouble"] = {
        "type": "tabs",
        "title": "The rouble",
        "subtitle": "Roubles per US dollar, official rate, daily, log scale, July 1992 to December 1996, and the real effective exchange rate, yearly, 1990 to 2000",
        "note": [
            "The Bank for International Settlements gives the rate in the rouble of 1998, which took three zeros off. I multiplied it by 1,000 to get the roubles people paid with in these years. It is the official rate of the central bank, which was set from the trading on the Moscow exchange and applied from the next day, so the fall of Black Tuesday, 11 October 1994, shows on 12 October.",
            "The real effective exchange rate sets the rouble against the currencies of Russia's trading partners and corrects for the difference in inflation. A higher figure means Russian goods had become dearer for foreigners.",
        ],
        "source": f"{BIS_FX}; {GMD}",
        "tabs": [
            tab("Roubles per dollar", line("Roubles per US dollar", rouble_frame, {"Rouble": "Roubles per dollar"}, "number", 0, log=True,
                markers=[{"x": "1994-10-12", "label": "Black Tuesday"}, {"x": "1995-07-06", "label": "Corridor"}])),
            tab("Real exchange rate", line("Real effective exchange rate of the rouble", pd.DataFrame({"Real": real_rate}).loc["1990":"2000"], {"Real": "Real effective exchange rate"}, "number", 1, kind="bar")),
        ],
    }

    # 5. output per person, 1989 = 100, 1985 to 2025, and unemployment
    index = per_person / per_person.loc["1989"] * 100
    out["rpl-output"] = {
        "type": "tabs",
        "title": "Output per person and unemployment in Russia",
        "subtitle": "Real GDP per person, 1989 = 100, yearly, 1985 to 2000 and 1985 to 2025, and unemployment as a share of the labour force, 1992 to 2000",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population. Russia was part of the Soviet Union until December 1991, and its figures before 1992 are estimates for the republic. Statistics of the early 1990s counted the state factories well and the new private trade badly.",
            "Output per person was lowest in 1998, at 56 with 1989 at 100, passed the level of 1989 in 2007 and was 142 in 2025.",
        ],
        "source": GMD,
        "tabs": [
            tab("1985 to 2000", line("Real GDP per person in Russia", pd.DataFrame({"Index": index}).loc["1985":"2000"], {"Index": "Real GDP per person, 1989 = 100"}, "number", 1, area=True, markers=freed)),
            tab("1985 to 2025", line("Real GDP per person in Russia", pd.DataFrame({"Index": index}).loc["1985":"2025"], {"Index": "Real GDP per person, 1989 = 100"}, "number", 1, area=True, markers=freed)),
            tab("Unemployment", line("Unemployment in Russia", pd.DataFrame({"Unemployment": unemployment}).loc["1992":"2000"], {"Unemployment": "Unemployment"}, "percent", kind="bar")),
        ],
    }

    # 6. Argentina from December 2023
    devaluation = [{"x": "2023-12", "label": "Devaluation"}]
    arg_month = pd.DataFrame({"Change": argentina_prices.pct_change()}).loc["2023-01":"2025-12"]
    arg_twelve = pd.DataFrame({"Change": argentina_prices.pct_change(12)}).loc["2023-01":"2025-12"]
    peso_frame = pd.DataFrame({"Peso": peso.loc["2023-01-01":"2025-12-31"]})
    peso_frame.index = peso_frame.index.strftime("%Y-%m-%d")
    out["rpl-then-now"] = {
        "type": "tabs",
        "title": "Argentina after the devaluation of December 2023",
        "subtitle": "Change in consumer prices on the month before and over twelve months, monthly, January 2023 to December 2025, and pesos per US dollar, official rate, daily, January 2023 to December 2025",
        "note": [
            "The official rate went from 366.5 pesos per dollar on 12 December 2023 to 800 the next day, and then moved in small steps of about 2% a month. From April 2025 it could move within a band.",
            "Consumer prices rose 25.1% in December 2023 and between 1.5% and 4.4% a month from May 2024 to December 2025. Over twelve months they were 210% higher in December 2023 and 31.7% in December 2025.",
        ],
        "source": f"{BIS_CPI}; {BIS_FX}",
        "tabs": [
            tab("Per month", line("Change in consumer prices in Argentina on the month before", month_names(arg_month), {"Change": "Change on the month before"}, "percent", area=True, markers=[{"x": "Dec 23", "label": "Devaluation"}])),
            tab("Over twelve months", line("Change in consumer prices in Argentina over twelve months", arg_twelve, {"Change": "Change over twelve months"}, "percent", area=True, markers=devaluation)),
            tab("Pesos per dollar", line("Pesos per US dollar", peso_frame, {"Peso": "Pesos per dollar"}, "number", 1, markers=[{"x": "2023-12-13", "label": "Devaluation"}])),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
