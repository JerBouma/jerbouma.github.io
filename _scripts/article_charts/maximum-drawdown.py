"""The charts of /articles/maximum-drawdown.

Writes assets/data/article-charts/maximum-drawdown.json and nothing else. Everything comes through the Finance
Toolkit (no API key needed):

- Robert Shiller's monthly US stock market data, 1871 to 2025 (`Economics.get_shiller_stock_market_data`): the
  real total return of the S&P Composite (monthly averages of daily closes, dividends reinvested, after CPI), the
  ten-year Treasury yield and the consumer price index;
- the World Bank's monthly average gold price in dollars (`Economics.get_commodity_prices`), 1960 to 2025;
- the Jorda-Schularick-Taylor Macrohistory Database, yearly real returns of shares and government bonds in 16
  markets, 1871 to 2020 (`Economics.get_long_run_asset_returns`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/maximum-drawdown.py

The bond is a ten-year Treasury bought at par each month at Shiller's yield and sold a month later at the next
month's yield (the Sharpe ratio article's construction). Maximum drawdown is the largest fall from a running high
of the value of $1 invested, measured monthly. The shuffle test keeps the months of each calendar year together and
in order, and puts the calendar years in a random order (5,000 times): the same returns and the same volatility,
only the order changes.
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

SLUG = "maximum-drawdown"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data (monthly); data to 31 December 2025"
GOLD = "Robert Shiller, US stock market data (monthly); World Bank, commodity prices (gold, monthly average); data to 31 December 2025"
JST = "Jordà, Schularick and Taylor, Macrohistory Database (R6), data to 2020"
RUNS = 5000


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def drawdown(returns):
    value = (1 + returns).cumprod()
    value = pd.concat([pd.Series([1.0], index=[returns.index[0] - 1]), value])
    return value / value.cummax() - 1


def max_drawdown(values):
    level = np.concatenate([[1.0], np.cumprod(1 + values)])
    return (level / np.maximum.accumulate(level) - 1).min()


def shuffled(returns, seed):
    """Max drawdowns of the same monthly returns with the calendar years in a random order."""
    rng = np.random.default_rng(seed)
    blocks = [group.to_numpy() for _, group in returns.groupby(returns.index.year)]
    return np.array([max_drawdown(np.concatenate([blocks[i] for i in rng.permutation(len(blocks))])) for _ in range(RUNS)])


economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
gold_price = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
gold_price.index = pd.PeriodIndex(gold_price.index.astype(str), freq="M")

inflation = shiller["Consumer Price Index"].pct_change()
rate = shiller["Long Interest Rate"]
half = rate / 2
bond_nominal = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

real = pd.DataFrame({
    "Shares": shiller["Real Total Return Price"].pct_change(),
    "Bonds": (1 + bond_nominal) / (1 + inflation) - 1,
    "Gold": (1 + gold_price.pct_change()) / (1 + inflation) - 1,
}).loc[:"2025-12"]
START = {"Shares": "1928-01", "Bonds": "1928-01", "Gold": "1972-01"}
NAMES = {"Shares": "US shares", "Bonds": "10-year Treasuries", "Gold": "Gold"}

summary = {}
for name, start in list(START.items()) + [("Shares 1972", "1972-01"), ("Bonds 1972", "1972-01")]:
    column = name.split()[0]
    x = real[column].loc[start:"2025-12"].dropna()
    yearly = (1 + x).groupby(x.index.year).prod() - 1
    d = drawdown(x)
    low = d.idxmin()
    sims = shuffled(x, seed=len(summary) + 1)
    summary[name] = {
        "volatility": yearly.std(), "return": (1 + x).prod() ** (12 / len(x)) - 1, "worst year": yearly.min(),
        "worst 12 months": ((1 + x).rolling(12).apply(np.prod, raw=True) - 1).min(),
        "max drawdown": d.min(), "high": d.loc[:low][d.loc[:low] == 0].index[-1], "low": low,
        "shuffled median": np.median(sims), "share deeper": np.mean(sims <= d.min()), "sims": sims,
    }
for name, s in summary.items():
    print(name, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in s.items() if k != "sims"})

# regained the old high
for column in ["Bonds", "Gold"]:
    s = summary[column]
    value = (1 + real[column].loc[START[column]:]).cumprod()
    after = value.loc[s["low"]:]
    print(column, "back at its high in", after[after >= value.loc[s["high"]]].index[:1].tolist())

charts = {}

# 1. real drawdowns
dd = {c: drawdown(real[c].loc[START[c]:"2025-12"]) for c in START}
x_all = [str(p) for p in dd["Shares"].index]
x_72 = [str(p) for p in dd["Gold"].index]
dd72 = {c: drawdown(real[c].loc["1972-01":"2025-12"]) for c in START}
charts["mxd-dd"] = {
    "type": "tabs",
    "title": "Fall from the previous high after inflation",
    "source": GOLD,
    "note": [
        "What is plotted: how far the value of $1 invested, after inflation and with dividends or interest reinvested, stood below its highest earlier value at the end of each month. The maximum drawdown is the lowest point of each line.",
        "US shares are Shiller's S&P Composite total return, built from monthly averages of daily prices. The bond is a ten-year Treasury bought at par each month at Shiller's yield and sold a month later; before 1953 his yields are yearly values spread over the months. Gold is the World Bank's monthly average price, from 1972, after the dollar's link to gold ended in August 1971.",
    ],
    "tabs": [
        {
            "type": "line", "label": "Shares and bonds, 1928 to 2025", "format": "percent",
            "title": "Fall from the previous high after inflation",
            "subtitle": "US shares and 10-year Treasuries, real total return, % below the earlier high, monthly, 1928 to 2025",
            "x": x_all,
            "series": [{"name": NAMES[c], "data": [r(v) for v in dd[c].reindex(dd["Shares"].index)]} for c in ["Shares", "Bonds"]],
            "markers": [{"x": "1932-06", "label": "1932"}, {"x": "1981-09", "label": "1981"}],
        },
        {
            "type": "line", "label": "With gold, 1972 to 2025", "format": "percent",
            "title": "Fall from the previous high after inflation",
            "subtitle": "US shares, 10-year Treasuries and gold, real, % below the earlier high from January 1972, monthly, 1972 to 2025",
            "x": x_72,
            "series": [{"name": NAMES[c], "data": [r(v) for v in dd72[c].reindex(dd72["Gold"].index)]} for c in ["Shares", "Bonds", "Gold"]],
            "markers": [{"x": "1980-01", "label": "1980"}, {"x": "2001-04", "label": "2001"}],
        },
    ],
}

# 2. shuffle test
bins = np.arange(-0.95, -0.1999, 0.05)
labels = [f"{int(round(-hi * 100))}-{int(round(-lo * 100))}%" for lo, hi in zip(bins[:-1], bins[1:])]


def histogram(name):
    """Share of random orders per 5-point step of the deepest fall, shallow to deep, and the actual step."""
    s = summary[name]
    counts, _ = np.histogram(s["sims"], bins=bins)
    actual = labels[np.searchsorted(bins, s["max drawdown"]) - 1]
    return (counts / RUNS)[::-1], actual


labels_shallow_first = labels[::-1]

tabs = []
for name, label in [("Shares", "US shares, 1928 to 2025"), ("Bonds", "10-year Treasuries, 1928 to 2025"), ("Gold", "Gold, 1972 to 2025")]:
    share, actual = histogram(name)
    tabs.append({
        "type": "bar", "label": label, "format": "percent",
        "title": "Deepest fall with the years in a random order",
        "subtitle": f"{label.split(',')[0]}, real, share of {RUNS:,} random orders of the calendar years by deepest fall, {label.split(', ')[1]}",
        "x": labels_shallow_first, "series": [{"name": "Share of random orders", "data": [r(v) for v in share]}],
        "markers": [{"x": actual, "label": f"Actual {abs(summary[name]['max drawdown']) * 100:.0f}%"}],
    })
charts["mxd-shuf"] = {
    "type": "tabs", "title": "Deepest fall with the years in a random order", "source": GOLD,
    "note": [
        f"What is plotted: the same real monthly returns, with the months of each calendar year kept together and in order and the years put in a random order, {RUNS:,} times. Each bar is the share of those orders whose deepest fall lands in that 5-point step; the marked bar holds the actual deepest fall. The volatility and the average return are the same in every order.",
        " ".join(
            f"{label}: actual {abs(summary[k]['max drawdown']) * 100:.0f}% against {abs(summary[k]['shuffled median']) * 100:.0f}% in the typical order, deeper in {'under 1' if summary[k]['share deeper'] < 0.01 else format(summary[k]['share deeper'] * 100, '.0f')}% of orders."
            for k, label in [("Shares", "Shares"), ("Bonds", "Bonds"), ("Gold", "Gold"), ("Shares 1972", "Shares from 1972"), ("Bonds 1972", "Bonds from 1972")]
        ),
    ],
    "tabs": tabs,
}

# 3. real vs nominal bond
nominal_dd = drawdown(bond_nominal.loc["1928-01":"2025-12"])
charts["mxd-nom"] = {
    "type": "line", "format": "percent",
    "title": "Fall of 10-year Treasuries from the previous high",
    "subtitle": "10-year Treasury bought at par each month, % below the earlier high, before and after inflation, monthly, 1928 to 2025",
    "source": SHILLER,
    "x": x_all,
    "series": [
        {"name": "Before inflation", "data": [r(v) for v in nominal_dd.reindex(dd["Bonds"].index)]},
        {"name": "After inflation", "data": [r(v) for v in dd["Bonds"]]},
    ],
    "markers": [{"x": "1946-12", "label": "1946"}, {"x": "1981-09", "label": "1981"}, {"x": "2023-10", "label": "2023"}],
    "note": ["Before inflation the deepest fall was 25%, from July 2020 to October 2023; after inflation it was 58%, from November 1940 to September 1981. Inflation averaged about 4.7% a year from 1941 to 1981, and the bond lost money after inflation in 24 of those 41 calendar years."],
}
print("nominal bond max drawdown", nominal_dd.min(), nominal_dd.idxmin())
yr_infl = (1 + inflation).groupby(inflation.index.year).prod() - 1
yr_bond = (1 + real["Bonds"]).groupby(real.index.year).prod() - 1
print("inflation 1941-81", (1 + yr_infl.loc[1941:1981]).prod() ** (1 / 41) - 1, "bond negative years", (yr_bond.loc[1941:1981] < 0).sum())

# 4. sixteen markets, 1950 to 2020
rng = np.random.default_rng(16)
rows = []
jst = {a: economics.get_long_run_asset_returns(asset_class=a, real=True, accept_licence=True, rounding=None) for a in ["equity", "bonds"]}
for country in jst["equity"].columns:
    row = {"Country": country}
    for a in ["equity", "bonds"]:
        v = jst[a][country].astype(float)
        v.index = [int(str(p)[:4]) for p in v.index]
        v = v.loc[1950:2020].dropna().to_numpy()
        actual = max_drawdown(v)
        sims = np.array([max_drawdown(rng.permutation(v)) for _ in range(2000)])
        row[a] = actual
        row[a + " typical"] = np.median(sims)
        row[a + " deeper"] = np.mean(sims <= actual)
    rows.append(row)
intl = pd.DataFrame(rows).set_index("Country").sort_values("bonds")
print(intl.round(3))
print("bonds deeper than 90%", (intl["bonds deeper"] < 0.10).sum(), "shares", (intl["equity deeper"] < 0.10).sum(),
      "bond fall smaller than shares", (intl["bonds"] > intl["equity"]).sum())
charts["mxd-intl"] = {
    "type": "tabs", "title": "Deepest fall after inflation and with the years in a random order", "source": JST,
    "note": [
        "What is plotted: the deepest fall of the value of 1 unit of each market's own currency invested, after inflation and with income reinvested, measured on calendar years from 1950 to 2020, and the median of the deepest falls of 2,000 random orders of the same years.",
        "Bonds fell further than in at least 9 of 10 random orders in 12 of the 16 markets, shares in 2. In 15 of the 16 markets the deepest fall of bonds was still smaller than that of shares. Over the full sample from 1871 the bond count is 15 of 16, but wars and the German hyperinflation of 1923 dominate it.",
    ],
    "tabs": [
        {
            "type": "bar", "label": "Government bonds", "format": "percent",
            "title": "Deepest fall of government bonds after inflation",
            "subtitle": "16 markets, real total return, deepest fall on calendar years, actual and median of random orders, 1950 to 2020",
            "x": list(intl.index),
            "series": [{"name": "Actual", "data": [r(v) for v in intl["bonds"]]}, {"name": "Years in a random order (median)", "data": [r(v) for v in intl["bonds typical"]]}],
        },
        {
            "type": "bar", "label": "Shares", "format": "percent",
            "title": "Deepest fall of shares after inflation",
            "subtitle": "16 markets, real total return, deepest fall on calendar years, actual and median of random orders, 1950 to 2020",
            "x": list(intl.index),
            "series": [{"name": "Actual", "data": [r(v) for v in intl["equity"]]}, {"name": "Years in a random order (median)", "data": [r(v) for v in intl["equity typical"]]}],
        },
    ],
}

# 5. the record length: deepest fall within each 10-year window, against the full record so far
window = {}
for c in ["Shares", "Bonds"]:
    x = real[c].loc["1928-01":"2025-12"]
    values = x.to_numpy()
    window[c] = pd.Series([max_drawdown(values[i - 120:i]) if i >= 120 else np.nan for i in range(1, len(values) + 1)], index=x.index)
    print(c, "10-year windows: median", window[c].median(), "least", window[c].max(), "deepest", window[c].min())
ends = [p for p in window["Shares"].index if p.month == 12 and p.year >= 1937]
charts["mxd-roll"] = {
    "type": "line", "format": "percent",
    "title": "Deepest fall within ten years after inflation",
    "subtitle": "US shares and 10-year Treasuries, real total return, deepest fall in the 10 years to each December, 1937 to 2025",
    "source": SHILLER,
    "x": [str(p.year) for p in ends],
    "series": [{"name": NAMES[c], "data": [r(window[c][p]) for p in ends]} for c in ["Shares", "Bonds"]],
    "note": ["Each point is the deepest monthly fall from a high within the 120 months to that December, so a fall that began before the window counts only from its start. Over the full record from 1928 the deepest falls were 77% for shares and 58% for bonds."],
}

# monthly averages against daily closes (code under the mxd-roll Python button)
price = shiller["Price"]
print("2020 monthly average price fall", price.loc["2020-01":"2020-06"].min() / price.loc["2019-06":"2020-02"].max() - 1)

OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
print("wrote", OUTPUT)
