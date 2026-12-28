"""The charts of /articles/vix-spikes-stock-returns.

Writes assets/data/article-charts/vix-spikes-stock-returns.json and nothing else. The data comes through the
Finance Toolkit: the Cboe VIX and the VSTOXX (get_implied_volatility, one-month implied volatility of the S&P 500
and the Euro Stoxx 50, daily), the S&P 500 Total Return index (^SP500TR), the S&P 500 price index (^GSPC, daily
from 1928) and the Euro Stoxx 50 price index (^STOXX50E), each fetched on its own so that every series keeps its
own trading calendar. The two S&P 500 indices come from Yahoo Finance (FinancialModelingPrep misses 1996 of ^SP500TR and starts ^GSPC in 1964), the Euro Stoxx 50 from FinancialModelingPrep (Yahoo Finance starts it in 2007).

Forward returns are computed on the price index's own trading days (21, 63 and 252 days ahead) and then matched
to the volatility index of the same day. A spell starts with a close above the line (30) after at least 63
trading days at or below it and ends at the last close above the line before another 63 days below it. Before
1990 the stand-in for the VIX is the realised volatility of the S&P 500 over the past 21 trading days,
annualised.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/vix-spikes-stock-returns.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "vix-spikes-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

US_SOURCE = "Cboe, VIX Index; S&P Dow Jones Indices, S&P 500 Total Return index via Yahoo Finance; data to 31 December 2025"
OLD_SOURCE = "S&P Dow Jones Indices, S&P 500 index via Yahoo Finance; Cboe, VIX Index; data to 31 December 2025"
EU_SOURCE = "STOXX, VSTOXX; STOXX, Euro Stoxx 50 index via FinancialModelingPrep; data to 31 December 2025"

LINE = 30
GAP = 63
END = "2025-12-31"


def values(series, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def dated(series):
    series = series.copy()
    series.index = pd.to_datetime(series.index.astype(str))
    return series.sort_index()


def prices(ticker, start, column, **source):
    toolkit = Toolkit([ticker], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date=start, end_date=END, benchmark_ticker=None, **source)
    return dated(toolkit.get_historical_data()[column]).dropna()


def load():
    economics = Economics(start_date="1990-01-01", end_date=END)
    volatility = economics.get_implied_volatility(markets=["US Equity", "Euro Area Equity"])
    vix = dated(volatility[("US Equity", "1M")]).dropna() * 100
    vstoxx = dated(volatility[("Euro Area Equity", "1M")]).dropna() * 100
    # Yahoo Finance: the FinancialModelingPrep history of ^SP500TR misses 1996
    total = prices("^SP500TR", "1988-01-01", "Adj Close", enforce_source="YahooFinance")
    index = prices("^GSPC", "1927-01-01", "Close", enforce_source="YahooFinance")
    stoxx = prices("^STOXX50E", "1999-01-01", "Close", enforce_source="FinancialModelingPrep")
    return vix, vstoxx, total, index, stoxx


def frame(price, fear):
    """Forward returns on the price index's own calendar, matched to the fear gauge of the same day."""
    out = pd.DataFrame({"p": price})
    for name, days in [("1m", 21), ("3m", 63), ("12m", 252)]:
        out[name] = price.shift(-days) / price - 1
    out["v"] = fear.reindex(out.index)
    return out.dropna(subset=["v"])


def spells(d, line=LINE, gap=GAP):
    above = (d.v > line).values
    runs = []
    for i, a in enumerate(above):
        if not a:
            continue
        if runs and i - runs[-1][1] <= gap:
            runs[-1][1] = i
        else:
            runs.append([i, i])
    rows = []
    for s, e in runs:
        seg = d.iloc[s : e + 1]
        peak = seg.v.idxmax()
        rows.append(
            {
                "first": d.index[s],
                "peak": peak,
                "high": seg.v.max(),
                "days": int((seg.v > line).sum()),
                "first_12m": d["12m"].iloc[s],
                "peak_12m": d.loc[peak, "12m"],
                "mean_12m": seg.loc[seg.v > line, "12m"].mean(),
                "fall": d.p.iloc[s : s + 253].min() / d.p.iloc[s] - 1,
            }
        )
    return pd.DataFrame(rows)


def band_means(d, bins, labels, column):
    groups = pd.cut(d.v, bins, labels=labels)
    means = d.groupby(groups, observed=False)[column].mean()
    return [means[label] for label in labels] + [d[column].mean()]


