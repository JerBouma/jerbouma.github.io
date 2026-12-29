"""The charts of /articles/revenue-growth-persistence.

Writes assets/data/article-charts/revenue-growth-persistence.json and nothing else.

The members of the S&P 500 at the end of every year come from the Finance Toolkit's Discovery module, including the
companies that left the index later (kept in MEMBERS). Revenue, operating income and net income of every fiscal year
and each company's sector are read with the Finance Toolkit and kept in RGP_CACHE; goodwill and total assets of
every fiscal year in GOODWILL_CACHE. Missing caches are fetched again:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/revenue-growth-persistence.py

Banks, insurers and real estate companies are left out. Tickers whose statements at FinancialModelingPrep now belong
to another company with the same ticker are left out (BORROWED, or BORROWED_UNTIL for the years before the later
company joined the index), and so is the second share class of companies listed twice.

Growth is the change in a fiscal year's revenue (or operating or net income) against the year before; a year after a
loss (or zero) ranks lowest, so it counts in the median and as a year below it. A run of k years means growth above the median of that year's group in each of
the k years after the ranking year. Every year from 2000 to 2015 is a start, followed for ten fiscal years to 2025.
A fiscal year is labelled with the calendar year that holds most of it, so fiscal 2025 of a company whose year ends in
January to May 2026 is only in the data with an end date after 2025: the statements are read to 30 June 2026 and every
fiscal year after 2025 is dropped.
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

SLUG = "revenue-growth-persistence"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
RGP_CACHE = Path(os.environ.get("RGP_CACHE", "/root/.cache/website-tools/revenue-growth-persistence"))
GOODWILL_CACHE = Path(os.environ.get("RGP_GOODWILL", "/root/.cache/website-tools/goodwill-impairments"))
MEMBERS = Path(os.environ.get("RGP_MEMBERS", "/root/.cache/website-tools/capital-structure/members.pkl"))

SOURCE = "S&P 500 members and company financial statements via FinancialModelingPrep; fiscal years to 2025, the last ending in May 2026"
PAPER = "Chan, Karceski and Lakonishok (2003), Journal of Finance"
STARTS = range(2000, 2016)
LAST_YEAR = 2025
END_DATE = "2026-06-30"  # fiscal 2025 of the companies whose year ends in January to May 2026
HORIZON = 10
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
BORROWED_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
NO_PROFILE_FINANCIALS = ["ETFC", "LM"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate"]
INCOME = ["Revenue", "Operating Income", "Income Before Tax", "Net Income"]
ACQUISITION = 0.05  # goodwill up by more than 5% of the total assets of the year before


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def years(table: pd.DataFrame) -> pd.DataFrame:
    table = table[~table.index.duplicated()].copy()
    table.columns = [int(str(c)[:4]) for c in table.columns]
    table = table.T.groupby(level=0).last().T
    return table.loc[:, [c for c in table.columns if c <= LAST_YEAR]]


def growth(level: pd.DataFrame) -> pd.DataFrame:
    """Growth against the year before; a year after a loss (or zero) ranks lowest, so it stays in the median as a year below it."""
    before = level.shift(1, axis=1)
    return (level / before - 1).where(before > 0, -np.inf).where(level.notna() & before.notna())


def load() -> dict:
    from financetoolkit import Discovery, Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
    if not MEMBERS.exists():
        discovery = Discovery(api_key=key)
        MEMBERS.parent.mkdir(parents=True, exist_ok=True)
        pd.to_pickle({year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}, MEMBERS)
    members = pd.read_pickle(MEMBERS)
    tickers = sorted(set().union(*[set(members[y]) for y in range(2000, 2026)]))
    (RGP_CACHE / "r").mkdir(parents=True, exist_ok=True)
    if not glob.glob(str(RGP_CACHE / "r" / "r_*.pkl")):
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=key, start_date="1990-01-01", end_date=END_DATE, benchmark_ticker=None, progress_bar=False)
            income = toolkit.get_income_statement()
            pd.to_pickle({"inc": income[income.index.get_level_values(1).isin(INCOME)], "profile": toolkit.get_profile()}, RGP_CACHE / "r" / f"r_{i:05d}.pkl")
    if not (GOODWILL_CACHE / "data.pkl").exists():
        parts = []
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=key, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            balance = toolkit.get_balance_sheet_statement()
            parts.append(balance[balance.index.get_level_values(1).isin(["Goodwill", "Total Assets"])])
        GOODWILL_CACHE.mkdir(parents=True, exist_ok=True)
        pd.to_pickle({"bs": pd.concat(parts)}, GOODWILL_CACHE / "data.pkl")
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(RGP_CACHE / "r" / "r_*.pkl")))]
    income = pd.concat([p["inc"] for p in parts])
    revenue = years(income.xs("Revenue", level=1))
    item = lambda table, name: years(table.xs(name, level=1)).reindex(index=revenue.index, columns=revenue.columns)
    profile = pd.concat([p["profile"] for p in parts], axis=1)
    balance = pd.read_pickle(GOODWILL_CACHE / "data.pkl")["bs"]
    return {"members": members, "revenue": revenue, "operating": item(income, "Operating Income"), "net": item(income, "Net Income"),
            "goodwill": item(balance, "Goodwill"), "assets": item(balance, "Total Assets"),
            "profile": profile.loc[:, ~profile.columns.duplicated()]}


class Study:
    def __init__(self, data: dict):
        profile = data["profile"]
        self.sector = profile.loc["Sector"]
        self.left_out = set(self.sector[self.sector.isin(LEFT_OUT_SECTORS)].index) | set(BORROWED) | set(SECOND_CLASS) | set(NO_PROFILE_FINANCIALS)
        self.members = data["members"]
        self.revenue = data["revenue"]
        self.growth = {"Revenue": growth(self.revenue), "Operating income": growth(data["operating"]), "Net income": growth(data["net"])}
        goodwill, assets = data["goodwill"], data["assets"]
        before = goodwill.shift(1, axis=1)
        # a jump counts only when both years are known; goodwill that goes from zero to a positive value is left unknown,
        # because the data often holds a zero for years in which the company had goodwill
        known = goodwill.notna() & before.notna() & assets.shift(1, axis=1).notna() & ~((before == 0) & (goodwill > 0))
        self.jump = ((goodwill - before) / assets.shift(1, axis=1)).where(known)

    def counted(self, year: int, without: set | None = None) -> list:
        return [t for t in self.members[year] if t not in self.left_out and not (t in BORROWED_UNTIL and year <= BORROWED_UNTIL[t])
                and (not without or t not in without) and t in self.revenue.index]

    def runs(self, measure: str = "Revenue", starts=STARTS, without: set | None = None, by_sector: bool = False) -> list:
        """Share of companies with growth above the median in each of the next k years, averaged over the starts.

        The companies counted for k years are those with revenue growth and growth of the measure in all k years; a year
        after a loss ranks lowest, so it counts in the median and as a year below it."""
        table, revenue_growth = self.growth[measure], self.growth["Revenue"]
        shares = {}
        for start in starts:
            group = self.counted(start, without)
            above = {}
            for k in range(1, HORIZON + 1):
                column = table.loc[group, start + k]
                median = column.groupby(self.sector.reindex(group)).transform("median") if by_sector else column.median()
                above[k] = column > median
            above = pd.DataFrame(above)
            for k in range(1, HORIZON + 1):
                years_k = [start + j for j in range(1, k + 1)]
                present = revenue_growth.loc[group, years_k].notna().all(axis=1) & table.loc[group, years_k].notna().all(axis=1)
                shares[(start, k)] = above.loc[present].iloc[:, :k].all(axis=1).mean()
        return list(pd.Series(shares).unstack().mean())

    def five_year_fifths(self) -> pd.DataFrame:
        """Median growth a year over the five years before and after each start from 2005 to 2020, by fifth of the years before."""
        rows = {}
        for start in range(2005, 2021):
            group = [t for t in self.counted(start) if self.revenue.at[t, start - 5] > 0 and self.revenue.at[t, start] > 0]
            before = (self.revenue.loc[group, start] / self.revenue.loc[group, start - 5]) ** (1 / 5) - 1
            after = ((self.revenue.loc[group, start + 5] / self.revenue.loc[group, start]) ** (1 / 5) - 1).where(self.revenue.loc[group, start + 5] > 0)
            fifth = pd.qcut(before.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
            for q in range(1, 6):
                rows[(start, q)] = (before[fifth == q].median(), after[fifth == q].median())
        return pd.DataFrame(rows, index=["before", "after"]).T.groupby(level=1).mean()

    def ten_year_growth(self) -> dict:
        """Share of companies whose revenue grew faster than each rate a year over the next ten years, averaged over the starts."""
        rates = {}
        for start in STARTS:
            group = [t for t in self.counted(start) if self.revenue.at[t, start] > 0 and self.revenue.at[t, start + HORIZON] > 0]
            rates[start] = (self.revenue.loc[group, start + HORIZON] / self.revenue.loc[group, start]) ** (1 / HORIZON) - 1
        return {threshold: float(np.mean([(r > threshold).mean() for r in rates.values()])) for threshold in (0.05, 0.10, 0.15, 0.20)} | {
            "median": float(np.mean([r.median() for r in rates.values()]))}

    def acquisitions(self, k: int = 5, threshold: float = ACQUISITION) -> dict:
        """Share of companies with a k-year run, split by whether goodwill jumped in one of the k years, starts 2004 to 2015."""
        revenue_growth = self.growth["Revenue"]
        out = {"all": [], "without": [], "with": [], "runs with": []}
        for start in range(2004, 2016):
            group = self.counted(start)
            present = revenue_growth.loc[group, [start + j for j in range(1, k + 1)]].notna().all(axis=1)
            group = present[present].index
            run = pd.DataFrame({j: revenue_growth.loc[group, start + j] > revenue_growth.loc[group, start + j].median() for j in range(1, k + 1)}).all(axis=1)
            deal = pd.DataFrame({j: (self.jump.loc[group, start + j] > threshold).where(self.jump.loc[group, start + j].notna()) for j in range(1, k + 1)})
            known = deal.notna().all(axis=1)
            any_deal = deal.fillna(0).astype(bool).any(axis=1)
            out["all"].append(run.mean())
            out["without"].append(run[known & ~any_deal].mean())
            out["with"].append(run[known & any_deal].mean())
            out["runs with"].append((run & known & any_deal).sum() / (run & known).sum())
        return {name: float(np.mean(v)) for name, v in out.items()}


def main() -> None:
    study = Study(load())
    in_a_row = [str(k) for k in range(1, HORIZON + 1)]
    chance = [0.5 ** k for k in range(1, HORIZON + 1)]
    revenue = study.runs("Revenue")
    operating = study.runs("Operating income")
    net = study.runs("Net income")
    sector = study.runs("Revenue", by_sector=True)
    energy = set(study.sector[study.sector == "Energy"].index)
    checks = {"sector": sector[4], "2000 to 2007": study.runs("Revenue", starts=range(2000, 2008))[4],
              "2008 to 2015": study.runs("Revenue", starts=range(2008, 2016))[4], "without energy": study.runs("Revenue", without=energy)[4]}
    fifths = study.five_year_fifths()
    ten = study.ten_year_growth()
    deals = study.acquisitions()
    wide = study.acquisitions(threshold=0.10)
    charts = {}

    charts["rgp-runs"] = {
        "type": "line",
        "title": "Companies With Revenue Growth Above the Median Every Year",
        "subtitle": "Share of S&P 500 members outside finance, by number of years in a row, starts 2000 to 2015, log scale",
        "x": in_a_row, "xname": "Years in a row", "format": "percent", "log": True,
        "series": [{"name": "Revenue", "data": values(revenue)}, {"name": "Chance", "data": values(chance)}],
        "source": SOURCE,
        "note": [
            f"For every year from 2000 to 2015 the members of that year are followed for ten fiscal years. A run of five years means revenue grew faster than the median of the group in each of the five years after the start. The share is that of the companies with revenue in all those years, averaged over the 16 starts: about 300 companies for a run of five years.",
            "Chance is what a coin toss gives if growth above the median in one year said nothing about the next: half, a quarter, an eighth and so on.",
            f"Measured against the median of the company's own sector instead of all members, {sector[4]:.1%} had a run of five years. Starts from 2000 to 2007 give {checks['2000 to 2007']:.1%}, starts from 2008 to 2015 {checks['2008 to 2015']:.1%}, and without energy companies {checks['without energy']:.1%}.",
        ],
    }

    charts["rgp-profits"] = {
        "type": "line",
        "title": "Companies With Profit Growth Above the Median Every Year",
        "subtitle": "Share of S&P 500 members outside finance, by number of years in a row, starts 2000 to 2015, log scale",
        "x": in_a_row, "xname": "Years in a row", "format": "percent", "log": True,
        "series": [{"name": "Operating income", "data": values(operating)}, {"name": "Net income", "data": values(net)},
                   {"name": "Chance", "data": values(chance)}],
        "source": SOURCE,
        "note": [
            "The same companies and years as for revenue. Growth in operating or net income can't be measured after a year with a loss, so such a year ranks lowest: it counts in the median and as a year below it.",
            f"Chan, Karceski and Lakonishok found for all listed US companies from 1951 to 1998 that 6.3% had sales growth above the median five years in a row, 3.6% operating income before depreciation and 3.0% income before extraordinary items, against 3.1% by chance. They measured growth per share, with dividends reinvested.",
        ],
    }

    labels = ["Slowest fifth", "Second", "Middle", "Fourth", "Fastest fifth"]
    tens = ["Above 5%", "Above 10%", "Above 15%", "Above 20%"]
    charts["rgp-fifths"] = {
        "type": "tabs",
        "title": "Revenue Growth Before and After",
        "tabs": [
            {"label": "Next five years", "type": "bar", "x": labels, "format": "percent",
             "series": [{"name": "Five years before", "data": values(fifths["before"])}, {"name": "Five years after", "data": values(fifths["after"])}]},
            {"label": "Ten years", "type": "bar", "x": tens, "format": "percent",
             "series": [{"name": "Share of companies", "data": values([ten[t] for t in (0.05, 0.10, 0.15, 0.20)])}]},
        ],
        "subtitle": "Revenue growth a year, S&P 500 members outside finance, starts 2005 to 2020 and 2000 to 2015",
        "source": SOURCE,
        "note": [
            "First tab: at every start from 2005 to 2020 the members are ranked into fifths on their growth a year over the five fiscal years before, and the bars are the median growth of each fifth over those five years and the five after, averaged over the 16 starts.",
            f"Second tab: growth a year over the ten fiscal years after each start from 2000 to 2015, for the members with revenue in both years. The median company grew {ten['median']:.1%} a year, before inflation.",
        ],
    }

    charts["rgp-deals"] = {
        "type": "bar",
        "title": "Five Years of Revenue Growth Above the Median, by Acquisitions",
        "subtitle": "Share of S&P 500 members outside finance with a run of five years, starts 2004 to 2015",
        "x": ["All companies", "No large acquisition", "A large acquisition"], "format": "percent",
        "series": [{"name": "Run of five years", "data": values([deals["all"], deals["without"], deals["with"]])}],
        "hlines": [{"value": 0.5 ** 5, "label": "Chance"}],
        "source": SOURCE,
        "note": [
            "A large acquisition is a year in which goodwill rose by more than 5% of the company's total assets of the year before. Goodwill is what a buyer pays above the book value of what it buys, so a jump in it marks a large deal. Years in which goodwill goes from zero to a positive value are left out, because the data often shows a zero where a company had goodwill.",
            f"About {deals['runs with']:.0%} of the companies with a run of five years made at least one large acquisition in those years. With a line at 10% of total assets instead of 5%, the shares are {wide['without']:.1%} without and {wide['with']:.1%} with a large acquisition.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps({"revenue": [round(v, 4) for v in revenue], "operating": [round(v, 4) for v in operating], "net": [round(v, 4) for v in net],
                      "checks": {k: round(v, 4) for k, v in checks.items()}, "fifths": fifths.round(4).to_dict(), "ten": {str(k): round(v, 4) for k, v in ten.items()},
                      "deals": {k: round(v, 4) for k, v in deals.items()}}, indent=1))


if __name__ == "__main__":
    main()
