"""The charts of /articles/stock-split-returns.

Writes assets/data/article-charts/stock-split-returns.json and nothing else. The members of the S&P 500 at every
month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's Discovery module,
so companies that left the index later are included while they were members. Their splits come from
`Toolkit.get_stock_splits`, their daily returns (adjusted for splits and dividends) from
`Toolkit.get_historical_data`, and the Fama-French factors from `toolkit.performance.get_factor_returns`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-split-returns.py

The members, daily returns and factors are the same as those of /articles/lottery-stocks-skewness, so that cache is
reused (RETURNS_CACHE); the splits are kept in CACHE, both outside the repository, so a second run only redoes the
calculations.

A split counts when the company was a member at the end of the month before, the ratio is a whole number of new
shares for one to four old ones and at least 5-for-4 (the other "splits" in the data are price adjustments for
spin-offs), and the event day is the first trading day on the split basis (the ex-date; announcement dates are not
in the data). Two tickers of one company (share classes, a renamed symbol) count once. Abnormal returns are against
the equally weighted average of all members, and against the members in the same fifth of past-year returns.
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

SLUG = "stock-split-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("SPL_CACHE", "/root/.cache/website-tools/stock-split-returns"))
RETURNS_CACHE = Path(os.environ.get("SPL_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members, splits and daily prices via FinancialModelingPrep; data to 31 December 2025"
FACTOR_SOURCE = "S&P 500 members, splits and daily prices via FinancialModelingPrep; Kenneth French Data Library; data to 31 December 2025"
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
FIRST, LAST = "1989-12", "2025-11"
DUPLICATES = ["GOOGL", "GPS"]
DAYS = 250  # about a year of trading days


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def members_by_month() -> dict:
    path = RETURNS_CACHE / "members.json"
    if path.exists():
        return json.loads(path.read_text())
    RETURNS_CACHE.mkdir(parents=True, exist_ok=True)
    discovery = Discovery(api_key=KEY)
    members = {}
    for month in pd.period_range(FIRST, LAST, freq="M"):
        date = month.to_timestamp(how="end").strftime("%Y-%m-%d")
        members[str(month)] = list(discovery.get_index_constituents("S&P 500", date=date).index)
    path.write_text(json.dumps(members))
    return members


def daily_returns(tickers: list) -> pd.DataFrame:
    parts = []
    for i in range(0, len(tickers), 40):
        path = RETURNS_CACHE / f"returns_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            historical = toolkit.get_historical_data(period="daily")
            pd.to_pickle({"Return": historical["Return"], "Close": historical["Adj Close"]}, path)
        parts.append(pd.read_pickle(path)["Return"])
    returns = pd.concat(parts, axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    if hasattr(returns.index, "to_timestamp"):
        returns.index = returns.index.to_timestamp()
    returns = returns.loc["1989-12-01":"2025-12-31"].astype("float64")
    # price errors: a jump of more than 25% after a stale week or undone within a week, impossible moves
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    return returns.drop(columns=[t for t in BORROWED if t in returns.columns])


def stock_splits(tickers: list) -> pd.DataFrame:
    parts = []
    for i in range(0, len(tickers), 60):
        path = CACHE / f"splits_{i:05d}.pkl"
        if not path.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            Toolkit(tickers[i : i + 60], api_key=KEY, start_date="1989-01-01", end_date="2025-12-31", progress_bar=False).get_stock_splits().to_pickle(path)
        parts.append(pd.read_pickle(path))
    splits = pd.concat(parts).reset_index()
    splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
    splits["Date"] = pd.to_datetime(splits["Date"])
    return splits


def member_mask(members: dict, index: pd.DatetimeIndex, columns) -> pd.DataFrame:
    """True on a day when the company was a member at the end of the month before."""
    months = pd.period_range("1989-12", "2025-12", freq="M")
    member = pd.DataFrame(False, index=months, columns=columns)
    for key, names in members.items():
        member.loc[pd.Period(key), [t for t in names if t in columns]] = True
    previous = member.shift(1, fill_value=False)
    return previous.loc[index.to_period("M")].set_axis(index)


def events(splits: pd.DataFrame, members: dict, returns: pd.DataFrame) -> pd.DataFrame:
    splits = splits[splits["Split Type"] == "stock-split"].copy()
    splits["Ratio"] = splits["Numerator"] / splits["Denominator"]
    clean = (splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]) & (splits["Ratio"] >= 1.25)
    rows = []
    for _, split in splits[clean].iterrows():
        ticker, date = split["Ticker"], split["Date"]
        if ticker not in returns.columns or not ("1990-12-01" <= str(date.date()) <= "2025-12-31"):
            continue
        if ticker not in members.get(str(date.to_period("M") - 1), []):
            continue
        i = returns.index.searchsorted(date)
        if i >= len(returns):
            continue
        rows.append({"Ticker": ticker, "Date": returns.index[i], "Ratio": split["Ratio"], "i": i})
    found = pd.DataFrame(rows)
    # an unadjusted split shows up as a fall to 1/ratio on the day: a data error, not a return
    for _, e in found.iterrows():
        day = returns.iat[e["i"], returns.columns.get_loc(e["Ticker"])]
        if abs(day - (1 / e["Ratio"] - 1)) < 0.05:
            returns.iat[e["i"], returns.columns.get_loc(e["Ticker"])] = np.nan
    # one company under two tickers (a second share class, an older symbol of the same history): keep one
    found = found[~found["Ticker"].isin(DUPLICATES)]
    print("events", len(found))
    return found.reset_index(drop=True)


def event_study(found: pd.DataFrame, members: dict, returns: pd.DataFrame, market: pd.Series):
    values = returns.to_numpy()
    filled = np.where(np.isfinite(values), values, market.to_numpy()[:, None])  # a missing day earns the average member
    columns = {c: k for k, c in enumerate(returns.columns)}
    growth = np.cumprod(1 + market.to_numpy())
    rows, paths, matched_paths = [], [], []
    for _, e in found.iterrows():
        i, j = e["i"], columns[e["Ticker"]]
        if i < DAYS or np.isfinite(values[i - DAYS : i, j]).mean() < 0.8:
            continue
        others = [columns[t] for t in members[str(e["Date"].to_period("M") - 1)] if t in columns and columns[t] != j]
        others = [k for k in others if np.isfinite(values[i - DAYS : i, k]).sum() >= 200]
        past = np.prod(1 + filled[i - DAYS : i, others], axis=0) - 1
        own_past = np.prod(1 + filled[i - DAYS : i, j]) - 1
        cut = np.percentile(past, [20, 40, 60, 80])
        fifth = int(np.searchsorted(cut, own_past))
        peers = [k for k, p in zip(others, np.searchsorted(cut, past)) if p == fifth]
        row = {"Ticker": e["Ticker"], "Date": e["Date"], "Ratio": e["Ratio"], "Fifth": fifth}
        row["Before"] = own_past - (growth[i - 1] / growth[i - DAYS - 1] - 1)
        around = filled[i - 1 : i + 2, j]
        row["Split day"] = np.prod(1 + around) - (growth[i + 1] / growth[i - 2])
        if i + DAYS < len(values):
            after = filled[i + 1 : i + DAYS + 1]
            own = np.cumprod(1 + after[:, j])
            avg = growth[i + 1 : i + DAYS + 1] / growth[i]
            peer = np.cumprod(1 + after[:, peers], axis=0).mean(axis=1)
            row["After"] = own[-1] - avg[-1]
            row["After vs peers"] = own[-1] - peer[-1]
            # cumulative return of the company minus that of the average member, from a year before to a year after
            whole = np.cumprod(1 + filled[i - DAYS : i + DAYS + 1, j])
            paths.append(whole - growth[i - DAYS : i + DAYS + 1] / growth[i - DAYS - 1])
            matched_paths.append(np.stack([own - peer, own - avg]))
        rows.append(row)
    return pd.DataFrame(rows), np.array(paths), np.array(matched_paths)


def monthly(returns: pd.DataFrame, mask: pd.DataFrame, found: pd.DataFrame, factors: pd.DataFrame):
    """Calendar time: each month, the members that split in the twelve months before, equally weighted."""
    month_returns = (1 + returns.fillna(0)).resample("ME").prod() - 1
    month_returns = month_returns.where(returns.notna().resample("ME").sum() > 0)
    month_returns.index = month_returns.index.to_period("M")
    member = mask.resample("ME").first()
    member.index = member.index.to_period("M")
    split_month = pd.DataFrame(False, index=month_returns.index, columns=month_returns.columns)
    for _, e in found.iterrows():
        split_month.loc[e["Date"].to_period("M"), e["Ticker"]] = True
    recent = split_month.shift(1, fill_value=False).rolling(12, min_periods=1).max().astype(bool)
    held = month_returns.where(recent & member)
    average = month_returns.where(member).mean(axis=1)
    portfolio = pd.DataFrame({"Split": held.mean(axis=1), "Average": average, "Count": held.notna().sum(axis=1)}).loc["1991-01":"2025-12"]
    return portfolio


def alpha(y: pd.Series, factors: pd.DataFrame, columns):
    data = pd.concat([y, factors[list(columns)]], axis=1).dropna()
    X = np.column_stack([np.ones(len(data)), data[list(columns)].to_numpy()])
    beta, *_ = np.linalg.lstsq(X, data.iloc[:, 0].to_numpy(), rcond=None)
    resid = data.iloc[:, 0].to_numpy() - X @ beta
    # Newey-West standard error with 12 lags
    n, k = X.shape
    xtx = np.linalg.inv(X.T @ X)
    s = (X * resid[:, None]).T @ (X * resid[:, None])
    for lag in range(1, 13):
        w = 1 - lag / 13
        g = (X[lag:] * resid[lag:, None]).T @ (X[:-lag] * resid[:-lag, None])
        s += w * (g + g.T)
    se = np.sqrt(np.diag(xtx @ s @ xtx))
    return beta[0] * 12, beta[0] / se[0], len(data)


def main():
    members = members_by_month()
    tickers = sorted(set().union(*members.values()))
    returns = daily_returns(tickers)
    splits = stock_splits(tickers)
    found = events(splits, members, returns)
    mask = member_mask(members, returns.index, returns.columns)
    market = returns.where(mask).mean(axis=1).fillna(0)
    table, paths, matched_paths = event_study(found, members, returns, market)
    table["Year"] = table["Date"].dt.year
    factors = pd.read_pickle(RETURNS_CACHE / "factors.pkl")
    factors.index = pd.PeriodIndex(factors.index.astype(str), freq="M")

    def verdict(x):
        x = x.dropna()
        return {"mean": r(x.mean()), "median": r(x.median()), "t": r(x.mean() / x.std() * np.sqrt(len(x)), 2), "n": len(x), "above": r((x > 0).mean(), 3)}

    stats = {name: verdict(table[name]) for name in ["Before", "Split day", "After", "After vs peers"]}
    stats["fifths"] = table["Fifth"].value_counts().sort_index().tolist()
    for start, end in [(1991, 1999), (2000, 2009), (2010, 2024), (1991, 1996), (1997, 2024)]:
        part = table[(table["Year"] >= start) & (table["Year"] <= end)]
        stats[f"{start}-{end}"] = {"Before": verdict(part["Before"]), "After": verdict(part["After"]), "After vs peers": verdict(part["After vs peers"])}
    calm = table[~table["Year"].isin([1999, 2000])]
    stats["without 1999-2000"] = {"After": verdict(calm["After"]), "After vs peers": verdict(calm["After vs peers"])}

    portfolio = monthly(returns, mask, found, factors)
    excess = portfolio["Split"] - portfolio["Average"]
    six = ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]
    stats["calendar"] = {
        "split a year": r((1 + portfolio["Split"]).prod() ** (12 / len(portfolio)) - 1),
        "average a year": r((1 + portfolio["Average"]).prod() ** (12 / len(portfolio)) - 1),
        "median count": r(portfolio["Count"].median(), 0),
        "gap": dict(zip(["alpha", "t", "n"], alpha(excess, factors, []))),
        "market": dict(zip(["alpha", "t", "n"], alpha(portfolio["Split"] - factors["RF"], factors, ["Mkt-RF"]))),
        "six factors": dict(zip(["alpha", "t", "n"], alpha(portfolio["Split"] - factors["RF"], factors, six))),
    }
    for start, end in [("1991-01", "1999-12"), ("2000-01", "2009-12"), ("2010-01", "2025-12"), ("1991-01", "1996-12"), ("1997-01", "2025-12")]:
        part = excess.loc[start:end]
        stats["calendar"][f"gap {start[:4]}-{end[:4]}"] = r(((1 + portfolio["Split"].loc[start:end]).prod() ** (12 / len(part)) - (1 + portfolio["Average"].loc[start:end]).prod() ** (12 / len(part))), 4)
    for k, v in stats["calendar"].items():
        if isinstance(v, dict):
            stats["calendar"][k] = {a: r(b, 4) for a, b in v.items()}
    print(json.dumps(stats, indent=1, default=str))

    charts = {}
    years = list(range(1991, 2026))
    count = found[found["Date"].dt.year.between(1991, 2025)].groupby(found["Date"].dt.year).size().reindex(years, fill_value=0)
    charts["spl-count"] = {
        "title": "Stock splits by S&P 500 companies",
        "subtitle": "splits of 5-for-4 or more per year by companies in the index at the time, 1991 to 2025",
        "source": SOURCE,
        "type": "bar",
        "format": "count",
        "x": [str(y) for y in years],
        "series": [{"name": "Splits", "data": [int(v) for v in count]}],
        "markers": [{"x": "2000", "label": "Dot-com peak"}, {"x": "2008", "label": "Financial crisis"}],
        "note": [
            "A split counts when the company was in the S&P 500 at the end of the month before and the ratio is a whole number of new shares for one to four old ones, at least 5-for-4. Price adjustments for spin-offs, which the data also lists as splits, are left out, and two tickers of one company count once.",
            f"{len(found)} splits from 1991 to 2025, {int(count.loc[1991:2000].sum())} of them from 1991 to 2000 and {int(count.loc[2016:2025].sum())} in the ten years to 2025.",
        ],
    }

    days = list(range(-DAYS, DAYS + 1))
    mean_path, median_path = np.nanmean(paths, axis=0), np.nanmedian(paths, axis=0)
    after_days = list(range(0, DAYS + 1))
    peer_mean = np.concatenate([[0.0], np.nanmean(matched_paths[:, 0], axis=0)])
    avg_mean = np.concatenate([[0.0], np.nanmean(matched_paths[:, 1], axis=0)])
    n_paths = len(paths)
    charts["spl-path"] = {
        "title": "Return of splitting companies against the average member",
        "subtitle": f"cumulative return minus that of the equally weighted average S&P 500 member, trading days around the split, {n_paths} splits from 1991 to 2024",
        "source": SOURCE,
        "type": "line",
        "format": "percent",
        "x": [str(d) for d in days],
        "series": [
            {"name": "Average split", "data": [r(v) for v in mean_path]},
            {"name": "Median split", "data": [r(v) for v in median_path]},
        ],
        "markers": [{"x": "0", "label": "Split"}],
        "note": [
            "Day 0 is the first trading day on the new share basis. A split is usually announced some weeks earlier, so the reaction to the announcement sits inside the year before. Over the three days around day 0 the companies gained 0.5% more than the average member (t-value 3.1).",
            "The path compounds each company's daily return, adjusted for the split and dividends, from 250 trading days before the split, and subtracts the compounded return of the average member over the same days. A day without a price, such as after a takeover, earns the average member.",
        ],
    }
    charts["spl-peers"] = {
        "title": "Return after the split against companies with a similar run-up",
        "subtitle": f"cumulative return minus that of the members in the same fifth of past-year returns, and of the average member, {n_paths} splits from 1991 to 2024",
        "source": SOURCE,
        "type": "line",
        "format": "percent",
        "x": [str(d) for d in after_days],
        "series": [
            {"name": "Against similar run-up", "data": [r(v) for v in peer_mean]},
            {"name": "Against the average member", "data": [r(v) for v in avg_mean]},
        ],
        "note": [
            "At each split the members are ranked on their return over the year before and split into five groups. The peers are the members in the same group as the splitting company, equally weighted; half of the splits came from the top group.",
            f"After 250 trading days: {stats['After']['mean']:.1%} against the average member (t-value {stats['After']['t']}, median {stats['After']['median']:.1%}, {stats['After']['above']:.0%} ahead) and {stats['After vs peers']['mean']:.1%} against the peers (t-value {stats['After vs peers']['t']}).",
            f"In calendar time, an equally weighted portfolio of the members that split in the twelve months before returned {stats['calendar']['split a year']:.1%} a year from January 1991 to December 2025, against {stats['calendar']['average a year']:.1%} for the average member. After the market factor its alpha was {stats['calendar']['market']['alpha']:.1%} a year (t-value {stats['calendar']['market']['t']:.1f}), after the Fama-French five factors and momentum {stats['calendar']['six factors']['alpha']:.1%} (t-value {stats['calendar']['six factors']['t']:.1f}), with Newey-West standard errors.",
        ],
    }
    by_year = table.dropna(subset=["After"]).groupby("Year")["After"].mean().reindex(range(1991, 2025))
    charts["spl-years"] = {
        "title": "Return in the year after a split, by year of the split",
        "subtitle": "average return minus that of the equally weighted average S&P 500 member over the 250 trading days after the split, splits from 1991 to 2024",
        "source": SOURCE,
        "type": "bar",
        "format": "percent",
        "x": [str(y) for y in by_year.index],
        "series": [{"name": "Year after the split", "data": [r(v) for v in by_year]}],
        "markers": [{"x": "2000", "label": "Dot-com peak"}],
        "note": [
            f"Years with few splits swing widely: 2009 had {int((table['Year'] == 2009).sum())} and 2010 {int((table['Year'] == 2010).sum())}.",
            f"Without the splits of 1999 and 2000 the average over the other splits is {stats['without 1999-2000']['After']['mean']:.1%} (t-value {stats['without 1999-2000']['After']['t']}). By period: 1991 to 1999 {stats['1991-1999']['After']['mean']:.1%}, 2000 to 2009 {stats['2000-2009']['After']['mean']:.1%}, 2010 to 2024 {stats['2010-2024']['After']['mean']:.1%}; before and after the publication of Ikenberry, Rankine and Stice, 1991 to 1996 {stats['1991-1996']['After']['mean']:.1%} and 1997 to 2024 {stats['1997-2024']['After']['mean']:.1%}.",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))
    table.to_pickle(CACHE / "table.pkl")
    portfolio.to_pickle(CACHE / "portfolio.pkl")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
