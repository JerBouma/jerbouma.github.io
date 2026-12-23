"""The charts of /articles/bear-market-history.

Writes assets/data/article-charts/bear-market-history.json and nothing else. Everything comes through the
Finance Toolkit:

- daily closes of the S&P 500 (^GSPC), 30 December 1927 to 31 December 2025 (`Toolkit.get_historical_data`,
  Yahoo Finance);
- the NBER recession months (`Economics.get_recession_indicator`);
- Robert Shiller's monthly US stock market data, 1871 to 2025 (`Economics.get_shiller_stock_market_data`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/bear-market-history.py

A bear market starts at a high once the index has closed 20% below it, and ends at the lowest close before the
index has risen 20% from that low. A new high after the 20% rise starts the search for the next one.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bear-market-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
DAILY = "S&P Dow Jones Indices, S&P 500 daily closes via Yahoo Finance; NBER business cycle dates; data to 31 December 2025"
SHILLER = "Robert Shiller, US stock market data (monthly averages of daily closes); data to 31 December 2025"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of `down` or more from a high to the lowest close before a rise of `up` from that low."""
    values, dates, rows = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        else:
            if values[i] < values[trough]:
                trough = i
            elif values[i] >= values[trough] * (1 + up):
                rows.append((dates[start], dates[trough], values[trough] / values[start] - 1))
                state, peak = "bull", i
    if state == "bear":
        rows.append((dates[start], dates[trough], values[trough] / values[start] - 1))
    data = pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])
    data["Months"] = (data["Trough"] - data["Peak"]).dt.days / 30.44
    return data


def year_labels(dates):
    """The year of each high, with the month only where a year holds more than one."""
    years = [d.year for d in dates]
    return [d.strftime("%b %Y") if years.count(d.year) > 1 else str(d.year) for d in dates]


def falls_from_records(close, threshold=0.2):
    """Every fall of 20% or more from a record close, to the lowest close before the record is regained."""
    values, dates, rows, peak, k = close.to_numpy(), close.index, [], 0, 0
    while k < len(values):
        if values[k] >= values[peak]:
            peak, k = k, k + 1
            continue
        back = k
        while back < len(values) and values[back] < values[peak]:
            back += 1
        low = peak + int(np.argmin(values[peak:back]))
        if values[low] / values[peak] - 1 <= -threshold:
            rows.append((dates[peak], dates[low], values[low] / values[peak] - 1))
        peak, k = (back, back + 1) if back < len(values) else (peak, len(values))
    data = pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])
    data["Months"] = (data["Trough"] - data["Peak"]).dt.days / 30.44
    return data


