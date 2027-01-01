"""The charts of /articles/hurst-exponent.

Writes assets/data/article-charts/hurst-exponent.json and nothing else. Prices are the daily closes of the S&P 500
(^GSPC) from 30 December 1927 to 31 December 2025 and of six other stock indices from 29 December 1989, all via Yahoo
Finance through the Finance Toolkit. The Hurst exponents are the Toolkit's get_hurst_exponent (rescaled range with
the Anis-Lloyd-Peters correction, generalized, detrended fluctuation), the long memory tests its
get_long_memory_test (Lo's modified rescaled range, the local Whittle estimator).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hurst-exponent.py

The memory-free yardstick keeps the S&P 500's own daily or monthly moves in their order and flips the sign of each
at random (after taking out the mean, which is added back), so the size of the moves and their clustering stay and
only the memory of direction goes. Fixed seed.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "hurst-exponent"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
SOURCE = "S&P Dow Jones Indices, S&P 500 daily closes via Yahoo Finance; data to 31 December 2025"
SOURCE_MARKETS = "Daily index closes (S&P Dow Jones Indices, FTSE Russell, Deutsche Börse, Nikkei, Hang Seng Indexes, Euronext, S&P/ASX) via Yahoo Finance; data to 31 December 2025"
MARKETS = {"^GSPC": "S&P 500", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^FCHI": "CAC 40", "^N225": "Nikkei 225", "^HSI": "Hang Seng", "^AXJO": "S&P/ASX 200"}
RNG = np.random.default_rng(0)


def r(x, digits=3):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def toolkit_from(prices):
    """A Toolkit on a frame of price paths (one column per path, daily PeriodIndex)."""
    historical = pd.concat({"Close": prices, "Adj Close": prices}, axis=1)
    return Toolkit(tickers=list(prices.columns), historical=historical, benchmark_ticker=None, progress_bar=False,
                   start_date=str(prices.index[0]), end_date=str(prices.index[-1]))


def sign_flips(prices, n):
    """n price paths with the same moves in the same order, each with a random sign."""
    returns = np.log(prices).diff().dropna().values
    mean = returns.mean()
    paths = {}
    for i in range(n):
        flipped = (returns - mean) * RNG.choice([-1.0, 1.0], len(returns)) + mean
        paths[f"F{i}"] = np.exp(np.concatenate([[0.0], np.cumsum(flipped)]))
    return pd.DataFrame(paths, index=prices.index)


def closes(toolkit, ticker):
    close = toolkit.get_historical_data(period="daily")["Close"]
    if isinstance(close, pd.DataFrame):
        close = close[ticker] if ticker in close.columns else close.iloc[:, 0]
    return close.dropna()


def hurst(toolkit, method, corrected=True):
    if method == "rescaled_range":
        return toolkit.risk.get_hurst_exponent(method=method, corrected=corrected)
    return toolkit.risk.get_hurst_exponent(method=method)


def compare(prices, n, methods):
    """The S&P 500's exponent and the average, 2.5% and 97.5% points and share at or above it of n flipped paths."""
    real_toolkit = toolkit_from(prices.to_frame("SPX"))
    flip_toolkit = toolkit_from(sign_flips(prices, n))
    out = {}
    for label, (method, corrected) in methods.items():
        real = float(hurst(real_toolkit, method, corrected).iloc[0])
        flipped = hurst(flip_toolkit, method, corrected).astype(float)
        out[label] = {"real": real, "flip": float(flipped.mean()), "low": float(np.percentile(flipped, 2.5)),
                      "high": float(np.percentile(flipped, 97.5)), "share_above": float((flipped >= real).mean())}
    return out


