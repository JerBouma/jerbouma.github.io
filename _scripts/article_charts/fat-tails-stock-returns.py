"""The charts of /articles/fat-tails-stock-returns.

Writes assets/data/article-charts/fat-tails-stock-returns.json and nothing else. Index prices come from Yahoo
Finance through the Finance Toolkit (FMP key from the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fat-tails-stock-returns.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.risk.volatility.garch_model import get_garch, get_garch_weights
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "fat-tails-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_MARKETS = (
    "S&P Dow Jones Indices, FTSE Russell, Deutsche Börse, Euronext, Nikkei, Hang Seng Indexes, TMX, B3, Korea "
    "Exchange and BSE (daily closing prices of their main index) via Yahoo Finance, data to 31 December 2025"
)
MARKETS = {
    "^GSPC": "S&P 500",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^AXJO": "S&P/ASX 200",
    "^GSPTSE": "S&P/TSX Composite",
    "^BVSP": "Bovespa",
    "^KS11": "KOSPI",
    "^BSESN": "BSE Sensex",
}
WINDOW = 250


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def significant(series, digits: int = 3) -> list:
    return [None if pd.isna(v) or np.isinf(v) else float(f"{float(v):.{digits}g}") for v in series]


def daily_returns(ticker: str) -> pd.Series:
    """Daily price returns of one index, fetched on its own so no other market's holidays are filled in."""
    toolkit = Toolkit(
        [ticker], api_key=KEY, start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None
    )
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    close.index = close.index.to_timestamp()
    return close.pct_change().dropna()


def past_year_scaled(returns: pd.Series) -> pd.Series:
    """Each day's return in standard deviations of the 250 trading days before it."""
    return (returns / returns.rolling(WINDOW).std().shift(1)).dropna()


