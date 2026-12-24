"""The charts of /articles/ecuador-dollarisation-2000.

Writes assets/data/article-charts/ecuador-dollarisation-2000.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (World Bank, Global
Macro Database and the national consumer price index), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ecuador-dollarisation-2000.py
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

SLUG = "ecuador-dollarisation-2000"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

# the rate at which the sucre was fixed to the dollar on 9 January 2000
CONVERSION_RATE = 25_000


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def as_str(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1985-01-01", end_date="2025-12-31")
    out = {}

    oil = as_str(economics.get_commodity_prices(commodity="Crude oil average"))["Crude oil average"]
    sucre = as_str(economics.get_exchange_rates(countries=["Ecuador"], period="yearly"))["Ecuador"]
    inflation = as_str(economics.get_inflation_rate(countries=["Ecuador"], period="monthly"))["Ecuador"]
    cpi = as_str(economics.get_consumer_price_index(countries=["Ecuador"], period="yearly"))["Ecuador"]
    gdp = as_str(economics.get_gross_domestic_product(countries=["Ecuador"], inflation_adjusted=True))["Ecuador"]
    per_person = as_str(economics.get_real_gross_domestic_product_per_capita(countries=["Ecuador", "Colombia"]))

    # 1. Oil, monthly, 1996 to 2001
    out["ecu-oil"] = {
        **line(
            "Price of crude oil",
            pd.DataFrame({"Oil": oil.loc["1996-01":"2001-12"]}),
            {"Oil": "Crude oil"},
            "price",
            2,
            markers=markers(("1997-10", "El Niño floods"), ("1999-03", "Bank holiday"), ("2000-01", "Dollar")),
            yname="US dollars per barrel",
        ),
        "subtitle": "Average of Brent, Dubai and West Texas Intermediate, US dollars per barrel, monthly, January 1996 to December 2001",
        "note": [
            "The price is the World Bank's average of three crude oils, in dollars of each month, not adjusted for inflation. Ecuador's own crude, sold at a discount, moved with it.",
            "The El Niño rains hit the coast from late 1997 into the first half of 1998, so the marker shows roughly when they began.",
        ],
        "source": "World Bank, Commodity Price Data (Pink Sheet)",
    }

    # 2. The sucre, yearly average, 1985 to 1999 (from 2000 the database counts in dollars)
    out["ecu-sucre"] = {
        **line(
            "Price of a US dollar in Ecuadorian sucres",
            pd.DataFrame({"Sucres": sucre.loc["1985":"1999"]}),
            {"Sucres": "Sucres per dollar"},
            "number",
            0,
            markers=markers(("1999", "Sucre floats"),),
            log=True,
            yname="Sucres per dollar (log scale)",
        ),
        "subtitle": "Sucres per US dollar, average of each year, 1985 to 1999, log scale",
        "note": [
            "Each value is the average rate over the year, so the end of 1999 was weaker than the 1999 point: on 9 January 2000 the sucre was fixed at 25,000 to the dollar.",
            "On a log scale each step of the same height is the same percentage change, so the years in which the sucre fell fastest show as the steepest parts.",
            "From 2000 the database counts Ecuador in US dollars, so the series ends in 1999.",
        ],
        "source": GMD,
    }

    # 3. Inflation over 12 months, monthly, 1997 to 2004 and 1997 to 2025
    events = markers(("1999-03", "Bank holiday"), ("2000-01", "Dollar"), ("2000-09", "Sucre retired"))
    out["ecu-inflation"] = {
        "type": "tabs",
        "title": "Inflation in Ecuador",
        "subtitle": "Consumer prices on the same month a year before, monthly, January 1997 to December 2004 and to December 2025",
        "note": [
            "Inflation is the rise in the national consumer price index over the previous 12 months. It peaked at 108% in September 2000.",
            "Because it compares each month with the same month a year before, the price rises of late 1999 still count in the rate for most of 2000.",
        ],
        "source": "National consumer price index (INEC) via the IMF",
        "tabs": [
            tab("1997 to 2004", line("Inflation in Ecuador", pd.DataFrame({"Inflation": inflation.loc["1997-01":"2004-12"]}), {"Inflation": "Inflation over 12 months"}, "percent", markers=events)),
            tab(
                "1997 to 2025",
                line(
                    "Inflation in Ecuador",
                    pd.DataFrame({"Inflation": inflation.loc["1997-01":"2025-12"]}),
                    {"Inflation": "Inflation over 12 months"},
                    "percent",
                    markers=markers(("2000-01", "Dollar"),),
                ),
            ),
        ],
    }

    # 4. Prices in dollars and real GDP, yearly, 1990 to 2008, 1998 = 100
    dollars = sucre.copy()
    dollars.loc["2000":] = CONVERSION_RATE
    in_dollars = cpi / dollars
    in_dollars = in_dollars / in_dollars.loc["1998"] * 100
    real_gdp = gdp / gdp.loc["1998"] * 100
    yearly = pd.DataFrame({"Prices": in_dollars, "GDP": real_gdp}).loc["1990":"2008"]
    out["ecu-dollar-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in dollars and real GDP of Ecuador",
        "subtitle": "Yearly, 1990 to 2008, 1998 = 100",
        "note": [
            "Prices in dollars are the consumer price index divided by the average price of a dollar in sucres each year, with 25,000 sucres from 2000. The index says how expensive Ecuador was for someone paid in dollars.",
            "Real GDP is adjusted for inflation, from the revised national accounts. The first estimates of 1999 and 2000 showed a fall of 7% to 8% in 1999. The revised figures show a smaller one.",
        ],
        "source": f"{GMD}",
        "tabs": [
            tab("Prices in dollars", line("Consumer prices of Ecuador in US dollars", yearly, {"Prices": "Prices in dollars"}, "number", 1, markers=markers(("1999", "Sucre falls"), ("2000", "Dollar")), min=50)),
            tab("Real GDP", line("Real GDP of Ecuador", yearly, {"GDP": "Real GDP"}, "number", 1, markers=markers(("1999", "Sucre falls"), ("2000", "Dollar")), min=70)),
        ],
    }

    # 5. Then and Now: real GDP per person after the oil crash of 2014, 2014 = 100
    rebased = per_person / per_person.loc["2014"] * 100
    names = {"Ecuador": "Ecuador", "Colombia": "Colombia"}
    out["ecu-then-now"] = {
        "type": "tabs",
        "title": "Real GDP per person of Ecuador and Colombia",
        "subtitle": "Yearly, 2012 to 2019 and 2012 to 2025, 2014 = 100",
        "note": [
            "GDP per person is adjusted for inflation and counted in each country's own currency, so the comparison is between growth rates, not levels.",
            "Ecuador was also hit by an earthquake on its coast in April 2016 and cut government spending in those years, so not all of the gap comes from having no currency of its own.",
        ],
        "source": GMD,
        "tabs": [
            tab("2012 to 2019", line("Real GDP per person of Ecuador and Colombia", rebased.loc["2012":"2019"], names, "number", 1, markers=markers(("2014", "Oil falls"), ("2016", "Earthquake")), min=85)),
            tab("2012 to 2025", line("Real GDP per person of Ecuador and Colombia", rebased.loc["2012":"2025"], names, "number", 1, markers=markers(("2014", "Oil falls"), ("2020", "Pandemic")), min=85)),
        ],
    }

    # Numbers used in the text
    print("oil 1996-97 avg", oil.loc["1996-01":"1997-12"].mean(), "low", oil.loc["1997-01":"1999-12"].idxmin(), oil.loc["1997-01":"1999-12"].min(), "Sep 2000", oil.loc["2000-09"])
    print("sucre 1985", sucre.loc["1985"], "1998", sucre.loc["1998"], "1999", sucre.loc["1999"], "1998 to 25000", 1 - sucre.loc["1998"] / CONVERSION_RATE)
    print("inflation peak", inflation.loc["1997-01":"2004-12"].idxmax(), inflation.loc["1997-01":"2004-12"].max())
    print("inflation dec 1999", inflation.loc["1999-12"], "dec 2000", inflation.loc["2000-12"], "dec 2001", inflation.loc["2001-12"], "dec 2002", inflation.loc["2002-12"], "dec 2003", inflation.loc["2003-12"])
    print("first month below 10%", inflation.loc["2000-01":][inflation.loc["2000-01":] < 0.10].index[0])
    print("inflation dec 2025", inflation.loc["2025-12"], "2025 range", inflation.loc["2025-01":"2025-12"].min(), inflation.loc["2025-01":"2025-12"].max())
    print("prices in dollars", in_dollars.loc["1997":"2004"].round(1).to_dict())
    print("real gdp", real_gdp.loc["1997":"2004"].round(1).to_dict())
    peso = as_str(economics.get_exchange_rates(countries=["Colombia"], period="yearly"))["Colombia"]
    print("Colombian peso lost 2014-2016", 1 - peso.loc["2014"] / peso.loc["2016"])
    print("per person", rebased.loc["2014":"2025"].round(1).to_dict())
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
