"""The charts of /articles/net-net-stocks-graham.

Writes assets/data/article-charts/net-net-stocks-graham.json and nothing else.

Kenneth French's 25 US portfolios formed on size and book-to-market and his market return are read from his data
library with the Finance Toolkit's own downloader.

The company test reads NN_CACHE, filled with the Toolkit by three scripts (each skips the batches it already has):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python /root/.cache/website-tools/net-net/fetch.py
    /root/.cache/website-tools/ftenv/bin/python /root/.cache/website-tools/net-net/fetch_q.py
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/net-net-stocks-graham.py

fetch.py holds, for every US company listed on the NYSE, NASDAQ or NYSE American at the end of 2026 (the Toolkit's
stock screener, `listed.pkl`) and every stock delisted from those exchanges that FinancialModelingPrep's delisted
list holds (`delisted.pkl`), the yearly balance sheet items, the net current asset value, the profile and the monthly
prices. fetch_q.py holds the quarterly diluted share counts of the companies that ever had a positive net current
asset value.

Every 1 May from 2012 to 2025 the companies of the last fiscal year are measured: market value at the end of April
(close times the diluted shares of the first quarter of the year, or the last quarter before it) against the net
current asset value of the last fiscal year (current assets minus all liabilities and preferred stock). Shares at or
below two-thirds of it are Graham's net-nets; they are held, equally weighted, for twelve months (the last group to
31 December 2025) and compared with all companies.
"""

import glob
import io
import json
import logging
import os
import re
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, download_factor_file

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "net-net-stocks-graham"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
NN_CACHE = Path(os.environ.get("NN_CACHE", "/root/.cache/website-tools/net-net"))

END = "data to 31 December 2025"
LIBRARY = f"Kenneth French Data Library, 25 US portfolios formed on size and book-to-market, and the US market return; {END}"
COMPANIES = f"US companies on the NYSE, NASDAQ and NYSE American, financial statements and monthly prices via FinancialModelingPrep; {END}"
EXCLUDED = {"Financial Services", "Real Estate", "Utilities"}
LAST = pd.Period("2025-12", "M")
JUMPS = pd.DataFrame()  # month-end prices more than four times the one before, set by company_data
YEARS = range(2012, 2026)  # the years of the 1 May rankings


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {
        "type": kind,
        "title": title,
        "x": [str(i) for i in frame.index],
        "format": fmt,
        "series": [{"name": c, "data": values(frame[c], digits)} for c in frame],
        **extra,
    }


def per_year(level: pd.Series) -> float:
    return float(level.iloc[-1] ** (12 / len(level)) - 1)


# ---------------------------------------------------------------- Kenneth French


def french_lines(file: str) -> list:
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        return archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()


def french_table(file: str, section: str) -> pd.DataFrame:
    lines = french_lines(file)
    header = [i for i, line in enumerate(lines) if line.strip() == section][0] + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.columns = table.columns.str.strip()
    table = table.mask(table <= -99.99)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str), format="%Y%m"), freq="M")
    return table.loc[:"2025-12"]


def french_market() -> pd.Series:
    lines = french_lines("F-F_Research_Data_Factors_CSV.zip")
    header = [i for i, line in enumerate(lines) if line.startswith(",Mkt-RF")][0]
    rows = []
    for line in lines[header + 1 :]:
        if len(line.split(",")[0].strip()) != 6:
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str), format="%Y%m"), freq="M")
    return ((table["Mkt-RF"] + table["RF"]) / 100).loc[:"2025-12"]


