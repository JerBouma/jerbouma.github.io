"""The charts of /articles/business-cycle-length.

Writes assets/data/article-charts/business-cycle-length.json and nothing else. Everything comes through the
Finance Toolkit:

- the NBER recession months, December 1854 to December 2025 (`Economics.get_recession_indicator`);
- real GDP and real GDP per person of nine economies from the Global Macro Database
  (`Economics.get_gross_domestic_product`, `Economics.get_real_gross_domestic_product_per_capita`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/business-cycle-length.py

A recession runs from the month after an NBER peak to the trough month, an expansion from the month after a trough
to the next peak (the NBER's own convention). Cycles are counted from trough to trough. "Before 1945" is the 22
expansions that began from December 1854 to June 1938, "after 1945" the 12 that began from October 1945.
"""

import json
import logging
import warnings
from pathlib import Path

import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "business-cycle-length"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
NBER = "National Bureau of Economic Research, US business cycle dates, data to 31 December 2025"
GMD = "Global Macro Database, real GDP and population, data to 31 December 2025"
COUNTRIES = ["United States", "United Kingdom", "Germany", "France", "Japan", "Italy", "Canada", "Sweden", "Australia"]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def cycles(recession):
    """The NBER cycles as rows: the trough before, the peak, the trough after, and their lengths in months."""
    months = recession.index
    peaks = [m - 1 for m in months[1:] if recession[m] == 1 and recession[m - 1] == 0]
    troughs = [months[0]] + [m for m in months[:-1] if recession[m] == 1 and recession[m + 1] == 0]
    rows = []
    for peak in peaks:
        before = [t for t in troughs if t < peak][-1]
        after = [t for t in troughs if t > peak][0]
        rows.append({"start": before, "peak": peak, "end": after, "expansion": (peak - before).n, "recession": (after - peak).n})
    data = pd.DataFrame(rows)
    data["postwar"] = data["start"] >= pd.Period("1945-10", "M")
    return data


