"""The charts of /articles/downside-beta.

Writes assets/data/article-charts/downside-beta.json and nothing else. Everything comes through the Finance Toolkit:

- the S&P 500 members on 31 December 1990 (`Discovery.get_index_constituents`), kept when they were added on or
  before that date, were not removed before 2026 and have daily prices on at least 99% of the trading days
  from January 1991 to December 2025 (FinancialModelingPrep, needs an API key in FINANCIAL_MODELING_PREP_KEY);
- their beta on the days the S&P 500 rose and on the days it fell (`Toolkit.performance.get_bull_bear_beta`,
  yearly and over the whole period) and their ordinary beta (`get_beta`);
- Kenneth French's 49 value-weighted US industry portfolios, the market factor and the one-month Treasury bill,
  daily from July 1926 (`Toolkit.performance.get_fama_and_french_portfolios`, `get_factor_returns`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/downside-beta.py

Downside (bear) beta is the slope of a share's daily excess return on the market's daily excess return over the days
the market's excess return was below zero; upside (bull) beta the same over the days it was above zero. For the
industries the same split is made on French's market factor. The gap is downside minus upside beta.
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

SLUG = "downside-beta"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ["FINANCIAL_MODELING_PREP_KEY"]
PRICES = "Daily prices via FinancialModelingPrep (S&P 500 members and S&P 500 index); data to 31 December 2025"
FRENCH = "Kenneth R. French, Data Library (49 industry portfolios, market factor, daily); data to 31 December 2025"
GROUPS = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
NAMED = {"SLB": "Schlumberger", "HAL": "Halliburton", "OXY": "Occidental", "ORCL": "Oracle", "WMT": "Walmart",
         "PCAR": "Paccar"}
NAMED_IND = {"PerSv": "Personal services", "Paper": "Paper", "Books": "Printing", "ElcEq": "Electrical equipment",
             "Autos": "Autos", "Steel": "Steel", "Util": "Utilities", "Food": "Food"}
LABELLED_IND = {"PerSv", "ElcEq", "Food"}
LABEL_POS = {"OXY": "bottom", "HAL": "left", "PCAR": "bottom"}


def r(x, digits=3):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def tstat(s):
    s = s.dropna()
    return s.mean() / s.std() * np.sqrt(len(s))


def split_betas(excess, market):
    """Ordinary, downside and upside beta of every column, each over the days it has a return."""
    out = {}
    for name, s in excess.items():
        both = pd.concat([s, market], axis=1, keys=["s", "m"]).dropna()
        if len(both) < 100:
            continue
        down, up = both[both["m"] < 0], both[both["m"] > 0]
        out[name] = {
            "beta": both["s"].cov(both["m"]) / both["m"].var(),
            "bear": down["s"].cov(down["m"]) / down["m"].var(),
            "bull": up["s"].cov(up["m"]) / up["m"].var(),
        }
    return pd.DataFrame(out).T


def carry(gap):
    """Five equal groups on the gap of one year, and the same groups' gap in the next year."""
    rows = []
    years = list(gap.index)
    for y0, y1 in zip(years[:-1], years[1:]):
        p = pd.DataFrame({"before": gap.loc[y0], "after": gap.loc[y1]}).dropna()
        p["group"] = pd.qcut(p["before"].rank(method="first"), 5, labels=False)
        rows.append(p)
    p = pd.concat(rows)
    return p.groupby("group")[["before", "after"]].mean()


def persistence(a, b):
    """Average cross-sectional correlation of a in one year with b in the next."""
    years = list(a.index)
    return float(np.nanmean([a.loc[y0].corr(b.loc[y1]) for y0, y1 in zip(years[:-1], years[1:])]))


def forecast_error(a, b):
    """Mean absolute error of a in one year as the forecast of b in the next."""
    years = list(a.index)
    return float(np.nanmean([(a.loc[y0] - b.loc[y1]).abs().mean() for y0, y1 in zip(years[:-1], years[1:])]))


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

