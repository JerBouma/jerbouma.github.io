"""The charts of /articles/housing-starts-leading-indicator.

Writes assets/data/article-charts/housing-starts-leading-indicator.json and nothing else. The data comes through
the Finance Toolkit: US housing starts (get_housing_starts, Census Bureau, from 1959), the NBER recession months
(get_recession_indicator) and the 30-year mortgage rate (get_mortgage_rate_30_year, Freddie Mac, weekly from
April 1971, averaged per month here).

Building permits (Census Bureau, FRED series PERMIT, from 1960) are requested from the Finance Toolkit as
economics.get_building_permits(); until that exists this script reads them from FRED directly with the FRED key.

The measure is the three-month average of starts (or permits) against its highest three-month average of the 36
months up to and including that month. A spell is a run of months in which it stood at least 20% below that high,
lasting three months or more, with gaps of up to six months bridged. A spell is followed by a recession when an
NBER recession begins during it or within 18 months of its first month; a spell that begins inside a recession
is left out.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/housing-starts-leading-indicator.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
import requests
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "housing-starts-leading-indicator"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

STARTS_SOURCE = "US Census Bureau, New Residential Construction; NBER recession dates via FRED; data to 31 December 2025"
PERMITS_SOURCE = "US Census Bureau, New Residential Construction, via FRED; NBER recession dates via FRED; data to 31 December 2025"
SPELLS_SOURCE = "US Census Bureau, New Residential Construction (starts, and permits via FRED); Freddie Mac, Primary Mortgage Market Survey, via FRED; NBER recession dates via FRED; data to 31 December 2025"
MORTGAGE_SOURCE = "Freddie Mac, Primary Mortgage Market Survey, via FRED; NBER recession dates via FRED; data to 31 December 2025"

THRESHOLD = 0.20
WINDOW = 36
LEAD = 18


def values(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def monthly(series):
    series = series.copy()
    series.index = pd.PeriodIndex(pd.to_datetime(series.index.astype(str)), freq="M")
    return series.groupby(level=0).mean()


def building_permits():
    key = os.environ.get("FRED_API_KEY", "")
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": "PERMIT", "api_key": key, "file_type": "json", "observation_end": "2025-12-31"},
        timeout=60,
    )
    observations = response.json()["observations"]
    return pd.Series({pd.Period(o["date"][:7], "M"): float(o["value"]) for o in observations if o["value"] != "."})


def below_high(series, window=WINDOW):
    average = series.rolling(3).mean()
    high = average.rolling(window, min_periods=window).max()
    return (average / high - 1).dropna()


def recession_spans(flag):
    index = list(flag.index)
    starts = [index[i] for i in range(1, len(flag)) if flag.iloc[i] == 1 and flag.iloc[i - 1] == 0]
    ends = [index[i - 1] for i in range(1, len(flag)) if flag.iloc[i] == 0 and flag.iloc[i - 1] == 1]
    return list(zip(starts, ends))


def spells(distance, spans, threshold=THRESHOLD, gap=6, shortest=3):
    """Runs of months at least `threshold` below the three-year high, each marked with the recession that followed."""
    runs, current = [], None
    for month, value in distance.items():
        if value <= -threshold + 1e-12:
            if current and (month - current[1]).n <= gap + 1:
                current[1] = month
            else:
                if current:
                    runs.append(tuple(current))
                current = [month, month]
    if current:
        runs.append(tuple(current))
    out = []
    for a, b in runs:
        if (b - a).n + 1 < shortest:
            continue
        if any(s < a <= e for s, e in spans):
            continue
        followed = [s for s, e in spans if a <= s <= max(b + 1, a + LEAD)]
        out.append({"from": str(a), "to": str(b), "recession": str(followed[0]) if followed else None, "months_ahead": (followed[0] - a).n if followed else None})
    return out


def load():
    economics = Economics(start_date="1959-01-01", end_date="2025-12-31")
    starts = monthly(economics.get_housing_starts()["United States"]).loc["1959-01":"2025-12"]
    recession = monthly(economics.get_recession_indicator()["United States"]).loc["1959-01":"2025-12"].round()
    mortgage = monthly(economics.get_mortgage_rate_30_year()["United States"]).loc["1971-04":"2025-12"]
    permits = building_permits().loc["1960-01":"2025-12"]
    return starts, permits, recession, mortgage


def peak_label(start):
    return str(start - 1)[:4]


def charts():
    out, numbers = {}, {}
    starts, permits, recession, mortgage = load()
    spans = recession_spans(recession)
    bands = [{"from": str(a), "to": str(b)} for a, b in spans]

    # 1. housing starts since 1959, recessions shaded
    out["hsl-starts"] = {
        "type": "line",
        "title": "US housing starts",
        "subtitle": "Thousands of homes a year (seasonally adjusted annual rate), monthly, 1959 to 2025",
        "x": [str(m) for m in starts.index],
        "series": [{"name": "Housing starts", "data": values(starts, 0)}],
        "bands": bands,
        "markers": [{"x": "2006-01", "label": "Peak of the boom"}],
        "note": [
            "Starts are new privately owned housing units started, at a seasonally adjusted annual rate. Shaded months are recessions as dated by the National Bureau of Economic Research (NBER), from the month after the peak to the trough. A month of starts is published in the middle of the next month and revised in the two months after that.",
            "A reading of 1,500 means that the month's starts, at that pace for a whole year, would add 1.5 million homes. The highest month was January 1972 (2.49 million) and the lowest April 2009 (478,000).",
        ],
        "source": STARTS_SOURCE,
    }
    numbers["starts_max"] = (str(starts.idxmax()), starts.max())
    numbers["starts_min"] = (str(starts.idxmin()), starts.min())
    numbers["starts_2025"] = starts.loc["2025-01":"2025-12"].mean()

    # 2. how far starts stood below their three-year high in the month before each recession
    for name, series in [("Housing starts", starts), ("Building permits", permits)]:
        average = series.rolling(3).mean()
        labels, falls = [], []
        for a, b in spans:
            window = average.loc[a - WINDOW : a - 1].dropna()
            labels.append(peak_label(a))
            falls.append(average[a - 1] / window.max() - 1 if len(window) == WINDOW else None)
        numbers[f"fall_{name}"] = dict(zip(labels, [None if f is None else round(f, 3) for f in falls]))
        if name == "Housing starts":
            starts_labels, starts_falls = labels, falls
    out["hsl-fall"] = {
        "type": "bar",
        "title": "US housing starts before each recession, against their three-year high",
        "subtitle": "% below the three-year high in the month before each recession, 1969 to 2020",
        "x": [l for l, f in zip(starts_labels, starts_falls) if f is not None],
        "series": [{"name": "Housing starts", "data": values(pd.Series([f for f in starts_falls if f is not None]), 3)}],
        "format": "percent",
        "note": [
            "For each recession the bar compares the three-month average of the month before its first month with the highest three-month average of the three years before. Recessions carry the year of their NBER peak: the one of 1969 began in January 1970 and the one of 2007 in January 2008.",
            "The recession of 1960 is left out: starts begin in January 1959, too late for a three-year high before it. In February 2020 starts were at their three-year high, so the bar for 2020 is zero. Building permits give the same picture, from 19% below their high before the recession of 1969 to 47% before the one of 2007, and only 3% to 4% before 2001 and 2020.",
        ],
        "source": STARTS_SOURCE,
    }

    # 3. the distance below the three-year high, with spells and the mortgage rate
    distance = below_high(starts).loc["1962-01":]
    distance_permits = below_high(permits).loc["1963-01":]
    found = spells(below_high(starts), spans)
    found_permits = spells(below_high(permits), spans)
    numbers["spells_starts"] = found
    numbers["spells_permits"] = found_permits
    mortgage_moves = {}
    for spell in found:
        m = pd.Period(spell["from"], "M")
        if m - 24 >= mortgage.index[0]:
            mortgage_moves[spell["from"]] = round(mortgage[m] - mortgage[m - 24], 4)
    numbers["mortgage_two_years_before_spell"] = mortgage_moves
    out["hsl-spells"] = {
        "type": "tabs",
        "title": "US housing against its three-year high, and the mortgage rate",
        "note": [
            "The line is the three-month average against its highest three-month average of the previous three years. Recessions are shaded and the dashed line is 20% below the high. A spell is three months or more at least 20% below that high, with gaps of up to six months bridged. From 1962 to 2025 starts had seven such spells: five ran into a recession (from 1969, 1973, 1979, 1987 and 2006) and two did not (1966 and 2022). The spell from late 1987 began 32 months before the recession of 1990.",
            "Permits give the same five spells before recessions and three without one, in 1966, 2023 and 2024. The 30-year mortgage rate is Freddie Mac's weekly survey rate, averaged per month, from April 1971.",
        ],
        "source": SPELLS_SOURCE,
        "tabs": [
            {
                "label": "Housing starts",
                "type": "line",
                "title": "Housing starts against their three-year high",
                "subtitle": "Three-month average, % below its three-year high, February 1962 to December 2025",
                "x": [str(m) for m in distance.index],
                "series": [
                    {"name": "Housing starts", "data": values(distance)},
                    {"name": "20% below the high", "data": [-THRESHOLD] * len(distance), "reference": True},
                ],
                "bands": [b for b in bands if b["to"] >= "1962-01"],
                "markers": [{"x": "1966-03", "label": "Credit crunch"}, {"x": "1987-12", "label": "1987"}, {"x": "2022-12", "label": "Rate rises"}],
                "format": "percent",
                "source": STARTS_SOURCE,
            },
            {
                "label": "Building permits",
                "type": "line",
                "title": "Building permits against their three-year high",
                "subtitle": "Three-month average, % below its three-year high, February 1963 to December 2025",
                "x": [str(m) for m in distance_permits.index],
                "series": [
                    {"name": "Building permits", "data": values(distance_permits)},
                    {"name": "20% below the high", "data": [-THRESHOLD] * len(distance_permits), "reference": True},
                ],
                "bands": [b for b in bands if b["to"] >= "1963-01"],
                "markers": [{"x": "1966-06", "label": "Credit crunch"}, {"x": "2022-12", "label": "Rate rises"}],
                "format": "percent",
                "source": PERMITS_SOURCE,
            },
            {
                "label": "Mortgage rate",
                "type": "line",
                "title": "US 30-year mortgage rate",
                "subtitle": "Freddie Mac 30-year fixed rate, monthly average, April 1971 to December 2025",
                "x": [str(m) for m in mortgage.index],
                "series": [{"name": "30-year mortgage rate", "data": values(mortgage)}],
                "bands": [b for b in bands if b["to"] >= "1971-04"],
                "markers": [{"x": "1979-11", "label": "1979"}, {"x": "2022-12", "label": "Rate rises"}],
                "format": "percent",
                "source": MORTGAGE_SOURCE,
            },
        ],
    }

    # 4. the same test at other thresholds, and before and after Leamer (2007)
    levels, with_recession, without = [], [], []
    for threshold in [0.15, 0.20, 0.25]:
        found_t = spells(below_high(starts), spans, threshold)
        levels.append(f"{threshold:.0%}")
        with_recession.append(sum(s["recession"] is not None for s in found_t))
        without.append(sum(s["recession"] is None for s in found_t))
        numbers[f"spells_{threshold:.0%}"] = found_t
    out["hsl-levels"] = {
        "type": "bar",
        "stack": True,
        "title": "Spells of falling US housing starts, with and without a recession",
        "subtitle": "Number of spells at each fall below the three-year high, February 1962 to December 2025",
        "xname": "Fall below the three-year high",
        "x": levels,
        "series": [{"name": "Recession followed", "data": with_recession}, {"name": "No recession", "data": without}],
        "format": "number",
        "note": [
            "A spell is three months or more with the three-month average of starts at least the given % below its highest three-month average of the previous three years. A recession follows a spell when it begins during the spell or within 18 months of its first month. Spells that begin inside a recession are left out (2020 at 15%).",
            "At 15% the spells without a recession are 1965, 1984, 1995 and 2022; at 20% 1966 and 2022; at 25% 1966. The recessions of 2001 and 2020 had no spell at any of the three levels before they began.",
        ],
        "source": STARTS_SOURCE,
    }
    numbers["levels"] = dict(zip(levels, zip(with_recession, without)))
    numbers["dec_2025_below_high"] = round(below_high(starts).iloc[-1], 3)
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, value in numbers.items():
        print(key, value)
