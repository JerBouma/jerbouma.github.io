"""The charts of /articles/insider-buying-returns.

Writes assets/data/article-charts/insider-buying-returns.json and nothing else. The members of the S&P 500 at every
month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's Discovery module,
so companies that left the index later are included while they were members. Their quarterly insider trade
statistics (open market purchases and sales reported on Form 4) come from `Toolkit.get_insider_trade_statistics`,
their daily prices (adjusted for splits and dividends) and those of SPY from `Toolkit.get_historical_data`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/insider-buying-returns.py

The members and prices are the same as those of /articles/post-earnings-announcement-drift, so that cache is reused
(PRICE_CACHE); the insider statistics are fetched in groups of 40 tickers and kept in CACHE, both outside the
repository, so a second run only redoes the calculations.

A company counts in a quarter from 2004 (the data holds few insider statistics before it; Form 4 is filed electronically from mid-2003) when it was
a member at the quarter's last month-end and the data holds insider statistics for it. A quarter without a row
between a company's first and last row has no reported trades and counts as zero. Each quarter the members are split
into those whose insiders made at least one open market purchase in the quarter and the rest, and each group is held
with equal weights over the next quarter, from the quarter-end. A company that leaves the data while held keeps its
last price.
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

SLUG = "insider-buying-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("INB_CACHE", "/root/.cache/website-tools/insider-buying"))
PRICE_CACHE = Path(os.environ.get("INB_PRICE_CACHE", "/root/.cache/website-tools/post-earnings-announcement-drift"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members, insider trade statistics (SEC Form 4) and daily prices via FinancialModelingPrep; data to 31 December 2025"
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
FIRST, LAST = "2004Q1", "2025Q4"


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


def fetch(tickers: list):
    CACHE.mkdir(parents=True, exist_ok=True)
    if not (CACHE / "stats.pkl").exists():
        frames = []
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="2000-01-01", end_date="2025-12-31", progress_bar=False)
            frames.append(toolkit.get_insider_trade_statistics())
        pd.concat(frames).to_pickle(CACHE / "stats.pkl")
    if not (PRICE_CACHE / "prices.pkl").exists():
        frames = []
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", progress_bar=False)
            frames.append(toolkit.get_historical_data(period="daily")["Adj Close"].drop(columns="Benchmark", errors="ignore"))
        pd.concat(frames, axis=1).to_pickle(PRICE_CACHE / "prices.pkl")
    if not (PRICE_CACHE / "spy.pkl").exists():
        toolkit = Toolkit(["SPY"], api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        toolkit.get_historical_data(period="daily")[["Adj Close"]].droplevel(0, axis=1).to_pickle(PRICE_CACHE / "spy.pkl")
    stats = pd.read_pickle(CACHE / "stats.pkl")
    prices = pd.read_pickle(PRICE_CACHE / "prices.pkl")
    spy = pd.read_pickle(PRICE_CACHE / "spy.pkl")["SPY"]
    for frame in (prices, spy):
        if hasattr(frame.index, "to_timestamp"):
            frame.index = frame.index.to_timestamp()
    return stats, prices, spy


def monthly_returns(prices: pd.DataFrame) -> pd.DataFrame:
    prices = prices.loc["2003-01-01":"2025-12-31"].astype("float64")
    prices = prices.loc[:, ~prices.columns.duplicated()].drop(columns=BORROWED, errors="ignore")
    daily = prices.pct_change(fill_method=None)
    # price errors: stale prices that jump, jumps undone within a week, impossible moves
    big = daily.abs() > 0.25
    stale = (daily == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
    daily = daily.mask((big & stale) | (big & undone) | (daily > 1.0) | (daily < -0.95))
    # a missing day (also after delisting) counts as no change: the money stays at the last price
    return (1 + daily.fillna(0)).resample("ME").prod() - 1


def quarterly_statistics(stats: pd.DataFrame) -> pd.DataFrame:
    """One row per company and quarter from its first to its last row; quarters without a row are zero."""
    s = stats.reset_index()
    s.columns = ["Ticker", "Period"] + list(s.columns[2:])
    s["Period"] = pd.PeriodIndex(s["Period"].astype(str), freq="Q")
    s = s.drop_duplicates(["Ticker", "Period"]).set_index(["Ticker", "Period"])[["Total Purchases", "Total Sales"]]
    full = []
    for ticker, group in s.groupby(level="Ticker"):
        periods = group.index.get_level_values("Period")
        span = pd.period_range(periods.min(), periods.max(), freq="Q")
        full.append(group.droplevel("Ticker").reindex(span, fill_value=0).assign(Ticker=ticker))
    out = pd.concat(full).rename_axis("Period").reset_index()
    return out.set_index(["Period", "Ticker"])


def panel(members: dict, stats: pd.DataFrame, monthly: pd.DataFrame) -> pd.DataFrame:
    rows = []
    growth = (1 + monthly).cumprod()
    for quarter in pd.period_range(FIRST, LAST, freq="Q"):
        month = quarter.asfreq("M", "end")
        end = month.to_timestamp(how="end").normalize() + pd.offsets.MonthEnd(0)
        for ticker in members.get(str(month), []):
            if (quarter, ticker) not in stats.index or ticker not in monthly.columns:
                continue
            row = stats.loc[(quarter, ticker)]
            level = growth[ticker]

            def change(start, stop):
                if stop > level.index[-1] or start < level.index[0]:
                    return np.nan
                return level.at[stop] / level.at[start] - 1

            rows.append(
                {
                    "Quarter": quarter,
                    "Ticker": ticker,
                    "Purchases": row["Total Purchases"],
                    "Sales": row["Total Sales"],
                    "Next quarter": change(end, end + pd.offsets.MonthEnd(3)),
                    "Next year": change(end, end + pd.offsets.MonthEnd(12)),
                    "Past year": change(end - pd.offsets.MonthEnd(12), end),
                }
            )
    p = pd.DataFrame(rows)
    p["Buyer"] = p["Purchases"] > 0
    p = p.sort_values(["Ticker", "Quarter"])
    before = p.groupby("Ticker")["Purchases"].transform(lambda x: x.shift(1).rolling(8, min_periods=8).sum())
    p["First buy"] = p["Buyer"] & (before == 0)
    return p.sort_values(["Quarter", "Ticker"]).reset_index(drop=True)


def annual(quarterly: pd.Series) -> float:
    return (1 + quarterly).prod() ** (4 / len(quarterly)) - 1


def gap_test(a: pd.Series, b: pd.Series):
    gap = (a - b).dropna()
    return gap.mean() * 4, gap.mean() / (gap.std() / np.sqrt(len(gap))), len(gap)


def main():
    members = members_by_month()
    tickers = sorted({t for month, names in members.items() if month >= "2002-01" for t in names})
    stats, prices, spy = fetch(tickers)
    monthly = monthly_returns(prices)
    p = panel(members, quarterly_statistics(stats), monthly)
    held = p[p["Quarter"] <= pd.Period("2025Q3", "Q")]
    charts, notes = {}, {}

    # 1. the share of members with an insider purchase, by quarter, and SPY over the year before
    share = p.groupby("Quarter")["Buyer"].mean()
    spy_m = spy.resample("ME").last()
    ends = [q.asfreq("M", "end").to_timestamp(how="end").normalize() + pd.offsets.MonthEnd(0) for q in share.index]
    past = pd.Series([spy_m.get(e) / spy_m.get(e - pd.offsets.MonthEnd(12)) - 1 for e in ends], index=share.index)
    nxt = pd.Series([spy_m.get(e + pd.offsets.MonthEnd(12), np.nan) / spy_m.get(e) - 1 for e in ends], index=share.index)
    count = p.groupby("Quarter").size()
    print("members with data per quarter", count.min(), count.max(), "share mean", round(share.mean(), 3), "max", share.idxmax(), round(share.max(), 3))
    print(share.sort_values(ascending=False).head(6).round(3).to_dict())
    print("corr share vs past SPY", round(share.corr(past), 2), "vs next", round(share.corr(nxt), 2))
    print("past year: buyers median", round(p[p.Buyer]["Past year"].median(), 3), "others", round(p[~p.Buyer]["Past year"].median(), 3))
    labels = [f"{q.year} Q{q.quarter}" for q in share.index]
    charts["ins-share"] = {
        "type": "line",
        "title": "Share of S&P 500 companies whose insiders bought shares",
        "subtitle": "companies with at least one open market purchase by an officer, director or large shareholder in the quarter, % of members with data, 2004 to 2025",
        "source": SOURCE,
        "format": "percent",
        "area": True,
        "x": labels,
        "markers": [
            {"x": "2008 Q4", "label": "Lehman"},
            {"x": "2011 Q3", "label": "US downgrade"},
            {"x": "2020 Q1", "label": "Pandemic"},
        ],
        "series": [{"name": "Companies with insider purchases", "data": [r(v) for v in share]}],
        "note": [
            "A purchase is an open market purchase by an officer, director or large shareholder, counted by FinancialModelingPrep from the SEC Form 4 filings.",
            f"The share is of the S&P 500 members at the quarter's end that the data holds insider statistics for: {count.min()} to {count.max()} companies a quarter. A quarter without any reported trade counts as no purchase.",
            f"Across the quarters the share moved against the S&P 500's return over the year before (correlation {share.corr(past):.2f}): insiders bought more after prices fell.",
        ],
    }

    # 2. quarterly rebuilt portfolios of buyers and the rest
    q_ret = held.groupby(["Quarter", "Buyer"])["Next quarter"].mean().unstack()
    every = held.groupby("Quarter")["Next quarter"].mean()
    a_buy, a_rest, a_all = annual(q_ret[True]), annual(q_ret[False]), annual(every)
    vol_buy, vol_rest = q_ret[True].std() * 2, q_ret[False].std() * 2
    g, t, n = gap_test(q_ret[True], q_ret[False])
    print(f"portfolios: buyers {a_buy:.4f} rest {a_rest:.4f} all {a_all:.4f} vol {vol_buy:.3f} {vol_rest:.3f} gap/yr {g:.4f} t {t:.2f} n {n}")
    print("buyers per quarter", held.groupby("Quarter")["Buyer"].sum().median(), "ahead in quarters", round(((q_ret[True] - q_ret[False]) > 0).mean(), 2))
    growth = (1 + q_ret).cumprod()
    x = ["2004 Q1"] + [f"{q.year} Q{q.quarter}" for q in (q_ret.index + 1)]
    charts["ins-growth"] = {
        "type": "line",
        "title": "Growth of $1 in S&P 500 companies with and without insider purchases",
        "subtitle": "equal-weighted, rebuilt every quarter from the purchases of the quarter before, dividends included, end of March 2004 to December 2025, log scale",
        "source": SOURCE,
        "format": "price",
        "log": True,
        "x": x,
        "series": [
            {"name": "Insiders bought", "data": [1.0] + [r(v, 3) for v in growth[True]]},
            {"name": "No insider purchase", "data": [1.0] + [r(v, 3) for v in growth[False]]},
        ],
        "note": [
            f"Insiders bought: {a_buy:.1%} a year, volatility {vol_buy:.1%}. No insider purchase: {a_rest:.1%} a year, volatility {vol_rest:.1%}. The gap could simply be chance (t-value {t:.1f} over {n} quarters).",
            "A company enters the portfolio at the end of the quarter in which its insiders bought and is held for the next quarter. The purchases are public by then: Form 4 is due within two business days of the trade.",
            "Before costs. A company that leaves the data while held keeps its last price.",
        ],
    }
    notes["portfolio"] = (a_buy, a_rest, vol_buy, vol_rest, t)

    # 3. the checks: return per year above the members without insider purchases
    rest = q_ret[False]
    variants = {}

    def group(mask):
        return held[mask].groupby("Quarter")["Next quarter"].mean().reindex(rest.index)

    variants["Any insider purchase"] = gap_test(q_ret[True], rest)
    variants["First purchase in two years"] = gap_test(group(held["First buy"]), rest)
    variants["Three or more purchases"] = gap_test(group(held["Purchases"] >= 3), rest)
    variants["Purchases, no sales"] = gap_test(group(held["Buyer"] & (held["Sales"] == 0)), rest)
    # same past-year return: the gap within fifths of the past year's return, averaged over the fifths
    h = held.dropna(subset=["Past year"]).copy()
    h["Fifth"] = h.groupby("Quarter")["Past year"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    within = h.groupby(["Quarter", "Fifth", "Buyer"])["Next quarter"].mean().unstack()
    within_gap = (within[True] - within[False]).groupby(level="Quarter").mean()
    variants["Same fall in the year before"] = gap_test(within_gap, pd.Series(0.0, index=within_gap.index))
    early = q_ret.index <= pd.Period("2014Q4", "Q")
    variants["2004 to 2014"] = gap_test(q_ret[True][early], rest[early])
    variants["2015 to 2025"] = gap_test(q_ret[True][~early], rest[~early])
    print("share of buyers in each past-return fifth", h.groupby("Fifth")["Buyer"].mean().round(3).to_dict())
    # sales: the fifth of members with the most open market sales against those with none
    sellers = held[held["Sales"] > 0]
    cut = sellers.groupby("Quarter")["Sales"].transform(lambda s: s.quantile(0.8))
    heavy = held.loc[sellers.index[sellers["Sales"] >= cut]].groupby("Quarter")["Next quarter"].mean()
    none = held[held["Sales"] == 0].groupby("Quarter")["Next quarter"].mean()
    sales_gap = gap_test(heavy, none)
    print("first buys per quarter", held.groupby("Quarter")["First buy"].sum().median(), "3+ per quarter", held.groupby("Quarter").apply(lambda d: (d.Purchases >= 3).sum()).median())
    for k, v in variants.items():
        print(f"  {k}: {v[0]:.4f} t {v[1]:.2f} n {v[2]}")
    print(f"  heavy sellers vs none: {sales_gap[0]:.4f} t {sales_gap[1]:.2f}")
    names = list(variants)
    charts["ins-checks"] = {
        "type": "tabs",
        "title": "Return of S&P 500 companies with insider purchases above those without",
        "source": SOURCE,
        "note": [
            "Each bar is the average quarterly return of the group minus that of the members without an insider purchase in the same quarter, times four, held for the quarter after the purchases. Same fall in the year before compares buyers and non-buyers within fifths of the members sorted on their return over the year before, and averages the five gaps.",
            "t-values of the gaps: " + "; ".join(f"{k} {v[1]:.1f}" for k, v in variants.items()) + f"; most sales {sales_gap[1]:.1f}. None reaches 2, so each gap could simply be chance.",
            "First purchase in two years: the insiders of the company made no open market purchase in the eight quarters before, the nearest this quarterly data gets to the opportunistic trades of Cohen, Malloy and Pomorski (2012).",
        ],
        "tabs": [
            {
                "type": "hbar",
                "label": "Purchases",
                "title": "Return per year above companies without insider purchases",
                "subtitle": "equal-weighted, quarter after the purchases, percentage points a year, 2004 to 2025",
                "format": "percent",
                "x": names,
                "series": [{"name": "Gap per year", "data": [r(variants[k][0]) for k in names]}],
            },
            {
                "type": "hbar",
                "label": "Sales",
                "title": "Return per year of the heaviest sellers above companies without insider sales",
                "subtitle": "fifth of members with the most open market sales by insiders against members with none, equal-weighted, quarter after, percentage points a year, 2004 to 2025",
                "format": "percent",
                "x": ["Most insider sales"],
                "series": [{"name": "Gap per year", "data": [r(sales_gap[0])]}],
            },
        ],
    }

    # 4. the share of buyers against the S&P 500 in the year after
    valid = nxt.dropna()
    top = share[valid.index] >= share[valid.index].quantile(0.8)
    print("next year after top fifth quarters", round(valid[top].mean(), 3), "others", round(valid[~top].mean(), 3), list(valid[top].index.astype(str)))
    print("corr share vs next year", round(share[valid.index].corr(valid), 2))
    for q in ["2007Q3", "2007Q4", "2008Q1", "2008Q4", "2009Q1", "2011Q3", "2015Q3", "2020Q1"]:
        print(q, round(share[pd.Period(q)], 3), round(nxt[pd.Period(q)], 3))
    # only the quarters the text names carry their name; the tooltip names every point
    named = {"2007Q4": "left", "2008Q4": "left", "2011Q3": "left", "2020Q1": "left"}
    points = []
    for q in valid.index:
        point = {"name": f"{q.year} Q{q.quarter}", "x": r(share[q]), "y": r(valid[q])}
        if str(q) in named:
            point["pos"] = named[str(q)]
        else:
            point["label"] = False
        points.append(point)
    charts["ins-market"] = {
        "type": "scatter",
        "title": "Insider buying and the S&P 500 in the year after",
        "subtitle": "share of S&P 500 companies with an insider purchase in the quarter against the return of SPY in the 12 months after the quarter, dividends included, 2004 to 2024",
        "source": "S&P 500 members, insider trade statistics (SEC Form 4) and SPY daily prices via FinancialModelingPrep; data to 31 December 2025",
        "xname": "Companies with insider purchases",
        "yname": "SPY, next 12 months",
        "xformat": "percent",
        "yformat": "percent",
        "highlight": [i for i, p_ in enumerate(points) if p_["name"] in ("2007 Q4", "2008 Q4")],
        "points": points,
        "note": [
            f"Correlation between the share and the return in the year after: {share[valid.index].corr(valid):.2f}. The 12-month periods of consecutive quarters overlap.",
            "The last quarter is the end of 2024, the last with a full year of prices after it.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
