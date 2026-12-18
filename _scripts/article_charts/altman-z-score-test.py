"""The charts of /articles/altman-z-score-test.

Writes assets/data/article-charts/altman-z-score-test.json and nothing else. The members of the S&P 500 at every
month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are those of
/articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine). The Altman Z-Score of every company that was ever a member comes from
`toolkit.models.get_altman_z_score` (the original 1968 model and the non-manufacturing Z''-Score), with the sector
from `Toolkit.get_profile`, and is kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/altman-z-score-test.py

The scores are yearly (fiscal years 1990 to 2024). Each score counts from 1 May of the next year, when the annual
report of almost every company is out, for a company that was a member at the end of April and has prices in the
month before (so a later company with a reused symbol is not counted). Banks, insurers, other financial companies,
real estate and utilities are left out. A collapse is a fall of 80% or more in the total return within the two
years after that date; the year after gives the return against the equally weighted average member.
"""

import glob
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "altman-z-score-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("ALZ_CACHE", "/root/.cache/website-tools/altman-z-score"))
RETURNS_CACHE = Path(os.environ.get("ALZ_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate", "Utilities"]
ZONES = ["Distress", "Grey", "Safe"]


def load_scores(tickers):
    """The Altman Z-Score (original and non-manufacturing) and the profile of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "z").mkdir(parents=True, exist_ok=True)
    original, non_manufacturing, profiles = [], [], []
    for i in range(0, len(tickers), 40):
        path = CACHE / "z" / f"z_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({
                "original": toolkit.models.get_altman_z_score(method="original"),
                "non-manufacturing": toolkit.models.get_altman_z_score(method="non-manufacturing"),
                "profile": toolkit.get_profile(),
            }, path)
        result = pd.read_pickle(path)
        original.append(result["original"])
        non_manufacturing.append(result["non-manufacturing"])
        profiles.append(result["profile"].T)

    def score(frames, name):
        frame = pd.concat(frames)
        frame = frame[~frame.index.duplicated()].xs(name, level=1)
        frame.columns = [int(str(c)) for c in frame.columns]
        return frame

    profiles = pd.concat(profiles)
    return (score(original, "Altman Z-Score"), score(non_manufacturing, "Altman Z-Score"),
            profiles[~profiles.index.duplicated()]["Sector"])


def load_returns():
    """Daily returns of every member, kept after it left the index, with the price errors of the lottery article removed."""
    parts = [pd.read_pickle(path)["Return"] for path in sorted(glob.glob(str(RETURNS_CACHE / "returns_*.pkl")))]
    returns = pd.concat(parts, axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    if hasattr(returns.index, "to_timestamp"):
        returns.index = returns.index.to_timestamp()
    returns = returns.loc["1989-12-01":"2025-12-31"]
    month = returns.index.to_period("M")
    big = returns.abs() > 0.25
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3  # a jump after a stale week
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1  # a jump undone within a week
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
    returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
    flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3  # illiquid or wrong listing
    returns = returns.where(~flat.loc[month].set_axis(returns.index))
    returns = returns.drop(columns=[t for t in ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"] if t in returns.columns])
    for day, ticker in [("1997-02-19", "VZ"), ("1995-05-22", "AN")]:
        returns.loc[day, ticker] = np.nan
    return returns


def build_study():
    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    returns = load_returns()
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    z, z2, sector = load_scores(tickers)

    # the equally weighted average member each day (members at the end of the month before)
    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)

    rows = []
    for year in range(1990, 2025):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        for ticker in members.get(f"{year + 1}-04", []):
            if ticker not in z.index or ticker not in returns.columns or year not in z.columns or pd.isna(z.at[ticker, year]):
                continue
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker):
                continue
            if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a reused symbol
                continue
            two_years = returns[ticker].iloc[i : i + 504]
            last = two_years.last_valid_index()
            path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
            worst = min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan
            one_year = len(returns) - i >= 252
            own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Z": z.at[ticker, year],
                "Z''": z2.at[ticker, year] if ticker in z2.index else np.nan, "Worst": worst,
                "Return": own, "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
            })
    study = pd.DataFrame(rows)
    study["Zone"] = pd.cut(study["Z"], [-np.inf, 1.81, 2.99, np.inf], labels=ZONES, right=False)
    study["Zone Z''"] = pd.cut(study["Z''"], [-np.inf, 1.10, 2.60, np.inf], labels=ZONES, right=False)
    study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
    return study, members, returns


def main():
    study, members, returns = build_study()
    sample = study[~study["Sector"].isin(LEFT_OUT)]
    tested = sample[sample["Collapse"].notna()].copy()
    tested["Collapse"] = tested["Collapse"].astype(bool)

    by_zone = tested.groupby("Zone", observed=True)["Collapse"].mean()
    tested["Tenth"] = pd.qcut(tested["Z"], 10, labels=False)
    by_tenth = tested.groupby("Tenth")["Collapse"].mean()
    zone_share = sample.groupby("Year")["Zone"].value_counts(normalize=True).unstack()[ZONES]
    collapses = tested[tested["Collapse"]].groupby(["Year", "Zone"], observed=True).size().unstack().reindex(range(1990, 2023)).reindex(columns=ZONES).fillna(0)
    paid = sample[sample["Return"].notna()].assign(Excess=lambda d: d["Return"] - d["Average"])
    by_year = paid.groupby(["Year", "Zone"], observed=True)["Excess"].mean().unstack()
    gap = by_year["Distress"] - by_year["Safe"]
    every = study[~study["Sector"].isin(["Financial Services", "Real Estate"])]
    sectors = every.groupby("Sector")["Zone"].apply(lambda s: (s == "Distress").mean()).sort_values()

    tested["Zone Z''"] = tested["Zone Z''"].astype(str)
    stats = {
        "company-years": len(tested), "companies": tested["Ticker"].nunique(), "collapses": int(tested["Collapse"].sum()),
        "companies collapsed": tested.loc[tested["Collapse"], "Ticker"].nunique(),
        "rate": round(tested["Collapse"].mean(), 4), "by zone": by_zone.round(4).to_dict(),
        "share in zone": tested["Zone"].value_counts(normalize=True).round(4).to_dict(),
        "collapses by zone": tested.loc[tested["Collapse"], "Zone"].value_counts(normalize=True).round(3).to_dict(),
        "by tenth": by_tenth.round(4).tolist(),
        "to 2007": tested[tested["Year"] <= 2007].groupby("Zone", observed=True)["Collapse"].mean().round(4).to_dict(),
        "from 2008": tested[tested["Year"] >= 2008].groupby("Zone", observed=True)["Collapse"].mean().round(4).to_dict(),
        "Z'' by zone": tested.groupby("Zone Z''")["Collapse"].mean().round(4).to_dict(),
        "Z'' collapses in distress": round((tested.loc[tested["Collapse"], "Zone Z''"] == "Distress").mean(), 3),
        "collapses 2006-2007 and 2017-2018": int(collapses.loc[[2006, 2007, 2017, 2018]].sum().sum()),
        "return": paid.groupby("Zone", observed=True)[["Return", "Average", "Excess"]].mean().round(4).to_dict(),
        "volatility": paid.groupby("Zone", observed=True)["Return"].std().round(4).to_dict(),
        "distress minus safe per year": round(gap.mean(), 4), "t": round(gap.mean() / gap.std() * np.sqrt(len(gap)), 2),
        "years": len(gap), "zone share": zone_share["Distress"].round(3).to_dict(), "sectors": sectors.round(3).to_dict(),
        "sample per year": sample.groupby("Year").size().to_dict(),
        "member coverage": {y: round(np.mean([sum(t in returns.columns and returns[t].loc[f"{y}-12"].notna().any() for t in members[f"{y}-12"]) / len(members[f"{y}-12"])]), 3) for y in (1990, 2000, 2005, 2010, 2019)},
        "Ford": study.loc[study["Ticker"] == "F", ["Year", "Z", "Worst"]].set_index("Year").loc[2004:2008].round(3).to_dict(),
    }
    print(json.dumps(stats, indent=1, default=str))

    to2007 = tested[tested["Year"] <= 2007].groupby("Zone", observed=True)["Collapse"].mean()
    from2008 = tested[tested["Year"] >= 2008].groupby("Zone", observed=True)["Collapse"].mean()
    z2zone = tested.groupby("Zone Z''")["Collapse"].mean()
    z2share = (tested.loc[tested["Collapse"], "Zone Z''"] == "Distress").mean()
    share_distress = (tested.loc[tested["Collapse"], "Zone"] == "Distress").mean()
    years = [str(y) for y in zone_share.index]
    charts = {}
    charts["alz-zones"] = {
        "title": "S&P 500 companies by Altman Z-Score zone",
        "subtitle": "share of the non-financial members, utilities left out, by zone of the score on the annual accounts, fiscal years 1990 to 2024",
        "source": SOURCE, "type": "line", "format": "percent", "x": years,
        "series": [{"name": z, "data": [round(v, 4) for v in zone_share[z]]} for z in ZONES],
        "markers": [{"x": "2002", "label": "Dot-com crash"}, {"x": "2008", "label": "Financial crisis"}],
        "note": [
            "Distress zone: a score below 1.81, safe zone: 2.99 or more, grey zone: in between (Altman, 1968). The score uses the share price at the end of the fiscal year, so a market fall pushes companies down.",
            f"The sample grows from {sample[sample['Year'] == 1990].shape[0]} companies in 1990 to {sample[sample['Year'] == 2024].shape[0]} in 2024, because the data has no prices or accounts for many members of the 1990s.",
        ],
    }
    charts["alz-collapse"] = {
        "title": "Collapses by Altman Z-Score",
        "type": "tabs",
        "tabs": [
            {"label": "By zone", "title": "Collapses by Altman Z-Score zone",
             "subtitle": "share of companies whose shares fell 80% or more within two years of the score, S&P 500 non-financial members, utilities left out, fiscal years 1990 to 2022",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": ZONES,
             "series": [{"name": "Fell 80% or more", "data": [round(by_zone[z], 4) for z in ZONES]}]},
            {"label": "By tenth of the score", "title": "Collapses by tenth of the Altman Z-Score",
             "subtitle": "share of companies whose shares fell 80% or more within two years, from the lowest tenth of scores to the highest, fiscal years 1990 to 2022",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1,
             "x": ["Lowest"] + [str(k) for k in range(2, 10)] + ["Highest"],
             "series": [{"name": "Fell 80% or more", "data": [round(v, 4) for v in by_tenth]}]},
        ],
        "note": [
            f"A collapse is a fall of 80% or more in the share price with dividends at any point in the two years after 1 May of the year after the fiscal year, when the annual report is out. A company that stopped trading counts at its last price. {int(tested['Collapse'].sum())} collapses in {len(tested):,} company-years.",
            "The highest tenth of scores includes companies valued very highly at the end of the 1990s, whose market value lifted the score just before the technology shares fell.",
            f"Scores up to 2007: {to2007['Distress']:.1%} of distress-zone and {to2007['Safe']:.1%} of safe-zone companies collapsed; from 2008: {from2008['Distress']:.1%} and {from2008['Safe']:.1%}. With the non-manufacturing Z''-Score (cut-offs 1.10 and 2.60): {z2zone['Distress']:.1%} and {z2zone['Safe']:.1%}, with {z2share:.0%} of the collapses in its distress zone, against {share_distress:.0%} for the original score.",
        ],
    }
    charts["alz-years"] = {
        "title": "Collapses by year of the Altman Z-Score",
        "subtitle": "number of companies whose shares fell 80% or more within two years, by fiscal year of the score and its zone, S&P 500 non-financial members, utilities left out, 1990 to 2022",
        "source": SOURCE, "type": "bar", "stack": True, "format": "count", "x": [str(y) for y in collapses.index],
        "series": [{"name": z, "data": [int(v) for v in collapses[z]]} for z in ZONES],
        "note": ["The two years after a score of fiscal year 2006 or 2007 include the fall of 2008 and early 2009, those after 2017 or 2018 the fall of March 2020."],
    }
    ret = paid.groupby("Zone", observed=True)[["Return", "Average"]].mean()
    vol = paid.groupby("Zone", observed=True)["Return"].std()
    charts["alz-returns"] = {
        "title": "Return in the year after the Altman Z-Score",
        "type": "tabs",
        "tabs": [
            {"label": "Return", "title": "Return in the year after the score, by zone",
             "subtitle": "average return with dividends over the year from 1 May after the fiscal year, against the equally weighted average member over the same year, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": ZONES,
             "series": [{"name": "Zone", "data": [round(ret.loc[z, "Return"], 4) for z in ZONES]},
                        {"name": "Average member", "data": [round(ret.loc[z, "Average"], 4) for z in ZONES]}]},
            {"label": "Spread of returns", "title": "Spread of returns in the year after the score, by zone",
             "subtitle": "standard deviation of the one-year returns with dividends of the companies in each zone, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": ZONES,
             "series": [{"name": "Standard deviation", "data": [round(vol[z], 4) for z in ZONES]}]},
        ],
        "note": [
            f"The average member differs per zone because companies with low scores were more common in some years than in others. Averaged per year, the distress zone beat the safe zone by {gap.mean() * 100:.1f} percentage points a year over {len(gap)} years (t-value {gap.mean() / gap.std() * np.sqrt(len(gap)):.1f}), a difference that could be chance.",
        ],
    }
    charts["alz-sectors"] = {
        "title": "Share of S&P 500 companies in the distress zone, by sector",
        "subtitle": "share of company-years with an Altman Z-Score below 1.81, non-financial members, fiscal years 1990 to 2024",
        "source": SOURCE, "type": "hbar", "format": "percent", "digits": 0, "highlight": 0,
        "x": list(sectors.index[::-1]), "series": [{"name": "In the distress zone", "data": [round(v, 4) for v in sectors.values[::-1]]}],
        "note": ["Sectors are those of the company profile. Utilities have large fixed assets and low sales against them, so the sales term of the score stays low."],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))


if __name__ == "__main__":
    main()
