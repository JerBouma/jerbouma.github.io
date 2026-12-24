"""The charts of /articles/maximum-sharpe-portfolio-instability.

Writes assets/data/article-charts/maximum-sharpe-portfolio-instability.json and nothing else. Everything comes
through the Finance Toolkit:

- monthly total returns (dividends reinvested) of six Vanguard funds via Yahoo Finance (`Toolkit.get_historical_data`);
- the one-month Treasury bill rate of Kenneth French's factor file (`toolkit.performance.get_factor_returns`);
- Kenneth French's six US portfolios formed on size and book-to-market (`get_fama_and_french_portfolios`);
- the long-only maximum Sharpe and minimum variance weights (`get_maximum_sharpe_weights`,
  `get_minimum_variance_weights`) and the bootstrap draws of Michaud's resampling (`get_resampled_efficient_weights`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/maximum-sharpe-portfolio-instability.py

Expected returns are the average monthly excess returns over the Treasury bill rate times 12, the covariance the
sample covariance times 12. All portfolios are long only and fully invested. "Share moved" between two portfolios
is half the sum of the absolute differences in weight: the part of the money that changes hands.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "maximum-sharpe-portfolio-instability"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "data to 31 December 2025"
FUNDS = {
    "VFINX": "US large caps",
    "NAESX": "US small caps",
    "VWIGX": "International shares",
    "VUSTX": "Long Treasuries",
    "VWESX": "Long corporate bonds",
    "VWEHX": "High yield bonds",
}
SHORT = {
    "VFINX": "Large caps",
    "NAESX": "Small caps",
    "VWIGX": "International",
    "VUSTX": "Treasuries",
    "VWESX": "Corporates",
    "VWEHX": "High yield",
}
SOURCE = "Vanguard fund prices with dividends via Yahoo Finance, Treasury bill rate from the Kenneth French Data Library; " + END
FRENCH_NAMES = {
    "SMALL LoBM": "Small growth",
    "ME1 BM2": "Small neutral",
    "SMALL HiBM": "Small value",
    "BIG LoBM": "Large growth",
    "ME2 BM2": "Large neutral",
    "BIG HiBM": "Large value",
}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY")
    funds = Toolkit(list(FUNDS), api_key=key, start_date="1986-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    returns = funds.get_historical_data(period="monthly")["Return"][list(FUNDS)].loc["1986-06":"2025-12"]
    french = Toolkit(["SPY"], api_key=key, start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    rf = french.performance.get_factor_returns(["RF"], period="monthly")["RF"].loc[:"2025-12"]
    size_value = french.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly").loc[:"2025-12"]
    excess = returns.sub(rf.loc[returns.index].values, axis=0).dropna()
    sv_excess = size_value.sub(rf.loc[size_value.index].values, axis=0).dropna()
    return excess, sv_excess


def moved(a, b):
    return float((a - b).abs().sum() / 2)


def sharpe(w, mu, cov):
    return float((w @ mu) / np.sqrt(w @ cov @ w))


def shift_test(excess, names, step=0.01):
    from financetoolkit.portfolio import get_maximum_sharpe_weights

    mu, cov = excess.mean() * 12, excess.cov() * 12
    base = get_maximum_sharpe_weights(mu, cov)
    out = {"base": base, "mu": mu, "cov": cov, "shifts": {}}
    for sign in (1, -1):
        for asset in excess.columns:
            m = mu.copy()
            m[asset] += sign * step
            w = get_maximum_sharpe_weights(m, cov)
            out["shifts"][(sign, asset)] = {"weights": w, "moved": moved(w, base), "sharpe": sharpe(w, mu, cov)}
    out["sharpe"] = sharpe(base, mu, cov)
    out["se"] = excess.std() * np.sqrt(12) / np.sqrt(len(excess) / 12)
    return out


def shift_chart(test, names, title, subtitle, source, note, legend=None):
    legend = legend or names
    tabs = []
    for sign, label in ((1, "One point higher"), (-1, "One point lower")):
        rows = ["As estimated"] + [f"{names[a]} {'+' if sign > 0 else '-'}1 point" for a in names]
        weights = [test["base"]] + [test["shifts"][(sign, a)]["weights"] for a in names]
        tabs.append({
            "label": label, "type": "hbar", "stack": True, "format": "percent", "x": rows,
            "series": [{"name": legend[a], "data": [r(w[a], 3) for w in weights]} for a in names],
        })
    return {"type": "tabs", "title": title, "subtitle": subtitle, "source": source, "note": note, "tabs": tabs}


def main():
    from financetoolkit.portfolio import (
        get_maximum_sharpe_weights,
        get_minimum_variance_weights,
        get_resampled_efficient_weights,
    )

    excess, sv_excess = load()
    charts = {}

    # 1. One point on one expected return
    test = shift_test(excess, FUNDS)
    base, mu, cov = test["base"], test["mu"], test["cov"]
    up_corp = test["shifts"][(1, "VWESX")]
    print("Estimated weights:", base.round(3).to_dict(), "Sharpe", round(test["sharpe"], 3))
    print("Standard error of each expected return:", test["se"].round(4).to_dict())
    for (sign, asset), s in test["shifts"].items():
        print(f"{sign:+d} point {asset}: moved {s['moved']:.3f}, Sharpe on the estimates {s['sharpe']:.3f}, loss {1 - s['sharpe'] / test['sharpe']:.3%}")
    charts["msi-shift"] = shift_chart(
        test, FUNDS,
        "Weights of the maximum Sharpe portfolio of six Vanguard funds, as estimated and with one expected return moved by one percentage point",
        "Long only, estimated on monthly returns from June 1986 to December 2025",
        SOURCE,
        [
            "Expected returns are the average monthly returns above the one-month Treasury bill rate from June 1986 to December 2025, times 12; the covariance is the sample covariance of the same months. Each row moves the expected return of one fund by one percentage point a year and keeps everything else as estimated.",
            f"After almost 40 years of data the standard error of the expected returns was {test['se'].min():.1%} to {test['se'].max():.1%} a year, so a one point change is smaller than the uncertainty in every one of them. One point more for long corporate bonds moved {up_corp['moved']:.0%} of the portfolio.",
        ],
        legend=SHORT,
    )

    # 2. The bootstrap: other histories that could have been drawn
    draws = get_resampled_efficient_weights(excess, mu, cov, periods_per_year=12, objective="maximum_sharpe", resamples=500, resampling="bootstrap", seed=0)
    draw_moved = draws.apply(lambda w: moved(w, base), axis=1)
    draw_sharpe = draws.apply(lambda w: sharpe(w, mu, cov), axis=1)
    eq = pd.Series(1 / len(FUNDS), index=list(FUNDS))
    mv = get_minimum_variance_weights(cov)
    print("Bootstrap: median moved", round(draw_moved.median(), 3), "share > 1/3", round((draw_moved > 1 / 3).mean(), 3),
          "median Sharpe", round(draw_sharpe.median(), 3), "share within 10%", round((draw_sharpe >= 0.9 * test["sharpe"]).mean(), 3),
          "share above equal weights", round((draw_sharpe > sharpe(eq, mu, cov)).mean(), 3))
    print("Equal weights Sharpe", round(sharpe(eq, mu, cov), 3), "minimum variance", round(sharpe(mv, mu, cov), 3), mv.round(3).to_dict())
    print("Range of weights in the draws (5th, 95th percentile):", draws.quantile([0.05, 0.95]).round(2).to_dict())
    print("Resampled (average) weights:", draws.mean().round(3).to_dict(), "moved", round(moved(draws.mean(), base), 3))
    points = [{"name": "As estimated", "x": 0.0, "y": r(test["sharpe"], 3)}]
    points += [{"name": f"Draw {i + 1}", "x": r(draw_moved.iloc[i], 3), "y": r(draw_sharpe.iloc[i], 3), "label": False} for i in range(len(draws))]
    points.append({"name": "Equal weights", "x": r(moved(eq, base), 3), "y": r(sharpe(eq, mu, cov), 3)})
    charts["msi-flat"] = {
        "type": "scatter", "labels": False, "highlight": [0, len(points) - 1], "points": points,
        "title": "Maximum Sharpe portfolios of 500 resampled histories of six Vanguard funds",
        "subtitle": "Share of the portfolio different from the estimate, and Sharpe ratio on the estimates of June 1986 to December 2025",
        "xname": "Share of the portfolio moved", "yname": "Sharpe ratio on the estimates", "xformat": "percent", "yformat": "ratio",
        "source": SOURCE,
        "note": [
            "Each draw takes 475 months with replacement from the funds' monthly returns, estimates the expected returns and covariance from them and finds the long-only maximum Sharpe portfolio. Michaud simulates his histories from a normal distribution; drawing actual months instead (the bootstrap) keeps their fat tails. The Sharpe ratio of every draw's portfolio is then measured with the estimates of the real history, so the estimate itself has the highest one.",
            "The share moved is half the sum of the absolute differences in weight with the estimated portfolio: the part of the money that would change hands. The two orange points are the estimated portfolio and equal weights.",
        ],
    }

    # 3. Errors in means against errors in volatilities, each of one standard error
    vol = np.sqrt(np.diag(cov))
    se_vol = vol / np.sqrt(2 * len(excess))
    by_mean, by_vol = [], []
    for i, asset in enumerate(FUNDS):
        m_moves, v_moves = [], []
        for sign in (1, -1):
            m = mu.copy()
            m[asset] += sign * test["se"][asset]
            m_moves.append(moved(get_maximum_sharpe_weights(m, cov), base))
            c = cov.copy()
            k = (vol[i] + sign * se_vol[i]) / vol[i]
            c.loc[asset, :] *= k
            c.loc[:, asset] *= k
            v_moves.append(moved(get_maximum_sharpe_weights(mu, c), base))
        by_mean.append(np.mean(m_moves))
        by_vol.append(np.mean(v_moves))
    print("One standard error in the expected return, share moved:", dict(zip(FUNDS, np.round(by_mean, 3))), "average", round(np.mean(by_mean), 3))
    print("One standard error in the volatility, share moved:", dict(zip(FUNDS, np.round(by_vol, 3))), "average", round(np.mean(by_vol), 3))
    charts["msi-errors"] = {
        "type": "bar", "format": "percent",
        "title": "Share of the maximum Sharpe portfolio of six Vanguard funds moved by a typical estimation error in one fund's input",
        "subtitle": "Error of one standard error, average of up and down, estimates of June 1986 to December 2025",
        "x": list(FUNDS.values()),
        "series": [
            {"name": "Expected return", "data": [r(v, 3) for v in by_mean]},
            {"name": "Volatility", "data": [r(v, 3) for v in by_vol]},
        ],
        "source": SOURCE,
        "note": [
            f"One standard error is how far the estimate could easily be off by chance: for an expected return the volatility over the square root of the number of years ({test['se'].min():.1%} to {test['se'].max():.1%} a year here), for a volatility about the volatility over the square root of twice the number of months ({se_vol.min():.1%} to {se_vol.max():.1%}). The correlations stay as estimated.",
            "Each bar is the average share of the portfolio that moved when that one input was one standard error higher and when it was one standard error lower.",
        ],
    }

    # 4. Five-year windows, every December
    rows_ms, rows_mv = {}, {}
    for t in range(60, len(excess) + 1):
        date = excess.index[t - 1]
        if date.month != 12:
            continue
        sample = excess.iloc[t - 60 : t]
        rows_ms[date.year] = get_maximum_sharpe_weights(sample.mean() * 12, sample.cov() * 12)
        rows_mv[date.year] = get_minimum_variance_weights(sample.cov() * 12)
    ms_w, mv_w = pd.DataFrame(rows_ms).T, pd.DataFrame(rows_mv).T
    ms_moved = (ms_w.diff().abs().sum(axis=1) / 2).iloc[1:]
    mv_moved = (mv_w.diff().abs().sum(axis=1) / 2).iloc[1:]
    top = ms_w.idxmax(axis=1)
    print("Five-year windows: maximum Sharpe moved a year", round(ms_moved.mean(), 3), "minimum variance", round(mv_moved.mean(), 3),
          "largest holding changed", int((top != top.shift()).iloc[1:].sum()), "of", len(top) - 1,
          "average largest weight", round(ms_w.max(axis=1).mean(), 3))
    print("Years with one fund above 90%:", ms_w.index[ms_w.max(axis=1) > 0.9].tolist())
    print(ms_w.round(2).to_string())
    years = [str(y) for y in ms_w.index]
    charts["msi-rolling"] = {
        "type": "tabs",
        "title": "Weights of the maximum Sharpe and minimum variance portfolios of six Vanguard funds, set each December",
        "source": SOURCE,
        "note": [
            "Each December the weights come from the 60 months up to and including that month, long only and fully invested.",
            f"From one December to the next the maximum Sharpe portfolio moved {ms_moved.mean():.0%} of its money on average and the minimum variance portfolio {mv_moved.mean():.0%}, measured as half the sum of the absolute changes in the weights it was set to.",
        ],
        "tabs": [
            {"label": label, "type": "bar", "stack": True, "format": "percent", "max": 1,
             "subtitle": f"{label} weights from the five years before, December 1991 to December 2025",
             "x": years, "series": [{"name": SHORT[a], "data": [r(v, 3) for v in w[a]]} for a in FUNDS]}
            for label, w in (("Maximum Sharpe", ms_w), ("Minimum variance", mv_w))
        ],
    }

    # Window length and a weight cap
    for window, cap in ((120, 1.0), (240, 1.0), (60, 0.4)):
        rows = {}
        for t in range(window, len(excess) + 1):
            date = excess.index[t - 1]
            if date.month == 12:
                sample = excess.iloc[t - window : t]
                rows[date.year] = get_maximum_sharpe_weights(sample.mean() * 12, sample.cov() * 12, maximum_weight=cap)
        w = pd.DataFrame(rows).T
        print(f"Window {window} months, cap {cap:.0%}: moved a year", round((w.diff().abs().sum(axis=1) / 2).iloc[1:].mean(), 3), "from", w.index[0])
    halves = {}
    for a, b in (("1986-06", "2005-12"), ("2006-01", "2025-12")):
        s = excess.loc[a:b]
        halves[a] = get_maximum_sharpe_weights(s.mean() * 12, s.cov() * 12)
        print("Half", a, b, halves[a].round(2).to_dict(), "moved from the full estimate", round(moved(halves[a], base), 3))
    print("Autocorrelation of monthly returns:", excess.apply(lambda s: s.autocorr()).round(2).to_dict())

    # 5. A century of size and value portfolios
    sv = shift_test(sv_excess, FRENCH_NAMES)
    print("Size and value weights:", sv["base"].round(3).to_dict(), "Sharpe", round(sv["sharpe"], 3), "se", sv["se"].round(4).to_dict())
    for (sign, asset), s in sv["shifts"].items():
        print(f"{sign:+d} point {asset}: moved {s['moved']:.3f}, loss {1 - s['sharpe'] / sv['sharpe']:.3%}")
    charts["msi-century"] = shift_chart(
        sv, FRENCH_NAMES,
        "Weights of the maximum Sharpe portfolio of six US size and value portfolios, as estimated and with one expected return moved by one percentage point",
        "Long only, estimated on monthly returns from July 1926 to December 2025",
        "Kenneth French Data Library, six portfolios formed on size and book-to-market; " + END,
        [
            "Kenneth French's six value-weighted portfolios split US shares into small and large at the NYSE median market value and into growth, neutral and value at the 30th and 70th percentiles of book-to-market. Expected returns are the average monthly returns above the Treasury bill rate times 12.",
            f"With almost a century of data the standard error of the expected returns was still {sv['se'].min():.1%} to {sv['se'].max():.1%} a year.",
        ],
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