def french_charts(out: dict, facts: dict) -> None:
    file = "25_Portfolios_5x5_CSV.zip"
    value = french_table(file, "Average Value Weighted Returns -- Monthly") / 100
    equal = french_table(file, "Average Equal Weighted Returns -- Monthly") / 100
    market = french_market().loc[value.index[0] :]
    small_cheap = value["SMALL HiBM"]
    returns = pd.DataFrame({"Smallest and cheapest fifth": small_cheap, "US market": market})
    level = (1 + returns).cumprod()
    yearly = level.groupby(level.index.year).last()
    yearly.loc[1925] = 1.0
    yearly = yearly.sort_index()

    def gap(a, b, frame=returns):
        part = frame.loc[a:b]
        return ((1 + part).prod() ** (12 / len(part)) - 1)

    ten = pd.Series({y: gap(f"{y - 9}-01", f"{y}-12").iloc[0] - gap(f"{y - 9}-01", f"{y}-12").iloc[1] for y in range(1936, 2026)})
    periods = {"1926 to 1975": ("1926-07", "1975-12"), "1976 to 2025": ("1976-01", "2025-12"), "2010 to 2025": ("2010-01", "2025-12")}
    table = pd.DataFrame({name: gap(a, b) for name, (a, b) in periods.items()}).T
    equal_gap = {name: float(gap(a, b, pd.DataFrame({"x": equal["SMALL HiBM"], "m": market})).pipe(lambda s: s.iloc[0] - s.iloc[1])) for name, (a, b) in periods.items()}
    t = lambda a, b: float(((small_cheap - market).loc[a:b]).pipe(lambda d: d.mean() / d.std() * np.sqrt(len(d))))
    markers = [{"x": "1976", "label": "Graham's interview"}, {"x": "2010", "label": "2010"}]
    out["nnt-french"] = {
        "type": "tabs",
        "title": "The smallest and cheapest US shares and the market",
        "subtitle": "value-weighted, July 1926 to December 2025",
        "source": LIBRARY,
        "note": [
            "The smallest and cheapest fifth is Kenneth French's portfolio of US shares in the smallest fifth by market "
            "value and the highest fifth by book value against market value, with breakpoints from NYSE shares, formed "
            "every June and weighted by market value. It is where most net-nets would sit, but it is not a portfolio of "
            "net-nets: it sorts on book value, which includes fixed assets, and holds several hundred companies.",
            "The ten-year gap is the return per year of the portfolio minus that of the market over the ten calendar "
            "years to each December. Weighted equally, the portfolio's lead is larger, but monthly rebalancing of very "
            "small shares adds returns that a buyer paying the bid-ask spread wouldn't earn.",
        ],
        "tabs": [
            {**chart("line", "Value of $1", yearly, fmt="usd", digits=2, log=True, markers=[markers[0]]), "label": "Value of $1",
             "subtitle": "value of $1 invested at the end of June 1926, at the end of each year, value-weighted, log scale"},
            {**chart("line", "Gap per year over the past ten years", ten.to_frame("Smallest and cheapest minus market"), area=True, markers=markers),
             "label": "Ten-year gap",
             "subtitle": "return per year of the smallest and cheapest fifth minus the US market, ten calendar years to each December, 1936 to 2025"},
            {**chart("bar", "Return per year", table, cards=False), "label": "Per period",
             "subtitle": "return per year, value-weighted, 1926 to 1975, 1976 to 2025 and 2010 to 2025"},
        ],
    }
    whole = gap("1926-07", "2025-12")
    facts["french per year 1926-2025"] = whole.round(4).to_dict()
    facts["french $1 2025"] = yearly.iloc[-1].round(0).to_dict()
    facts["french periods"] = table.round(4).to_dict()
    facts["market May 2012 to Dec 2025"] = round(float(gap("2012-05", "2025-12").iloc[1]), 4)
    facts["french equal-weighted gap"] = {k: round(v, 4) for k, v in equal_gap.items()}
    facts["french t"] = {"1926-2025": round(t("1926-07", "2025-12"), 2), "2010-2025": round(t("2010-01", "2025-12"), 2),
                         "1926-1975": round(t("1926-07", "1975-12"), 2), "1976-2025": round(t("1976-01", "2025-12"), 2)}
    facts["ten-year gap below zero from"] = [int(y) for y in ten.index if ten[y] < 0]


