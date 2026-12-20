"""The charts of /articles/rule-of-72-compounding.

Writes assets/data/article-charts/rule-of-72-compounding.json and nothing else.

- Robert Shiller's monthly US stock market data, January 1871 to December 2025
  (`Economics.get_shiller_stock_market_data()`): the real total return price, the real price and the consumer price index.
- The yearly returns after inflation on shares of sixteen countries in the Jorda-Schularick-Taylor Macrohistory
  Database, 1870 to 2020 (`Economics.get_long_run_asset_returns(asset_class="equity", real=True)`).

The wait for a doubling runs from a start month to the first month in which the series is at least twice as high.
Only start months with at least 25 years of data after them (January 1871 to December 2000) are counted, so that
slow doublings near the end of the data are not left out.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/rule-of-72-compounding.py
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

SLUG = "rule-of-72-compounding"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data (monthly), data to 31 December 2025"
JST = "Jordà, Schularick and Taylor, Macrohistory Database (R6), equity returns after inflation, data to 2020"


def r(values, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def years_to_double(series):
    values, waits = series.to_numpy(), {}
    for i, month in enumerate(series.index):
        hit = np.nonzero(values[i + 1 :] >= 2 * values[i])[0]
        waits[month] = (hit[0] + 1) / 12 if len(hit) else np.nan
    return pd.Series(waits)


def per_year(series):
    years = (len(series) - 1) / 12
    return (series.iloc[-1] / series.iloc[0]) ** (1 / years) - 1


def main():
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
    price = shiller["Real Price"] / shiller["Real Price"].iloc[0]
    prices = shiller["Consumer Price Index"]
    months = list(shiller.index)
    facts, charts = {}, {}

    # 1. A dollar of January 1871 against a steady path at the same rate, and the months of each doubling
    rate = per_year(shares)
    steady = pd.Series((1 + rate) ** (np.arange(len(shares)) / 12), index=shares.index)
    doublings = [shares.index[np.argmax(shares.to_numpy() >= 2**k)] for k in range(1, int(np.log2(shares.iloc[-1])) + 1)]
    starts = ["1871-01"] + doublings
    gaps = np.diff([int(m[:4]) + (int(m[5:]) - 1) / 12 for m in starts])
    facts.update(rate=rate, rule=72 / (100 * rate), exact=np.log(2) / np.log(1 + rate), multiple=shares.iloc[-1],
                 doublings=np.log2(shares.iloc[-1]), doubling_months=doublings, gaps=list(np.round(gaps, 1)), average_gap=gaps.mean())
    charts["r72-growth"] = {
        "type": "line",
        "log": True,
        "title": "Value of one dollar in US shares after inflation",
        "subtitle": f"Dividends reinvested, after consumer prices, January 1871 = 1, against a steady {rate:.1%} a year, January 1871 to December 2025, log scale",
        "source": SHILLER,
        "note": [
            f"The steady line grows at the return per year of the whole period, {rate:.1%}, at which the rule of 72 gives a doubling every {72 / (100 * rate):.1f} years. Shares passed a new doubling of their January 1871 value 15 times, the last in July 2024.",
            "The index is the S&P 500 from 1957, the S&P 90 from 1926 and the Cowles Commission index of New York shares before that. Prices are monthly averages of daily closes, which makes falls a little smaller than daily closes would.",
        ],
        "x": months,
        "series": [
            {"name": "US shares", "data": r(shares.values, 3)},
            {"name": f"Steady {rate:.1%} a year", "data": r(steady.values, 3)},
        ],
        "format": "number",
        "markers": [
            {"x": "1929-09", "label": "1929 crash"},
            {"x": "1973-01", "label": "1970s inflation"},
            {"x": "2000-08", "label": "Dot-com peak"},
        ],
    }

    # 2. The wait for a doubling from every start month
    wait = years_to_double(shares).loc[:"2000-12"]
    facts.update(wait_mean=wait.mean(), wait_median=wait.median(), wait_quartiles=wait.quantile([0.25, 0.75]).tolist(),
                 wait_min=(wait.idxmin(), wait.min()), wait_max=(wait.idxmax(), wait.max()),
                 wait_over_15=(wait > 15).mean(), wait_within_5=(wait <= 5).mean(),
                 wait_examples={m: wait[m] for m in ["1906-01", "1929-09", "1961-08", "1966-01", "1973-01", "1999-12", "1932-07", "1982-08"]})
    cape = shiller["CAPE"].loc[wait.index]
    known = cape.notna()
    fifths = pd.qcut(cape[known], 5, labels=False)
    by_cape = wait[known].groupby(fifths).median()
    bounds = cape[known].groupby(fifths).agg(["min", "max"])
    cape_labels = ["Cheapest fifth", "Second", "Middle", "Fourth", "Most expensive fifth"]
    facts.update(within_10=(wait <= 10).mean(), cape_median_wait=by_cape.round(1).tolist(), cape_bounds=bounds.round(1).values.tolist(),
                 cape_corr=np.corrcoef(cape[known], wait[known])[0, 1], cape_at={m: cape[m] for m in ["1929-09", "1961-08", "1999-12", "1932-07"]})
    charts["r72-wait"] = {
        "type": "tabs",
        "title": "Years for US shares to double after inflation",
        "subtitle": "Years from each start month to the first month at twice the value, dividends reinvested, start months January 1871 to December 2000",
        "source": SHILLER,
        "note": [
            f"Only start months with at least 25 years of data after them are counted, because a slow doubling that began later could not have finished by December 2025. Every one of these start months doubled, the slowest in about {wait.max():.0f} years.",
            f"The flat line is the rule of 72 at the return of the whole period, {rate:.1%} a year. Half of the start months doubled within {wait.median():.1f} years and a quarter needed more than {wait.quantile(0.75):.0f}.",
            f"Valuation is Shiller's cyclically adjusted price-to-earnings ratio (CAPE) in the start month, the price divided by ten years of earnings after inflation, available from 1881. The most expensive fifth of start months had a CAPE above {bounds.iloc[4, 0]:.1f}, the cheapest below {bounds.iloc[0, 1]:.1f}.",
        ],
        "tabs": [
            {"label": "By start month", "type": "line", "x": list(wait.index),
             "series": [{"name": "Years to double", "data": r(wait.values, 2)}, {"name": "Rule of 72", "data": [round(72 / (100 * rate), 2)] * len(wait)}],
             "format": "number",
             "markers": [{"x": "1906-01", "label": "1906"}, {"x": "1929-09", "label": "1929 crash"}, {"x": "1961-08", "label": "Early 1960s"}, {"x": "1999-12", "label": "Dot-com peak"}]},
            {"label": "By valuation at the start", "type": "bar", "x": cape_labels,
             "series": [{"name": "Median years to double", "data": r(by_cape.values, 1)}], "format": "number"},
        ],
    }

    # 3. Without dividends
    price_rate = per_year(price)
    price_wait = years_to_double(price).loc[:"1960-12"]
    with_wait = years_to_double(shares).loc[:"1960-12"]
    facts.update(price_rate=price_rate, price_rule=72 / (100 * price_rate), price_doublings=np.log2(price.iloc[-1]),
                 price_wait_median=price_wait.median(), with_wait_median_1960=with_wait.median(),
                 price_wait_max=(price_wait.idxmax(), price_wait.max()), price_wait_over_25=(price_wait > 25).mean())
    charts["r72-dividends"] = {
        "type": "tabs",
        "title": "US shares with and without dividends",
        "subtitle": "After consumer prices, January 1871 to December 2025",
        "source": SHILLER,
        "note": [
            f"With dividends reinvested, shares returned {rate:.1%} a year after inflation; on price alone {price_rate:.1%}. The rule of 72 gives a doubling every {72 / (100 * rate):.0f} and every {72 / (100 * price_rate):.0f} years.",
            "The waits on the second tab count start months from January 1871 to December 1960, so that every start has 65 years of data after it: without dividends the slowest doubling, from September 1929, took about 66 years.",
        ],
        "tabs": [
            {"label": "Value of one dollar", "type": "line", "log": True, "x": months,
             "series": [{"name": "With dividends", "data": r(shares.values, 3)}, {"name": "Price only", "data": r(price.values, 3)}],
             "format": "number"},
            {"label": "Years to double", "type": "line", "x": list(price_wait.index),
             "series": [{"name": "With dividends", "data": r(with_wait.values, 2)}, {"name": "Price only", "data": r(price_wait.values, 2)}],
             "format": "number", "markers": [{"x": "1929-09", "label": "1929 crash"}]},
        ],
    }

    # 4. The rule applied to consumer prices: years until a dollar bought half as much
    price_wait_cpi = years_to_double(prices).loc[:"2000-12"]

    def growth(start, end):
        span = (int(end[:4]) - int(start[:4])) + (int(end[5:]) - int(start[5:])) / 12
        return (prices[end] / prices[start]) ** (1 / span) - 1

    eras = {"1871 to 1940": ("1871-01", "1940-12"), "1940 to 2025": ("1940-12", "2025-12"), "1973 to 1982": ("1972-12", "1982-12"), "1983 to 2025": ("1982-12", "2025-12")}
    facts["inflation"] = {k: (growth(*v), 72 / (100 * growth(*v))) for k, v in eras.items()}
    facts["cpi_wait"] = {m: price_wait_cpi[m] for m in ["1940-12", "1965-01", "1973-01", "1982-12", "1990-01"]}
    facts["cpi_wait_medians"] = {f"{a}-{b}": price_wait_cpi.loc[a:b].median() for a, b in [("1950-01", "1964-12"), ("1965-01", "1982-12"), ("1983-01", "2000-12")]}
    facts["nominal"] = (per_year(shiller["Real Total Return Price"] * prices / prices.iloc[-1]), np.log2(prices.iloc[-1] / prices.iloc[0]))
    charts["r72-prices"] = {
        "type": "tabs",
        "title": "US consumer prices and the time they took to double",
        "subtitle": "Consumer price index, January 1871 to December 2025",
        "source": SHILLER,
        "note": [
            "Shiller's consumer price index is the Bureau of Labor Statistics index from 1913 and Warren and Pearson's price index before that.",
            "The waits count start months from January 1871 to December 2000. A gap means prices had not doubled by December 2025, as for most start months after 1990.",
        ],
        "tabs": [
            {"label": "Years for prices to double", "type": "line", "x": list(price_wait_cpi.index),
             "series": [{"name": "Years to double", "data": r(price_wait_cpi.values, 2)}], "format": "number",
             "markers": [{"x": "1914-07", "label": "First World War"}, {"x": "1973-01", "label": "1970s inflation"}]},
            {"label": "Consumer prices", "type": "line", "log": True, "x": months,
             "series": [{"name": "Consumer price index", "data": r(prices.values, 2)}], "format": "number",
             "markers": [{"x": "1940-12", "label": "1940"}, {"x": "1973-01", "label": "1970s inflation"}]},
        ],
    }

    # 5. Checks: sixteen countries, costs, and the average year in the rule
    history = Economics(start_date="1870-01-01", end_date="2020-12-31")
    equity = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    countries = {}
    for country in equity.columns:
        returns = equity[country].dropna()
        compound = (1 + returns).prod() ** (1 / len(returns)) - 1
        countries[country] = {"rate": compound, "years": np.log(2) / np.log(1 + compound), "n": len(returns)}
    countries = pd.DataFrame(countries).T.sort_values("years")
    facts["countries"] = countries.round(3).to_dict("index")
    facts["country_median"] = (countries["rate"].median(), np.log(2) / np.log(1 + countries["rate"].median()))

    fees = {}
    for fee in [0.0, 0.005, 0.01, 0.02]:
        wealth = (shares / shares.shift(1)).fillna(1).mul(1 - fee / 12).cumprod()
        g = per_year(wealth)
        fees[f"{fee:.1%} a year" if fee else "No costs"] = (g, np.log(2) / np.log(1 + g), wealth.iloc[-1])
    facts["fees"] = fees
    december = shares[shares.index.str[5:] == "12"]
    yearly = december.pct_change().dropna()
    facts["average_year"] = (yearly.mean(), 72 / (100 * yearly.mean()), (1 + yearly).prod() ** (1 / len(yearly)) - 1)

    charts["r72-checks"] = {
        "type": "tabs",
        "title": "Years for shares to double after inflation, by country and after costs",
        "subtitle": "Years per doubling at the compounded return after inflation, dividends reinvested",
        "source": JST + "; " + SHILLER,
        "note": [
            "Countries: every year with a return from 1870 to 2020, between 121 and 150 years per country. The database leaves out years in which a market was closed or a series is missing, among them the German hyperinflation of 1922 and 1923, which flatters some countries. It is used under its non-commercial licence (CC BY-NC-SA 4.0).",
            "Costs: US shares from January 1871 to December 2025 with a yearly cost taken off in twelve monthly parts.",
        ],
        "tabs": [
            {"label": "Sixteen countries, 1870 to 2020", "type": "hbar", "x": list(countries.index),
             "series": [{"name": "Years per doubling", "data": r(countries["years"].values, 1)}], "format": "number",
             "highlight": list(countries.index).index("United States")},
            {"label": "US shares after costs, 1871 to 2025", "type": "bar", "x": list(fees),
             "series": [{"name": "Years per doubling", "data": r([v[1] for v in fees.values()], 1)}], "format": "number"},
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)


if __name__ == "__main__":
    main()
