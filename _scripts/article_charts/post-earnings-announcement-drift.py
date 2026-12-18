"""The charts of /articles/post-earnings-announcement-drift.

Writes assets/data/article-charts/post-earnings-announcement-drift.json and nothing else. The members of the
S&P 500 at every month-end come from the dated index changes of FinancialModelingPrep through the Finance
Toolkit's Discovery module, so companies that left the index later are included while they were members. Their
earnings announcements, the analyst consensus and the standardized unexpected earnings (SUE) come from
`Toolkit.get_earnings_surprise`, their daily prices and those of SPY from `Toolkit.get_historical_data`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/post-earnings-announcement-drift.py

About 1,070 tickers were members at some point from mid-1999 to 2025. Their data is fetched in groups of 40 and
kept in CACHE (outside the repository), so a second run only redoes the calculations.

Each announcement of a member (a member at the month-end before it) from 2000 to 2025 with an SUE and 63 days
of prices is put in a fifth on its SUE, with the limits taken from all announcements of the quarter before. The
return of the share minus that of SPY is added up from day -1 to day +61 (day 0 is the first trading day on or
after the announcement). The reaction is days -1 to +1, the drift days +2 to +61: 60 trading days, about three
months, as in Bernard and Thomas (1989). Averages are taken per calendar quarter and then over the quarters, as
a portfolio that holds every announcement of a quarter equally would earn them.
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

SLUG = "post-earnings-announcement-drift"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("PEAD_CACHE", f"/root/.cache/website-tools/{SLUG}"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members, earnings, analyst consensus and daily prices via FinancialModelingPrep; data to 31 December 2025"
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
FIFTHS = ["Lowest fifth", "Second", "Third", "Fourth", "Highest fifth"]


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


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


def fetch(tickers: list):
    """Earnings surprises, daily prices of the members and SPY, in groups of 40, cached."""
    CACHE.mkdir(parents=True, exist_ok=True)
    if not (CACHE / "surprises.pkl").exists() or not (CACHE / "prices.pkl").exists():
        surprises, prices = [], []
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", progress_bar=False)
            surprises.append(toolkit.get_earnings_surprise())
            close = toolkit.get_historical_data(period="daily")["Adj Close"]
            prices.append(close.drop(columns="Benchmark", errors="ignore"))
        pd.concat(surprises).to_pickle(CACHE / "surprises.pkl")
        pd.concat(prices, axis=1).to_pickle(CACHE / "prices.pkl")
    if not (CACHE / "spy.pkl").exists():
        toolkit = Toolkit(["SPY"], api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        toolkit.get_historical_data(period="daily")[["Adj Close"]].droplevel(0, axis=1).to_pickle(CACHE / "spy.pkl")
    surprises = pd.read_pickle(CACHE / "surprises.pkl")
    prices = pd.read_pickle(CACHE / "prices.pkl")
    spy = pd.read_pickle(CACHE / "spy.pkl")["SPY"]
    for frame in (prices, spy):
        if hasattr(frame.index, "to_timestamp"):
            frame.index = frame.index.to_timestamp()
    return surprises, prices, spy


def market_adjusted_returns(prices: pd.DataFrame, spy: pd.Series) -> pd.DataFrame:
    prices = prices.loc["1998-01-01":"2025-12-31"].astype("float64")
    prices = prices.loc[:, ~prices.columns.duplicated()].drop(columns=BORROWED, errors="ignore")
    returns = prices.pct_change(fill_method=None)
    # price errors: stale prices that jump, jumps undone within a week, impossible moves
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    market = spy.reindex(returns.index).pct_change(fill_method=None)
    return returns.sub(market, axis=0)


def events(surprises: pd.DataFrame, abnormal: pd.DataFrame, members: dict):
    """One row per announcement of a member, with its path of market-adjusted returns from day -1 to +61."""
    e = surprises.reset_index()
    e.columns = ["Ticker", "Date"] + list(e.columns[2:])
    e["Date"] = pd.to_datetime(e["Date"].astype(str))
    e = e.drop_duplicates(["Ticker", "Date"])
    e = e[(e["Date"] >= "2000-01-01") & (e["Date"] <= "2025-12-31") & e["SUE"].notna() & e["Ticker"].isin(abnormal.columns)]
    before = (e["Date"].dt.to_period("M") - 1).astype(str)
    member_sets = {month: set(names) for month, names in members.items()}
    e = e[[ticker in member_sets.get(month, ()) for ticker, month in zip(e["Ticker"], before)]]
    day_zero = abnormal.index.searchsorted(e["Date"].to_numpy())
    e = e.assign(day_zero=day_zero)
    e = e[(e["day_zero"] >= 1) & (e["day_zero"] + 61 < len(abnormal))].reset_index(drop=True)
    column = {ticker: i for i, ticker in enumerate(abnormal.columns)}
    values = abnormal.to_numpy()
    paths = np.stack([values[d - 1 : d + 62, column[t]] for t, d in zip(e["Ticker"], e["day_zero"])])
    complete = ~np.isnan(paths).any(axis=1)
    e, paths = e[complete].reset_index(drop=True), paths[complete]
    e["Quarter"] = e["Date"].dt.to_period("Q")
    e["Reaction"] = paths[:, :3].sum(axis=1)
    e["Drift"] = paths[:, 3:].sum(axis=1)
    return e, paths


def fifths(e: pd.DataFrame, column: str) -> pd.Series:
    """Fifths on a signal, with the limits from all announcements of the quarter before (nothing from the future)."""
    out = pd.Series(np.nan, index=e.index)
    for quarter, group in e.groupby("Quarter"):
        earlier = e.loc[e["Quarter"] == quarter - 1, column].dropna()
        value = group[column].dropna()
        if len(earlier) < 100 or value.empty:
            continue
        limits = earlier.quantile([0.2, 0.4, 0.6, 0.8]).to_numpy()
        out[value.index] = np.searchsorted(limits, value.to_numpy(), side="right")
    return out


def spread(e: pd.DataFrame, fifth: pd.Series, value: str = "Drift", mask=None):
    """Highest minus lowest fifth, averaged per quarter and then over quarters, with its t-value."""
    if mask is not None:
        e, fifth = e[mask], fifth[mask]
    by_quarter = e.groupby(["Quarter", fifth])[value].mean().unstack()
    gap = (by_quarter[4] - by_quarter[0]).dropna()
    return gap.mean(), gap.mean() / gap.std() * np.sqrt(len(gap)), len(gap)


def quarter_path(e: pd.DataFrame, paths: np.ndarray, rows) -> np.ndarray:
    """The average cumulative path of the rows, per quarter first and then over quarters."""
    cumulative = pd.DataFrame(np.cumsum(paths[rows], axis=1), index=e.index[rows])
    return cumulative.groupby(e.loc[rows, "Quarter"]).mean().mean().to_numpy()


def main():
    members = members_by_month()
    tickers = sorted({t for month, names in members.items() if month >= "1999-06" for t in names})
    surprises, prices, spy = fetch(tickers)
    abnormal = market_adjusted_returns(prices, spy)
    e, paths = events(surprises, abnormal, members)
    e["Fifth"] = fifths(e, "SUE")
    keep = e["Fifth"].notna().to_numpy()
    e, paths = e[keep].reset_index(drop=True), paths[keep]
    fifth = e["Fifth"]
    years = e["Date"].dt.year
    periods = {"2000 to 2025": years >= 2000, "2000 to 2012": years <= 2012, "2013 to 2025": years >= 2013}

    # numbers for the text and notes
    stats = {}
    for name, mask in periods.items():
        stats[name] = {
            "drift": spread(e, fifth, "Drift", mask),
            "reaction gap": spread(e, fifth, "Reaction", mask),
        }
    days = np.arange(-1, 62)
    charts = {}

    # 1. the path of each fifth
    tabs = []
    for name, mask in periods.items():
        series = []
        for f, label in [(4, "Highest fifth"), (2, "Middle fifth"), (0, "Lowest fifth")]:
            rows = (mask & (fifth == f)).to_numpy()
            series.append({"name": label, "data": [r(v) for v in quarter_path(e, paths, rows)]})
        tabs.append({
            "label": name,
            "type": "line",
            "subtitle": f"Daily return minus that of SPY, added up from the day before the announcement, trading days, announcements {name}",
            "format": "percent",
            "xname": "Trading days after the announcement",
            "x": [str(d) for d in days],
            "series": series,
        })
    reaction_low = quarter_path(e, paths, (fifth == 0).to_numpy())[2]
    reaction_high = quarter_path(e, paths, (fifth == 4).to_numpy())[2]
    end_low = quarter_path(e, paths, (fifth == 0).to_numpy())[-1]
    end_high = quarter_path(e, paths, (fifth == 4).to_numpy())[-1]
    charts["pead-path"] = {
        "type": "tabs",
        "title": "S&P 500 members after their earnings, by size of the surprise",
        "source": SOURCE,
        "note": [
            "Each announcement is put in a fifth on its standardized unexpected earnings (SUE): reported earnings per share minus the analyst consensus, divided by how much that difference varied over the company's eight announcements before. The limits of the fifths come from the quarter before.",
            f"Over days -1 to +1 the highest fifth gained {reaction_high:.1%} on SPY and the lowest lost {-reaction_low:.1%}. By day 61 they stood at {end_high:.1%} and {end_low:.1%}. Averages per quarter, then over {stats['2000 to 2025']['drift'][2]} quarters; {len(e):,} announcements. Price returns with dividends where the data adjusts for them, before costs.",
        ],
        "tabs": tabs,
    }

    # 2. the gap between the highest and lowest fifth after the reaction
    post = np.cumsum(paths[:, 3:], axis=1)
    gap_series = []
    for name in ["2000 to 2012", "2013 to 2025"]:
        mask = periods[name]
        frame = pd.DataFrame(post, index=e.index)
        top = frame[(mask & (fifth == 4))].groupby(e["Quarter"]).mean()
        bottom = frame[(mask & (fifth == 0))].groupby(e["Quarter"]).mean()
        gap = (top - bottom).dropna().mean()
        gap_series.append({"name": name, "data": [r(v) for v in gap]})
    day_two = spread(e.assign(Day=paths[:, 3]), fifth, "Day", periods["2000 to 2012"])
    stats["two weeks"] = {name: spread(e.assign(Short=post[:, 8]), fifth, "Short", periods[name]) for name in periods}
    charts["pead-gap"] = {
        "type": "line",
        "title": "Highest minus lowest fifth after the reaction",
        "subtitle": "Daily return minus that of SPY added up from day 2 after the announcement, highest minus lowest fifth of SUE, trading days",
        "source": SOURCE,
        "note": [
            "Day 2 is the first day after the three-day reaction; day 61 is 60 trading days later, about three months. Averages per quarter, then over the quarters of each period.",
            "Gap at day 10 and t-value of the quarterly gaps: "
            + "; ".join(f"{k} {v[0]:.2%} ({v[1]:.1f})" for k, v in stats["two weeks"].items())
            + ". At day 61: "
            + "; ".join(f"{k} {stats[k]['drift'][0]:.2%} ({stats[k]['drift'][1]:.1f})" for k in periods)
            + ". A t-value beyond about 2 either way is unlikely to be chance.",
            f"Before 2013, day 2 alone holds {day_two[0]:.2%} of the {stats['two weeks']['2000 to 2012'][0]:.2%} gap at day 10 and the rest comes over the next days, so the early gap is more than a reaction booked a day late.",
        ],
        "format": "percent",
        "xname": "Trading days after the announcement",
        "x": [str(d) for d in range(2, 62)],
        "series": gap_series,
    }

    # 3. the drift year by year
    by_year = e.groupby([years, fifth])["Drift"].mean().unstack()
    yearly = by_year[4.0] - by_year[0.0]
    positive = int((yearly > 0).sum())
    charts["pead-years"] = {
        "type": "bar",
        "title": "Drift of the highest minus the lowest fifth, by year",
        "subtitle": "Daily return minus that of SPY added up from day 2 to day 61 after the announcement, highest minus lowest fifth of SUE, by year of the announcement, 2000 to 2025",
        "source": SOURCE,
        "note": [
            f"Positive in {positive} of {len(yearly)} years. Announcements of 2025 run to early October, the last with 61 trading days of prices by 31 December 2025.",
            f"Announcements with an SUE per year: {int((years == 2000).sum())} in 2000, {int((years == 2010).sum()):,} in 2010 and {int((years == 2024).sum()):,} in 2024, about {(years == 2000).sum() / 2000:.0%}, {(years == 2010).sum() / 2000:.0%} and {(years == 2024).sum() / 2000:.0%} of the four reports a year of 500 members. An SUE needs a consensus and eight earlier announcements, so the early years hold fewer members, mostly those followed by analysts for longest.",
        ],
        "format": "percent",
        "x": [str(y) for y in yearly.index],
        "series": [{"name": "Highest minus lowest fifth", "data": [r(v) for v in yearly]}],
        "markers": [{"x": "2009", "label": "2009 rebound"}],
    }

    # 4. other ways to measure the surprise, and the outlier years
    e["Reaction fifth"] = fifths(e, "Abnormal Reaction")
    e["EPS fifth"] = fifths(e, "EPS Surprise")
    e["Revenue fifth"] = fifths(e, "Revenue Surprise")
    both = pd.Series(np.where((fifth == 4) & (e["Reaction fifth"] == 4), 4, np.where((fifth == 0) & (e["Reaction fifth"] == 0), 0, np.nan)), index=e.index)
    calm = ~years.isin([2000, 2009])
    checks = {
        "SUE": spread(e, fifth),
        "EPS surprise in %": spread(e, e["EPS fifth"]),
        "Revenue surprise": spread(e, e["Revenue fifth"]),
        "Three-day reaction": spread(e, e["Reaction fifth"]),
        "SUE and reaction agree": spread(e, both),
        "SUE without 2000 and 2009": spread(e, fifth, mask=calm),
    }
    charts["pead-checks"] = {
        "type": "bar",
        "title": "Drift after the reaction, by how the surprise is measured",
        "subtitle": "Daily return minus that of SPY added up from day 2 to day 61, highest minus lowest fifth, announcements 2000 to 2025",
        "source": SOURCE,
        "note": [
            "EPS surprise in %: reported minus consensus earnings per share over the consensus. Revenue surprise: the same for revenue. Three-day reaction: the return minus SPY over days -1 to +1. SUE and reaction agree: announcements in the highest fifth on both against those in the lowest on both.",
            "t-values: " + "; ".join(f"{k} {v[1]:.1f}" for k, v in checks.items()) + ". A t-value beyond about 2 either way is unlikely to be chance. Before costs.",
        ],
        "format": "percent",
        "x": list(checks),
        "series": [{"name": "Highest minus lowest fifth", "data": [r(v[0]) for v in checks.values()]}],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("events", len(e), "quarters", stats["2000 to 2025"]["drift"][2])
    print("reaction high/low", round(reaction_high, 4), round(reaction_low, 4), "day61", round(end_high, 4), round(end_low, 4))
    for k in periods:
        print(k, "drift", [round(x, 4) for x in stats[k]["drift"]], "reaction gap", [round(x, 4) for x in stats[k]["reaction gap"]], "10d", [round(x, 4) for x in stats["two weeks"][k]])
    print({k: (round(v[0], 4), round(v[1], 2)) for k, v in checks.items()})
    print((yearly * 100).round(2).to_dict(), positive)
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
