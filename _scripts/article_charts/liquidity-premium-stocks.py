"""The charts of /articles/liquidity-premium-stocks.

Writes assets/data/article-charts/liquidity-premium-stocks.json and nothing else. The members of the S&P 500 at
every month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's
Discovery module, so companies that left the index later are included while they were members. Their daily
returns, closes and volumes come from FinancialModelingPrep through the Toolkit, which also gives Amihud's
illiquidity ratio (2002), Kenneth French's factors and the liquidity factors of Pastor and Stambaugh (2003):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/liquidity-premium-stocks.py

About 1,240 tickers were members at some point from 1989 to 2025. Their prices are fetched in groups of 40 and
kept in CACHE (outside the repository), so a second run only redoes the calculations. Each December the members
with more than 200 days of returns and volume that year are sorted into five equal groups on their illiquidity
(the top and bottom 1% left out, as in Amihud's paper) and held with equal weights through the next year.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Discovery, Toolkit
from financetoolkit.performance import obtain_liquidity_factor_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "liquidity-premium-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("LIQUIDITY_CACHE", "/root/.cache/website-tools/liquidity-premium"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members and their daily prices and volumes via FinancialModelingPrep; Kenneth French Data Library; data to 31 December 2025"
PS_SOURCE = "Lubos Pastor, liquidity factor data (Pastor and Stambaugh, 2003); data to 31 December 2025"
LABELS = ["Most liquid fifth", "Second", "Third", "Fourth", "Least liquid fifth"]
SHORT = ["Most liquid", "2", "3", "4", "Least liquid"]
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
PRICE_ERRORS = [("1997-02-19", "VZ"), ("1995-05-22", "AN")]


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

    return {key: combine(key) for key in ["Return", "Close", "Volume"]}


def clean(data: dict):
    """Drop holidays, reused tickers and price errors (the same rules as the lottery-stocks article)."""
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
    dollar_volume = (data["Close"] * data["Volume"]).reindex_like(returns)
    return returns, dollar_volume.where(dollar_volume > 0)


def sort(returns, dollar_volume, members):
    """Amihud's illiquidity per company and year, five groups each December, held with equal weights for a year."""
    year = returns.index.year
    ratio = (returns.abs() / dollar_volume).where(dollar_volume.notna())
    illiquidity = ratio.groupby(year).mean() * 1e9  # price move per billion dollars traded
    days = ratio.notna().groupby(year).sum()
    median_volume = dollar_volume.groupby(year).median()
    month = returns.index.to_period("M")
    monthly = ((1 + returns).groupby(month).prod() - 1).where(returns.notna().groupby(month).sum() > 0)
    groups, rows, counts = {}, [], {}
    for y in range(1990, 2026):
        names = [t for t in members[f"{y - 1}-12"] if t in illiquidity.columns]
        s = illiquidity.loc[y - 1, names][days.loc[y - 1, names] > 200].dropna()
        s = s[(s >= s.quantile(0.01)) & (s <= s.quantile(0.99))]
        group = pd.qcut(s.rank(method="first"), 5, labels=False)
        counts[y] = (len(members[f"{y - 1}-12"]), len(s))
        rows.append(pd.DataFrame({"year": y, "group": group, "illiquidity": s, "volume": median_volume.loc[y - 1, s.index]}))
        for m in pd.period_range(f"{y}-01", f"{y}-12", freq="M"):
            groups[m] = monthly.loc[m, s.index].groupby(group).mean()
    groups = pd.DataFrame(groups).T
    groups.index = pd.PeriodIndex(groups.index, freq="M")
    return groups, pd.concat(rows), counts


def regression(y: pd.Series, factors: pd.DataFrame, columns):
    """Yearly alpha and its t-value, and the loadings."""
    x = np.c_[np.ones(len(y)), factors.loc[y.index, list(columns)].values] if columns else np.ones((len(y), 1))
    b = np.linalg.lstsq(x, y.values, rcond=None)[0]
    e = y.values - x @ b
    se = np.sqrt(np.sum(e**2) / (len(e) - x.shape[1]) * np.diag(np.linalg.inv(x.T @ x)))
    return b[0] * 12, b[0] / se[0], dict(zip(columns, b[1:]))


