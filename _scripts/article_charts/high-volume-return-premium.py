"""The charts of /articles/high-volume-return-premium.

Writes assets/data/article-charts/high-volume-return-premium.json and nothing else. The members of the S&P 500
at every month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's
Discovery module, so companies that left the index later are included while they were members. Their daily
returns and volumes come from FinancialModelingPrep through the Toolkit:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/high-volume-return-premium.py

The prices are the same as those of the liquidity-premium-stocks article, fetched in groups of 40 and kept in
CACHE (outside the repository), so a second run only redoes the calculations.

A member has a high-volume day when that day's volume is among the 5 highest of the 50 trading days ending
with it, and a low-volume day when it is among the 5 lowest (the top and bottom tenth of the window). Returns
are measured from the close of that day. A company that leaves the data before the end of the window counts
as cash at zero for the remaining days, so the companies that disappear are not dropped.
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

SLUG = "high-volume-return-premium"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("LIQUIDITY_CACHE", "/root/.cache/website-tools/liquidity-premium"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members and their daily prices and volumes via FinancialModelingPrep; data to 31 December 2025"
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
PRICE_ERRORS = [("1997-02-19", "VZ"), ("1995-05-22", "AN")]
WINDOW, TOP = 50, 5
PUBLISHED = "2001-06-30"  # Journal of Finance 56(3), June 2001
PERIODS = {"Before": ("1991-01-01", PUBLISHED), "After": ("2001-07-01", "2025-12-31")}
LABELS = {"Before": "1991 to June 2001", "After": "July 2001 to 2025"}
COST = 0.001  # per trade, one way
MIN_NAMES = 10


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def members_by_month() -> dict:
    path = CACHE / "members.json"
    if path.exists():
        return json.loads(path.read_text())
    discovery = Discovery(api_key=KEY)
    members = {}
    for month in pd.period_range("1989-12", "2025-11", freq="M"):
        date = month.to_timestamp(how="end").strftime("%Y-%m-%d")
        members[str(month)] = list(discovery.get_index_constituents("S&P 500", date=date).index)
    path.write_text(json.dumps(members))
    return members


def prices(tickers: list) -> dict:
    parts = []
    for i in range(0, len(tickers), 40):
        path = CACHE / f"px_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1988-12-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            historical = toolkit.get_historical_data(period="daily")
            pd.to_pickle({k: historical[k].astype("float32") for k in ["Return", "Close", "Volume"]}, path)
        parts.append(pd.read_pickle(path))

    def combine(key):
        x = pd.concat([p[key] for p in parts], axis=1).astype("float64")
        x = x.loc[:, ~x.columns.duplicated()]
        if hasattr(x.index, "to_timestamp"):
            x.index = x.index.to_timestamp()
        return x.sort_index()

    return {key: combine(key) for key in ["Return", "Volume"]}


def clean(data: dict):
    """Drop holidays, reused tickers and price errors (the same rules as the liquidity-premium-stocks article)."""
    returns = data["Return"].drop(columns=[t for t in BORROWED if t in data["Return"].columns])
    returns = returns.loc["1988-12-01":"2025-12-31"]
    returns = returns[~((returns == 0).sum(axis=1) > 0.9 * returns.notna().sum(axis=1))]
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
    returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
    for day, ticker in PRICE_ERRORS:
        if ticker in returns.columns:
            returns.loc[day, ticker] = np.nan
    volume = data["Volume"].reindex_like(returns)
    return returns, volume.where((volume > 0) & returns.notna())


def membership(index, columns, members) -> pd.DataFrame:
    """Members at the previous month-end, for every day."""
    month = index.to_period("M")
    mem = pd.DataFrame(False, index=index, columns=columns)
    for m in month.unique():
        names = [c for c in members.get(str(m - 1), []) if c in columns]
        mem.loc[month == m, names] = True
    return mem


def newey_west_t(x: pd.Series, lags: int) -> float:
    x = x.dropna()
    e = (x - x.mean()).values
    n = len(e)
    v = e @ e / n
    for lag in range(1, lags + 1):
        v += 2 * (1 - lag / (lags + 1)) * (e[lag:] @ e[:-lag]) / n
    return float(x.mean() / np.sqrt(v / n))


def in_period(index, name):
    a, b = PERIODS[name]
    return (index >= pd.Timestamp(a)) & (index <= pd.Timestamp(b))


def weekly_gap(returns, volume, mem, window):
    """The same test on weeks: a week's average daily volume against the window of weeks ending with it, held four weeks."""
    week = returns.index.to_period("W-FRI")
    days = returns.notna().groupby(week).sum()
    wret = ((1 + returns.fillna(0)).groupby(week).prod() - 1).where(days > 0)
    wvol = (volume.groupby(week).sum(min_count=1) / days.where(days > 0)).where(volume.notna().groupby(week).sum() == days)
    wmem = mem.groupby(week).first()
    top = max(1, round(window / 10))
    rank = wvol.rolling(window, min_periods=window).rank()
    full = wvol.notna().rolling(window).sum() == window
    high, low = (rank > window - top) & full, (rank <= top) & full
    base = wmem & full & wret.notna().shift(-1, fill_value=False)
    level = (1 + wret.fillna(0)).cumprod()
    ahead = level.shift(-4) / level - 1
    gap = pd.DataFrame({"H": ahead.where(base & high).mean(axis=1), "L": ahead.where(base & low).mean(axis=1), "nh": (base & high).sum(axis=1), "nl": (base & low).sum(axis=1)})
    gap = gap.iloc[:-5]
    gap = gap[(gap.nh >= MIN_NAMES) & (gap.nl >= MIN_NAMES)]
    starts = gap.index.start_time
    gap.index = starts
    return {name: (gap.H - gap.L)[in_period(starts, name)] for name in PERIODS}


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    members = members_by_month()
    tickers = sorted({t for names in members.values() for t in names})
    returns, volume = clean(prices(tickers))
    mem = membership(returns.index, returns.columns, members)

    # high- and low-volume days: the top and bottom tenth of the 50 days ending with the day
    rank = volume.rolling(WINDOW, min_periods=WINDOW).rank()
    full = volume.notna().rolling(WINDOW).sum() == WINDOW
    high, low = (rank > WINDOW - TOP) & full, (rank <= TOP) & full
    base = mem & full & returns.notna().shift(-1, fill_value=False)
    normal = base & ~high & ~low
    nh, nl = (base & high).sum(axis=1), (base & low).sum(axis=1)

    # formation days from 1991 with 50 trading days after them and at least ten names in each group
    days = returns.index
    ok = (days >= pd.Timestamp("1991-01-01")) & (np.arange(len(days)) < len(days) - 50) & (nh >= MIN_NAMES).values & (nl >= MIN_NAMES).values
    level = (1 + returns.fillna(0)).cumprod()  # a company that leaves the data is cash from then on
    path = {}
    for h in range(1, 51):
        ahead = level.shift(-h) / level - 1
        path[h] = pd.DataFrame({"H": ahead.where(base & high).mean(axis=1), "L": ahead.where(base & low).mean(axis=1), "N": ahead.where(normal).mean(axis=1)})[ok]
    formation = path[1].index

    stats = {"formation_days": {name: int(in_period(formation, name).sum()) for name in PERIODS}, "names": {name: (float(nh[formation][in_period(formation, name)].mean()), float(nl[formation][in_period(formation, name)].mean())) for name in PERIODS}}
    gaps, charts = {}, {}
    for name in PERIODS:
        sel = in_period(formation, name)
        gaps[name] = {
            "high_vs_others": [float((path[h].H - path[h].N)[sel].mean()) for h in range(1, 51)],
            "low_vs_others": [float((path[h].L - path[h].N)[sel].mean()) for h in range(1, 51)],
            "high": [float(path[h].H[sel].mean()) for h in range(1, 51)],
            "others": [float(path[h].N[sel].mean()) for h in range(1, 51)],
            "low": [float(path[h].L[sel].mean()) for h in range(1, 51)],
        }
        for h in (1, 5, 20, 50):
            hl = (path[h].H - path[h].L)[sel]
            hn = (path[h].H - path[h].N)[sel]
            stats[f"{name}_{h}"] = {"H": gaps[name]["high"][h - 1], "N": gaps[name]["others"][h - 1], "L": gaps[name]["low"][h - 1], "H-L": float(hl.mean()), "t H-L": newey_west_t(hl, h), "H-N": float(hn.mean()), "t H-N": newey_west_t(hn, h)}
    since_2008 = formation >= pd.Timestamp("2008-01-01")
    hl20 = (path[20].H - path[20].L)[since_2008]
    stats["since_2008_20"] = {"H-L": float(hl20.mean()), "t": newey_west_t(hl20, 20)}

    # is the fall from before to after July 2001 more than chance, and does the minimum of ten names matter
    for h in (5, 20):
        b_, a_ = stats[f"Before_{h}"], stats[f"After_{h}"]
        se = np.sqrt((b_["H-L"] / b_["t H-L"]) ** 2 + (a_["H-L"] / a_["t H-L"]) ** 2)
        stats[f"fall_t_{h}"] = float((b_["H-L"] - a_["H-L"]) / se)
    trading_days = {name: int((in_period(days, name) & (np.arange(len(days)) < len(days) - 50)).sum()) for name in PERIODS}
    stats["trading_days"] = trading_days
    stats["minimum"] = {}
    for minimum in (5, 3):
        keep = (days >= pd.Timestamp("1991-01-01")) & (np.arange(len(days)) < len(days) - 50) & (nh >= minimum).values & (nl >= minimum).values
        ahead = level.shift(-20) / level - 1
        hl = (ahead.where(base & high).mean(axis=1) - ahead.where(base & low).mean(axis=1))[keep]
        stats["minimum"][minimum] = {name: float(hl[in_period(hl.index, name)].mean()) for name in PERIODS}

    b, a = stats["Before_20"], stats["After_20"]
    m5, m3 = stats["minimum"][5], stats["minimum"][3]
    charts["hvp-path"] = {
        "type": "line",
        "title": "Return of high-volume minus low-volume S&P 500 members after the day",
        "subtitle": "Average cumulative return gap, trading days after the day, before costs",
        "source": SOURCE,
        "note": [
            f"A high-volume day is a day on which a member's volume was among the 5 highest of the 50 trading days ending with it, a low-volume day among the 5 lowest. Formation days run from January 1991 to June 2001 and from July 2001 to October 2025. Only days with at least ten names in each group count: {stats['formation_days']['Before']:,} of {trading_days['Before']:,} trading days before July 2001 and {stats['formation_days']['After']:,} of {trading_days['After']:,} after. With a minimum of five names the 20-day gap is {m5['Before']:.2%} before and {m5['After']:.2%} after, with three names {m3['Before']:.2%} and {m3['After']:.2%}.",
            f"Over 20 trading days the gap was {b['H-L']:.2%} before July 2001 (t-value {b['t H-L']:.1f}) and {a['H-L']:.2%} after (t-value {a['t H-L']:.1f}); from 2008 {stats['since_2008_20']['H-L']:.2%} (t-value {stats['since_2008_20']['t']:.1f}). Against the other members, high-volume members were {b['H-N']:.2%} ahead before July 2001 and low-volume members {stats['Before_20']['N'] - stats['Before_20']['L']:.2%} behind. The fall in the gap from before to after has a t-value of {stats['fall_t_5']:.1f} over 5 days and {stats['fall_t_20']:.1f} over 20 days. The t-values use Newey-West standard errors for the overlapping windows.",
            "Returns are equal-weighted averages of the members in each group, from the close of the day, with dividends and before costs. A company that left the data during the 50 days counts as cash for the days after.",
        ],
        "format": "percent",
        "xname": "Trading days after",
        "x": [str(h) for h in range(1, 51)],
        "series": [
            {"name": LABELS[name], "data": [r(gaps[name]["high"][h - 1] - gaps[name]["low"][h - 1], 5) for h in range(1, 51)]}
            for name in PERIODS
        ],
    }

    # a portfolio that buys the high-volume members and sells the low-volume ones for 20 trading days
    valid = pd.Series(ok, index=days)
    legs = {}
    for leg, flag, count in (("H", high, nh), ("L", low, nl)):
        pick = (base & flag).astype(float).div(count.where(count > 0), axis=0).fillna(0)
        pick[~valid] = 0.0
        held = pick.rolling(20, min_periods=1).sum().shift(1)
        live = valid.astype(float).rolling(20, min_periods=1).sum().shift(1)
        legs[leg] = held.div(live.where(live > 0), axis=0).fillna(0)
    daily = returns.fillna(0)
    long_short = (legs["H"] * daily).sum(axis=1) - (legs["L"] * daily).sum(axis=1)
    turnover = legs["H"].diff().abs().sum(axis=1) + legs["L"].diff().abs().sum(axis=1)
    start = valid[valid].index[0] + pd.Timedelta(days=45)
    long_short, turnover = long_short.loc[start:], turnover.loc[start:]
    after_cost = long_short - COST * turnover
    value = pd.DataFrame({"Before costs": (1 + long_short).cumprod(), "After costs": (1 + after_cost).cumprod()})
    monthly = value.groupby(value.index.to_period("M")).last()

    def per_year(x):
        return float((1 + x).prod() ** (252 / len(x)) - 1)

    yearly_gap = {name: {"Before costs": per_year(long_short[in_period(long_short.index, name)]), "After costs": per_year(after_cost[in_period(after_cost.index, name)])} for name in PERIODS}
    stats["long_short"] = {"per_year": yearly_gap, "turnover_a_year": float(turnover.mean() * 252), "value_2001": value.loc[:PUBLISHED].iloc[-1].to_dict(), "value_2025": value.iloc[-1].to_dict(), "peak": str(value["Before costs"].idxmax().date()), "t_before": newey_west_t(long_short[in_period(long_short.index, "Before")], 20), "t_after": newey_west_t(long_short[in_period(long_short.index, "After")], 20), "2001_2007": per_year(long_short.loc["2001-07-01":"2007-12-31"]), "since_2008": per_year(long_short.loc["2008-01-01":]), "t_since_2008": newey_west_t(long_short.loc["2008-01-01":], 20), "since_2008_after_costs": per_year(after_cost.loc["2008-01-01":]), "value_2007": float(value.loc[:"2007-12-31"].iloc[-1]["Before costs"]), "value_2019": float(value.loc[:"2019-12-31"].iloc[-1]["Before costs"])}
    stats["long_short"]["break_even"] = {name: float(long_short[in_period(long_short.index, name)].mean() / turnover[in_period(turnover.index, name)].mean()) for name in PERIODS}
    crisis = ((legs["H"] - legs["L"]) * daily).loc["2008-01-01":"2009-12-31"].sum()
    stats["long_short"]["crisis_names"] = {k: round(float(v), 4) for k, v in crisis.sort_values(ascending=False).head(6).items()}
    stats["long_short"]["crisis_days"] = {y: (int(valid.loc[str(y)].sum()), int(len(valid.loc[str(y)]))) for y in (2008, 2009)}
    after = long_short[in_period(long_short.index, "After")]
    stats["long_short"]["after_without_2008_2009"] = per_year(after[~after.index.year.isin([2008, 2009])])
    stats["long_short"]["by_year"] = {int(k): round(float(v), 4) for k, v in ((1 + long_short).groupby(long_short.index.year).prod() - 1).items()}
    charts["hvp-value"] = {
        "type": "tabs",
        "title": "Buying high-volume and selling low-volume S&P 500 members",
        "source": SOURCE,
        "note": [
            "Each day the portfolio buys, with equal weights, the members that had a high-volume day and sells the members that had a low-volume day, and holds each for the next 20 trading days, so it holds the picks of the last 20 days at once. It is rebalanced daily; returns include dividends.",
            f"After costs: {COST:.1%} of the amount traded for every purchase and every sale. The portfolio trades about {stats['long_short']['turnover_a_year']:.0f} times its size a year, long and short side together, so the costs take about {COST * stats['long_short']['turnover_a_year']:.0%} a year.",
            f"Before costs it earned {yearly_gap['Before']['Before costs']:.1%} a year to June 2001 (t-value {stats['long_short']['t_before']:.1f}) and {yearly_gap['After']['Before costs']:.1%} a year from July 2001 (t-value {stats['long_short']['t_after']:.1f}), or {stats['long_short']['after_without_2008_2009']:.1%} a year without 2008 and 2009, when it gained {stats['long_short']['by_year'][2008]:.0%} and {stats['long_short']['by_year'][2009]:.0%}. From 2008 to 2025 it earned {stats['long_short']['since_2008']:.1%} a year (t-value {stats['long_short']['t_since_2008']:.1f}).",
            f"In 2008 only {stats['long_short']['crisis_days'][2008][0]} of {stats['long_short']['crisis_days'][2008][1]} trading days had ten names in each group, because in the crisis most members traded far more than usual, so the portfolio held few names. Its largest gains in 2008 and 2009 came from a few shares that swung hard in the crisis, led by {', '.join(list(stats['long_short']['crisis_names'])[:3])}.",
            f"The cost a trade at which the portfolio would have broken even: {stats['long_short']['break_even']['Before']:.2%} before July 2001 and {stats['long_short']['break_even']['After']:.2%} after.",
        ],
        "tabs": [
            {
                "label": "Value of $1",
                "type": "line",
                "subtitle": f"Value of one dollar in the long-short portfolio, month-end, {start:%B %Y} to December 2025",
                "format": "number",
                "x": [str(p) for p in monthly.index],
                "series": [{"name": k, "data": [r(v, 3) for v in monthly[k]]} for k in monthly],
                "markers": [{"x": "2001-06", "label": "Paper published"}, {"x": "2008-09", "label": "Lehman"}],
            },
            {
                "label": "Return a year",
                "type": "bar",
                "subtitle": "Compounded return a year of the long-short portfolio, before and after the paper was published",
                "format": "percent",
                "x": [LABELS[n] for n in PERIODS],
                "series": [{"name": k, "data": [r(yearly_gap[n][k]) for n in PERIODS]} for k in ("Before costs", "After costs")],
            },
        ],
    }

    # checks: a week instead of a day, a shorter window, and how many members the data covers
    checks = {"A day, 50-day window": {n: stats[f"{n}_20"]["H-L"] for n in PERIODS}}
    tvals = {"A day, 50-day window": {n: stats[f"{n}_20"]["t H-L"] for n in PERIODS}}
    for window, label in ((50, "A week, 50-week window"), (10, "A week, 10-week window")):
        g = weekly_gap(returns, volume, mem, window)
        checks[label] = {n: float(g[n].mean()) for n in PERIODS}
        tvals[label] = {n: newey_west_t(g[n], 4) for n in PERIODS}
    stats["checks"] = {"gap": checks, "t": tvals}
    month = returns.index.to_period("M")
    covered = (mem & full).groupby(month).any().sum(axis=1)  # members with 50 days of volume in the month
    listed = mem.groupby(month).any().sum(axis=1)
    coverage = (covered / listed).groupby(lambda p: p.year).mean().loc[1991:2025]
    stats["coverage"] = {int(k): round(float(v), 3) for k, v in coverage.items()}
    charts["hvp-checks"] = {
        "type": "tabs",
        "title": "High-volume minus low-volume members: checks and coverage",
        "source": SOURCE,
        "note": [
            "The weekly versions use a week's average daily volume against the 50 or 10 weeks ending with it, the top and bottom tenth of that window, and the return over the next four weeks. The daily version uses the next 20 trading days.",
            "t-values, before and after July 2001: " + "; ".join(f"{k.lower()} {tvals[k]['Before']:.1f} and {tvals[k]['After']:.1f}" for k in tvals) + ".",
            "Coverage: the share of the members of each month that had 50 days of volume in the data and so could be classified, averaged over the year. Prices are missing for many companies that left the index before about 2010, through failure, takeover or a change of ticker.",
        ],
        "tabs": [
            {
                "label": "Three versions",
                "type": "bar",
                "subtitle": "Average return of high-volume minus low-volume members over about a month after the day or week, before costs",
                "format": "percent",
                "x": list(checks),
                "series": [{"name": LABELS[n], "data": [r(checks[k][n], 5) for k in checks]} for n in PERIODS],
            },
            {
                "label": "Members covered",
                "type": "line",
                "area": True,
                "subtitle": "Share of the S&P 500 members with 50 trading days of volume in the data, average of each year, 1991 to 2025",
                "format": "percent",
                "x": [str(y) for y in coverage.index],
                "series": [{"name": "Share covered", "data": [r(v, 3) for v in coverage]}],
            },
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(stats, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o)))


if __name__ == "__main__":
    main()
