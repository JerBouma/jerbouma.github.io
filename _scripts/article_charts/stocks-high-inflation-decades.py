"""The charts of /articles/stocks-high-inflation-decades.

Writes assets/data/article-charts/stocks-high-inflation-decades.json and nothing else. Everything comes through the
Finance Toolkit:

- Robert Shiller's monthly US data: the consumer price index, prices, dividends, the real total return index and the
  cyclically adjusted P/E (`Economics.get_shiller_stock_market_data`);
- the yearly nominal and real equity returns of 16 countries from the Jordà-Schularick-Taylor Macrohistory Database
  (`Economics.get_long_run_asset_returns`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stocks-high-inflation-decades.py

A decade runs from December of the year before it to December of its last year (the 1970s: December 1969 to December
1979). The three high-inflation decades are the 1910s, 1940s and 1970s, the only full decades since 1871 in which US
consumer prices rose by more than 5.2% a year. The return split is in logs, so that its parts add up: dividend income,
growth of real dividends per share and the change in the price-to-dividend ratio.
"""

import itertools
import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stocks-high-inflation-decades"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data"
JST = "Jordà-Schularick-Taylor Macrohistory Database (R6)"
END = "data to 31 December 2025"
HIGH = [1910, 1940, 1970]
AFTER = [1920, 1950, 1980]
DECADES = list(range(1880, 2020, 10))


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics

    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    shiller = shiller.loc[:"2025-12"].astype(float)
    world = Economics(start_date="1870-01-01", end_date="2020-12-31")
    nominal = world.get_long_run_asset_returns(asset_class="equity", real=False, accept_licence=True).astype(float)
    real = world.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    return shiller, nominal, real


def a_year(series, start, end):
    months = (pd.Period(end, "M") - pd.Period(start, "M")).n
    return (series[end] / series[start]) ** (12 / months) - 1


def span(decade):
    return f"{decade - 1}-12", f"{decade + 9}-12"


def us_decades(shiller):
    prices, total = shiller["Consumer Price Index"], shiller["Real Total Return Price"]
    rows = {}
    for decade in DECADES:
        start, end = span(decade)
        rows[decade] = {"inflation": a_year(prices, start, end), "real": a_year(total, start, end)}
    return pd.DataFrame(rows).T


def split(shiller, decade):
    start, end = span(decade)
    total = np.log(shiller["Real Total Return Price"][end] / shiller["Real Total Return Price"][start]) / 10
    price = np.log(shiller["Real Price"][end] / shiller["Real Price"][start]) / 10
    growth = np.log(shiller["Real Dividend"][end] / shiller["Real Dividend"][start]) / 10
    ratio = shiller["Price"] / shiller["Dividend"]
    valuation = np.log(ratio[end] / ratio[start]) / 10
    return {"Dividends": total - price, "Dividend growth": growth, "Valuation": valuation, "Total": total}


def world_decades(nominal, real):
    inflation = (1 + nominal) / (1 + real) - 1
    rows = []
    for country in real.columns:
        for decade in range(1870, 2020, 10):
            returns = real[country].loc[str(decade) : str(decade + 9)]
            prices = inflation[country].loc[str(decade) : str(decade + 9)]
            if returns.notna().sum() < 10 or prices.notna().sum() < 10:
                continue
            later = real[country].loc[str(decade + 10) : str(decade + 19)]
            rows.append({
                "country": country,
                "decade": decade,
                "inflation": (1 + prices).prod() ** 0.1 - 1,
                "real": (1 + returns).prod() ** 0.1 - 1,
                "next": (1 + later).prod() ** 0.1 - 1 if later.notna().sum() == 10 else np.nan,
            })
    table = pd.DataFrame(rows)
    return table[table["inflation"] < 0.20]


