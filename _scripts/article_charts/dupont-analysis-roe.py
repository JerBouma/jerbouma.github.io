"""The charts of /articles/dupont-analysis-roe.

Writes assets/data/article-charts/dupont-analysis-roe.json and nothing else. The members of the S&P 500 at every
month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are those of
/articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine); the sectors come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE. The DuPont analysis
(`toolkit.models.get_dupont_analysis()`, standard and extended) of every company that was ever a member is kept in
CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dupont-analysis-roe.py

The DuPont analysis writes the return on equity as net profit margin (net income over revenue) times asset turnover
(revenue over average total assets) times the equity multiplier (average total assets over average equity), on the
yearly accounts. A company counts for fiscal year Y when it was a member at the end of April of Y + 1, outside
financial companies and real estate (fiscal years 1990 to 2024).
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

SLUG = "dupont-analysis-roe"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("DPA_CACHE", "/root/.cache/website-tools/dupont-analysis"))
RETURNS_CACHE = Path(os.environ.get("DPA_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("DPA_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
SOURCE = "S&P 500 members and financial statements via FinancialModelingPrep; data to 31 December 2025"
SOURCE_PRICES = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
FIFTHS = ["Lowest", "2", "3", "4", "Highest"]
YEARS = list(range(1990, 2025))
PARTS = {"Net Profit Margin": "Margin", "Asset Turnover": "Turnover", "Equity Multiplier": "Leverage",
         "Return on Equity": "ROE"}
EXTENDED = {"Operating Profit Margin": "Operating", "Interest Burden Ratio": "Interest", "Tax Burden Ratio": "Tax"}


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(c)) for c in frame.columns]
    return frame


def load_dupont(tickers):
    """The standard and extended DuPont analysis of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "d").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = CACHE / "d" / f"d_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({"dupont": toolkit.models.get_dupont_analysis(),
                          "extended": toolkit.models.get_dupont_analysis(method="extended")}, path)
    paths = sorted(glob.glob(str(CACHE / "d" / "d_*.pkl")))
    standard = by_year(pd.concat([pd.read_pickle(p)["dupont"] for p in paths]))
    extended = by_year(pd.concat([pd.read_pickle(p)["extended"] for p in paths]))
    return standard, extended