yearly = toolkit.performance.get_bull_bear_beta(period="yearly")
yearly.index = yearly.index.year
yearly = yearly.loc[1991:2025]
bear_y = yearly.xs("Bear Beta", axis=1, level=1)[tickers].astype(float)
bull_y = yearly.xs("Bull Beta", axis=1, level=1)[tickers].astype(float)
beta_y = toolkit.performance.get_beta(period="yearly")
beta_y.index = beta_y.index.year
beta_y = beta_y.loc[1991:2025, tickers].astype(float)

# the whole period, 1991 to 2025, from the same excess returns the Toolkit uses
full_tk = Toolkit(tickers, api_key=API_KEY, start_date="1991-01-02", end_date="2025-12-31",
                  benchmark_ticker="^GSPC", progress_bar=False)
full = full_tk.performance.get_bull_bear_beta(period="all")
full = full.iloc[-1] if isinstance(full, pd.DataFrame) else full
full = full.unstack() if isinstance(full.index, pd.MultiIndex) else full
full = full[["Bull Beta", "Bear Beta"]].astype(float).loc[tickers]
full["gap"] = full["Bear Beta"] - full["Bull Beta"]
print(full.sort_values("gap").round(2).iloc[[0, 1, 2, -3, -2, -1]])
print("shares: average bear", r(full["Bear Beta"].mean()), "bull", r(full["Bull Beta"].mean()),
      "share with bear above bull", r((full["gap"] > 0).mean(), 2))

gap_y = bear_y - bull_y
share_carry = carry(gap_y)
share_stats = {
    "gap persistence": persistence(gap_y, gap_y),
    "bear persistence": persistence(bear_y, bear_y),
    "beta persistence": persistence(beta_y, beta_y),
    "beta -> next bear": persistence(beta_y, bear_y),
    "error bear -> bear": forecast_error(bear_y, bear_y),
    "error beta -> bear": forecast_error(beta_y, bear_y),
}
print("shares", {k: r(v) for k, v in share_stats.items()})
print(share_carry.round(3))

# --- the industries -------------------------------------------------------------------------------------------------
french = Toolkit(["SPY"], benchmark_ticker=None)
industries = french.performance.get_fama_and_french_portfolios("industries_49").loc[:"2025-12-31"]
factors = french.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
excess = industries.mask(industries <= -0.99).sub(factors["RF"], axis=0)
market = factors["Mkt-RF"]
excess.index = excess.index.to_timestamp()
market.index = excess.index
rf = factors["RF"].copy()
rf.index = excess.index

ind_full = split_betas(excess, market)
ind_full["gap"] = ind_full["bear"] - ind_full["bull"]
print("industries: average bear", r(ind_full["bear"].mean()), "bull", r(ind_full["bull"].mean()))

ind_years = {}
for y in range(1927, 2026):
    e, m = excess[excess.index.year == y], market[market.index.year == y]
    e = e.loc[:, e.notna().mean() > 0.9]
    ind_years[y] = split_betas(e, m)
ind_bear = pd.DataFrame({y: v["bear"] for y, v in ind_years.items()}).T
ind_bull = pd.DataFrame({y: v["bull"] for y, v in ind_years.items()}).T
ind_beta = pd.DataFrame({y: v["beta"] for y, v in ind_years.items()}).T
ind_gap = ind_bear - ind_bull
ind_carry = carry(ind_gap)
ind_stats = {
    "gap persistence": persistence(ind_gap, ind_gap),
    "bear persistence": persistence(ind_bear, ind_bear),
    "beta persistence": persistence(ind_beta, ind_beta),
    "beta -> next bear": persistence(ind_beta, ind_bear),
    "error bear -> bear": forecast_error(ind_bear, ind_bear),
    "error beta -> bear": forecast_error(ind_beta, ind_bear),
}
print("industries", {k: r(v) for k, v in ind_stats.items()})
print(ind_carry.round(3))

# yearly return above the Treasury bill of each industry
total = excess.add(rf, axis=0)
growth = (1 + total).groupby(total.index.year).prod(min_count=200)
bill = (1 + rf).groupby(rf.index.year).prod()
above_bill = growth.div(bill, axis=0) - 1


