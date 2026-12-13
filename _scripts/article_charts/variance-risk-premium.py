"""The charts of /articles/variance-risk-premium.

Writes assets/data/article-charts/variance-risk-premium.json and nothing else. The Cboe volatility indices
(VIX, VXN, VXD, GVZ, OVX), the S&P 500, Nasdaq-100 and Dow Jones Industrial Average, and the GLD and USO funds
come from Yahoo Finance through the Finance Toolkit (FMP key from the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/variance-risk-premium.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "variance-risk-premium"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SP = "Cboe, VIX Index, and S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance, data to 31 December 2025"
SOURCE_MARKETS = (
    "Cboe, VIX, VXN, VXD, Gold ETF and Crude Oil ETF volatility indices; S&P Dow Jones Indices; Nasdaq; "
    "SPDR Gold Shares and United States Oil Fund (daily closes) via Yahoo Finance, data to 31 December 2025"
)

MARKETS = {
    "S&P 500": ("^VIX", "^GSPC"),
    "Nasdaq-100": ("^VXN", "^NDX"),
    "Dow": ("^VXD", "^DJI"),
    "Gold": ("^GVZ", "GLD"),
    "Oil": ("^OVX", "USO"),
}


def close(ticker: str) -> pd.Series:
    toolkit = Toolkit(
        [ticker], api_key=KEY, start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None
    )
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series.loc[:"2025-12-31"].dropna()


def forward_volatility(price: pd.Series, implied: pd.Series, start: str, end: str = "2025-11-28") -> pd.DataFrame:
    """Each day's implied volatility next to the realised volatility of the next 21 trading days (annualised)."""
    squared = np.log(price).diff() ** 2
    ahead = squared[::-1].rolling(21).sum()[::-1].shift(-1) * 252 / 21
    frame = pd.DataFrame({"implied": implied, "realised": np.sqrt(ahead) * 100}).dropna()
    return frame.loc[start:end]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    vix, sp500 = close("^VIX"), close("^GSPC")
    squared = np.log(sp500).diff() ** 2

    # daily: the VIX against the realised volatility of the next 21 trading days
    daily = forward_volatility(sp500, vix, "1990-01-01")
    facts["days"] = len(daily)
    facts["share vix above"] = (daily["implied"] > daily["realised"]).mean()
    by_year = (daily["implied"] > daily["realised"]).groupby(daily.index.year).mean()
    facts["lowest share in a calendar year"] = (by_year.idxmin(), round(by_year.min(), 3))
    facts["mean vix"] = daily["implied"].mean()
    facts["mean realised"] = daily["realised"].mean()
    facts["median gap"] = (daily["implied"] - daily["realised"]).median()
    facts["variance premium (points)"] = ((daily["implied"] ** 2) - (daily["realised"] ** 2)).mean()
    facts["mean realised/implied variance"] = (daily["realised"] ** 2 / daily["implied"] ** 2).mean()
    facts["median realised/implied variance"] = (daily["realised"] ** 2 / daily["implied"] ** 2).median()
    decades = {"1990 to 1999": ("1990", "1999"), "2000 to 2009": ("2000", "2009"), "2010 to 2019": ("2010", "2019"), "2020 to 2025": ("2020", "2025")}
    facts["by decade"] = {
        name: (
            round(part["implied"].mean(), 1),
            round(part["realised"].mean(), 1),
            round((part["implied"] > part["realised"]).mean(), 3),
            round(((part["implied"] ** 2) - (part["realised"] ** 2)).mean(), 1),
        )
        for name, (a, b) in decades.items()
        for part in [daily.loc[a:b]]
    }

    # monthly, no overlap: VIX at the last close of a month, realised volatility over the next calendar month
    month_vix = vix.resample("ME").last()
    month_var = squared.resample("ME").sum() / squared.resample("ME").count() * 252
    months = pd.DataFrame(
        {"vix": month_vix, "realised": np.sqrt(month_var.shift(-1)) * 100, "past": np.sqrt(month_var) * 100}
    ).loc["1990-01":"2025-11"].dropna()
    label = [(d + pd.offsets.MonthBegin(1)).strftime("%Y-%m") for d in months.index]
    facts["months"] = len(months)
    facts["months vix above"] = int((months["vix"] > months["realised"]).sum())

    out["vrp-gap"] = {
        "type": "line",
        "title": "VIX against the S&P 500 volatility that followed",
        "subtitle": "VIX at the last close before each month, and the annualised volatility of the S&P 500's daily log returns during that month, January 1990 to December 2025, in percent",
        "x": label,
        "series": [
            {"name": "VIX", "data": values(months["vix"], 2)},
            {"name": "Realised volatility", "data": values(months["realised"], 2)},
        ],
        "directLabels": False,
        "format": "number",
        "note": [
            "The VIX is the 30-day volatility implied by S&P 500 option prices, annualised. Realised volatility is the square root of the average squared daily log return in the calendar month, times 252, with no mean taken off, as in a variance swap.",
            f"On a daily basis, with the 21 trading days after each close, the VIX was above the volatility that followed on {facts['share vix above']:.0%} of the {len(daily):,} trading days from January 1990 to November 2025.",
        ],
        "source": SOURCE_SP,
    }

    # the payoff of selling one month of variance at the VIX squared, in variance points (volatility squared)
    months["payoff"] = months["vix"] ** 2 - months["realised"] ** 2
    facts["payoff mean"] = months["payoff"].mean()
    facts["payoff median"] = months["payoff"].median()
    facts["losing months"] = int((months["payoff"] < 0).sum())
    facts["total"] = months["payoff"].sum()
    facts["gains"] = months.loc[months["payoff"] > 0, "payoff"].sum()
    facts["losses"] = months.loc[months["payoff"] < 0, "payoff"].sum()
    worst = months["payoff"].nsmallest(5)
    facts["five worst"] = {(d + pd.offsets.MonthBegin(1)).strftime("%Y-%m"): round(v) for d, v in worst.items()}
    facts["five worst sum"] = worst.sum()
    cumulative = months["payoff"].cumsum()
    facts["peak before 2008"] = cumulative.loc[:"2008-07"].max()
    facts["after 2008-11"] = cumulative.loc["2008-11"].iloc[0]
    facts["before 2020-02"] = cumulative.loc["2020-01"].iloc[0]
    facts["after 2020-03"] = cumulative.loc["2020-02"].iloc[0]
    out["vrp-seller"] = {
        "type": "line",
        "title": "Cumulative payoff of selling S&P 500 variance one month at a time",
        "subtitle": "Sum of the monthly VIX squared minus the realised variance of the S&P 500 in the month that follows, in variance points (a VIX of 20 is 400), January 1990 to December 2025",
        "x": label,
        "series": [{"name": "Cumulative payoff", "data": values(cumulative, 0), "area": True}],
        "format": "number",
        "note": [
            "A one-month variance swap sold at the VIX squared pays the seller the VIX squared minus the realised variance. The VIX is close to, but not the same as, the price of such a swap; there are no trading costs, margin or interest here.",
            f"The payoff was negative in {facts['losing months']} of {len(months)} months. The five worst months together cost {-worst.sum():,.0f} variance points.",
        ],
        "source": SOURCE_SP,
    }

    # forecasting: next month's realised volatility on the VIX and on the past month
    fits = {}
    for name, columns in {"vix": ["vix"], "past": ["past"], "both": ["vix", "past"]}.items():
        fit = sm.OLS(months["realised"], sm.add_constant(months[columns])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
        fits[name] = {"params": fit.params.round(3).to_dict(), "t": fit.tvalues.round(2).to_dict(), "r2": round(fit.rsquared, 3)}
    facts["fits"] = fits
    facts["mean abs error vix"] = (months["vix"] - months["realised"]).abs().mean()
    facts["mean abs error past"] = (months["past"] - months["realised"]).abs().mean()
    months["fifth"] = pd.qcut(months["vix"], 5, labels=False)
    fifths = months.groupby("fifth").agg(
        low=("vix", "min"), high=("vix", "max"), vix=("vix", "mean"), realised=("realised", "mean"),
        above=("payoff", lambda p: (p > 0).mean()), payoff=("payoff", "mean"), months=("vix", "size"),
    )
    facts["vix fifths"] = fifths.round(3).to_dict("index")
    labels = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
    ranges = ", ".join(f"{n.lower()} {r.low:.1f} to {r.high:.1f}" for n, r in zip(labels, fifths.itertuples()))
    out["vrp-fifths"] = {
        "type": "bar",
        "title": "VIX and the S&P 500 volatility that followed, by level of the VIX",
        "subtitle": "Average VIX at the start of the month and average realised volatility of the S&P 500 in the month, months sorted into fifths by the VIX, January 1990 to December 2025, in percent",
        "x": labels,
        "xname": "Fifth of months by VIX at the start",
        "series": [
            {"name": "VIX", "data": values(fifths["vix"], 2)},
            {"name": "Realised volatility", "data": values(fifths["realised"], 2)},
        ],
        "format": "number",
        "note": [
            f"VIX in each fifth: {ranges}. Each fifth holds {fifths['months'].min()} to {fifths['months'].max()} months.",
            f"A regression of the month's realised volatility on the VIX gives a slope of {fits['vix']['params']['vix']:.2f} and an R² of {fits['vix']['r2']:.0%}; on the past month's realised volatility, {fits['past']['params']['past']:.2f} and {fits['past']['r2']:.0%}. Monthly, {len(months)} months.",
        ],
        "source": SOURCE_SP,
    }

    # Bollerslev, Tauchen and Zhou: VIX squared minus the past month's realised variance, and the next three months
    price = sp500.resample("ME").last()
    month_sum = squared.resample("ME").sum() * 1e4  # the past month's variance, monthly, in percent squared
    frame = pd.DataFrame({"premium": month_vix**2 / 12 - month_sum})
    frame["ahead"] = (np.log(price).shift(-3) - np.log(price)) * 400  # annualised log return over the next three months, %
    frame = frame.loc["1990-01":"2025-09"].dropna()
    regressions = {}
    for name, (a, b) in {"1990 to 2025": ("1990", "2025"), "1990 to 2007": ("1990", "2007"), "2008 to 2025": ("2008", "2025")}.items():
        part = frame.loc[a:b]
        fit = sm.OLS(part["ahead"], sm.add_constant(part["premium"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
        regressions[name] = (round(fit.params["premium"], 3), round(fit.tvalues["premium"], 2), round(fit.rsquared, 3), len(part))
    after = frame.loc["2008":]
    for name, part in {
        "2008 to 2025 without March 2020": after.drop(pd.Timestamp("2020-03-31")),
        "2008 to 2025 without March 2020 and April 2025": after.drop(pd.to_datetime(["2020-03-31", "2025-04-30"])),
        "2008 to 2025 without 2008 and 2020": after[~after.index.year.isin([2008, 2020])],
    }.items():
        fit = sm.OLS(part["ahead"], sm.add_constant(part["premium"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
        regressions[name] = (round(fit.params["premium"], 3), round(fit.tvalues["premium"], 2), round(fit.rsquared, 3), len(part))
    facts["return regressions"] = regressions
    facts["lowest premium"] = (round(frame["premium"].min()), frame["premium"].idxmin().strftime("%Y-%m"))
    facts["negative premium months"] = int((frame["premium"] < 0).sum())
    by_period = {}
    for name, (a, b) in {"1990 to 2007": ("1990", "2007"), "2008 to 2025": ("2008", "2025")}.items():
        part = frame.loc[a:b].copy()
        part["fifth"] = pd.qcut(part["premium"], 5, labels=False)
        by_period[name] = part.groupby("fifth")["ahead"].mean()
        facts[f"premium fifths {name}"] = part.groupby("fifth")["premium"].agg(["min", "max"]).round(1).to_dict("index")
    facts["returns by premium fifth"] = {k: v.round(1).to_dict() for k, v in by_period.items()}
    out["vrp-returns"] = {
        "type": "bar",
        "title": "S&P 500 return over the next three months, by variance premium",
        "subtitle": "Average annualised log price return of the S&P 500 over the three months after each month-end, months sorted into fifths by the VIX squared minus the past month's realised variance, within each period, in percent",
        "x": labels,
        "xname": "Fifth of months by variance premium",
        "series": [
            {"name": "1990 to 2007", "data": values(by_period["1990 to 2007"] / 100)},
            {"name": "2008 to 2025", "data": values(by_period["2008 to 2025"] / 100)},
        ],
        "format": "percent",
        "note": [
            "The premium follows Bollerslev, Tauchen and Zhou: the VIX squared, scaled to a month, minus the sum of the past month's squared daily log returns. They used intraday data for the realised part; this uses daily closes.",
            f"Regressions of the three-month return on the premium, with standard errors corrected for the overlap: t-statistic {regressions['1990 to 2007'][1]:.1f} and R² {regressions['1990 to 2007'][2]:.1%} from 1990 to 2007, {regressions['2008 to 2025'][1]:.1f} and {regressions['2008 to 2025'][2]:.1%} from 2008 to 2025. From 2008 the t-statistic is {regressions['2008 to 2025 without March 2020'][1]:.1f} without March 2020, {regressions['2008 to 2025 without March 2020 and April 2025'][1]:.1f} without March 2020 and April 2025, and {regressions['2008 to 2025 without 2008 and 2020'][1]:.1f} without the years 2008 and 2020.",
            "The windows overlap by two months and the S&P 500 is a price index without dividends; the last window starts at the end of September 2025.",
        ],
        "source": SOURCE_SP,
    }

    # another market: the same gap for four other implied volatility indices, June 2008 to November 2025
    rows = {}
    for name, (implied_ticker, price_ticker) in MARKETS.items():
        part = forward_volatility(close(price_ticker), close(implied_ticker), "2008-06-03")
        rows[name] = {
            "implied": part["implied"].mean(),
            "realised": part["realised"].mean(),
            "above": (part["implied"] > part["realised"]).mean(),
            "days": len(part),
        }
    facts["markets"] = {k: {a: round(b, 3) for a, b in v.items()} for k, v in rows.items()}
    out["vrp-markets"] = {
        "type": "bar",
        "title": "Implied against realised volatility in five markets",
        "subtitle": "Average implied volatility index and average annualised volatility over the next 21 trading days, June 2008 to December 2025, in percent",
        "x": list(rows),
        "series": [
            {"name": "Implied volatility", "data": values([r["implied"] for r in rows.values()], 2)},
            {"name": "Realised volatility", "data": values([r["realised"] for r in rows.values()], 2)},
        ],
        "format": "number",
        "note": [
            "Implied volatility indices: VIX (S&P 500), VXN (Nasdaq-100), VXD (Dow Jones Industrial Average), GVZ (options on the SPDR Gold Shares fund) and OVX (options on the United States Oil Fund). Realised volatility is measured on the same underlying. June 2008 is the first month all five indices exist.",
            "Share of days with implied volatility above the realised volatility that followed: "
            + ", ".join(f"{k} {v['above']:.0%}" for k, v in rows.items())
            + ".",
        ],
        "source": SOURCE_MARKETS,
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)
