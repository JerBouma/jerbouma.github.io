"""The charts of /articles/santa-claus-rally.

Writes assets/data/article-charts/santa-claus-rally.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, which has the long daily histories (FMP key from the environment, never
written); Kenneth French's daily factors come through the Finance Toolkit without a key.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/santa-claus-rally.py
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

SLUG = "santa-claus-rally"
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
# the Stock Trader's Almanac window: the last five trading days of December and the first two of January
BEFORE, AFTER = 5, 2
DAYS = ["5th-last December day", "4th-last", "3rd-last", "2nd-last", "Last December day", "1st January day", "2nd January day"]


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


def window_days(dates: pd.DatetimeIndex) -> dict:
    """The seven trading days of each year-end window, keyed by the year of its December."""
    out = {}
    for year in sorted(set(dates.year)):
        december = dates[(dates.year == year) & (dates.month == 12)]
        january = dates[(dates.year == year + 1) & (dates.month == 1)]
        if len(december) >= BEFORE + 5 and len(january) >= AFTER:
            out[year] = list(december[-BEFORE:]) + list(january[:AFTER])
    return out


def mark(dates: pd.DatetimeIndex) -> pd.Series:
    """1 on the window days, 0 on the others, NaN on the days of a window the data only half covers."""
    marked = pd.Series(0.0, index=dates)
    for days in window_days(dates).values():
        marked.loc[days] = 1.0
    first_january = dates[(dates.year == dates[0].year) & (dates.month == 1)][:AFTER]
    marked.loc[first_january] = np.nan
    last_december = dates[(dates.year == dates[-1].year) & (dates.month == 12)][-BEFORE:]
    marked.loc[last_december] = np.nan
    return marked


def windows(returns: pd.Series) -> pd.Series:
    """The compounded return of each seven-day window."""
    return pd.Series({year: float((1 + returns.loc[days]).prod() - 1) for year, days in window_days(returns.index).items()})


def effect(returns: pd.Series, marked: pd.Series) -> dict:
    """The Toolkit's calendar regression (Newey-West) on returns with their window flags."""
    ok = marked.notna()
    table = seasonality_model.get_calendar_effect(returns[ok], marked[ok], name="Santa Claus window")
    return {
        "window": float(table.loc["Santa Claus window", "Average Return"]), "other": float(table.loc["Other Days", "Average Return"]),
        "t_diff": float(table.loc["Difference", "Test Statistic"]), "p_diff": float(table.loc["Difference", "p-Value"]),
        "days": int((marked == 1).sum()),
    }


