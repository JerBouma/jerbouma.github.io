"""The charts of /articles/lottery-stocks-skewness.

Writes assets/data/article-charts/lottery-stocks-skewness.json and nothing else. The members of the S&P 500 at
every month-end come from the dated index changes of FinancialModelingPrep through the Finance Toolkit's
Discovery module, so companies that left the index later are included while they were members. Their daily
returns come from FinancialModelingPrep through the Toolkit, which also gives MAX, the largest daily return of a
month (Bali, Cakici and Whitelaw, 2011), and Kenneth French's market factor and Treasury bill rate:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lottery-stocks-skewness.py

About 1,240 tickers were members at some point from 1989 to 2025. Their returns are fetched in groups of 40 and
kept in CACHE (outside the repository), so a second run only redoes the calculations. Each month-end the members
with at least 15 daily returns in the month are sorted into five equal groups on that month's MAX and held,
equally weighted, through the next month.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Discovery, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "lottery-stocks-skewness"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path(os.environ.get("LOTTERY_CACHE", "/root/.cache/website-tools/lottery-stocks-skewness"))
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
SOURCE = "S&P 500 members and their daily prices via FinancialModelingPrep; Kenneth French Data Library; data to 31 December 2025"
FIRST, LAST = "1989-12", "2025-11"  # sort months; returns run January 1990 to December 2025
NAMES = ["Lowest MAX", "2", "3", "4", "Highest MAX"]
LABELS = ["Lowest fifth", "Second", "Third", "Fourth", "Highest fifth"]
# tickers whose price history at FinancialModelingPrep belongs to a later company with the same symbol
BORROWED = ["EP", "GR", "MCIC", "SOV", "KMG", "SNT"]
PRICE_ERRORS = [("1997-02-19", "VZ"), ("1995-05-22", "AN")]


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def members_by_month() -> dict:
    path = CACHE / "members.json"
    if path.exists():
        return json.loads(path.read_text())
    discovery = Discovery(api_key=KEY)
    members = {}
    for month in pd.period_range(FIRST, LAST, freq="M"):
        date = month.to_timestamp(how="end").strftime("%Y-%m-%d")
        members[str(month)] = list(discovery.get_index_constituents("S&P 500", date=date).index)
    path.write_text(json.dumps(members))
    return members


def daily_returns(tickers: list) -> pd.DataFrame:
    parts = []
    for i in range(0, len(tickers), 40):
        path = CACHE / f"returns_{i:05d}.pkl"
        if not path.exists():
            toolkit = Toolkit(tickers[i : i + 40], api_key=KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
            historical = toolkit.get_historical_data(period="daily")
            pd.to_pickle({"Return": historical["Return"], "Close": historical["Adj Close"]}, path)
        parts.append(pd.read_pickle(path)["Return"])
    returns = pd.concat(parts, axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    if hasattr(returns.index, "to_timestamp"):
        returns.index = returns.index.to_timestamp()
    return returns.loc["1989-12-01":"2025-12-31"]


def clean(returns: pd.DataFrame, members: dict) -> pd.DataFrame:
    """Keep each company's returns while it was a member (and the month after), and drop price errors."""
    month = returns.index.to_period("M")
    member = pd.DataFrame(False, index=pd.period_range(FIRST, "2025-12", freq="M"), columns=returns.columns)
    for key, names in members.items():
        member.loc[pd.Period(key), [t for t in names if t in returns.columns]] = True
    keep = member | member.shift(1, fill_value=False)
    returns = returns.where(keep.loc[month].set_axis(returns.index))
    big = returns.abs() > 0.25
    # a jump of more than 25% after three or more unchanged days in the week before: a stale price
    stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
    # a jump of more than 25% that is undone within a week: a bad print
    price = (1 + returns.fillna(0)).cumprod()
    undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
    returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
    # days on which five or more members jump by a quarter while the median member is flat: a data splice
    splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
    returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
    # months with more than 30% unchanged days: an illiquid or wrong listing
    flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
    returns = returns.where(~flat.loc[month].set_axis(returns.index))
    returns = returns.drop(columns=[t for t in BORROWED if t in returns.columns])
    for day, ticker in PRICE_ERRORS:
        returns.loc[day, ticker] = np.nan
    return returns


