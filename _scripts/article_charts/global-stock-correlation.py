"""The charts of /articles/global-stock-correlation.

Writes assets/data/article-charts/global-stock-correlation.json and nothing else.

- The OECD's monthly share price indices (`Economics.get_share_prices(period="monthly")`) of the fourteen developed
  markets that have one from December 1969 to December 2025, each in its own currency, and the OECD exchange rates
  (`Economics.get_exchange_rates(period="monthly")`) for the version in dollars of the seven markets outside the euro.
- The yearly returns after inflation on shares of sixteen countries from 1870 to 2020 in the Jorda-Schularick-Taylor
  Macrohistory Database (`Economics.get_long_run_asset_returns(asset_class="equity", real=True)`).

Correlations are plain correlations of monthly (or yearly) returns, averaged over every pair of markets.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/global-stock-correlation.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Economics  # noqa: E402

SLUG = "global-stock-correlation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
OECD = "OECD, share price indices (monthly averages of daily values), data to 31 December 2025"
JST = "Jordà, Schularick and Taylor, Macrohistory Database (R6), equity returns after inflation, data to 2020"
MARKETS = [
    "Australia", "Austria", "Canada", "Finland", "France", "Germany", "Ireland", "Italy",
    "Japan", "Netherlands", "Sweden", "Switzerland", "United Kingdom", "United States",
]
EURO = ["Austria", "Finland", "France", "Germany", "Ireland", "Italy", "Netherlands"]
OUTSIDE_EURO = [m for m in MARKETS if m not in EURO]
DECADES = [("1970", "1979"), ("1980", "1989"), ("1990", "1999"), ("2000", "2009"), ("2010", "2019"), ("2016", "2025")]
CRASH_MONTHS = ["1987-10", "1987-11"] + [str(m) for m in pd.period_range("2008-09", "2009-03", freq="M")] + ["2020-02", "2020-03", "2020-04"]


def r4(values):
    return [None if pd.isna(v) else round(float(v), 4) for v in values]


def average_correlation(returns, min_periods=None):
    matrix = returns.corr(min_periods=min_periods or 1).to_numpy()
    return float(np.nanmean(matrix[np.triu_indices(matrix.shape[0], 1)]))


def pair_average(returns, group_a, group_b):
    matrix = returns.corr()
    if group_a is group_b:
        values = [matrix.loc[a, b] for i, a in enumerate(group_a) for b in group_a[i + 1 :]]
    else:
        values = [matrix.loc[a, b] for a in group_a for b in group_b]
    return float(np.mean(values))


def label(start, end):
    return f"{start}s" if end[-1] == "9" and start[-1] == "0" else f"{start} to {end}"


def main():
    economics = Economics(start_date="1959-01-01", end_date="2025-12-31")
    prices = economics.get_share_prices(period="monthly")[MARKETS].astype(float)
    prices.index = prices.index.astype(str)
    returns_all = prices.pct_change(fill_method=None)
    returns = returns_all.loc["1970-01":"2025-12"]
    facts, charts = {}, {}

    # 1. Each market against the United States, in the 1970s and in the ten years to 2025
    first, last = returns.loc["1970":"1979"].corr()["United States"], returns.loc["2016":"2025"].corr()["United States"]
    others = [m for m in MARKETS if m != "United States"]
    order = sorted(others, key=lambda m: first[m])
    facts["us_1970s"], facts["us_2016_2025"] = first[others].mean(), last[others].mean()
    facts["us_1970s_range"] = (first[others].min(), first[others].idxmin(), first[others].max(), first[others].idxmax())
    facts["us_2016_2025_min"] = (last[others].min(), last[others].idxmin())
    sixties = [m for m in MARKETS if prices[m].loc["1959-12":"1969-12"].notna().all()]
    facts["sixties"] = (len(sixties), average_correlation(returns_all.loc["1960":"1969", sixties]))
    charts["gsc-us"] = {
        "type": "bar",
        "title": "Correlation of each stock market with the US market",
        "subtitle": "Correlation of monthly price returns in each market's own currency, 1970 to 1979 and 2016 to 2025",
        "source": OECD,
        "note": [
            "A correlation of 1 means two markets moved in step every month and 0 that they moved independently.",
            "The indices are the OECD's broad share price indices, the average of the daily values in each month, without dividends.",
        ],
        "x": order,
        "series": [
            {"name": "1970 to 1979", "data": r4(first[order])},
            {"name": "2016 to 2025", "data": r4(last[order])},
        ],
        "format": "ratio",
    }

    # 2. The average correlation of all 91 pairs over the 60 months to each month
    rolling = pd.Series({returns.index[i]: average_correlation(returns.iloc[i - 59 : i + 1]) for i in range(59, len(returns))})
    facts["rolling"] = {k: rolling[k] for k in ["1974-12", "1979-12", "1984-12", "1989-12", "1994-12", "1999-12", "2004-12", "2009-12", "2014-12", "2019-12", "2025-12"]}
    facts["rolling_max"], facts["rolling_min"] = (rolling.idxmax(), rolling.max()), (rolling.idxmin(), rolling.min())
    facts["decades"] = {label(a, b): average_correlation(returns.loc[a:b]) for a, b in DECADES}
    charts["gsc-rolling"] = {
        "type": "line",
        "title": "Average correlation of fourteen developed stock markets",
        "subtitle": "Correlation of monthly price returns over the 60 months to each month, averaged over the 91 pairs, December 1974 to December 2025",
        "source": OECD,
        "note": [
            "The fourteen markets are Australia, Austria, Canada, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Sweden, Switzerland, the United Kingdom and the United States, each in its own currency.",
            "Each point looks back five years, so a crash stays in the number for five years after it and drops out at once when it leaves the window, which explains the step down in 2025.",
        ],
        "x": list(rolling.index),
        "series": [{"name": "Average correlation", "data": r4(rolling.values)}],
        "format": "ratio",
        "markers": [
            {"x": "1987-10", "label": "1987 crash"},
            {"x": "1999-01", "label": "Euro"},
            {"x": "2008-09", "label": "Lehman"},
            {"x": "2020-03", "label": "Pandemic"},
        ],
    }

    # 3. What spreading over the fourteen took off the swings of the average market, per decade
    removed, single, mix = [], [], []
    for a, b in DECADES:
        block = returns.loc[a:b]
        equal = block.mean(axis=1)
        single.append(block.std().mean() * np.sqrt(12))
        mix.append(equal.std() * np.sqrt(12))
        removed.append(1 - mix[-1] / single[-1])
    facts["removed"] = dict(zip([label(a, b) for a, b in DECADES], removed))
    facts["volatility"] = dict(zip([label(a, b) for a, b in DECADES], zip(single, mix)))
    charts["gsc-benefit"] = {
        "type": "tabs",
        "title": "What a spread over fourteen stock markets took off the swings",
        "subtitle": "Monthly price returns in each market's own currency, equal amounts in each market rebalanced every month, per decade from 1970 to 2025",
        "source": OECD,
        "note": [
            "Volatility is the standard deviation of the monthly returns, times the square root of 12. The share taken off compares the mix of fourteen with the average volatility of the fourteen markets on their own.",
            "The last bar covers the ten years from 2016 to 2025, so it overlaps the 2010s.",
        ],
        "tabs": [
            {"label": "Share of the swings taken off", "type": "bar", "x": [label(a, b) for a, b in DECADES], "series": [{"name": "Volatility taken off by the mix", "data": r4(removed)}], "format": "percent"},
            {"label": "Volatility", "type": "bar", "x": [label(a, b) for a, b in DECADES], "series": [{"name": "Average single market", "data": r4(single)}, {"name": "Mix of fourteen", "data": r4(mix)}], "format": "percent"},
        ],
    }

    # 4. A century and a half of yearly returns
    long_run = Economics(start_date="1870-01-01", end_date="2020-12-31")
    equity = long_run.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    equity.index = equity.index.astype(str)
    twenty = pd.Series({str(year): average_correlation(equity.loc[str(year - 19) : str(year)], min_periods=15) for year in range(1889, 2021)})
    facts["twenty"] = twenty.iloc[::10].to_dict()
    facts["twenty_before_1990_max"] = (twenty.loc[:"1989"].idxmax(), twenty.loc[:"1989"].max())
    facts["twenty_2020"] = twenty.loc["2020"]
    facts["eras"] = {f"{a}-{b}": average_correlation(equity.loc[a:b], min_periods=15) for a, b in [("1870", "1913"), ("1914", "1945"), ("1946", "1972"), ("1973", "1989"), ("1990", "2020")]}
    charts["gsc-long"] = {
        "type": "line",
        "title": "Average correlation of sixteen stock markets",
        "subtitle": "Correlation of yearly returns after inflation over the 20 years to each year, averaged over every pair with at least 15 years of data, 1889 to 2020",
        "source": JST,
        "note": [
            "The sixteen countries are Australia, Belgium, Denmark, Finland, France, Germany, Italy, Japan, the Netherlands, Norway, Portugal, Spain, Sweden, Switzerland, the United Kingdom and the United States. Some start later than 1870, and years of war and market closures are missing for some.",
            "Returns include dividends and are after each country's own inflation. The database is published under a non-commercial licence (CC BY-NC-SA 4.0).",
        ],
        "x": list(twenty.index),
        "series": [{"name": "Average correlation", "data": r4(twenty.values)}],
        "format": "ratio",
        "markers": [{"x": "1914", "label": "First World War"}, {"x": "1999", "label": "Euro"}],
    }

    # 5. Sensitivity: the 1970s and 1980s against 2000 to 2025, measured six ways
    early, late = returns.loc["1970":"1989"], returns.loc["2000":"2025"]
    size = returns.abs().mean(axis=1)

    def calm(block):
        months = size.loc[block.index]
        return block[months < months.median()]

    fx = economics.get_exchange_rates(period="monthly").astype(float)
    fx.index = fx.index.astype(str)
    fx["United States"] = 1.0
    in_dollars = ((1 + returns_all[OUTSIDE_EURO]) * fx[OUTSIDE_EURO].shift(1) / fx[OUTSIDE_EURO] - 1).loc["1970":"2025"]
    december = prices.loc[[f"{y}-12" for y in range(1969, 2026)]]
    yearly = december.pct_change(fill_method=None).dropna()
    yearly.index = yearly.index.str[:4]
    checks = {
        "All months": (average_correlation(early), average_correlation(late)),
        "Without the crash months": (average_correlation(early.drop([m for m in CRASH_MONTHS if m in early.index])), average_correlation(late.drop([m for m in CRASH_MONTHS if m in late.index]))),
        "Calmest half of months": (average_correlation(calm(early)), average_correlation(calm(late))),
        "In dollars, seven markets": (average_correlation(in_dollars.loc["1970":"1989"]), average_correlation(in_dollars.loc["2000":"2025"])),
        "Yearly returns": (average_correlation(yearly.loc["1970":"1989"]), average_correlation(yearly.loc["2000":"2025"])),
        "Pairs outside the euro": (pair_average(early, OUTSIDE_EURO, OUTSIDE_EURO), pair_average(late, OUTSIDE_EURO, OUTSIDE_EURO)),
        "Pairs inside the euro": (pair_average(early, EURO, EURO), pair_average(late, EURO, EURO)),
    }
    facts["checks"] = checks
    charts["gsc-checks"] = {
        "type": "bar",
        "title": "Average correlation of developed stock markets, by measure",
        "subtitle": "Average correlation over all pairs of markets, 1970 to 1989 against 2000 to 2025",
        "source": OECD + "; OECD exchange rates for the returns in dollars",
        "note": [
            "Crash months: October and November 1987, September 2008 to March 2009 and February to April 2020. The calmest half are the months in which the fourteen markets moved least on average, chosen within each period.",
            "In dollars covers the seven markets with their own currency over the whole period (Australia, Canada, Japan, Sweden, Switzerland, the United Kingdom and the United States). Yearly returns run from December to December. Inside the euro are the seven euro members among the fourteen, also before 1999.",
        ],
        "x": list(checks),
        "series": [
            {"name": "1970 to 1989", "data": r4([v[0] for v in checks.values()])},
            {"name": "2000 to 2025", "data": r4([v[1] for v in checks.values()])},
        ],
        "format": "ratio",
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)


if __name__ == "__main__":
    main()
