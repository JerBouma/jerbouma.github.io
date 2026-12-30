"""The charts of /articles/merton-distance-to-default.

Writes assets/data/article-charts/merton-distance-to-default.json and nothing else. The members of the S&P 500 at every
month-end (December 1989 to November 2025) and the daily prices adjusted for splits and dividends are those of
/articles/equal-weight-sp500, kept in PRICES_CACHE. The Altman Z-Score and the company profiles are those of
/articles/altman-z-score-test (ALTMAN_CACHE), the Ohlson O-Score that of /articles/ohlson-o-score-test (OHLSON_CACHE).
The Merton distance to default, solved and naive, of every company that was ever a member comes from
`toolkit.models.get_merton_distance_to_default` and is kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/merton-distance-to-default.py

The sample is that of the Ohlson article, so the scores are tested on the same company-years: each score of a fiscal
year counts from 1 May of the next year, for a company that was a member at the end of April and has prices in the
month before, without financial companies, real estate and utilities. A collapse is a fall of 80% or more in the total
return within the two years after that date. A company without debt has no default point and counts as the safest.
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

SLUG = "merton-distance-to-default"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("MDD_CACHE", "/root/.cache/website-tools/merton-dd"))
OHLSON_CACHE = Path(os.environ.get("MDD_OHLSON_CACHE", "/root/.cache/website-tools/ohlson-o-score"))
PRICES_CACHE = Path(os.environ.get("MDD_PRICES_CACHE", "/root/.cache/website-tools/equal-weight"))
ALTMAN_CACHE = Path(os.environ.get("MDD_ALTMAN_CACHE", "/root/.cache/website-tools/altman-z-score"))
SOURCE = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate", "Utilities"]
COEFFICIENTS = {
    "Log of Total Assets": -0.407, "Total Liabilities to Total Assets": 6.03, "Working Capital to Total Assets": -1.43,
    "Current Liabilities to Current Assets": 0.0757, "Negative Equity Indicator": -1.72,
    "Net Income to Total Assets": -2.37, "Funds from Operations to Total Liabilities": -1.83,
    "Negative Income Indicator": 0.285, "Change in Net Income": -0.521,
}
PROFIT_TERMS = ["Net Income to Total Assets", "Funds from Operations to Total Liabilities", "Negative Income Indicator", "Change in Net Income"]
FIFTHS = ["Safest", "2", "3", "4", "Riskiest"]


def load_ohlson(tickers):
    """The Ohlson O-Score and its nine terms of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (OHLSON_CACHE / "o").mkdir(parents=True, exist_ok=True)
    frames = []
    for i in range(0, len(tickers), 40):
        path = OHLSON_CACHE / "o" / f"o_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            pd.to_pickle({"o": toolkit.models.get_ohlson_o_score()}, path)
        frames.append(pd.read_pickle(path)["o"])
    o = pd.concat(frames)
    o = o[~o.index.duplicated()]
    o = o.stack().unstack(level=1)
    o.index = pd.MultiIndex.from_tuples([(t, int(str(y))) for t, y in o.index], names=["Ticker", "Year"])
    return o


def load_altman():
    """The original and non-manufacturing Altman Z-Score and the sector of every ticker."""
    original, non_manufacturing, profiles = [], [], []
    for path in sorted(glob.glob(str(ALTMAN_CACHE / "z" / "z_*.pkl"))):
        result = pd.read_pickle(path)
        if "original" in result:
            original.append(result["original"])
        if "non-manufacturing" in result:
            non_manufacturing.append(result["non-manufacturing"])
        if result.get("profile") is not None:
            profiles.append(result["profile"].T)

    def score(frames):
        frame = pd.concat(frames)
        frame = frame[~frame.index.duplicated()].xs("Altman Z-Score", level=1)
        frame.columns = [int(str(c)) for c in frame.columns]
        frame = frame.stack()
        frame.index.names = ["Ticker", "Year"]
        return frame

    profiles = pd.concat(profiles)
    profiles = profiles[~profiles.index.duplicated()]
    return score(original), score(non_manufacturing), profiles["Sector"]


