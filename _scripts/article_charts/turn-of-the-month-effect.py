"""The charts of /articles/turn-of-the-month-effect.

Writes assets/data/article-charts/turn-of-the-month-effect.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, which has the long daily histories (FMP key from the environment, never
written); Kenneth French's daily factors come through the Finance Toolkit without a key.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/turn-of-the-month-effect.py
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

SLUG = "turn-of-the-month-effect"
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
# Ariel (March 1987) and Lakonishok and Smidt (October 1988) published the pattern
BEFORE = ("1950", "1987")
AFTER = ("1988", "2025")
POSITIONS = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
POSITION_LABELS = ["5th last", "4th last", "3rd last", "2nd last", "Last", "1st", "2nd", "3rd", "4th", "5th"]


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
    """The Toolkit's turn-of-the-month regression (Newey-West) on returns with their turn-of-the-month flags."""
    ok = marked.notna()
    returns, marked = returns[ok], marked[ok]
    table = seasonality_model.get_calendar_effect(returns, marked, name="Turn of Month")
    tom, other = returns[marked == 1], returns[marked == 0]
    return {
        "tom": table.loc["Turn of Month", "Average Return"], "other": table.loc["Other Days", "Average Return"],
        "t_diff": table.loc["Difference", "Test Statistic"], "p_diff": table.loc["Difference", "p-Value"],
        "days": int(len(tom)), "tom_up": float((tom > 0).mean()), "other_up": float((other > 0).mean()),
        "tom_without_top5": float(tom.sort_values().iloc[:-5].mean()),
        "share_of_log_gain": float(np.log1p(tom).sum() / np.log1p(returns).sum()),
        "per_year": per_year(returns), "per_year_without_tom": per_year(returns.where(marked != 1, 0.0)),
    }


def average_gap(samples: dict, start: str, end: str) -> tuple[float, float]:
    """The average gap between turn-of-the-month and other days over several indices, with a t-value that clusters by date."""
    gaps, errors = [], []
    for sample in samples.values():
        part = sample.loc[start:end]
        tom, other = part["r"][part["m"] == 1], part["r"][part["m"] == 0]
        gaps.append(tom.mean() - other.mean())
        errors.append(pd.concat([(tom - tom.mean()) / len(tom), -(other - other.mean()) / len(other)]))
    error = pd.concat(errors).groupby(level=0).sum() / len(gaps)
    return float(np.mean(gaps)), float(np.mean(gaps) / np.sqrt((error**2).sum()))


