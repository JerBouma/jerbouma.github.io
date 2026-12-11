"""The charts of /articles/kelly-criterion-stocks.

Writes assets/data/article-charts/kelly-criterion-stocks.json and nothing else. Kenneth French's daily
factors come through the Finance Toolkit without a key; the S&P 500 price index comes from Yahoo Finance
through the Finance Toolkit (FMP key from the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/kelly-criterion-stocks.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import (
    KEN_FRENCH_URL,
    get_kelly_criterion,
    obtain_fama_and_french_dataset,
)

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "kelly-criterion-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2024"
SOURCE_BOTH = (
    "Kenneth French Data Library, Fama/French research factors (daily); S&P Dow Jones Indices, S&P 500 (daily "
    "closing prices) via Yahoo Finance; data to 31 December 2024"
)
MARKET = (
    "The market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ in the CRSP database, "
    "dividends included, as published by Kenneth French. Borrowing and cash earn the one-month Treasury bill rate."
)
LEVERED = (
    "A leveraged portfolio holds a fixed multiple of its capital in the market and is brought back to that multiple "
    "at every close, borrowing the rest at the bill rate. No costs or taxes are taken off."
)
GRID = np.round(np.arange(0, 5.0001, 0.05), 2)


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


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def levered(excess: pd.Series, bills: pd.Series, leverage, spread: float = 0.0, days: float = 252) -> pd.Series:
    """Daily (or monthly) returns of a portfolio held at a fixed multiple of its capital."""
    return bills + leverage * excess - max(leverage - 1, 0) * spread / days


def growth(returns: pd.Series, years: float) -> float:
    """Growth per year, -100% when the portfolio was wiped out."""
    if (returns <= -1).any():
        return -1.0
    return float(np.exp(np.log1p(returns).sum() / years) - 1)


def wealth(returns: pd.Series) -> pd.Series:
    out = (1 + returns.clip(lower=-1)).cumprod()
    return out.where(out > 0)


def best_leverage(excess: pd.Series, bills: pd.Series, years: float, spread: float = 0.0, days: float = 252) -> tuple:
    rates = [growth(levered(excess, bills, lev, spread, days), years) for lev in GRID]
    i = int(np.argmax(rates))
    return float(GRID[i]), float(rates[i]), rates


def month_end(series: pd.Series) -> pd.Series:
    out = series.groupby(series.index.to_period("M")).last()
    out.index = out.index.astype(str)
    return out


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
    factors.index = factors.index.to_timestamp()
    history = factors.loc[:"2024-12-31"]
    data = history.loc["1928-01-01":]
    excess, bills = data["Mkt-RF"], data["RF"]
    years = 97
    facts["days"] = len(data)
    days_per_year = len(data) / years

    kelly = get_kelly_criterion(excess, method="continuous")
    facts["kelly"] = kelly
    facts["excess return per year"] = float(excess.mean() * days_per_year)
    facts["volatility"] = float(excess.std() * np.sqrt(days_per_year))
    facts["kelly standard error"] = float(1 / (facts["volatility"] * np.sqrt(years)))
    facts["kelly 95% interval"] = (kelly - 1.96 * facts["kelly standard error"], kelly + 1.96 * facts["kelly standard error"])
    facts["bills per year"] = growth(bills, years)
    facts["worst day"] = (str(excess.idxmin().date()), float((excess + bills).min()), float(1 / abs(excess.min())))

    # 1. growth per year by leverage
    rates = {}
    for spread in (0.0, 0.01, 0.02):
        lev, rate, curve = best_leverage(excess, bills, years, spread)
        rates[spread] = curve
        above_bills = [GRID[i] for i in range(len(GRID)) if curve[i] > facts["bills per year"]]
        facts[f"best, spread {spread}"] = (lev, rate, float(above_bills[-1]))
    for lev in (1, 0.5, 2, 3, 4, 5):
        facts[f"growth at {lev}x"] = growth(levered(excess, bills, lev), years)
    frame = pd.DataFrame({"bills": rates[0.0], "spread": rates[0.01]}, index=[f"{lev:g}x" for lev in GRID])
    out["kc-growth"] = chart(
        "line",
        "Growth per year of the US stock market by leverage",
        frame,
        {"bills": "Bill rate", "spread": "Bill rate plus 1 point"},
        xname="Leverage, times the capital",
        subtitle="Growth per year, dividends reinvested, of a portfolio held at a fixed multiple of its capital in the US stock market and rebalanced daily, January 1928 to December 2024",
        note=[
            MARKET,
            LEVERED + " A portfolio below -100% on a day is wiped out; at 5.8 times the capital that happened on 19 October 1987.",
            f"The highest growth, {facts['best, spread 0.0'][1]:.1%} a year, came at {facts['best, spread 0.0'][0]:g} times the capital, against {facts['growth at 1x']:.1%} for the market and {facts['bills per year']:.1%} for bills.",
        ],
        source=SOURCE,
    )

    # 2. the paths of the market, half Kelly and full Kelly
    paths = {"market": wealth(levered(excess, bills, 1)), "half": wealth(levered(excess, bills, kelly / 2)), "full": wealth(levered(excess, bills, kelly))}
    for name, path in paths.items():
        fall = path / path.cummax() - 1
        under = (fall < 0).astype(int)
        spell = (under != under.shift()).cumsum()
        longest = under.groupby(spell).sum().idxmax()
        stretch = fall[spell == longest]
        facts[f"path {name}"] = {
            "growth": growth(path.pct_change().fillna(path.iloc[0] - 1), years),
            "end value": float(path.iloc[-1]),
            "deepest fall": (str(fall.idxmin().date()), float(fall.min())),
            "longest below peak": (str(stretch.index[0].date()), str(stretch.index[-1].date()), round(len(stretch) / days_per_year, 1)),
            "19 October 1987": float(path.pct_change().loc["1987-10-19"]),
        }
    facts["half kelly share of the extra growth"] = (facts["path half"]["growth"] - facts["bills per year"]) / (facts["path full"]["growth"] - facts["bills per year"])
    # ten- and thirty-year stretches, starting every month
    for span, last in ((10, "2015-01-01"), (30, "1995-01-01")):
        rows = []
        for start in pd.date_range("1928-01-01", last, freq="MS"):
            end = start + pd.DateOffset(years=span) - pd.Timedelta(days=1)
            part_excess, part_bills = excess.loc[start:end], bills.loc[start:end]
            rows.append([growth(levered(part_excess, part_bills, lev), span) for lev in (1, kelly / 2, kelly)])
        windows = pd.DataFrame(rows, columns=["market", "half", "full"])
        facts[f"{span}-year stretches"] = {
            "count": len(windows),
            "full behind market": float((windows["full"] < windows["market"]).mean()),
            "full behind half": float((windows["full"] < windows["half"]).mean()),
            "full lost money": float((windows["full"] < 0).mean()),
        }
    lows = {name: path.groupby(path.index.to_period("M")).min() for name, path in paths.items()}
    levels = pd.DataFrame({name: month_end(path) for name, path in paths.items()})
    falls = pd.DataFrame({name: (low / path.cummax().groupby(path.index.to_period("M")).last()) - 1 for (name, low), path in zip(lows.items(), paths.values())})
    falls.index = falls.index.astype(str)
    names = {"market": "Market", "half": f"Half Kelly, {kelly / 2:.2f}x", "full": f"Full Kelly, {kelly:.2f}x"}
    out["kc-paths"] = {
        "type": "tabs",
        "title": "The US stock market at full Kelly, half Kelly and without leverage",
        "subtitle": f"Value of $1 invested in January 1928 and fall from the previous peak, US stock market held at 1, {kelly / 2:.2f} and {kelly:.2f} times the capital and rebalanced daily, month ends, January 1928 to December 2024",
        "note": [
            f"Full Kelly is the multiple of the capital that maximised growth over the whole period: the average daily return above bills divided by its variance, {kelly:.2f}. Half Kelly is half of it. Both use the full history, so nobody knew them in 1928.",
            MARKET,
            LEVERED + " The fall from the peak uses the lowest close in each month.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Value of $1", chart("line", "Value of $1 invested in January 1928", levels, names, fmt="price", digits=4, log=True)),
            tab("Fall from peak", chart("line", "Fall from the previous peak", falls, names)),
        ],
    }

    # 3. the Kelly fraction per decade
    periods = {"1928 to 1939": ("1928", "1939")}
    periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1940, 2020, 10)})
    periods["2020 to 2024"] = ("2020", "2024")
    decades = pd.Series({label: get_kelly_criterion(excess.loc[a:b], method="continuous") for label, (a, b) in periods.items()})
    facts["kelly per decade"] = decades.round(2).to_dict()
    yearly = excess.groupby(excess.index.year).apply(lambda part: get_kelly_criterion(part, method="continuous"))
    facts["kelly per year"] = {"lowest": (int(yearly.idxmin()), float(yearly.min())), "highest": (int(yearly.idxmax()), float(yearly.max())), "negative": int((yearly < 0).sum()), "above 5": int((yearly > 5).sum())}
    facts["kelly 30 years standard error"] = float(1 / (facts["volatility"] * np.sqrt(30)))
    out["kc-decades"] = chart(
        "bar",
        "Kelly fraction of the US stock market per decade",
        decades.to_frame("kelly"),
        {"kelly": "Kelly fraction"},
        fmt="multiple",
        digits=3,
        subtitle="Average daily return of the US stock market above Treasury bills divided by its variance, times the capital, per decade, January 1928 to December 2024",
        note=[
            "The Kelly fraction is the multiple of the capital that maximises the expected logarithmic growth of wealth when returns are close to normally distributed: the average return above the bill rate divided by the variance of that return.",
            f"Over the whole period it was {kelly:.2f}. With a volatility of {facts['volatility']:.1%} a year, 97 years of data still leave a 95% interval from {facts['kelly 95% interval'][0]:.1f} to {facts['kelly 95% interval'][1]:.1f}.",
            MARKET,
        ],
        source=SOURCE,
    )

    # 4. the Kelly fraction with the data of the time
    full_excess = history["Mkt-RF"]
    estimates = {}
    for year in range(1937, 2025):
        estimates[year] = {
            "all": get_kelly_criterion(full_excess.loc[: str(year - 1)], method="continuous"),
            "ten": get_kelly_criterion(full_excess.loc[str(year - 10) : str(year - 1)], method="continuous"),
        }
    estimates = pd.DataFrame(estimates).T
    later = history.loc["1937-01-01":]
    later_years = 88

    def as_of_time(column: str, fraction: float) -> pd.Series:
        lev = pd.Series(later.index.year.map(estimates[column]).to_numpy() * fraction, index=later.index)
        return later["RF"] + lev * later["Mkt-RF"]

    runs = {
        "market": later["RF"] + later["Mkt-RF"],
        "all full": as_of_time("all", 1),
        "all half": as_of_time("all", 0.5),
        "ten full": as_of_time("ten", 1),
        "ten half": as_of_time("ten", 0.5),
    }
    for name, returns in runs.items():
        path = wealth(returns)
        fall = path / path.cummax() - 1
        ruined = returns[returns <= -1]
        facts[f"as of the time, {name}"] = {
            "growth": growth(returns, later_years),
            "deepest fall": (str(fall.idxmin().date()), float(fall.min())) if not len(ruined) else None,
            "wiped out": str(ruined.index[0].date()) if len(ruined) else None,
        }
    facts["estimates"] = {
        "all, range": (float(estimates["all"].min()), int(estimates["all"].idxmin()), float(estimates["all"].max()), int(estimates["all"].idxmax())),
        "ten, range": (float(estimates["ten"].min()), int(estimates["ten"].idxmin()), float(estimates["ten"].max()), int(estimates["ten"].idxmax())),
        "ten, 1962": float(estimates.loc[1962, "ten"]),
        "28 May 1962": float(later.loc["1962-05-28", "Mkt-RF"] + later.loc["1962-05-28", "RF"]),
    }
    since_1937 = pd.DataFrame({name: month_end(wealth(runs[name])) for name in ("market", "all full", "all half", "ten full")})
    out["kc-time"] = {
        "type": "tabs",
        "title": "The Kelly fraction with the data of the time",
        "subtitle": "Kelly fraction of the US stock market estimated at the end of each year from all daily returns since July 1926 or from the past ten years, 1937 to 2024; and the value of $1 invested in January 1937 at that fraction, rebalanced daily, month ends to December 2024",
        "note": [
            "Each year uses the fraction estimated from the daily returns up to the end of the year before, so the portfolio only knows what was known then. A negative fraction is a short position.",
            f"At the ten-year estimate the portfolio held {facts['estimates']['ten, 1962']:.1f} times its capital in 1962, and the market's fall of {abs(facts['estimates']['28 May 1962']):.1%} on 28 May 1962 wiped it out, which is where its line ends.",
            LEVERED,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Estimated fraction", chart("line", "Kelly fraction estimated at the end of the year before", estimates, {"all": "All data since 1926", "ten": "Past ten years"}, fmt="multiple", digits=3)),
            tab(
                "Value of $1",
                chart(
                    "line",
                    "Value of $1 invested in January 1937",
                    since_1937,
                    {"market": "Market", "all full": "Full Kelly, all data", "all half": "Half Kelly, all data", "ten full": "Full Kelly, past ten years"},
                    fmt="price",
                    digits=4,
                    log=True,
                    directLabels=False,
                ),
            ),
        ],
    }

    # 5. sensitivity: the leverage with the highest growth under other assumptions
    checks = {}
    checks["Daily, bill rate, 1928 to 2024"] = facts["best, spread 0.0"][0]
    checks["Borrowing at bills plus 1 point"] = facts["best, spread 0.01"][0]
    checks["Borrowing at bills plus 2 points"] = facts["best, spread 0.02"][0]
    monthly_total = (1 + excess + bills).groupby(excess.index.to_period("M")).prod() - 1
    monthly_bills = (1 + bills).groupby(bills.index.to_period("M")).prod() - 1
    monthly_excess = monthly_total - monthly_bills
    checks["Rebalanced monthly"] = best_leverage(monthly_excess, monthly_bills, years, days=12)[0]
    facts["monthly"] = {"kelly": get_kelly_criterion(monthly_excess, method="continuous"), "best": best_leverage(monthly_excess, monthly_bills, years, days=12)[:2], "worst month": (str(monthly_total.idxmin()), float(monthly_total.min()))}
    for label, (a, b) in {"1928 to 1956": ("1928", "1956"), "1957 to 2024": ("1957", "2024"), "1933 to 2024": ("1933", "2024")}.items():
        span = int(b) - int(a) + 1
        lev, rate, _ = best_leverage(excess.loc[a:b], bills.loc[a:b], span)
        checks[label] = lev
        facts[f"period {label}"] = {"best": lev, "growth": rate, "kelly": get_kelly_criterion(excess.loc[a:b], method="continuous"), "market": growth(levered(excess.loc[a:b], bills.loc[a:b], 1), span)}

    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1927-12-30", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=6)
    prices = toolkit.get_historical_data(period="daily")
    close = prices["Close"] if "Close" in prices else prices.xs("Close", axis=1, level=0)
    close = close.squeeze()
    close.index = close.index.to_timestamp() if hasattr(close.index, "to_timestamp") else pd.to_datetime(close.index)
    sp = pd.concat([close.pct_change(), bills], axis=1, join="inner").loc["1928-01-01":].dropna()
    sp.columns = ["return", "bills"]
    sp_excess = sp["return"] - sp["bills"]
    lev, rate, _ = best_leverage(sp_excess, sp["bills"], years)
    checks["S&P 500 price index, no dividends"] = lev
    facts["s&p 500 price index"] = {"kelly": get_kelly_criterion(sp_excess, method="continuous"), "best": lev, "growth": rate, "days": len(sp)}

    order = list(checks)
    out["kc-check"] = {
        "type": "hbar",
        "title": "Leverage with the highest growth under other assumptions",
        "subtitle": "Fixed multiple of the capital in the US stock market with the highest growth per year in hindsight, in steps of 0.05, daily rebalancing unless stated, January 1928 to December 2024 unless stated",
        "x": order,
        "series": [{"name": "Leverage", "data": [round(checks[name], 2) for name in order]}],
        "format": "multiple",
        "highlight": 0,
        "note": [
            "Each bar searches the multiples from 0 to 5 times the capital for the one with the highest growth over the period; borrowing costs the bill rate plus the stated spread.",
            "The S&P 500 line uses the price index alone, without dividends, as many backtests do. Monthly rebalancing compounds the daily returns into months and resets the multiple at each month end.",
            MARKET,
        ],
        "source": SOURCE_BOTH,
    }

    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