def charts() -> tuple[dict, dict]:
    out, numbers = {}, {}

    # --- the data ---
    toolkit = Toolkit(list(MARKETS), api_key=KEY, start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    historical = toolkit.get_historical_data(period="daily")
    close, volume = historical["Close"][list(MARKETS)], historical["Volume"][list(MARKETS)]
    close.index = close.index.to_timestamp()
    volume.index = close.index

    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float).loc["1926":"2025-12-31"]
    factors.index = factors.index.to_timestamp()
    market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]

    # --- every window of the S&P 500, December 1950 to January 2025 ---
    sp = clean_close(close["^GSPC"], volume["^GSPC"]).pct_change().dropna().loc["1950":"2025"]
    sp_windows = windows(sp)
    seven = ((1 + sp).rolling(7).apply(np.prod, raw=True) - 1).dropna()
    sp_marked = mark(sp.index)
    numbers["sp_windows"] = {
        "count": len(sp_windows), "first": int(sp_windows.index[0]), "last": int(sp_windows.index[-1]),
        "mean": sp_windows.mean(), "median": sp_windows.median(), "up": float((sp_windows > 0).mean()), "up_count": int((sp_windows > 0).sum()),
        "any_seven_mean": float(seven.mean()), "any_seven_up": float((seven > 0).mean()),
        "largest": sp_windows.sort_values().tail(5).round(4).to_dict(), "smallest": sp_windows.sort_values().head(5).round(4).to_dict(),
    }
    for start, end in [(1950, 1989), (1990, 2024), (2000, 2024), (1952, 1971), (2014, 2024)]:
        part = sp_windows.loc[start:end]
        numbers["sp_windows"][f"{start} to {end}"] = {
            "mean": float(part.mean()), "up": float((part > 0).mean()), "up_count": int((part > 0).sum()), "count": len(part),
            "mean_without_top3": float(part.sort_values().iloc[:-3].mean()), "top3": part.sort_values().tail(3).round(4).to_dict(),
        }
    numbers["sp_daily"] = {f"{a} to {b}": effect(sp.loc[a:b], sp_marked.loc[a:b]) for a, b in [("1950", "2025"), ("1950", "1989"), ("1990", "2025")]}
    labels = [f"{year}/{str(year + 1)[2:]}" for year in sp_windows.index]
    out["scr-years"] = chart(
        "bar", "The S&P 500 over the last five trading days of December and the first two of January", labels,
        [{"name": "Window return", "data": values(sp_windows, 5)}],
        subtitle="Price return of the S&P 500 from the close six trading days before the end of December to the close of the second trading day of January, December 1950 to January 2025",
        note=[
            f"The {len(sp_windows)} windows averaged {sp_windows.mean():.1%} and {int((sp_windows > 0).sum())} of them ended higher. Any seven trading days in a row averaged {seven.mean():.2%} from 1950 to 2025 and ended higher {(seven > 0).mean():.0%} of the time.",
            "Each bar is labelled with the year of its December and the year of its January. Returns are price changes without dividends.",
            f"The t-statistic of the difference between the average window day and the average other day, with Newey-West standard errors, is {numbers['sp_daily']['1950 to 2025']['t_diff']:.1f} from 1950 to 2025, {numbers['sp_daily']['1950 to 1989']['t_diff']:.1f} from 1950 to 1989 and {numbers['sp_daily']['1990 to 2025']['t_diff']:.1f} from 1990 to 2025.",
        ],
        source=SOURCE_SP,
    )

    # --- the long view: French's US market per decade ---
    us_marked = mark(market.index)
    us = pd.DataFrame({"r": market, "m": us_marked}).dropna()
    decade = us.index.year // 10 * 10
    by_decade = us.groupby([decade, "m"])["r"].mean().unstack()
    labels = [f"{d}s" for d in by_decade.index[:-1]] + ["2020 to 2025"]
    labels[0] = "1926 to 1929"
    numbers["french"] = {
        "window_decade": dict(zip(labels, by_decade[1.0].round(5).tolist())),
        "other_decade": dict(zip(labels, by_decade[0.0].round(5).tolist())),
    }
    for start, end in [("1926", "2025"), ("1926", "1949"), ("1950", "1989"), ("1990", "2025")]:
        numbers["french"][f"{start} to {end}"] = effect(us["r"].loc[start:end], us["m"].loc[start:end])
    us_windows = windows(market)
    numbers["french"]["windows"] = {"count": len(us_windows), "mean": us_windows.mean(), "up": float((us_windows > 0).mean())}
    out["scr-decades"] = chart(
        "bar", "The Santa Claus window and other days in the US stock market", labels,
        [{"name": "Santa Claus window", "data": values(by_decade[1.0], 5)}, {"name": "Other days", "data": values(by_decade[0.0], 5)}],
        subtitle="Average daily return of the US stock market on the last five trading days of December and the first two of January, and on all other trading days, with dividends, per decade, July 1926 to December 2025",
        note=[
            "Each decade has about 70 window days, ten windows of seven, so one year's rally or sell-off moves a decade's average by several hundredths of a percentage point. The 2020 to 2025 bar holds five windows.",
            "The market is French's value-weighted portfolio of all US shares on the NYSE, AMEX and NASDAQ, with dividends. The last five December days of 2025 count as neither, since their January is outside the data.",
            f"The t-statistic of the difference between window days and other days, with Newey-West standard errors, is {numbers['french']['1926 to 2025']['t_diff']:.1f} from 1926 to 2025, {numbers['french']['1950 to 1989']['t_diff']:.1f} from 1950 to 1989 and {numbers['french']['1990 to 2025']['t_diff']:.1f} from 1990 to 2025.",
        ],
        source=SOURCE_FRENCH,
    )

    # --- a rule that holds the market only in the window, with Treasury bills on all other days ---
    in_window = us_marked.fillna(0)
    frame = pd.DataFrame({"r": market, "rf": bills, "m": in_window}).dropna()
    rule = pd.Series(np.where(frame["m"] == 1, frame["r"], frame["rf"]), index=frame.index)
    numbers["rule"] = {}
    for start, end in [("1926", "2025"), ("1950", "1989"), ("1990", "2025")]:
        part = frame.loc[start:end]
        held, timed, cash = per_year(part["r"]), per_year(rule.loc[start:end]), per_year(part["rf"])
        numbers["rule"][f"{start} to {end}"] = {
            "held": held, "rule": timed, "bills": cash,
            "break_even_vs_bills": float(((1 + timed) / (1 + cash)) ** (1 / 2) - 1),
        }

    # --- which of the seven days carried the window ---
    by_day = {}
    for year, days in window_days(sp.index).items():
        by_day[year] = sp.loc[days].values
    by_day = pd.DataFrame(by_day, index=DAYS).T
    numbers["days"] = {}
    series = []
    for start, end in [(1950, 1989), (1990, 2024)]:
        part = by_day.loc[start:end]
        numbers["days"][f"{start} to {end}"] = {"mean": part.mean().round(5).to_dict(), "up": (part > 0).mean().round(3).to_dict()}
        series.append({"name": f"{start} to {end}", "data": values(part.mean(), 5)})
    smb = pd.DataFrame({"r": factors["SMB"], "m": us_marked}).dropna()
    numbers["small_minus_big"] = {f"{a} to {b}": effect(smb["r"].loc[a:b], smb["m"].loc[a:b]) for a, b in [("1926", "2025"), ("1926", "1989"), ("1990", "2025")]}
    out["scr-days"] = chart(
        "bar", "The S&P 500 on each day of the Santa Claus window", DAYS, series,
        subtitle="Average price return of the S&P 500 on each of the last five trading days of December and the first two of January, windows from December 1950 to January 1990 and from December 1990 to January 2025",
        note=[
            "Each bar averages 35 to 40 days, one per year, so a single large day moves it by about a tenth of a percentage point.",
            "The first trading day of January is usually 2 January, or 3 or 4 January after a weekend.",
            f"For French's small-minus-big factor the t-statistic of the difference between window days and other days is {numbers['small_minus_big']['1926 to 1989']['t_diff']:.1f} from 1926 to 1989 and {numbers['small_minus_big']['1990 to 2025']['t_diff']:.1f} from 1990 to 2025.",
        ],
        source=SOURCE_SP,
    )

    # --- twelve markets, windows of December 1999 to January 2025 ---
    table = {}
    for ticker in MARKETS:
        prices = clean_close(close[ticker]).loc["1999-11-01":]
        returns = prices.pct_change().dropna()
        marked = mark(returns.index)
        result = effect(returns.loc["1999-12-01":"2025"], marked.loc["1999-12-01":"2025"])
        own = windows(returns).loc[1999:2024]
        result.update({"windows": len(own), "window_mean": float(own.mean()), "window_up": float((own > 0).mean())})
        # before and after January 2014, where the data of Nippani, Washer and Johnson (2015) ended
        for name, start, end in [("to_2013", "1999-12-01", "2013"), ("from_2014", "2014", "2025")]:
            part = effect(returns.loc[start:end], marked.loc[start:end])
            result.update({f"gap_{name}": part["window"] - part["other"], f"t_{name}": part["t_diff"]})
        table[MARKETS[ticker]] = result
    markets = pd.DataFrame(table).T
    gap = markets["window"] - markets["other"]
    numbers["markets"] = {
        "table": markets.round(5).to_dict("index"),
        "higher": int((gap > 0).sum()), "median_gap": float(gap.median()), "t_above_2": markets.index[markets["t_diff"] > 2].tolist(),
        "halves": {name: {"higher": int((markets[f"gap_{name}"] > 0).sum()), "median_gap": float(markets[f"gap_{name}"].median()), "t_above_2": markets.index[markets[f"t_{name}"] > 2].tolist()} for name in ["to_2013", "from_2014"]},
    }
    out["scr-markets"] = chart(
        "bar", "The Santa Claus window and other days in twelve stock markets", list(markets.index),
        [{"name": "Santa Claus window", "data": values(markets["window"], 5)}, {"name": "Other days", "data": values(markets["other"], 5)}],
        subtitle="Average daily price return of twelve stock indices on the last five trading days of December and the first two of January, and on all other trading days, December 1999 to December 2025, each in its own currency",
        note=[
            f"The window averaged more than the other days in {int((gap > 0).sum())} of the 12 indices, by a median {gap.median() * 100:.2f} percentage points a day. The t-statistic of the difference, with Newey-West standard errors, is above 2 in {len(numbers['markets']['t_above_2'])} of them: {', '.join(numbers['markets']['t_above_2'])}.",
            f"Up to the end of 2013 the window led in {numbers['markets']['halves']['to_2013']['higher']} of the 12, by a median {numbers['markets']['halves']['to_2013']['median_gap'] * 100:.2f} percentage points a day; from 2014 to 2025 it led in {numbers['markets']['halves']['from_2014']['higher']}, with a median of {numbers['markets']['halves']['from_2014']['median_gap'] * 100:.2f}. After 2013 the t-statistic is above 2 only for the {' and '.join(numbers['markets']['halves']['from_2014']['t_above_2'])}.",
            "Each index has 26 windows. Days on which an index didn't move from the previous close, mostly local holidays, are left out. The DAX is a performance index with dividends reinvested; the other eleven are price indices.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- if Santa Claus should fail to call: the rest of the next year ---
    rest = {}
    for year, days in window_days(sp.index).items():
        following = sp.loc[str(year + 1)]
        rest[year] = float((1 + following.loc[following.index > days[-1]]).prod() - 1)
    signal = pd.DataFrame({"window": sp_windows, "rest": pd.Series(rest)})
    down, up = signal[signal["window"] < 0], signal[signal["window"] >= 0]
    numbers["signal"] = {
        "down_count": len(down), "rest_after_down": float(down["rest"].mean()), "rest_after_up": float(up["rest"].mean()),
        "median_after_down": float(down["rest"].median()), "median_after_up": float(up["rest"].median()),
        "negative_after_down": int((down["rest"] < 0).sum()), "negative_after_up": int((up["rest"] < 0).sum()), "up_count": len(up),
        "correlation": float(signal.corr().iloc[0, 1]),
        "down_years": down.round(4).to_dict("index"),
    }
    points = [{"name": f"{year}/{str(year + 1)[2:]}", "x": round(row.window, 5), "y": round(row.rest, 5)} for year, row in signal.iterrows()]
    out["scr-signal"] = {
        "type": "scatter", "title": "The Santa Claus window and the rest of the following year in the S&P 500",
        "xname": "Window return", "yname": "Rest of the following year", "xformat": "percent", "yformat": "percent",
        "labels": False, "highlight": [i for i, (year, row) in enumerate(signal.iterrows()) if row.window < 0],
        "lines": [{"axis": "x", "value": 0}, {"axis": "y", "value": 0}],
        "points": points,
        "subtitle": "Price return of the S&P 500 over each Santa Claus window and from its last day to the end of that January's year, windows from December 1950 to January 2025; windows with a loss in orange",
        "note": [
            f"After the {len(down)} windows with a loss the rest of the year returned {down['rest'].mean():.1%} on average and fell in {int((down['rest'] < 0).sum())} of them; after the {len(up)} others it returned {up['rest'].mean():.1%} and fell in {int((up['rest'] < 0).sum())}. The correlation between the two returns is {signal.corr().iloc[0, 1]:.2f}.",
            "Hover a point for its year: 2007/08 is the window of December 2007 and January 2008, with the rest of 2008 on the vertical axis.",
        ],
        "source": SOURCE_SP,
    }
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
