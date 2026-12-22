"""The charts of /articles/sector-rotation-business-cycle.

Writes assets/data/article-charts/sector-rotation-business-cycle.json and nothing else. Everything comes through the
Finance Toolkit:

- the monthly returns of Kenneth French's 12 US industry portfolios, value-weighted, from July 1926
  (`get_fama_and_french_portfolios`; the 12-industry set is requested as `portfolios="industries_12"` in
  toolkit-gaps.md, so this script adds its file to the Toolkit's own loader until the option is public);
- the market return, Mkt-RF plus RF, from French's factors (`get_factor_returns`);
- the NBER recession months (`Economics.get_recession_indicator`), 1 from the month after a peak through the trough.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sector-rotation-business-cycle.py

A recession's return is each portfolio compounded over its recession months. The defensive basket is the equal-weighted
average of consumer non-durables (staples), health care and utilities, rebalanced monthly. The NBER announcement dates
are those of the Business Cycle Dating Committee's announcements page.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "sector-rotation-business-cycle"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Kenneth R. French Data Library, 12 industry portfolios; NBER business cycle dates; data to 31 December 2025"
NAMES = {
    "NoDur": "Consumer staples",
    "Hlth": "Health care",
    "Shops": "Retail",
    "Utils": "Utilities",
    "Chems": "Chemicals",
    "Telcm": "Telecom",
    "BusEq": "Technology",
    "Money": "Finance",
    "Durbl": "Consumer durables",
    "Manuf": "Manufacturing",
    "Enrgy": "Energy",
    "Other": "Other",
}
DEFENSIVE = ["NoDur", "Hlth", "Utils"]
# NBER announcements (month of the peak announcement, month of the trough announcement), from 1980
ANNOUNCED = {
    "1980-02": ("1980-06", "1981-07"),
    "1981-08": ("1982-01", "1983-07"),
    "1990-08": ("1991-05", "1992-12"),
    "2001-04": ("2001-12", "2003-07"),
    "2008-01": ("2008-12", "2010-09"),
    "2020-03": ("2020-06", "2021-07"),
}


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def comp(returns):
    return (1 + returns).prod() - 1


def load():
    from financetoolkit import Economics, Toolkit
    from financetoolkit.performance import performance_model

    performance_model.FAMA_AND_FRENCH_PORTFOLIOS.setdefault("industries_12", "12_Industry_Portfolios_daily_CSV.zip")
    toolkit = Toolkit(["SPY"], start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    sectors = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_12", period="monthly")
    factors = toolkit.performance.get_factor_returns(period="monthly")
    recession = Economics(start_date="1926-01-01", end_date="2025-12-31").get_recession_indicator()["United States"]
    for frame in (sectors, factors):
        frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")
    market = factors["Mkt-RF"] + factors["RF"]
    return sectors.loc[:"2025-12"], market.loc[:"2025-12"], factors["RF"].loc[:"2025-12"], recession.reindex(sectors.index).fillna(0)


def episodes(recession):
    found, start = [], None
    for month, value in recession.items():
        if value == 1 and start is None:
            start = month
        if value == 0 and start is not None:
            found.append((start, month - 1))
            start = None
    return found


def label(start, end):
    return str(start.year) if start.year == end.year else f"{start.year}-{str(end.year)[2:]}"


def main():
    sectors, market, rf, recession = load()
    defensive = sectors[DEFENSIVE].mean(axis=1)
    found = episodes(recession)
    labels = [label(s, e) for s, e in found]

    # each sector against the market in each recession
    gaps = pd.DataFrame({lab: sectors.loc[s:e].apply(comp) - comp(market.loc[s:e]) for lab, (s, e) in zip(labels, found)}).T
    mean_gap = gaps.mean().sort_values(ascending=False)
    hits = (gaps > 0).sum()
    defensive_gap = pd.Series({lab: comp(defensive.loc[s:e]) - comp(market.loc[s:e]) for lab, (s, e) in zip(labels, found)})
    defensive_ret = pd.Series({lab: comp(defensive.loc[s:e]) for lab, (s, e) in zip(labels, found)})
    market_ret = pd.Series({lab: comp(market.loc[s:e]) for lab, (s, e) in zip(labels, found)})

    # is it only low beta? the gap the basket's market beta predicts, and the rest
    excess_market = market - rf
    beta = np.cov(defensive - rf, excess_market)[0, 1] / excess_market.var()
    predicted = rf + beta * excess_market
    beta_gap = pd.Series({lab: comp(predicted.loc[s:e]) - comp(market.loc[s:e]) for lab, (s, e) in zip(labels, found)})
    design = np.column_stack([np.ones(len(market)), excess_market.values, recession.values])
    target = (defensive - rf).values
    coef, *_ = np.linalg.lstsq(design, target, rcond=None)
    resid = target - design @ coef
    se = np.sqrt(np.diag(resid.var(ddof=3) * np.linalg.inv(design.T @ design)))
    in_recession = recession == 1
    gap_month = defensive - market

    # the year after the trough
    after = pd.DataFrame({lab: sectors.loc[e + 1 : e + 12].apply(comp) - comp(market.loc[e + 1 : e + 12]) for lab, (s, e) in zip(labels, found)}).T
    after_market = pd.Series({lab: comp(market.loc[e + 1 : e + 12]) for lab, (s, e) in zip(labels, found)})
    after_median = after.median().sort_values(ascending=False)
    without = after.drop(["1929-33", "2020"])

    # where the market bottomed, for recessions in which it fell at least a tenth from its high
    level = (1 + market).cumprod()
    lows = {}
    for lab, (s, e) in zip(labels, found):
        top = level.loc[s - 12 : e].idxmax()
        low = level.loc[top : e + 12].idxmin()
        fall = level[low] / level[top] - 1
        if fall <= -0.10:
            lows[lab] = {"fall": r(fall), "low vs trough (months)": (low - e).n}
    paths = {}
    for lab, (s, e) in zip(labels, found):
        if lab in lows:
            window = level.loc[e - 12 : e + 12]
            paths[lab] = (window / level[e] * 100).values
    path = pd.DataFrame(paths, index=range(-12, 13)).median(axis=1)

    # with hindsight against after the NBER announcements, from 1980
    timing = {}
    for lab, (s, e) in zip(labels, found):
        key = str(s)
        if key in ANNOUNCED:
            a, b = (pd.Period(x, "M") for x in ANNOUNCED[key])
            timing[lab] = {
                "Hindsight": comp(defensive.loc[s:e]) - comp(market.loc[s:e]),
                "Announced": comp(defensive.loc[a:b]) - comp(market.loc[a:b]),
                "Market, announced": comp(market.loc[a:b]),
                "Peak announced after (months)": (a - (s - 1)).n,
                "Trough announced after (months)": (b - e).n,
            }
    timing = pd.DataFrame(timing).T

    # a rotation with perfect knowledge of the NBER dates
    years = len(market) / 12
    rotation = market.where(~in_recession, defensive)
    real_time = market.copy()
    for a, b in ANNOUNCED.values():
        real_time.loc[pd.Period(a, "M") : pd.Period(b, "M")] = defensive.loc[pd.Period(a, "M") : pd.Period(b, "M")]
    since = slice("1980-01", "2025-12")
    years_since = len(market.loc[since]) / 12

    def cagr(x, n):
        return (1 + x).prod() ** (1 / n) - 1

    summary = {
        "Recessions": labels,
        "Mean gap in a recession": {NAMES[k]: r(v, 3) for k, v in mean_gap.items()},
        "Recessions ahead": {NAMES[k]: int(v) for k, v in hits.items()},
        "Defensive gap": {k: r(v, 3) for k, v in defensive_gap.items()},
        "Defensive ahead": int((defensive_gap > 0).sum()),
        "Defensive ahead before 1990 / from 1990": [int((defensive_gap.iloc[:12] > 0).sum()), int((defensive_gap.iloc[12:] > 0).sum())],
        "Defensive mean / median gap": [r(defensive_gap.mean(), 3), r(defensive_gap.median(), 3)],
        "Defensive mean gap without 1929-33": r(defensive_gap.drop("1929-33").mean(), 3),
        "Market in recessions: rose in, median": [int((market_ret > 0).sum()), r(market_ret.median(), 3)],
        "1929-33 defensive, market": [r(defensive_ret["1929-33"], 3), r(market_ret["1929-33"], 3)],
        "2008-09 defensive, market": [r(defensive_ret["2008-09"], 3), r(market_ret["2008-09"], 3)],
        "Defensive beta": r(beta, 2),
        "Beta-predicted gap, mean": r(beta_gap.mean(), 3),
        "Gap left after beta, mean; ahead": [r((defensive_gap - beta_gap).mean(), 3), int(((defensive_gap - beta_gap) > 0).sum())],
        "Recession dummy a year, t-value": [r(coef[2] * 12, 3), r(coef[2] / se[2], 1)],
        "Defensive minus market a year, recessions / expansions / all": [
            r(gap_month[in_recession].mean() * 12, 3),
            r(gap_month[~in_recession].mean() * 12, 3),
            r(gap_month.mean() * 12, 4),
        ],
        "Compound a year 1926-2025, defensive / market": [r(cagr(defensive, years)), r(cagr(market, years))],
        "Year after trough, median gap": {NAMES[k]: r(v, 3) for k, v in after_median.items()},
        "Year after trough, mean gap": {NAMES[k]: r(v, 3) for k, v in after.mean().sort_values().items()},
        "Year after trough, ahead": {NAMES[k]: int(v) for k, v in (after > 0).sum().items()},
        "Year after trough without 1929-33 and 2020, mean, ahead": {NAMES[k]: [r(without[k].mean(), 3), int((without[k] > 0).sum())] for k in ["Durbl", "NoDur", "Utils", "Hlth"]},
        "Defensive year after trough mean, median, ahead": [r(after[DEFENSIVE].mean(axis=1).mean(), 3), r(after[DEFENSIVE].mean(axis=1).median(), 3), int((after[DEFENSIVE].mean(axis=1) > 0).sum())],
        "Market year after trough": {k: r(v, 3) for k, v in after_market.items()},
        "Market lows (fall of a tenth or more)": lows,
        "Median months low before trough": float(np.median([v["low vs trough (months)"] for v in lows.values()])),
        "Timing": {k: {c: r(v, 3) for c, v in row.items()} for k, row in timing.iterrows()},
        "Timing means hindsight / announced": [r(timing["Hindsight"].mean(), 3), r(timing["Announced"].mean(), 3)],
        "Rotation a year 1926-2025, market / perfect": [r(cagr(market, years)), r(cagr(rotation, years))],
        "Rotation a year 1980-2025, market / perfect / announced": [
            r(cagr(market.loc[since], years_since)),
            r(cagr(rotation.loc[since], years_since)),
            r(cagr(real_time.loc[since], years_since)),
        ],
        "Switches": 2 * len(found),
    }
    print(json.dumps(summary, indent=1))

    order = list(mean_gap.index)
    charts = {
        "srb-recession": {
            "type": "tabs",
            "title": "US sectors against the market in recessions",
            "tabs": [
                {
                    "label": "Average gap",
                    "type": "hbar",
                    "title": "Sector return minus the market in the average recession",
                    "subtitle": "Return over each recession minus the whole US market, percentage points, average of 16 NBER recessions, 1926 to 2020",
                    "source": SOURCE,
                    "format": "percent",
                    "x": [NAMES[k] for k in order],
                    "series": [{"name": "Gap to the market", "data": [r(mean_gap[k]) for k in order]}],
                },
                {
                    "label": "Recessions ahead",
                    "type": "hbar",
                    "title": "Recessions in which a sector beat the market",
                    "subtitle": "Number of the 16 NBER recessions from 1926 to 2020 in which the sector returned more than the whole US market",
                    "source": SOURCE,
                    "format": "amount",
                    "x": [NAMES[k] for k in hits.sort_values(ascending=False).index],
                    "series": [{"name": "Recessions ahead", "data": [int(v) for v in hits.sort_values(ascending=False)]}],
                },
            ],
            "note": [
                "Value-weighted returns of Kenneth French's 12 industry portfolios, with dividends. Consumer staples is his consumer non-durables group: food, drink, tobacco, clothing and household goods. Retail includes wholesale and some services; Other holds mines, construction, transport, hotels and entertainment.",
                "A recession runs from the month after the NBER peak to the trough month. The market is every US listed stock weighted by its value (French's Mkt-RF plus the Treasury bill rate).",
            ],
        },
        "srb-each": {
            "type": "tabs",
            "title": "Defensive sectors and the market in each US recession",
            "tabs": [
                {
                    "label": "Gap to the market",
                    "type": "bar",
                    "title": "Defensive sectors minus the market in each US recession",
                    "subtitle": "Return of staples, health care and utilities at equal weights minus the whole US market, percentage points, NBER recessions, 1926 to 2020",
                    "source": SOURCE,
                    "format": "percent",
                    "x": labels,
                    "series": [{"name": "Defensive sectors minus the market", "data": [r(v) for v in defensive_gap]}],
                },
                {
                    "label": "Returns",
                    "type": "bar",
                    "title": "Return of defensive sectors and the market in each US recession",
                    "subtitle": "Total return over each NBER recession, 1926 to 2020",
                    "source": SOURCE,
                    "format": "percent",
                    "x": labels,
                    "series": [
                        {"name": "Defensive sectors", "data": [r(v) for v in defensive_ret]},
                        {"name": "Whole market", "data": [r(v) for v in market_ret]},
                    ],
                },
            ],
            "note": [
                "Defensive sectors are consumer staples, health care and utilities at equal weights, rebalanced every month. The 2020 recession lasted two months.",
                f"The basket moved about {beta:.2f} times as much as the market. Its market beta alone predicts a gap of {beta_gap.mean() * 100:.1f} points in the average recession, against the {defensive_gap.mean() * 100:.1f} points it gained (t-value of the recession effect {coef[2] / se[2]:.1f}, monthly regression on the market, 1926 to 2025).",
            ],
        },
        "srb-recovery": {
            "type": "tabs",
            "title": "US sectors and the market after recessions ended",
            "tabs": [
                {
                    "label": "Year after the trough",
                    "type": "hbar",
                    "title": "Sector return minus the market in the year after a recession ended",
                    "subtitle": "Return in the 12 months after the NBER trough minus the whole US market, percentage points, median of 16 recessions, 1927 to 2021",
                    "source": SOURCE,
                    "format": "percent",
                    "x": [NAMES[k] for k in after_median.index],
                    "series": [{"name": "Gap to the market", "data": [r(v) for v in after_median]}],
                },
                {
                    "label": "Market around the trough",
                    "type": "line",
                    "title": "The US market around the end of a recession",
                    "subtitle": "Whole US market with dividends, trough month = 100, months from the NBER trough, median of the 8 recessions in which it fell at least a tenth, 1929 to 2020",
                    "source": SOURCE,
                    "format": "number",
                    "xname": "Months from the end of the recession",
                    "x": [str(m) for m in path.index],
                    "series": [{"name": "Whole market", "data": [r(v, 1) for v in path]}],
                    "markers": [{"x": "0", "label": "Recession ends"}],
                },
            ],
            "note": [
                "Medians, because two recoveries carry the averages: consumer durables beat the market by 164 points in the year from March 1933 and by 148 points in the year from April 2020. Without those two years the average lead of durables is 12 points, and they were ahead in 12 of the other 14.",
                "The eight recessions with a fall of at least a tenth from the market's high: 1929-33, 1937-38, 1957-58, 1970, 1973-75, 2001, 2008-09 and 2020.",
            ],
        },
        "srb-timing": {
            "type": "bar",
            "title": "Defensive sectors against the market: hindsight and the NBER announcements",
            "subtitle": "Return of staples, health care and utilities minus the whole US market, percentage points, from the peak to the trough and from the announcement of the peak to that of the trough, recessions from 1980",
            "source": SOURCE,
            "format": "percent",
            "x": list(timing.index),
            "series": [
                {"name": "Hindsight dates", "data": [r(v) for v in timing["Hindsight"]]},
                {"name": "Announcement dates", "data": [r(v) for v in timing["Announced"]]},
            ],
            "note": [
                "The NBER's Business Cycle Dating Committee announces peaks and troughs months after they happen. Announcement dates means from the month the peak was announced to the month the trough was announced; the committee's announcements page starts in 1979.",
                "The peak was announced 4 to 12 months after it happened, the trough 8 to 21 months after. In two of the six recessions, 1990-91 and 2020, the start was announced after the recession had already ended.",
            ],
        },
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")


if __name__ == "__main__":
    main()
