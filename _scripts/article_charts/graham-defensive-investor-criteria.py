"""The charts of /articles/graham-defensive-investor-criteria.

Writes assets/data/article-charts/graham-defensive-investor-criteria.json and nothing else.

The S&P 500 members at every month-end and their daily prices (adjusted, and the traded close) come from the cache of
/articles/equal-weight-vs-cap-weight (`/root/.cache/website-tools/equal-weight`), the Fama-French factors from
`dividend-aristocrats`. Benjamin Graham's seven criteria for the defensive investor, the market value, the sector and
the statement lines behind the price tests of every company that was a member since 1989 come from the Toolkit
(`toolkit.models.get_graham_criteria`) and are kept in GD_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python /root/.cache/website-tools/graham-defensive/fetch.py
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/graham-defensive-investor-criteria.py

Every year at the end of September the members of that month outside financials, real estate and utilities are tested
on the criteria of their fiscal year before. Graham asks for the current price in the two price tests, so these are
taken again at the September close (the traded close, not adjusted for dividends) with the average diluted EPS of the
last three fiscal years and the book value per share of the last one. Each group is held, equally weighted, from
October to September (the last one to 31 December 2025). The test starts in October 2010, as in
/articles/shareholder-yield: before that the price history of the members that later left the index is too thin.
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

SLUG = "graham-defensive-investor-criteria"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHES = Path("/root/.cache/website-tools")
GD_CACHE = Path(os.environ.get("GD_CACHE", CACHES / "graham-defensive"))

END = "data to 31 December 2025"
SOURCE = f"S&P 500 members, financial statements and daily prices via FinancialModelingPrep; {END}"
FACTOR_SOURCE = f"{SOURCE[:-len(END) - 2]}; Kenneth French Data Library, US research factors; {END}"
START, LAST = 2010, 2025
WHOLE = ("2010-10", "2025-12")
HALVES = (("2010-10", "2018-09"), ("2018-10", "2025-12"))
EXCLUDED = {"Financial Services", "Real Estate", "Utilities"}
CRITERIA = ["Adequate Size", "Strong Financial Condition", "Earnings Stability", "Dividend Record", "Earnings Growth",
            "Moderate Price to Earnings", "Moderate Price to Assets"]
QUALITY, PRICE = CRITERIA[:5], CRITERIA[5:]
LABELS = {
    "Adequate Size": "Sales of $800m or more",
    "Strong Financial Condition": "Strong balance sheet",
    "Earnings Stability": "A profit for 10 years",
    "Dividend Record": "A dividend for 20 years",
    "Earnings Growth": "EPS up a third in 10 years",
    "Moderate Price to Earnings": "P/E of 15 or less",
    "Moderate Price to Assets": "P/E times P/B of 22.5 or less",
}
FALLS = {"Pandemic crash, 2020": ("2020-01", "2020-03"), "Rate rises, 2022": ("2022-01", "2022-09")}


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


def month_returns(table: pd.DataFrame) -> pd.DataFrame:
    month_end = table.resample("ME").last()
    # a price that stays exactly the same from one month-end to the next, two or more times in a row, is a gap in the data
    same = month_end.diff() == 0
    stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
    returns = month_end.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False))
    returns = returns.mask((returns > 3) | (returns < -0.95))
    returns.index = returns.index.to_period("M")
    return returns


def unique(frames):
    table = pd.concat(frames)
    return table[~table.index.duplicated()]


def load():
    members = json.loads((CACHES / "equal-weight" / "members.json").read_text())
    files = [pd.read_pickle(p) for p in sorted(glob.glob(str(CACHES / "equal-weight" / "prices_*.pkl")))]
    adjusted, traded = [pd.concat([f[k] for f in files], axis=1) for k in ("Close", "Price")]
    adjusted, traded = [t.loc[:, ~t.columns.duplicated()] for t in (adjusted, traded)]
    for t in (adjusted, traded):
        t.index = t.index.to_timestamp()
    returns = month_returns(adjusted).loc[:"2025-12"]
    close = traded.resample("ME").last()
    close.index = close.index.to_period("M")

    parts = {k: [] for k in ["graham", "mcap", "inc", "bs"]}
    sector = {}
    for path in sorted(glob.glob(str(GD_CACHE / "g" / "g_*.pkl"))):
        data = pd.read_pickle(path)
        for k in parts:
            if k in data:
                parts[k].append(data[k])
        if "profile" in data:
            sector.update(data["profile"].loc["Sector"].to_dict())
    tables = {k: unique(v) for k, v in parts.items()}
    factors = pd.read_pickle(CACHES / "dividend-aristocrats" / "factors.pkl").loc[:"2025-12"]
    factors.index = pd.PeriodIndex(factors.index.astype(str), freq="M")
    return {"members": members, "returns": returns, "close": close, "sector": pd.Series(sector), "factors": factors, **tables}


def criteria_at(data, year: int, names: list, current_ratio: float = 2.0) -> pd.DataFrame:
    """The seven criteria of the fiscal year before, with the two price tests at the September close."""
    g, label = data["graham"], pd.Period(str(year - 1), "Y")
    row = lambda table, name: table.xs(name, level=1).reindex(names).get(label, pd.Series(np.nan, index=names))
    frame = pd.DataFrame({k: row(g, k) for k in CRITERIA})
    eps = data["inc"].xs("EPS Diluted", level=1).reindex(names)
    shares = data["inc"].xs("Weighted Average Shares Diluted", level=1).reindex(names)
    equity = data["bs"].xs("Total Shareholder Equity", level=1).reindex(names)
    col = lambda table, period: table[period] if period in table.columns else pd.Series(np.nan, index=names)
    recent = sum(col(eps, label - j) for j in range(3)) / 3
    book = col(equity, label) / col(shares, label).where(lambda s: s > 0)
    price = data["close"].loc[pd.Period(f"{year}-09", "M")].reindex(names)
    pe = price / recent.where(recent > 0)
    pb = price / book.where(book > 0)
    frame["Moderate Price to Earnings"] = ((pe <= 15) & (recent > 0)).astype(float).where(price.notna() & recent.notna())
    frame["Moderate Price to Assets"] = ((pe * pb <= 22.5) & (recent > 0) & (book > 0)).astype(float).where(price.notna() & recent.notna() & book.notna())
    if current_ratio != 2.0:
        assets = data["bs"].xs("Total Current Assets", level=1).reindex(names)
        debts = data["bs"].xs("Total Current Liabilities", level=1).reindex(names)
        debt = data["bs"].xs("Long Term Debt", level=1).reindex(names)
        a, d, ltd = col(assets, label), col(debts, label), col(debt, label)
        frame["Strong Financial Condition"] = ((a >= current_ratio * d) & (a - d >= ltd)).astype(float).where(a.notna() & d.notna() & ltd.notna())
    return frame


def universe(data, year: int) -> tuple[list, list]:
    formed = pd.Period(f"{year}-09", "M")
    label = pd.Period(str(year - 1), "Y")
    returns, sector = data["returns"], data["sector"]
    names = [t for t in data["members"][str(formed)] if t in returns.columns and pd.notna(returns.at[formed, t])]
    assets = data["bs"].xs("Total Current Assets", level=1)
    tested = set(data["graham"].index.get_level_values(0))
    eligible = [t for t in names if t in tested and isinstance(sector.get(t), str) and sector.get(t) not in EXCLUDED
                and label in assets.columns and assets[label].get(t, np.nan) > 0]
    return names, eligible


def backtest(data, fiscal_year_price=False, current_ratio=2.0):
    returns = data["returns"]
    groups, counts, shares, turnover, previous = {}, {}, {}, [], set()
    for year in range(START, LAST + 1):
        formed = pd.Period(f"{year}-09", "M")
        hold = returns.loc[formed + 1:formed + 12]
        names, eligible = universe(data, year)
        frame = criteria_at(data, year, eligible, current_ratio)
        if fiscal_year_price:
            label = pd.Period(str(year - 1), "Y")
            for k in PRICE:
                frame[k] = data["graham"].xs(k, level=1).reindex(eligible)[label]
        met = frame.fillna(0).sum(axis=1)
        sets = {
            "All seven": met[met == 7].index, "At least six": met[met >= 6].index, "At least five": met[met >= 5].index,
            "Two or fewer": met[met <= 2].index,
            "Five quality tests": met.index[frame[QUALITY].fillna(0).sum(axis=1) == 5],
            "Four quality tests": met.index[frame[[k for k in QUALITY if k != "Strong Financial Condition"]].fillna(0).sum(axis=1) == 4],
            "Two price tests": met.index[frame[PRICE].fillna(0).sum(axis=1) == 2],
            "Average member": met.index, "Every member": pd.Index(names),
        }
        weights = data["mcap"].reindex(eligible).get(pd.Period(str(year - 1), "Y"), pd.Series(np.nan, index=eligible)).clip(lower=0)
        for k, v in sets.items():
            groups.setdefault(k, []).append(hold[list(v)].mean(axis=1) if len(v) else pd.Series(np.nan, index=hold.index))
        for k in ("At least five", "Average member"):
            v = list(sets[k])
            w = weights.reindex(v).fillna(0)
            groups.setdefault(f"{k} by value", []).append((hold[v] * w).sum(axis=1) / (hold[v].notna() * w).sum(axis=1))
        top = set(sets["At least five"])
        if previous and top:
            turnover.append(len(top - previous) / len(top))
        previous = top
        counts[year] = {"All seven": len(sets["All seven"]), "At least six": len(sets["At least six"]),
                        "At least five": len(sets["At least five"]), "Tested": len(eligible),
                        "Five quality tests": len(sets["Five quality tests"]), "Two price tests": len(sets["Two price tests"]),
                        "names seven": sorted(sets["All seven"]), "names five": sorted(sets["At least five"])}
        shares[year] = {k: float(frame[k].fillna(0).mean()) for k in CRITERIA}
        shares[year]["unknown"] = int(((frame != 0).all(axis=1) & frame.isna().any(axis=1)).sum())
        shares[year] |= {f"drop {k}": int((frame.drop(columns=k).fillna(0).sum(axis=1) == 6).sum()) for k in CRITERIA}
        shares[year]["sector five"] = data["sector"].reindex(list(sets["At least five"])).value_counts().to_dict()
    return {"groups": pd.DataFrame({k: pd.concat(v) for k, v in groups.items()}), "counts": counts, "shares": shares,
            "turnover": float(np.mean(turnover)) if turnover else 0.0}


def dow_check(data, year=2025):
    """Graham's like-for-like test: the Dow Jones Industrial Average members, all seven criteria, end of September."""
    path = GD_CACHE / "dow.json"
    if not path.exists():
        return None
    dow = json.loads(path.read_text())
    frame = criteria_at(data, year, dow)
    met = frame.fillna(0).sum(axis=1)
    return {"members": len(dow), "tested": int(frame.notna().any(axis=1).sum()), "all seven": sorted(met[met == 7].index),
            "at least five": sorted(met[met >= 5].index), "met": met.astype(int).to_dict()}


