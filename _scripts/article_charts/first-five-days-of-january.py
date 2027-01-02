"""The charts of /articles/first-five-days-of-january.

Writes assets/data/article-charts/first-five-days-of-january.json and nothing else. Daily index prices come
through the Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these
indices start much later; Kenneth French's daily factors come through the Finance Toolkit as well.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/first-five-days-of-january.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "first-five-days-of-january"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE, S&P Dow Jones Indices) via Yahoo Finance, daily closing prices, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); S&P Dow Jones Indices, S&P 500 via Yahoo Finance; data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MARKETS = {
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
FIRST = 1949  # the first year of the Stock Trader's Almanac's count
HALVES = {"1949 to 1987": (1949, 1987), "1988 to 2025": (1988, 2025)}
COST = 0.0025  # assumed cost per switch, out of the market after the fifth day and back in at the end of December


def values(series, digits: int = 5) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def per_year(returns) -> float:
    returns = pd.Series(returns)
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def trading_days(close: pd.Series, drop_repeats: bool = False) -> pd.Series:
    """Daily closes as a series on dates. drop_repeats leaves out the days a market was closed and Yahoo Finance
    repeats the last price (local holidays, and the dates on which only other indices of the same request traded);
    the S&P 500, fetched on its own, has no such rows, and it really closed unchanged on 3 January 2008, so it keeps
    every row."""
    close = close.dropna()
    if isinstance(close.index, pd.PeriodIndex):
        close.index = close.index.to_timestamp()
    return close[close.diff() != 0] if drop_repeats else close


def by_year(close: pd.Series, first: int, last: int, days: int = 5) -> pd.DataFrame:
    """The change over the first trading days of each year, the rest of the year after them and the full year."""
    rows = []
    for year in range(first, last + 1):
        before = close[: f"{year - 1}-12-31"]
        this = close[str(year)]
        if before.empty or len(this) < 200 or this.index[0].day > 10:
            continue
        start, signal, end = before.iloc[-1], this.iloc[days - 1], this.iloc[-1]
        rows.append((year, this.index[days - 1], signal / start - 1, end / signal - 1, end / start - 1))
    return pd.DataFrame(rows, columns=["Year", "Signal day", "First days", "Rest", "Full year"]).set_index("Year")


def charts() -> dict:
    out = {}

    # the S&P 500 on its own: fetched together with the other indices, its history would get the dates on which
    # only they traded, with the last US price repeated, and the fifth trading day would move
    sp_toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    sp_close = trading_days(sp_toolkit.get_historical_data(period="daily")["Close"].squeeze())
    toolkit = Toolkit(list(MARKETS), start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Close"]

    sp = by_year(sp_close, 1928, 2025)
    since = sp.loc[FIRST:]
    up = since["First days"] > 0

    # --- how often the first five days called the year, against saying "up" every year ---
    calls = {
        "ffd_year": (up == (since["Full year"] > 0)).mean(),
        "always_year": (since["Full year"] > 0).mean(),
        "ffd_rest": (up == (since["Rest"] > 0)).mean(),
        "always_rest": (since["Rest"] > 0).mean(),
    }
    up_years_after_up = int((since["Full year"][up] > 0).sum())
    up_years_after_down = int((since["Full year"][~up] > 0).sum())
    out["ffd-calls"] = chart(
        "bar",
        "Years called right",
        ["The full year", "Day six to December"],
        [
            {"name": "First five days", "data": values([calls["ffd_year"], calls["ffd_rest"]], 4)},
            {"name": "Always up", "data": values([calls["always_year"], calls["always_rest"]], 4)},
        ],
        subtitle="Share of years in which the sign of the S&P 500's price change over the first five trading days matched the full year or the rest of the year, against saying 'up' every year, 1949 to 2025",
        note=[
            f"From 1949 to 2025 the S&P 500 rose over the first five trading days in {int(up.sum())} years and fell in {int((~up).sum())}. After a rise the full year ended higher {up_years_after_up} times; after a fall it still ended higher {up_years_after_down} times. 'Always up' is the share of years the index rose.",
            f"The full year includes the five days, so part of every call is the first week agreeing with itself. From the sixth trading day to December the first five days called {calls['ffd_rest']:.0%} of years right, against {calls['always_rest']:.0%} for saying 'up' every year.",
            "The count starts in 1949, as the Stock Trader's Almanac's does. Returns are price changes without dividends.",
        ],
        source=SOURCE_SP,
    )

    # --- the rest of the year after up and down starts, per half ---
    rows = {}
    for label, (a, b) in {f"{FIRST} to 2025": (FIRST, 2025), **HALVES}.items():
        x = sp.loc[a:b]
        s = x["First days"] > 0
        rows[label] = {"up": x["Rest"][s].mean(), "down": x["Rest"][~s].mean(), "n_up": int(s.sum()), "n_down": int((~s).sum()), "t": welch_t(x["Rest"][s], x["Rest"][~s])}
    early = sp.loc[1928:1948]
    early_up = early["First days"] > 0

    # before 1952 the NYSE also traded on Saturdays, which the Yahoo Finance history leaves out;
    # count five sessions with Saturdays in Kenneth French's daily market return instead
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    ft = Toolkit(["SPY"], api_key=key, benchmark_ticker=None) if key else Toolkit(["SPY"], benchmark_ticker=None)
    factors = ft.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
    if isinstance(factors.index, pd.PeriodIndex):
        factors.index = factors.index.to_timestamp()
    market_daily = factors["Mkt-RF"] + factors["RF"]
    sessions_up = pd.Series({y: (1 + market_daily[str(y)].iloc[:5]).prod() > 1 for y in early.index})
    flipped = [int(y) for y in early.index if sessions_up[y] != early_up[y]]
    late_saturdays = [y for y in range(FIRST, 1953) if ((1 + market_daily[str(y)].iloc[:5]).prod() > 1) != (sp.loc[y, "First days"] > 0)]
    out["ffd-periods"] = chart(
        "bar",
        "The rest of the year after up and down starts",
        [k.replace(" to ", " to\n") for k in rows],
        [
            {"name": "After the first five days rose", "data": values([v["up"] for v in rows.values()], 4)},
            {"name": "After the first five days fell", "data": values([v["down"] for v in rows.values()], 4)},
        ],
        subtitle="Average price change of the S&P 500 from the fifth trading day to the end of December, after a rise and after a fall over the first five trading days, 1949 to 2025 and its two halves",
        note=[
            "; ".join(f"{k}: {v['up']:.1%} after {v['n_up']} up starts, {v['down']:.1%} after {v['n_down']} down ones (t-value {v['t']:.1f})" for k, v in rows.items())
            + ". A t-value of 2 or more marks a gap too large to be chance.",
            f"Before 1949 the data can't settle it. From 1928 to 1948 the rest of the year averaged {early['Rest'][early_up].mean():.1%} after {int(early_up.sum())} up starts and {early['Rest'][~early_up].mean():.1%} after {int((~early_up).sum())} down ones, but the NYSE also traded on Saturdays until 1952 and Yahoo Finance's history has no Saturday prices. Counting five sessions with Saturdays in Kenneth French's daily market return turns the signal around in {', '.join(map(str, flipped))}, and then a down start came before the weaker years instead: "
            + f"{early['Rest'][sessions_up].mean():.1%} after up starts against {early['Rest'][~sessions_up].mean():.1%} (t-value {welch_t(early['Rest'][sessions_up], early['Rest'][~sessions_up]):.1f}).",
            f"From {FIRST} to 1952 the NYSE still traded on Saturdays as well, but counting five sessions with Saturdays changes the sign of the start in "
            + (", ".join(map(str, late_saturdays)) if late_saturdays else "none of those years")
            + ". Returns are price changes without dividends.",
        ],
        source=SOURCE_SP,
    )

    # --- is five days special, and is January? ---
    lengths, length_t = [], []
    for days in range(1, 21):
        x = by_year(sp_close, FIRST, 2025, days=days)
        s = x["First days"] > 0
        lengths.append(x["Rest"][s].mean() - x["Rest"][~s].mean())
        length_t.append(welch_t(x["Rest"][s], x["Rest"][~s]))
    month_gaps, month_t = [], []
    for month in range(1, 13):
        rows_m = []
        for year in range(FIRST, 2026):
            pos = np.where((sp_close.index.year == year) & (sp_close.index.month == month))[0]
            if len(pos) < 5 or pos[4] + 245 >= len(sp_close):
                continue
            start, signal, end = sp_close.iloc[pos[0] - 1], sp_close.iloc[pos[4]], sp_close.iloc[pos[4] + 245]
            rows_m.append((signal / start - 1, end / signal - 1))
        m = pd.DataFrame(rows_m, columns=["Signal", "After"])
        s = m["Signal"] > 0
        month_gaps.append(m["After"][s].mean() - m["After"][~s].mean())
        month_t.append(welch_t(m["After"][s], m["After"][~s]))
    out["ffd-length"] = {
        "type": "tabs",
        "title": "The gap after an up start and a down start",
        "subtitle": "Average S&P 500 price change after the signal days when they rose, minus when they fell: the first 1 to 20 trading days of January, and the first five trading days of each month, 1949 to 2025",
        "note": [
            "First tab: the signal is the change over the first 1 to 20 trading days of the year, and the gap is measured from the last signal day to the end of December. t-values from 1 to 20 days: " + ", ".join(f"{t:.1f}" for t in length_t) + ".",
            "Second tab: the signal is the change over the first five trading days of each month, and the gap is measured over the 245 trading days after it, about the same length as the rest of a year after January's fifth day. The windows of different months overlap. t-values, January to December: " + ", ".join(f"{t:.1f}" for t in month_t) + ". Testing twelve months and picking the best makes one value above 2 likely by chance alone.",
            "Returns are price changes without dividends.",
        ],
        "source": SOURCE_SP,
        "tabs": [
            tab("Days counted in January", chart("bar", "Gap by number of trading days", [str(d) for d in range(1, 21)], [{"name": "Rest of the year, up start minus down start", "data": values(lengths, 4)}], highlight=[4])),
            tab("First five days of each month", chart("bar", "Gap by month", MONTHS, [{"name": "Next 245 trading days, up start minus down start", "data": values(month_gaps, 4)}], highlight=[0])),
        ],
    }

    # --- other markets, each over its own full history ---
    market_rows, pooled = [], []
    for ticker, name in MARKETS.items():
        c = trading_days(close[ticker], drop_repeats=True)
        df = by_year(c, c.index[0].year + 1, 2025)
        sig = df["First days"] > 0
        market_rows.append(
            {
                "name": name,
                "from": int(df.index[0]),
                "gap": df["Rest"][sig].mean() - df["Rest"][~sig].mean(),
                "t": welch_t(df["Rest"][sig], df["Rest"][~sig]),
                "hit": (sig == (df["Rest"] > 0)).mean(),
                "always": (df["Rest"] > 0).mean(),
            }
        )
        pooled.append(df.assign(Market=name))
    markets = pd.DataFrame(market_rows).sort_values("gap", ascending=False)
    pool = pd.concat(pooled)
    pool["Up"] = pool["First days"] > 0
    # within the same year: take out each year's average from both the signal and the return (year fixed effects),
    # only in years with at least two markets, with t-values clustered by year
    pool = pool[pool.groupby(level=0)["Rest"].transform("size") >= 2]
    signal_dm = pool["Up"].astype(float) - pool.groupby(level=0)["Up"].transform("mean")
    rest_dm = pool["Rest"] - pool.groupby(level=0)["Rest"].transform("mean")
    within = (signal_dm * rest_dm).sum() / (signal_dm**2).sum()
    resid = rest_dm - within * signal_dm
    scores = (signal_dm * resid).groupby(level=0).sum()
    within_t = within / (np.sqrt((scores**2).sum()) / (signal_dm**2).sum())
    beat = [r["name"] for r in market_rows if r["hit"] > r["always"] + 1e-9]
    tied = [r["name"] for r in market_rows if abs(r["hit"] - r["always"]) < 1e-9]
    out["ffd-markets"] = chart(
        "hbar",
        "The rest of the year after an up start minus after a down start",
        markets["name"],
        [{"name": "Gap", "data": values(markets["gap"], 4)}],
        subtitle="Average price change from the fifth trading day to the end of December after a rise over the first five trading days, minus after a fall, twelve stock indices, from the first full year of each index's history to 2025",
        note=[
            "First year per index: " + ", ".join(f"{r['name']} {r['from']}" for r in market_rows) + ". Days a market was closed and Yahoo Finance repeats the last price are left out, so the five days are five real sessions.",
            "t-values: " + ", ".join(f"{r['name']} {r['t']:.1f}" for r in market_rows) + f". Compared within each year, against the other markets in the same year (from {int(pool.index.min())}, years with at least two markets), an up start was followed by a rest of the year {within:.1%} better than a down start (t-value {within_t:.1f}, clustered by year), so most of the gaps come from years in which the markets moved together.",
            "As a forecast of the rest of the year the first five days did better than saying 'up' every year only in " + ", ".join(beat) + ", and tied in " + ", ".join(tied) + ". Returns are price changes in each index's own currency, apart from the DAX, which reinvests dividends.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- moving to Treasury bills after a down start ---
    bills_daily = factors["RF"]
    rows_c = []
    for year in range(1928, 2026):
        signal_day = sp.loc[year, "Signal day"]
        m, b = market_daily[str(year)], bills_daily[str(year)]
        first = (1 + m[m.index <= signal_day]).prod()
        rest = (1 + m[m.index > signal_day]).prod()
        rest_bills = (1 + b[b.index > signal_day]).prod()
        signal = bool(sp.loc[year, "First days"] > 0)
        rows_c.append(
            (
                year,
                signal,
                rest - rest_bills,
                first * rest - 1,
                first * (rest if signal else rest_bills) - 1,
                first * (rest if signal else rest_bills * (1 - 2 * COST)) - 1,
                (1 + b).prod() - 1,
            )
        )
    fr = pd.DataFrame(rows_c, columns=["Year", "Signal", "Excess", "Held", "Switch", "Switch after costs", "Bills year"]).set_index("Year")
    stats, cash_tabs = {}, []
    for label, (a, b) in {f"{FIRST} to 2025": (FIRST, 2025), **HALVES, "1928 to 2025": (1928, 2025)}.items():
        x = fr.loc[a:b]
        sig = x["Signal"]
        stats[label] = {
            "held": per_year(x["Held"]),
            "switch": per_year(x["Switch"]),
            "costs": per_year(x["Switch after costs"]),
            "vol_held": x["Held"].std(),
            "vol_switch": x["Switch"].std(),
            "beat_after_down": (x["Excess"][~sig] > 0).mean(),
            "n_down": int((~sig).sum()),
        }
        if label == "1928 to 2025":
            continue
        growth = pd.DataFrame({"Held all year": (1 + x["Held"]).cumprod(), "Bills after a down start": (1 + x["Switch"]).cumprod()})
        growth.loc[a - 1] = 1.0
        growth = growth.sort_index()
        spec = chart("line", "Growth of $1", growth.index, [{"name": col, "data": values(growth[col], 4)} for col in growth.columns], fmt="number", log=True)
        spec["markers"] = [{"x": str(y), "label": str(y)} for y in (1974, 2008) if a <= y <= b]
        cash_tabs.append(tab(label, spec))
    ex = fr.loc[FIRST:].drop(2008)
    s = stats
    out["ffd-cash"] = {
        "type": "tabs",
        "title": "Holding the market, or moving to bills after a down start",
        "subtitle": "Growth of $1 in the US stock market held all year, and with Treasury bills from the sixth trading day to December after a fall of the S&P 500 over the first five trading days, with dividends, end of year, 1948 to 2025 (log scale)",
        "note": [
            "; ".join(f"{k}: held all year {v['held']:.1%} a year, bills after a down start {v['switch']:.1%}, {v['costs']:.1%} after costs" for k, v in s.items())
            + f". The costs are an assumed {COST:.2%} per switch, out after the fifth day and back in at the end of December. Without 2008: held {per_year(ex['Held']):.1%}, bills after a down start {per_year(ex['Switch']):.1%}.",
            "Volatility of the yearly return, held against switching: " + "; ".join(f"{k} {v['vol_held']:.0%} against {v['vol_switch']:.0%}" for k, v in s.items())
            + ". After a down start the market beat bills over the rest of the year in " + "; ".join(f"{v['beat_after_down']:.0%} of the {v['n_down']} years {k}" for k, v in s.items()) + ".",
            "The signal is the S&P 500's price change over its first five trading days; the returns are Kenneth French's value-weighted US market with dividends and the one-month Treasury bill, from the day after the S&P 500's fifth trading day.",
        ],
        "source": SOURCE_FRENCH,
        "tabs": cash_tabs,
    }

    # --- every down start since 1949 ---
    down = since[~up]
    ex08 = since.drop(2008)
    ex_up = ex08["First days"] > 0
    small = since[since["First days"].abs() >= 0.01]
    small_up = small["First days"] > 0
    out["ffd-down"] = chart(
        "bar",
        "The rest of the year after each down start",
        down.index,
        [{"name": "Day six to December", "data": values(down["Rest"], 4)}],
        subtitle="Price change of the S&P 500 from the fifth trading day to the end of December in each year its first five trading days fell, 1949 to 2025",
        note=[
            f"In {int((down['Rest'] > 0).sum())} of the {len(down)} years the rest of the year rose. Without 2008 the gap between up and down starts falls from {rows[f'{FIRST} to 2025']['up'] - rows[f'{FIRST} to 2025']['down']:.1%} to {ex08['Rest'][ex_up].mean() - ex08['Rest'][~ex_up].mean():.1%} (t-value {welch_t(ex08['Rest'][ex_up], ex08['Rest'][~ex_up]):.2f}).",
            f"Leaving out the {len(since) - len(small)} years in which the first five days moved less than 1% either way, the first five days called {(small_up == (small['Full year'] > 0)).mean():.0%} of the remaining {len(small)} full years right, against {(small['Full year'] > 0).mean():.0%} for saying 'up' every year.",
            "Returns are price changes without dividends.",
        ],
        source=SOURCE_SP,
        markers=[{"x": "2008", "label": "2008"}, {"x": "2024", "label": "2024"}],
    )

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT} ({len(data['charts'])} charts)")


if __name__ == "__main__":
    main()
