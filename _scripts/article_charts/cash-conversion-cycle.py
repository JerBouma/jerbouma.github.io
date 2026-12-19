"""The charts of /articles/cash-conversion-cycle.

Writes assets/data/article-charts/cash-conversion-cycle.json and nothing else. The members of the S&P 500 at every
month-end and their daily returns (adjusted for splits and dividends, cleaned of the same price errors) are those of
/articles/lottery-stocks-skewness, kept in RETURNS_CACHE by `_scripts/article_charts/lottery-stocks-skewness.py`
(run that first on a new machine); sectors and industries come from the company profiles that
`_scripts/article_charts/altman-z-score-test.py` keeps in PROFILE_CACHE. The cash conversion cycle, its three parts
and the return on assets of every company that was ever a member are kept in CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cash-conversion-cycle.py

The cash conversion cycle is the days of inventory outstanding plus the days of sales outstanding minus the days of
payables outstanding, on the yearly accounts with balances averaged over the start and end of the year
(`toolkit.ratios.get_cash_conversion_cycle()`). A company counts for fiscal year Y when it was a member at the end of
April of Y + 1, outside financial companies and real estate (fiscal years 1998 to 2024; before 1998 the receivables are
missing for about a third of the members).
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

SLUG = "cash-conversion-cycle"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("CCC_CACHE", "/root/.cache/website-tools/cash-conversion-cycle"))
RETURNS_CACHE = Path(os.environ.get("CCC_RETURNS_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
PROFILE_CACHE = Path(os.environ.get("CCC_PROFILE_CACHE", "/root/.cache/website-tools/altman-z-score"))
SOURCE = "S&P 500 members and financial statements via FinancialModelingPrep; data to 31 December 2025"
SOURCE_PRICES = "S&P 500 members, financial statements and daily prices via FinancialModelingPrep; data to 31 December 2025"
SOURCE_COMPANY = "Company filings via FinancialModelingPrep; data to 31 December 2025"
LEFT_OUT = ["Financial Services", "Real Estate"]
RETAILERS = ["Apparel - Retail", "Auto - Dealerships", "Department Stores", "Discount Stores", "Grocery Stores",
             "Home Improvement", "Specialty Retail"]
MARKETPLACES = ["EBAY", "ETSY"]  # listed under specialty retail, but they sell other people's goods
MANUFACTURERS = ["Industrial - Machinery", "Aerospace & Defense", "Electrical Equipment & Parts",
                 "Manufacturing - Tools & Accessories", "Auto - Parts"]
FIFTHS = ["Shortest", "2", "3", "4", "Longest"]
CHANGE_FIFTHS = ["Shortened most", "2", "3", "4", "Lengthened most"]
YEARS = list(range(1998, 2025))
PARTS = ["ccc", "dio", "dso", "dpo", "roa"]


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(c)) for c in frame.columns]
    return frame


def load_cycle(tickers):
    """The cash conversion cycle, its three parts and the return on assets of every ticker, 40 at a time."""
    from financetoolkit import Toolkit

    (CACHE / "c").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = CACHE / "c" / f"c_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
                              start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
            pd.to_pickle({"ccc": toolkit.ratios.get_cash_conversion_cycle(),
                          "dso": toolkit.ratios.get_days_of_sales_outstanding(),
                          "dio": toolkit.ratios.get_days_of_inventory_outstanding(),
                          "dpo": toolkit.ratios.get_days_of_accounts_payable_outstanding(),
                          "roa": toolkit.ratios.get_return_on_assets()}, path)
    paths = sorted(glob.glob(str(CACHE / "c" / "c_*.pkl")))
    return {key: by_year(pd.concat([pd.read_pickle(p)[key] for p in paths])) for key in PARTS}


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


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def r(value, digits=4):
    return None if value is None or not np.isfinite(value) else round(float(value), digits)


def get_part(part, name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


def gap_stats(per_year, low, high):
    gap = (per_year[low] - per_year[high]).dropna()
    return gap, gap.mean(), gap.mean() / gap.std() * np.sqrt(len(gap))


def build():
    members = json.loads((RETURNS_CACHE / "members.json").read_text())
    tickers = sorted(set().union(*[set(v) for v in members.values()]))
    part = load_cycle(tickers)
    profiles = load_profiles()
    sector, industry = profiles["Sector"], profiles["Industry"]

    def get(name, ticker, year):
        frame = part[name]
        return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan

    rows = []
    for year in YEARS:
        for ticker in members.get(f"{year + 1}-04", []):
            if not isinstance(sector.get(ticker), str) or not sector.get(ticker) or sector.get(ticker) in LEFT_OUT:
                continue
            row = {"Ticker": ticker, "Year": year, "Sector": sector[ticker], "Industry": industry.get(ticker)}
            row.update({name: get(name, ticker, year) for name in PARTS})
            row["roa_next"] = get("roa", ticker, year + 1)
            rows.append(row)
    study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan).dropna(subset=["ccc", "dio", "dso", "dpo"])
    retail = study["Industry"].isin(RETAILERS) & ~study["Ticker"].isin(MARKETPLACES)
    # payables must be reported; receivables too, except at retailers, many of which sell for cash and report none
    study = study[(study["dpo"] > 0) & ((study["dso"] > 0) | retail)].copy()
    study["Group"] = np.where(study["Industry"].isin(RETAILERS) & ~study["Ticker"].isin(MARKETPLACES), "Retailers",
                              np.where(study["Industry"].isin(MANUFACTURERS), "Manufacturers", None))
    return study, part, members


def main():
    study, part, members = build()
    charts = {}
    x = [str(y) for y in YEARS]
    groups = study.dropna(subset=["Group"])

    # 1. retailers against manufacturers, and the sectors
    by_group = groups.groupby("Group")[["dio", "dso", "dpo", "ccc"]].median()
    by_sector = study.groupby("Sector")["ccc"].median().sort_values(ascending=False)
    charts["ccc-groups"] = {
        "title": "The cash conversion cycle and its parts", "type": "tabs", "tabs": [
            {"label": "Retailers and manufacturers", "title": "The cash conversion cycle and its parts",
             "subtitle": "S&P 500 retailers and industrial manufacturers, median days of each part over all company-years, fiscal years 1998 to 2024",
             "source": SOURCE, "type": "bar", "format": "number", "digits": 0,
             "x": ["Inventory", "Customers", "Suppliers", "Cycle"],
             "series": [{"name": g, "data": [r(by_group.at[g, c], 1) for c in ["dio", "dso", "dpo", "ccc"]]}
                        for g in ["Retailers", "Manufacturers"]]},
            {"label": "By sector", "title": "The cash conversion cycle by sector",
             "subtitle": "S&P 500 non-financial members, median cash conversion cycle in days over all company-years, fiscal years 1998 to 2024",
             "source": SOURCE, "type": "hbar", "format": "number", "digits": 0, "x": list(by_sector.index),
             "series": [{"name": "Median cycle in days", "data": [r(v, 1) for v in by_sector]}]},
        ],
        "note": [
            "Inventory is the days of inventory: the average inventory over the cost of goods sold, times 365. Customers is the days of sales outstanding: the average receivables over revenue, times 365. Suppliers is the days of payables: the average payables over the cost of goods sold, times 365. The cycle is the first plus the second minus the third. Medians of the parts don't add up exactly to the median cycle.",
            f"Retailers are the members in the retail industries of the company profiles (discount, department, apparel, grocery, home improvement and specialty stores and car dealers), without the marketplaces eBay and Etsy: {groups[groups.Group == 'Retailers'].Ticker.nunique()} companies. Manufacturers are those in machinery, aerospace and defence, electrical equipment, tools and car parts: {groups[groups.Group == 'Manufacturers'].Ticker.nunique()} companies.",
            "About one in five retail company-years shows no receivables, as many retailers are paid in cash or by card. Counting only the retailers that report receivables, their median cycle is about 33 days instead of 37.",
        ],
    }

    # 2. the cycle over time
    trend = groups.groupby(["Year", "Group"])["ccc"].median().unstack()
    every = study.groupby("Year")["ccc"].median()
    counts = groups.groupby(["Year", "Group"]).size().unstack()
    charts["ccc-trend"] = {
        "title": "The cash conversion cycle over time", "type": "line", "format": "number", "digits": 0,
        "subtitle": "S&P 500 non-financial members, median cash conversion cycle in days by fiscal year, 1998 to 2024",
        "source": SOURCE, "x": x, "series": [
            {"name": "Manufacturers", "data": [r(trend.at[y, "Manufacturers"], 1) for y in YEARS]},
            {"name": "All members", "data": [r(every.loc[y], 1) for y in YEARS]},
            {"name": "Retailers", "data": [r(trend.at[y, "Retailers"], 1) for y in YEARS]}],
        "markers": [{"x": "2020", "label": "Pandemic"}],
        "note": [
            f"Medians of the members of each fiscal year: {int(counts['Retailers'].min())} to {int(counts['Retailers'].max())} retailers and {int(counts['Manufacturers'].min())} to {int(counts['Manufacturers'].max())} manufacturers a year, so a few companies joining or leaving the index move the line.",
            "Many retailers end their fiscal year in late January or early February, after the holiday season, when their inventory is at its lowest.",
        ],
    }

    # 3. profitability by fifth on the cycle: across companies, within sectors, within a company
    across = study.dropna(subset=["roa"]).copy()
    across["F"] = across.groupby("Year")["ccc"].transform(fifths)
    across_years = across.groupby(["Year", "F"])["roa"].median().unstack()
    across["Fs"] = across.groupby(["Year", "Sector"])["ccc"].transform(lambda v: fifths(v) if len(v) >= 5 else np.nan)
    sector_years = across.dropna(subset=["Fs"]).groupby(["Year", "Fs"])["roa"].median().unstack()
    # the same company: fifths on the change in its cycle over the fiscal year, change in return on assets that year and the next
    change = across.sort_values(["Ticker", "Year"]).copy()
    change["dccc"] = [get_part(part, "ccc", t, y) - get_part(part, "ccc", t, y - 1) for t, y in zip(change.Ticker, change.Year)]
    change["droa"] = [get_part(part, "roa", t, y) - get_part(part, "roa", t, y - 1) for t, y in zip(change.Ticker, change.Year)]
    change["droa_next"] = change["roa_next"] - change["roa"]
    change = change.replace([np.inf, -np.inf], np.nan).dropna(subset=["dccc", "droa"])
    change["Fc"] = change.groupby("Year")["dccc"].transform(fifths)
    own_years = change.groupby(["Year", "Fc"])["droa"].median().unstack()
    own_next = change.dropna(subset=["droa_next"]).groupby(["Year", "Fc"])["droa_next"].median().unstack()
    _, across_gap, across_t = gap_stats(across_years, 1, 5)
    _, sector_gap, sector_t = gap_stats(sector_years, 1, 5)
    _, own_gap, own_t = gap_stats(own_years, 1, 5)
    _, next_gap, next_t = gap_stats(own_next, 1, 5)
    charts["ccc-profit"] = {
        "title": "Return on assets by fifth on the cash conversion cycle", "type": "tabs", "tabs": [
            {"label": "Same company", "title": "Change in return on assets, by fifth on the change in the cash conversion cycle",
             "subtitle": "S&P 500 non-financial members, median change in return on assets in percentage points in the same fiscal year and the next, fifths on the change in the cycle over the fiscal year, fiscal years 1998 to 2024",
             "source": SOURCE, "type": "bar", "format": "number", "digits": 2, "x": CHANGE_FIFTHS, "xname": "Change in the cycle over the year, fifth",
             "series": [{"name": "Same year", "data": [r(v * 100, 2) for v in own_years.mean()]},
                        {"name": "Next year", "data": [r(v * 100, 2) for v in own_next.mean()]}]},
            {"label": "Across companies", "title": "Return on assets by fifth on the cash conversion cycle",
             "subtitle": "S&P 500 non-financial members, median return on assets, fifths on the cycle formed each fiscal year across all members and within each sector, fiscal years 1998 to 2024",
             "source": SOURCE, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Cash conversion cycle, fifth",
             "series": [{"name": "All members", "data": [r(v) for v in across_years.mean()]},
                        {"name": "Within each sector", "data": [r(v) for v in sector_years.mean()]}]},
        ],
        "note": [
            "Return on assets is net income over average total assets. The fifths are formed each fiscal year and the median per fifth is averaged over the years.",
            f"Same company: the change in the cycle and in return on assets of the same company from one fiscal year to the next. The fifth that shortened its cycle most minus the fifth that lengthened it most is {own_gap * 100:+.2f} percentage points in the same year (t-value {own_t:.1f}), too large to be chance, and {next_gap * 100:+.2f} in the next year (t-value {next_t:.1f}), which could be chance.",
            f"Across companies the shortest minus the longest fifth is {across_gap * 100:+.1f} percentage points (t-value {across_t:.1f}), and within sectors {sector_gap * 100:+.1f} (t-value {sector_t:.1f}). Sectors with long cycles, such as drug and device makers, also have high margins.",
        ],
    }

    # 4. the return in the year after the accounts, by fifth on the cycle
    returns = load_returns()
    month = returns.index.to_period("M") - 1
    mask = pd.DataFrame({m: returns.columns.isin(members.get(str(m), [])) for m in month.unique()}, index=returns.columns).T
    average = returns.where(mask.loc[month].to_numpy()).mean(axis=1).fillna(0)
    excess = {}
    for t, y in zip(study.Ticker, study.Year):
        i = returns.index.searchsorted(pd.Timestamp(f"{y + 1}-05-01"))
        if y > 2023 or t not in returns.columns or returns[t].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        own_return = (1 + returns[t].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
        excess[(t, y)] = own_return - ((1 + average.iloc[i : i + 252]).prod() - 1)
    priced = study.assign(Excess=[excess.get(k, np.nan) for k in zip(study.Ticker, study.Year)]).dropna(subset=["Excess"])
    priced["F"] = priced.groupby("Year")["ccc"].transform(fifths)
    ret_years = priced.groupby(["Year", "F"])["Excess"].mean().unstack()
    gap, ret_gap, ret_t = gap_stats(ret_years, 1, 5)
    priced["D"] = priced.groupby("Year")["ccc"].transform(lambda v: pd.qcut(v.rank(method="first"), 10, labels=False) + 1)
    _, dec_gap, dec_t = gap_stats(priced.groupby(["Year", "D"])["Excess"].mean().unstack(), 1, 10)
    priced["Fs"] = priced.groupby(["Year", "Sector"])["ccc"].transform(lambda v: fifths(v) if len(v) >= 5 else np.nan)
    _, sec_gap, sec_t = gap_stats(priced.dropna(subset=["Fs"]).groupby(["Year", "Fs"])["Excess"].mean().unstack(), 1, 5)
    first, second = gap.loc[:2010], gap.loc[2011:]
    charts["ccc-returns"] = {
        "title": "Return in the year after the accounts, by fifth on the cash conversion cycle", "type": "tabs", "tabs": [
            {"label": "By fifth", "title": "Return in the year after the accounts, by fifth on the cash conversion cycle",
             "subtitle": "S&P 500 non-financial members, average return with dividends over the year from 1 May after the fiscal year, minus that of the equally weighted average member, fiscal years 1998 to 2023",
             "source": SOURCE_PRICES, "type": "bar", "format": "percent", "digits": 1, "x": FIFTHS, "xname": "Cash conversion cycle, fifth",
             "series": [{"name": "1998 to 2023", "data": [r(v) for v in ret_years.mean()]}]},
            {"label": "Each year", "title": "Shortest minus longest fifth, each year",
             "subtitle": "S&P 500 non-financial members, return of the shortest-cycle fifth minus the longest-cycle fifth over the year from 1 May after the fiscal year, fiscal years 1998 to 2023",
             "source": SOURCE_PRICES, "type": "bar", "format": "percent", "digits": 1, "x": [str(y) for y in gap.index], "xname": "Fiscal year of the accounts",
             "series": [{"name": "Shortest minus longest", "data": [r(v) for v in gap]}]},
        ],
        "note": [
            f"The shortest minus the longest fifth is {ret_gap * 100:+.1f} percentage points a year (t-value {ret_t:.1f}), a gap that could be chance: {first.mean() * 100:+.1f} for the accounts of 1998 to 2010 and {second.mean() * 100:+.1f} for 2011 to 2023. Sorted into tenths it is {dec_gap * 100:+.1f} (t-value {dec_t:.1f}), and with fifths formed within each sector {sec_gap * 100:+.1f} (t-value {sec_t:.1f}).",
            "A day without a price, such as after a takeover, earns the average member. Returns run to April 2025, the end of the year after the fiscal 2023 accounts.",
        ],
    }

    # 5. where the cycle misleads: four companies
    names = {"AAPL": "Apple", "AMZN": "Amazon", "CAT": "Caterpillar", "BA": "Boeing"}

    def company(ticker):
        return [r(part["ccc"].at[ticker, y], 1) if y in part["ccc"].columns else None for y in YEARS]

    charts["ccc-traps"] = {
        "title": "The cash conversion cycle of four companies", "type": "tabs", "tabs": [
            {"label": "Below zero", "title": "Cash conversion cycle of Apple and Amazon",
             "subtitle": "Days of inventory plus days of sales outstanding minus days of payables, fiscal years 1998 to 2024",
             "source": SOURCE_COMPANY, "type": "line", "format": "number", "digits": 0, "x": x,
             "series": [{"name": names[t], "data": company(t)} for t in ["AAPL", "AMZN"]]},
            {"label": "Far above", "title": "Cash conversion cycle of Caterpillar and Boeing",
             "subtitle": "Days of inventory plus days of sales outstanding minus days of payables, fiscal years 1998 to 2024",
             "source": SOURCE_COMPANY, "type": "line", "format": "number", "digits": 0, "x": x,
             "series": [{"name": names[t], "data": company(t)} for t in ["CAT", "BA"]],
             "markers": [{"x": "2019", "label": "737 MAX grounded"}]},
        ],
        "note": [
            "Caterpillar's receivables include the loans its finance arm makes to customers who buy its machines, so its days of sales outstanding are far longer than the time it waits for a trade invoice.",
            "Boeing's inventory includes aircraft it built but could not deliver; the advance payments airlines make on orders are not payables and do not count in the cycle.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1))

    # the numbers in the text
    years = study.groupby("Year")
    print("company-years", len(study), "companies", study.Ticker.nunique(), "per year", years.size().min(), years.size().max())
    print("groups", groups.groupby("Group").agg(firms=("Ticker", "nunique"), n=("ccc", "size")).to_dict())
    print(by_group.round(1).to_string())
    with_receivables = groups[(groups.Group == "Retailers") & (groups.dso > 0)]
    print("retailers reporting receivables", round(with_receivables.ccc.median(), 1), with_receivables.Ticker.nunique(),
          "zero share", round((groups[groups.Group == "Retailers"].dso <= 0).mean(), 3))
    print("sectors", by_sector.round(1).to_dict())
    print("all members median", round(study.ccc.median(), 1), every.loc[[1998, 2004, 2019, 2021, 2024]].round(1).to_dict())
    print("trend", trend.loc[[1998, 2007, 2017, 2019, 2020, 2021, 2022, 2024]].round(1).to_string())
    print("parts by year", years[["dio", "dso", "dpo"]].median().loc[[1998, 2007, 2019, 2024]].round(1).to_string())
    print("across", across_years.mean().round(4).tolist(), round(across_gap, 4), round(across_t, 2))
    print("sector", sector_years.mean().round(4).tolist(), round(sector_gap, 4), round(sector_t, 2))
    print("own", own_years.mean().round(4).tolist(), round(own_gap, 4), round(own_t, 2))
    print("own next", own_next.mean().round(4).tolist(), round(next_gap, 4), round(next_t, 2))
    print("returns", ret_years.mean().round(4).tolist(), round(ret_gap, 4), round(ret_t, 2), "halves", round(first.mean(), 4), round(second.mean(), 4),
          "deciles", round(dec_gap, 4), round(dec_t, 2), "sector", round(sec_gap, 4), round(sec_t, 2), "years positive", int((gap > 0).sum()), len(gap))
    for t in names:
        print(t, {y: r(part["ccc"].at[t, y], 0) for y in [1998, 2004, 2008, 2016, 2018, 2019, 2020, 2024] if y in part["ccc"].columns})
    for t in ["WMT", "COST", "HD", "KR", "TGT", "HON", "MMM", "EMR"]:
        print(t, {y: r(part["ccc"].at[t, y], 0) for y in [1998, 2008, 2019, 2021, 2024] if y in part["ccc"].columns})


if __name__ == "__main__":
    main()
