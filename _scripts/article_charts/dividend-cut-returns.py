"""The charts of /articles/dividend-cut-returns.

Writes assets/data/article-charts/dividend-cut-returns.json and nothing else. The members of the S&P 500 at every
month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's Discovery module,
so companies that left the index later are included while they were members. Their dividends, with the declaration
dates, come from `Toolkit.get_dividend_calendar`, their daily returns (adjusted for splits and dividends) from
`Toolkit.get_historical_data`, their splits from `Toolkit.get_stock_splits` and the Fama-French factors from
`toolkit.performance.get_factor_returns`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dividend-cut-returns.py

The members, daily returns and factors are those of /articles/lottery-stocks-skewness and the splits those of
/articles/stock-split-returns, so both caches are reused; the dividends are kept in CACHE. All caches sit outside the
repository, so a second run only redoes the calculations.

A cut is a regular dividend at least 10% below the one before (split-adjusted and in the declared amount), at the
company's usual interval, followed by a next dividend that is also lower, by a member of the index at the end of the
month before. Companies whose dividend moves by more than 10% at least three times in five payments (variable
dividends) and dividends within 250 days of a spin-off adjustment are left out, and a company counts once in twelve
months. The event day is the declaration date (the first trading day on or after it); three dates the data gets wrong
are set to the day of the company's announcement.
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

SLUG = "dividend-cut-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("DVC_CACHE", "/root/.cache/website-tools/dividend-cut-returns"))
RETURNS_CACHE = Path(os.environ.get("DVC_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
SPLITS_CACHE = Path(os.environ.get("DVC_SPLITS_CACHE", "/root/.cache/website-tools/stock-split-returns"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members, dividends and daily prices via FinancialModelingPrep; data to 31 December 2025"
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
FIRST, LAST = "1989-12", "2025-11"
START, END = "1996-01-01", "2025-12-31"
DAYS = 250
# announcement days the declaration date misses (company press releases)
ANNOUNCED = {("PFE", 2009): "2009-01-26", ("GE", 2009): "2009-02-27", ("KMI", 2016): "2015-12-08"}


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
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1989-11-01", end_date=END, benchmark_ticker=None, progress_bar=False)
            historical = toolkit.get_historical_data(period="daily")
            pd.to_pickle({"Return": historical["Return"], "Close": historical["Adj Close"]}, path)
        parts.append(pd.read_pickle(path)["Return"])
    returns = pd.concat(parts, axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    if hasattr(returns.index, "to_timestamp"):
        returns.index = returns.index.to_timestamp()
    returns = returns.loc["1989-12-01":END].astype("float64")
    # price errors: a jump of more than 25% after a stale week or undone within a week, impossible moves
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    return returns.drop(columns=[t for t in BORROWED if t in returns.columns])


def dividends(tickers: list) -> pd.DataFrame:
    parts = []
    for i in range(0, len(tickers), 60):
        path = CACHE / f"dividends_{i:05d}.pkl"
        if not path.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            Toolkit(tickers[i : i + 60], api_key=KEY, start_date="1989-01-01", end_date=END, progress_bar=False).get_dividend_calendar().to_pickle(path)
        parts.append(pd.read_pickle(path))
    d = pd.concat(parts).reset_index()
    d.columns = ["Ticker", "Ex"] + d.columns[2:].tolist()
    if hasattr(d["Ex"].dtype, "freq"):
        d["Ex"] = d["Ex"].dt.to_timestamp()
    d["Ex"] = pd.to_datetime(d["Ex"])
    d["Decl"] = pd.to_datetime(d["Declaration Date"], errors="coerce")
    return d[d["Adj Dividend"] > 0].sort_values(["Ticker", "Ex"])


def spin_offs(tickers: list) -> pd.DataFrame:
    parts = []
    for i in range(0, len(tickers), 60):
        path = SPLITS_CACHE / f"splits_{i:05d}.pkl"
        if not path.exists():
            SPLITS_CACHE.mkdir(parents=True, exist_ok=True)
            Toolkit(tickers[i : i + 60], api_key=KEY, start_date="1989-01-01", end_date=END, progress_bar=False).get_stock_splits().to_pickle(path)
        parts.append(pd.read_pickle(path))
    s = pd.concat(parts).reset_index()
    s.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
    s["Date"] = pd.to_datetime(s["Date"].astype(str))
    # price adjustments for spin-offs show up as splits with odd ratios
    return s[~((s["Numerator"] % 1 == 0) & s["Denominator"].isin([1, 2, 3, 4]))]


def changes(d: pd.DataFrame, spins: pd.DataFrame, members: dict, columns) -> pd.DataFrame:
    """Every regular dividend set against the one before it, at the company's usual interval."""
    rows = []
    for ticker, g in d.groupby("Ticker"):
        if ticker not in columns:
            continue
        g = g.groupby("Ex", as_index=False).agg({"Adj Dividend": "sum", "Dividend": "sum", "Decl": "min"})
        ex, adj, raw, decl = g["Ex"].to_numpy(), g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Decl"].to_numpy()
        spin_days = spins.loc[spins["Ticker"] == ticker, "Date"].to_numpy()
        for k in range(3, len(g)):
            gaps = np.diff(ex[max(0, k - 5) : k]).astype("timedelta64[D]").astype(int)
            gap = float(np.median(gaps))
            this = int((ex[k] - ex[k - 1]).astype("timedelta64[D]").astype(int))
            if not (40 <= gap <= 200) or not (0.6 * gap <= this <= 1.6 * gap):
                continue
            if adj[k - 1] > 1.5 * np.median(adj[max(0, k - 5) : k - 1]):  # the one before was a special dividend
                continue
            history = np.abs(np.diff(adj[max(0, k - 6) : k]) / adj[max(0, k - 6) : k - 1])
            change = adj[k] / adj[k - 1] - 1
            if k + 1 < len(g):
                following = adj[k + 1] / adj[k - 1] - 1 if (ex[k + 1] - ex[k]).astype("timedelta64[D]").astype(int) <= 1.6 * gap + 30 else -1.0
            else:
                following = -1.0 if ex[k] < np.datetime64("2025-07-01") else np.nan
            date = pd.Timestamp(decl[k]) if not pd.isna(decl[k]) else pd.NaT
            year = date.year if pd.notna(date) else pd.Timestamp(ex[k]).year
            if (ticker, year) in ANNOUNCED and change <= -0.1:
                date = pd.Timestamp(ANNOUNCED[(ticker, year)])
            rows.append(
                {
                    "Ticker": ticker,
                    "Ex": pd.Timestamp(ex[k]),
                    "Date": date,
                    "Change": change,
                    "Raw change": raw[k] / raw[k - 1] - 1,
                    "Following": following,
                    "Variable": (history > 0.1).sum() >= 3,
                    "Spin-off": bool(len(spin_days)) and np.abs((spin_days - ex[k - 1]).astype("timedelta64[D]").astype(int)).min() < 250,
                }
            )
    table = pd.DataFrame(rows)
    table = table[table["Date"].notna() & table["Date"].between(START, END) & ~table["Variable"] & ~table["Spin-off"]]
    table = table[[t in members.get(str(x.to_period("M") - 1), []) for t, x in zip(table["Ticker"], table["Date"])]]
    cut = (table["Change"] <= -0.1) & (table["Raw change"] <= -0.1) & ~(table["Following"] > -0.05)
    table["Type"] = np.select([cut, table["Change"] >= 0.1, table["Change"].abs() < 0.005], ["Cut", "Raise", "Unchanged"], "Other")
    return table.reset_index(drop=True)


