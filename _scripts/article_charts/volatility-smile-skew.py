"""The charts of /articles/volatility-smile-skew.

Writes assets/data/article-charts/volatility-smile-skew.json and nothing else. The Cboe SKEW index, the VIX
and the S&P 500 come from Yahoo Finance through the Finance Toolkit (FMP key from the environment, never written):

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volatility-smile-skew.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "volatility-smile-skew"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SKEW = "Cboe, SKEW Index (daily close) via Yahoo Finance, data to 31 December 2025"
SOURCE_ALL = (
    "Cboe, SKEW Index and VIX Index, and S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance, "
    "data to 31 December 2025"
)
SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (month-end closes) and Cboe, SKEW Index via Yahoo Finance, data to 31 December 2025"


def close(ticker: str) -> pd.Series:
    toolkit = Toolkit(
        [ticker], api_key=KEY, start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None
    )
    series = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    series.index = series.index.to_timestamp()
    return series.loc[:"2025-12-31"]


def implied_probability(skew: pd.Series, k: float) -> pd.Series:
    """Cboe's reading of SKEW: a normal distribution with the risk-neutral skewness S added (Gram-Charlier),
    S = (100 - SKEW) / 10, gives the chance of a 30-day log return k standard deviations below the mean."""
    s = (100 - skew) / 10
    return stats.norm.cdf(-k) - s / 6 * (k**2 - 1) * stats.norm.pdf(k)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    skew, vix, sp500 = close("^SKEW"), close("^VIX"), close("^GSPC")
    skew = skew.loc["1990-01-01":]

    # 1. The SKEW index, monthly average, against the 100 of a normal distribution (Black-Scholes)
    monthly = skew.resample("ME").mean()
    facts["skew mean"] = skew.mean()
    facts["skew min"] = (skew.min(), str(skew.idxmin().date()))
    facts["skew max"] = (skew.max(), str(skew.idxmax().date()))
    facts["days"] = len(skew)
    facts["skew 1990-2007"] = skew.loc[:"2007"].mean()
    facts["skew 2008-2025"] = skew.loc["2008":].mean()
    facts["skew 1990-1999"] = skew.loc[:"1999"].mean()
    facts["skew 2020-2025"] = skew.loc["2020":].mean()
    facts["skew yearly"] = skew.groupby(skew.index.year).mean().round(1).to_dict()
    out["vsm-skew"] = {
        "type": "line",
        "title": "Cboe SKEW index",
        "subtitle": "Monthly average of the daily close, January 1990 to December 2025; 100 is a normal distribution of 30-day S&P 500 returns, the Black-Scholes case",
        "x": [d.strftime("%Y-%m") for d in monthly.index],
        "series": [
            {"name": "SKEW index", "data": values(monthly, 1)},
            {"name": "Normal distribution (Black-Scholes)", "data": [100] * len(monthly), "reference": True},
        ],
        "format": "number",
        "note": [
            "SKEW is 100 minus 10 times the risk-neutral skewness of the S&P 500's 30-day log return, read by Cboe from the prices of out-of-the-money S&P 500 options. The more negative the skewness, the higher SKEW.",
            f"The daily close ran from {skew.min():.1f} on 19 March 1991 to {skew.max():.1f} on {skew.idxmax().day} {skew.idxmax():%B %Y} and averaged {skew.mean():.1f}.",
        ],
        "source": SOURCE_SKEW,
    }

    # 2. How often a 30-day fall of two or three standard deviations was priced, and how often it came
    frame = pd.DataFrame({"skew": skew, "vix": vix}).dropna()
    frame = frame.loc[:"2025-12-01"]  # the last 30-day window ends on 31 December 2025
    dates = sp500.index
    ahead = []
    for day in frame.index:
        j = dates.searchsorted(day + pd.Timedelta(days=30))
        ahead.append(np.log(sp500.iloc[j] / sp500.loc[day]))
    frame["return"] = ahead
    frame["sd vix"] = frame["vix"] / 100 * np.sqrt(30 / 365)
    daily = np.log(sp500).diff()
    frame["sd realised"] = (daily.rolling(21).std() * np.sqrt(21)).reindex(frame.index)
    mean = frame["return"].mean()
    frame["z vix"] = (frame["return"] - mean) / frame["sd vix"]
    frame["z realised"] = (frame["return"] - mean) / frame["sd realised"]
    for k in (2, 3):
        frame[f"implied {k}"] = implied_probability(frame["skew"], k)

    def summary(part: pd.DataFrame) -> dict:
        return {
            "normal 2": stats.norm.cdf(-2),
            "normal 3": stats.norm.cdf(-3),
            "implied 2": part["implied 2"].mean(),
            "implied 3": part["implied 3"].mean(),
            "vix 2": (part["z vix"] < -2).mean(),
            "vix 3": (part["z vix"] < -3).mean(),
            "realised 2": (part["z realised"] < -2).mean(),
            "realised 3": (part["z realised"] < -3).mean(),
            "vix up 2": (part["z vix"] > 2).mean(),
            "days": len(part),
        }

    full = summary(frame)
    facts["full"] = full
    facts["mean 30-day log return"] = mean
    facts["mean vix"] = frame["vix"].mean()
    falls = frame[frame["z vix"] < -2]
    facts["two-sigma days"] = len(falls)
    facts["two-sigma months"] = falls.index.to_period("M").nunique()
    facts["months"] = frame.index.to_period("M").nunique()
    facts["two-sigma years"] = sorted(set(falls.index.year))
    out["vsm-odds"] = {
        "type": "bar",
        "title": "Chance of a 30-day S&P 500 fall of two and three standard deviations",
        "subtitle": "Share of trading days followed by a 30-day log return that many standard deviations below the mean: a normal distribution, the average priced in by SKEW, and how often it happened, with the standard deviation implied by the VIX, January 1990 to December 2025",
        "x": ["Two standard deviations", "Three standard deviations"],
        "series": [
            {"name": "Normal distribution (Black-Scholes)", "data": values([full["normal 2"], full["normal 3"]])},
            {"name": "Priced in options (SKEW)", "data": values([full["implied 2"], full["implied 3"]])},
            {"name": "Happened", "data": values([full["vix 2"], full["vix 3"]])},
        ],
        "format": "percent",
        "note": [
            "The priced-in chance is Cboe's own translation of SKEW: a normal distribution with the risk-neutral skewness added in a Gram-Charlier expansion, the method behind Table 2 of Cboe's SKEW white paper. It is averaged over all days.",
            f"A day counts when the S&P 500's log return over the next 30 calendar days fell short of its 1990 to 2025 average ({mean:.1%}) by more than two or three times the VIX scaled to 30 days. The last window starts on 1 December 2025.",
            f"The {len(falls)} days with a two-sigma fall are in {falls.index.to_period('M').nunique()} of the {frame.index.to_period('M').nunique()} months, so they count far fewer separate episodes.",
        ],
        "source": SOURCE_ALL,
    }

    # 3. Skewness priced in against the skewness of monthly returns, five-year periods
    month_end = np.log(sp500.resample("ME").last()).diff().loc["1990-01":"2025-12"]
    blocks, implied_skewness, realised_skewness = [], [], []
    for start in range(1990, 2025, 5):
        end = 2025 if start == 2020 else start + 4  # the last period takes in 2025 and has six years
        blocks.append(f"{start} to {end}")
        implied_skewness.append(((100 - skew.loc[str(start):str(end)]) / 10).mean())
        realised_skewness.append(stats.skew(month_end.loc[str(start):str(end)]))
    facts["implied skewness"] = ((100 - skew) / 10).mean()
    facts["realised skewness"] = stats.skew(month_end)
    facts["blocks"] = dict(zip(blocks, zip(np.round(implied_skewness, 2), np.round(realised_skewness, 2))))
    facts["realised skewness 1990-2007"] = stats.skew(month_end.loc[:"2007"])
    facts["realised skewness 2008-2025"] = stats.skew(month_end.loc["2008":])
    out["vsm-skewness"] = {
        "type": "bar",
        "title": "Skewness of the S&P 500's monthly return, priced in and realised",
        "subtitle": "Risk-neutral skewness of the 30-day log return read from SKEW (average of daily values) and the skewness of monthly log returns, S&P 500, periods of five years (the last one six), January 1990 to December 2025; 0 is a symmetric distribution",
        "x": blocks,
        "series": [
            {"name": "Priced in options", "data": values(implied_skewness, 2)},
            {"name": "Realised", "data": values(realised_skewness, 2)},
        ],
        "format": "decimal",
        "note": [
            "The priced-in skewness is (100 - SKEW) / 10, Cboe's definition turned around. The realised skewness uses the 60 month-end to month-end log returns of each period (72 in 2020 to 2025), so one month such as October 2008 moves it a lot.",
            "With simple instead of log returns, the realised skewness over the whole period is about -0.55 instead of -0.73.",
        ],
        "source": SOURCE_SP,
    }

    # 4. Days sorted by SKEW into fifths: how often a two- and three-sigma fall followed
    frame["fifth"] = pd.qcut(frame["skew"], 5, labels=False)
    fifths = frame.groupby("fifth").agg(
        low=("skew", "min"),
        high=("skew", "max"),
        two=("z vix", lambda z: (z < -2).mean()),
        three=("z vix", lambda z: (z < -3).mean()),
        vix=("vix", "mean"),
        ret=("return", "mean"),
        implied=("implied 2", "mean"),
    )
    facts["fifths"] = fifths.round(4).to_dict("index")
    labels = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
    ranges = ", ".join(f"{name.lower()} {r.low:.1f} to {r.high:.1f}" for name, r in zip(labels, fifths.itertuples()))
    out["vsm-fifths"] = {
        "type": "bar",
        "title": "30-day S&P 500 falls after low and high SKEW",
        "subtitle": "Share of trading days followed by a 30-day log return more than two and three standard deviations (from the VIX) below the mean, days sorted into fifths by the SKEW close, January 1990 to December 2025",
        "x": labels,
        "xname": "Fifth of days by SKEW on the day",
        "series": [
            {"name": "Two standard deviations", "data": values(fifths["two"])},
            {"name": "Three standard deviations", "data": values(fifths["three"])},
        ],
        "format": "percent",
        "note": [
            f"SKEW in each fifth: {ranges}.",
            f"Each fifth holds about {len(frame) // 5:,} trading days. The VIX averaged {fifths['vix'].iloc[0]:.1f} in the lowest fifth and {fifths['vix'].iloc[-1]:.1f} in the highest, so a two-sigma fall was a smaller move in percent when SKEW was high.",
        ],
        "source": SOURCE_ALL,
    }

    # 5. The same count with another yardstick and in two halves
    periods = {"1990 to 2025": frame, "1990 to 2007": frame.loc[:"2007"], "2008 to 2025": frame.loc["2008":]}
    split = {name: summary(part) for name, part in periods.items()}
    facts["split"] = split
    out["vsm-periods"] = {
        "type": "bar",
        "title": "Chance of a 30-day S&P 500 fall of two standard deviations, by yardstick and period",
        "subtitle": "Share of trading days followed by a 30-day log return more than two standard deviations below the mean: priced in by SKEW, and how often it happened with the standard deviation from the VIX and from the past 21 trading days, January 1990 to December 2025",
        "x": list(periods),
        "series": [
            {"name": "Priced in options (SKEW)", "data": values([s["implied 2"] for s in split.values()])},
            {"name": "Happened, VIX yardstick", "data": values([s["vix 2"] for s in split.values()])},
            {"name": "Happened, past-month yardstick", "data": values([s["realised 2"] for s in split.values()])},
        ],
        "format": "percent",
        "note": [
            "The past-month yardstick is the standard deviation of the S&P 500's daily log returns over the 21 trading days before each day, scaled to 21 days. It is lower than the VIX on most days, so the same fall counts as more standard deviations.",
        ],
        "source": SOURCE_ALL,
    }
    by_fifth = frame[frame["z vix"] < -2].groupby("fifth")
    facts["months with a fall, by fifth"] = by_fifth.apply(lambda f: f.index.to_period("M").nunique()).to_dict()
    facts["share of days VIX above the next 30 days' volatility"] = (
        frame["vix"] / 100 > (daily.rolling(21).std().shift(-21) * np.sqrt(252)).reindex(frame.index)
    ).mean()
    facts["two-sigma months by year"] = (
        pd.Series(falls.index.to_period("M").unique()).dt.year.value_counts().sort_index().to_dict()
    )
    facts["two-sigma days by year"] = falls.index.year.value_counts().sort_index().to_dict()
    by_year = frame.groupby(frame.index.year)
    yearly = pd.DataFrame({"priced": by_year["implied 2"].mean(), "vix": by_year["z vix"].apply(lambda z: (z < -2).mean())})
    facts["lowest yearly priced odds"] = yearly["priced"].min()
    facts["years with more falls than priced"] = yearly[yearly["vix"] > yearly["priced"]].round(4).to_dict("index")
    by_block = frame.groupby(((frame.index.year - 1990) // 5).where(frame.index.year < 2025, 6))
    facts["by five-year period"] = {
        int(b): [round(float(x), 4) for x in (g["implied 2"].mean(), (g["z vix"] < -2).mean(), (g["z realised"] < -2).mean())]
        for b, g in by_block
    }
    facts["rises of two sigma, days"] = int((frame["z vix"] > 2).sum())
    corr = frame[["skew", "vix"]].corr().iloc[0, 1]
    facts["corr skew vix"] = corr
    facts["worst windows"] = (
        frame.sort_values("return").groupby(frame.sort_values("return").index.to_period("M")).head(1).head(8)[["return", "skew", "vix"]]
        .assign(pct=lambda x: [float((frame["skew"] < v).mean()) for v in x["skew"]]).round(3).to_string()
    )
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)
