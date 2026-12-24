"""The charts of /articles/hungry-forties.

Writes assets/data/article-charts/hungry-forties.json and nothing else.
Every series comes from the Finance Toolkit's Economics module (the Bank of England's
millennium of macroeconomic data, and the Office for National Statistics' unemployment
rate after 2016), so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hungry-forties.py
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

SLUG = "hungry-forties"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data for the UK (v3.1)"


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


def by_year(frame):
    frame = frame.copy()
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame


def charts() -> dict:
    economics = Economics(start_date="1086-01-01", end_date="2025-12-31")
    out = {}

    data = by_year(
        economics.get_millennium_of_macroeconomic_data(
            series=["Unemployment rate", "Consumer price index", "Earnings per head", "Real consumption wages"]
        )
    )
    monthly = economics.get_unemployment_rate(countries=["United Kingdom"], period="monthly")["United Kingdom"]
    recent = monthly.groupby(monthly.index.year).mean()

    # 1. Unemployment, 1830 to 1860 and 1760 to 2025 (the Bank of England to 2016, the ONS from 2017)
    unemployment = data["Unemployment rate"].dropna()
    long_run = pd.concat([unemployment.loc[1760:2016], recent.loc[2017:2025]])
    out["hf-unemployment"] = {
        "type": "tabs",
        "title": "Unemployment rate in the United Kingdom",
        "subtitle": "Share of the labour force out of work, yearly, 1830 to 1860 and 1760 to 2025",
        "note": [
            "Before 1855 the rate is a reconstruction by economic historians, not a count of the unemployed, so the level of a single year is rough. The rise from 1839 to 1842 is the clearest movement in it.",
            "From 1760 to 2016 the series is the Bank of England's. From 2017 it is the Office for National Statistics' labour force survey rate, averaged over the twelve months of each year, which matches the Bank of England's within 0.1 percentage points in every year from 2005 to 2016.",
        ],
        "source": f"{BOE}; Office for National Statistics",
        "tabs": [
            tab(
                "1830 to 1860",
                line(
                    "Unemployment rate in the United Kingdom",
                    pd.DataFrame({"Rate": unemployment.loc[1830:1860]}),
                    {"Rate": "Unemployment rate"},
                    "percent",
                    markers=markers(("1842", "Strikes of 1842"), ("1847", "Crisis of 1847")),
                ),
            ),
            tab(
                "1760 to 2025",
                line(
                    "Unemployment rate in the United Kingdom",
                    pd.DataFrame({"Rate": long_run}),
                    {"Rate": "Unemployment rate"},
                    "percent",
                    markers=markers(("1842", "1842"), ("1932", "1932")),
                ),
            ),
        ],
    }

    # 2. Consumer prices and pay, 1835 to 1855, 1840 = 100
    prices = data["Consumer price index"]
    pay = data["Earnings per head"]
    frame = pd.DataFrame({"Prices": prices / prices.loc[1840] * 100, "Pay": pay / pay.loc[1840] * 100}).loc[1835:1855]
    out["hf-prices"] = {
        **line(
            "Consumer prices and average pay in Britain",
            frame,
            {"Prices": "Consumer prices", "Pay": "Average pay"},
            "number",
            1,
            markers=markers(("1842", "Peel's budget"), ("1846", "Corn Laws repealed")),
        ),
        "subtitle": "Yearly, 1835 to 1855, 1840 = 100",
        "note": [
            "Consumer prices follow a household basket in which bread, flour and other food weigh most. Average pay is the earnings per head of people in work.",
            "Both are yearly averages, so the high of grain prices in 1847 and their fall after that year's harvest are spread over the year.",
        ],
        "source": BOE,
    }

    # 3. The real consumption wage, 1835 to 1855, 1840 = 100
    real = data["Real consumption wages"]
    out["hf-real-wage"] = {
        **line(
            "Real wage in Britain",
            pd.DataFrame({"Real": (real / real.loc[1840] * 100).loc[1835:1855]}),
            {"Real": "Real wage"},
            "number",
            1,
        ),
        "subtitle": "Average pay divided by consumer prices, yearly, 1835 to 1855, 1840 = 100",
        "note": [
            "The real wage is what the pay of someone in work buys: average earnings divided by the consumer price index. It says nothing about the people without work, which is why it rose in the years when unemployment was highest.",
        ],
        "source": BOE,
    }

    # 4. Then and now: the slump of 1839 to 1842 next to that of 1929 to 1932
    def window(series, start):
        part = series.loc[start : start + 9]
        part.index = range(len(part))
        return part

    years = [f"Year {i}" for i in range(10)]
    real_1839 = window(real / real.loc[1839] * 100, 1839)
    real_1929 = window(real / real.loc[1929] * 100, 1929)
    unemp_1839 = window(unemployment, 1839)
    unemp_1929 = window(unemployment, 1929)
    real_frame = pd.DataFrame({"a": real_1839.values, "b": real_1929.values}, index=years)
    unemp_frame = pd.DataFrame({"a": unemp_1839.values, "b": unemp_1929.values}, index=years)
    names = {"a": "From 1839", "b": "From 1929"}
    out["hf-thirties"] = {
        "type": "tabs",
        "title": "Unemployment and the real wage in two slumps",
        "subtitle": "By years from 1839 and from 1929 (year 0), yearly, ten years each; real wage with year 0 = 100",
        "note": [
            "Year 0 is the last year before each slump: 1839, before unemployment rose to its high of 1842, and 1929, before the high of 1932. Year 9 is 1848 and 1938.",
            "The real wage is average pay divided by consumer prices, the same measure for both periods.",
        ],
        "source": BOE,
        "tabs": [
            tab("Unemployment", line("Unemployment rate in two slumps", unemp_frame, names, "percent", xname="Years from the start")),
            tab("Real wage", line("Real wage in two slumps", real_frame, names, "number", 1, xname="Years from the start")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
