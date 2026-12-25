"""The charts of /articles/sahm-rule-recession-indicator.

Writes assets/data/article-charts/sahm-rule-recession-indicator.json and nothing else. Everything comes through
the Finance Toolkit: the Sahm rule indicator per country (get_sahm_rule, from the monthly unemployment rates of
the OECD and the national statistics offices), the US household survey from 1948 (get_household_survey, via FRED)
to extend the US indicator back before 1956, the NBER recession months (get_recession_indicator) and the
quarterly growth of real GDP (get_gross_domestic_product_growth).

The real-time Sahm rule indicator of the Federal Reserve Bank of St. Louis (SAHMREALTIME, built from the
unemployment rates as first published) is requested from the Finance Toolkit as
get_sahm_rule(countries="United States", real_time=True); until it exists this script reads it from FRED directly
with the same key.

A signal is the first month in which the indicator reaches the threshold (0.5 percentage points) after at least six
months below it. For the United States a signal belongs to a recession when it comes between 12 months before
the first recession month and the last one. For the other countries a recession is two or more quarters in a row
of falling real GDP, and a signal belongs to it when it comes between 12 months before its first month and six
months after its last.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sahm-rule-recession-indicator.py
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

SLUG = "sahm-rule-recession-indicator"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

US_SOURCE = "Bureau of Labor Statistics unemployment rate via the OECD and FRED; NBER recession dates via FRED; data to 31 December 2025"
RT_SOURCE = "Federal Reserve Bank of St. Louis, real-time Sahm rule indicator (Sahm); Bureau of Labor Statistics via the OECD and FRED; NBER recession dates; data to 31 December 2025"
COUNTRY_SOURCE = "Monthly unemployment rates of the OECD, Eurostat and the ONS; quarterly real GDP of the OECD, Eurostat and the ONS; data to 31 December 2025"

THRESHOLD = 0.005
COUNTRIES = ["United States", "United Kingdom", "Canada", "France", "Germany", "Italy", "Spain", "Netherlands", "Japan", "Australia"]


def P(month):
    return pd.Period(month, "M")


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def signals(indicator, threshold=THRESHOLD, quiet=6):
    """First month at or above the threshold after at least `quiet` months below it (six by default)."""
    indicator = indicator.dropna()
    # a series that starts above the threshold only counts from its first month below it
    below = indicator[indicator < threshold - 1e-9]
    indicator = indicator.loc[below.index[0]:]
    out, last_above = [], None
    for month, value in indicator.items():
        if value >= threshold - 1e-9:
            if last_above is None or (P(month) - P(last_above)).n > quiet:
                out.append(month)
            last_above = month
    return out


def spans_of(flag):
    index = list(flag.index)
    starts = [index[i] for i in range(1, len(flag)) if flag.iloc[i] == 1 and flag.iloc[i - 1] == 0]
    ends = [index[i - 1] for i in range(1, len(flag)) if flag.iloc[i] == 0 and flag.iloc[i - 1] == 1]
    return list(zip(starts, ends))


def real_time():
    key = os.environ.get("FRED_API_KEY", "")
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": "SAHMREALTIME", "api_key": key, "file_type": "json", "observation_end": "2025-12-31"},
        timeout=60,
    )
    observations = response.json()["observations"]
    return pd.Series({o["date"][:7]: float(o["value"]) / 100 for o in observations if o["value"] != "."})


def load():
    economics = Economics(start_date="1948-01-01", end_date="2025-12-31")
    sahm = economics.get_sahm_rule(countries=COUNTRIES)
    sahm.index = sahm.index.astype(str)
    us = sahm["United States"]["Sahm Rule"]

    # before 1956 from the household survey, with the same formula
    survey = economics.get_household_survey()
    survey.index = survey.index.astype(str).str[:7]
    rate = (survey["Unemployed"] / survey["Labour Force"]).round(3)
    average = rate.rolling(3).mean()
    early = (average - average.shift(1).rolling(12).min()).round(4)
    us = us.combine_first(early).loc["1950-01":"2025-12"]
    average = sahm["United States"]["Three-Month Average"].combine_first(average.round(4)).loc["1949-01":"2025-12"]

    recession = economics.get_recession_indicator()["United States"]
    recession.index = recession.index.astype(str).str[:7]
    recession = recession.reindex(us.index).fillna(0)

    growth = economics.get_gross_domestic_product_growth(countries=COUNTRIES)
    growth.index = growth.index.astype(str)
    return sahm, us, average, recession, growth


def gdp_recessions(quarterly):
    negative = (quarterly < 0).values
    index = list(quarterly.index)
    out, i = [], 0
    while i < len(negative) - 1:
        if negative[i] and negative[i + 1]:
            j = i
            while j < len(negative) and negative[j]:
                j += 1
            out.append((pd.Period(index[i], "Q").asfreq("M", "start"), pd.Period(index[j - 1], "Q").asfreq("M", "end")))
            i = j
        else:
            i += 1
    return out


def country_score(indicator, quarterly):
    indicator = indicator.dropna()
    quarterly = quarterly.dropna()
    first_gdp = pd.Period(quarterly.index[0], "Q").asfreq("M", "start")
    indicator = indicator[[P(m) >= first_gdp for m in indicator.index]]
    # start once the indicator has been below the threshold, so a signal already on when the data begins is left out
    below = [m for m in indicator.index if indicator[m] < THRESHOLD]
    indicator = indicator.loc[below[0]:]
    start = P(indicator.index[0])
    recessions = [(a, b) for a, b in gdp_recessions(quarterly) if a - 12 >= start]
    found = signals(indicator)
    near = [m for m in found if any(a - 12 <= P(m) <= b + 6 for a, b in recessions)]
    caught = sum(any(a - 12 <= P(m) <= b + 6 for m in found) for a, b in recessions)
    return {
        "start": str(start),
        "signals": len(found),
        "near": len(near),
        "false": [m for m in found if m not in near],
        "recessions": len(recessions),
        "caught": caught,
    }


def charts():
    out, numbers = {}, {}
    sahm, us, average, recession, growth = load()
    spans = spans_of(recession)
    bands = [{"from": a, "to": b} for a, b in spans]

    # 1. the indicator, with the recessions shaded
    early_part = us.loc["1950-01":"2019-12"]
    late_part = us.loc["2022-01":"2025-12"]
    numbers["peak_2020"] = (us.idxmax(), us.max())
    numbers["dec_2025"] = us.iloc[-1]
    out["sah-rule"] = {
        "type": "tabs",
        "title": "Sahm rule indicator of the United States",
        "note": [
            "The indicator is the three-month average of the unemployment rate minus its lowest three-month average of the previous 12 months. Claudia Sahm's signal is a rise of 0.5 percentage points. Shaded months are recessions as dated by the NBER, from the month after the peak to the trough.",
            "Before 1956 the unemployment rate is the number of unemployed over the labour force in the household survey, which gives the same rates as the official series where both exist. The recession that began at the end of 1948 is left out, because the indicator needs a year of data before it.",
            "The line opens high in January 1950 because unemployment was still rising after the recession of 1948 and 1949. The pandemic took the indicator to 9.4 points in June 2020, which is why the years 2020 and 2021 sit outside both tabs. The October 2025 rate was not published, after the US government shutdown of that autumn, so the three-month average of October 2025 uses two months.",
        ],
        "source": US_SOURCE,
        "tabs": [
            {
                "label": "1950 to 2019",
                "type": "line",
                "title": "Sahm rule indicator of the United States",
                "subtitle": "Rise of the three-month average unemployment rate above its low of the previous 12 months, monthly, January 1950 to December 2019, percentage points; recessions shaded, signal level of 0.5 dashed",
                "x": list(early_part.index),
                "series": [
                    {"name": "Sahm rule indicator", "data": values(early_part)},
                    {"name": "Signal level", "data": [THRESHOLD] * len(early_part), "reference": True},
                ],
                "bands": [b for b in bands if b["to"] >= "1950-01" and b["from"] <= "2019-12"],
                "markers": [{"x": "1959-11", "label": "Steel strike"}, {"x": "2003-07", "label": "Jobless recovery"}],
                "format": "percent",
                "source": US_SOURCE,
            },
            {
                "label": "2022 to 2025",
                "type": "line",
                "title": "Sahm rule indicator of the United States",
                "subtitle": "Rise of the three-month average unemployment rate above its low of the previous 12 months, monthly, January 2022 to December 2025, percentage points; signal level of 0.5 dashed",
                "x": list(late_part.index),
                "series": [
                    {"name": "Sahm rule indicator", "data": values(late_part)},
                    {"name": "Signal level", "data": [THRESHOLD] * len(late_part), "reference": True},
                ],
                "markers": [{"x": "2024-07", "label": "Signal, July 2024"}],
                "format": "percent",
                "source": US_SOURCE,
            },
        ],
    }

    # 2. when the signal came, counted from the first month of each recession
    found = signals(us)
    numbers["signals"] = found
    rt = real_time()
    numbers["rt_signals"] = signals(rt)
    labels, revised, known, rows = [], [], [], {}
    for a, b in spans:
        if P(a) - 12 < P(us.index[0]):
            continue
        peak_year = str(P(a) - 1)[:4]
        hit = [m for m in found if P(a) - 12 <= P(m) <= P(b)]
        rt_hit = [m for m in signals(rt) if P(a) - 12 <= P(m) <= P(b)] if P(a) >= P(rt.index[0]) else []
        labels.append(peak_year)
        revised.append((P(hit[0]) - P(a)).n if hit else None)
        known.append((P(rt_hit[0]) - P(a)).n if rt_hit else None)
        rows[peak_year] = {"start": a, "signal": hit[0] if hit else None, "real time": rt_hit[0] if rt_hit else None}
    numbers["timing"] = rows
    outside = [m for m in found if not any(P(a) - 12 <= P(m) <= P(b) for a, b in spans)]
    numbers["outside"] = outside
    numbers["rt_outside"] = [m for m in signals(rt) if not any(P(a) - 12 <= P(m) <= P(b) for a, b in spans)]

    thresholds, false_alarms, median_lag = [], [], []
    for threshold in [0.003, 0.004, 0.005, 0.006, 0.007, 0.01]:
        found_t = signals(us, threshold)
        lags = []
        for a, b in spans:
            if P(a) - 12 < P(us.index[0]):
                continue
            hit = [m for m in found_t if P(a) - 12 <= P(m) <= P(b)]
            if hit:
                lags.append((P(hit[0]) - P(a)).n)
        thresholds.append(f"{threshold * 100:.1f}")
        false_alarms.append(sum(not any(P(a) - 12 <= P(m) <= P(b) for a, b in spans) for m in found_t))
        median_lag.append(float(pd.Series(lags).median()))
    numbers["thresholds"] = dict(zip(thresholds, zip(false_alarms, median_lag)))

    out["sah-timing"] = {
        "type": "tabs",
        "title": "When the Sahm rule signalled a US recession",
        "note": [
            "Each recession is named after the year of its peak. The bars count the months from the first month of the recession, as dated by the NBER, to the first month the indicator reached 0.5 points; a negative number is a signal before the recession began. The unemployment rate of a month is published early in the next month, so a professional saw each signal about a month after the month it belongs to.",
            "The revised data are the unemployment rates as they stand after all revisions. The data known at the time are the real-time indicator of the Federal Reserve Bank of St. Louis, built from the rates as first published, from December 1959. In 1959 the revised data reached 0.5 in November, six months before the recession of 1960, at the end of a long steel strike; that is the signal counted here for 1960, while the chart of unemployment after each signal uses the one of October 1960, inside the recession.",
            "A false alarm is a signal that is not followed by a recession within 12 months and does not fall inside one. The median counts each recession's first signal in the revised data, from 1953 to 2020.",
        ],
        "source": RT_SOURCE,
        "tabs": [
            {
                "label": "Timing",
                "type": "bar",
                "title": "Months from the start of each recession to the Sahm rule signal",
                "subtitle": "Months after the first recession month (negative: before it), US recessions from 1953 to 2020",
                "x": labels,
                "series": [{"name": "Revised data", "data": revised}, {"name": "Data known at the time", "data": known}],
                "format": "number",
                "source": RT_SOURCE,
            },
            {
                "label": "Other signal levels",
                "type": "bar",
                "title": "False alarms and timing of the Sahm rule at other signal levels",
                "subtitle": "Revised data, January 1950 to December 2025; signal level in percentage points",
                "xname": "Signal level",
                "x": thresholds,
                "series": [
                    {"name": "False alarms", "data": false_alarms},
                    {"name": "Median months after the start", "data": median_lag},
                ],
                "format": "number",
                "source": US_SOURCE,
            },
        ],
    }

    # 3. what unemployment did after each signal
    paths = {}
    for month in found:
        i = average.index.get_loc(month)
        window = average.iloc[i : i + 19]
        paths[month] = list((window - window.iloc[0]).values) + [None] * (19 - len(window))
    in_recession = [m for m in found if any(P(a) - 12 <= P(m) <= P(b) for a, b in spans) and m[:4] not in ("1959", "2020")]
    mean_path = pd.DataFrame({m: paths[m] for m in in_recession}).astype(float).mean(axis=1)
    numbers["after_12"] = {m: paths[m][12] for m in found}
    numbers["mean_12"] = mean_path.iloc[12]
    numbers["recession_signals_used"] = in_recession
    series = [{"name": m[:4], "data": values(paths[m]), "background": True} for m in in_recession]
    series += [
        {"name": "Average of recessions", "data": values(mean_path)},
        {"name": "2003", "data": values(paths["2003-07"])},
        {"name": "2024", "data": values(paths["2024-07"])},
    ]
    out["sah-after"] = {
        "type": "line",
        "title": "US unemployment after each Sahm rule signal",
        "subtitle": "Change in the three-month average unemployment rate since the month of the signal, percentage points, months 0 to 18; grey lines are the recessions from 1953 to 2008",
        "xname": "Months after the signal",
        "x": [str(i) for i in range(19)],
        "series": series,
        "format": "percent",
        "note": [
            "Each line starts at the month the indicator first reached 0.5 points. The grey lines and their average are the signals inside or just before the recessions from 1953 to 2008. The signal of April 2020 is left out, as unemployment had already peaked, and so is the one of November 1959, which came during a steel strike.",
            "The line for 2024 starts in July 2024 and ends in December 2025, after 17 months.",
        ],
        "source": US_SOURCE,
    }

    # 4. the same rule in other countries, against falls in GDP
    scores = {c: country_score(sahm[c]["Sahm Rule"], growth[c]) for c in COUNTRIES}
    numbers["countries"] = scores
    names = {"United States": "US", "United Kingdom": "UK", "Canada": "CA", "France": "FR", "Germany": "DE", "Italy": "IT", "Spain": "ES", "Netherlands": "NL", "Japan": "JP", "Australia": "AU"}
    order = COUNTRIES
    out["sah-countries"] = {
        "type": "tabs",
        "title": "Sahm rule signals and falls in GDP in ten countries",
        "note": [
            "A fall in GDP is two or more quarters in a row of falling real GDP. A signal comes with one when it falls between 12 months before the fall began and six months after it ended. Each country starts when both its monthly unemployment rate and its quarterly GDP are available, from 1961 in Canada to 1996 in Italy and the Netherlands, and the United States from 1956.",
            "Countries: US United States, UK United Kingdom, CA Canada, FR France, DE Germany, IT Italy, ES Spain, NL Netherlands, JP Japan, AU Australia. The United States is scored here on GDP like the other countries, not on the NBER's recession dates, which is why its 2001 signal counts as one without a fall in GDP: the recession of 2001 never had two quarters of falling GDP.",
        ],
        "source": COUNTRY_SOURCE,
        "tabs": [
            {
                "label": "Signals",
                "type": "bar",
                "stack": True,
                "title": "Sahm rule signals with and without a fall in GDP",
                "subtitle": "Number of signals at 0.5 percentage points, from the start of each country's data to December 2025",
                "x": [names.get(c, c) for c in order],
                "series": [
                    {"name": "With a fall in GDP", "data": [scores[c]["near"] for c in order]},
                    {"name": "Without a fall in GDP", "data": [scores[c]["signals"] - scores[c]["near"] for c in order]},
                ],
                "format": "number",
                "source": COUNTRY_SOURCE,
            },
            {
                "label": "Falls in GDP",
                "type": "bar",
                "stack": True,
                "title": "Falls in GDP with and without a Sahm rule signal",
                "subtitle": "Number of times real GDP fell for two or more quarters in a row, from the start of each country's data to December 2025",
                "x": [names.get(c, c) for c in order],
                "series": [
                    {"name": "With a signal", "data": [scores[c]["caught"] for c in order]},
                    {"name": "Without a signal", "data": [scores[c]["recessions"] - scores[c]["caught"] for c in order]},
                ],
                "format": "number",
                "source": COUNTRY_SOURCE,
            },
        ],
    }
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, value in numbers.items():
        print(key, value)
