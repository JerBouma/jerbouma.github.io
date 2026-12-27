"""The charts of /articles/wage-price-spiral.

Writes assets/data/article-charts/wage-price-spiral.json and nothing else.

US pay is the average hourly earnings of production and nonsupervisory employees on private payrolls (BLS
Current Employment Statistics, FRED series AHETPI, monthly, seasonally adjusted, from January 1964). The
Finance Toolkit's get_wage_growth has the all-employee series from 2006; the production-worker series is
asked for as measure="production_hourly_earnings" (toolkit-gaps.md), so until then this script reads AHETPI
from FRED itself (free key in FRED_API_KEY). Inflation is the Toolkit's get_inflation_rate (CPI-U, all items,
not seasonally adjusted, change on a year earlier) and its core measure; US unit labour costs, the euro area
labour cost index and the Bank of England's UK earnings and prices come from the Toolkit as well.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/wage-price-spiral.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "wage-price-spiral"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US_SOURCE = "Bureau of Labor Statistics, average hourly earnings of production and nonsupervisory employees (via FRED) and consumer price index; data to 31 December 2025"
OCT_2025 = "The consumer price index for October 2025 was not collected during the US government shutdown, so that month is left blank."
PEAK_WINDOWS = [("1972-01", "1977-12", "1972 to 1977"), ("1978-01", "1983-12", "1978 to 1983"), ("2021-01", "2025-12", "2021 to 2025")]


def fred(series: str, start: str = "1964-01-01") -> pd.Series:
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": series, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": start, "observation_end": "2025-12-31"},
        timeout=60,
    )
    rows = response.json()["observations"]
    values = pd.Series({row["date"][:7]: (float(row["value"]) if row["value"] != "." else np.nan) for row in rows})
    values.index = pd.PeriodIndex(values.index, freq="M")
    return values


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def labels(index):
    return [str(i) for i in index]


def load():
    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    pay = fred("AHETPI")
    inflation = economics.get_inflation_rate(countries="United States")["United States"]
    core = economics.get_inflation_rate(countries="United States", measure="core")["United States"]
    monthly = pd.DataFrame({"pay": pay.pct_change(12, fill_method=None), "prices": inflation, "core": core}).loc["1965-01":"2025-12"]
    monthly["real"] = (1 + monthly["pay"]) / (1 + monthly["prices"]) - 1
    return economics, pay, monthly


def main():
    economics, pay, monthly = load()
    charts = {}

    # 1. pay growth and inflation, 1965 to 2025
    markers = [{"x": "1974-12", "label": "1974"}, {"x": "1980-03", "label": "1980"}, {"x": "2022-06", "label": "2022"}]
    charts["wps-together"] = {
        "type": "line", "title": "US pay growth and consumer price inflation",
        "subtitle": "Change on a year earlier, hourly earnings of production and nonsupervisory workers and the consumer price index, monthly, 1965 to 2025",
        "x": labels(monthly.index), "format": "percent",
        "series": [
            {"name": "Pay growth", "data": [r(v) for v in monthly["pay"]]},
            {"name": "Inflation", "data": [r(v) for v in monthly["prices"]]},
        ],
        "markers": markers, "source": US_SOURCE,
        "note": [
            "Pay is the average hourly earnings of production and nonsupervisory employees on private payrolls, about four in five private jobs, seasonally adjusted. Inflation is the consumer price index for all urban consumers, all items, not seasonally adjusted. Both are the change on the same month a year earlier.",
            f"From 1965 to 2025 pay rose by {monthly['pay'].mean() * 100:.1f}% a year on average and prices by {monthly['prices'].mean() * 100:.1f}%. The correlation of the two monthly series is {monthly['pay'].corr(monthly['prices']):.2f}. " + OCT_2025,
        ],
    }

    # 2. who turned first in the three biggest bursts
    tabs = []
    peaks = {}
    for first, last, label in PEAK_WINDOWS:
        part = monthly.loc[first:last]
        price_peak, pay_peak = part["prices"].idxmax(), part["pay"].idxmax()
        peaks[label] = (price_peak, part["prices"].max(), pay_peak, part["pay"].max())
        tabs.append({
            "label": label, "type": "line", "title": "US pay growth and consumer price inflation",
            "subtitle": f"Change on a year earlier, monthly, {label}",
            "x": labels(part.index), "format": "percent",
            "series": [
                {"name": "Pay growth", "data": [r(v) for v in part["pay"]]},
                {"name": "Inflation", "data": [r(v) for v in part["prices"]]},
            ],
            "markers": [{"x": str(price_peak), "label": "Inflation peak"}],
        })
    charts["wps-turns"] = {
        "type": "tabs", "title": "US pay growth and consumer price inflation", "tabs": tabs, "source": US_SOURCE,
        "note": [
            "Peaks: " + "; ".join(f"{label}: inflation {pp * 100:.1f}% in {p_m.strftime('%B %Y')}, pay growth {wp * 100:.1f}% in {w_m.strftime('%B %Y')}" for label, (p_m, pp, w_m, wp) in peaks.items()) + ".",
            OCT_2025,
        ],
    }

    # 3. real pay: yearly change and the level around 2022
    real_level = (pay / fred("CPIAUCNS")).loc["2019-01":"2025-12"]
    real_level = real_level / real_level.loc["2021-01"] * 100
    charts["wps-real"] = {
        "type": "tabs", "title": "US real pay", "source": US_SOURCE,
        "tabs": [
            {"label": "Yearly change, 1965 to 2025", "type": "line", "title": "US real pay growth",
             "subtitle": "Hourly earnings of production and nonsupervisory workers after consumer prices, change on a year earlier, monthly, 1965 to 2025",
             "x": labels(monthly.index), "format": "percent", "area": True,
             "series": [{"name": "Real pay growth", "data": [r(v) for v in monthly["real"]]}], "markers": markers},
            {"label": "Level, 2019 to 2025", "type": "line", "title": "US real pay",
             "subtitle": "Hourly earnings of production and nonsupervisory workers over the consumer price index, January 2021 = 100, monthly, 2019 to 2025",
             "x": labels(real_level.index), "format": "number",
             "series": [{"name": "Real pay", "data": [r(v, 2) for v in real_level]}],
             "markers": [{"x": str(real_level.loc["2021-01":].idxmin()), "label": "Low"}]},
        ],
        "note": [
            "Real pay growth is (1 + pay growth) / (1 + inflation) - 1. The level divides hourly earnings by the consumer price index, not seasonally adjusted, and sets January 2021 to 100.",
            "The jump in the spring of 2020 is a change in who was still working: lower-paid jobs were lost first, which lifted the average. " + OCT_2025,
        ],
    }

    # 4. how closely the two moved, ten years at a time
    rolling = monthly["pay"].rolling(120, min_periods=110).corr(monthly["prices"]).loc["1974-12":]
    charts["wps-link"] = {
        "type": "line", "title": "Correlation of US pay growth and inflation",
        "subtitle": "Correlation over the 10 years to each month, monthly change on a year earlier, 1974 to 2025",
        "x": labels(rolling.index), "format": "ratio",
        "series": [{"name": "10-year correlation", "data": [r(v, 3) for v in rolling]}],
        "markers": [{"x": "2020-03", "label": "Pandemic"}], "source": US_SOURCE,
        "note": [
            "A correlation of 1 means the two moved in step, 0 that they moved without a link. Each point uses the 120 months to that month.",
            f"Over 1965 to 1984 the correlation was {monthly.loc[:'1984', 'pay'].corr(monthly.loc[:'1984', 'prices']):.2f}, over 1985 to 2019 {monthly.loc['1985':'2019', 'pay'].corr(monthly.loc['1985':'2019', 'prices']):.2f}. In the 10 years to December 2019 it was {rolling.loc['2019-12']:.2f}, in the 10 years to December 2025 {rolling.loc['2025-12']:.2f}.",
        ],
    }

    # 5. another market: the euro area and the United Kingdom
    quarterly = Economics(start_date="2008-01-01", end_date="2025-12-31", quarterly=True)
    labour_cost = quarterly.get_wage_growth(countries="Euro Area", measure="labour_cost")["Euro Area"]
    labour_real = quarterly.get_wage_growth(countries="Euro Area", measure="labour_cost", real=True)["Euro Area"]
    hicp = ((1 + labour_cost) / (1 + labour_real) - 1)
    euro = pd.DataFrame({"pay": labour_cost, "prices": hicp}).loc["2010Q1":"2025Q4"]
    history = Economics(start_date="1700-01-01", end_date="2025-12-31")
    uk = history.get_millennium_of_macroeconomic_data(series=["Earnings per head", "Consumer price index"])
    uk.index = uk.index.astype(str).str[:4].astype(int)
    uk = uk.pct_change(fill_method=None).loc[1950:2016]
    uk.columns = ["pay", "prices"]
    charts["wps-abroad"] = {
        "type": "tabs", "title": "Pay growth and consumer price inflation", "source": "Eurostat, labour cost index and harmonised index of consumer prices; Bank of England, A millennium of macroeconomic data (v3.1); data to 31 December 2025 (euro area) and 2016 (United Kingdom)",
        "tabs": [
            {"label": "Euro area, 2010 to 2025", "type": "line", "title": "Euro area pay growth and consumer price inflation",
             "subtitle": "Change on a year earlier, wages and salaries per hour worked and consumer prices, quarterly, 2010 to 2025",
             "x": labels(euro.index), "format": "percent",
             "series": [{"name": "Pay growth", "data": [r(v) for v in euro["pay"]]}, {"name": "Inflation", "data": [r(v) for v in euro["prices"]]}],
             "markers": [{"x": str(euro.loc["2020Q1":, "prices"].idxmax()), "label": "Inflation peak"}]},
            {"label": "United Kingdom, 1950 to 2016", "type": "line", "title": "UK pay growth and consumer price inflation",
             "subtitle": "Change on the year before, average earnings per head and consumer prices, yearly, 1950 to 2016",
             "x": [str(y) for y in uk.index], "format": "percent",
             "series": [{"name": "Pay growth", "data": [r(v) for v in uk["pay"]]}, {"name": "Inflation", "data": [r(v) for v in uk["prices"]]}],
             "markers": [{"x": "1975", "label": "1975"}, {"x": "1980", "label": "1980"}]},
        ],
        "note": [
            "Euro area: Eurostat's labour cost index of wages and salaries per hour worked in industry, construction and services, seasonally and calendar adjusted, against the harmonised index of consumer prices, both as the change on the same quarter a year earlier. Inflation is taken from the Toolkit's nominal and real wage growth, so it is the quarterly price change used for real wages.",
            "United Kingdom: the Bank of England's average earnings per head and consumer price index, yearly averages. The dataset ends in 2016.",
        ],
    }

    # 6. pay against productivity: unit labour costs
    ulc = economics.get_unit_labour_costs(countries="United States")["United States"]
    ulc_growth = ulc.pct_change(4, fill_method=None)
    q = monthly[["pay", "prices"]].copy()
    q.index = q.index.asfreq("Q")
    q = q.groupby(level=0).last()
    q["costs"] = ulc_growth
    q = q.loc["1965Q1":"2025Q4"]
    charts["wps-costs"] = {
        "type": "line", "title": "US unit labour costs and consumer price inflation",
        "subtitle": "Change on a year earlier, labour cost per unit of output and the consumer price index, quarterly, 1965 to 2025",
        "x": labels(q.index), "format": "percent",
        "series": [{"name": "Unit labour costs", "data": [r(v) for v in q["costs"]]}, {"name": "Inflation", "data": [r(v) for v in q["prices"]]}],
        "markers": markers[:2] + [{"x": "2022Q2", "label": "2022"}], "source": "OECD, unit labour costs; Bureau of Labor Statistics, consumer price index; data to 31 December 2025",
        "note": [
            "Unit labour costs are labour compensation per unit of real output for the whole economy: pay growth minus the growth of output per hour, roughly. Inflation is the change of the consumer price index in the last month of each quarter on a year earlier.",
            f"Correlation with inflation, 1965 to 2025: unit labour costs {q['costs'].corr(q['prices']):.2f}, hourly pay {q['pay'].corr(q['prices']):.2f}.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")

    # numbers for the text, not written to the file
    print("means", monthly[["pay", "prices"]].mean().round(4).to_dict())
    for label, v in peaks.items():
        print(label, v[0], round(v[1], 4), v[2], round(v[3], 4))
    print("real pay low points", {k: (str(monthly.loc[a:b, "real"].idxmin()), round(monthly.loc[a:b, "real"].min(), 4)) for a, b, k in PEAK_WINDOWS})
    print("real level 2021-01=100: low", real_level.loc["2021-01":].idxmin(), round(real_level.loc["2021-01":].min(), 2), "first back at 100",
          real_level.loc["2022-07":][real_level.loc["2022-07":] >= 100].index[0], "Dec 2025", round(real_level.iloc[-1], 2))
    print("euro peaks", euro.loc["2020Q1":, "prices"].idxmax(), round(euro["prices"].max(), 4), euro.loc["2020Q1":, "pay"].idxmax(), round(euro.loc["2020Q1":, "pay"].max(), 4),
          "real low", labour_real.loc["2020Q1":].idxmin(), round(labour_real.loc["2020Q1":].min(), 4))
    print("uk 1972-1977", (uk.loc[1972:1977] * 100).round(1).to_dict("index"))
    print("uk corr 1950-1984", round(uk.loc[:1984].corr().iloc[0, 1], 2), "1985-2016", round(uk.loc[1985:].corr().iloc[0, 1], 2))
    print("costs corr", round(q["costs"].corr(q["prices"]), 2), "pay corr", round(q["pay"].corr(q["prices"]), 2),
          "mean costs", round(q["costs"].mean(), 4), "pay", round(q["pay"].mean(), 4))
    dec = monthly[monthly.index.month == 12].copy()
    dec.index = dec.index.year
    nxt = pd.DataFrame({"p": dec["prices"], "w": dec["pay"], "p1": dec["prices"].shift(-1), "w1": dec["pay"].shift(-1)}).dropna()
    for first, last in [(1965, 2024), (1965, 1984), (1985, 2019), (1985, 2024)]:
        y = nxt.loc[first:last]
        print(first, last, "next inflation miss: by inflation", round((y.p1 - y.p).abs().mean(), 4), "by pay", round((y.p1 - y.w).abs().mean(), 4),
              "| next pay miss: by pay", round((y.w1 - y.w).abs().mean(), 4), "by inflation", round((y.w1 - y.p).abs().mean(), 4))
    ex = nxt.drop([2019, 2020, 2021, 2022])
    print("without 2020-2022 1965-2024: by inflation", round((ex.p1 - ex.p).abs().mean(), 4), "by pay", round((ex.p1 - ex.w).abs().mean(), 4))
    # the regression check in Data and method: a year's inflation (or pay growth) on both of the year before
    import statsmodels.api as sm
    for first, last in [(1965, 2025), (1965, 1984), (1985, 2019)]:
        for target, other in [("prices", "pay"), ("pay", "prices")]:
            frame = pd.DataFrame({"y": dec[target], "own": dec[target].shift(1), "other": dec[other].shift(1)}).loc[first:last].dropna()
            fit = sm.OLS(frame["y"], sm.add_constant(frame[["own", "other"]])).fit(cov_type="HC1")
            print(first, last, f"{target} on last year's {other}: t", round(fit.tvalues["other"], 1))
    closer = ((nxt.loc[1965:1984, "p1"] - nxt.loc[1965:1984, "w"]).abs() < (nxt.loc[1965:1984, "p1"] - nxt.loc[1965:1984, "p"]).abs()).sum()
    print("1965-1984 years pay was the closer guess", closer, "of", len(nxt.loc[1965:1984]))
    print("April 2020 pay growth", round(monthly.loc["2020-04", "pay"], 4), "inflation", round(monthly.loc["2020-04", "prices"], 4))
    print("June 2022 pay", round(monthly.loc["2022-06", "pay"], 4), "prices", round(monthly.loc["2022-06", "prices"], 4))


if __name__ == "__main__":
    main()
