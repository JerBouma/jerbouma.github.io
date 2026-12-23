"""The charts of /articles/beta-stability.

Writes assets/data/article-charts/beta-stability.json and nothing else. Everything comes through the Finance Toolkit:

- the S&P 500 members on 31 December 1990 (`Discovery.get_index_constituents`), kept when they were added on or
  before that date, were not removed before 2026 and have daily prices on at least 99% of the trading days
  from January 1991 to December 2025 (FinancialModelingPrep, needs an API key in FINANCIAL_MODELING_PREP_KEY);
- their five-year betas against the S&P 500 index from 1,260 daily returns (`Toolkit.performance.get_beta` with
  period="daily", rolling=1260) and from 60 monthly returns (period="monthly", rolling=60);
- Kenneth French's 49 value-weighted US industry portfolios, the market factor and the one-month Treasury bill,
  daily from July 1926 (`Toolkit.performance.get_fama_and_french_portfolios`, `get_factor_returns`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/beta-stability.py

Blume (1971) regressed the betas of one period on those of the period before. Here every share (or industry) gives
one pair of betas for each two consecutive five-year windows, 1991-1995 to 2021-2025 for the shares and 1931-1935 to
2021-2025 for the industries. Each beta is measured against the average of its own window, so a shift of the
average itself doesn't count, and "share of the gap closed" is 1 minus the slope of the later distance on the
earlier one: the part of a beta's distance from the average that was gone five years later.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "beta-stability"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ["FINANCIAL_MODELING_PREP_KEY"]
PRICES = "Daily prices via FinancialModelingPrep (S&P 500 members and S&P 500 index); data to 31 December 2025"
FRENCH = "Kenneth R. French, Data Library (49 industry portfolios, market factor, daily); data to 31 December 2025"
ENDS = list(range(1995, 2026, 5))
NAMES = {"WMT": "Walmart", "ORCL": "Oracle", "XOM": "Exxon Mobil"}
INDUSTRIES = {"Util": "Utilities", "Hardw": "Computers", "Food": "Food products"}
GROUPS = ["Lowest", "Second", "Middle", "Fourth", "Highest"]


def r(x, digits=3):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def year_end(betas):
    """The beta on the last trading day of 1995, 2000, ..., 2025: the five years up to that day."""
    betas = betas.copy()
    betas.index = betas.index.to_timestamp()
    last = betas.groupby(betas.index.year).tail(1)
    last.index = last.index.year
    return last.loc[ENDS]


def pairs(windows):
    """Every (beta in a window, beta in the next window) pair, with the window it started in."""
    rows = []
    for start, end in zip(windows.index[:-1], windows.index[1:]):
        both = pd.DataFrame({"before": windows.loc[start], "after": windows.loc[end]}).dropna()
        both["window"] = start
        both["mean_before"] = both["before"].mean()
        both["mean_after"] = both["after"].mean()
        rows.append(both)
    return pd.concat(rows)


def slope(p):
    """Slope of the distance to the window's average in the next window on that in the window before."""
    x = p["before"] - p["mean_before"]
    y = p["after"] - p["mean_after"]
    return (x * y).sum() / (x * x).sum()


