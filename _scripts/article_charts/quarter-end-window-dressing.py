"""The charts of /articles/quarter-end-window-dressing.

Writes assets/data/article-charts/quarter-end-window-dressing.json and nothing else. Daily index prices come through
the Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start
later; Kenneth French's daily factors come through the Finance Toolkit as well (needs the FMP key in
FINANCIAL_MODELING_PREP_API_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/quarter-end-window-dressing.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "quarter-end-window-dressing"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_RUT = "FTSE Russell, Russell 2000, and S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
SOURCE_REGIONS = "Kenneth French Data Library, Fama/French research factors for the US and international regions (daily), data to 31 December 2025"
QUARTER_MONTHS = [3, 6, 9, 12]
REGIONS = {"United States": "United States", "Europe": "Europe", "Japan": "Japan", "Asia Pacific ex Japan": "Asia Pacific ex Japan"}


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def welch_t(a, b) -> float:
    a, b = pd.Series(a).dropna(), pd.Series(b).dropna()
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def to_dates(frame):
    frame = frame.copy()
    if isinstance(frame.index, pd.PeriodIndex):
        frame.index = frame.index.to_timestamp()
    return frame


def month_end_days(returns: pd.Series) -> pd.DataFrame:
    """Each trading day with its place around the turn of the month.

    `day` is 0 on the last trading day of a month, -1 to -4 on the four days before it and 1 to 5 on the first five
    trading days of the next month. `month` is the month that ends, so the first days of April belong to March and
    the quarter. `year` is the year of that month, so the first days of January 1991 count with December 1990.
    """
    returns = returns.dropna()
    frame = pd.DataFrame({"r": returns})
    month = frame.index.to_period("M")
    from_end = frame.groupby(month).cumcount(ascending=False)
    from_start = frame.groupby(month).cumcount()
    frame["day"] = np.where(from_start < 5, from_start + 1, np.where(from_end < 5, -from_end, np.nan))
    ending = np.where(from_start < 5, month - 1, month)
    frame["month"] = [p.month for p in ending]
    frame["year"] = [p.year for p in ending]
    frame["quarter"] = frame["month"].isin(QUARTER_MONTHS)
    return frame


def between(frame: pd.DataFrame, start: int, end: int) -> pd.DataFrame:
    return frame[(frame["year"] >= start) & (frame["year"] <= end)]


def quarter_gap(frame: pd.DataFrame, day: int = 0, months=QUARTER_MONTHS):
    """Average on one day around the month end at quarter-ends against other month-ends."""
    rows = frame[frame["day"] == day]
    quarter = rows[rows["month"].isin(months)]["r"]
    other = rows[~rows["month"].isin(QUARTER_MONTHS)]["r"]
    return quarter.mean(), other.mean(), welch_t(quarter, other), len(quarter)


def window_returns(frame: pd.DataFrame, days) -> pd.DataFrame:
    """Compound return over a set of days around each month end, one row per month that ends."""
    rows = frame[frame["day"].isin(days)]
    grouped = rows.groupby(["year", "month"])["r"].apply(lambda r: (1 + r).prod() - 1).reset_index()
    grouped["quarter"] = grouped["month"].isin(QUARTER_MONTHS)
    return grouped


# --- data -------------------------------------------------------------------------------------------------------

toolkit = Toolkit(["^GSPC", "^RUT"], start_date="1952-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)
daily = to_dates(toolkit.get_historical_data(period="daily")["Return"])
sp500 = daily["^GSPC"].loc["1953-01-01":"2025-12-31"]
russell_gap = (daily["^RUT"] - daily["^GSPC"]).loc["1987-09-11":"2025-12-31"].dropna()

factor_toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1926-07-01", end_date="2025-12-31", rounding=None)
factors = to_dates(factor_toolkit.performance.get_factor_returns(["SMB", "MOM"])).loc[:"2025-12-31"]
regional = {}
for name, region in REGIONS.items():
    frame = to_dates(factor_toolkit.performance.get_factor_returns(["SMB"], region=region)).loc["1990-07-01":"2025-12-31"]
    regional[name] = month_end_days(frame["SMB"])

charts = {}

# --- 1. the S&P 500 on the last day of the quarter --------------------------------------------------------------

sp = month_end_days(sp500)
periods = [(1953, 1990), (1991, 2002), (2003, 2025)]
labels = ["1953 to 1990", "1991 to 2002", "2003 to 2025"]
index_rows = [quarter_gap(between(sp, a, b)) for a, b in periods]
whole = quarter_gap(between(sp, 1953, 2025))
print("S&P 500 last day, quarter vs other month-ends:", [(round(q * 100, 3), round(o * 100, 3), round(t, 2)) for q, o, t, n in index_rows], "1953-2025", round(whole[0] * 100, 3), round(whole[1] * 100, 3), round(whole[2], 2))
market_factors = to_dates(factor_toolkit.performance.get_factor_returns(["Mkt-RF", "RF"])).loc[:"2025-12-31"]
market = month_end_days(market_factors["Mkt-RF"] + market_factors["RF"])
market_whole = quarter_gap(between(market, 1926, 2025))
print("French market last day 1926-2025:", round(market_whole[0] * 100, 3), round(market_whole[1] * 100, 3), round(market_whole[2], 2))
charts["qed-index"] = {
    "type": "bar",
    "title": "S&P 500 return on the last trading day of the quarter and of other months",
    "subtitle": "Average daily price return on the last trading day of March, June, September and December and on the last trading day of the other eight months, in %, by period, 1953 to 2025",
    "x": labels,
    "format": "percent",
    "series": [
        {"name": "Last day of a quarter", "data": values([r[0] for r in index_rows])},
        {"name": "Last day of other months", "data": values([r[1] for r in index_rows])},
    ],
    "source": SOURCE_SP,
    "note": [
        f"Over 1953 to 2025 as a whole the S&P 500 rose {whole[0] * 100:.2f}% on the average last day of a quarter and {whole[1] * 100:.2f}% on the last day of other months (t-value {whole[2]:.1f}). In none of the three periods is the gap larger than chance would give (t-values {', '.join(f'{r[2]:.1f}' for r in index_rows)}).",
        f"The test starts in 1953 because the New York Stock Exchange traded on Saturdays until 1952 and Yahoo Finance's history has no Saturdays, so the last trading day of some months would be wrong. Kenneth French's US market return, with dividends and Saturdays, gives the same picture from 1926 to 2025: {market_whole[0] * 100:.2f}% against {market_whole[1] * 100:.2f}%.",
    ],
}

# --- 2. small minus large around the turn of the month -----------------------------------------------------------

rut = month_end_days(russell_gap)
day_labels = ["4 days before", "3 days before", "2 days before", "Day before", "Last day", "Next day", "2nd day after", "3rd day after", "4th day after", "5th day after"]
tabs = []
for (a, b) in [(1988, 2002), (2003, 2025)]:
    window = between(rut, a, b)
    table = window.groupby(["day", "quarter"])["r"].mean().unstack()
    tabs.append({
        "label": f"{a} to {b}",
        "type": "bar",
        "title": "Russell 2000 minus S&P 500 around the end of the month",
        "subtitle": f"Average daily price return of the Russell 2000 minus that of the S&P 500, on the five days up to and the five days after the last trading day of the month, in percentage points, {a} to {b}",
        "x": day_labels,
        "format": "percent",
        "series": [
            {"name": "End of a quarter", "data": values(table[True])},
            {"name": "End of other months", "data": values(table[False])},
        ],
    })
    last, nxt = quarter_gap(window, 0), quarter_gap(window, 1)
    print(f"Russell minus S&P {a}-{b}: last day {last[0] * 100:.3f} vs {last[1] * 100:.3f} t {last[2]:.2f}; next day {nxt[0] * 100:.3f} vs {nxt[1] * 100:.3f} t {nxt[2]:.2f}")
r_old_last, r_old_next = quarter_gap(between(rut, 1988, 2002), 0), quarter_gap(between(rut, 1988, 2002), 1)
r_new_last, r_new_next = quarter_gap(between(rut, 2003, 2025), 0), quarter_gap(between(rut, 2003, 2025), 1)
charts["qed-days"] = {
    "type": "tabs",
    "title": "Small against large US companies around the end of the month",
    "tabs": tabs,
    "source": SOURCE_RUT,
    "note": [
        "The Russell 2000 holds the 2,000 companies below the largest 1,000 in the US market; the S&P 500 holds 500 of the largest. Both are price indices without dividends, so the gap is the daily return of small companies over large ones. The days after a quarter-end are the first days of January, April, July and October.",
        f"From 1988 to 2002 the gap on the last day of a quarter was {r_old_last[0] * 100:.2f} points against {r_old_last[1] * 100:.2f} at other month-ends (t-value {r_old_last[2]:.1f}), and on the next day {r_old_next[0] * 100:.2f} against {r_old_next[1] * 100:.2f} (t-value {r_old_next[2]:.1f}). From 2003 to 2025 the last day gave {r_new_last[0] * 100:.2f} against {r_new_last[1] * 100:.2f} (t-value {r_new_last[2]:.1f}) and the next day {r_new_next[0] * 100:.2f} against {r_new_next[1] * 100:.2f} (t-value {r_new_next[2]:.1f}).",
    ],
}

# --- 3. the small-company jump over time (SMB) ------------------------------------------------------------------

smb = month_end_days(factors["SMB"].loc["1963-07-01":])
last_days = smb[smb["day"] == 0]
years = list(range(1967, 2026))
quarter_line, other_line = [], []
for year in years:
    window = last_days[(last_days["year"] > year - 5) & (last_days["year"] <= year)]
    quarter_line.append(window[window["quarter"]]["r"].mean())
    other_line.append(window[~window["quarter"]]["r"].mean())
smb_rows = {f"{a}-{b}": (quarter_gap(between(smb, a, b), 0), quarter_gap(between(smb, a, b), 1)) for a, b in [(1963, 1990), (1991, 2002), (2003, 2025), (2013, 2025)]}
for k, (l, n) in smb_rows.items():
    print(f"SMB {k}: last {l[0] * 100:.3f} vs {l[1] * 100:.3f} t {l[2]:.2f}; next {n[0] * 100:.3f} vs {n[1] * 100:.3f} t {n[2]:.2f}")
# the change after 2002 in one regression: last days of all months, quarter-end x after 2002, robust standard errors
regression = last_days[last_days["year"] >= 1963].copy()
regression["Quarter"] = regression["quarter"].astype(float)
regression["After 2002"] = (regression["year"] > 2002).astype(float)
regression["Quarter after 2002"] = regression["Quarter"] * regression["After 2002"]
change = {}
for split in [2000, 2002, 2004]:
    regression["After"] = (regression["year"] > split).astype(float)
    regression["Quarter after"] = regression["Quarter"] * regression["After"]
    fit = sm.OLS(regression["r"], sm.add_constant(regression[["Quarter", "After", "Quarter after"]])).fit(cov_type="HC1")
    change[split] = (fit.params["Quarter after"], fit.tvalues["Quarter after"])
print("Change of the quarter-end gap after split year:", {k: (round(v[0] * 100, 3), round(v[1], 2)) for k, v in change.items()})
charts["qed-trend"] = {
    "type": "line",
    "title": "Small minus large US companies on the last trading day of the month",
    "subtitle": "Average daily return of Fama and French's small-minus-big factor on the last trading day of quarter months and of other months, over the five years to each year, in %, 1967 to 2025",
    "x": [str(y) for y in years],
    "format": "percent",
    "series": [
        {"name": "Last day of a quarter", "data": values(quarter_line)},
        {"name": "Last day of other months", "data": values(other_line)},
    ],
    "markers": [{"x": "2002", "label": "Study published"}],
    "source": SOURCE_FRENCH,
    "note": [
        "Small minus big (SMB) is the daily return of a portfolio of small US companies minus one of large companies, built by Fama and French from all shares on the NYSE, AMEX and NASDAQ. It starts in July 1963. Each point averages the last trading days of the five years up to that year, so 2002 covers 1998 to 2002.",
        f"The drop after 2002 is too large to be chance: the quarter-end gap shrank by {-change[2002][0] * 100:.2f} percentage points (t-value {change[2002][1]:.1f}, a regression on the last days of all months from 1963 with robust standard errors), and by {-change[2000][0] * 100:.2f} and {-change[2004][0] * 100:.2f} points with the split put in 2000 or 2004.",
        f"In the 2020s the line for quarter-ends sits above the other one mostly because small companies did badly on the last day of other months; on the last day of a quarter they gained {smb_rows['2013-2025'][0][0] * 100:.2f}% on average from 2013 to 2025.",
    ],
}

# --- 4. other regions -------------------------------------------------------------------------------------------

region_rows = {name: quarter_gap(between(frame, 1990, 2025)) for name, frame in regional.items()}
region_next = {name: quarter_gap(between(frame, 1990, 2025), 1) for name, frame in regional.items()}
for name in REGIONS:
    l, n = region_rows[name], region_next[name]
    print(f"{name} 1990-2025: last {l[0] * 100:.3f} vs {l[1] * 100:.3f} t {l[2]:.2f}; next {n[0] * 100:.3f} vs {n[1] * 100:.3f} t {n[2]:.2f}")
region_old = {name: quarter_gap(between(frame, 1990, 2002)) for name, frame in regional.items()}
charts["qed-regions"] = {
    "type": "bar",
    "title": "Small minus large companies on the last trading day of the month, by region",
    "subtitle": "Average daily return of the small-minus-big factor on the last trading day of quarter months and of other months, in US dollars, in %, July 1990 to 2025",
    "x": list(REGIONS),
    "format": "percent",
    "series": [
        {"name": "Last day of a quarter", "data": values([region_rows[n][0] for n in REGIONS])},
        {"name": "Last day of other months", "data": values([region_rows[n][1] for n in REGIONS])},
    ],
    "source": SOURCE_REGIONS,
    "note": [
        "Fama and French build the regional factors the same way as the US one, from the shares of each region's developed markets, in US dollars; they start in July 1990. Europe covers 16 markets, Asia Pacific ex Japan Australia, Hong Kong, New Zealand and Singapore.",
        "t-values of the gap between quarter-ends and other month-ends: " + ", ".join(f"{n} {region_rows[n][2]:.1f}" for n in REGIONS) + ". On the day after a quarter-end: " + ", ".join(f"{n} {region_next[n][2]:.1f}" for n in REGIONS) + ".",
    ],
}

# --- 5. winners minus losers in the last week of the quarter (MOM) -------------------------------------------------

mom = month_end_days(factors["MOM"].loc["1927-01-01":])
mom_week = window_returns(mom, [-4, -3, -2, -1, 0])
mom_periods = [(1927, 1990), (1991, 2002), (2003, 2025)]
mom_rows = []
for a, b in mom_periods:
    w = mom_week[(mom_week["year"] >= a) & (mom_week["year"] <= b)]
    quarter = w[w["month"].isin([3, 6, 9])]["r"]
    other = w[~w["quarter"]]["r"]
    december = w[w["month"] == 12]["r"]
    mom_rows.append((quarter.mean(), other.mean(), welch_t(quarter, other), december.mean()))
    print(f"MOM last 5 days {a}-{b}: Mar/Jun/Sep {quarter.mean() * 100:.3f} vs other {other.mean() * 100:.3f} t {welch_t(quarter, other):.2f}; Dec {december.mean() * 100:.3f}")
for a, b, skip in [(2003, 2012, []), (2013, 2025, []), (2003, 2025, [2008, 2009])]:
    w = mom_week[(mom_week["year"] >= a) & (mom_week["year"] <= b) & ~mom_week["year"].isin(skip)]
    quarter, other = w[w["month"].isin([3, 6, 9])]["r"], w[~w["quarter"]]["r"]
    print(f"MOM last 5 days {a}-{b} without {skip}: {quarter.mean() * 100:.3f} vs {other.mean() * 100:.3f} t {welch_t(quarter, other):.2f}")
charts["qed-momentum"] = {
    "type": "bar",
    "title": "Past winners minus past losers in the last week of the month",
    "subtitle": "Average return of Fama and French's momentum factor over the last five trading days of March, June and September and of the months that don't end a quarter, in %, by period, 1927 to 2025",
    "x": ["1927 to 1990", "1991 to 2002", "2003 to 2025"],
    "format": "percent",
    "series": [
        {"name": "Last week of March, June, September", "data": values([r[0] for r in mom_rows])},
        {"name": "Last week of other months", "data": values([r[1] for r in mom_rows])},
    ],
    "source": SOURCE_FRENCH,
    "note": [
        "The momentum factor is the return of US shares that rose most over the past year (leaving out the last month) minus those that fell most. December is left out of the quarter-ends because selling losers to book a loss for tax before the year ends, and their rebound in January, drive the factor at the turn of the year whatever fund managers report.",
        "t-values of the gap between the quarter-end weeks and other months: " + ", ".join(f"{a} to {b} {r[2]:.1f}" for (a, b), r in zip(mom_periods, mom_rows)) + ".",
    ],
}

# --- 6. checks: June, December, two days, the reversal ------------------------------------------------------------

def checks(a: int, b: int) -> list:
    frame = between(smb, a, b)
    all_q = quarter_gap(frame, 0)
    no_jd = quarter_gap(frame, 0, months=[3, 9])
    two = window_returns(frame, [-1, 0])
    two_gap = two[two["quarter"]]["r"].mean() - two[~two["quarter"]]["r"].mean()
    two_t = welch_t(two[two["quarter"]]["r"], two[~two["quarter"]]["r"])
    pair = window_returns(frame, [0, 1])
    pair_gap = pair[pair["quarter"]]["r"].mean() - pair[~pair["quarter"]]["r"].mean()
    pair_t = welch_t(pair[pair["quarter"]]["r"], pair[~pair["quarter"]]["r"])
    out = [(all_q[0] - all_q[1], all_q[2]), (no_jd[0] - no_jd[1], no_jd[2]), (two_gap, two_t), (pair_gap, pair_t)]
    print(f"Checks {a}-{b}:", [(round(g * 100, 3), round(t, 2)) for g, t in out])
    return out


check_old, check_new = checks(1991, 2002), checks(2003, 2025)
check_first = checks(1963, 1990)
charts["qed-checks"] = {
    "type": "bar",
    "title": "Small minus large companies at quarter-ends against other month-ends, four ways",
    "subtitle": "Average return of the small-minus-big factor at the end of a quarter minus at the end of other months, in percentage points, 1991 to 2002 and 2003 to 2025",
    "x": ["Last day", "Last day, March and September only", "Last two days", "Last day and next day together"],
    "format": "percent",
    "series": [
        {"name": "1991 to 2002", "data": values([g for g, t in check_old])},
        {"name": "2003 to 2025", "data": values([g for g, t in check_new])},
    ],
    "source": SOURCE_FRENCH,
    "note": [
        "Each bar is the average at quarter-ends minus the average at the end of the other eight months. March and September only leaves out June, when FTSE Russell rebuilt its US indices, and December, the end of the tax year. The last day and the next day together show what was left after the reversal.",
        "t-values: " + "; ".join(f"{lab} {o[1]:.1f} and {n[1]:.1f}" for lab, o, n in zip(["last day", "March and September", "last two days", "last and next day"], check_old, check_new)) + " (1991 to 2002 and 2003 to 2025).",
        f"From 1963 to 1990 the last day gave {check_first[0][0] * 100:.2f} points and the last and next day together {check_first[3][0] * 100:.2f}, as small companies kept rising on the first day of January.",
    ],
}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
print("wrote", OUTPUT)
