"""The charts of /articles/1-n-portfolio-vs-mean-variance.

Writes assets/data/article-charts/1-n-portfolio-vs-mean-variance.json and nothing else. Everything comes through
the Finance Toolkit:

- Kenneth French's six US portfolios formed on size and book-to-market and on size and prior return, and his 49
  industry portfolios, value-weighted, compounded to months (`toolkit.performance.get_fama_and_french_portfolios`);
- the one-month Treasury bill rate of his factor file (`toolkit.performance.get_factor_returns`);
- the out-of-sample backtest of nine Select Sector SPDR ETFs (`toolkit.portfolio.get_optimization_backtest`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/1-n-portfolio-vs-mean-variance.py

Every month each strategy sets its weights from the 120 months before it (the estimation window) and holds them
for the next month, so no weight is set with a return it is then measured on. Mean-variance is the tangency
portfolio of the sample means and covariance of the excess returns, w = inverse(S) mu, with short sales allowed,
scaled to the estimated volatility of equal weights in the same window, the rest in (or borrowed at) the Treasury
bill rate. Maximum Sharpe and minimum
variance are long only and fully invested. Turnover is the sum of the absolute changes from the weights the last
month's returns drifted to, and trading costs 0.5% of the amount traded. The Sharpe ratio is the average monthly
excess return over its standard deviation, times the square root of 12. The test of a difference in Sharpe ratios
is that of Jobson and Korkie (1981) with the correction of Memmel (2003).
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "1-n-portfolio-vs-mean-variance"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "data to 31 December 2025"
FRENCH = "Kenneth French Data Library"
WINDOW = 120
COST = 0.005
STRATEGIES = ["Equal weights", "Mean-variance", "Maximum Sharpe", "Minimum variance"]
LONG_ONLY = ["Equal weights", "Maximum Sharpe", "Minimum variance"]
# bar labels of at most 12 characters a line, so they stay level
LABELS = {"Equal weights": "Equal\nweights", "Mean-variance": "Mean-\nvariance", "Maximum Sharpe": "Maximum\nSharpe", "Minimum variance": "Minimum\nvariance"}
SHORT = {"size_value": "Size and\nvalue", "size_momentum": "Size and\nmomentum", "industries": "49\nindustries", "sectors": "Sector\nETFs"}
SECTORS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"]
SETS = {
    "size_value": "Six size and value portfolios",
    "size_momentum": "Six size and momentum portfolios",
    "industries": "49 industries",
    "sectors": "Nine sector ETFs",
}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def months(frame):
    frame.index = pd.PeriodIndex(frame.index.astype(str), freq="M")
    return frame.loc[:"2025-12"]


def load():
    from financetoolkit import Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY")
    toolkit = Toolkit(["SPY"], api_key=key, start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    rf = months(toolkit.performance.get_factor_returns(["RF"], period="monthly"))["RF"]
    data = {
        "size_value": months(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")),
        "size_momentum": months(toolkit.performance.get_fama_and_french_portfolios("size_momentum_6", period="monthly")),
        # every one of the 49 industries has returns from July 1969
        "industries": months(toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")).loc["1969-07":],
    }
    sectors = Toolkit(SECTORS, api_key=key, start_date="1999-01-04", end_date="2025-12-31", benchmark_ticker="SPY", risk_free_rate="13w")
    options = dict(methods=["minimum_variance", "maximum_sharpe"], lookback=504, rebalancing="monthly", transaction_cost=COST)
    etf_summary = sectors.portfolio.get_optimization_backtest(**options)
    etf_shorts = sectors.portfolio.get_optimization_backtest(methods=["maximum_sharpe"], lookback=504, transaction_cost=COST, minimum_weight=-1.0, maximum_weight=2.0)
    etf_returns = sectors.portfolio.get_optimization_backtest(**options, output="returns")
    return rf, data, etf_summary, etf_shorts, etf_returns


def long_only(objective, n):
    result = minimize(objective, np.ones(n) / n, bounds=[(0, 1)] * n, method="SLSQP",
                      constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}], options={"ftol": 1e-12, "maxiter": 1000})
    weights = np.clip(result.x, 0, None)
    return weights / weights.sum(), result.success


def set_weights(mu, sigma):
    n = len(mu)
    # scaled so that the solver's tolerance is far below the size of the objective
    mu_s, sigma_s = mu * 1e2, sigma * 1e4
    tangency = np.linalg.solve(sigma, mu)
    max_sharpe, ok1 = long_only(lambda w: -(w @ mu_s) / np.sqrt(w @ sigma_s @ w), n)
    min_var, ok2 = long_only(lambda w: w @ sigma_s @ w, n)
    equal = np.ones(n) / n
    weights = {
        "Equal weights": equal,
        # the tangency portfolio held at the estimated risk of equal weights
        "Mean-variance": tangency * np.sqrt(equal @ sigma @ equal) / np.sqrt(tangency @ sigma @ tangency),
        "Maximum Sharpe": max_sharpe,
        "Minimum variance": min_var,
    }
    return weights, ok1 and ok2, tangency.sum() < 0


def backtest(returns, rf, window=WINDOW):
    returns = returns.dropna()
    excess = returns.sub(rf, axis=0).loc[returns.index]
    dates, n = excess.index, returns.shape[1]
    gross = {k: [] for k in STRATEGIES}
    turnover = {k: [] for k in STRATEGIES}
    promised = {k: [] for k in STRATEGIES}
    drifted = {k: None for k in STRATEGIES}
    kept = []
    failures = negative = 0
    for t in range(window, len(dates)):
        sample = excess.iloc[t - window : t]
        mu, sigma = sample.mean().values, sample.cov().values
        weights, ok, short_sum = set_weights(mu, sigma)
        failures += not ok
        negative += short_sum
        x, total, f = excess.iloc[t].values, returns.iloc[t].values, rf.loc[dates[t]]
        for k, w in weights.items():
            gross[k].append(w @ x)
            promised[k].append((w @ mu) / np.sqrt(w @ sigma @ w) * np.sqrt(12))
            turnover[k].append(0.0 if drifted[k] is None else np.abs(w - drifted[k]).sum())
            # the weights after this month's returns, of a portfolio worth 1 + rf + w'x
            drifted[k] = w * (1 + total) / (1 + f + w @ x)
        kept.append(weights["Maximum Sharpe"])
    index = dates[window:]
    gross = pd.DataFrame(gross, index=index)
    turnover = pd.DataFrame(turnover, index=index)
    net = gross - COST * turnover
    return {
        "gross": gross, "net": net, "turnover": turnover, "promised": pd.DataFrame(promised, index=index),
        "weights": pd.DataFrame(kept, index=index, columns=returns.columns), "rf": rf.loc[index],
        "failures": failures, "negative": negative,
    }


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)


def jobson_korkie(a, b):
    """Jobson and Korkie (1981) with the correction of Memmel (2003): the z-value and p-value of SR(a) - SR(b)."""
    T = len(a)
    s1, s2, m1, m2 = a.std(), b.std(), a.mean(), b.mean()
    rho = np.corrcoef(a, b)[0, 1]
    theta = (2 * s1**2 * s2**2 - 2 * s1**2 * s2**2 * rho + 0.5 * m1**2 * s2**2 + 0.5 * m2**2 * s1**2
             - m1 * m2 / (2 * s1 * s2) * (s1**2 * s2**2 + s1**2 * s2**2 * rho**2)) / T
    z = (s2 * m1 - s1 * m2) / np.sqrt(theta)
    return z, 2 * (1 - stats.norm.cdf(abs(z)))


def growth(result, strategy):
    return (1 + result["rf"] + result["net"][strategy]).cumprod()


def main():
    rf, data, etf_summary, etf_shorts, etf_returns = load()
    results = {name: backtest(returns, rf) for name, returns in data.items()}
    charts = {}

    for name, res in results.items():
        print(f"== {name}: {res['gross'].index[0]} to {res['gross'].index[-1]}, solver failures {res['failures']}, "
              f"months with a negative tangency sum {res['negative']}")
        table = pd.DataFrame({
            "promised": res["promised"].mean(), "gross": res["gross"].apply(sharpe), "net": res["net"].apply(sharpe),
            "turnover": res["turnover"].iloc[1:].mean(), "costs a year": res["turnover"].iloc[1:].mean() * COST * 12,
        })
        print(table.round(3))
        for k in STRATEGIES[1:]:
            print("   gross against equal weights:", k, [r(v, 3) for v in jobson_korkie(res["gross"][k].values, res["gross"]["Equal weights"].values)])
            print("   net against equal weights:", k, [r(v, 3) for v in jobson_korkie(res["net"][k].values, res["net"]["Equal weights"].values)])
        for start, end in [(None, "2008-12"), ("2009-01", None)]:
            part = res["net"].loc[start:end]
            print("  ", start or part.index[0], end or part.index[-1], part.apply(sharpe).round(3).to_dict(),
                  {k: r(jobson_korkie(part[k].values, part["Equal weights"].values)[1], 3) for k in ["Maximum Sharpe", "Minimum variance"]})
        print("   growth of one dollar after costs:", {k: r(growth(res, k).iloc[-1], 1) for k in LONG_ONLY})
        print("   worst month of mean-variance:", r(res["gross"]["Mean-variance"].min(), 3), "best:", r(res["gross"]["Mean-variance"].max(), 3))

    # the best fixed mix with hindsight: the long-only maximum Sharpe of the whole period
    sv = data["size_value"].loc["1936-07":]
    sv_excess = sv.sub(rf, axis=0)
    hindsight, _ = long_only(lambda w: -(w @ sv_excess.mean().values) / np.sqrt(w @ sv_excess.cov().values @ w), sv.shape[1])
    tangency_all = np.linalg.solve(sv_excess.cov().values, sv_excess.mean().values)
    print("Hindsight tangency with short sales, Sharpe:", r(sharpe(sv_excess @ tangency_all), 3))
    print("Hindsight weights:", dict(zip(sv.columns, np.round(hindsight, 3))), "Sharpe:", r(sharpe(sv_excess @ hindsight), 3))

    print("Window sensitivity, six size and value portfolios, net Sharpe:")
    windows = {}
    for months_back in [60, 120, 240]:
        res = results["size_value"] if months_back == WINDOW else backtest(data["size_value"], rf, months_back)
        windows[months_back] = res["net"].apply(sharpe)
        print("  ", months_back, res["net"].index[0], windows[months_back].round(3).to_dict())

    etf_net = {
        "Equal weights": etf_summary.loc["Equal Weight", "Sharpe Ratio"],
        "Maximum Sharpe": etf_summary.loc["Maximum Sharpe", "Sharpe Ratio"],
        "Minimum variance": etf_summary.loc["Minimum Variance", "Sharpe Ratio"],
    }
    print("Sector ETFs:", etf_returns.index[0], etf_returns.index[-1])
    print(etf_summary.round(4).to_string())
    print(etf_shorts.round(4).to_string())

    # 1. promised against delivered
    pv = {name: jobson_korkie(results[name]["gross"]["Mean-variance"].values, results[name]["gross"]["Equal weights"].values)[1] for name in ["size_value", "industries"]}
    print("Gross p-values, mean-variance against equal weights:", {k: r(v, 4) for k, v in pv.items()})
    tabs = []
    for name, label, period in [("size_value", "Six size and value portfolios", "July 1936 to December 2025"),
                                ("industries", "49 industries", "July 1979 to December 2025")]:
        res = results[name]
        tabs.append({
            "label": label, "type": "bar", "format": "ratio",
            "subtitle": f"Sharpe ratio a year, before trading costs, {period}",
            "x": [LABELS[k] for k in STRATEGIES],
            "series": [
                {"name": "Promised", "data": [r(res["promised"][k].mean(), 3) for k in STRATEGIES]},
                {"name": "Delivered", "data": [r(sharpe(res["gross"][k]), 3) for k in STRATEGIES]},
            ],
        })
    charts["onn-promise"] = {
        "type": "tabs",
        "title": "Sharpe ratio promised in the estimation window and delivered in the month after it",
        "source": f"{FRENCH}, 6 portfolios formed on size and book-to-market; 49 industry portfolios; {END}",
        "note": [
            "Every month each strategy sets its weights from the 120 months before it. Promised is the Sharpe ratio those weights had in those 120 months, averaged over all months; delivered is the Sharpe ratio of the returns in the months after, when the weights were held.",
            "Mean-variance is the textbook tangency portfolio with short sales allowed, held at the estimated volatility of equal weights. Maximum Sharpe and minimum variance are long only.",
            f"Before costs, neither difference between mean-variance and equal weights is large enough to rule out chance: the p-values are {pv['size_value']:.2f} in the six size and value portfolios and {pv['industries']:.2f} in the 49 industries (Jobson-Korkie test with Memmel's correction). The average of the estimation windows is not the Sharpe ratio of the whole period, so equal weights, which estimates nothing, can show a small gap either way.",
        ],
        "tabs": tabs,
    }

    # 2. growth of one dollar after costs, long-only strategies
    tabs = []
    for name, label, period in [("size_value", "Six size and value portfolios", "July 1936 to December 2025"),
                                ("industries", "49 industries", "July 1979 to December 2025")]:
        res = results[name]
        tabs.append({
            "label": label, "type": "line", "format": "number", "log": True,
            "subtitle": f"Value of one dollar, after trading costs of 0.5%, log scale, {period}",
            "x": [str(p) for p in res["net"].index],
            "series": [{"name": k, "data": [r(v, 3) for v in growth(res, k)]} for k in LONG_ONLY],
        })
    charts["onn-growth"] = {
        "type": "tabs",
        "title": "Value of one dollar with equal weights and with two long-only optimisers",
        "source": f"{FRENCH}, 6 portfolios formed on size and book-to-market; 49 industry portfolios; {END}",
        "note": [
            "Each month the weights are set from the 120 months before and held for one month. Trading costs 0.5% of the amount bought or sold, taken from the return of the month.",
            "None of the differences in Sharpe ratio with equal weights over the whole period is large enough to rule out chance.",
        ],
        "tabs": tabs,
    }

    # 3. before and after trading costs
    tabs = []
    for name, label, period in [("size_value", "Six size and value portfolios", "July 1936 to December 2025"),
                                ("industries", "49 industries", "July 1979 to December 2025")]:
        res = results[name]
        tabs.append({
            "label": label, "type": "bar", "format": "ratio",
            "subtitle": f"Sharpe ratio a year, before and after trading costs of 0.5%, {period}",
            "x": [LABELS[k] for k in STRATEGIES],
            "series": [
                {"name": "Before costs", "data": [r(sharpe(res["gross"][k]), 3) for k in STRATEGIES]},
                {"name": "After costs", "data": [r(sharpe(res["net"][k]), 3) for k in STRATEGIES]},
            ],
        })
    sv_turn = results["size_value"]["turnover"].iloc[1:].mean()
    charts["onn-costs"] = {
        "type": "tabs",
        "title": "Sharpe ratio of equal weights and three optimisers before and after trading costs",
        "source": f"{FRENCH}, 6 portfolios formed on size and book-to-market; 49 industry portfolios; {END}",
        "note": [
            f"Turnover is the share of the portfolio bought and sold each month to move from the weights the returns drifted to back to the new ones. In the six size and value portfolios it averaged {sv_turn['Equal weights']:.1%} a month for equal weights, {sv_turn['Minimum variance']:.1%} for minimum variance, {sv_turn['Maximum Sharpe']:.0%} for maximum Sharpe and {sv_turn['Mean-variance']:.0%} for mean-variance.",
            "Every trade costs 0.5% of the amount bought or sold, taken from the return of the month.",
        ],
        "tabs": tabs,
    }
    w = results["size_value"]["weights"]
    print("Turnover a month:", {k: r(sv_turn[k], 3) for k in STRATEGIES})
    print("Maximum Sharpe, average weights in the six size and value portfolios:", w.mean().round(3).to_dict())

    # 4. Sharpe after costs across the four sets, and before and after 2009
    full = {name: results[name]["net"].apply(sharpe) for name in ["size_value", "size_momentum", "industries"]}
    mv_net = {name: full[name]["Mean-variance"] for name in full}
    full["sectors"] = pd.Series(etf_net)
    split_x, split = [], {k: [] for k in LONG_ONLY}
    for name in ["size_value", "size_momentum", "industries"]:
        for start, end, label in [(None, "2008-12", "to 2008"), ("2009-01", None, "from 2009")]:
            part = results[name]["net"].loc[start:end]
            split_x.append(f"{SHORT[name]}\n{label}")
            for k in LONG_ONLY:
                split[k].append(r(sharpe(part[k]), 3))
    charts["onn-sets"] = {
        "type": "tabs",
        "title": "Sharpe ratio of equal weights and two long-only optimisers after trading costs",
        "source": f"{FRENCH}, 6 portfolios on size and book-to-market, 6 on size and prior return, 49 industries; Select Sector SPDR ETFs via FinancialModelingPrep; {END}",
        "note": [
            "The French portfolios from July 1936 (size and value), November 1936 (size and momentum) and July 1979 (49 industries), each with weights set every month from the 120 months before. The sector ETFs are the nine Select Sector SPDR funds that trade from December 1998, with weights set every month from the 504 trading days (two years) before, from January 2001.",
            "Of the two long-only optimisers, over the whole period only one differs from equal weights by more than chance: maximum Sharpe in the size and momentum portfolios (Jobson-Korkie test with Memmel's correction, p-value below 0.001). From 2009 minimum variance in the size and value portfolios is one too (p-value 0.007). The Sharpe ratios of the sector ETFs use the 13-week Treasury bill rate.",
            f"Mean-variance with short sales is left out because the ETF backtest has no portfolio held at the risk of equal weights. After costs its Sharpe ratio was {mv_net['size_value']:.2f} in the six size and value portfolios, {mv_net['size_momentum']:.2f} in the size and momentum portfolios and {mv_net['industries']:.2f} in the 49 industries; a maximum Sharpe portfolio of the ETFs with weights between -100% and 200% had {etf_shorts.loc['Maximum Sharpe', 'Sharpe Ratio']:.2f}.",
        ],
        "tabs": [
            {"label": "Four sets", "type": "bar", "format": "ratio",
             "subtitle": "Sharpe ratio a year, after trading costs of 0.5%, to December 2025",
             "x": [SHORT[k] for k in ["size_value", "size_momentum", "industries", "sectors"]],
             "series": [{"name": k, "data": [r(full[s][k], 3) for s in ["size_value", "size_momentum", "industries", "sectors"]]} for k in LONG_ONLY]},
            {"label": "Before and after 2009", "type": "bar", "format": "ratio",
             "subtitle": "Sharpe ratio a year, after trading costs of 0.5%, to December 2008 and from January 2009",
             "x": split_x,
             "series": [{"name": k, "data": split[k]} for k in LONG_ONLY]},
        ],
    }

    # 5. size and momentum: where one portfolio really earned more
    res = results["size_momentum"]
    wm = res["weights"]
    winners = wm[["SMALL HiPRIOR", "BIG HiPRIOR"]].sum(axis=1)
    print("Size and momentum: average weight in the two winner portfolios:", r(winners.mean(), 3))
    excess_m = data["size_momentum"].sub(rf, axis=0).loc[res["net"].index]
    later = data["size_momentum"].loc["2009-01":]
    print("From 2009, average yearly return of each size-momentum portfolio:", (later.mean() * 12).round(3).to_dict())
    print("Weight in winners to 2008 and from 2009:", r(winners.loc[:"2008-12"].mean(), 3), r(winners.loc["2009-01":].mean(), 3))
    print("Sharpe of each size-momentum portfolio:", excess_m.apply(sharpe).round(3).to_dict())
    charts["onn-momentum"] = {
        "type": "tabs",
        "title": "Equal weights and the long-only maximum Sharpe portfolio in six size and momentum portfolios",
        "source": f"{FRENCH}, 6 portfolios formed on size and prior (2-12 month) return; {END}",
        "note": [
            "The six portfolios split US shares on size and on their return over the 12 months before, leaving out the last month. Winners are the top 30%, losers the bottom 30%.",
            "Each month the weights are set from the 120 months before and held for one month, after trading costs of 0.5%.",
        ],
        "tabs": [
            {"label": "Value of one dollar", "type": "line", "format": "number", "log": True,
             "subtitle": "Value of one dollar, after trading costs, log scale, November 1936 to December 2025",
             "x": [str(p) for p in res["net"].index],
             "markers": [{"x": "2009-03", "label": "Momentum crash"}],
             "series": [{"name": k, "data": [r(v, 3) for v in growth(res, k)]} for k in ["Equal weights", "Maximum Sharpe"]]},
            {"label": "Weight in winners", "type": "line", "format": "percent", "min": 0, "max": 1,
             "subtitle": "Weight of the long-only maximum Sharpe portfolio in the small and large winners, November 1936 to December 2025",
             "x": [str(p) for p in wm.index],
             "markers": [{"x": "2009-03", "label": "Momentum crash"}],
             "series": [{"name": "Maximum Sharpe", "area": True, "data": [r(v, 3) for v in winners]},
                        {"name": "Equal weights", "dashed": True, "data": [r(1 / 3, 3)] * len(wm)}]},
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
