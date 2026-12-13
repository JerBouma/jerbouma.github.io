"""The charts of /articles/pre-holiday-effect.

Writes assets/data/article-charts/pre-holiday-effect.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, which has the long daily histories (FMP key from the environment, never
written); Kenneth French's daily factors come through the Finance Toolkit without a key.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/pre-holiday-effect.py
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
from financetoolkit.technicals.seasonality import seasonality_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "pre-holiday-effect"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE) via Yahoo Finance, daily closing prices, data to 31 December 2025"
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
# Lakonishok and Smidt (October 1988) and Ariel (December 1990) published the pattern
BEFORE = ("1950", "1989")
AFTER = ("1990", "2025")
HOLIDAYS = ["New Year", "Martin Luther King Jr. Day", "Washington's Birthday", "Good Friday", "Memorial Day", "Independence Day", "Labor Day", "Thanksgiving", "Christmas"]


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def per_year(returns: pd.Series) -> float:
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return float((1 + returns).prod() ** (1 / years) - 1)


def clean_close(close: pd.Series, volume: pd.Series | None = None) -> pd.Series:
    """Closing prices without the rows Yahoo Finance fills in on holidays (the previous close repeated, no volume)."""
    close = close.dropna().astype(float)
    stale = close.diff() == 0
    if volume is not None:
        stale &= volume.reindex(close.index) == 0
    return close[~stale]


def effect(returns: pd.Series, marked: pd.Series) -> dict:
    """The Toolkit's pre-holiday regression (Newey-West) on returns with their pre-holiday flags."""
    ok = marked.notna()
    table = seasonality_model.get_calendar_effect(returns[ok], marked[ok], name="Pre-Holiday")
    pre, other = returns[marked == 1], returns[marked == 0]
    return {
        "pre": table.loc["Pre-Holiday", "Average Return"], "other": table.loc["Other Days", "Average Return"],
        "t_pre": table.loc["Pre-Holiday", "Test Statistic"], "t_diff": table.loc["Difference", "Test Statistic"],
        "p_diff": table.loc["Difference", "p-Value"], "days": int(len(pre)),
        "pre_up": float((pre > 0).mean()), "other_up": float((other > 0).mean()),
        "pre_median": float(pre.median()), "other_median": float(other.median()),
        "pre_without_top5": float(pre.sort_values().iloc[:-5].mean()),
        "share_of_log_gain": float(np.log1p(pre).sum() / np.log1p(returns).sum()),
        "per_year": per_year(returns), "per_year_without_pre": per_year(returns.where(marked != 1, 0.0)),
    }


def average_gap(samples: dict) -> dict:
    """The average over the indices of the pre-holiday gap, with a t-statistic that clusters by date, and the
    same counted once per calendar day (the mean over the indices with a holiday that day)."""
    gaps, errors, per_day = [], [], {}
    for ticker, part in samples.items():
        pre, other = part["r"][part["m"] == 1], part["r"][part["m"] == 0]
        gaps.append(pre.mean() - other.mean())
        errors.append(pd.concat([(pre - pre.mean()) / len(pre), -(other - other.mean()) / len(other)]))
        per_day[ticker] = pre - other.mean()
    error = pd.concat(errors).groupby(level=0).sum() / len(samples)
    daily = pd.DataFrame(per_day).mean(axis=1)
    return {
        "gap": float(np.mean(gaps)), "t": float(np.mean(gaps) / np.sqrt((error**2).sum())), "higher": int((np.array(gaps) > 0).sum()),
        "gap_per_day": float(daily.mean()), "t_per_day": float(daily.mean() / (daily.std() / np.sqrt(len(daily)))), "days": len(daily),
    }


def holiday_name(day: pd.Timestamp) -> str:
    """The name of the US exchange holiday that starts on this (first missing) weekday."""
    month, date, weekday = day.month, day.day, day.weekday()
    if (month == 1 and date <= 2) or (month == 12 and date == 31):
        return "New Year"
    if month == 1 and day.year >= 1998 and weekday == 0 and 15 <= date <= 21:
        return "Martin Luther King Jr. Day"
    if month == 2 and date >= 12 and not (date == 12 and day.year < 1954):
        return "Washington's Birthday"
    if month in (3, 4) and weekday == 4:
        return "Good Friday"
    if month == 5:
        return "Memorial Day"
    if month == 6 and date == 19:
        return "Juneteenth"
    if month == 7 and date <= 5:
        return "Independence Day"
    if month == 9 and date <= 7 and weekday == 0:
        return "Labor Day"
    if month == 11 and weekday == 3 and date >= 22:
        return "Thanksgiving"
    if month == 12 and 24 <= date <= 26:
        return "Christmas"
    if month == 11 and weekday == 1 and date <= 8:
        return "Election Day"
    return "Other closures"


