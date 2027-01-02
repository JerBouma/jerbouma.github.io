"""The charts of /articles/triple-witching.

Writes assets/data/article-charts/triple-witching.json and nothing else. Daily index prices and volumes come
through the Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these
indices start much later.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/triple-witching.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "triple-witching"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily prices and volume) via Yahoo Finance, data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, Deutsche Börse, FTSE Russell, STOXX, Nikkei) via Yahoo Finance, daily prices and volume, data to 31 December 2025"
MARKETS = {"^GDAXI": ("DAX", 3), "^FTSE": ("FTSE 100", 3), "^STOXX50E": ("Euro Stoxx 50", 3), "^N225": ("Nikkei 225", 2)}
WINDOW = 10  # trading days before and after an expiry day that set its normal level
QUARTER_MONTHS = [3, 6, 9, 12]
PM_FIRST, PM_LAST = "1983-03-01", "1987-03-31"  # quarterly expiries settled on the closing price, with index options trading


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def nth_fridays(first: int, last: int, n: int) -> pd.DatetimeIndex:
    days = []
    for year in range(first, last + 1):
        for month in range(1, 13):
            start = pd.Timestamp(year, month, 1)
            days.append(start + pd.Timedelta(days=(4 - start.weekday()) % 7 + 7 * (n - 1)))
    return pd.DatetimeIndex(days)


def expiry_days(index: pd.DatetimeIndex, n: int = 3) -> pd.DatetimeIndex:
    """The expiry Friday of every month; when the market is closed that Friday (Good Friday), the trading day before."""
    fridays = nth_fridays(index[0].year, index[-1].year, n)
    fridays = fridays[(fridays >= index[0]) & (fridays <= index[-1])]
    return pd.DatetimeIndex([day if day in index else index[index < day][-1] for day in fridays])


def relative(series: pd.Series, k: int = WINDOW) -> pd.Series:
    """Each day's value against the median of the k trading days before and the k after it."""
    v = series.to_numpy(dtype=float)
    out = np.full(len(v), np.nan)
    for i in range(len(v)):
        around = np.r_[v[max(0, i - k) : i], v[i + 1 : i + 1 + k]]
        if np.isfinite(around).sum() >= k:
            out[i] = v[i] / np.nanmedian(around)
    return pd.Series(out, index=series.index)


def gmean(x) -> float:
    x = pd.Series(x).dropna()
    x = x[x > 0]
    return float(np.exp(np.log(x).mean()))


def welch_t(a, b) -> float:
    a, b = np.log(pd.Series(a).dropna()), np.log(pd.Series(b).dropna())
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def prepare(close, high, low, volume, n=3, drop_repeats=False) -> pd.DataFrame:
    d = pd.DataFrame({"Close": close, "High": high, "Low": low, "Volume": volume}).dropna(subset=["Close"])
    if isinstance(d.index, pd.PeriodIndex):
        d.index = d.index.to_timestamp()
    if drop_repeats:  # days the market was closed and Yahoo Finance repeats the last price
        d = d[d["Close"].diff() != 0]
    d["Range"] = (d["High"] - d["Low"]) / d["Close"].shift()
    d["Move"] = d["Close"].pct_change().abs()
    d["Volume"] = d["Volume"].replace(0, np.nan)
    for col in ["Volume", "Range", "Move"]:
        d[f"{col} rel"] = relative(d[col])
    expiries = expiry_days(d.index, n)
    d["Expiry"] = d.index.isin(expiries)
    d["Quarterly"] = d["Expiry"] & d.index.month.isin(QUARTER_MONTHS)
    d["Monthly"] = d["Expiry"] & ~d["Quarterly"]
    d["Other Friday"] = (d.index.weekday == 4) & ~d["Expiry"]
    return d


