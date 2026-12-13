"""The charts of /articles/sell-in-may.

Writes assets/data/article-charts/sell-in-may.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, which has the long histories (FMP key from the environment, never
written); Robert Shiller's data and Kenneth French's factors come through the Finance Toolkit without a key.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sell-in-may.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "sell-in-may"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (month-end prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_SHILLER = "Robert Shiller, U.S. stock market data (S&P Composite, monthly), data to December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE) via Yahoo Finance, month-end prices, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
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
# Bouman and Jacobsen's AER article appeared in November 2002; their data ran from 1970 to 1998
AFTER_PUBLICATION = (2003, 2025)
# the two months Maberly and Pierce (2004) singled out
OUTLIERS = [pd.Period("1987-10", "M"), pd.Period("1998-08", "M")]
SWITCH_COST = 0.0025


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def is_winter(index) -> np.ndarray:
    return (index.month >= 11) | (index.month <= 4)


def halves(returns: pd.Series) -> tuple[pd.Series, pd.Series]:
    """Compounded returns of each November to April (labelled by the year it ends) and each May to October."""
    winter_mask = is_winter(returns.index)
    winter = returns[winter_mask]
    winter_year = np.where(winter.index.month >= 11, winter.index.year + 1, winter.index.year)
    winter_half = (1 + winter).groupby(winter_year).prod() - 1
    winter_half = winter_half[winter.groupby(winter_year).count() == 6]
    summer = returns[~winter_mask]
    summer_half = (1 + summer).groupby(summer.index.year).prod() - 1
    summer_half = summer_half[summer.groupby(summer.index.year).count() == 6]
    return winter_half, summer_half


def welch_t(a: pd.Series, b: pd.Series) -> float:
    """The t-value of the difference between two averages."""
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def stats(returns: pd.Series, cash: pd.Series) -> dict:
    growth = (1 + returns).cumprod()
    excess = returns - cash
    years = len(returns) / 12
    return {
        "return": growth.iloc[-1] ** (1 / years) - 1,
        "volatility": returns.std() * np.sqrt(12),
        "sharpe": excess.mean() / excess.std() * np.sqrt(12),
        "max_fall": (growth / growth.cummax() - 1).min(),
        "growth": growth,
    }


def charts() -> dict:
    out = {}
    numbers = {}

    # --- the data ---
    toolkit = Toolkit(list(MARKETS), api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="1920-01-01", end_date="2025-12-31", enforce_source="YahooFinance")
    close = toolkit.get_historical_data(period="monthly")["Close"][list(MARKETS)]
    index_returns = close.pct_change().loc[:"2025-12"]

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller_returns = shiller["Price"].pct_change().loc[:"2025-12"]

    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]
    month = factors.index.asfreq("M")
    market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
    bills = (1 + factors["RF"]).groupby(month).prod() - 1

    # --- the S&P 500: November to April against May to October, 1950 to 2025 ---
    sp = index_returns["^GSPC"].loc["1949-11":"2025-12"]
    winter, summer = halves(sp)
    winter, summer = winter.loc[1950:2025], summer.loc[1950:2025]
    sp_calendar = sp.loc["1950-01":"2025-12"]
    by_month = sp_calendar.groupby(sp_calendar.index.month).mean()
    winter_only = (1 + sp_calendar.where(is_winter(sp_calendar.index), 0)).cumprod()
    summer_only = (1 + sp_calendar.where(~is_winter(sp_calendar.index), 0)).cumprod()
    years = len(sp_calendar) / 12
    # with the two months Maberly and Pierce singled out set to zero
    sp_clean = sp.copy()
    sp_clean.loc[OUTLIERS] = 0
    winter_clean, summer_clean = halves(sp_clean)
    winter_clean, summer_clean = winter_clean.loc[1950:2025], summer_clean.loc[1950:2025]
    numbers["outliers"] = {"summer": summer_clean.mean(), "t": welch_t(winter_clean, summer_clean)}
    numbers["sp"] = {
        "winters": len(winter), "summers": len(summer),
        "winter": winter.mean(), "summer": summer.mean(), "t": welch_t(winter, summer),
        "winter_beat_summer": (winter.values > summer.values).mean(),
        "winter_median": winter.median(), "summer_median": summer.median(),
        "summer_below_zero": (summer < 0).mean(), "winter_below_zero": (winter < 0).mean(),
        "winter_only_end": winter_only.iloc[-1], "summer_only_end": summer_only.iloc[-1],
        "winter_only_cagr": winter_only.iloc[-1] ** (1 / years) - 1, "summer_only_cagr": summer_only.iloc[-1] ** (1 / years) - 1,
        "by_month": by_month.round(4).tolist(), "average_month": sp_calendar.mean(),
        "best_summers": summer.nlargest(3).round(4).to_dict(),
    }
    out["sim-halves"] = {
        "type": "tabs",
        "title": "The S&P 500 from November to April and from May to October",
        "subtitle": "Average price return of the S&P 500 in each calendar month, and the value of one dollar held in the index only from November to April or only from May to October, January 1950 to December 2025",
        "note": [
            f"Compounded per half-year, the {len(winter)} winters from November 1949 to April 2025 returned {winter.mean():.1%} on average and the {len(summer)} summers from May 1950 to October 2025 {summer.mean():.1%}. The t-value of the difference is {welch_t(winter, summer):.1f}. The winter beat the summer that followed it in {(winter.values > summer.values).mean():.0%} of years. With October 1987 and August 1998 set to zero the average summer is {summer_clean.mean():.1%} and the t-value {welch_t(winter_clean, summer_clean):.1f}.",
            "Returns are month-end price changes without dividends. In the second tab the dollar earns nothing in the months it is out of the index, so the two lines show where the price gains came from, not a strategy.",
        ],
        "source": SOURCE_SP,
        "tabs": [
            tab("Per month", chart("bar", "Average return per month", MONTHS, [{"name": "S&P 500", "data": values(by_month, 4)}])),
            tab("Growth of one dollar", chart(
                "line", "Value of one dollar", [str(p) for p in sp_calendar.index],
                [{"name": "November to April", "data": values(winter_only, 3)}, {"name": "May to October", "data": values(summer_only, 3)}],
                fmt="price", log=True,
            )),
        ],
    }

    # --- the long view: Shiller's data per decade and before and after 1950 ---
    sh = shiller_returns.loc["1871-11":"2025-12"]
    sh_winter, sh_summer = halves(sh)
    sh_winter, sh_summer = sh_winter.loc[1872:2025], sh_summer.loc[1872:2025]
    sh_gap = sh_winter - sh_summer
    by_decade = sh_gap.groupby(sh_gap.index // 10 * 10).mean()
    labels = ["1872 to 1879"] + [f"{d}s" for d in by_decade.index[1:-1]] + ["2020 to 2025"]
    periods = {}
    for start, end in [(1872, 1949), (1950, 2025), (1872, 1969), (1970, 1998), (1999, 2025)]:
        w, s = sh_winter.loc[start:end], sh_summer.loc[start:end]
        periods[f"{start} to {end}"] = {"winter": w.mean(), "summer": s.mean(), "t": welch_t(w, s), "winter_beat": (w.values > s.values).mean(), "n": len(w)}
    numbers["shiller"] = {"periods": periods, "by_decade": dict(zip(labels, by_decade.round(4).tolist())),
                          "decades_positive_before_1950": int((by_decade.loc[:1940] > 0).sum()), "decades_before_1950": int(len(by_decade.loc[:1940])),
                          "decades_positive_from_1950": int((by_decade.loc[1950:] > 0).sum()), "decades_from_1950": int(len(by_decade.loc[1950:]))}
    split = ["1872 to 1949", "1950 to 2025"]
    out["sim-decades"] = {
        "type": "tabs",
        "title": "November to April minus May to October since 1872",
        "subtitle": "Average return of the S&P Composite index from November to April minus the return of the following May to October, per decade and before and after 1950, winters of 1872 to 2025",
        "note": [
            f"Before 1950: {periods['1872 to 1949']['n']} years, November to April {periods['1872 to 1949']['winter']:.1%} and May to October {periods['1872 to 1949']['summer']:.1%} on average, a t-value of {periods['1872 to 1949']['t']:.1f}. From 1950: {periods['1950 to 2025']['n']} years, {periods['1950 to 2025']['winter']:.1%} and {periods['1950 to 2025']['summer']:.1%}, a t-value of {periods['1950 to 2025']['t']:.1f}.",
            "Shiller's prices are monthly averages of daily closes, not month-end prices, which smooths each half-year a little. From 1950 they give nearly the same averages as the month-end prices of the S&P 500 in the chart above.",
        ],
        "source": SOURCE_SHILLER,
        "tabs": [
            tab("Per decade", chart("bar", "Winter minus summer per decade", labels, [{"name": "S&P Composite", "data": values(by_decade, 4)}])),
            tab("Before and after 1950", chart("bar", "Average half-year return", split, [
                {"name": "November to April", "data": values([periods[p]["winter"] for p in split], 4)},
                {"name": "May to October", "data": values([periods[p]["summer"] for p in split], 4)},
            ])),
        ],
    }

    # --- twelve markets after Bouman and Jacobsen's article ---
    start, end = AFTER_PUBLICATION
    table, gaps = {}, {}
    for ticker, name in MARKETS.items():
        r = index_returns[ticker].loc[f"{start - 1}-11":f"{end}-12"]
        w, s = halves(r)
        w, s = w.loc[start:end], s.loc[start:end]
        gaps[name] = w - s
        table[name] = {"winter": w.mean(), "summer": s.mean(), "gap": w.mean() - s.mean(), "t": welch_t(w, s), "n": len(w), "winter_beat": (w.values > s.values).mean()}
    table = pd.DataFrame(table).T
    # the twelve markets as one average per year, because they move together
    mean_gap = pd.DataFrame(gaps).mean(axis=1)
    mean_gap_t = mean_gap.mean() / (mean_gap.std() / np.sqrt(len(mean_gap)))
    numbers["markets_mean"] = {"winter": table["winter"].mean(), "summer": table["summer"].mean(), "t": mean_gap_t,
                               "summer_ahead_in_last_year": int((pd.DataFrame(gaps).loc[end] < 0).sum())}
    numbers["markets"] = table.round(4).to_dict(orient="index")
    numbers["markets_winter_ahead"] = int((table["gap"] > 0).sum())
    numbers["markets_median_gap"] = table["gap"].median()
    numbers["markets_t_above_2"] = int((table["t"] > 2).sum())
    out["sim-markets"] = chart(
        "bar",
        "November to April and May to October in twelve stock markets",
        list(table.index),
        [{"name": "November to April", "data": values(table["winter"], 4)}, {"name": "May to October", "data": values(table["summer"], 4)}],
        subtitle=f"Average price return of twelve stock indices from November to April and from May to October, winters ending in {start} to {end} and summers of {start} to {end}, each in its own currency",
        note=[
            f"The winter came out ahead in {int((table['gap'] > 0).sum())} of the 12 indices, with a median gap of {table['gap'].median():.1%} per half-year. The t-value of the difference is above 2 in {int((table['t'] > 2).sum())} of them; with {int(table['n'].iloc[0])} years per market the single gaps are hard to tell apart from chance. For the average of the twelve, {table['winter'].mean():.1%} against {table['summer'].mean():.1%}, the t-value of the gap per year is {mean_gap_t:.1f}.",
            "The DAX is a performance index with dividends reinvested; the other eleven are price indices without dividends. Dividends add a similar amount to both halves of the year.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- the strategy: the US market from November to April, Treasury bills from May to October ---
    m, f = market.loc["1950-01":"2025-12"], bills.loc["1950-01":"2025-12"]
    winter_mask = is_winter(m.index)
    switch = pd.Series(np.where(winter_mask, m, f), index=m.index)
    switch_after_costs = switch - np.where((m.index.month == 11) | (m.index.month == 5), SWITCH_COST, 0)
    hold, rotate, rotate_costs = stats(m, f), stats(switch, f), stats(switch_after_costs, f)
    us_winter, us_summer = halves(m.loc["1949-11":])
    _, bill_summer = halves(f)
    early_m, early_f = market.loc["1926-07":"1949-12"], bills.loc["1926-07":"1949-12"]
    early_switch = pd.Series(np.where(is_winter(early_m.index), early_m, early_f), index=early_m.index)
    early_hold, early_rotate = stats(early_m, early_f), stats(early_switch, early_f)

    numbers["strategy"] = {
        k: {kk: vv for kk, vv in v.items() if kk != "growth"} | {"end": v["growth"].iloc[-1]}
        for k, v in {"hold": hold, "rotate": rotate, "rotate_costs": rotate_costs, "early_hold": early_hold, "early_rotate": early_rotate}.items()
    }
    numbers["strategy"]["us_summer"] = us_summer.loc[1950:2025].mean()
    numbers["strategy"]["bill_summer"] = bill_summer.loc[1950:2025].mean()
    numbers["strategy"]["summer_beat_bills"] = (us_summer.loc[1950:2025].values > bill_summer.loc[1950:2025].values).mean()
    numbers["strategy"]["us_winter"] = us_winter.loc[1950:2025].mean()

    x = [str(p) for p in m.index]
    out["sim-strategy"] = {
        "type": "tabs",
        "title": "Selling in May against holding the US market",
        "subtitle": "Value of one dollar in the US stock market held all year, or held from November to April and in one-month Treasury bills from May to October, with dividends and interest reinvested, before costs, and the fall of each below its earlier high, January 1950 to December 2025",
        "note": [
            f"Held all year the dollar grew {hold['return']:.1%} a year with a volatility of {hold['volatility']:.1%}, a Sharpe ratio of {hold['sharpe']:.2f} and a largest fall of {-hold['max_fall']:.1%}. Selling in May gave {rotate['return']:.1%} a year, a volatility of {rotate['volatility']:.1%}, a Sharpe ratio of {rotate['sharpe']:.2f} and a largest fall of {-rotate['max_fall']:.1%}.",
            f"With a cost of {SWITCH_COST:.2%} at each of the two switches a year, selling in May gave {rotate_costs['return']:.1%} a year. The Sharpe ratio is the return above Treasury bills divided by its volatility, per year.",
            "The market is French's value-weighted portfolio of all US shares on the NYSE, AMEX and NASDAQ, with dividends.",
        ],
        "source": SOURCE_FRENCH,
        "tabs": [
            tab("Growth of one dollar", chart("line", "Value of one dollar", x, [
                {"name": "Held all year", "data": values(hold["growth"], 2)},
                {"name": "Sell in May", "data": values(rotate["growth"], 2)},
            ], fmt="price", log=True)),
            tab("Fall from the high", chart("line", "Fall below the earlier high", x, [
                {"name": "Held all year", "data": values(hold["growth"] / hold["growth"].cummax() - 1, 4)},
                {"name": "Sell in May", "data": values(rotate["growth"] / rotate["growth"].cummax() - 1, 4)},
            ])),
        ],
    }
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
