---
title: "Risk Parity: Does Equal Risk Beat a 60/40 Portfolio?"
seo_title: "Risk Parity History: Tested Against 60/40 Since 1963"
date: 2028-02-24 15:00:00 +0100
last_modified_at: 2028-02-24
permalink: /articles/risk-parity-history
excerpt: "At the same risk as a 60/40 portfolio, risk parity returned 10.3% a year from 1963 to 2025, against 9.1%. From 2013 it returned 6.3% against 9.4%, and without commodities it fell behind in 15 of 16 markets before 1982."
description: "Risk parity tested against a 60/40 portfolio, 1963 to 2025: 10.3% a year against 9.1% at the same risk, 6.3% against 9.4% from 2013, behind in 15 of 16 markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A 60/40 portfolio spreads the money, but nearly all of its risk sits in the shares. Risk parity spreads the risk instead and borrows to get the return back. Six decades of US data and a century in 16 markets show when that worked."
key_points:
  - "From 1963 to 2025 shares carried 89% of the risk of a US 60/40 portfolio. Giving stocks, bonds and commodities the same share of the risk put 17% of the money in shares on average."
  - "At the same volatility as the 60/40, risk parity returned 10.3% a year after borrowing and trading costs, against 9.1%. The gap could simply be chance, and with borrowing just above 1.5 points over the bill rate it was gone."
  - "From 2013 to 2025 risk parity returned 6.3% a year and the 60/40 9.4%. With shares and bonds alone it earned less per unit of risk than a 60/40 in 15 of 16 markets from 1910 to 1981."
cover:
  image: /assets/images/articles/risk-parity-history/cover.jpg
  alt: "Old sepia photograph of a tightrope walker in a light costume holding a long balancing pole, walking on a rope high above the Niagara River with a wooded cliff behind him."
  credit: "William England, Charles Blondin crossing the Niagara River, 1859, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:William_England_-_Blondin_crossing_Niagara_river.jpg"
  position: "40% 68%"
  creator: "William England"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1963 to 2025 a US portfolio with 60% of its money in shares and 40% in ten-year Treasury bonds took 89% of its risk from the shares. The bonds, with two fifths of the money, added about a tenth of the ups and downs.

Would it pay to give every asset the same share of the risk instead? Measured per unit of risk, it did over the whole period. A portfolio that gave stocks, bonds and commodities a third of the risk each, and borrowed until it was as volatile as the 60/40, returned 10.3% a year after costs against 9.1%. That gap could simply be chance, though, and it came from two stretches: the commodity boom of the 1970s and the long fall in interest rates after 1981. From 2013 to 2025 risk parity returned 6.3% a year and the 60/40 9.4%.

None of this goes against the textbook. Spreading the risk did lower it: without borrowing, risk parity had about half the volatility of the 60/40 and half its worst fall. Shares also earned the most of the three assets, which is why risk parity needs to borrow to keep up. What the test asks is whether the safer assets, held with borrowed money, paid more for each unit of risk. I use Kenneth French's US stock market and Treasury bill returns, ten-year Treasury bonds priced from Robert Shiller's yields and 20 commodities from the World Bank, monthly from 1960 to 2025, and the yearly returns of shares and government bonds in 16 markets from 1900 to 2020. The test doesn't cover inflation-linked bonds, credit or the record of any risk parity fund.

## 60% of the Money, 89% of the Risk

