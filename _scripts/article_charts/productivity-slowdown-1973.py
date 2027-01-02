"""The charts of /articles/productivity-slowdown-1973.

Writes assets/data/article-charts/productivity-slowdown-1973.json and nothing else.

Output per hour is the Bureau of Labor Statistics' Productivity and Costs series for the nonfarm business
sector (OPHNFB, quarterly from 1947, via FRED) and total factor productivity its series for the private
nonfarm business sector (MFPNFBS, yearly from 1948, via FRED). The Finance Toolkit has the OECD's GDP per
hour, from 1987 for the United States; the BLS nonfarm business series are asked for in toolkit-gaps.md
(get_labour_productivity(measure="nonfarm_business"), get_total_factor_productivity), so until then this
script reads them from FRED itself (free key in FRED_API_KEY). The oil price comes from the Toolkit (World
Bank commodity prices, deflated with US consumer prices).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/productivity-slowdown-1973.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "productivity-slowdown-1973"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
BLS = "Bureau of Labor Statistics, Productivity and Costs (nonfarm business sector), via FRED"
BLS_BOTH = "Bureau of Labor Statistics, Productivity and Costs (nonfarm business sector) and Total Factor Productivity (private nonfarm business sector), via FRED"
BLS_TFP = "Bureau of Labor Statistics, Productivity and Costs and Total Factor Productivity (private nonfarm business sector), via FRED"
OIL = "World Bank, Commodity Price Data (Pink Sheet); US consumer prices from the Bureau of Labor Statistics"


def fred(series: str) -> pd.Series:
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": series, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1947-01-01", "observation_end": "2025-12-31"},
        timeout=60,
    )
    rows = response.json()["observations"]
    values = pd.Series({row["date"]: (float(row["value"]) if row["value"] != "." else np.nan) for row in rows})
    values.index = pd.to_datetime(values.index)
    return values.groupby(values.index.year).mean()


def r(x, digits=2):
    return None if pd.isna(x) else round(float(x), digits)


def growth(series: pd.Series, first: int, last: int) -> float:
    """Average yearly growth between two years, compounded."""
    return (series.loc[last] / series.loc[first]) ** (1 / (last - first)) - 1


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def main():
    productivity = fred("OPHNFB").loc[1948:2025]
    tfp = fred("MFPNFBS").loc[1948:2025]
    charts = {}
    numbers = {}

    # 1. output per hour, 1948 = 100, with the trend of 1948 to 1973 carried forward
    index = productivity / productivity.loc[1948] * 100
    fit = np.polyfit(np.arange(1948, 1974), np.log(index.loc[1948:1973]), 1)
    trend = pd.Series(np.exp(np.polyval(fit, np.arange(1948, 2026))), index=range(1948, 2026))
    numbers["growth 1948-1973"] = growth(productivity, 1948, 1973)
    numbers["growth 1973-1995"] = growth(productivity, 1973, 1995)
    numbers["trend growth"] = np.exp(fit[0]) - 1
    numbers["gap to trend 1995"] = index.loc[1995] / trend.loc[1995] - 1
    numbers["gap to trend 2025"] = index.loc[2025] / trend.loc[2025] - 1
    numbers["index 1973"] = index.loc[1973]
    numbers["index 1995"] = index.loc[1995]
    numbers["index 2025"] = index.loc[2025]
    short = index.loc[1948:1995]
    charts["psd-level"] = {
        "type": "line",
        "title": "US output per hour and its trend of 1948 to 1973",
        "subtitle": "Nonfarm business sector, output per hour worked, yearly averages, 1948 = 100, 1948 to 1995",
        "x": [str(y) for y in short.index],
        "format": "number",
        "series": [
            {"name": "Output per hour", "data": [r(v, 1) for v in short]},
            {"name": "Trend of 1948 to 1973", "data": [r(v, 1) for v in trend.loc[1948:1995]], "dashed": True},
        ],
        "markers": markers(("1973", "Oil embargo")),
        "source": BLS,
        "note": [
            "Output per hour is the real output of the nonfarm business sector, about three quarters of US GDP, divided by the hours worked in it by employees, the self-employed and unpaid family workers.",
            f"The trend is a straight line through the logarithm of output per hour from 1948 to 1973, {numbers['trend growth']:.1%} a year, carried forward. By 1995 output per hour was {-numbers['gap to trend 1995']:.0%} below it.",
        ],
    }

    # 2. average yearly growth of output per hour by decade
    decades = [(1950, 1960, "1950s"), (1960, 1970, "1960s"), (1970, 1980, "1970s"), (1980, 1990, "1980s"), (1990, 2000, "1990s")]
    by_decade = {label: growth(productivity, a, b) for a, b, label in decades}
    numbers["decades"] = by_decade
    charts["psd-decades"] = {
        "type": "bar",
        "title": "Growth of US output per hour by decade",
        "subtitle": "Nonfarm business sector, average yearly growth of output per hour, from the first year of each decade to the first of the next, 1950 to 2000",
        "x": list(by_decade),
        "format": "percent",
        "series": [{"name": "Output per hour", "data": [r(v, 4) for v in by_decade.values()]}],
        "source": BLS,
        "note": [
            "Each bar is the compounded yearly growth from one decade's first year to the next, so the 1950s run from 1950 to 1960. The 1970s include three years of the old pace before 1973.",
        ],
    }

    # 3. the real price of oil, 1960 to 1995
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    oil = economics.get_commodity_prices(commodity="Crude oil average", deflate_with="United States")
    oil = oil.iloc[:, 0] if isinstance(oil, pd.DataFrame) else oil
    oil.index = oil.index.to_timestamp() if hasattr(oil.index, "to_timestamp") else pd.to_datetime(oil.index)
    oil_yearly = oil.groupby(oil.index.year).mean()
    nominal = economics.get_commodity_prices(commodity="Crude oil average")
    nominal = nominal.iloc[:, 0] if isinstance(nominal, pd.DataFrame) else nominal
    nominal.index = nominal.index.to_timestamp() if hasattr(nominal.index, "to_timestamp") else pd.to_datetime(nominal.index)
    nominal_yearly = nominal.groupby(nominal.index.year).mean()
    # express the real price in dollars of 2025
    real = oil_yearly / oil_yearly.loc[2025] * nominal_yearly.loc[2025]
    numbers["oil nominal 1972, 1974"] = (nominal_yearly.loc[1972], nominal_yearly.loc[1974])
    numbers["oil real 1972, 1974, 1980, 1986, 1995"] = tuple(real.loc[[1972, 1974, 1980, 1986, 1995]].round(1))
    numbers["oil real 1986 vs 1980"] = real.loc[1986] / real.loc[1980] - 1
    numbers["growth 1986-1995"] = growth(productivity, 1986, 1995)
    numbers["growth 1973-1986"] = growth(productivity, 1973, 1986)
    real_short = real.loc[1960:1995]
    charts["psd-oil"] = {
        "type": "line",
        "title": "The real price of crude oil",
        "subtitle": "Average of Brent, Dubai and West Texas Intermediate, yearly averages, US dollars a barrel at 2025 prices, 1960 to 1995",
        "x": [str(y) for y in real_short.index],
        "format": "price",
        "series": [{"name": "Crude oil", "data": [r(v, 1) for v in real_short], "area": True}],
        "markers": markers(("1973", "Oil embargo"), ("1979", "Iranian revolution"), ("1986", "Oil glut")),
        "source": OIL,
        "note": [
            "The World Bank's average of three crude oils, deflated with the US consumer price index and expressed in dollars of 2025.",
            f"In dollars of the day the price went from ${numbers['oil nominal 1972, 1974'][0]:.2f} a barrel in 1972 to ${numbers['oil nominal 1972, 1974'][1]:.2f} in 1974.",
        ],
    }

    # 4. output per hour split into total factor productivity and the rest
    periods = [(1948, 1973, "1948 to 1973"), (1973, 1995, "1973 to 1995")]
    split_tfp, split_rest = [], []
    for a, b, label in periods:
        p = np.log(productivity.loc[b] / productivity.loc[a]) / (b - a)
        t = np.log(tfp.loc[b] / tfp.loc[a]) / (b - a)
        split_tfp.append(t)
        split_rest.append(p - t)
        numbers[f"split {label}"] = {"output per hour": p, "tfp": t, "rest": p - t}
    numbers["share of slowdown from tfp"] = (split_tfp[0] - split_tfp[1]) / ((split_tfp[0] + split_rest[0]) - (split_tfp[1] + split_rest[1]))
    charts["psd-split"] = {
        "type": "bar",
        "stack": True,
        "title": "Where the growth of US output per hour came from",
        "subtitle": "Average yearly growth of output per hour, split into total factor productivity and the rest (more capital and skills per hour worked), 1948 to 1973 and 1973 to 1995",
        "x": [label for _, _, label in periods],
        "format": "percent",
        "series": [
            {"name": "Total factor productivity", "data": [r(v, 4) for v in split_tfp]},
            {"name": "Capital and skills", "data": [r(v, 4) for v in split_rest]},
        ],
        "source": BLS_TFP,
        "note": [
            "Total factor productivity is the growth of output that more hours, more machines and buildings and a more educated workforce don't account for. The rest is output per hour minus total factor productivity.",
            "Growth is the average yearly change in logarithms, so the two parts add up. Output per hour is for the nonfarm business sector and total factor productivity for the private nonfarm business sector, which leaves out government enterprises; the difference is small.",
        ],
    }

    # 5. then and now: 21 years from 1973 and from 2004, and where it stands
    after_1973 = productivity.loc[1973:1994] / productivity.loc[1973] * 100
    after_2004 = productivity.loc[2004:2025] / productivity.loc[2004] * 100
    old_pace = [(1 + numbers["growth 1948-1973"]) ** k * 100 for k in range(22)]
    numbers["growth 1995-2004"] = growth(productivity, 1995, 2004)
    numbers["growth 2004-2019"] = growth(productivity, 2004, 2019)
    numbers["growth 2004-2025"] = growth(productivity, 2004, 2025)
    numbers["growth 2019-2025"] = growth(productivity, 2019, 2025)
    numbers["after 21 years"] = (after_1973.iloc[-1], after_2004.iloc[-1], old_pace[-1])
    numbers["growth 2025"] = productivity.loc[2025] / productivity.loc[2024] - 1
    numbers["tfp 1995-2004, 2004-2019"] = (growth(tfp, 1995, 2004), growth(tfp, 2004, 2019))
    charts["psd-then-now"] = {
        "type": "tabs",
        "title": "US output per hour after 1973 and after 2004",
        "subtitle": "Nonfarm business sector, output per hour worked, yearly averages",
        "source": BLS_BOTH,
        "note": [
            f"The old pace is the average growth of 1948 to 1973 carried forward, {numbers['growth 1948-1973']:.1%} a year. After 21 years output per hour was {after_1973.iloc[-1] - 100:.0f}% higher from 1973 and {after_2004.iloc[-1] - 100:.0f}% higher from 2004; at the old pace it would have been {old_pace[-1] - 100:.0f}% higher.",
            f"Output per hour grew {numbers['growth 1995-2004']:.1%} a year from 1995 to 2004 and {numbers['growth 2004-2019']:.1%} from 2004 to 2019; total factor productivity of the private nonfarm business sector {numbers['tfp 1995-2004, 2004-2019'][0]:.1%} and {numbers['tfp 1995-2004, 2004-2019'][1]:.1%}.",
            f"In 2025 output per hour rose {numbers['growth 2025']:.1%}, and it was {-numbers['gap to trend 2025']:.0%} below the trend of 1948 to 1973.",
        ],
        "tabs": [
            {
                "type": "line",
                "label": "From 1973 and 2004",
                "title": "By years from the start, start = 100, 21 years",
                "x": list(range(22)),
                "xname": "Years from the start",
                "format": "number",
                "series": [
                    {"name": "From 1973", "data": [r(v, 1) for v in after_1973]},
                    {"name": "From 2004", "data": [r(v, 1) for v in after_2004]},
                    {"name": "Old pace", "data": [r(v, 1) for v in old_pace], "dashed": True},
                ],
            },
            {
                "type": "line",
                "label": "1948 to 2025",
                "title": "1948 = 100, with the trend of 1948 to 1973",
                "x": [str(y) for y in index.index],
                "format": "number",
                        "series": [
                    {"name": "Output per hour", "data": [r(v, 1) for v in index]},
                    {"name": "Trend of 1948 to 1973", "data": [r(v, 1) for v in trend], "dashed": True},
                ],
                "markers": markers(("1973", "Oil embargo"), ("1995", "Computer boom"), ("2004", "Second slowdown")),
            },
        ],
    }

    for key, value in numbers.items():
        print(key, value)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
