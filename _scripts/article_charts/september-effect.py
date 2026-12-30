"""The charts of /articles/september-effect.

Writes assets/data/article-charts/september-effect.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start
much later; Robert Shiller's data and Kenneth French's factors come through the Finance Toolkit as well. No key
is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/september-effect.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "september-effect"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (month-end prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_SHILLER = "Robert Shiller, U.S. stock market data (S&P Composite, monthly average prices), data to December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, TSX, FTSE Russell, Deutsche Börse, Euronext, SIX, BME, Nikkei, Hang Seng Indexes, Korea Exchange, BSE) via Yahoo Finance, month-end prices, data to 31 December 2025"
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
    "^AXJO": "S&P/ASX 200",
}
COST = 0.0025  # assumed cost per switch, at the end of August and at the end of September


def values(series, digits: int = 5) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def september(r: pd.Series) -> pd.Series:
    return r[r.index.month == 9]


def other_months(r: pd.Series) -> pd.Series:
    return r[r.index.month != 9]


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def worst_month_t(grid: np.ndarray) -> float:
    """The lowest t-value of one calendar month against the other eleven, for a years x months grid."""
    out = []
    for m in range(12):
        a, b = grid[:, m], np.delete(grid, m, axis=1).ravel()
        out.append((a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
    return min(out)


def ordinal(n: int) -> str:
    words = {1: "worst", 2: "second worst", 3: "third worst", 4: "fourth worst", 5: "fifth worst", 6: "sixth worst",
             7: "sixth best", 8: "fifth best", 9: "fourth best", 10: "third best", 11: "second best", 12: "best"}
    return words[n]


def charts() -> dict:
    out = {}

    toolkit = Toolkit(list(MARKETS), start_date="1920-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="monthly")["Close"][list(MARKETS)]
    index_returns = close.pct_change().loc[:"2025-12"]

    # --- the S&P 500 per calendar month, 1928 to 2025 ---
    sp = index_returns["^GSPC"].loc["1928-01":"2025-12"].dropna()
    by_month = sp.groupby(sp.index.month).mean()
    sep, rest = september(sp), other_months(sp)
    grid = sp.values.reshape(-1, 12)
    observed = worst_month_t(grid)
    rng = np.random.default_rng(7)
    shuffled = np.array([worst_month_t(np.array([rng.permutation(row) for row in grid])) for _ in range(5000)])
    share_as_bad = (shuffled <= observed).mean()
    without_1931 = september(sp.drop(pd.Period("1931-09", freq="M")))
    no_1930s = sp[(sp.index.year < 1930) | (sp.index.year >= 1940)]
    out["sep-months"] = chart(
        "bar",
        "The S&P 500 per calendar month",
        MONTHS,
        [{"name": "S&P 500", "data": values(by_month, 4)}],
        subtitle="Average price return of the S&P 500 in each calendar month, January 1928 to December 2025",
        note=[
            f"Over the {len(sep)} Septembers the S&P 500 fell {abs(sep.mean()):.1%} on average, against a rise of {rest.mean():.1%} in the average other month (t-value {welch_t(sep, rest):.1f}). It rose in {(sep > 0).mean():.0%} of Septembers and in {(rest > 0).mean():.0%} of the other months. The median September was {sep.median():.1%}, the median other month {rest.median():.1%}. February's average was slightly negative too ({by_month[2]:.1%}).",
            f"Picking the worst of twelve months always finds a weak one. To allow for that I shuffled the twelve monthly returns within each year 5,000 times and took the worst month each time: a month as weak against the others as September (t-value {observed:.1f}) came up in {share_as_bad:.1%} of the shuffles.",
            f"Without September 1931, when Britain left the gold standard and the index fell {abs(sp.loc['1931-09']):.0%}, the average September was {without_1931.mean():.1%}. Without the 1930s it was {september(no_1930s).mean():.1%}, against {other_months(no_1930s).mean():.1%} for the other months. Returns are month-end price changes without dividends.",
        ],
        source=SOURCE_SP,
    )

    # --- September minus the other months per decade, and before and after 2003 ---
    by_decade = sp.groupby(sp.index.year // 10 * 10).apply(lambda s: september(s).mean() - other_months(s).mean())
    counts = sp.groupby(sp.index.year // 10 * 10).apply(lambda s: len(september(s)))
    by_decade.index = ["1928 to 1929"] + [f"{y}s" for y in by_decade.index[1:-1]] + ["2020 to 2025"]
    spans = {"1928 to 2002": ("1928", "2002"), "2003 to 2025": ("2003", "2025")}
    span_sep = {k: september(sp.loc[a:b]).mean() for k, (a, b) in spans.items()}
    span_rest = {k: other_months(sp.loc[a:b]).mean() for k, (a, b) in spans.items()}
    span_t = {k: welch_t(september(sp.loc[a:b]), other_months(sp.loc[a:b])) for k, (a, b) in spans.items()}
    span_up = {k: (september(sp.loc[a:b]) > 0).mean() for k, (a, b) in spans.items()}
    out["sep-decades"] = {
        "type": "tabs",
        "title": "September against the other months",
        "subtitle": "Average September price return of the S&P 500 minus the average of the other eleven months per decade, and both averages before and after 2003, January 1928 to December 2025",
        "note": [
            f"The first and last bars hold only {counts.iloc[0]} and {counts.iloc[-1]} Septembers; the full decades hold ten each.",
            "Before and after Kamstra, Kramer and Levi's article in the American Economic Review of March 2003: " + "; ".join(f"{k}, September {span_sep[k]:.1%} against {span_rest[k]:.1%} (t-value {span_t[k]:.1f}), up in {span_up[k]:.0%} of Septembers" for k in spans) + ".",
        ],
        "source": SOURCE_SP,
        "tabs": [
            tab("Per decade", chart("bar", "September minus the other months", by_decade.index, [{"name": "S&P 500", "data": values(by_decade, 4)}])),
            tab(
                "Before and after 2003",
                chart(
                    "bar",
                    "Average return per month",
                    list(spans),
                    [{"name": "September", "data": values(pd.Series(span_sep), 4)}, {"name": "Other months", "data": values(pd.Series(span_rest), 4)}],
                ),
            ),
        ],
    }

    # --- Shiller's data before and after 1928, measured the same way ---
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    change = shiller["Price"].pct_change().loc["1871-02":"2025-12"]
    early, late = change.loc[:"1927-12"], change.loc["1928-01":]
    early_month = early.groupby(early.index.month).mean()
    late_month = late.groupby(late.index.month).mean()

    def autumn(r):
        pair = r[r.index.month.isin([9, 10])]
        others = r[~r.index.month.isin([9, 10])]
        return pair.mean(), others.mean(), welch_t(pair, others)

    ea, eo, et = autumn(early)
    la, lo, lt = autumn(late)
    out["sep-before"] = chart(
        "bar",
        "Shiller's S&P Composite per calendar month",
        MONTHS,
        [{"name": "1871 to 1927", "data": values(early_month, 4)}, {"name": "1928 to 2025", "data": values(late_month, 4)}],
        subtitle="Average monthly change of the S&P Composite price in Robert Shiller's data in each calendar month, February 1871 to December 1927 and January 1928 to December 2025",
        note=[
            "Shiller's prices are averages of the daily closes in each month, not month-end prices, so his September runs roughly from the middle of August to the middle of September, and part of a fall late in September shows up in October. The two periods are compared on that same measure only, never with the month-end figures of the S&P 500.",
            f"1871 to 1927: September {early_month[9]:.1%} against {other_months(early).mean():.1%} for the other months (t-value {welch_t(september(early), other_months(early)):.1f}), the {ordinal(int(early_month.rank()[9]))} of the twelve. September and October together {ea:.1%} against {eo:.1%} for the other ten months (t-value {et:.1f}).",
            f"1928 to 2025: September {late_month[9]:.1%}, the {ordinal(int(late_month.rank()[9]))}, after October. September and October together {la:.1%} against {lo:.1%} for the other ten months (t-value {lt:.1f}).",
        ],
        source=SOURCE_SHILLER,
    )

    # --- thirteen stock markets over the same years, 2000 to 2025 ---
    common = index_returns.loc["2000-01":"2025-12"]
    rows = {}
    for ticker, name in MARKETS.items():
        r = common[ticker].dropna()
        rows[name] = {
            "September": september(r).mean(),
            "Other months": other_months(r).mean(),
            "rank": int(r.groupby(r.index.month).mean().rank()[9]),
            "t": welch_t(september(r), other_months(r)),
        }
    table = pd.DataFrame(rows).T
    average = common[list(MARKETS)].mean(axis=1)
    falls = (september(common[list(MARKETS)]) < 0).sum(axis=1)
    asx = common["^AXJO"].dropna()
    asx_month = asx.groupby(asx.index.month).mean()
    out["sep-markets"] = chart(
        "bar",
        "September in thirteen stock markets",
        list(table.index),
        [{"name": "September", "data": values(table["September"], 4)}, {"name": "Other months", "data": values(table["Other months"], 4)}],
        subtitle="Average price return in September and in the average other month of thirteen stock indices, January 2000 to December 2025",
        note=[
            "Where September ranks among the twelve months, from the worst: " + ", ".join(f"{name} {int(row['rank'])}" for name, row in table.iterrows()) + ".",
            "The t-value of September minus the other months: " + ", ".join(f"{name} {row['t']:.1f}" for name, row in table.iterrows()) + f". The thirteen move together: in {int((falls >= 10).sum())} of the 26 Septembers at least ten of them fell. Their average, tested as one market, returned {september(average).mean():.1%} in September against {other_months(average).mean():.1%} in the other months (t-value {welch_t(september(average), other_months(average)):.1f}).",
            f"In Australia, where autumn begins in March, the S&P/ASX 200 returned {asx_month[3]:.1%} in the average March and {asx_month[9]:.1%} in the average September. Each index is in its own currency and without dividends, apart from the DAX, which reinvests them.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- September against Treasury bills, and the cost of acting on it ---
    factors = Toolkit(["SPY"], benchmark_ticker=None).performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
    month = factors.index.asfreq("M")
    market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
    bills = (1 + factors["RF"]).groupby(month).prod() - 1
    periods = {"1926 to 1949": ("1926", "1949"), "1950 to 2002": ("1950", "2002"), "2003 to 2025": ("2003", "2025"), "1926 to 2025": ("1926", "2025")}
    gap, gap_t, beat = {}, {}, {}
    for k, (a, b) in periods.items():
        d = september(market.loc[a:b]) - september(bills.loc[a:b])
        gap[k], gap_t[k], beat[k] = d.mean(), d.mean() / (d.std() / np.sqrt(len(d))), (d > 0).mean()

    def per_year(x):
        return (1 + x).prod() ** (12 / len(x)) - 1

    strategy = {}
    for k, (a, b) in {"1926 to 2025": ("1926", "2025"), "1950 to 2025": ("1950", "2025"), "2003 to 2025": ("2003", "2025")}.items():
        m, r = market.loc[a:b], bills.loc[a:b]
        skip = pd.Series(np.where(m.index.month == 9, r, m), index=m.index)
        costs = skip - np.where(m.index.month.isin([9, 10]), COST, 0)
        strategy[k] = {"Held all year": per_year(m), "Bills in September": per_year(skip), "Bills in September after costs": per_year(costs)}
    strategy = pd.DataFrame(strategy).T
    out["sep-cash"] = {
        "type": "tabs",
        "title": "September against cash",
        "subtitle": "Average September return of the US stock market minus one-month Treasury bills per period, and the return per year of holding the market all year or holding bills in September, July 1926 to December 2025",
        "note": [
            "Per period, the September gap against bills: " + "; ".join(f"{k} t-value {gap_t[k]:.1f}, the market ahead in {beat[k]:.0%} of Septembers" for k in periods) + ".",
            f"The cost of {COST:.2%} per switch, out of the market at the end of August and back in at the end of September, is an assumption, not a measured cost, and taxes are left out. September was chosen after looking at the data, so the rule's record before costs is a best case.",
            "French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends; the bills are one-month Treasury bills. Daily returns are compounded into months; the first period starts in July 1926.",
        ],
        "source": SOURCE_FRENCH,
        "tabs": [
            tab("September minus bills", chart("bar", "September return minus bills", list(periods), [{"name": "US market minus bills", "data": values(pd.Series(gap), 4)}])),
            tab(
                "Return per year",
                chart(
                    "bar",
                    "Return per year",
                    list(strategy.index),
                    [{"name": col, "data": values(strategy[col], 4)} for col in strategy.columns],
                ),
            ),
        ],
    }
    print(table.round(4))
    print(strategy.round(4))
    print(gap, gap_t, beat)
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n")
    for key, spec in data["charts"].items():
        print(key, json.dumps(spec.get("note", ""), ensure_ascii=False)[:1500])


if __name__ == "__main__":
    main()
