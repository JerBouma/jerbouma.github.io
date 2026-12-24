---
title: "Black-Litterman: Market Weights Beat Historical Averages"
seo_title: "Black-Litterman Model Tested on 49 US Industries Since 1940"
date: 2034-12-12 15:00:00 +0100
last_modified_at: 2034-12-12
permalink: /articles/black-litterman-model
excerpt: "The returns implied by market weights missed the next ten years of 49 US industries by about 5.5 percentage points a year, against 7.5 for ten-year averages. Fed those averages as views, the Black-Litterman portfolio still earned 8.7% a year from 1990 to 2025, against 11.1% for the market."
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
  - "The returns implied by market weights missed each industry's next ten years by about 5.5 percentage points a year, against 7.5 for the ten-year average, and came closer in 25 of the 27 years from 1989 to 2015."
  - "With those ten-year averages as views, the Black-Litterman portfolio held about five industries and earned 8.7% a year from 1990 to 2025 after costs, against 11.1% for the market."
  - "Confidence decides how far the views reach: even at 5% in each of 49 views, almost half of the portfolio moved away from the market, and it still trailed the market."
cover:
  image: /assets/images/articles/black-litterman-model/cover.jpg
  alt: "A painting of merchants in black cloaks and tall hats standing in groups under the arcade of the Amsterdam exchange, one in a red cloak in the middle, with the crowded courtyard behind them."
  credit: "Emanuel de Witte, The Courtyard of the Exchange in Amsterdam, 1653, Museum Boijmans Van Beuningen, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_courtyard_of_the_Beurs_in_Amsterdam,_by_Emanuel_de_Witte.jpg"
  position: "50% 50%"
  creator: "Emanuel de Witte"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of December 2025, a mean-variance optimiser fed the average returns of 49 US industries over the ten years before put three quarters of the money in chips, a fifth in precious metals and the rest in coal. The market held 28 of those industries at more than half a percent each, with software and chips the largest at about a fifth each.

Fischer Black and Robert Litterman proposed to start somewhere else: from the returns at which the market's own weights are already the best mix, and only then to add the investor's views. Does that starting point hold up? As a forecast it did. The returns implied by market weights missed each industry's next ten years by about 5.5 percentage points a year, against 7.5 for the ten-year averages. But the model is only as good as its views, and with the averages as views the portfolio again crowded into a few industries and trailed the market after costs. Holding the market is the textbook default, and spreading money over many industries lowers risk. Nothing here goes against either. What I test is the model's starting point, and what happens when the views are simply past returns. I use Kenneth French's 49 US industry portfolios and their market values from 1926 to 2025.

## Ten Years of Averages Picked Three Industries

