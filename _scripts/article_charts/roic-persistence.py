"""The charts of /articles/roic-persistence.

Writes assets/data/article-charts/roic-persistence.json and nothing else.

The members of the S&P 500 at the end of every year come from the Finance Toolkit's Discovery module, including the
companies that left the index later (kept in MEMBERS). The return on invested capital of every fiscal year, the
balance sheet items behind it and each company's sector are read with the Finance Toolkit and kept in ROP_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/roic-persistence.py

Banks, insurers (health insurers included), real estate companies and utilities are left out. Tickers whose
statements at FinancialModelingPrep now belong to another company with the same ticker are left out (BORROWED, or
BORROWED_UNTIL for the years before the later company joined the index), and so is the second share class of
companies listed twice. ETFC and LM are financial companies without a profile.

Every year from 2000 to 2014 the members are ranked into fifths on that year's ROIC and followed for ten fiscal
years, so the last year used is fiscal 2024: the data held no fiscal 2025 accounts for about one company in seven,
mostly those whose fiscal year ends in the first months of 2026.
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

SLUG = "roic-persistence"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
ROP_CACHE = Path(os.environ.get("ROP_CACHE", "/root/.cache/website-tools/roic-persistence"))
MEMBERS = Path(os.environ.get("ROP_MEMBERS", "/root/.cache/website-tools/capital-structure/members.pkl"))

SOURCE = "S&P 500 members and company financial statements via FinancialModelingPrep; fiscal years to 2024, data to 31 December 2025"
BASE_YEARS = range(2000, 2015)
HORIZON = 10
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
BORROWED_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
NO_PROFILE_FINANCIALS = ["ETFC", "LM"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate", "Utilities"]
LEFT_OUT_INDUSTRIES = ["Medical - Healthcare Plans"]
INCOME = ["Revenue", "Operating Income", "Income Tax Expense", "Income Before Tax", "Research and Development Expenses", "Net Income"]
BALANCE = ["Total Equity", "Total Debt", "Capital Lease Obligations", "Goodwill", "Cash and Short Term Investments", "Total Assets"]
FIFTHS = {5: "Highest fifth", 4: "Second fifth", 3: "Middle fifth", 2: "Fourth fifth", 1: "Lowest fifth"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def years(table: pd.DataFrame) -> pd.DataFrame:
    table = table[~table.index.duplicated()].copy()
    table.columns = [int(str(c)[:4]) for c in table.columns]
    return table.T.groupby(level=0).last().T


def fetch() -> None:
    from financetoolkit import Toolkit

    members = pd.read_pickle(MEMBERS)
    tickers = sorted(set().union(*members.values()))
    (ROP_CACHE / "r").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = ROP_CACHE / "r" / f"r_{i:05d}.pkl"
        if path.exists():
            continue
        toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        income = toolkit.get_income_statement()
        balance = toolkit.get_balance_sheet_statement()
        pd.to_pickle({"roic": toolkit.ratios.get_return_on_invested_capital(), "inc": income[income.index.get_level_values(1).isin(INCOME)],
                      "bs": balance[balance.index.get_level_values(1).isin(BALANCE)], "profile": toolkit.get_profile()}, path)


def load() -> dict:
    if not MEMBERS.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"])
        MEMBERS.parent.mkdir(parents=True, exist_ok=True)
        pd.to_pickle({year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}, MEMBERS)
    fetch()
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(ROP_CACHE / "r" / "r_*.pkl")))]
    roic = years(pd.concat([p["roic"] for p in parts]))
    balance = pd.concat([p["bs"] for p in parts])
    item = lambda name: years(balance.xs(name, level=1)).reindex(index=roic.index, columns=roic.columns)
    profile = pd.concat([p["profile"] for p in parts], axis=1)
    return {"members": pd.read_pickle(MEMBERS), "roic": roic, "equity": item("Total Equity"), "debt": item("Total Debt"),
            "leases": item("Capital Lease Obligations"), "goodwill": item("Goodwill"), "profile": profile.loc[:, ~profile.columns.duplicated()]}


class Study:
    def __init__(self, data: dict):
        profile = data["profile"]
        self.sector = profile.loc["Sector"]
        industry = profile.loc["Industry"]
        self.left_out = (set(self.sector[self.sector.isin(LEFT_OUT_SECTORS)].index) | set(industry[industry.isin(LEFT_OUT_INDUSTRIES)].index)
                         | set(BORROWED) | set(SECOND_CLASS) | set(NO_PROFILE_FINANCIALS))
        self.members = data["members"]
        roic = data["roic"]
        capital = data["equity"] + data["debt"]
        self.capital = (capital + capital.shift(1, axis=1)) / 2
        self.roic = roic.where(self.capital > 0)
        self.nopat = roic * self.capital
        goodwill = data["goodwill"].fillna(0)
        self.goodwill = (goodwill + goodwill.shift(1, axis=1)) / 2
        without_goodwill = self.capital - self.goodwill
        self.roic_without_goodwill = (self.nopat / without_goodwill).where((without_goodwill > 0) & self.roic.notna())
        leases = data["leases"].fillna(0)
        without_leases = capital - leases
        without_leases = (without_leases + without_leases.shift(1, axis=1)) / 2
        self.roic_without_leases = (self.nopat / without_leases).where((without_leases > 0) & self.roic.notna())

    def counted(self, year: int, sectors_out: tuple = ()) -> list:
        return [t for t in self.members[year] if t not in self.left_out and not (t in BORROWED_UNTIL and year <= BORROWED_UNTIL[t])
                and t in self.roic.index and pd.notna(self.roic.at[t, year]) and self.sector.get(t) not in sectors_out]

    def fifths(self, year: int, sort=None, by=None, sectors_out: tuple = ()) -> pd.Series:
        sort = self.roic if sort is None else sort
        names = [t for t in self.counted(year, sectors_out) if pd.notna(sort.at[t, year])]
        value = sort.loc[names, year]
        if by is None:
            return pd.qcut(value.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
        out = {}
        for _, group in value.groupby(by.reindex(value.index)):
            if len(group) >= 10:
                out.update(pd.qcut(group.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int).to_dict())
        return pd.Series(out)

    def paths(self, bases=BASE_YEARS, value=None, **kwargs) -> pd.DataFrame:
        value = self.roic if value is None else value
        out = {}
        for year in bases:
            fifth = self.fifths(year, **kwargs)
            for q in FIFTHS:
                out[(year, q)] = [value.loc[fifth[fifth == q].index, year + k].median() for k in range(HORIZON + 1)]
        return pd.DataFrame(out).T.groupby(level=1).mean()

    @staticmethod
    def lead_left(paths: pd.DataFrame) -> pd.Series:
        return (paths.loc[5] - paths.loc[3]) / (paths.loc[5, 0] - paths.loc[3, 0])

    def later(self, q: int, bases=BASE_YEARS) -> pd.Series:
        places = []
        for year in bases:
            fifth = self.fifths(year)
            later = self.roic.loc[self.counted(year + HORIZON), year + HORIZON]
            cuts = later.quantile([0.2, 0.4, 0.6, 0.8]).values
            for t in fifth[fifth == q].index:
                v = self.roic.at[t, year + HORIZON]
                places.append(0 if pd.isna(v) else int(np.searchsorted(cuts, v)) + 1)
        return pd.Series(places).value_counts(normalize=True)

    def growth(self, bases=BASE_YEARS) -> dict:
        rows = []
        for year in bases:
            fifth = self.fifths(year)
            for q in (5, 3):
                names = [t for t in fifth[fifth == q].index if pd.notna(self.roic.at[t, year + HORIZON])]
                rows.append({"q": q, "profit": (self.nopat.loc[names, year + HORIZON] / self.nopat.loc[names, year]).median(),
                             "capital": (self.capital.loc[names, year + HORIZON] / self.capital.loc[names, year]).median(),
                             "goodwill_start": (self.goodwill.loc[names, year] / self.capital.loc[names, year]).median(),
                             "goodwill_end": (self.goodwill.loc[names, year + HORIZON] / self.capital.loc[names, year + HORIZON]).median()})
        return pd.DataFrame(rows).groupby("q").mean().to_dict(orient="index")

    def by_base_year(self) -> pd.Series:
        out = {}
        for year in BASE_YEARS:
            fifth = self.fifths(year)
            top, middle = fifth[fifth == 5].index, fifth[fifth == 3].index
            start = self.roic.loc[top, year].median() - self.roic.loc[middle, year].median()
            end = self.roic.loc[top, year + HORIZON].median() - self.roic.loc[middle, year + HORIZON].median()
            out[year] = end / start
        return pd.Series(out)


def main() -> None:
    study = Study(load())
    after = [str(k) for k in range(HORIZON + 1)]
    paths = study.paths()
    lead = study.lead_left(paths)
    charts = {}

    charts["rop-fade"] = {
        "type": "tabs",
        "title": "Return on Invested Capital After the Ranking",
        "tabs": [
            {"label": "Highest, middle and lowest fifth", "type": "line", "x": after, "xname": "Years after the ranking", "format": "percent",
             "series": [{"name": FIFTHS[q], "data": values(paths.loc[q])} for q in (5, 3, 1)]},
            {"label": "All five fifths", "type": "line", "x": after, "xname": "Years after the ranking", "format": "percent",
             "series": [{"name": FIFTHS[q], "data": values(paths.loc[q])} for q in (5, 4, 3, 2, 1)]},
        ],
        "subtitle": "Median ROIC of each fifth of S&P 500 members outside finance, ranked on one fiscal year from 2000 to 2014, average of the 15 rankings",
        "source": SOURCE,
        "note": [
            "Every year from 2000 to 2014 the members of the index at the end of the year, without banks, insurers, real estate companies and utilities, are ranked into five equal groups on that fiscal year's return on invested capital. Each group keeps the same companies for ten years; a line is the average of the 15 rankings.",
            "ROIC is the operating profit after tax at the effective tax rate over the average of equity plus debt at the start and the end of the year. Years where equity plus debt is zero or negative are left out. A company whose accounts stop drops out of its group's median from that year.",
        ],
    }

    places = {q: study.later(q) for q in (5, 1)}
    labels = ["Highest fifth", "Second fifth", "Middle fifth", "Fourth fifth", "Lowest fifth", "No ROIC that year"]
    order = [5, 4, 3, 2, 1, 0]
    charts["rop-later"] = {
        "type": "tabs",
        "title": "Where Companies Stood Ten Years Later",
        "tabs": [
            {"label": "Highest fifth at the start", "type": "bar", "x": labels, "format": "percent",
             "series": [{"name": "Share of the companies", "data": values([places[5].get(q, 0) for q in order])}]},
            {"label": "Lowest fifth at the start", "type": "bar", "x": labels, "format": "percent",
             "series": [{"name": "Share of the companies", "data": values([places[1].get(q, 0) for q in order])}]},
        ],
        "subtitle": "Fifth of the ROIC ranking of S&P 500 members ten fiscal years after the ranking, companies ranked from 2000 to 2014",
        "source": SOURCE,
        "note": [
            "Ten years after each ranking every company is placed against the ROIC of the index members of that later year. With no persistence at all, a fifth of the companies would land in each group.",
            "No ROIC that year means there was no figure ten years later: in about six cases out of seven the company's accounts had ended, as they do after a takeover, a buyout or a failure, and in the rest the data has a gap that year or equity plus debt was zero or below. Companies that disappeared before they could be ranked are not in the sample at all, so this share understates how many companies vanish.",
        ],
    }

    growth = study.growth()
    charts["rop-growth"] = {
        "type": "bar",
        "title": "Profit and Capital Ten Years After the Ranking",
        "x": ["Operating profit after tax", "Invested capital"],
        "format": "multiple",
        "series": [{"name": "Highest fifth", "data": values([growth[5]["profit"], growth[5]["capital"]], 3)},
                   {"name": "Middle fifth", "data": values([growth[3]["profit"], growth[3]["capital"]], 3)}],
        "subtitle": "Median of each company's level in the tenth year over its level in the year of the ranking, S&P 500 members outside finance ranked from 2000 to 2014",
        "source": SOURCE,
        "note": [
            "Only companies with accounts in both years are counted. Invested capital is the average of equity plus debt over the fiscal year, the base of the return on invested capital.",
            f"Goodwill, the part of acquisition prices above the value of what was bought, was a median {growth[5]['goodwill_start']:.0%} of the highest fifth's invested capital in the year of the ranking and {growth[5]['goodwill_end']:.0%} ten years later.",
        ],
    }

    base = study.by_base_year()
    charts["rop-start"] = {
        "type": "bar",
        "title": "Lead of the Highest Fifth Left After Ten Years",
        "x": [str(y) for y in base.index],
        "xname": "Year of the ranking",
        "format": "percent",
        "series": [{"name": "Lead left", "data": values(base)}],
        "subtitle": "Gap in median ROIC between the highest and the middle fifth ten years after the ranking, as a share of the gap in the year of the ranking",
        "source": SOURCE,
        "note": [
            "Each bar follows the same companies for ten fiscal years, so a bar for 2005 ends in 2015. The rankings overlap in time: neighbouring bars share most of their years and are not separate tests.",
            "A value below zero means the highest fifth of that year ended below the middle fifth of the same year.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")

    # numbers in the text
    print("paths", (paths[[0, 1, 5, 6, 10]] * 100).round(1).to_dict())
    print("lead left", lead.round(2).tolist())
    print("places top", (places[5] * 100).round(1).to_dict(), "bottom", (places[1] * 100).round(1).to_dict())
    print("growth", {q: {k: round(v, 3) for k, v in g.items()} for q, g in growth.items()})
    print("by base year", base.round(2).to_dict())
    print("three-year sort", study.lead_left(study.paths(sort=study.roic.T.rolling(3, min_periods=3).mean().T)).round(2).iloc[[5, 10]].tolist())
    print("within sector", study.lead_left(study.paths(by=study.sector)).round(2).iloc[[5, 10]].tolist())
    print("without energy", study.lead_left(study.paths(sectors_out=("Energy",))).round(2).iloc[[5, 10]].tolist())
    print("without goodwill (same companies)", study.lead_left(study.paths(value=study.roic_without_goodwill)).round(2).iloc[[5, 10]].tolist())
    print("without leases (same companies)", study.lead_left(study.paths(value=study.roic_without_leases)).round(2).iloc[[5, 10]].tolist())
    print("2010-2014 only", study.lead_left(study.paths(bases=range(2010, 2015))).round(2).iloc[[5, 10]].tolist())
    print("2005-2014 only", study.lead_left(study.paths(bases=range(2005, 2015))).round(2).iloc[[5, 10]].tolist())
    print("counted per year", {y: len(study.counted(y)) for y in (2000, 2005, 2010, 2014, 2024, 2025)})
    energy = {y: sum(study.sector.get(t) == "Energy" for t in study.fifths(y)[lambda s: s == 5].index) for y in (2004, 2005, 2006)}
    print("energy in highest fifth", energy, {y: int((study.fifths(y) == 5).sum()) for y in (2004, 2005, 2006)})


if __name__ == "__main__":
    main()