def main():
    shiller, nominal, real = load()
    us = us_decades(shiller)
    labels = [f"{d}s" for d in DECADES]
    charts = {}

    # 1. inflation and the real return per decade
    def two(values):
        high = [r(values[d]) if d in HIGH else None for d in DECADES]
        other = [None if d in HIGH else r(values[d]) for d in DECADES]
        return [{"name": "1910s, 1940s and 1970s", "data": high, "color": "#f59e0b"}, {"name": "Other decades", "data": other}]

    others = us.drop(HIGH)
    chance_pool = list(itertools.combinations(us["real"].values, 3))
    as_low = sum(np.mean(c) <= us.loc[HIGH, "real"].mean() + 1e-12 for c in chance_pool)
    charts["hid-decades"] = {
        "type": "tabs",
        "title": "US inflation and share returns by decade",
        "source": f"{SHILLER}; {END}",
        "note": [
            "A decade runs from December of the year before it to December of its last year. The 2020s are left out: the data ends in December 2025, six years into that decade, when consumer prices had risen by 3.9% a year.",
            f"The three decades returned {us.loc[HIGH, 'real'].mean():.1%} a year after inflation on average, the other {len(others)} full decades from the 1880s {others['real'].mean():.1%}. Of the {len(chance_pool)} ways to pick three of the 14 decades, {as_low} average as little or less, so the gap is hard to put down to chance.",
            "Before 1913 the price index is Shiller's splice of older wholesale and consumer price series.",
        ],
        "tabs": [
            {"label": "Inflation", "type": "bar", "stack": True, "subtitle": "Rise in US consumer prices a year, per decade, 1880s to 2010s", "format": "percent", "x": labels, "series": two(us["inflation"])},
            {"label": "Return after inflation", "type": "bar", "stack": True, "subtitle": "Total return of US shares a year after inflation, dividends reinvested, per decade, 1880s to 2010s", "format": "percent", "x": labels, "series": two(us["real"])},
        ],
    }

    # 2. the path through each decade, against the other decades' average pace
    total = shiller["Real Total Return Price"]
    bond_rate = shiller["Long Interest Rate"]
    paths = []
    for decade in HIGH:
        start, _ = span(decade)
        values = [100 * total[pd.Period(start, "M") + 12 * k] / total[start] for k in range(11)]
        paths.append({"name": f"{decade}s", "data": [r(v, 1) for v in values]})
    pace = others["real"].mean()
    paths.append({"name": "Pace of the other decades", "data": [r(100 * (1 + pace) ** k, 1) for k in range(11)], "dashed": True, "reference": True})
    charts["hid-path"] = {
        "type": "line",
        "title": "US shares through the three high-inflation decades",
        "subtitle": "Total return after inflation, dividends reinvested, end of the year before each decade = 100, at each year end",
        "source": f"{SHILLER}; {END}",
        "format": "number",
        "xname": "Years into the decade",
        "x": [str(k) for k in range(11)],
        "series": paths,
        "note": [
            f"The dashed line grows at {pace:.1%} a year, the average return after inflation of the other 11 full decades from the 1880s to the 2010s.",
            "A ten-year Treasury, bought at par and rolled every month, lost between 1.5% and 3% a year after inflation in each of the three decades.",
            "Shiller's prices are monthly averages of daily closes, so the lowest points within a month were lower than shown.",
        ],
    }

    # 3. what the return was made of
    parts = {d: split(shiller, d) for d in HIGH + AFTER}
    order = [1910, 1920, 1940, 1950, 1970, 1980]
    charts["hid-split"] = {
        "type": "bar",
        "title": "What US share returns were made of in the high-inflation decades and after",
        "subtitle": "Return after inflation a year, split into dividends, real dividend growth and the change in the price-to-dividend ratio",
        "source": f"{SHILLER}; {END}",
        "format": "percent",
        "cards": False,
        "x": [f"{d}s" for d in order],
        "series": [{"name": name, "data": [r(parts[d][name]) for d in order]} for name in ["Dividends", "Dividend growth", "Valuation"]],
        "note": [
            "The split is in logs, so that the three parts add up to the total: the dividend income, the growth of dividends per share after inflation and the change in what investors paid for a dollar of dividends. In ordinary returns the totals are " + ", ".join(f"{d}s {us.loc[d, 'real']:.1%}" for d in order) + ".",
            "Earnings tell the same story in the 1940s and 1970s, when profits per share grew faster than prices while the price-to-earnings ratio fell by about half. In the 1910s profits per share swung widely during the war and fell in 1917 to 1919, so the trailing ratio is a poor guide there.",
        ],
    }

    # 4. the cyclically adjusted P/E with the three decades shaded
    cape = shiller["CAPE"].loc["1881-01":"2025-12"]
    yearly = cape[cape.index.month == 12]
    charts["hid-cape"] = {
        "type": "line",
        "title": "Valuation of US shares since 1881",
        "subtitle": "Cyclically adjusted price-to-earnings ratio (price over ten years of average real earnings), December of each year, 1881 to 2025",
        "source": f"{SHILLER}; {END}",
        "format": "number",
        "x": [str(p.year) for p in yearly.index],
        "series": [{"name": "CAPE", "data": [r(v, 1) for v in yearly.values], "area": True}],
        "bands": [{"from": "1909", "to": "1919", "label": "1910s"}, {"from": "1939", "to": "1949", "label": "1940s"}, {"from": "1969", "to": "1979", "label": "1970s"}],
        "note": [
            f"The ratio fell from {shiller['CAPE']['1909-12']:.0f} to {shiller['CAPE']['1919-12']:.0f} over the 1910s, from {shiller['CAPE']['1939-12']:.0f} to {shiller['CAPE']['1949-12']:.0f} over the 1940s and from {shiller['CAPE']['1969-12']:.0f} to {shiller['CAPE']['1979-12']:.0f} over the 1970s, and was back at {shiller['CAPE']['1929-12']:.0f}, {shiller['CAPE']['1959-12']:.0f} and {shiller['CAPE']['1989-12']:.0f} ten years later.",
            "The S&P 500 first averaged more than 200 in a month in December 1985, when consumer prices were about three quarters higher than at the end of 1977. In the prices of 1977, it reached 200 only in early 1994.",
            "Modigliani and Cohn's paper appeared in the Financial Analysts Journal of March-April 1979, at the end of the third shaded decade.",
        ],
    }

    # 5. sixteen countries: decades grouped by inflation, during and after
    world = world_decades(nominal, real)
    edges, names = [-1, 0, 0.03, 0.06, 1], ["Below 0%", "0% to 3%", "3% to 6%", "6% to 20%"]
    world["group"] = pd.cut(world["inflation"], edges, labels=names, right=False)
    during = world.groupby("group", observed=False)["real"].median()
    after = world.groupby("group", observed=False)["next"].median()
    count = world.groupby("group", observed=False)["real"].size()
    high = world[world["inflation"] >= 0.06]
    no_80s = world[(world["inflation"] >= 0.06) & (world["decade"] != 1980)]
    charts["hid-world"] = {
        "type": "bar",
        "title": "Share returns by decade of inflation in 16 countries",
        "subtitle": "Median return of shares a year after inflation, in the decade and in the next decade, decades grouped by their inflation, 1870s to 2010s",
        "source": f"{JST}; data to 2020",
        "format": "percent",
        "cards": False,
        "x": names,
        "series": [{"name": "In the decade", "data": [r(during[n]) for n in names]}, {"name": "The next decade", "data": [r(after[n]) for n in names]}],
        "note": [
            f"A country's decade counts when all ten years have data, and {len(world)} decades of 16 countries do: {count[names[0]]} with inflation below 0% a year, {count[names[1]]} from 0% to 3%, {count[names[2]]} from 3% to 6% and {count[names[3]]} from 6% to 20%. Decades with inflation of 20% a year or more (Germany's 1920s, Finland, France and Italy in the 1940s, Portugal in the 1920s) are left out, and the next decade counts only where it is complete.",
            f"Of the {len(high)} decades with inflation of 6% or more, {int((high['decade'] == 1910).sum())} are the 1910s and {int((high['decade'] == 1970).sum())} the 1970s, so they are a few shared episodes rather than 49 separate cases. They lost money after inflation in {(high['real'] < 0).mean():.0%} of cases; without the 1980s, when inflation was high but falling, the median is {no_80s['real'].median():.1%} and the share with a loss {(no_80s['real'] < 0).mean():.0%}.",
        ],
    }

    # 6. every US decade: inflation against the real return
    points = [{"name": f"{d}s", "x": r(us.loc[d, "inflation"]), "y": r(us.loc[d, "real"])} for d in DECADES]
    for point in points:
        if point["name"] == "1910s":
            point["pos"] = "bottom"
        if point["name"] == "1970s":
            point["pos"] = "top"
    charts["hid-scatter"] = {
        "type": "scatter",
        "title": "US inflation and share returns in every full decade",
        "xname": "Inflation a year",
        "yname": "Return after inflation a year",
        "xformat": "percent",
        "yformat": "percent",
        "subtitle": "Rise in consumer prices and total return of US shares after inflation, both a year, per decade, 1880s to 2010s",
        "source": f"{SHILLER}; {END}",
        "highlight": DECADES.index(1980),
        "points": points,
        "note": [
            f"With the 1980s counted as a fourth high-inflation decade, the four averaged {us.loc[HIGH + [1980], 'real'].mean():.1%} a year after inflation. The correlation between inflation and the return over all 14 decades is {us.corr().iloc[0, 1]:.2f}.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT.name, len(charts), "charts")
    for d in HIGH + AFTER:
        print(d, {k: round(v, 4) for k, v in parts[d].items()} if d in parts else "", round(us.loc[d, "real"], 4), round(us.loc[d, "inflation"], 4))
    print("chance", as_low, len(chance_pool), "world", count.to_dict(), during.round(3).to_dict(), after.round(3).to_dict())


if __name__ == "__main__":
    main()
