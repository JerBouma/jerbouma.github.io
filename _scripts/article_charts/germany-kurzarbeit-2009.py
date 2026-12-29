"""The charts of /articles/germany-kurzarbeit-2009.

Writes assets/data/article-charts/germany-kurzarbeit-2009.json and nothing else.
Quarterly GDP growth comes from Eurostat (Germany) and the OECD (United States), the quarterly
unemployment rate from Eurostat and the US Bureau of Labor Statistics, yearly real GDP from the
Global Macro Database and output per hour worked from the OECD, all through the Finance
Toolkit's Economics module (no key needed).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/germany-kurzarbeit-2009.py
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

SLUG = "germany-kurzarbeit-2009"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
COUNTRIES = ["Germany", "United States"]

GDP_SOURCE = "Eurostat (Germany) and OECD (United States), quarterly national accounts"
JOBS_SOURCE = "Eurostat (Germany) and US Bureau of Labor Statistics, labour force surveys"
HOURS_SOURCE = "OECD Productivity database and Global Macro Database (Müller, Xu, Lehbib and Chen)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, fmt, digits=4, **extra) -> dict:
    """A line chart of every column of frame."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": str(column), "data": values(frame[column], digits)} for column in frame.columns],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def quarters(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str).str[:4]
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="2005-01-01", end_date="2025-12-31")
    out = {}

    # 1. Real GDP, quarterly, first quarter of 2008 = 100, built from quarter-on-quarter growth
    growth = quarters(economics.get_gross_domestic_product_growth(countries=COUNTRIES))
    level = (1 + growth).cumprod()
    gdp = (level / level.loc["2008Q1"] * 100).loc["2006Q1":"2012Q4"]
    low = gdp.loc["2008Q1":"2010Q4"].min()
    out["kza-gdp"] = {
        **line(
            "Real GDP of Germany and the United States",
            gdp,
            "number",
            1,
            markers=[{"x": "2008Q3", "label": "Lehman"}],
        ),
        "subtitle": "Quarterly, first quarter of 2008 = 100, 2006 to 2012",
        "note": [
            f"At its low, in the first quarter of 2009, German output was {100 - low['Germany']:.1f}% below its level of early 2008. "
            f"US output was {100 - low['United States']:.1f}% lower at its low, in the second quarter of 2009.",
            "The index is built by compounding the quarter-on-quarter growth rates of real GDP, seasonally adjusted. "
            "For a full year, the Global Macro Database gives a fall of 5.5% for Germany and 2.6% for the United States in 2009.",
        ],
        "source": GDP_SOURCE,
    }

    # 2. Unemployment, quarterly, 2006 to 2012 and 2006 to 2025
    jobs = quarters(economics.get_unemployment_rate(countries=COUNTRIES, period="quarterly"))
    jobs = jobs.loc["2006Q1":"2025Q4"]
    de, us = jobs["Germany"], jobs["United States"]
    events = [{"x": "2008Q3", "label": "Lehman"}]
    out["kza-jobs"] = {
        "type": "tabs",
        "title": "Unemployment in Germany and the United States",
        "subtitle": "Share of the labour force, quarterly average, 2006 to 2012 and 2006 to 2025",
        "note": [
            f"German unemployment was {de.loc['2008Q4']:.1%} in the last quarter of 2008 and {de.loc['2009Q3']:.1%} at its high in the third quarter of 2009. "
            f"US unemployment went from {us.loc['2007Q4']:.1%} at the end of 2007 to {us.loc['2009Q4']:.1%} at the end of 2009.",
            f"In the last quarter of 2025 German unemployment was {de.loc['2025Q4']:.1%}. The US rate was {us.loc['2025Q3']:.1%} in the third quarter; "
            "there is no fourth quarter, because October 2025 was not surveyed during the government shutdown.",
            "Both rates follow the international definition: a worker on short-time work in Germany counts as employed, a worker on temporary layoff in the United States as unemployed.",
        ],
        "source": JOBS_SOURCE,
        "tabs": [
            tab("2006 to 2012", line("Unemployment rate", jobs.loc["2006Q1":"2012Q4"], "percent", 4, markers=events)),
            tab(
                "2006 to 2025",
                line("Unemployment rate", jobs, "percent", 4, markers=events + [{"x": "2020Q2", "label": "Covid-19"}]),
            ),
        ],
    }

    # 3. Hours worked and output per hour, yearly, 2007 = 100
    real_gdp = years(economics.get_gross_domestic_product(countries=COUNTRIES, inflation_adjusted=True, gmdb_source=True))
    per_hour = years(economics.get_labour_productivity(countries=COUNTRIES))
    hours = real_gdp / per_hour  # total hours worked, implied
    hours = (hours / hours.loc["2007"] * 100).loc["2005":"2012"]
    productivity = (per_hour / per_hour.loc["2007"] * 100).loc["2005":"2012"]
    marker = [{"x": "2009", "label": "Recession"}]
    out["kza-hours"] = {
        "type": "tabs",
        "title": "Hours worked and output per hour",
        "subtitle": "Yearly, 2007 = 100, Germany and the United States, 2005 to 2012",
        "note": [
            f"In 2009 total hours worked fell {1 - hours.loc['2009', 'Germany'] / hours.loc['2008', 'Germany']:.1%} in Germany "
            f"and {1 - hours.loc['2009', 'United States'] / hours.loc['2008', 'United States']:.1%} in the United States. "
            f"Output per hour fell {1 - productivity.loc['2009', 'Germany'] / productivity.loc['2008', 'Germany']:.1%} in Germany "
            f"and rose {productivity.loc['2009', 'United States'] / productivity.loc['2008', 'United States'] - 1:.1%} in the United States.",
            "Output per hour is the OECD's GDP per hour worked at constant prices. Total hours are implied: real GDP from the Global Macro Database "
            "divided by output per hour, so they combine two sources and are an approximation.",
            "Short-time work cut the hours of those on it by about 30% on average in June 2009, which the International Labour Organization put at roughly 430,000 full-time jobs.",
        ],
        "source": HOURS_SOURCE,
        "tabs": [
            tab("Hours worked", line("Total hours worked", hours, "number", 1, markers=marker)),
            tab("Output per hour", line("Output per hour worked", productivity, "number", 1, markers=marker)),
        ],
    }

    # 4. Then and Now: the pandemic, fourth quarter of 2019 = 100 and unemployment, 2019 to 2022
    covid_gdp = (level / level.loc["2019Q4"] * 100).loc["2019Q4":"2022Q4"]
    covid_jobs = jobs.loc["2019Q4":"2022Q4"]
    covid = [{"x": "2020Q2", "label": "Lockdowns"}]
    out["kza-then"] = {
        "type": "tabs",
        "title": "Germany and the United States in the pandemic",
        "subtitle": "Real GDP (fourth quarter of 2019 = 100) and unemployment rate, quarterly, 2019 to 2022",
        "note": [
            f"In the second quarter of 2020 real GDP was {100 - covid_gdp.loc['2020Q2', 'Germany']:.0f}% below the end of 2019 in Germany "
            f"and {100 - covid_gdp.loc['2020Q2', 'United States']:.0f}% in the United States. At the end of 2021 Germany was at "
            f"{covid_gdp.loc['2021Q4', 'Germany']:.1f} and the United States at {covid_gdp.loc['2021Q4', 'United States']:.1f}.",
            f"US unemployment averaged {covid_jobs.loc['2020Q2', 'United States']:.1%} in the second quarter of 2020; "
            f"German unemployment peaked at {covid_jobs['Germany'].max():.1%}.",
        ],
        "source": f"{GDP_SOURCE}; {JOBS_SOURCE}",
        "tabs": [
            tab("Real GDP", line("Real GDP", covid_gdp, "number", 1, markers=covid)),
            tab("Unemployment", line("Unemployment rate", covid_jobs, "percent", 4, markers=covid)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
