"""The charts of /articles/monday-effect.

Writes assets/data/article-charts/monday-effect.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, which has the long daily histories (FMP key from the environment, never
written); Kenneth French's daily factors come through the Finance Toolkit without a key.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/monday-effect.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "monday-effect"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE) via Yahoo Finance, daily closing prices, data to 31 December 2025"
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
MARKETS = {
    "^GSPC": "S&P 500",
    "^GSPTSE": "S&P/TSX",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^AEX": "AEX",
    "^SSMI": "SMI",
    "^IBEX": "IBEX 35",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^KS11": "KOSPI",
    "^BSESN": "Sensex",
}
# French's article in the Journal of Financial Economics (March 1980) used 1953 to 1977; Saturday trading ended in 1952
BEFORE = ("1953", "1979")
AFTER = ("1980", "2025")
MARKETS_WINDOW = ("2000", "2025")
BLACK_MONDAY = pd.Timestamp("1987-10-19")
COST = 0.0005  # per trade, one way


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def welch_t(a: pd.Series, b: pd.Series) -> float:
    """The t-value of the difference between two averages."""
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def daily_returns(close: pd.Series) -> pd.Series:
    """Daily close-to-close returns, without the stale rows some indices carry on holidays."""
    close = close.dropna().astype(float)
    close = close[close.diff() != 0]
    return close.pct_change().dropna()


def cagr_without(returns: pd.Series, period: tuple) -> float:
    """The compound return per year over a period without 19 October 1987."""
    part = returns.loc[period[0]:period[1]]
    years = (part.index[-1] - part.index[0]).days / 365.25
    return (1 + part.drop(BLACK_MONDAY)).prod() ** (1 / years) - 1


def monday_split(returns: pd.Series) -> dict:
    monday = returns[returns.index.dayofweek == 0]
    other = returns[returns.index.dayofweek.isin([1, 2, 3, 4])]
    return {
        "monday": monday.mean(), "other": other.mean(), "t": welch_t(monday, other),
        "monday_up": (monday > 0).mean(), "other_up": (other > 0).mean(),
        "monday_median": monday.median(), "other_median": other.median(), "mondays": len(monday),
    }


def charts() -> dict:
    out = {}
    numbers = {}

    # --- the data ---
    toolkit = Toolkit(list(MARKETS), api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance")
    close = toolkit.get_historical_data(period="daily")["Close"][list(MARKETS)]
    close.index = close.index.to_timestamp()

    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float).loc[:"2025-12-31"]
    factors.index = factors.index.to_timestamp()
    market = factors["Mkt-RF"] + factors["RF"]
    bills = factors["RF"]

    # --- the S&P 500 per weekday, before and after French (1980), with the Toolkit's calendar effects ---
    sp = daily_returns(close["^GSPC"]).loc["1953":"2025"]
    tabs = []
    numbers["sp"] = {}
    for start, end in [BEFORE, AFTER]:
        period = Toolkit(["^GSPC"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date=f"{start}-01-01", end_date=f"{end}-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
        effects = period.technicals.get_calendar_effects(effect="day_of_week")
        effects.columns = effects.columns.get_level_values(0)
        by_day = effects.loc[DAYS, "Average Return"]
        part = sp.loc[start:end]
        numbers["sp"][f"{start} to {end}"] = monday_split(part) | {
            "by_day": by_day.round(5).tolist(),
            "monday_t_newey_west": effects.loc["Monday", "Test Statistic"],
            "equal_means_f": effects.loc["Equal Means", "Test Statistic"], "equal_means_p": effects.loc["Equal Means", "p-Value"],
        }
        tabs.append(tab(f"{start} to {end}", chart("bar", "Average return per weekday", DAYS, [{"name": "S&P 500", "data": values(by_day, 5)}])))
    full = numbers["sp"]
    before, after = full[f"{BEFORE[0]} to {BEFORE[1]}"], full[f"{AFTER[0]} to {AFTER[1]}"]
    sp_after = sp.loc[AFTER[0]:AFTER[1]]
    mondays_after = sp_after[sp_after.index.dayofweek == 0]
    t_without_crash = welch_t(mondays_after.drop(BLACK_MONDAY), sp_after[sp_after.index.dayofweek.isin([1, 2, 3, 4])])
    out["mon-weekdays"] = {
        "type": "tabs",
        "title": "The S&P 500 per day of the week",
        "subtitle": "Average daily price return of the S&P 500 per day of the week, from the previous trading day's close, 1953 to 1979 and 1980 to 2025",
        "note": [
            f"From 1953 to 1979 the {before['mondays']:,} Mondays averaged {before['monday']:.2%} and the other four days {before['other']:.2%}. The test that all five weekdays share one average gives an F-statistic of {before['equal_means_f']:.1f}. From 1980 to 2025 the {after['mondays']:,} Mondays averaged {after['monday']:.2%} and the other days {after['other']:.2%}, an F-statistic of {after['equal_means_f']:.1f} (p-value {after['equal_means_p']:.2f}).",
            f"The gap between Monday and the other four days has a t-value of {before['t']:.1f} from 1953 to 1979 and {after['t']:.1f} from 1980 to 2025, or {t_without_crash:.1f} without 19 October 1987. I call a gap too large to be chance from a t-value of 2, up or down. The averages come from a regression of the daily returns on a dummy per weekday, with Newey-West standard errors that allow for volatility clustering.",
            "A Monday's return runs from Friday's close to Monday's close, so it covers the weekend. When a Monday is a holiday, the Tuesday carries the weekend instead. Returns are price changes without dividends.",
        ],
        "source": SOURCE_SP,
        "tabs": tabs,
    }

    # --- the long view: French's US market per decade, Saturdays included until 1952 ---
    us = market.loc["1927":"2025"]
    monday = us[us.index.dayofweek == 0]
    other = us[us.index.dayofweek.isin([1, 2, 3, 4])]
    monday_decade = monday.groupby(monday.index.year // 10 * 10).mean()
    other_decade = other.groupby(other.index.year // 10 * 10).mean()
    labels = [f"{d}s" for d in monday_decade.index[:-1]] + ["2020 to 2025"]
    numbers["french"] = {
        "monday_decade": dict(zip(labels, monday_decade.round(5).tolist())),
        "other_decade": dict(zip(labels, other_decade.round(5).tolist())),
        "decades_monday_below_zero": int((monday_decade < 0).sum()),
        "decades_monday_below_zero_to_1980": int((monday_decade.loc[:1980] < 0).sum()),
    }
    for start, end in [("1927", "1952"), BEFORE, AFTER, ("1927", "2025"), ("1990", "2025")]:
        numbers["french"][f"{start} to {end}"] = monday_split(us.loc[start:end])
    saturdays = us.loc[:"1952"][us.loc[:"1952"].index.dayofweek == 5]
    numbers["french"]["saturday_1927_1952"] = saturdays.mean()
    numbers["french"]["saturdays"] = len(saturdays)
    out["mon-decades"] = chart(
        "bar",
        "Mondays and the other weekdays in the US stock market",
        labels,
        [{"name": "Monday", "data": values(monday_decade, 5)}, {"name": "Tuesday to Friday", "data": values(other_decade, 5)}],
        subtitle="Average daily return of the US stock market on Mondays and on Tuesday to Friday, with dividends, per decade, 1927 to 2025",
        note=[
            f"Until 1952 the New York Stock Exchange also traded on most Saturdays, so a Monday then ran from Saturday's close. The {len(saturdays):,} Saturdays from 1927 to 1952 averaged {saturdays.mean():.2%}.",
            f"The gap between Monday and Tuesday to Friday has a t-value of {numbers['french']['1927 to 1952']['t']:.1f} from 1927 to 1952, {numbers['french']['1953 to 1979']['t']:.1f} from 1953 to 1979, {numbers['french']['1980 to 2025']['t']:.1f} from 1980 to 2025 and {numbers['french']['1990 to 2025']['t']:.1f} from 1990 to 2025.",
            "The market is French's value-weighted portfolio of all US shares on the NYSE, AMEX and NASDAQ, with dividends.",
        ],
        source=SOURCE_FRENCH,
    )

    # --- twelve markets, 2000 to 2025 ---
    start, end = MARKETS_WINDOW
    table = {}
    for ticker, name in MARKETS.items():
        r = daily_returns(close[ticker]).loc[start:end]
        table[name] = monday_split(r)
    table = pd.DataFrame(table).T
    numbers["markets"] = table.round(5).to_dict(orient="index")
    numbers["markets_monday_below_other"] = int((table["monday"] < table["other"]).sum())
    numbers["markets_monday_below_zero"] = int((table["monday"] < 0).sum())
    numbers["markets_t_below_minus_2"] = int((table["t"] < -2).sum())
    # the twelve together: the average return of the indices that traded, per day, as one series
    pooled = monday_split(pd.DataFrame({name: daily_returns(close[ticker]).loc[start:end] for ticker, name in MARKETS.items()}).mean(axis=1))
    numbers["markets_pooled"] = pooled
    numbers["markets_median_gap"] = (table["monday"] - table["other"]).median()
    out["mon-markets"] = chart(
        "bar",
        "Mondays and the other weekdays in twelve stock markets",
        list(table.index),
        [{"name": "Monday", "data": values(table["monday"], 5)}, {"name": "Tuesday to Friday", "data": values(table["other"], 5)}],
        subtitle=f"Average daily price return of twelve stock indices on Mondays and on Tuesday to Friday, {start} to {end}, each in its own currency",
        note=[
            f"Monday averaged less than the other days in {int((table['monday'] < table['other']).sum())} of the 12 indices and was below zero in {int((table['monday'] < 0).sum())}. The largest t-value of the difference is {table['t'].min():.2f}, for the {table['t'].astype(float).idxmin()}. For the average return of the twelve indices per day, taken as one series, it is {pooled['t']:.1f}.",
            "Days on which an index didn't move from the previous close, mostly local holidays, are left out. The DAX is a performance index with dividends reinvested, while the other eleven are price indices.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- the trade: out of the market over every weekend, in Treasury bills on Mondays ---
    us = market.loc["1953":"2025"]
    rf = bills.loc["1953":"2025"]
    is_monday = us.index.dayofweek == 0
    skip = pd.Series(np.where(is_monday, rf, us), index=us.index)
    # two trades a week: sell at Friday's close, buy back at Monday's close
    skip_costs = skip - np.where(is_monday, 2 * COST, 0)
    years = (us.index[-1] - us.index[0]).days / 365.25
    growth = {"hold": (1 + us).cumprod(), "skip": (1 + skip).cumprod(), "skip_costs": (1 + skip_costs).cumprod()}
    numbers["trade"] = {}
    for start, end in [BEFORE, AFTER, ("1953", "2025")]:
        h, s, sc = us.loc[start:end], skip.loc[start:end], skip_costs.loc[start:end]
        span = (h.index[-1] - h.index[0]).days / 365.25
        cagr = lambda x: (1 + x).prod() ** (1 / span) - 1  # noqa: E731
        mondays_per_year = (h.index.dayofweek == 0).sum() / span
        gain = cagr(s) - cagr(h)
        numbers["trade"][f"{start} to {end}"] = {
            "hold": cagr(h), "skip": cagr(s), "skip_costs": cagr(sc), "mondays_per_year": mondays_per_year,
            "break_even_cost_per_trade": ((1 + cagr(s)) / (1 + cagr(h))) ** (1 / (2 * mondays_per_year)) - 1 if gain > 0 else 0,
        }
    numbers["trade"]["end"] = {k: v.iloc[-1] for k, v in growth.items()}
    x = [d.strftime("%Y-%m-%d") for d in us.index]
    # one point per month keeps the chart light
    month_end = pd.Series(range(len(us)), index=us.index).groupby(us.index.to_period("M")).last().values
    x = [x[i] for i in month_end]
    b, a = numbers["trade"][f"{BEFORE[0]} to {BEFORE[1]}"], numbers["trade"][f"{AFTER[0]} to {AFTER[1]}"]
    out["mon-skip"] = chart(
        "line",
        "Skipping Mondays against holding the US market",
        x,
        [
            {"name": "Held every day", "data": values(growth["hold"].iloc[month_end], 2)},
            {"name": "Out on Mondays, before costs", "data": values(growth["skip"].iloc[month_end], 2)},
            {"name": f"Out on Mondays, {COST:.2%} per trade", "data": values(growth["skip_costs"].iloc[month_end], 2)},
        ],
        fmt="price",
        log=True,
        subtitle=f"Value of one dollar in the US stock market held every trading day, or sold at each Friday's close and bought back at Monday's close with Treasury bills in between, with dividends and interest reinvested, January 1953 to December 2025",
        note=[
            f"From 1953 to 1979 the rule returned {b['skip']:.1%} a year before costs against {b['hold']:.1%} for holding, and from 1980 to 2025 {a['skip']:.1%} against {a['hold']:.1%}. It trades twice a week, about {2 * b['mondays_per_year']:.0f} times a year.",
            f"The third line takes {COST:.2%} off each sale and each purchase, an assumption rather than a measured cost. Before 1980 the rule broke even at a cost of {b['break_even_cost_per_trade']:.3%} per trade.",
        ],
        source=SOURCE_FRENCH,
    )

    # --- sensitivity: Black Monday, the median, Monday per calendar day ---
    numbers["sensitivity"] = {
        "black_monday": sp.loc[BLACK_MONDAY],
        "monday_after_without_black_monday": mondays_after.drop(BLACK_MONDAY).mean(),
        "t_after_without_black_monday": t_without_crash,
        "sp_1953_2025": monday_split(sp),
        "sp_1990_2025": monday_split(sp.loc["1990":"2025"]),
        "sp_2010_2025": monday_split(sp.loc["2010":"2025"]),
        "hold_after_without_black_monday": cagr_without(us, AFTER),
        "skip_after_without_black_monday": cagr_without(skip, AFTER),
        "bill_interest_on_mondays_after": rf.loc[AFTER[0]:AFTER[1]][is_monday[us.index.year >= int(AFTER[0])]].sum() / (int(AFTER[1]) - int(AFTER[0]) + 1),
        "french_black_monday": us.loc[BLACK_MONDAY],
    }
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
