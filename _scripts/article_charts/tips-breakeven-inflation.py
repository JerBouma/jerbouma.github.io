"""The charts of /articles/tips-breakeven-inflation.

Writes assets/data/article-charts/tips-breakeven-inflation.json and nothing else.

- US breakeven inflation: the Federal Reserve Board's zero-coupon Treasury curves of Gürkaynak, Sack and Wright
  (`FixedIncome.get_federal_reserve_yield_curve`, nominal and real), month-end, January 1999 to December 2025,
  breakeven = (1 + nominal) / (1 + real) - 1 at 5 and 10 years.
- Realised inflation: the US CPI-U (`Economics.get_consumer_price_index`), the yearly rate over the 5 or 10 years
  after each month, so the last 10-year window starts in December 2015 and ends in December 2025. October 2025 was
  not published (the lapse in US federal appropriations), so the window that ends in that month is missing.
- Expected inflation without premia: the Federal Reserve Bank of Cleveland's model
  (`Economics.get_model_inflation_expectations`).
- The UK: the Bank of England's implied inflation curve (`Economics.get_breakeven_inflation_expectations`), against
  the Retail Prices Index of the Office for National Statistics (series CHAW), which index-linked gilts pay. The
  Finance Toolkit doesn't have the RPI yet (requested in toolkit-gaps.md as
  `get_consumer_price_index(countries="United Kingdom", measure="rpi")`); until it does, this script reads the ONS
  series directly.
- Overlapping windows: every statistic that compares means uses Newey-West (HAC) standard errors with as many lags as
  the window has months.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tips-breakeven-inflation.py
"""

import csv
import io
import json
import logging
import os
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Economics, FixedIncome  # noqa: E402

SLUG = "tips-breakeven-inflation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12"
US_SOURCE = "Federal Reserve Board, Treasury and TIPS zero-coupon yield curves (Gürkaynak, Sack and Wright); U.S. Bureau of Labor Statistics, CPI-U; data to 31 December 2025"
UK_SOURCE = "Bank of England, implied inflation spot curve; Office for National Statistics, Retail Prices Index; data to 31 December 2025"
GAP_SOURCE = "Federal Reserve Board, Treasury and TIPS zero-coupon yield curves; Federal Reserve Bank of Cleveland, inflation expectations; data to 31 December 2025"
POSITIONS = {2010: "top", 2011: "left", 2007: "left"}
RPI_URL = "https://www.ons.gov.uk/generator?format=csv&uri=/economy/inflationandpriceindices/timeseries/chaw/mm23"


def monthly(data):
    data = data.copy()
    data.index = pd.PeriodIndex(data.index.astype(str), freq="M")
    return data.astype(float)


def load():
    fred = os.environ.get("FRED_API_KEY", "")
    fixed_income = FixedIncome(start_date="1999-01-01", end_date="2025-12-31", fred_api_key=fred)
    nominal = monthly(fixed_income.get_federal_reserve_yield_curve(curve="nominal", period="monthly"))
    real = monthly(fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly"))
    economics = Economics(start_date="1985-01-01", end_date="2025-12-31", fred_api_key=fred)
    cpi = monthly(economics.get_consumer_price_index(countries="United States", period="monthly")).iloc[:, 0]
    model = monthly(economics.get_model_inflation_expectations(maturity_years=[5, 10]))
    implied = monthly(economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="monthly"))
    implied = implied["United Kingdom"] if isinstance(implied.columns, pd.MultiIndex) else implied
    request = urllib.request.Request(RPI_URL, headers={"User-Agent": "Mozilla/5.0"})
    rows = csv.reader(io.StringIO(urllib.request.urlopen(request, timeout=60).read().decode("utf-8")))
    rpi = pd.Series(
        {pd.Period(pd.to_datetime(a, format="%Y %b"), "M"): float(b) for a, b in (r for r in rows if len(r) == 2 and len(r[0]) == 8 and r[0][:4].isdigit())}
    ).sort_index()
    return nominal, real, cpi.loc[:END], model.loc[:END], implied.loc[:END], rpi.loc[:END]


def breakeven(nominal, real, years):
    return ((1 + nominal[f"{years}Y"]) / (1 + real[f"{years}Y"]) - 1).loc[:END]


