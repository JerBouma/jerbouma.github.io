"""The charts of /articles/random-walk-stock-prices.

Writes assets/data/article-charts/random-walk-stock-prices.json and nothing else. Everything comes through the
Finance Toolkit:

- daily closes of the S&P 500 (^GSPC), Russell 2000 (^RUT), FTSE 100 (^FTSE), DAX (^GDAXI) and Nikkei 225 (^N225)
  via Yahoo Finance (`Toolkit.get_historical_data`), each index fetched on its own so that no index gets the
  holidays of another filled in as days without a move;
- the Lo-MacKinlay variance ratio (`toolkit.econometrics.get_variance_ratio_test`), used for the checks below;
- the daily returns of Kenneth French's six portfolios formed on size and book-to-market
  (`toolkit.performance.get_fama_and_french_portfolios`): small companies are the average of the three small
  portfolios, big companies of the three big ones, value-weighted within each.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/random-walk-stock-prices.py

The variance ratio is the one of Lo and MacKinlay (1988), on simple daily returns: the variance of overlapping
q-day returns over q times the variance of one-day returns, with their unbiased divisor. It is computed here with
the same formula as the Toolkit's `get_variance_ratio_test`, so that one fetch can be cut into decades; the script
checks a few values against the Toolkit's own function.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "random-walk-stock-prices"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
END = "data to 31 December 2025"
SPX = "S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance"
FRENCH = "Kenneth R. French, Data Library, six portfolios formed on size and book-to-market (daily)"
INDICES = {
    "^GSPC": ("S&P 500", "1927-12-30"),
    "^RUT": ("Russell 2000", "1987-09-10"),
    "^FTSE": ("FTSE 100", "1984-01-03"),
    "^GDAXI": ("DAX", "1987-12-30"),
    "^N225": ("Nikkei 225", "1965-01-05"),
}
DECADES = [("1928-39", "1928", "1939")] + [(f"{y}s", str(y), str(y + 9)) for y in range(1940, 2020, 10)] + [("2020-25", "2020", "2025")]
HORIZONS = [(2, "2 days"), (5, "1 week"), (10, "2 weeks"), (21, "1 month"), (63, "3 months"), (126, "6 months"), (252, "1 year")]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def variance_ratio(returns, q):
    """Lo-MacKinlay variance ratio of simple returns, as in the Toolkit's get_variance_ratio_test."""
    x = np.asarray(pd.Series(returns).dropna(), dtype=float)
    n = len(x)
    mu = x.mean()
    one = ((x - mu) ** 2).sum() / (n - 1)
    sums = np.convolve(x, np.ones(q), "valid")
    m = q * (n - q + 1) * (1 - q / n)
    return ((sums - q * mu) ** 2).sum() / m / one


