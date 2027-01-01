"""The charts of /articles/women-labor-force-participation.

Writes assets/data/article-charts/women-labor-force-participation.json and nothing else.

Participation rates, labour force and population by sex are the Bureau of Labor Statistics' Current
Population Survey series (monthly from 1948): LNS11300002 and LNS11300001 (participation of women and
men aged 16 and over), LNS11000002, LNS11000001 and CLF16OV (labour force), LNU00000002 (population of
women aged 16 and over), read from FRED (free key in FRED_API_KEY), and LNS11300062 (participation of
women aged 25 to 54), read from the BLS public API because FRED does not carry it. Canada's participation
of women aged 25 to 54 is Statistics Canada's Labour Force Survey in the OECD's Infra-annual Labour
Statistics (LRAC25FECAM156S, via FRED). The Finance Toolkit has the ILO's participation rate of both sexes
from 1991 (get_labour_force_participation); the breakdown by sex and age, the BLS series from 1948 and the
labour force and population levels are asked for in toolkit-gaps.md, so until then this script reads them
itself.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/women-labor-force-participation.py
"""

import json
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests

SLUG = "women-labor-force-participation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CPS = "Bureau of Labor Statistics, Current Population Survey, via FRED"
CPS_AGE = "Bureau of Labor Statistics, Current Population Survey"
CANADA = "Bureau of Labor Statistics, Current Population Survey; Statistics Canada, Labour Force Survey, via the OECD's Infra-annual Labour Statistics"
OCTOBER = "The survey of October 2025 was not held during the shutdown of the federal government, so 2025 is the average of eleven months."


