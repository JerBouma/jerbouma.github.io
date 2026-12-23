"""The charts of /articles/bull-market-length-history.

Writes assets/data/article-charts/bull-market-length-history.json and nothing else. Everything comes through the
Finance Toolkit:

- daily closes of the S&P 500 (^GSPC), 30 December 1927 to 31 December 2025 (`Toolkit.get_historical_data`,
  Yahoo Finance);
- Robert Shiller's monthly US stock market data, 1871 to 2025 (`Economics.get_shiller_stock_market_data`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/bull-market-length-history.py

A bear market starts at a high once the index has closed 20% below it, and ends at the lowest close before the
index has risen 20% from that low. A bull market runs from the low of one bear market to the high of the next.
The rise that was under way when the data starts has no known low and is left out; the rise from the low of
October 2022 had not ended by 31 December 2025 and runs to the highest close up to that date.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bull-market-length-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
DAILY = "S&P Dow Jones Indices, S&P 500 daily closes via Yahoo Finance; data to 31 December 2025"
SHILLER = "Robert Shiller, US stock market data (monthly averages of daily closes); data to 31 December 2025"
SPLIT = "1942-01-01"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def bull_markets(close, down=0.2, up=0.2):
    """Every rise from the low of a bear market to the high of the next one.

    A bear market starts at a high once the index has closed `down` below it and ends at the lowest close before a
    rise of `up` from that low. The last rise, if no bear market followed it, runs to its highest close so far and
    is marked as open.
    """
    values, dates = close.to_numpy(), close.index
    bears, state, peak, trough, start = [], "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            bears.append((start, trough))
            state, peak = "bull", i
    rows = [(bears[k - 1][1], bears[k][0], False) for k in range(1, len(bears))]
    if state == "bull" and bears:
        rows.append((bears[-1][1], peak, True))
    data = pd.DataFrame(
        [(dates[lo], dates[hi], values[hi] / values[lo] - 1, is_open) for lo, hi, is_open in rows],
        columns=["Low", "High", "Gain", "Open"],
    )
    data["Years"] = (data["High"] - data["Low"]).dt.days / 365.25
    return data


def monthly_years(data):
    """Length in whole months over 12, for Shiller's monthly data."""
    data = data.copy()
    data["Years"] = ((data["High"].dt.year - data["Low"].dt.year) * 12 + data["High"].dt.month - data["Low"].dt.month) / 12
    return data


def year_labels(dates):
    """The year of each low, with the month only where a year holds more than one."""
    years = [d.year for d in dates]
    return [d.strftime("%b %Y") if years.count(d.year) > 1 else str(d.year) for d in dates]


def ending_by_age(data, ages):
    """Of the bull markets that had lasted k years, how many ended within the next year.

    An open bull market only counts at an age when it has lasted the full year after it.
    """
    years, is_open = data["Years"].to_numpy(), data["Open"].to_numpy()
    alive = [int(((years >= k) & (~is_open | (years >= k + 1))).sum()) for k in ages]
    ended = [int(((years >= k) & (years < k + 1) & ~is_open).sum()) for k in ages]
    return alive, ended


def age_test(data):
    """Logit of 'ended within the year' on the age in years, one row per bull market and year it was alive."""
    rows = []
    for years, is_open in zip(data["Years"], data["Open"]):
        k = 0
        while k <= years:
            if is_open and years < k + 1:
                break
            ended = (not is_open) and years < k + 1
            rows.append((k, int(ended)))
            k += 1
            if ended:
                break
    frame = pd.DataFrame(rows, columns=["age", "ended"])
    model = sm.Logit(frame["ended"], sm.add_constant(frame["age"])).fit(disp=0)
    return frame, model.params["age"], model.pvalues["age"]


