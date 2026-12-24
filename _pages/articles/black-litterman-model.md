---
title: "Black-Litterman: Market Weights Beat Historical Averages"
seo_title: "Black-Litterman Model Tested on 49 US Industries Since 1940"
date: 2034-12-12 15:00:00 +0100
last_modified_at: 2034-12-12
permalink: /articles/black-litterman-model
excerpt: "Starting from market weights, as Black and Litterman proposed, forecast the next ten years of 49 US industries better than their past averages. But with those averages as views, the portfolio still crowded into a few industries and trailed the market."
description: "Does the Black-Litterman model work in practice? Tested on 49 US industries since 1940: market weights forecast better than history, but views from history still lost."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Black and Litterman told portfolio managers to start from what the market's own weights imply and then add their views. I tested both halves on 49 US industries: the starting point, and views taken from past returns."
key_points:
  - "The returns implied by market weights missed each industry's next ten years by about a quarter less than its ten-year average, and came closer in most years since 1940."
  - "With those averages as views, the Black-Litterman portfolio held only a handful of industries and earned 8.7% a year from 1990 to 2025 after costs, against 11.1% for the market."
  - "Every industry got a view, and together the views outweighed the market: even at a low confidence almost half of the money moved away from it."
cover:
  image: /assets/images/articles/black-litterman-model/cover.jpg
  alt: "A painting of merchants in black cloaks and tall hats standing in groups under the arcade of the Amsterdam exchange, one in a red cloak in the middle, with the crowded courtyard behind them."
  credit: "Emanuel de Witte, The Courtyard of the Exchange in Amsterdam, 1653, Museum Boijmans Van Beuningen, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_courtyard_of_the_Beurs_in_Amsterdam,_by_Emanuel_de_Witte.jpg"
  position: "50% 50%"
  creator: "Emanuel de Witte"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of December 2025, a portfolio optimiser fed the average returns of 49 US industries over the previous ten years put three quarters of the money in chips and the rest in precious metals and coal. The market itself spread its money far wider, with software and chips the largest at about a fifth each.

Fischer Black and Robert Litterman proposed to start somewhere else: from the returns that would make the market's own weights the best mix, and only then to add the investor's views. I tested both halves on Kenneth French's 49 US industry portfolios from 1926 to 2025. The starting point held up, and as a forecast of the next ten years it missed by about a quarter less than the past averages. But when the views were simply past returns, the portfolio again crowded into a few industries and trailed the market. Holding the market is the textbook default, and spreading money over many industries lowers risk. Nothing here goes against either.

## Past Averages Put the Money in a Few Industries

