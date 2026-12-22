"""The charts of /articles/housing-vs-stocks.

Writes assets/data/article-charts/housing-vs-stocks.json and nothing else.

- The yearly total returns after inflation on housing (rents after running costs and depreciation included) and
  on shares (dividends reinvested) of sixteen countries in the Jorda-Schularick-Taylor Macrohistory Database,
  1870 to 2020 (`Economics.get_long_run_asset_returns(asset_class=..., real=True)`).

Only years in which a country has both a housing and a share return are used, so that the two are always compared
over the same years. A period result counts a country only when it has at least 20 such years in the period
(at least 8 of the 10 years of a decade).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/housing-vs-stocks.py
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

SLUG = "housing-vs-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
JST = "Jordà, Schularick and Taylor, Macrohistory Database (R6), returns after inflation, data to 2020"
LICENCE = "The Macrohistory Database is used under its non-commercial licence (CC BY-NC-SA 4.0). It ends in 2020."


def r(values, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def compounded(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1 if len(returns) else np.nan


def unsmooth(returns):
    # Geltner (1993): take out the part of each year's return that repeats the last one (no change when it doesn't)
    returns = returns.dropna()
    smoothing = max(returns.autocorr(), 0)
    return ((returns - smoothing * returns.shift(1)) / (1 - smoothing)).dropna()


def load():
    economics = Economics(start_date="1870-01-01", end_date="2020-12-31")
    data = {}
    for name in ["housing", "equity"]:
        frame = economics.get_long_run_asset_returns(asset_class=name, real=True, accept_licence=True, rounding=None).astype(float)
        frame.index = [int(str(year)[:4]) for year in frame.index]
        data[name] = frame
    both = data["housing"].notna() & data["equity"].notna()
    return data["housing"].where(both), data["equity"].where(both)


def period(housing, shares, start, end, minimum=20):
    h, s = housing.loc[start:end], shares.loc[start:end]
    keep = h.notna().sum() >= minimum
    h, s = h.loc[:, keep], s.loc[:, keep]
    return h.apply(compounded), s.apply(compounded)


def main():
    housing, shares = load()
    facts, charts = {}, {}
    names = {"United Kingdom": "UK", "United States": "US", "Netherlands": "Netherlands", "Switzerland": "Switzerland"}

    # 1. Return per year, compounded over each country's years
    h_rate, s_rate = housing.apply(compounded), shares.apply(compounded)
    order = (h_rate - s_rate).sort_values(ascending=False).index
    pooled_h, pooled_s = housing.stack(), shares.stack()
    facts.update(pooled_mean_housing=pooled_h.mean(), pooled_mean_shares=pooled_s.mean(), observations=len(pooled_h),
                 median_housing=h_rate.median(), median_shares=s_rate.median(), housing_ahead=int((h_rate > s_rate).sum()),
                 years=housing.notna().sum().to_dict(), first_year=housing.apply(lambda c: c.first_valid_index()).to_dict(),
                 rates=pd.DataFrame({"housing": h_rate, "shares": s_rate}).round(4).to_dict("index"))
    charts["hvs-returns"] = {
        "type": "bar",
        "title": "Return per year on housing and shares by country",
        "subtitle": "Compounded real total return per year, after inflation, over the years each country has both, 1871 to 2020",
        "source": JST,
        "note": [
            f"Housing returns are house price changes plus rents after maintenance, other running costs and depreciation; share returns include reinvested dividends. Both are before taxes and the costs of buying and selling. Averaged over every country and year, rather than compounded, housing returned {pooled_h.mean():.1%} a year and shares {pooled_s.mean():.1%}.",
            f"Each country counts the years in which both returns exist: from 73 years in Portugal (from 1948) to 150 in France. Countries are sorted by how far housing was ahead. {LICENCE}",
        ],
        "x": [names.get(c, c) for c in order],
        "series": [
            {"name": "Housing", "data": r(h_rate[order].values)},
            {"name": "Shares", "data": r(s_rate[order].values)},
        ],
        "format": "percent",
    }

    # 2. Swings: volatility and the share of years with a loss
    h_vol, s_vol = housing.std(), shares.std()
    h_loss, s_loss = (housing < 0).sum() / housing.notna().sum(), (shares < 0).sum() / shares.notna().sum()
    corr = pd.Series({c: housing[c].corr(shares[c]) for c in housing})
    corr_before = pd.Series({c: housing.loc[:1949, c].corr(shares.loc[:1949, c]) for c in housing if housing.loc[:1949, c].count() >= 20})
    corr_after = pd.Series({c: housing.loc[1950:, c].corr(shares.loc[1950:, c]) for c in housing})
    order2 = s_vol.sort_values(ascending=False).index
    facts.update(median_vol_housing=h_vol.median(), median_vol_shares=s_vol.median(), vol_ratio=(h_vol / s_vol).median(),
                 housing_vol_below_shares=int((h_vol < s_vol).sum()),
                 median_loss_housing=h_loss.median(), median_loss_shares=s_loss.median(),
                 falls_over_20_housing=int((housing < -0.2).sum().sum()), falls_over_20_shares=int((shares < -0.2).sum().sum()),
                 worst_housing=housing.min().median(), worst_shares=shares.min().median(),
                 corr_median=corr.median(), corr_before_1950=corr_before.median(), corr_after_1950=corr_after.median(),
                 corr_before_n=len(corr_before))
    charts["hvs-swings"] = {
        "type": "tabs",
        "title": "Swings of housing and share returns by country",
        "subtitle": "Yearly real total returns, after inflation, over the years each country has both, 1871 to 2020",
        "source": JST,
        "note": [
            f"Volatility is the standard deviation of the yearly returns. A year with a loss is a year in which the return after inflation was below zero.",
            f"In all {len(pooled_h):,} country-years shares lost more than a fifth {int((shares < -0.2).sum().sum())} times, housing {int((housing < -0.2).sum().sum())} times.",
            f"The correlation between the housing and share returns, from minus 1 to 1, was {corr_before.median():.1f} in the typical country before 1950 and close to zero after it. Before 1950 it counts the {len(corr_before)} countries with at least 20 years of both returns; Japan, Italy and Portugal have fewer.",
        ],
        "tabs": [
            {"label": "Volatility", "type": "bar", "x": [names.get(c, c) for c in order2],
             "series": [{"name": "Housing", "data": r(h_vol[order2].values)}, {"name": "Shares", "data": r(s_vol[order2].values)}],
             "format": "percent"},
            {"label": "Years with a loss", "type": "bar", "x": [names.get(c, c) for c in order2],
             "series": [{"name": "Housing", "data": r(h_loss[order2].values)}, {"name": "Shares", "data": r(s_loss[order2].values)}],
             "format": "percent"},
        ],
    }

    # 3. Decade by decade: median country, compounded within the decade
    decades, dh, ds, counts = [], [], [], []
    for start in range(1870, 2020, 10):
        h, s = housing.loc[start:start + 9], shares.loc[start:start + 9]
        keep = h.notna().sum() >= 8
        if keep.sum() < 8:
            continue
        decades.append(f"{start}s")
        dh.append(h.loc[:, keep].apply(compounded).median())
        ds.append(s.loc[:, keep].apply(compounded).median())
        counts.append(int(keep.sum()))
    periods = {}
    for label, (start, end) in {"1870 to 1949": (1870, 1949), "1950 to 2020": (1950, 2020), "1980 to 2020": (1980, 2020), "1870 to 1979": (1870, 1979)}.items():
        ph, ps = period(housing, shares, start, end)
        periods[label] = {"housing": ph.median(), "shares": ps.median(), "housing_ahead": int((ph > ps).sum()), "countries": len(ph),
                          "pooled_housing": housing.loc[start:end].stack().mean(), "pooled_shares": shares.loc[start:end].stack().mean()}
    facts.update(decades=dict(zip(decades, zip(np.round(dh, 4), np.round(ds, 4), counts))), periods=periods)
    charts["hvs-decades"] = {
        "type": "bar",
        "title": "Return per year on housing and shares by decade",
        "subtitle": "Compounded real total return per year within each decade, after inflation, typical (median) country, 1900s to 2010s",
        "source": JST,
        "note": [
            f"Each decade counts the countries with at least 8 of its 10 years of both returns: {min(counts)} to {max(counts)} countries. The decade of the 2020s, with one year of data, is left out.",
            "The typical country is the median of the countries counted in each decade, so it can be a different country for housing and for shares.",
            f"Over longer periods, housing was ahead in {periods['1870 to 1949']['housing_ahead']} of the {periods['1870 to 1949']['countries']} countries with at least 20 years of both returns before 1950, and shares in {periods['1980 to 2020']['countries'] - periods['1980 to 2020']['housing_ahead']} of the {periods['1980 to 2020']['countries']} from 1980 to 2020.",
        ],
        "x": decades,
        "series": [{"name": "Housing", "data": r(dh)}, {"name": "Shares", "data": r(ds)}],
        "format": "percent",
    }

    # 4. Where it misleads: smoothing and costs
    h_uns = pd.Series({c: unsmooth(housing[c]).std() for c in housing})
    autocorr = pd.DataFrame({"housing": housing.apply(lambda c: c.dropna().autocorr()), "shares": shares.apply(lambda c: c.dropna().autocorr())})
    gap = h_rate - s_rate
    costs = {}
    for cost in [0.0, 0.01, 0.02]:
        rate = (housing - cost).apply(compounded)
        costs[cost] = {"ahead": int((rate > s_rate).sum()), "median_gap": (rate - s_rate).median()}
    gap_1 = (housing - 0.01).apply(compounded) - s_rate
    gap_2 = (housing - 0.02).apply(compounded) - s_rate
    facts.update(unsmoothed_median=h_uns.median(), unsmoothed_below_shares=int((h_uns < s_vol).sum()),
                 unsmoothed_ratio=(h_uns / s_vol).median(), autocorr_median=autocorr.median().to_dict(),
                 negative_autocorr=autocorr.index[autocorr["housing"] < 0].tolist(), costs=costs,
                 us=dict(housing=h_rate["United States"], shares=s_rate["United States"], first=int(housing["United States"].first_valid_index())))
    order3 = gap.sort_values(ascending=False).index
    charts["hvs-checks"] = {
        "type": "tabs",
        "title": "Housing returns corrected for smoothing and costs",
        "subtitle": "Yearly real total returns, after inflation, over the years each country has both, 1871 to 2020",
        "source": JST,
        "note": [
            f"A house price index is an average of sales or valuations over the year, so one year's return partly repeats the last: the correlation of each year with the year before was {autocorr['housing'].median():.2f} for housing in the typical country and {autocorr['shares'].median():.2f} for shares. The unsmoothed returns take that repeated part out (David Geltner's method, in Data and method). Australia, Italy and the US, where the correlation is below zero, are left as measured.",
            "The costs are taken off every year's housing return and nothing off shares. The database's authors put the yearly cost of buying and selling at under 1 point for housing and about the same for shares, and property taxes at under 1 point a year more for housing. One point is their net extra cost for housing; two points loads all of housing's trading costs on top, with none for shares.",
        ],
        "tabs": [
            {"label": "Smoothing", "type": "bar", "x": [names.get(c, c) for c in order2],
             "series": [{"name": "Measured", "data": r(h_vol[order2].values)},
                        {"name": "Unsmoothed", "data": r(h_uns[order2].values)},
                        {"name": "Shares", "data": r(s_vol[order2].values)}],
             "format": "percent"},
            {"label": "Gap after costs", "type": "bar", "x": [names.get(c, c) for c in order3],
             "series": [{"name": "Before costs", "data": r(gap[order3].values)},
                        {"name": "After 1 point", "data": r(gap_1[order3].values)},
                        {"name": "After 2 points", "data": r(gap_2[order3].values)}],
             "format": "percent"},
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=lambda v: float(v) if isinstance(v, (np.floating, np.integer)) else str(v)))


if __name__ == "__main__":
    main()
