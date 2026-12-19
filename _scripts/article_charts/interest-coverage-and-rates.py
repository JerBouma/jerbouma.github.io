"""The charts of /articles/interest-coverage-and-rates.

Writes assets/data/article-charts/interest-coverage-and-rates.json and nothing else.

The interest coverage of all US non-financial corporations comes from the national accounts on FRED (free key in
FRED_API_KEY): profits before tax (without inventory valuation and capital consumption adjustments, A464RC1A027NBEA)
plus net interest and miscellaneous payments (B471RC1A027NBEA), over the net interest. It is read straight from FRED
until the Finance Toolkit has it as `economics.get_corporate_interest_coverage_ratio()`. Moody's Baa yields come from
`FixedIncome.get_moodys_corporate_bond_yields()`.

The S&P 500 members at every month-end and their daily returns (adjusted for splits and dividends, cleaned of the same
price errors) are those of /articles/lottery-stocks-skewness, kept in RETURNS_CACHE by
`_scripts/article_charts/lottery-stocks-skewness.py` (run that first on a new machine); sectors come from the company
profiles that `_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE. The interest coverage ratio and
the statement items of every company that was ever a member are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/interest-coverage-and-rates.py

The interest coverage ratio is operating income over interest expense on the yearly accounts
(`toolkit.ratios.get_interest_coverage_ratio()`). A company counts for fiscal year Y when it was a member at the end of
April of Y + 1, outside financial companies and real estate, and reported an interest expense. The test starts with
fiscal 2008: before that only about half of the members with debt (63% in 2007) show an interest expense in the data.
"""

