"""The charts of /articles/bank-charter-act-1844.

Writes assets/data/article-charts/bank-charter-act-1844.json and nothing else.
The yearly series come from the Finance Toolkit's Economics module (the Bank of England's
millennium dataset and, for 2017 to 2025, the policy rates of the Bank for International
Settlements), so no key is needed. The dated changes of Bank Rate before 1946 are not in the
Toolkit yet (requested in .claude/automation/toolkit-gaps.md as
get_central_bank_policy_rate(countries="United Kingdom", period="daily") from 1694): the
constants below were read once from the Bank of England's list of changes in Bank Rate since
1694 (https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx, sheet
"HISTORICAL SINCE 1694"). Before September 1844 the file gives only the month of a change.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bank-charter-act-1844.py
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

SLUG = "bank-charter-act-1844"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

UK = "United Kingdom"
BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
BOE_RATE = "Bank of England, changes in Bank Rate since 1694"

# the letters in which the government allowed the Bank to go beyond the limit of the Act
LETTERS = {"1847": "1847-10-25", "1857": "1857-11-12", "1866": "1866-05-11"}
# the days on which Bank Rate reached 10% in 1866 and 1914
TEN_PERCENT = {"1866": "1866-05-12", "1914": "1914-08-01"}

# every change in Bank Rate before the Act, as (year, month, new rate in %)
BEFORE_1844 = [
    (1694, "Oct", 6), (1695, "Jan", 4.5), (1695, "May", 3), (1699, "Jun", 4.5), (1716, "Jul", 4), (1719, "Apr", 5),
    (1822, "Jun", 4), (1825, "Dec", 5), (1827, "Jul", 4), (1836, "Jul", 4.5), (1836, "Sep", 5), (1838, "Feb", 4),
    (1839, "May", 5), (1839, "Jun", 5.5), (1839, "Aug", 6), (1840, "Jan", 5), (1842, "Apr", 4),
]
CHANGES_1844_1870 = [
    ("1844-09-07", 2.5), ("1845-10-16", 3), ("1845-11-06", 3.5), ("1846-08-27", 3), ("1847-01-14", 3.5), ("1847-01-21", 4),
    ("1847-04-08", 5), ("1847-08-05", 5.5), ("1847-09-30", 6), ("1847-10-25", 8), ("1847-11-22", 7), ("1847-12-02", 6),
    ("1847-12-23", 5), ("1848-01-27", 4), ("1848-06-15", 3.5), ("1848-11-02", 3), ("1849-11-22", 2.5), ("1850-12-26", 3),
    ("1852-01-01", 2.5), ("1852-04-22", 2), ("1853-01-06", 2.5), ("1853-01-20", 3), ("1853-06-02", 3.5), ("1853-09-01", 4),
    ("1853-09-15", 4.5), ("1853-09-29", 5), ("1854-05-11", 5.5), ("1854-08-03", 5), ("1855-04-05", 4.5), ("1855-05-03", 4),
    ("1855-06-14", 3.5), ("1855-09-06", 4), ("1855-09-13", 4.5), ("1855-09-27", 5), ("1855-10-04", 5.5), ("1855-10-18", 7),
    ("1856-05-22", 6), ("1856-05-29", 5), ("1856-06-26", 4.5), ("1856-10-02", 5), ("1856-10-29", 7), ("1856-11-15", 7),
    ("1856-12-04", 6.5), ("1856-12-18", 6), ("1857-04-02", 6.5), ("1857-06-18", 6), ("1857-07-16", 5.5), ("1857-10-08", 6),
    ("1857-10-15", 7), ("1857-10-19", 8), ("1857-11-05", 9), ("1857-11-12", 10), ("1857-12-24", 8), ("1858-01-07", 6),
    ("1858-01-11", 5), ("1858-01-28", 4), ("1858-02-04", 3.5), ("1858-02-11", 3), ("1858-12-09", 2.5), ("1859-04-28", 3.5),
    ("1859-05-05", 4.5), ("1859-06-02", 3.5), ("1859-06-09", 3), ("1859-06-14", 2.5), ("1860-01-19", 3), ("1860-01-31", 4),
    ("1860-03-29", 4.5), ("1860-04-12", 5), ("1860-05-10", 4.5), ("1860-05-24", 4), ("1860-11-08", 4.5), ("1860-11-13", 5),
    ("1860-11-15", 6), ("1860-11-29", 5), ("1860-12-31", 6), ("1861-01-07", 7), ("1861-02-14", 8), ("1861-03-21", 7),
    ("1861-04-04", 6), ("1861-04-11", 5), ("1861-05-16", 6), ("1861-08-01", 5), ("1861-08-15", 4.5), ("1861-08-29", 4),
    ("1861-09-19", 3.5), ("1861-11-07", 3), ("1862-01-09", 2.5), ("1862-05-22", 3), ("1862-07-10", 2.5), ("1862-07-24", 2),
    ("1862-10-30", 3), ("1863-01-15", 4), ("1863-01-28", 5), ("1863-02-19", 4), ("1863-04-23", 3.5), ("1863-04-30", 3),
    ("1863-05-16", 3.5), ("1863-05-21", 4), ("1863-11-02", 5), ("1863-11-05", 6), ("1863-12-02", 7), ("1863-12-03", 8),
    ("1863-12-24", 7), ("1864-01-20", 8), ("1864-02-11", 7), ("1864-02-25", 6), ("1864-04-16", 7), ("1864-05-02", 8),
    ("1864-05-05", 9), ("1864-05-19", 8), ("1864-05-26", 7), ("1864-06-16", 6), ("1864-07-25", 7), ("1864-08-04", 8),
    ("1864-09-08", 9), ("1864-11-10", 8), ("1864-11-24", 7), ("1864-12-15", 6), ("1865-01-12", 5.5), ("1865-01-26", 5),
    ("1865-03-02", 4.5), ("1865-03-30", 4), ("1865-05-04", 4.5), ("1865-05-25", 4), ("1865-06-01", 3.5), ("1865-06-15", 3),
    ("1865-07-27", 3.5), ("1865-08-03", 4), ("1865-09-28", 4.5), ("1865-10-02", 5), ("1865-10-05", 6), ("1865-10-07", 7),
    ("1865-11-23", 6), ("1865-12-28", 7), ("1866-01-04", 8), ("1866-02-22", 7), ("1866-03-15", 6), ("1866-05-03", 7),
    ("1866-05-08", 8), ("1866-05-11", 9), ("1866-05-12", 10), ("1866-08-16", 8), ("1866-08-23", 7), ("1866-08-30", 6),
    ("1866-09-06", 5), ("1866-09-27", 4.5), ("1866-11-08", 4), ("1866-12-20", 3.5), ("1867-02-07", 3), ("1867-05-30", 2.5),
    ("1867-07-25", 2), ("1868-11-19", 2.5), ("1868-12-03", 3), ("1869-04-01", 4), ("1869-05-06", 4.5), ("1869-06-10", 4),
    ("1869-06-24", 3.5), ("1869-07-15", 3), ("1869-08-19", 2.5), ("1869-11-04", 3), ("1870-07-21", 3.5), ("1870-07-23", 4),
    ("1870-07-28", 5), ("1870-08-04", 6), ("1870-08-11", 5.5), ("1870-08-18", 4.5), ("1870-08-25", 4), ("1870-09-01", 3.5),
    ("1870-09-15", 3), ("1870-09-29", 2.5),
]
CHANGES_1914 = [
    ("1914-01-08", 4.5), ("1914-01-22", 4), ("1914-01-29", 3), ("1914-07-30", 4), ("1914-07-31", 8), ("1914-08-01", 10),
    ("1914-08-06", 6), ("1914-08-08", 5),
]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def daily(changes, start, end) -> pd.Series:
    """The rate in force on each day from start to end, as a fraction."""
    rate = pd.Series({pd.Timestamp(d): r / 100 for d, r in changes})
    days = pd.date_range(start, end)
    return rate.reindex(rate.index.union(days)).ffill().reindex(days)


def by_days_from(changes, letter, before, after) -> pd.Series:
    """Bank Rate by days from the day of a letter (0), from -before to +after."""
    day = pd.Timestamp(letter)
    rate = daily(changes, day - pd.Timedelta(days=before + 400), day + pd.Timedelta(days=after))
    rate = rate.loc[day - pd.Timedelta(days=before):]
    rate.index = (rate.index - day).days
    return rate


def charts() -> dict:
    economics = Economics(start_date="1700-01-01", end_date="2025-12-31", rounding=None)
    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = [int(str(i)[:4]) for i in millennium.index]
    out = {}

    # 1. Notes and coin against all money: the monetary base and broad money, 1844 = 100
    money = millennium.loc[1844:1870, ["Monetary base", "Broad Money"]]
    money = money / money.loc[1844] * 100
    out["bca-money"] = {
        **line(
            "Monetary base and broad money in the United Kingdom",
            money,
            {"Monetary base": "Notes and coin", "Broad Money": "Broad money"},
            "number",
            1,
            markers=markers(("1847", "1847"), ("1857", "1857"), ("1866", "1866")),
        ),
        "subtitle": "Yearly, 1844 to 1870, 1844 = 100",
        "note": [
            "The monetary base is the notes and coin held by the public and the banks. Broad money adds the deposits held at banks. Both are yearly estimates in the Bank of England's millennium dataset; broad money starts in 1844.",
            "From 1844 to 1870 the monetary base rose by about three-quarters and broad money about two and a half times.",
        ],
        "source": BOE,
    }

    # 2. How often Bank Rate changed, per year, 1800 to 1870
    years = [y for y, _, _ in BEFORE_1844 if y >= 1800] + [int(d[:4]) for d, _ in CHANGES_1844_1870]
    counts = pd.Series(years).value_counts().reindex(range(1800, 1871), fill_value=0).sort_index()
    out["bca-changes"] = {
        **line(
            "Changes in Bank Rate in each year",
            pd.DataFrame({"Changes": counts}),
            {"Changes": "Changes"},
            "number",
            0,
            kind="bar",
            markers=markers(("1844", "Bank Charter Act")),
        ),
        "subtitle": "Number of changes in each year, 1800 to 1870",
        "note": [
            "From the first rate of 1694 to the Act of 1844 the Bank of England changed its rate 16 times, and from 1719 to 1822 not at all. From September 1844 to the end of 1870 it announced 170 new rates.",
            "Until 1833 the usury laws kept interest at no more than 5%. One announcement, on 15 November 1856, repeated the rate of 7% already in force and counts as a change here.",
        ],
        "source": BOE_RATE,
    }

    # 3. Bank Rate each week, 1844 to 1870, and at the end of each year, 1844 to 2025
    rate = daily(CHANGES_1844_1870, "1844-09-07", "1870-12-31")
    weekly = rate.iloc[::7]
    weekly.index = weekly.index.strftime("%Y-%m-%d")

    def week_of(day):
        return next(label for label in weekly.index if label >= day)

    policy = economics.get_central_bank_policy_rate(countries=UK, period="monthly")[UK]
    policy = policy[[str(i).endswith("-12") for i in policy.index]]
    policy.index = [int(str(i)[:4]) for i in policy.index]
    long_run = pd.concat([millennium["Bank Rate"].loc[1844:2016], policy.loc[2017:2025]])
    out["bca-rate"] = {
        "type": "tabs",
        "title": "Bank Rate",
        "subtitle": "%, each week from September 1844 to 1870, and at the end of each year from 1844 to 2025",
        "note": [
            "The weekly tab shows the rate in force every seventh day from 7 September 1844, when the Bank first used the freedom of the Act to cut its rate to 2.5%. The three markers are the letters of 25 October 1847, 12 November 1857 and 11 May 1866, in which the government allowed the Bank to go beyond the limit on its notes.",
            "Bank Rate at the end of each year comes from the Bank of England's millennium dataset up to 2016 and from the policy rates of the Bank for International Settlements (December of each year) from 2017. In December 2025 it was 3.75%.",
        ],
        "source": f"{BOE_RATE}; {BOE}; Bank for International Settlements, central bank policy rates",
        "tabs": [
            tab(
                "1844 to 1870",
                line(
                    "Bank Rate each week",
                    pd.DataFrame({"Rate": weekly}),
                    {"Rate": "Bank Rate"},
                    "percent",
                    markers=markers(*[(week_of(LETTERS[y]), f"Letter of {y}") for y in ("1847", "1857", "1866")]),
                ),
            ),
            tab(
                "1844 to 2025",
                line(
                    "Bank Rate at the end of each year",
                    pd.DataFrame({"Rate": long_run}),
                    {"Rate": "Bank Rate"},
                    "percent",
                    area=True,
                    markers=markers(("1914", "First World War")),
                ),
            ),
        ],
    }

    # 4. Bank Rate around the three letters, by days from the letter
    around = pd.DataFrame({y: by_days_from(CHANGES_1844_1870, LETTERS[y], 60, 120) for y in ("1847", "1857", "1866")})
    out["bca-letters"] = {
        **line(
            "Bank Rate around the three letters",
            around,
            {"1847": "1847", "1857": "1857", "1866": "1866"},
            "percent",
            xname="Days from the letter",
            markers=markers(("0", "Letter")),
        ),
        "subtitle": "%, by days from the letter (day 0), 60 days before to 120 days after",
        "note": [
            "Day 0 is the date of the letter: 25 October 1847, 12 November 1857 and 11 May 1866. In 1866 the letter reached the Bank the next day, when it raised its rate to 10%.",
            "Only in 1857 did the Bank issue notes beyond the limit of the Act: £2 million were moved to its Banking Department, and at most £928,000 of them reached the public.",
        ],
        "source": BOE_RATE,
    }

    # 5. Then and Now: Bank Rate around the day it reached 10%, in 1866 and in 1914
    then_now = pd.DataFrame({
        "1866": by_days_from(CHANGES_1844_1870, TEN_PERCENT["1866"], 30, 120),
        "1914": by_days_from(CHANGES_1914, TEN_PERCENT["1914"], 30, 120),
    })
    out["bca-1914"] = {
        **line(
            "Bank Rate around the day it reached 10%",
            then_now,
            {"1866": "1866", "1914": "1914"},
            "percent",
            xname="Days from the day the rate reached 10%",
            markers=markers(("0", "10%")),
        ),
        "subtitle": "%, by days from the day Bank Rate reached 10% (day 0), 30 days before to 120 days after",
        "note": [
            "Day 0 is 12 May 1866 and 1 August 1914. In 1914 the rate went from 3% to 10% in three days, from 30 July to 1 August, and was back at 5% on 8 August. In 1866 it stayed at 10% for three months.",
        ],
        "source": BOE_RATE,
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
