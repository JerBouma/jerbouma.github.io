---
title: "The 1/N Portfolio: Optimisers Rarely Beat Equal Weights"
seo_title: "1/N Portfolio vs Mean-Variance Optimisation, Tested Since 1936"
date: 2034-10-24 15:00:00 +0200
last_modified_at: 2034-10-24
permalink: /articles/1-n-portfolio-vs-mean-variance
excerpt: "In six US share portfolios from 1936 to 2025, the textbook mean-variance optimiser promised a Sharpe ratio of 1.3, delivered 0.73 before trading costs and 0.47 after them, against 0.55 for equal weights. Long-only optimisers drew level, and only momentum portfolios gave them a clear win."
description: "Does the 1/N portfolio beat mean-variance optimisation? Tested on US portfolios since 1936 and on sector ETFs: estimation error and trading costs took the optimiser's edge."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Markowitz showed how to pick the best mix of assets once you know their returns and risks. With those estimated from the past, I tested whether his optimiser beats simply splitting the money equally, on 90 years of US data."
key_points:
  - "Fed with ten years of history, the textbook mean-variance portfolio of six US size and value portfolios promised a Sharpe ratio of 1.3 and delivered about 0.7 before trading costs."
  - "It traded almost its whole value every month, and after costs of 0.5% a trade it came out at about 0.47, below the 0.55 of equal weights. With 49 industries it earned less than Treasury bills after costs."
  - "Long-only optimisers came out about even with equal weights in three of four sets. The one clear win, in momentum portfolios up to 2008, was gone after 2009."
cover:
  image: /assets/images/articles/1-n-portfolio-vs-mean-variance/cover.jpg
  alt: "A set of seventeenth-century brass weights on a dark surface: two large lidded cups decorated with horses, mermaids and figures, and smaller nesting cups of different sizes spread out behind them."
  credit: "Set of nested brass weights, Europe, 1601-1700, Science Museum, London, CC BY 4.0 (Wellcome Collection via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Set_of_nested_brass_weights,_Europe,_1601-1700_Wellcome_L0057653.jpg"
  position: "50% 45%"
  creator: "Science Museum, London"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

Between 1936 and 2025, a portfolio that kept a sixth of its money in each of six groups of US shares, sorted by company size and by value, earned a Sharpe ratio of 0.55: its return above Treasury bills for each unit of risk. The textbook mean-variance portfolio of the same six groups, with its weights set each month from the ten years before, expected 1.3 and earned 0.73 before trading costs. After them it earned 0.47.

So does an optimiser beat splitting the money equally? In these tests it rarely did. The textbook version lost most of its expected edge to errors in its estimates and the rest to trading, and versions that may not sell short came out about even with equal weights after costs. With the true expected returns and risks the optimiser finds the best mix by construction, so the textbook holds. What I test is what happens when those inputs are estimated from history, which is how optimisers are used in practice. I use Kenneth French's US portfolios sorted on size, value, momentum and industry from 1926 to 2025, and nine US sector funds from 1999.

## The Optimiser Promised 1.3 and Delivered 0.7

