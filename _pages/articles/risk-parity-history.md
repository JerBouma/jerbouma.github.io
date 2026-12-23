---
title: "Risk Parity: Does Equal Risk Beat a 60/40 Portfolio?"
seo_title: "Risk Parity History: Tested Against 60/40 Since 1963"
date: 2030-11-26 15:00:00 +0100
last_modified_at: 2028-02-24
permalink: /articles/risk-parity-history
excerpt: "A 60/40 portfolio takes almost all of its risk from shares. Spreading the risk evenly and borrowing to make up the return earned a little more from 1963 to 2025, a gap that could be chance, and it fell behind after 2012."
description: "Risk parity tested against a 60/40 portfolio, 1963 to 2025: at the same risk it led by a margin that could be chance, which came from commodities and falling rates, and it fell behind after 2012."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A 60/40 portfolio spreads the money, but nearly all of its risk sits in the shares. Risk parity spreads the risk instead and borrows to get the return back. Six decades of US data and a century in 16 markets show when that worked."
key_points:
  - "Shares carried about nine tenths of the risk of a US 60/40 portfolio. Giving shares, bonds and commodities the same share of the risk left only about a sixth of the money in shares."
  - "Borrowed up to the same risk as the 60/40, risk parity returned about a point a year more from 1963 to 2025. That gap could simply be chance, and it was gone when borrowing cost about one and a half points above the Treasury bill rate."
  - "The lead came from commodities in the 1970s and falling interest rates after 1981. From 2013 the 60/40 did better, and with shares and bonds alone risk parity fell behind in almost every market before 1982."
cover:
  image: /assets/images/articles/risk-parity-history/cover.jpg
  alt: "Old sepia photograph of a tightrope walker in a light costume holding a long balancing pole, walking on a rope high above the Niagara River with a wooded cliff behind him."
  credit: "William England, Charles Blondin crossing the Niagara River, 1859, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:William_England_-_Blondin_crossing_Niagara_river.jpg"
  position: "40% 68%"
  creator: "William England"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1963 to 2025 a US portfolio with 60% of its money in shares and 40% in ten-year Treasury bonds took almost nine tenths of its risk from the shares. The bonds, with two fifths of the money, added only about a tenth of the ups and downs.

Risk parity turns that around. It gives every asset the same share of the risk and borrows to get the return back up. Over the whole period that worked, but only just. With enough borrowing to carry the same risk as the 60/40, risk parity returned 10.3% a year after costs against 9.1%, a gap that could simply be chance. The lead came from the commodity boom of the 1970s and the long fall in interest rates after 1981, and since 2013 the 60/40 has done better.

None of this goes against the textbook. Spreading the risk did lower it: without borrowing, risk parity swung about half as much as the 60/40. Shares also earned the most of the three assets, which is why risk parity has to borrow to keep up. The question is whether the safer assets, held with borrowed money, paid more for the risk they carried.

I use Kenneth French's US stock market and Treasury bill returns, ten-year Treasury bonds priced from Robert Shiller's yields and 20 commodities from the World Bank, monthly from 1960 to 2025, and the yearly returns of shares and government bonds in 16 markets from 1900 to 2020. The test doesn't cover inflation-linked bonds, credit or the record of any risk parity fund.

## Shares Carry Almost All the Risk of a 60/40

Bridgewater launched [All Weather](https://www.bridgewater.com/research-and-insights/the-all-weather-story){:target="_blank"}, an early portfolio built on the idea, in 1996 for the trust assets of its founder Ray Dalio. The name 'risk parity' came later, from Edward Qian of PanAgora in [Risk Parity Portfolios: Efficient Portfolios Through True Diversification](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (2005). If you were advised to place over 90% of your eggs in one basket, he asked, would you call that diversified? His point was that the money and the risk of a portfolio are split very differently.

Risk here is volatility, how widely returns swing around their average, and an asset's share of it is how much of the portfolio's swings it causes. In a 60/40 portfolio the shares cause nearly all of them:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit
from financetoolkit.portfolio.construction.optimization.optimization_model import get_risk_parity_weights

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Kenneth French's US stock market and one-month Treasury bill returns per month
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
bills = factors["RF"]
stocks = factors["Mkt-RF"] + bills

# a ten-year Treasury bond bought at par each month, priced from Robert Shiller's long interest rate
rate = economics.get_shiller_stock_market_data(rounding=None)["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

# 20 commodities from the World Bank: a geometric average of the monthly price changes, plus the bill rate
COMMODITIES = ["Crude oil average", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US HRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]
prices = economics.get_commodity_prices(commodity=COMMODITIES, rounding=None)
commodities = np.exp(np.log(prices).diff().mean(axis=1)) - 1 + bills

ASSETS = ["Stocks", "Bonds", "Commodities"]
returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds, "Commodities": commodities, "Bills": bills}).loc["1960-02":"2025-12"]