def monthly(returns: pd.DataFrame) -> dict:
    month = returns.index.to_period("M")
    days = returns.notna().groupby(month).sum()
    largest = returns.groupby(month).max()

    def top5(x):
        a = np.where(np.isnan(x.values), -np.inf, x.values)
        a = -np.sort(-a, axis=0)[:5]
        a[np.isinf(a)] = np.nan
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return pd.Series(np.nanmean(a, axis=0), index=x.columns)

    return {
        "return": ((1 + returns).groupby(month).prod() - 1).where(days > 0),
        "days": days,
        "MAX": largest,
        "MAX5": returns.groupby(month).apply(top5).where(days >= 5),
        "skew": returns.groupby(month).skew(),
    }


def sort(panel: dict, members: dict, signal: str):
    """Equal-weighted next-month return of five groups sorted on the signal, and each member's outcome."""
    values, days, nxt = panel[signal], panel["days"], panel["return"]
    groups, rows, turnover, previous, counts = {}, [], [], None, {}
    for month in pd.period_range(FIRST, LAST, freq="M"):
        names = [t for t in members[month.strftime("%Y-%m")] if t in values.columns]
        s = values.loc[month, names][days.loc[month, names] >= 15].dropna()
        ret = nxt.loc[month + 1, s.index]
        s, ret = s[ret.notna()], ret[ret.notna()]
        group = pd.qcut(s.rank(method="first"), 5, labels=False)
        groups[month + 1] = ret.groupby(group).mean()
        counts[month] = (len(members[month.strftime("%Y-%m")]), len(s))
        rows.append(pd.DataFrame({"group": group, "signal": s, "next": ret}))
        top = set(group[group == 4].index)
        if previous:
            turnover.append(1 - len(top & previous) / len(top))
        previous = top
    groups = pd.DataFrame(groups).T
    groups.index = pd.PeriodIndex(groups.index, freq="M")
    return groups, pd.concat(rows), float(np.mean(turnover)), counts


