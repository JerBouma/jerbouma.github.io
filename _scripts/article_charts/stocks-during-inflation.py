"""The charts of /articles/stocks-during-inflation.

Writes assets/data/article-charts/stocks-during-inflation.json and nothing else. Shiller's data and the
Macrohistory Database come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stocks-during-inflation.py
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

SLUG = "stocks-during-inflation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
BUILD = (
    "Shares are Shiller's S&P Composite index with dividends reinvested. Prices and the index are averages or single "
    "readings of a month, and every month from January 1872 starts a new 12-month window, so the windows overlap."
)
EDGES = [-1, 0, 0.02, 0.04, 0.06, 0.08, np.inf]
LABELS = ["Below 0%", "0-2%", "2-4%", "4-6%", "6-8%", "Above 8%"]
WORLD_EDGES = [-1, 0, 0.02, 0.04, 0.06, 0.10, 0.20, np.inf]
WORLD_LABELS = ["Below 0%", "0-2%", "2-4%", "4-6%", "6-10%", "10-20%", "Above 20%"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def r(value, digits: int = 4) -> float:
    return round(float(value), digits)


def per_year(x: pd.Series) -> float:
    return float(np.exp(np.log1p(x).mean()) - 1)


def t_gap(returns: pd.Series, group: pd.Series, lags: int = 24) -> float:
    """t-value of the difference between two groups of overlapping windows (Newey-West)."""
    x, y = np.c_[np.ones(len(returns)), group.astype(float)], returns.to_numpy()
    inverse = np.linalg.inv(x.T @ x)
    beta = inverse @ x.T @ y
    scores = (y - x @ beta)[:, None] * x
    middle = scores.T @ scores
    for lag in range(1, lags + 1):
        cross = scores[lag:].T @ scores[:-lag]
        middle += (1 - lag / (lags + 1)) * (cross + cross.T)
    return float(beta[1] / np.sqrt((inverse @ middle @ inverse)[1, 1]))


def t_gap_by_year(returns: pd.Series, group: pd.Series) -> float:
    """t-value of the difference between two groups of country-years, with errors clustered by calendar year."""
    x, y = np.c_[np.ones(len(returns)), group.astype(float)], returns.to_numpy()
    inverse = np.linalg.inv(x.T @ x)
    beta = inverse @ x.T @ y
    scores = pd.DataFrame((y - x @ beta)[:, None] * x).groupby(returns.index.get_level_values(0)).sum().to_numpy()
    return float(beta[1] / np.sqrt((inverse @ scores.T @ scores @ inverse)[1, 1]))


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    prices, real_index, rate = shiller["Consumer Price Index"], shiller["Real Total Return Price"], shiller["Long Interest Rate"]
    before = rate.shift(1)
    discount = (1 + rate / 12) ** -119
    bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod() / prices

    log = np.log
    d = pd.DataFrame({"inflation": prices.pct_change(12), "real": real_index.pct_change(12), "nominal": (real_index * prices).pct_change(12), "bond": bond.pct_change(12)})
    d["next"] = d["real"].shift(-12)
    d["next ten"] = (real_index.shift(-120) / real_index) ** 0.1 - 1
    d["change"] = d["inflation"] - d["inflation"].shift(12)
    # parts of the real return, in logs so that they add up
    d["Dividends"] = log(real_index).diff(12) - log(shiller["Real Price"]).diff(12)
    d["Earnings growth"], d["Change in P/E"] = log(shiller["Real Earnings"]).diff(12), log(shiller["P/E"]).diff(12)
    d["Change in CAPE"] = log(shiller["CAPE"]).diff(12)
    d["Growth of ten-year earnings"] = log(shiller["Real Price"]).diff(12) - d["Change in CAPE"]
    d["Real return"] = log(real_index).diff(12)
    d = d.dropna(subset=["real"])
    d["group"] = pd.cut(d["inflation"], EDGES, right=False, labels=LABELS)
    post = d.loc["1946-01":]

    # 1. groups
    table = {name: x.groupby("group", observed=False)[["nominal", "real", "bond", "next", "next ten"]].mean() for name, x in (("all", d), ("post", post))}
    for name, x in (("all", d), ("post", post)):
        facts[f"groups {name}"] = table[name].round(4).assign(n=x.groupby("group", observed=False).size(), loss=x.groupby("group", observed=False)["real"].apply(lambda v: r((v < 0).mean(), 3))).to_dict("index")
        facts[f"split {name}"] = {t: {"below": r(x.loc[x["inflation"] < t, "real"].mean()), "above": r(x.loc[x["inflation"] >= t, "real"].mean()), "n above": int((x["inflation"] >= t).sum()), "nominal": [r(x.loc[x["inflation"] < t, "nominal"].mean()), r(x.loc[x["inflation"] >= t, "nominal"].mean())]} for t in (0.04, 0.06)}
        facts[f"R2 {name}"] = {"same": r(x["inflation"].corr(x["real"]) ** 2, 3), "next": r(x["inflation"].corr(x["next"]) ** 2, 3)}
    skip = ((d.index >= "1917-01") & (d.index <= "1919-12")) | ((d.index >= "1973-01") & (d.index <= "1975-12"))
    tests = {n: t_gap(x["real"], x["inflation"] >= 0.06) for n, x in (("all", d), ("post", post), ("since 1977", d.loc["1977":]), ("without", d[~skip]))}
    facts["t-values below against above 6%"] = {n: r(v, 1) for n, v in tests.items()}
    sizes = {n: x.groupby("group", observed=False).size() for n, x in (("all", d), ("post", post))}
    bars = lambda t: [{"name": "Before inflation", "data": values(t["nominal"])}, {"name": "After inflation", "data": values(t["real"])}]
    out["ifs-groups"] = {
        "type": "tabs",
        "title": "Return on US shares by rate of inflation",
        "subtitle": "Average total return over 12 months, grouped by consumer price inflation over the same 12 months, United States, to December 2025",
        "note": [BUILD, f"The six groups have {sizes['all'].min()} to {sizes['all'].max()} windows since 1872, and {sizes['post'].min()} to {sizes['post'].max()} since 1946. The first group since 1946 is small and comes from five stretches: 1949 to 1950, 1954, 1955, 2009 and 2015.",
                 f"The difference between the windows below and above 6% has a t-value of {tests['all']:.1f} since 1872 and {tests['post']:.1f} since 1946, with Newey-West errors over 24 months because the windows overlap."],
        "source": SOURCE,
        "tabs": [{"type": "bar", "label": label, "title": title, "x": LABELS, "format": "percent", "series": bars(table[key])}
                 for label, title, key in (("Since 1872", "12-month windows ending January 1872 to December 2025", "all"), ("Since 1946", "12-month windows ending January 1946 to December 2025", "post"))],
    }
    facts["average"] = {n: (r(x["real"].mean()), r(x["nominal"].mean()), r(x["inflation"].mean()), len(x)) for n, x in (("all", d), ("post", post))}
    facts["months below 0 since 1946 by year"] = post[post["inflation"] < 0].groupby(lambda m: m[:4]).size().to_dict()

    # yearly returns in 16 countries
    history = Economics(start_date="1870-01-01", end_date="2020-12-31")
    nominal, real, bonds = (history.get_long_run_asset_returns(asset_class=a, real=k, accept_licence=True).astype(float) for a, k in (("equity", False), ("equity", True), ("bonds", True)))
    for frame in (nominal, real, bonds):
        frame.index = [int(str(y)[:4]) for y in frame.index]
    inflation = (1 + nominal) / (1 + real) - 1
    world = pd.DataFrame({"real": real.stack(), "inflation": inflation.stack(), "bond": bonds.stack(), "change": (inflation - inflation.shift(1)).stack()}).dropna(subset=["real", "inflation", "bond"])
    world["group"] = pd.cut(world["inflation"], WORLD_EDGES, right=False, labels=WORLD_LABELS)

    # 2. direction
    def direction(x, how):
        x = x.dropna(subset=["change"])
        high, up = x["inflation"] >= 0.04, x["change"] > 0
        cells = {"Below 4%, falling": ~high & ~up, "Below 4%, rising": ~high & up, "Above 4%, falling": high & ~up, "Above 4%, rising": high & up}
        return {k: (r(getattr(x.loc[m, "real"], how)()), int(m.sum())) for k, m in cells.items()}
    us, sixteen = direction(d, "mean"), direction(world, "mean")
    moved = d.dropna(subset=["change"]).query("inflation >= 0.04")
    moved_world = world.dropna(subset=["change"]).query("inflation >= 0.04")
    gap_us, gap_world = t_gap(moved["real"], moved["change"] > 0), t_gap_by_year(moved_world["real"], moved_world["change"] > 0)
    facts["t-values rising against falling above 4%"] = {"US": r(gap_us, 1), "16": r(gap_world, 1)}
    facts["direction"] = {"US": us, "US post": direction(post, "mean"), "US median": direction(d, "median"), "16": sixteen, "16 median": direction(world, "median")}
    out["ifs-direction"] = {
        "type": "tabs",
        "title": "Return on shares by level and direction of inflation",
        "subtitle": "Average total return after inflation over 12 months, by whether inflation was above 4% and higher or lower than a year earlier",
        "note": ["Rising means that inflation over the 12 months was higher than over the 12 months before them. US windows start every month and overlap. The second tab pools calendar years of all 16 countries, each with the same weight.",
                 f"Above 4%, the difference between rising and falling inflation has a t-value of {gap_us:.1f} in the United States (Newey-West errors over 24 months) and {gap_world:.1f} in the 16 markets (errors clustered by year)."],
        "source": f"{SOURCE}; {SOURCE_JST}",
        "tabs": [{"type": "bar", "label": label, "title": title, "x": list(cells), "format": "percent", "cards": False, "series": [{"name": "Return after inflation", "data": [v[0] for v in cells.values()]}]}
                 for label, title, cells in (("United States", "12-month windows ending January 1873 to December 2025", us), ("16 markets", "Calendar years, 1871 to 2020", sixteen))],
    }

    # 3. parts of the return
    parts, parts_cape = ["Dividends", "Earnings growth", "Change in P/E"], ["Dividends", "Growth of ten-year earnings", "Change in CAPE"]
    later = post[post["inflation"] >= 0].groupby("group", observed=True)[parts + ["Real return"]].mean()
    longer = d.loc["1882-01":].groupby("group", observed=True)[parts_cape + ["Real return"]].mean()
    facts["parts"], facts["parts cape"] = later.round(4).to_dict("index"), longer.round(4).to_dict("index")
    facts["parts deflation post"] = post[post["inflation"] < 0][parts + ["Real return"]].mean().round(4).to_dict()
    out["ifs-parts"] = {
        "type": "tabs",
        "title": "Parts of the return on US shares by rate of inflation",
        "subtitle": "Average contribution to the log total return after inflation over 12 months, United States, to December 2025",
        "note": ["The three parts add up to the return after inflation, measured in logs, so they differ a little from the percentages in the first chart.",
                 "First tab: earnings over the past 12 months. Months with falling prices are left out, because the collapse and recovery of earnings in 2008 and 2009 decides that group. Second tab: earnings averaged over ten years, which move slowly, so more of each move in the share price counts as a change in valuation."],
        "source": SOURCE,
        "tabs": [{"type": "bar", "label": label, "title": title, "x": list(t.index), "format": "percent", "series": [{"name": c, "data": values(t[c])} for c in cols]}
                 for label, title, t, cols in (("Earnings of 12 months", "Trailing earnings and P/E, 12-month windows ending 1946 to 2025", later, parts), ("Earnings of ten years", "Ten-year average earnings and CAPE, 12-month windows ending 1882 to 2025", longer, parts_cape))],
    }
    start, end = shiller.loc["1966-01"], shiller.loc["1982-07"]
    facts["1966-01 to 1982-07"] = (end / start).round(3).to_dict() | {"P/E start, end": (r(start["P/E"], 1), r(end["P/E"], 1))}

    # 4. horizon
    wealth, level = log(real_index * prices), log(prices)
    slopes = {}
    for name, first in (("1871 to 2025", "1871-01"), ("1946 to 2025", "1946-01")):
        w, p = wealth.loc[first:], level.loc[first:]
        for years in range(1, 31):
            pair = pd.DataFrame({"r": w.diff(12 * years) / years, "i": p.diff(12 * years) / years}).dropna()
            slopes.setdefault(name, {})[years] = np.polyfit(pair["i"], pair["r"], 1)[0]
            if years in (1, 5, 10, 20, 30):
                facts[f"horizon {name} {years}"] = {"slope": r(slopes[name][years], 2), "R2": r(pair.corr().iloc[0, 1] ** 2, 3), "beat prices": r((pair["r"] > pair["i"]).mean(), 4), "n": len(pair), "lowest": (pair["r"] - pair["i"]).idxmin()}
    out["ifs-horizon"] = {
        "type": "line",
        "title": "Change in the return on US shares per point of inflation",
        "subtitle": "Slope of the total return before inflation on consumer price inflation over the same period, both in % a year, by length of the period in years",
        "xname": "Years",
        "x": [str(y) for y in range(1, 31)],
        "series": [{"name": n, "data": values(v.values(), 3)} for n, v in slopes.items()],
        "format": "ratio",
        "note": ["A slope of 1 means that the return rises one for one with inflation, which is a full hedge. At 0 the return before inflation doesn't respond at all, and below 0 it falls when inflation rises.",
                 "Each slope comes from a regression on all periods of that length, starting every month. Long periods overlap almost completely: the data since 1946 has fewer than three separate periods of 30 years."],
        "source": SOURCE,
    }

    # 5. other markets
    by_group = world.groupby("group", observed=False)[["real", "bond"]]
    facts["world"] = {"median": by_group.median().round(4).to_dict("index"), "mean": by_group.mean().round(4).to_dict("index"), "n": world.groupby("group", observed=False).size().to_dict(), "loss": world.groupby("group", observed=False)["real"].apply(lambda v: r((v < 0).mean(), 3)).to_dict(), "total": len(world)}
    facts["world without US"] = world[world.index.get_level_values(1) != "United States"].groupby("group", observed=False)["real"].median().round(4).to_dict()
    points = []
    for country in real:
        a, b = real[country].loc[1950:2020].dropna(), inflation[country].loc[1950:2020].dropna()
        points.append({"name": country, "x": r(per_year(b)), "y": r(per_year(a)), "pos": {"Denmark": "left", "Norway": "left", "Netherlands": "right", "United Kingdom": "left", "Australia": "right", "Italy": "bottom", "Finland": "right", "France": "bottom"}.get(country, "top")})
    scatter = pd.DataFrame(points)
    facts["countries"] = {p["name"]: (p["x"], p["y"]) for p in points}
    facts["countries corr"] = {"all": r(scatter["x"].corr(scatter["y"]), 2), "without Portugal": r(scatter[scatter["name"] != "Portugal"][["x", "y"]].corr().iloc[0, 1], 2)}
    out["ifs-markets"] = {
        "type": "tabs",
        "title": "Shares, bonds and inflation in 16 markets",
        "subtitle": "Domestic shares and government bonds, yearly total returns in local currency after inflation",
        "note": [f"First tab: {len(world):,} country-years, pooled. It shows medians, because a few years of hyperinflation pull the averages of the last groups far down.",
                 "Second tab: compound averages over 1950 to 2020 for each country."],
        "source": SOURCE_JST,
        "tabs": [
            {"type": "bar", "label": "By inflation", "title": "Median return after inflation by inflation in the year, 1871 to 2020", "x": WORLD_LABELS, "format": "percent",
             "series": [{"name": "Shares", "data": values(by_group.median()["real"])}, {"name": "Government bonds", "data": values(by_group.median()["bond"])}]},
            {"type": "scatter", "label": "By country", "title": "Average per year, 1950 to 2020", "xname": "Inflation", "yname": "Return on shares after inflation", "xformat": "percent", "yformat": "percent", "points": points},
        ],
    }

    # checks
    x = d[~skip]
    facts["without 1917-19 and 1973-75"] = x.groupby("group", observed=False)["real"].mean().round(4).to_dict() | {"above 6%": r(x.loc[x["inflation"] >= 0.06, "real"].mean())}
    facts["1977 to 2025"] = {t: (r(d.loc["1977":].query("inflation < @t")["real"].mean()), r(d.loc["1977":].query("inflation >= @t")["real"].mean())) for t in (0.04, 0.06)}
    facts["to 1976"] = {t: (r(d.loc["1946":"1976-12"].query("inflation < @t")["real"].mean()), r(d.loc["1946":"1976-12"].query("inflation >= @t")["real"].mean())) for t in (0.04, 0.06)}
    high = d["inflation"] >= 0.06
    runs = (high != high.shift()).cumsum()[high]
    facts["runs above 6% since 1946"] = [(g.index[0], g.index[-1], len(g), r(d.loc[g.index, "real"].mean(), 3)) for _, g in d[high].groupby(runs) if g.index[-1] >= "1946"]
    deep = d[d["inflation"] < -0.05]["real"]
    facts["prices down more than 5%"] = {"mean": r(deep.mean()), "sd": r(deep.std()), "min": (deep.idxmin(), r(deep.min())), "max": (deep.idxmax(), r(deep.max())), "n": len(deep)}
    facts["calendar"] = {y: {c: r(d.loc[f"{y}-12", c], 3) for c in ("inflation", "nominal", "real", "bond")} for y in (1974, 1979, 1980, 2021, 2022)}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