def positions(dates: pd.DatetimeIndex) -> pd.Series:
    """The trading day of the month: 1, 2, 3 ... from the start, -1, -2 ... from the end (0 in between)."""
    months = dates.to_period("M")
    grouped = pd.Series(months, index=dates).groupby(months)
    from_start = grouped.cumcount().to_numpy() + 1
    from_end = -(grouped.cumcount(ascending=False).to_numpy() + 1)
    return pd.Series(np.where(from_start <= 5, from_start, np.where(from_end >= -5, from_end, 0)), index=dates)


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
    sp_marked = seasonality_model.get_turn_of_month_days(sp.index)
    numbers["sp"] = {}
    rows = {"Turn of the month": [], "Other days": []}
    for start, end in [BEFORE, AFTER, ("1963", "1981"), ("2000", "2025"), ("1950", "2025")]:
        period = Toolkit(["^GSPC"], api_key=KEY, start_date=f"{start}-01-01", end_date=f"{end}-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=6)
        table = period.technicals.get_calendar_effects(effect="turn_of_month", close_column="Close")
        table.columns = table.columns.get_level_values(0)
        part, marked = sp.loc[start:end], sp_marked.loc[start:end]
        turn_of_year = (marked == 1) & (part.index.month.isin([1, 12]))
        numbers["sp"][f"{start} to {end}"] = {
            "toolkit": table.to_dict("index"),
            "own": effect(part, marked),
            "without_turn_of_year": effect(part[~turn_of_year], marked[~turn_of_year]),
            "ariel_window": effect(part, seasonality_model.get_turn_of_month_days(part.index, days_before=1, days_after=9)),
            "windows": {
                f"-{b} to +{a}": effect(part, seasonality_model.get_turn_of_month_days(part.index, days_before=b, days_after=a))["t_diff"]
                for b, a in [(1, 3), (4, 3), (2, 2), (1, 1)]
            },
        }
        if (start, end) in (BEFORE, AFTER):
            rows["Turn of the month"].append(table.loc["Turn of Month", "Average Return"])
            rows["Other days"].append(table.loc["Other Days", "Average Return"])
    before, after = numbers["sp"]["1950 to 1987"], numbers["sp"]["1988 to 2025"]
    out["tom-periods"] = chart(
        "bar", "The S&P 500 at the turn of the month and on other days", ["1950 to 1987", "1988 to 2025"],
        [{"name": name, "data": values(data, 5)} for name, data in rows.items()],
        subtitle="Average daily price return of the S&P 500 on the last trading day of a month and the first three of the next, and on all other trading days, 1950 to 1987 and 1988 to 2025",
        note=[
            f"From 1950 to 1987 the {before['toolkit']['Turn of Month']['Observations']:.0f} turn-of-the-month days averaged {before['toolkit']['Turn of Month']['Average Return']:.2%} and the other days {before['toolkit']['Other Days']['Average Return']:.3%}, a difference with a t-statistic of {before['toolkit']['Difference']['Test Statistic']:.1f}. From 1988 to 2025 the {after['toolkit']['Turn of Month']['Observations']:.0f} turn-of-the-month days averaged {after['toolkit']['Turn of Month']['Average Return']:.2%} and the other days {after['toolkit']['Other Days']['Average Return']:.2%}, a t-statistic of {after['toolkit']['Difference']['Test Statistic']:.1f}.",
            "The turn of the month is the window of Lakonishok and Smidt (1988): the last trading day of a month and the first three of the next, four of the 21 or so trading days. The t-statistics use Newey-West standard errors.",
            f"From 2000 to 2025 the t-statistic is {numbers['sp']['2000 to 2025']['toolkit']['Difference']['Test Statistic']:.1f}. From 1988 to 2025 a wider window, from the fourth last trading day to the third of the next month, gives {after['windows']['-4 to +3']:.1f}.",
            "Returns are price changes without dividends.",
        ],
        source=SOURCE_SP,
    )

    # --- the return per trading day of the month ---
    where = positions(sp.index)
    numbers["positions"] = {}
    series = []
    for start, end in [BEFORE, AFTER, ("2000", "2025")]:
        means = sp.loc[start:end].groupby(where.loc[start:end]).mean()
        numbers["positions"][f"{start} to {end}"] = {int(k): round(float(v), 5) for k, v in means.items()}
        if (start, end) in (BEFORE, AFTER):
            series.append({"name": f"{start} to {end}", "data": values(means.reindex(POSITIONS), 5)})
    numbers["positions"]["1987-10-26"] = float(sp.loc["1987-10-26"])
    numbers["positions"]["fifth_last_1950_1987_without_1987_10_26"] = float(sp.loc["1950":"1987"][where.loc["1950":"1987"] == -5].drop(pd.Timestamp("1987-10-26")).mean())
    out["tom-days"] = chart(
        "bar", "The S&P 500 per trading day of the month", POSITION_LABELS, series,
        subtitle="Average daily price return of the S&P 500 on the last five and the first five trading days of a month, 1950 to 1987 and 1988 to 2025",
        note=[
            "The trading days are counted from the end of each month (5th last to last) and from its start (1st to 5th). The days in between average close to zero in both periods and are left out.",
            f"The 5th last day of 1950 to 1987 includes 26 October 1987, when the index fell {abs(numbers['positions']['1987-10-26']):.1%}; without that day the average is {numbers['positions']['fifth_last_1950_1987_without_1987_10_26']:.2%}.",
        ],
        source=SOURCE_SP,
    )

    # --- the long view: French's US market per decade ---
    us_marked = seasonality_model.get_turn_of_month_days(market.index)
    us = pd.DataFrame({"r": market, "m": us_marked, "rf": bills}).dropna().loc["1926":"2025"]
    decade = us.index.year // 10 * 10
    by_decade = us.groupby([decade, "m"])["r"].mean().unstack()
    labels = [f"{d}s" for d in by_decade.index[:-1]] + ["2020 to 2025"]
    labels[0] = "1926 to 1929"
    numbers["french"] = {
        "tom_decade": dict(zip(labels, by_decade[1.0].round(5).tolist())),
        "other_decade": dict(zip(labels, by_decade[0.0].round(5).tolist())),
    }
    for start, end in [("1926", "1949"), ("1926", "1987"), BEFORE, AFTER, ("1926", "2025"), ("2000", "2025"), ("1926", "2005")]:
        numbers["french"][f"{start} to {end}"] = effect(us["r"].loc[start:end], us["m"].loc[start:end])
    out["tom-decades"] = chart(
        "bar", "The turn of the month and other days in the US stock market", labels,
        [{"name": "Turn of the month", "data": values(by_decade[1.0], 5)}, {"name": "Other days", "data": values(by_decade[0.0], 5)}],
        subtitle="Average daily return of the US stock market on the last trading day of a month and the first three of the next, and on all other trading days, with dividends, per decade, July 1926 to December 2025",
        note=[
            "A full decade has about 480 turn-of-the-month days and 2,000 other days.",
            f"The t-statistic of the difference, with Newey-West standard errors, is {numbers['french']['1926 to 1987']['t_diff']:.1f} from 1926 to 1987, {numbers['french']['1988 to 2025']['t_diff']:.1f} from 1988 to 2025 and {numbers['french']['2000 to 2025']['t_diff']:.1f} from 2000 to 2025.",
            "The market is French's value-weighted portfolio of all US shares on the NYSE, AMEX and NASDAQ, with dividends. Until 1952 the exchange also traded on most Saturdays, which count as trading days here.",
        ],
        source=SOURCE_FRENCH,
    )

    # --- twelve markets, 2000 to 2025 and the two halves, with the Toolkit's calendar effects ---
    halves = [("2000", "2012"), ("2013", "2025")]
    tables = {}
    for start, end in [("2000", "2025"), *halves]:
        period = Toolkit(list(MARKETS), api_key=KEY, start_date=f"{start}-01-01", end_date=f"{end}-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=6)
        effects = period.technicals.get_calendar_effects(effect="turn_of_month", close_column="Close")
        tables[f"{start} to {end}"] = pd.DataFrame({
            name: {
                "tom": effects.loc["Turn of Month", ("Average Return", ticker)], "other": effects.loc["Other Days", ("Average Return", ticker)],
                "gap": effects.loc["Difference", ("Average Return", ticker)], "t_diff": effects.loc["Difference", ("Test Statistic", ticker)],
            }
            for ticker, name in MARKETS.items()
        }).T
    samples = {}
    for ticker in list(MARKETS)[1:]:
        returns = clean_close(close[ticker].loc["1999-11-01":], volume[ticker]).pct_change().dropna()
        samples[ticker] = pd.DataFrame({"r": returns, "m": seasonality_model.get_turn_of_month_days(returns.index)}).dropna().loc["2000":]
    numbers["markets"] = {
        label: {
            "table": table.round(5).to_dict("index"), "higher": int((table["gap"] > 0).sum()), "median_gap": float(table["gap"].median()),
            "t_above_2": table.index[table["t_diff"] > 2].tolist(), "outside_us": average_gap(samples, *label.split(" to ")),
        }
        for label, table in tables.items()
    }
    full, first, second = (tables[label] for label in tables)
    pooled = {label: numbers["markets"][label]["outside_us"] for label in tables}
    above = numbers["markets"]["2000 to 2025"]["t_above_2"]
    out["tom-markets"] = {
        "type": "tabs", "title": "The turn of the month in twelve stock markets",
        "tabs": [
            {"label": "Gap before and after 2012"} | chart(
                "bar", "The lead of the turn of the month over the other days", list(MARKETS.values()),
                [{"name": "2000 to 2012", "data": values(first["gap"], 5)}, {"name": "2013 to 2025", "data": values(second["gap"], 5)}],
                subtitle="Average daily price return at the turn of the month minus the average on all other trading days, in percentage points a day, twelve stock indices in their own currency, 2000 to 2012 and 2013 to 2025",
            ),
            {"label": "2000 to 2025"} | chart(
                "bar", "The turn of the month and other days", list(MARKETS.values()),
                [{"name": "Turn of the month", "data": values(full["tom"], 5)}, {"name": "Other days", "data": values(full["other"], 5)}],
                subtitle="Average daily price return of twelve stock indices on the last trading day of a month and the first three of the next, and on all other trading days, 2000 to 2025, each in its own currency",
            ),
        ],
        "note": [
            f"Over the eleven indices outside the US the gap averaged {pooled['2000 to 2012'][0] * 100:.2f} percentage points from 2000 to 2012 (t-statistic {pooled['2000 to 2012'][1]:.1f}) and {pooled['2013 to 2025'][0] * 100:.2f} from 2013 to 2025 (t-statistic {pooled['2013 to 2025'][1]:.1f}), with errors that cluster by date because the markets move together.",
            f"From 2000 to 2025 the t-statistic of the difference, with Newey-West standard errors, is above 2 in {len(above)} of the 12 indices: {', '.join(above)}.",
            "Rows that repeat the previous close, mostly local holidays, are left out. The DAX is a performance index with dividends reinvested; the other eleven are price indices.",
        ],
        "source": SOURCE_MARKETS,
    }

    # --- a rule that holds the market only at the turn of the month ---
    frame = us.copy()
    rule = pd.Series(np.where(frame["m"] == 1, frame["r"], frame["rf"]), index=frame.index)
    numbers["rule"] = {}
    for start, end in [("1926", "2025"), ("1926", "1987"), BEFORE, AFTER, ("2000", "2025")]:
        part = frame.loc[start:end]
        held, timed, cash = per_year(part["r"]), per_year(rule.loc[start:end]), per_year(part["rf"])
        years = (part.index[-1] - part.index[0]).days / 365.25
        trades_per_year = 2 * ((part["m"] == 1) & (part["m"].shift(1) != 1)).sum() / years
        wealth_held, wealth_rule = (1 + part["r"]).cumprod(), (1 + rule.loc[start:end]).cumprod()
        numbers["rule"][f"{start} to {end}"] = {
            "held": held, "rule": timed, "bills": cash, "trades_per_year": float(trades_per_year),
            "break_even_vs_bills": float(((1 + timed) / (1 + cash)) ** (1 / trades_per_year) - 1),
            "vol_held": float(part["r"].std() * np.sqrt(252)), "vol_rule": float(rule.loc[start:end].std() * np.sqrt(252)),
            "drawdown_held": float((wealth_held / wealth_held.cummax() - 1).min()), "drawdown_rule": float((wealth_rule / wealth_rule.cummax() - 1).min()),
        }
    growth = pd.DataFrame({
        "Held every day": (1 + frame["r"]).cumprod(),
        "Turn of the month only": (1 + rule).cumprod(),
        "Treasury bills": (1 + frame["rf"]).cumprod(),
    }).resample("ME").last()
    early, late = numbers["rule"]["1926 to 1987"], numbers["rule"]["1988 to 2025"]
    out["tom-rule"] = chart(
        "line", "The turn of the month against holding the US market", growth.index.strftime("%Y-%m-%d"),
        [{"name": name, "data": values(growth[name], 3)} for name in growth.columns], fmt="price", log=True,
        subtitle="Value of one dollar in the US stock market held every trading day, or held only on the last trading day of a month and the first three of the next with Treasury bills on all other days, and in Treasury bills, with dividends and interest reinvested, July 1926 to December 2025",
        note=[
            f"From 1926 to 1987 holding returned {early['held']:.1%} a year and the turn-of-the-month rule {early['rule']:.1%}; from 1988 to 2025 holding returned {late['held']:.1%} and the rule {late['rule']:.1%}, all before costs. The rule trades about {early['trades_per_year']:.0f} times a year.",
            f"Against bills the rule broke even at a cost of {early['break_even_vs_bills']:.2%} per trade from 1926 to 1987 and {late['break_even_vs_bills']:.2%} from 1988 to 2025.",
        ],
        source=SOURCE_FRENCH,
    )
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
