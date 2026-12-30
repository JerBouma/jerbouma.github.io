"""The charts of /articles/earnings-smoothness.

Writes assets/data/article-charts/earnings-smoothness.json and nothing else.

The members of the S&P 500 at the end of every year come from the Finance Toolkit's Discovery module, including the
companies that left the index later (kept in MEMBERS). For every company the Finance Toolkit gives the smoothness of
Francis, LaFond, Olsson and Schipper (2004) over five and ten fiscal years (models.get_earnings_attributes), the P/E
ratio of every fiscal year, the income, cash flow and balance sheet lines behind the smoothness, the sector and the
monthly prices with their total returns. They are kept in CACHE; a missing cache is fetched again:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/earnings-smoothness.py

Banks, insurers and real estate companies are left out, and so are tickers whose data at FinancialModelingPrep now
belong to another company with the same ticker (BORROWED, or BORROWED_UNTIL for the years before the later company
joined the index) and the second share class of companies listed twice.

Smoothness = std(net income / total assets at the start of the year) / std(cash flow from operations / total assets at
the start of the year) over the five fiscal years to the sort year: below 1 when earnings moved less than the cash
flow. At the end of every June from 1995 to 2025 the members of the year before (with a smoothness for the fiscal year
before) are put into five equal groups, from the smoothest earnings to the least smooth, and held for twelve months
with equal weights; the last holding period ends in December 2025.

The measure and the valuation charts also hold fiscal 2025, the last complete fiscal year; the return sorts stop at
fiscal 2024, because a sort on fiscal 2025 would be held from July 2026. A fiscal year is labelled with the calendar year
that holds most of it, so fiscal 2025 of a company whose year ends in January to May 2026 is only in the data with an
end date after 2025: for the members of 2025 the statements and P/E ratios are read again to 30 June 2026 (LATE), every
fiscal year after 2025 is dropped, and they only fill what CACHE doesn't hold.

Monthly total returns are cleaned of two errors in the price data: prices that stand still for two months or more
(and the jump after them) count as missing, and so does a rise of more than 100% in the adjusted price that the
unadjusted price doesn't show (a bad adjustment).
"""

import glob
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "earnings-smoothness"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("ESM_CACHE", "/root/.cache/website-tools/earnings-smoothness/v2"))
MEMBERS = Path(os.environ.get("ESM_MEMBERS", "/root/.cache/website-tools/capital-structure/members.pkl"))

