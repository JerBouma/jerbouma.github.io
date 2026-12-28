"""The charts of /articles/magic-formula-test.

Writes assets/data/article-charts/magic-formula-test.json and nothing else.

Kenneth French's 25 US portfolios formed on book-to-market and operating profitability and his market return are
read from his data library with the Finance Toolkit's own downloader.

The S&P 500 test reuses the caches of earlier articles: the members at every month-end and their daily prices
(`/root/.cache/website-tools/equal-weight`, from /articles/equal-weight-vs-cap-weight) and the sectors
(`altman-z-score`). The Magic Formula's return on capital, the operating income, the diluted share count, the
total debt and the cash of every company that was ever a member come from the Toolkit and are kept in MF_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python /root/.cache/website-tools/magic-formula/fetch.py
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/magic-formula-test.py

Every 1 May the members of the end of April, without financial companies, utilities and real estate, are ranked on
the earnings yield (operating income of the last fiscal year over the enterprise value at the end of April: market
value from the April close and the diluted shares, plus total debt, minus cash) and on the return on capital of the
last fiscal year, as the Toolkit's get_magic_formula calculates it. The two ranks are added. The best fifth, the
30 best and the worst fifth are held, equally weighted, for twelve months (the last group to 31 December 2025).
"""

import glob
import io
import json
import logging
import os
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, download_factor_file

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "magic-formula-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHES = Path("/root/.cache/website-tools")
MF_CACHE = Path(os.environ.get("MF_CACHE", CACHES / "magic-formula"))

END = "data to 31 December 2025"
LIBRARY = "Kenneth French Data Library, 25 US portfolios formed on book-to-market and operating profitability, and the US market return"
SP500 = f"S&P 500 members, financial statements and daily prices via FinancialModelingPrep; {END}"
EXCLUDED = {"Financial Services", "Utilities", "Real Estate"}
GROUP = ["BM4 OP4", "BM4 OP5", "BM5 OP4", "HiBM HiOP"]  # the two cheapest fifths that are also in the two most profitable fifths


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


def per_year(returns) -> float:
    returns = returns.dropna()
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def t_value(returns) -> float:
    returns = returns.dropna()
    return float(returns.mean() / returns.std() * np.sqrt(len(returns)))


def french_lines(file: str) -> list:
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        return archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()