def hill(losses: np.ndarray, k: int) -> float:
    x = np.sort(losses[losses > 0])[::-1]
    return 1 / np.mean(np.log(x[:k]) - np.log(x[k]))


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    sp500 = daily_returns("^GSPC").loc["1928-01-01":"2025-12-31"]
    n = len(sp500)
    facts["days"] = n
    mean, sd = sp500.mean(), sp500.std()
    facts["sd"], facts["annualised sd"] = float(sd), float(sd * np.sqrt(252))
    z = (sp500 - mean) / sd

    # 1. days beyond k standard deviations against a normal and a fitted Student t
    df, loc, scale = stats.t.fit(sp500)
    facts["student t degrees of freedom"] = float(df)
    levels = list(range(2, 11))
    actual = pd.Series({k: int((z.abs() > k).sum()) for k in levels})
    normal = pd.Series({k: n * 2 * stats.norm.sf(k) for k in levels})
    student = pd.Series({k: n * stats.t.sf(mean + k * sd, df, loc, scale) + n * stats.t.cdf(mean - k * sd, df, loc, scale) for k in levels})
    facts["beyond k"] = pd.DataFrame({"actual": actual, "falls": [int((z < -k).sum()) for k in levels], "normal": normal, "student t": student,
                                      "normal years between": [1 / (2 * stats.norm.sf(k)) / 252 for k in levels]}).to_dict(orient="index")
    facts["largest"] = {str(d.date()): [round(float(sp500[d]), 4), round(float(z[d]), 1)] for d in list(z.nsmallest(3).index) + list(z.nlargest(3).index)}
    facts["within half a sd"] = [float((z.abs() < 0.5).mean()), float(2 * stats.norm.cdf(0.5) - 1)]
    facts["excess kurtosis"] = float(stats.kurtosis(sp500))
    facts["excess kurtosis without 19 October 1987"] = float(stats.kurtosis(sp500.drop(pd.Timestamp("1987-10-19"))))
    facts["skewness"] = float(stats.skew(sp500))
    out["fat-tails"] = {
        "type": "line",
        "title": "Days with a move beyond a number of standard deviations, S&P 500 against two distributions",
        "subtitle": f"Number of trading days with a rise or fall of more than 2 to 10 standard deviations from the mean, S&P 500 price index, and the number a normal and a fitted Student t distribution expect over the same {n:,} days, January 1928 to December 2025, log scale",
        "x": [f"{k}" for k in levels],
        "xname": "Standard deviations from the mean",
        "series": [
            {"name": "S&P 500", "data": [int(v) for v in actual]},
            {"name": "Normal distribution", "data": significant(normal)},
            {"name": "Student t", "data": significant(student)},
        ],
        "format": "decimal",
        "log": True,
        "max": 10000,
        "note": [
            f"One standard deviation is that of all daily returns from 1928 to 2025, {sd:.2%} a day ({sd * np.sqrt(252):.1%} a year).",
            f"The Student t distribution is fitted to the same returns by maximum likelihood, with {df:.1f} degrees of freedom.",
        ],
        "source": SOURCE_SP,
    }

    # 2. five-sigma days per decade, against the whole period's volatility and against the past year's
    scaled = past_year_scaled(sp500)
    facts["past year scaled"] = {
        "days": len(scaled),
        "beyond": {k: int((scaled.abs() > k).sum()) for k in (3, 4, 5, 6)},
        "normal": {k: len(scaled) * 2 * stats.norm.sf(k) for k in (3, 4, 5, 6)},
        "largest": {str(d.date()): round(float(scaled[d]), 1) for d in scaled.abs().nlargest(5).index},
        "excess kurtosis": float(stats.kurtosis(scaled)),
    }
    omega, alpha, beta = get_garch_weights(sp500.to_numpy())
    variance = get_garch(sp500.to_numpy(), weights=[omega, alpha, beta])
    garch_scaled = pd.Series(sp500.to_numpy() / np.sqrt(variance), index=sp500.index)
    facts["garch scaled"] = {"beyond 4": int((garch_scaled.abs() > 4).sum()), "beyond 5": int((garch_scaled.abs() > 5).sum()),
                             "excess kurtosis": float(stats.kurtosis(garch_scaled)),
                             "largest": {str(d.date()): round(float(garch_scaled[d]), 1) for d in garch_scaled.abs().nlargest(3).index}}

    def period(year: int) -> str:
        return "1928 to 1929" if year < 1930 else "2020 to 2025" if year >= 2020 else f"{year // 10 * 10}s"

    labels = ["1928 to 1929"] + [f"{d}s" for d in range(1930, 2020, 10)] + ["2020 to 2025"]
    whole = (z.abs() > 5).groupby(z.index.year.map(period)).sum().reindex(labels)
    own = (scaled.abs() > 5).groupby(scaled.index.year.map(period)).sum().reindex(labels)
    facts["five sigma per decade"] = pd.DataFrame({"whole": whole, "past year": own}).to_dict(orient="index")
    for start, end in (("1928", "1962"), ("1963", "2025")):
        part = scaled.loc[start:end]
        facts[f"past year scaled {start} to {end}"] = {"days": len(part), "beyond 5": int((part.abs() > 5).sum()),
                                                       "per 10,000 days": float((part.abs() > 5).mean() * 10000)}
    out["fat-decades"] = {
        "type": "bar",
        "title": "Days with a move beyond five standard deviations per decade, S&P 500",
        "subtitle": "Number of trading days with a rise or fall of more than five standard deviations, measured against the volatility of 1928 to 2025 and against the volatility of the past 250 trading days, S&P 500 price index, January 1928 to December 2025",
        "x": labels,
        "series": [
            {"name": "Against 1928 to 2025", "data": [int(v) for v in whole]},
            {"name": "Against the past year", "data": [int(v) for v in own]},
        ],
        "format": "count",
        "note": [
            "Against the past year, each day's return is divided by the standard deviation of the 250 trading days before it, so the count starts in December 1928.",
            f"A normal distribution expects {len(scaled) * 2 * stats.norm.sf(5):.3f} such days in the whole period, about one in every 7,000 years of trading.",
        ],
        "source": SOURCE_SP,
    }

    # 3. Hill tail index against the number of largest days used
    ks = list(range(50, 1001, 10))
    left = [hill(-sp500.to_numpy(), k) for k in ks]
    right = [hill(sp500.to_numpy(), k) for k in ks]
    facts["hill"] = {k: [round(left[ks.index(k)], 2), round(right[ks.index(k)], 2)] for k in (100, 250, 500, 1000)}
    facts["hill range 100 to 1000"] = {"left": [min(left[5:]), max(left[5:])], "right": [min(right[5:]), max(right[5:])]}
    log_returns = np.log1p(sp500)
    horizon = {}
    for label, freq in (("daily", None), ("weekly", "W"), ("monthly", "ME"), ("quarterly", "QE"), ("yearly", "YE")):
        x = sp500 if freq is None else np.expm1(log_returns.resample(freq).sum())
        zz = (x - x.mean()) / x.std()
        horizon[label] = {"observations": len(x), "beyond 3": int((zz.abs() > 3).sum()), "share beyond 3": float((zz.abs() > 3).mean()),
                          "excess kurtosis": float(stats.kurtosis(x))}
    facts["by horizon"] = horizon
    facts["normal share beyond 3"] = float(2 * stats.norm.sf(3))
    out["fat-hill"] = {
        "type": "line",
        "title": "Tail index of the S&P 500's daily returns",
        "subtitle": "Hill estimate of the tail index of daily falls and rises, against the number of largest days used, S&P 500 price index, January 1928 to December 2025; below 2 the variance would be infinite",
        "x": [str(k) for k in ks],
        "xname": "Number of largest days used",
        "series": [
            {"name": "Falls", "data": values(left, 2)},
            {"name": "Rises", "data": values(right, 2)},
            {"name": "Limit of a stable distribution", "data": [2] * len(ks), "reference": True},
        ],
        "format": "ratio",
        "min": 0,
        "note": [
            "The Hill estimator reads the tail index from the k largest falls (or rises): one over the average log ratio of each to the next largest one. The smaller the index, the heavier the tail; a normal distribution has none.",
            "Mandelbrot's stable distributions have a tail index between 0 and 2 and an infinite variance; his estimate for cotton prices was about 1.7.",
        ],
        "source": SOURCE_SP,
    }

    # 4. Value at Risk with the data of the time: how often each method was breached against how often it should be
    sd_past = sp500.rolling(WINDOW).std().shift(1)
    ok = sd_past.notna()
    rows = {}
    for confidence in (0.95, 0.99, 0.995, 0.999):
        a = 1 - confidence
        normal_var = stats.norm.ppf(a) * sd_past
        student_var = stats.t.ppf(a, 4) * np.sqrt(2 / 4) * sd_past
        history_var = sp500.rolling(WINDOW).quantile(a).shift(1)
        rows[f"{confidence:.1%}".replace(".0%", "%")] = {
            "Normal": (sp500[ok] < normal_var[ok]).mean() / a,
            "Student t": (sp500[ok] < student_var[ok]).mean() / a,
            "Past year": (sp500[ok] < history_var[ok]).mean() / a,
            "normal breach rate": (sp500[ok] < normal_var[ok]).mean(),
            "normal breaches": int((sp500[ok] < normal_var[ok]).sum()),
            "expected breaches": ok.sum() * a,
        }
    var_table = pd.DataFrame(rows).T
    facts["var"] = var_table.to_dict(orient="index")
    facts["var days"] = int(ok.sum())
    normal99 = stats.norm.ppf(0.01) * sd_past
    breach = (sp500 < normal99) & ok
    facts["normal 99% breach: average loss over VaR"] = float((sp500[breach] / normal99[breach]).mean())
    facts["normal 99% breaches per decade"] = breach.groupby(breach.index.year.map(period)).sum().reindex(labels).to_dict()
    out["fat-var"] = {
        "type": "bar",
        "title": "Breaches of a one-day Value at Risk against the expected number, S&P 500",
        "subtitle": f"Days with a loss beyond the one-day Value at Risk at four confidence levels, as a multiple of the number expected (1x is right), each set from the past 250 trading days, S&P 500 price index, December 1928 to December 2025 ({int(ok.sum()):,} days)",
        "x": list(var_table.index),
        "xname": "Confidence level",
        "series": [
            {"name": "Normal", "data": values(var_table["Normal"], 2)},
            {"name": "Student t", "data": values(var_table["Student t"], 2)},
            {"name": "Past year", "data": values(var_table["Past year"], 2)},
        ],
        "format": "multiple",
        "note": [
            "The normal and Student t Value at Risk use a mean of zero and the standard deviation of the past 250 trading days; the Student t has four degrees of freedom and is scaled to that same standard deviation. The past-year Value at Risk is the quantile of the past 250 returns.",
            "At 99.9% the past 250 returns hold no observation beyond the quantile, so the historical figure is read between the two worst days of the year.",
            "With the past year's mean added and a window of 252 days, the normal Value at Risk at 99% was breached on 517 days instead of 495, 2.1 times the expected number.",
        ],
        "source": SOURCE_SP,
    }

    # 5. eleven markets, 2000 to 2025
    by_market = {}
    for ticker, name in MARKETS.items():
        returns = sp500 if ticker == "^GSPC" else daily_returns(ticker)
        returns = returns.loc["1999-01-01":"2025-12-31"]
        scaled_market = past_year_scaled(returns).loc["2000-01-01":]
        inside = returns.loc["2000-01-01":]
        by_market[name] = {
            "days": len(scaled_market),
            "beyond 5": int((scaled_market.abs() > 5).sum()),
            "beyond 4": int((scaled_market.abs() > 4).sum()),
            "normal beyond 5": len(scaled_market) * 2 * stats.norm.sf(5),
            "excess kurtosis": float(stats.kurtosis(inside)),
        }
    markets = pd.DataFrame(by_market).T.sort_values("beyond 5", ascending=False)
    facts["markets"] = markets.to_dict(orient="index")
    kurt = markets["excess kurtosis"].sort_values(ascending=False)
    out["fat-markets"] = {
        "type": "tabs",
        "title": "Fat tails in 11 stock markets",
        "subtitle": "Daily returns of the main index of 11 stock markets, January 2000 to December 2025",
        "note": [
            "A five-sigma day is a rise or fall of more than five standard deviations of the 250 trading days before it. Over about 6,500 trading days a normal distribution expects 0.004 of them per market.",
            "Excess kurtosis is 0 for a normal distribution.",
        ],
        "source": SOURCE_MARKETS,
        "tabs": [
            {"type": "hbar", "label": "Five-sigma days", "title": "Days beyond five standard deviations of the past year",
             "x": list(markets.index), "series": [{"name": "Days", "data": [int(v) for v in markets["beyond 5"]]}], "format": "count",
             "highlight": list(markets.index).index("S&P 500")},
            {"type": "hbar", "label": "Excess kurtosis", "title": "Excess kurtosis of daily returns",
             "x": list(kurt.index), "series": [{"name": "Excess kurtosis", "data": values(kurt, 1)}], "format": "number",
             "highlight": list(kurt.index).index("S&P 500")},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
