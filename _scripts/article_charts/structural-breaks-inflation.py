"""The charts of /articles/structural-breaks-inflation.

Writes assets/data/article-charts/structural-breaks-inflation.json and nothing else. Inflation is the yearly
rate of change of consumer prices per country from the Finance Toolkit's get_inflation_rate (period="yearly",
the Global Macro Database's annual figures), and the monthly 12-month rate of the US CPI-U (BLS) for one tab.
The structural breaks are the Toolkit's get_structural_breaks: Bai and Perron's breaks in the mean, with the
number of breaks chosen by the BIC.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/structural-breaks-inflation.py

The BIC picks the number of breaks below max_breaks=15 in every yearly run here; the monthly 12-month rate hits
that cap, which is one of the article's points. The placebo simulates 300 sets of 16 break-free AR(1) series, each
with its country's persistence and average and the covariance of the countries' AR(1) residuals from 1950 to
2025 (seed 0), and 300 single series with the US parameters for the number of breaks at each minimum length.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "structural-breaks-inflation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
COUNTRIES = [
    "United States", "United Kingdom", "Germany", "Japan", "Canada", "France", "Italy", "Switzerland",
    "Australia", "Sweden", "Netherlands", "New Zealand", "Spain", "Norway", "Belgium", "Denmark",
]
SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen); data to 31 December 2025"
MAX_BREAKS = 15


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def breaks(data, period, minimum_segment=0.15):
    econometrics = Econometrics(data=data, changes="none")
    return econometrics.get_structural_breaks(period=period, minimum_segment=minimum_segment, max_breaks=MAX_BREAKS)


def regime_line(series, fit):
    """The mean of each segment on every date of that segment."""
    line = pd.Series(index=series.index, dtype=float)
    for _, row in fit.iterrows():
        line.loc[row["Start"]:row["End"]] = row["Mean"]
    return line


def ar1(x):
    x = np.asarray(pd.Series(x).dropna(), dtype=float)
    return float(np.corrcoef(x[1:], x[:-1])[0, 1])


def main():
    economics = Economics(api_key=KEY, start_date="1870-01-01", end_date="2025-12-31")
    yearly = economics.get_inflation_rate(countries=COUNTRIES, period="yearly").loc["1870":"2025"]
    monthly = economics.get_inflation_rate(countries="United States", period="monthly")["United States"].loc["1950-01":"2025-12"].dropna()
    log = {}

    since_1950 = yearly.loc["1950":"2025"]
    us = since_1950["United States"]
    years = [str(p) for p in us.index]

    # 1. US regimes with the default minimum (15%, 11 years) and a five-year minimum
    tabs = []
    log["us"] = {}
    for label, share in (("Regimes of at least 11 years", 0.15), ("Regimes of at least 5 years", 5 / len(us))):
        fit = breaks(us.to_frame(), "yearly", share).loc["United States"]
        log["us"][label] = [(str(a.Start), str(a.End), round(a.Mean, 4), round(a["Standard Deviation"], 4)) for _, a in fit.iterrows()]
        tabs.append({
            "label": label,
            "type": "line",
            "x": years,
            "format": "percent",
            "series": [
                {"name": "Inflation", "data": [r(v) for v in us]},
                {"name": "Regime average", "data": [r(v) for v in regime_line(us, fit)]},
            ],
        })
    us_chart = {
        "type": "tabs",
        "title": "US inflation and its regimes",
        "subtitle": "Yearly change of consumer prices and the average of each regime found by the test, 1950 to 2025",
        "source": SOURCE,
        "note": [
            "The regimes are Bai and Perron's breaks in the mean, with the number of breaks chosen by the Bayesian information criterion (BIC). Each regime has to cover at least 15% of the 76 years (11 years) in the first tab, and at least five years in the second.",
            "With at least 11 years per regime the test finds two breaks, in 1969 and 1983: an average of 2.0% from 1950 to 1968, 7.6% from 1969 to 1982 and 2.9% from 1983 to 2025. With at least five years it splits the 1970s at 1974.",
        ],
        "tabs": tabs,
    }

    # 2. the regimes of 16 countries, same setting
    fit_all = breaks(since_1950, "yearly")
    series, highs = [], {}
    for c in COUNTRIES:
        fit = fit_all.loc[c]
        hi = fit.loc[fit["Mean"].idxmax()]
        highs[c] = {"breaks": len(fit) - 1, "high start": str(hi.Start), "high end": str(hi.End), "high mean": round(hi.Mean, 4), "last mean": round(fit.iloc[-1].Mean, 4), "last start": str(fit.iloc[-1].Start)}
        s = {"name": c, "data": [r(v) for v in regime_line(since_1950[c], fit)]}
        if c not in ("United States", "United Kingdom", "Japan"):
            s["background"] = True
        series.append(s)
    series.sort(key=lambda s: s.get("background", False))
    log["countries"] = highs
    log["countries median high"] = float(np.median([h["high mean"] for h in highs.values()]))
    log["countries median last"] = float(np.median([h["last mean"] for h in highs.values()]))
    countries_chart = {
        "type": "line",
        "title": "Inflation regimes in 16 countries",
        "subtitle": "Average yearly change of consumer prices in each regime found by the test, 1950 to 2025; the other 13 countries in grey",
        "source": SOURCE,
        "format": "percent",
        "x": years,
        "series": series,
        "markers": [{"x": "1971", "label": "Gold window closed"}, {"x": "1973", "label": "Oil embargo"}],
        "note": [
            "Bai and Perron's breaks in the mean of each country's yearly inflation, with the number of breaks chosen by the BIC and each regime at least 11 years long. The 13 countries in grey are Germany, Canada, France, Italy, Switzerland, Australia, Sweden, the Netherlands, New Zealand, Spain, Norway, Belgium and Denmark.",
            "The regime with the highest average began between 1969 and 1974 in 15 of the 16 countries, and in 1962 in Switzerland. It ended between 1981 and 1993 in all of them. Its average was 8.9% in the median country, against 2.3% in the last regime.",
        ],
    }

    # 3. what the test said at the end of each year, with the years up to then only
    tabs = []
    log["realtime"] = {}
    for label, minimum in (("At least 11 years per regime", 11), ("At least 2 years per regime", 2)):
        known = {}
        for end in range(1966, 2026):
            z = us.loc[:str(end)]
            fit = breaks(z.to_frame(), "yearly", minimum / len(z)).loc["United States"]
            known[str(end)] = (str(fit.iloc[-1].Start), fit.iloc[-1].Mean)
        hindsight = regime_line(us, breaks(us.to_frame(), "yearly", minimum / len(us)).loc["United States"])
        log["realtime"][label] = {k: (v[0], round(v[1], 4)) for k, v in known.items()}
        xs = [str(y) for y in range(1966, 2026)]
        tabs.append({
            "label": label,
            "type": "line",
            "x": xs,
            "format": "percent",
            "series": [
                {"name": "Inflation", "data": [r(us.loc[x]) for x in xs]},
                {"name": "Known at the time", "data": [r(known[x][1]) for x in xs]},
                {"name": "With hindsight", "data": [r(hindsight.loc[x]) for x in xs], "dashed": True},
            ],
        })
    realtime_chart = {
        "type": "tabs",
        "title": "US inflation and the regime the test saw at the time",
        "subtitle": "Yearly change of consumer prices, the average of the latest regime found with the years up to then, and the regimes found with all years to 2025, 1966 to 2025",
        "source": SOURCE,
        "note": [
            "For every year from 1966, the test was run on the years from 1950 up to that year only, and the line shows the average of the last regime it found. The dashed line is the same test on all years to 2025. The number of breaks is chosen by the BIC, and each regime has to last at least two years, or at least 11 years (15% of the 76 years from 1950 to 2025, the default).",
            "With at least 11 years per regime, the test at the end of 1983 still put the US in a regime that began in 1973 and averaged 8.2%, with inflation at 3.2%, and it found the fall of the early 1980s only with the data up to 1991. With at least two years it found that fall at the end of 1983 and the rise after 2021 at the end of 2022, but on all years to 2025 it finds eight breaks, where simulated series with the persistence of US inflation and no breaks get a median of seven. With at least three years it finds six breaks, one of them in 2021, against a median of six in the simulated series, and with at least 11 years two, against a median of two.",
        ],
        "tabs": tabs,
    }

    # 4. persistence: the correlation of each year's inflation with the year before, on the whole period and
    # around the regime averages, and the same for break-free simulated series
    pers_full, pers_dev = [], []
    log["persistence"] = {}
    for c in COUNTRIES:
        full, dev = ar1(since_1950[c]), ar1(since_1950[c] - regime_line(since_1950[c], fit_all.loc[c]))
        pers_full.append(r(full, 2))
        pers_dev.append(r(dev, 2))
        log["persistence"][c] = (full, dev)
    # 16 break-free series per simulation, each with its country's persistence and average, and shocks with the
    # covariance of the countries' AR(1) residuals
    phis = np.array([ar1(since_1950[c]) for c in COUNTRIES])
    mus = since_1950[COUNTRIES].mean().values
    residuals = pd.DataFrame({c: (since_1950[c] - mus[i]).values[1:] - phis[i] * (since_1950[c] - mus[i]).values[:-1] for i, c in enumerate(COUNTRIES)})
    rng = np.random.default_rng(0)
    sims = []
    for _ in range(300):
        shocks = rng.multivariate_normal(np.zeros(len(COUNTRIES)), residuals.cov().values, size=126)
        x = np.zeros((126, len(COUNTRIES)))
        x[0] = mus
        for t in range(1, 126):
            x[t] = mus + phis * (x[t - 1] - mus) + shocks[t]
        sim = pd.DataFrame(x[50:], index=since_1950.index, columns=COUNTRIES)
        fit = breaks(sim, "yearly")
        full = [ar1(sim[c]) for c in COUNTRIES]
        dev = [ar1(sim[c] - regime_line(sim[c], fit.loc[c])) for c in COUNTRIES]
        found = [len(fit.loc[c]) - 1 >= 1 for c in COUNTRIES]
        sims.append((float(np.median(full)), float(np.median(dev)), float(np.median(np.array(full) - np.array(dev))), float(np.mean(found))))
    sims = pd.DataFrame(sims, columns=["full", "dev", "fall", "found"])
    falls = np.array([log["persistence"][c][0] - log["persistence"][c][1] for c in COUNTRIES])
    log["placebo 16"] = {
        "observed median fall": float(np.median(falls)),
        "simulated median fall": float(sims["fall"].median()),
        "share of simulations with a median fall at least as large": float((sims["fall"] >= np.median(falls)).mean()),
        "simulated median full": float(sims["full"].median()),
        "simulated median around regimes": float(sims["dev"].median()),
        "share of simulated series with a break": float(sims["found"].mean()),
    }

    # single break-free series with the US parameters: the US fall, and the number of breaks at each minimum length
    rng = np.random.default_rng(0)
    phi, mu = ar1(us), us.mean()
    sigma = us.std() * np.sqrt(1 - phi ** 2)
    singles = []
    for _ in range(300):
        x = np.empty(126)
        x[0] = mu
        for t in range(1, 126):
            x[t] = mu + phi * (x[t - 1] - mu) + rng.normal(0, sigma)
        singles.append(pd.Series(x[50:], index=us.index, name="Simulated"))
    us_fall = log["persistence"]["United States"][0] - log["persistence"]["United States"][1]
    fits = [breaks(x.to_frame(), "yearly").loc["Simulated"] for x in singles]
    log["placebo us"] = {
        "share with a fall at least the US": float(np.mean([ar1(x) - ar1(x - regime_line(x, f)) >= us_fall for x, f in zip(singles, fits)])),
        "share with a break": float(np.mean([len(f) > 1 for f in fits])),
    }
    log["breaks by minimum"] = {}
    for minimum in (2, 3, 5, 11):
        counts = [len(breaks(x.to_frame(), "yearly", minimum / len(us)).loc["Simulated"]) - 1 for x in singles]
        log["breaks by minimum"][minimum] = {"US": len(breaks(us.to_frame(), "yearly", minimum / len(us)).loc["United States"]) - 1, "simulated median": float(np.median(counts))}
    log["persistence median"] = (float(np.median(pers_full)), float(np.median(pers_dev)))
    persist_chart = {
        "type": "bar",
        "title": "Persistence of inflation, on the whole period and around its regimes",
        "subtitle": "Correlation of each year's inflation with the year before, 1950 to 2025, in 16 countries and in simulated countries without breaks (median of 300 simulations)",
        "source": SOURCE,
        "format": "ratio",
        "x": COUNTRIES + ["Simulated, no breaks"],
        "series": [
            {"name": "Whole period", "data": pers_full + [r(log["placebo 16"]["simulated median full"], 2)]},
            {"name": "Around its regimes", "data": pers_dev + [r(log["placebo 16"]["simulated median around regimes"], 2)]},
        ],
        "note": [
            "Persistence is the first-order autocorrelation of yearly inflation: 1 would mean a year's inflation carries over in full into the next, 0 that it says nothing about it. Around its regimes means after subtracting the average of the regime each year belongs to, with the regimes of the chart above.",
            "Each simulation draws 16 series without any breaks, each with its country's persistence and average, and with shocks that are as volatile and as correlated across countries as those of 1950 to 2025. The test still found at least one break in about 85% of the simulated series. In the median country, taking out the regimes lowered persistence by 0.38, against 0.18 in the median simulation, and only 1 of the 300 simulations gave a fall as large. For the US on its own (0.74 to 0.42), single simulated series with its persistence gave a fall at least as large in 16% of the runs. Under the gold standard, from 1870 to 1913, the persistence of yearly inflation was 0.39 in the US and 0.28 in the UK.",
        ],
    }

    # 5. the same test on the monthly 12-month rate, and on the yearly rate from 1870
    fit_monthly = breaks(monthly.to_frame(), "monthly", 24 / len(monthly)).loc["United States"]
    long_us = yearly["United States"].loc["1870":"2025"]
    fit_long = breaks(long_us.to_frame(), "yearly").loc["United States"]
    log["monthly"] = {"breaks": len(fit_monthly) - 1, "segments": [(str(a.Start), round(a.Mean, 4)) for _, a in fit_monthly.iterrows()]}
    log["long"] = [(str(a.Start), str(a.End), round(a.Mean, 4), round(a["Standard Deviation"], 4)) for _, a in fit_long.iterrows()]
    log["gold standard"] = {c: (float(yearly[c].loc["1870":"1913"].mean()), ar1(yearly[c].loc["1870":"1913"])) for c in ("United States", "United Kingdom")}
    settings_chart = {
        "type": "tabs",
        "title": "US inflation and its regimes under other settings",
        "subtitle": "Rate of change of consumer prices and the average of each regime found by the test",
        "source": "US Bureau of Labor Statistics, CPI-U, and the Global Macro Database; data to 31 December 2025",
        "note": [
            "First tab: the monthly 12-month rate of the CPI-U from January 1950 to December 2025, with regimes of at least two years. The BIC kept adding breaks up to the limit of 15 that the test was given, because each month's 12-month rate shares 11 months with the one before. October 2025 is missing, since the index for that month was not published.",
            "Second tab: yearly inflation from 1870 to 2025 with the default of regimes that cover at least 15% of the years (23 years). It finds breaks in 1898, 1921 and 1944, and the years from 1944 to 2025 form one regime with an average of 3.7%.",
        ],
        "tabs": [
            {
                "label": "Monthly rate, 1950 to 2025",
                "type": "line",
                "x": [str(p) for p in monthly.index],
                "format": "percent",
                "series": [
                    {"name": "Inflation", "data": [r(v) for v in monthly]},
                    {"name": "Regime average", "data": [r(v) for v in regime_line(monthly, fit_monthly)]},
                ],
            },
            {
                "label": "Yearly rate, 1870 to 2025",
                "type": "line",
                "x": [str(p) for p in long_us.index],
                "format": "percent",
                "series": [
                    {"name": "Inflation", "data": [r(v) for v in long_us]},
                    {"name": "Regime average", "data": [r(v) for v in regime_line(long_us, fit_long)]},
                ],
            },
        ],
    }

    charts = {
        "sbk-us": us_chart,
        "sbk-countries": countries_chart,
        "sbk-realtime": realtime_chart,
        "sbk-persist": persist_chart,
        "sbk-settings": settings_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(log, indent=1, default=str))


if __name__ == "__main__":
    main()
