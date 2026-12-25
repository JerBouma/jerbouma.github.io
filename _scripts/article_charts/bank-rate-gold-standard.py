"""The charts of /articles/bank-rate-gold-standard.

Writes assets/data/article-charts/bank-rate-gold-standard.json and nothing else.
The yearly series come from the Finance Toolkit's Economics module (the Bank of England's
millennium dataset and, for 2017 to 2025, the Bank of England's own Bank Rate), so no key is needed.
The dated changes of Bank Rate before 1946 are not in the Toolkit yet (requested in
.claude/automation/toolkit-gaps.md as get_central_bank_policy_rate(countries="United Kingdom",
period="daily") from 1694): CHANGES_PER_YEAR and CHANGES_1873 below were read once from the
Bank of England's list of changes in Bank Rate since 1694
(https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bank-rate-gold-standard.py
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

SLUG = "bank-rate-gold-standard"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

UK = "United Kingdom"
BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"
BANK_RATE = "Bank Rate"
CONSOLS = "Consols / long-term government bond yields"
POUND = "$/£ exchange rate"
# the mint parity: the gold in a sovereign, valued at the US price of gold, from 1879 to 1914
PARITY = 4.8665

# number of changes in Bank Rate in each year, 1870 to 31 July 1914 (309 in all)
CHANGES_PER_YEAR = {
    1870: 10, 1871: 10, 1872: 14, 1873: 24, 1874: 13, 1875: 12, 1876: 5, 1877: 7, 1878: 10, 1879: 5,
    1880: 2, 1881: 6, 1882: 6, 1883: 6, 1884: 7, 1885: 7, 1886: 7, 1887: 7, 1888: 9, 1889: 8,
    1890: 11, 1891: 12, 1892: 4, 1893: 12, 1894: 2, 1895: 0, 1896: 3, 1897: 6, 1898: 6, 1899: 6,
    1900: 6, 1901: 6, 1902: 3, 1903: 3, 1904: 2, 1905: 3, 1906: 6, 1907: 7, 1908: 6, 1909: 6,
    1910: 9, 1911: 4, 1912: 4, 1913: 2, 1914: 5,
}
# Bank Rate on 1 January 1873 and every change in 1873, in %
CHANGES_1873 = [
    ("1873-01-01", 5.0), ("1873-01-09", 4.5), ("1873-01-23", 4.0), ("1873-01-30", 3.5), ("1873-03-26", 4.0),
    ("1873-05-07", 4.5), ("1873-05-10", 5.0), ("1873-05-17", 6.0), ("1873-06-04", 7.0), ("1873-06-12", 6.0),
    ("1873-07-10", 5.0), ("1873-07-17", 4.5), ("1873-07-24", 4.0), ("1873-07-31", 3.5), ("1873-08-21", 3.0),
    ("1873-09-25", 4.0), ("1873-09-29", 5.0), ("1873-10-14", 6.0), ("1873-10-18", 7.0), ("1873-11-01", 8.0),
    ("1873-11-07", 9.0), ("1873-11-20", 8.0), ("1873-11-27", 6.0), ("1873-12-04", 5.0), ("1873-12-11", 4.5),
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


def charts() -> dict:
    economics = Economics(start_date="1860-01-01", end_date="2025-12-31", rounding=None)
    data = economics.get_millennium_of_macroeconomic_data(series=[BANK_RATE, "Consols", POUND])
    data.index = [int(str(i)[:4]) for i in data.index]
    data = data[[BANK_RATE, CONSOLS, POUND]]
    average = economics.get_millennium_of_macroeconomic_data(series="Bank Rate (%, calendar year average)")
    average.index = [int(str(i)[:4]) for i in average.index]
    data["Average"] = average.iloc[:, 0]
    out = {}

    # 1. How often Bank Rate changed: per year, 1870 to July 1914, and every change of 1873
    counts = pd.Series(CHANGES_PER_YEAR)
    rate_1873 = pd.Series({pd.Timestamp(d): r / 100 for d, r in CHANGES_1873})
    rate_1873 = rate_1873.reindex(pd.date_range("1873-01-01", "1873-12-31")).ffill()
    rate_1873.index = rate_1873.index.strftime("%Y-%m-%d")
    out["bgs-changes"] = {
        "type": "tabs",
        "title": "Changes in Bank Rate",
        "subtitle": "Number of changes in each year, 1870 to 31 July 1914, and Bank Rate on each day of 1873, %",
        "note": [
            "Each change is a new rate announced by the Bank of England; 136 of the 309 changes from 1870 to 31 July 1914 were rises and 173 cuts. 1914 counts the changes up to 31 July. In 1895 the rate stayed at 2% all year.",
            "279 of the 309 changes were made on a Thursday. In the busiest weeks of 1873 the rate also changed on other days."
        ],
        "source": "Bank of England, changes in Bank Rate since 1694",
        "tabs": [
            tab(
                "Changes per year",
                line(
                    "Changes in Bank Rate in each year",
                    pd.DataFrame({"Changes": counts}),
                    {"Changes": "Changes"},
                    "number",
                    0,
                    area=True,
                    markers=markers(("1873", "Panic of 1873"), ("1890", "Baring crisis"), ("1907", "Panic of 1907")),
                ),
            ),
            tab(
                "Every change in 1873",
                line(
                    "Bank Rate on each day of 1873",
                    pd.DataFrame({"Rate": rate_1873}),
                    {"Rate": "Bank Rate"},
                    "percent",
                    markers=markers(("1873-05-09", "Vienna crash"), ("1873-09-18", "New York panic")),
                ),
            ),
        ],
    }

    # 2. Dollars per pound against the mint parity, 1879 to 1913
    pound = pd.DataFrame({"Pound": data[POUND].loc[1879:1913]})
    pound["Parity"] = PARITY
    out["bgs-pound"] = {
        **line(
            "US dollars per pound",
            pound,
            {"Pound": "Market rate, yearly average", "Parity": "Mint parity"},
            "ratio",
            4,
            markers=markers(("1890", "Baring crisis"), ("1907", "Panic of 1907")),
        ),
        "subtitle": "Yearly average, 1879 to 1913, against the mint parity of $4.8665",
        "note": [
            "The mint parity is the gold in a sovereign valued at the American price of gold. The chart starts in 1879, the year the United States again paid gold for its paper dollars; before that the dollar was a paper currency and its price in pounds swung far more.",
            "The rate could only move as far from parity as it cost to ship gold across the Atlantic. Yearly averages hide the days closest to those limits.",
        ],
        "source": BOE,
    }

    # 3. Bank Rate against the consol yield, 1870 to 1914, and Bank Rate to 2025
    # the rate in December of each year, which is the rate at the end of the year
    policy = economics.get_central_bank_policy_rate(countries=UK, period="monthly")[UK]
    policy = policy[[str(i).endswith("-12") for i in policy.index]]
    policy.index = [int(str(i)[:4]) for i in policy.index]
    long_run = pd.concat([data[BANK_RATE].loc[1870:2016], policy.loc[2017:2025]])
    out["bgs-consols"] = {
        "type": "tabs",
        "title": "Bank Rate and the consol yield",
        "subtitle": "%, yearly averages, 1870 to 1914, and Bank Rate at the end of each year, 1870 to 2025",
        "note": [
            "Consols were British government bonds without a repayment date. Their yield is the interest they paid divided by their market price. In the conversion of 1888 the 3% consols were swapped for a stock paying 2.75%, and 2.5% from 1903; for 1888 to 1903 the dataset uses a corrected yield.",
            "From one year to the next, the yearly average of Bank Rate moved by about 0.6 percentage points on average from 1870 to 1914, and the consol yield by less than 0.1.",
            "Bank Rate at the end of each year comes from the Bank of England's millennium dataset up to 2016 and from the policy rates of the Bank for International Settlements (December of each year) from 2017; from 1946 to 2016, where both have it, they are the same.",
        ],
        "source": f"{BOE}; Bank for International Settlements, central bank policy rates",
        "tabs": [
            tab(
                "1870 to 1914",
                line(
                    "Bank Rate and the consol yield, yearly averages",
                    data.loc[1870:1914, ["Average", CONSOLS]],
                    {"Average": "Bank Rate", CONSOLS: "Consol yield"},
                    "percent",
                ),
            ),
            tab(
                "Bank Rate, 1870 to 2025",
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

    # 4. Then and Now: Bank Rate and the consol yield under Bretton Woods, 1951 to 1967
    out["bgs-1957"] = {
        **line(
            "Bank Rate and the consol yield",
            data.loc[1951:1967, ["Average", CONSOLS]],
            {"Average": "Bank Rate", CONSOLS: "Consol yield"},
            "percent",
            markers=markers(("1957", "Bank Rate 7%"), ("1967", "Pound devalued")),
        ),
        "subtitle": "%, yearly averages, 1951 to 1967",
        "note": [
            "From 1949 to November 1967 the pound was fixed at $2.80. Bank Rate was raised to 7% in September 1957, July 1961, November 1964 and July 1966, and to 8% on the day of the devaluation in November 1967.",
            "The Bank of England changed Bank Rate 35 times from 1951 to 1967.",
        ],
        "source": f"{BOE}; Bank of England, changes in Bank Rate since 1694",
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
