"""The charts of /articles/analyst-forecast-optimism.

Writes assets/data/article-charts/analyst-forecast-optimism.json and nothing else. The members of the S&P 500 at
every month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's Discovery
module, so companies that left the index later are included while they were members. Their earnings
announcements with the analyst consensus come from `Toolkit.get_earnings_surprise`, the price targets of analysts
from `Toolkit.get_price_target_history` and daily prices from `Toolkit.get_historical_data`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/analyst-forecast-optimism.py

The data is fetched in groups of 40 tickers and kept in CACHE (outside the repository; the earnings and prices are
the same as those of /articles/post-earnings-announcement-drift, so that cache is reused), so a second run only
redoes the calculations.

An announcement counts when the company was a member at the month-end before it, from 2000 to 2025, with both a
reported EPS and a consensus. Both are rounded to the cent before a report is called a beat (reported above the
consensus), a match or a miss. A price target counts when it was published from April 2021 (where the data
starts) to December 2024 by an analyst firm for a member, and is compared with the dividend-adjusted price one
year after the close before it was published.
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

SLUG = "analyst-forecast-optimism"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("AFO_CACHE", "/root/.cache/website-tools/post-earnings-announcement-drift"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members, earnings and analyst consensus via FinancialModelingPrep; data to 31 December 2025"
TARGET_SOURCE = "S&P 500 members, analyst price targets and daily prices via FinancialModelingPrep; data to 31 December 2025"


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def members_by_month() -> dict:
    path = CACHE / "members.json"
    if path.exists():
        return json.loads(path.read_text())
    CACHE.mkdir(parents=True, exist_ok=True)
    discovery = Discovery(api_key=KEY)
    members = {}
    for month in pd.period_range("1999-06", "2025-11", freq="M"):
        date = month.to_timestamp(how="end").strftime("%Y-%m-%d")
        members[str(month)] = list(discovery.get_index_constituents("S&P 500", date=date).index)
    path.write_text(json.dumps(members))
    return members


def cached(name: str, tickers: list, start: str, method):
    """Fetch one Toolkit method for the tickers in groups of 40, once."""
    path = CACHE / name
    if not path.exists():
        frames = []
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date=start, end_date="2025-12-31", progress_bar=False)
            frames.append(method(toolkit))
        pd.concat(frames, axis=1 if name == "prices.pkl" else 0).to_pickle(path)
    return pd.read_pickle(path)


def announcements(members: dict) -> pd.DataFrame:
    tickers = sorted({t for names in members.values() for t in names})
    surprises = cached("surprises.pkl", tickers, "1998-01-01", lambda tk: tk.get_earnings_surprise())
    e = surprises.reset_index()
    e.columns = ["Ticker", "Date"] + list(e.columns[2:])
    e["Date"] = pd.to_datetime(e["Date"].astype(str))
    e = e.drop_duplicates(["Ticker", "Date"])
    e = e[(e["Date"] >= "2000-01-01") & (e["Date"] <= "2025-12-31")]
    sets = {month: set(names) for month, names in members.items()}
    before = (e["Date"].dt.to_period("M") - 1).astype(str)
    e = e[[t in sets.get(m, ()) for t, m in zip(e["Ticker"], before)]]
    e = e[e["EPS"].notna() & e["Estimated EPS"].notna()].reset_index(drop=True)
    # the surprise in cents, both numbers rounded to the cent as they are reported and quoted
    e["Cents"] = np.round(e["EPS"] * 100) - np.round(e["Estimated EPS"] * 100)
    e["Year"] = e["Date"].dt.year
    e["Quarter"] = e["Date"].dt.to_period("Q")
    return e


def targets(members: dict) -> pd.DataFrame:
    tickers = sorted({t for month, names in members.items() if month >= "2021-01" for t in names})
    history = cached("targets.pkl", tickers, "2021-01-01", lambda tk: tk.get_price_target_history())
    prices = cached("prices.pkl", tickers, "1998-01-01", lambda tk: tk.get_historical_data(period="daily")["Adj Close"].drop(columns="Benchmark", errors="ignore"))
    if hasattr(prices.index, "to_timestamp"):
        prices.index = prices.index.to_timestamp()
    prices = prices.loc[:, ~prices.columns.duplicated()]
    p = history.reset_index()
    p.columns = ["Ticker", "Date", "Firm"] + list(p.columns[3:])
    p["Date"] = pd.to_datetime(p["Date"].astype(str))
    p = p[p["Date"] <= "2024-12-31"]
    sets = {month: set(names) for month, names in members.items()}
    p = p[[t in sets.get(str(d.to_period("M") - 1), ()) for t, d in zip(p["Ticker"], p["Date"])]]
    p = p[p["Ticker"].isin(prices.columns)]
    start = prices.index.searchsorted(p["Date"])
    end = prices.index.searchsorted(p["Date"] + pd.DateOffset(years=1))
    keep = (start >= 1) & (end < len(prices))
    p, start, end = p[keep].copy(), start[keep], end[keep]
    column = np.array([prices.columns.get_loc(t) for t in p["Ticker"]])
    values = prices.to_numpy()
    p["Realised"] = values[end, column] / values[start - 1, column] - 1
    # targets with no price a year later, and the few above four times the price (data errors)
    p = p[p["Realised"].notna() & p["Implied Upside"].notna() & (p["Implied Upside"].abs() < 3)]
    p["Month"] = p["Date"].dt.to_period("M")
    return p.reset_index(drop=True)


def main():
    members = members_by_month()
    e = announcements(members)
    charts = {}

    # 1. beat, match and miss by year
    by_year = e.groupby("Year")["Cents"]
    beat = by_year.apply(lambda c: (c > 0).mean())
    match = by_year.apply(lambda c: (c == 0).mean())
    miss = by_year.apply(lambda c: (c < 0).mean())
    early, late = e["Year"] <= 2012, e["Year"] >= 2013
    count = e.groupby("Year").size()
    companies = e.groupby("Year")["Ticker"].nunique()
    charts["afo-beats"] = {
        "type": "line",
        "title": "S&P 500 earnings reports against the analyst consensus",
        "subtitle": "Share of the earnings reports of S&P 500 members that beat, matched or missed the consensus earnings per share, by year, 2000 to 2025",
        "source": SOURCE,
        "note": [
            "A beat is reported earnings per share above the consensus of analysts just before the report, a miss below it, both rounded to the cent. The earnings are the ones analysts forecast, usually adjusted for one-off items, not the earnings under accounting rules.",
            f"{len(e):,} reports. The data holds a consensus for {companies[2000]} members in 2000, {companies[2010]} in 2010 and {companies[2025]} in 2025: the early years lean on the companies analysts followed longest. "
            f"2000 to 2012: {(e.loc[early, 'Cents'] > 0).mean():.0%} beat and {(e.loc[early, 'Cents'] < 0).mean():.0%} missed; 2013 to 2025: {(e.loc[late, 'Cents'] > 0).mean():.0%} and {(e.loc[late, 'Cents'] < 0).mean():.0%}.",
        ],
        "format": "percent",
        "x": [str(y) for y in beat.index],
        "series": [
            {"name": "Beat", "data": [r(v) for v in beat]},
            {"name": "Matched", "data": [r(v) for v in match]},
            {"name": "Missed", "data": [r(v) for v in miss]},
        ],
    }

    # 2. the surprise in cents
    cents = list(range(-10, 11))
    share = e["Cents"].value_counts(normalize=True).reindex(cents).fillna(0)
    charts["afo-cents"] = {
        "type": "bar",
        "title": "Earnings surprise in cents per share",
        "subtitle": "Share of the earnings reports of S&P 500 members by reported minus consensus earnings per share, in cents, 2000 to 2025",
        "source": SOURCE,
        "note": [
            f"{e['Cents'].between(-10, 10).mean():.0%} of all reports fall within 10 cents either way. A one-cent beat: {share[1]:.1%} of reports; a one-cent miss: {share[-1]:.1%}; an exact match: {share[0]:.1%}.",
            f"Counting only consensus numbers that were whole cents before rounding gives the same picture: {(e.loc[np.isclose(e['Estimated EPS'] * 100, np.round(e['Estimated EPS'] * 100)), 'Cents'] == 1).mean():.1%} one-cent beats against {(e.loc[np.isclose(e['Estimated EPS'] * 100, np.round(e['Estimated EPS'] * 100)), 'Cents'] == -1).mean():.1%} one-cent misses.",
        ],
        "format": "percent",
        "xname": "Reported minus consensus, cents per share",
        "x": [f"{c:+d}" if c else "0" for c in cents],
        "series": [{"name": "Share of reports", "data": [r(v) for v in share]}],
    }

    # 3. price targets a year out
    p = targets(members)
    month = p.groupby("Month")
    upside, realised = month["Implied Upside"].mean(), month["Realised"].mean()
    reached = (p["Realised"] >= p["Implied Upside"]).mean()
    above = int((upside > realised).sum())
    charts["afo-targets"] = {
        "type": "line",
        "title": "Analyst price targets and the return a year later",
        "subtitle": "S&P 500 members, average of the price targets published in each month: the rise the target implied, and the return of the shares in the year after, April 2021 to December 2024",
        "source": TARGET_SOURCE,
        "note": [
            f"{len(p):,} price targets of {p['Ticker'].nunique()} companies. The implied rise is the target over the share price when it was published; the return is the dividend-adjusted price one year later over the close before publication, so it includes dividends that the target leaves out.",
            f"Over all targets, the average target implied {p['Implied Upside'].mean():.1%} and the shares returned {p['Realised'].mean():.1%}; {reached:.0%} of the targets were reached one year later. Averaged per month first, as plotted, the targets implied {upside.mean():.1%} and the shares returned {realised.mean():.1%}, with the target above the return in {above} of {len(upside)} months.",
            f"The data holds far fewer targets for some years than for others: {(p['Date'].dt.year == 2022).sum():,} published in 2022 and {(p['Date'].dt.year == 2024).sum():,} in 2024, against {(p['Date'].dt.year == 2023).sum():,} in 2023, the year the shares beat their targets. The average per month gives 2023 more weight than the average over all targets does.",
        ],
        "format": "percent",
        "x": [str(m) for m in upside.index],
        "series": [
            {"name": "Rise implied by the target", "data": [r(v) for v in upside]},
            {"name": "Return in the year after", "data": [r(v) for v in realised]},
        ],
        "markers": [{"x": "2022-01", "label": "2022 bear market"}],
    }

    # 4. misses by quarter: the consensus at the report was too high in downturns
    quarter = e.groupby("Quarter")
    missed = quarter["Cents"].apply(lambda c: (c < 0).mean())
    low, high = e["Analyst Optimism"].quantile([0.01, 0.99])
    optimism = quarter["Analyst Optimism"].apply(lambda o: o.clip(low, high).mean())
    charts["afo-misses"] = {
        "type": "line",
        "title": "S&P 500 earnings reports that missed the consensus",
        "subtitle": "Share of the earnings reports of S&P 500 members below the consensus earnings per share, by quarter of the report, 2000 to 2025",
        "source": SOURCE,
        "note": [
            f"Highest shares: {missed.idxmax()} {missed.max():.0%} and {missed.drop(missed.idxmax()).idxmax()} {missed.drop(missed.idxmax()).max():.0%}; average over all quarters {missed.mean():.0%}.",
            f"Measured as the consensus minus reported earnings over the share price (Frankel and Lee, 1998; the top and bottom 1% capped), the average report came in above the consensus in every quarter except {', '.join(str(q) for q in optimism[optimism > 0].index)}: the quarters where the consensus was too high on average.",
        ],
        "format": "percent",
        "x": [str(q) for q in missed.index],
        "series": [{"name": "Missed", "data": [r(v) for v in missed]}],
        "markers": [{"x": "2008Q4", "label": "Lehman collapse"}, {"x": "2020Q2", "label": "Pandemic"}],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")

    print("reports", len(e), "companies", e["Ticker"].nunique())
    print("beat all", round((e["Cents"] > 0).mean(), 4), "match", round((e["Cents"] == 0).mean(), 4), "miss", round((e["Cents"] < 0).mean(), 4))
    print("beat 2000/2025", round(beat[2000], 4), round(beat[2025], 4), "match 2000/2025", round(match[2000], 4), round(match[2025], 4), "miss min/max", round(miss.min(), 4), round(miss.max(), 4))
    print("early/late beat", round((e.loc[early, "Cents"] > 0).mean(), 4), round((e.loc[late, "Cents"] > 0).mean(), 4), "miss", round((e.loc[early, "Cents"] < 0).mean(), 4), round((e.loc[late, "Cents"] < 0).mean(), 4))
    print("cents -1/0/+1", round(share[-1], 4), round(share[0], 4), round(share[1], 4), "within 5 above", round(e["Cents"].between(1, 5).mean(), 4), "below", round(e["Cents"].between(-5, -1).mean(), 4))
    print("targets", len(p), "upside", round(upside.mean(), 4), "realised", round(realised.mean(), 4), "reached", round(reached, 4), "months above", above, len(upside))
    print("by target", round(p["Implied Upside"].mean(), 4), round(p["Realised"].mean(), 4), "negative targets", round((p["Implied Upside"] < 0).mean(), 4))
    print("yearly", p.groupby(p["Date"].dt.year)[["Implied Upside", "Realised"]].mean().round(3).to_dict())
    print("misses top", missed.sort_values().tail(4).round(3).to_dict(), "mean", round(missed.mean(), 4))
    print("optimism > 0", list(optimism[optimism > 0].index.astype(str)))
    print("count", count.to_dict())
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
