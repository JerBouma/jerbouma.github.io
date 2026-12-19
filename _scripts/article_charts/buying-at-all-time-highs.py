"""The charts of /articles/buying-at-all-time-highs.

Writes assets/data/article-charts/buying-at-all-time-highs.json and nothing else.

The S&P 500 price index, daily closes from 30 December 1927 to 31 December 2025 (Yahoo Finance through
`Toolkit.get_historical_data(period="daily")` with `enforce_source="YahooFinance"`; FinancialModelingPrep starts the
index in 1969), five other national indices from Yahoo Finance the same way, and the daily Fama-French market factor
plus the risk-free rate for the version with dividends (`Toolkit.performance.get_factor_returns(period="daily")`).

- A record: a day the index closed above every earlier close in the data.
- What followed: the price return over the next 21 and 252 trading days, the annualised volatility of the daily
  returns over the next 21 trading days, and whether the index fell 20% or more from a peak within the next 252.
- Distance from the high: how far the close was below the highest close so far.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/buying-at-all-time-highs.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Toolkit  # noqa: E402

SLUG = "buying-at-all-time-highs"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "S&P Dow Jones Indices, S&P 500 price index, daily closes via Yahoo Finance; data to 31 December 2025"
MONTH, YEAR = 21, 252
BUCKETS = ["At a record", "Up to 5% below", "5% to 10% below", "10% to 20% below", "More than 20% below"]
MARKETS = {"^N225": "Japan", "^FTSE": "United Kingdom", "^GDAXI": "Germany", "^GSPTSE": "Canada", "^HSI": "Hong Kong"}


def r4(values):
    return [None if pd.isna(v) else round(float(v), 4) for v in values]


def closes(tickers, start):
    toolkit = Toolkit(tickers, api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date=start, end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data(period="daily")["Close"].astype(float)
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(tickers[0])
    prices.index = prices.index.to_timestamp()
    return prices


def what_followed(close):
    """Per day: record or not, distance from the high, next month and year return, next month volatility, fall."""
    daily = close.pct_change()
    values = close.to_numpy()
    fall = np.full(len(values), np.nan)
    for i in range(len(values) - YEAR):
        window = values[i : i + YEAR + 1]
        fall[i] = (window / np.maximum.accumulate(window) - 1).min()
    record = close >= close.cummax()
    record.iloc[0] = False
    return pd.DataFrame(
        {
            "Record": record,
            "Distance": close / close.cummax() - 1,
            "Month": close.shift(-MONTH) / close - 1,
            "Year": close.shift(-YEAR) / close - 1,
            "Volatility": daily[::-1].rolling(MONTH).std()[::-1].shift(-1) * np.sqrt(YEAR),
            "Fall": fall,
        },
        index=close.index,
    )


def pair(series):
    """The value for records first, then for the other days."""
    return series.loc[True], series.loc[False]


def clustered(data, column):
    """Gap between records and other days, with the t-value of standard errors clustered by calendar year."""
    x = data.dropna(subset=[column]).assign(r=lambda d: d["Record"].astype(int), y=lambda d: d.index.year)
    fit = smf.ols(f"{column} ~ r", data=x).fit(cov_type="cluster", cov_kwds={"groups": x["y"]})
    return fit.params["r"], fit.tvalues["r"]


def main():
    sp = closes(["^GSPC"], "1927-12-30")["^GSPC"].dropna()
    data = what_followed(sp)
    data["Bucket"] = pd.cut(data["Distance"], [-1, -0.2, -0.1, -0.05, -1e-12, 1], labels=BUCKETS[::-1])
    data.loc[data["Record"], "Bucket"] = "At a record"
    data.loc[~data["Record"] & (data["Distance"] >= 0), "Bucket"] = "Up to 5% below"
    charts, facts = {}, {}

    # 1. records per year
    per_year = data["Record"].groupby(data.index.year).sum().reindex(range(1928, 2026), fill_value=0)
    facts["records"] = int(data["Record"].sum())
    facts["days"] = len(data)
    facts["share"] = data["Record"].mean()
    after_1929 = sp.loc["1929-09-17":]
    facts["regained_1929"] = str(after_1929[after_1929 >= sp.loc["1929"].max()].index[0].date())
    charts["ath-records"] = {
        "type": "bar",
        "title": "Days the S&P 500 closed at a record",
        "subtitle": "Number of record closes in each calendar year, 1928 to 2025",
        "source": SOURCE,
        "note": [
            f"A record is a close above every earlier close in the data, which starts on 30 December 1927. That gives {facts['records']:,} record days out of {facts['days']:,} trading days, about one in 17. The price index leaves out dividends.",
            "After its record of 16 September 1929 the index did not close higher again until 22 September 1954, the longest stretch without a record in the data.",
        ],
        "x": [str(y) for y in per_year.index],
        "series": [{"name": "Record closes", "data": [int(v) for v in per_year.values]}],
        "format": "number",
        "markers": [{"x": "1929", "label": "1929 crash"}, {"x": "1954", "label": "Back at a record"}, {"x": "2000", "label": "Dot-com top"}],
    }

    # 2. the return after a record and after the other days, by distance from the high
    year = data.dropna(subset=["Year"])
    by_bucket = year.groupby("Bucket", observed=True)
    mean_year = by_bucket["Year"].mean().reindex(BUCKETS)
    gain_year = by_bucket["Year"].apply(lambda x: (x > 0).mean()).reindex(BUCKETS)
    facts["year_record"], facts["year_other"] = year.groupby("Record")["Year"].mean().pipe(pair)
    facts["gain_record"], facts["gain_other"] = year.groupby("Record")["Year"].apply(lambda x: (x > 0).mean()).pipe(pair)
    facts["t_year"] = clustered(data, "Year")
    facts["t_month"] = clustered(data, "Month")
    facts["month_record"], facts["month_other"] = data.dropna(subset=["Month"]).groupby("Record")["Month"].mean().pipe(pair)
    facts["n_year_records"] = int(year["Record"].sum())
    charts["ath-returns"] = {
        "type": "tabs",
        "title": "What the S&P 500 did in the year after a day, by how far it was below its record",
        "subtitle": "Price return over the next 252 trading days, every trading day from 1928 to 2024",
        "source": SOURCE,
        "note": [
            f"{facts['n_year_records']:,} record days from 1928 to 2024 have a full year after them. The index rose {facts['year_record']:.1%} in the average year after a record and {facts['year_other']:.1%} in the average year after any other day, and it was higher a year later after {facts['gain_record']:.0%} of the records and {facts['gain_other']:.0%} of the other days.",
            f"Records come in runs, so the days are far from independent. With standard errors grouped by calendar year, the gap in the next year's return has a t-value of {facts['t_year'][1]:.1f}. Over the next month the index rose {facts['month_record']:.1%} after a record and {facts['month_other']:.1%} after other days (t-value {facts['t_month'][1]:.1f}).",
        ],
        "tabs": [
            {"label": "Average return", "type": "bar", "x": BUCKETS, "series": [{"name": "Return over the next year", "data": r4(mean_year)}], "format": "percent"},
            {"label": "Share of years with a gain", "type": "bar", "x": BUCKETS, "series": [{"name": "Higher a year later", "data": r4(gain_year)}], "format": "percent"},
        ],
    }

    # 3. volatility and falls after a record
    vol = data.dropna(subset=["Volatility"]).groupby("Bucket", observed=True)["Volatility"].mean().reindex(BUCKETS)
    falls = data.dropna(subset=["Fall"])
    fall_bucket = falls.groupby("Bucket", observed=True)["Fall"].apply(lambda x: (x <= -0.2).mean()).reindex(BUCKETS)
    facts["vol_record"], facts["vol_other"] = data.dropna(subset=["Volatility"]).groupby("Record")["Volatility"].mean().pipe(pair)
    facts["fall_record"], facts["fall_other"] = falls.groupby("Record")["Fall"].apply(lambda x: (x <= -0.2).mean()).pipe(pair)
    facts["t_vol"] = clustered(data, "Volatility")
    facts["vol_bucket"] = vol.round(4).to_dict()
    facts["fall_bucket"] = fall_bucket.round(4).to_dict()
    charts["ath-volatility"] = {
        "type": "tabs",
        "title": "How much the S&P 500 swung after a day, by how far it was below its record",
        "subtitle": "Every trading day from 1928 to 2025 (falls: to 2024)",
        "source": SOURCE,
        "note": [
            f"Volatility is the standard deviation of the daily price returns over the next 21 trading days, scaled to a year. It averaged {facts['vol_record']:.0%} after a record and {facts['vol_other']:.0%} after the other days; grouped by calendar year, the gap has a t-value of {facts['t_vol'][1]:.1f}.",
            f"A fall of 20% or more is measured from any peak within the next 252 trading days, not only from the record itself. It followed {facts['fall_record']:.0%} of the records and {facts['fall_other']:.0%} of the other days.",
        ],
        "tabs": [
            {"label": "Volatility in the next month", "type": "bar", "x": BUCKETS, "series": [{"name": "Volatility, next 21 days", "data": r4(vol)}], "format": "percent"},
            {"label": "Chance of a 20% fall within a year", "type": "bar", "x": BUCKETS, "series": [{"name": "Fell 20% or more", "data": r4(fall_bucket)}], "format": "percent"},
        ],
    }

    # 4. records that took decades to come back
    world = {ticker: closes([ticker], "1950-01-01")[ticker].dropna() for ticker in MARKETS}  # each on its own trading days
    nikkei = world["^N225"]
    peak_1989 = nikkei.loc["1989"].idxmax()
    after = nikkei.loc[peak_1989:]
    facts["nikkei_peak"], facts["nikkei_back"] = str(peak_1989.date()), str(after[after > nikkei[peak_1989]].index[0].date())
    facts["nikkei_low"] = after.min() / nikkei[peak_1989] - 1
    peak_1929 = sp.loc["1929"].idxmax()
    us_path = (sp.loc[peak_1929:"1955-12-31"] / sp[peak_1929] * 100).resample("ME").last()
    jp_path = (nikkei.loc[peak_1989:] / nikkei[peak_1989] * 100).resample("ME").last()
    facts["sp_low"] = sp.loc[peak_1929:].min() / sp[peak_1929] - 1
    charts["ath-decades"] = {
        "type": "tabs",
        "title": "Two stock market records that took decades to come back",
        "subtitle": "Price index at the end of each month, record close = 100",
        "source": "S&P Dow Jones Indices, S&P 500, and Nikkei Inc., Nikkei 225, price indices, daily closes via Yahoo Finance; data to 31 December 2025",
        "note": [
            f"The S&P 500 closed at a record on 16 September 1929 and lost {-facts['sp_low']:.0%} of its value by 1932; it closed above that record again on {pd.Timestamp(facts['regained_1929']):%-d %B %Y}. The Nikkei 225 closed at a record on 29 December 1989, lost {-facts['nikkei_low']:.0%} by 2009 and closed above it again on {pd.Timestamp(facts['nikkei_back']):%-d %B %Y}.",
            "Both are price indices. With dividends reinvested, the US market (the Fama-French market factor plus the Treasury bill rate) was back at its 1929 high in early 1945.",
        ],
        "tabs": [
            {"label": "S&P 500 from 1929", "type": "line", "x": [d.strftime("%Y-%m") for d in us_path.index], "series": [{"name": "S&P 500", "data": [round(float(v), 1) for v in us_path.values]}], "format": "number", "markers": [{"x": "1954-09", "label": "Record regained"}]},
            {"label": "Nikkei 225 from 1989", "type": "line", "x": [d.strftime("%Y-%m") for d in jp_path.index], "series": [{"name": "Nikkei 225", "data": [round(float(v), 1) for v in jp_path.values]}], "format": "number", "markers": [{"x": "2024-02", "label": "Record regained"}]},
        ],
    }

    # 5. checks: periods, other markets, dividends
    periods = [("1928", "1953"), ("1954", "1989"), ("1990", "2011"), ("2012", "2024")]
    rec_p, oth_p, t_p = [], [], []
    for start, end in periods:
        part = data.loc[start:end].dropna(subset=["Year"])
        means = part.groupby("Record")["Year"].mean()
        rec_p.append(means[True])
        oth_p.append(means[False])
        t_p.append(round(clustered(data.loc[start:end], "Year")[1], 1))
    later = data.loc["2012":"2024"].dropna(subset=["Year"])
    later = later[later.index.year != 2021].groupby("Record")["Year"].mean()
    facts["without_2021"] = (round(later[True], 4), round(later[False], 4))
    facts["periods"] = {f"{s} to {e}": (round(a, 4), round(b, 4), t) for (s, e), a, b, t in zip(periods, rec_p, oth_p, t_p)}
    names, rec_m, oth_m, vol_m = ["United States"], [facts["year_record"]], [facts["year_other"]], []
    starts = {}
    for ticker, name in MARKETS.items():
        close = world[ticker].dropna()
        close = close[close > 0]
        followed = what_followed(close).iloc[YEAR:]  # a year of history before the first record counts
        means = followed.dropna(subset=["Year"]).groupby("Record")["Year"].mean()
        vols = followed.dropna(subset=["Volatility"]).groupby("Record")["Volatility"].mean()
        names.append(name)
        rec_m.append(means[True])
        oth_m.append(means[False])
        vol_m.append((name, round(vols[True], 4), round(vols[False], 4)))
        starts[name] = (close.index[0].year, int(followed["Record"].sum()))
    facts["markets"] = {n: (round(a, 4), round(b, 4)) for n, a, b in zip(names, rec_m, oth_m)}
    facts["market_vol"] = vol_m
    facts["market_starts"] = starts

    factors = Toolkit(["SPY"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None).performance.get_factor_returns(period="daily").astype(float)
    factors.index = pd.to_datetime(factors.index.astype(str))
    total = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod().loc["1927-12-30":]
    with_dividends = what_followed(total)
    means = with_dividends.dropna(subset=["Year"]).groupby("Record")["Year"].mean()
    facts["dividends"] = (round(means[True], 4), round(means[False], 4), round(clustered(with_dividends, "Year")[1], 1), int(with_dividends["Record"].sum()))
    back = total.loc["1929-09-04":]
    facts["dividends_back_1929"] = str(back[back >= total.loc["1929"].max()].index[0].date())

    market_note = ", ".join(f"{n} from {s}" for n, (s, _) in starts.items())
    charts["ath-checks"] = {
        "type": "tabs",
        "title": "Return in the year after a record and after other days",
        "subtitle": "Average price return over the next 252 trading days, by period and by market, to 2024",
        "source": "S&P 500, Nikkei 225, FTSE 100, DAX, S&P/TSX Composite and Hang Seng, daily closes via Yahoo Finance; data to 31 December 2025",
        "note": [
            "The periods split the S&P 500 at 1954, the first record after the 1929 crash, at 1990, and at 2012, the year Li and Yu published their finding that a market near its record went on to earn less. Grouped by calendar year, the gaps have t-values of " + ", ".join(str(t) for t in t_p) + " in the four periods. The 2012 to 2024 gap doesn't hinge on one year: without 2021, a year of 70 records followed by the fall of 2022, the index still rose " + f"{facts['without_2021'][0]:.1%} after a record against {facts['without_2021'][1]:.1%} after other days.",
            f"Other markets start where Yahoo Finance's daily data starts ({market_note}); the first year of each only serves as history, so its records aren't counted. The DAX includes dividends, the others are price indices in their own currency.",
            f"With dividends reinvested (the Fama-French market factor plus the Treasury bill rate), the US market rose {facts['dividends'][0]:.1%} in the year after a record and {facts['dividends'][1]:.1%} after other days, 1928 to 2024.",
        ],
        "tabs": [
            {"label": "S&P 500 by period", "type": "bar", "x": [f"{s} to {e}" for s, e in periods], "series": [{"name": "After a record", "data": r4(rec_p)}, {"name": "After other days", "data": r4(oth_p)}], "format": "percent"},
            {"label": "Six markets", "type": "bar", "x": names, "series": [{"name": "After a record", "data": r4(rec_m)}, {"name": "After other days", "data": r4(oth_m)}], "format": "percent"},
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=lambda v: [round(float(x), 4) for x in v] if isinstance(v, tuple) else str(v)))


if __name__ == "__main__":
    main()