def main():
    charts = {}

    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1927-12-30", end_date="2025-12-31",
                      benchmark_ticker=None, enforce_source="YahooFinance")
    close = closes(toolkit, "^GSPC")

    # month-end closes
    month_end = close.groupby(close.index.asfreq("M")).last()
    month_end.index = month_end.index.to_timestamp(how="end").to_period("D")
    peters = month_end.loc["1949-12":"1988-06"]

    monthly_methods = {"Classic": ("rescaled_range", False), "Corrected": ("rescaled_range", True),
                       "Generalized": ("generalized", True), "Detrended": ("detrended_fluctuation", True)}
    peters_result = compare(peters, 1000, monthly_methods)
    monthly_result = compare(month_end, 1000, monthly_methods)

    toolkit_peters = Toolkit(["^GSPC"], api_key=KEY, start_date="1949-12-30", end_date="1988-06-30",
                             benchmark_ticker=None, enforce_source="YahooFinance")
    lo_peters = toolkit_peters.econometrics.get_long_memory_test(method="modified_rescaled_range", period="monthly")
    lo_monthly = toolkit.econometrics.get_long_memory_test(method="modified_rescaled_range", period="monthly")

    labels = ["Classic, 1950 to 1988", "Corrected, 1950 to 1988", "Classic, 1928 to 2025", "Corrected, 1928 to 2025"]
    real = [peters_result["Classic"]["real"], peters_result["Corrected"]["real"], monthly_result["Classic"]["real"], monthly_result["Corrected"]["real"]]
    flip = [peters_result["Classic"]["flip"], peters_result["Corrected"]["flip"], monthly_result["Classic"]["flip"], monthly_result["Corrected"]["flip"]]
    charts["hst-peters"] = {
        "type": "bar",
        "title": "Hurst exponent of the S&P 500's monthly returns and of the same moves without memory",
        "subtitle": "Rescaled range analysis of month-end closes, classic and corrected; 0.5 is no memory",
        "source": SOURCE,
        "format": "ratio",
        "x": labels,
        "series": [{"name": "S&P 500", "data": [r(v) for v in real]},
                   {"name": "Same moves, random direction", "data": [r(v) for v in flip]}],
        "note": [
            f"The classic rescaled range of Hurst and Peters gives {real[0]:.2f} for the S&P 500's monthly returns from January 1950 to June 1988, the period of Peters (1989). The same monthly moves, in the same order but each given a random sign, 1,000 times, average {flip[0]:.2f}: that part of the exponent comes from the method and the short sample, not from memory.",
            f"The corrected version subtracts what independent normal returns would give (Anis and Lloyd, 1976, as modified by Peters, 1994). It gives {real[1]:.2f} for 1950 to 1988 and {real[3]:.2f} for 1928 to 2025, against {flip[1]:.2f} and {flip[3]:.2f} for the memory-free moves; only about {max(peters_result['Corrected']['share_above'], monthly_result['Corrected']['share_above']) * 1000:.0f} in 1,000 of those reached the S&P 500's value, so a little short-term persistence in the monthly returns lifts the rescaled range. The generalized Hurst exponent ({peters_result['Generalized']['real']:.2f} and {monthly_result['Generalized']['real']:.2f}) and detrended fluctuation analysis ({peters_result['Detrended']['real']:.2f} and {monthly_result['Detrended']['real']:.2f}) stay inside the range of the memory-free moves.",
            f"Lo's modified rescaled range test, which allows for correlation over a few months, finds no long memory in either period (p-values {float(lo_peters.loc['P-Value'].iloc[0]):.2f} and {float(lo_monthly.loc['P-Value'].iloc[0]):.2f}).",
        ],
    }

    # daily, 1928 to 2025
    daily_methods = {"Rescaled range (corrected)": ("rescaled_range", True), "Generalized Hurst exponent": ("generalized", True),
                     "Detrended fluctuation analysis": ("detrended_fluctuation", True)}
    daily_result = compare(close, 500, daily_methods)
    lo_daily = toolkit.econometrics.get_long_memory_test(method="modified_rescaled_range")
    d = daily_result
    charts["hst-daily"] = {
        "type": "bar",
        "title": "Hurst exponent of the S&P 500's daily returns and of the same moves without memory",
        "subtitle": "Three ways of measuring it, daily closes, 1928 to 2025; 0.5 is no memory",
        "source": SOURCE,
        "format": "ratio",
        "x": list(daily_methods),
        "series": [{"name": "S&P 500", "data": [r(v["real"]) for v in d.values()]},
                   {"name": "Same moves, random direction", "data": [r(v["flip"]) for v in d.values()]}],
        "note": [
            "The memory-free comparison keeps the S&P 500's 24,616 daily moves in their order, so calm and stormy years stay where they were, and gives each a random sign, 500 times. It has no memory of direction by construction.",
            "The range of 95% of those paths: " + "; ".join(f"{k[0].lower() + k[1:]} {v['low']:.2f} to {v['high']:.2f}" for k, v in d.items()) + ". The S&P 500 lies inside each range; " + ", ".join(f"{v['share_above']:.0%}" for v in d.values()) + " of the paths (in that order) had a value at least as high.",
            f"Lo's modified rescaled range test finds no long memory in the daily returns (p-value {float(lo_daily.loc['P-Value'].iloc[0]):.2f}).",
        ],
    }

    # direction against size, with the local Whittle estimator, each market on its own trading days
    rows = {}
    returns_sp = np.log(close).diff().dropna()
    returns_sp.index = returns_sp.index.to_timestamp()
    econometrics = Econometrics(data=pd.DataFrame({"RET": returns_sp, "ABS": returns_sp.abs()}), changes="none")
    lw = econometrics.get_long_memory_test(method="local_whittle")
    rows["S&P 500, 1928 to 2025"] = (lw.loc["Hurst Exponent", "RET"], lw.loc["Hurst Exponent", "ABS"], lw.loc["P-Value", "RET"], lw.loc["P-Value", "ABS"])
    for ticker, name in MARKETS.items():
        market = Toolkit([ticker], api_key=KEY, start_date="1989-12-29", end_date="2025-12-31",
                         benchmark_ticker=None, enforce_source="YahooFinance")
        prices = closes(market, ticker)
        returns = np.log(prices).diff().dropna()
        returns = returns[returns != 0]
        returns.index = returns.index.to_timestamp()
        econometrics = Econometrics(data=pd.DataFrame({"RET": returns, "ABS": returns.abs()}), changes="none")
        lw = econometrics.get_long_memory_test(method="local_whittle")
        rows[f"{name}, 1990 to 2025"] = (lw.loc["Hurst Exponent", "RET"], lw.loc["Hurst Exponent", "ABS"], lw.loc["P-Value", "RET"], lw.loc["P-Value", "ABS"])
    size = pd.DataFrame(rows, index=["Returns", "Size", "p_returns", "p_size"]).T
    charts["hst-size"] = {
        "type": "bar",
        "title": "Hurst exponent of daily returns and of the size of daily moves",
        "subtitle": "Local Whittle estimate, S&P 500 from 1928 and seven markets from 1990, to 2025; 0.5 is no memory",
        "source": SOURCE_MARKETS,
        "format": "ratio",
        "x": list(size.index),
        "series": [{"name": "Returns (direction)", "data": [r(v) for v in size["Returns"]]},
                   {"name": "Absolute returns (size)", "data": [r(v) for v in size["Size"]]}],
        "note": [
            "The local Whittle estimator (Robinson, 1995) measures the memory parameter d from the slowest swings in a series; the Hurst exponent is d + 0.5. The size of a move is the absolute daily return, its direction the return itself.",
            f"For the returns no market differs from 0.5 by more than chance (p-values from {size['p_returns'].min():.2f} to {size['p_returns'].max():.2f}). For the size of the moves every market is far above it (p-values below 0.001). Each index is read on its own trading days, with days without a change in the close left out.",
        ],
    }

    # one-year readings
    rolling = toolkit.risk.get_hurst_exponent(method="rescaled_range", rolling=252)["^GSPC"].dropna()
    year_end = rolling.groupby(rolling.index.year).last()
    year_end = year_end.loc[1929:2025]
    returns_daily = np.log(close).diff().dropna()
    paths = {}
    for year in year_end.index:
        window = returns_daily.loc[:f"{year}-12-31"].iloc[-252:].values
        mean = window.mean()
        for i in range(20):
            flipped = (window - mean) * RNG.choice([-1.0, 1.0], 252) + mean
            paths[f"Y{year}F{i}"] = np.exp(np.concatenate([[0.0], np.cumsum(flipped)]))
    index = pd.period_range("2000-01-03", periods=253, freq="D")
    flipped_years = hurst(toolkit_from(pd.DataFrame(paths, index=index)), "rescaled_range").astype(float)
    autocorrelation = returns_daily.groupby(returns_daily.index.year).apply(lambda x: x.autocorr(1)).loc[1929:2025]

    bins = np.arange(0.25, 0.725, 0.05)
    bin_labels = [f"{a:.2f} to {a + 0.05:.2f}" for a in bins[:-1]]
    sp_share = pd.cut(year_end, bins).value_counts(sort=False).values / len(year_end)
    flip_share = pd.cut(flipped_years, bins).value_counts(sort=False).values / len(flipped_years)
    charts["hst-year"] = {
        "type": "tabs",
        "title": "Hurst exponent of the S&P 500 measured over one year",
        "subtitle": "Corrected rescaled range over the last 252 trading days, at each year end, 1929 to 2025",
        "source": SOURCE,
        "tabs": [
            {"label": "Each year", "type": "line", "format": "ratio", "x": [str(y) for y in year_end.index],
             "series": [{"name": "S&P 500", "data": [r(v) for v in year_end]},
                        {"name": "Same moves, random direction (average)", "data": [r(flipped_years.mean())] * len(year_end)}],
             "directLabels": False},
            {"label": "How often each reading came up", "type": "bar", "format": "percent", "xname": "Hurst exponent over one year",
             "x": bin_labels,
             "series": [{"name": "S&P 500, 97 years", "data": [r(v) for v in sp_share]},
                        {"name": "Same moves, random direction", "data": [r(v) for v in flip_share]}]},
        ],
        "note": [
            f"At each year end from 1929 to 2025, the exponent of the past 252 trading days. The readings ran from {year_end.min():.2f} to {year_end.max():.2f}, with an average of {year_end.mean():.2f}. The same years' moves with random signs, 20 times per year, ran from {flipped_years.min():.2f} to {flipped_years.max():.2f}, with an average of {flipped_years.mean():.2f}: in one year of data, a market without memory reads below 0.5.",
            f"{(year_end > 0.55).mean():.0%} of the S&P 500's years read above 0.55 and {(year_end < 0.45).mean():.0%} below 0.45; for the memory-free moves {(flipped_years > 0.55).mean():.0%} and {(flipped_years < 0.45).mean():.0%}.",
            f"One year's reading and the next had a correlation of {year_end.autocorr(1):.2f}. It was linked to the next year's correlation between one day's return and the next ({year_end.corr(autocorrelation.shift(-1)):.2f}), but that correlation itself predicted the next year's better ({autocorrelation.autocorr(1):.2f}).",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")

    stats = {"peters": peters_result, "monthly": monthly_result, "daily": daily_result,
             "lo": {"peters": float(lo_peters.loc["P-Value"].iloc[0]), "monthly": float(lo_monthly.loc["P-Value"].iloc[0]), "daily": float(lo_daily.loc["P-Value"].iloc[0])},
             "size": size.round(3).to_dict(), "year_end": year_end.describe().round(3).to_dict(),
             "flip_years": flipped_years.describe().round(3).to_dict(),
             "autocorr_month_lag1": float(np.log(month_end).diff().dropna().autocorr(1))}
    print(json.dumps(stats, indent=1, default=float))


if __name__ == "__main__":
    main()