def french_table(file: str, section: str) -> pd.DataFrame:
    """One monthly table of a Kenneth French file, by the exact title of its section, in decimals."""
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
    file = "25_Portfolios_BEME_OP_5x5_CSV.zip"
    value = french_table(file, "Average Value Weighted Returns -- Monthly") / 100
    equal = french_table(file, "Average Equal Weighted Returns -- Monthly") / 100
    firms = french_table(file, "Number of Firms in Portfolios")
    market = french_market().loc[value.index[0] :]
    group = value[GROUP].mean(axis=1)
    group_equal, average_equal = equal[GROUP].mean(axis=1), equal.mean(axis=1)

    # 1. the value of $1 in the cheap and profitable group and in the market, and the gap over ten years
    frame = pd.DataFrame({"Cheap and profitable": group, "US market": market})
    wealth = (1 + frame).cumprod()
    first = pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns)
    wealth = pd.concat([first, wealth])
    kept = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])]
    kept.index = [str(m.year) for m in kept.index]
    kept = kept[~kept.index.duplicated(keep="last")]
    ten = {}
    for year in range(1973, 2026):
        part = frame.loc[f"{year - 9}-01":f"{year}-12"]
        ten[str(year)] = per_year(part["Cheap and profitable"]) - per_year(part["US market"])
    ten = pd.DataFrame({"Gap per year over the past ten years": pd.Series(ten)})
    markers = [{"x": "1988", "label": "Book's test begins"}, {"x": "2005", "label": "Book published"}]
    december = firms[firms.index.month == 12]
    counts = december[GROUP].sum(axis=1)
    note = [
        "Every June Kenneth French sorts all US shares on the NYSE, AMEX and NASDAQ into fifths on book-to-market and, "
        "independently, into fifths on operating profitability: revenue minus cost of goods sold, selling, general and "
        "administrative expenses and interest, over book equity, with breakpoints from NYSE shares. The cheap and "
        "profitable group is the simple average of the four portfolios in the two cheapest and the two most profitable "
        f"fifths, each weighted by market value: about {int(round(counts.median(), -1))} companies in a typical December. Returns include dividends and are before costs.",
        "This is the nearest long-run match to the Magic Formula in French's library. It measures cheapness against book "
        "value and profitability against equity, where Greenblatt uses operating income against enterprise value and "
        "against working capital plus fixed assets, and it keeps banks and utilities in.",
    ]
    out["mgf-french"] = {
        "type": "tabs",
        "title": "Cheap and profitable US shares and the market",
        "subtitle": "value of $1, value-weighted, July 1963 to December 2025, log scale",
        "source": f"{LIBRARY}, {END}",
        "note": note,
        "tabs": [
            {**chart("line", "Value of $1", kept, fmt="usd", digits=2, log=True, markers=markers), "label": "Value of $1",
             "subtitle": "value of $1 invested at the end of June 1963, value-weighted, log scale"},
            {**chart("line", "Gap per year over the past ten years", ten, area=True, markers=markers), "label": "Ten-year gap",
             "subtitle": "return per year of the cheap and profitable group minus the US market, ten calendar years to each December, 1973 to 2025"},
        ],
    }
    facts["value of $1 group / market"] = [round(float(kept.iloc[-1, 0])), round(float(kept.iloc[-1, 1]))]
    facts["group firms median / Dec 2025 / all Dec 2025"] = [int(counts.median()), int(counts.iloc[-1]), int(december.iloc[-1].sum())]
    t = ten.iloc[:, 0]
    facts["ten-year gap above zero"] = [str(k) for k in t.index if t[k] > 0][:1] + [str(k) for k in t.index if t[k] > 0][-1:]
    facts["ten-year gap below zero from"] = [str(k) for k in t.index if t[k] < 0]

    # 2. before, during and after the book's test, weighted by market value and equally
    periods = {"1963 to 1987": ("1963-07", "1987-12"), "1988 to 2004": ("1988-01", "2004-12"), "2005 to 2025": ("2005-01", "2025-12")}
    for label, (a, b) in {**periods, "1963 to 2004": ("1963-07", "2004-12"), "1963 to 2025": ("1963-07", "2025-12")}.items():
        facts[f"group / market {label}"] = [round(per_year(group.loc[a:b]) * 100, 1), round(per_year(market.loc[a:b]) * 100, 1),
                                            round(t_value((group - market).loc[a:b]), 1)]
        facts[f"equal group gap {label}"] = [round((per_year(group_equal.loc[a:b]) - per_year(average_equal.loc[a:b])) * 100, 1),
                                             round(t_value((group_equal - average_equal).loc[a:b]), 1)]
    gaps = pd.DataFrame({
        "By market value": [per_year(group.loc[a:b]) - per_year(market.loc[a:b]) for a, b in periods.values()],
        "Equally weighted": [per_year(group_equal.loc[a:b]) - per_year(average_equal.loc[a:b]) for a, b in periods.values()],
    }, index=list(periods))
    out["mgf-periods"] = {
        **chart("bar", "Cheap and profitable US shares minus the market", gaps.rename(index=lambda k: k.replace(" to ", "\nto "))),
        "cards": False,
        "subtitle": "return per year, before, during and after the book's test, July 1963 to December 2025",
        "source": f"{LIBRARY}, {END}",
        "note": [
            "By market value: the cheap and profitable group, value-weighted, minus the US market. Equally weighted: the "
            "same four portfolios with every company weighted the same, minus the average of French's 25 equally weighted "
            "portfolios, so that small companies carry both sides.",
            "Greenblatt's test in The Little Book That Beats the Market runs from 1988 to 2004, and the book came out in "
            "November 2005. Month by month, the gaps by market value have t-values of "
            + ", ".join(f"{facts[f'group / market {k}'][2]}" for k in periods)
            + f", and equally weighted " + ", ".join(f"{facts[f'equal group gap {k}'][1]}" for k in periods) + ".",
        ],
    }
    facts["period gaps"] = (gaps * 100).round(1).to_dict()