def first_in_a_year(events: pd.DataFrame) -> pd.DataFrame:
    keep, last = [], {}
    for _, e in events.sort_values("Date").iterrows():
        if e["Ticker"] in last and (e["Date"] - last[e["Ticker"]]).days < 365:
            continue
        last[e["Ticker"]] = e["Date"]
        keep.append(e)
    return pd.DataFrame(keep).reset_index(drop=True)


def event_study(found, members, returns, market):
    values = returns.to_numpy()
    filled = np.where(np.isfinite(values), values, market.to_numpy()[:, None])  # a missing day earns the average member
    columns = {c: k for k, c in enumerate(returns.columns)}
    growth = np.cumprod(1 + market.to_numpy())
    rows, paths, after_paths = [], [], []
    for _, e in found.iterrows():
        i, j = returns.index.searchsorted(e["Date"]), columns[e["Ticker"]]
        if i < DAYS + 2 or i + 2 >= len(values) or np.isfinite(values[i - DAYS : i, j]).mean() < 0.8:
            continue
        others = [columns[t] for t in members[str(returns.index[i].to_period("M") - 1)] if t in columns and columns[t] != j]
        others = [k for k in others if np.isfinite(values[i - DAYS : i, k]).sum() >= 200]
        # the year before ends two days before the announcement, so the reaction is not in it
        past = np.prod(1 + filled[i - DAYS - 1 : i - 1, others], axis=0) - 1
        own_past = np.prod(1 + filled[i - DAYS - 1 : i - 1, j]) - 1
        cut = np.percentile(past, [20, 40, 60, 80])
        fifth = int(np.searchsorted(cut, own_past))
        peers = [k for k, p in zip(others, np.searchsorted(cut, past)) if p == fifth]
        row = {"Ticker": e["Ticker"], "Date": returns.index[i], "Change": e["Change"], "Fifth": fifth}
        row["Before"] = (1 + own_past) / (growth[i - 2] / growth[i - DAYS - 2]) - 1
        row["Reaction"] = np.prod(1 + filled[i - 1 : i + 2, j]) - growth[i + 1] / growth[i - 2]
        # the path: the company's wealth over that of the average member, from a year before to a week after
        whole = np.cumprod(1 + filled[i - DAYS : i + 6, j])
        paths.append(whole / (growth[i - DAYS : i + 6] / growth[i - DAYS - 1]) - 1)
        if i + DAYS + 1 < len(values):
            after = filled[i + 2 : i + DAYS + 2]
            own = np.cumprod(1 + after[:, j])
            avg = growth[i + 2 : i + DAYS + 2] / growth[i + 1]
            peer = np.cumprod(1 + after[:, peers], axis=0).mean(axis=1)
            row["After"] = own[-1] - avg[-1]
            row["After vs peers"] = own[-1] - peer[-1]
            after_paths.append(np.stack([own - peer, own - avg]))
        rows.append(row)
    table = pd.DataFrame(rows)
    table["Year"] = table["Date"].dt.year
    return table, np.array(paths), np.array(after_paths)