Harry Markowitz set out the idea in [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (1952): for every level of risk there is one mix of assets with the highest expected return, and it depends on how the assets move together as well as on each asset alone. The best of those mixes has the highest Sharpe ratio, with risk measured as the volatility of the return. A Sharpe ratio of 0.5 means half a percentage point of extra return a year for every percentage point of volatility.

To find that mix you need each asset's expected return and how the assets move together, and nobody knows those. In [Optimal Versus Naive Diversification](https://doi.org/10.1093/rfs/hhm075){:target="_blank"} (2009) Victor DeMiguel, Lorenzo Garlappi and Raman Uppal estimated them from past returns and compared 14 optimisers with the plain 1/N rule, which splits the money equally over N assets. None was "consistently better than the 1-N rule", they wrote, because "the gain from optimal diversification is more than offset by estimation error".

My own test follows the same idea: every month each portfolio sets its weights from the 120 months before and holds them for one month. The textbook portfolio may sell short and is held at the same risk as equal weights, so that the two compare like with like. In the ten years it was estimated on, it always looked far better than equal weights, and in the months after it delivered about half of that:

{% capture code_promise %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
size_value = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc["1969-07":]


def long_only(objective, n):
    full = {"type": "eq", "fun": lambda w: w.sum() - 1}
    w = minimize(objective, np.ones(n) / n, bounds=[(0, 1)] * n, constraints=[full], method="SLSQP", options={"ftol": 1e-12, "maxiter": 1000}).x
    w = np.clip(w, 0, None)
    return w / w.sum()


def backtest(returns, window=120, cost=0.005):
    """Every month the weights come from the 120 months before and are held for the next month."""
    returns = returns.dropna()
    excess = returns.sub(rf, axis=0).loc[returns.index]
    n, names = returns.shape[1], ["Equal weights", "Mean-variance", "Maximum Sharpe", "Minimum variance"]
    gross, turnover, promised, drifted, kept = [], [], [], {}, []
    for t in range(window, len(excess)):
        mu, sigma = excess.iloc[t - window : t].mean().values, excess.iloc[t - window : t].cov().values
        mu_s, sigma_s = mu * 1e2, sigma * 1e4
        tangency = np.linalg.solve(sigma, mu)
        weights = {
            "Equal weights": np.ones(n) / n,
            # short sales allowed, held at the estimated risk of equal weights, the rest in Treasury bills
            "Mean-variance": tangency * np.sqrt(np.ones(n) @ sigma @ np.ones(n)) / n / np.sqrt(tangency @ sigma @ tangency),
            "Maximum Sharpe": long_only(lambda w: -(w @ mu_s) / np.sqrt(w @ sigma_s @ w), n),
            "Minimum variance": long_only(lambda w: w @ sigma_s @ w, n),
        }
        x, total, f = excess.iloc[t].values, returns.iloc[t].values, rf.loc[excess.index[t]]
        gross.append([weights[k] @ x for k in names])
        promised.append([(weights[k] @ mu) / np.sqrt(weights[k] @ sigma @ weights[k]) * np.sqrt(12) for k in names])
        turnover.append([np.abs(weights[k] - drifted[k]).sum() if k in drifted else 0.0 for k in names])
        drifted = {k: weights[k] * (1 + total) / (1 + f + weights[k] @ x) for k in names}
        kept.append(weights["Maximum Sharpe"])
    index = excess.index[window:]
    gross = pd.DataFrame(gross, index=index, columns=names)
    turnover = pd.DataFrame(turnover, index=index, columns=names)
    return {"gross": gross, "net": gross - cost * turnover, "turnover": turnover, "rf": rf.loc[index],
            "promised": pd.DataFrame(promised, index=index, columns=names),
            "weights": pd.DataFrame(kept, index=index, columns=returns.columns)}


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)

sets = {"Six size and value portfolios": size_value, "49 industries": industries}
for name, returns in sets.items():
    result = backtest(returns)
    print(name)
    print(pd.DataFrame({"Promised": result["promised"].mean(), "Delivered": result["gross"].apply(sharpe)}).round(2))
```
{% endcapture %}
{% include ft-chart.html id="onn-promise" src="/assets/data/article-charts.json" label="Sharpe ratio promised in the estimation window and delivered in the month after it, for equal weights and three optimisers" code=code_promise mcp="What was the growth of one dollar in each of Kenneth French's six US portfolios formed on size and book-to-market from July 1926 to December 2025, year by year?" %}

**The textbook optimiser promised a Sharpe ratio of 1.3 in the six size and value portfolios and delivered 0.73 before costs, against 0.55 for equal weights.** That lead is small enough to be chance. With 49 industries it promised almost 2.8 and delivered 0.33, below equal weights. An optimiser leans hardest on the assets whose past returns look best and bets against those that look worst, so every error in the estimates becomes a large position, and more assets means more estimates and more room for error.

Even perfect knowledge would not have won by much. With hindsight, the best mix of the six portfolios over 1936 to 2025 had a Sharpe ratio of about 0.86 with short sales and about 0.61 without them, against the 0.55 equal weights earned without knowing anything.

## Trading Costs Took the Rest

Equal weights also needs some trading: as prices move, the winners grow above a sixth of the portfolio and are sold back, about 1.5% of the portfolio a month in the six size and value portfolios. Next to that, an optimiser trades because its estimates change every month, and the textbook version with its long and short positions trades far more.

At a cost of 0.5% of every dollar traded, its lead over equal weights turned into a shortfall:

{% capture code_costs %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
size_value = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc["1969-07":]


def long_only(objective, n):
    full = {"type": "eq", "fun": lambda w: w.sum() - 1}
    w = minimize(objective, np.ones(n) / n, bounds=[(0, 1)] * n, constraints=[full], method="SLSQP", options={"ftol": 1e-12, "maxiter": 1000}).x
    w = np.clip(w, 0, None)
    return w / w.sum()


def backtest(returns, window=120, cost=0.005):
    """Every month the weights come from the 120 months before and are held for the next month."""
    returns = returns.dropna()
    excess = returns.sub(rf, axis=0).loc[returns.index]
    n, names = returns.shape[1], ["Equal weights", "Mean-variance", "Maximum Sharpe", "Minimum variance"]
    gross, turnover, promised, drifted, kept = [], [], [], {}, []
    for t in range(window, len(excess)):
        mu, sigma = excess.iloc[t - window : t].mean().values, excess.iloc[t - window : t].cov().values
        mu_s, sigma_s = mu * 1e2, sigma * 1e4
        tangency = np.linalg.solve(sigma, mu)
        weights = {
            "Equal weights": np.ones(n) / n,
            # short sales allowed, held at the estimated risk of equal weights, the rest in Treasury bills
            "Mean-variance": tangency * np.sqrt(np.ones(n) @ sigma @ np.ones(n)) / n / np.sqrt(tangency @ sigma @ tangency),
            "Maximum Sharpe": long_only(lambda w: -(w @ mu_s) / np.sqrt(w @ sigma_s @ w), n),
            "Minimum variance": long_only(lambda w: w @ sigma_s @ w, n),
        }
        x, total, f = excess.iloc[t].values, returns.iloc[t].values, rf.loc[excess.index[t]]
        gross.append([weights[k] @ x for k in names])
        promised.append([(weights[k] @ mu) / np.sqrt(weights[k] @ sigma @ weights[k]) * np.sqrt(12) for k in names])
        turnover.append([np.abs(weights[k] - drifted[k]).sum() if k in drifted else 0.0 for k in names])
        drifted = {k: weights[k] * (1 + total) / (1 + f + weights[k] @ x) for k in names}
        kept.append(weights["Maximum Sharpe"])
    index = excess.index[window:]
    gross = pd.DataFrame(gross, index=index, columns=names)
    turnover = pd.DataFrame(turnover, index=index, columns=names)
    return {"gross": gross, "net": gross - cost * turnover, "turnover": turnover, "rf": rf.loc[index],
            "promised": pd.DataFrame(promised, index=index, columns=names),
            "weights": pd.DataFrame(kept, index=index, columns=returns.columns)}


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)

sets = {"Six size and value portfolios": size_value, "49 industries": industries}
for name, returns in sets.items():
    result = backtest(returns)
    print(name)
    print(pd.DataFrame({
        "Before costs": result["gross"].apply(sharpe), "After costs": result["net"].apply(sharpe),
        "Turnover a month": result["turnover"].iloc[1:].mean(),
    }).round(3))
```
{% endcapture %}
{% include ft-chart.html id="onn-costs" src="/assets/data/article-charts.json" label="Sharpe ratio of equal weights and three optimisers before and after trading costs of 0.5%" code=code_costs mcp="Give me the yearly returns of Kenneth French's six US portfolios formed on size and book-to-market from 1927 to 2025." %}

**The textbook optimiser traded almost its whole value every month, and after costs its Sharpe ratio fell to 0.47, below the 0.55 of equal weights.** Those costs came to about 5% of the portfolio a year. With 49 industries it traded about three times its value a month, and after costs it earned less than Treasury bills, a shortfall against equal weights too large to be chance.

The long-only optimisers trade far less, because a weight can't go below zero. The maximum Sharpe portfolio traded about seven times as much as equal weights and minimum variance about two and a half times, and for both the costs were well below 1% a year.

## Long-Only Optimisers Came Out About Even

Forbidding short sales caps how far a bad estimate can push the portfolio. I tested two such versions: the long-only portfolio with the highest Sharpe ratio in the estimation window, and the one with the lowest volatility, which needs no estimate of returns at all.

After costs, both came out close to equal weights on return for the risk taken:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
size_value = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc["1969-07":]


def long_only(objective, n):
    full = {"type": "eq", "fun": lambda w: w.sum() - 1}
    w = minimize(objective, np.ones(n) / n, bounds=[(0, 1)] * n, constraints=[full], method="SLSQP", options={"ftol": 1e-12, "maxiter": 1000}).x
    w = np.clip(w, 0, None)
    return w / w.sum()


def backtest(returns, window=120, cost=0.005):
    """Every month the weights come from the 120 months before and are held for the next month."""
    returns = returns.dropna()
    excess = returns.sub(rf, axis=0).loc[returns.index]
    n, names = returns.shape[1], ["Equal weights", "Mean-variance", "Maximum Sharpe", "Minimum variance"]
    gross, turnover, promised, drifted, kept = [], [], [], {}, []
    for t in range(window, len(excess)):
        mu, sigma = excess.iloc[t - window : t].mean().values, excess.iloc[t - window : t].cov().values
        mu_s, sigma_s = mu * 1e2, sigma * 1e4
        tangency = np.linalg.solve(sigma, mu)
        weights = {
            "Equal weights": np.ones(n) / n,
            # short sales allowed, held at the estimated risk of equal weights, the rest in Treasury bills
            "Mean-variance": tangency * np.sqrt(np.ones(n) @ sigma @ np.ones(n)) / n / np.sqrt(tangency @ sigma @ tangency),
            "Maximum Sharpe": long_only(lambda w: -(w @ mu_s) / np.sqrt(w @ sigma_s @ w), n),
            "Minimum variance": long_only(lambda w: w @ sigma_s @ w, n),
        }
        x, total, f = excess.iloc[t].values, returns.iloc[t].values, rf.loc[excess.index[t]]
        gross.append([weights[k] @ x for k in names])
        promised.append([(weights[k] @ mu) / np.sqrt(weights[k] @ sigma @ weights[k]) * np.sqrt(12) for k in names])
        turnover.append([np.abs(weights[k] - drifted[k]).sum() if k in drifted else 0.0 for k in names])
        drifted = {k: weights[k] * (1 + total) / (1 + f + weights[k] @ x) for k in names}
        kept.append(weights["Maximum Sharpe"])
    index = excess.index[window:]
    gross = pd.DataFrame(gross, index=index, columns=names)
    turnover = pd.DataFrame(turnover, index=index, columns=names)
    return {"gross": gross, "net": gross - cost * turnover, "turnover": turnover, "rf": rf.loc[index],
            "promised": pd.DataFrame(promised, index=index, columns=names),
            "weights": pd.DataFrame(kept, index=index, columns=returns.columns)}


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)