Bridgewater launched an early portfolio built on the idea, [All Weather](https://www.bridgewater.com/research-and-insights/the-all-weather-story){:target="_blank"}, in 1996, for the trust assets of its founder Ray Dalio. The name came later, from Edward Qian of PanAgora in [Risk Parity Portfolios: Efficient Portfolios Through True Diversification](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (2005). If you were advised to place over 90% of your eggs in one basket, he asked, would you call that diversified? With US data from 1983 to 2004 he found that shares carried 93% of the risk of a 60/40 portfolio. The longer record says much the same:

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

**From 1963 to 2025 shares carried 89% of the risk of the 60/40.** Shares moved more than twice as much as the bonds, and the two were only loosely linked, so the shares set the course of the whole portfolio. Measured over three-year windows since 1929, their share was above 90% in seven of ten windows. It was lowest, at about 70%, in the early 1980s, when bond prices swung with the record interest rates of those years. Around 2013 it went above 100%, because the bonds moved against the shares and took risk away.

Spreading the money evenly helps less than it seems. With a third in each of stocks, bonds and commodities, shares still carried 64% of the risk. To give each a third of the risk, the weights had to be about 17% in shares, 49% in bonds and 34% in commodities on average. Funds give a similar mix: with an S&P 500 fund, a fund of seven to ten-year Treasuries and a commodity fund from 2016 to 2025, the shares got less than a fifth of the money.

## At the Same Risk, Risk Parity Returned More

A portfolio with that little in shares is safe, but it also earns less. Clifford Asness, Andrea Frazzini and Lasse Pedersen of AQR made the case for borrowing in [Leverage Aversion and Risk Parity](https://www.aqr.com/Insights/Research/Journal-Article/Leverage-Aversion-and-Risk-Parity){:target="_blank"} (Financial Analysts Journal, 2012). Many investors can't or won't borrow, they argued, so they buy riskier assets to reach their return, and those assets end up paying less for each unit of risk than the safe ones. In their data, which goes back to 1926, risk parity beat the traditional portfolios over the long run. With commodities as the third asset and the same risk as the 60/40, the borrowed version pulled ahead in the 1970s and stayed there:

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

**At the same volatility, risk parity returned 10.3% a year and the 60/40 9.1%.** A hundred dollars grew to about $47,000 against $24,000. To reach that risk it held about two dollars in assets for every dollar of its own on average, most of the extra in bonds and commodities, and it paid the Treasury bill rate plus 0.5% a year on what it borrowed.

Without borrowing, risk parity returned 7.8% a year with a volatility of 5.2%, about half that of the 60/40, and its worst fall was 15% against 31%. That is the part of the idea that is simply diversification.

It also earned more per unit of risk than the 60/40, and borrowing kept most of that edge. Still, 63 years of monthly returns can't tell a gap of 1.2 points a year apart from chance, because the difference between the two portfolios swung a lot from year to year.

The worst fall of the borrowed version, 32%, came in 2008, the year Lehman Brothers failed, when commodities fell almost as far as shares. The 60/40 had its worst fall in 1973 and 1974, at 31%.

## After 2012 the 60/40 Pulled Ahead

Over six decades the lead looks like one result, but it came in two stretches, and the years after 2012 went the other way:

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

**From 2013 to 2025 risk parity returned 6.3% a year and the 60/40 9.4%.** Those years came after the AQR paper, so its authors could not have seen them. In 2013 itself, when the Federal Reserve said it might slow its bond purchases and bond yields jumped, shares gained 35% while bonds and commodities both lost money, and risk parity ended the year about flat against a gain of 16% for the 60/40.

The early lead came from commodities. In 1973, the year of the OPEC oil embargo, the commodity basket rose 78% and risk parity 48%, while shares fell 19%.

The second stretch belonged to bonds. In September 1981, with Paul Volcker's Federal Reserve fighting inflation, the ten-year yield reached 15.3%. In the three decades after, as it fell to a few percent, risk parity returned 12.3% a year against 10.7%. By 2012 it held about $1.40 in bonds for every dollar of its own, so every fall in yields counted almost one and a half times.

That large position in bonds is what hurt in 2022, when inflation reached its highest level in four decades and the Federal Reserve raised interest rates quickly. Shares lost 20% and bonds 15% that year. Risk parity lost 22%, more than the 60/40's 18%.

## With Shares and Bonds Alone the Record Is Weak

The AQR paper tested shares and bonds without commodities, and a century of data in more countries is the stricter test for that version. Before the 1980s the bonds that risk parity borrowed for were often the weak part of a portfolio:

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

**From 1910 to 1981 stock-bond risk parity earned less per unit of risk than the 60/40 in 15 of 16 markets.** Bonds were a poor asset to borrow for in those decades. Two world wars and the inflation that came with them ate into their value, and in the 1970s yields rose almost everywhere. Risk parity's worst fall was deeper than that of the 60/40 in every market, and in Italy it reached 78% against 32%.

From 1982 the picture turns around, with risk parity ahead in 12 of 16 markets, in decades when interest rates fell almost everywhere. A test that starts in the 1980s therefore sees mostly the good years. Over the whole span from 1910 to 2020, the lead after 1982 was not enough, and Germany was the only market where risk parity came out ahead.

## Borrowing Costs Decide the Winner

Every result so far assumes borrowing at the bill rate plus 0.5% a year, which only large institutions get. Robert Anderson, Stephen Bianchi and Lisa Goldberg made this point in [Will My Risk Parity Strategy Outperform?](https://econpapers.repec.org/RePEc:taf:ufajxx:v:68:y:2012:i:6:p:75-93){:target="_blank"} (Financial Analysts Journal, 2012). On US data from 1926 to 2010, risk parity with borrowing came out ahead without costs. Once they counted trading costs, which borrowing makes larger, it ended behind the 60/40. Borrowing costs mattered even more than trading here, because risk parity borrowed about a dollar for every dollar it owned:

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

**With borrowing just above 1.5 percentage points over the bill rate, risk parity returned no more than the 60/40.** Each half point added to the cost took about half a point a year off its return. Trading cost less: without any costs at all it would have returned 11.0% a year.

The commodities carry the second trap. The basket is an average of World Bank prices plus the bill rate, which no investor could buy as such, and futures, the way most funds hold commodities, have often earned less than the price change when the next contract cost more than the expiring one. Leave the commodities out and the lead goes with them: risk parity of shares and bonds alone returned 8.0% a year from 1963 to 2025 at the same risk, against 9.1% for the 60/40. So the whole gain came from the commodities, and from a price index rather than from a fund anyone held.

## What This Means for a Portfolio Allocation

I would take two things from the record. The first is the measurement Qian started with: a portfolio's money and its risk are two different splits, and a 60/40 portfolio is mostly a bet on shares. That held in every period here, and it is worth showing next to the weights in any allocation report, along with what the bonds and other assets add to the risk.

The second is that the extra return of risk parity was a return on borrowed bonds and on commodities, and it depended on the period. It won by a margin that could be chance over six decades, lost after the idea was published, and lost in nearly every market before 1982 without commodities. A stress test for a risk parity portfolio should therefore include a year like 2022, when shares and bonds fell together while inflation rose, applied to the bond position at its full size with borrowing, and a rise in the cost of that borrowing.

What would change my mind is a clear lead per unit of risk at realistic borrowing costs in the years after 2012, in more markets than the United States. Without that, I would use risk parity as a way to measure and spread risk, and leave the higher return out of the plan.

### Data and method

**Source:** monthly returns of the US stock market and one-month Treasury bills from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, the ten-year Treasury yield from [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"} and the monthly prices of 20 commodities from the [World Bank's Pink Sheet](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, all to 31 December 2025. The yearly returns of shares, long-term government bonds and bills in 16 markets come from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (R6), which ends in 2020.

**How the series is built:** French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The bond return is that of a ten-year Treasury bond bought at par each month at Shiller's yield, which is a monthly average. The commodities are crude oil, natural gas, gold, silver, platinum, five base metals and tin, maize, wheat, soybeans, soybean oil, sugar, coffee, cocoa, cotton and beef, with the monthly average price of each, combined as a geometric average of their price changes, as the old CRB index did, plus the bill rate earned on the money a futures position leaves free.

**What I did to it:** each month risk parity sets the weights at which every asset adds the same share of the volatility over the past 36 months, the equal risk contribution portfolio of Maillard, Roncalli and Teïletche (2010). The test starts in February 1963, after the first 36 months of commodity data. The same-risk version scales those weights to a volatility target of 8.8% a year, at most three times its money, which gives it the volatility of the 60/40 over the whole period. That level is set with hindsight, as in the AQR paper, but the weights and the scaling of each month use only data that was known then. All portfolios are rebalanced monthly, every dollar traded costs 0.1% and borrowing costs the bill rate plus 0.5% a year. Weights from the volatility of each asset alone, without the correlations, give almost the same result. For the 16 markets the weights use the past ten years, returns are in local currency, and years without data, mostly around the world wars, are left out. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes and inflation. Monthly average prices make bonds and commodities look a little calmer than they were from day to day, which gives them a little more weight in risk parity. Few investors could borrow at these costs before the 1980s, and commodity futures were not widely traded before the 1970s.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Edward Qian, [Risk Parity Portfolios: Efficient Portfolios Through True Diversification](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (PanAgora, 2005), the paper that named the idea. Clifford Asness, Andrea Frazzini and Lasse Pedersen, [Leverage Aversion and Risk Parity](https://www.aqr.com/Insights/Research/Journal-Article/Leverage-Aversion-and-Risk-Parity){:target="_blank"} (Financial Analysts Journal, 2012), the case for borrowing. Robert Anderson, Stephen Bianchi and Lisa Goldberg, [Will My Risk Parity Strategy Outperform?](https://econpapers.repec.org/RePEc:taf:ufajxx:v:68:y:2012:i:6:p:75-93){:target="_blank"} (Financial Analysts Journal, 2012), on what costs and periods do to it.

{% include ft-charts-script.html %}