def charts():
    out, numbers = {}, {}
    vix, vstoxx, total, index, stoxx = load()
    vix = vix.loc["1990":END]
    us = frame(total, vix)

    # 1. the VIX since 1990, the highest close of each week
    weekly = vix.resample("W-FRI").max().dropna()
    numbers["vix_mean"] = vix.mean()
    numbers["vix_median"] = vix.median()
    numbers["share_above_30"] = (vix > LINE).mean()
    numbers["share_above_40"] = (vix > 40).mean()
    numbers["record"] = (str(vix.idxmax().date()), vix.max())
    numbers["2008_high"] = (str(vix.loc["2008"].idxmax().date()), vix.loc["2008"].max())
    numbers["low"] = (str(vix.idxmin().date()), vix.min())
    out["vxs-history"] = {
        "type": "line",
        "title": "The VIX, the S&P 500's implied volatility",
        "subtitle": "Highest daily close of each week, annualised volatility in points, 1990 to 2025",
        "x": [str(d.date()) for d in weekly.index],
        "series": [
            {"name": "VIX", "data": values(weekly, 2), "area": True},
            {"name": "30", "data": [LINE] * len(weekly), "reference": True},
        ],
        "format": "number",
        "markers": [
            {"x": "1998-10-09", "label": "LTCM"},
            {"x": "2008-11-21", "label": "Financial crisis"},
            {"x": "2020-03-20", "label": "Pandemic"},
            {"x": "2025-04-11", "label": "Tariffs"},
        ],
        "note": [
            "The VIX is the volatility of the S&P 500 over the next 30 days that the prices of S&P 500 options imply, in annualised percentage points. Cboe has calculated it this way since 22 September 2003; the values from January 1990 to then are back-tested with the same method.",
            f"From 1990 to 2025 it averaged {vix.mean():.1f}, closed above 30 on {(vix > LINE).mean():.0%} of trading days and above 40 on {(vix > 40).mean():.0%}. Its highest close was {vix.max():.1f} on 16 March 2020, its lowest {vix.min():.1f} on 3 November 2017.",
        ],
        "source": "Cboe, VIX Index; data to 31 December 2025",
    }

    # 2. returns after each level of the VIX
    bins = [0, 15, 20, 25, 30, 40, 1000]
    labels = ["Below 15", "15 to 20", "20 to 25", "25 to 30", "30 to 40", "Above 40"]
    x = labels + ["All days"]
    r1 = us.p.pct_change()
    us["vol_next"] = r1[::-1].rolling(21).std()[::-1].shift(-1) * np.sqrt(252)
    tabs = []
    for label, column, sub in [
        ("Next 12 months", "12m", "Average total return over the next 12 months, by the VIX at the close, 1990 to 2024"),
        ("Next 3 months", "3m", "Average total return over the next 3 months, by the VIX at the close, 1990 to 2025"),
        ("Next month", "1m", "Average total return over the next month, by the VIX at the close, 1990 to 2025"),
    ]:
        data = band_means(us, bins, labels, column)
        numbers[f"bands_{column}"] = dict(zip(x, data))
        tabs.append({"label": label, "type": "bar", "title": "S&P 500 returns after each level of the VIX", "subtitle": sub, "x": x, "series": [{"name": label, "data": values(data)}], "format": "percent", "highlight": 6, "source": US_SOURCE})
    vol = band_means(us, bins, labels, "vol_next")
    numbers["vol_next"] = dict(zip(x, vol))
    tabs.append({"label": "Next month's swings", "type": "bar", "title": "S&P 500 volatility after each level of the VIX", "subtitle": "Realised volatility of daily returns over the next month, annualised, by the VIX at the close, 1990 to 2025", "x": x, "series": [{"name": "Next month's volatility", "data": values(vol)}], "format": "percent", "highlight": 6, "source": US_SOURCE})
    above = us[us.v > LINE]
    numbers["above30_12m"] = above["12m"].mean()
    numbers["above30_days"] = len(above)
    numbers["all_12m"] = us["12m"].mean()
    numbers["above30_worst"] = (str(above["12m"].idxmin().date()), above["12m"].min())
    numbers["above30_negative"] = (above["12m"].dropna() < 0).mean()
    numbers["all_negative"] = (us["12m"].dropna() < 0).mean()
    numbers["vol_next_above30"] = above.vol_next.mean()
    out["vxs-levels"] = {
        "type": "tabs",
        "title": "S&P 500 returns after each level of the VIX",
        "tabs": tabs,
        "note": [
            f"Each trading day from 1990 to 2025 is put in a group by the VIX at its close, and the S&P 500's total return with dividends reinvested is measured from that close over the next 21, 63 and 252 trading days. The last days with a full 12 months after them are in December 2024. Returns are in dollars, before inflation.",
            f"Days next to each other share most of their next year, so the {len(above):,} days above 30 come from only about 20 spells of high fear. The worst year after a day above 30 began on {pd.Timestamp(numbers['above30_worst'][0]).strftime('%-d %B %Y')} and lost {abs(numbers['above30_worst'][1]):.0%}.",
        ],
        "source": US_SOURCE,
    }

    # 3. spell by spell: from the first close above 30 and from the highest close
    sp = spells(us)
    done = sp.dropna(subset=["first_12m"])
    numbers["spells"] = len(sp)
    numbers["spells_done"] = len(done)
    numbers["first_mean"] = done.first_12m.mean()
    numbers["peak_mean"] = done.peak_12m.mean()
    numbers["spell_equal_mean"] = done.mean_12m.mean()
    numbers["first_positive"] = int((done.first_12m > 0).sum())
    numbers["peak_positive"] = int((done.peak_12m > 0).sum())
    numbers["fall_mean"] = sp.fall.mean()
    numbers["fall_2008"] = sp.loc[sp["first"].dt.year == 2008, "fall"].iloc[0]
    numbers["all_positive"] = (us["12m"].dropna() > 0).mean()
    base = us["12m"].mean()
    t_first = (done.first_12m.mean() - base) / (done.first_12m.std(ddof=1) / np.sqrt(len(done)))
    t_equal = (done.mean_12m.mean() - base) / (done.mean_12m.std(ddof=1) / np.sqrt(len(done)))
    numbers["t_first"], numbers["t_equal"] = t_first, t_equal
    long3 = us.drop(us.loc["2002-07":"2003-03"].index).drop(us.loc["2008-09":"2009-07"].index).drop(us.loc["2020-02":"2021-02"].index)
    numbers["above30_without_three"] = long3.loc[long3.v > LINE, "12m"].mean()
    numbers["all_without_three"] = long3["12m"].mean()
    numbers["share_days_three"] = 1 - (long3.v > LINE).sum() / (us.v > LINE).sum()
    lines = {}
    for line in [25, 35, 40]:
        q = spells(us, line).dropna(subset=["first_12m"])
        t = (q.first_12m.mean() - base) / (q.first_12m.std(ddof=1) / np.sqrt(len(q)))
        lines[line] = (len(q), q.first_12m.mean(), t)
    numbers["other_lines"] = lines
    last = sp.iloc[-1]
    numbers["last_spell"] = (str(last["first"].date()), str(last["peak"].date()), last.high, us.p.iloc[-1] / us.loc[last["first"], "p"] - 1)
    out["vxs-spells"] = {
        "type": "bar",
        "title": "S&P 500 returns after each spell of a VIX above 30",
        "subtitle": "Total return over the next 12 months, from the first close above 30 and from the highest close of the spell, 1990 to 2024",
        "x": [d.strftime("%b %Y") for d in done["first"]],
        "series": [
            {"name": "From the first close above 30", "data": values(done.first_12m)},
            {"name": "From the highest close, known afterwards", "data": values(done.peak_12m)},
        ],
        "format": "percent",
        "note": [
            f"A spell starts with a close above 30 after at least three months (63 trading days) at or below it, and ends when the VIX has stayed at or below 30 for three months. On average the next 12 months returned {done.first_12m.mean():.1%} from the first close above 30, {done.peak_12m.mean():.1%} from the highest close and {base:.1%} from any day. The gap between the first close and any day could simply be chance (t-value {t_first:.1f} on {len(done)} spells).",
            f"With a line of 35 or 40 there were fewer spells ({lines[35][0]} and {lines[40][0]}), and the year after the first close above the line returned {lines[35][1]:.0%} and {lines[40][1]:.0%}; with so few spells that could also be chance (t-values {lines[35][2]:.1f} and {lines[40][2]:.1f}). The spell that began on 3 April 2025, during the tariff sell-off, has no full year after it in the data: by 31 December 2025 the S&P 500 had returned {numbers['last_spell'][3]:.0%} from its first close above 30.",
        ],
        "source": US_SOURCE,
    }

    # 4. checks: before the VIX (realised volatility, 1928 to 1989) and the euro area
    lr = np.log(index).diff()
    realised = lr.rolling(21).std() * np.sqrt(252) * 100
    old = frame(index, realised)
    periods = {"1928 to 1945": ("1928", "1945"), "1946 to 1989": ("1946", "1989"), "1990 to 2025": ("1990", "2025")}
    first_old, all_old = [], []
    for name, (a, b) in periods.items():
        part = old.loc[a:b]
        q = spells(part).dropna(subset=["first_12m"])
        first_old.append(q.first_12m.mean())
        all_old.append(part["12m"].mean())
        numbers[f"old_{name}"] = {"spells": len(q), "positive": int((q.first_12m > 0).sum()), "first": q.first_12m.mean(), "all": part["12m"].mean(), "days_above": float((part.v > LINE).mean())}
    numbers["realised_vix_corr"] = pd.concat([realised, vix], axis=1, sort=True).dropna().corr().iloc[0, 1]
    eu = frame(stoxx, vstoxx.loc[:END])
    eu_labels = ["Below 20", "20 to 25", "25 to 30", "30 to 40", "Above 40"]
    eu_data = band_means(eu, [0, 20, 25, 30, 40, 1000], eu_labels, "12m")
    eq = spells(eu).dropna(subset=["first_12m"])
    numbers["eu"] = {"bands": dict(zip(eu_labels + ["All days"], eu_data)), "spells": len(eq), "first": eq.first_12m.mean(), "positive": int((eq.first_12m > 0).sum()), "share_above_30": float((eu.v > LINE).mean()), "start": str(eu.index[0].date())}
    out["vxs-checks"] = {
        "type": "tabs",
        "title": "Checks of the returns after high volatility",
        "tabs": [
            {
                "label": "Before the VIX",
                "type": "bar",
                "title": "S&P 500 returns after spells of high volatility, since 1928",
                "subtitle": "Average price return over the next 12 months, from the first day with realised volatility above 30 in a spell and from any day, 1928 to 2024",
                "x": list(periods),
                "series": [
                    {"name": "After the first day above 30", "data": values(first_old)},
                    {"name": "All days", "data": values(all_old)},
                ],
                "format": "percent",
                "cards": False,
                "source": OLD_SOURCE,
            },
            {
                "label": "Euro area",
                "type": "bar",
                "title": "Euro Stoxx 50 returns after each level of the VSTOXX",
                "subtitle": "Average price return over the next 12 months, by the VSTOXX at the close and from the first close above 30 in a spell, 2000 to 2024",
                "x": eu_labels + ["First close above 30", "All days"],
                "series": [{"name": "Next 12 months", "data": values(eu_data[:-1] + [eq.first_12m.mean(), eu_data[-1]])}],
                "format": "percent",
                "highlight": 6,
                "cards": False,
                "source": EU_SOURCE,
            },
        ],
        "note": [
            f"Before 1990 there is no VIX. The stand-in is the realised volatility of the S&P 500's daily price changes over the past 21 trading days, annualised; from 1990 to 2025 it had a correlation of {numbers['realised_vix_corr']:.2f} with the VIX. Spells use the same rule as for the VIX (a line of 30, three months apart). The index has no dividends before 1988, so these are price returns.",
            f"The VSTOXX is the implied volatility of the Euro Stoxx 50 over the next 30 days, from options on the index. The Euro Stoxx 50 data start in March 2000 and are price returns in euros. The VSTOXX was above 30 on {numbers['eu']['share_above_30']:.0%} of days, and the year after the first close above 30 in a spell returned {numbers['eu']['first']:.1%} on average ({numbers['eu']['positive']} of {numbers['eu']['spells']} spells positive).",
        ],
        "source": "S&P Dow Jones Indices, S&P 500 index via Yahoo Finance; Cboe, VIX Index; STOXX, VSTOXX and Euro Stoxx 50 index via FinancialModelingPrep; data to 31 December 2025",
    }
    return out, numbers


def main():
    out, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, ensure_ascii=False, separators=(",", ":")) + "\n")
    for key, value in numbers.items():
        print(key, value)


if __name__ == "__main__":
    main()
