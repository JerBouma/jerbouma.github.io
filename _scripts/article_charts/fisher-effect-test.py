"""The charts of /articles/fisher-effect-test.

Writes assets/data/article-charts/fisher-effect-test.json and nothing else:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fisher-effect-test.py

The yearly short-term interest rate (Economics.get_short_term_interest_rate, yearly, Global Macro Database) and the
yearly inflation rate (Economics.get_inflation_rate, yearly, Global Macro Database) of 18 advanced economies, 1950 to
2025, and of the United States from 1870. The pass-through over a horizon of k years is the slope of a regression of
the change in the k-year average rate on the change in the k-year average inflation rate (overlapping windows, yearly
steps): 1 is Fisher's one for one, 0 is no link at all.
"""

import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics

warnings.filterwarnings("ignore")

SLUG = "fisher-effect-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
GMDB = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), data to 31 December 2025"
COUNTRIES = [
    "Australia", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Ireland", "Italy",
    "Japan", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
HORIZONS = [1, 2, 3, 5, 10, 15]


def r(value, digits=5):
    return None if value is None or pd.isna(value) else round(float(value), digits)


def years(frame):
    frame = frame.astype(float)
    frame.index = [int(str(x)) for x in frame.index]
    return frame


def pass_through(rate, inflation, horizon, start=1950, end=2025):
    data = pd.DataFrame({"rate": rate, "inflation": inflation}).loc[start:end].dropna()
    averages = data.rolling(horizon).mean()
    changes = (averages - averages.shift(horizon)).dropna()
    model = sm.OLS(changes["rate"], sm.add_constant(changes["inflation"])).fit(
        cov_type="HAC", cov_kwds={"maxlags": max(horizon, 1)}
    )
    return model.params["inflation"], model.tvalues["inflation"], len(changes)


def main():
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    rates = years(economics.get_short_term_interest_rate(COUNTRIES, period="yearly", rounding=None))
    inflation = years(economics.get_inflation_rate(COUNTRIES, period="yearly", rounding=None))
    us = "United States"
    charts = {}

    # 1. the US rate and inflation, 1950 to 2025
    span = list(range(1950, 2026))
    rate_us, inflation_us = rates[us].reindex(span), inflation[us].reindex(span)
    real_us = rate_us - inflation_us
    markers = [{"x": "1974", "label": "Oil shock"}, {"x": "1981", "label": "Volcker"}, {"x": "2022", "label": "Post-pandemic"}]
    charts["fet-us"] = {
        "type": "tabs",
        "title": "US short-term interest rate and inflation",
        "subtitle": "Yearly average three-month rate and consumer price inflation, 1950 to 2025",
        "source": GMDB,
        "note": [
            "The short-term rate is the yearly average of the three-month US Treasury bill rate in the Global Macro "
            "Database. Inflation is the change in the consumer price index over the calendar year.",
            "The rate minus inflation is the real rate after the fact: what a three-month bill paid above the "
            "inflation that came. Fisher's idea is about the inflation lenders expected, which is not measured here.",
        ],
        "tabs": [
            {
                "label": "Rate and inflation",
                "type": "line",
                "format": "percent",
                "x": [str(y) for y in span],
                "markers": markers,
                "series": [
                    {"name": "Three-month rate", "data": [r(v) for v in rate_us]},
                    {"name": "Inflation", "data": [r(v) for v in inflation_us]},
                ],
            },
            {
                "label": "Rate minus inflation",
                "type": "bar",
                "format": "percent",
                "x": [str(y) for y in span],
                "markers": markers,
                "series": [{"name": "Rate minus inflation", "data": [r(v) for v in real_us]}],
            },
        ],
    }

    # 2. pass-through by horizon, the US and the median of 18 countries
    table = pd.DataFrame(
        {c: {h: pass_through(rates[c], inflation[c], h)[0] for h in HORIZONS} for c in COUNTRIES}
    ).T
    us_stats = {h: pass_through(rates[us], inflation[us], h) for h in HORIZONS}
    charts["fet-horizon"] = {
        "type": "bar",
        "title": "How much of a change in inflation the short-term rate followed",
        "subtitle": "Change in the average rate per point of change in average inflation, by length of the period, 1950 to 2025",
        "source": GMDB,
        "format": "ratio",
        "xname": "Length of the period",
        "x": [f"{h} year" if h == 1 else f"{h} years" for h in HORIZONS],
        "series": [
            {"name": "United States", "data": [r(us_stats[h][0], 3) for h in HORIZONS]},
            {"name": "Median of 18 countries", "data": [r(table[h].median(), 3) for h in HORIZONS]},
        ],
        "note": [
            "For each length of period, the average three-month rate and the average inflation rate are taken over "
            "every window of that many years, and the change from one window to the next, a window later, is "
            "compared: a value of 1 means the rate moved one for one with inflation, as Fisher's idea says, and 0 "
            "means it did not move at all.",
            "The windows overlap, so the long periods rest on few independent observations: 1950 to 2025 holds only "
            "five separate 15-year periods.",
            "The 18 countries are the advanced economies with yearly data from the early 1950s: Australia, Belgium, "
            "Canada, Denmark, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Norway, Portugal, "
            "Spain, Sweden, Switzerland, the United Kingdom and the United States.",
        ],
    }

    # 3. the ten-year pass-through per country, to 2025 and to 1998 (before the euro)
    ten = {c: pass_through(rates[c], inflation[c], 10)[0] for c in COUNTRIES}
    ten_98 = {c: pass_through(rates[c], inflation[c], 10, end=1998)[0] for c in COUNTRIES}

    def hbar(values, label):
        order = sorted(values, key=values.get, reverse=True)
        return {
            "label": label,
            "type": "hbar",
            "format": "ratio",
            "x": order,
            "series": [{"name": "Pass-through over ten years", "data": [r(values[c], 3) for c in order]}],
            "highlight": order.index(us),
        }

    charts["fet-countries"] = {
        "type": "tabs",
        "title": "How much of a change in inflation the short-term rate followed over ten years",
        "subtitle": "Change in the ten-year average rate per point of change in ten-year average inflation, 18 countries",
        "source": GMDB,
        "note": [
            "A value of 1 is one for one, as Fisher's idea says. The ten-year windows overlap, and the 1970s "
            "inflation and its end in the 1980s were common to all 18 countries, so the countries are not 18 "
            "independent tests.",
            "The members of the euro share one short-term rate from 1999. The second tab ends in 1998, before the "
            "euro, as a check.",
        ],
        "tabs": [hbar(ten, "1950 to 2025"), hbar(ten_98, "1950 to 1998")],
    }

    # 4. the gold standard, 1870 to 1913
    gold = list(range(1870, 1914))
    charts["fet-gold"] = {
        "type": "line",
        "title": "US short-term interest rate and inflation under the gold standard",
        "subtitle": "Yearly short-term rate and consumer price inflation, 1870 to 1913",
        "source": "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)",
        "format": "percent",
        "x": [str(y) for y in gold],
        "series": [
            {"name": "Short-term rate", "data": [r(v) for v in rates[us].reindex(gold)]},
            {"name": "Inflation", "data": [r(v) for v in inflation[us].reindex(gold)]},
        ],
        "note": [
            "US Treasury bills were first issued in 1929, so the short-term rate of these years in the Global Macro "
            "Database is a money market rate from historical sources.",
            "The consumer price index of these years is a historical reconstruction: in 1872, 1879, 1881, 1882, "
            "1888, 1891, 1892, 1896, 1898, 1899 and 1911 it repeats the value of the year before, so inflation "
            "is zero in those years by construction.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")

    # numbers for the text
    d = pd.DataFrame({"rate": rate_us, "inflation": inflation_us})
    print("US 1950-2025 mean", d.mean().round(4).to_dict())
    print(d.loc[[1974, 1975, 1980, 1981, 2021, 2022, 2023]].round(4))
    print("US pass-through", {h: (round(v[0], 2), round(v[1], 1), v[2]) for h, v in us_stats.items()})
    print("median", table.median().round(2).to_dict())
    print("ten", {c: round(v, 2) for c, v in sorted(ten.items(), key=lambda x: x[1])})
    print("ten to 1998 median", round(pd.Series(ten_98).median(), 2), "to 2025 median", round(pd.Series(ten).median(), 2))
    g = pd.DataFrame({"rate": rates[us], "inflation": inflation[us]}).loc[1870:1913]
    print("gold mean", g.mean().round(4).to_dict(), "corr", round(g.corr().iloc[0, 1], 2), "inf range", g.inflation.min(), g.inflation.max(), "rate range", g.rate.min(), g.rate.max())
    for a, b in [(1950, 1979), (1980, 2025)]:
        s = d.loc[a:b]
        print(a, b, "corr", round(s.corr().iloc[0, 1], 2))
    print("real rate negative years 1950-2025", int((real_us < 0).sum()))
    dec = d.groupby((d.index // 10) * 10).mean()
    dec["real"] = dec.rate - dec.inflation
    print(dec.round(4))


if __name__ == "__main__":
    main()
