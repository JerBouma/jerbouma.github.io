"""The charts of /articles/stock-returns-mean-reversion.

Writes assets/data/article-charts/stock-returns-mean-reversion.json and nothing else. Shiller's data
and the Macrohistory Database come through the Finance Toolkit without a key; the Macrohistory
Database needs its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-returns-mean-reversion.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-returns-mean-reversion"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2024"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
RETURN = (
    "Returns are log changes in Shiller's real total return price of the S&P Composite index, which reinvests "
    "dividends and is after consumer prices, measured from every month to the same month k years later."
)
RATIO = (
    "The variance ratio divides the variance of k-year returns by k times the variance of one-year returns. "
    "A random walk gives 1; below 1, long-run returns varied less than a series of independent years would."
)
SIMULATIONS = 5000
SEED = 1988


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def variance_ratios(log_price: np.ndarray, years: list[int]) -> np.ndarray:
    """Variance of k-year log returns over k times that of one-year returns, overlapping monthly starts."""
    one_year = np.var(log_price[12:] - log_price[:-12], ddof=1)
    return np.array([np.var(log_price[12 * k:] - log_price[: -12 * k], ddof=1) / (k * one_year) for k in years])


def random_walks(log_price: np.ndarray, years: list[int], n: int, rng) -> np.ndarray:
    """Variance ratios of n random walks built from the same years of monthly returns, drawn with replacement."""
    monthly = np.diff(log_price)
    blocks = monthly[len(monthly) % 12:].reshape(-1, 12)
    out = np.empty((n, len(years)))
    for i in range(n):
        drawn = blocks[rng.integers(0, len(blocks), len(blocks))].ravel()
        out[i] = variance_ratios(np.concatenate([[0.0], np.cumsum(drawn)]), years)
    return out


def yearly_ratio(returns: pd.Series, k: int = 10) -> float:
    """Variance ratio from yearly log returns, using only k-year windows without missing years."""
    one_year = returns.dropna().var()
    return float(returns.rolling(k, min_periods=k).sum().dropna().var() / (k * one_year))


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    log_price = np.log(shiller["Real Total Return Price"].loc["1871-01":"2024-12"])
    path = log_price.to_numpy()
    facts["months"] = len(path)

    # 1. how much returns varied per year over 1 to 30 years, against a random walk
    horizons = list(range(1, 31))
    spread = {k: float(np.std(path[12 * k:] - path[: -12 * k], ddof=1) / k) for k in horizons}
    one_year = spread[1]
    walk = {k: one_year / np.sqrt(k) for k in horizons}
    frame = pd.DataFrame({"actual": spread, "walk": walk})
    frame.index = [f"{k}" for k in horizons]
    facts["spread"] = {k: [round(spread[k], 4), round(walk[k], 4), round(spread[k] / walk[k] - 1, 3)] for k in (1, 5, 10, 20, 30)}
    out["mrv-spread"] = {
        "type": "line",
        "title": "Standard deviation of US stock returns per year, by holding period",
        "subtitle": "Standard deviation of the return per year after inflation of the S&P Composite index, with dividends reinvested, over holding periods of 1 to 30 years from every month, against what a random walk with the same one-year volatility gives, January 1871 to December 2024",
        "x": list(frame.index),
        "xname": "Holding period in years",
        "series": [
            {"name": "US shares", "data": values(frame["actual"])},
            {"name": "Random walk", "data": values(frame["walk"])},
        ],
        "format": "percent",
        "min": 0,
        "note": [
            RETURN + " The return per year is the k-year log return divided by k.",
            "A random walk has independent years, so the standard deviation per year falls with the square root of the holding period: ten years give the one-year figure divided by about 3.2.",
            "Monthly starting points overlap, so 1,728 ten-year periods hold about 15 separate decades.",
        ],
        "source": SOURCE,
    }

    # 2. Fama and French: the return of the next k years on that of the past k years
    regressions = {}
    for k in range(1, 11):
        future = log_price.shift(-12 * k) - log_price
        past = log_price - log_price.shift(12 * k)
        both = pd.concat([past, future], axis=1).dropna()
        model = sm.OLS(both.iloc[:, 1], sm.add_constant(both.iloc[:, 0])).fit(cov_type="HAC", cov_kwds={"maxlags": 12 * k})
        regressions[k] = {"slope": float(model.params.iloc[1]), "t": float(model.tvalues.iloc[1]), "r2": float(model.rsquared), "months": len(both)}
    facts["regressions"] = {k: {key: round(v, 3) for key, v in r.items()} for k, r in regressions.items()}
    slopes = pd.Series({f"{k}": r["slope"] for k, r in regressions.items()})
    out["mrv-slope"] = {
        "type": "bar",
        "title": "How the return of the past years related to that of the next years, US shares",
        "subtitle": "Slope of the log return after inflation of the S&P Composite index over the next 1 to 10 years on its log return over the past 1 to 10 years, monthly starting points, January 1871 to December 2024",
        "x": list(slopes.index),
        "xname": "Years looked back and ahead",
        "series": [{"name": "Slope", "data": values(slopes, 3)}],
        "format": "ratio",
        "note": [
            "A slope of -0.36 means that a past return 10 percentage points above average went with a next return 3.6 points below average over the same number of years. A random walk gives 0.",
            f"At ten years the t-statistic is {regressions[10]['t']:.1f} and the R-squared {regressions[10]['r2']:.1%}, with Newey-West standard errors over as many lags as the period has months; at three to five years the t-statistics are between {min(regressions[k]['t'] for k in (3, 4, 5)):.1f} and {max(regressions[k]['t'] for k in (3, 4, 5)):.1f}.",
        ],
        "source": SOURCE,
    }

    # 3. before and after 1946
    split_rng = np.random.default_rng(SEED)
    periods = {"1871 to 1945": ("1871-01", "1945-12"), "1946 to 2024": ("1946-01", "2024-12")}
    split_years = list(range(1, 16))
    split = {}
    for label, (start, end) in periods.items():
        part = log_price.loc[start:end].to_numpy()
        split[label] = variance_ratios(part, split_years)
        nulls = random_walks(part, [10], 3000, split_rng)[:, 0]
        facts[f"ratio {label}"] = {"ten years": round(float(split[label][9]), 3), "random walk median": round(float(np.median(nulls)), 3),
                                   "share of random walks at or below": round(float((nulls <= split[label][9]).mean()), 3)}
    since = log_price.loc["1988-01":"2024-12"].to_numpy()
    facts["ratio 1988 to 2024, ten years"] = round(float(variance_ratios(since, [10])[0]), 3)
    out["mrv-split"] = {
        "type": "line",
        "title": "Variance ratio of US stock returns before and after 1946",
        "subtitle": "Variance of the log return after inflation of the S&P Composite index over 1 to 15 years, divided by the holding period times the variance of one-year returns, monthly starting points, January 1871 to December 1945 and January 1946 to December 2024",
        "x": [f"{k}" for k in split_years],
        "xname": "Holding period in years",
        "series": [
            {"name": "1871 to 1945", "data": values(split["1871 to 1945"], 3)},
            {"name": "1946 to 2024", "data": values(split["1946 to 2024"], 3)},
            {"name": "Random walk", "data": [1] * len(split_years), "reference": True},
        ],
        "format": "ratio",
        "min": 0,
        "note": [
            RATIO,
            "Each period is measured on its own returns only, so a ten-year return starting in 1940 is not in either line.",
        ],
        "source": SOURCE,
    }

    # 4. sixteen markets in the Macrohistory Database
    equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    equity.index = [int(str(year)[:4]) for year in equity.index]
    log_returns = np.log1p(equity)
    markets = pd.DataFrame({
        country: {
            "1870 to 1945": yearly_ratio(log_returns[country].loc[:1945]),
            "1946 to 2020": yearly_ratio(log_returns[country].loc[1946:2020]),
            "full": yearly_ratio(log_returns[country]),
            "first year": int(log_returns[country].first_valid_index()),
        }
        for country in log_returns.columns
    }).T.sort_values("1946 to 2020")
    facts["markets"] = markets.round(3).to_dict(orient="index")
    facts["markets below 1"] = {column: int((markets[column] < 1).sum()) for column in ("1870 to 1945", "1946 to 2020", "full")}
    facts["markets median"] = {column: round(float(markets[column].median()), 3) for column in ("1870 to 1945", "1946 to 2020", "full")}
    facts["markets below US after 1946"] = int((markets["1946 to 2020"] < markets.loc["United States", "1946 to 2020"]).sum())
    def ranked(column: str) -> dict:
        ordered = markets[column].sort_values()
        return {"type": "hbar", "label": column, "title": f"Ten-year variance ratio, {column}", "x": list(ordered.index),
                "series": [{"name": column, "data": values(ordered, 2)}], "format": "ratio",
                "highlight": list(ordered.index).index("United States")}

    out["mrv-markets"] = {
        "type": "tabs",
        "title": "Ten-year variance ratio of stock returns in 16 markets",
        "subtitle": "Variance of ten-year log returns after inflation of equity with dividends, divided by ten times the variance of yearly returns, local currency, 1946 to 2020 and 1870 to 1945",
        "note": [
            RATIO + " Here the returns are calendar years and the ten-year windows overlap by year.",
            "Series start between 1870 and 1900 (Switzerland, Spain and the Netherlands in 1900, Finland in 1896, Japan in 1886); Japan misses 1946 and 1947, and windows with a missing year are left out. A random walk of 75 years gives a ratio of about 0.8 on average, because the mean is estimated from the same years.",
        ],
        "source": SOURCE_JST,
        "tabs": [ranked("1946 to 2020"), ranked("1870 to 1945")],
    }

    # 5. what random walks of the same 154 years show
    null_years = list(range(1, 31))
    rng = np.random.default_rng(SEED)
    actual = variance_ratios(path, null_years)
    nulls = random_walks(path, null_years, SIMULATIONS, rng)
    median = np.median(nulls, axis=0)
    facts["ratio full"] = {k: [round(float(actual[k - 1]), 3), round(float(median[k - 1]), 3), round(float((nulls[:, k - 1] <= actual[k - 1]).mean()), 3)] for k in (2, 3, 5, 10, 15, 20, 30)}
    bins = np.arange(0.2, 1.81, 0.1)
    counts, _ = np.histogram(np.clip(nulls[:, 9], bins[0], bins[-1] - 1e-9), bins=bins)
    labels = [f"{a:.1f} to {a + 0.1:.1f}" for a in bins[:-2]] + [f"{bins[-2]:.1f} or more"]
    facts["histogram ten years"] = dict(zip(labels, counts.tolist()))
    actual_bin = int(np.digitize(actual[9], bins) - 1)

    # the ten-year slope of Fama and French in the same kind of random walks
    monthly = np.diff(path)
    blocks = monthly[len(monthly) % 12:].reshape(-1, 12)

    def ten_year_slope(log_path: np.ndarray) -> float:
        n = 120
        past = log_path[n:-n] - log_path[: -2 * n]
        future = log_path[2 * n:] - log_path[n:-n]
        return float(np.polyfit(past, future, 1)[0])

    slopes_null = np.array([
        ten_year_slope(np.concatenate([[0.0], np.cumsum(blocks[rng.integers(0, len(blocks), len(blocks))].ravel())]))
        for _ in range(2000)
    ])
    facts["ten-year slope in random walks"] = {"actual": round(ten_year_slope(path), 3), "median": round(float(np.median(slopes_null)), 3),
                                              "share at or below": round(float((slopes_null <= ten_year_slope(path)).mean()), 3)}
    out["mrv-null"] = {
        "type": "tabs",
        "title": "US variance ratio against random walks of the same length",
        "subtitle": f"Variance ratio of the log return after inflation of the S&P Composite index over 1 to 30 years, January 1871 to December 2024, against the median of {SIMULATIONS:,} random walks built from the same calendar years of monthly returns in random order",
        "note": [
            RATIO,
            "Each random walk draws 153 calendar years of monthly returns from 1872 to 2024 with replacement, so it has the same volatility and the same pattern within a year but no link between years. Its median falls below 1 at long holding periods because the mean is estimated from the same short sample.",
            f"At ten years {(nulls[:, 9] <= actual[9]).mean():.1%} of the random walks gave a ratio at or below the {actual[9]:.2f} of US shares.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "By holding period", "title": "Variance ratio by holding period",
             "x": [f"{k}" for k in null_years], "xname": "Holding period in years",
             "series": [{"name": "US shares", "data": values(actual, 3)}, {"name": "Median random walk", "data": values(median, 3)}],
             "format": "ratio", "min": 0},
            {"type": "bar", "label": "Ten years, random walks", "title": f"Ten-year variance ratio of {SIMULATIONS:,} random walks",
             "x": labels, "xname": "Ten-year variance ratio",
             "series": [{"name": "Random walks", "data": counts.tolist()}], "format": "count", "highlight": actual_bin},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