def yearly(x: pd.DataFrame | pd.Series):
    return (1 + x).prod() ** (12 / len(x)) - 1


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    members = members_by_month()
    tickers = sorted({t for names in members.values() for t in names})
    returns, dollar_volume = clean(prices(tickers))
    groups, rows, counts = sort(returns, dollar_volume, members)

    toolkit = Toolkit(["SPY"], api_key=KEY, start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "MOM", "RF"], period="monthly")
    factors.index = pd.PeriodIndex(factors.index, freq="M")
    liquidity = obtain_liquidity_factor_dataset().loc[:"2025-12"]

    charts, stats = {}, {}
    spread = groups[4] - groups[0]
    returns_a_year = yearly(groups)
    volatility = groups.std() * np.sqrt(12)
    volume_2025 = rows[rows.year == 2025].groupby("group")["volume"].median()
    stats["fifths"] = {"return": returns_a_year.round(4).tolist(), "volatility": volatility.round(4).tolist(), "volume_2025_musd": (volume_2025 / 1e6).round(0).tolist()}
    stats["spread"] = {"1990-2025": regression(spread, factors, []), "2010-2025": regression(spread.loc["2010":], factors, []), "1990-2002": regression(spread.loc[:"2002"], factors, []), "2003-2025": regression(spread.loc["2003":], factors, [])}

    charts["liq-fifths"] = {
        "type": "tabs",
        "title": "S&P 500 members sorted on Amihud's illiquidity",
        "source": SOURCE,
        "note": [
            "Each December, the members of the S&P 500 with more than 200 days of returns and volume that year are sorted into five equal groups on Amihud's illiquidity: the average of the daily absolute return divided by the dollar volume of that day. The top and bottom 1% are left out, as in Amihud (2002). Each group is held with equal weights through the next year, rebalanced monthly.",
            "Least minus most liquid fifth: 1.7% a year from 1990 to 2025 (t-value 1.0), -0.3% from 2010 to 2025 (t-value -0.2). Returns include dividends and are before costs.",
        ],
        "tabs": [
            {"label": "Return a year", "type": "bar", "subtitle": "Compounded return a year of each fifth, equal-weighted, January 1990 to December 2025", "format": "percent", "x": LABELS, "series": [{"name": "Return a year", "data": [r(v) for v in returns_a_year]}]},
            {"label": "Volatility", "type": "bar", "subtitle": "Standard deviation of the monthly returns of each fifth, times the square root of 12, January 1990 to December 2025", "format": "percent", "x": LABELS, "series": [{"name": "Volatility", "data": [r(v) for v in volatility]}]},
            {"label": "Dollar volume traded", "type": "bar", "subtitle": "Median daily dollar volume of the members in each fifth in 2024, the year the last sort was made on, millions of dollars", "format": "number", "x": LABELS, "series": [{"name": "Millions of dollars a day", "data": [r(v / 1e6, 0) for v in volume_2025]}]},
        ],
    }

    # how much of the gap is size, value and momentum
    sets = {"Return gap": [], "After market risk": ["Mkt-RF"], "After four factors": ["Mkt-RF", "SMB", "HML", "MOM"]}
    full = {k: regression(spread, factors, v) for k, v in sets.items()}
    excess = groups.sub(factors.loc[groups.index, "RF"], axis=0)
    betas = [regression(excess[g], factors, ["Mkt-RF"])[2]["Mkt-RF"] for g in range(5)]
    recent = {k: regression(spread.loc["2010":], factors, v) for k, v in sets.items()}
    stats["size"] = {"full": full, "recent": recent}
    charts["liq-size"] = {
        "type": "bar",
        "title": "Return of the least minus the most liquid fifth, before and after factors",
        "subtitle": "Average gap a year, and the alpha a year left after a regression on Kenneth French's factors, monthly returns",
        "source": SOURCE,
        "note": [
            "Alpha: the intercept of a regression of the monthly return of the least minus the most liquid fifth on the factors named, times 12. Four factors: market (Mkt-RF), size (SMB), value (HML) and momentum (MOM).",
            f"Market beta, 1990 to 2025: {betas[4]:.2f} for the least liquid fifth and {betas[0]:.2f} for the most liquid. With four factors the gap loads {full['After four factors'][2]['SMB']:.2f} on size and {full['After four factors'][2]['HML']:.2f} on value. None of the gaps or alphas is far enough from zero to rule out chance: the t-values run from {min(v[1] for v in list(full.values()) + list(recent.values())):.1f} to {max(v[1] for v in list(full.values()) + list(recent.values())):.1f}.",
            "The average gap a year is the average monthly gap times 12. It is larger than the gap of about one point between the compounded returns of the two fifths, because the least liquid fifth swung more.",
        ],
        "format": "percent",
        "x": list(sets),
        "series": [
            {"name": "1990 to 2025", "data": [r(v[0]) for v in full.values()]},
            {"name": "2010 to 2025", "data": [r(v[0]) for v in recent.values()]},
        ],
    }

    # Pastor and Stambaugh's traded liquidity factor, before and after the paper
    traded = liquidity["Traded"].dropna()
    growth = (1 + traded).cumprod()
    before, after = traded.loc[:"2002"], traded.loc["2003":]
    stats["ps"] = {"before": (yearly(before), regression(before, factors, ["Mkt-RF", "SMB", "HML", "MOM"])[:2]), "after": (yearly(after), regression(after, factors, ["Mkt-RF", "SMB", "HML", "MOM"])[:2]), "t_before": before.mean() / before.std() * np.sqrt(len(before)), "t_after": after.mean() / after.std() * np.sqrt(len(after)), "growth_2002": growth.loc["2002-12"], "growth_2025": growth.iloc[-1], "since_2010": yearly(traded.loc["2010":])}
    yearly_growth = growth.groupby(growth.index.year).last()
    diff_t = (before.mean() - after.mean()) / np.sqrt(before.var() / len(before) + after.var() / len(after))
    charts["liq-ps"] = {
        "type": "tabs",
        "title": "Pastor and Stambaugh's traded liquidity factor",
        "source": PS_SOURCE,
        "note": [
            "The traded factor is the value-weighted return of the tenth of US stocks with the highest liquidity betas minus the tenth with the lowest, re-sorted each year (Pastor and Stambaugh, 2003). A liquidity beta measures how much a stock moves with market-wide liquidity.",
            f"Average return a year 1968 to 2002: {before.mean() * 12:.1%} (t-value {stats['ps']['t_before']:.1f}); 2003 to 2025: {after.mean() * 12:.1%} (t-value {stats['ps']['t_after']:.1f}). The difference between the two periods has a t-value of {diff_t:.1f}. After market, size, value and momentum: alpha {stats['ps']['before'][1][0]:.1%} (t-value {stats['ps']['before'][1][1]:.1f}) and {stats['ps']['after'][1][0]:.1%} (t-value {stats['ps']['after'][1][1]:.1f}).",
        ],
        "tabs": [
            {"label": "Value of $1", "type": "line", "subtitle": "Value of one dollar in the long-short factor from January 1968, year-end, to 2025", "format": "number", "x": [str(y) for y in yearly_growth.index], "series": [{"name": "Traded liquidity factor", "data": [r(v, 3) for v in yearly_growth]}], "markers": [{"x": "2003", "label": "Paper published"}, {"x": "2008", "label": "2008 crisis"}]},
            {"label": "Return a year", "type": "bar", "subtitle": "Compounded return a year of the long-short factor, before and after the paper was published", "format": "percent", "x": ["1968 to 2002", "2003 to 2025"], "series": [{"name": "Return a year", "data": [r(yearly(before)), r(yearly(after))]}]},
        ],
    }

    # when liquidity dried up
    episodes = {"Aug-Sep 1998": ("1998-08", "1998-09"), "Sep-Nov 2008": ("2008-09", "2008-11"), "Feb-Mar 2020": ("2020-02", "2020-03")}
    falls = {k: (1 + groups.loc[a:b]).prod() - 1 for k, (a, b) in episodes.items()}
    innovation = liquidity["Innovation"].reindex(groups.index).dropna()
    worst = innovation.nsmallest(int(round(len(innovation) / 10))).index
    stats["stress"] = {k: (v[0], v[4]) for k, v in falls.items()}
    stats["worst_months"] = (groups.loc[worst, 4].mean(), groups.loc[worst, 0].mean(), groups.loc[groups.index.difference(worst), 4].mean(), groups.loc[groups.index.difference(worst), 0].mean())
    wealth = (1 + groups).cumprod()
    stats["drawdown"] = (wealth / wealth.cummax() - 1).min().round(3).tolist()
    level = liquidity["Level"].dropna()
    level_year = level.loc["1968":]
    charts["liq-stress"] = {
        "type": "tabs",
        "title": "Market-wide liquidity and the fifths of the S&P 500",
        "source": SOURCE.replace("Kenneth French Data Library", "Lubos Pastor, liquidity factor data"),
        "note": [
            "The episodes run from the first to the last month named: August to September 1998, September to November 2008, February to March 2020. Returns are equal-weighted returns with dividends of the fifths sorted each December on Amihud's illiquidity.",
            f"In the tenth of months from 1990 to 2025 with the largest unexpected fall in market-wide liquidity (Pastor and Stambaugh's innovations), the least liquid fifth returned {stats['worst_months'][0]:.1%} on average and the most liquid {stats['worst_months'][1]:.1%}; in the other months {stats['worst_months'][2]:.1%} and {stats['worst_months'][3]:.1%}.",
            f"Deepest fall from a peak at a month-end, 1990 to 2025: {-stats['drawdown'][4]:.0%} for the least liquid fifth and {-stats['drawdown'][0]:.0%} for the most liquid.",
        ],
        "tabs": [
            {"label": "Three episodes", "type": "bar", "subtitle": "Return of the most and the least liquid fifth over each episode, equal-weighted", "format": "percent", "x": list(episodes), "series": [{"name": "Most liquid fifth", "data": [r(v[0]) for v in falls.values()]}, {"name": "Least liquid fifth", "data": [r(v[4]) for v in falls.values()]}]},
            {"label": "Market liquidity", "type": "line", "subtitle": "Pastor and Stambaugh's aggregate liquidity of US stocks, monthly, January 1968 to December 2025 (lower is less liquid)", "format": "number", "x": [str(p) for p in level_year.index], "series": [{"name": "Liquidity level", "data": [r(v, 3) for v in level_year]}], "markers": [{"x": "1987-10", "label": "1987 crash"}, {"x": "1998-09", "label": "LTCM"}, {"x": "2008-12", "label": "2008"}, {"x": "2020-03", "label": "2020"}]},
        ],
    }

    # where it misleads: coverage and the checks
    calendar = (1 + groups).groupby(groups.index.year).prod() - 1
    gap_by_year = calendar[4] - calendar[0]
    best = int(gap_by_year.idxmax())
    without = spread[spread.index.year != best]
    stats["checks"] = {"best_year": best, "best_gap": gap_by_year.max(), "without_best": without.mean() * 12, "years_ahead": int((gap_by_year > 0).sum())}
    checks = {
        "1990 to 2025": spread.mean() * 12,
        f"Without {best}": without.mean() * 12,
        "1990 to 2002": spread.loc[:"2002"].mean() * 12,
        "2003 to 2025": spread.loc["2003":].mean() * 12,
        "2010 to 2025": spread.loc["2010":].mean() * 12,
    }
    coverage = {y: c[1] / c[0] for y, c in counts.items()}
    stats["coverage"] = {k: round(v, 3) for k, v in coverage.items()}
    charts["liq-checks"] = {
        "type": "tabs",
        "title": "Least minus most liquid fifth: checks and coverage",
        "source": SOURCE,
        "note": [
            f"The gap is the average monthly return of the least minus the most liquid fifth, times 12. The best year for the least liquid fifth was {best}, {gap_by_year.max():.0%} ahead; the least liquid fifth was ahead in {int((gap_by_year > 0).sum())} of 36 years.",
            "Coverage: the share of the December members that had more than 200 days of returns and volume in the data that year and so could be sorted. Prices are missing for many companies that left the index before about 2010, through failure, takeover or a change of ticker.",
        ],
        "tabs": [
            {"label": "Gap a year", "type": "bar", "subtitle": "Average return a year of the least minus the most liquid fifth, by period, monthly returns", "format": "percent", "x": list(checks), "series": [{"name": "Gap a year", "data": [r(v) for v in checks.values()]}]},
            {"label": "Members sorted", "type": "line", "area": True, "subtitle": "Share of the S&P 500 members each December with enough data to be sorted, 1989 to 2024", "format": "percent", "x": [str(y - 1) for y in coverage], "series": [{"name": "Share sorted", "data": [r(v, 3) for v in coverage.values()]}]},
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(stats, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o)))



if __name__ == "__main__":
    main()