def sort_returns(betas, lag, first):
    out = {}
    for y in range(first, 2026):
        s = betas.loc[y - lag].dropna()
        ret = above_bill.loc[y].reindex(s.index).dropna()
        s = s.reindex(ret.index)
        out[y] = ret.groupby(pd.qcut(s.rank(method="first"), 5, labels=False)).mean()
    return pd.DataFrame(out).T


same = sort_returns(ind_bear, 0, 1927)
before = sort_returns(ind_bear, 1, 1928)
spread_same, spread_before = same[4] - same[0], before[4] - before[0]
print("same year", (same.mean() * 100).round(1).tolist(), r(spread_same.mean()), "t", r(tstat(spread_same), 2))
print("year before", (before.mean() * 100).round(1).tolist(), r(spread_before.mean()), "t", r(tstat(spread_before), 2))
for a, z in [(1928, 2005), (2006, 2025)]:
    print("  year before", a, z, r(spread_before.loc[a:z].mean()), "t", r(tstat(spread_before.loc[a:z]), 2),
          "| same year", r(spread_same.loc[a:z].mean()), "t", r(tstat(spread_same.loc[a:z]), 2))
same_beta = sort_returns(ind_beta, 0, 1927)
print("same year, ordinary beta", r((same_beta[4] - same_beta[0]).mean()))

# split points: zero, the market's average day of the year, the worst fifth of days
for split in ("mean", "worst fifth"):
    bears = {}
    for y in range(1927, 2026):
        e, m = excess[excess.index.year == y], market[market.index.year == y]
        e = e.loc[:, e.notna().mean() > 0.9]
        cut = m.mean() if split == "mean" else m.quantile(0.2)
        d = m < cut
        bears[y] = e[d].apply(lambda s: s.cov(m[d]) / m[d].var())
    bears = pd.DataFrame(bears).T
    s0, s1 = sort_returns(bears, 0, 1927), sort_returns(bears, 1, 1928)
    print("split", split, "same year", r((s0[4] - s0[0]).mean()), "t", r(tstat(s0[4] - s0[0]), 2),
          "year before", r((s1[4] - s1[0]).mean()), "t", r(tstat(s1[4] - s1[0]), 2))

# one share, year by year
slb = pd.DataFrame({"bear": bear_y["SLB"], "bull": bull_y["SLB"], "beta": beta_y["SLB"]})
print("Schlumberger", slb.round(2).T.to_string())

# --- the charts -----------------------------------------------------------------------------------------------------
line = [[0.2, 0.2], [1.8, 1.8]]
share_points = []
for t in tickers:
    p = {"name": NAMED.get(t, t), "x": r(full.loc[t, "Bull Beta"], 2), "y": r(full.loc[t, "Bear Beta"], 2)}
    if t not in NAMED:
        p["label"] = False
    if t in LABEL_POS:
        p["pos"] = LABEL_POS[t]
    share_points.append(p)
ind_points = []
for t in ind_full.index:
    p = {"name": NAMED_IND.get(t, t), "x": r(ind_full.loc[t, "bull"], 2), "y": r(ind_full.loc[t, "bear"], 2)}
    if t not in LABELLED_IND:
        p["label"] = False
    ind_points.append(p)
highlight = [i for i, t in enumerate(tickers) if t in ("SLB", "HAL", "OXY")]

