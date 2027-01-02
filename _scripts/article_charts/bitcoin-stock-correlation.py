"""The charts of /articles/bitcoin-stock-correlation.

Writes assets/data/article-charts/bitcoin-stock-correlation.json and nothing else. Prices come through the
Finance Toolkit: bitcoin in US dollars, the Nasdaq Composite and the S&P 500 from FinancialModelingPrep and
COMEX gold futures from Yahoo Finance, which the Toolkit falls back to. Each ticker is fetched on its own and
bitcoin is then read on the stock market's trading days, so a weekend's move of bitcoin counts in the Monday
return, the way the Toolkit's own correlation matrix pairs a coin with a stock. The period correlations are
the Toolkit's (toolkit.performance.get_correlation_matrix). A key is read from the environment when it is there.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bitcoin-stock-correlation.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bitcoin-stock-correlation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

START, END = "2010-12-01", "2025-12-31"
TICKERS = ["BTC-USD", "^IXIC", "^GSPC", "GC=F"]
SOURCE = "Bitcoin in US dollars, Nasdaq Composite and S&P Dow Jones Indices, S&P 500 (daily closes) via FinancialModelingPrep, data to 31 December 2025"
SOURCE_NDQ = "Bitcoin in US dollars and Nasdaq Composite (daily closes) via FinancialModelingPrep, data to 31 December 2025"
SOURCE_GOLD = "Bitcoin in US dollars and Nasdaq Composite via FinancialModelingPrep; COMEX gold futures via Yahoo Finance (daily closes), data to 31 December 2025"
BEFORE, AFTER = ("2014", "2019"), ("2020", "2025")
WEIGHTS = [i / 100 for i in range(0, 11)]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def close(ticker: str) -> pd.Series:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date=START, end_date=END, benchmark_ticker=None)
    series = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    series.index = series.index.to_timestamp()
    return series


def matrix(start: str, end: str) -> pd.DataFrame:
    """The Toolkit's correlation matrix of daily returns, which pairs bitcoin with the stock market's days."""
    toolkit = Toolkit(["BTC-USD", "^IXIC", "^GSPC"], api_key=API_KEY, start_date=start, end_date=end, benchmark_ticker=None)
    return toolkit.performance.get_correlation_matrix(period="daily")


def portfolio_change(vol_n: float, vol_b: float, rho: float, w: float) -> float:
    """Volatility of a mix with w in bitcoin and the rest in the Nasdaq, against the Nasdaq alone."""
    var = (1 - w) ** 2 * vol_n**2 + w**2 * vol_b**2 + 2 * w * (1 - w) * rho * vol_n * vol_b
    return float(np.sqrt(var) / vol_n - 1)


def charts() -> dict:
    out = {}
    closes = {t: close(t) for t in TICKERS}
    days = closes["^IXIC"].loc["2010-12-31":END].index
    prices = pd.DataFrame({t: c.reindex(days, method="ffill") for t, c in closes.items()})
    returns = prices.pct_change().loc["2011":"2025"].dropna()
    r = returns.rename(columns={"BTC-USD": "btc", "^IXIC": "ndq", "^GSPC": "spx", "GC=F": "gold"})
    before, after = r.loc[BEFORE[0]:BEFORE[1]], r.loc[AFTER[0]:AFTER[1]]

    # the Toolkit's matrices for the two halves and for the IMF's windows
    toolkit_before = matrix("2013-12-31", "2019-12-31")
    toolkit_after = matrix("2019-12-31", "2025-12-31")
    toolkit_imf_before = matrix("2016-12-30", "2019-12-31")
    toolkit_imf_after = matrix("2019-12-31", "2021-12-31")
    toolkit_fresh = matrix("2021-12-31", "2025-12-31")

    # 1. correlation within each calendar year
    years = [str(y) for y in range(2014, 2026)]
    yearly = pd.DataFrame({y: {"ndq": r.loc[y].btc.corr(r.loc[y].ndq), "spx": r.loc[y].btc.corr(r.loc[y].spx),
                               "gold": r.loc[y].btc.corr(r.loc[y].gold)} for y in years}).T
    imf = {p: r.loc[a:z].btc.corr(r.loc[a:z].spx) for p, (a, z) in {"2017-19": ("2017", "2019"), "2020-21": ("2020", "2021"), "2022-25": ("2022", "2025")}.items()}
    out["bsc-years"] = {
        "type": "bar", "title": "Correlation of bitcoin with the Nasdaq and the S&P 500", "x": years,
        "series": [{"name": "Nasdaq Composite", "data": values(yearly["ndq"], 3)},
                   {"name": "S&P 500", "data": values(yearly["spx"], 3)}],
        "format": "ratio",
        "subtitle": "Correlation of daily returns within each calendar year, 2014 to 2025",
        "note": [
            f"Correlation of the daily returns of bitcoin in US dollars with those of each index, on the stock market's trading days: a weekend's move of bitcoin counts in the Monday return. Over 2014 to 2019 it was {toolkit_before.loc['BTC-USD', '^IXIC']:.2f} with the Nasdaq and {toolkit_before.loc['BTC-USD', '^GSPC']:.2f} with the S&P 500, over 2020 to 2025 {toolkit_after.loc['BTC-USD', '^IXIC']:.2f} and {toolkit_after.loc['BTC-USD', '^GSPC']:.2f}.",
            f"The IMF's windows: with the S&P 500 {toolkit_imf_before.loc['BTC-USD', '^GSPC']:.2f} over 2017 to 2019 and {toolkit_imf_after.loc['BTC-USD', '^GSPC']:.2f} over 2020 to 2021, against 0.01 and 0.36 in the IMF's post of January 2022. After that post, over 2022 to 2025, {toolkit_fresh.loc['BTC-USD', '^GSPC']:.2f} with the S&P 500 and {toolkit_fresh.loc['BTC-USD', '^IXIC']:.2f} with the Nasdaq.",
            f"Bitcoin's correlation with gold stayed low in both halves: {before.btc.corr(before.gold):.2f} over 2014 to 2019 and {after.btc.corr(after.gold):.2f} over 2020 to 2025.",
        ],
        "source": SOURCE,
    }

    # 2. one-year rolling correlation with the Nasdaq, read at the end of each week
    rolling = r.btc.rolling(252).corr(r.ndq).loc["2014":]
    weekly = rolling.groupby(rolling.index.to_period("W-FRI")).tail(1).dropna()
    no_day = r.drop(pd.Timestamp("2020-03-12"))
    rolling_no_day = no_day.btc.rolling(252).corr(no_day.ndq)
    after_no_spring = after.drop(after.loc["2020-02":"2020-04"].index)
    after_no_day = after.drop(pd.Timestamp("2020-03-12"))
    low_2024 = rolling.loc["2023":"2024"]
    out["bsc-rolling"] = {
        "type": "line", "title": "Rolling correlation of bitcoin with the Nasdaq",
        "x": [d.strftime("%Y-%m-%d") for d in weekly.index],
        "series": [{"name": "Nasdaq Composite", "data": values(weekly, 3)}],
        "format": "ratio",
        "subtitle": "Correlation of daily returns over the previous 252 trading days, end of each week, 2014 to 2025",
        "markers": [{"x": "2020-03-13", "label": "Pandemic crash"}, {"x": "2024-01-12", "label": "Bitcoin ETFs"}],
        "note": [
            f"On 12 March 2020 bitcoin fell {abs(r.loc['2020-03-12', 'btc']):.0%} and the Nasdaq {abs(r.loc['2020-03-12', 'ndq']):.0%}. That one day lifted the one-year figure from {rolling.loc[:'2020-03-11'].iloc[-1]:.2f} to {rolling.loc[:'2020-03-12'].iloc[-1]:.2f}; without it the figure was {rolling_no_day.loc[:'2020-06-30'].iloc[-1]:.2f} at the end of June 2020 (against {rolling.loc[:'2020-06-30'].iloc[-1]:.2f}) and {rolling_no_day.loc[:'2020-12-31'].iloc[-1]:.2f} at the end of 2020.",
            f"Over 2020 to 2025 the correlation was {after.btc.corr(after.ndq):.2f}, {after_no_day.btc.corr(after_no_day.ndq):.2f} without 12 March 2020 and {after_no_spring.btc.corr(after_no_spring.ndq):.2f} without February to April 2020. It was {r.loc['2022':'2023'].btc.corr(r.loc['2022':'2023'].ndq):.2f} over 2022 to 2023 and {r.loc['2024':'2025'].btc.corr(r.loc['2024':'2025'].ndq):.2f} over 2024 to 2025, the two years after the first spot bitcoin funds began trading in the US on 11 January 2024. The one-year figure was lowest at {low_2024.min():.2f} in {low_2024.idxmin():%B %Y}.",
            f"The one-year figure had also passed 0.2 in 2012, when bitcoin traded thinly. Before 2014 it is left out of the chart. A block bootstrap of 21-day blocks puts the 2014 to 2019 correlation between {BOOT['before'][0]:.2f} and {BOOT['before'][1]:.2f} and the 2020 to 2025 one between {BOOT['after'][0]:.2f} and {BOOT['after'][1]:.2f} (95% ranges), so the rise is too large to be chance.",
        ],
        "source": SOURCE_NDQ,
    }

    # 3. bitcoin on the days the Nasdaq fell by more than 2%
    def falls(d):
        f = d[d.ndq < -0.02]
        return {"n": len(f), "avg": float(f.btc.mean()), "share": float((f.btc < 0).mean()), "all_share": float((d.btc < 0).mean()),
                "ndq": float(f.ndq.mean()), "beta": float(d.btc.cov(d.ndq) / d.ndq.var())}
    fb, fa = falls(before), falls(after)
    out["bsc-falls"] = {
        "type": "tabs", "title": "Bitcoin on the days the Nasdaq fell by more than 2%",
        "tabs": [
            {"label": "Average move", "type": "bar", "x": ["2014 to 2019", "2020 to 2025"],
             "series": [{"name": "Bitcoin", "data": values([fb["avg"], fa["avg"]])},
                        {"name": "Nasdaq Composite", "data": values([fb["ndq"], fa["ndq"]])}],
             "format": "percent",
             "subtitle": "Average daily return on the days the Nasdaq fell by more than 2%, %"},
            {"label": "Share of days bitcoin fell", "type": "bar", "x": ["2014 to 2019", "2020 to 2025"],
             "series": [{"name": "Days the Nasdaq fell by more than 2%", "data": values([fb["share"], fa["share"]])},
                        {"name": "All trading days", "data": values([fb["all_share"], fa["all_share"]])}],
             "format": "percent",
             "subtitle": "Share of days on which bitcoin fell, %"},
        ],
        "note": [
            f"The Nasdaq fell by more than 2% on {fb['n']} trading days from 2014 to 2019 and on {fa['n']} from 2020 to 2025, by {abs(fb['ndq']):.1%} and {abs(fa['ndq']):.1%} on average. Bitcoin's move on those days is its change from the previous trading day's close, weekends included.",
            f"Bitcoin's beta to the Nasdaq, its average move for each 1% move of the index, was {fb['beta']:.2f} over 2014 to 2019 and {fa['beta']:.2f} over 2020 to 2025.",
        ],
        "source": SOURCE_NDQ,
    }

    # 4. where it misleads: the horizon, and a year of high correlation with opposite results
    horizons = {}
    for name, rule in {"Daily": None, "Weekly": "W-FRI", "Monthly": "ME"}.items():
        row = {}
        for label, (a, z) in {"before": BEFORE, "after": AFTER}.items():
            p = prices.loc[str(int(a) - 1) + "-12-24":z]
            p = p if rule is None else p.resample(rule).last()
            rr = p.pct_change().loc[a:z].dropna()
            row[label] = float(rr["BTC-USD"].corr(rr["^IXIC"]))
        horizons[name] = row
    y25 = prices.loc["2024-12-31":"2025-12-31", ["BTC-USD", "^IXIC"]]
    y25 = y25 / y25.iloc[0] * 100
    ret25 = y25.iloc[-1] / 100 - 1
    out["bsc-misleads"] = {
        "type": "tabs", "title": "Bitcoin and the Nasdaq: horizon and outcome",
        "tabs": [
            {"label": "By horizon", "type": "bar", "x": list(horizons),
             "series": [{"name": "2014 to 2019", "data": values([horizons[h]["before"] for h in horizons], 3)},
                        {"name": "2020 to 2025", "data": values([horizons[h]["after"] for h in horizons], 3)}],
             "format": "ratio",
             "subtitle": "Correlation of bitcoin's returns with the Nasdaq's, on daily, weekly and monthly returns"},
            {"label": "2025", "type": "line", "x": [d.strftime("%Y-%m-%d") for d in y25.index],
             "series": [{"name": "Bitcoin", "data": values(y25["BTC-USD"], 2)},
                        {"name": "Nasdaq Composite", "data": values(y25["^IXIC"], 2)}],
             "format": "number",
             "subtitle": "Daily close, 31 December 2024 = 100, 2025"},
        ],
        "note": [
            f"Weekly returns run from Friday to Friday and monthly returns from one month end to the next, both measured on the stock market's trading days. The 2014 to 2019 correlation was {horizons['Daily']['before']:.2f}, {horizons['Weekly']['before']:.2f} and {horizons['Monthly']['before']:.2f} on daily, weekly and monthly returns; the 2020 to 2025 one {horizons['Daily']['after']:.2f}, {horizons['Weekly']['after']:.2f} and {horizons['Monthly']['after']:.2f}. Six years hold 72 months, so the monthly figures are the least precise.",
            f"In 2025 the daily correlation was {yearly.loc['2025', 'ndq']:.2f}, while bitcoin ended the year {abs(ret25['BTC-USD']):.0%} lower and the Nasdaq {ret25['^IXIC']:.0%} higher. Index prices without dividends.",
        ],
        "source": SOURCE_NDQ,
    }

    # 5. what a small holding did to the volatility of a Nasdaq portfolio
    stats = {}
    for label, d in {"before": before, "after": after}.items():
        stats[label] = (float(d.ndq.std() * np.sqrt(252)), float(d.btc.std() * np.sqrt(252)), float(d.btc.corr(d.ndq)))
    vn, vb, rho = stats["after"]
    lines = {
        "2014 to 2019": [portfolio_change(*stats["before"], w) for w in WEIGHTS],
        "2020 to 2025": [portfolio_change(*stats["after"], w) for w in WEIGHTS],
        "Old correlation": [portfolio_change(vn, vb, stats["before"][2], w) for w in WEIGHTS],
    }
    def calmest(vol_n, vol_b, c):
        return max(0.0, (vol_n**2 - c * vol_n * vol_b) / (vol_n**2 + vol_b**2 - 2 * c * vol_n * vol_b))
    out["bsc-portfolio"] = {
        "type": "line", "title": "Volatility of a Nasdaq portfolio with some bitcoin",
        "x": [f"{w:.0%}" for w in WEIGHTS],
        "xname": "Share in bitcoin",
        "series": [{"name": k, "data": values(v)} for k, v in lines.items()],
        "format": "percent",
        "subtitle": "Change in volatility against the Nasdaq alone, %, by the share in bitcoin, rebalanced daily",
        "note": [
            f"Volatility of daily returns scaled to a year with 252 days. The Nasdaq's was {stats['before'][0]:.0%} over 2014 to 2019 and {stats['after'][0]:.0%} over 2020 to 2025, bitcoin's {stats['before'][1]:.0%} and {stats['after'][1]:.0%} (measured on the stock market's trading days), and their correlation {stats['before'][2]:.2f} and {stats['after'][2]:.2f}.",
            f"The line Old correlation keeps the volatilities of 2020 to 2025 and puts in the correlation of 2014 to 2019: it separates the effect of the higher correlation from that of the changed volatilities. The mix with the lowest volatility held {calmest(*stats['before']):.0%} in bitcoin over 2014 to 2019, {calmest(*stats['after']):.0%} over 2020 to 2025 and {calmest(vn, vb, stats['before'][2]):.0%} with the old correlation.",
        ],
        "source": SOURCE_NDQ,
    }

    summary = {
        "toolkit": {"before": toolkit_before.round(3).to_dict(), "after": toolkit_after.round(3).to_dict(),
                    "imf_before": toolkit_imf_before.round(3).to_dict(), "imf_after": toolkit_imf_after.round(3).to_dict(), "fresh": toolkit_fresh.round(3).to_dict()},
        "pandas": {"before_ndq": before.btc.corr(before.ndq), "after_ndq": after.btc.corr(after.ndq), "before_spx": before.btc.corr(before.spx), "after_spx": after.btc.corr(after.spx)},
        "imf_pandas": imf, "yearly": yearly.round(3).to_dict(), "falls": {"before": fb, "after": fa}, "horizons": horizons, "ret25": ret25.to_dict(),
        "stats": stats, "lines_5pct": {k: v[5] for k, v in lines.items()}, "lines_10pct": {k: v[10] for k, v in lines.items()},
        "calmest": {"before": calmest(*stats["before"]), "after": calmest(*stats["after"]), "old": calmest(vn, vb, stats["before"][2])},
        "rolling": {"end": float(rolling.iloc[-1]), "max": float(rolling.max()), "max_date": str(rolling.idxmax()), "low_2024": float(low_2024.min()), "low_2024_date": str(low_2024.idxmin()),
                    "before_day": float(rolling.loc[:'2020-03-11'].iloc[-1]), "on_day": float(rolling.loc[:'2020-03-12'].iloc[-1])},
        "no_spring": after_no_spring.btc.corr(after_no_spring.ndq), "no_day": after_no_day.btc.corr(after_no_day.ndq),
        "variance_share_after": stats["after"][2] ** 2,
    }
    print(json.dumps(summary, indent=1, default=str))
    return out


def block_bootstrap(d: pd.DataFrame, block: int = 21, draws: int = 2000, seed: int = 0) -> tuple:
    rng = np.random.default_rng(seed)
    x, n = d.to_numpy(), len(d)
    out = []
    for _ in range(draws):
        starts = rng.integers(0, n - block, n // block + 1)
        idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
        out.append(np.corrcoef(x[idx, 0], x[idx, 1])[0, 1])
    return tuple(np.percentile(out, [2.5, 97.5]))


BOOT = {}


def main() -> None:
    closes = {t: close(t) for t in ["BTC-USD", "^IXIC"]}
    days = closes["^IXIC"].loc["2010-12-31":END].index
    r = pd.DataFrame({t: c.reindex(days, method="ffill") for t, c in closes.items()}).pct_change().dropna()
    BOOT["before"] = block_bootstrap(r.loc[BEFORE[0]:BEFORE[1]])
    BOOT["after"] = block_bootstrap(r.loc[AFTER[0]:AFTER[1]])
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
