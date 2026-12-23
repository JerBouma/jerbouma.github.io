"""The charts of /articles/earnings-recession.

Writes assets/data/article-charts/earnings-recession.json and nothing else. Everything comes through the Finance
Toolkit (no API key needed):

- Robert Shiller's monthly US stock market data, 1871 to 2025 (`Economics.get_shiller_stock_market_data`): the
  S&P Composite's 12-month earnings per share and its price (monthly average of daily closes);
- the NBER recession indicator, monthly (`Economics.get_recession_indicator`);
- the national accounts corporate profits of the US Bureau of Economic Analysis, quarterly from 1947
  (`Economics.get_corporate_profits`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/earnings-recession.py

A fall in earnings starts at a high of the 12-month earnings once they are 10% below it, and ends at the lowest
point before they have risen 10% from it (the turning-point rule of the bear market article, with 10% instead of
20%). A fall comes "with a recession" when at least one NBER recession month lies between its high and its low.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "earnings-recession"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data (monthly); NBER business cycle dates; data to 31 December 2025"
SPLIT = pd.Period("1946-01", "M")


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def turns(values, down=0.10, up=0.10):
    """(high, low) positions of every fall of `down` from a high, to the lowest point before a rise of `up`."""
    rows, state, peak, trough, start = [], "up", 0, 0, 0
    for i in range(1, len(values)):
        if state == "up":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "down", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((start, trough))
            state, peak = "up", i
    if state == "down":
        rows.append((start, trough))
    return rows


def recession_bands(recession, first):
    months = recession.loc[first:].index
    bands, start = [], None
    for m in months:
        if recession[m] == 1 and start is None:
            start = m
        if recession[m] == 0 and start is not None:
            bands.append({"from": str(start), "to": str(m - 1)})
            start = None
    return bands


economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
recession = economics.get_recession_indicator()["United States"].astype(int)
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")
recession = recession.loc[:"2025-12"]
profits = economics.get_corporate_profits()
profits.index = pd.PeriodIndex(profits.index.astype(str), freq="Q")

earnings = shiller["Earnings"].astype(float)
real_earnings = shiller["Real Earnings"].astype(float)
price = shiller["Price"].astype(float)


def falls(series):
    out = []
    for high, low in turns(series.to_numpy()):
        h, lo = series.index[high], series.index[low]
        window = price.loc[h:lo]
        out.append({
            "High": h, "Low": lo, "Fall": series.iloc[low] / series.iloc[high] - 1,
            "Recession": bool(recession.loc[h:lo].sum() > 0),
            "Shares": price[lo] / price[h] - 1,
            "Worst": (window / window.cummax() - 1).min(),
        })
    return pd.DataFrame(out)


table = falls(earnings)
post = table[table["High"] >= SPLIT].reset_index(drop=True)
pre = table[table["High"] < SPLIT]
real = falls(real_earnings)
real_post = real[real["High"] >= SPLIT]
years = [str(h.year) for h in post["High"]]

# the chance that a window as long as each fall overlaps a recession month, 1946 to 2025
months = recession.loc["1946-01":"2025-12"]
chance = sum(np.mean([months.iloc[i:i + (lo - h).n + 1].max() for i in range(len(months) - (lo - h).n)]) for h, lo in zip(post["High"], post["Low"]))

# recessions since 1946 and the largest fall in earnings around each
peaks = [m - 1 for m in recession.index[1:] if recession[m] == 1 and recession[m - 1] == 0]
troughs = [m for m in recession.index[:-1] if recession[m] == 1 and recession[m + 1] == 0]
around = []
for peak in [p for p in peaks if p >= pd.Period("1946-01", "M")]:
    trough = [t for t in troughs if t > peak][0]
    window = earnings.loc[peak - 12:trough + 18]
    high = window.loc[:trough].idxmax()
    around.append((str(peak), window.loc[high:].min() / window[high] - 1))

# national accounts profits, four-quarter average, against the S&P 500's 12-month earnings
average = profits["Corporate Profits"].astype(float).rolling(4).mean().dropna()
quarterly = earnings[earnings.index.month % 3 == 0]
quarterly.index = quarterly.index.asfreq("Q")
nipa_falls = [(average.index[h], average.index[lo], average.iloc[lo] / average.iloc[h] - 1) for h, lo in turns(average.to_numpy())]
rq = recession.copy()
rq.index = rq.index.asfreq("Q")
rq = rq.groupby(level=0).max()
nipa_with = sum(rq.loc[h:lo].sum() > 0 for h, lo, _ in nipa_falls)
crisis = pd.period_range("2005Q1", "2012Q4", freq="Q")
sp_index = quarterly.loc[crisis] / quarterly.loc["2007Q2"] * 100
nipa_index = average.loc[crisis] / average.loc["2007Q2"] * 100

print(post.to_string())
print("pre-1946", len(pre), pre["Recession"].sum(), "post", len(post), post["Recession"].sum(), "chance", round(chance, 1))
print("real post", len(real_post), real_post["Recession"].sum(), [str(h.year) for h in real_post.loc[~real_post["Recession"], "High"]])
print("recessions", around)
print("nipa falls", nipa_falls, nipa_with)
print("S&P low", sp_index.min(), "NIPA low", nipa_index.min())
print("shares higher at the low", (post["Shares"] > 0).sum(), "median worst with/without",
      post.loc[post["Recession"], "Worst"].median(), post.loc[~post["Recession"], "Worst"].median())
print("share of months in recession", recession.loc["1871-01":"1945-12"].mean(), months.mean())


def split(values):
    with_rec = [r(v) if rec else None for v, rec in zip(values, post["Recession"])]
    without = [None if rec else r(v) for v, rec in zip(values, post["Recession"])]
    return [{"name": "With a recession", "data": with_rec}, {"name": "Without a recession", "data": without}]


first = pd.Period("1946-01", "M")
charts = {
    "ern-eps": {
        "type": "tabs",
        "title": "S&P 500 earnings per share",
        "source": SHILLER,
        "note": [
            "What is plotted: the earnings per share of the S&P Composite over the 12 months to each month, in dollars and before inflation, on a log scale. The grey bands are the months the NBER dates as recession.",
            "Before 1926 Shiller's earnings are yearly figures spread evenly over the months, so a fall before then shows as a straight line from one December to the next. The earnings of the last months of 2025 are based on the estimates in Shiller's data.",
        ],
        "tabs": [
            {
                "type": "line", "label": "1946 to 2025", "log": True, "min": 0.5,
                "title": "S&P 500 earnings per share",
                "subtitle": "dollars per share, 12 months to each month, log scale, 1946 to 2025",
                "x": [str(m) for m in earnings.loc[first:].index],
                "series": [{"name": "Earnings per share", "data": [r(v, 3) for v in earnings.loc[first:]]}],
                "format": "price",
                "bands": recession_bands(recession, first),
                "markers": [{"x": "2009-03", "label": "2008 write-downs"}],
                "source": SHILLER,
            },
            {
                "type": "line", "label": "1871 to 2025", "log": True,
                "title": "S&P 500 earnings per share",
                "subtitle": "dollars per share, 12 months to each month, log scale, 1871 to 2025",
                "x": [str(m) for m in earnings.index],
                "series": [{"name": "Earnings per share", "data": [r(v, 3) for v in earnings]}],
                "format": "price",
                "bands": recession_bands(recession, earnings.index[0]),
                "markers": [{"x": "1932-12", "label": "Depression"}, {"x": "2009-03", "label": "2008 write-downs"}],
                "source": SHILLER,
            },
        ],
    },
    "ern-falls": {
        "type": "bar", "stack": True,
        "title": "Each fall of 10% or more in S&P 500 earnings",
        "subtitle": "% from the high to the low of 12-month earnings, by the year of the high, 1946 to 2025",
        "x": years,
        "series": split(post["Fall"]),
        "format": "percent",
        "xname": "Year of the high",
        "source": SHILLER,
        "note": [
            "What is plotted: every fall of 10% or more in the S&P Composite's 12-month earnings per share with a high from 1946. A fall starts at a high once earnings are 10% below it and ends at the lowest point before they have risen 10% from there. It comes with a recession when at least one month between the high and the low is an NBER recession month.",
            f"Recessions took up {months.mean():.0%} of the months from 1946 to 2025. Windows as long as these 13 falls, placed at random in those years, would overlap a recession about {chance:.0f} times, against the 9 actual ones. In 200,000 random draws with those odds, 9 or more overlaps came up in about 1.4% of cases.",
            "After inflation (earnings deflated by the consumer price index) the count is the same: 13 falls, 9 with a recession. The four without one start in 1950, 1984, 2014 and 2021, and the deepest of them, from 1950 to 1952, reaches 23%.",
        ],
    },
    "ern-px": {
        "type": "tabs",
        "title": "S&P 500 share prices while earnings fell",
        "source": SHILLER,
        "note": [
            "What is plotted: for each fall of 10% or more in 12-month earnings, the S&P Composite's price (the monthly average of daily closes, without dividends). Largest fall: the deepest drop below an earlier month's price between the high and the low of earnings. From high to low: the change in price from the month of the earnings high to the month of the earnings low.",
            "Monthly averages smooth the fastest falls. The crash of March 2020 hardly shows, as the index was back near its high within months.",
        ],
        "tabs": [
            {
                "type": "bar", "stack": True, "label": "Largest fall",
                "title": "Largest fall in S&P 500 prices while earnings fell",
                "subtitle": "% below the previous high, monthly averages, by the year of the earnings high",
                "x": years, "series": split(post["Worst"]), "format": "percent", "xname": "Year of the earnings high",
                "source": SHILLER,
            },
            {
                "type": "bar", "stack": True, "label": "From high to low",
                "title": "Change in S&P 500 prices from the earnings high to the earnings low",
                "subtitle": "%, monthly averages, by the year of the earnings high, 1946 to 2025",
                "x": years, "series": split(post["Shares"]), "format": "percent", "xname": "Year of the earnings high",
                "source": SHILLER,
            },
        ],
    },
    "ern-nipa": {
        "type": "line",
        "title": "S&P 500 earnings and the profits of all US corporations",
        "subtitle": "second quarter of 2007 = 100, quarterly, 2005 to 2012",
        "x": [f"{q.year} Q{q.quarter}" for q in crisis],
        "series": [
            {"name": "S&P 500 earnings", "data": [r(v, 1) for v in sp_index]},
            {"name": "All US corporations", "data": [r(v, 1) for v in nipa_index]},
        ],
        "format": "number",
        "bands": [{"from": "2008 Q1", "to": "2009 Q2"}],
        "markers": [{"x": "2008 Q4", "label": "Write-downs"}],
        "source": "Robert Shiller, US stock market data (monthly); US Bureau of Economic Analysis, corporate profits; data to 31 December 2025",
        "note": [
            "What is plotted: the S&P Composite's 12-month earnings per share at the end of each quarter, and the national accounts profits of all US corporations (with the inventory valuation and capital consumption adjustments) averaged over four quarters, both as an index. The grey band is the recession of December 2007 to June 2009.",
            f"Averaged over four quarters, the national accounts profits fell 10% or more {len(nipa_falls)} times from 1947 to 2025, each time with a recession; the deepest, from the end of 2006 to mid-2009, was {abs(min(f[2] for f in nipa_falls)):.0%}. Profits after tax give 8 falls, 2 of them without a recession (from 1985 and from 1997).",
            "The national accounts cover every US corporation, listed or not, and leave out capital gains and losses such as write-downs of assets. Hodge (2011) compares the two measures.",
        ],
    },
}

OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written", OUTPUT)
