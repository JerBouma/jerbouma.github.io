"""Charts of the article /articles/russell-reconstitution.

Writes assets/data/article-charts/russell-reconstitution.json and prints the numbers used in
the text. Run with the ftenv python; the FMP key comes from the environment
(FINANCIAL_MODELING_PREP_API_KEY), prices come from Yahoo Finance.
"""

import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

OUT = Path(__file__).resolve().parents[2] / "assets/data/article-charts/russell-reconstitution.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")
FIRST, LAST = 1995, 2025
SOURCE = "FTSE Russell and S&P Dow Jones Indices, daily index closes via Yahoo Finance, data to 31 December 2025"


def reconstitution_day(year, dates):
    """The last trading day with the old index members."""
    june_end = pd.Timestamp(f"{year}-06-30")
    if year <= 2003:  # the last trading day of June
        return dates[dates <= june_end][-1]
    fridays = pd.date_range(f"{year}-06-01", june_end, freq="W-FRI")
    return fridays[-1] if year <= 2006 else fridays[3]  # from 2007 the fourth Friday


def fourth_friday(year, month, dates):
    start = pd.Timestamp(f"{year}-{month:02d}-01")
    friday = pd.date_range(start, start + pd.offsets.MonthEnd(0), freq="W-FRI")[3]
    return dates[dates <= friday][-1]


def gap(prices, a, b, day, k0, k1):
    i = prices.index.get_loc(day)
    if i + k1 >= len(prices):
        return np.nan
    s, e = prices.index[i + k0], prices.index[i + k1]
    return prices.loc[e, a] / prices.loc[s, a] - prices.loc[e, b] / prices.loc[s, b]


