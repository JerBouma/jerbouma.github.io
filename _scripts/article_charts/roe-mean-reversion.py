"""The charts of /articles/roe-mean-reversion.

Writes assets/data/article-charts/roe-mean-reversion.json and nothing else.

The members of the S&P 500 at the end of every year come from the Finance Toolkit's Discovery module, including the
companies that left the index later (kept in MEMBERS). The return on equity and the return on assets of every fiscal
year, the balance sheet and income statement items behind them and each company's sector are read with the Finance
Toolkit and kept in RMR_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/roe-mean-reversion.py

Banks, insurers (health insurers included), real estate companies and utilities are left out. Tickers whose
statements at FinancialModelingPrep now belong to another company with the same ticker are left out (BORROWED, or
BORROWED_UNTIL for the years before the later company joined the index), and so is the second share class of
companies listed twice. A return on equity counts only when the shareholders' equity is above zero at the start and
the end of the fiscal year.

Every year from 2000 to 2014 the members are ranked into fifths on that year's return on equity and followed for ten
fiscal years, so the last year used is fiscal 2024: the data held fiscal 2025 accounts for about 80% of the members
against about 92% for 2024, mostly because of companies whose fiscal year ends in the first months of 2026.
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

SLUG = "roe-mean-reversion"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
RMR_CACHE = Path(os.environ.get("RMR_CACHE", "/root/.cache/website-tools/roe-mean-reversion"))
MEMBERS = Path(os.environ.get("RMR_MEMBERS", "/root/.cache/website-tools/capital-structure/members.pkl"))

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
INCOME = ["Revenue", "Net Income", "Operating Income", "Income Before Tax"]
BALANCE = ["Total Shareholder Equity", "Total Equity", "Total Assets", "Total Debt", "Minority Interest"]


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
    (RMR_CACHE / "r").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = RMR_CACHE / "r" / f"r_{i:05d}.pkl"
        if path.exists():
            continue
        toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        income = toolkit.get_income_statement()
        balance = toolkit.get_balance_sheet_statement()
        pd.to_pickle({"roe": toolkit.ratios.get_return_on_equity(), "roa": toolkit.ratios.get_return_on_assets(),
                      "inc": income[income.index.get_level_values(1).isin(INCOME)],
                      "bs": balance[balance.index.get_level_values(1).isin(BALANCE)], "profile": toolkit.get_profile()}, path)


def load() -> dict:
    if not MEMBERS.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"])
        MEMBERS.parent.mkdir(parents=True, exist_ok=True)
        pd.to_pickle({year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}, MEMBERS)
    fetch()
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(RMR_CACHE / "r" / "r_*.pkl")))]
    roe = years(pd.concat([p["roe"] for p in parts]))
    roa = years(pd.concat([p["roa"] for p in parts]))
    balance = pd.concat([p["bs"] for p in parts])
    income = pd.concat([p["inc"] for p in parts])
    item = lambda table, name: years(table.xs(name, level=1)).reindex(index=roe.index, columns=roe.columns)
    profile = pd.concat([p["profile"] for p in parts], axis=1)
    return {"members": pd.read_pickle(MEMBERS), "roe": roe, "roa": roa.reindex(index=roe.index, columns=roe.columns),
            "equity": item(balance, "Total Shareholder Equity"), "assets": item(balance, "Total Assets"),
            "net_income": item(income, "Net Income"), "profile": profile.loc[:, ~profile.columns.duplicated()]}


class Study:
    def __init__(self, data: dict):
        profile = data["profile"]
        self.sector = profile.loc["Sector"]
        industry = profile.loc["Industry"]
        self.left_out = (set(self.sector[self.sector.isin(LEFT_OUT_SECTORS)].index) | set(industry[industry.isin(LEFT_OUT_INDUSTRIES)].index)
                         | set(BORROWED) | set(SECOND_CLASS) | set(NO_PROFILE_FINANCIALS))
        self.members = data["members"]
        self.equity = data["equity"]
        self.assets = data["assets"]
        positive = (self.equity > 0) & (self.equity.shift(1, axis=1) > 0)
        self.positive = positive
        self.roe = data["roe"].where(positive)
        self.roa = data["roa"].where(self.assets > 0)
        self.multiplier = (self.assets / self.equity).where(self.equity > 0)
        net_income = data["net_income"]
        average_equity = (self.equity + self.equity.shift(1, axis=1)) / 2
        three = positive & positive.shift(1, axis=1) & positive.shift(2, axis=1)
        self.roe_three = ((net_income + net_income.shift(1, axis=1) + net_income.shift(2, axis=1))
                          / (average_equity + average_equity.shift(1, axis=1) + average_equity.shift(2, axis=1))).where(three)

    def counted(self, year: int, table: pd.DataFrame | None = None, without: set | None = None) -> list:
        table = self.roe if table is None else table
        return [t for t in self.members[year] if t not in self.left_out and not (t in BORROWED_UNTIL and year <= BORROWED_UNTIL[t])
                and (not without or t not in without) and t in table.index and pd.notna(table.at[t, year])]

    def median(self, table: pd.DataFrame, year: int) -> float:
        return table.loc[self.counted(year, table), year].median()

    def fifths(self, year: int, table: pd.DataFrame | None = None, without: set | None = None) -> pd.Series:
        table = self.roe if table is None else table
        ranked = table.loc[self.counted(year, table, without), year]
        return pd.qcut(ranked.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)

    def gaps(self, rank_table=None, follow=None, base_years=BASE_YEARS, without=None, backward=False) -> pd.DataFrame:
        """Median of each fifth minus the median of all members, in each year after (or before) the ranking."""
        follow = self.roe if follow is None else follow
        rows = {}
        for year in base_years:
            fifths = self.fifths(year, rank_table, without)
            for q in (1, 3, 5):
                group = fifths[fifths == q].index
                steps = [year - k if backward else year + k for k in range(HORIZON + 1)]
                rows[(year, q)] = [follow.loc[group, y].median() - self.median(follow, y) for y in steps]
        return pd.DataFrame(rows).T.groupby(level=1).mean()

    def both_ways(self) -> tuple:
        """Members of each year 2000 to 2014 with a return on equity in that year and ten years later, ranked once on the first
        year and once on the last, with the gap to the median of all members in every year in between."""
        rows = {"start": {}, "end": {}}
        for year in BASE_YEARS:
            sample = [t for t in self.counted(year) if pd.notna(self.roe.at[t, year + HORIZON])]
            for name, ranked_on in (("start", year), ("end", year + HORIZON)):
                ranked = self.roe.loc[sample, ranked_on]
                fifths = pd.qcut(ranked.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
                for q in (1, 5):
                    group = fifths[fifths == q].index
                    rows[name][(year, q)] = [self.roe.loc[group, year + k].median() - self.median(self.roe, year + k) for k in range(HORIZON + 1)]
        return tuple(pd.DataFrame(rows[name]).T.groupby(level=1).mean() for name in ("start", "end"))

    def split(self) -> pd.DataFrame:
        """The leaders' lead in return on equity over the median of all members, split into return on assets and assets over
        equity: log ratios of the medians, in the year of the ranking and ten years later, averaged over the rankings."""
        rows = []
        for year in BASE_YEARS:
            fifths = self.fifths(year)
            top = fifths[fifths == 5].index
            for k in (0, HORIZON):
                y = year + k
                everyone = self.counted(y)
                rows.append((k, np.log(self.roe.loc[top, y].median() / self.median(self.roe, y)),
                             np.log(self.roa.loc[top, y].median() / self.median(self.roa, y)),
                             np.log(self.multiplier.loc[top, y].median() / self.multiplier.loc[everyone, y].median())))
        return pd.DataFrame(rows, columns=["k", "roe", "roa", "multiplier"]).groupby("k").mean()

    def multiplier_all(self) -> list:
        """Median assets over equity of all members, in the years after each ranking, averaged over the rankings."""
        return [np.mean([self.multiplier.loc[self.counted(year + k), year + k].median() for year in BASE_YEARS]) for k in range(HORIZON + 1)]

    def levels(self, table: pd.DataFrame) -> pd.DataFrame:
        rows = {}
        for year in BASE_YEARS:
            fifths = self.fifths(year)
            for q in (1, 3, 5):
                group = fifths[fifths == q].index
                rows[(year, q)] = [table.loc[group, year + k].median() for k in range(HORIZON + 1)]
        return pd.DataFrame(rows).T.groupby(level=1).mean()

    def spread(self, table: pd.DataFrame, year: int) -> float:
        ranked = table.loc[self.counted(year, table), year]
        return ranked.quantile(0.75) - ranked.quantile(0.25)

    def one_year_reversion(self) -> dict:
        """Share of the gap to the median closed in one year, from a fit of next year's gap on this year's (gaps capped at 50 points)."""
        now, later = [], []
        for year in range(2000, 2024):
            both = [t for t in self.counted(year) if pd.notna(self.roe.at[t, year + 1])]
            now += list((self.roe.loc[both, year] - self.median(self.roe, year)).clip(-0.5, 0.5))
            later += list((self.roe.loc[both, year + 1] - self.median(self.roe, year + 1)).clip(-0.5, 0.5))
        now, later = np.array(now), np.array(later)
        fit = lambda mask: 1 - np.polyfit(now[mask], later[mask], 1)[0]
        return {"all": fit(now == now), "below": fit(now < 0), "above": fit(now > 0)}

    def still_on_top(self) -> float:
        shares = []
        for year in BASE_YEARS:
            fifths, later = self.fifths(year), self.fifths(year + HORIZON)
            top = fifths[fifths == 5].index
            shares.append(later.reindex(top).eq(5).mean())
        return float(np.mean(shares))

    def negative_later_roa(self) -> tuple:
        """Median return on assets of the leaders with equity of zero or below ten years later, and the median of all members."""
        theirs, everyone = [], []
        for year in BASE_YEARS:
            fifths = self.fifths(year)
            top = [t for t in fifths[fifths == 5].index if pd.notna(self.equity.at[t, year + HORIZON]) and self.equity.at[t, year + HORIZON] <= 0]
            theirs += list(self.roa.loc[top, year + HORIZON])
            everyone.append(self.median(self.roa, year + HORIZON))
        return float(pd.Series(theirs).median()), float(np.mean(everyone))

    def negative_later(self) -> float:
        shares = []
        for year in BASE_YEARS:
            fifths = self.fifths(year)
            top = fifths[fifths == 5].index
            shares.append((self.equity.loc[top, year + HORIZON] <= 0).mean())
        return float(np.mean(shares))


def lead_left(gaps: pd.DataFrame, q: int = 5) -> pd.Series:
    return gaps.loc[q] / gaps.loc[q, 0]


def main() -> None:
    study = Study(load())
    after = [str(k) for k in range(HORIZON + 1)]
    forward = study.gaps()
    ranked_start, ranked_end = study.both_ways()
    split = study.split()
    print("lead split, share from return on assets and from assets over equity:", (split[["roa", "multiplier"]].div(split["roe"], axis=0)).round(2).to_dict())
    levels = study.levels(study.roe)
    roa_gaps = study.gaps(follow=study.roa)
    multiplier = study.levels(study.multiplier)
    spread_years = list(range(2000, 2025))
    reversion = study.one_year_reversion()
    three = study.gaps(rank_table=study.roe_three)
    energy = set(study.sector[study.sector == "Energy"].index)
    first_half = study.gaps(base_years=range(2000, 2008))
    second_half = study.gaps(base_years=range(2008, 2015))
    without_energy = study.gaps(without=energy)
    checks = {"three-year average": lead_left(three).iloc[-1], "from the first year": forward.loc[5, 10] / forward.loc[5, 1],
              "rankings 2000-2007": lead_left(first_half).iloc[-1], "rankings 2008-2014": lead_left(second_half).iloc[-1],
              "without energy": lead_left(without_energy).iloc[-1]}
    for name, value in {**{f"reversion {k}": v for k, v in reversion.items()}, **checks,
                        "still on top": study.still_on_top(), "negative equity ten years later": study.negative_later()}.items():
        print(f"{name}: {value:.3f}")
    negative_roa = study.negative_later_roa()
    print(f"return on assets of the leaders with negative equity ten years later: {negative_roa[0]:.3f}, all members {negative_roa[1]:.3f}")
    charts = {}
    charts["rmr-fade"] = {
        "type": "tabs",
        "title": "Lead Over the Median Left After the Ranking",
        "tabs": [
            {"label": "Share of the gap left", "type": "line", "x": after, "xname": "Years after the ranking", "format": "percent",
             "series": [{"name": "Highest fifth", "data": values(lead_left(forward, 5))},
                        {"name": "Lowest fifth", "data": values(lead_left(forward, 1))}]},
            {"label": "Return on equity", "type": "line", "x": after, "xname": "Years after the ranking", "format": "percent",
             "series": [{"name": "Highest fifth", "data": values(levels.loc[5])}, {"name": "Middle fifth", "data": values(levels.loc[3])},
                        {"name": "Lowest fifth", "data": values(levels.loc[1])}]},
        ],
        "subtitle": "Share of each fifth's gap to the median of all members left, S&P 500 members outside finance ranked from 2000 to 2014",
        "source": SOURCE,
        "note": ["Return on equity is net income over the average shareholders' equity of the fiscal year. Years in which the equity is zero or below at the start or the end are left out. The gap is the median of a fifth minus the median of all members in the same year.",
                 f"A fit of each company's gap in the next year on its gap in this year, over all companies and years from 2000 to 2024, gives the same picture: about {reversion['all']:.0%} of a gap closed in a year, {reversion['below']:.0%} for companies below the median and {reversion['above']:.0%} for those above it (gaps capped at 50 percentage points). Fama and French estimated about 40% a year for their measure of profitability and their sample of US companies."],
    }
    charts["rmr-backward"] = {
        "type": "tabs",
        "title": "Gap to the Median Return on Equity",
        "tabs": [
            {"label": "Ranked at the start", "type": "line", "x": after, "xname": "Years after the ranking", "format": "percent",
             "series": [{"name": "Highest fifth", "data": values(ranked_start.loc[5])}, {"name": "Lowest fifth", "data": values(ranked_start.loc[1])}]},
            {"label": "Ranked at the end", "type": "line", "x": after, "xname": "Years after the start", "format": "percent",
             "series": [{"name": "Highest fifth", "data": values(ranked_end.loc[5])}, {"name": "Lowest fifth", "data": values(ranked_end.loc[1])}]},
        ],
        "subtitle": "Each fifth's median minus the median of all members, percentage points, the same companies over the same ten years",
        "source": SOURCE,
        "note": ["For every year from 2000 to 2014 the members with a return on equity in that year and ten years later are ranked into fifths twice: on the first year (first tab) and on the last (second tab). Both tabs use the same companies and the same years of accounts, averaged over the 15 starting years; only the year of the ranking differs."],
    }
    charts["rmr-spread"] = {
        "type": "tabs",
        "title": "Spread of Returns Across Companies",
        "tabs": [
            {"label": "Return on equity", "type": "line", "area": True, "x": [str(y) for y in spread_years], "format": "percent",
             "series": [{"name": "Gap between the upper and lower quarter", "data": values([study.spread(study.roe, y) for y in spread_years])}]},
            {"label": "Return on assets", "type": "line", "area": True, "x": [str(y) for y in spread_years], "format": "percent",
             "series": [{"name": "Gap between the upper and lower quarter", "data": values([study.spread(study.roa, y) for y in spread_years])}]},
        ],
        "subtitle": "Gap between the upper and lower quarter of S&P 500 members outside finance, fiscal years 2000 to 2024, percentage points",
        "source": SOURCE,
        "note": ["The gap is the return of the member a quarter from the top minus that of the member a quarter from the bottom, so the few extremes at either end don't move it.", f"The number of members with a return on equity rises from {len(study.counted(2000))} in 2000 to {len(study.counted(2024))} in 2024, as more of the older accounts are missing from the data. Members whose equity is zero or below are left out of the first tab, not of the second."],
    }
    charts["rmr-leverage"] = {
        "type": "tabs",
        "title": "Leverage and Return on Assets of the Highest Fifth",
        "tabs": [
            {"label": "Assets over equity", "type": "line", "x": after, "xname": "Years after the ranking", "format": "multiple",
             "series": [{"name": "Highest fifth", "data": values(multiplier.loc[5], 2)}, {"name": "All members", "data": values(study.multiplier_all(), 2)}]},
            {"label": "Share of the lead left", "type": "line", "x": after, "xname": "Years after the ranking", "format": "percent",
             "series": [{"name": "Return on equity", "data": values(lead_left(forward, 5))}, {"name": "Return on assets", "data": values(lead_left(roa_gaps, 5))}]},
        ],
        "subtitle": "Highest fifth on return on equity, S&P 500 members outside finance ranked from 2000 to 2014, medians",
        "source": SOURCE,
        "note": [f"Ten years after the ranking about {study.negative_later():.0%} of the highest fifth had shareholders' equity of zero or below and so no return on equity, among them AutoZone, McDonald's, Yum! Brands and Boeing. They drop out of the return on equity and of the assets over equity, not of the return on assets.",
                 "Return on assets is net income over the average total assets of the fiscal year. The second tab shows the gap to the median of all members as a share of the gap in the year of the ranking.",
                 f"Split into its parts (log ratios of the medians), about {split.at[0, 'roa'] / split.at[0, 'roe']:.0%} of the leaders' lead in return on equity came from return on assets in the year of the ranking and about {split.at[0, 'multiplier'] / split.at[0, 'roe']:.0%} from assets over equity; ten years later {split.at[HORIZON, 'roa'] / split.at[HORIZON, 'roe']:.0%} and {split.at[HORIZON, 'multiplier'] / split.at[HORIZON, 'roe']:.0%}. The parts don't add up to the whole, because a median of a product isn't the product of the medians."],
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
