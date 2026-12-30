"""The charts of /articles/longest-yield-curve-inversion.

Writes assets/data/article-charts/longest-yield-curve-inversion.json and nothing else.
Every series comes from the Finance Toolkit: the daily US Treasury par yield curve of the
US Department of the Treasury (FixedIncome, 1990 to 2025) and the monthly US unemployment rate
(Economics, 2000 to 2025). No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/longest-yield-curve-inversion.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "longest-yield-curve-inversion"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TREASURY = "US Department of the Treasury, daily Treasury par yield curve rates"
UNEMPLOYMENT = "US Bureau of Labor Statistics, unemployment rate (via the OECD)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    chart = {
        "type": "line",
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


def daily(frame) -> pd.DataFrame:
    frame = pd.DataFrame(frame).astype(float)
    frame.index = [str(i)[:10] for i in frame.index]
    return frame


def charts() -> dict:
    out = {}
    fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

    # 1. 3-month bill and 10-year Treasury, daily, 2021 to 2024 and 2021 to 2025
    rates = daily(fixedincome.get_treasury_rates(maturities=["3M", "10Y"]))
    rates = rates.loc["2021-01-01":"2025-12-31"].dropna()
    names = {"3 Month": "3-month bill", "10 Year": "10-year Treasury"}
    marks = (("2022-03-16", "First rise"), ("2023-07-26", "Last rise"), ("2024-09-18", "First cut"))
    out["lyi-rates"] = {
        "type": "tabs",
        "title": "Yields of the 3-month Treasury bill and the 10-year Treasury",
        "subtitle": "Daily, %, 2021 to 2024, and 2021 to 2025",
        "note": [
            "Par yields of the US Treasury's daily yield curve, as bond-equivalent yields. The 3-month bill follows the Federal Reserve's policy rate closely; the 10-year yield is set by what investors expect short rates to be over ten years, plus a premium for lending that long.",
            "From 3 January 2022 to 4 May 2023 the 3-month yield rose from 0.08% to 5.26% and the 10-year yield from 1.63% to 3.37%. The Federal Reserve raised its rate from 16 March 2022 to 26 July 2023 and first cut it on 18 September 2024.",
        ],
        "source": TREASURY,
        "tabs": [
            tab("2021 to 2024", line("Yields of the 3-month Treasury bill and the 10-year Treasury", rates.loc[:"2024-12-31"], names, "percent", markers=markers(*marks))),
            tab("2021 to 2025", line("Yields of the 3-month Treasury bill and the 10-year Treasury", rates, names, "percent", markers=markers(*marks))),
        ],
    }

    # 2. 10-year minus 3-month spread, daily, 2021 to 2025 and 1990 to 2025
    spread = daily(fixedincome.get_yield_curve_spread(long_maturity=10, short_maturity=0.25, period="daily")).dropna()
    out["lyi-spread"] = {
        "type": "tabs",
        "title": "10-year Treasury yield minus the 3-month bill yield",
        "subtitle": "Daily, percentage points, 2021 to 2025, and 1990 to 2025",
        "note": [
            "Below zero the curve is inverted: the government pays more to borrow for three months than for ten years. From 25 October 2022 to 12 December 2024 the spread stayed below zero on every trading day, 534 in a row, and it was lowest on 4 May 2023, at -1.89 percentage points. It dipped below zero again on 86 trading days between February and October 2025.",
            "On monthly averages, which go back to 1962, the 25 months from November 2022 to November 2024 are the longest unbroken inversion, ahead of the 18 months from November 1978 to April 1980. Counting inversions with short breaks as one, the inversion of 1978 to 1981 lasted longer, and in 1980 and 1981 it was about twice as deep. The US recessions after earlier inversions began in March 2001, December 2007 and February 2020 (NBER).",
        ],
        "source": TREASURY,
        "tabs": [
            tab("2021 to 2025", line("10-year Treasury yield minus the 3-month bill yield", spread.loc["2021-01-01":], {"10Y-3M": "10-year minus 3-month"}, "percent",
                                     markers=markers(("2022-10-25", "Inverted"), ("2023-03-10", "SVB fails"), ("2024-12-13", "Positive again")))),
            tab("1990 to 2025", line("10-year Treasury yield minus the 3-month bill yield", spread, {"10Y-3M": "10-year minus 3-month"}, "percent",
                                     markers=markers(("2001-03-01", "Recession"), ("2007-12-03", "Recession"), ("2020-02-03", "Recession")))),
        ],
    }

    # 3. Unemployment by months from the first inverted month: July 2000, August 2006, November 2022
    monthly_spread = spread["10Y-3M"].copy()
    monthly_spread.index = pd.PeriodIndex(monthly_spread.index, freq="D")
    monthly_spread = monthly_spread.groupby(monthly_spread.index.asfreq("M")).mean()
    unemployment = Economics(start_date="2000-01-01", end_date="2025-12-31").get_unemployment_rate(
        countries="United States", period="monthly"
    )["United States"].astype(float)
    unemployment.index = unemployment.index.astype(str)
    windows = {}
    firsts = {}
    for label, year_from, year_to in [("2000", "2000", "2001"), ("2006", "2006", "2007"), ("2022", "2022", "2024")]:
        segment = monthly_spread.loc[year_from:year_to]
        first = str(segment[segment < 0].index[0])
        firsts[label] = first
        position = list(unemployment.index).index(first)
        windows[label] = unemployment.iloc[position : position + 38].reset_index(drop=True)
    after = pd.DataFrame(windows)
    after.index = range(len(after))
    assert firsts == {"2000": "2000-07", "2006": "2006-08", "2022": "2022-11"}, firsts
    out["lyi-jobs"] = {
        "type": "line",
        "title": "US unemployment rate after the curve inverted",
        "subtitle": "Monthly, %, months from the first month with an inverted curve (0 = July 2000, August 2006, November 2022), 37 months",
        "xname": "Months after the curve inverted",
        "note": [
            "An inverted month is one in which the average 10-year minus 3-month spread was below zero. Recessions began in March 2001, 8 months after the first inverted month of 2000, and in December 2007, 16 months after August 2006 (NBER).",
            "In the 2022 line month 37 is December 2025. The Bureau of Labor Statistics did not publish an unemployment rate for October 2025, during the government shutdown, so month 35 is empty.",
        ],
        "source": UNEMPLOYMENT,
        "x": [str(i) for i in after.index],
        "series": [
            {"name": "From 2000", "data": values(after["2000"])},
            {"name": "From 2006", "data": values(after["2006"])},
            {"name": "From 2022", "data": values(after["2022"])},
        ],
        "format": "percent",
        "markers": markers(("8", "2001 recession"), ("16", "2007 recession")),
    }

    # 4. From the Fed's first cut: 18 September 2007 and 18 September 2024, 320 trading days
    frame = daily(fixedincome.get_treasury_rates(maturities=["3M", "10Y"])).dropna()
    tenyear = {}
    bill = {}
    for label, day in [("2007", "2007-09-18"), ("2024", "2024-09-18")]:
        position = list(frame.index).index(day)
        window = frame.iloc[position : position + 320].reset_index(drop=True)
        tenyear[label] = window["10 Year"]
        bill[label] = window["3 Month"]
    tenyear = pd.DataFrame(tenyear)
    bill = pd.DataFrame(bill)
    names = {"2007": "Cut of 2007", "2024": "Cut of 2024"}
    out["lyi-cuts"] = {
        "type": "tabs",
        "title": "Treasury yields after the Federal Reserve's first cut",
        "subtitle": "Daily, %, trading days from the first cut (0 = 18 September 2007 and 18 September 2024), 320 trading days",
        "note": [
            "Both times the Federal Reserve began cutting with half a percentage point on 18 September. Day 319 is 30 December 2008 for the first line and 31 December 2025 for the second.",
            "From the first cut to 31 December 2024 the 3-month yield fell by 0.47 percentage points and the 10-year yield rose by 0.88. On 31 December 2025 the 10-year yield was 4.18% and the 3-month yield 3.67%.",
        ],
        "source": TREASURY,
        "tabs": [
            {**line("10-year Treasury yield after the first cut", tenyear, names, "percent"), "label": "10-year Treasury", "xname": "Trading days after the first cut", "x": [str(i) for i in tenyear.index]},
            {**line("3-month bill yield after the first cut", bill, names, "percent"), "label": "3-month bill", "xname": "Trading days after the first cut", "x": [str(i) for i in bill.index]},
        ],
    }
    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)
