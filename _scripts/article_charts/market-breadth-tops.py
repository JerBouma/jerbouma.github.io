"""The charts of /articles/market-breadth-tops.

Writes assets/data/article-charts/market-breadth-tops.json and nothing else.

Market breadth measured on the 49 value-weighted industry portfolios of Ken French's data library, daily from
July 1926 to December 2025 (`Toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49",
period="daily")`), against the US market's total return (Mkt-RF plus RF from
`Toolkit.performance.get_factor_returns(period="daily")`).

- Breadth: the share of the industries (that exist on the day) whose value, with dividends reinvested, is above its
  own 200-day average.
- A top: a peak of the market's total return that was the highest close of the past 252 trading days and was
  followed by a fall of 20% or more before the market rose 20% from its low (the usual bear market rule).
- A record high: a day the market's total return closed at its highest level so far. What followed: the return over
  the next 252 trading days and whether the market fell 20% or more from a peak within them.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/market-breadth-tops.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Toolkit  # noqa: E402

SLUG = "market-breadth-tops"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Kenneth R. French Data Library, 49 industry portfolios (value-weighted) and Fama-French factors; data to 31 December 2025"
YEAR = 252
NARROW = 0.8


def load():
    toolkit = Toolkit(["SPY"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="daily").astype(float)
    factors = toolkit.performance.get_factor_returns(period="daily").astype(float)
    industries.index = pd.to_datetime(industries.index.astype(str))
    factors.index = pd.to_datetime(factors.index.astype(str))
    return industries, (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()


def breadth(industries, window=200):
    level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
    average = level.rolling(window, min_periods=window).mean()
    above = (level > average).astype(float).where(average.notna())
    return above.sum(axis=1) / above.notna().sum(axis=1).replace(0, np.nan)


def tops(market):
    """Bear market peaks: a 20% fall from the peak before a 20% rise from the low, at a one-year high."""
    found, rising = [], True
    peak, peak_date, low = market.iloc[0], market.index[0], None
    for date, value in market.items():
        if rising:
            if value > peak:
                peak, peak_date = value, date
            elif value <= peak * 0.8:
                found.append(peak_date)
                rising, low = False, value
        else:
            if value < low:
                low = value
            elif value >= low * 1.2:
                rising, peak, peak_date = True, value, date
    year_high = market.rolling(YEAR, min_periods=200).max()
    return [date for date in found if market[date] >= year_high[date] - 1e-12]


def forward(market):
    values = market.to_numpy()
    after = np.full(len(values), np.nan)
    fall = np.full(len(values), np.nan)
    for i in range(len(values) - YEAR):
        window = values[i : i + YEAR + 1]
        after[i] = window[-1] / window[0] - 1
        fall[i] = (window / np.maximum.accumulate(window) - 1).min()
    return pd.DataFrame({"After": after, "Fall": fall}, index=market.index)


def build():
    industries, market = load()
    share = breadth(industries)
    charts = {}

    year_2000 = (1 + industries.loc["1999-03-25":"2000-03-24"]).prod() - 1
    market_2000 = market["2000-03-24"] / market["1999-03-24"] - 1

    # 1. two tops: the dot-com top of March 2000 and the top of October 2007
    tabs = []
    top_dates = tops(market)
    for label, start, end, top, name in [
        ("1998 to 2000", "1998-01-01", "2000-06-30", "2000-03-24", "Market record, March 2000"),
        ("2006 to 2007", "2006-01-01", "2007-12-31", "2007-10-09", "Market record, October 2007"),
    ]:
        weekly = share.loc[start:end].resample("W-FRI").last().dropna()
        tabs.append(
            {
                "label": label,
                "type": "line",
                "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
                "series": [{"name": "Industries above their 200-day average", "data": [round(v, 3) for v in weekly]}],
                "format": "percent",
                "markers": [{"x": weekly.index[weekly.index.get_indexer([pd.Timestamp(top)], method="bfill")[0]].strftime("%Y-%m-%d"), "label": name}],
            }
        )
    charts["brd-2000"] = {
        "type": "tabs",
        "title": "Share of US industries above their 200-day average",
        "subtitle": "49 industries, end of each week, 1998 to 2000 and 2006 to 2007",
        "source": SOURCE,
        "note": [
            "Each industry is a value-weighted portfolio of all US listed stocks with the same SIC code, with dividends reinvested. An industry counts as above its average when its value on the day is higher than its average over the past 200 trading days.",
            f"In the year to the market's record of 24 March 2000, {int((year_2000 < 0).sum())} of the 49 industries lost value while the market rose by about a third.",
        ],
        "tabs": tabs,
    }

    # 2. breadth at every top
    at_tops = pd.Series({d: share[d] for d in top_dates})
    record = market >= market.cummax() - 1e-12
    future = forward(market)
    data = pd.DataFrame({"Share": share, "Record": record}).join(future).dropna()
    records = data[data["Record"]]
    typical = records["Share"].median()
    charts["brd-tops"] = {
        "type": "bar",
        "title": "Share of US industries above their 200-day average at each market top",
        "subtitle": "49 industries, on the day of each peak before a fall of 20% or more, 1929 to 2021",
        "source": SOURCE,
        "note": [
            f"A top is the market's highest close before a fall of 20% or more in its total return, counted only when it was also the highest close of the year before, so that rallies within a falling market are left out. That gives {len(top_dates)} tops from 1929 to 2021.",
            f"On the median day the market closed at a record high, {typical:.0%} of the industries were above their 200-day average.",
        ],
        "x": [d.strftime("%b %Y") for d in at_tops.index],
        "series": [{"name": "Industries above their 200-day average", "data": [round(v, 3) for v in at_tops]}],
        "format": "percent",
    }

    # 3. what followed record highs, by breadth
    test = records.assign(Narrow=(records["Share"] < NARROW).astype(int), Crash=(records["Fall"] <= -0.2).astype(int), Year=records.index.year)
    t_crash = smf.ols("Crash ~ Narrow", test).fit(cov_type="cluster", cov_kwds={"groups": test["Year"]}).tvalues["Narrow"]
    t_after = smf.ols("After ~ Narrow", test).fit(cov_type="cluster", cov_kwds={"groups": test["Year"]}).tvalues["Narrow"]
    groups = pd.cut(records["Share"], [-0.01, 0.6, NARROW, 1.0], labels=["Under 60%", "60% to 80%", "80% or more"])
    by_group = records.groupby(groups, observed=False).agg(days=("After", "size"), after=("After", "mean"), crash=("Fall", lambda z: (z <= -0.2).mean()))
    labels = list(by_group.index.astype(str)) + ["All record highs"]
    crash = list(by_group["crash"]) + [(records["Fall"] <= -0.2).mean()]
    after = list(by_group["after"]) + [records["After"].mean()]
    charts["brd-records"] = {
        "type": "tabs",
        "title": "What followed a US stock market record, by the share of industries above their 200-day average",
        "subtitle": "Days the market's total return closed at a record, 1927 to 2024, and the year after each",
        "source": SOURCE,
        "note": [
            f"{len(records):,} record days, of which {int(by_group['days'].iloc[:2].sum())} had fewer than 80% of the industries above their 200-day average. Records come in clusters, so the days are far from independent: they fall into a few dozen separate episodes.",
            f"Grouped by calendar year, the gap in the chance of a fall between records with fewer and more than 80% of the industries above their average has a t-value of {t_crash:.1f}, and the gap in the return over the next year one of {t_after:.1f}, at the edge of what could be chance.",
            "The last record counted is in December 2024, because each needs a full year of returns after it.",
        ],
        "tabs": [
            {"label": "Chance of a 20% fall", "type": "bar", "x": labels, "series": [{"name": "Fell 20% or more within a year", "data": [round(v, 3) for v in crash]}], "format": "percent"},
            {"label": "Return over the next year", "type": "bar", "x": labels, "series": [{"name": "Average return over the next year", "data": [round(v, 3) for v in after]}], "format": "percent"},
        ],
    }

    # 4. sensitivity: two periods, a stricter cut-off and a 100-day average
    def split(frame, threshold, column="Share"):
        narrow = frame[frame[column] < threshold]
        broad = frame[frame[column] >= threshold]
        return (narrow["Fall"] <= -0.2).mean(), (broad["Fall"] <= -0.2).mean(), len(narrow)

    with_100 = records.join(breadth(industries, 100).rename("Share 100")).dropna(subset=["Share 100"])
    checks = {
        "1927 to 1989": split(records.loc[:"1989-12-31"], NARROW),
        "1990 to 2024": split(records.loc["1990-01-01":], NARROW),
        "Cut-off of 70%": split(records, 0.7),
        "100-day average": split(with_100, NARROW, "Share 100"),
    }
    order = list(checks)
    charts["brd-periods"] = {
        "type": "bar",
        "title": "Chance of a 20% fall within a year after a narrow and a broad US stock market record",
        "subtitle": "Record days of the market's total return, 1927 to 2024, by period, cut-off and moving average",
        "source": SOURCE,
        "note": [
            f"Narrow: fewer than 80% of the 49 industries above their 200-day average on the record day ({checks['1927 to 1989'][2]} days before 1990, {checks['1990 to 2024'][2]} from 1990), fewer than 70% in the third pair ({checks['Cut-off of 70%'][2]} days) and fewer than 80% above their 100-day average in the fourth ({checks['100-day average'][2]} days). Broad: all other record days.",
        ],
        "x": order,
        "series": [
            {"name": "Narrow", "data": [round(checks[k][0], 3) for k in order]},
            {"name": "Broad", "data": [round(checks[k][1], 3) for k in order]},
        ],
        "format": "percent",
    }

    # the classic signal: an advance-decline line of the 49 industries, and when it peaked before each top
    line = ((industries > 0).sum(axis=1) - (industries < 0).sum(axis=1)).cumsum()
    leads = {d.date(): (d - line.loc[d - pd.DateOffset(years=2) : d].idxmax()).days for d in top_dates}

    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")

    # numbers for the text
    print("tops", [d.date() for d in top_dates])
    print("share at tops", at_tops.round(2).to_dict())
    print("tops narrow (<80%)", (at_tops < NARROW).sum(), "of", len(at_tops), "median at tops", round(at_tops.median(), 3))
    print("typical at records", round(typical, 3), "records", len(records), records.index[0].date(), records.index[-1].date())
    print(by_group.round(3))
    print("all records crash", round(crash[-1], 3), "after", round(after[-1], 3))
    print("narrow <80% crash", round(split(records, NARROW)[0], 3), "broad", round(split(records, NARROW)[1], 3))
    n = records[records["Share"] < NARROW]
    b = records[records["Share"] >= NARROW]
    print("narrow after", round(n["After"].mean(), 3), "broad after", round(b["After"].mean(), 3), "narrow not crash share", round(1 - (n["Fall"] <= -0.2).mean(), 3))
    print("checks", {k: tuple(round(float(x), 3) for x in v) for k, v in checks.items()})
    print("AD leads (days)", leads, "a month or more:", sum(v > 30 for v in leads.values()), "same day:", sum(v == 0 for v in leads.values()))
    print("2000: industries down", int((year_2000 < 0).sum()), "market", round(market_2000, 3))
    print("2007 share at top", round(share["2007-10-09"], 3), "2000", round(share["2000-03-24"], 3))
    # the whole market at any day
    print("t", round(t_crash, 2), round(t_after, 2))
    print("any day crash", round((data["Fall"] <= -0.2).mean(), 3))


if __name__ == "__main__":
    build()