def reactions(events, returns, market):
    """Three-day return around the declaration minus that of the average member."""
    growth = np.cumprod(1 + market.to_numpy())
    values = returns.to_numpy()
    columns = {c: k for k, c in enumerate(returns.columns)}
    out = []
    for ticker, date in zip(events["Ticker"], events["Date"]):
        i, j = returns.index.searchsorted(date), columns[ticker]
        if i < 2 or i + 2 >= len(values):
            continue
        window = values[i - 1 : i + 2, j]
        if not np.isfinite(window).all():
            continue
        out.append(np.prod(1 + window) - growth[i + 1] / growth[i - 2])
    return pd.Series(out)


def monthly(returns, mask, found):
    """Calendar time: each month, the members that cut in the twelve months before, equally weighted."""
    month_returns = (1 + returns.fillna(0)).resample("ME").prod() - 1
    month_returns = month_returns.where(returns.notna().resample("ME").sum() > 0)
    month_returns.index = month_returns.index.to_period("M")
    member = mask.resample("ME").first()
    member.index = member.index.to_period("M")
    cut_month = pd.DataFrame(False, index=month_returns.index, columns=month_returns.columns)
    for _, e in found.iterrows():
        cut_month.loc[e["Date"].to_period("M"), e["Ticker"]] = True
    recent = cut_month.shift(1, fill_value=False).rolling(12, min_periods=1).max().astype(bool)
    held = month_returns.where(recent & member)
    average = month_returns.where(member).mean(axis=1)
    return pd.DataFrame({"Cut": held.mean(axis=1), "Average": average, "Count": held.notna().sum(axis=1)}).loc["1996-02":"2025-12"]


def alpha(y, factors, columns):
    data = pd.concat([y, factors[list(columns)]], axis=1).dropna()
    X = np.column_stack([np.ones(len(data)), data[list(columns)].to_numpy()])
    beta, *_ = np.linalg.lstsq(X, data.iloc[:, 0].to_numpy(), rcond=None)
    resid = data.iloc[:, 0].to_numpy() - X @ beta
    xtx = np.linalg.inv(X.T @ X)
    s = (X * resid[:, None]).T @ (X * resid[:, None])
    for lag in range(1, 13):  # Newey-West, 12 lags
        g = (X[lag:] * resid[lag:, None]).T @ (X[:-lag] * resid[:-lag, None])
        s += (1 - lag / 13) * (g + g.T)
    se = np.sqrt(np.diag(xtx @ s @ xtx))
    return beta[0] * 12, beta[0] / se[0], len(data)