def groups(p):
    """Within each window, five equal groups on the beta of that window, averaged over all windows."""
    p = p.copy()
    p["group"] = p.groupby("window")["before"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    return p.groupby("group")[["before", "after"]].mean()


def errors(p):
    """Mean absolute error of forecasts of the next window's beta: the last beta, pulled a quarter, a third or
    half of the way towards 1 or towards the average of the window, and 1 or the average for every share."""
    out = {"Last beta": (p["after"] - p["before"]).abs().mean()}
    for k in (0.25, 1 / 3, 0.5):
        out[f"{k:.2f} towards 1"] = (p["after"] - ((1 - k) * p["before"] + k)).abs().mean()
        out[f"{k:.2f} towards the average"] = (p["after"] - ((1 - k) * p["before"] + k * p["mean_before"])).abs().mean()
    out["1 for every share"] = (p["after"] - 1).abs().mean()
    return {name: round(float(v), 3) for name, v in out.items()}


# --- the shares --------------------------------------------------------------------------------------------------
discovery = Discovery(api_key=API_KEY)
members = discovery.get_index_constituents("S&P 500", date="1990-12-31")
added = pd.to_datetime(members["Date Added"], errors="coerce")
removed = pd.to_datetime(members["Date Removed"], errors="coerce")
members = members[(added <= "1990-12-31") & (removed.isna() | (removed > "2025-12-31"))]

toolkit = Toolkit(list(members.index), api_key=API_KEY, start_date="1990-01-02", end_date="2025-12-31",
                  benchmark_ticker="^GSPC", progress_bar=False)
returns = toolkit.get_historical_data(period="daily")["Return"]
covered = returns.loc["1991-01-02":].drop(columns="Benchmark").notna().mean()
tickers = sorted(covered[covered >= 0.99].index)
print(len(members), "members added by 1990 and not removed before 2026,", len(tickers), "with full daily prices")
print("left out:", sorted(set(members.index) - set(tickers)))

daily = toolkit.performance.get_beta(period="daily", rolling=1260, rounding=None)[tickers]
monthly = toolkit.performance.get_beta(period="monthly", rolling=60, rounding=None)[tickers]
monthly.index = monthly.index.to_timestamp(how="end").to_period("D")
stock_windows = year_end(daily)
stock_monthly = year_end(monthly)

stock_pairs = pairs(stock_windows)
monthly_pairs = pairs(stock_monthly)
b = slope(stock_pairs)
print(f"shares, daily: slope {b:.3f}, share of gap closed {1 - b:.2f}, n={len(stock_pairs)}")
bm = slope(monthly_pairs)
print(f"shares, monthly: slope {bm:.3f}, share of gap closed {1 - bm:.2f}")
print("average beta of the shares per window", stock_windows.mean(axis=1).round(2).to_dict())
print("errors daily", errors(stock_pairs))
print("errors monthly", errors(monthly_pairs))
print("median absolute change, daily", round((stock_pairs["after"] - stock_pairs["before"]).abs().median(), 2),
      "monthly", round((monthly_pairs["after"] - monthly_pairs["before"]).abs().median(), 2))
for t, name in NAMES.items():
    print(name, stock_windows[t].round(2).tolist())

# measurement noise: the standard error of each five-year daily beta, against the change that was measured
stock_returns = returns[tickers]
market = returns["Benchmark"]
noise, change = [], []
for end in ENDS:
    window = stock_returns.loc[f"{end - 4}-01-01":f"{end}-12-31"]
    m = market.loc[window.index]
    se = {}
    for t in tickers:
        d = pd.concat([window[t], m], axis=1).dropna()
        beta = d.cov().iloc[0, 1] / d.iloc[:, 1].var()
        resid = d.iloc[:, 0] - d.iloc[:, 0].mean() - beta * (d.iloc[:, 1] - d.iloc[:, 1].mean())
        se[t] = np.sqrt(resid.var() / ((len(d) - 2) * d.iloc[:, 1].var()))
    noise.append(pd.Series(se))
noise = pd.DataFrame(noise, index=ENDS)
noise_change = np.sqrt(noise.pow(2) + noise.pow(2).shift(1)).iloc[1:]
measured_change = stock_windows.diff().iloc[1:]
print("spread of the change from noise alone", round(float(np.sqrt((noise_change.stack() ** 2).mean())), 3),
      "measured spread of the change", round(float(measured_change.stack().std()), 3))

# --- the industries ----------------------------------------------------------------------------------------------
french = Toolkit(["SPY"], benchmark_ticker=None)
industries = french.performance.get_fama_and_french_portfolios("industries_49", rounding=None).loc[:"2025-12-31"]
factors = french.performance.get_factor_returns(["Mkt-RF", "RF"], rounding=None).loc[:"2025-12-31"]
industries = industries.mask(industries <= -0.99)
excess = industries.sub(factors["RF"], axis=0)
market_excess = factors["Mkt-RF"]

industry_windows = {}
for end in range(1935, 2026, 5):
    x = excess.loc[f"{end - 4}-01-01":f"{end}-12-31"]
    m = market_excess.loc[x.index]
    industry_windows[end] = x.apply(lambda s: s.cov(m) / m.var() if s.notna().mean() > 0.99 else np.nan)
industry_windows = pd.DataFrame(industry_windows).T
industry_pairs = pairs(industry_windows)
bi = slope(industry_pairs)
print(f"industries: slope {bi:.3f}, share of gap closed {1 - bi:.2f}, n={len(industry_pairs)}")
before = industry_pairs[industry_pairs["window"] < 1970]
after = industry_pairs[industry_pairs["window"] >= 1970]
print("industries, windows up to 1966-1970: share closed", round(1 - slope(before), 3),
      "| from 1966-1970 on:", round(1 - slope(after), 3))
print("errors industries", errors(industry_pairs))
for c, name in INDUSTRIES.items():
    print(name, industry_windows[c].round(2).tolist())

# rolling five-year industry betas, once a year at the year end
rolling_industry = {}
for c in INDUSTRIES:
    cov = excess[c].rolling(1260).cov(market_excess)
    rolling_industry[c] = cov / market_excess.rolling(1260).var()
rolling_industry = pd.DataFrame(rolling_industry)
rolling_industry.index = rolling_industry.index.to_timestamp()
rolling_industry = rolling_industry.groupby(rolling_industry.index.year).tail(1)
rolling_industry.index = rolling_industry.index.year
rolling_industry = rolling_industry.loc[1931:2025].dropna()

# --- charts ------------------------------------------------------------------------------------------------------
charts = {}

sg, ig = groups(stock_pairs), groups(industry_pairs)
print("groups shares", sg.round(2).values.tolist(), "groups industries", ig.round(2).values.tolist())
charts["bst-sort"] = {
    "type": "tabs",
    "title": "Beta in the five years of sorting and in the next five years",
    "source": PRICES + "; " + FRENCH,
    "note": [
        "Every five years the shares (or industries) are sorted into five equal groups on their beta over the five "
        "years up to that point. The bars are the average beta of each group in those five years and in the five "
        "years that followed, averaged over all the times they were sorted: six for the shares, from 1991-1995 "
        "against 1996-2000 to 2016-2020 against 2021-2025, and 18 for the industries, from 1931-1935 on.",
        "Betas are measured on daily returns: the shares against the S&P 500 index, the industries above the "
        "Treasury bill against French's market factor above the bill. The shares are the "
        f"{len(tickers)} S&P 500 members of December 1990 that were not removed from the index before 2026 and "
        "have daily prices for the whole period.",
    ],
    "tabs": [
        {"label": f"{len(tickers)} S&P 500 shares, 1991 to 2025", "type": "bar", "format": "ratio",
         "subtitle": "Average five-year beta by group, daily returns, 1991 to 2025",
         "x": GROUPS, "series": [{"name": "Five years of sorting", "data": [r(v, 2) for v in sg["before"]]},
                                 {"name": "Next five years", "data": [r(v, 2) for v in sg["after"]]}]},
        {"label": "49 industries, 1931 to 2025", "type": "bar", "format": "ratio",
         "subtitle": "Average five-year beta by group, daily returns, 1931 to 2025",
         "x": GROUPS, "series": [{"name": "Five years of sorting", "data": [r(v, 2) for v in ig["before"]]},
                                 {"name": "Next five years", "data": [r(v, 2) for v in ig["after"]]}]},
    ],
}

monthly_index = daily.index.to_timestamp()
month_end = daily.copy()
month_end.index = monthly_index
month_end = month_end.groupby(month_end.index.to_period("M")).tail(1)
month_end.index = month_end.index.to_period("M").astype(str)
month_end = month_end.loc["1995-12":"2025-12"]
average = month_end.mean(axis=1)
markers = [{"x": "2000-03", "label": "Dot-com peak"}, {"x": "2008-09", "label": "Lehman"}]
charts["bst-roll"] = {
    "type": "tabs",
    "title": "Five-year beta of S&P 500 shares",
    "source": PRICES,
    "note": [
        "The beta over the 1,260 trading days (about five years) up to the end of each month, from daily returns "
        "against the S&P 500 index, so the first value covers January 1991 to December 1995. A beta of 1 means a "
        "share moved one for one with the index.",
        f"The average is the plain average of the {len(tickers)} S&P 500 members of December 1990 that were not "
        "removed from the index before 2026. Because the index itself is an average of its members weighted by size, "
        "the betas of the largest members average 1, and a group of older companies can average less when the "
        "largest companies move differently.",
    ],
    "tabs": [
        {"label": "Three shares", "type": "line", "format": "ratio",
         "subtitle": "Beta over the prior 1,260 trading days, daily returns, month ends, 1995 to 2025",
         "x": list(month_end.index), "markers": markers,
         "series": [{"name": name, "data": [r(v, 2) for v in month_end[t]]} for t, name in NAMES.items()]},
        {"label": f"Average of {len(tickers)} shares", "type": "line", "format": "ratio",
         "subtitle": "Average beta over the prior 1,260 trading days, daily returns, month ends, 1995 to 2025",
         "x": list(month_end.index), "markers": markers,
         "series": [{"name": "Average beta", "data": [r(v, 2) for v in average]}]},
    ],
}
print("average beta at", {k: round(float(average.loc[k]), 2) for k in ["1995-12", "2000-12", "2010-12", "2020-12", "2025-12"]},
      "min", average.idxmin(), round(float(average.min()), 2))

charts["bst-ind"] = {
    "type": "line",
    "title": "Five-year beta of three US industries",
    "subtitle": "Beta over the prior 1,260 trading days, daily returns above the Treasury bill, year ends, 1931 to 2025",
    "source": FRENCH,
    "format": "ratio",
    "x": [str(y) for y in rolling_industry.index],
    "markers": [{"x": "1971", "label": "Blume's paper"}],
    "series": [{"name": name, "data": [r(v, 2) for v in rolling_industry[c]]} for c, name in INDUSTRIES.items()],
    "note": [
        "Kenneth French's value-weighted industry portfolios: utilities (Util), computers (Hardw) and food products "
        "(Food). The beta is the covariance of the industry's daily return above the one-month Treasury bill with "
        "that of the market over the prior 1,260 trading days, divided by the variance of the market's.",
        f"Over all 49 industries and 18 pairs of five-year windows, an industry's distance from the average beta of "
        f"its window shrank by {1 - bi:.0%} over the next five years (slope {bi:.2f}). In the windows up to 1966-1970 "
        f"it shrank by {1 - slope(before):.0%}, from 1966-1970 on by {1 - slope(after):.0%}.",
    ],
}

steps = sorted(stock_pairs["window"].unique())
closed_daily = [1 - slope(stock_pairs[stock_pairs["window"] == w]) for w in steps]
closed_monthly = [1 - slope(monthly_pairs[monthly_pairs["window"] == w]) for w in steps]
print("closed daily", np.round(closed_daily, 2), "monthly", np.round(closed_monthly, 2))
charts["bst-freq"] = {
    "type": "bar",
    "title": "Share of the gap to the average beta closed five years later",
    "subtitle": f"{len(tickers)} S&P 500 shares, five-year betas from daily and from monthly returns, 1991 to 2025",
    "source": PRICES,
    "format": "percent",
    "x": [f"{w - 4}-{str(w)[2:]} to {w + 1}-{str(w + 5)[2:]}" for w in steps],
    "series": [{"name": "Daily returns", "data": [r(v) for v in closed_daily]},
               {"name": "Monthly returns", "data": [r(v) for v in closed_monthly]}],
    "note": [
        "For each pair of five-year windows, one minus the slope of a regression of the shares' betas in the later "
        "window on their betas in the earlier one, each measured from the average of its own window: the part of "
        "a beta's distance from the average that was gone five years later. Daily betas use the 1,260 daily returns of each window, monthly betas its 60 monthly "
        "returns.",
        f"Over all six pairs together the daily betas closed {1 - b:.0%} of the gap and the monthly betas {1 - bm:.0%}. "
        "Measurement error alone would have moved a daily five-year beta by about "
        f"{float(np.sqrt((noise_change.stack() ** 2).mean())):.2f} between windows, against a measured spread of "
        f"the change of {float(measured_change.stack().std()):.2f}.",
    ],
}

OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
print("wrote", OUTPUT)