sets = {"Six size and value portfolios": size_value, "49 industries": industries}
for name, returns in sets.items():
    result = backtest(returns)
    # the value of one dollar after trading costs: the Treasury bill rate plus the excess return
    value = (1 + result["net"].add(result["rf"], axis=0)).cumprod()
    print(name, result["net"].apply(sharpe).round(2).to_dict())
    print(value.iloc[-1][["Equal weights", "Maximum Sharpe", "Minimum variance"]].round(0))
    print("Average weights of maximum Sharpe:", result["weights"].mean().round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="onn-growth" src="/assets/data/article-charts.json" label="Value of one dollar with equal weights, the long-only maximum Sharpe portfolio and the minimum variance portfolio, after trading costs" code=code_growth mcp="Give me the yearly returns of Kenneth French's 49 value-weighted US industry portfolios from 1980 to 2025." %}

**In the six size and value portfolios all three long-only portfolios had a Sharpe ratio of about 0.55 to 0.56 after costs, a difference that could simply be chance.** The maximum Sharpe portfolio still ended with about twice the money of equal weights, $73,000 against $34,000 for every dollar of 1936. On average it held about 41% in small value shares, against a sixth for equal weights, and those shares swung more and earned more, so it got the extra return by taking extra risk, as the textbook would expect.

