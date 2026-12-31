"""The charts of /articles/phillips-curve-breakdown.

Writes assets/data/article-charts/phillips-curve-breakdown.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module, Britain's long
history from the Bank of England's millennium of macroeconomic data, the yearly US figures from the
Global Macro Database, and the monthly UK figures from the Bank for International Settlements
(consumer prices) and the Office for National Statistics (unemployment).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/phillips-curve-breakdown.py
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

SLUG = "phillips-curve-breakdown"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"

# the unemployment bands Phillips averaged over in 1958
BANDS = [0.02, 0.03, 0.04, 0.05, 0.07, 0.11]
BAND_NAMES = ["2% to 3%", "3% to 4%", "4% to 5%", "5% to 7%", "7% to 11%"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).str[:4]
    return series[~series.index.duplicated(keep="last")]


def monthly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).str[:7]
    return series


def by_band(frame: pd.DataFrame, start: int, end: int) -> pd.Series:
    """Average wage growth of the years whose unemployment fell in each of Phillips's bands."""
    part = frame.loc[start:end]
    bands = pd.cut(part["Unemployment"], BANDS, labels=BAND_NAMES)
    return part.groupby(bands, observed=False)["Wage growth"].mean()


def scatter_tab(label, frame, start, end) -> dict:
    part = frame.loc[str(start) : str(end)]
    return {
        "type": "scatter",
        "label": label,
        "title": f"Per year, {start} to {end}",
        "xname": "Unemployment rate",
        "yname": "Inflation",
        "xformat": "percent",
        "yformat": "percent",
        "points": [{"name": year, "x": round(row["Unemployment"], 4), "y": round(row["Inflation"], 4)} for year, row in part.iterrows()],
        # the years joined in order, so the path through time shows
        "curve": [[round(row["Unemployment"], 4), round(row["Inflation"], 4)] for _, row in part.iterrows()],
    }