def parity(returns, assets, window=36):
    """The weights at which every asset adds the same risk over the past 36 months, set at the start of each month."""
    weights = {}
    for i in range(window, len(returns)):
        weights[returns.index[i]] = get_risk_parity_weights(returns[assets].iloc[i - window:i].cov() * 12)
    return pd.DataFrame(weights).T


def follow(returns, assets, weights, target=None, spread=0.005, cost=0.001, cap=3.0, window=36):
    """Rebalanced each month. With a target the weights are scaled to that volatility, at most 3 times the money,
    and what is held above the money is borrowed at the bill rate plus the spread."""
    if target:
        scale = []
        for month, w in zip(weights.index, weights.to_numpy()):
            j = returns.index.get_loc(month)
            covariance = (returns[assets].iloc[j - window:j].cov() * 12).to_numpy()
            scale.append(min(target / np.sqrt(w @ covariance @ w), cap))
        weights = weights.mul(pd.Series(scale, index=weights.index), axis=0)
    r = returns.loc[weights.index]
    gross = weights.sum(axis=1)
    result = (weights * r[assets]).sum(axis=1) + (1 - gross) * r["Bills"] - (gross - 1).clip(lower=0) * spread / 12
    drift = (weights.shift(1) * (1 + r[assets].shift(1))).div(1 + result.shift(1), axis=0)
    traded = (weights - drift).abs().sum(axis=1).fillna(weights.abs().sum(axis=1))
    return result - traded * cost, weights


def same_risk(returns, assets, weights, benchmark):
    """The volatility target at which the portfolio ends with the volatility of the benchmark."""
    low, high = 0.01, 0.30
    for _ in range(30):
        middle = (low + high) / 2
        low, high = (low, middle) if follow(returns, assets, weights, middle)[0].std() > benchmark.std() else (middle, high)
    return middle


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x, bills):
    return (x - bills).mean() / (x - bills).std() * 12**0.5


weights = parity(returns, ASSETS)
months = weights.index
sixty, _ = follow(returns, ASSETS, pd.DataFrame([{"Stocks": 0.6, "Bonds": 0.4, "Commodities": 0.0}] * len(months), index=months))
target = same_risk(returns, ASSETS, weights, sixty)
risk_parity, held = follow(returns, ASSETS, weights, target)
# the share of the risk of each asset in three portfolios: weight times covariance with the portfolio, over its variance
covariance = returns[ASSETS].loc[months].cov().to_numpy()
mixes = {"60/40": [0.6, 0.4, 0.0], "Equal money": [1 / 3] * 3, "Risk parity": weights.mean().to_numpy()}
shares_of_risk = pd.DataFrame({name: np.array(w) * (covariance @ np.array(w)) / (np.array(w) @ covariance @ np.array(w)) for name, w in mixes.items()}, index=ASSETS).T

# stocks' share of the risk of a 60/40 portfolio over the past 36 months, from 1926
pair = pd.DataFrame({"Stocks": stocks, "Bonds": bonds}).loc["1926-07":"2025-12"]
mix = np.array([0.6, 0.4])
stock_share = pd.Series({
    pair.index[i]: mix[0] * (pair.iloc[i - 36:i].cov().to_numpy() @ mix)[0] / (mix @ pair.iloc[i - 36:i].cov().to_numpy() @ mix)
    for i in range(36, len(pair))
})