def main():
    from financetoolkit import Economics

    economics = Economics(start_date="1850-01-01", end_date="2025-12-31")
    recession = economics.get_recession_indicator()[US].astype(int)
    recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")
    data = cycles(recession)
    pre, post = data[~data["postwar"]], data[data["postwar"]]
    charts = {}

    # 1. every cycle, expansion and recession months, labelled by the year of its peak
    labels = [str(p.year) for p in data["peak"]]
    charts["bcl-cycles"] = {
        "type": "bar",
        "stack": True,
        "title": "Length of each US business cycle",
        "subtitle": "months from one trough to the next, by the year of the cycle's peak, 1854 to 2020",
        "x": labels,
        "series": [
            {"name": "Expansion", "data": data["expansion"].tolist()},
            {"name": "Recession", "data": data["recession"].tolist()},
        ],
        "format": "number",
        "xname": "Year of the peak",
        "markers": [{"x": "1945", "label": "War ends"}],
        "source": NBER,
        "note": [
            f"Each bar is one cycle: the expansion from a trough to the next peak, then the recession down to the next trough. The NBER counts the first month of a recession as the month after the peak and the last as the trough month. The 34 full cycles ran from {data[['expansion', 'recession']].sum(axis=1).min()} to {data[['expansion', 'recession']].sum(axis=1).max()} months, {data[['expansion', 'recession']].sum(axis=1).mean():.0f} on average.",
            "The expansion that began after the trough of April 2020 had not ended in the dates published to the end of 2025, so it has no bar.",
        ],
    }

    # 2. share of the previous ten years in recession, yearly
    share = recession.rolling(120).mean()
    december = share[share.index.month == 12].dropna()
    charts["bcl-share"] = {
        "type": "line",
        "title": "Share of the previous ten years the US spent in recession",
        "subtitle": "share of the 120 months up to each December, 1864 to 2025",
        "x": [str(p.year) for p in december.index],
        "series": [{"name": "In recession", "data": [r(v) for v in december], "area": True}],
        "format": "percent",
        "markers": [{"x": "1945", "label": "War ends"}],
        "source": NBER,
        "note": [
            f"From December 1854 to the end of 1945 the US was in recession in {r(recession.loc['1854-12':'1945-12'].mean(), 3):.0%} of months, and from 1946 to 2025 in {r(recession.loc['1946-01':'2025-12'].mean(), 3):.0%}.",
        ],
    }

    # 3. did old expansions end sooner? The chance of ending within the next year, and the share still running
    ongoing = (pd.Period("2025-12", "M") - data["end"].iloc[-1]).n  # the expansion from April 2020, not ended in the data
    bands = [("Under 1 year", 0, 1), ("1 to 2 years", 1, 2), ("2 to 3 years", 2, 3), ("3 years or more", 3, 99)]
    hazard = {}
    for name, group, extra in [("Before 1945", pre, []), ("After 1945", post, [ongoing])]:
        lengths = group["expansion"].tolist()
        values = []
        for _, low, high in bands:
            alive = ended = 0
            for k in range(low, high):
                alive += sum(1 for n in lengths if n >= 12 * k)
                ended += sum(1 for n in lengths if 12 * k <= n < 12 * (k + 1))
                # the expansion still running counts for every year it fully lived through
                alive += sum(1 for n in extra if n >= 12 * (k + 1))
            values.append(r(ended / alive, 3))
        hazard[name] = values
    years = list(range(0, 12))
    still = {name: [r((group["expansion"] >= 12 * k).mean(), 3) for k in years] for name, group in [("Before 1945", pre), ("After 1945", post)]}
    charts["bcl-age"] = {
        "type": "tabs",
        "title": "Did old US expansions end sooner?",
        "source": NBER,
        "tabs": [
            {
                "type": "bar",
                "label": "Chance of ending within a year",
                "title": "Chance that a US expansion ended within the next year, by its age",
                "subtitle": "share of the expansions of each age that ended within the following twelve months, 1854 to 2025",
                "x": [b[0] for b in bands],
                "series": [{"name": name, "data": hazard[name]} for name in hazard],
                "format": "percent",
                "source": NBER,
                "note": [
                    "For each year of age, the expansions that had lasted at least that long, and the share of them that ended within the next twelve months; an expansion counts once for every year of a band it lived through. The expansion that began after the trough of April 2020 counts as not ended for the five full years it had lasted by December 2025.",
                    f"Before 1945 only one expansion, from 1938 to 1945, lasted longer than five years. Rudebusch (2016) tested whether the chance of ending rose with age: before the Second World War it did, and after it a flat line could not be ruled out. After 1945 the chance was 28% for expansions of three to five years and 24% for those older than five years.",
                ],
            },
            {
                "type": "line",
                "label": "Still running",
                "title": "Share of US expansions still running after each year",
                "subtitle": "share of the ended expansions that lasted at least each number of years, 1854 to 2020",
                "x": [str(k) for k in years],
                "xname": "Years since the trough",
                "series": [{"name": name, "data": still[name]} for name in still],
                "format": "percent",
                "source": NBER,
                "note": [
                    f"Only expansions that had ended by 2025 are counted. The one that began after the trough of April 2020 had lasted {ongoing} months by December 2025.",
                ],
            },
        ],
    }
    # the Notes button reads the chart's own note, so the notes of both tabs go there
    charts["bcl-age"]["note"] = charts["bcl-age"]["tabs"][0]["note"] + charts["bcl-age"]["tabs"][1]["note"]

    # 4. another measure and other countries: years in which real GDP fell
    total = economics.get_gross_domestic_product(countries=COUNTRIES, inflation_adjusted=True)
    person = economics.get_real_gross_domestic_product_per_capita(countries=COUNTRIES)
    falls = {}
    for label, frame in [("total", total), ("person", person)]:
        frame.index = frame.index.astype(str).astype(int)
        growth = frame.astype(float).pct_change()
        falls[label] = (
            [(growth[c].loc[1871:1913].dropna() < 0).mean() for c in COUNTRIES],
            [(growth[c].loc[1950:2025].dropna() < 0).mean() for c in COUNTRIES],
        )

    # NBER years with six or more recession months, and whether US real GDP fell in them
    yearly = recession.groupby(recession.index.year).sum()
    us = total[US].astype(float).pct_change()
    check = {}
    for start, end in [(1855, 1913), (1950, 2025)]:
        heavy = [y for y in yearly.index if start <= y <= end and yearly[y] >= 6]
        check[(start, end)] = (len(heavy), sum(1 for y in heavy if us.get(y, 0) < 0))

    def gdp_tab(label, key, name):
        before, after = falls[key]
        return {
            "type": "bar",
            "label": label,
            "title": f"Share of years in which {name} fell",
            "subtitle": f"share of years with lower {name} than the year before, 1871 to 1913 and 1950 to 2025",
            "x": COUNTRIES,
            "series": [
                {"name": "1871 to 1913", "data": [r(v, 3) for v in before]},
                {"name": "1950 to 2025", "data": [r(v, 3) for v in after]},
            ],
            "format": "percent",
            "source": GMD,
        }

    tab_total = gdp_tab("Real GDP", "total", "real GDP")
    tab_person = gdp_tab("Real GDP per person", "person", "real GDP per person")
    tb, ta = falls["total"]
    pb, pa = falls["person"]
    tab_total["note"] = [
        f"Averaged over the nine economies, real GDP fell in {sum(tb) / 9:.0%} of the years from 1871 to 1913 and in {sum(ta) / 9:.0%} of the years from 1950 to 2025; real GDP per person in {sum(pb) / 9:.0%} and {sum(pa) / 9:.0%}. The world wars and the years between them are left out.",
        f"From 1855 to 1913 the NBER dates put the US in recession for six months or more in {check[(1855, 1913)][0]} years, and US real GDP fell in {check[(1855, 1913)][1]} of them. From 1950 to 2025 it was {check[(1950, 2025)][1]} of {check[(1950, 2025)][0]}.",
        "Yearly data before 1914 are reconstructions from farm output, industry and trade. The Netherlands is left out because its series in the database falls by a third from 1871 to 1913, which does not fit the history of the country.",
    ]
    charts["bcl-gdp"] = {"type": "tabs", "title": "Share of years in which output fell", "source": GMD, "note": tab_total["note"], "tabs": [tab_total, tab_person]}

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")

    print(data.assign(cycle=data["expansion"] + data["recession"]).groupby("postwar")[["expansion", "recession", "cycle"]].agg(["mean", "median", "min", "max", "count"]).round(1).T)
    print("hazard", hazard)
    print("still", still)
    print("gdp", {k: [[round(x, 3) for x in v[0]], [round(x, 3) for x in v[1]], round(sum(v[0]) / 9, 3), round(sum(v[1]) / 9, 3)] for k, v in falls.items()})
    print("check", check, "ongoing", ongoing)
    print("all cycles", (data["expansion"] + data["recession"]).describe().round(1).to_dict(), data["expansion"].mean(), data["recession"].mean())


if __name__ == "__main__":
    main()