def main():
    from financetoolkit import Economics, Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
    toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date="2025-12-31",
                      benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data(period="daily")["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    close = close.loc[:"2025-12-31"]

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = pd.to_datetime(shiller.index.astype(str))

    bulls = bull_markets(close)
    done = bulls[~bulls["Open"]]
    early, late = done[done["Low"] < SPLIT], done[done["Low"] >= SPLIT]
    last = bulls[bulls["Open"]].iloc[0]
    charts = {}

    # 1. each bull market: years from the low to the high, and the gain
    labels = year_labels(list(bulls["Low"]))
    groups = [
        ("Lows before 1942", (bulls["Low"] < SPLIT) & ~bulls["Open"], None),
        ("Lows from 1942", (bulls["Low"] >= SPLIT) & ~bulls["Open"], None),
        ("Not ended by 31 December 2025", bulls["Open"], "#94a3b8"),
    ]

    def split(column, digits):
        out = []
        for name, mask, color in groups:
            series = {"name": name, "data": [r(v, digits) if m else None for v, m in zip(bulls[column], mask)]}
            if color:
                series["color"] = color
            out.append(series)
        return out

    in_bull = pd.Series(False, index=close.index)
    for lo, hi in zip(bulls["Low"], bulls["High"]):
        in_bull.loc[lo:hi] = True
    share = in_bull.mean()
    small = (done["Gain"] < 1 / 3).sum()
    note_each = [
        f"A bull market runs from the low of one bear market to the high of the next, where a bear market is a fall of 20% or more that ends once the index has risen 20% from its low. By that rule the S&P 500 had {len(done)} bull markets that ended between 1928 and 2025, and one that began in October 2022 and had not ended by 31 December 2025; its bar runs to its highest close up to that date, {last['High']:%d %B %Y}, and it is left out of the medians.",
        f"The {len(early)} bull markets with a low before 1942 lasted a median {early['Years'].median() * 12:.0f} months and gained a median {early['Gain'].median():.0%}; the {len(late)} with a low from 1942 lasted a median {late['Years'].median():.1f} years and gained {late['Gain'].median():.0%}. Counted from the first low, in November 1929, the index spent {share:.0%} of the trading days from 1928 to 2025 in a bull market; the rise into 1929 is left out because its low comes before the data starts.",
        "The index is the price without dividends. Before March 1957, when the 500-stock index began, the series is its smaller predecessor.",
    ]
    tab_years = {
        "type": "bar", "stack": True, "label": "Years",
        "title": "Length of each S&P 500 bull market",
        "subtitle": "years from the low to the high close, by the year of the low, 1929 to 2025",
        "x": labels, "series": split("Years", 2), "format": "number", "source": DAILY, "note": note_each,
    }
    tab_gain = {
        "type": "bar", "stack": True, "label": "Gain",
        "title": "Gain of each S&P 500 bull market",
        "subtitle": "% from the low to the high close, price index, by the year of the low, 1929 to 2025",
        "x": labels, "series": split("Gain", 4), "format": "percent", "source": DAILY, "note": note_each,
    }
    charts["bul-each"] = {"type": "tabs", "title": "S&P 500 bull markets", "source": DAILY, "note": note_each,
                          "tabs": [tab_years, tab_gain]}

    # 2. age: of the bull markets that had lasted k years, the share that ended within the next year
    ages = list(range(0, 8))
    late_all = bulls[bulls["Low"] >= SPLIT]
    alive_d, ended_d = ending_by_age(late_all, ages)
    frame_d, slope_d, p_d = age_test(late_all)
    after_first = frame_d[frame_d["age"] >= 1]["ended"].mean()

    monthly = monthly_years(bull_markets(shiller["Price"].astype(float)))
    alive_m, ended_m = ending_by_age(monthly, ages)
    frame_m, slope_m, p_m = age_test(monthly)

    def age_tab(label, alive, ended, sub, source):
        return {
            "type": "bar", "label": label,
            "title": "Share of US bull markets that ended within the next year",
            "subtitle": sub,
            "x": [str(k) for k in ages],
            "series": [{"name": "Ended within a year", "data": [r(e / a) if a else None for e, a in zip(ended, alive)]}],
            "format": "percent", "cards": False, "xname": "Years since the low", "source": source,
        }

    note_age = [
        "Each bar takes the bull markets that had lasted at least that many years from their low and counts the share whose high came within the following year. The bull market from October 2022 counts only at the ages it had fully passed by the end of 2025.",
        "Bull markets behind each bar, daily from 1942: " + ", ".join(f"{a} at {k}" for k, a in zip(ages, alive_d))
        + ". Monthly from 1871: " + ", ".join(f"{a} at {k}" for k, a in zip(ages, alive_m)) + ".",
        f"A logit of 'ended within the year' on the age finds no age effect that is clearly more than chance: the slope is {slope_d:.2f} (p = {p_d:.2f}) in the daily data from 1942 and {slope_m:.2f} (p = {p_m:.2f}) in the monthly data from 1871. Shiller's monthly prices are averages of daily closes, so they find fewer and longer bull markets.",
    ]
    charts["bul-age"] = {
        "type": "tabs", "title": "Share of US bull markets that ended within the next year", "source": DAILY,
        "note": note_age,
        "tabs": [
            dict(age_tab("S&P 500 daily, from 1942", alive_d, ended_d,
                         f"by years since the low, {len(late_all)} S&P 500 bull markets with a low from 1942, 1942 to 2025", DAILY), note=note_age),
            dict(age_tab("Monthly, from 1871", alive_m, ended_m,
                         f"by years since the low, {len(monthly)} bull markets in Shiller's monthly prices, 1871 to 2025", SHILLER), note=note_age),
        ],
    }

    # 3. the line: median length of the bull markets from 1942 for other thresholds
    lines = [0.15, 0.19, 0.20, 0.25, 0.30]
    by_line = []
    for line in lines:
        b = bull_markets(close, line, line)
        d = b[(~b["Open"]) & (b["Low"] >= SPLIT)]
        by_line.append((line, len(d), d["Years"].median(), d["Years"].max()))
    b19 = bull_markets(close, 0.19, 0.19)
    near = []
    falls = bull_markets(close, 0.15, 0.15)
    # the falls between 19% and 20% after 1985: the high of one 15% cycle to the next low
    vals = close
    for hi, lo_next in zip(falls["High"].iloc[:-1], falls["Low"].iloc[1:]):
        f = vals.loc[lo_next] / vals.loc[hi] - 1
        if -0.2 < f <= -0.19:
            near.append((hi, lo_next, f))
    charts["bul-line"] = {
        "type": "bar",
        "title": "Median length of S&P 500 bull markets by the size of fall that ends them",
        "subtitle": "median years from the low to the high, bull markets with a low from 1942 that ended by 2025",
        "x": [f"{line:.0%}" for line in lines],
        "series": [{"name": "Median length in years", "data": [r(m, 2) for _, _, m, _ in by_line]}],
        "format": "number", "cards": False, "xname": "Fall that ends a bull market", "source": DAILY,
        "note": [
            "The same rule as before with other lines: a bear market is a fall of that size from a high, over once the index has risen by the same size from its low. Bull markets with a low from 1942 that ended by 2025, and the longest of them, by line: "
            + "; ".join(f"{line:.0%}: {n}, longest {mx:.1f} years" for line, n, _, mx in by_line) + ".",
            "Falls between 19% and 20% from a high: " + "; ".join(f"{hi:%B %Y} to {lo:%B %Y}, {f:.1%}" for hi, lo, f in near) + ".",
        ],
    }

    # 4. Shiller's monthly prices, 1871 to 2025: price and after inflation
    def shiller_tab(column, label, title):
        b = monthly_years(bull_markets(shiller[column].astype(float)))
        return b, {
            "type": "bar", "label": label, "title": title,
            "subtitle": "years from the low to the high of each bull market, monthly averages, by the year of the low, 1877 to 2025",
            "x": year_labels(list(b["Low"])),
            "series": [{"name": "Years", "data": [r(v, 2) for v in b["Years"]]}],
            "format": "number", "cards": False, "source": SHILLER,
        }

    nominal, tab_price = shiller_tab("Price", "Price", "Bull markets in monthly US stock prices")
    real, tab_real = shiller_tab("Real Price", "After inflation", "Bull markets in monthly US stock prices after inflation")
    nd, rd = nominal[~nominal["Open"]], real[~real["Open"]]
    note_monthly = [
        f"Shiller's price is the average of the daily closes in each month. The same 20% rule finds {len(nominal)} bull markets in it from 1871 to 2025 and {len(real)} after inflation (the price divided by the consumer price index); the last one of each had not ended by December 2025.",
        f"The bull markets that ended had a median length of {nd['Years'].median():.1f} years in price and {rd['Years'].median():.1f} years after inflation. The rise from December 1974 lasted until August 1987 in price; after inflation it ended in 1976, and two more bull markets followed before 1987.",
    ]
    tab_price["note"] = tab_real["note"] = note_monthly
    charts["bul-real"] = {"type": "tabs", "title": "Bull markets in monthly US stock prices", "source": SHILLER,
                          "note": note_monthly, "tabs": [tab_price, tab_real]}

    # numbers used in the text
    pd.set_option("display.width", 200)
    print(bulls.to_string())
    print("ended", len(done), "early", len(early), early["Years"].median(), early["Gain"].median(),
          "late", len(late), late["Years"].median(), late["Gain"].median(), "share in bull", share)
    print("gain under a third", small, "of", len(done), "| from 1942", (late["Gain"] < 1 / 3).sum(), "of", len(late))
    print("age daily", list(zip(ages, alive_d, ended_d)), "after first year", after_first, "slope", slope_d, "p", p_d)
    print("age monthly", list(zip(ages, alive_m, ended_m)), "avg", frame_m["ended"].mean(), "p", p_m)
    print("by line", by_line)
    print("near misses", near)
    print("19% from 1985\n", b19[b19["Low"] >= "1985"].to_string())
    print("shiller price\n", nominal.to_string(), "\nreal\n", real.to_string())

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