def tstat(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    return x.mean() / x.std(ddof=1) * np.sqrt(len(x))


def main():
    toolkit = Toolkit(["^RUT", "^SP600"], api_key=KEY, start_date="1994-06-01", end_date="2025-12-31", benchmark_ticker=None)
    index = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
    index.index = index.index.to_timestamp()
    index = index.dropna()

    funds_tk = Toolkit(["IWM", "IJR"], api_key=KEY, start_date="2000-05-26", end_date="2025-12-31", benchmark_ticker=None)
    funds = funds_tk.get_historical_data(period="daily", enforce_source="YahooFinance")["Adj Close"]
    funds.index = funds.index.to_timestamp()
    funds = funds.dropna()

    dates = index.index
    days = {y: reconstitution_day(y, dates) for y in range(FIRST, LAST + 1)}

    # 1. average path from 10 trading days before to 10 after
    paths = []
    for y, d in days.items():
        i = dates.get_loc(d)
        w = index.iloc[i - 10 : i + 11]
        base = w.iloc[10]
        paths.append((w["^RUT"] / base["^RUT"] - w["^SP600"] / base["^SP600"]).values)
    path = np.mean(paths, axis=0)
    x = [str(k) for k in range(-10, 11)]

    # 2. the day after, year by year
    day_after = pd.Series({y: gap(index, "^RUT", "^SP600", d, 0, 1) for y, d in days.items()})
    week_after = pd.Series({y: gap(index, "^RUT", "^SP600", d, 0, 5) for y, d in days.items()})

    # 3. the same days in every month
    names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    months_day, months_week, months_stats = [], [], {}
    for m in range(1, 13):
        ds = [days[y] if m == 6 else fourth_friday(y, m, dates) for y in range(FIRST, LAST + 1)]
        g1 = np.array([gap(index, "^RUT", "^SP600", d, 0, 1) for d in ds])
        g5 = np.array([gap(index, "^RUT", "^SP600", d, 0, 5) for d in ds])
        months_day.append(round(float(np.nanmean(g1)), 5))
        months_week.append(round(float(np.nanmean(g5)), 5))
        months_stats[names[m - 1]] = (np.nanmean(g1), int((g1 < 0).sum()), tstat(g1), np.nanmean(g5), int((g5 < 0).sum()), tstat(g5))

    # 4. the two funds, growth of $100 with dividends, month-end
    monthly = funds.groupby(funds.index.to_period("M")).last()
    monthly.iloc[0] = funds.iloc[0]
    growth = 100 * monthly / funds.iloc[0]
    years = (funds.index[-1] - funds.index[0]).days / 365.25
    cagr = (funds.iloc[-1] / funds.iloc[0]) ** (1 / years) - 1
    fund_week = np.array([gap(funds, "IWM", "IJR", days[y], -1, 5) for y in range(2001, LAST + 1)])
    index_week01 = np.array([gap(index, "^RUT", "^SP600", days[y], -1, 5) for y in range(2001, LAST + 1)])
    p = index.loc["1994-12-30":]
    yrs = (p.index[-1] - p.index[0]).days / 365.25
    index_cagr = (p.iloc[-1] / p.iloc[0]) ** (1 / yrs) - 1

    before, after = day_after.loc[:2006], day_after.loc[2007:]
    t_diff = (before.mean() - after.mean()) / np.sqrt(before.var() / len(before) + after.var() / len(after))
    all_days = (index["^RUT"].pct_change() - index["^SP600"].pct_change()).loc["1995":"2025"]

    print("day after mean", day_after.mean(), "below zero", (day_after < 0).sum(), "of", len(day_after), "t", tstat(day_after))
    print("day after median", day_after.median(), "all days mean", all_days.mean(), "sd", all_days.std())
    print("week after mean", week_after.mean(), "below", (week_after < 0).sum(), "t", tstat(week_after))
    print("1995-2006", before.mean(), (before < 0).sum(), len(before), "2007-2025", after.mean(), (after < 0).sum(), len(after), "t diff", t_diff)
    print("path", [round(v * 100, 2) for v in path])
    for k, v in months_stats.items():
        print(k, [round(float(z), 4) for z in v])
    print("fund cagr", cagr.to_dict(), "value of 100", growth.iloc[-1].to_dict())
    print("index price cagr 1995-2025", index_cagr.to_dict())
    print("from day before to week after 2001-2025: funds", np.nanmean(fund_week), "index", np.nanmean(index_week01))
    print("reconstitution days", {y: str(d.date()) for y, d in days.items()})

    markers_years = [{"x": "2007", "label": "Banding"}]
    charts = {
        "rcn-path": {
            "type": "line",
            "title": "Russell 2000 minus S&P SmallCap 600 around the reconstitution",
            "subtitle": "Average gap in price return from the close of reconstitution day, in trading days before and after it, 1995 to 2025",
            "xname": "Trading days from reconstitution day",
            "x": x,
            "series": [{"name": "Russell 2000 minus S&P 600", "data": [round(float(v), 5) for v in path]}],
            "format": "percent",
            "markers": [{"x": "0", "label": "Reconstitution day"}],
            "source": SOURCE,
            "note": [
                "Each year's path is the Russell 2000's price return minus the S&P SmallCap 600's, both measured from the close of the last trading day before the new Russell members count. The line is the average of the 31 years from 1995 to 2025.",
                "Reconstitution day is the last trading day of June to 2003, the last Friday of June from 2004 to 2006 and the fourth Friday of June from 2007, which matches the days with the highest trading volume in those weeks.",
            ],
        },
        "rcn-years": {
            "type": "bar",
            "title": "Russell 2000 minus S&P SmallCap 600 on the day after the reconstitution",
            "subtitle": "Gap in price return on the first trading day with the new Russell members, 1995 to 2025",
            "x": [str(y) for y in day_after.index],
            "series": [{"name": "Russell 2000 minus S&P 600", "data": [round(float(v), 5) for v in day_after.values]}],
            "format": "percent",
            "markers": markers_years,
            "source": SOURCE,
            "note": [
                f"The Russell 2000 fell behind in {(day_after < 0).sum()} of the {len(day_after)} years, by {day_after.mean() * 100:.2f} percentage points on average (t-value {tstat(day_after):.1f}). On an ordinary day the gap between the two indices averages {all_days.mean() * 100:.2f} points.",
                f"The average was {before.mean() * 100:.2f} points from 1995 to 2006 and {after.mean() * 100:.2f} points from 2007 to 2025, when Russell began to keep companies close to the border between its indices where they were (banding). The difference between the two periods has a t-value of {t_diff:.1f}, so it could be chance.",
            ],
        },
        "rcn-months": {
            "type": "tabs",
            "title": "Russell 2000 minus S&P SmallCap 600 after the fourth Friday of each month",
            "tabs": [
                {
                    "label": "Day after",
                    "type": "bar",
                    "title": "Russell 2000 minus S&P SmallCap 600 on the day after",
                    "subtitle": "Average gap in price return on the trading day after the fourth Friday of each month (June: reconstitution day), 1995 to 2025",
                    "x": names,
                    "series": [{"name": "Russell 2000 minus S&P 600", "data": months_day}],
                    "format": "percent",
                },
                {
                    "label": "Week after",
                    "type": "bar",
                    "title": "Russell 2000 minus S&P SmallCap 600 in the week after",
                    "subtitle": "Average gap in price return over the five trading days after the fourth Friday of each month (June: reconstitution day), 1995 to 2025",
                    "x": names,
                    "series": [{"name": "Russell 2000 minus S&P 600", "data": months_week}],
                    "format": "percent",
                },
            ],
            "source": SOURCE,
            "note": [
                f"For every month except June the start is the fourth Friday, or the trading day before it. On the day after, June's gap has a t-value of {months_stats['June'][2]:.1f} and July's of {months_stats['July'][2]:.1f}; over the week after, {months_stats['June'][5]:.1f} and {months_stats['July'][5]:.1f}. December's day after has a t-value of {months_stats['December'][2]:.1f}; no other month comes close.",
            ],
        },
        "rcn-funds": {
            "type": "line",
            "title": "Value of $100 in the iShares Russell 2000 and iShares Core S&P Small-Cap funds",
            "subtitle": "With dividends reinvested, month-end, 26 May 2000 = $100, to December 2025",
            "x": [str(p) for p in growth.index],
            "series": [
                {"name": "Russell 2000 fund (IWM)", "data": [round(float(v), 2) for v in growth["IWM"].values]},
                {"name": "S&P 600 fund (IJR)", "data": [round(float(v), 2) for v in growth["IJR"].values]},
            ],
            "format": "number",
            "source": "BlackRock iShares fund prices with dividends via Yahoo Finance, data to 31 December 2025",
            "note": [
                f"The Russell 2000 fund returned {cagr['IWM'] * 100:.1f}% a year and the S&P 600 fund {cagr['IJR'] * 100:.1f}%, after their own costs. From the day before reconstitution day to a week after it the Russell fund fell behind by {np.nanmean(fund_week) * 100:.2f} points on average from 2001 to 2025, against {np.nanmean(index_week01) * 100:.2f} points for the index.",
            ],
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
