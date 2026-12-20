"""The charts of /articles/dogs-of-the-dow.

Writes assets/data/article-charts/dogs-of-the-dow.json and nothing else. Everything comes through the Finance Toolkit:

- the members of the Dow Jones Industrial Average at the end of every year from 1999 (`Discovery.get_index_constituents`,
  which rebuilds past members from the dated index changes, recorded from 1994);
- the daily closes, adjusted closes and dividends of every member and of DIA, the Dow fund, from Yahoo Finance
  (`enforce_source="YahooFinance"`), with FinancialModelingPrep for Walgreens, which Yahoo no longer has.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dogs-of-the-dow.py

The rule: at the last trading day of each year, rank the members by dividend yield and hold the ten highest at equal
weights for the next calendar year. The yield is the regular dividend over the closing price: the latest payment of the
year times the number of payments in the year, leaving out payments more than twice the usual one (special dividends
and spin-offs that the price history books as dividends). DuPont (DD) is left out before its 2017 merger with Dow,
because its dividends and prices before the merger are on different share bases in the data (a yield of 11% at the
end of 2008). The old Alcoa trades under AA in the data (HWM holds the later Howmet history). General Motors (to
2009), Kodak (to 2004) and the old AT&T Corp (to 2004) have no prices: they are left out of the dogs and of the
average of all members.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dogs-of-the-dow"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("DOT_CACHE", "/root/.cache/website-tools/dogs-of-the-dow"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "Dow members via FinancialModelingPrep; daily prices and dividends via Yahoo Finance; data to 31 December 2025"
FIRST, LAST = 2000, 2025
RENAMED = {"DWDP": "DD", "HWM": "AA"}  # DowDuPont trades as DD, the old Alcoa as AA


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def cagr(returns):
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def members():
    path = CACHE / "members.json"
    if not path.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=KEY)
        data = {y: list(discovery.get_index_constituents("Dow Jones", date=f"{y}-12-31").index) for y in range(FIRST - 1, LAST)}
        path.write_text(json.dumps(data))
    return {int(k): v for k, v in json.loads(path.read_text()).items()}


def prices(tickers):
    path = CACHE / "prices.pkl"
    if not path.exists():
        from financetoolkit import Toolkit

        yahoo = Toolkit(tickers, api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance", progress_bar=False)
        data = yahoo.get_historical_data(period="daily")[["Close", "Adj Close", "Dividends"]]
        walgreens = Toolkit(["WBA"], api_key=KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
        extra = walgreens.get_historical_data(period="daily")[["Close", "Adj Close", "Dividends"]]
        frames = {}
        for field in ["Close", "Adj Close", "Dividends"]:
            walgreens_field = extra[field] if isinstance(extra[field], pd.Series) else extra[field]["WBA"]
            frame = data[field].drop(columns=["WBA"], errors="ignore").join(walgreens_field.rename("WBA"), how="outer")
            frame.index = frame.index.to_timestamp() if hasattr(frame.index, "to_timestamp") else frame.index
            frames[field] = frame
        pd.to_pickle(frames, path)
    return pd.read_pickle(path)


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    held = members()
    tickers = sorted({RENAMED.get(t, t) for names in held.values() for t in names} | {"DIA"})
    data = prices(tickers)
    close = data["Close"].replace(0, np.nan)
    adjusted = data["Adj Close"]
    dividends = data["Dividends"].fillna(0)

    def last_close(ticker, year):
        series = close[ticker].loc[: f"{year}-12-31"].dropna()
        return series.iloc[-1] if len(series) and series.index[-1].year == year else np.nan

    def regular_rate(ticker, year):
        """The regular dividend a year: the latest payment times the number of payments in the year, without one-offs."""
        end = pd.Timestamp(f"{year}-12-31")
        paid = dividends[ticker].loc[end - pd.DateOffset(years=3) : end]
        paid = paid[paid > 0]
        if paid.empty:
            return 0.0
        values = paid.values
        regular = [v <= 2 * np.median(values[max(0, i - 8) : i] if i else values[:8]) for i, v in enumerate(values)]
        in_year = (paid.index > end - pd.DateOffset(years=1)) & np.array(regular)
        return in_year.sum() * paid[in_year].iloc[-1] if in_year.any() else 0.0

    def trailing_rate(ticker, year):
        """Everything booked as a dividend in the year, one-offs included (the Toolkit's trailing yield)."""
        end = pd.Timestamp(f"{year}-12-31")
        return dividends[ticker].loc[end - pd.DateOffset(years=1) + pd.Timedelta(days=1) : end].sum()

    def total_return(ticker, year):
        series = adjusted[ticker].dropna()
        start, end = series.loc[: f"{year - 1}-12-31"], series.loc[: f"{year}-12-31"]
        if start.empty or start.index[-1].year != year - 1 or end.index[-1].year != year:
            return np.nan
        return end.iloc[-1] / start.iloc[-1] - 1

    def run(rate=regular_rate, size=10):
        rows = {}
        for year in range(FIRST, LAST + 1):
            names = [t if (t == "HWM" and year - 1 >= 2016) else RENAMED.get(t, t) for t in held[year - 1]]
            names = [t for t in names if not (t == "DD" and year - 1 < 2017) and t in close.columns]
            yields = {t: rate(t, year - 1) / last_close(t, year - 1) for t in names}
            yields = {t: v for t, v in yields.items() if pd.notna(v) and pd.notna(total_return(t, year))}
            dogs = sorted(yields, key=yields.get, reverse=True)[:size]
            rows[year] = {
                "Dogs": np.mean([total_return(t, year) for t in dogs]),
                "All": np.mean([total_return(t, year) for t in yields]),
                "Fund": total_return("DIA", year),
                "Dogs before": np.nanmean([total_return(t, year - 1) for t in dogs]),
                "All before": np.nanmean([total_return(t, year - 1) for t in yields]),
                "Dogs yield": np.mean([yields[t] for t in dogs]),
                "All yield": np.mean(list(yields.values())),
                "Picks": dogs,
                "Members": len(yields),
            }
        return pd.DataFrame(rows).T

    result = run()
    for column in ["Dogs", "All", "Fund", "Dogs before", "All before", "Dogs yield", "All yield"]:
        result[column] = result[column].astype(float)
    full = result.loc[2010:]
    gap = result["Dogs"] - result["All"]
    full_gap = gap.loc[2010:]
    t_full = full_gap.mean() / (full_gap.std() / np.sqrt(len(full_gap)))
    t_all = gap.mean() / (gap.std() / np.sqrt(len(gap)))
    trailing = run(rate=trailing_rate).loc[2010:]
    five = run(size=5).loc[2010:]
    extra_yield = (full["Dogs yield"] - full["All yield"]).mean()

    summary = {
        "2010 to 2025": {c: r(cagr(full[c])) for c in ["Dogs", "All", "Fund"]},
        "2000 to 2009": {c: r(cagr(result.loc[:2009, c])) for c in ["Dogs", "All", "Fund"]},
        "2000 to 2025": {c: r(cagr(result[c])) for c in ["Dogs", "All", "Fund"]},
        "2010 to 2017": {c: r(cagr(result.loc[2010:2017, c])) for c in ["Dogs", "All"]},
        "2018 to 2025": {c: r(cagr(result.loc[2018:, c])) for c in ["Dogs", "All"]},
        "Growth of $1, 2010 to 2025": {c: r((1 + full[c]).prod(), 2) for c in ["Dogs", "All", "Fund"]},
        "Years ahead of all members, 2010 to 2025": int((full_gap > 0).sum()),
        "Years ahead of all members, 2000 to 2009": int((gap.loc[:2009] > 0).sum()),
        "t-value of the yearly gap, 2010 to 2025": r(t_full, 2),
        "t-value of the yearly gap, 2000 to 2025": r(t_all, 2),
        "Volatility, 2010 to 2025": {c: r(full[c].std()) for c in ["Dogs", "All", "Fund"]},
        "Dogs were last year's laggards (years)": int((result["Dogs before"] < result["All before"]).sum()),
        "Previous-year return": {"Dogs": r(result["Dogs before"].mean()), "All": r(result["All before"].mean())},
        "Trailing yield with one-offs, 2010 to 2025": r(cagr(trailing["Dogs"])),
        "Five highest yields, 2010 to 2025": r(cagr(five["Dogs"])),
        "Extra yield of the dogs, 2010 to 2025": r(extra_yield),
        "Tax on the extra yield at 15% and 30%": [r(extra_yield * 0.15), r(extra_yield * 0.30)],
        "New picks a year": r(np.mean([len(set(b) - set(a)) for a, b in zip(result["Picks"].iloc[:-1], result["Picks"].iloc[1:])]), 2),
        "Yields at the end of 2008": {"Dogs": r(result.at[2009, "Dogs yield"]), "All": r(result.at[2009, "All yield"])},
        "Yields, 2010 to 2025": {"Dogs": r(full["Dogs yield"].mean()), "All": r(full["All yield"].mean())},
        "Picks": {int(y): p for y, p in result["Picks"].items()},
    }
    print(json.dumps(summary, indent=1))

    years = [str(y) for y in range(2009, LAST + 1)]
    growth = {c: [1.0] + list((1 + full[c]).cumprod().round(4)) for c in ["Dogs", "All", "Fund"]}
    charts = {
        "dot-growth": {
            "type": "line",
            "title": "Growth of $1 in the Dogs of the Dow, all Dow members and the Dow fund",
            "subtitle": "Total return with dividends reinvested, end of 2009 = $1, end of each year, 2009 to 2025",
            "source": SOURCE,
            "format": "usd",
            "directLabels": False,
            "x": years,
            "series": [
                {"name": "Ten highest yields", "data": growth["Dogs"]},
                {"name": "All members, equal weights", "data": growth["All"]},
                {"name": "Dow fund (DIA)", "data": growth["Fund"]},
            ],
            "note": [
                "Each year the ten Dow members with the highest dividend yield on the last trading day are held at equal weights for the next calendar year. The yield is the regular dividend over the price, without special dividends and spin-offs.",
                "All members is every Dow member of the year-end, at equal weights. DIA follows the price-weighted Dow and is after its costs; the two portfolios are before costs and taxes. DuPont is left out before its 2017 merger, as its dividends and prices are on different share bases in the data.",
            ],
        },
        "dot-gap": {
            "type": "bar",
            "title": "Return of the Dogs of the Dow minus that of all Dow members",
            "subtitle": "Total return of the ten highest yields minus all members at equal weights, percentage points, each year, 2000 to 2025",
            "source": SOURCE,
            "format": "percent",
            "x": [str(y) for y in result.index],
            "series": [{"name": "Dogs minus all members", "data": [r(v) for v in gap]}],
            "markers": [{"x": "2009", "label": "Banks"}, {"x": "2020", "label": "Oil crash"}],
            "note": [
                "From 2000 to 2009 three members have no prices in the data: General Motors, Kodak and the old AT&T Corp. They are left out of both portfolios, so the gap of those years is likely too high. From 2010 every member is in the data except DuPont before its 2017 merger.",
                f"The average yearly gap was {gap.loc[2010:].mean() * 100:.1f} points from 2010 to 2025 (t-value {t_full:.1f}) and {gap.mean() * 100:.1f} points from 2000 to 2025 (t-value {t_all:.1f}): neither can be told apart from chance.",
            ],
        },
        "dot-before": {
            "type": "bar",
            "title": "Return of the Dogs of the Dow in the year before they were picked",
            "subtitle": "Total return of the ten highest yields minus all members at equal weights, in the year before they were picked, percentage points, 1999 to 2024",
            "source": SOURCE,
            "format": "percent",
            "x": [str(y - 1) for y in result.index],
            "series": [{"name": "Dogs minus all members, year before", "data": [r(v) for v in result["Dogs before"] - result["All before"]]}],
            "note": [
                "Each bar is the year before the pick: how the ten that were picked at its end did in that year against all members. A negative bar means the dogs were that year's laggards, which is how their yields rose.",
            ],
        },
        "dot-yield": {
            "type": "line",
            "title": "Dividend yield of the Dogs of the Dow and of all Dow members",
            "subtitle": "Average regular dividend yield on the last trading day of each year, 1999 to 2024",
            "source": SOURCE,
            "format": "percent",
            "x": [str(y - 1) for y in result.index],
            "series": [
                {"name": "Ten highest yields", "data": [r(v) for v in result["Dogs yield"]]},
                {"name": "All members", "data": [r(v) for v in result["All yield"]]},
            ],
            "markers": [{"x": "2008", "label": "Financial crisis"}],
            "note": [
                "The yield is the latest regular dividend times the number of payments in the year, over the closing price. Payments more than twice the usual one are left out: special dividends and spin-offs, such as Kraft Foods from Altria in 2007, which the price history books as dividends.",
            ],
        },
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