def stack(key: str, row: str | None) -> pd.DataFrame:
    parts = []
    for path in sorted(glob.glob(str(MF_CACHE / "m" / "m_*.pkl"))):
        data = pd.read_pickle(path)
        if key not in data:
            continue
        table = data[key] if row is None else data[key].xs(row, level=1)
        parts.append(table)
    table = pd.concat(parts)
    table = table[~table.index.duplicated()]
    table.columns = [int(str(c)[:4]) for c in table.columns]
    return table.T.groupby(level=0).last().T


def sp500_data():
    members = json.loads((CACHES / "equal-weight" / "members.json").read_text())
    files = sorted(glob.glob(str(CACHES / "equal-weight" / "prices_*.pkl")))
    adjusted = pd.concat([pd.read_pickle(p)["Close"] for p in files], axis=1)
    price = pd.concat([pd.read_pickle(p)["Price"] for p in files], axis=1)
    adjusted, price = (t.loc[:, ~t.columns.duplicated()] for t in (adjusted, price))
    for t in (adjusted, price):
        if hasattr(t.index, "to_timestamp"):
            t.index = t.index.to_timestamp()
    month_end = adjusted.resample("ME").last()
    # a price that stays exactly the same from one month-end to the next, two or more times in a row, is a gap in the data
    same = month_end.diff() == 0
    stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
    returns = month_end.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False))
    returns = returns.mask((returns > 3) | (returns < -0.95))
    returns.index = returns.index.to_period("M")
    close = price.resample("ME").last().mask(stale)
    close.index = close.index.to_period("M")

    profiles = []
    for path in sorted(glob.glob(str(CACHES / "altman-z-score" / "z" / "z_*.pkl"))):
        data = pd.read_pickle(path)
        if "profile" in data:
            profiles.append(data["profile"].T)
    profiles = pd.concat(profiles)
    sector = profiles[~profiles.index.duplicated()]["Sector"]

    data = {
        "members": members, "returns": returns, "close": close, "sector": sector,
        "roc": stack("mf", "Return on Capital"), "ebit": stack("inc", "Operating Income"),
        "shares": stack("inc", "Weighted Average Shares Diluted"),
        "debt": stack("bs", "Total Debt"), "cash": stack("bs", "Cash and Cash Equivalents"),
    }
    return data


def scores(data, year, capital="drop", cap_yield=None):
    """The members of the end of April of year + 1 with both measures of fiscal year `year`."""
    start = pd.Period(f"{year + 1}-05", "M")
    names = data["members"].get(f"{year + 1}-04", [])
    returns, sector = data["returns"], data["sector"]
    priced = [t for t in names if t in returns.columns and pd.notna(returns.at[start - 1, t])]
    eligible = [t for t in priced if pd.notna(sector.get(t)) and sector.get(t) not in EXCLUDED]
    market_value = data["close"].loc[start - 1].reindex(eligible) * data["shares"].reindex(eligible)[year]
    enterprise_value = market_value + data["debt"].reindex(eligible)[year].fillna(0) - data["cash"].reindex(eligible)[year].fillna(0)
    earnings_yield = data["ebit"].reindex(eligible)[year] / enterprise_value.where(enterprise_value > 0)
    return_on_capital = data["roc"].reindex(eligible)[year]
    frame = pd.DataFrame({"ey": earnings_yield, "roc": return_on_capital}).replace([np.inf, -np.inf], np.nan)
    if cap_yield is not None:
        frame.loc[frame["ey"] > cap_yield, "ey"] = np.nan
    if capital == "top":  # no or negative capital: ranked best on return on capital
        frame.loc[frame["roc"].isna() & frame["ey"].notna() & data["ebit"].reindex(eligible)[year].gt(0), "roc"] = np.inf
    frame = frame.dropna()
    frame["rank"] = (frame["ey"].rank(ascending=False) + frame["roc"].rank(ascending=False)).rank(method="first")
    coverage = {"members": len(names), "priced": len(priced), "with sector": sum(pd.notna(sector.get(t)) for t in priced),
                "financials, utilities, real estate": sum(sector.get(t) in EXCLUDED for t in priced), "eligible": len(eligible), "scored": len(frame)}
    return frame, eligible, names, start, coverage


