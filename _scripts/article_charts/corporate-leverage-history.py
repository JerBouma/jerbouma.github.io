"""The charts of /articles/corporate-leverage-history.

Writes assets/data/article-charts/corporate-leverage-history.json and nothing else.

The members of the S&P 500 at the end of every year from 1990 to 2025 come from the Finance Toolkit's Discovery
module, including the companies that left the index later. Their balance sheets and the debt to assets ratio of every
fiscal year are read with the Finance Toolkit and kept in CLV_CACHE, next to the Moody's Baa corporate bond yield:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/corporate-leverage-history.py

Banks, insurers (health insurers included), real estate companies and utilities are left out, because debt is part of
their business or set by a regulator. Tickers whose statements at FinancialModelingPrep now belong to another company
with the same ticker are left out (BORROWED, or BORROWED_UNTIL for the years before the later company joined the
index), and so is the second share class of companies listed twice.

Debt is total debt without lease liabilities: from fiscal 2019 the US lease standard (ASC 842) puts operating leases
on the balance sheet, which FinancialModelingPrep counts in total debt.
"""

import glob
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

SLUG = "corporate-leverage-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CLV_CACHE = Path(os.environ.get("CLV_CACHE", "/root/.cache/website-tools/capital-structure"))

END = "data to 31 December 2025"
SOURCE = f"S&P 500 members and company financial statements via FinancialModelingPrep; {END}"
YEARS = range(1990, 2026)
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
BORROWED_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate", "Utilities"]
LEFT_OUT_INDUSTRIES = ["Medical - Healthcare Plans"]
BALANCE = ["Total Debt", "Capital Lease Obligations", "Cash and Short Term Investments", "Total Assets"]
PERIODS = [(2000, 2007), (2007, 2012), (2012, 2021), (2021, 2025)]
MARKERS = [{"x": "2008", "label": "Financial crisis"}, {"x": "2022", "label": "Rate hikes"}]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def years(table: pd.DataFrame) -> pd.DataFrame:
    table = table[~table.index.duplicated()]
    table.columns = [int(str(c)[:4]) for c in table.columns]
    return table.T.groupby(level=0).last().T


def load() -> dict:
    cache = CLV_CACHE / "data.pkl"
    if cache.exists():
        return pickle.loads(cache.read_bytes())
    parts_dir = CLV_CACHE / "s"
    members_file = CLV_CACHE / "members.pkl"
    if not members_file.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"])
        members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in YEARS}
        CLV_CACHE.mkdir(parents=True, exist_ok=True)
        pd.to_pickle(members, members_file)
    members = pd.read_pickle(members_file)
    tickers = sorted(set().union(*members.values()))
    parts_dir.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = parts_dir / f"s_{i:05d}.pkl"
        if path.exists():
            continue
        from financetoolkit import Toolkit

        toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
        balance = toolkit.get_balance_sheet_statement()
        pd.to_pickle({"dta": toolkit.ratios.get_debt_to_assets_ratio(), "bs": balance[balance.index.get_level_values(1).isin(BALANCE)],
                      "profile": toolkit.get_profile()}, path)
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(parts_dir / "s_*.pkl")))]
    balance = pd.concat([p["bs"] for p in parts])
    profile = pd.concat([p["profile"] for p in parts], axis=1)
    moodys_file = CLV_CACHE / "moodys.pkl"
    if not moodys_file.exists():
        from financetoolkit import FixedIncome

        pd.to_pickle(FixedIncome(start_date="1919-01-01", end_date="2025-12-31").get_moodys_corporate_bond_yields(period="monthly", rounding=8), moodys_file)
    moodys = pd.read_pickle(moodys_file)
    moodys.index = moodys.index.astype(str)
    data = {
        "members": members,
        "dta": years(pd.concat([p["dta"] for p in parts])),
        **{name: years(balance.xs(name, level=1)) for name in BALANCE},
        "profile": profile.loc[:, ~profile.columns.duplicated()],
        "baa": pd.Series({int(m[:4]): v for m, v in moodys["Baa"].items() if m.endswith("-12")}),
    }
    cache.write_bytes(pickle.dumps(data))
    return data


