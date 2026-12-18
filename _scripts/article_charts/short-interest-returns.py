"""The charts of /articles/short-interest-returns.

Writes assets/data/article-charts/short-interest-returns.json and nothing else. The members of the S&P 500 at every
month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's Discovery module,
so companies that left the index later are included while they were members. Their short interest and FINRA's
average daily volume (twice a month, from the end of 2017) come from `Toolkit.get_short_interest`, the weighted
average number of shares from the quarterly income statements, the splits from `Toolkit.get_stock_splits`, the daily
prices (adjusted for splits and dividends) and volumes from `Toolkit.get_historical_data`, and the Fama-French
factors from `toolkit.performance.get_factor_returns`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/short-interest-returns.py

The members and adjusted prices are the same as those of /articles/post-earnings-announcement-drift, so that cache is
reused (PRICE_CACHE); the short interest, shares, splits and volumes are kept in CACHE, both outside the repository,
so a second run only redoes the calculations.

Each month from January 2018 to November 2025, the short interest of the settlement date in the middle of the month
(published by FINRA before the month ends) is set against the shares of the quarter before last, so both are known
at the month-end. The members are sorted into fifths on that share of the shares sold short, and on the days to
cover (short interest divided by the average daily volume), and each fifth is held with equal weights over the next
month. FINRA reports by the symbol in use on the settlement date and the members carry today's symbol, so a renamed
company can pick up another security's figures: a settlement date counts only when FINRA's average daily volume is
within a factor of two of the volume in the price data over the same days.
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

SLUG = "short-interest-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("SHI_CACHE", "/root/.cache/website-tools/short-interest-returns"))
PRICE_CACHE = Path(os.environ.get("SHI_PRICE_CACHE", "/root/.cache/website-tools/post-earnings-announcement-drift"))
FACTOR_CACHE = Path(os.environ.get("SHI_FACTOR_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members and daily prices via FinancialModelingPrep, short interest from FINRA; data to 31 December 2025"
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
FIRST, LAST = "2018-01", "2025-11"
FIFTHS = ["Least shorted", "Second", "Third", "Fourth", "Most shorted"]


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def members_by_month() -> dict:
    path = PRICE_CACHE / "members.json"
    if path.exists():
        return json.loads(path.read_text())
    PRICE_CACHE.mkdir(parents=True, exist_ok=True)
    discovery = Discovery(api_key=KEY)
    members = {}
    for month in pd.period_range("1999-06", "2025-11", freq="M"):
        date = month.to_timestamp(how="end").strftime("%Y-%m-%d")
        members[str(month)] = list(discovery.get_index_constituents("S&P 500", date=date).index)
    path.write_text(json.dumps(members))
    return members


def cached(name: str, tickers: list, step: int, build):
    path = CACHE / name
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        frames = [build(tickers[i : i + step]) for i in range(0, len(tickers), step)]
        axis = 1 if name in ("si.pkl", "volume.pkl") else 0
        pd.concat(frames, axis=axis).to_pickle(path)
    return pd.read_pickle(path)


def fetch(tickers: list):
    si = cached("si.pkl", tickers, 60, lambda t: Toolkit(t, start_date="2017-12-01", end_date="2025-12-31", progress_bar=False).get_short_interest())

    def shares(t):
        income = Toolkit(t, api_key=KEY, start_date="2016-01-01", end_date="2025-12-31", quarterly=True, progress_bar=False).get_income_statement()
        return income.xs("Weighted Average Shares", level=1)

    sh = cached("shares.pkl", tickers, 40, shares)
    # every split up to the date of the run, as the statements restate the share counts for all of them
    splits = cached("splits2.pkl", tickers, 60, lambda t: Toolkit(t, api_key=KEY, start_date="2017-01-01", end_date="2026-12-17", progress_bar=False).get_stock_splits())
    volume = cached(
        "volume.pkl",
        tickers,
        40,
        lambda t: Toolkit(t, api_key=KEY, start_date="2017-11-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False).get_historical_data(period="daily")["Volume"],
    )
    prices = pd.read_pickle(PRICE_CACHE / "prices.pkl")
    factors = pd.read_pickle(FACTOR_CACHE / "factors.pkl")
    for frame in (prices, volume):
        if hasattr(frame.index, "to_timestamp"):
            frame.index = frame.index.to_timestamp()
    return si, sh, splits, volume, prices, factors


def monthly_returns(prices: pd.DataFrame) -> pd.DataFrame:
    prices = prices.loc["2017-01-01":"2025-12-31"].astype("float64")
    prices = prices.loc[:, ~prices.columns.duplicated()].drop(columns=BORROWED, errors="ignore")
    daily = prices.pct_change(fill_method=None)
    # price errors: stale prices that jump, jumps undone within a week, impossible moves
    big = daily.abs() > 0.25
    stale = (daily == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
    daily = daily.mask((big & stale) | (big & undone) | (daily > 1.0) | (daily < -0.95))
    # a missing day (also after delisting) counts as no change: the money stays at the last price
    monthly = (1 + daily.fillna(0)).resample("ME").prod() - 1
    listed = prices.resample("ME").last().notna()
    return monthly, listed


def short_interest(si: pd.DataFrame, splits: pd.DataFrame, volume: pd.DataFrame):
    """The short interest on today's share basis and the days to cover, only where FINRA's volume matches the price data."""
    index = pd.DatetimeIndex(si.index.to_timestamp() if hasattr(si.index, "to_timestamp") else si.index)
    shorted = si["Short Interest"].copy()
    days = si["Days to Cover"].copy()
    finra_volume = si["Average Daily Volume"].copy()
    for frame in (shorted, days, finra_volume):
        frame.index = index
    splits = splits[splits["Split Type"] == "stock-split"]
    for (ticker, date), row in splits.iterrows():
        if ticker in shorted.columns:
            earlier = shorted.index < pd.Timestamp(date)
            shorted.loc[earlier, ticker] *= row["Numerator"] / row["Denominator"]
            finra_volume.loc[earlier, ticker] *= row["Numerator"] / row["Denominator"]
    own = pd.DataFrame(index=index[1:], columns=finra_volume.columns, dtype=float)
    for start, stop in zip(index[:-1], index[1:]):
        own.loc[stop] = volume.loc[(volume.index > start) & (volume.index <= stop)].mean().reindex(finra_volume.columns)
    ratio = finra_volume.loc[index[1:]] / own
    match = ((ratio >= 0.5) & (ratio <= 2)).reindex(index).fillna(False).astype(bool)
    print("settlement dates kept", round(match.values[1:].mean(), 4), "median volume ratio", round(float(np.nanmedian(ratio.values)), 4))
    return shorted.where(match), days.where(match)


def panel(members: dict, shorted: pd.DataFrame, days: pd.DataFrame, shares: pd.DataFrame, monthly: pd.DataFrame, listed: pd.DataFrame) -> pd.DataFrame:
    shares = shares.copy()
    shares.columns = pd.PeriodIndex(shares.columns.astype(str), freq="Q")
    rows = []
    for month in pd.period_range(FIRST, "2025-12", freq="M"):
        end = month.to_timestamp(how="end").normalize()
        mid = (shorted.index.to_period("M") == month) & (shorted.index.day <= 20)
        level, cover = shorted.loc[mid].iloc[-1], days.loc[mid].iloc[-1]
        # the shares of the quarter before last: filed before the month-end
        count = shares[month.asfreq("Q") - 2]
        following = end + pd.offsets.MonthEnd(1)
        for ticker in members.get(str(month), members[LAST]):
            if ticker not in monthly.columns or not listed.at[end, ticker]:
                continue
            n = count.get(ticker, np.nan)
            rows.append(
                {
                    "Month": month,
                    "Ticker": ticker,
                    "Ratio": level.get(ticker, np.nan) / n if n and n > 0 else np.nan,
                    "Days": cover.get(ticker, np.nan),
                    "Next": monthly.at[following, ticker] if following in monthly.index else np.nan,
                }
            )
    return pd.DataFrame(rows)


def fifths(p: pd.DataFrame, column: str, k: int = 5) -> pd.DataFrame:
    d = p.dropna(subset=[column, "Next"]).copy()
    d["Group"] = d.groupby("Month")[column].transform(lambda s: pd.qcut(s.rank(method="first"), k, labels=False))
    return d.groupby(["Month", "Group"])["Next"].mean().unstack()


def annual(monthly: pd.Series) -> float:
    return (1 + monthly).prod() ** (12 / len(monthly)) - 1


def tvalue(x: pd.Series) -> float:
    return x.mean() / x.std() * np.sqrt(len(x))


def alpha(y: pd.Series, factors: pd.DataFrame):
    """Return per year left after the factors (intercept times 12) and its t-value."""
    X = np.column_stack([np.ones(len(y)), factors.values])
    beta = np.linalg.lstsq(X, y.values, rcond=None)[0]
    residual = y.values - X @ beta
    variance = residual @ residual / (len(y) - X.shape[1]) * np.linalg.inv(X.T @ X)
    return beta[0] * 12, beta[0] / np.sqrt(variance[0, 0]), beta[1]


def main():
    members = members_by_month()
    tickers = sorted({t for month, names in members.items() if month >= "2017-12" for t in names})
    si, sh, splits, volume, prices, factors = fetch(tickers)
    monthly, listed = monthly_returns(prices)
    shorted, days = short_interest(si, splits, volume)
    p = panel(members, shorted, days, sh, monthly, listed)
    p = p.dropna(subset=["Ratio"])
    held = p[p["Month"] <= pd.Period(LAST, "M")].dropna(subset=["Next"])
    count = held.groupby("Month").size()
    print("members with data per month", count.min(), count.max(), "months", len(count))
    charts = {}

    # 1. how much is sold short: the median member and the most shorted fifth
    p["Group"] = p.groupby("Month")["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    median = p.groupby("Month")["Ratio"].median()
    most = p[p["Group"] == 4].groupby("Month")["Ratio"].mean()
    least = p[p["Group"] == 0].groupby("Month")["Ratio"].mean()
    print("median", round(median.iloc[0], 4), "min", median.idxmin(), round(median.min(), 4), "last", round(median.iloc[-1], 4), "mean of median", round(median.mean(), 4))
    print("most shorted fifth average", round(most.mean(), 4), "least", round(least.mean(), 4), "max single", round(p["Ratio"].max(), 3))
    labels = [m.strftime("%b %Y") for m in median.index]
    charts["shi-level"] = {
        "type": "line",
        "title": "Share of the shares of S&P 500 companies sold short",
        "subtitle": "short interest in the middle of each month as % of the shares, typical (median) member and average of the most shorted fifth, January 2018 to December 2025",
        "source": SOURCE,
        "format": "percent",
        "x": labels,
        "markers": [{"x": "Mar 2020", "label": "Pandemic"}],
        "series": [
            {"name": "Most shorted fifth", "data": [r(v) for v in most]},
            {"name": "Typical member", "data": [r(v) for v in median]},
        ],
        "note": [
            "Short interest is the number of shares sold short and not yet bought back, reported by FINRA for the settlement date in the middle and at the end of each month. The share is set against the weighted average number of shares in the income statement of the quarter before last, both on the share basis after all later splits.",
            f"Members with data: {count.min()} to {count.max()} a month. A settlement date counts only when FINRA's average daily volume is within a factor of two of the volume in the price data over the same days, which leaves out companies whose symbol FINRA used for another security at the time.",
        ],
    }

    # 2. the fifths on the share of shares sold short, held over the next month
    ratio = fifths(held, "Ratio")
    every = held.groupby("Month")["Next"].mean()
    a = [annual(ratio[g]) for g in range(5)]
    vol = [ratio[g].std() * np.sqrt(12) for g in range(5)]
    gap = ratio[4] - ratio[0]
    print("share fifths per year", [round(x, 4) for x in a], "all", round(annual(every), 4), "vol", [round(x, 3) for x in vol])
    print("gap most-least per year", round(gap.mean() * 12, 4), "t", round(tvalue(gap), 2), "ahead months", round((gap > 0).mean(), 2))
    top = fifths(held, "Ratio", 20)[19]
    print("most shorted twentieth", round(annual(top), 4), "vol", round(top.std() * np.sqrt(12), 3), "gap vs all", round((top - every).mean() * 12, 4), "t", round(tvalue(top - every), 2), "names", held.groupby("Month").size().median() / 20)
    growth = (1 + ratio).cumprod()
    total = (1 + every).cumprod()
    x = ["Jan 2018"] + [(m + 1).strftime("%b %Y") for m in ratio.index]
    charts["shi-growth"] = {
        "type": "line",
        "title": "Growth of $1 in the most and least shorted S&P 500 companies",
        "subtitle": "fifths of the members sorted each month on the share of their shares sold short, equal-weighted, held over the next month, dividends included, end of January 2018 to December 2025",
        "source": SOURCE,
        "format": "price",
        "x": x,
        "markers": [{"x": "Mar 2020", "label": "Pandemic"}],
        "series": [
            {"name": "Least shorted fifth", "data": [1.0] + [r(v, 3) for v in growth[0]]},
            {"name": "All members", "data": [1.0] + [r(v, 3) for v in total]},
            {"name": "Most shorted fifth", "data": [1.0] + [r(v, 3) for v in growth[4]]},
        ],
        "note": [
            f"Least shorted fifth: {a[0]:.1%} a year, volatility {vol[0]:.1%}. All members: {annual(every):.1%}. Most shorted fifth: {a[4]:.1%} a year, volatility {vol[4]:.1%}. The gap between the two fifths could simply be chance (t-value {tvalue(gap):.1f} over {len(gap)} months).",
            "The sort uses the short interest of the settlement date in the middle of the month, which FINRA publishes before the month ends, and the portfolios are formed at the month-end. Before costs; a company that leaves the data while held keeps its last price.",
        ],
    }

    # 3. days to cover against the share of shares sold short
    cover = fifths(held, "Days")
    b = [annual(cover[g]) for g in range(5)]
    cgap = cover[4] - cover[0]
    print("days to cover fifths per year", [round(x, 4) for x in b], "gap", round(cgap.mean() * 12, 4), "t", round(tvalue(cgap), 2))
    medians = held.assign(Group=held.groupby("Month")["Days"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False)))
    print("median days to cover by fifth", medians.groupby("Group")["Days"].median().round(2).to_dict())
    print("rank correlation share vs days", round(held.groupby("Month").apply(lambda d: d["Ratio"].rank().corr(d["Days"].rank())).mean(), 2))
    # days to cover within fifths of the share sold short, and the other way round
    both = held.dropna(subset=["Days"]).copy()
    both["R"] = both.groupby("Month")["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    both["D"] = both.groupby(["Month", "R"])["Days"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    inner = both.groupby(["Month", "D"])["Next"].mean().unstack()
    print("days within share fifths", round((inner[4] - inner[0]).mean() * 12, 4), "t", round(tvalue(inner[4] - inner[0]), 2))
    both["D2"] = both.groupby("Month")["Days"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    both["R2"] = both.groupby(["Month", "D2"])["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    inner2 = both.groupby(["Month", "R2"])["Next"].mean().unstack()
    print("share within days fifths", round((inner2[4] - inner2[0]).mean() * 12, 4), "t", round(tvalue(inner2[4] - inner2[0]), 2))
    charts["shi-cover"] = {
        "type": "tabs",
        "title": "Return per year of S&P 500 companies by how heavily they were sold short",
        "source": SOURCE,
        "note": [
            "Days to cover is the short interest divided by the average daily volume over the two weeks before: the number of trading days it would take the short sellers to buy back their shares. FINRA calculates it with the short interest.",
            f"Highest minus lowest fifth: days to cover {cgap.mean() * 12:.1%} a year (t-value {tvalue(cgap):.1f}), share of shares sold short {gap.mean() * 12:.1%} (t-value {tvalue(gap):.1f}), averages of the monthly gaps times 12. Sorted on days to cover within fifths of the share sold short, the gap stays {(inner[4] - inner[0]).mean() * 12:.1%}; sorted the other way round it is {(inner2[4] - inner2[0]).mean() * 12:.1%}.",
            "Equal-weighted, held over the month after the sort, dividends included, before costs, February 2018 to December 2025.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Days to cover",
                "title": "Return per year by days to cover",
                "subtitle": "fifths of the S&P 500 members sorted each month on days to cover, equal-weighted, next month, February 2018 to December 2025",
                "format": "percent",
                "x": ["Fewest days", "Second", "Third", "Fourth", "Most days"],
                "series": [{"name": "Return per year", "data": [r(v, 3) for v in b]}],
            },
            {
                "type": "bar",
                "label": "Share sold short",
                "title": "Return per year by the share of shares sold short",
                "subtitle": "fifths of the S&P 500 members sorted each month on short interest as % of the shares, equal-weighted, next month, February 2018 to December 2025",
                "format": "percent",
                "x": FIFTHS,
                "series": [{"name": "Return per year", "data": [r(v, 3) for v in a]}],
            },
        ],
    }

    # 4. where it misleads: calendar years, market risk and the two halves
    f = factors.copy()
    if not isinstance(f.index, pd.PeriodIndex):
        f.index = pd.PeriodIndex(f.index, freq="M")
    shifted = {name: frame.set_axis(frame.index + 1) for name, frame in (("share", ratio), ("days", cover))}
    adjusted = {}
    for name, frame in shifted.items():
        ff = f.reindex(frame.index)
        long_short = frame[4] - frame[0]
        capm = alpha(long_short, ff[["Mkt-RF"]])
        six = alpha(long_short, ff[["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]])
        beta = alpha(frame[4] - ff["RF"], ff[["Mkt-RF"]])[2]
        adjusted[name] = (capm, six, beta)
        print(f"{name}: after market {capm[0]:.4f} t {capm[1]:.2f}; after six factors {six[0]:.4f} t {six[1]:.2f}; market beta of the highest fifth {beta:.2f}")
    for start, stop in (("2018-01", "2021-12"), ("2022-01", LAST)):
        for name, frame in (("share", ratio), ("days", cover)):
            g = (frame[4] - frame[0]).loc[start:stop]
            print(f"  {start} to {stop} {name}: highest {annual(frame[4].loc[start:stop]):.4f} lowest {annual(frame[0].loc[start:stop]):.4f} gap {g.mean() * 12:.4f} t {tvalue(g):.2f}")
    yearly = (1 + shifted["share"]).groupby(shifted["share"].index.year).prod() - 1
    all_years = (1 + every.set_axis(every.index + 1)).groupby((every.index + 1).year).prod() - 1
    print(pd.concat([yearly[[0, 4]], all_years.rename("all")], axis=1).round(3))
    spring = shifted["share"].loc["2020-04":"2021-02"]
    print("Apr 2020 to Feb 2021: most", round((1 + spring[4]).prod() - 1, 3), "least", round((1 + spring[0]).prod() - 1, 3))
    crash = shifted["share"].loc["2020-02":"2020-03"]
    print("Feb-Mar 2020: most", round((1 + crash[4]).prod() - 1, 3), "least", round((1 + crash[0]).prod() - 1, 3))
    years = [str(y) for y in yearly.index]
    charts["shi-years"] = {
        "type": "bar",
        "title": "Return of the most and least shorted S&P 500 companies by year",
        "subtitle": "fifths of the members sorted each month on the share of their shares sold short, equal-weighted, dividends included, calendar years 2018 (from February) to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": years,
        "series": [
            {"name": "Least shorted fifth", "data": [r(v) for v in yearly[0]]},
            {"name": "All members", "data": [r(v) for v in all_years.reindex(yearly.index)]},
            {"name": "Most shorted fifth", "data": [r(v) for v in yearly[4]]},
        ],
        "note": [
            "2018 covers February to December, the months after the first sort.",
            f"The most shorted fifth moved {adjusted['share'][2]:.1f} times as much as the market. The gap between the most and least shorted fifths, as an average of the monthly gaps, was {gap.mean() * 12:.1%} a year, {adjusted['share'][0][0]:.1%} after the market factor (t-value {adjusted['share'][0][1]:.1f}) and {adjusted['share'][1][0]:.1%} after the Fama-French five factors and momentum (t-value {adjusted['share'][1][1]:.1f}).",
            f"Sorted on days to cover instead, the gap was {cgap.mean() * 12:.1%} a year, {adjusted['days'][0][0]:.1%} after the market factor (t-value {adjusted['days'][0][1]:.1f}) and {adjusted['days'][1][0]:.1%} after the six factors (t-value {adjusted['days'][1][1]:.1f}).",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