def main():
    from financetoolkit import Economics, Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
    toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date="2025-12-31",
                      benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data(period="daily")["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    close = close.loc[:"2025-12-31"]

    economics = Economics(start_date="1850-01-01", end_date="2025-12-31")
    recession = economics.get_recession_indicator()["United States"].astype(int)
    recession.index = pd.to_datetime(recession.index.astype(str))
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = pd.to_datetime(shiller.index.astype(str))

    bears = bear_markets(close)
    bears["Recession"] = [
        recession.loc[p.to_period("M").to_timestamp():t.to_period("M").to_timestamp()].sum() > 0
        for p, t in zip(bears["Peak"], bears["Trough"])
    ]
    charts = {}

    # 1. the index with its bear markets: weekly closes plus every peak and trough day
    in_bear = pd.Series(False, index=close.index)
    for p, t in zip(bears["Peak"], bears["Trough"]):
        in_bear.loc[p:t] = True
    weekly = close.groupby(close.index.to_period("W")).tail(1).index
    keep = weekly.union(pd.DatetimeIndex(bears["Peak"])).union(pd.DatetimeIndex(bears["Trough"]))
    sample = close.loc[keep]
    bear_line = [r(v, 2) if in_bear.loc[d] else None for d, v in sample.items()]
    share = in_bear.mean()
    charts["bmh-index"] = {
        "type": "line",
        "log": True,
        "title": "S&P 500 index and its bear markets",
        "subtitle": "weekly closes on a log scale, from each high to the low of a fall of 20% or more, 1928 to 2025",
        "x": [d.strftime("%Y-%m-%d") for d in sample.index],
        "series": [
            {"name": "S&P 500", "data": [r(v, 2) for v in sample.to_numpy()]},
            {"name": "Bear market", "data": bear_line, "color": "#ef4444"},
        ],
        "format": "price",
        "directLabels": False,
        "source": DAILY,
        "note": [
            f"A bear market runs from the high to the lowest close of a fall of 20% or more, and is over once the index has risen 20% from that low. By that rule the S&P 500 had {len(bears)} bear markets from 1928 to 2025, and it spent {share:.0%} of its trading days in one, counted from the high to the low.",
            "The index is the price without dividends. Before March 1957, when the 500-stock index began, the series is its smaller predecessor.",
        ],
    }

    # 2. each bear market: the fall and the months from the high to the low, by recession
    labels = year_labels(list(bears["Peak"]))
    with_r, without_r = bears[bears["Recession"]], bears[~bears["Recession"]]

    def split(column, digits):
        return [
            {"name": "With a recession", "data": [r(v, digits) if rec else None for v, rec in zip(bears[column], bears["Recession"])]},
            {"name": "Without a recession", "data": [r(v, digits) if not rec else None for v, rec in zip(bears[column], bears["Recession"])]},
        ]

    p_fall = mannwhitneyu(with_r["Fall"], without_r["Fall"]).pvalue
    p_months = mannwhitneyu(with_r["Months"], without_r["Months"]).pvalue
    post = bears[bears["Peak"] >= "1946-01-01"]
    note_each = [
        f"A bear market counts as one with a recession when any month from its high to its low is an NBER recession month. That holds for {len(with_r)} of the {len(bears)}. Their median fall was {-with_r['Fall'].median():.0%} against {-without_r['Fall'].median():.0%} for the other {len(without_r)}, and their median length {with_r['Months'].median():.0f} months against {without_r['Months'].median():.1f}.",
        f"The gap in the fall is unlikely to be chance (Mann-Whitney test, p = {p_fall:.2f}); the gap in length could simply be chance (p = {p_months:.2f}). After 1945 the median fall was {-post[post['Recession']]['Fall'].median():.0%} with a recession and {-post[~post['Recession']]['Fall'].median():.0%} without, over {post['Recession'].sum()} and {(~post['Recession']).sum()} bear markets.",
    ]
    tab_fall = {
        "type": "bar", "stack": True, "label": "Fall from the high",
        "title": "Fall of each S&P 500 bear market",
        "subtitle": "% from the high to the low close, by the year of the high, 1929 to 2022",
        "x": labels, "series": split("Fall", 4), "format": "percent", "source": DAILY, "note": note_each,
    }
    tab_months = {
        "type": "bar", "stack": True, "label": "Months to the low",
        "title": "Length of each S&P 500 bear market",
        "subtitle": "months from the high to the low close, by the year of the high, 1929 to 2022",
        "x": labels, "series": split("Months", 1), "format": "number", "source": DAILY, "note": note_each,
    }
    charts["bmh-each"] = {"type": "tabs", "title": "S&P 500 bear markets", "source": DAILY, "note": note_each,
                          "tabs": [tab_fall, tab_months]}

    # 3. age: of the bear markets that had run k months, the share that reached their low within six more
    months = bears["Months"].to_numpy()
    ages = list(range(0, 16, 3))
    alive = [int((months >= k).sum()) for k in ages]
    ended = [int(((months >= k) & (months < k + 6)).sum()) for k in ages]
    charts["bmh-age"] = {
        "type": "bar",
        "title": "Share of S&P 500 bear markets that reached their low within the next six months",
        "subtitle": "by the months since the high, 27 bear markets from 1929 to 2022",
        "x": [str(k) for k in ages],
        "series": [{"name": "Reached the low within six months", "data": [r(e / a) for e, a in zip(ended, alive)]}],
        "format": "percent",
        "cards": False,
        "xname": "Months since the high",
        "source": DAILY,
        "note": [
            "Each bar takes the bear markets that had lasted at least that many months from the high and counts the share whose low came within the following six months. The number of bear markets behind each bar: " + ", ".join(f"{a} at {k} months" for a, k in zip(alive, ages)) + ".",
            "A bear market needs a fall of 20% before it counts, so the first months hold fewer lows by construction. The low is the lowest close in hindsight; at the time nobody knew it was the low.",
        ],
    }

    # 4. Shiller's monthly data, 1871 to 2025: price and after inflation
    def shiller_tab(column, label, title):
        b = bear_markets(shiller[column].astype(float))
        b["Months"] = (b["Trough"].dt.year - b["Peak"].dt.year) * 12 + b["Trough"].dt.month - b["Peak"].dt.month
        return b, {
            "type": "bar", "label": label, "title": title,
            "subtitle": "% from the high to the low of each fall of 20% or more, monthly averages, by the year of the high, 1871 to 2025",
            "x": year_labels(list(b["Peak"])),
            "series": [{"name": "Fall from the high", "data": [r(v) for v in b["Fall"]]}],
            "format": "percent", "source": SHILLER,
        }

    nominal, tab_price = shiller_tab("Price", "Price", "Bear markets in monthly US stock prices")
    real, tab_real = shiller_tab("Real Price", "After inflation", "Bear markets in monthly US stock prices after inflation")
    early, late = nominal[nominal["Peak"] < "1928-01-01"], nominal[nominal["Peak"] >= "1928-01-01"]
    real_late = real[real["Peak"] >= "1928-01-01"]
    note_monthly = [
        f"Shiller's price is the average of the daily closes in each month, so the fast falls shrink: from 1928 the same rule finds {len(late)} bear markets in the monthly prices against {len(bears)} in the daily closes, and the fall of February and March 2020 is not one of them.",
        f"From 1871 to 1927 the monthly prices had {len(early)} bear markets, with a median fall of {-early['Fall'].median():.0%} and a median of {early['Months'].median():.0f} months from the high to the low; from 1928 the median fall was {-late['Fall'].median():.0%} over {late['Months'].median():.1f} months.",
        f"After inflation (the price divided by the consumer price index) the rule finds {len(real_late)} bear markets from 1928 instead of {len(late)}, among them the years of high inflation from 1976 to 1980.",
    ]
    tab_price["note"] = tab_real["note"] = note_monthly
    charts["bmh-monthly"] = {"type": "tabs", "title": "Bear markets in monthly US stock prices", "source": SHILLER,
                             "note": note_monthly, "tabs": [tab_price, tab_real]}

    # 5. counted from record highs: a fall lasts until the record is regained
    records = falls_from_records(close)
    records["Recession"] = [
        recession.loc[p.to_period("M").to_timestamp():t.to_period("M").to_timestamp()].sum() > 0
        for p, t in zip(records["Peak"], records["Trough"])
    ]
    rec_labels = year_labels(list(records["Peak"]))
    note_records = [
        f"Here a fall starts at a record close and runs to the lowest close before that record is regained, however large the rebounds in between. That gives {len(records)} falls of 20% or more from 1928 to 2025, with a median fall of {-records['Fall'].median():.0%} and a median of {records['Months'].median():.0f} months from the record to the low.",
        f"The {int(records['Recession'].sum())} falls with a recession month between the record and the low fell by a median {-records[records['Recession']]['Fall'].median():.0%}, the other {int((~records['Recession']).sum())} by {-records[~records['Recession']]['Fall'].median():.0%}; with so few falls that gap could be chance (Mann-Whitney test, p = {mannwhitneyu(records[records['Recession']]['Fall'], records[~records['Recession']]['Fall']).pvalue:.2f}).",
    ]
    rec_tabs = []
    for column, label, fmt, digits, title, sub in [
        ("Fall", "Fall from the record", "percent", 4, "Fall of the S&P 500 from each record high", "% from the record close to the lowest close before the record was regained, by the year of the record, 1929 to 2022"),
        ("Months", "Months to the low", "number", 1, "Months from each S&P 500 record high to the low", "months from the record close to the lowest close before the record was regained, by the year of the record, 1929 to 2022"),
    ]:
        rec_tabs.append({"type": "bar", "label": label, "title": title, "subtitle": sub, "x": rec_labels,
                         "series": [{"name": label, "data": [r(v, digits) for v in records[column]]}],
                         "format": fmt, "cards": False, "source": DAILY, "note": note_records})
    rec_months = records["Months"].to_numpy()
    share_at = lambda m, k: ((m >= k) & (m < k + 6)).sum() / (m >= k).sum()
    charts["bmh-age"]["note"].append(
        f"Counted from record highs instead ({len(records)} falls), the share is {share_at(rec_months, 0):.0%} at the start, {share_at(rec_months, 12):.0%} for the {(rec_months >= 12).sum()} falls that had run a year and {share_at(rec_months, 18):.0%} for the {(rec_months >= 18).sum()} that had run a year and a half.")
    charts["bmh-records"] = {"type": "tabs", "title": "Falls of the S&P 500 from a record high", "source": DAILY,
                             "note": note_records, "tabs": rec_tabs}

    # numbers used in the text
    near = bear_markets(close, 0.15, 0.15)
    near = near[near["Fall"] > -0.2]
    confirm = []
    for t in bears["Trough"]:
        after = close.loc[t:]
        hit = after[after >= after.iloc[0] * 1.2]
        confirm.append((hit.index[0] - t).days / 30.44)
    print(bears.assign(Confirm=confirm).to_string())
    print("median fall", bears["Fall"].median(), "median months", bears["Months"].median(), "share", share)
    print("pre-1946", (bears["Peak"] < "1946").sum(), "post", (bears["Peak"] >= "1946").sum(),
          "post median months", post["Months"].median(), "post median fall", post["Fall"].median())
    print("under a year", (bears["Months"] < 12).sum(), "deeper than 40%", (bears["Fall"] <= -0.4).sum())
    print("age", list(zip(ages, alive, ended)))
    print("near misses\n", near.to_string())
    print("median confirm months", np.median(confirm))
    print("shiller nominal", len(nominal), "real", len(real))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