def realised(index, years):
    return (index.shift(-12 * years) / index) ** (1 / years) - 1


def hac_mean(errors, lags):
    fit = sm.OLS(errors.to_numpy(), np.ones(len(errors))).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    return float(fit.params[0]), float(fit.tvalues[0])


def hac_slope(y, x, lags):
    fit = sm.OLS(y.to_numpy(), sm.add_constant(x.to_numpy())).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    return float(fit.params[1]), float(fit.tvalues[1])


def rounded(values, digits=5):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def labels(index):
    return [str(p) for p in index]


def compare(be, real, years):
    frame = pd.DataFrame({"be": be, "real": real}).dropna()
    error = frame.real - frame.be
    bias, t = hac_mean(error, 12 * years)
    return frame, {
        "first": str(frame.index[0]), "last": str(frame.index[-1]), "n": len(frame),
        "breakeven": frame.be.mean(), "realised": frame.real.mean(), "bias": bias, "t": t,
        "mae": error.abs().mean(), "within_half": (error.abs() < 0.005).mean(),
        "corr": frame.corr().iloc[0, 1], "linked_won": (error > 0).mean(),
    }


def main():
    nominal, real, cpi, model, implied, rpi = load()
    charts, log = {}, {}

    be5, be10 = breakeven(nominal, real, 5), breakeven(nominal, real, 10)

    # 1. the two breakevens, 1999 to 2025
    history = pd.DataFrame({"5-year": be5, "10-year": be10}).dropna(how="all")
    charts["tbe-history"] = {
        "type": "line",
        "title": "US breakeven inflation",
        "subtitle": "Inflation at which a nominal Treasury and a TIPS of the same maturity earn the same, yearly rate, month-end, January 1999 to December 2025",
        "source": US_SOURCE,
        "format": "percent",
        "x": labels(history.index),
        "series": [{"name": c, "data": rounded(history[c])} for c in history.columns],
        "markers": [{"x": "2008-11", "label": "Lehman aftermath"}, {"x": "2022-06", "label": "Inflation peak"}],
        "note": [
            "Breakeven inflation is the gap between the zero-coupon yields of nominal Treasuries and of Treasury Inflation-Protected Securities (TIPS) of the same maturity, (1 + nominal) / (1 + real) - 1, from the curves the Federal Reserve Board fits every day. The Treasury's own par-yield breakevens, which start in 2003, differ from these by a few hundredths of a point on average.",
            f"The lowest month-end values came in November 2008: {be5.loc['2008-11'] * 100:.1f}% at five years and {be10.loc['2008-11'] * 100:.1f}% at ten. In December 2025 the two were {be5.loc[END] * 100:.1f}% and {be10.loc[END] * 100:.1f}%.",
        ],
    }
    log["history"] = {"be5_2008_11": be5.loc["2008-11"], "be10_2008_11": be10.loc["2008-11"], "be5_end": be5.loc[END], "be10_end": be10.loc[END], "be10_max": be10.max(), "be10_argmax": str(be10.idxmax()), "be10_mean": be10.mean(), "be5_mean": be5.mean()}

    # 2. breakeven at the start against the inflation that followed
    tabs = []
    for years in (10, 5):
        frame, stats = compare(breakeven(nominal, real, years), realised(cpi, years), years)
        log[f"us{years}"] = stats
        tabs.append({
            "label": f"{years} years",
            "type": "line",
            "format": "percent",
            "xname": "Month the bonds were priced",
            "x": labels(frame.index),
            "series": [
                {"name": f"{years}-year breakeven", "data": rounded(frame.be)},
                {"name": f"Inflation over the next {years} years", "data": rounded(frame.real)},
            ],
            "markers": [{"x": "2008-11", "label": "Lehman aftermath"}],
        })
    sub = pd.DataFrame({"be": be5, "real": realised(cpi, 5)}).dropna()
    for a, b in [("1999-01", "2003-12"), ("2004-01", "2016-12"), ("1999-01", "2016-12"), ("2017-01", "2020-12")]:
        s = sub.loc[a:b]
        log[f"us5_{a[:4]}_{b[:4]}"] = {"be": s.be.mean(), "real": s.real.mean(), "n": len(s)}
    charts["tbe-us"] = {
        "type": "tabs",
        "title": "US breakeven inflation against the inflation that followed",
        "subtitle": "Breakeven at month-end and the yearly rise in the CPI-U over the following 10 or 5 years; 10 years: January 1999 to December 2015, 5 years: January 1999 to December 2020",
        "source": US_SOURCE,
        "note": [
            "Each point on the horizontal axis is the month the bonds were priced; the second line is what consumer prices did over the 10 or 5 years that followed, so the last 10-year window runs from December 2015 to December 2025. The CPI-U is the index TIPS pay, before seasonal adjustment. October 2025 was not published, so the window that ends in that month is missing.",
            f"Over the 10-year windows the breakeven averaged {log['us10']['breakeven'] * 100:.1f}% and inflation {log['us10']['realised'] * 100:.1f}%; over the 5-year windows {log['us5']['breakeven'] * 100:.1f}% and {log['us5']['realised'] * 100:.1f}%. The windows overlap, so the 17 years of starting months for the 10-year windows hold only two windows that don't share any months; the statistics in the article allow for that (Newey-West standard errors, 5-year gap t = {log['us5']['t']:.1f}).",
        ],
        "tabs": tabs,
    }

    # 3. one point per January: did a higher breakeven mean higher inflation?
    frame10 = pd.DataFrame({"be": be10, "real": realised(cpi, 10)}).dropna()
    january = frame10[frame10.index.month == 1]
    past10 = (cpi / cpi.shift(120)) ** 0.1 - 1
    scores = pd.DataFrame({"be": frame10.be, "real": frame10.real, "model": model["10Y"], "past": past10}).dropna()
    slope, slope_t = hac_slope(frame10.real, frame10.be, 120)
    log["score10"] = {
        "n": len(scores), "first": str(scores.index[0]),
        "mae_be": (scores.real - scores.be).abs().mean(), "mae_model": (scores.real - scores.model).abs().mean(),
        "mae_past": (scores.real - scores.past).abs().mean(), "mae_flat2": (scores.real - 0.02).abs().mean(),
        "slope": slope, "slope_t": slope_t, "corr": frame10.corr().iloc[0, 1],
        "be_range": [frame10.be.min(), frame10.be.max()], "real_range": [frame10.real.min(), frame10.real.max()],
        "jan": {str(k): [round(v.be, 4), round(v.real, 4)] for k, v in january.iterrows()},
    }
    charts["tbe-scatter"] = {
        "type": "scatter",
        "title": "US 10-year breakeven against the inflation of the next ten years",
        "subtitle": "One point per January, 1999 to 2015: the breakeven at the end of the month and the yearly rise in the CPI-U over the following ten years",
        "source": US_SOURCE,
        "xname": "10-year breakeven",
        "yname": "Inflation over the next 10 years",
        "xformat": "percent",
        "yformat": "percent",
        "points": [
            {"name": str(k.year), "x": round(v.be, 5), "y": round(v.real, 5), **({"pos": POSITIONS[k.year]} if k.year in POSITIONS else {})}
            for k, v in january.iterrows()
        ],
        "note": [
            f"Over all monthly windows from January 1999 to December 2015 the correlation between the breakeven and the inflation that followed was {log['score10']['corr']:.2f}. The average miss, ignoring its sign, was {log['score10']['mae_be'] * 100:.1f} percentage points for the breakeven, {log['score10']['mae_model'] * 100:.1f} for the Cleveland Fed's model of expected inflation, {log['score10']['mae_past'] * 100:.1f} for the inflation of the ten years before and {log['score10']['mae_flat2'] * 100:.1f} for a flat 2%.",
            f"Regressing the inflation that followed on the breakeven gives a slope of {slope:.2f} (t = {slope_t:.1f} with Newey-West standard errors over 120 lags). With only two ten-year periods that don't overlap, none of these forecasts can be ranked with confidence.",
        ],
    }

    # 4. the UK, implied RPI inflation against RPI inflation
    tabs, uk_log = [], {}
    for years in (10, 5):
        frame, stats = compare(implied[f"{years}Y"], realised(rpi, years), years)
        for a, b in [("1987-01", "1997-04"), ("1997-06", "2025-12"), ("1997-06", "2008-12"), ("2009-01", "2025-12")]:
            s = frame.loc[a:b]
            stats[f"{a[:4]}_{b[:4]}"] = {"be": s.be.mean(), "real": s.real.mean(), "n": len(s)}
        uk_log[f"uk{years}"] = stats
        tabs.append({
            "label": f"{years} years",
            "type": "line",
            "format": "percent",
            "xname": "Month the gilts were priced",
            "x": labels(frame.index),
            "series": [
                {"name": f"{years}-year implied inflation", "data": rounded(frame.be)},
                {"name": f"RPI inflation over the next {years} years", "data": rounded(frame.real)},
            ],
            "markers": [{"x": "1997-05", "label": "Bank of England independence"}],
        })
    log.update(uk_log)
    charts["tbe-uk"] = {
        "type": "tabs",
        "title": "UK implied inflation against the inflation that followed",
        "subtitle": "Implied inflation of gilts at month-end and the yearly rise in the Retail Prices Index over the following 10 or 5 years; 10 years: January 1987 to December 2015, 5 years: January 1987 to December 2020",
        "source": UK_SOURCE,
        "note": [
            "Implied inflation is the Bank of England's spot curve: the gap between conventional and index-linked gilts of the same maturity. Index-linked gilts pay the Retail Prices Index (RPI), which has run above the consumer prices index, so the RPI is the inflation they are compared with here.",
            f"Before independence (January 1987 to April 1997) the 10-year implied inflation averaged {uk_log['uk10']['1987_1997']['be'] * 100:.1f}% against {uk_log['uk10']['1987_1997']['real'] * 100:.1f}% realised; from June 1997 it averaged {uk_log['uk10']['1997_2025']['be'] * 100:.1f}% against {uk_log['uk10']['1997_2025']['real'] * 100:.1f}%.",
        ],
        "tabs": tabs,
    }

    # 5. breakeven minus the Cleveland Fed's expected inflation
    gap5 = (be5 - model["5Y"]).dropna()
    gap10 = (be10 - model["10Y"]).dropna()
    log["gap"] = {
        "gap5_min": gap5.min(), "gap5_argmin": str(gap5.idxmin()), "gap10_min": gap10.min(),
        "gap5_1999_2002": gap5.loc["1999":"2002"].mean(), "gap10_1999_2002": gap10.loc["1999":"2002"].mean(),
        "gap5_2004_2025": gap5.loc["2004":].mean(), "gap10_2004_2025": gap10.loc["2004":].mean(),
        "gap5_2021": gap5.loc["2021"].mean(), "model5_2008_11": model["5Y"].loc["2008-11"],
        "real5_from_2008_11": realised(cpi, 5).loc["2008-11"],
    }
    gaps = pd.DataFrame({"5-year": gap5, "10-year": gap10}).dropna(how="all")
    charts["tbe-gap"] = {
        "type": "line",
        "title": "US breakeven inflation minus expected inflation",
        "subtitle": "Breakeven less the Cleveland Fed's model estimate of expected inflation at the same maturity, percentage points, month-end, January 1999 to December 2025",
        "source": GAP_SOURCE,
        "format": "percent",
        "x": labels(gaps.index),
        "series": [{"name": c, "data": rounded(gaps[c])} for c in gaps.columns],
        "markers": [{"x": "2008-11", "label": "Lehman aftermath"}],
        "note": [
            "The Cleveland Fed's model splits Treasury yields into expected inflation, an inflation risk premium, a real risk premium and the real rate, using Treasury yields, inflation, inflation swaps and survey forecasts. The gap is what the breakeven holds on top of expected inflation: the inflation risk premium (which raises it) less the liquidity premium of TIPS (which lowers it). The model is estimated over the whole sample, so it knows more than investors did at the time.",
            f"From 1999 to 2002 the 5-year breakeven was on average {abs(log['gap']['gap5_1999_2002']) * 100:.1f} points below expected inflation; from 2004 to 2025 the average gap was {log['gap']['gap5_2004_2025'] * 100:.1f} points. The widest gap came in {log['gap']['gap5_argmin']}, at {log['gap']['gap5_min'] * 100:.1f} points.",
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(log, indent=1, default=lambda v: round(float(v), 4)))


if __name__ == "__main__":
    main()