LATE = CACHE.parent / "late"
SOURCE = "S&P 500 members, company financial statements and monthly prices via FinancialModelingPrep; fiscal years 1994 to 2024, data to 31 December 2025"
SOURCE_FISCAL = "S&P 500 members, company financial statements and prices via FinancialModelingPrep; fiscal years 1994 to 2025, the last ending in May 2026"
FIRST, LAST = 1994, 2024  # the return sorts
FISCAL_LAST = 2025  # the measure and the valuation
LATE_END = "2026-06-30"  # fiscal 2025 of the companies whose year ends in January to May 2026
END = pd.Period("2025-12", "M")
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
BORROWED_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
NO_PROFILE_FINANCIALS = ["ETFC", "LM"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate"]
FIFTHS = ["Smoothest", "Second", "Middle", "Fourth", "Least smooth"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def years(table: pd.DataFrame) -> pd.DataFrame:
    table = table[~table.index.duplicated()].copy()
    table.columns = [int(str(c)[:4]) for c in table.columns]
    return table.T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")


def earnings_attributes(toolkit, batch: list, window: int, key: str, start_date: str, end_date: str) -> pd.DataFrame:
    """One company without the lines it needs (Charles Schwab) empties the earnings attributes of its whole batch, so
    such a batch is calculated one company at a time."""
    from financetoolkit import Toolkit

    result = toolkit.models.get_earnings_attributes(window=window)
    if result.empty:
        result = pd.concat([Toolkit([t], api_key=key, start_date=start_date, end_date=end_date, benchmark_ticker=None, progress_bar=False)
                            .models.get_earnings_attributes(window=window) for t in batch])
    return result


def load() -> dict:
    from financetoolkit import Discovery, Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
    if not MEMBERS.exists():
        discovery = Discovery(api_key=key)
        MEMBERS.parent.mkdir(parents=True, exist_ok=True)
        pd.to_pickle({year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}, MEMBERS)
    members = pd.read_pickle(MEMBERS)
    tickers = sorted(set().union(*[set(members[y]) for y in range(FIRST, LAST + 1)]))
    (CACHE / "e").mkdir(parents=True, exist_ok=True)
    if not glob.glob(str(CACHE / "e" / "e_*.pkl")):
        for i in range(0, len(tickers), 40):
            toolkit = Toolkit(tickers[i : i + 40], api_key=key, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            income, cash_flow, balance = toolkit.get_income_statement(), toolkit.get_cash_flow_statement(), toolkit.get_balance_sheet_statement()
            pd.to_pickle({
                "fr5": earnings_attributes(toolkit, tickers[i : i + 40], 5, key, "1985-01-01", "2025-12-31"),
                "fr10": earnings_attributes(toolkit, tickers[i : i + 40], 10, key, "1985-01-01", "2025-12-31"),
                "pe": toolkit.ratios.get_price_to_earnings_ratio(),
                "inc": income[income.index.get_level_values(1).isin(["Net Income", "Net Income from Continuing Operations"])],
                "cf": cash_flow[cash_flow.index.get_level_values(1).isin(["Cash Flow from Operations", "Operating Cash Flow"])],
                "bs": balance[balance.index.get_level_values(1).isin(["Total Assets"])],
                "profile": toolkit.get_profile(),
                "px": toolkit.get_historical_data(period="monthly"),
            }, CACHE / "e" / f"e_{i:05d}.pkl")
    if not (CACHE / "factors.pkl").exists():
        # one-month Treasury bills from Kenneth French's daily factors, compounded into months
        factors = Toolkit(["SPY"], api_key=key, benchmark_ticker=None, progress_bar=False).performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1995-07-01":"2025-12-31"]
        pd.to_pickle((1 + factors).groupby(factors.index.asfreq("M")).prod(min_count=1) - 1, CACHE / "factors.pkl")
    late_tickers = sorted(members[FISCAL_LAST])
    LATE.mkdir(parents=True, exist_ok=True)
    if not glob.glob(str(LATE / "l_*.pkl")):
        for i in range(0, len(late_tickers), 40):
            toolkit = Toolkit(late_tickers[i : i + 40], api_key=key, start_date="2014-01-01", end_date=LATE_END, benchmark_ticker=None, progress_bar=False)
            income, cash_flow, balance = toolkit.get_income_statement(), toolkit.get_cash_flow_statement(), toolkit.get_balance_sheet_statement()
            pd.to_pickle({
                "fr5": earnings_attributes(toolkit, late_tickers[i : i + 40], 5, key, "2014-01-01", LATE_END),
                "pe": toolkit.ratios.get_price_to_earnings_ratio(),
                "inc": income[income.index.get_level_values(1).isin(["Net Income", "Net Income from Continuing Operations"])],
                "cf": cash_flow[cash_flow.index.get_level_values(1).isin(["Cash Flow from Operations", "Operating Cash Flow"])],
                "bs": balance[balance.index.get_level_values(1).isin(["Total Assets"])],
                "profile": toolkit.get_profile(),
            }, LATE / f"l_{i:05d}.pkl")
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(CACHE / "e" / "e_*.pkl")))]
    late = [pd.read_pickle(p) for p in sorted(glob.glob(str(LATE / "l_*.pkl")))]
    cat = lambda key: pd.concat([p[key] for p in parts])
    cat_late = lambda key: pd.concat([p[key] for p in late])
    held = set(pd.concat([p["profile"] for p in parts], axis=1).columns)  # the companies in CACHE
    # the later read fills fiscal 2025 where CACHE lacks it, and every year of the companies CACHE doesn't hold; nothing after fiscal 2025
    def fill(main: pd.DataFrame, extra: pd.DataFrame) -> pd.DataFrame:
        extra = extra.loc[:, [c for c in extra.columns if c <= FISCAL_LAST]]
        keep = ~extra.index.isin(held)[:, None] | (extra.columns == FISCAL_LAST)[None, :]
        extra = extra.where(keep)
        return main.combine_first(extra)
    wide = lambda key, field: (lambda t: t.loc[:, ~t.columns.duplicated()])(pd.concat([p["px"][field] for p in parts], axis=1))
    income, cash_flow, balance = cat("inc"), cat("cf"), cat("bs")
    lines = lambda table, names: [years(table.xs(n, level=1)) for n in names if n in table.index.get_level_values(1)]
    first = lambda found: found[0].combine_first(found[1]) if len(found) > 1 else found[0]
    net = first(lines(income, ["Net Income from Continuing Operations", "Net Income"]))
    cfo = first(lines(cash_flow, ["Cash Flow from Operations", "Operating Cash Flow"]))
    late_net = first(lines(cat_late("inc"), ["Net Income from Continuing Operations", "Net Income"]))
    late_cfo = first(lines(cat_late("cf"), ["Cash Flow from Operations", "Operating Cash Flow"]))
    profile = pd.concat([p["profile"] for p in parts], axis=1)
    profile = profile.loc[:, ~profile.columns.duplicated()]
    late_profile = pd.concat([p["profile"] for p in late], axis=1)
    profile = pd.concat([profile, late_profile.loc[:, ~late_profile.columns.isin(profile.columns)]], axis=1)  # only the companies CACHE doesn't hold
    return {"members": members,
            "smooth5": fill(years(cat("fr5").xs("Smoothness", level=1)), years(cat_late("fr5").xs("Smoothness", level=1))),
            "smooth10": years(cat("fr10").xs("Smoothness", level=1)),
            "pe": fill(years(cat("pe")), years(cat_late("pe"))), "net": fill(net, late_net), "cfo": fill(cfo, late_cfo),
            "assets": fill(years(balance.xs("Total Assets", level=1)), years(cat_late("bs").xs("Total Assets", level=1))),
            "profile": profile.loc[:, ~profile.columns.duplicated()],
            "returns": wide("px", "Return"), "adjusted": wide("px", "Adj Close"), "close": wide("px", "Close"),
            "bills": pd.read_pickle(CACHE / "factors.pkl")["RF"]}


