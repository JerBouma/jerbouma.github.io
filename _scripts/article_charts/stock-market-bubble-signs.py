"""The charts of /articles/stock-market-bubble-signs.

Writes assets/data/article-charts/stock-market-bubble-signs.json and nothing else.

A rebuild of the test in Greenwood, Shleifer and You (2019), "Bubbles for Fama", on the 49 value-weighted
industry portfolios of Ken French's data library, July 1926 to December 2025
(`Toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly")`), with the
market return (Mkt-RF plus RF) from `Toolkit.performance.get_factor_returns(period="monthly")`.

- A run-up: the industry's return over the past 24 months is above 100%, both in itself and minus the market's
  return over the same 24 months, and above 50% over the past 60 months where 60 months of data exist (as in the
  paper, so that a recovery from a deep fall is not counted). The episode is dated at the first month the
  conditions hold; the same industry can start a new episode 24 months later at the earliest.
- A crash: a fall of 40% or more from a peak at any point in the 24 months after that month (the paper's definition).
- The baseline: the same crash test for every industry in every month.
- The whole US market: Robert Shiller's monthly data from 1881 (`Economics.get_shiller_stock_market_data()`), the
  real total return price and CAPE, with the same 40% fall within 24 months.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-bubble-signs.py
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

from financetoolkit import Economics, Toolkit  # noqa: E402

SLUG = "stock-market-bubble-signs"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
FRENCH = "Kenneth R. French Data Library, 49 industry portfolios (value-weighted) and Fama-French factors; data to 31 December 2025"
SHILLER = "Robert J. Shiller, US stock market data (S&P Composite); data to 31 December 2025"
HORIZON = 24


def forward_drawdown(level):
    """The deepest fall from a running peak in the 24 months after each month (NaN without 24 months)."""
    values = level.to_numpy(dtype=float)
    result = np.full(len(values), np.nan)
    for i in range(len(values) - HORIZON):
        window = values[i : i + HORIZON + 1]
        if np.isnan(window).any():
            continue
        result[i] = (window / np.maximum.accumulate(window) - 1).min()
    return pd.Series(result, index=level.index)


def load_industries():
    toolkit = Toolkit(["SPY"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly").astype(float)
    factors = toolkit.performance.get_factor_returns(period="monthly").astype(float)
    market = factors["Mkt-RF"] + factors["RF"]
    return industries, market


def episodes(industries, market):
    level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
    market_level = (1 + market).cumprod()
    two_years = level / level.shift(24) - 1
    five_years = level / level.shift(60) - 1
    first_year = level.shift(12) / level.shift(24) - 1
    market_two_years = market_level / market_level.shift(24) - 1
    net = two_years.sub(market_two_years, axis=0)
    volatility = industries.rolling(24).std()
    volatility_rank = volatility.rank(axis=1, pct=True)

    rows = []
    for name in industries.columns:
        drawdown = forward_drawdown(level[name])
        signal = (two_years[name] > 1) & (net[name] > 1) & ((five_years[name] > 0.5) | five_years[name].isna())
        last = None
        for date in signal.index[signal.fillna(False)]:
            position = level.index.get_loc(date)
            if last is not None and position - last < HORIZON:
                continue
            last = position
            after = level[name].shift(-HORIZON).iloc[position] / level[name].iloc[position] - 1
            market_after = market_level.shift(-HORIZON).iloc[position] / market_level.iloc[position] - 1
            rows.append(
                {
                    "Industry": name,
                    "Date": date,
                    "Return": two_years[name].iloc[position],
                    "Net": net[name].iloc[position],
                    "Drawdown": drawdown.iloc[position],
                    "After": after,
                    "Market after": market_after,
                    "Acceleration": two_years[name].iloc[position] - first_year[name].iloc[position],
                    "Volatility rank": volatility_rank[name].iloc[position],
                }
            )
    found = pd.DataFrame(rows)
    found["Crash"] = found["Drawdown"] <= -0.4

    # every industry in every month: the baseline and the crash chance per size of the past rise
    months = []
    for name in industries.columns:
        months.append(pd.DataFrame({"Net": net[name], "Return": two_years[name], "Drawdown": forward_drawdown(level[name])}))
    months = pd.concat(months).dropna()
    months["Crash"] = months["Drawdown"] <= -0.4
    return found, months, level


def build():
    industries, market = load_industries()
    found, months, level = episodes(industries, market)
    full = found.dropna(subset=["Drawdown"]).copy()
    charts = {}

    # 1. two run-ups: healthcare from April 1978 and computer chips from December 1999, 24 months before and after
    paths = {}
    for name, date, label in [("Hlth", "1978-04", "Healthcare 1978"), ("Chips", "1999-12", "Chips 1999")]:
        position = level.index.get_loc(pd.Period(date, "M"))
        window = level[name].iloc[position - 24 : position + 25]
        paths[label] = (window / window.iloc[24] * 100).round(1).tolist()
    charts["bub-paths"] = {
        "type": "line",
        "title": "Two industries before and after a doubling",
        "subtitle": "Value-weighted total return index, month the run-up was first seen = 100, 24 months before to 24 months after",
        "source": FRENCH,
        "format": "number",
        "xname": "Months from the run-up",
        "x": [str(m) for m in range(-24, 25)],
        "series": [{"name": k, "data": v} for k, v in paths.items()],
        "markers": [{"x": "0", "label": "Run-up spotted"}],
        "note": [
            "A run-up is an industry that rose more than 100% in two years, also after taking off the market's return, as Greenwood, Shleifer and You define it. Month 0 is the first month that was true.",
            "Healthcare is Fama and French's industry of hospitals and health services, computer chips their electronic equipment industry.",
        ],
    }

    # 2. what came next: the spread of the two-year returns after each run-up
    bins = [-1, -0.5, -0.25, 0, 0.25, 0.5, 1, 99]
    labels = ["Below -50%", "-50% to -25%", "-25% to 0%", "0% to 25%", "25% to 50%", "50% to 100%", "Above 100%"]
    counts = pd.cut(full["After"], bins, labels=labels).value_counts().reindex(labels)
    excess = full["After"] - full["Market after"]
    t_value = excess.mean() / (excess.std() / np.sqrt(len(excess)))
    charts["bub-after"] = {
        "type": "bar",
        "title": "Return of an industry in the two years after a run-up",
        "subtitle": f"Number of run-ups by the industry's total return over the next 24 months, {len(full)} US run-ups, 1928 to 2023",
        "source": FRENCH,
        "format": "number",
        "digits": 0,
        "x": labels,
        "series": [{"name": "Run-ups", "data": [int(c) for c in counts]}],
        "note": [
            f"On average the industries returned {full['After'].mean():.1%} in the two years after the run-up, against {full['Market after'].mean():.1%} for the whole market over the same two years. "
            f"The gap of {excess.mean() * 100:.1f} percentage points has a t-value of {t_value:.1f}, so it could simply be chance.",
            "Run-ups from 2024 and 2025 are left out, because their two years after had not ended by December 2025.",
        ],
    }

    yearly = full.groupby(full["Date"].dt.year)["Crash"].mean()
    year_share = yearly
    year_t = (yearly.mean() - months["Crash"].mean()) / (yearly.std() / np.sqrt(len(yearly)))

    # 3. the chance of a crash by the size of the past rise, every industry in every month
    bins = [-99, 0, 0.5, 1, 1.5, 99]
    labels = ["Below 0", "0 to 50", "50 to 100", "100 to 150", "Over 150"]
    groups = months.groupby(pd.cut(months["Net"], bins, labels=labels))["Crash"]
    chance = groups.mean().reindex(labels)
    base = months["Crash"].mean()
    charts["bub-crash"] = {
        "type": "bar",
        "title": "Chance of a 40% fall by the size of the past rise",
        "subtitle": "Share of industry-months followed by a fall of 40% or more within 24 months, by the industry's return over the past 24 months minus the market's in percentage points, 1928 to 2023; dashed: all industry-months",
        "xname": "Return above the market over the past two years (percentage points)",
        "source": FRENCH,
        "format": "percent",
        "digits": 0,
        "x": labels,
        "series": [
            {"name": "Chance of a 40% fall", "data": [round(v, 4) for v in chance]},
            {"name": "Any industry, any month", "data": [round(base, 4)] * len(labels), "reference": True},
        ],
        "note": [
            f"Each of the 49 industries in each month counts once: {len(months):,} industry-months, of which {groups.size().iloc[-2:].sum():,} came after a rise of more than 100 points above the market. Months that follow each other overlap, so the same run-up is counted in several months.",
            "A fall is measured from the highest level reached after the month, so an industry that first rose further and then lost 40% from that peak counts as a crash.",
            f"Counted once per run-up, {int(full['Crash'].sum())} of the {len(full)} run-ups from 1928 to 2023 crashed. The run-ups fall in {full['Date'].dt.year.nunique()} different calendar years; averaged per year, the share that crashed is {year_share.mean():.0%}, with a t-value of {year_t:.1f} against the 14% of all industry-months.",
        ],
    }

    # 4. other signs: how fast the rise was at the end, how volatile it was, and how expensive the whole market was
    shiller = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data().astype(float)
    cape = shiller["CAPE"]
    full["CAPE"] = [cape.get(d, np.nan) for d in full["Date"]]

    def split(column):
        middle = full[column].median()
        return [round(full.loc[full[column] <= middle, "Crash"].mean(), 4), round(full.loc[full[column] > middle, "Crash"].mean(), 4)], middle

    def split_t(column):
        high = full[column] > full[column].median()
        p1, p2 = full.loc[~high, "Crash"].mean(), full.loc[high, "Crash"].mean()
        pooled = full["Crash"].mean()
        return (p2 - p1) / np.sqrt(pooled * (1 - pooled) * (1 / (~high).sum() + 1 / high.sum()))

    signs = []
    for column, title, x in [
        ("Acceleration", "Chance of a 40% fall after a run-up, by how fast it rose at the end", ["Slower at the end", "Faster at the end"]),
        ("Volatility rank", "Chance of a 40% fall after a run-up, by how volatile the industry was", ["Calmer", "More volatile"]),
        ("CAPE", "Chance of a 40% fall after a run-up, by the valuation of the whole market", ["CAPE below {:.1f}", "CAPE above {:.1f}"]),
    ]:
        data, middle = split(column)
        x = [label.format(middle) for label in x]
        signs.append((column, title, x, data, middle))

    real = shiller["Real Total Return Price"]
    market_crash = (forward_drawdown(real) <= -0.4).where(forward_drawdown(real).notna())
    table = pd.DataFrame({"CAPE": cape, "Crash": market_crash}).dropna()
    fifths = pd.qcut(table["CAPE"], 5)
    by_fifth = table.groupby(fifths)["Crash"].mean()
    edges = [round(i.right) for i in by_fifth.index[:-1]]
    fifth_labels = [f"Below {edges[0]}"] + [f"{a} to {b}" for a, b in zip(edges[:-1], edges[1:])] + [f"Above {edges[-1]}"]

    tabs = []
    for column, title, x, data, middle in signs:
        tabs.append(
            {
                "label": {"Acceleration": "Speed", "Volatility rank": "Volatility", "CAPE": "Market valuation"}[column],
                "type": "bar",
                "title": title,
                "subtitle": f"Share of the {len(full)} US industry run-ups of 1928 to 2023 followed by a fall of 40% or more within 24 months, split at the median; dashed: all run-ups",
                "source": FRENCH if column != "CAPE" else FRENCH.replace("; data to", "; Robert J. Shiller, CAPE; data to"),
                "format": "percent",
                "digits": 0,
                "x": x,
                "series": [{"name": "Chance of a 40% fall", "data": data}, {"name": "All run-ups", "data": [round(full["Crash"].mean(), 4)] * 2, "reference": True}],
            }
        )
    tabs.append(
        {
            "label": "Whole US market",
            "type": "bar",
            "title": "Chance of a 40% fall of the US market by CAPE",
            "subtitle": f"Share of months followed by a fall of 40% or more in the real total return within 24 months, by fifth of CAPE, {table.index[0].year} to {table.index[-1].year}; dashed: all months",
            "source": SHILLER,
            "format": "percent",
            "digits": 0,
            "x": fifth_labels,
            "series": [{"name": "Chance of a 40% fall", "data": [round(v, 4) for v in by_fifth]}, {"name": "All months", "data": [round(table["Crash"].mean(), 4)] * 5, "reference": True}],
        }
    )
    charts["bub-signs"] = {
        "type": "tabs",
        "title": "Chance of a 40% fall by other signs",
        "tabs": tabs,
        "note": [
            "Speed is the two-year return minus the return of the first of the two years, the paper's acceleration. Volatility is the standard deviation of the industry's monthly returns over the two years of the run-up, ranked against the other industries in the same month. The paper measures volatility from the daily returns of the stocks in each industry, which the industry portfolios don't have.",
            "With {} run-ups on each side, the gap for speed has a t-value of {:.1f} and the gap for market valuation {:.1f} (difference in shares over its standard error), so both could be chance.".format(len(full) // 2, split_t("Acceleration"), split_t("CAPE")),
            "CAPE is the S&P Composite price over the average of ten years of earnings after inflation, in the month the run-up was first seen. For the whole market a fall is measured on Shiller's real total return, dividends included.",
        ],
    }

    # 5. where it misleads: the crash share before the paper's data ended and after, and what a crash meant for the return
    periods = [("1928 to 1969", 1928, 1969), ("1970 to 2014", 1970, 2014), ("2015 to 2023", 2015, 2023)]
    years = full["Date"].dt.year
    share, number = [], []
    for _, start, end in periods:
        part = full[(years >= start) & (years <= end)]
        share.append(round(part["Crash"].mean(), 4))
        number.append(len(part))
    crashed = full[full["Crash"]]
    charts["bub-periods"] = {
        "type": "bar",
        "title": "Chance of a 40% fall after a run-up, by period",
        "subtitle": f"Share of US industry run-ups followed by a fall of 40% or more within 24 months, by the year the run-up was first seen ({number[0]}, {number[1]} and {number[2]} run-ups); dashed: all industry-months",
        "source": FRENCH,
        "format": "percent",
        "digits": 0,
        "x": [p[0] for p in periods],
        "series": [{"name": "Chance of a 40% fall", "data": share}, {"name": "Any industry, any month", "data": [round(base, 4)] * 3, "reference": True}],
        "note": [
            "The paper's US data ran to March 2014, so run-ups from 2015 onward were not part of the test.",
            f"Of the {len(crashed)} run-ups that did crash, {int((crashed['After'] > 0).sum())} were still worth more two years later than when the run-up was first seen, because the industry first rose further.",
        ],
    }

    summary = {
        "episodes": len(found),
        "with full two years": len(full),
        "crash share": round(full["Crash"].mean(), 3),
        "after": round(full["After"].mean(), 3),
        "market after": round(full["Market after"].mean(), 3),
        "median after": round(full["After"].median(), 3),
        "t excess": round(t_value, 2),
        "baseline": round(base, 3),
        "crash by bucket": chance.round(3).to_dict(),
        "signs": {s[0]: (s[3], round(s[4], 2)) for s in signs},
        "market by CAPE": by_fifth.round(3).tolist(),
        "market baseline": round(table["Crash"].mean(), 3),
        "periods": list(zip(share, number)),
        "crashed but higher": int((crashed["After"] > 0).sum()),
        "crashed": len(crashed),
        "counts": [int(c) for c in counts],
    }
    print(json.dumps(summary, indent=1, default=str))
    print(found.round(2).to_string())
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")


if __name__ == "__main__":
    build()