def charts() -> dict:
    out = {}

    # Britain, 1860 to 2016, from the Bank of England's millennium dataset
    history = Economics(start_date="1700-01-01")
    uk = history.get_millennium_of_macroeconomic_data(
        series=["Unemployment rate", "Earnings per head", "Consumer price inflation"], rounding=8
    ).astype(float)
    uk.index = uk.index.year
    uk = uk.rename(columns={"Unemployment rate": "Unemployment", "Consumer price inflation": "Inflation"})
    uk["Wage growth"] = uk["Earnings per head"].pct_change()

    # 1. Phillips's averages, 1861 to 1913
    before = by_band(uk, 1861, 1913)
    counts = pd.cut(uk.loc[1861:1913, "Unemployment"], BANDS, labels=BAND_NAMES).value_counts().reindex(BAND_NAMES)
    out["pcb-bands"] = {
        "type": "bar",
        "title": "Wage growth at each level of unemployment in Britain",
        "subtitle": "Average yearly growth of earnings per head in the years with unemployment in each band, 1861 to 1913",
        "note": [
            "Every year from 1861 to 1913 goes into one band by its unemployment rate, and the bar is the average wage growth of those years. "
            + ", ".join(f"{name}: {int(n)} years" for name, n in counts.items())
            + ". No year had unemployment below 2%.",
            f"Wages are earnings per head from the Bank of England's dataset; Phillips used an index of wage rates. In the years with 2% to 3% unemployment pay rose {before.iloc[0]:.1%} on average, and in those with 7% to 11% it fell {-before.iloc[-1]:.1%}.",
        ],
        "source": BOE,
        "x": BAND_NAMES,
        "series": [{"name": "1861 to 1913", "data": values(before)}],
        "format": "percent",
        "xname": "Unemployment rate",
        # the bands are ordered, so the bars and their fall from left to right carry the point
        "cards": False,
    }

    # 2. The menu: US inflation against unemployment, by year
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    us_inflation = yearly(economics.get_inflation_rate(period="yearly")["United States"])
    us_unemployment = yearly(economics.get_unemployment_rate("United States", gmdb_source=True)["United States"])
    us = pd.DataFrame({"Inflation": us_inflation, "Unemployment": us_unemployment}).loc["1955":"2025"]
    menu = scatter_tab("", us, 1958, 1969)
    del menu["label"]
    menu.update({
        "title": "Inflation and unemployment in the United States",
        "subtitle": "Consumer price inflation against the unemployment rate, yearly averages, 1958 to 1969, the years joined in order",
        "note": [
            f"From 1961 to 1969 unemployment fell from {us.loc['1961', 'Unemployment']:.1%} to {us.loc['1969', 'Unemployment']:.1%}, while inflation rose from {us.loc['1961', 'Inflation']:.1%} to {us.loc['1969', 'Inflation']:.1%}.",
            "Inflation is the change in the average consumer price level of a year on the year before.",
        ],
        "source": GMD,
    })
    out["pcb-menu"] = menu

    # 3. Both rising: the United States over time, and where it stands
    def us_tab(label, start, end):
        part = us.loc[start:end]
        return {
            "type": "line",
            "label": label,
            "title": f"Per year, {start} to {end}",
            "x": list(part.index),
            "series": [
                {"name": "Inflation", "data": values(part["Inflation"])},
                {"name": "Unemployment", "data": values(part["Unemployment"])},
            ],
            "format": "percent",
            "markers": markers(("1968", "Friedman's address"), ("1973", "Oil embargo"), ("1979", "Volcker")),
        }

    out["pcb-us"] = {
        "type": "tabs",
        "title": "Inflation and unemployment in the United States",
        "subtitle": "Consumer price inflation and the unemployment rate, yearly averages, 1958 to 1982 (the years joined in order) and 1960 to 2025",
        "note": [
            f"Inflation averaged {us.loc['1970':'1979', 'Inflation'].mean():.1%} in the 1970s against {us.loc['1960':'1969', 'Inflation'].mean():.1%} in the 1960s, with unemployment of {us.loc['1970':'1979', 'Unemployment'].mean():.1%} against {us.loc['1960':'1969', 'Unemployment'].mean():.1%}.",
            f"Friedman gave his address on 29 December 1967 and it was printed in March 1968. In 2025 inflation averaged {us.loc['2025', 'Inflation']:.1%} and unemployment {us.loc['2025', 'Unemployment']:.1%}.",
        ],
        "source": GMD,
        "tabs": [scatter_tab("1958 to 1982", us, 1958, 1982), us_tab("1960 to 2025", "1960", "2025")],
    }

    # 4. Britain: the same bands, 1861 to 1913 against 1970 to 1982
    after = by_band(uk, 1970, 1982)
    shared = [name for name in BAND_NAMES if not pd.isna(after[name])]
    counts_after = pd.cut(uk.loc[1970:1982, "Unemployment"], BANDS, labels=BAND_NAMES).value_counts().reindex(BAND_NAMES)
    out["pcb-britain"] = {
        "type": "bar",
        "title": "British wage growth before 1914 and in the 1970s",
        "subtitle": "Average yearly growth of earnings per head in the years with unemployment in each band, 1861 to 1913 and 1970 to 1982",
        "note": [
            "The years are grouped by unemployment rate as in the first chart. From 1970 to 1982: "
            + ", ".join(f"{name}: {int(n)} years" for name, n in counts_after.items() if n)
            + ". No year had unemployment below 3%, so the band of 2% to 3% is left out.",
            f"Pay rose {uk.loc[1975, 'Wage growth']:.0%} in 1975, with unemployment at {uk.loc[1975, 'Unemployment']:.1%}, the fastest rise in any year since 1861, just ahead of 1940.",
        ],
        "source": BOE,
        "x": shared,
        "series": [
            {"name": "1861 to 1913", "data": values(before[shared])},
            {"name": "1970 to 1982", "data": values(after[shared])},
        ],
        "format": "percent",
        "xname": "Unemployment rate",
    }

    # 5. Then and now: Britain's inflation of 2022, and the 1970s and 1980s for comparison
    recent = Economics(start_date="2018-01-01", end_date="2025-12-31")
    uk_inflation = monthly(recent.get_inflation_rate("United Kingdom", period="monthly")["United Kingdom"])
    uk_unemployment = monthly(recent.get_unemployment_rate("United Kingdom", period="monthly")["United Kingdom"])
    now = pd.DataFrame({"Inflation": uk_inflation, "Unemployment": uk_unemployment}).loc["2019-01":"2025-12"]
    then = uk.loc[1970:1990]
    then.index = then.index.astype(str)
    peak = now["Inflation"].idxmax()
    out["pcb-2022"] = {
        "type": "tabs",
        "title": "Inflation and unemployment in Britain",
        "subtitle": "Twelve-month consumer price inflation and the unemployment rate, monthly, January 2019 to December 2025; yearly, 1970 to 1990",
        "note": [
            f"Inflation peaked at {now['Inflation'].max():.1%} in {pd.Period(peak, 'M').strftime('%B %Y')}, with unemployment at {now.loc[peak, 'Unemployment']:.1%}. In December 2025 prices were {now.loc['2025-12', 'Inflation']:.1%} higher than a year before, and unemployment was {now.loc['2025-12', 'Unemployment']:.1%}.",
            f"In the 1980s unemployment peaked at {then['Unemployment'].max():.1%} in {then['Unemployment'].idxmax()}. The yearly figures compare the average price level of a year with the year before.",
        ],
        "source": "Bank for International Settlements, consumer prices, and Office for National Statistics, unemployment rate (monthly); " + BOE + " (yearly)",
        "tabs": [
            {
                "type": "line",
                "label": "2019 to 2025",
                "title": "Monthly, January 2019 to December 2025",
                "x": list(now.index),
                "series": [
                    {"name": "Inflation", "data": values(now["Inflation"])},
                    {"name": "Unemployment", "data": values(now["Unemployment"])},
                ],
                "format": "percent",
                "markers": markers(("2021-12", "First rate rise")),
            },
            {
                "type": "line",
                "label": "1970 to 1990",
                "title": "Yearly, 1970 to 1990",
                "x": list(then.index),
                "series": [
                    {"name": "Inflation", "data": values(then["Inflation"])},
                    {"name": "Unemployment", "data": values(then["Unemployment"])},
                ],
                "format": "percent",
                "markers": markers(("1976", "Callaghan's speech"), ("1979", "Thatcher")),
            },
        ],
    }
    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")
