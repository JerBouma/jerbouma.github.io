"""The charts of /articles/january-effect.

Writes assets/data/article-charts/january-effect.json and nothing else. Index prices come through
the Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start much
later; Kenneth French's size portfolios come through the Finance Toolkit as well. No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/january-effect.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "january-effect"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (month-end prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_SIZE = "Kenneth French Data Library, portfolios formed on size (daily), data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (FTSE Russell, Deutsche Börse, Nikkei, Euronext, Hang Seng Indexes, S&P Dow Jones Indices) via Yahoo Finance, month-end prices, data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# Rozeff and Kinney's article appeared in the Journal of Financial Economics of October 1976
SPLIT_BEFORE = ("1927", "1976")
SPLIT_AFTER = ("1977", "2025")
MARKETS = {
    "^GSPC": "S&P 500",
    "^RUT": "Russell 2000",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^AXJO": "S&P/ASX 200",
}
SORT = (
    "French sorts all shares on the NYSE, AMEX and NASDAQ on market value at the end of each June, with the "
    "breakpoints of the tenths taken from NYSE shares. The smallest tenth therefore holds many more, and much smaller, "
    "companies than the largest. The portfolios are value-weighted and their returns include dividends, before costs."
)


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def monthly(daily):
    """Daily returns compounded into calendar months."""
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def t_value(returns: pd.Series) -> float:
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


def january(returns: pd.Series) -> pd.Series:
    return returns[returns.index.month == 1]


def other_months(returns: pd.Series) -> pd.Series:
    return returns[returns.index.month != 1]


ORDINAL = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth", 11: "eleventh", 12: "twelfth"}


def welch_t(a: pd.Series, b: pd.Series) -> float:
    """The t-value of the difference between two averages."""
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def charts() -> dict:
    out = {}

    # --- the data: month-end index prices and French's daily size portfolios, to 31 December 2025 ---
    toolkit = Toolkit(list(MARKETS), start_date="1920-01-01", end_date="2025-12-31", enforce_source="YahooFinance")
    close = toolkit.get_historical_data(period="monthly")["Close"][list(MARKETS)]
    index_returns = close.pct_change().loc[:"2025-12"]

    size = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "Portfolios_Formed_on_ME_daily_CSV.zip")
    # the file holds the value-weighted returns first and the equal-weighted ones after them
    daily = size[~size.index.duplicated(keep="first")].loc[:"2025-12-31"]
    deciles = monthly(daily)
    smallest, largest = deciles["Lo 10"], deciles["Hi 10"]
    gap = smallest - largest

    # --- the S&P 500 per calendar month, and January minus the other months per decade ---
    sp = index_returns["^GSPC"].loc["1928-01":"2025-12"].dropna()
    by_month = sp.groupby(sp.index.month).mean()
    jan, rest = january(sp), other_months(sp)
    by_decade = sp.groupby(sp.index.year // 10 * 10).apply(lambda s: january(s).mean() - other_months(s).mean())
    by_decade.index = ["1928 to 1929"] + [f"{year}s" for year in by_decade.index[1:-1]] + ["2020 to 2025"]
    rank = int(by_month.rank(ascending=False)[1])
    out["je-sp500"] = {
        "type": "tabs",
        "title": "The S&P 500 in January",
        "subtitle": "Average price return of the S&P 500 in each calendar month, January 1928 to December 2025, and the average January return minus the average return of the other eleven months per decade",
        "note": [
            f"Over the {len(jan)} Januaries the S&P 500 rose {jan.mean():.1%} on average, against {rest.mean():.1%} in the average other month. The t-value of that difference is {welch_t(jan, rest):.1f}, below the usual bar of 2, so it could be chance. January ranks {ORDINAL[rank]} of the twelve months, behind July, December and April, and the index rose in {(jan > 0).mean():.0%} of Januaries.",
            "Returns are month-end price changes without dividends, which add about the same amount to every month and so leave the comparison between months unchanged.",
        ],
        "source": SOURCE_SP,
        "tabs": [
            tab("Per month", chart("bar", "Average return per month", MONTHS, [{"name": "S&P 500", "data": values(by_month, 4)}])),
            tab("January gap per decade", chart("bar", "January minus the other months", by_decade.index, [{"name": "S&P 500", "data": values(by_decade, 4)}])),
        ],
    }

    # --- the smallest and largest tenth of US shares per calendar month ---
    small_month = smallest.groupby(smallest.index.month).mean()
    large_month = largest.groupby(largest.index.month).mean()
    share = january(gap).sum() / gap.sum()
    out["je-size"] = chart(
        "bar",
        "Return per month of small and large US shares",
        MONTHS,
        [
            {"name": "Smallest tenth", "data": values(small_month, 4)},
            {"name": "Largest tenth", "data": values(large_month, 4)},
        ],
        subtitle="Average return in each calendar month of the smallest and the largest tenth of US shares by market value, July 1926 to December 2025",
        note=[
            SORT,
            f"In January the smallest tenth returned {january(smallest).mean():.1%} on average and the largest {january(largest).mean():.1%}. In the other eleven months the averages were {other_months(smallest).mean():.1%} and {other_months(largest).mean():.1%}. Summed over all months, January carries {share:.0%} of the gap between the two, because the other months together come to slightly below zero.",
        ],
        source=SOURCE_SIZE,
    )

    # --- the January gap per decade and before and after Rozeff and Kinney (1976) ---
    jan_gap = january(gap)
    gap_decade = jan_gap.groupby(jan_gap.index.year // 10 * 10).mean()
    gap_decade.index = ["1927 to 1929"] + [f"{year}s" for year in gap_decade.index[1:-1]] + ["2020 to 2025"]
    spans = {
        "1927 to 1976": SPLIT_BEFORE,
        "1977 to 2025": SPLIT_AFTER,
        "2000 to 2025": ("2000", "2025"),
        "2010 to 2025": ("2010", "2025"),
    }
    period_jan = {label: january(gap.loc[a:b]).mean() for label, (a, b) in spans.items()}
    period_rest = {label: other_months(gap.loc[f"{a}-01":b]).mean() for label, (a, b) in spans.items()}
    stats = {label: (len(january(gap.loc[a:b])), t_value(january(gap.loc[a:b])), (january(gap.loc[a:b]) > 0).mean()) for label, (a, b) in spans.items()}
    drop = welch_t(january(gap.loc["1927":"1976"]), january(gap.loc["1977":"2025"]))
    out["je-periods"] = {
        "type": "tabs",
        "title": "The January gap between small and large US shares",
        "subtitle": "Average January return of the smallest tenth of US shares by market value minus that of the largest tenth, per decade and before and after Rozeff and Kinney's article of October 1976, January 1927 to January 2025",
        "note": [
            SORT,
            "Before and after: " + "; ".join(f"{label}, {n} Januaries, a t-value of {t:.1f}, the smallest tenth ahead in {pos:.0%} of them" for label, (n, t, pos) in stats.items()) + f". The drop between the first two periods has a t-value of {drop:.1f}.",
            "The second tab also shows the average gap in the other eleven months of each period, which stays close to zero.",
        ],
        "source": SOURCE_SIZE,
        "tabs": [
            tab("Per decade", chart("bar", "January gap per decade", gap_decade.index, [{"name": "Smallest minus largest tenth", "data": values(gap_decade, 4)}])),
            tab(
                "Before and after 1976",
                chart(
                    "bar",
                    "Average gap per month",
                    list(spans),
                    [
                        {"name": "January", "data": values(pd.Series(period_jan), 4)},
                        {"name": "Other months", "data": values(pd.Series(period_rest), 4)},
                    ],
                ),
            ),
        ],
    }

    # --- January against the other months in eight indices, over each index's own history ---
    rows = {}
    for ticker, name in MARKETS.items():
        r = index_returns[ticker].dropna()
        if ticker in ("^GSPC", "^RUT"):
            r = r.loc["1988-01":]
        rows[name] = {
            "January": january(r).mean(),
            "Other months": other_months(r).mean(),
            "rank": int(r.groupby(r.index.month).mean().rank(ascending=False)[1]),
            "start": r.index[0],
            "n": len(january(r)),
            "t": welch_t(january(r), other_months(r)),
        }
    table = pd.DataFrame(rows).T
    small_gap = january((index_returns["^RUT"] - index_returns["^GSPC"]).loc["1988-01":"2025-12"]).mean()
    french_gap = january(gap.loc["1988-01":"2025-12"]).mean()
    labels = [f"{name} ({row['start'].year})" for name, row in table.iterrows()]
    out["je-markets"] = chart(
        "bar",
        "January in eight stock indices",
        labels,
        [
            {"name": "January", "data": values(table["January"], 4)},
            {"name": "Other months", "data": values(table["Other months"], 4)},
        ],
        subtitle="Average price return in January and in the average other month of eight stock indices, from the first full month of each index (year in brackets; the S&P 500 and the Russell 2000 both from January 1988) to December 2025",
        note=[
            "Where January ranks among the twelve calendar months: " + ", ".join(f"{name} {ORDINAL[int(row['rank'])]}" for name, row in table.iterrows()) + ".",
            "The t-value of January minus the other months, where 2 is the usual bar for a real difference: " + ", ".join(f"{name} {row['t']:.1f}".replace("-0.0", "0.0") for name, row in table.iterrows()) + ".",
            f"Each index is in its own currency and without dividends, and the histories are short, from {int(table['n'].min())} to {int(table['n'].max())} Januaries per index.",
            f"From January 1988 to December 2025 the Russell 2000 returned {abs(small_gap) * 100:.2f} percentage points less than the S&P 500 in the average January, while the smallest tenth of US shares in Kenneth French's data beat the largest by {french_gap:.1%}.",
        ],
        source=SOURCE_MARKETS,
    )

    # --- the gap day by day around the turn of the year ---
    days = daily["Lo 10"] - daily["Hi 10"]
    path = {}
    for year in range(1927, 2026):
        december = days.loc[f"{year - 1}-12"].tail(5)
        first = days.loc[f"{year}-01"].head(20)
        path[year] = pd.Series(list(december.values) + list(first.values), index=list(range(-5, 0)) + list(range(1, len(first) + 1)))
    path = pd.DataFrame(path).T
    labels_days = [f"Dec {d}" if d < 0 else f"Jan {d}" for d in path.columns]
    lines = []
    shares = []
    for label, (a, b) in {"1927 to 1976": SPLIT_BEFORE, "1977 to 2025": SPLIT_AFTER}.items():
        sub = path.loc[int(a):int(b)]
        cumulative = sub.mean().cumsum()
        lines.append({"name": label, "data": values(cumulative, 4)})
        shares.append((label, sub[[1, 2, 3, 4, 5]].sum(axis=1).mean() / sub[[d for d in sub.columns if d > 0]].sum(axis=1).mean()))
    out["je-days"] = chart(
        "line",
        "Small minus large US shares around the turn of the year",
        labels_days,
        lines,
        subtitle="Sum of the average daily return of the smallest tenth of US shares minus the largest tenth, from the fifth-last trading day of December to the 20th trading day of January, Januaries of 1927 to 1976 and of 1977 to 2025",
        note=[
            SORT,
            "Share of the January gap that came in the first five trading days: " + "; ".join(f"{label} {s:.0%}" for label, s in shares) + ". The days are counted in trading days, so Dec -1 is the last trading day of the year and Jan 1 the first of the new one.",
        ],
        source=SOURCE_SIZE,
    )

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n")
    for key, spec in data["charts"].items():
        print(key, json.dumps(spec.get("note", ""), ensure_ascii=False)[:900])


if __name__ == "__main__":
    main()