charts = {
    "dnb-scatter": {
        "type": "tabs",
        "title": "Beta on the days the market fell against beta on the days it rose",
        "source": f"{PRICES}; {FRENCH}",
        "note": [
            "Each point is one share or industry. Beta on falling days is the slope of its daily return above the risk-free rate on the market's over the days the market fell; beta on rising days the same over the days it rose. Points on the line moved with the market by as much in both directions.",
            f"The shares are the {len(tickers)} S&P 500 members of December 1990 that were not removed from the index before 2026 and have daily prices for the whole period, measured against the S&P 500 index. The industries are Kenneth French's value-weighted portfolios against his market factor, each over the years it has returns.",
        ],
        "tabs": [
            {"label": f"{len(tickers)} S&P 500 shares, 1991 to 2025", "type": "scatter",
             "subtitle": "Beta from daily returns, 1991 to 2025", "xname": "Beta on rising days",
             "yname": "Beta on falling days", "xformat": "ratio", "yformat": "ratio", "highlight": highlight,
             "curve": line, "points": share_points},
            {"label": "49 US industries, 1926 to 2025", "type": "scatter",
             "subtitle": "Beta from daily returns, July 1926 to 2025", "xname": "Beta on rising days",
             "yname": "Beta on falling days", "xformat": "ratio", "yformat": "ratio", "curve": line,
             "points": ind_points},
        ],
    },
    "dnb-carry": {
        "type": "tabs",
        "title": "Gap between beta on falling and on rising days, in the year of sorting and the next year",
        "source": f"{PRICES}; {FRENCH}",
        "note": [
            "Every year the shares (or industries) are sorted into five equal groups on their beta on falling days minus their beta on rising days, both from that year's daily returns. The bars are each group's average gap in that year and in the year after, averaged over all years: 34 pairs of years for the shares, 98 for the industries.",
            "A positive gap means a share moved more with the market when it fell than when it rose.",
        ],
        "tabs": [
            {"label": f"{len(tickers)} S&P 500 shares", "type": "bar", "format": "ratio",
             "subtitle": "Average gap by group, beta from daily returns, 1991 to 2025", "x": GROUPS,
             "series": [{"name": "Year of sorting", "data": [r(v, 2) for v in share_carry["before"]]},
                        {"name": "Next year", "data": [r(v, 2) for v in share_carry["after"]]}]},
            {"label": "49 US industries", "type": "bar", "format": "ratio",
             "subtitle": "Average gap by group, beta from daily returns, 1927 to 2025", "x": GROUPS,
             "series": [{"name": "Year of sorting", "data": [r(v, 2) for v in ind_carry["before"]]},
                        {"name": "Next year", "data": [r(v, 2) for v in ind_carry["after"]]}]},
        ],
    },
    "dnb-slb": {
        "type": "line",
        "format": "ratio",
        "title": "Schlumberger's beta on falling days, on rising days and over all days",
        "subtitle": "Beta against the S&P 500 index from each calendar year's daily returns, 1991 to 2025",
        "source": PRICES,
        "note": [
            "Each value uses one calendar year of daily returns: about 125 falling days and 125 rising days. Beta on falling and rising days is measured on returns above the 10-year Treasury yield, the Finance Toolkit's default; ordinary beta on plain returns.",
        ],
        "x": [str(y) for y in slb.index],
        "series": [{"name": "Falling days", "data": [r(v, 2) for v in slb["bear"]]},
                   {"name": "Rising days", "data": [r(v, 2) for v in slb["bull"]]},
                   {"name": "All days", "data": [r(v, 2) for v in slb["beta"]]}],
        "directLabels": False,
    },
    "dnb-sort": {
        "type": "bar",
        "format": "percent",
        "title": "Return of US industries by their beta on falling days",
        "subtitle": "Average yearly return above the Treasury bill by group, 1927 to 2025",
        "source": FRENCH,
        "note": [
            "Every year the industries with returns on almost every day are sorted into five equal groups on their beta on the days the market fell, from that year's daily returns (1927 to 2025) or from the year before's (1928 to 2025). The bars are each group's average yearly return above the one-month Treasury bill, equally weighted across the industries in the group and averaged over the years.",
            f"Highest minus lowest group: {r(spread_same.mean() * 100, 1)} percentage points a year when the beta is from the same year (t-value {r(tstat(spread_same), 1)}), and {r(spread_before.mean() * 100, 1)} points when it is from the year before (t-value {r(tstat(spread_before), 1)}), a difference that could simply be chance.",
        ],
        "x": GROUPS,
        "series": [{"name": "Beta from the year before", "data": [r(v, 4) for v in before.mean()]},
                   {"name": "Beta from the same year", "data": [r(v, 4) for v in same.mean()]}],
    },
}

OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
print("wrote", OUTPUT)