def load_returns():
    """Daily returns of every member, kept after it left the index, with the price errors of the Altman article removed."""
    prices = pd.concat([pd.read_pickle(path)["Close"] for path in sorted(glob.glob(str(PRICES_CACHE / "prices_*.pkl")))], axis=1)
    prices = prices.loc[:, ~prices.columns.duplicated()].astype(float)
    if hasattr(prices.index, "to_timestamp"):
        prices.index = prices.index.to_timestamp()
    returns = prices.sort_index().pct_change(fill_method=None).loc["1989-12-01":"2025-12-31"]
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
        if ticker in returns.columns:
            returns.loc[day, ticker] = np.nan
    return returns


def build_study():
    members = json.loads((PRICES_CACHE / "members.json").read_text())
    returns = load_returns()
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    z, z2, sector = load_altman()
    o = load_ohlson(tickers)

    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)

    rows = []
    for year in range(1990, 2025):
        i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
        for ticker in members.get(f"{year + 1}-04", []):
            if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or not sector.get(ticker):
                continue
            if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a reused symbol
                continue
            two_years = returns[ticker].iloc[i : i + 504]
            last = two_years.last_valid_index()
            path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
            one_year = len(returns) - i >= 252
            first = returns[ticker].iloc[i : i + 252]
            last_one = first.last_valid_index()
            path_one = (1 + first.fillna(0)).cumprod().loc[:last_one] if last_one is not None else pd.Series(dtype=float)
            rows.append({
                "Ticker": ticker, "Year": year, "Sector": sector[ticker],
                "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
                "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and one_year else np.nan,
                "Return": (1 + first.fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
                "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
            })
    study = pd.DataFrame(rows).set_index(["Ticker", "Year"])
    study = study.join(o).join(z.rename("Z")).join(z2.rename("Z''")).reset_index()
    study = study[~study["Sector"].isin(LEFT_OUT)]
    study = study[study["Ohlson O-Score"].notna() & study["Z"].notna()]
    study["Profit part"] = sum(COEFFICIENTS[t] * study[t] for t in PROFIT_TERMS)
    study["Other part"] = study["Ohlson O-Score"] - study["Profit part"]
    study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
    return study


def load_merton(tickers):
    """The solved and the naive Merton distance to default of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "dd").mkdir(parents=True, exist_ok=True)
    rows = []
    for i in range(0, len(tickers), 40):
        path = CACHE / "dd" / f"dd_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            pd.to_pickle({"merton": toolkit.models.get_merton_distance_to_default(),
                          "naive": toolkit.models.get_merton_distance_to_default(method="naive")}, path)
        result = pd.read_pickle(path)
        merton, naive = (result[k][~result[k].index.duplicated()] for k in ["merton", "naive"])

        def field(frame, name):
            frame = frame.xs(name, level=1)
            frame.columns = [int(str(c)) for c in frame.columns]
            return frame.stack()

        rows.append(pd.DataFrame({
            "Equity Value": field(merton, "Equity Value"), "Equity Volatility": field(merton, "Equity Volatility"),
            "Default Point": field(merton, "Default Point"), "DD": field(merton, "Distance to Default"),
            "Naive DD": field(naive, "Distance to Default"),
        }))
    dd = pd.concat(rows)
    dd = dd[~dd.index.duplicated()]
    dd.index.names = ["Ticker", "Year"]
    return dd


def merton_study():
    members = json.loads((PRICES_CACHE / "members.json").read_text())
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    study = build_study().set_index(["Ticker", "Year"]).join(load_merton(tickers)).reset_index()
    study["Leverage"] = study["Default Point"] / (study["Equity Value"] + study["Default Point"])
    no_debt = (study["Default Point"] == 0) & study["Equity Value"].notna() & study["Equity Volatility"].notna()
    study.loc[no_debt, ["DD", "Naive DD"]] = np.inf  # no default point: the safest
    return study


def year_fifths(frame, column):
    """Fifths within each fiscal year, 0 the safest and 4 the riskiest (a high value is risky)."""
    return frame.groupby("Year")[column].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))


def pooled_fifths(frame, column):
    return pd.qcut(frame[column].rank(method="first"), 5, labels=False)


RISK = {"Merton distance to default": "-DD", "Naive distance to default": "-Naive DD", "Share volatility alone": "Equity Volatility",
        "Debt alone": "Leverage", "Altman Z-Score": "-Z", "Ohlson O-Score": "Ohlson O-Score"}


def r(x, n=4):
    return None if x is None or (isinstance(x, float) and not np.isfinite(x)) else round(float(x), n)


def main():
    study = merton_study()
    for name, column in RISK.items():
        if column.startswith("-"):
            study[column] = -study[column[1:]]
    tested = study[study["Collapse"].notna()].dropna(subset=list(RISK.values())).copy()
    tested["Collapse"] = tested["Collapse"].astype(bool)
    collapses = tested[tested["Collapse"]]
    facts = {"company-years": len(tested), "companies": tested["Ticker"].nunique(), "collapses": int(tested["Collapse"].sum()),
             "collapse companies": collapses["Ticker"].nunique(), "rate": tested["Collapse"].mean()}

    # 1. the median distance to default per fiscal year
    level = study.dropna(subset=list(RISK.values()))
    median = level.groupby("Year")["DD"].median()
    volatility = level.groupby("Year")["Equity Volatility"].median()
    facts["median DD"] = median.round(2).to_dict()
    markers = [{"x": "2000", "label": "Dot-com crash"}, {"x": "2008", "label": "Financial crisis"}, {"x": "2020", "label": "Pandemic"}]
    chart_level = {"type": "tabs", "title": "Distance to default of large US companies", "tabs": [
        {"label": "Distance to default", "type": "line", "title": "Median Merton distance to default",
         "subtitle": "S&P 500 members outside finance, real estate and utilities, standard deviations, fiscal years 1990 to 2024",
         "x": [str(y) for y in median.index], "series": [{"name": "Median distance to default", "data": [r(v, 2) for v in median]}],
         "format": "number", "area": True, "markers": markers, "source": SOURCE},
        {"label": "Share volatility", "type": "line", "title": "Median volatility of the shares",
         "subtitle": "Same companies, yearly volatility of daily returns over the past 252 trading days, fiscal years 1990 to 2024",
         "x": [str(y) for y in volatility.index], "series": [{"name": "Median share volatility", "data": [r(v) for v in volatility]}],
         "format": "percent", "area": True, "markers": markers, "source": SOURCE},
    ], "note": [
        "The distance to default is the Merton (1974) model solved at the end of each fiscal year: the value and volatility of the assets are found from the market value and volatility of the shares, with the short-term debt plus half of the long-term debt as the default point and a one-year horizon. It counts how many standard deviations the assets lie above that point.",
        "Companies without debt have no default point and count as the safest. The median is taken over the company-years of the test, including those of 2023 and 2024, whose two-year windows had not yet ended."]}

    # 2. share of the collapses in the riskiest fifth, ranked within each year
    caught = {name: (year_fifths(tested, column)[tested["Collapse"]] == 4).mean() for name, column in RISK.items()}
    caught = dict(sorted(caught.items(), key=lambda kv: kv[1]))
    facts["caught within year"] = {k: round(v, 3) for k, v in caught.items()}
    by_fifth = tested.groupby(year_fifths(tested, "-DD"))["Collapse"].mean()
    facts["DD fifths within year"] = by_fifth.round(4).tolist()
    # bootstrap by company of the gaps
    rng = np.random.default_rng(0)
    groups = {t: d.index.to_numpy() for t, d in tested.groupby("Ticker")}
    names = list(groups)
    fifth_cols = {name: year_fifths(tested, column) for name, column in RISK.items()}
    gaps = {k: [] for k in ["Share volatility alone", "Altman Z-Score", "Naive distance to default", "Debt alone"]}
    for _ in range(1000):
        idx = np.concatenate([groups[t] for t in rng.choice(names, len(names))])
        hit = tested.loc[idx, "Collapse"].to_numpy()
        share = {k: (fifth_cols[k].loc[idx].to_numpy()[hit] == 4).mean() for k in list(gaps) + ["Merton distance to default"]}
        for k in gaps:
            gaps[k].append(share["Merton distance to default"] - share[k])
    facts["gap t"] = {k: round((caught["Merton distance to default"] - caught[k]) / np.std(v), 2) for k, v in gaps.items()}
    chart_caught = {"type": "tabs", "title": "Collapses flagged by each measure", "tabs": [
        {"label": "Share of collapses flagged", "type": "hbar", "title": "Share of all collapses that sat in the riskiest fifth",
         "subtitle": "Companies ranked within each fiscal year, fiscal years 1990 to 2022; a measure that knew nothing would flag a fifth",
         "x": list(caught), "series": [{"name": "Share of collapses", "data": [r(v) for v in caught.values()]}], "format": "percent",
         "highlight": list(caught).index("Merton distance to default"), "source": SOURCE},
        {"label": "By fifth of distance to default", "type": "bar", "title": "Share of companies whose shares collapsed",
         "subtitle": "By fifth of the Merton distance to default within each fiscal year, fiscal years 1990 to 2022",
         "x": FIFTHS, "series": [{"name": "Collapsed within two years", "data": [r(v) for v in by_fifth]}], "format": "percent", "source": SOURCE},
    ], "note": [
        f"A collapse is a fall of 80% or more in the share price with dividends at any point in the two years from 1 May after the fiscal year. The test has {facts['company-years']:,} company-years of {facts['companies']} companies with every measure, and {facts['collapses']} collapses.",
        f"The gap between the distance to default and share volatility alone could be chance: in a bootstrap by company it is {facts['gap t']['Share volatility alone']} times its standard error. The gaps with the Altman Z-Score ({facts['gap t']['Altman Z-Score']}) and with debt alone ({facts['gap t']['Debt alone']}) are too large to be chance.",
        "Debt alone is the default point over the default point plus the market value of the shares. The naive distance to default is that of Bharath and Shumway (2008)."]}

    # 3. volatility and debt together
    tested["Volatility fifth"] = year_fifths(tested, "Equity Volatility")
    tested["More debt"] = tested.groupby(["Year", "Volatility fifth"])["Leverage"].transform(lambda x: (x.rank(method="first") > len(x) / 2).astype(int))
    grid = tested.groupby(["Volatility fifth", "More debt"])["Collapse"].mean().unstack()
    facts["vol x debt"] = grid.round(4).to_dict()
    chart_debt = {"type": "bar", "title": "Share of companies whose shares collapsed, by share volatility and debt",
                  "subtitle": "Fifths of share volatility within each fiscal year, split into the half with less and the half with more debt, fiscal years 1990 to 2022",
                  "x": ["Calmest", "2", "3", "4", "Most volatile"],
                  "series": [{"name": "Less debt", "data": [r(v) for v in grid[0]]}, {"name": "More debt", "data": [r(v) for v in grid[1]]}],
                  "format": "percent", "source": SOURCE,
                  "note": ["Debt is the default point of the Merton model (short-term debt plus half of the long-term debt) over that point plus the market value of the shares. The halves are taken within each fiscal year and fifth of volatility."]}

    # 4. the level misleads: collapses by fiscal year, and ranked across all years
    by_year = tested.groupby("Year")["Collapse"].mean()
    facts["collapses by year"] = tested.groupby("Year")["Collapse"].sum().astype(int).to_dict()
    pooled = {name: (pooled_fifths(tested, column)[tested["Collapse"]] == 4).mean() for name, column in RISK.items()}
    facts["caught pooled"] = {k: round(v, 3) for k, v in pooled.items()}
    keep = ["Merton distance to default", "Share volatility alone", "Altman Z-Score"]
    early, late = tested[tested["Year"] <= 2007], tested[tested["Year"] >= 2008]
    facts["caught early"] = {k: round((year_fifths(early, RISK[k])[early["Collapse"]] == 4).mean(), 3) for k in RISK}
    facts["caught late"] = {k: round((year_fifths(late, RISK[k])[late["Collapse"]] == 4).mean(), 3) for k in RISK}
    facts["collapses early/late"] = [int(early["Collapse"].sum()), int(late["Collapse"].sum())]
    chart_years = {"type": "tabs", "title": "When the collapses came", "tabs": [
        {"label": "By fiscal year", "type": "bar", "title": "Share of companies whose shares collapsed within two years",
         "subtitle": "By fiscal year of the score, the two years counted from 1 May of the next year, fiscal years 1990 to 2022",
         "x": [str(y) for y in by_year.index], "series": [{"name": "Collapsed within two years", "data": [r(v) for v in by_year]}],
         "format": "percent", "markers": [{"x": "2006", "label": "Spring 2007"}, {"x": "2017", "label": "Spring 2018"}], "source": SOURCE},
        {"label": "Ranked across all years", "type": "bar", "title": "Share of all collapses that sat in the riskiest fifth",
         "subtitle": "Companies ranked within each fiscal year or across all fiscal years together, fiscal years 1990 to 2022",
         "x": keep, "series": [{"name": "Within each year", "data": [r(caught[k]) for k in keep]},
                               {"name": "Across all years", "data": [r(pooled[k]) for k in keep]}],
         "format": "percent", "source": SOURCE},
    ], "note": [
        "The fiscal year is the year of the accounts; its two-year window runs from 1 May of the next year. The scores of fiscal 2006 were taken in the spring of 2007 and followed through the financial crisis.",
        "Ranked across all years, a fifth is cut over every company-year at once, so a year in which every company looks safe puts few of its companies in the riskiest fifth."]}

    # where it misleads: next-year return of the riskiest fifth against the average member
    paid = study[study["Return"].notna() & study["DD"].notna()].copy()
    paid["Fifth"] = year_fifths(paid, "-DD")
    paid["Excess"] = paid["Return"] - paid["Average"]
    yearly = paid[paid["Fifth"] == 4].groupby("Year")["Excess"].mean()
    facts["riskiest excess"] = [round(yearly.mean(), 4), round(yearly.mean() / yearly.std() * np.sqrt(len(yearly)), 2)]
    facts["fifth returns"] = paid.groupby("Fifth")[["Return", "Average"]].mean().round(4).to_dict()
    # fiscal 2006 cohort
    y6 = tested[tested["Year"] == 2006]
    facts["2006"] = {"companies": len(y6), "collapses": int(y6["Collapse"].sum()), "median DD": round(y6["DD"].median(), 2),
                     "Ford DD": r(y6.set_index("Ticker").loc["F", "DD"], 2) if "F" in set(y6["Ticker"]) else None}

    # sensitivity: the naive distance to default with the share price and volatility of 30 April, when the clock starts
    returns = load_returns()
    dates = pd.concat([pd.read_pickle(path).get("dates") for path in sorted(glob.glob(str(CACHE / "dd" / "dd_*.pkl")))])
    dates = dates[~dates.index.duplicated()]
    dates.columns = [int(str(c)) for c in dates.columns]
    dates = dates.stack()
    fresh = []
    for ticker, year, equity, point in zip(tested["Ticker"], tested["Year"], tested["Equity Value"], tested["Default Point"]):
        day, april = dates.get((ticker, year)), pd.Timestamp(f"{year + 1}-04-30")
        if ticker not in returns.columns or day is None or pd.isna(day):
            fresh.append(np.nan)
            continue
        x = returns[ticker]
        value = equity * (1 + x.loc[day:april].iloc[1:].fillna(0)).prod()
        window = x.loc[:april].dropna().iloc[-252:]
        sigma, mu = window.std() * np.sqrt(252), (1 + window).prod() - 1
        asset_vol = value / (value + point) * sigma + point / (value + point) * (0.05 + 0.25 * sigma)
        fresh.append(np.inf if point == 0 else (np.log((value + point) / point) + mu - asset_vol ** 2 / 2) / asset_vol)
    tested["-Naive DD April"] = -pd.Series(fresh, index=tested.index)
    april = tested.dropna(subset=["-Naive DD April"])
    facts["naive April"] = [len(april), round((year_fifths(april, "-Naive DD")[april["Collapse"]] == 4).mean(), 3),
                            round((year_fifths(april, "-Naive DD April")[april["Collapse"]] == 4).mean(), 3)]
    facts["drop 2006-07"] = {k: round((year_fifths(d, RISK[k])[d["Collapse"]] == 4).mean(), 3) for d in [tested[~tested["Year"].isin([2006, 2007])]] for k in RISK}

    charts = {"mdd-level": chart_level, "mdd-caught": chart_caught, "mdd-debt": chart_debt, "mdd-years": chart_years}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
