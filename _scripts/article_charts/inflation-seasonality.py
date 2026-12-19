"""The charts of /articles/inflation-seasonality.

Writes assets/data/article-charts/inflation-seasonality.json and nothing else.

Monthly consumer prices, January 1989 to December 2025 (`Economics.get_consumer_price_index`): the US CPI-U of
the Bureau of Labor Statistics, not seasonally adjusted (all items, core and the energy, goods and services
components), the euro area HICP of Eurostat (from 1996) and the UK CPI of the Office for National Statistics.
The seasonally adjusted US CPI-U comes from `Economics.get_inflation_rate(horizon=1)`, the annualized one-month
change, turned back into a one-month change.

- Seasonal profile: the average one-month percentage change of each calendar month, 1990 to 2025.
- Whether the months differ by more than chance: a one-way analysis of variance of the one-month changes by
  calendar month; for January against the other months a Welch t-test.
- October 2025 was not published (the lapse in US federal appropriations), so the US changes of October and
  November 2025 are missing.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/inflation-seasonality.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Economics  # noqa: E402

SLUG = "inflation-seasonality"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
BLS = "U.S. Bureau of Labor Statistics, CPI-U; data to 31 December 2025"
EUROPE = "U.S. Bureau of Labor Statistics (CPI-U), Eurostat (HICP) and Office for National Statistics (CPI); data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def monthly(frame):
    frame = frame.copy()
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame.astype(float)


def load():
    economics = Economics(start_date="1989-01-01", end_date="2025-12-31", fred_api_key=os.environ.get("FRED_API_KEY"))
    countries = economics.get_consumer_price_index(countries=["United States", "Euro Area", "United Kingdom"], period="monthly")
    parts = {
        measure: economics.get_consumer_price_index(countries="United States", period="monthly", measure=measure).iloc[:, 0]
        for measure in ["core", "energy", "goods", "services"]
    }
    adjusted = {
        measure: economics.get_inflation_rate(countries="United States", measure=measure, horizon=1).iloc[:, 0]
        for measure in ["all", "core"]
    }
    return monthly(countries), monthly(pd.DataFrame(parts)), monthly(pd.DataFrame(adjusted))


def economics_goods():
    economics = Economics(start_date="1999-01-01", end_date="2025-12-31")
    return economics.get_consumer_price_index(countries="Euro Area", period="monthly", measure="goods")


def changes(index, start="1990", end="2025"):
    return index.pct_change(fill_method=None).loc[start:end].dropna()


def profile(change):
    return change.groupby(change.index.month).mean()


def anova(change):
    return stats.f_oneway(*[g.to_numpy() for _, g in change.groupby(change.index.month)]).pvalue


def january_test(change):
    january = change[change.index.month == 1]
    other = change[change.index.month != 1]
    test = stats.ttest_ind(january, other, equal_var=False)
    return january.mean(), other.mean(), test.statistic, test.pvalue


def rounded(values, digits=5):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def bar(label, series, average=None):
    chart = {"label": label, "type": "bar", "format": "percent", "x": MONTHS, "series": series}
    if average is not None:
        chart["series"] = series + [{"name": "Average month", "reference": True, "data": [round(float(average), 5)] * 12}]
    return chart


def main():
    countries, parts, adjusted_rate = load()
    us_all = changes(countries["United States"])
    us_core = changes(parts["core"])
    charts = {}
    log = {}

    # 1. the raw US calendar: all items and core
    charts["ise-us"] = {
        "type": "tabs",
        "title": "US consumer prices by calendar month",
        "subtitle": "Average one-month change in each calendar month, not seasonally adjusted, 1990 to 2025",
        "source": BLS,
        "note": [
            "The CPI for all urban consumers (CPI-U) as published, before seasonal adjustment; core leaves out food and energy. The dashed line is the average of all months. October 2025 was not published because of the lapse in US federal appropriations, so October and November have 35 years instead of 36.",
            f"From one month to the next all items moved by about {us_all.std() * 100:.1f}% in a typical month. Tested on the one-month changes, the differences between calendar months are far too large to be chance (analysis of variance, p below 0.0001 for all items and for core).",
        ],
        "tabs": [
            bar("All items", [{"name": "All items", "data": rounded(profile(us_all))}], us_all.mean()),
            bar("Core", [{"name": "Core (less food and energy)", "data": rounded(profile(us_core))}], us_core.mean()),
        ],
    }
    log["us"] = {"all": profile(us_all).round(4).to_dict(), "all_avg": us_all.mean(), "core": profile(us_core).round(4).to_dict(), "core_avg": us_core.mean(), "p_all": anova(us_all), "p_core": anova(us_core), "sd": us_all.std()}

    # 2. the components
    tabs = []
    for measure, label in [("energy", "Energy"), ("goods", "Goods"), ("services", "Services")]:
        change = changes(parts[measure])
        tabs.append(bar(label, [{"name": label, "data": rounded(profile(change))}], change.mean()))
        log[measure] = {"profile": profile(change).round(4).to_dict(), "avg": change.mean(), "p": anova(change)}
    charts["ise-parts"] = {
        "type": "tabs",
        "title": "US consumer prices by calendar month, by part of the basket",
        "subtitle": "Average one-month change in each calendar month, not seasonally adjusted, 1990 to 2025",
        "source": BLS,
        "note": [
            "Energy is household energy and motor fuel, goods are all commodities including food and energy, and services include shelter, medical care and transport services. The dashed line is the average of all months.",
            "Energy is a small part of the basket, but its seasonal swings of about 2% a month are large enough to set the shape of the all-items calendar in the spring and the autumn.",
        ],
        "tabs": tabs,
    }

    # 3. Europe and the UK against the US
    euro = changes(countries["Euro Area"], "1996")
    uk = changes(countries["United Kingdom"])
    charts["ise-europe"] = {
        "type": "bar",
        "title": "Consumer prices by calendar month in the US, the euro area and the UK",
        "subtitle": "Average one-month change in each calendar month, not seasonally adjusted; US and UK 1990 to 2025, euro area 1996 to 2025",
        "source": EUROPE,
        "format": "percent",
        "x": MONTHS,
        "series": [
            {"name": "United States", "data": rounded(profile(us_all))},
            {"name": "Euro area", "data": rounded(profile(euro))},
            {"name": "United Kingdom", "data": rounded(profile(uk))},
        ],
        "markers": [{"x": "Jan", "label": "Winter sales"}, {"x": "Jul", "label": "Summer sales"}],
        "note": [
            "The euro area is Eurostat's harmonised index of consumer prices (HICP), from January 1996; the UK is the ONS consumer prices index (CPI). Neither is seasonally adjusted.",
            "The calendar months differ by far more than chance in all three (analysis of variance, p below 0.0001).",
        ],
    }
    euro_goods_index = monthly(economics_goods())
    euro_goods = changes(euro_goods_index.iloc[:, 0], "2000")
    charts["ise-europe"]["note"].append(
        f"Goods prices in the euro area, where the sales count, fell {-profile(euro_goods)[1] * 100:.1f}% in the average January and {-profile(euro_goods)[7] * 100:.1f}% in the average July, 2000 to 2025."
    )
    log["euro_goods"] = profile(euro_goods).round(4).to_dict()
    log["europe"] = {"euro": profile(euro).round(4).to_dict(), "euro_avg": euro.mean(), "uk": profile(uk).round(4).to_dict(), "uk_avg": uk.mean(), "p_euro": anova(euro), "p_uk": anova(uk)}

    # 4. after seasonal adjustment
    adjusted = ((1 + adjusted_rate) ** (1 / 12) - 1).loc["1990":"2025"].dropna()
    sa_all, sa_core = adjusted["all"], adjusted["core"]
    halves = {}
    for name, (start, end) in {"1990 to 2007": ("1990", "2007"), "2008 to 2025": ("2008", "2025")}.items():
        halves[name] = january_test(sa_core.loc[start:end])
    full = {"all": january_test(sa_all), "core": january_test(sa_core)}
    log["sa"] = {"all": profile(sa_all).round(4).to_dict(), "core": profile(sa_core).round(4).to_dict(), "full": full, "halves": halves, "p_all": anova(sa_all), "p_core": anova(sa_core)}
    charts["ise-sa"] = {
        "type": "tabs",
        "title": "US consumer prices by calendar month after seasonal adjustment",
        "subtitle": "Average one-month change, seasonally adjusted, 1990 to 2025; and split into 1990 to 2007 and 2008 to 2025",
        "source": BLS,
        "note": [
            "The seasonally adjusted CPI-U as revised, with the seasonal factors the BLS re-estimated in February 2026. The BLS re-estimates its factors every year, which can revise five years of adjusted figures, so the numbers that were first published differ from these.",
            f"Core January against the other months, 1990 to 2025: {full['core'][0] * 100:.2f}% against {full['core'][1] * 100:.2f}% (Welch t-test, t = {full['core'][2]:.2f}); 1990 to 2007 t = {halves['1990 to 2007'][2]:.2f}, 2008 to 2025 t = {halves['2008 to 2025'][2]:.2f}. For all items t = {full['all'][2]:.2f}. Across the twelve months, analysis of variance p = {log['sa']['p_all']:.2f} for all items and {log['sa']['p_core']:.2f} for core.",
        ],
        "tabs": [
            {
                "label": "By month",
                "type": "bar",
                "format": "percent",
                "x": MONTHS,
                "series": [
                    {"name": "All items", "data": rounded(profile(sa_all))},
                    {"name": "Core (less food and energy)", "data": rounded(profile(sa_core))},
                ],
            },
            {
                "label": "Core, January against the rest",
                "type": "bar",
                "format": "percent",
                "x": list(halves),
                "series": [
                    {"name": "January", "data": rounded([v[0] for v in halves.values()])},
                    {"name": "Other months", "data": rounded([v[1] for v in halves.values()])},
                ],
            },
        ],
    }

    # 5. January year by year: the adjusted core change in January against the average of that year's other months
    years = range(1990, 2026)
    gap = []
    for year in years:
        y = sa_core.loc[str(year)]
        gap.append(y[y.index.month == 1].mean() - y[y.index.month != 1].mean())
    gap = pd.Series(gap, index=list(years))
    log["gap"] = {"positive": int((gap > 0).sum()), "n": len(gap), "recent": gap.loc[2021:].round(4).to_dict(), "max": gap.idxmax(), "min": gap.idxmin()}
    charts["ise-jan"] = {
        "type": "bar",
        "title": "January against the rest of the year, US core prices",
        "subtitle": "Seasonally adjusted one-month change of core prices in January minus the average of the year's other months, percentage points, 1990 to 2025",
        "source": BLS,
        "format": "percent",
        "x": [str(y) for y in years],
        "series": [{"name": "January minus other months", "data": rounded(gap)}],
        "note": [
            f"January came out above the year's other months in {log['gap']['positive']} of the {len(gap)} years. 2025 has ten other months, as October and November 2025 are missing.",
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(log, indent=1, default=str))


if __name__ == "__main__":
    main()