def prepare(data: dict) -> dict:
    profile = data["profile"]
    sector, industry = profile.loc["Sector"], profile.loc["Industry"]
    left_out = set(sector[sector.isin(LEFT_OUT_SECTORS)].index) | set(industry[industry.isin(LEFT_OUT_INDUSTRIES)].index) | set(BORROWED) | set(SECOND_CLASS)
    ratio = data["dta"]
    assets = data["Total Assets"].reindex(ratio.index)
    debt = data["Total Debt"].reindex(ratio.index)
    leases = data["Capital Lease Obligations"].reindex(index=ratio.index, columns=debt.columns).fillna(0)
    cash = data["Cash and Short Term Investments"].reindex(index=ratio.index, columns=debt.columns)
    without_leases = (debt - leases) / assets
    net = (debt - leases - cash) / assets
    members = {
        year: [t for t in data["members"][year] if t not in left_out and not (t in BORROWED_UNTIL and year <= BORROWED_UNTIL[t])
               and t in ratio.index and year in ratio.columns and pd.notna(ratio.at[t, year])]
        for year in YEARS
    }
    return {**data, "ratio": ratio, "X": without_leases, "net": net, "D": debt - leases, "assets": assets, "M": members,
            "all_members": {year: [t for t in data["members"][year] if t not in left_out] for year in YEARS}}


def level_chart(d: dict, out: dict, facts: dict) -> None:
    X, D, assets, M, baa = d["X"], d["D"], d["assets"], d["M"], d["baa"]
    median = pd.Series({y: X.loc[M[y], y].median() for y in YEARS})
    aggregate = pd.Series({y: D.loc[M[y], y].sum() / assets.loc[M[y], y].sum() for y in YEARS})
    same = [t for t in M[2000] if all(pd.notna(X.at[t, y]) for y in range(2000, 2026))]
    same_median = pd.Series({y: X.loc[same, y].median() for y in range(2000, 2026)})
    counts = {y: len(M[y]) for y in YEARS}
    facts["level"] = {"median": median.round(4).to_dict(), "aggregate": aggregate.round(4).to_dict(), "counted": counts,
                      "members": {y: len(d["all_members"][y]) for y in YEARS}, "same companies": len(same), "same median": same_median.round(4).to_dict(),
                      "median 1990s": round(median.loc[1990:1999].mean(), 4), "median 2004-2007": round(median.loc[2004:2007].mean(), 4),
                      "median 2017-2021": round(median.loc[2017:2021].mean(), 4), "median 2021-2025": round(median.loc[2021:2025].mean(), 4),
                      "aggregate 1990s": round(aggregate.loc[1990:1999].mean(), 4), "aggregate 2021-2025": round(aggregate.loc[2021:2025].mean(), 4),
                      "baa": baa.reindex(YEARS).round(4).to_dict()}
    x = [str(y) for y in YEARS]
    base = {"type": "line", "format": "percent", "x": x, "markers": MARKERS}
    out["clv-level"] = {
        "type": "tabs",
        "title": "Debt of S&P 500 companies as a share of their assets",
        "source": SOURCE.replace("FinancialModelingPrep;", "FinancialModelingPrep; Moody's Baa corporate bond yield via FRED;"),
        "tabs": [
            {**base, "label": "All members", "title": "Debt of S&P 500 companies as a share of their assets",
             "subtitle": "Debt without lease liabilities over total assets, members outside finance, real estate and utilities, fiscal years 1990 to 2025",
             "series": [{"name": "Typical company (median)", "data": values(median)}, {"name": "All companies together", "data": values(aggregate)}]},
            {**base, "label": "Same companies", "title": "Debt of the same companies as a share of their assets",
             "subtitle": f"Median debt without lease liabilities over total assets, the {len(same)} members of 2000 with accounts in every year to 2025, against all members",
             "x": [str(y) for y in range(2000, 2026)],
             "series": [{"name": f"The {len(same)} members of 2000", "data": values(same_median)}, {"name": "Members of each year", "data": values(median.loc[2000:])}]},
            {**base, "label": "Corporate bond yield", "title": "Yield on US corporate bonds rated Baa", "format": "percent",
             "subtitle": "Moody's seasoned Baa corporate bond yield in December of each year, 1990 to 2025",
             "series": [{"name": "Baa yield", "data": values(baa.reindex(YEARS))}]},
        ],
        "note": [
            "Each year counts the companies that were in the S&P 500 at the end of that year, including those that left the index later. "
            "Banks, insurers, real estate companies and utilities are left out, because for them debt is part of the business or set by a regulator.",
            f"The early years only hold the members whose accounts are in the database: {counts[1990]} of {len(d['all_members'][1990])} in 1990, "
            f"{counts[2005]} of {len(d['all_members'][2005])} in 2005 and almost all of them from 2015. Fiscal 2025 counts {counts[2025]} companies, "
            "because those whose fiscal year ends in 2026 have no 2025 figure in the data.",
            "All companies together is the debt of all counted members added up, over their assets added up, so the largest companies weigh the most.",
        ],
    }