With 49 industries the order turned. From 1979 the maximum Sharpe portfolio ended with about half the money of equal weights, and minimum variance was a little ahead on Sharpe ratio with far less money at the end, because it held the calmest industries. Neither difference with equal weights is large enough to rule out chance. For a longer look at how equal weights compare with the market's own weights, see [equal weight against cap weight](/articles/equal-weight-vs-cap-weight).

## No Optimiser Won in Every Data Set

One data set can flatter or punish any method, so I ran the same test on two more of Kenneth French's sets and on nine US sector funds, the Select Sector SPDR ETFs. For the funds the weights are set every month from the two years of daily returns before.

In three of the four sets, equal weights was level with the long-only optimisers or ahead of them:

{% capture code_sets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
size_value = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
size_momentum = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6", period="monthly")
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc["1969-07":]


def long_only(objective, n):
    full = {"type": "eq", "fun": lambda w: w.sum() - 1}
    w = minimize(objective, np.ones(n) / n, bounds=[(0, 1)] * n, constraints=[full], method="SLSQP", options={"ftol": 1e-12, "maxiter": 1000}).x
    w = np.clip(w, 0, None)
    return w / w.sum()


def backtest(returns, window=120, cost=0.005):
    """Every month the weights come from the 120 months before and are held for the next month."""
    returns = returns.dropna()
    excess = returns.sub(rf, axis=0).loc[returns.index]
    n, names = returns.shape[1], ["Equal weights", "Mean-variance", "Maximum Sharpe", "Minimum variance"]
    gross, turnover, promised, drifted, kept = [], [], [], {}, []
    for t in range(window, len(excess)):
        mu, sigma = excess.iloc[t - window : t].mean().values, excess.iloc[t - window : t].cov().values
        mu_s, sigma_s = mu * 1e2, sigma * 1e4
        tangency = np.linalg.solve(sigma, mu)
        weights = {
            "Equal weights": np.ones(n) / n,
            # short sales allowed, held at the estimated risk of equal weights, the rest in Treasury bills
            "Mean-variance": tangency * np.sqrt(np.ones(n) @ sigma @ np.ones(n)) / n / np.sqrt(tangency @ sigma @ tangency),
            "Maximum Sharpe": long_only(lambda w: -(w @ mu_s) / np.sqrt(w @ sigma_s @ w), n),
            "Minimum variance": long_only(lambda w: w @ sigma_s @ w, n),
        }
        x, total, f = excess.iloc[t].values, returns.iloc[t].values, rf.loc[excess.index[t]]
        gross.append([weights[k] @ x for k in names])
        promised.append([(weights[k] @ mu) / np.sqrt(weights[k] @ sigma @ weights[k]) * np.sqrt(12) for k in names])
        turnover.append([np.abs(weights[k] - drifted[k]).sum() if k in drifted else 0.0 for k in names])
        drifted = {k: weights[k] * (1 + total) / (1 + f + weights[k] @ x) for k in names}
        kept.append(weights["Maximum Sharpe"])
    index = excess.index[window:]
    gross = pd.DataFrame(gross, index=index, columns=names)
    turnover = pd.DataFrame(turnover, index=index, columns=names)
    return {"gross": gross, "net": gross - cost * turnover, "turnover": turnover, "rf": rf.loc[index],
            "promised": pd.DataFrame(promised, index=index, columns=names),
            "weights": pd.DataFrame(kept, index=index, columns=returns.columns)}


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)

