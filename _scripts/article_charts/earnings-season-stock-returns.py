"""The charts of /articles/earnings-season-stock-returns.

Writes assets/data/article-charts/earnings-season-stock-returns.json and nothing else. The members of the S&P 500
at every month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's
Discovery module, so companies that left the index later are included while they were members. Their earnings
release dates come from `Toolkit.get_earnings_calendar`, their daily prices and those of SPY from
`Toolkit.get_historical_data`, and the S&P 500 index (^GSPC) from Yahoo Finance through the Toolkit:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/earnings-season-stock-returns.py

About 1,240 tickers were members at some point from mid-1999 to 2025. Their data is fetched in groups of 50 and
kept in CACHE (outside the repository), so a second run only redoes the calculations.

A release counts when the company was a member at the month-end before it. A week runs from Saturday to Friday,
and its return is the S&P 500's change from the last close of the week before to the last close of the week. The
weeks of each calendar quarter are ranked on the number of releases, and the five with the most are the busy
weeks of that quarter (they held about 84% of the releases). From 1950 to 1999, before the release dates, the
busy weeks are the third to the seventh week after each quarter end, the five weeks that held 82% of the releases
from 2000 to 2025.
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

SLUG = "earnings-season-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("ERS_CACHE", "/root/.cache/website-tools/earnings-season"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE_MEMBERS = "S&P 500 members, earnings release dates and daily share prices via FinancialModelingPrep; data to 31 December 2025"
SOURCE_INDEX = "S&P 500 members and earnings release dates via FinancialModelingPrep; S&P Dow Jones Indices, S&P 500 via Yahoo Finance; data to 31 December 2025"
SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance; S&P 500 earnings release dates via FinancialModelingPrep; data to 31 December 2025"
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def to_dates(frame):
    if isinstance(frame.index, pd.PeriodIndex):
        frame.index = frame.index.to_timestamp()
    return frame


def members_by_month() -> dict:
    path = CACHE / "members.json"
    if path.exists():
        return json.loads(path.read_text())
    discovery = Discovery(api_key=KEY)
    members = {}
    for month in pd.period_range("1999-06", "2025-11", freq="M"):
        date = month.to_timestamp(how="end").strftime("%Y-%m-%d")
        members[str(month)] = list(discovery.get_index_constituents("S&P 500", date=date).index)
    path.write_text(json.dumps(members))
    return members


def releases(members: dict) -> pd.DataFrame:
    """Every earnings release of a member (a member at the month-end before it), 2000 to 2025."""
    CACHE.mkdir(parents=True, exist_ok=True)
    tickers = sorted({t for names in members.values() for t in names})
    frames = []
    for i in range(0, len(tickers), 50):
        path = CACHE / f"cal_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 50], api_key=KEY, start_date="1999-01-01", end_date="2025-12-31", progress_bar=False)
            calendar = toolkit.get_earnings_calendar()
            (calendar if calendar is not None else pd.DataFrame()).to_pickle(path)
        frames.append(pd.read_pickle(path))
    calendar = pd.concat([f for f in frames if not f.empty])
    e = calendar.reset_index().iloc[:, :2]
    e.columns = ["Ticker", "Date"]
    e["Date"] = pd.to_datetime(e["Date"].astype(str))
    e = e.drop_duplicates(["Ticker", "Date"])
    before = (e["Date"].dt.to_period("M") - 1).astype(str)
    sets = {month: set(names) for month, names in members.items()}
    e = e[[t in sets.get(m, ()) for t, m in zip(e["Ticker"], before)]]
    return e[(e["Date"] >= "2000-01-01") & (e["Date"] <= "2025-12-31")].reset_index(drop=True)


def coverage(e: pd.DataFrame, members: dict, year: int) -> float:
    """Share of the members (at the month-end before each quarter) with a release in the calendar that quarter, averaged over the year."""
    shares = []
    for quarter in pd.period_range(f"{year}Q1", f"{year}Q4", freq="Q"):
        names = set(members.get(str(quarter.start_time.to_period("M") - 1), []))
        released = set(e.loc[e["Date"].dt.to_period("Q") == quarter, "Ticker"])
        shares.append(len(released & names) / len(names))
    return float(np.mean(shares))


def member_returns(members: dict) -> pd.DataFrame:
    path = CACHE / "prices.pkl"
    if not path.exists():
        tickers = sorted({t for names in members.values() for t in names})
        prices = []
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", progress_bar=False)
            prices.append(toolkit.get_historical_data(period="daily")["Adj Close"].drop(columns="Benchmark", errors="ignore"))
        pd.concat(prices, axis=1).to_pickle(path)
    prices = to_dates(pd.read_pickle(path)).astype("float64")
    prices = prices.loc[:, ~prices.columns.duplicated()].drop(columns=BORROWED, errors="ignore")
    returns = prices.pct_change(fill_method=None)
    # price errors: stale prices that jump, jumps undone within a week, impossible moves
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    return returns.loc["2000-01-01":"2025-12-31"]


def sp500() -> pd.Series:
    path = CACHE / "gspc.pkl"
    if not path.exists():
        toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
        toolkit.get_historical_data(period="daily")["Close"].squeeze().to_pickle(path)
    return to_dates(pd.read_pickle(path)).astype("float64")


def weekly(close: pd.Series, start: str, end: str) -> pd.DataFrame:
    """Weekly returns (Saturday to Friday) with the average size of the daily moves in each week."""
    week = close.resample("W-FRI").last().pct_change().loc[start:end]
    daily = close.pct_change().abs()
    moves = daily.groupby(daily.index.to_period("W-FRI").end_time.normalize()).mean()
    out = pd.DataFrame({"r": week})
    out["moves"] = moves.reindex(out.index)
    quarter_end = out.index.to_period("Q").start_time - pd.Timedelta(days=1)
    out["week_after"] = ((out.index - quarter_end).days - 1) // 7 + 1
    return out


def compare(frame: pd.DataFrame, busy: pd.Series) -> dict:
    a, b = frame.loc[busy, "r"], frame.loc[~busy, "r"]
    return {
        "busy": a.mean(), "other": b.mean(), "t": welch_t(a, b), "busy_median": a.median(), "other_median": b.median(),
        "busy_moves": frame.loc[busy, "moves"].mean(), "other_moves": frame.loc[~busy, "moves"].mean(),
        "busy_up": (a > 0).mean(), "other_up": (b > 0).mean(), "n_busy": int(busy.sum()), "n_other": int((~busy).sum()),
    }


def charts() -> tuple[dict, dict]:
    out, check = {}, {}
    members = members_by_month()
    e = releases(members)
    close = sp500()

    # --- when the reports come: share of the releases in each week after the quarter end ---
    weeks = weekly(close, "2000-01-07", "2025-12-31")
    e["Week"] = e["Date"].dt.to_period("W-FRI").dt.end_time.dt.normalize()
    weeks["n"] = e.groupby("Week").size().reindex(weeks.index).fillna(0)
    by_week = weeks.groupby("week_after")["n"].sum()
    by_week = by_week / by_week.sum()
    by_week.loc[13] += by_week.loc[14:].sum()  # a 14th week is the odd day or two at the end of a quarter
    by_week = by_week.loc[1:13]
    check["share_weeks_3_7"] = by_week.loc[3:7].sum()
    check["share_weeks_4_5"] = by_week.loc[4:5].sum()
    check["releases"] = len(e)
    check["releases_per_quarter_2000"] = e[e["Date"].dt.year == 2000].groupby(e["Date"].dt.quarter).size().mean()
    check["releases_per_quarter_2025"] = e[e["Date"].dt.year == 2025].groupby(e["Date"].dt.quarter).size().mean()
    out["ers-calendar"] = {
        "type": "bar",
        "title": "When S&P 500 companies report their earnings",
        "x": [str(w) for w in by_week.index],
        "series": [{"name": "Share of the releases", "data": values(by_week)}],
        "format": "percent",
        "cards": False,
        "xname": "Week after the end of the quarter",
        "subtitle": "Share of the earnings releases of S&P 500 members that came out in each week after the end of a calendar quarter, 2000 to 2025",
        "note": [
            f"Each release of a company that was in the S&P 500 at the month-end before it, {check['releases']:,} releases in all. The calendar holds about {check['releases_per_quarter_2000']:.0f} releases per quarter in 2000 and about {check['releases_per_quarter_2025']:.0f} in 2025: early on it misses many companies that left the index later, so the earliest years rest on fewer companies.",
            "Week 1 starts on the day after the quarter ends. Companies whose fiscal quarter ends in another month report in the weeks between the seasons. Week 13 includes the odd day or two at the end of a quarter.",
        ],
        "source": SOURCE_MEMBERS,
    }

    # --- the busy weeks: the five weeks of each quarter with the most releases ---
    weeks["q"] = weeks.index.to_period("Q")
    weeks["rank"] = weeks.groupby("q")["n"].rank(ascending=False, method="first")
    busy = weeks["rank"] <= 5
    check["busy_share_of_releases"] = weeks.loc[busy, "n"].sum() / weeks["n"].sum()

    # --- how much shares and the index moved ---
    returns = member_returns(members)
    cols = {t: i for i, t in enumerate(returns.columns)}
    months = (returns.index.to_period("M") - 1).astype(str)
    member = np.zeros(returns.shape, bool)
    for month in np.unique(months):
        rows = np.where(months == month)[0]
        idx = [cols[t] for t in members.get(month, []) if t in cols]
        member[np.ix_(rows, idx)] = True
    values_ = returns.to_numpy()
    valid = ~np.isnan(values_) & member
    ev = e[e["Ticker"].isin(cols)].copy()
    ev["d0"] = returns.index.searchsorted(ev["Date"].to_numpy())
    ev = ev[(ev["d0"] >= 10) & (ev["d0"] + 10 < len(returns))]
    paths = np.stack([np.abs(values_[d - 10 : d + 11, cols[t]]) for t, d in zip(ev["Ticker"], ev["d0"])])
    paths = paths[~np.isnan(paths).any(axis=1)]
    around = paths.mean(axis=0)
    check["events_with_paths"] = len(paths)
    check["stock_move_day0"], check["stock_move_day1"] = around[10], around[11]
    check["stock_move_far"] = np.r_[around[:5], around[-5:]].mean()
    weeks_index = weeks.loc[:, ["moves"]]
    check["index_move_busy"] = weeks.loc[busy, "moves"].mean()
    check["index_move_other"] = weeks.loc[~busy, "moves"].mean()
    out["ers-moves"] = {
        "type": "tabs",
        "title": "Daily moves of S&P 500 shares around their earnings release and of the index",
        "tabs": [
            {
                "label": "A company around its release",
                "type": "line",
                "title": "Daily move of a company's shares around its earnings release",
                "x": [str(d) for d in range(-10, 11)],
                "xname": "Trading days from the release (0 = release day)",
                "series": [{"name": "Average daily move", "data": values(around)}],
                "format": "percent",
                "markers": [{"x": "0", "label": "Release"}],
                "subtitle": "Average size of the daily price change (up or down) of S&P 500 members from ten trading days before to ten after their earnings release, 2000 to 2025",
                "source": SOURCE_MEMBERS,
            },
            {
                "label": "The index in busy and quiet weeks",
                "type": "bar",
                "title": "Daily move of the S&P 500 in busy and quiet reporting weeks",
                "x": ["Five busiest weeks of each quarter", "Other weeks"],
                "series": [{"name": "Average daily move of the S&P 500", "data": values([check["index_move_busy"], check["index_move_other"]])}],
                "format": "percent",
                "cards": False,
                "subtitle": "Average size of the daily price change (up or down) of the S&P 500 in the five weeks of each quarter with the most earnings releases and in the other weeks, 2000 to 2025",
                "source": SOURCE_INDEX,
            },
        ],
        "note": [
            f"Day 0 is the first trading day on or after the release date. Many companies report after the close, so the price reacts on day 1. The size of a move is the absolute daily change, without the sign: a company's shares moved {check['stock_move_day1']:.1%} on average on day 1, against {check['stock_move_far']:.1%} on the days furthest from the release.",
            f"Busy weeks are the five weeks of each calendar quarter with the most releases; they held {check['busy_share_of_releases']:.0%} of all releases.",
        ],
    }

    # --- weekly returns of the S&P 500 in busy and other weeks ---
    periods = {"2000 to 2025": ("2000", "2025"), "2000 to 2012": ("2000", "2012"), "2013 to 2025": ("2013", "2025")}
    premium_periods = {"2000 to 2025": ("2000", "2025"), "2000 to 2007": ("2000", "2007"), "2008 to 2025": ("2008", "2025")}
    stats = {label: compare(weeks.loc[a:b], busy.loc[a:b]) for label, (a, b) in periods.items()}
    check["weeks"] = stats
    out["ers-weeks"] = {
        "type": "bar",
        "title": "S&P 500 weekly return in busy and quiet reporting weeks",
        "x": list(stats),
        "series": [
            {"name": "Five busiest weeks of each quarter", "data": values([s["busy"] for s in stats.values()])},
            {"name": "Other weeks", "data": values([s["other"] for s in stats.values()])},
        ],
        "format": "percent",
        "cards": False,
        "subtitle": "Average weekly price change of the S&P 500 in the five weeks of each quarter with the most earnings releases of its members and in the other weeks, 2000 to 2025, 2000 to 2012 and 2013 to 2025",
        "note": [
            "; ".join(f"{k}: {v['busy']:.2%} against {v['other']:.2%} (t-value {v['t']:.2f}; {v['n_busy']} busy and {v['n_other']} other weeks)" for k, v in stats.items()) + ". A t-value below 2 means the gap could simply be chance.",
            f"The median week gives the same picture: {stats['2000 to 2025']['busy_median']:.2%} in busy weeks and {stats['2000 to 2025']['other_median']:.2%} in the other weeks from 2000 to 2025. The index rose in {stats['2000 to 2025']['busy_up']:.0%} of busy weeks and {stats['2000 to 2025']['other_up']:.0%} of the others.",
        ],
        "source": SOURCE_INDEX,
    }

    # --- the announcement premium: a member around its release against the other members ---
    window = np.zeros(returns.shape, bool)
    for t, d in zip(ev["Ticker"], ev["d0"]):
        window[d - 1 : d + 2, cols[t]] = True
    with np.errstate(invalid="ignore"):
        others = np.nanmean(np.where(valid & ~window, values_, np.nan), axis=1)
    gap = values_ - others[:, None]
    per_release = pd.DataFrame({
        "Date": ev["Date"].to_numpy(),
        "gap": [gap[d - 1 : d + 2, cols[t]].sum() if not np.isnan(gap[d - 1 : d + 2, cols[t]]).any() else np.nan for t, d in zip(ev["Ticker"], ev["d0"])],
    }).dropna()
    # average per quarter first, so that the busier recent quarters don't weigh more, then over the quarters
    by_quarter = per_release.groupby(per_release["Date"].dt.to_period("Q"))["gap"].mean()
    for label, (a, b) in premium_periods.items():
        q = by_quarter[(by_quarter.index.year >= int(a)) & (by_quarter.index.year <= int(b))]
        check[f"premium {label}"] = {"per_release": q.mean(), "t": q.mean() / q.std() * np.sqrt(len(q)), "quarters": len(q), "positive": (q > 0).mean()}
    by_year = by_quarter.groupby(by_quarter.index.year).mean()

    # checks on the companies the calendar holds: the same companies in both periods, and a survivor placebo
    tickers_pr = pd.Series([t for t, d in zip(ev["Ticker"], ev["d0"]) if not np.isnan(gap[d - 1 : d + 2, cols[t]]).any()])
    per_release["Ticker"] = tickers_pr.to_numpy()
    year = per_release["Date"].dt.year

    def quarter_mean(frame):
        q = frame.groupby(frame["Date"].dt.to_period("Q"))["gap"].mean()
        return {"per_release": q.mean(), "t": q.mean() / q.std() * np.sqrt(len(q))}

    both = set(per_release.loc[year <= 2007, "Ticker"]) & set(per_release.loc[year >= 2008, "Ticker"])
    survivors = set(per_release.loc[year >= 2024, "Ticker"])
    middle = per_release[(year >= 2008) & (year <= 2015)]
    check["constant sample"] = {"companies": len(both), "2000 to 2007": quarter_mean(per_release[(year <= 2007) & per_release["Ticker"].isin(both)]), "2008 to 2025": quarter_mean(per_release[(year >= 2008) & per_release["Ticker"].isin(both)])}
    check["survivor placebo 2008 to 2015"] = {"all": quarter_mean(middle), "reporting in 2024 or 2025": quarter_mean(middle[middle["Ticker"].isin(survivors)])}
    check["coverage_2000"] = coverage(e, members, 2000)
    check["coverage_2007"] = coverage(e, members, 2007)
    check["coverage_2019"] = coverage(e, members, 2019)
    check["premium_by_year"] = by_year.round(4).to_dict()
    check["premium_releases"] = len(per_release)
    pre, post = check["premium 2000 to 2007"], check["premium 2008 to 2025"]
    out["ers-premium"] = {
        "type": "bar",
        "title": "S&P 500 shares around their earnings release against the other members",
        "x": [str(y) for y in by_year.index],
        "series": [{"name": "Return around the release minus the other members", "data": values(by_year)}],
        "format": "percent",
        "cards": False,
        "subtitle": "Average return of an S&P 500 member from the day before to the day after its earnings release, minus the average return of the other members on those days, per year, 2000 to 2025",
        "note": [
            f"For each of {check['premium_releases']:,} releases, the member's return over the three trading days around it minus the equally weighted return of the members without a release on those days, averaged per quarter and then over the quarters of each year.",
            f"From 2000 to 2007 the gap averaged {pre['per_release']:.2%} per release (t-value {pre['t']:.1f}, positive in {pre['positive']:.0%} of quarters); from 2008 to 2025 {post['per_release']:.2%} (t-value {post['t']:.1f}), which could simply be chance. Frazzini and Lamont's paper on the premium came out in 2007.",
            f"The calendar holds release dates for about {check['coverage_2000']:.0%} of the members in 2000 and {check['coverage_2007']:.0%} in 2007, and misses mostly companies that later left the index, so the early years lean towards survivors. With only the {check['constant sample']['companies']} companies that have releases both before and after 2008, the gap was {check['constant sample']['2000 to 2007']['per_release']:.2%} per release from 2000 to 2007 and {check['constant sample']['2008 to 2025']['per_release']:.2%} from 2008 to 2025. As a placebo, from 2008 to 2015 the companies that still reported in 2024 or 2025 had a gap of {check['survivor placebo 2008 to 2015']['reporting in 2024 or 2025']['per_release']:.2%} (t-value {check['survivor placebo 2008 to 2015']['reporting in 2024 or 2025']['t']:.1f}), against {check['survivor placebo 2008 to 2015']['all']['per_release']:.2%} for all companies: a survivor lean adds about a tenth of a percentage point, a part of the early lead and not all of it.",
        ],
        "source": SOURCE_MEMBERS,
    }

    # --- checks: before the release dates (1950 to 1999), without the crash years ---
    early = weekly(close, "1950-01-13", "1999-12-31")
    calendar_busy = early["week_after"].between(3, 7)
    late_calendar = weeks["week_after"].between(3, 7)
    crisis = weeks.index.year.isin([2008, 2009, 2020])
    checks = {
        "1950 to 1974": compare(early.loc["1950":"1974"], calendar_busy.loc["1950":"1974"]),
        "1975 to 1999": compare(early.loc["1975":"1999"], calendar_busy.loc["1975":"1999"]),
        "2000 to 2025": compare(weeks, late_calendar),
        "Without crisis years": compare(weeks[~crisis], late_calendar[~crisis]),
    }
    check["checks"] = checks
    check["1950 to 1999"] = compare(early, calendar_busy)
    out["ers-checks"] = {
        "type": "bar",
        "title": "S&P 500 weekly return in and outside earnings season, other periods",
        "x": list(checks),
        "series": [
            {"name": "Earnings season", "data": values([s["busy"] for s in checks.values()])},
            {"name": "Other weeks", "data": values([s["other"] for s in checks.values()])},
        ],
        "format": "percent",
        "cards": False,
        "subtitle": "Average weekly price change of the S&P 500 in earnings season (the third to seventh week after each quarter end) and in the other weeks, 1950 to 2025; the last pair is 2000 to 2025 without 2008, 2009 and 2020",
        "note": [
            "Before 2000 there are no release dates, so earnings season is the third to the seventh week after each quarter end: the five weeks that held 82% of the releases from 2000 to 2025. Companies may have reported later in the 1950s and 1960s, so this is an approximation.",
            "; ".join(f"{k}: {v['busy']:.2%} against {v['other']:.2%} (t-value {v['t']:.2f})" for k, v in checks.items()) + ". None of the gaps is large enough to rule out chance.",
        ],
        "source": SOURCE_SP,
    }
    return out, check


def main():
    out, check = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")

    def show(x):
        if isinstance(x, dict):
            return {k: show(v) for k, v in x.items()}
        return round(float(x), 5) if isinstance(x, (float, np.floating)) else x

    print(json.dumps(show(check), indent=1, default=str))


if __name__ == "__main__":
    main()