def charts() -> tuple[dict, dict]:
    out, numbers = {}, {}

    # --- the data ---
    toolkit = Toolkit(list(MARKETS), api_key=KEY, start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    historical = toolkit.get_historical_data(period="daily")
    close, volume = historical["Close"][list(MARKETS)], historical["Volume"][list(MARKETS)]
    close.index = close.index.to_timestamp()
    volume.index = close.index

    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float).loc[:"2025-12-31"]
    factors.index = factors.index.to_timestamp()
    market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]

    # --- the S&P 500 before and after the papers, with the Toolkit's calendar effects ---
    sp = clean_close(close["^GSPC"], volume["^GSPC"]).pct_change().dropna().loc["1950":"2025"]
    sp_marked = seasonality_model.get_pre_holiday_days(sp.index)
    numbers["sp"] = {}
    rows = {"Pre-holiday": [], "Other days": []}
    for start, end in [BEFORE, AFTER, ("1963", "1982"), ("1950", "2025")]:
        period = Toolkit(["^GSPC"], api_key=KEY, start_date=f"{start}-01-01", end_date=f"{end}-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=6)
        table = period.technicals.get_calendar_effects(effect="pre_holiday", close_column="Close")
        table.columns = table.columns.get_level_values(0)
        numbers["sp"][f"{start} to {end}"] = {
            "toolkit": table.to_dict("index"),
            "own": effect(sp.loc[start:end], sp_marked.loc[start:end]),
        }
        if (start, end) in (BEFORE, AFTER):
            rows["Pre-holiday"].append(table.loc["Pre-Holiday", "Average Return"])
            rows["Other days"].append(table.loc["Other Days", "Average Return"])
    before, after = numbers["sp"]["1950 to 1989"], numbers["sp"]["1990 to 2025"]
    out["ph-periods"] = chart(
        "bar", "The S&P 500 on the day before a holiday and on other days", ["1950 to 1989", "1990 to 2025"],
        [{"name": name, "data": values(data, 5)} for name, data in rows.items()],
        subtitle="Average daily price return of the S&P 500 on the trading day before an exchange holiday and on all other trading days, 1950 to 1989 and 1990 to 2025",
        note=[
            f"From 1950 to 1989 the {before['toolkit']['Pre-Holiday']['Observations']:.0f} pre-holiday days averaged {before['toolkit']['Pre-Holiday']['Average Return']:.2%} and the other days {before['toolkit']['Other Days']['Average Return']:.3%}, a difference with a t-statistic of {before['toolkit']['Difference']['Test Statistic']:.1f}. From 1990 to 2025 the {after['toolkit']['Pre-Holiday']['Observations']:.0f} pre-holiday days averaged {after['toolkit']['Pre-Holiday']['Average Return']:.2%} and the other days {after['toolkit']['Other Days']['Average Return']:.2%}, a t-statistic of {after['toolkit']['Difference']['Test Statistic']:.1f}.",
            "A holiday is a weekday on which the exchange didn't trade, read from the dates themselves, so the closures of 1968, when the New York Stock Exchange shut on Wednesdays to clear its paperwork, count as holidays too. The t-statistics use Newey-West standard errors.",
            "Returns are price changes without dividends.",
        ],
        source=SOURCE_SP,
    )

    # --- the long view: French's US market per decade ---
    us_marked = seasonality_model.get_pre_holiday_days(market.index)
    us = pd.DataFrame({"r": market, "m": us_marked}).dropna().loc["1926":"2025"]
    decade = us.index.year // 10 * 10
    by_decade = us.groupby([decade, "m"])["r"].mean().unstack()
    counts = us.groupby([decade, "m"]).size().unstack()
    labels = [f"{d}s" for d in by_decade.index[:-1]] + ["2020 to 2025"]
    labels[0] = "1926 to 1929"
    numbers["french"] = {
        "pre_decade": dict(zip(labels, by_decade[1.0].round(5).tolist())),
        "other_decade": dict(zip(labels, by_decade[0.0].round(5).tolist())),
        "pre_days_decade": dict(zip(labels, counts[1.0].tolist())),
    }
    for start, end in [("1926", "1949"), BEFORE, AFTER, ("1926", "2025"), ("2000", "2025")]:
        numbers["french"][f"{start} to {end}"] = effect(us["r"].loc[start:end], us["m"].loc[start:end])
    out["ph-decades"] = chart(
        "bar", "The day before a holiday and other days in the US stock market", labels,
        [{"name": "Pre-holiday", "data": values(by_decade[1.0], 5)}, {"name": "Other days", "data": values(by_decade[0.0], 5)}],
        subtitle="Average daily return of the US stock market on the trading day before an exchange holiday and on all other trading days, with dividends, per decade, July 1926 to December 2025",
        note=[
            f"Each decade has between {int(counts[1.0].iloc[1:-1].min())} and {int(counts[1.0].iloc[1:-1].max())} pre-holiday days, so a single decade's average rests on few observations.",
            f"Over the full period the {numbers['french']['1926 to 2025']['days']:,} pre-holiday days averaged {numbers['french']['1926 to 2025']['pre']:.2%} and the other days {numbers['french']['1926 to 2025']['other']:.2%}, a difference with a t-statistic of {numbers['french']['1926 to 2025']['t_diff']:.1f}. From 1990 to 2025 the t-statistic is {numbers['french']['1990 to 2025']['t_diff']:.1f}.",
            "The market is French's value-weighted portfolio of all US shares on the NYSE, AMEX and NASDAQ, with dividends. Until 1952 the exchange also traded on most Saturdays; a Saturday it didn't trade on doesn't count as a holiday.",
        ],
        source=SOURCE_FRENCH,
    )

    # --- per holiday, S&P 500 ---
    dates = sp.index
    next_day = pd.Series(list(dates[1:]) + [pd.NaT], index=dates)
    pre_days = dates[(sp_marked == 1).values]
    names = pd.Series({d: holiday_name(pd.bdate_range(d + pd.Timedelta(days=1), next_day[d] - pd.Timedelta(days=1))[0]) for d in pre_days})
    frame = pd.DataFrame({"r": sp.reindex(names.index), "holiday": names})
    numbers["last pre-holiday days"] = {str(d.date()): [n, round(sp[d], 5)] for d, n in names.loc["2025":].items()}
    numbers["largest after 1990"] = {str(d.date()): round(v, 5) for d, v in frame["r"].loc["1990":].nlargest(5).items()}
    numbers["labor day up"] = {f"{a} to {b}": [int((x > 0).sum()), len(x)] for a, b in [BEFORE, AFTER] for x in [frame.loc[a:b].query("holiday == 'Labor Day'")["r"]]}
    numbers["holidays"] = {}
    series = []
    for start, end in [BEFORE, AFTER]:
        part = frame.loc[start:end]
        stats = part.groupby("holiday")["r"].agg(["mean", "count", lambda s: (s > 0).mean()])
        stats.columns = ["mean", "count", "up"]
        numbers["holidays"][f"{start} to {end}"] = stats.round(5).to_dict("index")
        series.append({"name": f"{start} to {end}", "data": values(stats["mean"].reindex(HOLIDAYS), 5)})
    out["ph-holidays"] = chart(
        "bar", "The S&P 500 on the day before each holiday", HOLIDAYS, series,
        subtitle="Average price return of the S&P 500 on the trading day before each US exchange holiday, 1950 to 1989 and 1990 to 2025",
        note=[
            "Each bar averages 28 to 41 days: one a year per holiday. Martin Luther King Jr. Day became an exchange holiday in 1998. Washington's Birthday became a Monday holiday in 1971, and so did Memorial Day.",
            "Left out are the holidays the exchange no longer keeps (Election Day, Columbus Day, Veterans Day), Juneteenth (from 2022) and one-off closures such as the Wednesdays of 1968, 22 November 1963 and September 2001.",
        ],
        source=SOURCE_SP,
    )

    # --- twelve markets, 2000 to 2025, each with its own holidays ---
    period = Toolkit(list(MARKETS), api_key=KEY, start_date="2000-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=6)
    effects = period.technicals.get_calendar_effects(effect="pre_holiday", close_column="Close")
    markets = pd.DataFrame({
        name: {
            "pre": effects.loc["Pre-Holiday", ("Average Return", ticker)], "other": effects.loc["Other Days", ("Average Return", ticker)],
            "t_diff": effects.loc["Difference", ("Test Statistic", ticker)], "days": effects.loc["Pre-Holiday", ("Observations", ticker)],
        }
        for ticker, name in MARKETS.items()
    }).T
    gap = markets["pre"] - markets["other"]
    sample = {}
    for ticker in MARKETS:
        returns = clean_close(close[ticker].loc["2000":], volume[ticker]).pct_change().dropna()
        sample[ticker] = pd.DataFrame({"r": returns, "m": seasonality_model.get_pre_holiday_days(returns.index)}).dropna()
    abroad = [ticker for ticker in MARKETS if ticker != "^GSPC"]
    together = {
        f"{start} to {end}": average_gap({ticker: sample[ticker].loc[start:end] for ticker in abroad})
        for start, end in [("2000", "2025"), ("2000", "2012"), ("2013", "2025")]
    }
    numbers["markets"] = {
        "table": markets.to_dict("index"), "higher": int((gap > 0).sum()), "median_gap": float(gap.median()),
        "t_above_2": markets.index[markets["t_diff"] > 2].tolist(), "abroad": together,
    }
    out["ph-markets"] = chart(
        "bar", "The day before a holiday and other days in twelve stock markets", list(markets.index),
        [{"name": "Pre-holiday", "data": values(markets["pre"], 5)}, {"name": "Other days", "data": values(markets["other"], 5)}],
        subtitle="Average daily price return of twelve stock indices on the trading day before a local exchange holiday and on all other trading days, 2000 to 2025, each in its own currency",
        note=[
            f"The day before a holiday averaged more than the other days in {int((gap > 0).sum())} of the 12 indices, by a median {gap.median() * 100:.2f} percentage points. The t-statistic of the difference is above 2 in {len(numbers['markets']['t_above_2'])} of them: {', '.join(numbers['markets']['t_above_2'])}.",
            f"Averaged over the eleven indices outside the US, the gap is {together['2000 to 2025']['gap'] * 100:.2f} percentage points with a t-statistic of {together['2000 to 2025']['t']:.1f}, with errors that cluster by date, as the markets move together. Counted once per calendar day it is {together['2000 to 2025']['gap_per_day'] * 100:.2f} points with a t-statistic of {together['2000 to 2025']['t_per_day']:.1f}. Per index it was {together['2000 to 2012']['gap'] * 100:.2f} points from 2000 to 2012 ({together['2000 to 2012']['t']:.1f}) and {together['2013 to 2025']['gap'] * 100:.2f} from 2013 to 2025 ({together['2013 to 2025']['t']:.1f}).",
            "Rows that repeat the previous close without volume, which are local holidays, are left out, and a missing weekday counts as a holiday, so a gap in the data counts as one too. The DAX is a performance index with dividends reinvested; the other eleven are price indices.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- a rule that holds the market only on the day before a holiday ---
    frame = pd.DataFrame({"r": market, "rf": bills, "m": us_marked.fillna(0)}).dropna().loc["1926":"2025"]
    rule = pd.Series(np.where(frame["m"] == 1, frame["r"], frame["rf"]), index=frame.index)
    numbers["rule"] = {}
    for start, end in [("1926", "2025"), ("1926", "1949"), BEFORE, AFTER]:
        part = frame.loc[start:end]
        held, timed, cash = per_year(part["r"]), per_year(rule.loc[start:end]), per_year(part["rf"])
        trades_per_year = 2 * (part["m"] == 1).sum() / ((part.index[-1] - part.index[0]).days / 365.25)
        numbers["rule"][f"{start} to {end}"] = {
            "held": held, "rule": timed, "bills": cash, "trades_per_year": float(trades_per_year),
            "break_even_vs_bills": float(((1 + timed) / (1 + cash)) ** (1 / trades_per_year) - 1),
        }
    growth = pd.DataFrame({
        "Held every day": (1 + frame["r"]).cumprod(),
        "Pre-holiday only": (1 + rule).cumprod(),
        "Treasury bills": (1 + frame["rf"]).cumprod(),
    }).resample("ME").last()
    whole = numbers["rule"]["1926 to 2025"]
    out["ph-rule"] = chart(
        "line", "The day before a holiday against holding the US market", growth.index.strftime("%Y-%m-%d"),
        [{"name": name, "data": values(growth[name], 3)} for name in growth.columns], fmt="price", log=True,
        subtitle="Value of one dollar in the US stock market held every trading day, or held only on the trading day before an exchange holiday with Treasury bills on all other days, and in Treasury bills, with dividends and interest reinvested, July 1926 to December 2025",
        note=[
            f"From 1926 to 2025 holding returned {whole['held']:.1%} a year, the pre-holiday rule {whole['rule']:.1%} and Treasury bills {whole['bills']:.1%}, all before costs. The rule trades about {whole['trades_per_year']:.0f} times a year.",
            f"Against bills the rule broke even at a cost of {numbers['rule']['1950 to 1989']['break_even_vs_bills']:.2%} per trade from 1950 to 1989 and {numbers['rule']['1990 to 2025']['break_even_vs_bills']:.2%} from 1990 to 2025.",
        ],
        source=SOURCE_FRENCH,
    )
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