# ---------------------------------------------------------------- companies


def load_cache():
    parts = {k: [] for k in ["bs", "inc", "profile", "close", "adj"]}
    for path in sorted(glob.glob(str(NN_CACHE / "b" / "b_*.pkl"))):
        batch = pd.read_pickle(path)
        for key in parts:
            if key in batch:
                parts[key].append(batch[key].T if key == "profile" else batch[key])
    rows = lambda p: (lambda t: t[~t.index.duplicated()])(pd.concat(p))
    cols = lambda p: (lambda t: t.loc[:, ~t.columns.duplicated()])(pd.concat(p, axis=1))
    years = lambda t: t.rename(columns=lambda c: int(str(c)))
    quarterly = rows([pd.read_pickle(p) for p in sorted(glob.glob(str(NN_CACHE / "q" / "q_*.pkl")))])
    return (years(rows(parts["bs"])), years(rows(parts["inc"])), rows(parts["profile"]), cols(parts["close"]), cols(parts["adj"]), quarterly)


def company_data():
    balance, income, profile, close, adj, quarterly = load_cache()
    delisted = pd.read_pickle(NN_CACHE / "delisted.pkl")
    listed = pd.read_pickle(NN_CACHE / "listed.pkl")
    item = lambda table, name: table.xs(name, level=1)
    current_assets = item(balance, "Total Current Assets")
    liabilities = item(balance, "Total Liabilities").reindex_like(current_assets)
    preferred = item(balance, "Preferred Stock").reindex_like(current_assets).fillna(0)
    ncav = current_assets - liabilities - preferred

    # shares: the diluted count of the first quarter of the next year (close to the count on the cover of the annual
    # report), else the last quarter before it, else the yearly average
    diluted = item(quarterly, "Weighted Average Shares Diluted")
    basic = item(quarterly, "Weighted Average Shares")
    diluted = diluted.where(diluted > 0).combine_first(basic.where(basic > 0))
    diluted.columns = pd.PeriodIndex([str(c) for c in diluted.columns], freq="Q")
    shares = {}
    for year in range(2011, 2025):
        window = [c for c in diluted.columns if pd.Period(f"{year}Q2", "Q") <= c <= pd.Period(f"{year + 1}Q1", "Q")]
        shares[year] = diluted[window].ffill(axis=1).iloc[:, -1]
    yearly_shares = item(income, "Weighted Average Shares Diluted")
    yearly_shares = yearly_shares.where(yearly_shares > 0).combine_first(item(income, "Weighted Average Shares").where(lambda s: s > 0))
    shares = pd.DataFrame(shares).reindex(yearly_shares.index).combine_first(yearly_shares)

    # US companies outside finance, real estate and utilities; no warrants, units, rights or shares in bankruptcy
    info = profile.reindex(current_assets.index)
    other_security = pd.Series([bool(re.fullmatch(r"[A-Z]{4}[WURQ]", t)) or t.endswith("WS") for t in info.index], index=info.index)
    keep = (~other_security) & (info["Country"] == "US") & info["Sector"].notna() & ~info["Sector"].isin(EXCLUDED)

    # a symbol on the delisted list has no prices after its delisting date
    for ticker in set(delisted.index) & set(close.columns):
        date = pd.to_datetime(pd.Series(delisted.loc[[ticker], "Delisted Date"])).max()
        close.loc[pd.Period(date, "M") + 1 :, ticker] = np.nan
        adj.loc[pd.Period(date, "M") + 1 :, ticker] = np.nan
    adj, close = adj.mask(adj <= 0), close.mask(close <= 0)
    # a month-end price more than four times the one before is a break in the data (old shares of a bankrupt company
    # joined to the new ones, a reverse split adjusted wrongly): a share held then leaves at its last price before it
    jumps = adj / adj.shift(1) > 4

    rows = []
    for year in YEARS:
        april = pd.Period(f"{year}-04", "M")
        fiscal = year - 1
        names = [t for t in keep[keep].index if t in close.columns and pd.notna(close.loc[april, t]) and t in shares.index
                 and pd.notna(shares.loc[t].get(fiscal)) and pd.notna(ncav.loc[t].get(fiscal))]
        value = close.loc[april, names] * shares.loc[names, fiscal]
        net = ncav.loc[names, fiscal]
        check = (shares.loc[names, fiscal] / yearly_shares.reindex(names)[fiscal]).reindex(names)
        for t in names:
            rows.append((year, t, value[t], net[t], value[t] / net[t] if net[t] > 0 else np.nan, close.loc[april, t], check[t]))
    table = pd.DataFrame(rows, columns=["year", "ticker", "market value", "ncav", "ratio", "price", "share check"])
    table["cik"] = info.reindex(table["ticker"])["CIK"].values
    table["cik"] = table["cik"].fillna(table["ticker"])
    # one symbol per company: a renamed company can be in the data under its old and its new symbol, or twice with the same accounts
    table = table.sort_values(["year", "cik", "market value"]).drop_duplicates(["year", "cik"], keep="last")
    table = table.drop_duplicates(["year", "market value", "ncav"], keep="last")
    # market values below $10 million, and share counts of the quarter and the year more than twice apart, are mostly errors in the data
    table["checked"] = (table["market value"] >= 10e6) & table["share check"].between(0.5, 2)
    table["sector"] = info.reindex(table["ticker"])["Sector"].values
    operating = item(income, "Operating Income")
    table["operating loss"] = [bool(operating.loc[t].get(y - 1, np.nan) < 0) if t in operating.index else False for t, y in zip(table["ticker"], table["year"])]
    table["net-net"] = (table["ratio"] <= 2 / 3) & table["checked"]
    table["below ncav"] = (table["ratio"] < 1) & table["checked"]
    global JUMPS
    JUMPS = jumps
    return table, adj


