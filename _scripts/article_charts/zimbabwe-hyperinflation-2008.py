"""The charts of /articles/zimbabwe-hyperinflation-2008.

Writes assets/data/article-charts/zimbabwe-hyperinflation-2008.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: Zimbabwe's yearly inflation,
exchange rate, real GDP per person and government revenue from the Global Macro Database. None
of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/zimbabwe-hyperinflation-2008.py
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

SLUG = "zimbabwe-hyperinflation-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def zimbabwe(frame) -> pd.Series:
    series = frame["Zimbabwe"].astype(float)
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

    # 1. Real GDP per person, 1998 = 100, 1990 to 2009 and 1990 to 2025
    per_person = zimbabwe(economics.get_real_gross_domestic_product_per_capita(countries=["Zimbabwe"]))
    per_person = (per_person / per_person.loc["1998"] * 100).to_frame("Zimbabwe")
    out["zhi-income"] = {
        "type": "tabs",
        "title": "Real GDP per person in Zimbabwe",
        "subtitle": "Output per person at constant prices, 1998 = 100, yearly, 1990 to 2009 and 1990 to 2025",
        "note": [
            "Real GDP per person is output at constant prices divided by the population. 1998 is the last year before output per person began to fall.",
            f"By 2008 output per person was {100 - per_person.loc['2008', 'Zimbabwe']:.0f}% below 1998. In 2025 it was {per_person.loc['2025', 'Zimbabwe']:.0f}, still {100 - per_person.loc['2025', 'Zimbabwe']:.0f}% below 1998.",
        ],
        "source": GMD,
        "tabs": [
            tab("1990 to 2009", chart("Real GDP per person", per_person.loc["1990":"2009"], {"Zimbabwe": "Real GDP per person"}, "number", 1, markers=markers(("2000", "Land seizures"), ("2009", "US dollar")))),
            tab("1990 to 2025", chart("Real GDP per person", per_person.loc["1990":"2025"], {"Zimbabwe": "Real GDP per person"}, "number", 1, markers=markers(("2000", "Land seizures"), ("2009", "US dollar")))),
        ],
    }

    # 2. Government revenue as a share of GDP, 1995 to 2012
    revenue = zimbabwe(economics.get_government_revenue_to_gdp_ratio(countries=["Zimbabwe"])).loc["1995":"2012"].to_frame("Zimbabwe")
    out["zhi-revenue"] = {
        **chart(
            "Government revenue of Zimbabwe",
            revenue,
            {"Zimbabwe": "Government revenue to GDP"},
            "percent",
            kind="bar",
            markers=markers(("2003", "Gono at the central bank"),),
        ),
        "subtitle": "General government revenue as a share of GDP, yearly, 1995 to 2012",
        "note": [
            "Revenue is what the government collected in taxes and other income, as a share of GDP in the same year. The database has no figures for 1998 to 2001.",
            f"Revenue was {revenue.loc['2004', 'Zimbabwe']:.0%} of GDP in 2004 and {revenue.loc['2008', 'Zimbabwe']:.1%} in 2008. In a year of hyperinflation both revenue and GDP in Zimbabwe dollars are rough estimates, so the share shows the direction more than the level.",
        ],
        "source": GMD,
    }

    # 3. Prices and the US dollar: inflation per year, the price level and the price of a dollar, 1995 to 2008
    inflation = zimbabwe(economics.get_inflation_rate(period="yearly", countries=["Zimbabwe"]))
    level = (1 + inflation.loc["1996":"2008"]).cumprod()
    level = level / level.loc["2000"]
    dollar = zimbabwe(economics.get_exchange_rates(period="yearly", countries=["Zimbabwe"]))
    dollar = (dollar / dollar.loc["2000"]).loc["1995":"2008"]
    events = markers(("2007", "Price order"),)
    out["zhi-prices"] = {
        "type": "tabs",
        "title": "Prices and the US dollar in Zimbabwe",
        "subtitle": "Change in consumer prices per year, the price level with 2000 = 1 and the price of one US dollar in Zimbabwe dollars with 2000 = 1, all on a log scale, yearly, 1995 to 2008",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. On a log scale every step up is the same multiple: 100% means prices doubled in a year, and 10,000% that they became 101 times as high.",
            f"The average price level of 2008 was about {round(level.loc['2008'] / level.loc['2007'], -4):,.0f} times that of 2007 and about {level.loc['2008'] / 1e12:.1f} trillion times that of 2000.",
            "The Zimbabwe dollar lost three zeros in August 2006, ten in August 2008 and twelve in February 2009. The database chains the exchange rate across these changes, so the price of the dollar is shown against 2000. It has no exchange rate for 2008, when the official rate was far from the rate in the street.",
        ],
        "source": GMD,
        "tabs": [
            tab("Inflation per year", chart("Consumer price inflation in Zimbabwe per year", inflation.loc["1995":"2008"].to_frame("Zimbabwe"), {"Zimbabwe": "Inflation"}, "percent", log=True, markers=events)),
            tab("Price level", chart("Consumer price level in Zimbabwe", level.to_frame("Zimbabwe"), {"Zimbabwe": "Price level, 2000 = 1"}, "number", 1, log=True, markers=events)),
            tab("Price of a US dollar", chart("Price of one US dollar in Zimbabwe dollars", dollar.to_frame("Zimbabwe"), {"Zimbabwe": "Price of a US dollar, 2000 = 1"}, "number", 2, log=True, markers=events)),
        ],
    }

    # 4. After the switch: inflation and growth of output per person, 2009 to 2018
    growth = zimbabwe(economics.get_real_gross_domestic_product_per_capita(countries=["Zimbabwe"])).pct_change()
    after = pd.DataFrame({"Inflation": inflation, "Growth": growth}).loc["2009":"2018"]
    out["zhi-dollar"] = {
        **chart(
            "Inflation and growth in Zimbabwe after the switch to the US dollar",
            after,
            {"Inflation": "Consumer price inflation", "Growth": "Growth of real GDP per person"},
            "percent",
            kind="bar",
        ),
        "subtitle": "Change per year in consumer prices and in real GDP per person, yearly, 2009 to 2018",
        "note": [
            "Inflation for 2009 compares the average prices of 2009, already mostly in US dollars, with those of 2008 chained into the same money, so it is a rough figure for the year of the switch.",
            f"Output per person grew {after.loc['2009':'2012', 'Growth'].mean():.0%} a year on average from 2009 to 2012 and {after.loc['2013':'2018', 'Growth'].mean():.1%} from 2013 to 2018. Prices fell in 2014, 2015 and 2016.",
        ],
        "source": GMD,
    }

    # 5. Then and Now: its own money again, 2018 to 2025
    back = pd.DataFrame(
        {
            "Dollar": zimbabwe(economics.get_exchange_rates(period="yearly", countries=["Zimbabwe"])),
            "Inflation": inflation,
        }
    ).loc["2018":"2025"]
    back["Dollar"] = back["Dollar"] / back.loc["2018", "Dollar"]
    again = markers(("2019", "Own currency"), ("2024", "ZiG"))
    out["zhi-then"] = {
        "type": "tabs",
        "title": "Zimbabwe's own money again",
        "subtitle": "Price of one US dollar in Zimbabwe's currency with 2018 = 1, on a log scale, and the change in consumer prices per year, yearly, 2018 to 2025",
        "note": [
            "In 2018 the bond notes and electronic dollars in Zimbabwe's banks still counted as one US dollar each. From 2019 they traded as a currency of their own, the Zimbabwe dollar, and in April 2024 it was replaced by the ZiG. The database chains the rate across that change.",
            f"In 2025 one US dollar cost about {back.loc['2025', 'Dollar']:,.0f} times as much of the local money as in 2018, counting the ZiG at its conversion rate. Consumer prices rose {back.loc['2019', 'Inflation']:.0%} in 2019, {back.loc['2020', 'Inflation']:.0%} in 2020 and {back.loc['2025', 'Inflation']:.0%} in 2025, each the change in the average price level on the year before.",
        ],
        "source": GMD,
        "tabs": [
            tab("Price of a US dollar", chart("Price of one US dollar in Zimbabwe's currency", back, {"Dollar": "Price of a US dollar, 2018 = 1"}, "number", 1, log=True, markers=again)),
            tab("Inflation per year", chart("Consumer price inflation in Zimbabwe per year", back, {"Inflation": "Inflation"}, "percent", kind="bar", markers=again)),
        ],
    }

    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
