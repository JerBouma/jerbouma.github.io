"""The charts of /articles/minimum-variance-portfolio.

Writes assets/data/article-charts/minimum-variance-portfolio.json and nothing else. Everything comes through the
Finance Toolkit:

- Kenneth French's 49 US industry portfolios, value-weighted, compounded to months
  (`toolkit.performance.get_fama_and_french_portfolios`);
- the US market return and the one-month Treasury bill rate of his factor file (`toolkit.performance.get_factor_returns`);
- the long-only minimum variance weights (`get_minimum_variance_weights`);
- the out-of-sample backtest of 18 iShares MSCI country funds and SPY (`toolkit.portfolio.get_optimization_backtest`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/minimum-variance-portfolio.py

Every month the portfolio sets its weights from the sample covariance of the 120 months before (every industry with
a full window), long only and fully invested, and holds them for the next month. Turnover is the sum of the absolute
changes from the weights the last month's returns drifted to, and trading costs 0.5% of the amount traded. The
market is Mkt-RF plus RF. Alphas are CAPM regressions of the monthly excess return on the market's, with
Newey-West standard errors (6 lags); Sharpe ratio differences use the Jobson-Korkie test with Memmel's correction.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "minimum-variance-portfolio"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "data to 31 December 2025"
FRENCH = "Kenneth French Data Library, 49 industry portfolios and US market factor"
WINDOW = 120
COST = 0.005
START = "1936-07"
COUNTRIES = ["EWA", "EWC", "EWD", "EWG", "EWH", "EWI", "EWJ", "EWK", "EWL", "EWM", "EWN", "EWO", "EWP", "EWQ", "EWS", "EWU", "EWW", "SPY"]
GROUPS = {"Telcm": "Telephone", "Util": "Utilities", "Food": "Food", "Smoke": "Tobacco", "Drugs": "Drugs"}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY")
    toolkit = Toolkit(["SPY"], api_key=key, start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
    countries = Toolkit(COUNTRIES, api_key=key, start_date="1996-03-18", end_date="2025-12-31", benchmark_ticker="EFA", risk_free_rate="13w")
    funds = {}
    for lookback in [504, 1260]:
        options = dict(methods=["minimum_variance"], lookback=lookback, rebalancing="monthly", transaction_cost=COST)
        funds[lookback] = {
            "returns": countries.portfolio.get_optimization_backtest(**options, output="returns"),
            "weights": countries.portfolio.get_optimization_backtest(**options, output="weights"),
        }
    return industries, factors, funds


def backtest(industries, maximum_weight=1.0, window=WINDOW):
    from financetoolkit.portfolio import get_minimum_variance_weights

    rows, kept, drifted = [], {}, None
    first = list(industries.index).index(pd.Period(START, "M"))
    for t in range(first, len(industries)):
        sample = industries.iloc[t - window : t]
        columns = sample.columns[sample.notna().all() & industries.iloc[t].notna()]
        covariance = sample[columns].cov()
        weights = get_minimum_variance_weights(covariance, maximum_weight=maximum_weight)
        returns = industries.iloc[t][columns]
        if drifted is None:
            turnover = 0.0
        else:
            union = weights.index.union(drifted.index)
            turnover = (weights.reindex(union, fill_value=0) - drifted.reindex(union, fill_value=0)).abs().sum()
        gross = float(weights @ returns)
        expected = float(np.sqrt(weights @ covariance @ weights) * np.sqrt(12))
        rows.append({"date": industries.index[t], "gross": gross, "net": gross - COST * turnover, "turnover": turnover, "expected": expected})
        drifted = weights * (1 + returns) / (1 + gross)
        kept[industries.index[t]] = weights
    return pd.DataFrame(rows).set_index("date"), pd.DataFrame(kept).T.fillna(0)


def cagr(x, per_year=12):
    return (1 + x).prod() ** (per_year / len(x)) - 1


def jobson_korkie(a, b):
    T = len(a)
    s1, s2, m1, m2 = a.std(), b.std(), a.mean(), b.mean()
    rho = np.corrcoef(a, b)[0, 1]
    theta = (2 * s1**2 * s2**2 - 2 * s1**2 * s2**2 * rho + 0.5 * m1**2 * s2**2 + 0.5 * m2**2 * s1**2
             - m1 * m2 / (2 * s1 * s2) * (s1**2 * s2**2 + s1**2 * s2**2 * rho**2)) / T
    z = (s2 * m1 - s1 * m2) / np.sqrt(theta)
    return z, 2 * (1 - stats.norm.cdf(abs(z)))


def summary(result, market, rf, start=None, end=None):
    part = result.loc[start:end]
    m, f = market.loc[part.index], rf.loc[part.index]
    excess, market_excess = part["net"] - f, m - f
    fit = sm.OLS(excess, sm.add_constant(market_excess)).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
    return {
        "return": cagr(part["net"]), "market return": cagr(m),
        "volatility": part["net"].std() * np.sqrt(12), "market volatility": m.std() * np.sqrt(12),
        "sharpe": excess.mean() / excess.std() * np.sqrt(12), "market sharpe": market_excess.mean() / market_excess.std() * np.sqrt(12),
        "sharpe p": jobson_korkie(excess.values, market_excess.values)[1],
        "alpha": fit.params.iloc[0] * 12, "alpha t": fit.tvalues.iloc[0], "beta": fit.params.iloc[1],
        "growth": (1 + part["net"]).prod(), "market growth": (1 + m).prod(),
    }


def main():
    industries, factors, funds = load()
    rf = factors["RF"]
    market = factors["Mkt-RF"] + rf
    result, weights = backtest(industries)
    capped, capped_weights = backtest(industries, maximum_weight=0.1)
    five_years, _ = backtest(industries, window=60)
    charts = {}

    periods = {"1936 to 2025": (None, None), "1968 to 2005": ("1968-01", "2005-12"), "2006 to 2025": ("2006-01", None)}
    table = {k: summary(result, market, rf, *v) for k, v in periods.items()}
    for k, v in table.items():
        print(k, {a: r(b, 3) for a, b in v.items()})
    print("Turnover a month:", r(result["turnover"].iloc[1:].mean(), 3), "costs a year:", r(result["turnover"].iloc[1:].mean() * COST * 12, 4))
    worst = lambda x: ((1 + x).cumprod() / (1 + x).cumprod().cummax() - 1).min()
    print("Worst fall after costs:", r(worst(result["net"]), 3), "market:", r(worst(market.loc[result.index]), 3))
    print("Five-year window: return", r(cagr(five_years["net"]), 3), "volatility", r(five_years["net"].std() * np.sqrt(12), 3), "turnover a month", r(five_years["turnover"].iloc[1:].mean(), 3))
    print("Expected volatility (average) and delivered:", r(result["expected"].mean(), 3), r(result["gross"].std() * np.sqrt(12), 3))
    full = table["1936 to 2025"]

    # 1. rolling five-year volatility
    rolling = result["net"].rolling(60).std() * np.sqrt(12)
    rolling_market = market.loc[result.index].rolling(60).std() * np.sqrt(12)
    ratio = (rolling / rolling_market).dropna()
    print("Share of five-year windows with lower volatility:", r((ratio < 1).mean(), 3), "median ratio:", r(ratio.median(), 3))
    keep = rolling.dropna().index
    charts["mvp-risk"] = {
        "type": "line", "format": "percent",
        "title": "Volatility of the minimum variance portfolio of 49 US industries and of the US market",
        "subtitle": "Volatility a year over the previous five years, after trading costs, June 1941 to December 2025",
        "source": f"{FRENCH}; {END}",
        "note": [
            "Every month the portfolio takes the weights with the lowest volatility of the 49 industries, long only and fully invested, from the covariance of the 120 months before, and holds them for one month. Trading costs 0.5% of the amount bought or sold.",
            f"Its volatility was below that of the market in {(ratio < 1).mean():.0%} of the five-year windows. Over the whole period it was {full['volatility']:.1%} a year against {full['market volatility']:.1%}.",
        ],
        "x": [str(p) for p in keep],
        "series": [
            {"name": "Minimum variance", "data": [r(v) for v in rolling.loc[keep]]},
            {"name": "US market", "data": [r(v) for v in rolling_market.loc[keep]]},
        ],
    }

    # 2. return and risk per period, and the growth of one dollar
    labels = list(periods)
    growth = (1 + result["net"]).cumprod()
    growth_market = (1 + market.loc[result.index]).cumprod()
    charts["mvp-periods"] = {
        "type": "tabs",
        "title": "Return and volatility of the minimum variance portfolio of 49 US industries and of the US market",
        "source": f"{FRENCH}; {END}",
        "note": [
            "Returns are compounded a year, after trading costs of 0.5% of the amount traded. Clarke, de Silva and Thorley's test on US shares starts in 1968 and was published in 2006, so 1968 to 2005 is the stretch up to their paper and 2006 to 2025 the years after it.",
            f"The return for each unit of risk (the Sharpe ratio) was {full['sharpe']:.2f} against {full['market sharpe']:.2f} for the market over the whole period, a difference that could simply be chance (Jobson-Korkie test with Memmel's correction, p-value {full['sharpe p']:.2f}). The CAPM alpha after costs was {full['alpha']:.1%} a year at a beta of {full['beta']:.2f}, with a t-value of {full['alpha t']:.1f} (Newey-West, six lags); from 2006 it was {table['2006 to 2025']['alpha']:.1%} with a t-value of {table['2006 to 2025']['alpha t']:.1f}.",
        ],
        "tabs": [
            {"label": "Return", "type": "bar", "format": "percent",
             "subtitle": "Return a year, after trading costs, July 1936 to December 2025 and two parts of it",
             "x": labels,
             "series": [{"name": "Minimum variance", "data": [r(table[k]["return"]) for k in labels]},
                        {"name": "US market", "data": [r(table[k]["market return"]) for k in labels]}]},
            {"label": "Volatility", "type": "bar", "format": "percent",
             "subtitle": "Volatility a year of monthly returns, after trading costs, July 1936 to December 2025 and two parts of it",
             "x": labels,
             "series": [{"name": "Minimum variance", "data": [r(table[k]["volatility"]) for k in labels]},
                        {"name": "US market", "data": [r(table[k]["market volatility"]) for k in labels]}]},
            {"label": "One dollar", "type": "line", "format": "number", "log": True,
             "subtitle": "Value of one dollar invested in July 1936, after trading costs, log scale, to December 2025",
             "x": [str(p) for p in result.index],
             "series": [{"name": "Minimum variance", "data": [r(v, 3) for v in growth]},
                        {"name": "US market", "data": [r(v, 3) for v in growth_market]}]},
        ],
    }
    print("Growth of one dollar:", r(growth.iloc[-1], 0), r(growth_market.iloc[-1], 0))

    # 3. country funds
    bars, fund_print = {}, {}
    start = max(funds[lb]["returns"].index[0] for lb in funds)
    for lb, label in [(504, "Minimum variance,\n2-year window"), (1260, "Minimum variance,\n5-year window")]:
        returns = funds[lb]["returns"].loc[start:]
        bars[label] = returns["Minimum Variance"]
        equal = returns["Equal Weight"]
        d = returns["Minimum Variance"] - equal
        fund_print[lb] = {"difference a year": r(d.mean() * 252, 4), "t": r(d.mean() / d.std() * np.sqrt(len(d)), 2)}
        mean_weights = funds[lb]["weights"]["Minimum Variance"].mean().sort_values(ascending=False)
        fund_print[lb]["largest weights"] = mean_weights.head(5).round(3).to_dict()
    bars["Equal weights"] = equal
    print("Country funds from", start, fund_print)
    names = list(bars)
    charts["mvp-countries"] = {
        "type": "bar", "format": "percent",
        "title": "Return and volatility of minimum variance and equal weights across 18 country funds",
        "subtitle": "A year, daily returns after trading costs, April 2001 to December 2025",
        "source": f"iShares MSCI country funds and SPDR S&P 500 ETF via FinancialModelingPrep; {END}",
        "note": [
            "The 18 funds are the iShares MSCI funds of Australia, Austria, Belgium, Canada, France, Germany, Hong Kong, Italy, Japan, Malaysia, Mexico, the Netherlands, Singapore, Spain, Sweden, Switzerland and the United Kingdom, which all trade from March 1996, and SPY for the United States. Returns are in US dollars.",
            "Every month the weights are set from the 504 (two years) or 1,260 (five years) trading days before; both start in April 2001 so that they cover the same days. Equal weights are reset every month. Trading costs 0.5% of the amount traded.",
            f"Neither difference in return with equal weights is large enough to rule out chance (t-values {fund_print[504]['t']:.1f} and {fund_print[1260]['t']:.1f}).",
        ],
        "x": ["Return\na year", "Volatility"],
        "series": [{"name": n.replace("\n", " "), "data": [r(cagr(bars[n], 252)), r(bars[n].std() * np.sqrt(252))]} for n in names],
    }
    for n in names:
        print(n.replace("\n", " "), r(cagr(bars[n], 252), 4), r(bars[n].std() * np.sqrt(252), 4))

    # 4. what it held
    def grouped(w):
        december = w[[p.month == 12 for p in w.index]]
        out = pd.DataFrame({label: december.get(code, 0) for code, label in GROUPS.items()})
        out["Other industries"] = 1 - out.sum(axis=1)
        return out

    held, held_capped = grouped(weights), grouped(capped_weights)
    effective = 1 / (weights**2).sum(axis=1)
    effective_capped = 1 / (capped_weights**2).sum(axis=1)
    print("Average telephone weight 1936-1983:", r(weights.loc[:"1983-12", "Telcm"].mean(), 3), "utilities 1984-2025:", r(weights.loc["1984-01":, "Util"].mean(), 3))
    print("Effective number of industries, median:", r(effective.median(), 1), "capped:", r(effective_capped.median(), 1))
    cap = {k: summary(capped, market, rf, *v) for k, v in periods.items()}
    for k, v in cap.items():
        print("capped", k, {a: r(b, 3) for a, b in v.items()})
    charts["mvp-weights"] = {
        "type": "tabs",
        "title": "Weights of the minimum variance portfolio of 49 US industries",
        "source": f"{FRENCH}; {END}",
        "note": [
            "The weights set each December from the covariance of the 120 months before. Telephone is French's Communication industry (Telcm), Drugs his Pharmaceutical Products.",
            f"The median effective number of industries (one over the sum of the squared weights) was {effective.median():.0f} without a cap and {effective_capped.median():.0f} with a cap of 10% per industry. With the cap, the return after costs from July 1936 was {cap['1936 to 2025']['return']:.1%} a year at a volatility of {cap['1936 to 2025']['volatility']:.1%}.",
        ],
        "tabs": [
            {"label": label, "type": "bar", "stack": True, "format": "percent", "max": 1,
             "subtitle": f"Share of the portfolio in each industry, every December, 1936 to 2025{suffix}",
             "x": [str(p.year) for p in frame.index],
             "series": [{"name": c, "data": [r(v, 3) for v in frame[c]]} for c in frame.columns]}
            for label, frame, suffix in [("No cap", held, ""), ("At most 10% per industry", held_capped, ", at most 10% in one industry")]
        ],
    }

    # 5. ten-year return gap with the market
    ten = lambda x: (1 + x).rolling(120).apply(np.prod, raw=True) ** (1 / 10) - 1
    gap = (ten(result["net"]) - ten(market.loc[result.index])).dropna()
    print("Ten-year gap: lowest", r(gap.min(), 3), gap.idxmin(), "highest", r(gap.max(), 3), gap.idxmax(), "last", r(gap.iloc[-1], 3),
          "share ahead", r((gap > 0).mean(), 2))
    charts["mvp-gap"] = {
        "type": "line", "format": "percent",
        "title": "Return of the minimum variance portfolio of 49 US industries minus that of the US market",
        "subtitle": "Percentage points a year over the previous ten years, after trading costs, June 1946 to December 2025",
        "source": f"{FRENCH}; {END}",
        "note": [
            f"Each point is the compounded return a year of the portfolio over the ten years to that month minus that of the market. It was ahead in {(gap > 0).mean():.0%} of the ten-year windows.",
        ],
        "markers": [{"x": "2000-02", "label": "Dot-com peak"}],
        "x": [str(p) for p in gap.index],
        "series": [{"name": "Minimum variance minus market", "area": True, "data": [r(v) for v in gap]}],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")))
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