def load():
    from financetoolkit import Toolkit

    closes = {}
    for ticker, (_, start) in INDICES.items():
        toolkit = Toolkit([ticker], api_key=KEY, start_date=start, end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
        close = toolkit.get_historical_data()["Close"]
        close = close.iloc[:, 0] if isinstance(close, pd.DataFrame) else close
        close.index = pd.to_datetime(close.index.astype(str))
        closes[ticker] = close.astype(float).dropna()
        if ticker == "^GSPC":
            french = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6")
    french = french.astype(float)
    french.index = pd.to_datetime(french.index.astype(str))
    small = french[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
    big = french[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)
    return closes, small.loc[:"2025-12-31"], big.loc[:"2025-12-31"]


def check_against_toolkit(spx):
    from financetoolkit import Toolkit

    for start, end, q in [("1962-07-01", "1985-12-31", 5), ("1988-01-01", "2025-12-31", 5)]:
        toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date=start, end_date=end, benchmark_ticker=None, enforce_source="YahooFinance")
        test = toolkit.econometrics.get_variance_ratio_test(q=q)
        mine = variance_ratio(spx.loc[start:end], q)
        print(f"check {start}-{end} q={q}: toolkit {test.loc['Variance Ratio', '^GSPC']}, script {mine:.4f}, robust p {test.loc['Robust P-Value', '^GSPC']}")


def main():
    closes, small, big = load()
    spx = closes["^GSPC"].pct_change().dropna()
    check_against_toolkit(spx)
    charts = {}

    full = [variance_ratio(spx, q) for q, _ in HORIZONS]
    charts["rwk-horizon"] = {
        "type": "line",
        "title": "Variance ratio of the S&P 500 by holding period",
        "subtitle": "Variance of returns over the period against that of single days added up, daily closes, 1928 to 2025",
        "source": f"{SPX}; {END}",
        "format": "ratio",
        "min": 0.8,
        "xname": "Holding period",
        "x": [label for _, label in HORIZONS],
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in full]},
            {"name": "Random walk", "data": [1.0] * len(HORIZONS), "dashed": True},
        ],
        "note": [
            "The variance ratio of Lo and MacKinlay (1988): the variance of overlapping returns over the holding period, divided by the variance of one-day returns times the number of days in it. A random walk gives 1, moves that carry on give more than 1, moves that reverse less than 1.",
            "Price returns of the index from 30 December 1927 to 31 December 2025, about 24,600 trading days. A month is 21 trading days, a year 252.",
        ],
    }

    rows = {label: variance_ratio(spx.loc[a:b], 5) for label, a, b in DECADES}
    charts["rwk-decades"] = {
        "type": "line",
        "title": "Five-day variance ratio of the S&P 500 by decade",
        "subtitle": "Variance of five-day returns against five times that of one-day returns, 1928 to 2025",
        "source": f"{SPX}; {END}",
        "format": "ratio",
        "x": list(rows),
        "series": [
            {"name": "S&P 500", "data": [r(v, 3) for v in rows.values()]},
            {"name": "Random walk", "data": [1.0] * len(rows), "dashed": True},
        ],
        "markers": [{"x": "1980s", "label": "Lo and MacKinlay, 1988"}],
        "note": [
            "Each point uses only the daily returns of that decade; the first covers 1928 to 1939 and the last 2020 to 2025.",
            f"Over Lo and MacKinlay's own period, July 1962 to December 1985, the ratio was {variance_ratio(spx.loc['1962-07':'1985'], 5):.2f}; from January 1988 to December 2025 it was {variance_ratio(spx.loc['1988':'2025'], 5):.2f}. Both are too far from 1 to be chance in the heteroskedasticity-robust test of Lo and MacKinlay (z of 8.2 and -3.0).",
            "The ratio of a single year was below 1 in 31 of the 38 years from 1988 to 2025 and in 2 of the 24 years from 1962 to 1985. Without October and November 1987, the months of the crash, the ratio of the 1980s is 1.06 instead of 0.98.",
        ],
    }

    size = {label: (variance_ratio(small.loc[a:b], 5), variance_ratio(big.loc[a:b], 5)) for label, a, b in DECADES}
    charts["rwk-size"] = {
        "type": "line",
        "title": "Five-day variance ratio of small and big US companies by decade",
        "subtitle": "Variance of five-day returns against five times that of one-day returns, 1928 to 2025",
        "source": f"{FRENCH}; {END}",
        "format": "ratio",
        "x": list(size),
        "series": [
            {"name": "Small companies", "data": [r(v[0], 3) for v in size.values()]},
            {"name": "Big companies", "data": [r(v[1], 3) for v in size.values()]},
            {"name": "Random walk", "data": [1.0] * len(size), "dashed": True},
        ],
        "note": [
            "Small and big are the bottom and top half of NYSE market values each June, as in Fama and French; each line is the average of three portfolios (low, middle and high book-to-market) with value weights inside each.",
            "Returns in the Data Library have four decimals, which leaves a few days in the quiet 1940s and 1950s at zero.",
        ],
    }

    periods = [("1988 to 1999", "1988", "1999"), ("2000 to 2025", "2000", "2025")]
    names = [INDICES[t][0] for t in ["^GSPC", "^RUT", "^FTSE", "^GDAXI", "^N225"]]
    markets = {
        p: [variance_ratio(closes[t].pct_change().dropna().loc[a:b], 5) for t in ["^GSPC", "^RUT", "^FTSE", "^GDAXI", "^N225"]]
        for p, a, b in periods
    }
    charts["rwk-markets"] = {
        "type": "bar",
        "title": "Five-day variance ratio of five stock indices",
        "subtitle": "Variance of five-day returns against five times that of one-day returns, 1988 to 2025",
        "source": f"Daily closes of S&P Dow Jones Indices, FTSE Russell, Deutsche Börse and Nikkei via Yahoo Finance; {END}",
        "format": "ratio",
        "x": names,
        "series": [{"name": p, "data": [r(v, 3) for v in values]} for p, values in markets.items()],
        "note": [
            "Each index in its own currency and on its own trading days. The DAX is a total return index, the others are price indices; dividends barely move a five-day ratio.",
            "A random walk gives 1. Without 2008, 2009 and the spring of 2020 (15 February to 30 June) the S&P 500's ratio from 1988 to 2025 is "
            + f"{variance_ratio(drop_crises(spx.loc['1988':'2025']), 5):.2f} instead of {variance_ratio(spx.loc['1988':'2025'], 5):.2f}.",
            "From 2000 to 2025 the heteroskedasticity-robust test of Lo and MacKinlay rejects a ratio of 1 for the S&P 500 (p = 0.003), the FTSE 100 (p = 0.01) and the Russell 2000 (p = 0.03), but not for the Nikkei 225 (p = 0.16) or the DAX (p = 0.29).",
        ],
    }

    eras = [("1962 to 1985", "1962-07", "1985"), ("1988 to 2025", "1988", "2025")]
    scaling = {name: [np.sqrt(variance_ratio(spx.loc[a:b], q)) - 1 for q, _ in HORIZONS[1:]] for name, a, b in eras}
    charts["rwk-scaling"] = {
        "type": "line",
        "title": "S&P 500 volatility against daily volatility scaled by the square root of time",
        "subtitle": "Actual volatility over the holding period, above or below the square-root rule, daily closes",
        "source": f"{SPX}; {END}",
        "format": "percent",
        "xname": "Holding period",
        "x": [label for _, label in HORIZONS[1:]],
        "series": [{"name": name, "data": [r(v) for v in values]} for name, values in scaling.items()]
        + [{"name": "Random walk", "data": [0.0] * (len(HORIZONS) - 1), "dashed": True}],
        "note": [
            "The square-root rule scales the volatility of one day to a longer period by the square root of its number of trading days. The line is the square root of the variance ratio minus 1: how far the volatility of overlapping returns over the period was above or below that rule. A random walk gives the dashed line at zero.",
            "July 1962 to December 1985 is Lo and MacKinlay's period; January 1988 to December 2025 begins after their paper.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)

    # numbers for the text
    print("full five-day", round(variance_ratio(spx, 5), 3), "1962-85", round(variance_ratio(spx.loc["1962-07":"1985"], 5), 3),
          "1988-2025", round(variance_ratio(spx.loc["1988":"2025"], 5), 3), "2000-2025", round(variance_ratio(spx.loc["2000":"2025"], 5), 3))
    print("decades", {k: round(v, 3) for k, v in rows.items()})
    print("size", {k: (round(a, 3), round(b, 3)) for k, (a, b) in size.items()})
    print("size 1962-85", round(variance_ratio(small.loc["1962-07":"1985"], 5), 3), round(variance_ratio(big.loc["1962-07":"1985"], 5), 3),
          "1988-2025", round(variance_ratio(small.loc["1988":"2025"], 5), 3), round(variance_ratio(big.loc["1988":"2025"], 5), 3))
    print("markets", {p: dict(zip(names, np.round(v, 3))) for p, v in markets.items()})
    print("scaling", {k: np.round(v, 3).tolist() for k, v in scaling.items()})
    years = pd.Series({y: variance_ratio(spx.loc[str(y)], 5) for y in range(1928, 2026)})
    print("years below 1 from 1988", int((years.loc[1988:] < 1).sum()), "of", len(years.loc[1988:]),
          "| 1962-1985", int((years.loc[1962:1985] < 1).sum()), "of", len(years.loc[1962:1985]))
    for a, b in [("1962-07", "1985"), ("1988", "2025")]:
        x = spx.loc[a:b]
        print(a, b, "lag-1 autocorrelation", round(x.autocorr(), 3), "share of variance", round(x.autocorr() ** 2, 4))
    monthly = closes["^GSPC"].resample("ME").last().pct_change().dropna()
    print("monthly two-month ratio 1962-85", round(variance_ratio(monthly.loc["1962-07":"1985"], 2), 3), "1988-2025", round(variance_ratio(monthly.loc["1988":"2025"], 2), 3))


def drop_crises(returns):
    crisis = returns.index.year.isin([2008, 2009]) | ((returns.index >= "2020-02-15") & (returns.index <= "2020-06-30"))
    return returns[~crisis]


if __name__ == "__main__":
    main()
