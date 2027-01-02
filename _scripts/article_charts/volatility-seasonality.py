"""The charts of /articles/volatility-seasonality.

Writes assets/data/article-charts/volatility-seasonality.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance, enforced because FinancialModelingPrep's histories of these indices start
much later, and the monthly volatility is the Toolkit's own (toolkit.risk.get_volatility). Cboe's VIX and
STOXX's VSTOXX come through the Toolkit's Economics class. A key is read from the environment when it is there.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volatility-seasonality.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "volatility-seasonality"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance, data to 31 December 2025"
SOURCE_MARKETS = "S&P Dow Jones Indices, FTSE Russell, Deutsche Börse and Nikkei (daily closes) via Yahoo Finance, data to 31 December 2025"
SOURCE_VIX = "Cboe, VIX Index; S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance, data to 31 December 2025"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MARKETS = {"^GSPC": "S&P 500", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^N225": "Nikkei 225"}
SUMMER, AUTUMN = [5, 6, 7], [8, 9, 10]  # June to August, September to November (column positions)
ROTATIONS = 5000


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt="percent", **extra) -> dict:
    spec = {"type": kind, "title": title, "x": [str(label) for label in x], "series": series, "format": fmt}
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def grid(monthly: pd.Series, first: int, last: int) -> pd.DataFrame:
    """Annualised volatility per month as a years x calendar months table, full years only."""
    monthly = monthly.dropna()
    table = pd.DataFrame({"year": monthly.index.year, "month": monthly.index.month, "v": monthly.values})
    table = table.pivot(index="year", columns="month", values="v").loc[first:last]
    return table.dropna()


def against_others(table: pd.DataFrame) -> np.ndarray:
    """Log volatility of each month minus the average log volatility of the other eleven months of its year."""
    logs = np.log(table.values)
    return np.array([logs[:, m] - np.delete(logs, m, axis=1).mean(axis=1) for m in range(12)]).T


def typical(diff: np.ndarray) -> np.ndarray:
    """The typical gap in %: the average of the log gaps, turned back into a percentage."""
    return np.exp(diff.mean(axis=0)) - 1


def season_gap(logs: np.ndarray) -> np.ndarray:
    return logs[:, AUTUMN].mean(axis=1) - logs[:, SUMMER].mean(axis=1)


def rotation_test(table: pd.DataFrame, seed: int = 7) -> dict:
    """How often a random rotation of each year's twelve months gives a month as high or as low as the real one.

    Rotating keeps the order of the months within a year, so a calm or stormy stretch of several months stays
    together, as volatility clusters. Only the calendar position moves."""
    logs = np.log(table.values)
    observed = against_others(table).mean(axis=0)
    observed_season = season_gap(logs).mean()
    rng = np.random.default_rng(seed)
    highs, lows, seasons = [], [], []
    for _ in range(ROTATIONS):
        shifts = rng.integers(0, 12, len(logs))
        rotated = np.array([np.roll(row, s) for row, s in zip(logs, shifts)])
        diff = np.array([rotated[:, m] - np.delete(rotated, m, axis=1).mean(axis=1) for m in range(12)]).T.mean(axis=0)
        highs.append(diff.max())
        lows.append(diff.min())
        seasons.append(season_gap(rotated).mean())
    highs, lows, seasons = map(np.array, (highs, lows, seasons))
    return {
        "oct": float((highs >= observed[9]).mean()),
        "jul": float((lows <= observed[6]).mean()),
        "dec": float((lows <= observed[11]).mean()),
        "season": float((seasons >= observed_season).mean()),
        "season_gap": float(np.exp(observed_season) - 1),
        "season_share": float((season_gap(logs) > 0).mean()),
    }


def charts() -> dict:
    out = {}

    toolkit = Toolkit(list(MARKETS), api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    # the Toolkit's volatility of the daily returns within each month, scaled to a year
    monthly = toolkit.risk.get_volatility(period="monthly") * np.sqrt(12)
    monthly.index = monthly.index.to_timestamp()

    sp = grid(monthly["^GSPC"], 1928, 2025)
    diff = against_others(sp)
    test_all = rotation_test(sp)
    crashes = [1929, 1987, 2008]
    sp_ex = sp.drop(crashes)
    test_ex = rotation_test(sp_ex)
    early, late = sp.loc[:1989], sp.loc[1990:]
    late_ex = late.drop(2008)
    test_early, test_late, test_late_ex = rotation_test(early), rotation_test(late), rotation_test(late_ex)

    stacked = sp.stack()
    top = stacked.sort_values(ascending=False).head(4)
    print("four stormiest months:", [(int(y), int(m), round(float(v), 3)) for (y, m), v in top.items()])
    print("average by month:", dict(zip(MONTHS, values(sp.mean(), 3))))
    print("median by month:", dict(zip(MONTHS, values(sp.median(), 3))))
    print("against other months, all:", dict(zip(MONTHS, values(typical(diff), 3))), test_all)
    print("without 1929, 1987, 2008:", dict(zip(MONTHS, values(typical(against_others(sp_ex)), 3))), test_ex)
    print("1928-1989:", dict(zip(MONTHS, values(typical(against_others(early)), 3))), test_early)
    print("1990-2025:", dict(zip(MONTHS, values(typical(against_others(late)), 3))), test_late)
    print("1990-2025 without 2008:", dict(zip(MONTHS, values(typical(against_others(late_ex)), 3))), test_late_ex)
    oct_gap = pd.Series(np.exp(diff[:, 9]) - 1, index=sp.index)
    print("share of years October below the rest:", round(float((oct_gap < 0).mean()), 3), "December:", round(float((diff[:, 11] < 0).mean()), 3))

    # --- chart 1: volatility per calendar month, average and median ---
    out["vsn-months"] = {
        "type": "tabs",
        "title": "S&P 500 volatility per calendar month",
        "subtitle": "Volatility of the daily returns within each month, % a year, January 1928 to December 2025",
        "tabs": [
            tab("Average", chart("bar", "Average", MONTHS, [{"name": "Average month", "data": values(sp.mean())}])),
            tab("Median", chart("bar", "Median", MONTHS, [{"name": "Median month", "data": values(sp.median())}])),
        ],
        "note": [
            f"Each month's volatility is the standard deviation of the S&P 500's daily price returns in that month, scaled to a year. The four stormiest months of the {len(sp)} years were March 2020 ({top.iloc[0]:.0%}), October 1987 ({top.iloc[1]:.0%}), October 1929 ({top.iloc[2]:.0%}) and October 2008 ({top.iloc[3]:.0%}).",
            f"The median is the month in the middle: half the Octobers were calmer than {sp[10].median():.1%}, half stormier. The average October was {sp[10].mean():.1%}.",
        ],
        "source": SOURCE_SP,
    }

    # --- chart 2: each month against the other eleven months of its own year ---
    rel_ex = typical(against_others(sp_ex))
    out["vsn-relative"] = {
        "type": "tabs",
        "title": "Each month against the rest of its year",
        "subtitle": "Typical gap between a month's S&P 500 volatility and that of the other eleven months of the same year, 1928 to 2025",
        "tabs": [
            tab("All years", chart("bar", "All years", MONTHS, [{"name": "1928 to 2025", "data": values(typical(diff))}])),
            tab("Without 1929, 1987 and 2008", chart("bar", "Without 1929, 1987 and 2008", MONTHS, [{"name": "Without the three crash years", "data": values(rel_ex)}])),
            tab("October each year", chart(
                "bar", "October each year", [str(y) for y in sp.index], [{"name": "October against the rest of its year", "data": values(oct_gap)}],
                markers=[{"x": "1929", "label": "1929 crash"}, {"x": "1987", "label": "Black Monday"}, {"x": "2008", "label": "Lehman"}],
            )),
        ],
        "note": [
            "The gap is worked in logarithms, so that one wild month counts as a ratio and not as a number of points, and then turned back into a percentage: +15% means a month was typically 15% more volatile than the rest of its year. Comparing within the year takes out whether a year was calm or stormy as a whole.",
            f"To check for chance I rotated each year's twelve months by a random number of months {ROTATIONS:,} times, which keeps calm and stormy stretches together, and took the highest month each time. A month as far above the rest as October came up in {test_all['oct']:.1%} of the rotations ({test_ex['oct']:.1%} without 1929, 1987 and 2008). A month as far below as December came up in {test_all['dec']:.1%}, one as far below as July in {test_all['jul']:.0%}.",
            f"October was calmer than the rest of its year in {(oct_gap < 0).mean():.0%} of the years, December in {(diff[:, 11] < 0).mean():.0%}.",
        ],
        "source": SOURCE_SP,
    }

    # --- chart 3: autumn against summer, by period and by market ---
    periods = {
        "1928 to 1989": test_early,
        "1990 to 2025": test_late,
        "1990 to 2025 without 2008": test_late_ex,
    }
    market_tests = {}
    for ticker, name in MARKETS.items():
        market_tests[name] = rotation_test(grid(monthly[ticker], 1990, 2025))
    print("markets 1990-2025:", {k: {kk: round(vv, 3) for kk, vv in v.items()} for k, v in market_tests.items()})
    out["vsn-seasons"] = {
        "type": "tabs",
        "title": "Autumn against summer",
        "subtitle": "Typical gap between the volatility of September to November and that of June to August of the same year",
        "tabs": [
            tab("S&P 500 by period", chart("bar", "S&P 500 by period", list(periods), [{"name": "Autumn against summer", "data": values([v["season_gap"] for v in periods.values()], 3)}])),
            tab("By market, 1990 to 2025", chart("bar", "By market, 1990 to 2025", list(market_tests), [{"name": "Autumn against summer", "data": values([v["season_gap"] for v in market_tests.values()], 3)}])),
        ],
        "note": [
            f"Autumn was the stormier season in {test_early['season_share']:.0%} of the years from 1928 to 1989 and in {test_late['season_share']:.0%} from 1990 to 2025. In random rotations of the months a gap as large came up in {test_early['season']:.1%} of the cases for 1928 to 1989 and in {test_late['season']:.0%} for 1990 to 2025 ({test_late_ex['season']:.0%} without 2008), so after 1990 the gap could be chance. October on its own: {test_late['oct']:.0%} for 1990 to 2025.",
            "Stock markets fall together, so four markets with the same autumn storms are not four independent tests. In random rotations a gap as large as the one measured came up in "
            + ", ".join(f"{v['season']:.0%} for the {k}" for k, v in market_tests.items())
            + ".",
        ],
        "source": SOURCE_MARKETS,
    }

    # --- chart 4: the VIX per calendar month ---
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31", api_key=API_KEY)
    implied = economics.get_implied_volatility(markets=["US Equity", "Euro Area Equity"])
    implied.index = pd.to_datetime(implied.index.astype(str))
    vix = implied[("US Equity", "1M")].dropna()
    vstoxx = implied[("Euro Area Equity", "1M")].dropna()
    vix_grid = grid(vix.groupby(vix.index.to_period("M")).mean().set_axis(vix.groupby(vix.index.to_period("M")).mean().index.to_timestamp()), 1990, 2025)
    vstoxx_monthly = vstoxx.groupby(vstoxx.index.to_period("M")).mean()
    vstoxx_grid = grid(vstoxx_monthly.set_axis(vstoxx_monthly.index.to_timestamp()), 1999, 2025)
    vix_diff = against_others(vix_grid)
    vix_test, vstoxx_test = rotation_test(vix_grid), rotation_test(vstoxx_grid)
    halves = {f"{a}-{b}": rotation_test(vix_grid.loc[a:b]) for a, b in [(1990, 2007), (2008, 2025)]}
    print("VIX:", dict(zip(MONTHS, values(typical(vix_diff), 3))), vix_test, "July below share", round(float((vix_diff[:, 6] < 0).mean()), 3))
    print("VIX halves:", halves, {k: dict(zip(MONTHS, values(typical(against_others(vix_grid.loc[int(k[:4]):int(k[5:])])), 3))) for k in halves})
    print("VSTOXX:", dict(zip(MONTHS, values(typical(against_others(vstoxx_grid)), 3))), vstoxx_test)

    # the VIX on each day against the volatility of the S&P 500 over the next 21 trading days
    # the S&P 500 on its own, so its closes follow US trading days only
    sp_toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1989-12-29", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = sp_toolkit.get_historical_data()["Close"].squeeze()
    close.index = close.index.to_timestamp()
    returns = close.pct_change().loc["1990-01-01":"2025-12-31"]
    following = returns[::-1].rolling(21).std()[::-1].shift(-1) * np.sqrt(252)
    paired = pd.DataFrame({"vix": vix, "following": following}).dropna()
    by_month = paired.groupby(paired.index.month).median()
    gap = (paired["vix"] - paired["following"]).groupby(paired.index.month).median()
    gap_mean = (paired["vix"] - paired["following"]).groupby(paired.index.month).mean()
    print("average gap:", dict(zip(MONTHS, values(gap_mean * 100, 1))))
    print("median VIX, following, gap:", dict(zip(MONTHS, values(by_month["vix"], 3))), dict(zip(MONTHS, values(by_month["following"], 3))), dict(zip(MONTHS, values(gap, 3))))

    out["vsn-vix"] = {
        "type": "tabs",
        "title": "The VIX per calendar month",
        "subtitle": "Against the other eleven months of the same year, and the median VIX against the S&P 500 volatility of the next 21 trading days, % a year, 1990 to 2025",
        "tabs": [
            tab("Against the rest of its year", chart(
                "bar", "Against the rest of its year", MONTHS,
                [{"name": "VIX", "data": values(typical(vix_diff))}, {"name": "S&P 500 volatility", "data": values(typical(against_others(late)))}],
                subtitle="Typical gap between a month's average VIX, or the S&P 500's volatility, and that of the other eleven months of the same year, 1990 to 2025",
            )),
            tab("VIX and the volatility that followed", chart(
                "bar", "VIX and the volatility that followed", MONTHS,
                [{"name": "VIX", "data": values(by_month["vix"])}, {"name": "S&P 500 volatility over the next 21 trading days", "data": values(by_month["following"])}],
                subtitle="Median over the days of each calendar month, % a year, 1990 to 2025",
            )),
        ],
        "note": [
            f"The VIX is the volatility S&P 500 options price for the next 30 days, in % a year. It was below the rest of its year in {(vix_diff[:, 6] < 0).mean():.0%} of the Julys. In random rotations of the months a July as low came up in {vix_test['jul']:.1%} of the cases and an October as high in {vix_test['oct']:.1%}. From 1990 to 2007 July was {typical(against_others(vix_grid.loc[1990:2007]))[6]:+.0%} and October {typical(against_others(vix_grid.loc[1990:2007]))[9]:+.0%}, from 2008 to 2025 {typical(against_others(vix_grid.loc[2008:2025]))[6]:+.0%} and {typical(against_others(vix_grid.loc[2008:2025]))[9]:+.0%}.",
            f"The median gap between the VIX and the volatility that followed ran from {gap.min() * 100:.1f} points (in {MONTHS[int(gap.idxmin()) - 1]}) to {gap.max() * 100:.1f} points (in {MONTHS[int(gap.idxmax()) - 1]}). The average gap was {gap_mean[7] * 100:.1f} points for July days against {gap_mean[[10, 11, 12]].mean() * 100:.1f} for October to December, pulled down by Julys followed by a stormy August such as 2011 and 2024; against all other months the July difference could be chance (a regression with Newey-West standard errors over 21 days gives a t-value of about -1.2). Europe's VSTOXX, from 1999, had a July {typical(against_others(vstoxx_grid))[6]:+.0%} and an October {typical(against_others(vstoxx_grid))[9]:+.0%} against the rest of the year, gaps that could be chance.",
        ],
        "source": SOURCE_VIX,
    }

    # --- chart 5: the year against the month, and a forecast test ---
    yearly = sp.mean(axis=1)
    logs = np.log(sp)
    grand = logs.values.mean()
    total = ((logs - grand) ** 2).values.sum()
    share_year = float((12 * (logs.mean(axis=1) - grand) ** 2).sum() / total)
    share_month = float((len(logs) * (logs.mean(axis=0) - grand) ** 2).sum() / total)

    # next month's log volatility from this month's, with and without the calendar month, fitted on the data before
    series = np.log(monthly["^GSPC"].dropna().loc["1928-01-01":"2025-12-31"])
    frame = pd.DataFrame({"y": series, "x": series.shift(1), "m": series.index.month}).dropna()
    errors_plain, errors_month = [], []
    for date in frame.index[frame.index.year >= 1950]:
        train = frame.loc[: date - pd.Timedelta(days=1)]
        plain = np.linalg.lstsq(np.c_[np.ones(len(train)), train["x"]], train["y"], rcond=None)[0]
        dummies = pd.get_dummies(train["m"]).reindex(columns=range(1, 13), fill_value=0).values.astype(float)
        seasonal = np.linalg.lstsq(np.c_[dummies, train["x"]], train["y"], rcond=None)[0]
        row = frame.loc[date]
        errors_plain.append(row["y"] - (plain[0] + plain[1] * row["x"]))
        errors_month.append(row["y"] - (seasonal[int(row["m"]) - 1] + seasonal[12] * row["x"]))
    rmse_plain, rmse_month = np.sqrt(np.mean(np.square(errors_plain))), np.sqrt(np.mean(np.square(errors_month)))
    improvement = 1 - rmse_month / rmse_plain
    print(f"year share {share_year:.3f} month share {share_month:.4f}; forecast improvement {improvement:.4f}; yearly min {yearly.min():.3f} ({yearly.idxmin()}) max {yearly.max():.3f} ({yearly.idxmax()})")

    out["vsn-years"] = chart(
        "line", "S&P 500 volatility per year", [str(y) for y in yearly.index],
        [{"name": "Average of the twelve months", "data": values(yearly)}],
        subtitle="Average volatility of the daily returns within each month, % a year, 1928 to 2025",
        area=True,
        markers=[{"x": "1932", "label": "Depression"}, {"x": "1964", "label": "Calmest year"}, {"x": "2008", "label": "Lehman"}],
        note=[
            f"In logarithms, which year it was explains {share_year:.0%} of the differences between the {sp.size:,} months, the calendar month {share_month:.1%}.",
            f"A forecast of next month's volatility from this month's, fitted each month on the data before it, from 1950 to 2025: adding the calendar month lowered the typical error (root mean squared error of the log volatility) by {improvement:.1%}.",
        ],
        source=SOURCE_SP,
    )
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