def alpha(y: pd.Series, factors: pd.DataFrame, columns=("Mkt-RF",)):
    """Yearly alpha, its t-value and the market beta of a monthly return series."""
    f = factors.loc[y.index]
    x = np.c_[np.ones(len(y)), f[list(columns)].values]
    b = np.linalg.lstsq(x, y.values, rcond=None)[0]
    e = y.values - x @ b
    se = np.sqrt(np.sum(e**2) / (len(e) - x.shape[1]) * np.linalg.inv(x.T @ x)[0, 0])
    return b[0] * 12, b[0] / se, b[1]


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    members = members_by_month()
    tickers = sorted({t for names in members.values() for t in names})
    returns = clean(daily_returns(tickers), members)
    panel = monthly(returns)

    toolkit = Toolkit(["SPY"], api_key=KEY, start_date="1989-01-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM", "RF"], period="monthly")
    factors.index = pd.PeriodIndex(factors.index, freq="M")

    groups, outcomes, turnover, counts = sort(panel, members, "MAX")
    excess = groups.sub(factors.loc[groups.index, "RF"], axis=0)
    n = len(groups)
    yearly_return = (1 + groups).prod() ** (12 / n) - 1
    volatility = groups.std() * np.sqrt(12)
    wealth = (1 + groups).cumprod()
    drawdown = (wealth / wealth.cummax() - 1).min()
    mean_max = outcomes.groupby("group")["signal"].mean()
    up20 = outcomes.groupby("group")["next"].apply(lambda x: (x > 0.2).mean())
    down20 = outcomes.groupby("group")["next"].apply(lambda x: (x < -0.2).mean())
    rose = outcomes.groupby("group")["next"].apply(lambda x: (x > 0).mean())
    calendar = (1 + groups).groupby(groups.index.year).prod() - 1
    spread_by_year = calendar[4] - calendar[0]

    alphas = {}
    for label, (a, b) in {"1990 to 2025": ("1990", "2025"), "2010 to 2025": ("2010", "2025")}.items():
        alphas[label] = [alpha(excess.loc[a:b, g], factors) for g in range(5)]
    spread = groups[4] - groups[0]

    checks = {}
    checks["Largest day, 1990 to 2025"] = alpha(spread, factors)
    checks["Largest day, 2010 to 2025"] = alpha(spread.loc["2010":"2025"], factors)
    checks["Largest day, 1990 to 2010"] = alpha(spread.loc["1990":"2010"], factors)
    checks["Largest day, 2011 to 2025"] = alpha(spread.loc["2011":"2025"], factors)
    groups5, _, turnover5, _ = sort(panel, members, "MAX5")
    checks["Five largest days, 2010 to 2025"] = alpha((groups5[4] - groups5[0]).loc["2010":"2025"], factors)
    groups_skew, _, _, _ = sort(panel, members, "skew")
    checks["Skewness, 2010 to 2025"] = alpha((groups_skew[4] - groups_skew[0]).loc["2010":"2025"], factors)
    six = ("Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM")
    checks["Largest day, six factors, 2010 to 2025"] = alpha(spread.loc["2010":"2025"], factors, six)
    checks["Largest day, six factors, 1990 to 2025"] = alpha(spread, factors, six)

    coverage = pd.Series({str(m): c[1] / c[0] for m, c in counts.items()})
    periods = {
        "1990 to 2025": ("1990", "2025"),
        "2010 to 2025": ("2010", "2025"),
        "1990 to 2009": ("1990", "2009"),
    }
    by_period = {}
    for label, (a, b) in periods.items():
        g = groups.loc[a:b]
        market = (factors.loc[g.index, "Mkt-RF"] + factors.loc[g.index, "RF"])
        by_period[label] = {
            "yearly": ((1 + g).prod() ** (12 / len(g)) - 1).round(4).tolist(),
            "volatility": (g.std() * np.sqrt(12)).round(4).tolist(),
            "market": round(float((1 + market).prod() ** (12 / len(g)) - 1), 4),
            "alpha": [round(alpha(g[i] - factors.loc[g.index, "RF"], factors)[0], 4) for i in range(5)],
        }

    print("members sorted per month: min", min(c[1] for c in counts.values()), "max", max(c[1] for c in counts.values()))
    print("coverage", coverage.iloc[[0, 120, 239, 240, -1]].round(3).to_dict())
    print("average MAX by fifth", mean_max.round(4).tolist())
    print("yearly return", yearly_return.round(4).tolist(), "volatility", volatility.round(4).tolist())
    print("worst fall", drawdown.round(3).tolist(), "growth of $1", wealth.iloc[-1].round(1).tolist())
    print("rose next month", rose.round(3).tolist(), "up 20%", up20.round(4).tolist(), "down 20%", down20.round(4).tolist())
    print("turnover highest fifth", round(turnover, 2), "MAX5", round(turnover5, 2))
    for label, rows in alphas.items():
        print("alpha", label, [(round(a, 4), round(t, 2), round(b, 2)) for a, t, b in rows])
    for label, (a, t, b) in checks.items():
        print("check", label, round(a, 4), "t", round(t, 2), "beta", round(b, 2))
    print("by period", json.dumps(by_period))
    print("highest minus lowest by year", spread_by_year.round(3).to_dict())

    charts = {}
    charts["lsk-fifths"] = {
        "type": "tabs",
        "title": "S&P 500 members sorted on their largest daily return of the month",
        "source": SOURCE,
        "note": [
            "Each month-end, the members of the S&P 500 with at least 15 daily returns that month are sorted into five equal groups on MAX, their largest daily return of the month (Bali, Cakici and Whitelaw, 2011). Each group is held with equal weights through the next month, then sorted again.",
            f"The highest fifth's largest day averaged {mean_max[4]:.1%}, the lowest fifth's {mean_max[0]:.1%}. Returns are price returns with dividends where FinancialModelingPrep adjusts for them, before costs.",
        ],
        "tabs": [
            {
                "label": "Return",
                "type": "bar",
                "subtitle": "Return a year in the month after the sort, compounded, January 1990 to December 2025",
                "format": "percent",
                "x": LABELS,
                "series": [{"name": "Return a year", "data": [r(v) for v in yearly_return]}],
            },
            {
                "label": "Volatility",
                "type": "bar",
                "subtitle": "Volatility of the monthly returns, a year, January 1990 to December 2025",
                "format": "percent",
                "x": LABELS,
                "series": [{"name": "Volatility a year", "data": [r(v) for v in volatility]}],
            },
            {
                "label": "Worst fall",
                "type": "bar",
                "subtitle": "Largest fall from a peak of month-end values, January 1990 to December 2025",
                "format": "percent",
                "x": LABELS,
                "series": [{"name": "Largest fall", "data": [r(v) for v in drawdown]}],
            },
        ],
    }
    months = [str(p) for p in wealth.index]
    charts["lsk-growth"] = {
        "type": "tabs",
        "title": "The fifths with the smallest and the largest daily jumps",
        "source": SOURCE,
        "note": [
            f"Value of one dollar, equal-weighted and rebalanced monthly, before costs: {wealth.iloc[-1, 0]:.0f} dollars for the lowest fifth and {wealth.iloc[-1, 4]:.0f} for the highest by December 2025.",
            "Before about 2010 many former members are missing from the data, which lifts both lines; the gap between them is the comparison that matters.",
        ],
        "tabs": [
            {
                "label": "Value of $1",
                "type": "line",
                "log": True,
                "subtitle": "Value of one dollar invested in January 1990, log scale, month-end, to December 2025",
                "format": "number",
                "x": months,
                "series": [
                    {"name": "Lowest MAX", "data": [r(v, 3) for v in wealth[0]]},
                    {"name": "Highest MAX", "data": [r(v, 3) for v in wealth[4]]},
                ],
                "markers": [{"x": "2000-03", "label": "Dot-com peak"}, {"x": "2009-03", "label": "2009 low"}],
            },
            {
                "label": "Gap by year",
                "type": "bar",
                "subtitle": "Return of the highest fifth minus the lowest fifth in each calendar year, percentage points, 1990 to 2025",
                "format": "percent",
                "x": [str(y) for y in spread_by_year.index],
                "series": [{"name": "Highest minus lowest", "data": [r(v) for v in spread_by_year]}],
            },
        ],
    }
    charts["lsk-alpha"] = {
        "type": "tabs",
        "title": "Return beyond what the market risk of each fifth explains",
        "source": SOURCE,
        "note": [
            "CAPM alpha: the intercept of a regression of each fifth's monthly return over the Treasury bill on the US market's (Kenneth French's Mkt-RF), times 12. Market beta from the same regression: "
            + ", ".join(f"{b:.2f}" for _, _, b in alphas["2010 to 2025"])
            + " from the lowest to the highest fifth, 2010 to 2025.",
            f"Highest minus lowest fifth, 2010 to 2025: {checks['Largest day, 2010 to 2025'][0]:.2%} a year, t-value {checks['Largest day, 2010 to 2025'][1]:.1f}; 1990 to 2025: {checks['Largest day, 1990 to 2025'][0]:.1%}, t-value {checks['Largest day, 1990 to 2025'][1]:.1f}.",
            "Before about 2010 the companies with prices in the data did better than the index as a whole, so every fifth has a large alpha over 1990 to 2025.",
        ],
        "tabs": [
            {
                "label": label,
                "type": "bar",
                "subtitle": f"CAPM alpha a year against the US market, monthly returns, {label}",
                "format": "percent",
                "x": LABELS,
                "series": [{"name": "Alpha a year", "data": [r(a) for a, _, _ in rows]}],
            }
            for label, rows in alphas.items()
        ][::-1],
    }
    charts["lsk-tails"] = {
        "type": "bar",
        "title": "Big wins and big losses in the month after the sort",
        "subtitle": "Share of member-months with a return above +20% and below -20% in the next month, by fifth of MAX, January 1990 to December 2025",
        "source": SOURCE,
        "note": [
            f"Each member in each month counts once: {len(outcomes):,} member-months. The share that rose at all was {rose[0]:.1%} in the lowest fifth and {rose[4]:.1%} in the highest.",
        ],
        "format": "percent",
        "x": LABELS,
        "series": [
            {"name": "Rose more than 20%", "data": [r(v) for v in up20]},
            {"name": "Fell more than 20%", "data": [r(v) for v in down20]},
        ],
    }
    order = [
        "Largest day, 2010 to 2025",
        "Five largest days, 2010 to 2025",
        "Skewness, 2010 to 2025",
        "Largest day, six factors, 2010 to 2025",
    ]
    short = {
        "Largest day, 2010 to 2025": "Largest day",
        "Five largest days, 2010 to 2025": "Five largest days",
        "Skewness, 2010 to 2025": "Skewness",
        "Largest day, six factors, 2010 to 2025": "Largest day, six factors",
    }
    before, after = checks["Largest day, 1990 to 2010"], checks["Largest day, 2011 to 2025"]
    charts["lsk-checks"] = {
        "type": "bar",
        "title": "Alpha of the jumpiest minus the calmest fifth",
        "subtitle": "Alpha a year of the highest fifth minus the lowest fifth, monthly returns, 2010 to 2025, against the US market unless it says six factors",
        "source": SOURCE,
        "note": [
            "Six factors: market, size, value, profitability, investment and momentum, from Kenneth French. Skewness is the skewness of the daily returns within the month, five largest days the average of the five largest daily returns of the month. t-values: "
            + "; ".join(f"{short[k]} {checks[k][1]:.1f}" for k in order)
            + ". A t-value beyond about 2 either way is unlikely to be chance.",
            f"Before and after the paper (largest day, against the market): {before[0]:.1%} a year from 1990 to 2010 (t-value {before[1]:.1f}) and {after[0]:.1%} from 2011 to 2025 (t-value {after[1]:.1f}). The years before 2011 are also the years with prices for fewer members.",
            f"About {turnover:.0%} of the members of the highest fifth change every month. Returns are before costs.",
        ],
        "format": "percent",
        "x": [short[k] for k in order],
        "series": [{"name": "Alpha a year", "data": [r(checks[k][0]) for k in order]}],
    }
    charts["lsk-coverage"] = {
        "type": "line",
        "area": True,
        "title": "S&P 500 members with prices in the data",
        "subtitle": "Share of the members at each month-end with at least 15 daily returns in the data that month, December 1989 to November 2025",
        "source": SOURCE,
        "note": [
            "The members of each month-end are rebuilt from the dated changes of the index, so companies that left it later are included. Prices are missing for many of those that left before about 2010, through failure, takeover or a change of ticker.",
            "Before 2010, measured against the US market, the members with prices beat it in every fifth: "
            + ", ".join(f"{a:.1%}" for a in by_period["1990 to 2009"]["alpha"])
            + " a year from the lowest to the highest fifth, 1990 to 2009.",
        ],
        "format": "percent",
        "x": list(coverage.index),
        "series": [{"name": "Members with prices", "data": [r(v, 3) for v in coverage]}],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