def fred(series: str) -> pd.Series:
    params = {"series_id": series, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1948-01-01", "observation_end": "2025-12-31"}
    for _ in range(5):
        response = requests.get("https://api.stlouisfed.org/fred/series/observations", params=params, timeout=60)
        if response.ok and "observations" in response.json():
            rows = response.json()["observations"]
            values = pd.Series({pd.Timestamp(row["date"]): (float(row["value"]) if row["value"] != "." else np.nan) for row in rows})
            return values.dropna()
        time.sleep(3)
    raise RuntimeError(f"{series} answered {response.status_code}")


def bls(series: str) -> pd.Series:
    """A monthly BLS series from 1948 to 2025, ten years per request (the public API without a key)."""
    values = {}
    for start in range(1948, 2026, 10):
        body = {"seriesid": [series], "startyear": str(start), "endyear": str(min(start + 9, 2025))}
        answer = requests.post("https://api.bls.gov/publicAPI/v1/timeseries/data/", json=body, timeout=60).json()
        if answer["status"] != "REQUEST_SUCCEEDED":
            raise RuntimeError(f"{series}: {answer['message']}")
        for row in answer["Results"]["series"][0]["data"]:
            if row["period"].startswith("M") and row["period"] != "M13" and row["value"] not in ("-", ""):
                values[pd.Timestamp(f"{row['year']}-{row['period'][1:]}-01")] = float(row["value"])
        time.sleep(1)
    return pd.Series(values).sort_index()


def yearly(series: pd.Series) -> pd.Series:
    return series.groupby(series.index.year).mean()


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def main():
    women = yearly(fred("LNS11300002")) / 100
    men = yearly(fred("LNS11300001")) / 100
    women_monthly = fred("LNS11300002")
    labour_women = yearly(fred("LNS11000002")) / 1000
    labour_men = yearly(fred("LNS11000001")) / 1000
    labour_total = yearly(fred("CLF16OV")) / 1000
    population_women = yearly(fred("LNU00000002")) / 1000
    prime_monthly = bls("LNS11300062")
    prime = yearly(prime_monthly) / 100
    canada = yearly(fred("LRAC25FECAM156S")) / 100
    charts, numbers = {}, {}

    # 1. participation of women and men aged 16 and over, 1948 to 2000 and to 2025
    years = list(range(1948, 2001))
    years_long = list(range(1948, 2026))
    numbers["women 1948"], numbers["women 2000"], numbers["women 2025"] = women[1948], women[2000], women[2025]
    numbers["men 1948"], numbers["men 2000"], numbers["men 2025"] = men[1948], men[2000], men[2025]
    numbers["gap 1948"], numbers["gap 2000"] = men[1948] - women[1948], men[2000] - women[2000]
    numbers["women peak month"] = (women_monthly.idxmax().strftime("%Y-%m"), women_monthly.max())
    numbers["women December 2025"] = women_monthly.loc["2025-12-01"]
    numbers["prime December 2025"] = prime_monthly.loc["2025-12-01"]
    numbers["prime peak month"] = (prime_monthly.idxmax().strftime("%Y-%m"), prime_monthly.max())
    charts["wlf-rates"] = {
        "type": "tabs",
        "title": "Labour force participation of US women and men",
        "subtitle": "Share of the civilian population aged 16 and over that works or looks for work, yearly averages",
        "source": CPS,
        "note": [
            "The labour force is everyone who has a job or has looked for one in the past four weeks. The population leaves out the armed forces and people in prisons and care homes.",
            "The rate of women peaked at 60.3% in April 2000. It was 57.3% in December 2025, partly because a larger share of women aged 16 and over was past retirement age: among women aged 25 to 54 it was 78.1%, close to its record of 78.4% in August 2024.",
            OCTOBER,
        ],
        "tabs": [
            {
                "type": "line",
                "label": "1948 to 2000",
                "title": "1948 to 2000",
                "x": [str(y) for y in years],
                "format": "percent",
                "series": [{"name": "Women", "data": [r(women[y]) for y in years]}, {"name": "Men", "data": [r(men[y]) for y in years]}],
                "markers": markers(("1964", "Civil Rights Act")),
            },
            {
                "type": "line",
                "label": "1948 to 2025",
                "title": "1948 to 2025",
                "x": [str(y) for y in years_long],
                "format": "percent",
                "series": [{"name": "Women", "data": [r(women[y]) for y in years_long]}, {"name": "Men", "data": [r(men[y]) for y in years_long]}],
                "markers": markers(("1964", "Civil Rights Act"), ("2000", "Peak for women")),
            },
        ],
    }

    # 2. percentage points added per decade among women aged 25 to 54
    decades = {f"{start}s": prime[min(start + 10, 2025)] - prime[start] for start in range(1950, 2000, 10)}
    numbers["prime 1948"], numbers["prime 2000"] = prime[1948], prime[2000]
    numbers["decades"] = decades
    charts["wlf-decades"] = {
        "type": "bar",
        "title": "Rise in the participation of US women aged 25 to 54 by decade",
        "subtitle": "Change in the share that works or looks for work, percentage points, from the first year of each decade to the first of the next, 1950 to 2000",
        "x": list(decades),
        "format": "number",
        "series": [{"name": "Women aged 25 to 54", "data": [r(v * 100, 1) for v in decades.values()]}],
        "source": CPS_AGE,
        "note": [
            "Women aged 25 to 54 are past most schooling and not yet near retirement, so their rate shows who combined work with marriage and children. It rose from 34.9% in 1948 to 76.7% in 2000, yearly averages.",
            "Each bar runs from the yearly average of the decade's first year to that of the next, so the 1970s run from 1970 to 1980.",
        ],
    }

    # 3. the labour force, and the same with women's participation held at its 1948 rate
    at_1948 = population_women * women[1948] + labour_men
    numbers["labour force 2000"], numbers["at 1948 rate 2000"] = labour_total[2000], at_1948[2000]
    numbers["extra women 2000"] = labour_women[2000] - population_women[2000] * women[1948]
    numbers["larger by"] = (labour_women[2000] - population_women[2000] * women[1948]) / at_1948[2000]
    numbers["share smaller"] = 1 - at_1948[2000] / labour_total[2000]
    numbers["growth actual 1948-2000"] = (labour_total[2000] / labour_total[1948]) ** (1 / 52) - 1
    numbers["growth at 1948 rate"] = (at_1948[2000] / labour_total[1948]) ** (1 / 52) - 1
    numbers["growth 1970s actual"] = (labour_total[1980] / labour_total[1970]) ** (1 / 10) - 1
    numbers["growth 1970s at 1948 rate"] = (at_1948[1980] / at_1948[1970]) ** (1 / 10) - 1
    charts["wlf-labour-force"] = {
        "type": "line",
        "title": "The US labour force, and with women's participation held at 1948",
        "subtitle": "Civilian labour force aged 16 and over, millions of people, yearly averages, 1948 to 2000",
        "x": [str(y) for y in years],
        "format": "number",
        "series": [
            {"name": "Labour force", "data": [r(labour_total[y], 1) for y in years]},
            {"name": "Women at the 1948 rate", "data": [r(at_1948[y], 1) for y in years], "dashed": True},
        ],
        "source": CPS,
        "note": [
            "The dashed line keeps men's labour force as it was and gives women the participation rate of 1948, 32.7%, applied to the number of women aged 16 and over in each year. In 2000 it comes to 112.4 million against an actual 142.6 million.",
            "It counts people, not hours or output: many women worked part time, and men's participation fell over the same years.",
        ],
    }

    # 4. Then and Now: women aged 25 to 54 in the US and Canada, 1976 to 2025
    years_ca = list(range(1976, 2026))
    numbers["US, Canada 1976"] = (prime[1976], canada[1976])
    numbers["US, Canada 1997"] = (prime[1997], canada[1997])
    numbers["US, Canada 2025"] = (prime[2025], canada[2025])
    numbers["Canada first above"] = int((canada > prime.reindex(canada.index)).idxmax())
    charts["wlf-canada"] = {
        "type": "line",
        "title": "Labour force participation of women aged 25 to 54 in the US and Canada",
        "subtitle": "Share of women aged 25 to 54 that works or looks for work, yearly averages, 1976 to 2025",
        "x": [str(y) for y in years_ca],
        "format": "percent",
        "series": [{"name": "United States", "data": [r(prime[y]) for y in years_ca]}, {"name": "Canada", "data": [r(canada[y]) for y in years_ca]}],
        "markers": markers(("1997", "Quebec childcare")),
        "source": CANADA,
        "note": [
            "Both are labour force surveys with the same age group, seasonally adjusted. In 1997 the rates were about equal, 76.7% in the US and 76.9% in Canada; in 2025 they were 77.8% and 85.0%.",
            OCTOBER.replace("2025 is", "the US figure for 2025 is"),
        ],
    }

    for key, value in numbers.items():
        print(key, value)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
