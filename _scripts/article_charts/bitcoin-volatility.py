"""The charts of /articles/bitcoin-volatility.

Writes assets/data/article-charts/bitcoin-volatility.json and nothing else. Prices come through the Finance
Toolkit: bitcoin from FinancialModelingPrep (its history reaches back to 2010, Yahoo Finance's only to
September 2014), the S&P 500 and Tesla from FinancialModelingPrep and gold futures from Yahoo Finance, which the Toolkit falls back to. Each ticker is
fetched on its own, so bitcoin's weekend days are not filled into the stock market's calendar. The yearly
volatility and the drawdowns are the Toolkit's own (toolkit.risk.get_volatility, get_drawdown_series). A key is
read from the environment when it is there.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bitcoin-volatility.py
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

SLUG = "bitcoin-volatility"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

START, END = "2010-12-01", "2025-12-31"
NAMES = {"BTC-USD": "Bitcoin", "^GSPC": "S&P 500", "GC=F": "Gold", "TSLA": "Tesla"}
SOURCE = "Bitcoin in US dollars and S&P Dow Jones Indices, S&P 500 via FinancialModelingPrep; COMEX gold futures via Yahoo Finance (daily closes), data to 31 December 2025"
SOURCE_TSLA = "Bitcoin in US dollars, Tesla (adjusted for splits) and S&P Dow Jones Indices, S&P 500 (daily closes) via FinancialModelingPrep, data to 31 December 2025"
SOURCE_SP = "Bitcoin in US dollars and S&P Dow Jones Indices, S&P 500 (daily closes) via FinancialModelingPrep, data to 31 December 2025"
WEIGHTS = [0.01, 0.02, 0.03, 0.05, 0.10]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def toolkit(ticker: str) -> Toolkit:
    return Toolkit([ticker], api_key=API_KEY, start_date=START, end_date=END, benchmark_ticker=None)


def risk_share(returns: pd.DataFrame, weight: float) -> float:
    """Share of the portfolio's variance that comes from bitcoin: weight x covariance with the portfolio / variance."""
    cov = returns[["^GSPC", "BTC-USD"]].cov().to_numpy()
    w = np.array([1 - weight, weight])
    return float(w[1] * (cov @ w)[1] / (w @ cov @ w))


