"""The charts of /articles/corporate-cash-holdings.

Writes assets/data/article-charts/corporate-cash-holdings.json and nothing else.

The members of the S&P 500 at the end of every year from 1990 to 2025 come from the Finance Toolkit's Discovery
module, including the companies that left the index later. Their balance sheets, the cash to assets ratio and the
cash return on assets of every fiscal year are read with the Finance Toolkit and kept in CHD_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/corporate-cash-holdings.py

Banks, insurers (health insurers included), real estate companies and utilities are left out, as in the research
on corporate cash: for them cash is part of the business itself. Tickers whose statements at FinancialModelingPrep
now belong to another company with the same ticker are left out (BORROWED, or BORROWED_UNTIL for the years before the
later company joined the index), and so is the second share class of companies listed twice.
"""

import json
import logging
import os
import pickle
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "corporate-cash-holdings"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CHD_CACHE = Path(os.environ.get("CHD_CACHE", "/root/.cache/website-tools/corporate-cash"))

END = "data to 31 December 2025"
SOURCE = f"S&P 500 members and company financial statements via FinancialModelingPrep; {END}"
YEARS = range(1990, 2026)
# tickers whose statements now belong to a later company with the same ticker
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
# the same, only up to the year named: the later company with the ticker was a member after it
BORROWED_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate", "Utilities"]
LEFT_OUT_INDUSTRIES = ["Medical - Healthcare Plans"]
MARKERS = [{"x": "2008", "label": "Financial crisis"}, {"x": "2017", "label": "Tax law"}, {"x": "2020", "label": "Pandemic"}]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def load() -> dict:
    cache = CHD_CACHE / "data.pkl"
    if cache.exists():
        return pickle.loads(cache.read_bytes())
    from financetoolkit import Discovery, Toolkit

    api_key = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]
    discovery = Discovery(api_key=api_key)
    members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in YEARS}
    tickers = sorted(set().union(*members.values()))
    parts = {"cash_to_assets": [], "cash_roa": [], "cash": [], "long_term_investments": [], "assets": [], "profile": []}
    for i in range(0, len(tickers), 40):
        toolkit = Toolkit(tickers[i : i + 40], api_key=api_key, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
        balance = toolkit.get_balance_sheet_statement()
        parts["cash_to_assets"].append(toolkit.ratios.get_cash_to_assets_ratio())
        parts["cash_roa"].append(toolkit.ratios.get_cash_return_on_assets())
        parts["cash"].append(balance.xs("Cash and Short Term Investments", level=1))
        parts["long_term_investments"].append(balance.xs("Long Term Investments", level=1))
        parts["assets"].append(balance.xs("Total Assets", level=1))
        parts["profile"].append(toolkit.get_profile())
    data = {"members": members}
    for name, frames in parts.items():
        frame = pd.concat(frames, axis=1 if name == "profile" else 0)
        if name == "profile":
            data[name] = frame.loc[:, ~frame.columns.duplicated()]
        else:
            frame = frame[~frame.index.duplicated()]
            frame.columns = [int(str(c)[:4]) for c in frame.columns]
            data[name] = frame.sort_index(axis=1)
    CHD_CACHE.mkdir(parents=True, exist_ok=True)
    cache.write_bytes(pickle.dumps(data))
    return data


def prepare(data: dict) -> dict:
    profile = data["profile"]
    sector, industry = profile.loc["Sector"], profile.loc["Industry"]
    left_out = set(sector[sector.isin(LEFT_OUT_SECTORS)].index) | set(industry[industry.isin(LEFT_OUT_INDUSTRIES)].index) | set(BORROWED) | set(SECOND_CLASS)
    ratio = data["cash_to_assets"]
    members = {
        year: [t for t in data["members"][year] if t not in left_out and not (t in BORROWED_UNTIL and year <= BORROWED_UNTIL[t])
               and t in ratio.index and year in ratio.columns and pd.notna(ratio.at[t, year])]
        for year in YEARS
    }
    # how unsteady the cash flow was: the standard deviation of the cash return on assets over the five fiscal years before
    volatility = data["cash_roa"].T.rolling(5, min_periods=4).std().T.shift(1, axis=1)
    return {**data, "sector": sector, "ratio": ratio, "volatility": volatility, "M": members,
            "all_members": {year: [t for t in data["members"][year] if t not in left_out] for year in YEARS}}


def level_chart(d: dict, out: dict, facts: dict) -> None:
    ratio, M = d["ratio"], d["M"]
    median = pd.Series({y: ratio.loc[M[y], y].median() for y in YEARS})
    mean = pd.Series({y: ratio.loc[M[y], y].mean() for y in YEARS})
    counts = {y: len(M[y]) for y in YEARS}
    facts["level"] = {"median": median.round(4).to_dict(), "mean": mean.round(4).to_dict(), "counted": counts,
                      "members": {y: len(d["all_members"][y]) for y in YEARS},
                      "median 1990s": round(median.loc[1990:1999].mean(), 4), "median 2009-2013": round(median.loc[2009:2013].mean(), 4),
                      "median 2021-2025": round(median.loc[2021:2025].mean(), 4)}
    out["chd-level"] = {
        "type": "line",
        "title": "Cash and short-term investments of S&P 500 companies",
        "subtitle": "Share of total assets, members outside finance, real estate and utilities, fiscal years 1990 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": [str(y) for y in YEARS],
        "series": [{"name": "Typical company (median)", "data": values(median)}, {"name": "Average", "data": values(mean)}],
        "markers": MARKERS,
        "note": [
            "Each year counts the companies that were in the S&P 500 at the end of that year, including those that left the index later. "
            "Banks, insurers, real estate companies and utilities are left out, because for them cash is part of the business itself.",
            f"The early years only hold the members whose accounts are in the database: {counts[1990]} of {len(d['all_members'][1990])} in 1990, "
            f"{counts[2005]} of {len(d['all_members'][2005])} in 2005 and almost all of them from 2019. "
            f"Fiscal 2025 counts {counts[2025]} companies, because those whose fiscal year ends in 2026 have no 2025 figure in the data; "
            "without them the 2024 median is about the same.",
            "The average is pulled up by a few companies that hold most of their assets in cash, which is why the median describes the typical company better.",
        ],
    }


def fifths_chart(d: dict, out: dict, facts: dict) -> None:
    ratio, volatility, M, sector = d["ratio"], d["volatility"], d["M"], d["sector"]
    plain, within = {}, {}
    for year in range(1994, 2026):
        names = [t for t in M[year] if t in volatility.index and pd.notna(volatility.at[t, year])]
        v = volatility.loc[names, year]
        plain[year] = ratio.loc[names, year].groupby(pd.qcut(v, 5, labels=False)).median()
        rank = v.groupby(sector.reindex(names)).rank(pct=True)
        within[year] = ratio.loc[names, year].groupby(np.minimum(np.ceil(rank * 5) - 1, 4)).median()
    plain, within = pd.DataFrame(plain).T.mean(), pd.DataFrame(within).T.mean()
    facts["fifths"] = {"plain": plain.round(4).tolist(), "within sector": within.round(4).tolist(),
                       "median volatility": {y: round(volatility.reindex(M[y])[y].median(), 4) for y in range(1994, 2026)}}
    labels = ["Steadiest fifth", "Second", "Third", "Fourth", "Least steady fifth"]
    base = {"type": "bar", "format": "percent", "x": labels, "subtitle": "Median cash and short-term investments over total assets, average of fiscal years 1994 to 2025"}
    out["chd-fifths"] = {
        "type": "tabs",
        "title": "Cash holdings by how steady the cash flow was",
        "source": SOURCE,
        "tabs": [
            {**base, "label": "Ranked across the index", "title": "Cash holdings by how steady the cash flow was", "series": [{"name": "Cash over assets", "data": values(plain)}]},
            {**base, "label": "Ranked within each sector", "title": "Cash holdings by how steady the cash flow was, within each sector", "series": [{"name": "Cash over assets", "data": values(within)}]},
        ],
        "note": [
            "Every year the members are ranked on how much their cash flow from operations, as a share of total assets, moved up and down in the five fiscal years before "
            "(the standard deviation, with at least four years of data), and split into five equal groups. The bars are the median cash ratio of each group, averaged over the years.",
            "Ranked within each sector, a company is compared only with companies of its own sector, so the gap can't come from technology companies holding more cash than oil companies.",
        ],
    }


def sector_chart(d: dict, out: dict, facts: dict) -> None:
    ratio, M, sector = d["ratio"], d["M"], d["sector"]

    def pooled(a, b):
        rows = pd.concat([pd.DataFrame({"sector": sector.reindex(M[y]).values, "ratio": ratio.loc[M[y], y].values}) for y in range(a, b + 1)])
        return rows.groupby("sector")["ratio"].median(), rows["sector"].value_counts(normalize=True)

    old, old_weight = pooled(1990, 1999)
    new, new_weight = pooled(2016, 2025)
    order = new.sort_values(ascending=False).index
    start, same_mix, end = (old_weight * old).sum(), (old_weight * new).sum(), (new_weight * new).sum()
    facts["sectors"] = {"1990s": old.round(4).to_dict(), "2016-2025": new.round(4).to_dict(), "weights 1990s": old_weight.round(3).to_dict(),
                        "weights 2016-2025": new_weight.round(3).to_dict(), "start": round(start, 4), "same mix": round(same_mix, 4), "end": round(end, 4),
                        "share within": round((same_mix - start) / (end - start), 3)}
    out["chd-sectors"] = {
        "type": "bar",
        "title": "Cash holdings by sector",
        "subtitle": "Median cash and short-term investments over total assets of S&P 500 members, fiscal years 1990 to 1999 and 2016 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": list(order),
        "series": [{"name": "1990 to 1999", "data": values(old[order])}, {"name": "2016 to 2025", "data": values(new[order])}],
        "note": [
            "Each bar is the median over all company years of the sector in the period. The sectors are those of the company profiles at FinancialModelingPrep.",
            f"With the sector weights of the 1990s, the sector medians of 2016 to 2025 average {same_mix:.1%}, against {start:.1%} in the 1990s and {end:.1%} with the later weights: "
            f"about {(same_mix - start) / (end - start):.0%} of the rise came from within the sectors, the rest from the larger weight of technology and health care.",
        ],
    }


def cohort_chart(d: dict, out: dict, facts: dict) -> None:
    ratio, M = d["ratio"], d["M"]
    cohort = M[1995]
    everyone = pd.Series({y: ratio.loc[M[y], y].median() for y in YEARS})
    same = pd.Series({y: ratio.reindex(cohort)[y].median() for y in YEARS})
    survivors = {y: (round(ratio.loc[M[y], y].median(), 4), round(ratio.loc[[t for t in M[y] if pd.notna(ratio.at[t, 2025])], y].median(), 4)) for y in (2005, 2010, 2015)}
    facts["cohort"] = {"size": len(cohort), "median": same.round(4).to_dict(), "with data": {y: int(ratio.reindex(cohort)[y].notna().sum()) for y in (2005, 2015, 2025)},
                       "survivors (all, with 2025 data)": survivors}
    out["chd-cohort"] = {
        "type": "line",
        "title": "Cash holdings of the same companies over time",
        "subtitle": "Median cash and short-term investments over total assets, fiscal years 1990 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": [str(y) for y in YEARS],
        "series": [{"name": "Members of each year", "data": values(everyone)}, {"name": "Members of 1995", "data": values(same)}],
        "note": [
            f"The members of 1995 are the {len(cohort)} companies outside finance, real estate and utilities that were in the index at the end of 1995 and have accounts for that year, "
            "followed in every year they report, also after they left the index.",
        ],
    }


def apple_chart(d: dict, out: dict, facts: dict) -> None:
    years = list(range(2010, 2026))
    cash = d["cash"].loc["AAPL", years]
    long_term = d["long_term_investments"].loc["AAPL", years]
    assets = d["assets"].loc["AAPL", years]
    ratio, M = d["ratio"], d["M"]
    with_securities = ((d["cash"] + d["long_term_investments"].fillna(0)) / d["assets"]).where(d["assets"] > 0)
    facts["typical gap with long-term securities"] = {y: round(with_securities.loc[M[y], y].median() - ratio.loc[M[y], y].median(), 4) for y in YEARS}
    facts["apple"] = {"cash ratio": (cash / assets).round(3).to_dict(), "with long-term": ((cash + long_term) / assets).round(3).to_dict(),
                      "cash bn": (cash / 1e9).round(1).to_dict(), "long-term bn": (long_term / 1e9).round(1).to_dict()}
    out["chd-apple"] = {
        "type": "line",
        "title": "Apple's cash and investments as a share of its assets",
        "subtitle": "Fiscal years 2010 to 2025, share of total assets",
        "source": "Apple financial statements via FinancialModelingPrep; " + END,
        "format": "percent",
        "x": [str(y) for y in years],
        "series": [{"name": "Cash and short-term", "data": values(cash / assets)},
                   {"name": "Plus long-term", "data": values((cash + long_term) / assets)}],
        "markers": [{"x": "2017", "label": "Tax law"}],
        "note": ["Long-term securities are the marketable securities that mature in more than a year, which the balance sheet shows outside current assets. Apple's fiscal year ends in September."],
    }


def main() -> None:
    d = prepare(load())
    out, facts = {}, {}
    level_chart(d, out, facts)
    fifths_chart(d, out, facts)
    sector_chart(d, out, facts)
    cohort_chart(d, out, facts)
    apple_chart(d, out, facts)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
