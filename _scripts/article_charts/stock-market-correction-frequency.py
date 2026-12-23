"""The charts of /articles/stock-market-correction-frequency.

Writes assets/data/article-charts/stock-market-correction-frequency.json and nothing else. Everything comes
through the Finance Toolkit:

- daily closes of the S&P 500 (^GSPC), 30 December 1927 to 31 December 2025 (`Toolkit.get_historical_data`,
  Yahoo Finance);
- Robert Shiller's monthly US stock market data, 1871 to 2025 (`Economics.get_shiller_stock_market_data`), as a
  check in the notes.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/stock-market-correction-frequency.py

The bear markets are those of /articles/bear-market-history: a fall of 20% from a high, over at the lowest close
before a rise of 20% from that low. Between two bear markets (inside a bull market), a fall of 10% is counted
from the highest close so far and ends when the index closes at that high again. Every bear market is a fall of
10% too, so each fall of 10% or more is counted once: as one that stopped before 20% or one that went on to 20%.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binom

from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-correction-frequency"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
DAILY = "S&P Dow Jones Indices, S&P 500 daily closes via Yahoo Finance; data to 31 December 2025"
SPLIT = "1950-01-01"
DEPTHS = [0.10, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def bear_markets(values, down=0.2, up=0.2):
    """(high, low) positions of every fall of `down` from a high, to the lowest close before a rise of `up`."""
    rows, state, peak, trough, start = [], "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((start, trough))
            state, peak = "bull", i
    return rows


def falls_from(values, first, last, line=0.10):
    """Falls of `line` or more from the highest close so far in values[first:last + 1], each over once the
    index is back at that high; (high, low, back) positions, back is None when it had not got back."""
    rows, high, i = [], first, first + 1
    while i <= last:
        if values[i] >= values[high]:
            high, i = i, i + 1
            continue
        if values[i] <= values[high] * (1 - line):
            low, j = i, i
            while j <= last and values[j] < values[high]:
                if values[j] < values[low]:
                    low = j
                j += 1
            rows.append((high, low, j if j <= last else None))
            high, i = (j, j + 1) if j <= last else (last, last + 1)
            continue
        i += 1
    return rows


def all_falls(close, line=0.10):
    """Every fall of 10% or more, counted once: inside bull markets, and the bear markets themselves."""
    values, dates = close.to_numpy(), close.index
    bears = bear_markets(values)
    rows, first = [], 0
    for high, low in bears:
        rows += [(h, lo, b, False) for h, lo, b in falls_from(values, first, high, line)]
        first = low
    rows += [(h, lo, b, False) for h, lo, b in falls_from(values, first, len(values) - 1, line)]
    for high, low in bears:
        back = np.where(values[low:] >= values[high])[0]
        rows.append((high, low, low + back[0] if len(back) else None, True))
    out = []
    for high, low, back, bear in rows:
        cross = high + np.argmax(values[high:] <= values[high] * (1 - line))
        out.append({
            "High": dates[high], "Low": dates[low], "Cross": dates[cross],
            "Back": dates[back] if back is not None else pd.NaT,
            "Fall": values[low] / values[high] - 1, "Bear": bear,
        })
    return pd.DataFrame(out).sort_values("High").reset_index(drop=True)


def record_high_falls(close, line=0.10):
    """Falls of 10% or more counted from record closes only, each over once the record is regained."""
    values, dates = close.to_numpy(), close.index
    rows = falls_from(values, 0, len(values) - 1, line)
    return pd.DataFrame([(dates[h], dates[lo], values[lo] / values[h] - 1) for h, lo, b in rows], columns=["High", "Low", "Fall"])


def random_walk_share(close, depth):
    """Chance that a random walk with the index's daily drift and volatility (in logs) falls to 20% below a
    high before it gets back to it, once it is `depth` below it (the gambler's ruin with drift)."""
    log_returns = np.log(close).diff().dropna()
    k = -2 * log_returns.mean() / log_returns.var()
    return (1 - (1 - depth) ** k) / (1 - 0.8**k), log_returns.mean() * 252, log_returns.std() * np.sqrt(252)


def share_by_depth(falls, depths):
    reached = [(falls["Fall"] <= -d) for d in depths]
    return [int(m.sum()) for m in reached], [int((m & (falls["Fall"] <= -0.2)).sum()) for m in reached]


def label(ts):
    return ts.strftime("%b %Y")


def main():
    api_key = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
    toolkit = Toolkit(["^GSPC"], api_key=api_key, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data(period="daily")
    close = prices["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    close = close.loc[:"2025-12-31"]

    falls = all_falls(close)
    falls["ToLow"] = (falls["Low"] - falls["High"]).dt.days / 30.44
    falls["CrossToBack"] = (falls["Back"] - falls["Cross"]).dt.days / 30.44
    since = falls[falls["High"] >= SPLIT]
    before = falls[falls["High"] < SPLIT]
    stopped = since[~since["Bear"]]
    years_since = (close.index[-1] - pd.Timestamp(SPLIT)).days / 365.25

    print(falls.to_string())
    print(f"since 1950: {len(since)} falls in {years_since:.1f} years, one every {years_since / len(since):.2f} years; "
          f"{since['Bear'].sum()} went on to 20% ({since['Bear'].mean():.3f}); stopped: median fall {stopped['Fall'].median():.3f}")
    print(f"before 1950: {len(before)} falls, {before['Bear'].sum()} went on to 20% ({before['Bear'].mean():.3f})")
    print(f"since 1950, from the day the 10% line was crossed: median {since['CrossToBack'].median():.1f} months back to the high, "
          f"{(since['CrossToBack'] <= 6).mean():.3f} within six months, {(since['CrossToBack'] <= 12).mean():.3f} within a year")
    print(f"stopped since 1950: median {stopped['ToLow'].median():.1f} months to the low, "
          f"{((stopped['Back'] - stopped['High']).dt.days / 30.44).median():.1f} months high to high")
    crossings = since.sort_values("Cross")["Cross"].reset_index(drop=True)
    gaps = crossings.diff().dt.days / 365.25
    print("longest gaps between crossings:", [(str(crossings[i - 1].date()), str(crossings[i].date()), round(g, 1)) for i, g in gaps.nlargest(4).items()])
    growth = close.iloc[-1] / close.loc[:SPLIT].iloc[-1]
    print(f"index 31 Dec 2025 against 30 Dec 1949: {growth:.0f} times")

    # 1. every fall of 10% or more
    def each_tab(data, tab_label, period):
        x = [label(h) for h in data["High"]]
        assert len(set(x)) == len(x), "labels must be unique"
        return {
            "type": "bar", "stack": True, "label": tab_label,
            "title": "Falls of 10% or more in the S&P 500",
            "subtitle": f"% from the high to the low close, by the month of the high, {period}",
            "x": x,
            "series": [
                {"name": "Stopped before 20%", "data": [r(v) if not b else None for v, b in zip(data["Fall"], data["Bear"])]},
                {"name": "Went on to 20% or more", "data": [r(v) if b else None for v, b in zip(data["Fall"], data["Bear"])]},
            ],
            "format": "percent", "cards": False,
        }

    shiller = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data()
    shiller.index = pd.to_datetime(shiller.index.astype(str))
    monthly = all_falls(shiller["Price"].astype(float))
    monthly_since = monthly[monthly["High"] >= SPLIT]
    print(f"Shiller monthly since 1950: {len(monthly_since)} falls, {monthly_since['Bear'].sum()} to 20%")

    oct02 = since[(since["High"] >= "2002-08-01") & (since["High"] < "2002-09-01")].iloc[0]
    each = {
        "type": "tabs",
        "title": "Falls of 10% or more in the S&P 500",
        "source": DAILY,
        "note": [
            f"A bear market is a fall of 20% or more from a high that ends at the lowest close before the index has risen 20% from it, the same rule and the same {int(falls['Bear'].sum())} bear markets as in the article on bear markets. Between two bear markets a fall of 10% is counted from the highest close so far and is over once the index closes at that high again. Each bar is one fall, counted once.",
            f"From 1950 to 2025 that gives {len(since)} falls of 10% or more, {int(since['Bear'].sum())} of which went on to 20%. Before 1950, in the Depression and the war years, {int(before['Bear'].sum())} of {len(before)} did. In Robert Shiller's monthly averages of the index, which smooth away the fastest falls, the same rule finds only {len(monthly_since)} falls since 1950.",
            f"The fall from August to October 2002 ({oct02['Fall']:.1%}) counts as one that stopped before 20%, because it started from the high of a rebound after the low of July 2002. Measured from the record of March 2000 it was the last leg of the bear market that followed the dot-com bubble.",
        ],
        "tabs": [each_tab(since, "1950 to 2025", "highs from 1950 to 2025"), each_tab(falls, "1928 to 2025", "highs from 1928 to 2025")],
    }

    # 2. share that went on to 20%, against a random walk
    post = close.loc[SPLIT:]
    rw = [random_walk_share(post, d)[0] for d in DEPTHS]
    _, drift, vol = random_walk_share(post, 0.1)
    n_any, b_any = share_by_depth(since, DEPTHS)
    records = record_high_falls(close)
    records = records[records["High"] >= SPLIT]
    n_rec, b_rec = share_by_depth(records, DEPTHS)
    rw_pre = [random_walk_share(close.loc[:"1949-12-31"], d) for d in (0.10, 0.15)]
    n_pre, b_pre = share_by_depth(before, [0.10, 0.15])
    print("depth, falls, to 20%, share, random walk:")
    for d, n, b, p in zip(DEPTHS, n_any, b_any, rw):
        print(f"  {d:.2f} {n} {b} {b / n:.3f} {p:.3f}")
    print("record highs since 1950:", list(zip(DEPTHS, n_rec, b_rec)), f"one every {years_since / len(records):.2f} years")
    print(f"drift {drift:.4f}, volatility {vol:.4f}; before 1950: actual {b_pre[0]}/{n_pre[0]}, {b_pre[1]}/{n_pre[1]}, random walk {rw_pre[0][0]:.3f}, {rw_pre[1][0]:.3f} (drift {rw_pre[0][1]:.4f}, vol {rw_pre[0][2]:.4f})")

    def odds_tab(n, b, tab_label, what):
        return {
            "type": "bar", "label": tab_label,
            "title": "Share of S&P 500 falls that went on to 20%",
            "subtitle": f"falls of 10% or more with highs from 1950 to 2025, {what}, by how far the index had already fallen",
            "x": [f"{d:.0%}" for d in DEPTHS], "xname": "Fall from the high so far",
            "series": [
                {"name": "S&P 500", "data": [r(bb / nn) for bb, nn in zip(b, n)]},
                {"name": "Random walk", "data": [r(p) for p in rw]},
            ],
            "format": "percent", "cards": False,
        }

    odds = {
        "type": "tabs",
        "title": "Share of S&P 500 falls that went on to 20%",
        "source": DAILY,
        "note": [
            f"Each bar takes the falls that reached that depth and counts the share that went on to 20% before the index got back to its high. Falls behind each bar, counted from any high: {', '.join(f'{nn} at {d:.0%}' for d, nn in zip(DEPTHS, n_any))}. Counted from record closes only: {', '.join(f'{nn} at {d:.0%}' for d, nn in zip(DEPTHS, n_rec))}.",
            f"The random walk has the daily drift and volatility of the index from 1950 to 2025 (in logs, {drift:.1%} and {vol:.1%} a year) and nothing else: each day's move is independent of the ones before. Once it is a share x below its high, the chance that it reaches 20% below before it gets back is (1 - x^k) / (1 - 0.8^k), with x the price against the high and k = -2 times the drift over the variance. It is the same for both tabs.",
            f"From 19% down, {b_any[-1]} of {n_any[-1]} falls went on, where the random walk gives {rw[-1]:.0%}. A shortfall that large would come by chance in {binom.cdf(b_any[-1], n_any[-1], rw[-1]):.1%} of samples (binomial test); at 15% down the index and the random walk are within a few points of each other. Before 1950 the index had almost no drift and a volatility of {rw_pre[0][2]:.0%} a year. A random walk with those numbers goes on to 20% from a fall of 10% {rw_pre[0][0]:.0%} of the time; the index did so in {b_pre[0]} of {n_pre[0]} falls.",
        ],
        "tabs": [odds_tab(n_any, b_any, "From any high", "counted from the highest close so far inside a bull market"), odds_tab(n_rec, b_rec, "From record highs", "counted from record closes only")],
    }

    # 3. how far below its high the index was, week by week
    run = post.cummax()
    weekly_low = post.resample("W-FRI").min()
    weekly_high = run.resample("W-FRI").max()
    below = (weekly_low / weekly_high - 1).dropna()
    below.index = post.index.to_series().resample("W-FRI").max().loc[below.index]  # dated by the week's last trading day

    # a random walk with the same daily drift and volatility, 300 runs of 76 years, counted by the same rule
    log_returns = np.log(post).diff().dropna()
    rng = np.random.default_rng(1)
    days = pd.bdate_range(SPLIT, periods=len(log_returns) + 1)
    sim_counts, sim_gaps = [], []
    for _ in range(300):
        path = pd.Series(np.exp(np.r_[0, np.cumsum(rng.normal(log_returns.mean(), log_returns.std(), len(log_returns)))]), index=days)
        sim = all_falls(path)
        sim_counts.append(len(sim))
        sim_gaps.append((sim["Cross"].sort_values().diff().dt.days / 365.25).max())
    sim_gaps = np.array(sim_gaps)
    print(f"random walk: median {np.median(sim_counts):.0f} falls, median longest gap {np.median(sim_gaps):.1f} years, "
          f"gap of {gaps.max():.1f} years or more in {(sim_gaps >= gaps.max()).mean():.3f} of runs")
    dd = {
        "type": "line",
        "title": "S&P 500 below its highest close",
        "subtitle": "% below the highest close since January 1950, lowest close of each week, 1950 to 2025",
        "x": [d.strftime("%Y-%m-%d") for d in below.index],
        "series": [{"name": "Below the high", "data": [r(v) for v in below], "area": True}],
        "format": "percent",
        "markers": [{"x": "1990-08-17", "label": "1990"}, {"x": "1997-10-31", "label": "1997"}, {"x": "2002-09-20", "label": "2002"}, {"x": "2007-11-30", "label": "2007"}],
        "source": DAILY,
        "note": [
            "The high is the highest close since the start of 1950; from September 1954, when the index passed its record of September 1929, it is the record. Each point is the lowest close of the week against that high, so a fall shows at its deepest.",
            f"Between the crossings of the 10% line in August 1990 and October 1997 lie {gaps.max():.1f} years, the longest stretch without a new fall of 10% since 1950; the next longest ran from September 2002 to November 2007.",
            f"In 300 runs of a random walk with the index's daily drift and volatility from 1950 to 2025, counted by the same rule, the median run had {np.median(sim_counts):.0f} falls of 10% or more and a longest quiet stretch of {np.median(sim_gaps):.1f} years; {(sim_gaps >= gaps.max()).mean():.0%} of runs had one of {gaps.max():.1f} years or more. The index had fewer falls and longer quiet stretches, as its volatility came in calm and turbulent spells.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": {"cfq-each": each, "cfq-odds": odds, "cfq-dd": dd}}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
