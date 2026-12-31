"""The charts of /articles/full-moon-effect.

Writes assets/data/article-charts/full-moon-effect.json and nothing else. Daily index prices come through the
Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start much
later; Kenneth French's daily factors come through the Finance Toolkit as well. The dates of the new and full moons
are calculated with ephem (the Toolkit has no lunar calendar).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/full-moon-effect.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import ephem
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "full-moon-effect"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance; moon phases calculated with ephem; data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE, S&P Dow Jones Indices) via Yahoo Finance, daily closing prices; moon phases calculated with ephem; data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); moon phases calculated with ephem; data to 31 December 2025"
MARKETS = {
    "^GSPC": "S&P 500",
    "^GSPTSE": "S&P/TSX",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^AEX": "AEX",
    "^SSMI": "SMI",
    "^IBEX": "IBEX 35",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^KS11": "KOSPI",
    "^BSESN": "Sensex",
    "^AXJO": "S&P/ASX 200",
}
# Yuan, Zheng and Zhu's sample ran from January 1973 to July 2001
PERIODS = {
    "1928 to 1972": ("1928-01-01", "1972-12-31"),
    "1973 to July 2001": ("1973-01-01", "2001-07-31"),
    "August 2001 to 2025": ("2001-08-01", "2025-12-31"),
    "1928 to 2025": ("1928-01-01", "2025-12-31"),
}
COST = 0.001  # assumed cost of one round trip, into the market and back to bills, once per lunar month


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def to_dates(series: pd.Series) -> pd.Series:
    series = series.dropna()
    if isinstance(series.index, pd.PeriodIndex):
        series.index = series.index.to_timestamp()
    return series


def moon_dates(next_moon) -> pd.DatetimeIndex:
    """Calendar dates (UTC) of every new or full moon from late 1925 to early 2026."""
    dates, d = [], ephem.Date("1925/12/01")
    while d < ephem.Date("2026/02/01"):
        d = next_moon(d)
        dates.append(pd.Timestamp(d.datetime()).normalize())
        d = ephem.Date(d + 1)
    return pd.DatetimeIndex(dates)


FULL = moon_dates(ephem.next_full_moon)
NEW = moon_dates(ephem.next_new_moon)


def distance(index: pd.DatetimeIndex, moons: pd.DatetimeIndex) -> np.ndarray:
    """Calendar days from each date to the nearest moon in the list."""
    pos = np.searchsorted(moons.values, index.values)
    before = (index - moons[np.clip(pos - 1, 0, len(moons) - 1)]).days
    after = (moons[np.clip(pos, 0, len(moons) - 1)] - index).days
    return np.minimum(np.abs(before), np.abs(after))


def phase(index: pd.DatetimeIndex, window: int = 7) -> pd.Series:
    """Yuan, Zheng and Zhu's periods: a full moon period is the full moon date and the `window` days on either side;
    with window 7 every other day belongs to the new moon period, with window 3 only the new moon date and the 3 days
    on either side do."""
    to_full, to_new = distance(index, FULL), distance(index, NEW)
    if window == 7:
        label = np.where(to_full <= 7, "Full", "New")
    else:
        label = np.where(to_full <= window, "Full", np.where(to_new <= window, "New", "Other"))
    return pd.Series(label, index=index)


def years(index: pd.DatetimeIndex) -> float:
    return (index[-1] - index[0]).days / 365.25


def halves(returns: pd.Series, window: int = 7) -> dict:
    """The price changes of the new moon and the full moon days added up over an average year."""
    label = phase(returns.index, window)
    new, full = returns[label == "New"], returns[label == "Full"]
    n = years(returns.index)
    return {
        "new": new.sum() / n,
        "full": full.sum() / n,
        "gap": (new.sum() - full.sum()) / n,
        "t": welch_t(new, full),
        "n_new": len(new),
        "n_full": len(full),
        "daily_new": new.mean(),
        "daily_full": full.mean(),
    }


def charts() -> dict:
    out = {}
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

    sp_toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    sp_close = to_dates(sp_toolkit.get_historical_data(period="daily")["Close"].squeeze())
    sp = sp_close.pct_change().dropna().loc["1928":"2025"]

    # --- the new moon and the full moon days, per period ---
    stats = {k: halves(sp.loc[a:b]) for k, (a, b) in PERIODS.items()}
    narrow = {k: halves(sp.loc[a:b], 3) for k, (a, b) in PERIODS.items()}
    out["lnr-periods"] = {
        "type": "bar",
        "title": "The S&P 500 around the new moon and around the full moon",
        "x": list(stats),
        "series": [
            {"name": "Days around the new moon", "data": values([s["new"] for s in stats.values()])},
            {"name": "Days around the full moon", "data": values([s["full"] for s in stats.values()])},
        ],
        "format": "percent",
        "subtitle": "Price changes of the S&P 500 on the days around the new moon and the days around the full moon, added up over an average year, 1928 to 2025",
        "note": [
            "Following Yuan, Zheng and Zhu (2006), the full moon days are the trading days within 7 calendar days of the date of a full moon, and the new moon days all other trading days, which lie around the new moon. Each half holds about 125 trading days a year. Their sample ran from January 1973 to July 2001.",
            "Gap a year and t-value of the difference in daily returns (Welch): " + "; ".join(f"{k} {s['gap']:.1%} ({s['t']:.2f})" for k, s in stats.items()) + ".",
            "With the narrower periods of the paper, the moon date and 3 days on either side (about 60 trading days a year each): " + "; ".join(f"{k} {s['new']:.1%} against {s['full']:.1%} (t {s['t']:.2f})" for k, s in narrow.items()) + ". Returns are price changes without dividends; moon dates are in universal time.",
        ],
        "source": SOURCE_SP,
    }

    # --- the average day by its place in the lunar month ---
    new_before = NEW[np.searchsorted(NEW.values, sp.index.values, side="right") - 1]
    day = pd.Series((sp.index - new_before).days, index=sp.index)
    by_day = sp.groupby(day).mean()
    counts = sp.groupby(day).size()
    full_day = int(round(29.530588853 / 2))
    out["lnr-cycle"] = {
        "type": "bar",
        "title": "The S&P 500 by day of the lunar month",
        "x": [str(d) for d in by_day.index],
        "xname": "Days since the new moon",
        "series": [{"name": "Average price change", "data": values(by_day)}],
        "format": "percent",
        "markers": [{"x": str(full_day), "label": "Full moon"}],
        "subtitle": "Average daily price change of the S&P 500 by the number of calendar days since the last new moon, 1928 to 2025",
        "note": [
            f"Each bar averages about {int(counts.iloc[1:29].median())} trading days; day 29 only comes in the longer lunar months ({int(counts.iloc[-1])} days). The full moon falls on day 14 or 15. The average of all days was {sp.mean():.3%}.",
            f"The new moon date and the two days after it averaged {sp[day.isin([0, 1, 2])].mean():.3%}, the full moon date and the days on either side {sp[day.isin([14, 15, 16])].mean():.3%}.",
        ],
        "source": SOURCE_SP,
    }

    # --- other stock markets after the paper's sample ---
    markets = [m for m in MARKETS if m != "^GSPC"]
    market_toolkit = Toolkit(markets, api_key=key, start_date="2001-07-02", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    historical = market_toolkit.get_historical_data(period="daily")["Close"]
    gaps = {}
    for ticker in markets:
        close = to_dates(historical[ticker])
        # leave out local holidays, on which the last price is repeated
        close = close[close.diff() != 0]
        gaps[ticker] = halves(close.pct_change().dropna().loc["2001-08-01":"2025-12-31"])
    gaps["^GSPC"] = halves(sp.loc["2001-08-01":"2025-12-31"])
    order = sorted(gaps, key=lambda t: gaps[t]["gap"], reverse=True)
    below = [MARKETS[t] for t in order if gaps[t]["gap"] < 0]
    out["lnr-markets"] = {
        "type": "hbar",
        "title": "The new moon days minus the full moon days",
        "x": [MARKETS[t] for t in order],
        "series": [{"name": "Gap a year", "data": values([gaps[t]["gap"] for t in order])}],
        "format": "percent",
        "highlight": order.index("^GSPC"),
        "subtitle": "Price changes on the days around the new moon minus those around the full moon, added up over an average year, thirteen stock indices, August 2001 to 2025",
        "note": [
            f"The full moon days did better in {len(below)} of the 13 markets. None of the gaps was too large to be chance; t-values (Welch): " + ", ".join(f"{MARKETS[t]} {gaps[t]['t']:.2f}" for t in order) + ".",
            "Days on which an index repeated its last price because its market was closed are left out. Returns are price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them.",
        ],
        "source": SOURCE_MARKETS,
    }

    # --- in the market around the new moon, in bills around the full moon ---
    french_toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1926-07-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    factors = french_toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
    if isinstance(factors.index, pd.PeriodIndex):
        factors.index = factors.index.to_timestamp()
    factors = factors.loc["1928":"2025"]
    market = factors["Mkt-RF"] + factors["RF"]
    bills = factors["RF"]
    label = phase(market.index)
    on = label == "New"
    entry = on & ~on.shift(1, fill_value=False)
    strategies = pd.DataFrame({
        "Market all the time": market,
        "Market around the new moon": np.where(on, market, bills),
        "The same after costs": np.where(on, market, bills) - np.where(entry, COST, 0.0),
        "Market around the full moon": np.where(~on, market, bills),
        "Treasury bills": bills,
    }, index=market.index)

    def per_year(frame: pd.DataFrame) -> pd.Series:
        return (1 + frame).prod() ** (1 / years(frame.index)) - 1

    full_period = per_year(strategies)
    paper = per_year(strategies.loc["1973-01-01":"2001-07-31"])
    after = per_year(strategies.loc["2001-08-01":"2025-12-31"])
    growth = (1 + strategies).groupby(strategies.index.year).prod().cumprod()
    growth = pd.concat([pd.DataFrame([[1.0] * strategies.shape[1]], columns=strategies.columns, index=[1927]), growth])
    shown = ["Market all the time", "Market around the new moon", "Market around the full moon", "Treasury bills"]
    out["lnr-trade"] = {
        "type": "line",
        "title": "In the market only around the new moon",
        "x": [str(y) for y in growth.index],
        "series": [{"name": c, "data": values(growth[c], 3)} for c in shown],
        "format": "number",
        "log": True,
        "subtitle": "Growth of 1 dollar in the US stock market with dividends: all the time, only on the days around the new moon or only around the full moon with Treasury bills on the other days, and in bills, 1928 to 2025, log scale",
        "note": [
            "Return a year, 1928 to 2025: " + "; ".join(f"{k.lower()} {v:.1%}" for k, v in full_period.items()) + f". The new moon rule changes from bills to shares about {entry.sum() / years(market.index):.0f} times a year; the cost of {COST:.1%} per round trip is assumed, not measured.",
            "January 1973 to July 2001: " + "; ".join(f"{k.lower()} {v:.1%}" for k, v in paper.items()) + ". August 2001 to 2025: " + "; ".join(f"{k.lower()} {v:.1%}" for k, v in after.items()) + ".",
            "The market is Kenneth French's value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, the bills the one-month Treasury bill. French's daily data includes Saturday sessions before the 1950s.",
        ],
        "source": SOURCE_FRENCH,
    }

    # --- made-up cycles: how often does an arbitrary split do as well as the moon? ---
    rng = np.random.default_rng(2037)
    placebo = {}
    for name, (a, b) in [("1973 to July 2001", PERIODS["1973 to July 2001"]), ("1928 to 2025", PERIODS["1928 to 2025"])]:
        y = sp.loc[a:b]
        n = years(y.index)
        moon = halves(y)["gap"]
        fake = []
        for _ in range(1000):
            length = rng.uniform(20, 40)
            start = pd.Timestamp("1900-01-01") + pd.Timedelta(days=int(rng.integers(0, 400)))
            place = ((y.index - start).days.values % length) / length
            middle = np.abs(place - 0.5) <= 0.25
            fake.append((y[~middle].sum() - y[middle].sum()) / n)
        fake = np.array(fake)
        placebo[name] = {"moon": moon, "fake": fake, "share": (np.abs(fake) >= abs(moon)).mean()}
    edges = np.arange(-0.08, 0.0801, 0.01)
    labels = [f"{(lo + hi) / 2:.1%}" for lo, hi in zip(edges[:-1], edges[1:])]
    tabs = []
    for name, p in placebo.items():
        counts_ = np.histogram(np.clip(p["fake"], -0.0799, 0.0799), bins=edges)[0]
        tabs.append({
            "label": name,
            "type": "bar",
            "x": labels,
            "series": [{"name": "Made-up cycles", "data": [int(c) for c in counts_]}],
            "format": "number",
            "highlight": int(np.digitize(p["moon"], edges) - 1),
        })
    out["lnr-placebo"] = {
        "type": "tabs",
        "title": "The moon against 1,000 made-up cycles",
        "subtitle": "Number of made-up cycles by the gap (centre of each 1% band) between the S&P 500's price changes on the outer and the middle half of each cycle, added up over an average year; the moon's gap in orange",
        "tabs": tabs,
        "note": [
            "Each made-up cycle has a random length between 20 and 40 days and a random start, and is split like the lunar month: the middle half of the cycle plays the full moon, the outer half the new moon. "
            + "; ".join(f"{k}: the moon's gap was {p['moon']:.1%} a year, and {p['share']:.0%} of the made-up cycles gave a gap at least as large either way" for k, p in placebo.items()) + ".",
        ],
        "source": SOURCE_SP,
    }

    # sensitivity: without the 20 largest daily moves
    big = sp.abs().nlargest(20).index
    without = halves(sp.drop(big))
    in_full = int((phase(big) == "Full").sum())
    out["lnr-placebo"]["note"].append(
        f"Without the 20 largest daily moves of 1928 to 2025 ({in_full} of them fell around a full moon) the gap was {without['gap']:.1%} a year (t {without['t']:.2f}), against {stats['1928 to 2025']['gap']:.1%} with them."
    )

    for k, s in stats.items():
        print(k, f"new {s['new']:.2%} full {s['full']:.2%} gap {s['gap']:.2%} t {s['t']:.2f}")
    for k, s in narrow.items():
        print("narrow", k, f"new {s['new']:.2%} full {s['full']:.2%} gap {s['gap']:.2%} t {s['t']:.2f}")
    print("markets", {MARKETS[t]: round(gaps[t]["gap"], 4) for t in order})
    print("trade", full_period.round(4).to_dict(), paper.round(4).to_dict(), after.round(4).to_dict())
    print("placebo", {k: (round(p["moon"], 4), p["share"]) for k, p in placebo.items()}, "without big", without["gap"], in_full)
    print("cycle", (by_day * 1e4).round(1).to_dict())
    return out


if __name__ == "__main__":
    data = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)
