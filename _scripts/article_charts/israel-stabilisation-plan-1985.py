"""The charts of /articles/israel-stabilisation-plan-1985.

Writes assets/data/article-charts/israel-stabilisation-plan-1985.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/israel-stabilisation-plan-1985.py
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

SLUG = "israel-stabilisation-plan-1985"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
OECD = "OECD, consumer price indices"
BIS = "Bank for International Settlements, US dollar exchange rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def yearly() -> dict:
    """Yearly series of Israel and Mexico, 1970 to 1996, as fractions."""
    economics = Economics(start_date="1970-01-01", end_date="1996-12-31")
    data = {
        "inflation": economics.get_inflation_rate(period="yearly"),
        "deficit": economics.get_government_deficit_to_gdp_ratio(),
        "spending": economics.get_government_expenditure_to_gdp_ratio(),
        "revenue": economics.get_government_revenue_to_gdp_ratio(),
        "debt": economics.get_government_debt_to_gdp_ratio(),
        "current account": economics.get_current_account_balance_to_gdp_ratio(),
        "gdp per capita": economics.get_real_gross_domestic_product_per_capita(),
    }
    out = {}
    for name, frame in data.items():
        frame = frame[["Israel", "Mexico"]].astype(float)
        frame.index = frame.index.astype(str)
        out[name] = frame
    return out


def monthly_prices() -> pd.DataFrame:
    """Consumer price index of Israel per month, 1983 to 1988."""
    economics = Economics(start_date="1983-01-01", end_date="1988-12-31")
    cpi = economics.get_consumer_price_index(period="monthly")[["Israel"]].astype(float)
    cpi.index = cpi.index.astype(str)
    return cpi


def inflation_to_2025() -> pd.Series:
    """Yearly inflation of Israel, 1970 to 2025, as fractions."""
    economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
    series = economics.get_inflation_rate(period="yearly")["Israel"].astype(float)
    series.index = series.index.astype(str)
    return series.loc["1970":"2025"]


def daily_rates() -> pd.DataFrame:
    """New shekels and Mexican pesos per US dollar per day, 1977 to 1995."""
    economics = Economics(start_date="1977-01-01", end_date="1995-12-31")
    rates = economics.get_exchange_rates(period="daily")[["Israel", "Mexico"]].astype(float)
    rates.index = pd.PeriodIndex(rates.index, freq="D").to_timestamp()
    return rates


def since(series: pd.Series, start: str, steps: int, index: bool = False) -> list:
    """The series from a starting label, as it is or as an index with the start at 100."""
    position = series.index.get_loc(start)
    part = series.iloc[position : position + steps + 1]
    return list(part / series.loc[start] * 100 if index else part)


def charts() -> dict:
    year = yearly()
    cpi = monthly_prices()
    rates = daily_rates()
    out = {}

    inflation = pd.DataFrame({"Inflation": year["inflation"]["Israel"]})
    long_run = pd.DataFrame({"Inflation": inflation_to_2025()})
    month = pd.DataFrame({"Change on the month before": cpi["Israel"].pct_change()}).loc["1984-01":"1987-12"]
    out["isr-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Israel",
        "subtitle": "Change in consumer prices per year, 1970 to 1995 and 1970 to 2025, and per month, January 1984 to December 1987",
        "note": [
            "The yearly figure compares the average price level of one year with that of the year before, the monthly figure the index of one month with that of the month before.",
            "A monthly figure is not a yearly rate. A rise of 14.2% a month, repeated for twelve months, is close to 400% a year.",
            "Prices rose 14.2% a month on average from January 1984 to June 1985 and 1.9% a month from August 1985 to December 1986. July 1985, the month of the plan, has the largest rise, 27.5%, because the plan opened with a devaluation and higher prices for subsidised goods. Over twelve months, inflation was 445.2% in July 1985 and 19.6% in December 1986.",
            "The yearly figure of 1985, 307.2%, compares the average of 1985 with that of 1984, so it still holds the first half of 1985, before the plan.",
        ],
        "source": f"{GMD} (yearly) and {OECD} (monthly)",
        "tabs": [
            tab("Per year", line("Consumer price inflation in Israel per year", inflation.loc["1970":"1995"], {"Inflation": "Inflation"}, "percent", area=True)),
            tab("Per month", line("Consumer price inflation in Israel per month", month, {"Change on the month before": "Change on the month before"}, "percent", kind="bar")),
            tab("1970 to 2025", line("Consumer price inflation in Israel per year", long_run, {"Inflation": "Inflation"}, "percent", area=True)),
        ],
    }

    shekel = rates["Israel"].dropna()
    days = pd.DataFrame({"Shekels per dollar": shekel.loc["1984-01-01":"1988-12-31"]})
    days.index = days.index.strftime("%Y-%m-%d")
    months = pd.DataFrame({"Shekels per dollar": shekel.resample("ME").last().loc["1977-01":"1990-12"]})
    months.index = months.index.strftime("%Y-%m")
    out["isr-shekel"] = {
        "type": "tabs",
        "title": "Shekels per US dollar",
        "subtitle": "New shekels per US dollar, daily from January 1984 to December 1988, and at the end of each month from January 1977 to December 1990 on a log scale",
        "note": [
            "The whole series is in new shekels, the currency that came into use on 4 September 1985. One new shekel is 1,000 old shekels and 10,000 Israeli pounds, so the 1.5 of July 1985 was 1,500 shekels at the time.",
            "On the log scale of the second tab a straight line is a constant rate of depreciation, and a steeper line a faster one.",
        ],
        "source": BIS,
        "tabs": [
            tab("1984 to 1988", line("Shekels per US dollar, daily", days, {"Shekels per dollar": "Shekels per dollar"}, "ratio")),
            tab("1977 to 1990", line("Shekels per US dollar, end of month", months, {"Shekels per dollar": "Shekels per dollar"}, "ratio", log=True)),
        ],
    }

    budget = pd.DataFrame(
        {
            "Deficit": -year["deficit"]["Israel"],
            "Spending": year["spending"]["Israel"],
            "Revenue": year["revenue"]["Israel"],
            "Debt": year["debt"]["Israel"],
        }
    ).loc["1975":"1995"]
    out["isr-budget"] = {
        "type": "tabs",
        "title": "Government budget and debt of Israel",
        "subtitle": "Government deficit, spending, revenue and debt as a share of GDP, yearly, 1975 to 1995",
        "note": [
            "The deficit is shown as a positive number: spending minus revenue, as a share of GDP. Measures of the deficit for these years differ with what is counted as government and as revenue, so the level is rough and the fall between 1984 and 1986 is the part to read.",
            "In years of very high inflation a ratio to GDP is rough: the budget is spent through the year at rising prices and GDP is an average over the year. The debt ratio of 1983 to 1985 moves by tens of points a year for that reason.",
        ],
        "source": GMD,
        "tabs": [
            tab("Deficit", line("Government deficit of Israel as a share of GDP", budget, {"Deficit": "Deficit"}, "percent", kind="bar")),
            tab("Spending and revenue", line("Government spending and revenue of Israel as a share of GDP", budget, {"Spending": "Spending", "Revenue": "Revenue"}, "percent")),
            tab("Debt", line("Government debt of Israel as a share of GDP", budget, {"Debt": "Debt"}, "percent", area=True)),
        ],
    }

    economy = pd.DataFrame(
        {
            "Growth": year["gdp per capita"]["Israel"].pct_change(),
            "Current account": year["current account"]["Israel"],
        }
    ).loc["1978":"1992"]
    out["isr-economy"] = {
        "type": "tabs",
        "title": "Growth and current account of Israel",
        "subtitle": "Change in real GDP per person and current account balance as a share of GDP, yearly, 1978 to 1992",
        "note": [
            "Real GDP per person is GDP at constant prices divided by the population, so it leaves out growth that only comes from more people.",
            "A current account above zero means the country as a whole earned more abroad than it spent there in that year, transfers from abroad included.",
        ],
        "source": GMD,
        "tabs": [
            tab("Growth per person", line("Change in real GDP per person in Israel", economy, {"Growth": "Real GDP per person"}, "percent", kind="bar")),
            tab("Current account", line("Current account balance of Israel as a share of GDP", economy, {"Current account": "Current account"}, "percent", kind="bar")),
        ],
    }

    years = 8
    names = {"Israel, from 1984": "Israel, from 1984", "Mexico, from 1987": "Mexico, from 1987"}
    then_now = pd.DataFrame(
        {
            "Israel, from 1984": since(year["inflation"]["Israel"], "1984", years),
            "Mexico, from 1987": since(year["inflation"]["Mexico"], "1987", years),
        },
        index=range(years + 1),
    )
    month_end = rates.resample("ME").last()
    month_end.index = month_end.index.strftime("%Y-%m")
    steps = 96
    currency = pd.DataFrame(
        {
            "Israel, from 1984": since(month_end["Israel"], "1985-07", steps, index=True),
            "Mexico, from 1987": since(month_end["Mexico"], "1987-12", steps, index=True),
        },
        index=range(steps + 1),
    )
    out["isr-then-now"] = {
        "type": "tabs",
        "title": "Two stabilisation plans: Israel and Mexico",
        "subtitle": "Consumer price inflation by years since 1984 and since 1987, to 1992 and 1995, and the price of a US dollar by months since July 1985 and since December 1987, first month = 100, to July 1993 and December 1995",
        "note": [
            "Year 0 is the last full year before each plan: 1984 for Israel, where the plan started on 1 July 1985, and 1987 for Mexico, where the pact was signed on 15 December 1987.",
            "On the second tab month 0 is the month of the plan, at its end, so both lines start after the first devaluation. A rising line is a currency that buys fewer dollars.",
        ],
        "source": f"{GMD} (inflation) and {BIS}",
        "tabs": [
            tab("Inflation", line("Consumer price inflation by years since the plan", then_now, names, "percent", xname="Years since the last year before the plan")),
            tab("Price of a dollar", line("Price of a US dollar by months since the plan", currency, {k: k.split(",")[0] for k in names}, "number", 1, xname="Months since the plan")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