def charts() -> dict:
    out = {}
    kits = {ticker: toolkit(ticker) for ticker in NAMES}

    # the Toolkit's yearly volatility: daily returns within each year, scaled by the days the asset trades
    yearly = pd.DataFrame({t: k.risk.get_volatility(period="yearly").squeeze() for t, k in kits.items()})
    yearly.index = yearly.index.astype(str)
    yearly = yearly.loc["2011":"2025"]
    years = list(yearly.index)

    full = {t: float(k.risk.get_volatility(period="all").squeeze()) for t, k in kits.items()}
    closes = {}
    for t, k in kits.items():
        close = k.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
        close.index = close.index.to_timestamp()
        closes[t] = close
    btc_daily = closes["BTC-USD"].pct_change().loc["2014":"2025"]
    full_2011 = {t: float(c.pct_change().loc["2011":"2025"].std() * np.sqrt(365 if t == "BTC-USD" else 252)) for t, c in closes.items()}
    full_2014 = {t: float(c.pct_change().loc["2014":"2025"].std() * np.sqrt(365 if t == "BTC-USD" else 252)) for t, c in closes.items()}

    ratio = yearly["BTC-USD"] / yearly["^GSPC"]
    out["btv-years"] = {
        "type": "line", "title": "Volatility of bitcoin, the S&P 500 and gold", "x": years,
        "series": [{"name": NAMES[t], "data": values(yearly[t])} for t in ["BTC-USD", "^GSPC", "GC=F"]],
        "format": "percent",
        "subtitle": "Volatility of the daily returns within each year, % a year, 2011 to 2025",
        "markers": [{"x": "2013", "label": "Yermack's study"}],
        "note": [
            f"Volatility is the standard deviation of the daily returns, scaled to a year: by the square root of 365 for bitcoin, which trades every day, and of 252 for the S&P 500 and gold, which trade on weekdays. Over 2014 to 2025, the years after Yermack's study, it was {full_2014['BTC-USD']:.0%} for bitcoin, {full_2014['^GSPC']:.1%} for the S&P 500 and {full_2014['GC=F']:.1%} for gold; over 2011 to 2025 {full_2011['BTC-USD']:.0%}, {full_2011['^GSPC']:.0%} and {full_2011['GC=F']:.0%}.",
            f"Bitcoin's volatility was {ratio.min():.1f} to {ratio.max():.0f} times the S&P 500's in a year: lowest in 2020, when stocks swung more than usual, and in 2025, when stocks swung more and bitcoin less; highest in 2017, the calmest year for stocks in the window.",
            "Yermack measured 133% for bitcoin from the start of 2013 to late November 2013, against 8% to 12% for the euro, yen, pound and Swiss franc and 22% for gold. The Toolkit's figure for the whole of 2013 is 144%.",
        ],
        "source": SOURCE,
    }

    # the trend: log volatility on the year
    logs = np.log(yearly["BTC-USD"].values)
    fit = sm.OLS(logs, sm.add_constant(np.arange(len(logs)))).fit()
    late = np.log(yearly["BTC-USD"].loc["2014":].values)
    fit_late = sm.OLS(late, sm.add_constant(np.arange(len(late)))).fit()
    first5, after5, last5 = yearly.loc["2011":"2015"].mean(), yearly.loc["2014":"2018"].mean(), yearly.loc["2021":"2025"].mean()
    calmer = [y for y in years if yearly.loc[y, "BTC-USD"] < yearly.loc[y, "TSLA"]]
    out["btv-tesla"] = {
        "type": "line", "title": "Volatility of bitcoin, Tesla and the S&P 500", "x": years,
        "series": [{"name": NAMES[t], "data": values(yearly[t])} for t in ["BTC-USD", "^GSPC", "TSLA"]],
        "format": "percent",
        "subtitle": "Volatility of the daily returns within each year, % a year, 2011 to 2025",
        "note": [
            f"Bitcoin's volatility averaged {after5['BTC-USD']:.0%} a year from 2014 to 2018, the first five years after Yermack's study, and {last5['BTC-USD']:.0%} from 2021 to 2025; the S&P 500's {after5['^GSPC']:.0%} and {last5['^GSPC']:.0%}, Tesla's {after5['TSLA']:.0%} and {last5['TSLA']:.0%}. From 2011 to 2015 bitcoin's had averaged {first5['BTC-USD']:.0%}.",
            f"A straight line through the logarithm of bitcoin's yearly volatility falls by {1 - np.exp(fit_late.params[1]):.1%} a year from 2014 (t-value {fit_late.tvalues[1]:.1f}) and by {1 - np.exp(fit.params[1]):.1%} a year from 2011 (t-value {fit.tvalues[1]:.1f}). With 12 or 15 yearly values, and volatility that carries over from one year to the next, the t-values overstate how sure the trend is.",
            f"Tesla stands in as one of the most volatile large US stocks; bitcoin was calmer than Tesla in {', '.join(calmer[:-1])} and {calmer[-1]}.",
        ],
        "source": SOURCE_TSLA,
    }

    # drawdowns from the running peak, the lowest point of each month to keep the chart light
    draw = {}
    for t in ["BTC-USD", "^GSPC", "GC=F"]:
        d = kits[t].risk.get_drawdown_series(period="daily").squeeze()
        d.index = d.index.to_timestamp()
        draw[t] = d.loc["2011":"2025"]
    weekly = pd.DataFrame({t: d.resample("ME").min() for t, d in draw.items()})
    worst = {t: float(d.min()) for t, d in draw.items()}
    end_fall = float(draw["BTC-USD"].iloc[-1])
    episodes = {label: float(draw["BTC-USD"].loc[a:z].min()) for label, (a, z) in
                {"2011": ("2011", "2011-12"), "2014": ("2014", "2015-12"), "2018": ("2018", "2019-03"), "2022": ("2022", "2022-12"), "2025": ("2025", "2025")}.items()}
    out["btv-falls"] = {
        "type": "line", "title": "Fall of bitcoin, the S&P 500 and gold from their previous peak",
        "x": [d.strftime("%Y-%m") for d in weekly.index],
        "series": [{"name": NAMES[t], "data": values(weekly[t])} for t in ["BTC-USD", "^GSPC", "GC=F"]],
        "format": "percent",
        "subtitle": "Lowest close of each month against the highest close before it, %, 2011 to 2025",
        "markers": [{"x": "2014-02", "label": "Mt. Gox"}, {"x": "2022-11", "label": "FTX"}],
        "note": [
            f"Bitcoin's deepest falls: {abs(episodes['2011']):.0%} in 2011, {abs(episodes['2014']):.0%} from the peak of December 2013 to January 2015, {abs(episodes['2018']):.0%} to December 2018, {abs(episodes['2022']):.0%} to November 2022 and {abs(episodes['2025']):.0%} from the record of October 2025 to the year's low in November; at the end of December 2025 it was {abs(end_fall):.0%} below that record. The S&P 500's worst was {abs(worst['^GSPC']):.0%} in March 2020, gold's {abs(worst['GC=F']):.0%} from 2011 to December 2015.",
            "Peaks are measured from December 2010, so the falls of stocks and gold are the worst of these 15 years only: the S&P 500 fell further in 2008 and gold from 1980 to 1999. Prices without dividends.",
        ],
        "source": SOURCE,
    }

    # the same returns at three horizons: log returns of bitcoin on the S&P 500's trading days, summed per week and month
    idx = closes["^GSPC"].loc["2010-12-31":END].index
    aligned = pd.DataFrame({t: np.log(closes[t].reindex(idx, method="ffill")).diff() for t in ["^GSPC", "BTC-USD"]}).loc["2011":"2025"].dropna()
    aligned_2011 = aligned
    aligned = aligned.loc["2014":]
    ratio_2011 = (aligned_2011.resample("ME").sum().std() * np.sqrt(12)) / (aligned_2011.std() * np.sqrt(252))
    ratio_2014 = (aligned.resample("ME").sum().std() * np.sqrt(12)) / (aligned.std() * np.sqrt(252))
    horizons = {"Daily": (aligned, 252), "Weekly": (aligned.resample("W-FRI").sum(), 52), "Monthly": (aligned.resample("ME").sum(), 12)}
    hv = {h: (r.std() * np.sqrt(n)) for h, (r, n) in horizons.items()}
    hv11 = {h: float((r.std() * np.sqrt(n))["BTC-USD"] / (r.std() * np.sqrt(n))["^GSPC"]) for h, (r, n) in
            {"Daily": (aligned_2011, 252), "Monthly": (aligned_2011.resample("ME").sum(), 12)}.items()}
    btc_252 = float(btc_daily.std() * np.sqrt(252))
    btc_365 = float(btc_daily.std() * np.sqrt(365))
    y2025_252, y2025_365 = float(btc_daily.loc["2025"].std() * np.sqrt(252)), float(btc_daily.loc["2025"].std() * np.sqrt(365))
    out["btv-horizon"] = {
        "type": "bar", "title": "Volatility of bitcoin and the S&P 500 by horizon", "x": list(hv),
        "series": [{"name": "Bitcoin", "data": values([hv[h]["BTC-USD"] for h in hv])},
                   {"name": "S&P 500", "data": values([hv[h]["^GSPC"] for h in hv])}],
        "format": "percent",
        "subtitle": "Standard deviation of daily, weekly and monthly log returns, scaled to a year, 2014 to 2025",
        "note": [
            f"Bitcoin here is measured from one S&P 500 trading day to the next, so a weekend counts as one day, and every horizon is scaled the same way (252 days, 52 weeks, 12 months). Bitcoin's volatility was {hv['Daily']['BTC-USD'] / hv['Daily']['^GSPC']:.1f} times the S&P 500's on daily returns and {hv['Monthly']['BTC-USD'] / hv['Monthly']['^GSPC']:.1f} times on monthly returns.",
            f"On all seven days of the week, scaling bitcoin's daily volatility by the square root of 252 instead of 365 gives {btc_252:.0%} instead of {btc_365:.0%} over 2014 to 2025, and {y2025_252:.0%} instead of {y2025_365:.0%} in 2025.",
            f"From 2014, bitcoin's monthly volatility was {ratio_2014['BTC-USD']:.2f} times its daily one and the S&P 500's {ratio_2014['^GSPC']:.2f} times: the index's daily moves partly reversed within a month, bitcoin's did not. Over 2011 to 2025 bitcoin's monthly volatility was {ratio_2011['BTC-USD']:.2f} times its daily one, mostly because in its thinly traded early years its moves ran on from day to day.",
            f"Over 2011 to 2025, bitcoin's volatility was {hv11['Daily']:.1f} times the S&P 500's on daily and {hv11['Monthly']:.1f} times on monthly returns.",
        ],
        "source": SOURCE_SP,
    }

    monthly = aligned.resample("ME").sum()
    daily_share = [risk_share(aligned, w) for w in WEIGHTS]
    monthly_share = [risk_share(monthly, w) for w in WEIGHTS]
    corr_d, corr_m = float(aligned.corr().iloc[0, 1]), float(monthly.corr().iloc[0, 1])
    vol5 = {}
    for label, (r, n) in {"daily": (aligned, 252), "monthly": (monthly, 12)}.items():
        cov = r[["^GSPC", "BTC-USD"]].cov().to_numpy() * n
        w = np.array([0.95, 0.05])
        vol5[label] = (float(np.sqrt(w @ cov @ w)), float(np.sqrt(cov[0, 0])))
    out["btv-sizing"] = {
        "type": "bar", "title": "Bitcoin's share of the risk of a portfolio with the S&P 500",
        "x": [f"{w:.0%} bitcoin" for w in WEIGHTS],
        "series": [{"name": "Daily returns", "data": values(daily_share)},
                   {"name": "Monthly returns", "data": values(monthly_share)}],
        "format": "percent",
        "subtitle": "Share of the portfolio's variance that comes from bitcoin, rest in the S&P 500, 2014 to 2025",
        "note": [
            f"Bitcoin's share of the risk is its weight times its covariance with the whole portfolio, divided by the portfolio's variance, with the weights held fixed (rebalanced every day or month). Over 2011 to 2025, with the thinly traded early years, 5% in bitcoin carried {risk_share(aligned_2011, 0.05):.0%} of the risk on daily and {risk_share(aligned_2011.resample('ME').sum(), 0.05):.0%} on monthly returns.",
            f"The correlation between bitcoin and the S&P 500 was {corr_d:.2f} on daily and {corr_m:.2f} on monthly returns from 2014 to 2025. With 5% in bitcoin the portfolio's volatility was {vol5['daily'][0]:.1%} against {vol5['daily'][1]:.1%} for the S&P 500 alone on daily returns, and {vol5['monthly'][0]:.1%} against {vol5['monthly'][1]:.1%} on monthly returns.",
        ],
        "source": SOURCE_SP,
    }

    summary = {
        "full_toolkit": full, "full_2011": full_2011, "first5": first5.round(3).to_dict(), "last5": last5.round(3).to_dict(),
        "trend": (fit.params[1], fit.tvalues[1]), "trend_2014": (fit_late.params[1], fit_late.tvalues[1]), "calmer_than_tesla": calmer,
        "worst": worst, "episodes": episodes, "horizon": {h: v.round(3).to_dict() for h, v in hv.items()},
        "btc_252_365": (btc_252, btc_365, y2025_252, y2025_365), "ratio_2014": ratio_2014.round(2).to_dict(), "ratio_2011": ratio_2011.round(2).to_dict(), "hv11": hv11, "after5": after5.round(3).to_dict(), "full_2014": full_2014, "end_fall": end_fall,
        "daily_share": daily_share, "monthly_share": monthly_share, "corr": (corr_d, corr_m), "vol5": vol5,
        "ratio": ratio.round(1).to_dict(), "yearly": yearly.round(3).to_dict(),
    }
    print(json.dumps(summary, indent=1, default=str))
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