def main():
    members = members_by_month()
    tickers = sorted(set().union(*members.values()))
    returns = daily_returns(tickers)
    table = changes(dividends(tickers), spin_offs(tickers), members, set(returns.columns))
    months = pd.period_range("1989-12", "2025-12", freq="M")
    member = pd.DataFrame(False, index=months, columns=returns.columns)
    for key, names in members.items():
        member.loc[pd.Period(key), [t for t in names if t in returns.columns]] = True
    mask = member.shift(1, fill_value=False).loc[returns.index.to_period("M")].set_axis(returns.index)
    market = returns.where(mask).mean(axis=1).fillna(0)

    all_cuts = table[table["Type"] == "Cut"]
    found = first_in_a_year(all_cuts)
    study, paths, after_paths = event_study(found, members, returns, market)

    def verdict(x):
        x = x.dropna()
        return {"mean": r(x.mean()), "median": r(x.median()), "t": r(x.mean() / x.std() * np.sqrt(len(x)), 2), "n": len(x), "above": r((x > 0).mean(), 3)}

    stats = {"all cuts": len(all_cuts), "episodes": len(found)}
    stats.update({name: verdict(study[name]) for name in ["Before", "Reaction", "After", "After vs peers"]})
    stats["fifths"] = study["Fifth"].value_counts().sort_index().tolist()
    for kind in ["Raise", "Unchanged"]:
        stats[kind] = verdict(reactions(table[table["Type"] == kind], returns, market))
    half = study["Change"] <= -0.5
    stats["half or more"] = {k: verdict(study.loc[half, k]) for k in ["Reaction", "After", "After vs peers"]}
    stats["less than half"] = {k: verdict(study.loc[~half, k]) for k in ["Reaction", "After", "After vs peers"]}
    crisis = study["Year"].isin([2008, 2009, 2020])
    stats["without 2008, 2009, 2020"] = {k: verdict(study.loc[~crisis, k]) for k in ["Reaction", "After", "After vs peers"]}
    for start, end in [(1996, 2007), (2008, 2009), (2010, 2025)]:
        part = study[study["Year"].between(start, end)]
        stats[f"{start}-{end}"] = {k: verdict(part[k]) for k in ["Reaction", "After", "After vs peers"]}

    factors = pd.read_pickle(RETURNS_CACHE / "factors.pkl")
    factors.index = pd.PeriodIndex(factors.index.astype(str), freq="M")
    portfolio = monthly(returns, mask, found)
    six = ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]
    years = len(portfolio) / 12
    stats["calendar"] = {
        "cut a year": r((1 + portfolio["Cut"].fillna(portfolio["Average"])).prod() ** (1 / years) - 1),
        "average a year": r((1 + portfolio["Average"]).prod() ** (1 / years) - 1),
        "median count": r(portfolio["Count"].median(), 0),
        "market": [r(v, 4) for v in alpha(portfolio["Cut"] - factors["RF"], factors, ["Mkt-RF"])],
        "six factors": [r(v, 4) for v in alpha(portfolio["Cut"] - factors["RF"], factors, six)],
    }
    print(json.dumps(stats, indent=1, default=str))

    charts = {}
    span = list(range(1996, 2026))
    count = all_cuts.groupby(all_cuts["Date"].dt.year).size().reindex(span, fill_value=0)
    charts["dvc-count"] = {
        "title": "Dividend cuts by S&P 500 companies",
        "subtitle": "cuts of 10% or more in the regular dividend per year, by companies in the index at the time, 1996 to 2025",
        "source": SOURCE,
        "type": "bar",
        "format": "count",
        "x": [str(y) for y in span],
        "series": [{"name": "Dividend cuts", "data": [int(v) for v in count]}],
        "markers": [{"x": "2009", "label": "Financial crisis"}, {"x": "2020", "label": "Pandemic"}],
        "note": [
            "A cut is a regular dividend at least 10% below the one before, paid at the company's usual interval, with the next dividend also lower, declared while the company was in the S&P 500. Dividends that stopped altogether are not counted, because the data has no date on which a missing dividend was announced.",
            f"{len(all_cuts)} cuts from 1996 to 2025, {int(count.loc[2008:2009].sum())} of them in 2008 and 2009. Companies with a variable dividend, which moves with profits every quarter, and dividends changed by a spin-off are left out.",
        ],
    }

    days = list(range(-DAYS, 6))
    mean_path, median_path = np.nanmean(paths, axis=0), np.nanmedian(paths, axis=0)
    n = len(paths)
    charts["dvc-path"] = {
        "title": "Share price of cutting companies against the average member",
        "subtitle": f"cumulative return relative to that of the equally weighted average S&P 500 member, trading days around the declaration of the cut, {n} cuts from 1996 to 2025",
        "source": SOURCE,
        "type": "line",
        "format": "percent",
        "x": [str(d) for d in days],
        "series": [
            {"name": "Average cut", "data": [r(v) for v in mean_path]},
            {"name": "Median cut", "data": [r(v) for v in median_path]},
        ],
        "markers": [{"x": "0", "label": "Cut declared"}],
        "note": [
            f"Day 0 is the day the board declared the lower dividend. Over the three days around it the companies did {stats['Reaction']['mean']:.1%} worse than the average member (median {stats['Reaction']['median']:.1%}, t-value {stats['Reaction']['t']}). After dividend raises of 10% or more the three-day return was {stats['Raise']['mean']:+.1%} (t-value {stats['Raise']['t']}), after an unchanged dividend {stats['Unchanged']['mean']:+.1%}.",
            "Some cuts were made public before the declaration, with results or a takeover, so part of the reaction sits in the days before day 0. Each line is the company's growth of wealth divided by that of the average member over the same days, minus one.",
        ],
    }
    after_days = list(range(0, DAYS + 1))
    peer_mean = np.concatenate([[0.0], np.nanmean(after_paths[:, 0], axis=0)])
    peer_median = np.concatenate([[0.0], np.nanmedian(after_paths[:, 0], axis=0)])
    charts["dvc-after"] = {
        "title": "Return after the cut against companies with a similar fall",
        "subtitle": f"cumulative return minus that of the members in the same fifth of past-year returns, trading days after the cut, {len(after_paths)} cuts from 1996 to 2024",
        "source": SOURCE,
        "type": "line",
        "format": "percent",
        "x": [str(d) for d in after_days],
        "series": [
            {"name": "Average cut", "data": [r(v) for v in peer_mean]},
            {"name": "Median cut", "data": [r(v) for v in peer_median]},
        ],
        "note": [
            f"At each cut the members are ranked on their return over the year before and split into five groups. The peers are the members in the same group as the cutting company, equally weighted; {stats['fifths'][0]} of the {sum(stats['fifths'])} cuts came from the bottom group. Day 0 is the second trading day after the declaration.",
            f"After 250 trading days: {stats['After vs peers']['mean']:+.1%} against the peers (t-value {stats['After vs peers']['t']}, median {stats['After vs peers']['median']:+.1%}) and {stats['After']['mean']:+.1%} against the average member (t-value {stats['After']['t']}, median {stats['After']['median']:+.1%}).",
            f"Cuts of less than half trailed their peers by {-stats['less than half']['After vs peers']['mean']:.1%} (t-value {stats['less than half']['After vs peers']['t']}), cuts of half or more were {stats['half or more']['After vs peers']['mean']:+.1%} (t-value {stats['half or more']['After vs peers']['t']}).",
            f"In calendar time, an equally weighted portfolio of the members that cut in the twelve months before returned {stats['calendar']['cut a year']:.1%} a year from February 1996 to December 2025, against {stats['calendar']['average a year']:.1%} for the average member. After the Fama-French five factors and momentum its alpha was {stats['calendar']['six factors'][0]:+.1%} a year (t-value {stats['calendar']['six factors'][1]:.1f}, Newey-West standard errors).",
        ],
    }
    by_year = study.dropna(subset=["After"]).groupby("Year")["After"].mean().reindex(range(1996, 2025))
    counts = study.dropna(subset=["After"]).groupby("Year").size().reindex(range(1996, 2025), fill_value=0)
    charts["dvc-years"] = {
        "title": "Return in the year after a dividend cut, by year of the cut",
        "subtitle": "average return minus that of the equally weighted average S&P 500 member over the 250 trading days after the cut, cuts from 1996 to 2024",
        "source": SOURCE,
        "type": "bar",
        "format": "percent",
        "x": [str(y) for y in by_year.index],
        "series": [{"name": "Year after the cut", "data": [r(v) for v in by_year]}],
        "markers": [{"x": "2009", "label": "Market low"}],
        "note": [
            f"Years with few cuts swing widely: {int((counts <= 3).sum())} of the {len(counts)} years have three cuts or fewer, while 2009 has {int(counts.loc[2009])}.",
            f"Without the cuts of 2008, 2009 and 2020 the year after is {stats['without 2008, 2009, 2020']['After']['mean']:+.1%} against the average member (t-value {stats['without 2008, 2009, 2020']['After']['t']}) and {stats['without 2008, 2009, 2020']['After vs peers']['mean']:+.1%} against the peers (t-value {stats['without 2008, 2009, 2020']['After vs peers']['t']}).",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))
    study.to_pickle(CACHE / "study.pkl")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