Harry Markowitz showed in [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (1952) that the best mix of assets depends on their expected returns and on how they move together. A mean-variance optimiser does that sum: it looks for the weights with the highest expected return for the risk taken. Black and Litterman, then at Goldman Sachs, described the trouble with it in practice in [Global Portfolio Optimization](https://doi.org/10.2469/faj.v48.n5.28){:target="_blank"} (1992): fed with historical average returns, an optimiser gives extreme portfolios that few investors would want to hold.

I gave mine the ten-year average return of each industry and allowed no short positions. At the end of 2025 it had almost nothing in common with the market:

{% capture code_weights %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.portfolio import get_mean_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
values = toolkit.performance.get_fama_and_french_portfolio_market_values("industries_49", period="monthly").loc[:"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0)

sample = excess.loc["2016-01":"2025-12"].dropna(axis=1)
expected_returns, covariance = sample.mean() * 12, sample.cov() * 12
market_weights = values.loc["2025-12", sample.columns] / values.loc["2025-12", sample.columns].sum()

optimised = get_mean_variance_weights(expected_returns, covariance, risk_aversion=2.5)
print("Market:", market_weights.sort_values(ascending=False).head(8).round(3).to_dict())
print("Mean-variance on ten-year averages:", optimised[optimised > 0.005].round(3).to_dict())
print("Share away from the market:", round((optimised - market_weights).abs().sum() / 2, 3))
```
{% endcapture %}
{% include ft-chart.html id="blm-weights" src="/assets/data/article-charts.json" label="Weights of 49 US industries in the market and in the mean-variance portfolio of their ten-year average returns, December 2025" code=code_weights mcp="What were the market values of Kenneth French's 49 US industry portfolios at the end of December 2025, and what share of their total did each industry have?" %}

**The optimiser held three industries, and four fifths of its money would have had to change hands to get back to the market.** Each of the three had earned about a quarter a year more than Treasury bills over the decade, and precious metals almost tripled in 2025 alone. The optimiser reads such a decade as the future. But ten years is short for estimating an expected return, and the optimiser treats every gap between two averages as real.

## The Market's Own Forecast Is Far Narrower

Their answer was to turn the optimiser around. Instead of asking which weights the expected returns lead to, ask which expected returns would make the market's weights the best mix. These are called implied returns. An industry that swings with the market as a whole gets a higher one, and an industry that moves on its own a lower one. Guangliang He and Litterman later set out the reasoning in "The Intuition Behind Black-Litterman Model Portfolios" (1999).

The market's implied returns were far closer together than the averages:

{% capture code_implied %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.portfolio import get_black_litterman_returns, get_mean_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
values = toolkit.performance.get_fama_and_french_portfolio_market_values("industries_49", period="monthly").loc[:"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0)

sample = excess.loc["2016-01":"2025-12"].dropna(axis=1)
expected_returns, covariance = sample.mean() * 12, sample.cov() * 12
market_weights = values.loc["2025-12", sample.columns] / values.loc["2025-12", sample.columns].sum()

# no views: the returns at which the market weights are the mean-variance portfolio
implied, _ = get_black_litterman_returns(covariance, market_weights, risk_aversion=2.5, tau=0.05)
comparison = implied.assign(**{"Ten-year average": expected_returns})
print(comparison.sort_values("Ten-year average").round(3))

weights = get_mean_variance_weights(implied["Black-Litterman Return"], covariance, risk_aversion=2.5)
print("Largest difference with the market weights:", round((weights - market_weights).abs().max(), 5))
```
{% endcapture %}
{% include ft-chart.html id="blm-implied" src="/assets/data/article-charts.json" label="Ten-year average return and market-implied return of 49 US industries, December 2025" code=code_implied mcp="What returns do the market weights of Kenneth French's 49 US industry portfolios at the end of December 2025 imply, with a risk aversion of 2.5 and the covariance of their monthly returns above Treasury bills from January 2016 to December 2025?" %}

**The ten-year averages ran from below zero to 27% a year above Treasury bills, while the market weights implied between 2% and 13%.** Precious metals, which averaged 24%, got only 2%, because gold miners move largely on their own and a small industry adds little to the market's risk. Fed back into the optimiser, the implied returns give exactly the market weights, so an investor without views simply holds the market.

## Implied Returns Missed the Next Decade by Less

A starting point is only useful if it is closer to what happens next. Each December from 1940 to 2015, I took both forecasts for every industry and measured how far each was from the industry's average return over the following ten years.

The implied returns came closer in most years, before the paper was published as well as after it:

{% capture code_forecast %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_black_litterman_returns

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
values = toolkit.performance.get_fama_and_french_portfolio_market_values("industries_49", period="monthly").loc[:"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0)

errors = {}
for year in range(1940, 2016):
    sample = excess.loc[f"{year - 9}-01":f"{year}-12"].dropna(axis=1)
    value = values.loc[f"{year}-12", sample.columns].dropna()
    sample = sample[value.index]
    averages, covariance = sample.mean() * 12, sample.cov() * 12
    implied = get_black_litterman_returns(covariance, value / value.sum(), risk_aversion=2.5, tau=0.05)[0]["Implied Return"]
    future = excess.loc[f"{year + 1}-01":f"{year + 10}-12", sample.columns].mean() * 12
    errors[year] = {"Ten-year average": (averages - future).abs().mean(), "Implied": (implied - future).abs().mean()}

errors = pd.DataFrame(errors).T
print(errors.loc[1989:].mean().round(4), "Implied closer:", (errors["Implied"] < errors["Ten-year average"]).loc[1989:].sum(), "of", len(errors.loc[1989:]))
print(errors.loc[:1988].mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="blm-forecast" src="/assets/data/article-charts.json" label="Forecast error of the ten-year average return and of the market-implied return of 49 US industries, 1940 to 2015" code=code_forecast mcp="Give me the yearly returns of Kenneth French's 49 value-weighted US industry portfolios from 1931 to 2025." %}

**For the forecasts made since 1989, the implied returns missed by about 5.5 percentage points a year on average, against 7.5 for the ten-year averages.** Neither forecast could say which industries would do best. The implied returns came closer because they kept the industries close together, so no single industry could be very far off.

## Views From Past Returns Trailed the Market

The second half of the model adds views. A view is the investor's own expected return for an asset, and Black-Litterman blends each one with the implied return, weighted by how confident the investor is, before optimising as before. Here the views are the same ten-year averages, at the model's default confidence. Using past returns as views is common in practice, which is why I test it. A manager with real information is a different case.

Each December from 1989 to 2024 I set three portfolios and held them for a year: the market, the optimiser on the averages, and Black-Litterman with the averages as views. Every trade cost 0.5% of the amount traded.

Both optimised portfolios fell behind the market:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_black_litterman_returns, get_mean_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
values = toolkit.performance.get_fama_and_french_portfolio_market_values("industries_49", period="monthly").loc[:"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0)


def portfolios(year):
    sample = excess.loc[f"{year - 9}-01":f"{year}-12"].dropna(axis=1)
    value = values.loc[f"{year}-12", sample.columns].dropna()
    sample = sample[value.index]
    averages, covariance, market = sample.mean() * 12, sample.cov() * 12, value / value.sum()
    blended = get_black_litterman_returns(covariance, market, views=averages.to_dict(), risk_aversion=2.5, tau=0.05)[0]
    return {
        "Market": market,
        "Mean-variance": get_mean_variance_weights(averages, covariance, risk_aversion=2.5),
        "Black-Litterman": get_mean_variance_weights(blended["Black-Litterman Return"], covariance, risk_aversion=2.5),
    }


growth = {}
for first, last in ((1989, 2024), (1940, 1988)):
    held = {}
    value_of_one = {name: [1.0] for name in ("Market", "Mean-variance", "Black-Litterman")}
    for year in range(first, last + 1):
        for name, target in portfolios(year).items():
            before = held.get(name, target)
            traded = target.sub(before, fill_value=0).abs().sum()
            current, wealth = target.copy(), value_of_one[name][-1] * (1 - 0.005 * traded)
            for month in pd.period_range(f"{year + 1}-01", f"{year + 1}-12", freq="M"):
                monthly = returns.loc[month, current.index].fillna(0)
                grown = (current * (1 + monthly)).sum()
                wealth, current = wealth * grown, current * (1 + monthly) / grown
            value_of_one[name].append(wealth)
            held[name] = current
    growth[first] = pd.DataFrame(value_of_one, index=range(first, last + 2))
    years = last - first + 1
    print(first + 1, last + 1, "value of $1:", growth[first].iloc[-1].round(1).to_dict(), "a year:", (growth[first].iloc[-1] ** (1 / years) - 1).round(4).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="blm-growth" src="/assets/data/article-charts.json" label="Value of $1 in the US market and in two portfolios of 49 industries set each December, 1990 to 2025 and 1941 to 1989" code=code_growth mcp="Give me the yearly US market excess return (Mkt-RF) and risk-free rate (RF) of Kenneth French's data library from 1941 to 2025." %}

**With the averages as views, Black-Litterman earned 8.7% a year after costs from 1990 to 2025, against 11.1% for the market.** It even did a little worse than the plain optimiser it was meant to fix. Both held only a handful of industries at a time, which carries risk that spreading the money would have removed, without a higher return to pay for it. That is what the textbook expects, and the decades from 1941 to 1989 show the same order.

## Many Weak Views Still Moved Much of the Money

By default the model treats each view as about as uncertain as the implied return it is blended with. With one view, that puts the expected return about halfway between the two. Here every one of the 49 industries had a view, and together they outweighed the market.

Even a small confidence in each view took the portfolio far from the market:

{% capture code_confidence %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.portfolio import get_black_litterman_returns, get_mean_variance_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
values = toolkit.performance.get_fama_and_french_portfolio_market_values("industries_49", period="monthly").loc[:"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0)

sample = excess.loc["2016-01":"2025-12"].dropna(axis=1)
expected_returns, covariance = sample.mean() * 12, sample.cov() * 12
market_weights = values.loc["2025-12", sample.columns] / values.loc["2025-12", sample.columns].sum()

for confidence in (0.05, 0.1, 0.25, 0.5, 0.75):
    confidences = {industry: confidence for industry in expected_returns.index}
    blended, _ = get_black_litterman_returns(covariance, market_weights, views=expected_returns.to_dict(), view_confidences=confidences, risk_aversion=2.5, tau=0.05)
    weights = get_mean_variance_weights(blended["Black-Litterman Return"], covariance, risk_aversion=2.5)
    away = (weights - market_weights).abs().sum() / 2
    print(confidence, "share away from the market:", round(away, 3), "industries above 0.5%:", int((weights > 0.005).sum()))
```
{% endcapture %}
{% include ft-chart.html id="blm-confidence" src="/assets/data/article-charts.json" label="Share of the Black-Litterman portfolio of 49 US industries away from the market weights, by confidence in the views, December 2025" code=code_confidence mcp="What are the Black-Litterman returns of Kenneth French's 49 US industry portfolios at their market weights of December 2025, with each industry's average return above Treasury bills from January 2016 to December 2025 as its view, with a view confidence of 0.05 and of 0.5?" %}

**At the default confidence about three quarters of the portfolio moved away from the market, and at a confidence of 5% still almost half.** Each view is weak on its own, but they all point the same way, and the optimiser adds them up. A lower confidence narrowed the gap with the market's return in both periods without closing it, and the trading costs were not what decided it.

The test has limits of its own. Black and Litterman had a few asset classes in mind, such as global bonds, shares and currencies with views on a handful of markets, not 49 industries with a view on each. And the implied returns depend on how much risk the investor is assumed to accept, so a different choice scales all of them up or down.

## What This Means for a Strategic Allocation

The starting point of Black-Litterman held up. On 49 US industries, the returns implied by market weights were closer to the next decade than the past averages in most years since 1940. They did not predict which industries would win, and they came closer because they kept the industries close together.

The rest depends on the views, and the model cannot make them better than they are. Past averages used as views took the portfolio back to a few industries and cost it more than two percentage points a year against the market. When a model needs expected returns, I would start from market weights and add views only where there is information the market does not already hold, and keep them few. Before trading, measure how much of the portfolio the views moved away from the market, and ask whether that much confidence is earned.

### Data and method

**Source:** the monthly value-weighted returns of the 49 US industry portfolios, the number of firms and the average firm size in each, and the one-month Treasury bill rate (RF) and US market (Mkt-RF) of the Fama/French factor file, July 1926 to December 2025, from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}.

**How the series is built:** the 49 industries group every NYSE, AMEX and Nasdaq share by its SIC code each June, weighted by market value. An industry's market value is French's number of firms times their average size, which he measures at the end of the month before; weighted by these values, the 49 industries give back French's market return almost exactly (a correlation of 0.9998). Some industries start later (Candy and soda, Healthcare, Software, Defense, Precious metals and a few more) and enter once they have ten years of returns.

**What I did to it:** each December the expected returns are the average monthly returns above the Treasury bill rate of the 120 months up to that month, times 12, and the covariance the sample covariance of the same months times 12. Market weights are the market values at the end of that December. The implied returns are the risk aversion of 2.5 times the covariance times the market weights. The Black-Litterman returns blend them with one absolute view per industry, its ten-year average, with tau at 0.05 and each view's uncertainty 0.05 times its variance (Idzorek's 50% confidence), or scaled by (1 - c) / c at confidence c. All portfolios maximise the expected return minus 1.25 times the variance, long only and fully invested. They are set each December, held for the next year while the weights drift, and every trade costs 0.5% of the amount traded. The forecast error is the average absolute gap across industries between a forecast and the next ten years' average return above Treasury bills; the last forecasts, of December 2015, are checked against 2016 to 2025. The share away from the market is half the sum of the absolute differences in weight.

**Limits:** industries within one stock market are close substitutes and move together, which makes the optimiser's weights extreme; Black and Litterman worked with a few asset classes across countries. The views here come from past returns only, so the test says nothing about views with real information. The risk aversion of 2.5 is a common choice, not an estimate, and the results use one window length (ten years).

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors and calculates the Black-Litterman returns and the mean-variance weights ([Portfolio docs](/projects/financetoolkit/docs/portfolio)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Fischer Black and Robert Litterman, [Asset Allocation: Combining Investor Views with Market Equilibrium](https://doi.org/10.3905/jfi.1991.408013){:target="_blank"} (Journal of Fixed Income, 1991). Michael Best and Robert Grauer, [On the Sensitivity of Mean-Variance-Efficient Portfolios to Changes in Asset Means](https://doi.org/10.1093/rfs/4.2.315){:target="_blank"} (Review of Financial Studies, 1991). Jay Walters, [The Black-Litterman Model in Detail](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1314585){:target="_blank"} (2014).

{% include ft-charts-script.html %}
