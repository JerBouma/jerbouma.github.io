"""The charts of /articles/options-expiration-week.

Writes assets/data/article-charts/options-expiration-week.json and nothing else. Daily index prices come through
the Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start
much later; Kenneth French's daily factors come through the Finance Toolkit as well (needs the FMP key in
FINANCIAL_MODELING_PREP_API_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/options-expiration-week.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "options-expiration-week"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

LAST_WEEK = "2025-12-26"  # the last full week that ends on a Friday in 2025
SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (weekly closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_CRASH = "S&P Dow Jones Indices, S&P 500 (weekly closing prices) via Yahoo Finance; Kenneth French Data Library, Fama/French research factors; data to 31 December 2025"
SOURCE_SP100 = "S&P Dow Jones Indices, S&P 100 and S&P 500 (weekly closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei) via Yahoo Finance, daily closing prices, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
MARKETS = {
    "^GSPTSE": ("S&P/TSX", 3),
    "^FTSE": ("FTSE 100", 3),
    "^GDAXI": ("DAX", 3),
    "^FCHI": ("CAC 40", 3),
    "^AEX": ("AEX", 3),
    "^SSMI": ("SMI", 3),
    "^IBEX": ("IBEX 35", 3),
    "^N225": ("Nikkei 225", 2),
}
CRASH_WEEKS = ["2001-09-21", "2008-10-10", "2020-03-20"]
COST = 0.001  # assumed cost of one round trip, in at the Friday close before the expiry week, out at the expiry close


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def welch_t(a, b) -> float:
    a, b = pd.Series(a).dropna(), pd.Series(b).dropna()
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def to_dates(series: pd.Series) -> pd.Series:
    series = series.dropna()
    if isinstance(series.index, pd.PeriodIndex):
        series.index = series.index.to_timestamp()
    return series


def weekly(close: pd.Series, friday: int = 3, drop_repeats: bool = False) -> pd.DataFrame:
    """Friday-to-Friday returns, each week labelled by where its Friday falls in the month.

    The expiry week is the week whose Friday is the month's third (second for the Nikkei 225), so it runs from the
    close of the Friday before to the close of the expiry Friday, or of the Thursday when that Friday was a holiday.
    """
    close = to_dates(close)
    if drop_repeats:  # days the market was closed and Yahoo Finance repeats the last price
        close = close[close.diff() != 0]
    returns = close.resample("W-FRI").last().dropna().pct_change().dropna().loc[:LAST_WEEK]
    day = returns.index.day
    first = 7 * (friday - 1) + 1
    frame = pd.DataFrame({"r": returns})
    frame["week"] = np.select([day <= 7, day <= 14, day <= 21, day <= 28], [1, 2, 3, 4], 5)
    frame["expiry"] = (day >= first) & (day <= first + 6)
    frame["after"] = (day >= first + 7) & (day <= first + 13)
    return frame


def label(returns: pd.Series, friday: int = 3) -> pd.DataFrame:
    """Weekly returns labelled by where their Friday falls in the month (see weekly)."""
    returns = returns.dropna().loc[:LAST_WEEK]
    day = returns.index.day
    first = 7 * (friday - 1) + 1
    frame = pd.DataFrame({"r": returns})
    frame["week"] = np.select([day <= 7, day <= 14, day <= 21, day <= 28], [1, 2, 3, 4], 5)
    frame["expiry"] = (day >= first) & (day <= first + 6)
    frame["after"] = (day >= first + 7) & (day <= first + 13)
    return frame


def split(frame: pd.DataFrame, start: str, end: str) -> dict:
    x = frame.loc[start:end]
    e, a, o = x[x["expiry"]]["r"], x[x["after"]]["r"], x[~x["expiry"]]["r"]
    rest = x[~x["expiry"] & ~x["after"]]["r"]
    return {
        "expiry": e.mean(), "after": a.mean(), "other": o.mean(), "rest": rest.mean(), "n": len(e),
        "t": welch_t(e, o), "t after": welch_t(a, rest), "up expiry": (e > 0).mean(), "up other": (o > 0).mean(),
    }


def change_t(frame: pd.DataFrame, start: str, end: str, at: str) -> float:
    """t-value of the change in the expiry-week gap at a split date (interaction in a regression, robust errors)."""
    x = frame.loc[start:end].copy()
    x["late"] = (x.index >= at).astype(float)
    x["e"] = x["expiry"].astype(float)
    x["both"] = x["e"] * x["late"]
    fit = sm.OLS(x["r"], sm.add_constant(x[["e", "late", "both"]])).fit(cov_type="HC1")
    return float(fit.tvalues["both"])


def charts():
    out, stats = {}, {}

    # --- the S&P 500 and the S&P 100 ---
    # the Toolkit's weekly returns (Monday to Sunday periods, so the week's last close is Friday's, or Thursday's
    # on a Friday holiday, and Saturday sessions before 1953 count with their own week), labelled by the Friday
    toolkit = Toolkit(["^GSPC", "^OEX"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)
    returns = toolkit.get_historical_data(period="weekly")["Return"]
    returns.index = returns.index.to_timestamp(how="end").normalize() - pd.Timedelta(days=2)
    sp = label(returns["^GSPC"].loc["1928-01-07":])
    oex = label(returns["^OEX"].loc["1982-08-14":])

    for name, (a, b) in {"1990-2025": ("1990", "2025"), "1928-1972": ("1928", "1972"), "1948-1972": ("1948", "1972"),
                         "1983-1995": ("1983", "1995"), "1983-2008": ("1983", "2008"), "2009-2019": ("2009", "2019"), "2020-2025": ("2020", "2025"), "1996-2008": ("1996", "2008"), "2009-2025": ("2009", "2025")}.items():
        stats[f"S&P 500 {name}"] = split(sp, a, b)
        if a >= "1983":
            stats[f"S&P 100 {name}"] = split(oex, a, b)
    for at in ["2009", "2010", "2013"]:
        stats[f"change at {at} S&P 500"] = change_t(sp, "1983", "2025", at)
        stats[f"change at {at} S&P 100"] = change_t(oex, "1983", "2025", at)
    for name, frame in [("S&P 500", sp), ("S&P 100", oex)]:
        stats[f"change at 2009 {name} without crash weeks"] = change_t(frame.drop(pd.DatetimeIndex(CRASH_WEEKS)), "1983", "2025", "2009")
    modern = sp.loc["1990":"2025"]
    quarterly = modern[modern["expiry"] & modern.index.month.isin([3, 6, 9, 12])]["r"]
    monthly = modern[modern["expiry"] & ~modern.index.month.isin([3, 6, 9, 12])]["r"]
    stats["quarterly vs monthly expiry"] = (quarterly.mean(), monthly.mean())

    # weeks of the month
    by_week = modern.groupby("week")["r"].mean()
    s = stats["S&P 500 1990-2025"]
    out["oxw-weeks"] = {
        "type": "bar", "title": "S&P 500 average weekly return by week of the month",
        "subtitle": "Average Friday-to-Friday price return, by the day of the month on which the week ends, in %, 1990 to 2025",
        "x": ["Ends 1st to 7th", "Ends 8th to 14th", "Ends 15th to 21st (expiry week)", "Ends 22nd to 28th (week after)", "Ends 29th to 31st"],
        "format": "percent",
        "series": [{"name": "Average weekly return", "data": values(by_week.reindex([1, 2, 3, 4, 5]))}],
        "source": SOURCE_SP,
        "note": [
            "The week of a month's third Friday is the expiry week of US stock and index options; it runs from the close of the Friday before to the close of the third Friday. Weeks are labelled by the day of the month of their Friday, so the first and the last group hold the turn of the month.",
            f"Expiry weeks gained {s['expiry']:.2%} on average against {s['other']:.2%} in all other weeks ({s['n']} expiry weeks, t-value {s['t']:.1f}). The week after expiry gained {s['after']:.2%} against {s['rest']:.2%} in the remaining weeks (t-value {s['t after']:.1f}). Both gaps could simply be chance.",
        ],
    }

    # study years against the years before and after
    periods = ["1983-1995", "1996-2008", "2009-2025"]
    labels = ["1983 to 1995", "1996 to 2008 (study years)", "2009 to 2025"]

    def period_tab(index: str, label: str) -> dict:
        rows = [stats[f"{index} {p}"] for p in periods]
        return {
            "label": label, "type": "bar", "title": f"{index} average weekly return in and around expiry weeks",
            "subtitle": "Average Friday-to-Friday price return in the expiry week, the week after it and all other weeks, in %, by period, 1983 to 2025",
            "x": labels, "format": "percent",
            "series": [
                {"name": "Expiry week", "data": values([r["expiry"] for r in rows])},
                {"name": "Week after expiry", "data": values([r["after"] for r in rows])},
                {"name": "Other weeks", "data": values([r["other"] for r in rows])},
            ],
        }

    o1, o2, o0 = stats["S&P 100 1983-2008"], stats["S&P 100 2009-2025"], stats["S&P 500 1983-2008"]
    out["oxw-periods"] = {
        "type": "tabs", "title": "Expiry weeks in the study's years and after",
        "tabs": [period_tab("S&P 100", "S&P 100"), period_tab("S&P 500", "S&P 500")],
        "source": SOURCE_SP100,
        "note": [
            "Stivers and Sun's first working paper (2010) studied large US stocks with active options from 1996 to 2008; the published version appeared in 2013. The S&P 100 holds the largest US companies, whose options trade most. Index options started in 1983.",
            f"S&P 100 from 1983 to 2008: expiry weeks {o1['expiry']:.2%} against {o1['other']:.2%} in other weeks (t-value {o1['t']:.1f}), the week after {o1['after']:.2%} against {o1['rest']:.2%} in the remaining weeks (t-value {o1['t after']:.1f}). From 2009 to 2025: {o2['expiry']:.2%} against {o2['other']:.2%} (t-value {o2['t']:.1f}). For the S&P 500 from 1983 to 2008: {o0['expiry']:.2%} against {o0['other']:.2%} (t-value {o0['t']:.1f}).",
            f"S&P 100 from 1996 to 2008 alone: t-value {stats['S&P 100 1996-2008']['t']:.1f}. From 2009 to 2019 expiry weeks gained {stats['S&P 100 2009-2019']['expiry']:.2%} against {stats['S&P 100 2009-2019']['other']:.2%}, and from 2020 to 2025 {stats['S&P 100 2020-2025']['expiry']:.2%} against {stats['S&P 100 2020-2025']['other']:.2%}.",
            f"The change in the S&P 100's expiry-week gap after 2008 has a t-value of {stats['change at 2009 S&P 100']:.1f} (S&P 500 {stats['change at 2009 S&P 500']:.1f}), from a regression of weekly returns on 1983 to 2025 with robust standard errors, and {stats['change at 2009 S&P 100 without crash weeks']:.1f} without the crash weeks of September 2001, October 2008 and March 2020 (S&P 500 {stats['change at 2009 S&P 500 without crash weeks']:.1f}). With the split at 2010, the year of the first working paper, it is {stats['change at 2010 S&P 100']:.1f}, and at 2013, the year of publication, {stats['change at 2013 S&P 100']:.1f}.",
        ],
    }

    # the gap over time, from before listed options
    years = range(1932, 2026)
    gap = []
    for y in years:
        x = sp.loc[str(y - 4):str(y)]
        gap.append(x[x["expiry"]]["r"].mean() - x[~x["expiry"]]["r"].mean())
    p1, p2 = stats["S&P 500 1928-1972"], stats["S&P 500 1948-1972"]
    out["oxw-gap"] = {
        "type": "line", "title": "S&P 500 return in expiry weeks minus other weeks",
        "subtitle": "Average weekly price return in the week of the month's third Friday minus the average of all other weeks, over the five years to each year, in percentage points, 1932 to 2025",
        "x": [str(y) for y in years], "format": "percent",
        "series": [{"name": "Gap over five years", "data": values(gap)}],
        "markers": [{"x": "1973", "label": "Listed stock options"}, {"x": "1983", "label": "Index options"}, {"x": "2010", "label": "Study"}],
        "source": SOURCE_SP,
        "note": [
            "Before the Chicago Board Options Exchange opened in April 1973 there were no listed options, so the third-Friday week was an ordinary week of the month. Index options followed in 1983.",
            f"Before listed options the third-Friday week gained {p2['expiry']:.2%} against {p2['other']:.2%} in other weeks from 1948 to 1972 (t-value {p2['t']:.1f}), and the week after it {p2['after']:.2%} against {p2['rest']:.2%} in the remaining weeks (t-value {p2['t after']:.1f}); over 1928 to 1972, with the crash years of the early 1930s, it was {p1['expiry']:.2%} against {p1['other']:.2%} (t-value {p1['t']:.1f}). Until 1952 the exchange also traded on Saturdays, which count with the week they close.",
        ],
    }

    # --- other markets ---
    mk = Toolkit(list(MARKETS), start_date="1999-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    mclose = mk.get_historical_data(period="daily")["Close"]
    rows, pooled = {"S&P 500": split(sp, "2000", "2025")}, []
    for ticker, (name, friday) in MARKETS.items():
        frame = weekly(mclose[ticker], friday, drop_repeats=True).loc["2000":"2025"]
        rows[name] = split(frame, "2000", "2025")
        frame = frame.assign(market=name, date=frame.index)
        pooled.append(frame)
        if ticker == "^N225":
            stats["Nikkei 225 1996-2008 (from 2000)"] = split(frame, "2000", "2008")
    pooled = pd.concat(pooled)
    dummies = pd.get_dummies(pooled["market"], drop_first=True, dtype=float)
    dummies["expiry"] = pooled["expiry"].astype(float)
    fit = sm.OLS(pooled["r"].to_numpy(), sm.add_constant(dummies).to_numpy()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(pooled["date"])[0]})
    stats["pooled gap"], stats["pooled t"] = float(fit.params[-1]), float(fit.tvalues[-1])
    stats["pooled expiry"], stats["pooled other"] = pooled[pooled["expiry"]]["r"].mean(), pooled[~pooled["expiry"]]["r"].mean()
    stats["markets"] = rows
    names = list(rows)
    out["oxw-markets"] = {
        "type": "bar", "title": "Average weekly return in expiry weeks and other weeks in nine stock markets",
        "subtitle": "Average Friday-to-Friday price return in the local currency, in %, 2000 to 2025",
        "x": names, "format": "percent",
        "series": [
            {"name": "Expiry week", "data": values([rows[n]["expiry"] for n in names])},
            {"name": "Other weeks", "data": values([rows[n]["other"] for n in names])},
        ],
        "source": SOURCE_MARKETS,
        "note": [
            "The expiry week ends on the third Friday of the month, when index options and futures expire in the US, Canada and Europe, and on the second Friday for the Nikkei 225. Days on which Yahoo Finance repeats the last price because a market was closed are left out. The DAX includes reinvested dividends, the others are price indices.",
            f"All eight markets outside the US together: {stats['pooled expiry']:.2%} in expiry weeks against {stats['pooled other']:.2%} in other weeks, a gap that could simply be chance (t-value {stats['pooled t']:.1f}, standard errors clustered by week). t-values per market: " + ", ".join(f"{n} {r['t']:.1f}" for n, r in rows.items()) + ".",
        ],
    }

    # --- three crash weeks ---
    crash = pd.DatetimeIndex(CRASH_WEEKS)
    calm = modern.drop(crash)
    med_e, med_o = modern[modern["expiry"]]["r"].median(), modern[~modern["expiry"]]["r"].median()
    stats["without crash weeks"] = split(calm, "1990", "2025")
    stats["median"] = (med_e, med_o)
    stats["crash weeks"] = {str(d.date()): (float(modern.loc[d, "r"]), bool(modern.loc[d, "expiry"])) for d in crash}
    ftk = Toolkit(["^GSPC"], api_key=os.environ.get("FINANCIAL_MODELING_PREP_API_KEY"), start_date="1989-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)
    factors = ftk.performance.get_factor_returns(["Mkt-RF", "SMB", "RF"])
    factors.index = factors.index.to_timestamp() if isinstance(factors.index, pd.PeriodIndex) else factors.index
    factors = factors.loc["1990-01-01":"2025-12-31"]
    smb = label((1 + factors["SMB"]).resample("W-FRI").prod() - 1)
    stats["SMB 1990-2025"] = split(smb, "1990", "2025")
    c, z = stats["without crash weeks"], stats["SMB 1990-2025"]
    out["oxw-crash"] = {
        "type": "bar", "title": "S&P 500 weekly return in expiry weeks and other weeks, with and without three crash weeks",
        "subtitle": "Average and median Friday-to-Friday price return, in %, 1990 to 2025",
        "x": ["Average, all weeks", "Average without three crash weeks", "Median week"], "format": "percent",
        "series": [
            {"name": "Expiry week", "data": values([s["expiry"], c["expiry"], med_e])},
            {"name": "Other weeks", "data": values([s["other"], c["other"], med_o])},
        ],
        "source": SOURCE_CRASH,
        "note": [
            "The three crash weeks are the week the New York Stock Exchange reopened after the attacks of 11 September 2001 (ending 21 September, an expiry week), the week ending 10 October 2008 after the collapse of Lehman Brothers (another week) and the week ending 20 March 2020 as the pandemic spread (an expiry week).",
            f"Without them expiry weeks gained {c['expiry']:.2%} against {c['other']:.2%} (t-value {c['t']:.1f}). The median is the middle week of each group, which a single crash can't move.",
            f"Small against large US stocks (Fama and French's SMB factor): {z['expiry']:+.2%} in the average expiry week and {z['other']:+.2%} in other weeks (t-value {z['t']:.1f}), so large stocks did a little better in expiry weeks, by a margin that could be chance.",
        ],
    }

    # --- a rule that holds the market only in expiry weeks ---
    market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]
    friday = market.index + pd.to_timedelta((4 - market.index.dayofweek) % 7, unit="D")
    on = np.asarray((friday.day >= 15) & (friday.day <= 21))
    first_day = on & ~np.r_[False, on[:-1]]
    strategies = pd.DataFrame({
        "Market": market,
        "Expiry weeks only": np.where(on, market, bills),
        "Expiry weeks after costs": np.where(first_day, market - COST, np.where(on, market, bills)),
        "Treasury bills": bills,
    }, index=market.index)
    n_years = 36
    per_year = (1 + strategies).prod() ** (1 / n_years) - 1
    excess = strategies.sub(bills, axis=0)
    sharpe = excess.mean() / excess.std() * np.sqrt(252)
    stats["rule per year"] = per_year.to_dict()
    stats["rule sharpe"] = sharpe.to_dict()
    stats["rule share of days"] = float(on.mean())
    growth = (1 + strategies).groupby(strategies.index.year).prod().cumprod()
    out["oxw-rule"] = {
        "type": "line", "log": True, "min": 0.5, "title": "Growth of 1 dollar in the US stock market, in expiry weeks only and in Treasury bills",
        "subtitle": "Value at the end of each year of 1 dollar invested at the start of 1990, with dividends, log scale, 1990 to 2025",
        "x": [str(y) for y in growth.index], "format": "number",
        "series": [{"name": k, "data": values(growth[k], 3)} for k in strategies.columns],
        "source": SOURCE_FRENCH,
        "note": [
            "The market is Kenneth French's value-weighted return of all US shares with dividends, the bills are one-month Treasury bills. The rule holds the market from the close of the Friday before each expiry week to the close of the expiry Friday, about a quarter of all trading days, and bills on the other days.",
            f"Yearly returns: market {per_year['Market']:.1%}, the rule {per_year['Expiry weeks only']:.1%} before and {per_year['Expiry weeks after costs']:.1%} after an assumed 0.1% per round trip, bills {per_year['Treasury bills']:.1%}. Return over bills per unit of volatility (Sharpe ratio): market {sharpe['Market']:.2f}, the rule {sharpe['Expiry weeks only']:.2f} before and {sharpe['Expiry weeks after costs']:.2f} after costs.",
        ],
    }
    return out, stats


if __name__ == "__main__":
    data, stats = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for k, v in stats.items():
        if isinstance(v, dict):
            print(k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})
        else:
            print(k, v)
    print("written", OUTPUT)
