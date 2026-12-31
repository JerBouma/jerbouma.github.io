"""The charts of /articles/daylight-saving-time-stocks.

Writes assets/data/article-charts/daylight-saving-time-stocks.json and nothing else. Daily index prices come through
the Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start much
later; each index is fetched on its own, so no market's holidays are filled with another market's trading days. The
dates of the clock changes come from the IANA time zone database in Python's zoneinfo (the Toolkit has no calendar of
clock changes).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/daylight-saving-time-stocks.py
"""

import json
import logging
import warnings
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "daylight-saving-time-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance; clock changes from the IANA time zone database; data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Wiener Börse, BMV, B3) via Yahoo Finance, daily closing prices; clock changes from the IANA time zone database; data to 31 December 2025"

# each index with the time zone of its exchange
MARKETS = {
    "^GSPC": ("S&P 500", "America/New_York"),
    "^GSPTSE": ("S&P/TSX", "America/Toronto"),
    "^FTSE": ("FTSE 100", "Europe/London"),
    "^GDAXI": ("DAX", "Europe/Berlin"),
    "^FCHI": ("CAC 40", "Europe/Paris"),
    "^AEX": ("AEX", "Europe/Amsterdam"),
    "^SSMI": ("SMI", "Europe/Zurich"),
    "^IBEX": ("IBEX 35", "Europe/Madrid"),
    "^ATX": ("ATX", "Europe/Vienna"),
    "FTSEMIB.MI": ("FTSE MIB", "Europe/Rome"),
    "^BFX": ("BEL 20", "Europe/Brussels"),
    "^AXJO": ("S&P/ASX 200", "Australia/Sydney"),
    "^MXX": ("IPC Mexico", "America/Mexico_City"),
    "^BVSP": ("Bovespa", "America/Sao_Paulo"),
}
# Kamstra, Kramer and Levi's US sample ran from 1967, the year of the Uniform Time Act, to 1997
PERIODS = {"1967 to 1997": ("1967", "1997"), "1998 to 2025": ("1998", "2025")}
CRASHES = {"1987-10-25": "Oct 1987", "1997-10-26": "Oct 1997", "2020-03-08": "Mar 2020"}


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def daily_close(ticker: str, start: str = "1966-12-01") -> pd.Series:
    toolkit = Toolkit([ticker], start_date=start, end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    return close


def clock_changes(time_zone: str, first: int = 1966, last: int = 2025) -> dict:
    """Every date on which the clocks changed in a time zone: 'spring' when they went forward, 'autumn' when back."""
    zone, changes = ZoneInfo(time_zone), {}
    day = datetime(first, 1, 1, 12)
    offset = day.replace(tzinfo=zone).utcoffset()
    while day.year <= last:
        day += timedelta(days=1)
        new = day.replace(tzinfo=zone).utcoffset()
        if new != offset:
            changes[pd.Timestamp(day.date())] = "spring" if new > offset else "autumn"
        offset = new
    return changes


def weekends(close: pd.Series, time_zone: str) -> pd.DataFrame:
    """The price change from the last close before each Sunday to the first close after it, and whether the clocks changed in between."""
    changes = clock_changes(time_zone)
    dates, rows = close.index, []
    for sunday in pd.date_range("1967-01-01", "2025-12-31", freq="W-SUN"):
        after = dates.searchsorted(sunday)
        if after <= 0 or after >= len(dates):
            continue
        first, last = dates[after - 1], dates[after]
        if (last - first).days > 5:
            continue
        kind = next((k for d, k in changes.items() if first < d <= last), None)
        rows.append((sunday, last, close.iloc[after] / close.iloc[after - 1] - 1, kind))
    return pd.DataFrame(rows, columns=["sunday", "monday", "change", "clocks"]).set_index("sunday")


def charts() -> dict:
    out, stats = {}, {}
    sp = weekends(daily_close("^GSPC"), "America/New_York")
    changed = sp["clocks"].notna()

    # 1. clock-change weekends against all other weekends, in the years of the study and after
    rows = {}
    for name, (a, b) in PERIODS.items():
        x, c = sp.loc[a:b], changed.loc[a:b]
        rows[name] = [x[c]["change"].mean(), x[~c]["change"].mean()]
        stats[f"gap {name}"] = (len(x[c]), rows[name], welch_t(x[c]["change"], x[~c]["change"]),
                                x[c]["change"].median(), x[~c]["change"].median())
    out["dst-periods"] = {
        "type": "bar",
        "title": "The S&P 500 over clock-change weekends and other weekends",
        "subtitle": "Average price change from the last close before the weekend to the first close after it, 1967 to 2025",
        "x": list(rows),
        "series": [
            {"name": "Weekends the clocks changed", "data": values([v[0] for v in rows.values()])},
            {"name": "All other weekends", "data": values([v[1] for v in rows.values()])},
        ],
        "format": "percent",
        "source": SOURCE_SP,
        "note": [
            "A weekend runs from Friday's close to Monday's close, or to Tuesday's when the market was closed on Monday, following Kamstra, Kramer and Levi (2000). The clocks in New York changed on two weekends a year: 62 of them from 1967 to 1997 and 56 from 1998 to 2025.",
            f"From 1967 to 1997 the gap between the two had a t-value of {stats['gap 1967 to 1997'][2]:.1f} (Welch), from 1998 to 2025 {stats['gap 1998 to 2025'][2]:.1f}; I call a gap too large to be chance from about 2. Kamstra, Kramer and Levi reported -0.14% and -0.55% for the spring and autumn weekends of the S&P 500 in 1967 to 1997 and -0.04% for other weekends, close to the figures here.",
        ],
    }

    # 2. every clock-change weekend
    x = sp.loc["1967":"2025"]
    x = x[x["clocks"].notna()]
    labels = [d.strftime("%b %Y") for d in x["monday"]]
    out["dst-mondays"] = {
        "type": "bar",
        "title": "Every clock-change weekend in the S&P 500",
        "subtitle": "Price change from the last close before the weekend to the first close after it, 1967 to 2025",
        "x": labels,
        "series": [
            {"name": "Clocks forward (spring)", "data": values([v if k == "spring" else None for v, k in zip(x["change"], x["clocks"])])},
            {"name": "Clocks back (autumn)", "data": values([v if k == "autumn" else None for v, k in zip(x["change"], x["clocks"])])},
        ],
        "format": "percent",
        "markers": [{"x": label, "label": label} for label in CRASHES.values()],
        "source": SOURCE_SP,
    }
    without = sp.loc["1967":"1997"].drop([pd.Timestamp(d) for d in list(CRASHES)[:2]])
    c = without["clocks"].notna()
    stats["1967-1997 without 1987 and 1997"] = (without[c]["change"].mean(), without[~c]["change"].mean(), welch_t(without[c]["change"], without[~c]["change"]))
    later = sp.loc["1998":"2025"].drop(pd.Timestamp("2020-03-08"))
    c = later["clocks"].notna()
    stats["1998-2025 without March 2020"] = (later[c]["change"].mean(), later[~c]["change"].mean())
    allx = sp.loc["1967":"2025"]
    c = allx["clocks"].notna()
    stats["share fell"] = ((allx[c]["change"] < 0).mean(), (allx[~c]["change"] < 0).mean())
    stats["median"] = (allx[c]["change"].median(), allx[~c]["change"].median())
    out["dst-mondays"]["note"] = [
        f"The three largest falls on a clock-change weekend came during the crash of October 1987, the Asian financial crisis in October 1997 and the start of the pandemic in March 2020. Without the first two, the gap from 1967 to 1997 shrinks from {abs(rows['1967 to 1997'][0] - rows['1967 to 1997'][1]) * 100:.2f} to {abs(stats['1967-1997 without 1987 and 1997'][0] - stats['1967-1997 without 1987 and 1997'][1]) * 100:.2f} percentage points.",
        f"Over 1967 to 2025 the index fell on {stats['share fell'][0]:.0%} of the clock-change weekends and {stats['share fell'][1]:.0%} of other weekends; the median clock-change weekend was {stats['median'][0]:+.2%}, the median other weekend {stats['median'][1]:+.2%}.",
    ]

    # 3. spring against autumn
    season = {}
    for name, (a, b) in PERIODS.items():
        y = sp.loc[a:b]
        season[name] = [y[y["clocks"] == "spring"]["change"].mean(), y[y["clocks"] == "autumn"]["change"].mean(), y[y["clocks"].isna()]["change"].mean()]
        for k in ("spring", "autumn"):
            stats[f"{k} {name}"] = (y[y["clocks"] == k]["change"].mean(), welch_t(y[y["clocks"] == k]["change"], y[y["clocks"].isna()]["change"]))
    spring_later = sp.loc["1998":"2025"]
    spring_later = spring_later[spring_later["clocks"] == "spring"].drop(pd.Timestamp("2020-03-08"))
    stats["spring 1998-2025 without March 2020"] = spring_later["change"].mean()
    out["dst-season"] = {
        "type": "bar",
        "title": "The S&P 500 when the clocks went forward and back",
        "subtitle": "Average price change over the weekend, by the season of the clock change, 1967 to 2025",
        "x": list(season),
        "series": [
            {"name": "Clocks forward (spring)", "data": values([v[0] for v in season.values()])},
            {"name": "Clocks back (autumn)", "data": values([v[1] for v in season.values()])},
            {"name": "All other weekends", "data": values([v[2] for v in season.values()])},
        ],
        "format": "percent",
        "source": SOURCE_SP,
        "note": [
            f"t-values against the other weekends (Welch): spring {stats['spring 1967 to 1997'][1]:.1f} and autumn {stats['autumn 1967 to 1997'][1]:.1f} in 1967 to 1997, spring {stats['spring 1998 to 2025'][1]:.1f} and autumn {stats['autumn 1998 to 2025'][1]:.1f} in 1998 to 2025.",
            f"The spring average from 1998 to 2025 rests on 9 March 2020; without that weekend it is {stats['spring 1998-2025 without March 2020']:+.2%}.",
        ],
    }

    # 4. other markets, after the study's data
    gaps, per_sunday = {}, []
    for ticker, (name, zone) in MARKETS.items():
        w = sp if ticker == "^GSPC" else weekends(daily_close(ticker), zone)
        w = w.loc["1998":"2025"]
        c = w["clocks"].notna()
        gaps[name] = (w[c]["change"].mean() - w[~c]["change"].mean(), welch_t(w[c]["change"], w[~c]["change"]), int(c.sum()))
        per_sunday.append(w.assign(changed=c)[["change", "changed"]].rename(columns={"change": name, "changed": name + " changed"}))
    gap = pd.Series({k: v[0] for k, v in gaps.items()}).sort_values()
    stats["markets"] = gaps
    # one observation per weekend: the average across the markets whose clocks changed that weekend, and across the others
    both = pd.concat(per_sunday, axis=1)
    names = [v[0] for v in MARKETS.values()]
    flags = both[[n + " changed" for n in names]].fillna(False).astype(bool).values
    moves = both[names].values
    dst_avg = pd.Series([np.nanmean(m[f]) if f.any() else np.nan for m, f in zip(moves, flags)], index=both.index).dropna()
    other_avg = pd.Series([np.nanmean(m[~f]) if (~f).any() else np.nan for m, f in zip(moves, flags)], index=both.index).dropna()
    stats["pooled by weekend"] = (dst_avg.mean(), other_avg.mean(), welch_t(dst_avg, other_avg), len(dst_avg))
    out["dst-markets"] = {
        "type": "hbar",
        "title": "Clock-change weekends minus other weekends",
        "subtitle": "Average price change over clock-change weekends minus that over all other weekends, fourteen stock indices, 1998 to 2025",
        "x": list(gap.index[::-1]),
        "series": [{"name": "Gap", "data": values(gap.values[::-1])}],
        "format": "percent",
        "highlight": list(gap.index[::-1]).index("S&P 500"),
        "source": SOURCE_MARKETS,
        "note": [
            f"Each market's weekends follow its own clock changes. Mexico stopped changing its clocks after 2022 and Brazil after 2019, so they have fewer such weekends; in Brazil and Australia the clocks go forward in the southern spring, in October.",
            f"Most European markets change their clocks on the same weekends, so they are no separate tests. Taken as one average per weekend across the markets whose clocks changed, the clock-change weekends earned {stats['pooled by weekend'][0]:+.2%} against {stats['pooled by weekend'][1]:+.2%} for other weekends, a gap that could simply be chance (t-value {stats['pooled by weekend'][2]:.1f}). No single market's gap was too large to be chance (largest t-value {max(abs(v[1]) for v in gaps.values()):.1f}).",
        ],
    }

    # 5. random weekends close to each clock change
    rng = np.random.default_rng(1967)
    draws = {}
    for name, (a, b) in PERIODS.items():
        y = sp.loc[a:b]
        c = y["clocks"].notna()
        actual = y[c]["change"].mean()
        other = y[~c]
        picks = []
        for day in y.index[c]:
            near = other["change"].values[np.abs((other.index - day).days) <= 28]
            picks.append(near[rng.integers(0, len(near), 10000)])
        means = np.vstack(picks).mean(axis=0)
        draws[name] = (actual, means)
        stats[f"random {name}"] = (actual, (means <= actual).mean(), np.percentile(means, [5, 50, 95]))
    edges = np.round(np.arange(-0.0075, 0.00501, 0.001), 4)
    tabs = []
    for name, (actual, means) in draws.items():
        counts = np.histogram(np.clip(means, edges[0], edges[-1] - 1e-9), bins=edges)[0]
        centres = [f"{(lo + hi) / 2 * 100:.1f}%" for lo, hi in zip(edges[:-1], edges[1:])]
        tabs.append({
            "label": name, "type": "bar", "x": centres,
            "series": [{"name": "Draws of random nearby weekends", "data": [int(v) for v in counts]}],
            "format": "number",
            "highlight": int(np.clip(np.searchsorted(edges, actual) - 1, 0, len(centres) - 1)),
        })
    y = sp.loc["1967":"1997"]
    dst_days = y.index[y["clocks"].notna()]
    before = y.loc[y.index.isin(dst_days - pd.Timedelta(days=7)) & y["clocks"].isna()]
    stats["week before 1967-1997"] = before["change"].mean()
    out["dst-random"] = {
        "type": "tabs",
        "title": "Clock-change weekends against random weekends nearby",
        "subtitle": "Number of draws by the average S&P 500 price change over random weekends within four weeks of each clock change (centre of each 0.1% band); the bar with the clock-change weekends' own average in orange",
        "tabs": tabs,
        "source": SOURCE_SP,
        "note": [
            "For each clock change I drew one other weekend at random from the four weeks either side, and took the average over all the draws; 10,000 times, with a fixed seed. Averages below -0.7% or above 0.4% are counted in the outer bands.",
            f"In 1967 to 1997, {stats['random 1967 to 1997'][1]:.0%} of the draws were as low as the clock-change weekends; in 1998 to 2025, {stats['random 1998 to 2025'][1]:.0%}. The weekends a week before the clock changes averaged {stats['week before 1967-1997']:+.2%} in 1967 to 1997, lower than the clock-change weekends, because the crash of 19 October 1987 fell on one of them.",
        ],
    }
    return out, stats


if __name__ == "__main__":
    data, stats = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    for key, value in stats.items():
        print(key, value)
