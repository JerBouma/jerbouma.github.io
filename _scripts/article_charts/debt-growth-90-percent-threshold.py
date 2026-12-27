"""The charts of /articles/debt-growth-90-percent-threshold.

Writes assets/data/article-charts/debt-growth-90-percent-threshold.json and nothing else. Everything comes
through the Finance Toolkit's Economics class: the Global Macro Database's general government debt as a share
of GDP and real GDP (and real GDP per person for the check) of the 20 advanced economies Reinhart and Rogoff
studied in 2010, from 1800 to 2025.

Growth in a year is the change in real GDP from the year before. A year is sorted by the debt ratio of that
same year, as Reinhart and Rogoff did. Medians are taken over all country-years in a group. Growth against
the same year is a country's growth minus the median growth of the 20 countries in that year, which takes out
what all of them had in common (the post-war boom, the oil shocks, 2009, 2020).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/debt-growth-90-percent-threshold.py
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

SLUG = "debt-growth-90-percent-threshold"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen), government debt to GDP and real GDP; data to 31 December 2025"
COUNTRIES = [
    "Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Ireland",
    "Italy", "Japan", "Netherlands", "New Zealand", "Norway", "Portugal", "Spain", "Sweden", "United Kingdom",
    "United States",
]
BUCKETS = [-1, 0.3, 0.6, 0.9, 100]
BUCKET_NAMES = ["Below 30%", "30% to 60%", "60% to 90%", "Above 90%"]
BINS = [-1, 0.3] + [x / 100 for x in range(40, 160, 10)] + [100]
BIN_NAMES = ["Below 30%"] + [f"{x}-{x + 10}%" for x in range(30, 150, 10)] + ["Above 150%"]
MISSING_2025 = "Debt for 2025 is missing for Australia, Canada, Japan and Norway; their last year is 2024."


def load():
    economics = Economics(start_date="1800-01-01", end_date="2025-12-31")
    debt = economics.get_government_debt_to_gdp_ratio(countries=COUNTRIES, rounding=30)
    output = economics.get_gross_domestic_product(countries=COUNTRIES, inflation_adjusted=True, rounding=30)
    per_person = economics.get_real_gross_domestic_product_per_capita(countries=COUNTRIES, rounding=30)
    for frame in (debt, output, per_person):
        frame.index = frame.index.astype(str).str[:4].astype(int)
    growth = output[COUNTRIES].pct_change(fill_method=None)
    growth_pp = per_person[COUNTRIES].pct_change(fill_method=None)
    return debt[COUNTRIES], growth, growth_pp


def panel(debt, growth):
    relative = growth.sub(growth.median(axis=1), axis=0)
    data = pd.DataFrame({"debt": debt.stack(), "growth": growth.stack(), "relative": relative.stack()}).dropna()
    data.index.names = ["year", "country"]
    return data


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def by_bucket(data, column="growth", edges=BUCKETS):
    return data.groupby(pd.cut(data["debt"], edges), observed=False)[column].median()


def main():
    debt, growth, growth_pp = load()
    data = panel(debt, growth)
    charts = {}

    # 1. median growth by debt bucket
    tabs = []
    for first, last, label in [(1946, 2009, "1946 to 2009"), (1946, 2025, "1946 to 2025"), (1800, 2025, "1800 to 2025")]:
        part = data.loc[first:last]
        medians = by_bucket(part)
        tabs.append({
            "label": label, "type": "bar", "title": "Real GDP growth by government debt to GDP",
            "subtitle": f"Median growth a year over all country-years in each debt group, 20 advanced economies, {label}",
            "x": BUCKET_NAMES, "xname": "Government debt in the same year", "format": "percent",
            "series": [{"name": "Median growth", "data": [r(v) for v in medians]}],
        })
    charts["dgt-buckets"] = {
        "type": "tabs", "title": "Real GDP growth by government debt to GDP", "tabs": tabs, "source": SOURCE,
        "note": [
            "The 20 advanced economies of Reinhart and Rogoff (2010). Each country-year is sorted by its general government debt as a share of GDP in that year; growth is the change in real GDP from the year before. Medians, because a few post-war rebound years (the Netherlands and Belgium in 1946) pull the averages up.",
            "Years before 1946 cover fewer countries: 3 in 1801, 19 from 1880, all 20 from 1914. " + MISSING_2025,
        ],
    }

    # 2. finer bins, raw and against the same year
    part = data.loc[1946:2025]
    groups = pd.cut(part["debt"], BINS)
    counts = part.groupby(groups, observed=False).size()
    raw = part.groupby(groups, observed=False)["growth"].median()
    rel = part.groupby(groups, observed=False)["relative"].median()
    bin_tabs = [
        {"label": "Growth", "type": "bar", "title": "Real GDP growth by government debt to GDP",
         "subtitle": "Median growth a year by debt in steps of 10 points of GDP, 20 advanced economies, 1946 to 2025",
         "x": BIN_NAMES, "xname": "Government debt in the same year", "format": "percent",
         "series": [{"name": "Median growth", "data": [r(v) for v in raw]}], "markers": [{"x": "90-100%", "label": "90%"}]},
        {"label": "Against the same year", "type": "bar", "title": "Real GDP growth against the same year, by government debt to GDP",
         "subtitle": "Median of growth minus the median growth of the 20 countries in the same year, percentage points, 1946 to 2025",
         "x": BIN_NAMES, "xname": "Government debt in the same year", "format": "percent",
         "series": [{"name": "Growth against the same year", "data": [r(v) for v in rel]}], "markers": [{"x": "90-100%", "label": "90%"}]},
    ]
    charts["dgt-bins"] = {
        "type": "tabs", "title": "Real GDP growth by government debt to GDP", "tabs": bin_tabs, "source": SOURCE,
        "note": [
            "Country-years per group, from low to high debt: " + ", ".join(str(int(c)) for c in counts) + ". The 83 country-years above 130% come mostly from four countries: Japan, Greece, Italy and the United Kingdom in the years after the Second World War.",
            "Against the same year: each country's growth minus the median growth of the 20 countries in that year, which takes out what the countries had in common, such as the post-war boom or the recessions of 1975, 2009 and 2020.",
        ],
    }

    # 3. growth around the year debt rose above 90%, since 1950
    events = []
    for country in COUNTRIES:
        series = debt[country]
        for year in range(1950, 2021):
            if series.get(year, np.nan) > 0.9 and all(series.get(year - k, np.nan) <= 0.9 for k in range(1, 6)):
                events.append((country, year))
    window = list(range(-5, 6))
    paths = pd.DataFrame({f"{c} {y}": [growth[c].get(y + k, np.nan) for k in window] for c, y in events}, index=window)
    charts["dgt-cross"] = {
        "type": "line", "title": "Real GDP growth around the year debt rose above 90% of GDP",
        "subtitle": f"Median growth a year of the {len(events)} times since 1950 that debt rose above 90% after five years below it, 20 advanced economies",
        "x": [str(k) for k in window], "xname": "Years from the year debt rose above 90% of GDP", "format": "percent",
        "series": [{"name": "Median growth", "data": [r(v) for v in paths.median(axis=1)]}],
        "markers": [{"x": "0", "label": "Debt above 90%"}], "source": SOURCE,
        "note": [
            "The episodes: " + ", ".join(f"{c} {y}" for c, y in events) + ". Debt had been at or below 90% of GDP in each of the five years before.",
            "Before 1950 most crossings came in wars and are left out. A fall in GDP raises the debt ratio by itself, so the year of the crossing is often a weak year.",
        ],
    }

    # 4. gap between the countries above and below 90% within each year
    years, gaps = [], []
    for year in range(1946, 2026):
        if year not in data.index.get_level_values("year"):
            continue
        rows = data.loc[year]
        high, low = rows[rows["debt"] > 0.9]["growth"], rows[rows["debt"] <= 0.9]["growth"]
        years.append(str(year))
        gaps.append(r(high.median() - low.median()) if len(high) and len(low) else None)
    gap = pd.Series(gaps, index=years, dtype=float)
    charts["dgt-gap"] = {
        "type": "bar", "title": "Growth gap between high-debt and other advanced economies",
        "subtitle": "Median growth of countries with debt above 90% of GDP minus that of the others in the same year, percentage points, 1946 to 2025",
        "x": years, "format": "percent", "series": [{"name": "Gap", "data": gaps}],
        "markers": [{"x": "2010", "label": "Reinhart and Rogoff"}], "source": SOURCE,
        "note": [
            f"No bar in years without a country above 90%. The median gap was {abs(gap.loc['1946':'2009'].median()) * 100:.1f} points from 1946 to 2009 and {abs(gap.loc['2010':].median()) * 100:.1f} points from 2010 to 2025. " + MISSING_2025,
        ],
    }

    # 5. which countries make up the years above 90%
    high = data.loc[1946:2025]
    high = high[high["debt"] > 0.9].groupby(level="country").size().sort_values(ascending=False)
    charts["dgt-countries"] = {
        "type": "hbar", "title": "Years with government debt above 90% of GDP, by country",
        "subtitle": "Number of years from 1946 to 2025 with general government debt above 90% of GDP, 20 advanced economies",
        "x": high.index.tolist(), "series": [{"name": "Years above 90%", "data": [int(v) for v in high]}], "source": SOURCE,
        "note": [f"{len(high)} of the 20 countries had at least one such year. Austria, Denmark, Finland, Germany, Norway and Sweden had none, Australia only 1946." if "Australia" in high.index else f"{len(high)} of the 20 countries had at least one such year."],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")

    # numbers for the text, not written to the file
    pp = panel(debt, growth_pp)
    print("per person by bucket 1946-2025", by_bucket(pp.loc[1946:2025]).round(4).tolist())
    print("per person by bucket 1946-2009", by_bucket(pp.loc[1946:2009]).round(4).tolist())
    for first, last in [(1946, 2009), (1946, 2025), (1800, 2025), (2010, 2025)]:
        part = data.loc[first:last]
        print(first, last, "median", by_bucket(part).round(4).tolist(), "relative", by_bucket(part, "relative").round(4).tolist(),
              "counts", part.groupby(pd.cut(part["debt"], BUCKETS), observed=False).size().tolist())
    above = data.loc[1946:2009]
    above = above[above["debt"] > 0.9]
    print("mean above 90 1946-2009", round(above["growth"].mean(), 4), "without 1946 NL and BE",
          round(above.drop([(1946, "Netherlands"), (1946, "Belgium")])["growth"].mean(), 4), "n", len(above))
    print("crossings", len(events), paths.loc[-5:-1].stack().groupby(level=1).mean().median().round(4),
          paths.loc[0].median().round(4), paths.loc[1:5].stack().groupby(level=1).mean().median().round(4))
    print("countries above 90", high.to_dict())


if __name__ == "__main__":
    main()