def event_window(d: pd.DataFrame, mask: pd.Series, col: str, k: int = WINDOW) -> list:
    """The typical (geometric mean) value of each day around an expiry against that expiry's normal level."""
    v = d[col].to_numpy(dtype=float)
    rows = []
    for i in np.where(mask.to_numpy())[0]:
        if i - k < 0 or i + k >= len(v):
            continue
        seg = v[i - k : i + k + 1]
        rows.append(seg / np.nanmedian(np.r_[seg[:k], seg[k + 1 :]]))
    arr = np.array(rows)
    return [gmean(arr[:, j]) - 1 for j in range(arr.shape[1])], len(rows)


def charts() -> dict:
    out = {}
    sp_toolkit = Toolkit(["^GSPC"], start_date="1982-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    h = sp_toolkit.get_historical_data(period="daily")
    sp = prepare(h["Close"].squeeze(), h["High"].squeeze(), h["Low"].squeeze(), h["Volume"].squeeze())
    modern = sp.loc["1990":"2025"]
    old = sp.loc[PM_FIRST:PM_LAST]
    days = list(range(-WINDOW, WINDOW + 1))
    shown = slice(WINDOW - 5, WINDOW + 6)  # five trading days either side of the expiry day are plotted
    x_days = [("Expiry day" if j == 0 else f"{j:+d}") for j in days][shown]

    stats = {}
    for name, frame in [("1990-2025", modern), ("1990-2007", sp.loc["1990":"2007"]), ("2008-2025", sp.loc["2008":"2025"]), ("1983-1987", old), ("1987-1989", sp.loc["1987-06-01":"1989-12-31"])]:
        q, m, f = frame[frame["Quarterly"]], frame[frame["Monthly"]], frame[frame["Other Friday"]]
        nxt = sp["Close"].pct_change().shift(-1).reindex(q.index)
        stats[name] = {
            "quarterly expiries": len(q),
            "volume Q": gmean(q["Volume rel"]) - 1, "volume M": gmean(m["Volume rel"]) - 1, "volume other Fri": gmean(f["Volume rel"]) - 1,
            "t volume Q vs other Fri": welch_t(q["Volume rel"], f["Volume rel"]),
            "range Q": gmean(q["Range rel"]) - 1, "range M": gmean(m["Range rel"]) - 1, "range other Fri": gmean(f["Range rel"]) - 1,
            "t range Q vs other Fri": welch_t(q["Range rel"], f["Range rel"]),
            "move Q": gmean(q["Move rel"]) - 1, "move other Fri": gmean(f["Move rel"]) - 1,
            "t move Q vs other Fri": welch_t(q["Move rel"], f["Move rel"]),
            "corr expiry return next day": float(frame["Close"].pct_change().reindex(q.index).corr(nxt)),
            "Q is month's busiest day": float(q.index.isin(frame.groupby(frame.index.to_period("M"))["Volume"].idxmax().values).mean()),
        }

    # --- volume around the expiry day ---
    vq, nq = event_window(modern, modern["Quarterly"], "Volume")
    vm, nm = event_window(modern, modern["Monthly"], "Volume")
    out["twc-volume"] = {
        "type": "bar", "title": "S&P 500 trading volume around expiry days",
        "subtitle": f"Typical volume from five trading days before to five after the expiry day, against the median of the ten trading days before and after it, in %, 1990 to 2025 ({nq} quarterly and {nm} other monthly expiries)",
        "x": x_days, "format": "percent",
        "series": [{"name": "Quarterly expiry (triple witching)", "data": values(vq[shown])}, {"name": "Other monthly expiry", "data": values(vm[shown])}],
        "source": SOURCE_SP,
        "note": [
            "An expiry day is the third Friday of the month, or the Thursday before it when the market was closed on that Friday. Quarterly expiries are those of March, June, September and December, when index futures, index options and stock options expire together.",
            f"Each bar is the geometric mean over all expiries of that day's volume against the median of the 20 trading days around the expiry day. Against other Fridays the quarterly expiry's extra volume is far too large to be chance (t-value {stats['1990-2025']['t volume Q vs other Fri']:.0f}).",
        ],
    }

    # --- price range and size of the move around the expiry day ---
    rq, _ = event_window(modern, modern["Quarterly"], "Range")
    rm, _ = event_window(modern, modern["Monthly"], "Range")
    s = stats["1990-2025"]
    out["twc-range"] = {
        "type": "bar", "title": "S&P 500 daily high-to-low range around expiry days",
        "subtitle": "Typical range (high minus low over the previous close) from five trading days before to five after the expiry day, against the median of the ten trading days before and after it, in %, 1990 to 2025",
        "x": x_days, "format": "percent",
        "series": [{"name": "Quarterly expiry (triple witching)", "data": values(rq[shown])}, {"name": "Other monthly expiry", "data": values(rm[shown])}],
        "source": SOURCE_SP,
        "note": [
            f"On quarterly expiry days the range was {abs(s['range Q']):.0%} below its normal level, against {s['range other Fri']:+.0%} on other Fridays (t-value {s['t range Q vs other Fri']:.1f}). The close-to-close move was smaller than on other Fridays as well, by a margin that could be chance (t-value {s['t move Q vs other Fri']:.1f}).",
            f"By halves: the range was {abs(stats['1990-2007']['range Q']):.0%} below normal from 1990 to 2007 (t-value {stats['1990-2007']['t range Q vs other Fri']:.1f}) and {abs(stats['2008-2025']['range Q']):.0%} below from 2008 to 2025 (t-value {stats['2008-2025']['t range Q vs other Fri']:.1f}).",
        ],
    }

    # --- the range on quarterly expiry days year by year, before and after opening settlement ---
    allq = sp.loc["1983":"2025"]
    allq = allq[allq["Quarterly"]]
    by_year = allq["Range rel"].groupby(allq.index.year).apply(gmean) - 1
    o = stats["1983-1987"]
    out["twc-years"] = {
        "type": "bar", "title": "S&P 500 high-to-low range on quarterly expiry days",
        "subtitle": "Average of the year's four quarterly expiry days against the median of the ten trading days before and after each, in %, 1983 to 2025",
        "x": [str(y) for y in by_year.index], "format": "percent",
        "series": [{"name": "Range on quarterly expiry days", "data": values(by_year)}],
        "markers": [{"x": "1987", "label": "Settlement moves to the open"}],
        "source": SOURCE_SP,
        "note": [
            "From June 1987 the S&P 500 futures and the main index options settled on a special opening quotation of the index instead of its closing price. The 1987 bar mixes the March expiry, settled at the close, with three settled at the open.",
            f"From March 1983 to March 1987 ({o['quarterly expiries']} quarterly expiries) the range was {o['range Q']:.0%} above its normal level, against {o['range other Fri']:+.0%} on other Fridays (t-value {o['t range Q vs other Fri']:.1f}). The return on those expiry days and on the next trading day had a correlation of {o['corr expiry return next day']:.2f}, against {s['corr expiry return next day']:.2f} from 1990 to 2025.",
        ],
    }

    # --- volume on quarterly expiry days year by year ---
    vol_q = modern[modern["Quarterly"]]["Volume rel"]
    vol_m = modern[modern["Monthly"]]["Volume rel"]
    vy_q = vol_q.groupby(vol_q.index.year).apply(gmean) - 1
    vy_m = vol_m.groupby(vol_m.index.year).apply(gmean) - 1
    out["twc-volyears"] = {
        "type": "line", "title": "S&P 500 trading volume on expiry days",
        "subtitle": "Average of the year's expiry days against the median of the ten trading days before and after each, in %, 1990 to 2025",
        "x": [str(y) for y in vy_q.index], "format": "percent",
        "series": [{"name": "Quarterly expiry (triple witching)", "data": values(vy_q)}, {"name": "Other monthly expiry", "data": values(vy_m.reindex(vy_q.index))}],
        "source": SOURCE_SP,
        "note": [
            "S&P Dow Jones Indices makes its quarterly changes to the S&P 500 after the close on the same third Friday, so index funds trade on the expiry day as well. The data can't separate the two.",
            f"Volume on quarterly expiry days was {stats['1990-2007']['volume Q']:.0%} above normal from 1990 to 2007 and {stats['2008-2025']['volume Q']:.0%} from 2008 to 2025. The quarterly expiry was the busiest day of its month in {s['Q is month' + chr(39) + 's busiest day']:.0%} of cases from 1990 to 2025.",
        ],
    }

    # --- other markets ---
    toolkit = Toolkit(list(MARKETS), start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    hm = toolkit.get_historical_data(period="daily")
    rows = {"S&P 500": {"from": 1990, "Volume Q": s["volume Q"], "Volume M": s["volume M"], "Range Q": s["range Q"], "Range M": s["range M"], "t range": s["t range Q vs other Fri"], "t volume": s["t volume Q vs other Fri"]}}
    for ticker, (name, n) in MARKETS.items():
        d = prepare(hm["Close"][ticker], hm["High"][ticker], hm["Low"][ticker], hm["Volume"][ticker], n=n, drop_repeats=True)
        first = d["Volume"].dropna().index[0].year + 1
        d = d.loc[str(first):"2025"]
        q, m, f = d[d["Quarterly"]], d[d["Monthly"]], d[d["Other Friday"]]
        rows[name] = {"from": first, "Volume Q": gmean(q["Volume rel"]) - 1, "Volume M": gmean(m["Volume rel"]) - 1,
                      "Range Q": gmean(q["Range rel"]) - 1, "Range M": gmean(m["Range rel"]) - 1,
                      "t range": welch_t(q["Range rel"], f["Range rel"]), "t volume": welch_t(q["Volume rel"], f["Volume rel"])}
    mk = pd.DataFrame(rows).T
    labels = list(mk.index)
    since = ", ".join(f"{name} from {int(r['from'])}" for name, r in mk.iterrows())
    out["twc-markets"] = {
        "type": "tabs", "title": "Expiry days in five stock markets",
        "tabs": [
            {"label": "Volume", "type": "bar", "title": "Trading volume on expiry days in five stock markets",
             "subtitle": "Typical volume on expiry days against the median of the ten trading days before and after, in %, to 2025 (" + since + ")",
             "x": labels, "format": "percent",
             "series": [{"name": "Quarterly expiry", "data": values(mk["Volume Q"])}, {"name": "Other monthly expiry", "data": values(mk["Volume M"])}]},
            {"label": "High-to-low range", "type": "bar", "title": "Daily high-to-low range on expiry days in five stock markets",
             "subtitle": "Typical range on expiry days against the median of the ten trading days before and after, in %, to 2025 (" + since + ")",
             "x": labels, "format": "percent",
             "series": [{"name": "Quarterly expiry", "data": values(mk["Range Q"])}, {"name": "Other monthly expiry", "data": values(mk["Range M"])}]},
        ],
        "source": SOURCE_MARKETS,
        "note": [
            "Expiry is the third Friday of the month for the S&P 500, DAX, FTSE 100 and Euro Stoxx 50 and the second Friday for the Nikkei 225, whose futures and options settle on the opening prices of that day. Days on which Yahoo Finance repeats the last price because a market was closed are left out.",
            "t-values of the range on quarterly expiry days against other Fridays: " + ", ".join(f"{k} {v:.1f}" for k, v in mk["t range"].items()) + ".",
        ],
    }
    return out, stats, mk


if __name__ == "__main__":
    data, stats, mk = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for k, v in stats.items():
        print(k, {a: round(b, 3) if isinstance(b, float) else b for a, b in v.items()})
    print(mk.round(3))
    print("written", OUTPUT)