def backtest(data, signal="rank", top=None, cost=0.0, **options):
    rows, info, previous = {}, {}, set()
    for year in range(1990, 2025):
        frame, eligible, names, start, coverage = scores(data, year, **options)
        score = -frame["rank"] if signal == "rank" else frame[signal]
        fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        best = list(score.sort_values(ascending=False).index[:top]) if top else list(fifth[fifth == 4].index)
        worst = list(fifth[fifth == 0].index)
        turnover = len(set(best) - previous) / len(best)
        previous = set(best)
        info[year + 1] = {**coverage, "turnover": turnover}
        months = [m for m in pd.period_range(start, start + 11, freq="M") if m in data["returns"].index and m <= pd.Period("2025-12", "M")]
        for i, month in enumerate(months):
            r = data["returns"].loc[month]
            first = r[best].mean() - (cost * 2 * turnover if i == 0 else 0)  # sell and buy the names replaced
            rows[month] = {"Best": first, "Worst": r[worst].mean(), "Average": r[eligible].mean(), "Scored": r[frame.index].mean()}
    return pd.DataFrame(rows).T, pd.DataFrame(info).T


IN_BOOK = ("1991-05", "2005-04")
AFTER = ("2005-05", "2025-12")
WHOLE = ("1991-05", "2025-12")
PERIODS = {"May 1991 to April 2005": IN_BOOK, "May 2005 to December 2025": AFTER}
SHORT = {"May 1991 to April 2005": "1991\nto 2005", "May 2005 to December 2025": "2005\nto 2025"}