def main() -> None:
    data = load()
    test = backtest(data)
    g = test["groups"]
    a, b = WHOLE
    out, facts = {}, {}

    # 1. how many members met all seven, at least six and at least five criteria every September
    counts = pd.DataFrame({y: {k: v[k] for k in ("All seven", "At least six", "At least five")} for y, v in test["counts"].items()}).T
    tested = {y: v["Tested"] for y, v in test["counts"].items()}
    out["gdi-count"] = {
        **chart("line", "S&P 500 members that met Graham's criteria for the defensive investor", counts, fmt="number", digits=0),
        "subtitle": "number of members outside financials, real estate and utilities, at the end of every September, 2010 to 2025",
        "source": SOURCE,
        "note": [
            "Every September the members of the S&P 500 outside financials, real estate and utilities are tested on the "
            "seven criteria of the fiscal year before: sales of at least $800 million (Graham's $100 million of 1971 in "
            "2025 prices), current assets of at least twice the current liabilities and long-term debt below the working "
            "capital, a profit in each of the last 10 years, a dividend in each of the last 20, earnings per share at least "
            "a third higher than 10 years before (three-year averages), and a price of at most 15 times the average "
            "earnings of the last three years and at most 22.5 times those earnings times the book value.",
            f"The two price tests use the share price at the end of September. Between {min(tested.values())} and "
            f"{max(tested.values())} members were tested each year. A criterion that the statements don't reach back far "
            "enough to test counts as not met; at most three companies a year had no failed test and one or more that "
            "couldn't be tested.",
        ],
    }
    facts["counts"] = {y: {k: v for k, v in c.items()} for y, c in test["counts"].items()}

    # 2. the share of members that passed each criterion, in 2010 and 2025
    shares = {y: pd.DataFrame({"Share that passed": {LABELS[k]: test["shares"][y][k] for k in CRITERIA}}) for y in (LAST, START)}
    out["gdi-criteria"] = {
        "type": "tabs",
        "title": "Share of S&P 500 members that passed each of Graham's criteria",
        "subtitle": "members outside financials, real estate and utilities, September 2025 and September 2010",
        "source": SOURCE,
        "note": [
            "Each criterion is tested on the fiscal year before the September of the sort, the two price tests at the "
            "share price at the end of September. A strong balance sheet: current assets of at least twice the current "
            "liabilities and long-term debt no larger than the working capital. The P/E is the price over the average diluted "
            "earnings per share of the last three fiscal years, the P/B the price over the book value per share.",
            "The share counts the members that passed out of those tested; a criterion that can't be tested for lack of "
            "history counts as not passed.",
        ],
        "tabs": [{**chart("hbar", f"Share that passed, September {y}", frame), "label": f"September {y}",
                  "subtitle": f"members outside financials, real estate and utilities, September {y}"} for y, frame in shares.items()],
    }
    facts["shares"] = {y: {k: (round(v * 100) if isinstance(v, float) else v) for k, v in s.items()} for y, s in test["shares"].items()}

    # 3. value of $1 in the members that met at least five criteria against the average member, and the falls
    frame = g[["At least five", "Average member"]].loc[a:b].rename(columns={"At least five": "Met five or more", "Average member": "Average member"})
    wealth = (1 + frame.fillna(0)).cumprod()
    wealth = pd.concat([pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns), wealth])
    wealth.index = [str(m) for m in wealth.index]
    falls = pd.DataFrame({name: {c: float((1 + frame[c].loc[x:y].fillna(0)).prod() - 1) for c in frame} for name, (x, y) in FALLS.items()}).T
    vol = {c: float(frame[c].std() * np.sqrt(12)) for c in frame}
    out["gdi-growth"] = {
        "type": "tabs",
        "title": "S&P 500 members that met at least five of Graham's criteria",
        "subtitle": "equally weighted, sorted every September, October 2010 to December 2025",
        "source": SOURCE,
        "note": [
            "Every September the members that met at least five of the seven criteria are held for twelve months with "
            "every company at the same weight. The average member tested is every member outside financials, real "
            "estate and utilities with the statements and a price. Returns include dividends and are before costs.",
            f"The group held between {min(v['At least five'] for v in test['counts'].values())} and "
            f"{max(v['At least five'] for v in test['counts'].values())} companies. Month by month, its return minus the "
            f"average member has a t-value of {t_value((g['At least five'] - g['Average member']).loc[a:b]):.1f}.",
        ],
        "tabs": [
            {**chart("line", "Value of $1", wealth, fmt="usd", digits=3), "label": "Value of $1",
             "subtitle": "value of $1 invested at the end of September 2010, equally weighted",
             "markers": [{"x": "2020-03", "label": "Pandemic crash"}, {"x": "2022-09", "label": "Rate rises"}]},
            {**chart("bar", "Return in the two largest falls", falls), "cards": False, "label": "In the falls",
             "subtitle": "total return, equally weighted, January to March 2020 and January to September 2022"},
        ],
    }
    facts["per year five / average / every member"] = [round(per_year(g[k].loc[a:b]) * 100, 1) for k in ("At least five", "Average member", "Every member")]
    facts["value of $1"] = [round(float(wealth.iloc[-1, i]), 2) for i in range(2)]
    facts["falls"] = (falls * 100).round(0).to_dict()
    facts["volatility"] = {k: round(v * 100, 1) for k, v in vol.items()}
    facts["t five - average"] = round(t_value((g["At least five"] - g["Average member"]).loc[a:b]), 1)
    beta = sm.OLS(frame.iloc[:, 0].fillna(0), sm.add_constant(frame.iloc[:, 1])).fit().params.iloc[1]
    facts["beta five on average"] = round(float(beta), 2)

    # 4. the quality tests against the price tests, and the checks
    names = {"Mkt-RF": "Market", "SMB": "Small companies", "HML": "Value", "RMW": "Profitability", "CMA": "Low investment", "MOM": "Momentum"}
    X = sm.add_constant(data["factors"].loc[a:b, list(names)])
    regressions = {}
    for k in ("At least five", "Five quality tests", "Two price tests"):
        y = (g[k] - g["Average member"]).loc[a:b].loc[X.index]
        m = sm.OLS(y, X, missing="drop").fit()
        regressions[k] = {"alpha": [round(float(m.params["const"]) * 1200, 1), round(float(m.tvalues["const"]), 1)], **{names[c]: round(float(m.params[c]), 2) for c in names}}
    facts["factors"] = regressions
    hml = per_year(data["factors"].loc[a:b, "HML"])
    facts["HML per year"] = round(hml * 100, 1)

    fy = backtest(data, fiscal_year_price=True)["groups"]
    loose = backtest(data, current_ratio=1.5)["groups"]
    lead = lambda t, avg, x=a, y=b: per_year(t.loc[x:y]) - per_year(avg.loc[x:y])
    costs = 2 * 0.005 * test["turnover"]
    split = {
        "Met at least five": lead(g["At least five"], g["Average member"]),
        "Passed the five quality tests": lead(g["Five quality tests"], g["Average member"]),
        "Passed the five quality tests without the balance sheet test": lead(g["Four quality tests"], g["Average member"]),
        "Passed the two price tests": lead(g["Two price tests"], g["Average member"]),
    }
    facts["four quality tests"] = round(lead(g["Four quality tests"], g["Average member"]) * 100, 1)
    facts["t four quality"] = round(t_value((g["Four quality tests"] - g["Average member"]).loc[a:b]), 1)
    facts["unknown per year"] = {y: v["unknown"] for y, v in test["shares"].items()}
    facts["standing alone"] = {k: sum(v[f"drop {k}"] - test["counts"][y]["All seven"] for y, v in test["shares"].items()) for k in CRITERIA}
    checks = {
        "As tested": lead(g["At least five"], g["Average member"]),
        "First half, 2010 to 2018": lead(g["At least five"], g["Average member"], *HALVES[0]),
        "Second half, 2018 to 2025": lead(g["At least five"], g["Average member"], *HALVES[1]),
        "Met at least six": lead(g["At least six"], g["Average member"]),
        "Price tests at the fiscal year end": lead(fy["At least five"], fy["Average member"]),
        "Current ratio of 1.5 instead of 2": lead(loose["At least five"], loose["Average member"]),
        "Weighted by market value": lead(g["At least five by value"], g["Average member by value"]),
        "After 0.5% costs per trade": lead(g["At least five"], g["Average member"]) - costs,
    }
    out["gdi-checks"] = {
        "type": "tabs",
        "title": "Graham's quality tests, his price tests and the checks of the test",
        "subtitle": "return per year minus the average member tested, equally weighted, October 2010 to December 2025 unless stated",
        "source": SOURCE,
        "note": [
            "Quality tests: size, financial condition, a profit in each of 10 years, a dividend in each of 20 and earnings "
            "growth. Price tests: at most 15 times the average earnings of three years, and that multiple times the price "
            "to book at most 22.5, at the share price at the end of September. Each group is every member that passed all "
            "of those tests; without the balance sheet test, the four other quality tests.",
            "The halves split the test at the end of September 2018. Met at least six: the members that met six or seven. "
            "Price tests at the fiscal year end: the two price tests at the share price at the end of the fiscal year, as "
            "the Toolkit calculates them, instead of September. Current ratio of 1.5: the financial condition test with "
            f"current assets of 1.5 times the current liabilities. After costs: 0.5% for every sale and purchase of the "
            f"companies replaced each year, about {test['turnover'] * 100:.0f}% of the group. Weighted by market value: "
            "the group and the average member both weighted by market value.",
        ],
        "tabs": [
            {**chart("hbar", "Quality tests against price tests", pd.DataFrame({"Minus the average member": split})), "label": "Quality and price",
             "subtitle": "return per year minus the average member tested, equally weighted, October 2010 to December 2025"},
            {**chart("hbar", "Checks of the test", pd.DataFrame({"Met at least five minus the average member": checks})), "label": "Checks",
             "subtitle": "return per year minus the average member tested, October 2010 to December 2025 unless stated"},
        ],
    }
    facts["split"] = {k: round(v * 100, 1) for k, v in split.items()}
    facts["per year quality / price"] = [round(per_year(g[k].loc[a:b]) * 100, 1) for k in ("Five quality tests", "Two price tests")]
    facts["checks"] = {k: round(v * 100, 1) for k, v in checks.items()}
    facts["turnover"] = round(test["turnover"] * 100)
    facts["t quality / price"] = [round(t_value((g[k] - g["Average member"]).loc[a:b]), 1) for k in ("Five quality tests", "Two price tests")]
    facts["loose counts"] = {y: v["At least five"] for y, v in backtest(data, current_ratio=1.5)["counts"].items()}
    facts["dow"] = dow_check(data)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    order = ["gdi-count", "gdi-criteria", "gdi-growth", "gdi-checks"]
    OUTPUT.write_text(json.dumps({"charts": {k: out[k] for k in order}}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