def clean_returns(returns: pd.DataFrame, close: pd.DataFrame) -> pd.DataFrame:
    """Prices that stand still for two months or more, the jump after them, and bad adjustments count as missing."""
    flat = close.diff() == 0
    stale = flat & (flat.shift(1, fill_value=False) | flat.shift(-1, fill_value=False))
    after = stale.shift(1, fill_value=False) & ~stale
    bad_adjustment = (returns > 1) & (close.pct_change(fill_method=None) < 0.5)
    return returns.mask(stale | after | bad_adjustment)


def per_year(returns: pd.Series) -> float:
    return (1 + returns).prod() ** (12 / len(returns)) - 1


class Study:
    def __init__(self, data: dict):
        self.sector = data["profile"].loc["Sector"]
        self.left_out = set(self.sector[self.sector.isin(LEFT_OUT_SECTORS)].index) | set(BORROWED) | set(SECOND_CLASS) | set(NO_PROFILE_FINANCIALS)
        self.members = data["members"]
        self.smooth = {5: data["smooth5"], 10: data["smooth10"]}
        self.pe = data["pe"]
        self.returns = clean_returns(data["returns"], data["close"])
        self.bills = data["bills"]
        start_assets = data["assets"].shift(1, axis=1).where(lambda a: a > 0)
        self.earnings = data["net"].reindex_like(data["assets"]) / start_assets
        self.cash_flow = data["cfo"].reindex_like(data["assets"]) / start_assets
        self.earnings_volatility = self.earnings.T.rolling(5, min_periods=5).std().T
        self.cash_flow_volatility = self.cash_flow.T.rolling(5, min_periods=5).std().T

    def counted(self, year: int) -> list:
        return [t for t in self.members[year] if t not in self.left_out and not (t in BORROWED_UNTIL and year <= BORROWED_UNTIL[t]) and t in self.sector.index]

    def scores(self, table: pd.DataFrame, year: int) -> pd.Series:
        if year not in table.columns:
            return pd.Series(dtype=float)
        score = table.reindex(self.counted(year))[year]
        return score[np.isfinite(score) & (score > 0)]

    def fifths(self, table: pd.DataFrame, by_sector: bool = False, last: int = LAST) -> dict:
        groups = {}
        for year in range(FIRST, last + 1):
            score = self.scores(table, year)
            if len(score) < 50:
                continue
            if by_sector:
                groups[year] = np.ceil(score.groupby(self.sector.reindex(score.index)).rank(pct=True) * 5).clip(1, 5).astype(int)
            else:
                groups[year] = pd.qcut(score.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
        return groups

    @staticmethod
    def months(year: int) -> list:
        return [m for m in pd.period_range(f"{year + 1}-07", f"{year + 2}-06", freq="M") if m <= END]

    def portfolios(self, groups: dict) -> pd.DataFrame:
        rows = []
        for year, group in groups.items():
            returns = self.returns.reindex(index=self.months(year), columns=group.index)
            for month, r in returns.iterrows():
                rows.append({"month": month, **{k: r[group[group == k].index].mean() for k in range(1, 6)}, "All": r.mean()})
        return pd.DataFrame(rows).set_index("month")


def main() -> None:
    study = Study(load())
    facts = {}

    # 1. the measure: earnings against cash flow volatility by fifth, and the share below one by fiscal year, to fiscal 2025
    groups = study.fifths(study.smooth[5])  # the return sorts, to fiscal 2024
    fiscal = study.fifths(study.smooth[5], last=FISCAL_LAST)
    vol_e = {k: np.mean([study.earnings_volatility.reindex(g[g == k].index)[y].median() for y, g in fiscal.items()]) for k in range(1, 6)}
    vol_c = {k: np.mean([study.cash_flow_volatility.reindex(g[g == k].index)[y].median() for y, g in fiscal.items()]) for k in range(1, 6)}
    yearly = {y: study.scores(study.smooth[5], y) for y in range(FIRST, FISCAL_LAST + 1)}
    below_one = {y: (s < 1).mean() for y, s in yearly.items()}
    median = {y: s.median() for y, s in yearly.items()}
    facts["measure"] = {"vol_e": vol_e, "vol_c": vol_c, "below_one": below_one, "median": median, "counted": {y: len(s) for y, s in yearly.items()},
                        "members": {y: len(study.counted(y)) for y in range(FIRST, FISCAL_LAST + 1)}}
    measure = {
        "type": "tabs",
        "title": "How Much Earnings and Cash Flow Moved",
        "tabs": [
            {"label": "By fifth", "type": "bar", "title": "How Much Earnings and Cash Flow Moved, by Fifth of Smoothness",
             "subtitle": "Standard deviation over five fiscal years, % of total assets at the start of each year, median per fifth, averaged over the sorts of 1994 to 2025",
             "x": FIFTHS, "format": "percent",
             "series": [{"name": "Net income", "data": values(vol_e.values())}, {"name": "Cash flow from operations", "data": values(vol_c.values())}]},
            {"label": "By year", "type": "line", "title": "Companies Whose Earnings Moved Less Than Their Cash Flow",
             "subtitle": "Share of S&P 500 members outside finance with a smoothness below 1, five fiscal years to each year, 1994 to 2025",
             "x": [str(y) for y in below_one], "format": "percent", "area": True,
             "series": [{"name": "Earnings smoother than cash flow", "data": values(below_one.values())}]},
        ],
        "source": SOURCE_FISCAL,
        "note": [
            "Smoothness is the standard deviation of net income over the standard deviation of cash flow from operations, both as a share of the total assets at the start of each year, over five fiscal years (Francis, LaFond, Olsson and Schipper, 2004). Below 1 means the reported earnings moved less than the cash the business brought in.",
            "Every year the members of the S&P 500 outside banks, insurers and real estate are put into five equal groups on this ratio. The smoothest fifth holds the lowest ratios.",
            f"The median ratio went from {median[1994]:.2f} in 1994 to {median[FISCAL_LAST]:.2f} in {FISCAL_LAST}. Fiscal 2025 includes the years that end in January to May 2026.",
        ],
    }

    # 2. returns by fifth and the value of one dollar
    port = study.portfolios(groups)
    per_fifth = {k: per_year(port[k]) for k in [1, 2, 3, 4, 5, "All"]}
    gap = port[1] - port[5]
    t_gap = gap.mean() / gap.std() * len(gap) ** 0.5
    facts["returns"] = {"per_fifth": per_fifth, "gap_mean": gap.mean() * 12, "t_gap": t_gap, "months": len(port), "first": str(port.index[0]), "last": str(port.index[-1])}
    wealth = (1 + port[[1, 5, "All"]]).cumprod()
    by_year = port.groupby(port.index.year).apply(lambda p: (1 + p).prod() - 1)
    facts["returns"]["years_smoothest_ahead"] = int((by_year[1] > by_year[5]).sum())
    facts["returns"]["years"] = len(by_year)
    facts["returns"]["wealth_end"] = wealth.iloc[-1].to_dict()
    returns_chart = {
        "type": "tabs",
        "title": "Returns by Fifth of Earnings Smoothness",
        "tabs": [
            {"label": "Per year", "type": "bar", "title": "Return per Year by Fifth of Earnings Smoothness",
             "subtitle": "Total return per year, equal weights, sorted every June, July 1995 to December 2025",
             "x": FIFTHS + ["All members"], "format": "percent",
             "series": [{"name": "Return per year", "data": values(per_fifth.values(), 5)}]},
            {"label": "Value of $1", "type": "line", "title": "Value of $1 by Fifth of Earnings Smoothness",
             "subtitle": "Total return, equal weights, sorted every June, July 1995 = $1, log scale", "log": True,
             "x": [str(m) for m in wealth.index], "format": "price",
             "series": [{"name": "Smoothest fifth", "data": values(wealth[1], 3)}, {"name": "Least smooth fifth", "data": values(wealth[5], 3)},
                        {"name": "All members", "data": values(wealth["All"], 3)}]},
        ],
        "source": SOURCE,
        "note": [
            "At the end of every June the S&P 500 members of the year before outside finance are sorted on the smoothness of their earnings over the five fiscal years to that year and held for twelve months with equal weights. Returns include dividends. The last holding period runs from July to December 2025.",
            f"The smoothest fifth earned {per_fifth[1]:.1%} a year and the least smooth fifth {per_fifth[5]:.1%}. The average monthly gap between them has a t-value of {t_gap:.2f}, so it could simply be chance.",
            "A company whose prices stop, because it was taken over or went bankrupt, drops out from that month on, without the last loss if the data doesn't hold it.",
        ],
    }

    # 3. risk: volatility of the shares and market beta by fifth
    stock_vol = {k: [] for k in range(1, 6)}
    for year, group in groups.items():
        volatility = study.returns.reindex(index=study.months(year), columns=group.index).std() * 12**0.5
        for k in range(1, 6):
            stock_vol[k].append(volatility[group[group == k].index].median())
    stock_vol = {k: np.mean(v) for k, v in stock_vol.items()}
    # beta and alpha on returns above one-month Treasury bills, against all members with equal weights
    bills = study.bills.reindex(port.index)
    market = sm.add_constant((port["All"] - bills).rename("Market"))
    betas, alphas = {}, {}
    for k in range(1, 6):
        fit = sm.OLS(port[k] - bills, market).fit()
        betas[k], alphas[k] = fit.params["Market"], (fit.params["const"] * 12, fit.tvalues["const"])
    spread = sm.OLS(port[1] - port[5], market).fit()
    alphas["spread"] = (spread.params["const"] * 12, spread.tvalues["const"])
    excess = per_year(port["All"] - bills)
    facts["risk"] = {"stock_vol": stock_vol, "betas": betas, "alphas": alphas, "market_above_bills": excess,
                     "beta_gap_calls_for": (betas[5] - betas[1]) * excess,
                     "portfolio_vol": {k: port[k].std() * 12**0.5 for k in [1, 5, "All"]}}
    risk_chart = {
        "type": "tabs",
        "title": "Risk of the Shares by Fifth of Earnings Smoothness",
        "tabs": [
            {"label": "Volatility", "type": "bar", "title": "Volatility of the Shares by Fifth of Earnings Smoothness",
             "subtitle": "Volatility of monthly returns in the twelve months after each sort, per year, median per fifth, average of the sorts of 1995 to 2025",
             "x": FIFTHS, "format": "percent", "series": [{"name": "Volatility", "data": values(stock_vol.values())}]},
            {"label": "Market beta", "type": "bar", "title": "Market Beta by Fifth of Earnings Smoothness",
             "subtitle": "Beta of each fifth's monthly return above one-month Treasury bills against that of all members with equal weights, July 1995 to December 2025",
             "x": FIFTHS, "format": "ratio", "series": [{"name": "Beta", "data": values(betas.values(), 2)}]},
        ],
        "source": SOURCE,
        "note": [
            "Volatility is the standard deviation of a share's monthly total returns in the twelve months after the sort, times the square root of 12. Beta is the slope of a fifth's monthly return above one-month Treasury bills on the same return of all members in the test.",
            f"All members earned {excess:.1%} a year above Treasury bills, so the gap in beta between the two ends calls for about {(betas[5] - betas[1]) * excess:.1%} a year more for the least smooth fifth. The smoothest fifth earned {alphas[1][0]:+.1%} a year more than its beta explains (t-value {alphas[1][1]:.2f}), the least smooth fifth {alphas[5][0]:+.1%} (t-value {alphas[5][1]:.2f}), and the gap between them {alphas['spread'][0]:+.1%} (t-value {alphas['spread'][1]:.2f}): all could simply be chance.",
        ],
    }

    # 4. valuation: earnings yield by fifth, and against the median of the company's own sector
    ep, ep_sector = {k: [] for k in range(1, 6)}, {k: [] for k in range(1, 6)}
    for year, group in fiscal.items():
        yield_ = (1 / study.pe.reindex(group.index)[year]).replace([np.inf, -np.inf], np.nan) if year in study.pe.columns else pd.Series(np.nan, group.index)
        relative = yield_ - yield_.groupby(study.sector.reindex(group.index)).transform("median")
        for k in range(1, 6):
            ep[k].append(yield_[group[group == k].index].median())
            ep_sector[k].append(relative[group[group == k].index].median())
    ep, ep_sector = {k: np.nanmean(v) for k, v in ep.items()}, {k: np.nanmean(v) for k, v in ep_sector.items()}
    facts["value"] = {"ep": ep, "ep_sector": ep_sector}
    value_chart = {
        "type": "tabs",
        "title": "Earnings Yield by Fifth of Earnings Smoothness",
        "tabs": [
            {"label": "All members", "type": "bar", "title": "Earnings Yield by Fifth of Earnings Smoothness",
             "subtitle": "Net income over market value (1 / P/E) at the end of the fiscal year of the sort, median per fifth, average of the sorts of 1994 to 2025",
             "x": FIFTHS, "format": "percent", "series": [{"name": "Earnings yield", "data": values(ep.values())}]},
            {"label": "Within sectors", "type": "bar", "title": "Earnings Yield Against the Company's Own Sector",
             "subtitle": "Earnings yield minus the median of the same sector in the same sort, median per fifth, average of the sorts of 1994 to 2025, percentage points",
             "x": FIFTHS, "format": "percent", "series": [{"name": "Gap to sector median", "data": values(ep_sector.values())}]},
        ],
        "source": SOURCE_FISCAL,
        "note": [
            "The earnings yield is 1 over the P/E ratio of the fiscal year, so a higher yield means a lower price for each dollar of earnings. It keeps the companies with a loss, whose P/E has no meaning.",
            "Within sectors each company's yield is compared with the median yield of its own sector among the members sorted that year.",
        ],
    }

    # 5. checks: the gap between the smoothest and least smooth fifth in other sorts and periods
    def gap_of(p):
        return per_year(p[1]) - per_year(p[5])
    checks = {
        "Main result": (port, gap_of(port)),
        "Within sectors": (lambda p: (p, gap_of(p)))(study.portfolios(study.fifths(study.smooth[5], by_sector=True))),
        "Ten-year window": (lambda p: (p, gap_of(p)))(study.portfolios(study.fifths(study.smooth[10]))),
        "Earnings volatility alone": (lambda p: (p, gap_of(p)))(study.portfolios(study.fifths(study.earnings_volatility))),
        "July 1995 to 2007": (port.loc[:"2007-12"], gap_of(port.loc[:"2007-12"])),
        "2008 to 2025": (port.loc["2008-01":], gap_of(port.loc["2008-01":])),
    }
    facts["checks"] = {name: {"gap": g, "smoothest": per_year(p[1]), "least": per_year(p[5]),
                              "t": ((p[1] - p[5]).mean() / (p[1] - p[5]).std() * len(p) ** 0.5)} for name, (p, g) in checks.items()}
    sectors = {}
    for k in [1, 5]:
        shares = [study.sector.reindex(g[g == k].index).value_counts(normalize=True) for g in groups.values()]
        sectors[k] = pd.concat(shares, axis=1).fillna(0).mean(axis=1)
    sectors["All"] = pd.concat([study.sector.reindex(g.index).value_counts(normalize=True) for g in groups.values()], axis=1).fillna(0).mean(axis=1)
    facts["sectors"] = pd.DataFrame(sectors).round(3).to_dict()
    checks_chart = {
        "type": "bar",
        "title": "Return Gap Between the Smoothest and Least Smooth Fifth",
        "subtitle": "Return per year of the smoothest fifth minus the least smooth fifth, percentage points, main sort and five checks, July 1995 to December 2025",
        "x": list(checks), "format": "percent",
        "series": [{"name": "Smoothest minus least smooth", "data": values([g for _, g in checks.values()])}],
        "source": SOURCE,
        "note": [
            "Within sectors: the fifths are formed inside each sector, so every fifth holds the same mix of sectors. Ten-year window: smoothness over ten fiscal years, as in Francis, LaFond, Olsson and Schipper (2004), from the sort of 1998 on. Earnings volatility alone: sorted on the standard deviation of net income over total assets, without the cash flow.",
            "None of the gaps is large enough to rule out chance: " + "; ".join(f"{name}: t = {v['t']:.2f}" for name, v in facts["checks"].items()) + ".",
            (lambda share: f"In the main sort, utilities were about one in {round(1 / share(1, 'Utilities'))} of the smoothest fifth and one in {round(1 / share(5, 'Utilities'))} of the least smooth. "
             f"Technology companies were about one in {round(1 / share(1, 'Technology'))} of the smoothest fifth and one in {round(1 / share(5, 'Technology'))} of the least smooth.")(lambda k, name: facts["sectors"][k][name]),
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": {"esm-measure": measure, "esm-returns": returns_chart, "esm-risk": risk_chart,
                                             "esm-value": value_chart, "esm-checks": checks_chart}}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o)))


if __name__ == "__main__":
    main()
