"""The charts of /articles/indonesia-hyperinflation-1966.

Writes assets/data/article-charts/indonesia-hyperinflation-1966.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module, the yearly ones
from the Global Macro Database, the monthly consumer prices of 1997 to 2000 from the Bank
for International Settlements and the monthly exchange rate from the OECD.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/indonesia-hyperinflation-1966.py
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

SLUG = "indonesia-hyperinflation-1966"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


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


def yearly(frame) -> pd.Series:
    series = frame["Indonesia"].astype(float)
    series.index = series.index.astype(str).str[:4]
    return series


def since(series: pd.Series, start: str, before: int, after: int) -> list:
    """The series from `before` years before to `after` years after a starting year."""
    position = series.index.get_loc(start)
    return list(series.iloc[position - before : position + after + 1])


def charts() -> dict:
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    out = {}

    inflation = yearly(economics.get_inflation_rate(period="yearly")).loc["1955":"2025"]
    if (inflation <= 0).any():
        raise ValueError("a log axis can't show a year of falling prices")
    level = (1 + inflation.loc["1955":"1975"]).cumprod()
    level = level / level.loc["1960"] * 100
    prices = pd.DataFrame({"Inflation": inflation.loc["1955":"1975"], "Price level": level})
    events = markers(("1962", "West New Guinea"), ("1966", "Suharto takes over"))

    # 1. Consumer prices, 1955 to 1975, and inflation to 2025
    out["ihi-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Indonesia",
        "subtitle": "Change in consumer prices per year and the price level with 1960 = 100, both on a log scale, yearly, 1955 to 1975, and the change per year from 1955 to 2025",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before. Prices rose 1,136% in 1966 on that measure, which means the average of 1966 was about 12 times that of 1965. Much of the rise of late 1965 counts in 1966 on this measure, which is why other sources give lower figures for 1966 and higher ones for 1965.",
            "On a log scale every step up is the same multiple. The price level of 1968 was about 2,800 times that of 1961, the last year before inflation passed 100%.",
            "The strict definition of hyperinflation, from Phillip Cagan (1956), is prices rising by 50% or more in a month. Indonesia's rose about 19% a month on average in 1966 (van der Eng, 2026), below that bar, but the episode is generally called a hyperinflation.",
            f"In 2025 consumer prices rose {inflation.loc['2025']:.1%} on the year before.",
        ],
        "source": GMD,
        "tabs": [
            tab("Per year", line("Consumer price inflation in Indonesia per year", prices, {"Inflation": "Inflation"}, "percent", log=True, markers=events)),
            tab("Price level", line("Consumer price level in Indonesia", prices, {"Price level": "Price level, 1960 = 100"}, "number", 0, log=True, markers=events)),
            tab(
                "1955 to 2025",
                line(
                    "Consumer price inflation in Indonesia per year",
                    pd.DataFrame({"Inflation": inflation}),
                    {"Inflation": "Inflation"},
                    "percent",
                    log=True,
                    markers=markers(("1966", "Suharto takes over"), ("1998", "Asian crisis")),
                ),
            ),
        ],
    }

    # 2. Government revenue and deficit as a share of GDP
    revenue = yearly(economics.get_government_revenue_to_gdp_ratio())
    deficit = -yearly(economics.get_government_deficit_to_gdp_ratio())
    budget = pd.DataFrame({"Revenue": revenue, "Deficit": deficit}).loc["1955":"1975"]
    out["ihi-budget"] = {
        "type": "line",
        "title": "Government revenue and deficit of Indonesia",
        "subtitle": "Government revenue and deficit, % of GDP, yearly, 1955 to 1975",
        "note": [
            "The deficit is shown as a positive number: spending minus revenue, as a share of GDP. In 1968 the budget was balanced, and the line touches zero.",
            "Spending is revenue plus the deficit. In 1965 it was about 10% of GDP against revenue of about 3.5%: the government spent almost three rupiah for every rupiah it collected. From 1967 the government balanced its routine spending against its revenue and paid for development projects with foreign aid.",
            "In years when prices rose several hundred percent, a ratio to GDP is rough: the direction and the size of the change are the part to read.",
        ],
        "source": GMD,
        "x": list(budget.index),
        "series": [
            {"name": "Revenue", "data": values(budget["Revenue"])},
            {"name": "Deficit", "data": values(budget["Deficit"])},
        ],
        "format": "percent",
        "markers": markers(("1963", "Confrontation"), ("1967", "Balanced budget")),
    }

    # 3. Real GDP per person, 1960 = 100
    per_person = yearly(economics.get_real_gross_domestic_product_per_capita())
    output = pd.DataFrame({"Level": per_person / per_person.loc["1960"] * 100}).loc["1955":"1975"]
    out["ihi-output"] = {
        "type": "line",
        "title": "Real GDP per person in Indonesia",
        "subtitle": "GDP at constant prices divided by the population, 1960 = 100, yearly, 1955 to 1975",
        "note": [
            "Real GDP per person leaves out growth that only comes from more people: Indonesia's population grew by more than 2% a year in these years.",
            "In 1967 output per person was about 7% below its level of 1961. In 1968 it rose about 8% in a single year, and by 1975 it was about 44% above 1967.",
        ],
        "source": GMD,
        "x": list(output.index),
        "series": [{"name": "Real GDP per person, 1960 = 100", "data": values(output["Level"], 1), "area": True}],
        "format": "number",
        "markers": markers(("1968", "Growth returns"),),
    }

    # 4. Then and now: 1966 and 1998
    from_peak = pd.DataFrame(
        {
            "From 1966": since(inflation, "1966", 4, 6),
            "From 1998": since(inflation, "1998", 4, 6),
        },
        index=range(-4, 7),
    )
    monthly_economics = Economics(start_date="1996-01-01", end_date="2000-12-31")
    monthly = monthly_economics.get_inflation_rate(period="monthly")["Indonesia"].astype(float)
    monthly.index = monthly.index.astype(str).str[:7]
    monthly = pd.DataFrame({"Inflation": monthly.loc["1997-01":"2000-12"]})
    fx = monthly_economics.get_exchange_rates(period="monthly")["Indonesia"].astype(float)
    fx.index = fx.index.astype(str).str[:7]
    fx = pd.DataFrame({"Rupiah": fx.loc["1997-01":"2000-12"]})
    out["ihi-1998"] = {
        "type": "tabs",
        "title": "Inflation in Indonesia in 1966 and 1998",
        "subtitle": "Consumer price inflation per year on a log scale, from four years before to six years after 1966 and 1998; the twelve-month rate and rupiah per US dollar, monthly, January 1997 to December 2000",
        "note": [
            "Year 0 is the year of the highest yearly inflation: 1966, when prices rose 1,136%, and 1998, when they rose 58.4%. The lines end at a fixed year, 1972 and 2004.",
            f"The twelve-month rate is the change in consumer prices on the same month a year earlier. It peaked at {monthly['Inflation'].max():.1%} in September 1998 and was below 2% a year later. The rupiah is the monthly average: {fx['Rupiah'].loc['1997-06']:,.0f} per dollar in June 1997 and {fx['Rupiah'].max():,.0f} in July 1998.",
            "The government deficit was 1.9% of GDP in 1998, against 6.6% in 1965, and revenue 13.2% of GDP, against 3.5% in 1965 (Global Macro Database).",
        ],
        "source": f"{GMD} (yearly), Bank for International Settlements, consumer prices, and OECD, exchange rates (monthly)",
        "tabs": [
            tab(
                "Years from the peak",
                line(
                    "Consumer price inflation by years from the peak",
                    from_peak,
                    {"From 1966": "1962 to 1972", "From 1998": "1994 to 2004"},
                    "percent",
                    log=True,
                    xname="Years from the year of highest inflation",
                ),
            ),
            tab(
                "1997 to 2000, monthly",
                line(
                    "Twelve-month consumer price inflation in Indonesia",
                    monthly,
                    {"Inflation": "Inflation, twelve months"},
                    "percent",
                    markers=markers(("1998-05", "Suharto resigns"), ("1999-05", "Central bank law")),
                ),
            ),
            tab(
                "Rupiah per dollar",
                line(
                    "Rupiah per US dollar",
                    fx,
                    {"Rupiah": "Rupiah per US dollar"},
                    "number",
                    0,
                    markers=markers(("1998-05", "Suharto resigns"), ("1999-05", "Central bank law")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
