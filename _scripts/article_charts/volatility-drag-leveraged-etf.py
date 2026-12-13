"""The charts of /articles/volatility-drag-leveraged-etf.

Writes assets/data/article-charts/volatility-drag-leveraged-etf.json and nothing else. Index and fund prices
come from Yahoo Finance through the Finance Toolkit (FMP key from the environment, never written); Kenneth
French's daily factors come through the Finance Toolkit without a key:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volatility-drag-leveraged-etf.py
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

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "volatility-drag-leveraged-etf"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_FUNDS = (
    "ProShares Ultra S&P500 (SSO) and UltraPro S&P500 (UPRO), adjusted daily closes, and S&P 500 daily closes via "
    "Yahoo Finance; 13-week Treasury bill yield (^IRX) via Yahoo Finance; data to 31 December 2025"
)
SOURCE_CHECK = (
    "S&P Dow Jones Indices, S&P 500, and Nasdaq, Nasdaq-100 (daily closing prices) via Yahoo Finance; Kenneth French "
    "Data Library, Fama/French research factors (daily); data to 31 December 2025"
)
FUND = (
    "A fund at 2 or 3 times is simulated as earning 2 or 3 times the daily price change of the S&P 500 every day, "
    "which is what a daily leveraged fund aims for. No fees, financing costs or dividends are included."
)
LEVERAGES = {1: "S&P 500", 2: "2x daily", 3: "3x daily"}


def values(series, digits: int = 5) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt="percent", digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def growth(returns: pd.Series, years: float) -> float:
    """Growth per year of a series of daily returns."""
    return float((1 + returns).prod() ** (1 / years) - 1)


def years_between(returns: pd.Series) -> float:
    return (returns.index[-1] - returns.index[0]).days / 365.25


def close_prices(prices: pd.DataFrame, column: str = "Close") -> pd.DataFrame:
    out = prices[column].copy()
    out.index = out.index.to_timestamp()
    return out


def month_end(series: pd.Series) -> pd.Series:
    out = series.groupby(series.index.to_period("M")).last()
    out.index = out.index.astype(str)
    return out


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    toolkit = Toolkit(
        ["^GSPC", "^NDX", "SSO", "UPRO", "^IRX"],
        api_key=KEY,
        start_date="1927-12-30",
        end_date="2025-12-31",
        enforce_source="YahooFinance",
        benchmark_ticker=None,
    )
    prices = toolkit.get_historical_data(period="daily")
    close, adjusted = close_prices(prices), close_prices(prices, "Adj Close")

    sp500 = close["^GSPC"].dropna().pct_change().loc["1928-01-01":"2025-12-31"].dropna()
    years = 98
    facts["days"] = len(sp500)
    facts["volatility"] = float(sp500.std() * np.sqrt(len(sp500) / years))
    facts["average return per year"] = float(sp500.mean() * len(sp500) / years)

    # 1. the value of $1 at 1, 2 and 3 times the daily change, and the fall from the peak
    value = pd.DataFrame({lev: (1 + lev * sp500).cumprod() for lev in LEVERAGES})
    fall = value / value.cummax() - 1
    for lev in LEVERAGES:
        trough = fall[lev].idxmin()
        peak = value[lev].loc[:trough].idxmax()
        back = value[lev].loc[trough:] >= value[lev].loc[peak]
        facts[f"{lev}x"] = {
            "growth": growth(lev * sp500, years),
            "end value": float(value[lev].iloc[-1]),
            "deepest fall": float(fall[lev].min()),
            "peak": str(peak.date()),
            "trough": str(trough.date()),
            "back above peak": str(back.idxmax().date()) if back.any() else None,
            "fall 2007 to 2009": float((value[lev].loc["2007":"2009"] / value[lev].loc["2007":"2009"].cummax() - 1).min()),
        }
    out["vd-paths"] = {
        "type": "tabs",
        "title": "The S&P 500 at one, two and three times its daily change",
        "subtitle": "Value of $100 invested in January 1928 and fall from the previous peak, S&P 500 price index and funds earning 2 or 3 times its daily price change, month ends, January 1928 to December 2025",
        "note": [
            FUND,
            f"The index is a price index, so the {facts['1x']['growth']:.1%} a year of the S&P 500 leaves out dividends; the check further down adds them, with the cost of borrowing.",
            "The value of $1 is on a log scale, so equal distances are equal percentage changes.",
        ],
        "source": SOURCE_SP,
        "tabs": [
            {**chart("line", "Value of $100", (100 * value).apply(month_end), {lev: name for lev, name in LEVERAGES.items()}, fmt="price", digits=3, log=True), "label": "Value of $100"},
            {**chart("line", "Fall from the previous peak", fall.apply(lambda s: s.groupby(s.index.to_period("M")).min()).set_axis(month_end(value[1]).index), {lev: name for lev, name in LEVERAGES.items()}), "label": "Fall from the peak"},
        ],
    }

    # 2. each year: the log return of the fund less L times the log return of the index, against the variance
    log_returns = pd.DataFrame({lev: np.log1p(lev * sp500).groupby(sp500.index.year).sum() for lev in LEVERAGES})
    simple = np.expm1(log_returns)
    variance = sp500.groupby(sp500.index.year).var() * sp500.groupby(sp500.index.year).count()
    volatility = np.sqrt(variance)
    tabs = []
    for lev in (2, 3):
        gap = log_returns[lev] - lev * log_returns[1]
        slope, intercept = np.polyfit(variance, gap, 1)
        facts[f"{lev}x drag fit"] = {"slope": float(slope), "r2": float(np.corrcoef(variance, gap)[0, 1] ** 2), "formula": -(lev**2 - lev) / 2}
        facts[f"{lev}x years below {lev} times the index"] = int((simple[lev] < lev * simple[1]).sum())
        named = {1932, 1933, 1954, 1987, 2008, 2011, 2020}
        points = [
            {"name": str(year), "x": round(float(volatility[year]), 4), "y": round(float(gap[year]), 4), **({} if year in named else {"label": False})}
            for year in gap.index
        ]
        grid = np.linspace(0, float(volatility.max()) + 0.02, 30)
        tabs.append({
            "type": "scatter",
            "label": f"{lev}x daily",
            "title": f"{lev}x fund against {lev} times the index",
            "xname": "Volatility of the S&P 500 that year",
            "yname": f"Log return of the {lev}x fund less {lev} times that of the index",
            "xformat": "percent",
            "yformat": "percent",
            "highlight": [i for i, year in enumerate(gap.index) if year in (2011, 1987)],
            "points": points,
            "curve": [[round(float(x), 4), round(float(-(lev**2 - lev) / 2 * x**2), 4)] for x in grid],
        })
    facts["years"] = {year: {"index": float(simple.loc[year, 1]), "2x": float(simple.loc[year, 2]), "3x": float(simple.loc[year, 3]), "volatility": float(volatility[year])} for year in (1931, 1932, 1933, 1954, 1958, 1987, 2008, 2011, 2015, 2020, 2022, 2024, 2025)}
    out["vd-drag"] = {
        "type": "tabs",
        "title": "What a leveraged fund lost to volatility each year",
        "subtitle": "Each calendar year: log return of a fund earning 2 or 3 times the daily price change of the S&P 500 less 2 or 3 times the log return of the index, against the index's volatility that year, with the formula's line, 1928 to 2025",
        "note": [
            FUND,
            "The line is the drag the formula gives: half of the leverage squared less the leverage, times the variance of the index that year. For 2x that is the variance itself, for 3x three times the variance.",
            f"The fitted slope against the variance was {facts['2x drag fit']['slope']:.2f} for 2x (the formula says -1) and {facts['3x drag fit']['slope']:.2f} for 3x (the formula says -3). The variance explained {facts['2x drag fit']['r2']:.1%} and {facts['3x drag fit']['r2']:.1%} of the gap (R squared).",
        ],
        "source": SOURCE_SP,
        "tabs": tabs,
    }

    # 3. growth per year per decade
    periods = {"1928 to 1939": ("1928", "1939")}
    periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1940, 2020, 10)})
    periods["2020 to 2025"] = ("2020", "2025")
    decades = pd.DataFrame({
        label: {lev: growth(lev * sp500.loc[start:end], int(end) - int(start) + 1) for lev in LEVERAGES}
        for label, (start, end) in periods.items()
    }).T
    vol_decades = pd.Series({label: float(sp500.loc[start:end].std() * np.sqrt(len(sp500.loc[start:end]) / (int(end) - int(start) + 1))) for label, (start, end) in periods.items()})
    facts["decades"] = decades.round(4).to_dict(orient="index")
    facts["decade volatility"] = vol_decades.round(3).to_dict()
    out["vd-decades"] = chart(
        "bar",
        "Growth per year of the S&P 500 at one, two and three times its daily change by decade",
        decades,
        LEVERAGES,
        subtitle="Growth per year of the S&P 500 price index and of funds earning 2 or 3 times its daily price change, per decade, January 1928 to December 2025",
        note=[
            FUND,
            f"Volatility per decade ran from {vol_decades.min():.1%} in the {vol_decades.idxmin()} to {vol_decades.max():.1%} in {vol_decades.idxmax()}.",
        ],
        source=SOURCE_SP,
    )

    # 4. the real funds against their target, and the bill rate
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
    factors.index = factors.index.to_timestamp()
    factors = factors.loc["1928-01-01":"2025-12-31"]
    # the 13-week Treasury bill yield, averaged per year (the daily French bill return is rounded to 0.01%)
    bill_yield = close["^IRX"].dropna() / 100
    bills_per_year = bill_yield.groupby(bill_yield.index.year).mean()

    gaps = {}
    for fund, lev, first in (("SSO", 2, 2007), ("UPRO", 3, 2010)):
        fund_returns = adjusted[fund].dropna().pct_change().loc[:"2025-12-31"].dropna()
        target = lev * close["^GSPC"].pct_change().loc[fund_returns.index]
        fund_year = (1 + fund_returns).groupby(fund_returns.index.year).prod()
        target_year = (1 + target).groupby(target.index.year).prod()
        gaps[fund] = (fund_year / target_year - 1).loc[first:]
        span = years_between(fund_returns)
        facts[fund] = {
            "first day": str(fund_returns.index[0].date()),
            "growth": growth(fund_returns, span),
            "target growth": growth(target, span),
            "index growth": growth(target / lev, span),
            "deepest fall": float(((1 + fund_returns).cumprod() / (1 + fund_returns).cumprod().cummax() - 1).min()),
            "gap per year": gaps[fund].round(4).to_dict(),
        }
    frame = pd.DataFrame(gaps).reindex(range(2007, 2026))
    frame["bills"] = bills_per_year.loc[2007:2025]
    facts["bills"] = frame["bills"].round(4).to_dict()
    facts["gap correlation with bills"] = {fund: float(frame[[fund, "bills"]].dropna().corr().iloc[0, 1]) for fund in gaps}
    out["vd-funds"] = chart(
        "line",
        "Return of leveraged S&P 500 funds against their daily target",
        frame,
        {"SSO": "SSO (2x)", "UPRO": "UPRO (3x)", "bills": "Treasury bill yield"},
        subtitle="Return per calendar year of ProShares Ultra S&P500 (SSO) and UltraPro S&P500 (UPRO), dividends reinvested, relative to 2 or 3 times the daily price change of the S&P 500 compounded, and the average 13-week Treasury bill yield, 2007 to 2025",
        note=[
            "A fund's yearly return is divided by that of its target, 2 or 3 times the daily price change of the S&P 500 compounded over the year, less one. Above zero the fund did better than its target.",
            "The fund holds shares and swaps or futures worth 2 or 3 times its capital: it earns the dividends on that exposure and pays financing on the borrowed part, at a rate that moves with Treasury bills, plus its fees.",
            f"SSO's first prices are from {facts['SSO']['first day']} and UPRO's from {facts['UPRO']['first day']}; the chart starts with each fund's first full year.",
            f"The correlation of the yearly gap with the average bill yield was {facts['gap correlation with bills']['UPRO']:.2f} for UPRO and {facts['gap correlation with bills']['SSO']:.2f} for SSO.",
        ],
        source=SOURCE_FUNDS,
    )

    # 5. sensitivity: other periods, another market, and with dividends and borrowing costs
    checks = {}
    for label, (start, end) in {"1928-2025": ("1928", "2025"), "1928-1949": ("1928", "1949"), "1950-2025": ("1950", "2025"), "2000-2025": ("2000", "2025"), "Jul 2009-2025": ("2009-07-01", "2025")}.items():
        sample = sp500.loc[start:end]
        checks[label] = {lev: growth(lev * sample, years_between(sample) if "Jul" in label else int(end) - int(start[:4]) + 1) for lev in LEVERAGES}
    nasdaq = close["^NDX"].dropna().pct_change().loc["1985-10-02":"2025-12-31"].dropna()
    checks["Nasdaq-100"] = {lev: growth(lev * nasdaq, years_between(nasdaq)) for lev in LEVERAGES}
    for lev in (2, 3):
        path = (1 + lev * nasdaq).cumprod()
        drop = path / path.cummax() - 1
        trough = drop.idxmin()
        peak = path.loc[:trough].idxmax()
        back = path.loc[trough:] >= path.loc[peak]
        facts[f"nasdaq {lev}x"] = {"deepest fall": float(drop.min()), "peak": str(peak.date()), "trough": str(trough.date()), "back above peak": str(back.idxmax().date()) if back.any() else None}
    excess, bills = factors["Mkt-RF"], factors["RF"]
    days_per_year = len(factors) / years
    checks["With dividends"] = {lev: growth(bills + lev * excess, years) for lev in LEVERAGES}
    checks["Less 0.9% fee"] = {lev: growth(bills + lev * excess - (0.009 / days_per_year if lev > 1 else 0), years) for lev in LEVERAGES}
    check = pd.DataFrame(checks).T
    facts["checks"] = check.round(4).to_dict(orient="index")
    out["vd-check"] = chart(
        "bar",
        "Growth per year at one, two and three times the daily change in other samples",
        check,
        LEVERAGES,
        subtitle="Growth per year of the index and of funds earning 2 or 3 times its daily change: the S&P 500 price index over five periods, the Nasdaq-100 from October 1985 to December 2025, and the US market with dividends, borrowing at the bill rate, with and without a 0.9% fee, 1928 to 2025",
        note=[
            "The S&P 500 and Nasdaq-100 bars use price indices, without dividends, fees or financing costs.",
            "The last two groups use Kenneth French's value-weighted return of all US shares, dividends included: a fund at 2 or 3 times earns the bill rate plus 2 or 3 times the market's return above bills each day. The fee is taken off the leveraged funds only.",
            f"At 3 times, the Nasdaq-100 fell {abs(facts['nasdaq 3x']['deepest fall']):.2%} from March 2000 to March 2009.",
        ],
        source=SOURCE_CHECK,
    )
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
