"""The charts of /articles/implied-correlation.

Writes assets/data/article-charts/implied-correlation.json and nothing else. Everything comes through the Finance
Toolkit (needs an API key in FINANCIAL_MODELING_PREP_KEY):

- Cboe's S&P 500 implied correlation indices (^COR3M, three months, from 29 January 2007; ^COR1M, one month, from
  15 February 2007), the VIX (^VIX), the S&P 500 (^GSPC) and the S&P 500 with dividends (^SP500TR), daily, with
  `Toolkit.get_historical_data` (FinancialModelingPrep);
- the S&P 500 members on every 31 December from 2006 to 2024 (`Discovery.get_index_constituents`), their daily
  prices and, for the 130 most traded members of each year, the weighted average diluted shares of the yearly
  income statement (`Toolkit.get_income_statement`);
- the realised correlation with `get_implied_correlation` from `financetoolkit.options`, the same formula Cboe uses,
  fed with realised instead of implied volatilities.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/implied-correlation.py

The basket: on every 31 December, the 50 largest S&P 500 members by market value (closing price times the diluted
shares of the latest fiscal year), one share class per company, held through the next calendar year with weights
that follow their market value day by day. The realised correlation on a day is the average correlation of those 50
shares over the next 63 trading days (about three months), from daily log returns: the weighted variance of the
basket against the variances of its members. A member with returns on fewer than 95% of the window's days is left
out of that window and the weights are rescaled.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "implied-correlation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
START, END = "2006-12-01", "2025-12-31"
END_NOTE = "data to 31 December 2025"
CBOE = f"Cboe, S&P 500 Implied Correlation Index (COR3M), via FinancialModelingPrep; {END_NOTE}"
FIFTHS = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
WINDOW = 63


def fix(frame):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame.sort_index().loc[:END]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def fetch_market():
    from financetoolkit import Toolkit

    toolkit = Toolkit(["^COR3M", "^COR1M", "^VIX", "^GSPC", "^SP500TR"], api_key=KEY, start_date=START, end_date=END,
                      benchmark_ticker=None, progress_bar=False)
    data = toolkit.get_historical_data()
    return fix(data["Close"]), fix(data["Adj Close"])


def fetch_baskets():
    from financetoolkit import Discovery, Toolkit

    discovery = Discovery(api_key=KEY)
    members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-12-31") for year in range(2006, 2025)}
    tickers = sorted(set().union(*[set(m.index) for m in members.values()]))
    close, adjusted, volume = [], [], []
    for start in range(0, len(tickers), 100):
        toolkit = Toolkit(tickers[start:start + 100], api_key=KEY, start_date=START, end_date=END,
                          benchmark_ticker=None, progress_bar=False)
        data = toolkit.get_historical_data()
        close.append(data["Close"])
        adjusted.append(data["Adj Close"])
        volume.append(data["Volume"])
    close, adjusted, volume = (fix(pd.concat(x, axis=1)) for x in (close, adjusted, volume))

    # the 130 most traded members of each year are enough to find the 50 largest
    candidates = set()
    for year, m in members.items():
        listed = [t for t in m.index if t in close.columns]
        quarter = close.loc[f"{year}-10-01":f"{year}-12-31", listed]
        candidates |= set((quarter * volume.loc[quarter.index, listed]).mean().dropna().nlargest(130).index)
    candidates = sorted(candidates)
    statements = []
    for start in range(0, len(candidates), 60):
        toolkit = Toolkit(candidates[start:start + 60], api_key=KEY, start_date="2000-01-01", end_date=END,
                          progress_bar=False)
        statements.append(toolkit.get_income_statement())
    statements = pd.concat(statements)
    shares = statements.xs("Weighted Average Shares Diluted", level=1)
    shares = shares.where(shares > 0, statements.xs("Weighted Average Shares", level=1))

    baskets = {}
    for year, m in members.items():
        listed = [t for t in m.index if t in shares.index and t in close.columns]
        day = close.loc[:f"{year}-12-31"].index[-1]
        latest = shares.loc[listed, [p for p in shares.columns if p.year <= year]].ffill(axis=1).iloc[:, -1]
        value = (close.loc[day, listed] * latest).dropna()
        value = value[value > 0]
        cik = m.loc[value.index, "CIK"].astype(str)
        table = pd.DataFrame({"value": value, "cik": cik.where(~cik.isin(["nan", "None", ""]), value.index)})
        top = table.sort_values("value", ascending=False).drop_duplicates("cik").head(50)
        baskets[year + 1] = {"tickers": list(top.index), "shares": latest[top.index]}
    return baskets, close, adjusted


def realised_correlation(baskets, close, adjusted, index_returns, window=WINDOW, basket_volatility=False):
    from financetoolkit.options import get_implied_correlation

    returns = np.log(adjusted).diff()
    index_returns = index_returns.reindex(returns.index)
    out = {}
    for i, day in enumerate(returns.index):
        if day.year not in baskets:
            continue
        basket = baskets[day.year]
        ahead = returns.iloc[i + 1:i + 1 + window][basket["tickers"]]
        if len(ahead) < window:
            continue
        weights = (close.loc[day, basket["tickers"]] * basket["shares"]).dropna()
        covered = ahead[weights.index].notna().mean() >= 0.95
        weights = weights[covered[covered].index]
        ahead = ahead[weights.index].fillna(0)
        weights = weights / weights.sum()
        member_volatility = ahead.std() * np.sqrt(252)
        if basket_volatility:
            whole = (ahead * weights).sum(axis=1).std() * np.sqrt(252)
        else:
            whole = index_returns.iloc[i + 1:i + 1 + window].std() * np.sqrt(252)
        out[day] = get_implied_correlation(whole, member_volatility, weights)
    return pd.Series(out) * 100


def main():
    close, adjusted = fetch_market()
    implied = close["^COR3M"].dropna()
    charts = {}

    # 1. the index, weekly
    last_days = implied.index.to_series().groupby(pd.Grouper(freq="W-FRI")).max().dropna()
    weekly = implied.loc[last_days.values]
    print("COR3M average", r(implied.mean(), 1), "highest", implied.idxmax().date(), implied.max(),
          "2008 high", implied.loc["2008"].idxmax().date(), implied.loc["2008"].max(),
          "lowest", implied.idxmin().date(), implied.min(), "end", implied.iloc[-1])
    print("2025 high", implied.loc["2025"].idxmax().date(), implied.loc["2025"].max())
    charts["imc-level"] = {
        "type": "line",
        "title": "The S&P 500 implied correlation index",
        "subtitle": "Cboe's three-month index (COR3M), weekly closes, 0 to 100, January 2007 to December 2025",
        "source": CBOE,
        "format": "number",
        "area": True,
        "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
        "series": [{"name": "Implied correlation", "data": [r(v, 2) for v in weekly]}],
        "markers": [
            {"x": "2008-10-24", "label": "Autumn 2008"},
            {"x": "2011-12-09", "label": "Euro crisis"},
            {"x": "2020-03-20", "label": "Pandemic"},
            {"x": "2024-07-05", "label": "July 2024"},
        ],
        "note": [
            f"The index gives the average correlation that S&P 500 options price for the 50 largest members over the next three months, times 100: 0 when the shares are expected to move independently, 100 when they are expected to move as one. Its average from 2007 to 2025 was {implied.mean():.0f}.",
            f"Highest close {implied.max():.1f} on {implied.idxmax():%-d %B %Y}, highest in 2020 {implied.loc['2020'].max():.1f} on {implied.loc['2020'].idxmax():%-d %B %Y} (the weekly closes plotted are lower), highest in 2008 {implied.loc['2008'].max():.1f} on {implied.loc['2008'].idxmax():%-d %B %Y}, lowest {implied.min():.1f} on {implied.idxmin():%-d %B %Y}. The data runs from 29 January 2007; Cboe describes the index in a factsheet of 2021.",
        ],
    }

    # 2. the index rose in the months when shares fell
    month = pd.DataFrame({"implied": implied, "tr": adjusted["^SP500TR"], "vix": close["^VIX"]}).dropna().resample("ME").last()
    monthly = pd.DataFrame({"return": month["tr"].pct_change(), "change": month["implied"].diff()}).dropna()
    monthly["fifth"] = pd.qcut(monthly["return"], 5, labels=FIFTHS)
    by_return = monthly.groupby("fifth", observed=True).agg(change=("change", "mean"), ret=("return", "mean"))
    down = monthly[monthly["return"] < -0.05]
    daily_return = np.log(adjusted["^SP500TR"]).diff()
    level_fit = implied.corr(close["^VIX"].reindex(implied.index)) ** 2
    print("by S&P month fifth", by_return.round(3).to_dict(), "months down >5%", len(down), r(down["change"].mean(), 1),
          "monthly corr", r(monthly["return"].corr(monthly["change"]), 2),
          "daily corr", r(implied.diff().corr(daily_return), 2), "R2 with VIX level", r(level_fit, 2))
    charts["imc-falls"] = {
        "type": "bar",
        "title": "Change in implied correlation by the month's S&P 500 return",
        "subtitle": "Average change of COR3M in the month, in points, months in fifths by the S&P 500's total return, February 2007 to December 2025",
        "source": f"Cboe, COR3M; S&P Dow Jones Indices, S&P 500 Total Return; via FinancialModelingPrep, {END_NOTE}",
        "format": "number",
        "xname": "S&P 500 return in the month",
        "x": ["Worst fifth", "Second", "Middle", "Fourth", "Best fifth"],
        "series": [{"name": "Change in implied correlation", "data": [r(v, 2) for v in by_return["change"]]}],
        "note": [
            f"Month-end closes of COR3M and of the S&P 500 with dividends, {len(monthly)} months. The S&P 500 returned {by_return['ret'].iloc[0]:.1%} in the average month of the worst fifth and {by_return['ret'].iloc[-1]:.1%} in the best. In the {len(down)} months it lost more than 5%, the index rose {down['change'].mean():.1f} points on average.",
            f"The correlation between the month's return and the change in the index is {monthly['return'].corr(monthly['change']):.2f}, on daily data {implied.diff().corr(daily_return):.2f}. The level of the VIX accounts for {level_fit:.0%} of the ups and downs of the index (R² of the daily levels).",
        ],
    }

    # 3. implied against the correlation that followed
    baskets, member_close, member_adjusted = fetch_baskets()
    for year in (2007, 2016, 2025):
        print(year, baskets[year]["tickers"][:10])
    index_returns = np.log(close["^GSPC"]).diff()
    realised = realised_correlation(baskets, member_close, member_adjusted, index_returns)
    pair = pd.DataFrame({"implied": implied, "realised": realised}).dropna()
    gap = pair["implied"] - pair["realised"]
    first_days = pair.groupby(pair.index.to_period("Q")).head(1)
    quarter_gap = first_days["implied"] - first_days["realised"]

    def t_value(values):
        return values.mean() / values.std() * np.sqrt(len(values))

    early, late = quarter_gap.loc["2009":"2016"], quarter_gap.loc["2017":"2025"]
    yearly = gap.resample("YE").mean()
    print("neutral split 2007-2015", r(quarter_gap.loc["2007":"2015"].mean(), 1), r(t_value(quarter_gap.loc["2007":"2015"]), 2),
          "2016-2025", r(quarter_gap.loc["2016":"2025"].mean(), 1), r(t_value(quarter_gap.loc["2016":"2025"]), 2))
    print("2020 high", implied.loc["2020"].idxmax().date(), implied.loc["2020"].max())
    print("days", len(pair), pair.index[0].date(), pair.index[-1].date(), "implied", r(pair["implied"].mean(), 1),
          "realised", r(pair["realised"].mean(), 1), "gap", r(gap.mean(), 1), "share above", r((gap > 0).mean(), 2))
    print("quarters 2009-2016", len(early), r(early.mean(), 1), r(t_value(early), 2), r((early > 0).mean(), 2),
          "2017-2025", len(late), r(late.mean(), 1), r(t_value(late), 2), r((late > 0).mean(), 2),
          "all", r(quarter_gap.mean(), 1), r(t_value(quarter_gap), 2))
    print("yearly gap", yearly.round(1).to_dict())
    month_end = pair.groupby(pair.index.to_period("M")).tail(1)
    charts["imc-gap"] = {
        "type": "tabs",
        "title": "Implied correlation and the correlation that followed",
        "source": f"Cboe, COR3M; S&P 500 members and their daily prices via FinancialModelingPrep; {END_NOTE}",
        "tabs": [
            {
                "label": "Month by month",
                "type": "line",
                "title": "Implied correlation and the correlation that followed",
                "subtitle": "COR3M at the end of each month and the realised average correlation of the 50 largest S&P 500 shares over the next 63 trading days, 0 to 100, January 2007 to September 2025",
                "format": "number",
                "x": [d.strftime("%Y-%m") for d in month_end.index],
                "series": [
                    {"name": "Implied", "data": [r(v, 2) for v in month_end["implied"]]},
                    {"name": "Realised next three months", "data": [r(v, 2) for v in month_end["realised"]]},
                ],
            },
            {
                "label": "Gap by year",
                "type": "bar",
                "title": "Implied minus realised correlation, by year",
                "subtitle": "Average over the trading days of each year of COR3M minus the realised correlation of the next 63 trading days, in points, 2007 to 2025",
                "format": "number",
                "x": [str(d.year) for d in yearly.index],
                "series": [{"name": "Implied minus realised", "data": [r(v, 2) for v in yearly]}],
            },
        ],
        "note": [
            "The realised correlation uses the formula of the index: the realised volatility of the S&P 500 over the next 63 trading days against the realised volatilities of the 50 largest members at the end of the year before, weighted by market value, one share class per company. Cboe resets its basket every day and uses option volatilities, so a point or two of the gap can come from the construction.",
            f"Over all {len(pair):,} days the index averaged {pair['implied'].mean():.0f} and the correlation that followed {pair['realised'].mean():.0f}; the index was the higher of the two on {(gap > 0).mean():.0%} of the days. On the first trading day of each quarter, which avoids overlapping windows, the gap averaged {quarter_gap.mean():.1f} points (t-value {t_value(quarter_gap):.1f}), {early.mean():.0f} points from 2009 to 2016 (t-value {t_value(early):.1f}, above zero in {(early > 0).mean():.0%} of {len(early)} quarters) and {late.mean():.0f} from 2017 to 2025 (t-value {t_value(late):.1f}, above zero in {(late > 0).mean():.0%} of {len(late)} quarters). The split at 2017 was chosen after looking at the yearly gaps; split at 2016 instead, the gap was {quarter_gap.loc['2007':'2015'].mean():.1f} points from 2007 to 2015 and {quarter_gap.loc['2016':'2025'].mean():.1f} from 2016 to 2025.",
            "The last 63 trading days of 2025 have no complete window ahead, so the realised series ends on 1 October 2025 and 2025 in the yearly gap covers January to September.",
        ],
    }

    # 4. later returns by the level of the index, against the VIX
    forward = month["tr"].shift(-3) / month["tr"] - 1
    sorts = pd.DataFrame({"implied": month["implied"], "vix": month["vix"], "ahead": forward}).dropna()
    by_implied = sorts.groupby(pd.qcut(sorts["implied"], 5, labels=FIFTHS), observed=True)["ahead"].mean()
    by_vix = sorts.groupby(pd.qcut(sorts["vix"], 5, labels=FIFTHS), observed=True)["ahead"].mean()
    hac = sm.OLS(sorts["ahead"], sm.add_constant(sorts[["implied"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    both = sm.OLS(sorts["ahead"], sm.add_constant(sorts[["implied", "vix"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    print("ahead by implied", by_implied.round(4).to_dict(), "by VIX", by_vix.round(4).to_dict(),
          "t", r(hac.tvalues["implied"], 2), "with VIX", both.tvalues.round(2).to_dict(), "n", len(sorts))
    source_returns = f"Cboe, COR3M and VIX; S&P Dow Jones Indices, S&P 500 Total Return; via FinancialModelingPrep, {END_NOTE}"
    charts["imc-returns"] = {
        "type": "tabs",
        "title": "S&P 500 return over the next three months",
        "source": source_returns,
        "tabs": [
            {
                "label": "By implied correlation",
                "type": "bar",
                "title": "S&P 500 return over the next three months, by implied correlation",
                "subtitle": "Average total return over the three months after each month-end, month-ends in fifths by COR3M, January 2007 to September 2025",
                "format": "percent",
                "xname": "Implied correlation at the month-end",
                "x": FIFTHS,
                "series": [{"name": "Return over the next three months", "data": [r(v) for v in by_implied]}],
            },
            {
                "label": "By the VIX",
                "type": "bar",
                "title": "S&P 500 return over the next three months, by the VIX",
                "subtitle": "Average total return over the three months after each month-end, month-ends in fifths by the VIX, January 2007 to September 2025",
                "format": "percent",
                "xname": "VIX at the month-end",
                "x": FIFTHS,
                "series": [{"name": "Return over the next three months", "data": [r(v) for v in by_vix]}],
            },
        ],
        "note": [
            f"{len(sorts)} month-ends, each followed by the S&P 500's total return over the next three months; the windows overlap by two months.",
            f"A regression of the three-month return on the index gives a t-value of {hac.tvalues['implied']:.1f} with errors that allow for the overlap, and {both.tvalues['implied']:.1f} with the VIX next to it, so the difference between the fifths could simply be chance.",
        ],
    }

    # 5. the gap measured three ways
    basket = realised_correlation(baskets, member_close, member_adjusted, index_returns, basket_volatility=True)
    month_ahead = realised_correlation(baskets, member_close, member_adjusted, index_returns, window=21)
    one_month = close["^COR1M"].dropna()
    variants = {
        "Three months, S&P 500 volatility": (implied, realised),
        "Three months, basket volatility": (implied, basket),
        "One month, S&P 500 volatility": (one_month, month_ahead),
    }
    rows = {}
    for name, (imp, real) in variants.items():
        g = (imp - real).dropna()
        rows[name] = (g.loc["2009":"2016"].mean(), g.loc["2017":"2025"].mean())
    print("variants", {k: (r(a, 1), r(b, 1)) for k, (a, b) in rows.items()})
    position = (one_month.index.month - 1) % 3
    seasonal = one_month / one_month.rolling(WINDOW, center=True).mean() - 1
    season = seasonal.groupby(position).mean()
    returns = np.log(member_adjusted).diff()
    low_day = implied.loc["2024"].idxmin()
    members = baskets[low_day.year]["tickers"]
    stock_volatility = returns.loc[:low_day].iloc[-WINDOW:][members].std().mean() * np.sqrt(252)
    index_volatility = np.log(close["^GSPC"]).diff().loc[:low_day].iloc[-WINDOW:].std() * np.sqrt(252)
    month_ends = [d for d in implied.resample("ME").last().index if d.year in baskets]
    average_stock = np.mean([returns.loc[:d].iloc[-WINDOW:][baskets[d.year]["tickers"]].std().mean() for d in month_ends]) * np.sqrt(252)
    print("COR1M against its 63-day average by month of quarter", (season * 100).round(1).to_dict())
    print("low", low_day.date(), "stock vol", r(stock_volatility, 3), "index vol", r(index_volatility, 3),
          "average stock vol", r(average_stock, 3), "August 2024 high", implied.loc["2024-08"].idxmax().date(), implied.loc["2024-08"].max())
    charts["imc-measures"] = {
        "type": "bar",
        "title": "Implied minus realised correlation, measured three ways",
        "subtitle": "Average gap over the trading days of each period, in points, 2009 to 2016 and 2017 to 2025",
        "source": f"Cboe, COR3M and COR1M; S&P 500 members and their daily prices via FinancialModelingPrep; {END_NOTE}",
        "format": "number",
        "x": list(rows),
        "series": [
            {"name": "2009 to 2016", "data": [r(a, 2) for a, _ in rows.values()]},
            {"name": "2017 to 2025", "data": [r(b, 2) for _, b in rows.values()]},
        ],
        "note": [
            "S&P 500 volatility: the realised volatility of the whole index against those of its 50 largest members, as in the index. Basket volatility: the volatility of the 50 shares held together instead of the whole index, which makes the realised correlation the exact weighted average correlation of the 50. One month: Cboe's one-month index (COR1M) against the realised correlation over the next 21 trading days.",
            f"The one-month index falls in the first month of every quarter, when most companies report: it stood {-season.iloc[0]:.0%} below its own three-month average then, on average, against {season.iloc[1]:.0%} and {season.iloc[2]:.0%} above it in the second and third month. The three-month index hardly shows it.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