sets = {"Six size and value": size_value, "Six size and momentum": size_momentum, "49 industries": industries}
for name, returns in sets.items():
    net = backtest(returns)["net"]
    print(name, "whole period:", net.apply(sharpe).round(2).to_dict())
    print(name, "to 2008:", net.loc[:"2008-12"].apply(sharpe).round(2).to_dict())
    print(name, "from 2009:", net.loc["2009-01":].apply(sharpe).round(2).to_dict())

sectors = Toolkit(["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-04", end_date="2025-12-31", risk_free_rate="13w")

backtest_sectors = sectors.portfolio.get_optimization_backtest(methods=["minimum_variance", "maximum_sharpe"], lookback=504, rebalancing="monthly", transaction_cost=0.005)
print(backtest_sectors[["Sharpe Ratio", "Average Turnover", "In-Sample Sharpe Ratio"]])
```
{% endcapture %}
{% include ft-chart.html id="onn-sets" src="/assets/data/article-charts.json" label="Sharpe ratio of equal weights and two long-only optimisers after trading costs, in four sets of portfolios and before and after 2009" code=code_sets mcp="Backtest the minimum variance and maximum Sharpe portfolios against equal weights for XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV and XLY from January 1999 to December 2025, with weights set every month from a lookback of 504 trading days, a transaction cost of 0.005 and the 13-week Treasury bill as the risk-free rate. What were the Sharpe ratio, the average turnover and the in-sample Sharpe ratio of each portfolio?" %}

**Across the four sets only one long-only optimiser beat equal weights by more than chance: maximum Sharpe in the six portfolios sorted on size and momentum.** In the sector funds equal weights had the highest Sharpe ratio, about 0.45, against 0.42 for minimum variance and 0.27 for maximum Sharpe. There the maximum Sharpe portfolio had promised about 1.1 in its two-year windows, a shorter window than the ten years of the French sets, and a shorter window means noisier estimates.

The paper by DeMiguel and his co-authors appeared in 2009, so the years after it are a fair test. They were kinder to the long-only optimisers. From 2009 to 2025 minimum variance had a Sharpe ratio of about 1.0 in the six size and value portfolios against 0.72 for equal weights, a difference too large to be chance, while in the 49 industries the three were level. One good stretch in one set is not enough to say that optimisers started to work better after 2009.

## One Group of Winners Carried the Optimiser's Best Result

The optimiser's clear win came where one group of shares really did earn more for decades. Momentum is the pattern that shares which rose most over the past year kept rising for a while, and in the six portfolios sorted on size and on that past return, the small winners had the highest Sharpe ratio of all six. Ten years of history was enough to see that, and up to 2008 the long-only maximum Sharpe portfolio held on average more than four fifths of its money in the small and large winners.

That paid until the spring of 2009, when beaten-down shares rebounded after the financial crisis:

{% capture code_momentum %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
size_momentum = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6", period="monthly")


def long_only(objective, n):
    full = {"type": "eq", "fun": lambda w: w.sum() - 1}
    w = minimize(objective, np.ones(n) / n, bounds=[(0, 1)] * n, constraints=[full], method="SLSQP", options={"ftol": 1e-12, "maxiter": 1000}).x
    w = np.clip(w, 0, None)
    return w / w.sum()


def backtest(returns, window=120, cost=0.005):
    """Every month the weights come from the 120 months before and are held for the next month."""
    returns = returns.dropna()
    excess = returns.sub(rf, axis=0).loc[returns.index]
    n, names = returns.shape[1], ["Equal weights", "Mean-variance", "Maximum Sharpe", "Minimum variance"]
    gross, turnover, promised, drifted, kept = [], [], [], {}, []
    for t in range(window, len(excess)):
        mu, sigma = excess.iloc[t - window : t].mean().values, excess.iloc[t - window : t].cov().values
        mu_s, sigma_s = mu * 1e2, sigma * 1e4
        tangency = np.linalg.solve(sigma, mu)
        weights = {
            "Equal weights": np.ones(n) / n,
            # short sales allowed, held at the estimated risk of equal weights, the rest in Treasury bills
            "Mean-variance": tangency * np.sqrt(np.ones(n) @ sigma @ np.ones(n)) / n / np.sqrt(tangency @ sigma @ tangency),
            "Maximum Sharpe": long_only(lambda w: -(w @ mu_s) / np.sqrt(w @ sigma_s @ w), n),
            "Minimum variance": long_only(lambda w: w @ sigma_s @ w, n),
        }
        x, total, f = excess.iloc[t].values, returns.iloc[t].values, rf.loc[excess.index[t]]
        gross.append([weights[k] @ x for k in names])
        promised.append([(weights[k] @ mu) / np.sqrt(weights[k] @ sigma @ weights[k]) * np.sqrt(12) for k in names])
        turnover.append([np.abs(weights[k] - drifted[k]).sum() if k in drifted else 0.0 for k in names])
        drifted = {k: weights[k] * (1 + total) / (1 + f + weights[k] @ x) for k in names}
        kept.append(weights["Maximum Sharpe"])
    index = excess.index[window:]
    gross = pd.DataFrame(gross, index=index, columns=names)
    turnover = pd.DataFrame(turnover, index=index, columns=names)
    return {"gross": gross, "net": gross - cost * turnover, "turnover": turnover, "rf": rf.loc[index],
            "promised": pd.DataFrame(promised, index=index, columns=names),
            "weights": pd.DataFrame(kept, index=index, columns=returns.columns)}


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)

result = backtest(size_momentum)
net, weights = result["net"], result["weights"]

value = (1 + net.add(result["rf"], axis=0)).cumprod()
winners = weights["SMALL HiPRIOR"] + weights["BIG HiPRIOR"]
print("Sharpe to 2008:", net.loc[:"2008-12"].apply(sharpe).round(2).to_dict())
print("Sharpe from 2009:", net.loc["2009-01":].apply(sharpe).round(2).to_dict())
print("Weight in winners to 2008 and from 2009:", round(winners.loc[:"2008-12"].mean(), 2), round(winners.loc["2009-01":].mean(), 2))
print("Yearly return of each portfolio from 2009:", (size_momentum.loc["2009-01":].mean() * 12).round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="onn-momentum" src="/assets/data/article-charts.json" label="Value of one dollar with equal weights and the long-only maximum Sharpe portfolio in six size and momentum portfolios, and its weight in recent winners" code=code_momentum mcp="What was the total return of each of Kenneth French's six US portfolios formed on size and prior (2-12 month) return from January 2009 to December 2025, and the growth of one dollar in each from November 1926, year by year?" %}

**Up to 2008 the long-only optimiser had a Sharpe ratio of 0.70 in the momentum portfolios against 0.48 for equal weights, and from 2009 it was slightly behind.** After [the momentum crash of 2009](/articles/momentum-crash-2009) the winners earned about as much as the other five portfolios, and an optimiser that only looks back still held more than half its money in them. The textbook optimiser went the same way, from 0.90 up to 2008 to 0.23 after it. The result also flatters the optimisers in a second way: the momentum portfolios are paper portfolios re-formed every day, and their own trading costs are not in this test.

Equal weights has a trap of its own, because it depends on how the assets are listed. Six size and value portfolios put half the money in small companies, which make up a small part of the US market's value, and 49 industries give tobacco the same weight as banking. Equal weights over a short list of broad portfolios is also already well diversified, which single shares are not. A different list gives a different 1/N portfolio and a different result.

The length of the window mattered most for the textbook optimiser. With five years of history instead of ten, its Sharpe ratio after costs in the size and value portfolios was close to zero, against about 0.49 for equal weights and the two long-only optimisers. With twenty years it was slightly ahead, about 0.60 against 0.55 for equal weights, which fits the paper's point that a mean-variance portfolio needs a very long history before its estimates are good enough.

## What This Means for Portfolio Construction

Diversification works in every test here: equal weights is itself a diversified portfolio, and it was never the one that went wrong. What went wrong was trusting the expected returns that an optimiser takes from a few years of history, and paying for the trading that follows when those estimates change. For a professional I would take a few things from this. Treat 1/N after costs as the benchmark any optimised allocation must beat out of sample, not the market alone. Compare what an optimiser promises in its own estimation window with what it delivers afterwards, because that gap is the estimation error. And where optimisation is used, keep the inputs it is most sensitive to out of its hands: no short sales, a minimum variance objective that needs no expected returns, or expected returns taken from long history or from theory, as Mark Kritzman, Sébastien Page and David Turkington argue in [In Defense of Optimization](https://doi.org/10.2469/faj.v66.n2.6){:target="_blank"} (2010). On these data, that was what it took to draw level with splitting the money equally.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily US portfolios formed on size and book-to-market, the six formed on size and prior (2-12 month) return and the 49 industry portfolios, all value-weighted, and the one-month Treasury bill rate of the Fama/French factor file, July 1926 to December 2025. Daily total returns of the nine Select Sector SPDR ETFs (XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY) via FinancialModelingPrep, January 1999 to December 2025.

**How the series is built:** the six size and value portfolios split NYSE, AMEX and Nasdaq shares every June at the median NYSE market value and at the 30th and 70th percentiles of book-to-market. The six momentum portfolios split them on size and on the return from 12 to 2 months before. The 49 industries group shares by SIC code; I start them in July 1969, when all 49 have returns.

**What I did to it:** I compounded the daily returns to months. Every month each strategy sets its weights from the 120 months before and holds them for the next month, so no weight is set with a return it is then measured on. Mean-variance is the tangency portfolio of the sample means and covariance of the excess returns, with short sales allowed, scaled each month to the volatility that equal weights had in the same window, with the rest in (or borrowed at) the Treasury bill rate. Scaled instead so that the weights add up to one, the textbook portfolio swung far more and its Sharpe ratio before costs was 0.15 in the six size and value portfolios. Maximum Sharpe and minimum variance are long only and fully invested. Weights drift with returns within the month, turnover is the sum of the changes back to the new weights, and every trade costs 0.5% of the amount traded. Sharpe ratios are monthly excess returns over their standard deviation, times the square root of 12; for the sector funds they use daily returns and the 13-week Treasury bill rate. Differences in Sharpe ratio are tested with the test of Jobson and Korkie (1981) with Memmel's (2003) correction. The sector funds use the same walk-forward backtest on daily returns, with a lookback of 504 trading days, from January 2001. The ten-year window, the cost of 0.5% and the choice of data sets are mine, and the paper's data sets and settings differ.

**Limits:** the French portfolios are paper portfolios without the costs of forming them, which are highest for the small and momentum portfolios. Monthly rebalancing with a fixed cost per trade is a simplification. The four sets are all US shares and overlap, so they are not four independent tests. The promised Sharpe ratio is the average over all estimation windows, not the Sharpe ratio of the whole period, so even equal weights, which estimates nothing, shows a small gap either way.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors and runs the walk-forward optimisation backtest ([Portfolio docs](/projects/financetoolkit/docs/portfolio)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Harry Markowitz, [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (Journal of Finance, 1952). Victor DeMiguel, Lorenzo Garlappi and Raman Uppal, [Optimal Versus Naive Diversification: How Inefficient Is the 1/N Portfolio Strategy?](https://doi.org/10.1093/rfs/hhm075){:target="_blank"} (Review of Financial Studies, 2009). Mark Kritzman, Sébastien Page and David Turkington, [In Defense of Optimization: The Fallacy of 1/N](https://doi.org/10.2469/faj.v66.n2.6){:target="_blank"} (Financial Analysts Journal, 2010).

{% include ft-charts-script.html %}