def rates_chart(d: dict, out: dict, facts: dict) -> None:
    X, M, baa = d["X"], d["M"], d["baa"]
    change = {}
    for y in range(1991, 2026):
        names = [t for t in M[y] if pd.notna(X.at[t, y - 1]) and pd.notna(X.at[t, y])]
        change[y] = (X.loc[names, y] - X.loc[names, y - 1]).median()
    change = pd.Series(change)
    baa_change = baa.diff().reindex(change.index)
    from scipy import stats

    r, p = stats.pearsonr(baa_change, change)
    r_lag, p_lag = stats.pearsonr(baa_change.shift(1).dropna(), change.loc[1992:])
    without = [y for y in change.index if y not in (2008, 2015)]
    r_wo, p_wo = stats.pearsonr(baa_change[without], change[without])
    falling, rising = change[baa_change < 0], change[baa_change > 0]
    facts["rates"] = {"change": change.round(4).to_dict(), "baa change": baa_change.round(4).to_dict(), "r": round(r, 2), "p": round(p, 2),
                      "r next year": round(r_lag, 2), "p next year": round(p_lag, 2), "r without 2008 and 2015": round(r_wo, 2), "p without": round(p_wo, 2),
                      "years falling": len(falling), "median change falling": round(falling.mean(), 4), "years rising": len(rising), "median change rising": round(rising.mean(), 4)}
    highlight = [i for i, y in enumerate(change.index) if y in (2008, 2015, 2022)]
    out["clv-rates"] = {
        "type": "scatter",
        "title": "Change in company debt against the change in corporate bond yields",
        "subtitle": "One point per year, 1991 to 2025: change in the Baa yield from December to December against the median change in debt over assets",
        "source": SOURCE.replace("FinancialModelingPrep;", "FinancialModelingPrep; Moody's Baa corporate bond yield via FRED;"),
        "xname": "Change in the Baa yield", "yname": "Change in debt over assets",
        "xformat": "percent", "yformat": "percent",
        "highlight": highlight,
        "points": [{"name": str(y), "x": round(float(baa_change[y]), 4), "y": round(float(change[y]), 4),
                    **({} if y in (2008, 2015, 2022) or abs(baa_change[y]) >= 0.012 or abs(change[y]) >= 0.008 else {"label": False})} for y in change.index],
        "note": [
            "The change in debt over assets is the median, over the members of each year that have accounts in both years, of their debt without lease liabilities "
            "over total assets minus the same ratio a year before, so a company that joins or leaves the index doesn't move it.",
            f"Over the 35 years the correlation is {r:.2f} (p-value {p:.2f}), with the change in the yield of the year before {r_lag:.2f} (p-value {p_lag:.2f}) "
            f"and without 2008 and 2015 {r_wo:.2f} (p-value {p_wo:.2f}). None of them can be told apart from chance at the usual 5% level.",
        ],
    }


def periods_chart(d: dict, out: dict, facts: dict) -> None:
    X, D, assets, M, baa = d["X"], d["D"], d["assets"], d["M"], d["baa"]
    rows = {}
    for a, b in PERIODS:
        names = [t for t in M[a] if all(pd.notna(D.at[t, y]) and pd.notna(assets.at[t, y]) for y in (a, b)) and D.at[t, a] > 0]
        rows[f"{a} to {b}"] = {
            "companies": len(names),
            "debt": ((D.loc[names, b] / D.loc[names, a]) ** (1 / (b - a)) - 1).median(),
            "assets": ((assets.loc[names, b] / assets.loc[names, a]) ** (1 / (b - a)) - 1).median(),
            "ratio start": X.loc[names, a].median(), "ratio end": X.loc[names, b].median(),
            "baa start": baa[a], "baa end": baa[b],
        }
    table = pd.DataFrame(rows).T
    facts["periods"] = table.astype(float).round(4).to_dict(orient="index")
    out["clv-periods"] = {
        "type": "bar",
        "title": "Growth of debt and of assets of S&P 500 companies",
        "subtitle": "Median yearly growth per company over each period, members at the start of the period with debt, fiscal years 2000 to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": list(table.index),
        "series": [{"name": "Debt", "data": values(table["debt"])}, {"name": "Assets", "data": values(table["assets"])}],
        "note": [
            "Each period follows the members at its start that have accounts in its first and last year and had debt at the start, also when they left the index later. "
            "Debt is total debt without lease liabilities. Growth is per year, compounded, and the bars show the median company.",
            "The Baa corporate bond yield went from "
            + ", ".join(f"{r['baa start']:.1%} to {r['baa end']:.1%} ({k})" for k, r in rows.items()) + ", each from December to December.",
        ],
    }