def hold(adj, names, year, lost=0.0):
    """Value of $1 spread equally over the names on 1 May, at every month-end of the next twelve months."""
    start = pd.Period(f"{year}-05", "M")
    months = pd.period_range(start, min(start + 11, LAST), freq="M")
    names = [t for t in names if pd.notna(adj.loc[start - 1, t])]
    prices = adj.loc[start - 1 : months[-1], names].copy()
    breaks = JUMPS.loc[start : months[-1], names]
    for t in names:
        if breaks[t].any():
            prices.loc[breaks[t].idxmax() :, t] = np.nan
    growth = prices / prices.iloc[0]
    stops = growth.apply(lambda s: s.last_valid_index())
    growth = growth.ffill()  # a share that stops trading is held as cash at its last price
    if lost:
        for t in names:
            if stops[t] < months[-1]:
                growth.loc[growth.index > stops[t], t] *= 1 - lost
    return growth.iloc[1:], stops < months[-1]


def backtest(table, adj, select, lost=0.0, years=YEARS, cost=0.0):
    level, path = 1.0, []
    for year in years:
        growth, _ = hold(adj, list(table.loc[(table["year"] == year) & select, "ticker"]), year, lost)
        value = growth.mean(axis=1) * level * (1 - 2 * cost)
        level = value.iloc[-1]
        path.append(value)
    return pd.concat(path)