def sp500_charts(out: dict, facts: dict) -> None:
    data = sp500_data()
    fifths, info = backtest(data)
    thirty, _ = backtest(data, top=30)
    by_yield, _ = backtest(data, signal="ey")
    by_capital, _ = backtest(data, signal="roc")

    # 3. the value of $1 in the best fifth and in the average member, and the return per year per period
    wealth = (1 + fifths[["Best", "Average"]]).cumprod()
    first = pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns)
    wealth = pd.concat([first, wealth])
    kept = wealth[(wealth.index.month == 4) | (wealth.index == wealth.index[-1])]
    kept.index = [f"{m.year}-{m.month:02d}" for m in kept.index]
    kept.columns = ["Best fifth on the Magic Formula", "Average member"]
    per_period = pd.DataFrame({
        "Best fifth": [per_year(fifths.loc[a:b, "Best"]) for a, b in PERIODS.values()],
        "30 best": [per_year(thirty.loc[a:b, "Best"]) for a, b in PERIODS.values()],
        "Average member": [per_year(fifths.loc[a:b, "Average"]) for a, b in PERIODS.values()],
    }, index=list(PERIODS))
    out["mgf-sp500"] = {
        "type": "tabs",
        "title": "The Magic Formula in the S&P 500",
        "subtitle": "equally weighted, members without financials, utilities and real estate, May 1991 to December 2025",
        "source": SP500,
        "note": [
            "Every 1 May the members of the S&P 500 at the end of April, without financial companies, utilities and real "
            "estate, are ranked on the earnings yield and on the return on capital of their last fiscal year, and the two "
            "ranks are added. The best fifth and the 30 best are held for twelve months, every company with the same "
            "weight. The average member is the equally weighted return of every member left after the exclusions that had "
            "a price at the end of April, ranked or not. Returns include dividends and are before costs.",
            "Members that later left the index are included where their price history reaches back. It doesn't for every "
            "member: at the end of April 1991 there are prices for 171 of the 490 members, in 2005 for 315 of 498 and in 2025 "
            "for all of them, which leaves about 140, 220 and 370 companies after the exclusions. The early companies with a "
            "price history are mostly those that survived, which is why the average member earned far more in the first "
            "period than the S&P 500 did.",
        ],
        "tabs": [
            {**chart("line", "Value of $1", kept, fmt="usd", digits=2, log=True, markers=[{"x": "2005-04", "label": "Book's test ends"}]),
             "label": "Value of $1", "subtitle": "value of $1 invested on 1 May 1991, equally weighted, at the end of every April, log scale"},
            {**chart("bar", "Return per year", per_period.rename(index=SHORT)), "cards": False, "label": "Per year",
             "subtitle": "return per year, equally weighted, May 1991 to April 2005 and May 2005 to December 2025"},
        ],
    }
    facts["value of $1 best / average"] = [round(float(kept.iloc[-1, 0]), 1), round(float(kept.iloc[-1, 1]), 1)]
    facts["per period"] = (per_period * 100).round(1).to_dict()
    for name, (a, b) in {**PERIODS, "whole": WHOLE}.items():
        facts[f"t best-average {name}"] = round(t_value((fifths.Best - fifths.Average).loc[a:b]), 1)
        facts[f"t 30-average {name}"] = round(t_value((thirty.Best - thirty.Average).loc[a:b]), 1)
        facts[f"best/30/worst/average/scored {name}"] = [round(per_year(fifths.loc[a:b, c]) * 100, 1) for c in ["Best"]] + \
            [round(per_year(thirty.loc[a:b, "Best"]) * 100, 1)] + [round(per_year(fifths.loc[a:b, c]) * 100, 1) for c in ["Worst", "Average", "Scored"]]
    facts["coverage"] = {str(y): {k: int(info.loc[y, k]) for k in ["members", "priced", "with sector", "financials, utilities, real estate", "eligible", "scored"]} for y in (1991, 2005, 2025)}
    facts["turnover 30 best (mean)"] = round(float(backtest(data, top=30)[1]["turnover"].iloc[1:].mean()) * 100)

    # 4. which half did the work: best minus worst fifth on the combined rank and on each measure alone
    halves = pd.DataFrame({
        name: [per_year(t.loc[a:b, "Best"]) - per_year(t.loc[a:b, "Worst"]) for a, b in PERIODS.values()]
        for name, t in {"Both ranks added": fifths, "Earnings yield alone": by_yield, "Return on capital alone": by_capital}.items()
    }, index=list(PERIODS))
    out["mgf-halves"] = {
        **chart("bar", "Best minus worst fifth of the S&P 500, on the Magic Formula and on each of its two measures",
                halves.rename(index=SHORT, columns={"Both ranks added": "Both ranks", "Earnings yield alone": "Earnings yield", "Return on capital alone": "Return on capital"})),
        "cards": False,
        "subtitle": "return per year, equally weighted, May 1991 to April 2005 and May 2005 to December 2025",
        "source": SP500,
        "note": [
            "Each bar is the return per year of the best fifth minus the worst fifth of the same members, sorted every 1 May "
            "on both ranks added, on the earnings yield alone (operating income over enterprise value) or on the return on "
            "capital alone (operating income over working capital without cash and short-term debt, plus net property, "
            "plant and equipment). Companies whose capital is zero or negative have no return on capital and are left out.",
            "None of these gaps can be told apart from chance: the largest t-value of a monthly difference is "
            f"{max(abs(round(t_value((t.Best - t.Worst).loc[a:b]), 1)) for t in (fifths, by_yield, by_capital) for a, b in PERIODS.values())}.",
        ],
    }
    facts["halves"] = (halves * 100).round(1).to_dict()
    facts["halves best/worst"] = {name: {p: [round(per_year(t.loc[a:b, "Best"]) * 100, 1), round(per_year(t.loc[a:b, "Worst"]) * 100, 1)] for p, (a, b) in PERIODS.items()}
                                  for name, t in {"ey": by_yield, "roc": by_capital}.items()}

    # 5. year by year, and the sensitivity checks of the period after the book
    yearly = {}
    for year in range(1991, 2026):
        a, b = pd.Period(f"{year}-05", "M"), min(pd.Period(f"{year + 1}-04", "M"), pd.Period("2025-12", "M"))
        total = lambda r: float((1 + r.dropna()).prod() - 1)
        yearly[str(year)] = total(thirty.loc[a:b, "Best"]) - total(thirty.loc[a:b, "Average"])
    yearly = pd.DataFrame({"30 best minus the average member": pd.Series(yearly)})
    checks = {
        "As tested": thirty,
        "After 0.5% costs per trade": backtest(data, top=30, cost=0.005)[0],
        "Companies without capital ranked first": backtest(data, top=30, capital="top")[0],
        "Yields above 50% left out": backtest(data, top=30, cap_yield=0.5)[0],
    }
    sensitivity = pd.DataFrame({"30 best minus the average member": {name: per_year(t.loc[AFTER[0]:AFTER[1], "Best"]) - per_year(t.loc[AFTER[0]:AFTER[1], "Average"]) for name, t in checks.items()}})
    out["mgf-years"] = {
        "type": "tabs",
        "title": "The 30 best S&P 500 companies on the Magic Formula against the average member",
        "subtitle": "return of the 30 best minus the average member, equally weighted, each year from May to April",
        "source": SP500,
        "note": [
            "Each bar is the return of the 30 best companies on the Magic Formula over the twelve months from 1 May minus "
            "that of the average member, every member left after the exclusions that had a price at the end of April, "
            "ranked or not, equally weighted. The year is the one in which the twelve months begin; 2025 is the eight "
            "months from May to December 2025.",
            "The checks rerun May 2005 to December 2025: with 0.5% of costs for every sale and purchase, on the companies "
            "replaced each May; with companies that have operating profits but no or negative capital ranked first on "
            "return on capital instead of left out; and with earnings yields above 50%, which point to errors in the "
            "statements, left out.",
        ],
        "tabs": [
            {**chart("bar", "Year by year", yearly), "label": "Year by year",
             "subtitle": "return of the 30 best minus the average member, twelve months from each May, 1991 to 2025"},
            {**chart("hbar", "Checks of May 2005 to December 2025", sensitivity), "label": "Checks",
             "subtitle": "return per year of the 30 best minus the average member, May 2005 to December 2025"},
        ],
    }
    y = yearly.iloc[:, 0]
    facts["yearly"] = (y * 100).round(1).to_dict()
    facts["years behind"] = [int((y < 0).sum()), len(y), int((y.loc[:"2004"] < 0).sum()), len(y.loc[:"2004"]), int((y.loc["2005":] < 0).sum()), len(y.loc["2005":])]
    facts["sensitivity"] = (sensitivity.iloc[:, 0] * 100).round(1).to_dict()
    facts["top names May 2025"] = list(scores(data, 2024)[0].sort_values("rank").index[:10])


def main() -> None:
    out, facts = {}, {}
    french_charts(out, facts)
    sp500_charts(out, facts)
    order = ["mgf-french", "mgf-periods", "mgf-sp500", "mgf-halves", "mgf-years"]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": {k: out[k] for k in order}}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