def persistence_chart(d: dict, out: dict, facts: dict) -> None:
    X, M = d["X"], d["M"]
    start = X.loc[M[2000], 2000]
    fifth = pd.qcut(start.rank(method="first"), 5, labels=False)
    groups = {"Least indebted fifth of 2000": 0, "Middle fifth": 2, "Most indebted fifth": 4}
    span = range(2000, 2026)
    lines = {name: pd.Series({y: X.reindex(fifth[fifth == g].index)[y].median() for y in span}) for name, g in groups.items()}
    ranks = {}
    for h in (1, 5, 10, 15, 20):
        rs = []
        for y in range(1995, 2026 - h):
            names = [t for t in M[y] if pd.notna(X.at[t, y]) and pd.notna(X.at[t, y + h])]
            rs.append(X.loc[names, y].rank().corr(X.loc[names, y + h].rank()))
        ranks[h] = round(float(np.mean(rs)), 2)
    with_data = {y: int(X.reindex(M[2000])[y].notna().sum()) for y in (2000, 2010, 2020, 2025)}
    facts["persistence"] = {name: s.round(4).to_dict() for name, s in lines.items()} | {"rank correlation": ranks, "with data": with_data,
                                                                                       "fifth boundaries": start.quantile([0.2, 0.4, 0.6, 0.8]).round(3).tolist()}
    out["clv-persist"] = {
        "type": "line",
        "title": "Debt of the S&P 500 members of 2000, by how indebted they were in 2000",
        "subtitle": "Median debt without lease liabilities over total assets of three of five equal groups formed in fiscal 2000, followed to 2025",
        "source": SOURCE,
        "format": "percent",
        "x": [str(y) for y in span],
        "series": [{"name": name, "data": values(s)} for name, s in lines.items()],
        "markers": MARKERS,
        "note": [
            f"The {len(start)} members of 2000 with accounts are ranked on their debt over assets in fiscal 2000 and split into five equal groups. "
            f"Each company stays in its group, also after it leaves the index, as long as it has accounts: {with_data[2010]} of them in 2010 and {with_data[2025]} in 2025.",
            f"Ranked every year from 1995, the rank correlation between a company's debt ratio and its own ratio later is on average {ranks[1]:.2f} a year later, "
            f"{ranks[5]:.2f} after five years, {ranks[10]:.2f} after ten and {ranks[20]:.2f} after twenty.",
        ],
    }


def leases_chart(d: dict, out: dict, facts: dict) -> None:
    X, ratio, net, M = d["X"], d["ratio"], d["net"], d["M"]
    with_leases = pd.Series({y: ratio.loc[M[y], y].median() for y in YEARS})
    without = pd.Series({y: X.loc[M[y], y].median() for y in YEARS})
    net_median = pd.Series({y: net.loc[M[y], y].median() for y in YEARS})
    facts["leases"] = {"with": with_leases.round(4).to_dict(), "without": without.round(4).to_dict(), "net": net_median.round(4).to_dict(),
                       "net 1990s": round(net_median.loc[1990:1999].mean(), 4), "net 2021-2025": round(net_median.loc[2021:2025].mean(), 4)}
    later = range(2010, 2026)
    out["clv-leases"] = {
        "type": "tabs",
        "title": "Debt of S&P 500 companies with and without leases",
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "With leases", "format": "percent", "title": "Debt of S&P 500 companies with and without leases",
             "subtitle": "Median total debt over total assets, with and without lease liabilities, fiscal years 2010 to 2025",
             "x": [str(y) for y in later], "markers": [{"x": "2019", "label": "Lease standard"}],
             "series": [{"name": "With leases", "data": values(with_leases.loc[2010:])}, {"name": "Without leases", "data": values(without.loc[2010:])}]},
            {"type": "line", "label": "Net of cash", "format": "percent", "title": "Debt of S&P 500 companies, gross and net of cash",
             "subtitle": "Median debt without lease liabilities over total assets, and the same minus cash and short-term investments, fiscal years 1990 to 2025",
             "x": [str(y) for y in YEARS], "markers": MARKERS,
             "series": [{"name": "Debt", "data": values(without)}, {"name": "Debt minus cash", "data": values(net_median)}]},
        ],
        "note": [
            "From fiscal years that began after 15 December 2018, the US lease standard (ASC 842) puts operating leases on the balance sheet as a liability, "
            "which FinancialModelingPrep counts in total debt. Without leases removes the capital lease obligations line from total debt in every year.",
            "Debt minus cash takes cash, cash equivalents and short-term investments off the debt, so a company with more cash than debt has a negative value.",
        ],
    }


def main() -> None:
    d = prepare(load())
    out, facts = {}, {}
    for build in (level_chart, rates_chart, periods_chart, persistence_chart, leases_chart):
        build(d, out, facts)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    (CLV_CACHE / "facts.json").write_text(json.dumps(facts, indent=1, default=str))
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