# the same weights for three funds, with the Toolkit's risk parity weights, 2016 to 2025
funds = Toolkit(["SPY", "IEF", "DBC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)
fund_weights = funds.portfolio.get_risk_parity_weights(period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="rpy-risk" src="/assets/data/article-charts.json" label="Share of the risk of a 60/40 portfolio of US stocks and ten-year Treasury bonds that comes from the stocks, over rolling 36 months from 1929 to 2025, and the share of the risk per asset in a 60/40 portfolio, equal money and risk parity from 1963 to 2025" code=code_risk mcp="What are the risk parity weights of SPY, IEF and DBC from monthly returns between January 2016 and December 2025, and what share of the risk of a portfolio of 60 percent SPY and 40 percent IEF came from SPY?" %}

**From 1963 to 2025 shares carried almost nine tenths of the risk of the 60/40.** They moved more than twice as much as the bonds, so they set the course of the whole portfolio, as they did for most of the last century. The share was lowest in the early 1980s, when bond prices swung with the record interest rates of those years, and even then it was about seven tenths.

Spreading the money evenly doesn't fix this. With a third in each of shares, bonds and commodities, shares still carried almost two thirds of the risk. To give each asset the same share of the risk, only about a sixth of the money could go into shares, with half in bonds and a third in commodities.

## At the Same Risk, Risk Parity Returned a Little More

A portfolio with that little in shares is safer, but it also earns less. Clifford Asness, Andrea Frazzini and Lasse Pedersen of AQR made the case for borrowing in [Leverage Aversion and Risk Parity](https://www.aqr.com/Insights/Research/Journal-Article/Leverage-Aversion-and-Risk-Parity){:target="_blank"} (Financial Analysts Journal, 2012). Many investors can't or won't borrow, they argued, so they buy riskier assets to reach the return they want. Those riskier assets end up paying less for their risk than the safe ones. So I let risk parity borrow until it swung as much as the 60/40. It pulled ahead in the 1970s and stayed there:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit
from financetoolkit.portfolio.construction.optimization.optimization_model import get_risk_parity_weights

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Kenneth French's US stock market and one-month Treasury bill returns per month
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
bills = factors["RF"]
stocks = factors["Mkt-RF"] + bills

# a ten-year Treasury bond bought at par each month, priced from Robert Shiller's long interest rate
rate = economics.get_shiller_stock_market_data(rounding=None)["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

# 20 commodities from the World Bank: a geometric average of the monthly price changes, plus the bill rate
COMMODITIES = ["Crude oil average", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US HRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]
prices = economics.get_commodity_prices(commodity=COMMODITIES, rounding=None)
commodities = np.exp(np.log(prices).diff().mean(axis=1)) - 1 + bills

ASSETS = ["Stocks", "Bonds", "Commodities"]
returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds, "Commodities": commodities, "Bills": bills}).loc["1960-02":"2025-12"]


def parity(returns, assets, window=36):
    """The weights at which every asset adds the same risk over the past 36 months, set at the start of each month."""
    weights = {}
    for i in range(window, len(returns)):
        weights[returns.index[i]] = get_risk_parity_weights(returns[assets].iloc[i - window:i].cov() * 12)
    return pd.DataFrame(weights).T


def follow(returns, assets, weights, target=None, spread=0.005, cost=0.001, cap=3.0, window=36):
    """Rebalanced each month. With a target the weights are scaled to that volatility, at most 3 times the money,
    and what is held above the money is borrowed at the bill rate plus the spread."""
    if target:
        scale = []
        for month, w in zip(weights.index, weights.to_numpy()):
            j = returns.index.get_loc(month)
            covariance = (returns[assets].iloc[j - window:j].cov() * 12).to_numpy()
            scale.append(min(target / np.sqrt(w @ covariance @ w), cap))
        weights = weights.mul(pd.Series(scale, index=weights.index), axis=0)
    r = returns.loc[weights.index]
    gross = weights.sum(axis=1)
    result = (weights * r[assets]).sum(axis=1) + (1 - gross) * r["Bills"] - (gross - 1).clip(lower=0) * spread / 12
    drift = (weights.shift(1) * (1 + r[assets].shift(1))).div(1 + result.shift(1), axis=0)
    traded = (weights - drift).abs().sum(axis=1).fillna(weights.abs().sum(axis=1))
    return result - traded * cost, weights


def same_risk(returns, assets, weights, benchmark):
    """The volatility target at which the portfolio ends with the volatility of the benchmark."""
    low, high = 0.01, 0.30
    for _ in range(30):
        middle = (low + high) / 2
        low, high = (low, middle) if follow(returns, assets, weights, middle)[0].std() > benchmark.std() else (middle, high)
    return middle


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x, bills):
    return (x - bills).mean() / (x - bills).std() * 12**0.5


weights = parity(returns, ASSETS)
months = weights.index
sixty, _ = follow(returns, ASSETS, pd.DataFrame([{"Stocks": 0.6, "Bonds": 0.4, "Commodities": 0.0}] * len(months), index=months))
target = same_risk(returns, ASSETS, weights, sixty)
risk_parity, held = follow(returns, ASSETS, weights, target)
unlevered, _ = follow(returns, ASSETS, weights)

value = 100 * (1 + pd.DataFrame({"60/40": sixty, "Risk parity, same risk": risk_parity, "Risk parity, no borrowing": unlevered})).cumprod()
fall_from_peak = value / value.cummax().clip(lower=100) - 1

summary = pd.DataFrame({
    "Return per year": value.pct_change().fillna(value.iloc[0] / 100 - 1).apply(per_year),
    "Volatility": value.pct_change().std() * 12**0.5,
    "Largest fall": fall_from_peak.min(),
})
money_per_dollar = held.sum(axis=1).mean()
```
{% endcapture %}
{% include ft-chart.html id="rpy-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in a 60/40 portfolio of US stocks and ten-year Treasury bonds, in risk parity of stocks, bonds and commodities at the same volatility and in risk parity without borrowing, and the fall of each from its previous peak, February 1963 to December 2025" code=code_value mcp="What were the monthly prices of crude oil, copper, gold, maize and coffee in the World Bank commodity price data from January 1960 to December 2025?" %}

**At the same risk, risk parity returned 10.3% a year and the 60/40 9.1%.** To reach that risk it held on average about two dollars in assets for every dollar of its own, most of the extra in bonds and commodities, and paid a little more than the Treasury bill rate on what it borrowed.

Still, a gap of about a point a year could simply be chance, because the difference between the two portfolios swung a lot from one year to the next. Their worst falls were about as deep: for the 60/40 in 1973 and 1974, and for risk parity in 2008, the year Lehman Brothers failed, when commodities fell almost as far as shares.

Without borrowing, risk parity swung about half as much as the 60/40 and its worst fall was half as deep. That is the part of the idea that is simply diversification.

## After 2012 the 60/40 Pulled Ahead

Over six decades the lead looks like a single result, but it was built in two stretches before 2013, and after that the 60/40 did better:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit
from financetoolkit.portfolio.construction.optimization.optimization_model import get_risk_parity_weights

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Kenneth French's US stock market and one-month Treasury bill returns per month
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
bills = factors["RF"]
stocks = factors["Mkt-RF"] + bills

# a ten-year Treasury bond bought at par each month, priced from Robert Shiller's long interest rate
rate = economics.get_shiller_stock_market_data(rounding=None)["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

# 20 commodities from the World Bank: a geometric average of the monthly price changes, plus the bill rate
COMMODITIES = ["Crude oil average", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US HRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]
prices = economics.get_commodity_prices(commodity=COMMODITIES, rounding=None)
commodities = np.exp(np.log(prices).diff().mean(axis=1)) - 1 + bills

ASSETS = ["Stocks", "Bonds", "Commodities"]
returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds, "Commodities": commodities, "Bills": bills}).loc["1960-02":"2025-12"]


def parity(returns, assets, window=36):
    """The weights at which every asset adds the same risk over the past 36 months, set at the start of each month."""
    weights = {}
    for i in range(window, len(returns)):
        weights[returns.index[i]] = get_risk_parity_weights(returns[assets].iloc[i - window:i].cov() * 12)
    return pd.DataFrame(weights).T


def follow(returns, assets, weights, target=None, spread=0.005, cost=0.001, cap=3.0, window=36):
    """Rebalanced each month. With a target the weights are scaled to that volatility, at most 3 times the money,
    and what is held above the money is borrowed at the bill rate plus the spread."""
    if target:
        scale = []
        for month, w in zip(weights.index, weights.to_numpy()):
            j = returns.index.get_loc(month)
            covariance = (returns[assets].iloc[j - window:j].cov() * 12).to_numpy()
            scale.append(min(target / np.sqrt(w @ covariance @ w), cap))
        weights = weights.mul(pd.Series(scale, index=weights.index), axis=0)
    r = returns.loc[weights.index]
    gross = weights.sum(axis=1)
    result = (weights * r[assets]).sum(axis=1) + (1 - gross) * r["Bills"] - (gross - 1).clip(lower=0) * spread / 12
    drift = (weights.shift(1) * (1 + r[assets].shift(1))).div(1 + result.shift(1), axis=0)
    traded = (weights - drift).abs().sum(axis=1).fillna(weights.abs().sum(axis=1))
    return result - traded * cost, weights


def same_risk(returns, assets, weights, benchmark):
    """The volatility target at which the portfolio ends with the volatility of the benchmark."""
    low, high = 0.01, 0.30
    for _ in range(30):
        middle = (low + high) / 2
        low, high = (low, middle) if follow(returns, assets, weights, middle)[0].std() > benchmark.std() else (middle, high)
    return middle


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x, bills):
    return (x - bills).mean() / (x - bills).std() * 12**0.5


weights = parity(returns, ASSETS)
months = weights.index
sixty, _ = follow(returns, ASSETS, pd.DataFrame([{"Stocks": 0.6, "Bonds": 0.4, "Commodities": 0.0}] * len(months), index=months))
target = same_risk(returns, ASSETS, weights, sixty)
risk_parity, held = follow(returns, ASSETS, weights, target)
periods = {"1963-1981": ("1963", "1981"), "1982-2012": ("1982", "2012"), "2013-2025": ("2013", "2025")}
by_period = pd.DataFrame({
    name: {
        "60/40": per_year(sixty[a:z]),
        "Risk parity, same risk": per_year(risk_parity[a:z]),
        "Sharpe 60/40": sharpe(sixty[a:z], returns["Bills"][a:z]),
        "Sharpe risk parity": sharpe(risk_parity[a:z], returns["Bills"][a:z]),
    }
    for name, (a, z) in periods.items()
}).T

# the return of each asset and of both portfolios per calendar year
assets_per_year = (1 + returns[ASSETS].loc[months]).groupby(months.year).prod() - 1
portfolios_per_year = (1 + pd.DataFrame({"60/40": sixty, "Risk parity, same risk": risk_parity})).groupby(months.year).prod() - 1
```
{% endcapture %}
{% include ft-chart.html id="rpy-periods" src="/assets/data/article-charts.json" label="Return per year and Sharpe ratio of a 60/40 portfolio and of risk parity at the same volatility from 1963 to 1981, 1982 to 2012 and 2013 to 2025, and the money per dollar risk parity held in stocks, bonds and commodities" code=code_periods mcp="What was the yearly total return of long-term government bonds in the United States from 1960 to 2020, in the Jorda-Schularick-Taylor data?" %}

**From 2013 to 2025 risk parity returned 6.3% a year and the 60/40 9.4%.** Those years came after the AQR paper, so its authors could not have seen them. In 2013 itself, when the Federal Reserve said it might slow its bond purchases, shares rose by about a third while bonds and commodities both lost money, and risk parity ended the year about flat.

The early lead came from commodities. In 1973, the year of the OPEC oil embargo, commodity prices rose by more than three quarters and risk parity gained almost half, while shares fell.

The second stretch belonged to bonds. In 1981, with Paul Volcker's Federal Reserve fighting inflation, the ten-year yield reached 15%, and over the next three decades it fell to a few percent. Risk parity held far more bonds than the 60/40, by 2012 about $1.40 for every dollar of its own, so every fall in yields helped it more than the 60/40.

That large bond position is what hurt in 2022, when inflation reached its highest level in four decades and the Federal Reserve raised interest rates quickly. Shares and bonds fell together, and risk parity lost more than the 60/40.

## With Shares and Bonds Alone the Record Is Weak

The AQR paper tested shares and bonds without commodities, and a century of data in 16 markets is a stricter test for that version. To compare portfolios that swing by different amounts, I use the return per unit of risk: the return above Treasury bills divided by the volatility. Before the 1980s the bonds that risk parity borrowed money to buy were often the weak part of a portfolio:

{% capture code_countries %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics
from financetoolkit.portfolio.construction.optimization.optimization_model import get_risk_parity_weights

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

# yearly total returns of shares, long-term government bonds and bills in 16 markets (Jorda-Schularick-Taylor)
equity = economics.get_long_run_asset_returns(asset_class="equity", accept_licence=True, rounding=None)
bonds = economics.get_long_run_asset_returns(asset_class="bonds", accept_licence=True, rounding=None)
bills = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True, rounding=None)


def sharpe(x, cash):
    return (x - cash).mean() / (x - cash).std()


result = {}
for country in equity.columns:
    data = pd.DataFrame({"Stocks": equity[country], "Bonds": bonds[country], "Bills": bills[country]}).loc["1900":].dropna()

    # equal risk weights from the past ten years, scaled to a volatility target, at most 3 times the money
    plans = []
    for i in range(10, len(data)):
        covariance = data[["Stocks", "Bonds"]].iloc[i - 10:i].cov()
        w = get_risk_parity_weights(covariance).to_numpy()
        plans.append((data.index[i], w, np.sqrt(w @ covariance.to_numpy() @ w)))
    years = [year for year, _, _ in plans]
    r = data.loc[years]
    sixty = 0.6 * r["Stocks"] + 0.4 * r["Bonds"]

    def risk_parity(target):
        out = []
        for year, w, volatility in plans:
            k = min(target / volatility, 3.0)
            x = data.loc[year]
            out.append(k * (w[0] * x["Stocks"] + w[1] * x["Bonds"]) + (1 - k) * x["Bills"] - max(k - 1, 0) * 0.005)
        return pd.Series(out, index=years)

    # the target that gives risk parity the volatility of that market's 60/40
    low, high = 0.01, 0.5
    for _ in range(30):
        middle = (low + high) / 2
        low, high = (low, middle) if risk_parity(middle).std() > sixty.std() else (middle, high)
    parity = risk_parity(middle)

    result[country] = {
        "60/40, 1910-2020": sharpe(sixty, r["Bills"]), "Risk parity, 1910-2020": sharpe(parity, r["Bills"]),
        "60/40, to 1981": sharpe(sixty[:"1981"], r["Bills"][:"1981"]), "Risk parity, to 1981": sharpe(parity[:"1981"], r["Bills"][:"1981"]),
        "60/40, from 1982": sharpe(sixty["1982":], r["Bills"]["1982":]), "Risk parity, from 1982": sharpe(parity["1982":], r["Bills"]["1982":]),
    }
result = pd.DataFrame(result).T
```
{% endcapture %}
{% include ft-chart.html id="rpy-countries" src="/assets/data/article-charts.json" label="Sharpe ratio of a 60/40 portfolio and of stock-bond risk parity at the same volatility in 16 markets, 1910 to 2020, 1910 to 1981 and 1982 to 2020" code=code_countries mcp="What were the yearly total returns of equity and of long-term government bonds in Sweden, Italy and the United States from 1970 to 1985, in the Jorda-Schularick-Taylor data?" %}

**Before 1982, stock-bond risk parity earned less per unit of risk than the 60/40 in almost every market.** Bonds were a poor asset to borrow for in those decades. Two world wars and the inflation that came with them ate into their value, and in the 1970s yields rose almost everywhere. Risk parity's worst fall was also deeper than that of the 60/40 in every market.

From 1982 the picture turns around, with risk parity ahead in most markets, in decades when interest rates fell almost everywhere. A test that starts in the 1980s therefore sees mostly the good years. Over the whole century that later lead wasn't enough, and Germany was the only market where risk parity came out ahead.

## Borrowing Costs Decide the Winner

Every result so far assumes borrowing at half a point above the Treasury bill rate, which only large institutions get. Robert Anderson, Stephen Bianchi and Lisa Goldberg made this point in [Will My Risk Parity Strategy Outperform?](https://econpapers.repec.org/RePEc:taf:ufajxx:v:68:y:2012:i:6:p:75-93){:target="_blank"} (Financial Analysts Journal, 2012). In their US data, risk parity with borrowing came out ahead until they counted trading costs, and then it fell behind the 60/40. Here the cost of borrowing mattered more than trading, because risk parity borrowed about a dollar for every dollar it owned:

{% capture code_costs %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit
from financetoolkit.portfolio.construction.optimization.optimization_model import get_risk_parity_weights

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Kenneth French's US stock market and one-month Treasury bill returns per month
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
bills = factors["RF"]
stocks = factors["Mkt-RF"] + bills

# a ten-year Treasury bond bought at par each month, priced from Robert Shiller's long interest rate
rate = economics.get_shiller_stock_market_data(rounding=None)["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

# 20 commodities from the World Bank: a geometric average of the monthly price changes, plus the bill rate
COMMODITIES = ["Crude oil average", "Natural gas US", "Gold", "Silver", "Platinum", "Copper", "Aluminum", "Zinc", "Nickel", "Lead",
               "Tin", "Maize", "Wheat US HRW", "Soybeans", "Soybean oil", "Sugar world", "Coffee Arabica", "Cocoa", "Cotton A Index", "Beef"]
prices = economics.get_commodity_prices(commodity=COMMODITIES, rounding=None)
commodities = np.exp(np.log(prices).diff().mean(axis=1)) - 1 + bills

ASSETS = ["Stocks", "Bonds", "Commodities"]
returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds, "Commodities": commodities, "Bills": bills}).loc["1960-02":"2025-12"]


def parity(returns, assets, window=36):
    """The weights at which every asset adds the same risk over the past 36 months, set at the start of each month."""
    weights = {}
    for i in range(window, len(returns)):
        weights[returns.index[i]] = get_risk_parity_weights(returns[assets].iloc[i - window:i].cov() * 12)
    return pd.DataFrame(weights).T


def follow(returns, assets, weights, target=None, spread=0.005, cost=0.001, cap=3.0, window=36):
    """Rebalanced each month. With a target the weights are scaled to that volatility, at most 3 times the money,
    and what is held above the money is borrowed at the bill rate plus the spread."""
    if target:
        scale = []
        for month, w in zip(weights.index, weights.to_numpy()):
            j = returns.index.get_loc(month)
            covariance = (returns[assets].iloc[j - window:j].cov() * 12).to_numpy()
            scale.append(min(target / np.sqrt(w @ covariance @ w), cap))
        weights = weights.mul(pd.Series(scale, index=weights.index), axis=0)
    r = returns.loc[weights.index]
    gross = weights.sum(axis=1)
    result = (weights * r[assets]).sum(axis=1) + (1 - gross) * r["Bills"] - (gross - 1).clip(lower=0) * spread / 12
    drift = (weights.shift(1) * (1 + r[assets].shift(1))).div(1 + result.shift(1), axis=0)
    traded = (weights - drift).abs().sum(axis=1).fillna(weights.abs().sum(axis=1))
    return result - traded * cost, weights


def same_risk(returns, assets, weights, benchmark):
    """The volatility target at which the portfolio ends with the volatility of the benchmark."""
    low, high = 0.01, 0.30
    for _ in range(30):
        middle = (low + high) / 2
        low, high = (low, middle) if follow(returns, assets, weights, middle)[0].std() > benchmark.std() else (middle, high)
    return middle


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def sharpe(x, bills):
    return (x - bills).mean() / (x - bills).std() * 12**0.5


weights = parity(returns, ASSETS)
months = weights.index
sixty, _ = follow(returns, ASSETS, pd.DataFrame([{"Stocks": 0.6, "Bonds": 0.4, "Commodities": 0.0}] * len(months), index=months))
target = same_risk(returns, ASSETS, weights, sixty)
risk_parity, held = follow(returns, ASSETS, weights, target)
# the return per year of risk parity at the same risk for borrowing costs from 0 to 3 points above the bill rate
spreads = [i / 400 for i in range(13)]
by_cost = pd.Series({spread: per_year(follow(returns, ASSETS, weights, target, spread)[0]) for spread in spreads})

# risk parity of shares and bonds only, at the volatility of the 60/40, over the same years
pair = ["Stocks", "Bonds"]
pair_weights = parity(returns, pair)
pair_sixty, _ = follow(returns, pair, pd.DataFrame([{"Stocks": 0.6, "Bonds": 0.4}] * len(pair_weights), index=pair_weights.index))
pair_parity, _ = follow(returns, pair, pair_weights, same_risk(returns, pair, pair_weights, pair_sixty))

# both portfolios per calendar year from 2013
per_calendar_year = (1 + pd.DataFrame({"60/40": sixty, "Risk parity, same risk": risk_parity}).loc["2013":]).groupby(lambda m: m.year).prod() - 1
```
{% endcapture %}
{% include ft-chart.html id="rpy-costs" src="/assets/data/article-charts.json" label="Return per year of risk parity at the same volatility as a 60/40 portfolio by the cost of borrowing above the Treasury bill rate, 1963 to 2025, and the return of both per calendar year from 2013 to 2025" code=code_costs mcp="What was the Long Interest Rate in Robert Shiller's US stock market data at the end of each year from 1960 to 2025?" %}

**With borrowing at about one and a half points above the bill rate, risk parity returned no more than the 60/40.** Every extra half point of cost took about half a point a year off its return.

The commodities hold a second catch. The basket is an average of World Bank prices that no investor could buy as such, and the futures most funds use have often earned less than the price change. Leave the commodities out and the lead goes with them: risk parity of shares and bonds alone returned about 8% a year at the same risk, against about 9% for the 60/40. So over the whole period the gain depended on the commodities, and on a price index rather than a fund anyone held.

## What This Means for a Portfolio Allocation

I would take two things from the record. The first is the measurement Qian started with: a portfolio's money and its risk are two different splits, and a 60/40 portfolio is mostly a bet on shares. That held in every period here, and it is worth showing next to the weights in any allocation report.

The second is that the extra return of risk parity came from borrowed bonds and from commodities, and it depended on the period. Its lead over six decades could be chance and it fell behind the 60/40 after the 2012 AQR paper. Without commodities it also trailed the 60/40 in nearly every market before 1982. A stress test for a risk parity portfolio should therefore include two things. One is a year like 2022, when shares and bonds fell together as inflation rose, applied to the full bond position, including the borrowed part. The other is a rise in the cost of that borrowing.

What would change my mind is a clear lead per unit of risk at realistic borrowing costs after 2012, in more markets than the United States. Without that, I would use risk parity as a way to measure and spread risk, and leave the higher return out of the plan.

### Data and method

**Source:** monthly returns of the US stock market and one-month Treasury bills from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, the ten-year Treasury yield from [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"} and the monthly prices of 20 commodities from the [World Bank's Pink Sheet](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, all to 31 December 2025. The yearly returns of shares, long-term government bonds and bills in 16 markets come from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (R6), which ends in 2020.

**How the series is built:** French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The bond return is that of a ten-year Treasury bond bought at par each month at Shiller's yield, which is a monthly average. The commodities are crude oil, natural gas, gold, silver, platinum, five base metals and tin, maize, wheat, soybeans, soybean oil, sugar, coffee, cocoa, cotton and beef, with the monthly average price of each, combined as a geometric average of their price changes, as the old CRB index did, plus the bill rate earned on the money a futures position leaves free.

**What I did to it:** each month risk parity sets the weights at which every asset adds the same share of the volatility over the past 36 months, the equal risk contribution portfolio of Maillard, Roncalli and Teïletche (2010). The test starts in February 1963, after the first 36 months of commodity data. The same-risk version scales those weights to a volatility target of 8.8% a year, at most three times its money, which gives it the volatility of the 60/40 over the whole period. That level is set with hindsight, as in the AQR paper, but the weights and the scaling of each month use only data that was known then. All portfolios are rebalanced monthly, every dollar traded costs 0.1% and borrowing costs the bill rate plus 0.5% a year. Weights from the volatility of each asset alone, without the correlations, give almost the same result. For the 16 markets the weights use the past ten years, returns are in local currency, and years without data, mostly around the world wars, are left out. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes and inflation. Monthly average prices make bonds and commodities look a little calmer than they were from day to day, which gives them a little more weight in risk parity. Few investors could borrow at these costs before the 1980s, and commodity futures were not widely traded before the 1970s.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Edward Qian, [Risk Parity Portfolios: Efficient Portfolios Through True Diversification](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (PanAgora, 2005), the paper that named the idea. Clifford Asness, Andrea Frazzini and Lasse Pedersen, [Leverage Aversion and Risk Parity](https://www.aqr.com/Insights/Research/Journal-Article/Leverage-Aversion-and-Risk-Parity){:target="_blank"} (Financial Analysts Journal, 2012), the case for borrowing. Robert Anderson, Stephen Bianchi and Lisa Goldberg, [Will My Risk Parity Strategy Outperform?](https://econpapers.repec.org/RePEc:taf:ufajxx:v:68:y:2012:i:6:p:75-93){:target="_blank"} (Financial Analysts Journal, 2012), on what costs and periods do to it.

{% include ft-charts-script.html %}
