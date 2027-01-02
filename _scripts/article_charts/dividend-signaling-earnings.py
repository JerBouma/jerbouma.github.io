"""The charts of /articles/dividend-signaling-earnings.

Writes assets/data/article-charts/dividend-signaling-earnings.json and nothing else.

The members of the S&P 500 at the end of every year come from the Finance Toolkit's Discovery module, including the
companies that left the index later. Their dividends with the declaration dates come from
`Toolkit.get_dividend_calendar`, their annual net income and total assets from `Toolkit.get_income_statement` and
`Toolkit.get_balance_sheet_statement`, their sector from `Toolkit.get_profile`, their daily prices from
`Toolkit.get_historical_data` and their earnings release dates from `Toolkit.get_earnings_surprise`:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dividend-signaling-earnings.py

The caches of /articles/dividend-cut-returns (dividends), /articles/roic-persistence (statements and profiles),
/articles/post-earnings-announcement-drift (prices and earnings dates) and /articles/capital-structure-history (the
members) are reused, and the dividends of the members those caches lack are kept in DSG_CACHE. All caches sit outside
the repository.

The yearly test: for every member at the end of the year before, outside finance and real estate, the last regular
dividend of a calendar year is set against the last one of the year before (split-adjusted, specials left out, the same
number of payments in both years at a usual interval of 60 to 200 days). A raise is 10% or more, a cut 10% or more
down, unchanged within half a percent. The change in net income of each fiscal year is divided by the total assets at
the end of the fiscal year before the dividend change, and capped at the 1st and 99th percentile. Dividend years 1995
to 2023, so the second fiscal year after is at most 2025.

The announcement test: every declaration of a regular dividend by a member at the end of the year before, February 1998
to December 2025, set against the dividend before it; the return over the day before, the day of and the day after the
declaration minus that of the equally weighted average member.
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

SLUG = "dividend-signaling-earnings"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
TOOLS = Path("/root/.cache/website-tools")
DSG_CACHE = Path(os.environ.get("DSG_CACHE", TOOLS / "dividend-signalling"))
DIVIDENDS = TOOLS / "dividend-cut-returns"
STATEMENTS = TOOLS / "roic-persistence" / "r"
PRICES = TOOLS / "post-earnings-announcement-drift"
MEMBERS = TOOLS / "capital-structure" / "members.pkl"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

SOURCE_YEARS = "S&P 500 members, dividends and annual financial statements via FinancialModelingPrep; data to 31 December 2025"
SOURCE_DAYS = "S&P 500 members, dividends, earnings dates and daily prices via FinancialModelingPrep; data to 31 December 2025"
# tickers whose statements now belong to a later company with the same ticker, and second share classes
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
BORROWED_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate"]
YEARS = range(1995, 2024)
GROUPS = ["Raise of 10% or more", "Raise under 10%", "Unchanged", "Cut of 10% or more"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def members() -> dict:
    if not MEMBERS.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=KEY)
        MEMBERS.parent.mkdir(parents=True, exist_ok=True)
        pd.to_pickle({year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}, MEMBERS)
    return pd.read_pickle(MEMBERS)


def dividends(tickers: list) -> pd.DataFrame:
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(DIVIDENDS / "dividends_*.pkl")))]
    have = set(pd.concat(parts).index.get_level_values(0)) if parts else set()
    missing = sorted(set(tickers) - have)
    DSG_CACHE.mkdir(parents=True, exist_ok=True)
    if not glob.glob(str(DSG_CACHE / "div_*.pkl")):
        from financetoolkit import Toolkit

        for i in range(0, len(missing), 50):
            Toolkit(missing[i : i + 50], api_key=KEY, start_date="1989-01-01", end_date="2025-12-31", progress_bar=False).get_dividend_calendar().to_pickle(DSG_CACHE / f"div_{i:05d}.pkl")
    parts += [pd.read_pickle(p) for p in sorted(glob.glob(str(DSG_CACHE / "div_*.pkl")))]
    d = pd.concat(parts).reset_index()
    d.columns = ["Ticker", "Ex"] + d.columns[2:].tolist()
    if hasattr(d["Ex"].dtype, "freq"):
        d["Ex"] = d["Ex"].dt.to_timestamp()
    d["Ex"] = pd.to_datetime(d["Ex"])
    d["Decl"] = pd.to_datetime(d["Declaration Date"], errors="coerce")
    d = d[d["Adj Dividend"] > 0].drop_duplicates(["Ticker", "Ex"])
    return d.sort_values(["Ticker", "Ex"]).reset_index(drop=True)


def statements():
    income, balance, profile = [], [], []
    for path in sorted(glob.glob(str(STATEMENTS / "r_*.pkl"))):
        part = pd.read_pickle(path)
        income.append(part["inc"])
        balance.append(part["bs"])
        profile.append(part["profile"])
    income, balance = pd.concat(income), pd.concat(balance)
    income, balance = income[~income.index.duplicated()], balance[~balance.index.duplicated()]
    profile = pd.concat(profile, axis=1)
    net_income = income.xs("Net Income", level=1).T
    assets = balance.xs("Total Assets", level=1).T
    net_income.index, assets.index = net_income.index.year, assets.index.year
    return net_income, assets, profile.loc["Sector", ~profile.columns.duplicated()]


def counted(ticker: str, year: int, index: dict) -> bool:
    return (ticker in index.get(year - 1, []) and ticker not in BORROWED and ticker not in SECOND_CLASS
            and not (ticker in BORROWED_UNTIL and year <= BORROWED_UNTIL[ticker]))


def regular(g: pd.DataFrame) -> pd.Series:
    """The regular dividends of one company, without specials (more than 1.5 times the median of their neighbours)."""
    amounts = g["Adj Dividend"].to_numpy()
    keep = []
    for k in range(len(amounts)):
        around = np.delete(amounts[max(0, k - 4) : k + 5], min(k, 4))
        keep.append(not (len(around) and amounts[k] > 1.5 * np.median(around)))
    return pd.Series(amounts[keep], index=pd.DatetimeIndex(g["Ex"].to_numpy()[keep]))


def yearly(d: pd.DataFrame, index: dict, net_income: pd.DataFrame, assets: pd.DataFrame, sector: pd.Series) -> pd.DataFrame:
    rows = []
    for ticker, g in d.groupby("Ticker"):
        if ticker not in net_income.columns or sector.get(ticker) in LEFT_OUT_SECTORS:
            continue
        s = regular(g)
        if len(s) < 6:
            continue
        for year in YEARS:
            if not counted(ticker, year, index):
                continue
            now, before = s[s.index.year == year], s[s.index.year == year - 1]
            both = s[(s.index.year >= year - 1) & (s.index.year <= year)]
            gaps = np.diff(both.index.values).astype("timedelta64[D]").astype(int)
            if len(now) == 0 or len(now) != len(before) or len(gaps) == 0 or not 60 <= np.median(gaps) <= 200:
                continue
            base = assets[ticker].get(year - 1, np.nan)
            if not base > 0:
                continue
            row = {"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Change": now.iloc[-1] / before.iloc[-1] - 1}
            for k in [-2, -1, 0, 1, 2]:
                row[k] = (net_income[ticker].get(year + k, np.nan) - net_income[ticker].get(year + k - 1, np.nan)) / base
            row["Fell"] = float(net_income[ticker].get(year + 1, np.nan) < net_income[ticker].get(year, np.nan)) if pd.notna(row[1]) else np.nan
            rows.append(row)
    table = pd.DataFrame(rows)
    change = table["Change"]
    table["Group"] = np.select([change >= 0.1, change > 0.005, change.abs() <= 0.005, change <= -0.1], GROUPS, "Other")
    table = table[table["Group"] != "Other"].copy()
    for k in [-2, -1, 0, 1, 2]:
        low, high = table[k].quantile([0.01, 0.99])
        table[k] = table[k].clip(low, high)
    # each year the companies are split into fifths on the change in net income in the year of the dividend change
    table["Fifth"] = table.groupby("Year")[0].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False)) + 1
    return table.reset_index(drop=True)


def matched_gap(table: pd.DataFrame, group: str = "Raise of 10% or more", column="Fell", by=("Year", "Fifth")) -> tuple:
    """Raisers against unchanged payers of the same year and the same fifth of earnings change, and a t-value across years."""
    cell = table[table["Group"] == "Unchanged"].groupby(list(by))[column].mean().rename("Matched")
    x = table[table["Group"] == group].join(cell, on=list(by)).dropna(subset=["Matched", column])
    per_year = (x[column] - x["Matched"]).groupby(x["Year"]).mean()
    t = per_year.mean() / per_year.std() * np.sqrt(len(per_year))
    return x[column].mean(), x["Matched"].mean(), (x[column] - x["Matched"]).mean(), t, len(x)


def announcements(d: pd.DataFrame, index: dict) -> pd.DataFrame:
    close = pd.read_pickle(PRICES / "prices.pkl").astype("float64")
    returns = close.pct_change(fill_method=None)
    # price errors: a jump of more than 25% undone within a week, impossible moves
    big = returns.abs() > 0.25
    level = close.ffill()
    undone = (level.shift(-5) / level.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & undone) | (returns > 1) | (returns < -0.95))
    member = pd.DataFrame(False, index=returns.index, columns=returns.columns)
    for year in range(1998, 2026):
        member.loc[str(year), [t for t in index.get(year - 1, []) if t in returns.columns]] = True
    growth = np.cumprod(1 + returns.where(member).mean(axis=1).fillna(0).to_numpy())
    surprises = pd.read_pickle(PRICES / "surprises.pkl")
    results = {t: pd.DatetimeIndex(g.index.get_level_values(1)) for t, g in surprises.groupby(level=0)}
    values_, columns, days = returns.to_numpy(), {c: i for i, c in enumerate(returns.columns)}, returns.index
    rows = []
    for ticker, g in d.groupby("Ticker"):
        if ticker not in columns:
            continue
        amount, raw, ex, declared = g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Ex"].to_numpy(), g["Decl"].to_numpy()
        for k in range(4, len(g)):
            before = amount[k - 4 : k]
            if amount[k - 1] > 1.5 * np.median(before) or amount[k] > 1.5 * np.median(before):
                continue
            gaps = np.diff(ex[k - 4 : k + 1]).astype("timedelta64[D]").astype(int)
            if not 60 <= np.median(gaps) <= 200 or not 0.6 * np.median(gaps) <= gaps[-1] <= 1.6 * np.median(gaps) or pd.isna(declared[k]):
                continue
            date = pd.Timestamp(declared[k])
            if not pd.Timestamp("1998-02-01") <= date <= pd.Timestamp("2025-12-24") or not counted(ticker, date.year, index):
                continue
            change, raw_change = amount[k] / amount[k - 1] - 1, raw[k] / raw[k - 1] - 1
            group = ("Cut of 10% or more" if change <= -0.1 and raw_change <= -0.1 else "Unchanged" if abs(change) <= 0.005
                     else "Raise under 5%" if 0.005 < change < 0.05 else "Raise of 5% to 10%" if 0.05 <= change < 0.1
                     else "Raise of 10% or more" if change >= 0.1 and raw_change >= 0.1 else None)
            i = days.searchsorted(date)
            if group is None or i < 2 or i + 2 >= len(days):
                continue
            window = values_[i - 1 : i + 2, columns[ticker]]
            if not np.isfinite(window).all():
                continue
            dates = results.get(ticker)
            with_results = dates is not None and bool(((dates >= days[i - 1] - pd.Timedelta(days=1)) & (dates <= days[i + 1])).any())
            after = np.nan
            if i + 252 < len(days):
                year_after = values_[i + 2 : i + 252, columns[ticker]]
                if np.isfinite(year_after).mean() > 0.9:
                    after = np.prod(1 + np.nan_to_num(year_after)) - growth[i + 251] / growth[i + 1]
            rows.append({"Ticker": ticker, "Date": days[i], "Group": group, "Results": with_results, "After": after,
                         "Reaction": np.prod(1 + window) - growth[i + 1] / growth[i - 2]})
    return pd.DataFrame(rows)


def main() -> None:
    index = members()
    net_income, assets, sector = statements()
    d = dividends(sorted(set().union(*index.values())))
    table = yearly(d, index, net_income, assets, sector)
    charts = {}

    # 1. the change in net income around the dividend decision
    labels = ["Two years before", "Year before", "Year of the change", "Year after", "Two years after"]
    path = table.groupby("Group")[[-2, -1, 0, 1, 2]].mean()
    counts = table.groupby("Group").size()
    charts["dsg-path"] = {
        "title": "Change in net income around a change in the dividend",
        "subtitle": "yearly change in net income, % of total assets, S&P 500 outside finance, 1995 to 2023",
        "source": SOURCE_YEARS, "type": "line", "format": "percent", "x": labels,
        "series": [{"name": g, "data": values(path.loc[g])} for g in ["Raise of 10% or more", "Unchanged", "Cut of 10% or more"]],
        "note": [
            f"A raise or a cut compares the last regular dividend of a calendar year with the last one of the year before, split-adjusted, for companies with the same number of payments in both years. Raises of 10% or more: {counts['Raise of 10% or more']:,} company-years; unchanged dividends: {counts['Unchanged']:,}; cuts of 10% or more: {counts['Cut of 10% or more']:,}.",
            "The change in net income of each fiscal year is divided by the company's total assets at the end of the fiscal year before the dividend change, so that large and small companies count alike, and capped at the 1st and 99th percentile. The year of the change is the fiscal year that ends in the calendar year of the dividend change.",
        ],
    }

    # 2. how often net income fell the next year, against companies with the same earnings change
    fell = table[table["Group"].isin(["Raise of 10% or more", "Unchanged"])].pivot_table(index="Fifth", columns="Group", values="Fell", aggfunc="mean")
    raised, kept, gap, t, n = matched_gap(table)
    charts["dsg-stick"] = {
        "title": "Share of companies whose net income fell the next year",
        "subtitle": "by fifth of the change in profits in the year of the decision, S&P 500 outside finance, 1995 to 2023",
        "source": SOURCE_YEARS, "type": "bar", "format": "percent",
        "x": ["Fell most", "2nd", "3rd", "4th", "Rose most"],
        "series": [{"name": "Raise of 10% or more", "data": values(fell["Raise of 10% or more"], 3)}, {"name": "Unchanged dividend", "data": values(fell["Unchanged"], 3)}],
        "note": [
            "Each year the companies are split into five equal groups on the change in net income in the year of the dividend decision, measured against total assets. A company counts as falling when its net income in the next fiscal year is below that of the year of the decision.",
            f"Set against the companies with an unchanged dividend in the same year and the same fifth, {raised:.0%} of the {n:,} raisers saw their net income fall the next year, against {kept:.0%} of the unchanged payers. Averaged year by year over the 29 years, the gap of {abs(gap) * 100:.0f} percentage points has a t-value of {t:.1f}.",
        ],
    }

    # 3. the share price on the news
    events = announcements(d, index)
    order = ["Cut of 10% or more", "Unchanged", "Raise under 5%", "Raise of 5% to 10%", "Raise of 10% or more"]
    everything = events.groupby("Group")["Reaction"].mean().reindex(order)
    alone = events[~events["Results"]].groupby("Group")["Reaction"].mean().reindex(order)
    share = events[events["Group"].str.startswith("Raise")]["Results"].mean()
    big = events[events["Group"] == "Raise of 10% or more"]
    big_t = big.groupby(big["Date"].dt.year)["Reaction"].mean()
    charts["dsg-react"] = {
        "title": "Share price reaction to a dividend declaration",
        "subtitle": "three-day return against the average S&P 500 member, by size of the change, 1998 to 2025",
        "source": SOURCE_DAYS, "type": "bar", "format": "percent",
        "x": ["Cut of 10% or more", "Unchanged", "Raise under 5%", "Raise of 5% to 10%", "Raise of 10% or more"],
        "series": [{"name": "All declarations", "data": values(everything)}, {"name": "No earnings release in the same days", "data": values(alone)}],
        "note": [
            f"Every declaration of a regular dividend by a member of the index at the end of the year before, set against the dividend before it: {len(events):,} declarations by {events['Ticker'].nunique()} companies, of which {(events['Group'] == 'Raise of 10% or more').sum():,} raises of 10% or more. About {share:.0%} of the raises came within a day of an earnings release.",
            f"The reaction to raises of 10% or more, averaged year by year, has a t-value of {big_t.mean() / big_t.std() * np.sqrt(len(big_t)):.1f}.",
        ],
    }

    # 4. the checks
    checks = {
        "All dividend years, 1995 to 2023": table,
        "1995 to 2008": table[table["Year"] <= 2008],
        "2009 to 2023": table[table["Year"] >= 2009],
        "Without 2007 to 2009 and 2019 to 2020": table[~table["Year"].isin([2007, 2008, 2009, 2019, 2020])],
    }
    gaps = {name: matched_gap(part) for name, part in checks.items()}
    gaps["Same sector as well"] = matched_gap(table, by=("Year", "Fifth", "Sector"))
    gaps["Raises under 10%"] = matched_gap(table, group="Raise under 10%")
    charts["dsg-check"] = {
        "title": "How many fewer raisers saw their profits fall",
        "subtitle": "percentage points below matched unchanged payers, raises of 10% or more, S&P 500 outside finance",
        "source": SOURCE_YEARS, "type": "hbar", "format": "number",
        "x": list(gaps), "series": [{"name": "Fewer raisers whose profits fell", "data": values([-g[2] * 100 for g in gaps.values()], 1)}],
        "note": [
            "The bars compare raisers with companies that kept their dividend unchanged in the same year and the same fifth of the change in net income in the year of the decision; the sector bar matches on the sector as well. The years left out in the fourth bar are those of the financial crisis and of the pandemic, whose next year held the large falls in earnings.",
            "t-values across years: " + "; ".join(f"{name.lower()} {g[3]:.1f}" for name, g in gaps.items()) + ".",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")

    # the numbers in the text
    print("company-years", len(table), counts.to_dict(), "companies", table["Ticker"].nunique())
    print("path\n", (path * 100).round(2))
    print("matched fell", round(raised, 3), round(kept, 3), round(gap, 3), round(t, 2), n)
    for col in [1, 2]:
        r_, k_, g_, t_, n_ = matched_gap(table, column=col)
        print("matched dE", col, round(r_ * 100, 2), round(k_ * 100, 2), round(g_ * 100, 2), round(t_, 2))
    print("raw fell", table.groupby("Group")["Fell"].mean().round(3).to_dict())
    print("checks", {k: (round(v[2], 3), round(v[3], 1), v[4]) for k, v in gaps.items()})
    print("reaction all", (everything * 100).round(2).to_dict())
    print("reaction alone", (alone * 100).round(2).to_dict(), "share with results", round(share, 3))
    after = events.groupby("Group")["After"].mean()
    per_year = (events[events["Group"] == "Raise of 10% or more"].groupby(events["Date"].dt.year)["After"].mean()
                - events[events["Group"] == "Unchanged"].groupby(events["Date"].dt.year)["After"].mean()).dropna()
    print("year after", (after * 100).round(2).to_dict(), "gap per year", round(per_year.mean() * 100, 2), round(per_year.mean() / per_year.std() * np.sqrt(len(per_year)), 2))
    print("events", len(events), events["Date"].min(), events["Date"].max())
    print("per year", table.groupby("Year").size().to_dict())


if __name__ == "__main__":
    main()