import glob
import json
import logging
import os
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "interest-coverage-and-rates"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("ICR_CACHE", "/root/.cache/website-tools/interest-coverage"))
RETURNS_CACHE = Path(os.environ.get("ICR_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("ICR_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
BEA = "US Bureau of Economic Analysis, national income and product accounts, table 1.14; data to 31 December 2025"
MOODYS = "Moody's seasoned Baa corporate bond yield via FRED; data to 31 December 2025"
SOURCE = "S&P 500 members and financial statements via FinancialModelingPrep; data to 31 December 2025"
SOURCE_RATE = "S&P 500 members and financial statements via FinancialModelingPrep; Moody's Baa yield via FRED; data to 31 December 2025"
SOURCE_PRICES = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
SOURCE_BOTH = "S&P 500 financial statements via FinancialModelingPrep; US Bureau of Economic Analysis, table 1.14; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
YEARS = list(range(2008, 2025))
FIFTHS = ["Lowest", "2", "3", "4", "Highest"]
INC = ["Operating Income", "Interest Expense"]
BS = ["Total Debt", "Capital Lease Obligations"]


def download(url, **params):
    for _ in range(5):
        response = requests.get(url, params=params, timeout=90)
        if response.ok:
            return response.json()
        time.sleep(3)
    raise RuntimeError(f"{url.split('?')[0]} answered {response.status_code}")


def fred_yearly(series):
    data = download("https://api.stlouisfed.org/fred/series/observations", series_id=series,
                    api_key=os.environ["FRED_API_KEY"], file_type="json")
    return pd.Series({int(o["date"][:4]): float(o["value"]) for o in data["observations"] if o["value"] != "."})


def baa_monthly():
    from financetoolkit import FixedIncome

    fixed_income = FixedIncome(start_date="1919-01-01", end_date="2025-12-31", fred_api_key=os.environ["FRED_API_KEY"])
    yields = fixed_income.get_moodys_corporate_bond_yields(period="monthly")
    yields.index = yields.index.to_timestamp()
    return yields["Baa"]


def load_statements(tickers):
    """The interest coverage ratio and the statement items of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "s").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = CACHE / "s" / f"s_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
            income, balance = toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()
            pd.to_pickle({"icr": toolkit.ratios.get_interest_coverage_ratio(),
                          "inc": income[income.index.get_level_values(1).isin(INC)],
                          "bs": balance[balance.index.get_level_values(1).isin(BS)]}, path)
    paths = sorted(glob.glob(str(CACHE / "s" / "s_*.pkl")))

    def by_year(frame):
        frame = frame[~frame.index.duplicated()]
        frame.columns = [int(str(c)) for c in frame.columns]
        return frame

    icr = by_year(pd.concat([pd.read_pickle(p)["icr"] for p in paths]))
    income = by_year(pd.concat([pd.read_pickle(p)["inc"] for p in paths]))
    balance = by_year(pd.concat([pd.read_pickle(p)["bs"] for p in paths]))
    return {"icr": icr, "ie": income.xs("Interest Expense", level=1), "oi": income.xs("Operating Income", level=1),
            "debt": balance.xs("Total Debt", level=1), "lease": balance.xs("Capital Lease Obligations", level=1)}


def load_profiles():
    profiles = [pd.read_pickle(path)["profile"].T for path in sorted(glob.glob(str(PROFILE_CACHE / "z" / "z_*.pkl")))]
    profiles = pd.concat(profiles)
    return profiles[~profiles.index.duplicated()]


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


def r(value, digits=4):
    return None if value is None or not np.isfinite(value) else round(float(value), digits)


def tvalue(series):
    series = series.dropna()
    return series.mean() / series.std() * np.sqrt(len(series))


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def build():
    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    part = load_statements(tickers)
    sector = load_profiles()["Sector"]

    def get(name, ticker, year):
        frame = part[name]
        return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan

    rows = []
    for year in range(2005, 2025):
        for ticker in members.get(f"{year + 1}-04", []):
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            debt = [get("debt", ticker, y) - (0 if np.isnan(get("lease", ticker, y)) else get("lease", ticker, y)) for y in (year - 1, year)]
            with_leases = [get("debt", ticker, y) for y in (year - 1, year)]
            rows.append({"Ticker": ticker, "Year": year, "icr": get("icr", ticker, year), "ie": get("ie", ticker, year),
                         "oi": get("oi", ticker, year), "debt": np.nanmean(debt), "debt_leases": np.nanmean(with_leases),
                         "has_debt": get("debt", ticker, year) > 0})
    every = pd.DataFrame(rows)
    study = every[(every.Year >= 2008) & (every.ie > 0)].replace([np.inf, -np.inf], np.nan).dropna(subset=["icr"]).copy()
    return every, study, members


def main():
    every, study, members = build()
    charts = {}

    # 1. the long history: coverage of all US non-financial corporations and the Baa yield
    net_interest, profits = fred_yearly("B471RC1A027NBEA"), fred_yearly("A464RC1A027NBEA")
    coverage = ((profits + net_interest) / net_interest).loc[1929:2025]
    baa = baa_monthly()
    baa_year = baa.groupby(baa.index.year).mean().loc[1929:2025]
    long_years = list(range(1929, 2026))
    post_war = pd.DataFrame({"c": coverage, "b": baa_year}).loc[1947:2025]
    correlation = np.corrcoef(np.log(post_war.c), post_war.b)[0, 1]
    charts["icr-history"] = {
        "title": "Interest coverage of US non-financial corporations and the corporate bond yield", "type": "tabs", "tabs": [
            {"label": "Interest coverage", "title": "Interest coverage of US non-financial corporations",
             "subtitle": "Profits before tax plus net interest, over net interest, all US non-financial corporations, times, 1929 to 2025",
             "source": BEA, "type": "line", "format": "number", "digits": 1, "area": True,
             "x": [str(y) for y in long_years], "series": [{"name": "Interest coverage", "data": [r(coverage.get(y), 2) for y in long_years]}],
             "markers": [{"x": "1932", "label": "Depression"}, {"x": "1982", "label": "Volcker"}, {"x": "2022", "label": "Rate hikes"}]},
            {"label": "Baa bond yield", "title": "Yield on Baa-rated US corporate bonds",
             "subtitle": "Moody's seasoned Baa corporate bond yield, yearly average of monthly values, 1929 to 2025",
             "source": MOODYS, "type": "line", "format": "percent", "digits": 1,
             "x": [str(y) for y in long_years], "series": [{"name": "Baa yield", "data": [r(baa_year.get(y)) for y in long_years]}],
             "markers": [{"x": "1932", "label": "Depression"}, {"x": "1982", "label": "Volcker"}, {"x": "2022", "label": "Rate hikes"}]},
        ],
        "note": [
            "Net interest is the interest US non-financial corporations pay minus the interest they receive, with miscellaneous payments, as the national accounts record it. Profits before tax are without the inventory valuation and capital consumption adjustments, so they follow company accounts more closely. Profits before tax plus net interest stand in for operating profit before interest.",
            f"From 1947 to 2025 the correlation between the Baa yield and the logarithm of interest coverage is {correlation:.2f}: years of high yields were mostly years of low coverage.",
        ],
    }

    # 2. the rate companies paid against the market yield
    rated = study[(study.debt > 0)].assign(rate=lambda d: d.ie / d.debt)
    rated = rated[rated.rate < 0.3]
    paid = rated.groupby("Year").rate.median()
    rated_leases = study[(study.debt_leases > 0)].assign(rate=lambda d: d.ie / d.debt_leases)
    paid_leases = rated_leases[rated_leases.rate < 0.3].groupby("Year").rate.median()
    x = [str(y) for y in YEARS]
    charts["icr-rate"] = {
        "title": "Interest rate S&P 500 companies paid on their debt and the Baa bond yield", "type": "line", "format": "percent", "digits": 1,
        "subtitle": "S&P 500 non-financial members, median interest expense over average debt by fiscal year, and the yearly average Baa yield, 2008 to 2024",
        "source": SOURCE_RATE, "x": x, "series": [
            {"name": "Baa bond yield", "data": [r(baa_year.get(y)) for y in YEARS]},
            {"name": "Rate paid on debt", "data": [r(paid.get(y)) for y in YEARS]}],
        "markers": [{"x": "2022", "label": "Rate hikes"}],
        "note": [
            "The rate paid is each company's interest expense over the average of its debt at the start and end of the fiscal year, without lease liabilities; the line is the median over the members. A rate above 30% is left out as a data error.",
            "Most debt of these companies is in bonds with a fixed coupon, so the rate paid moves only as old bonds mature and new ones are issued.",
        ],
    }

    # 3. the S&P 500 coverage and the share below 1.5
    median = study.groupby("Year").icr.median()
    low = study.groupby("Year").icr.apply(lambda v: (v < 1.5).mean())
    counts = study.groupby("Year").size()
    charts["icr-sp500"] = {
        "title": "Interest coverage of S&P 500 companies", "type": "tabs", "tabs": [
            {"label": "Median", "title": "Interest coverage of the median S&P 500 company",
             "subtitle": "S&P 500 non-financial members with an interest expense, median operating income over interest expense, times, fiscal years 2008 to 2024",
             "source": SOURCE, "type": "line", "format": "number", "digits": 1, "x": x,
             "series": [{"name": "Median coverage", "data": [r(median.get(y), 2) for y in YEARS]}],
             "markers": [{"x": "2009", "label": "Recession"}, {"x": "2020", "label": "Pandemic"}, {"x": "2022", "label": "Rate hikes"}]},
            {"label": "Below 1.5 times", "title": "S&P 500 companies whose operating income covered their interest less than 1.5 times",
             "subtitle": "S&P 500 non-financial members with an interest expense, share with an interest coverage below 1.5, fiscal years 2008 to 2024",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 0, "x": x,
             "series": [{"name": "Share below 1.5 times", "data": [r(low.get(y)) for y in YEARS]}],
             "markers": [{"x": "2009", "label": "Recession"}, {"x": "2020", "label": "Pandemic"}, {"x": "2022", "label": "Rate hikes"}]},
        ],
        "note": [
            f"Interest coverage is operating income over interest expense. Companies without an interest expense are left out: between {counts.min()} and {counts.max()} members a year remain.",
            "Before fiscal 2008 many members with debt show no interest expense in the data (only about half in 2005 and 2006 and 63% in 2007, against 92% in 2008), so the company figures start there.",
        ],
    }

    # same companies, fiscal 2021 and 2024
    indexed = study.set_index(["Ticker", "Year"])
    both = [t for t in study[study.Year == 2021].Ticker if (t, 2024) in indexed.index]
    before, after = indexed.loc[[(t, 2021) for t in both]], indexed.loc[[(t, 2024) for t in both]]
    interest_growth = np.nanmedian(after.ie.values / before.ie.values - 1)
    profit_growth = np.nanmedian(after.oi.values / before.oi.values - 1)

    # 4. the return in the year after the accounts, by fifth on coverage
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
    priced = study.assign(Excess=[excess.get(k, np.nan) for k in zip(study.Ticker, study.Year)]).dropna(subset=["Excess"])
    priced["F"] = priced.groupby("Year").icr.transform(fifths)
    by_fifth = priced.groupby(["Year", "F"]).Excess.mean().unstack()
    gap = by_fifth[1] - by_fifth[5]
    baa_change = pd.Series({y: baa.loc[f"{y + 2}-04"].iloc[0] - baa.loc[f"{y + 1}-04"].iloc[0] for y in gap.index})
    rising = baa_change > 0
    charts["icr-returns"] = {
        "title": "Return in the year after the accounts, by fifth on interest coverage", "type": "tabs", "tabs": [
            {"label": "By fifth", "title": "Return in the year after the accounts, by fifth on interest coverage",
             "subtitle": "S&P 500 non-financial members, average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 2008 to 2023",
             "source": SOURCE_PRICES, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Interest coverage, fifth",
             "series": [{"name": "All years", "data": [r(v) for v in by_fifth.mean()]},
                        {"name": "Years the Baa yield rose", "data": [r(v) for v in by_fifth[rising.values].mean()]}]},
            {"label": "Each year", "title": "Lowest minus highest fifth on interest coverage, each year",
             "subtitle": "S&P 500 non-financial members, return of the lowest-coverage fifth minus the highest-coverage fifth over the year from 1 May after the fiscal year, fiscal years 2008 to 2023",
             "source": SOURCE_PRICES, "type": "bar", "format": "percent", "digits": 1, "x": [str(y) for y in gap.index], "xname": "Fiscal year of the accounts",
             "series": [{"name": "Lowest minus highest", "data": [r(v) for v in gap]}]},
        ],
        "note": [
            f"The lowest minus the highest fifth is {gap.mean() * 100:+.1f} percentage points a year (t-value {tvalue(gap):.1f}), a gap that could be chance; without the year from May 2009 it is {gap.drop(2008).mean() * 100:+.1f} (t-value {tvalue(gap.drop(2008)):.1f}). In the {int(rising.sum())} years in which the Baa yield rose from one April to the next it is {gap[rising].mean() * 100:+.1f} (t-value {tvalue(gap[rising]):.1f}).",
            "A day without a price, such as after a takeover, earns the average member. Returns run to April 2025, the end of the year after the fiscal 2023 accounts.",
        ],
    }

    # 5. where it misleads: net against gross interest, and leases
    total_interest = study.groupby("Year").ie.sum()
    net = net_interest.loc[2008:2025]
    charts["icr-traps"] = {
        "title": "Net and gross interest, and the rate paid with and without leases", "type": "tabs", "tabs": [
            {"label": "Net and gross interest", "title": "Net interest of US non-financial corporations and gross interest expense of S&P 500 companies",
             "subtitle": "Index, 2021 = 100, 2008 to 2024; S&P 500 non-financial members with an interest expense, by fiscal year",
             "source": SOURCE_BOTH, "type": "line", "format": "number", "digits": 0, "x": x,
             "series": [{"name": "S&P 500 interest", "data": [r(total_interest.get(y) / total_interest.loc[2021] * 100, 1) for y in YEARS]},
                        {"name": "US net interest", "data": [r(net.get(y) / net.loc[2021] * 100, 1) for y in YEARS]}],
             "markers": [{"x": "2022", "label": "Rate hikes"}]},
            {"label": "Leases", "title": "Interest rate S&P 500 companies paid, with and without lease liabilities as debt",
             "subtitle": "S&P 500 non-financial members, median interest expense over average debt, fiscal years 2008 to 2024",
             "source": SOURCE, "type": "line", "format": "percent", "digits": 1, "x": x,
             "series": [{"name": "Debt without leases", "data": [r(paid.get(y)) for y in YEARS]},
                        {"name": "Debt with leases", "data": [r(paid_leases.get(y)) for y in YEARS]}],
             "markers": [{"x": "2019", "label": "Leases on balance sheet"}]},
        ],
        "note": [
            "The S&P 500 line adds up the interest expense the members of each fiscal year report, so it also moves when companies join or leave the index. Net interest in the national accounts is interest paid minus interest received.",
            "From 2019 US companies carry their operating leases on the balance sheet. The lease cost stays in operating expenses, so counting the lease liability as debt lowers the measured rate without changing the interest paid.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1))

    # the numbers in the text
    debt_rows = every[every.has_debt]
    print("members with debt reporting interest", debt_rows.groupby("Year").apply(lambda d: (d.ie > 0).mean()).round(2).to_dict())
    print("coverage", coverage.loc[[1929, 1932, 1947, 1950, 1966, 1967, 1969, 1974, 1980, 1981, 1982, 1985, 1989, 1990, 1991, 2000, 2001, 2006, 2008, 2009, 2019, 2020, 2021, 2022, 2023, 2024, 2025]].round(2).to_dict())
    print("coverage 1985-1991 mean", round(coverage.loc[1985:1991].mean(), 2), "min since 1947", coverage.loc[1947:].idxmin(), round(coverage.loc[1947:].min(), 2))
    print("highest since", [y for y in range(1947, 2024) if coverage.loc[y] > coverage.loc[2024]][-3:])
    print("baa", baa_year.loc[[1929, 1932, 1947, 1950, 1966, 1981, 1982, 1985, 1990, 2007, 2020, 2021, 2022, 2023, 2024, 2025]].round(4).to_dict(), "max", baa_year.idxmax(), round(baa_year.max(), 4))
    print("baa monthly peak", baa.idxmax(), round(baa.max(), 4), "2021-12", round(baa.loc["2021-12"].iloc[0], 4), "2023-10", round(baa.loc["2023-10"].iloc[0], 4))
    print("corr", round(correlation, 2))
    print("net interest", net.round(1).to_dict())
    print("paid", paid.round(4).to_dict())
    print("paid leases", paid_leases.round(4).to_dict())
    print("median icr", median.round(2).to_dict())
    print("low", low.round(3).to_dict(), "below 1", study.groupby("Year").icr.apply(lambda v: (v < 1).mean()).round(3).to_dict())
    print("counts", counts.to_dict())
    print("same companies", len(both), "interest growth", round(interest_growth, 3), "profit growth", round(profit_growth, 3),
          "icr", round(before.icr.median(), 2), round(after.icr.median(), 2), "interest total", round(before.ie.sum() / 1e9), round(after.ie.sum() / 1e9),
          "share icr fell", round((after.icr.values < before.icr.values).mean(), 2))
    print("total interest", (total_interest / 1e9).round(0).to_dict())
    print("returns by fifth", by_fifth.mean().round(4).to_dict(), "rising", by_fifth[rising.values].mean().round(4).to_dict())
    print("gap", round(gap.mean(), 4), round(tvalue(gap), 2), "no 2008", round(gap.drop(2008).mean(), 4), round(tvalue(gap.drop(2008)), 2),
          "rising", int(rising.sum()), round(gap[rising].mean(), 4), round(tvalue(gap[rising]), 2), "falling", round(gap[~rising].mean(), 4),
          "falling no 2008", round(gap[~rising].drop(2008).mean(), 4), "years positive", int((gap > 0).sum()), len(gap))
    print(pd.DataFrame({"gap": gap, "baa": baa_change}).round(4).to_string())


if __name__ == "__main__":
    main()