Harry Markowitz showed in [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (1952) that the best mix of assets depends on their expected returns and on how they move together. Black and Litterman, then at Goldman Sachs, described the trouble with that in practice in [Global Portfolio Optimization](https://doi.org/10.2469/faj.v48.n5.28){:target="_blank"} (1992): fed with historical average returns, an optimiser gives extreme portfolios that few investors would want to hold.

My optimiser takes the mean-variance portfolio that trades expected return against risk at a fixed rate, with a risk aversion of 2.5, a common value for the world market in work on the Black-Litterman model. No weight may go below zero, and the inputs are the monthly returns above Treasury bills of the ten years before.

At the end of 2025 the optimiser and the market had almost nothing in common:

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

**The optimiser held three industries, and four fifths of its money would have had to change hands to get back to the market.** Each of those three had averaged about 24% to 27% a year above Treasury bills over the decade. Precious metals almost tripled in 2025 alone. The optimiser reads such a decade as the future and leans on it as hard as its risk limit allows.

The averages are correct numbers for the decade they cover. But ten years is short for estimating an expected return, and the optimiser treats every gap between two averages as real.

## The Market's Own Forecast Is Far Narrower

Their answer was to turn the optimiser around. Instead of asking which weights the expected returns lead to, ask which expected returns would make the market's weights the best mix. Those implied returns depend on how much each industry moves with the market as a whole: an industry that swings with it earns a higher return in this reckoning, and one that moves on its own a lower one. Guangliang He and Litterman later set out the reasoning in "The Intuition Behind Black-Litterman Model Portfolios" (1999).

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

**The market weights implied returns between 2% and 13% a year above Treasury bills, while the ten-year averages ran from below zero to 27%.** Chips, which averaged 27%, got about 9%. Precious metals, at 24% in the averages, got 2%, because gold miners move largely on their own and a small industry adds little to the market's risk.

Fed back into the same optimiser, these implied returns give exactly the market weights, so an investor without views holds the market.

## Implied Returns Missed the Next Decade by Less

A starting point is only useful if it is closer to what happens next. Each December from 1940 to 2015, I took both forecasts for every industry, its ten-year average and its implied return, and compared them with the industry's average return over the following ten years.

In almost every decade the implied returns came closer:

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

**For the forecasts made from 1989 to 2015, the implied returns missed by about 5.5 percentage points a year on average, against 7.5 for the averages, and they came closer in 25 of those 27 years.** The forecasts made before the paper came out tell the same story. From 1940 to 1988 the implied returns came closer in about three of every four years, with a similar gap between the two.

Neither forecast could say which industries would do best. The implied returns ranked them about as well as chance, and the averages a little worse: the best industries of one decade tended to do slightly worse in the next. The implied returns came closer because they kept the industries much closer together, about a third as spread out as the averages, so no single industry could be as far off.

## Views From History Gave Back the Gain

The second half of the model adds views. Black-Litterman blends each view with the implied return, weighted by how sure the investor is, and then optimises as before. Here the views are the same ten-year averages, at the model's default confidence. Using past returns as views is common in practice, and it is what I test here. A manager with real information is a different case.

I set three portfolios every December from 1989 to 2024 and held each for the next year: the market, the optimiser on the averages, and Black-Litterman with the averages as views. Every trade cost 0.5% of the amount traded.

Set each December, both optimised portfolios fell behind the market:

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

**With the averages as views, Black-Litterman earned 8.7% a year after costs from 1990 to 2025, against 9.7% for the plain optimiser and 11.1% for the market.** A dollar in the market grew to about $44, against $20 in the Black-Litterman portfolio. Both optimised portfolios swung more than the market as well, because they held about three to five industries at a time, and they moved about a third of their money every year.

This is what the textbook expects. A portfolio of a few industries carries risk that spreading the money would have removed, and that risk is not paid for. The second tab, from 1941 to 1989, shows the same order: the market earned about 12% a year and both optimisers less than 9%.

With views from history, Black-Litterman ended up close to the optimiser it was meant to fix.

## Half Confidence Moved Three Quarters of the Money

By default the model treats each view as about as uncertain as the implied return it is blended with. With one view, that puts the expected return about halfway between the two. With 49 views at once, one for every industry, the views together outweigh the market, and the portfolio follows them.

Even a small confidence in 49 views took the portfolio far from the market:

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

**At the default confidence, about three quarters of the portfolio moved away from the market, almost as much as with the averages alone.** At 5% confidence in each view, almost half of it still moved, spread over about 16 industries instead of six. Each view is weak on its own, but they all point the same way, and the optimiser adds them up.

Lower confidence helped without closing the gap. At 5%, the portfolio set each December earned 9.9% a year from 1990 to 2025 after costs, still below the market's 11.1%, and 10.4% from 1941 to 1989 against 12.2%. The trading costs are not what decides it either: before costs, Black-Litterman with the default confidence earned 9.1% a year from 1990.

The test also has limits of its own. Industries are not the asset classes Black and Litterman had in mind: their own examples were global portfolios of bonds, shares and currencies, with a few views on a handful of markets, not one on every asset. And the implied returns lean on the risk aversion. At 2.5 the market's implied return above Treasury bills was about 7% a year at the end of 2025; a different choice scales every implied return up or down.

## What This Means for a Strategic Allocation

The starting point of Black-Litterman held up. On 49 US industries and 76 years of forecasts, the returns implied by market weights were closer to the next decade than the ten-year averages in about four of every five years, both before and after the paper was published. They did not predict which industries would win, and they came closer because they did not spread the industries far apart.

The rest depends on the views, and the model cannot make them better than they are. Past averages used as views took the portfolio back to a few industries and cost more than two percentage points a year against the market from 1990 to 2025. For a professional, I would start from market weights when a model needs expected returns, and give views only where there is information the market weights don't already hold, keeping them few. Before trading, measure how much of the portfolio the views moved away from the market and ask whether that much confidence is earned. In this test, 49 weak views from past returns moved almost half of the money or more, and the portfolio trailed the market in both periods.

### Data and method

**Source:** the monthly value-weighted returns of the 49 US industry portfolios, the number of firms and the average firm size in each, and the one-month Treasury bill rate (RF) and US market (Mkt-RF) of the Fama/French factor file, July 1926 to December 2025, from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}.

**How the series is built:** the 49 industries group every NYSE, AMEX and Nasdaq share by its SIC code each June, weighted by market value. An industry's market value is French's number of firms times their average size, which he measures at the end of the month before; weighted by these values, the 49 industries give back French's market return almost exactly (a correlation of 0.9998). Some industries start later (Candy and soda, Healthcare, Software, Defense, Precious metals and a few more) and enter once they have ten years of returns.

**What I did to it:** each December the expected returns are the average monthly returns above the Treasury bill rate of the 120 months up to that month, times 12, and the covariance the sample covariance of the same months times 12. Market weights are the market values at the end of that December. The implied returns are the risk aversion of 2.5 times the covariance times the market weights. The Black-Litterman returns blend them with one absolute view per industry, its ten-year average, with tau at 0.05 and each view's uncertainty 0.05 times its variance (Idzorek's 50% confidence), or scaled by (1 - c) / c at confidence c. All portfolios maximise the expected return minus 1.25 times the variance, long only and fully invested. They are set each December, held for the next year while the weights drift, and every trade costs 0.5% of the amount traded. The forecast error is the average absolute gap across industries between a forecast and the next ten years' average return above Treasury bills; the last forecasts, of December 2015, are checked against 2016 to 2025. The share away from the market is half the sum of the absolute differences in weight.

**Limits:** industries within one stock market are close substitutes and move together, which makes the optimiser's weights extreme; Black and Litterman worked with a few asset classes across countries. The views here come from past returns only, so the test says nothing about views with real information. The risk aversion of 2.5 is a common choice, not an estimate, and the results use one window length (ten years).

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors and calculates the Black-Litterman returns and the mean-variance weights ([Portfolio docs](/projects/financetoolkit/docs/portfolio)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Fischer Black and Robert Litterman, [Asset Allocation: Combining Investor Views with Market Equilibrium](https://doi.org/10.3905/jfi.1991.408013){:target="_blank"} (Journal of Fixed Income, 1991). Michael Best and Robert Grauer, [On the Sensitivity of Mean-Variance-Efficient Portfolios to Changes in Asset Means](https://doi.org/10.1093/rfs/4.2.315){:target="_blank"} (Review of Financial Studies, 1991). Jay Walters, [The Black-Litterman Model in Detail](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1314585){:target="_blank"} (2014).

{% include ft-charts-script.html %}