def load_sectors():
    profiles = [pd.read_pickle(path)["profile"].T for path in sorted(glob.glob(str(PROFILE_CACHE / "z" / "z_*.pkl")))]
    profiles = pd.concat(profiles)
    return profiles[~profiles.index.duplicated()]["Sector"]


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
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
    returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
    flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
    returns = returns.where(~flat.loc[month].set_axis(returns.index))
    returns = returns.drop(columns=[t for t in ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"] if t in returns.columns])
    for day, ticker in [("1997-02-19", "VZ"), ("1995-05-22", "AN")]:
        returns.loc[day, ticker] = np.nan
    return returns


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def r(value, digits=4):
    return None if value is None or not np.isfinite(value) else round(float(value), digits)


def build():
    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    standard, extended = load_dupont(tickers)
    sector = load_sectors()
    part = {name: standard.xs(item, level=1) for item, name in PARTS.items()}
    part.update({name: extended.xs(item, level=1) for item, name in EXTENDED.items()})

    def get(name, ticker, year):
        frame = part[name]
        return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan

    rows = []
    for year in YEARS:
        for ticker in members.get(f"{year + 1}-04", []):
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            row = {"Ticker": ticker, "Year": year, "Sector": sector[ticker]}
            row.update({name: get(name, ticker, year) for name in part})
            rows.append(row)
    study = pd.DataFrame(rows).dropna(subset=list(PARTS.values()))
    study = study[np.isfinite(study[list(PARTS.values())]).all(axis=1)]
    return study, part, members


def main():
    study, part, members = build()
    charts = {}
    positive = study[study["Leverage"] > 0].copy()
    years = study.groupby("Year")

    # 1. the sectors: margin against turnover, leverage and return on equity
    by_sector = study.groupby("Sector")[["Margin", "Turnover", "Leverage", "ROE"]].median()
    label_position = {"Industrials": "top", "Basic Materials": "bottom", "Utilities": "top"}
    points = [{"name": s, "x": r(v["Turnover"], 2), "y": r(v["Margin"], 3), **({"pos": label_position[s]} if s in label_position else {})}
              for s, v in by_sector.iterrows()]
    lev = by_sector["Leverage"].sort_values(ascending=False)
    roe = by_sector["ROE"].sort_values(ascending=False)
    charts["dpa-sectors"] = {
        "title": "Profit margin and asset turnover by sector", "type": "tabs", "tabs": [
            {"label": "Margin and turnover", "title": "Profit margin and asset turnover by sector",
             "subtitle": "S&P 500 non-financial members, median net profit margin and median asset turnover (revenue over average total assets), fiscal years 1990 to 2024",
             "source": SOURCE, "type": "scatter", "xname": "Asset turnover (times a year)", "yname": "Net profit margin",
             "xformat": "number", "yformat": "percent", "points": points},
            {"label": "Leverage", "title": "Equity multiplier by sector",
             "subtitle": "S&P 500 non-financial members, median average total assets over average equity, fiscal years 1990 to 2024",
             "source": SOURCE, "type": "hbar", "format": "number", "x": list(lev.index),
             "series": [{"name": "Median equity multiplier", "data": [r(v, 2) for v in lev]}]},
            {"label": "Return on equity", "title": "Return on equity by sector",
             "subtitle": "S&P 500 non-financial members, median net income over average equity, fiscal years 1990 to 2024",
             "source": SOURCE, "type": "hbar", "format": "percent", "x": list(roe.index),
             "series": [{"name": "Median return on equity", "data": [r(v, 3) for v in roe]}]},
        ],
        "note": [
            "Each point is the median of all company-years in the sector, fiscal years 1990 to 2024 (10,199 company-years of 598 companies). The DuPont analysis multiplies net profit margin, asset turnover and the equity multiplier into the return on equity; medians of the three parts don't multiply exactly to the median return on equity.",
            "Sectors are those of the company profiles. Financial companies and real estate are left out, as their assets and debt work differently.",
        ],
    }

    # 2. the parts over time, 1990 = 100, and what lifted the net margin
    med = years[["Margin", "Turnover", "Leverage", "ROE"]].median()
    pos_lev = positive.groupby("Year")["Leverage"].median()
    ext = years[["Operating", "Interest", "Tax"]].median()
    x = [str(y) for y in YEARS]

    def index(series):
        return [r(v / series.loc[1990] * 100, 1) for v in series]

    charts["dpa-trend"] = {
        "title": "The parts of return on equity over time", "type": "tabs", "tabs": [
            {"label": "The three parts", "title": "The parts of return on equity over time",
             "subtitle": "S&P 500 non-financial members, median of each part by fiscal year, 1990 = 100, 1990 to 2024",
             "source": SOURCE, "type": "line", "format": "number", "digits": 0, "x": x, "directLabels": False, "series": [
                 {"name": "Net profit margin", "data": index(med["Margin"])},
                 {"name": "Return on equity", "data": index(med["ROE"])},
                 {"name": "Equity multiplier", "data": index(med["Leverage"])},
                 {"name": "Asset turnover", "data": index(med["Turnover"])}]},
            {"label": "Levels", "title": "Return on equity and net profit margin",
             "subtitle": "S&P 500 non-financial members, median by fiscal year, 1990 to 2024",
             "source": SOURCE, "type": "line", "format": "percent", "digits": 0, "x": x, "series": [
                 {"name": "Return on equity", "data": [r(v, 3) for v in med["ROE"]]},
                 {"name": "Net profit margin", "data": [r(v, 3) for v in med["Margin"]]}]},
            {"label": "Net margin", "title": "What lifted the net profit margin",
             "subtitle": "S&P 500 non-financial members, median by fiscal year, 1990 = 100, 1990 to 2024: operating margin, share of operating profit left after interest, and share of pre-tax profit left after tax",
             "source": SOURCE, "type": "line", "format": "number", "digits": 0, "x": x, "series": [
                 {"name": "Operating margin", "data": index(ext["Operating"])},
                 {"name": "Kept after tax", "data": index(ext["Tax"])},
                 {"name": "Kept after interest", "data": index(ext["Interest"])}],
             "markers": [{"x": "2018", "label": "US tax cut"}]},
        ],
        "note": [
            "Medians of the members of each fiscal year (154 companies in 1990, about 400 from 2020), so the line also moves as the index changes. The medians of the three parts don't multiply exactly to the median return on equity.",
            "The extended DuPont analysis splits the net margin into the operating margin, the interest burden (pre-tax profit over operating profit) and the tax burden (net income over pre-tax profit). The US corporate tax rate fell from 35% to 21% from 2018.",
        ],
    }

    # 3. what lasts: share of the top fifth still in the top fifth five years later, and the change in turnover or margin
    stay = {}
    for name in ["Turnover", "Leverage", "Margin", "ROE"]:
        fifth = positive.groupby("Year")[name].transform(fifths)
        key = pd.Series(fifth.values, index=pd.MultiIndex.from_frame(positive[["Ticker", "Year"]]))
        kept = [key.get((t, y + 5)) == 5 for (t, y), v in key.items() if v == 5 and y + 5 <= 2024 and (t, y + 5) in key.index]
        stay[name] = (float(np.mean(kept)), len(kept))

    roa = part["Margin"] * part["Turnover"]

    def at(frame, ticker, year):
        return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan

    change = study[study["Year"] <= 2023].copy()
    change["dTurnover"] = [at(part["Turnover"], t, y) / at(part["Turnover"], t, y - 1) - 1 for t, y in zip(change.Ticker, change.Year)]
    change["dMargin"] = [at(part["Margin"], t, y) - at(part["Margin"], t, y - 1) for t, y in zip(change.Ticker, change.Year)]
    change["dROA"] = [at(roa, t, y + 1) - at(roa, t, y) for t, y in zip(change.Ticker, change.Year)]
    next_change = {}
    for name in ["dTurnover", "dMargin"]:
        frame = change.dropna(subset=[name, "dROA"])
        frame = frame[np.isfinite(frame[name]) & np.isfinite(frame["dROA"])]
        fifth = frame.groupby("Year")[name].transform(fifths)
        per_year = frame.assign(F=fifth).groupby(["Year", "F"])["dROA"].median().unstack()
        gap = per_year[5] - per_year[1]
        next_change[name] = (per_year.mean(), gap.mean(), gap.mean() / gap.std() * np.sqrt(len(gap)))

    charts["dpa-persist"] = {
        "title": "How long each part lasts", "type": "tabs", "tabs": [
            {"label": "Five years later", "title": "Top fifth still in the top fifth five years later",
             "subtitle": "S&P 500 non-financial members with positive equity in the top fifth of each part, share in the top fifth again five years later, fiscal years 1990 to 2019 (followed to 2024)",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0,
             "x": ["Asset turnover", "Equity multiplier", "Net profit margin", "Return on equity"],
             "series": [{"name": "Still in the top fifth", "data": [r(stay[n][0], 3) for n in ["Turnover", "Leverage", "Margin", "ROE"]]}]},
            {"label": "Next year", "title": "Change in return on assets the year after, by change in turnover and in margin",
             "subtitle": "S&P 500 non-financial members, fifths on the change in asset turnover or in net profit margin over the fiscal year, median change in return on assets over the next fiscal year in percentage points, fiscal years 1990 to 2023",
             "source": SOURCE, "type": "bar", "format": "number", "digits": 2, "x": FIFTHS, "xname": "Change over the year, fifth",
             "series": [{"name": "Fifths on the change in turnover", "data": [r(v * 100, 2) for v in next_change["dTurnover"][0]]},
                        {"name": "Fifths on the change in margin", "data": [r(v * 100, 2) for v in next_change["dMargin"][0]]}]},
        ],
        "note": [
            f"Five years later: the fifths are formed among the members of each fiscal year with positive equity; a company counts when it is a member with positive equity in both years ({stay['ROE'][1]:,} company-years for return on equity).",
            f"Next year: return on assets is the net profit margin times the asset turnover. The fifths are formed each year, the median change per fifth is averaged over the years. The highest minus the lowest fifth is {next_change['dTurnover'][1] * 100:+.2f} percentage points for turnover (t-value {next_change['dTurnover'][2]:.1f}) and {next_change['dMargin'][1] * 100:+.2f} for margin (t-value {next_change['dMargin'][2]:.1f}), both too large to be chance.",
        ],
    }

    # 4. the fade of a high return on equity, and the return in the year after the accounts
    positive["Fifth"] = positive.groupby("Year")["ROE"].transform(fifths)
    path = {}
    for k in range(6):
        values = [at(part["ROE"], t, y + k) if y + k <= 2024 else np.nan for t, y in zip(positive.Ticker, positive.Year)]
        positive[f"ROE{k}"] = values
    base = positive[positive["Year"] <= 2019]
    for f in range(1, 6):
        group = base[base["Fifth"] == f]
        path[f] = [group[f"ROE{k}"].median() for k in range(6)]

    returns = load_returns()
    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)
    excess = {}
    for t, y in zip(study.Ticker, study.Year):
        i = returns.index.searchsorted(pd.Timestamp(f"{y + 1}-05-01"))
        if y > 2023 or t not in returns.columns or returns[t].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        own = (1 + returns[t].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
        excess[(t, y)] = own - ((1 + average.iloc[i : i + 252]).prod() - 1)
    positive["Excess"] = [excess.get(k, np.nan) for k in zip(positive.Ticker, positive.Year)]

    # the return in the year after the accounts, by fifth on the change in turnover (Soliman's return test)
    turn = change.assign(Excess=[excess.get(k, np.nan) for k in zip(change.Ticker, change.Year)])
    turn = turn[np.isfinite(turn["dTurnover"])].dropna(subset=["dTurnover", "Excess"])
    turn_fifth = turn.groupby("Year")["dTurnover"].transform(fifths)
    turn_years = turn.assign(F=turn_fifth).groupby(["Year", "F"])["Excess"].mean().unstack()
    turn_gap = turn_years[5] - turn_years[1]
    t_turn = turn_gap.mean() / turn_gap.std() * np.sqrt(len(turn_gap))
    charts["dpa-persist"]["note"].append(
        f"In the share price the change in turnover showed little: the fifth with the largest rise in turnover did {turn_gap.mean() * 100:+.1f} percentage points a year better than the fifth with the largest fall over the year from 1 May after the accounts, against the equally weighted average member (t-value {t_turn:.1f}), a gap that could be chance.")
    per_year = positive.dropna(subset=["Excess"]).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    gap = per_year[5] - per_year[1]
    t_gap = gap.mean() / gap.std() * np.sqrt(len(gap))

    charts["dpa-fade"] = {
        "title": "Return on equity in the five years after, by fifth", "type": "tabs", "tabs": [
            {"label": "Five years", "title": "Return on equity in the five years after, by fifth",
             "subtitle": "S&P 500 non-financial members with positive equity, median return on equity in the year of the sort and the five fiscal years after, by fifth on return on equity, fiscal years 1990 to 2019",
             "source": SOURCE, "type": "line", "format": "percent", "digits": 0, "xname": "Years after the sort",
             "x": ["0", "1", "2", "3", "4", "5"],
             "series": [{"name": f"{FIFTHS[f - 1]} fifth" if f in (1, 5) else f"Fifth {f}", "data": [r(v, 3) for v in path[f]]} for f in range(5, 0, -1)]},
            {"label": "Return", "title": "Return in the year after the accounts, by fifth on return on equity",
             "subtitle": "S&P 500 non-financial members with positive equity, average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1990 to 2023",
             "source": SOURCE_PRICES, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Return on equity, fifth",
             "series": [{"name": "1990 to 2023", "data": [r(v) for v in per_year.mean()]}]},
        ],
        "note": [
            "Five years: a company is followed in its own accounts after the sort, also after it left the index; companies taken over or delisted drop out of the later years, which lifts the lower fifths a little.",
            f"Return: the highest minus the lowest fifth is {gap.mean() * 100:+.1f} percentage points a year (t-value {t_gap:.1f}), a gap that could be chance. A day without a price, such as after a takeover, earns the average member.",
        ],
    }

    # 5. negative equity
    share_negative = years.apply(lambda v: (v["Leverage"] < 0).mean())
    mcd = study[study["Ticker"] == "MCD"].set_index("Year")
    mcd_x = [y for y in range(2000, 2025) if y in mcd.index]
    charts["dpa-negative"] = {
        "title": "Members with negative equity", "type": "tabs", "tabs": [
            {"label": "Share of members", "title": "Members with negative equity",
             "subtitle": "S&P 500 non-financial members, share with average equity below zero, by fiscal year, 1990 to 2024",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": x,
             "series": [{"name": "Negative equity", "data": [r(v, 3) for v in share_negative]}]},
            {"label": "McDonald's", "title": "McDonald's return on equity and net profit margin",
             "subtitle": "Net income over average equity and net income over revenue, fiscal years 2000 to 2024",
             "source": "Company filings via FinancialModelingPrep; data to 31 December 2025", "type": "line", "format": "percent", "digits": 0,
             "x": [str(y) for y in mcd_x], "series": [
                 {"name": "Return on equity", "data": [r(mcd.at[y, "ROE"], 3) for y in mcd_x]},
                 {"name": "Net profit margin", "data": [r(mcd.at[y, "Margin"], 3) for y in mcd_x]}]},
        ],
        "note": [
            "Equity turns negative when a company pays out more in buybacks and dividends over the years than it has earned and raised, or after large losses. The return on equity then has a negative denominator: a profitable company shows a negative return, and one close to zero equity an enormous one.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1))

    # the numbers in the text
    print("company-years", len(study), "companies", study.Ticker.nunique(), "per year", years.size().min(), years.size().max())
    print(med.loc[[1990, 1998, 2024]].round(3).to_string())
    print("median leverage positive", pos_lev.loc[[1990, 2024]].round(2).tolist())
    print("extended", ext.loc[[1990, 2024]].round(3).to_string())
    early, late = study[study.Year <= 1999], study[study.Year >= 2015]
    within = pd.DataFrame({"turn": late.groupby("Sector").Turnover.median() / early.groupby("Sector").Turnover.median(),
                           "margin": late.groupby("Sector").Margin.median() / early.groupby("Sector").Margin.median()})
    print("within sector 1990s to 2015-24", within.round(2).to_string())
    m0, m1 = med["Margin"].loc[1990], med["Margin"].loc[2024]
    o, i_, tx = [np.log(ext[c].loc[2024] / ext[c].loc[1990]) for c in ["Operating", "Interest", "Tax"]]
    print("log shares of the rise in net margin, operating/interest/tax", round(o / (o + i_ + tx), 2), round(i_ / (o + i_ + tx), 2), round(tx / (o + i_ + tx), 2), "net margin x", round(m1 / m0, 2))
    print("stay", {k: (round(v[0], 3), v[1]) for k, v in stay.items()})
    print("next change", {k: ([round(x * 100, 2) for x in v[0]], round(v[1] * 100, 2), round(v[2], 1)) for k, v in next_change.items()})
    print("fade", {f: [round(v, 3) for v in p] for f, p in path.items()})
    print("return by ROE fifth", per_year.mean().round(4).tolist(), "gap", round(gap.mean(), 4), round(t_gap, 2),
          "to 2006", round(gap.loc[:2006].mean(), 4), "from 2007", round(gap.loc[2007:].mean(), 4))
    print("negative", share_negative.loc[[1990, 1995, 2000, 2010, 2015, 2020, 2022, 2023, 2024]].round(3).to_dict(),
          "n 2024", int((study[study.Year == 2024].Leverage < 0).sum()))
    print("MCD", mcd.loc[[2000, 2010, 2015, 2016, 2018, 2019, 2024], ["ROE", "Margin", "Leverage"]].round(3).to_string())
    top = base[base["Fifth"] == 5]
    print("top fifth 1990-2019 mean vs median ROE", round(top.ROE.mean(), 3), round(top.ROE.median(), 3))
    print("turnover change return gap", round(turn_gap.mean(), 4), round(t_turn, 2), turn_years.mean().round(4).tolist())


if __name__ == "__main__":
    main()