def company_charts(out: dict, facts: dict) -> None:
    table, adj = company_data()
    facts["left out by the checks, net-nets"] = int(((table["ratio"] <= 2 / 3) & ~table["checked"]).sum())
    facts["left out by the checks, all"] = int((~table["checked"]).sum())
    table = table[table["checked"]].copy()
    everyone = pd.Series(True, index=table.index)
    netnet = table["net-net"]

    # 1. how many companies were net-nets
    counts = table.groupby("year").agg(n=("ticker", "size"), below=("below ncav", "sum"), netnets=("net-net", "sum"))
    share = pd.DataFrame({"Below two-thirds of NCAV": counts["netnets"] / counts["n"], "Below NCAV": counts["below"] / counts["n"]})
    number = pd.DataFrame({"Below two-thirds of NCAV": counts["netnets"], "Below NCAV": counts["below"] - counts["netnets"]})
    out["nnt-count"] = {
        "type": "tabs",
        "title": "US companies priced below their net current asset value",
        "subtitle": "at the end of April of each year, 2012 to 2025",
        "source": COMPANIES,
        "note": [
            "The net current asset value is current assets minus all liabilities and preferred stock, from the last "
            "annual accounts. The market value is the closing price at the end of April times the diluted shares of the "
            "first quarter of the year. Financial companies, real estate and utilities are left out, and so are "
            "warrants, units, companies based outside the United States, companies worth less than $10 million and "
            "companies whose quarterly and yearly share counts are more than twice apart, which are mostly errors in the data.",
            "Companies delisted from 2016 onward are in the data, those delisted before 2016 are mostly missing, so the "
            "early counts are of the companies that survived to 2016.",
        ],
        "tabs": [
            {**chart("bar", "Share of companies", share, cards=False), "label": "Share",
             "subtitle": "share of US companies with a market value below two-thirds of, and below, their net current asset value, end of April"},
            {**chart("bar", "Number of companies", number, fmt="number", digits=0, stack=True, cards=False), "label": "Number",
             "subtitle": "number of US companies with a market value below two-thirds of their net current asset value, and between two-thirds and all of it, end of April"},
        ],
    }
    facts["counts"] = counts.to_dict()
    facts["share net-net %"] = (share["Below two-thirds of NCAV"] * 100).round(1).to_dict()
    facts["share below %"] = (share["Below NCAV"] * 100).round(1).to_dict()
    facts["median market value net-nets ($m)"] = (table[netnet].groupby("year")["market value"].median() / 1e6).round(1).to_dict()
    facts["median market value all ($m)"] = (table.groupby("year")["market value"].median() / 1e6).round(0).to_dict()
    facts["operating loss share, net-nets / all"] = [round(float(table.loc[netnet, "operating loss"].mean()), 3), round(float(table["operating loss"].mean()), 3)]
    facts["operating loss share net-nets 2022-2025"] = round(float(table.loc[netnet & (table.year >= 2022), "operating loss"].mean()), 3)
    facts["net-net holdings"] = int(netnet.sum())

    # 2. what they were
    sectors = table[netnet].assign(group=lambda t: t["sector"].where(t["sector"].isin(["Healthcare", "Technology"]), "Other"))
    mix = pd.crosstab(sectors["year"], sectors["group"], normalize="index")[["Healthcare", "Technology", "Other"]]
    whole_mix = table.assign(health=table["sector"] == "Healthcare").groupby("year")["health"].mean()
    out["nnt-sectors"] = {
        "type": "bar",
        "title": "What Graham's net-nets were",
        "subtitle": "share of US companies priced below two-thirds of their net current asset value, by sector, end of April, 2012 to 2025",
        "source": COMPANIES,
        "stack": True,
        "cards": False,
        "max": 1,
        "note": [
            "Sectors as FinancialModelingPrep classifies the company. Healthcare is mostly biotechnology and drug "
            "developers, with a few makers of medical devices and diagnostics. Of all companies in the test, healthcare "
            f"made up {whole_mix.loc[2012] * 100:.0f}% in 2012 and {whole_mix.loc[2025] * 100:.0f}% in 2025.",
        ],
        **{k: v for k, v in chart("bar", "", mix).items() if k in ("x", "series", "format")},
    }
    facts["healthcare share of net-nets %"] = (mix["Healthcare"] * 100).round(0).to_dict()
    facts["healthcare share of all %"] = (whole_mix * 100).round(0).to_dict()
    facts["healthcare share 2012-2021 / 2022-2025 %"] = [round(float(sectors[sectors.year <= 2021]["group"].eq("Healthcare").mean() * 100), 0),
                                                         round(float(sectors[sectors.year >= 2022]["group"].eq("Healthcare").mean() * 100), 0)]

    # 3. returns: the group, the typical share and all companies
    paths = pd.DataFrame({"Graham's net-nets": backtest(table, adj, netnet), "All companies": backtest(table, adj, everyone)})
    level = paths.groupby(paths.index.year).last()
    start = pd.DataFrame({c: [1.0] for c in paths}, index=[2012]).rename(index={2012: "May 2012"})
    level.index = level.index.astype(str)
    level = pd.concat([start, level])
    per_group = {c: per_year(paths[c]) for c in paths}
    yearly, typical, losing = {}, {}, {}
    for year in YEARS:
        g, _ = hold(adj, list(table.loc[(table.year == year) & netnet, "ticker"]), year)
        a, _ = hold(adj, list(table.loc[table.year == year, "ticker"]), year)
        yearly[year] = (g.iloc[-1].mean() - 1, a.iloc[-1].mean() - 1)
        typical[year] = (g.iloc[-1].median() - 1, a.iloc[-1].median() - 1)
        losing[year] = float((g.iloc[-1] < 1).mean())
    yearly = pd.DataFrame(yearly, index=["Graham's net-nets", "All companies"]).T
    typical = pd.DataFrame(typical, index=["Typical net-net", "Typical company"]).T
    out["nnt-returns"] = {
        "type": "tabs",
        "title": "Graham's net-nets and all US companies",
        "subtitle": "equally weighted, bought every 1 May and held for twelve months, May 2012 to December 2025",
        "source": COMPANIES,
        "note": [
            "Every 1 May the companies priced at or below two-thirds of their net current asset value are bought in "
            "equal amounts and held for twelve months; the last group, of May 2025, to December 2025. A share that stops "
            "trading is held as cash at its last price. All companies are every company in the test with a price at the "
            "end of April, net-net or not. Returns include dividends and are before costs and taxes.",
        ],
        "tabs": [
            {**chart("line", "Value of $1", level, fmt="usd", digits=2, log=True), "label": "Value of $1",
             "subtitle": "value of $1 invested on 1 May 2012, at the end of each year, log scale"},
            {**chart("bar", "Group return", yearly, cards=False), "label": "Year by year",
             "subtitle": "return of the equally weighted group over the twelve months from each May; 2025 is May to December"},
        ],
    }
    out["nnt-typical"] = {
        "type": "bar",
        "title": "The typical net-net and the typical US company",
        "subtitle": "median return of the shares bought each May over the next twelve months, 2012 to 2025",
        "source": COMPANIES,
        "cards": False,
        "note": [
            "The typical share is the median: half of the shares bought that May did better over the next twelve "
            "months, half did worse. A share that stops trading counts at its last price. The year is the one of the "
            "purchase in May; 2025 is the eight months to December.",
        ],
        **{k: v for k, v in chart("bar", "", typical).items() if k in ("x", "series", "format")},
    }
    gaps = yearly.iloc[:, 0] - yearly.iloc[:, 1]
    facts["per year"] = {k: round(v, 4) for k, v in per_group.items()}
    facts["$1"] = level.iloc[-1].round(2).to_dict()
    facts["group won years"] = [int((gaps > 0).sum()), len(gaps)]
    facts["gap t"] = round(float(gaps.mean() / gaps.std() * np.sqrt(len(gaps))), 2)
    facts["yearly"] = (yearly * 100).round(1).to_dict()
    facts["typical"] = (typical * 100).round(1).to_dict()
    facts["typical net-net lost years"] = [int((typical.iloc[:, 0] < 0).sum()), len(typical)]
    facts["typical company lost years"] = [int((typical.iloc[:, 1] < 0).sum()), len(typical)]
    facts["share of net-nets that lost, average"] = round(float(np.mean(list(losing.values()))), 3)
    facts["count by year"] = table[netnet].groupby("year").size().to_dict()

    # 4. checks
    no_rally = [y for y in YEARS if y != 2020]
    returns_12m = []
    for year in YEARS:
        g, _ = hold(adj, list(table.loc[(table.year == year) & netnet, "ticker"]), year)
        returns_12m += [(year, t, float(v)) for t, v in g.iloc[-1].items()]
    best = sorted(returns_12m, key=lambda r: -r[2])
    top = lambda n: table.set_index(["year", "ticker"]).index.isin([(y, t) for y, t, _ in best[:n]])
    checks = {
        "As tested": (netnet, everyone, {}),
        "Without the year from May 2020": (netnet, everyone, {"years": no_rally}),
        "Without the 10 best purchases": (netnet & ~top(10), everyone, {}),
        "Costs of 2% per trade": (netnet, everyone, {"cost": 0.02}),
        "Shares that stop trading lose another 30%": (netnet, everyone, {"lost": 0.3}),
        "Shares that stop trading lose everything": (netnet, everyone, {"lost": 1.0}),
    }
    facts["10 best purchases"] = [(y, t, round(v, 2)) for y, t, v in best[:10]]
    facts["without 5 best"] = round(per_year(backtest(table, adj, netnet & ~top(5))), 4)
    rows = {}
    for name, (group, base, options) in checks.items():
        base_options = {k: v for k, v in options.items() if k != "cost"}
        rows[name] = (per_year(backtest(table, adj, group, **options)), per_year(backtest(table, adj, base, **base_options)))
    sensitivity = pd.DataFrame(rows, index=["Graham's net-nets", "All companies"]).T
    stopped = sum(int(hold(adj, list(table.loc[(table.year == y) & netnet, "ticker"]), y)[1].sum()) for y in YEARS)
    lead = (sensitivity.iloc[:, 0] - sensitivity.iloc[:, 1]).round(3).to_frame("Net-nets minus all companies")
    levels = ". ".join(f"{name}: {a * 100:.1f}% against {b * 100:.1f}%" for name, (a, b) in sensitivity.iterrows())
    out["nnt-checks"] = {
        "type": "hbar",
        "title": "Graham's net-nets against all US companies, under six checks",
        "subtitle": "return per year of the net-nets minus all companies, equally weighted, May 2012 to December 2025",
        "source": COMPANIES,
        "note": [
            f"Return per year of the net-nets and of all companies. {levels}.",
            "Costs are taken on every purchase and every sale of the net-nets, with all shares replaced each May, and "
            "all companies are left without costs. The check without the 10 best purchases leaves out the ten net-nets "
            "that gained the most in their year, out of all purchases from 2012 to 2025.",
            f"{stopped} of the {int(netnet.sum())} net-net holdings stopped trading within their year, through a takeover, "
            "a delisting or a gap in the data. The last two checks charge each of them a further loss of 30%, or of "
            "everything, from the month it stopped, and the same for all companies. The data holds few companies that "
            "were delisted, so the true result likely lies below the one as tested.",
        ],
        **{k: v for k, v in chart("hbar", "", lead).items() if k in ("x", "series", "format")},
    }
    facts["checks"] = (sensitivity * 100).round(1).to_dict()
    facts["stopped trading"] = [stopped, int(netnet.sum())]
    facts["below ncav per year all companies"] = round(per_year(backtest(table, adj, table["below ncav"])), 4)
    dupont = table[(table.ticker == "DD") & table["net-net"]]
    facts["DowDuPont"] = dupont[["year", "market value", "ncav", "ratio"]].to_dict("records")


def main() -> None:
    out, facts = {}, {}
    company_charts(out, facts)
    french_charts(out, facts)
    order = ["nnt-count", "nnt-sectors", "nnt-returns", "nnt-typical", "nnt-french", "nnt-checks"]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": {k: out[k] for k in order}}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
