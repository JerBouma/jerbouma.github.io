---
title: "Do Stock Returns Revert to the Mean? 1871 to 2025"
seo_title: "Mean Reversion in Stock Returns: 150 Years of Data"
date: 2027-06-10 15:00:00 +0200
last_modified_at: 2027-06-10
permalink: /articles/stock-returns-mean-reversion
excerpt: "From 1871 to 2025, the variance of ten-year returns on US shares was 30% lower than independent years would give. But about one in eight random walks of the same length shows as much, and from 1946 the pattern was gone."
description: "Mean reversion in stock returns tested on US data from 1871 to 2025 and 16 markets: ten-year variance was 30% below a random walk, all of it before 1946."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "If bad years are made up for later, shares are less risky over a decade than their yearly swings suggest. Over 155 years of US data, that case is weaker than it looks."
key_points:
  - "From 1871 to 2025, the return per year on US shares after inflation varied by 4.8% over ten-year holding periods, where independent years would give 5.7%: a variance ratio of 0.70."
  - "The pattern belonged to 1871 to 1945, with a ratio of 0.45. From 1946 to 2025 it was 1.10, and from 1988 0.96, while 12 of the 15 other markets were below 1 from 1946 to 2020."
  - "11.9% of random walks built from the same 155 years gave a ten-year ratio as low as 0.70, so the mean reversion in the US data could simply be chance."
cover:
  image: /assets/images/articles/stock-returns-mean-reversion/cover.jpg
  alt: "Painting of a calm, shallow sea at low tide under a grey sky, with a pale chalk cliff on the right, small figures on the wet sand and sunlight reflected in the water."
  credit: "Low Tide at Pourville, near Dieppe, Claude Monet, 1882, public domain (Cleveland Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Low_Tide_at_Pourville,_near_Dieppe.jpg"
  position: "50% 55%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1871 to 2025, the yearly return on US shares after inflation had a standard deviation of 18.1%. Measured per year over ten-year holding periods, it was 4.8%. A series of independent years with the same volatility would have given 5.7%.

The average yearly return on shares is less uncertain over a decade than over a single year. That holds even when every year is independent, because good and bad years partly cancel out, and nothing here disputes it. The question is whether more than that happens. Do stock returns revert to the mean, so that a bad period raises the odds of a good one? In US data, ten-year returns did vary less than a random walk allows: their variance was 30% below it. But the pattern sits in the years before 1946, and about one in eight random walks of the same 155 years looks just as mean-reverting.

This matters because the square-root-of-time rule, which scales one-year risk to ten years, assumes independent years, and long-horizon risk models for pensions and insurance lean on it. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025 and the yearly returns of 16 markets in the Jordà-Schularick-Taylor Macrohistory Database, 1870 to 2020.

## Ten-Year Returns Spread Less Than Independent Years Allow

The idea was tested in 1988 in two papers. James Poterba and Lawrence Summers, in [Mean Reversion in Stock Prices: Evidence and Implications](https://doi.org/10.1016/0304-405X(88)90021-9){:target="_blank"} (Journal of Financial Economics, 1988), applied variance ratio tests to US returns from 1871 to 1986 and to 17 other markets from 1957 to 1985. They found returns "negatively autocorrelated over long horizons", with a temporary component behind a large part of the swings in prices.

The logic is the square root of time. If every year is independent, the variance of a ten-year return is ten times that of one year, and the spread of the return per year falls with the square root of ten. If prices drift back toward a trend, long returns vary less than that. The spread per year over holding periods of 1 to 30 years, against what a random walk gives:

{% capture code_spread %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# log of the real total return price: dividends reinvested, after consumer prices
log_price = np.log(shiller["Real Total Return Price"].loc["1871-01":"2025-12"]).to_numpy()

# standard deviation of the return per year over 1 to 30 years, from every month
spread = pd.Series({years: np.std(log_price[12 * years:] - log_price[: -12 * years], ddof=1) / years for years in range(1, 31)})
random_walk = spread[1] / np.sqrt(spread.index.to_numpy())
variance_ratio_ten_years = (spread[10] / random_walk[9]) ** 2
```
{% endcapture %}
{% include ft-chart.html id="mrv-spread" src="/assets/data/article-charts.json" label="Standard deviation of the return per year after inflation of US shares over holding periods of 1 to 30 years against a random walk, 1871 to 2025" code=code_spread mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in December of 1875, 1885, 1895, 1905, 1915, 1925, 1935, 1945, 1955, 1965, 1975, 1985, 1995, 2005, 2015 and 2025?" %}

**Over ten years the return per year varied by 4.8%, against 5.7% for a random walk, so the ten-year variance was 0.70 times what independent years give.** That ratio of the two variances, the variance ratio, is the measure the rest of this article uses: 1 for a random walk, below 1 for mean reversion. The gap widens with the horizon, to 1.5% against 3.3% over 30 years.

In a risk model that difference shows up directly. With a spread of 4.8%, a bad decade (two standard deviations) is about 9.6 points a year below the average, where the square-root rule puts it at 11.5.

## A Bad Decade Came Before a Better One

Eugene Fama and Kenneth French tested the same idea from the other side in [Permanent and Temporary Components of Stock Prices](https://doi.org/10.1086/261535){:target="_blank"} (Journal of Political Economy, 1988). They set the return of the next few years against that of the past few years. For 1926 to 1985 they estimated that predictable variation was "about 40 percent of 3 to 5-year return variances" for small firms and around 25 percent for large firms. The slope of the next k years' return on the past k years', for k from 1 to 10:

{% capture code_slope %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_price = np.log(shiller["Real Total Return Price"].loc["1871-01":"2025-12"])

# the log return of the next k years on that of the past k years, from every month
slopes = {}
for years in range(1, 11):
    future = log_price.shift(-12 * years) - log_price
    past = log_price - log_price.shift(12 * years)
    both = pd.concat([past, future], axis=1).dropna()
    model = sm.OLS(both.iloc[:, 1], sm.add_constant(both.iloc[:, 0])).fit(cov_type="HAC", cov_kwds={"maxlags": 12 * years})
    slopes[years] = {"Slope": model.params.iloc[1], "t-statistic": model.tvalues.iloc[1], "R-squared": model.rsquared}
slopes = pd.DataFrame(slopes).T
```
{% endcapture %}
{% include ft-chart.html id="mrv-slope" src="/assets/data/article-charts.json" label="Slope of the return after inflation of US shares over the next 1 to 10 years on the return over the past 1 to 10 years, 1871 to 2025" code=code_slope mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in December of 1919, 1929, 1939, 1949, 1989, 1999, 2009 and 2019?" %}

**At ten years the slope was -0.36: a past decade 10 percentage points above average went with a next decade 3.6 points below it.** The past decade explained 13.5% of the variation in the next.

At the three to five years Fama and French studied, the 155 years show much less. The slopes were about -0.15 and the past explained about 2% of the next, a link so weak that it could simply be chance. The longer sample keeps the sign of their result and loses most of its size.

## The Pattern Ended in 1946

Myung Jig Kim, Charles Nelson and Richard Startz split the US sample at the Second World War in [Mean Reversion in Stock Prices? A Reappraisal of the Empirical Evidence](https://doi.org/10.2307/2298009){:target="_blank"} (Review of Economic Studies, 1991), and found the mean reversion only in the years before it. Their split on the longer data, with each period measured on its own returns:

{% capture code_split %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_price = np.log(shiller["Real Total Return Price"])


def variance_ratios(path, horizons):
    one_year = np.var(path[12:] - path[:-12], ddof=1)
    return [np.var(path[12 * k:] - path[: -12 * k], ddof=1) / (k * one_year) for k in horizons]


horizons = list(range(1, 16))
periods = {"1871 to 1945": ("1871-01", "1945-12"), "1946 to 2025": ("1946-01", "2025-12"), "1988 to 2025": ("1988-01", "2025-12")}
ratios = pd.DataFrame({label: variance_ratios(log_price.loc[start:end].to_numpy(), horizons) for label, (start, end) in periods.items()}, index=horizons)
```
{% endcapture %}
{% include ft-chart.html id="mrv-split" src="/assets/data/article-charts.json" label="Variance ratio of US stock returns over 1 to 15 years, 1871 to 1945 and 1946 to 2025" code=code_split mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in December of 1925, 1928, 1932, 1935, 1937, 1942 and 1945?" %}

**From 1871 to 1945 the ten-year variance ratio was 0.45, and from 1946 to 2025 it was 1.10.** Before the war the variance of ten-year returns was less than half of what independent years give. After it, the variance was slightly higher, which is the opposite of mean reversion. From 1988, the year the two papers came out, the ratio was 0.96.

The years before 1946 hold the Depression. With dividends and after inflation, shares lost 77% from September 1929 to June 1932, and by November 1936 they were back above the 1929 peak. One fall and recovery of that size does a lot of the work in a 75-year sample. That is my reading, as the data shows where the low ratio sits and says nothing about why.

## Other Markets Reverted After the War, the US Did Not

The same test on 16 markets uses yearly returns after inflation in local currency, from the start of each series to 2020, split at the same year:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly real total returns on equity, used under the database's non-commercial licence
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
equity.index = [int(str(year)[:4]) for year in equity.index]
log_returns = np.log1p(equity)


def ten_year_ratio(returns):
    # ten-year windows only where all ten years are there
    return returns.rolling(10, min_periods=10).sum().dropna().var() / (10 * returns.dropna().var())


markets = pd.DataFrame({
    "1870 to 1945": {country: ten_year_ratio(log_returns[country].loc[:1945]) for country in log_returns.columns},
    "1946 to 2020": {country: ten_year_ratio(log_returns[country].loc[1946:]) for country in log_returns.columns},
}).sort_values("1946 to 2020")
```
{% endcapture %}
{% include ft-chart.html id="mrv-markets" src="/assets/data/article-charts.json" label="Ten-year variance ratio of stock returns after inflation in 16 markets, 1870 to 1945 and 1946 to 2020" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity of the United States, the United Kingdom, Germany, Denmark and Japan in each year from 2001 to 2020?" %}

**From 1946 to 2020, 12 of the 16 markets had a ten-year ratio below 1, with a median of 0.60, and the United States, at 1.10, was among the four highest.** Denmark (0.35), Germany (0.39) and Australia (0.45) were lowest. Before 1946 the median was 0.81, with 9 of the 16 below 1, and the US had one of the lowest ratios at 0.42.

So the split that Kim, Nelson and Startz found for the US doesn't carry over. Outside the US the post-war years show more mean reversion than the pre-war years, and the US post-war record is the exception. A random walk of 75 years gives a ratio of about 0.8, so a median of 0.81 before the war is what chance alone produces, and 0.60 after it is a modest deviation, spread over markets that are themselves correlated.

## A Random Walk of 155 Years Looks Mean-Reverting Too

The first trap is in the measure. A variance ratio from overlapping returns, with the mean estimated from the same sample, falls below 1 on its own when the horizon is long against the sample. Matthew Richardson and James Stock worked out the right distributions in [Drawing Inferences From Statistics Based on Multiyear Asset Returns](https://doi.org/10.1016/0304-405X(89)90086-X){:target="_blank"} (Journal of Financial Economics, 1989). Richardson then showed in [Temporary Components of Stock Prices: A Skeptic's View](https://doi.org/10.1080/07350015.1993.10509948){:target="_blank"} (Journal of Business & Economic Statistics, 1993) that the patterns behind the 1988 papers "should be expected under the null hypothesis of serial independence".

To see what chance does here, I built 5,000 random walks by drawing the 154 calendar years of monthly returns from 1872 to 2025 in random order, with replacement. Each has the same volatility and the same pattern within a year, and no link between years. The US variance ratio against the median random walk, and the spread of the ten-year ratio across the walks:

{% capture code_null %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

log_price = np.log(shiller["Real Total Return Price"].loc["1871-01":"2025-12"]).to_numpy()
horizons = list(range(1, 31))


def variance_ratios(path):
    one_year = np.var(path[12:] - path[:-12], ddof=1)
    return np.array([np.var(path[12 * k:] - path[: -12 * k], ddof=1) / (k * one_year) for k in horizons])


def ten_year_slope(path):
    past = path[120:-120] - path[:-240]
    future = path[240:] - path[120:-120]
    return np.polyfit(past, future, 1)[0]


# random walks: the 154 calendar years of monthly returns from 1872 to 2025, drawn in random order with replacement
monthly = np.diff(log_price)
years = monthly[len(monthly) % 12:].reshape(-1, 12)
rng = np.random.default_rng(1988)


def random_walk():
    return np.concatenate([[0.0], np.cumsum(years[rng.integers(0, len(years), len(years))].ravel())])


actual = variance_ratios(log_price)
walks = np.array([variance_ratios(random_walk()) for _ in range(5000)])
ratios = pd.DataFrame({"US shares": actual, "Median random walk": np.median(walks, axis=0)}, index=horizons)
share_as_low = (walks[:, 9] <= actual[9]).mean()

slopes = np.array([ten_year_slope(random_walk()) for _ in range(2000)])
share_slope_as_low = (slopes <= ten_year_slope(log_price)).mean()
```
{% endcapture %}
{% include ft-chart.html id="mrv-null" src="/assets/data/article-charts.json" label="Variance ratio of US stock returns over 1 to 30 years against the median of 5,000 random walks of the same length, and the ten-year ratio across the random walks, 1871 to 2025" code=code_null mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite index in December 1871 and December 2025, and its average yearly return after inflation over that period?" %}

**11.9% of the random walks gave a ten-year variance ratio at or below the 0.70 of US shares, so this mean reversion could simply be chance.**

The gap at 30 years is harder to put down to chance. The US ratio was 0.22 there, against 0.73 for the median random walk, and 1.2% of the walks came that low. But 155 years hold only five separate 30-year periods, so I wouldn't build much on it.

The second trap is the overlap. The ten-year slope of -0.36 passes the standard test for a real effect easily, but that test is too optimistic here, because the decades overlap and the sample holds few separate ones. In the random walks, 9% of the slopes were at least as steep. The same goes for the split: 9% of random walks of 75 years had a ratio as low as the 0.45 before 1946.

## What This Means for a Long-Horizon Risk Model

Over 155 years, US shares were less risky over a decade than the square-root rule says, by a variance ratio of 0.70. If that held for the future, a model scaling one-year volatility to ten years would overstate the spread of the return per year by about a fifth, and a pension fund or insurer would hold more capital against equity than it needs.

I don't think the data supports building that in. About one in eight random walks of the same length shows as much, the whole effect sits before 1946, and from 1946 to 2025 the variance of US ten-year returns was 10% higher than independent years would give. Next to that, other markets give the opposite split. For US shares, a long-horizon model with independent years, the square-root rule, is the defensible central case, and mean reversion is better kept as a scenario to test.

The series to watch are the variance ratio of your own market over rolling 50-year windows and the valuation measures through which any mean reversion would have to work, such as CAPE and the dividend yield. All of it is after inflation and before costs and taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity after inflation for 16 countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are the average of the daily closes in each month, and the real total return price reinvests dividends and is deflated with the consumer price index. The Macrohistory returns include dividends and are deflated with each country's consumer prices, in local currency.

**What I did to it:** all returns are log returns. For the US, k-year returns run from every month to the same month k years later, so they overlap. The variance ratio divides the variance of k-year returns by k times the variance of one-year returns. I use one year rather than one month as the base because monthly averages of daily prices make neighbouring monthly returns move together, which would distort a ratio built on monthly returns. The Fama-French slopes are least-squares fits with Newey-West standard errors over as many lags as the horizon has months; the ten-year slope has a t-statistic of -3.3, those at three to five years -1.3 to -1.1. The random walks draw whole calendar years of monthly returns from 1872 to 2025 with replacement (seed 1988): 5,000 for the variance ratios, 2,000 for the slope, 3,000 for each half of the split. For the 16 markets I used calendar-year returns and only ten-year windows without a missing year, which leaves out Japan's 1946 and 1947.

**Limits:** 155 years hold about 15 separate decades and five separate 30-year periods, so long-horizon estimates are imprecise by construction. Drawing whole years keeps the volatility of each year but not the slow swings in volatility between years. The 16 markets are correlated with each other and start at different dates (1900 for Spain, Switzerland and the Netherlands). No costs or taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same Shiller data tested [how well CAPE predicted ten-year returns](/articles/cape-ratio-predictive-power) and [whether dividend yields predict returns](/articles/dividend-yield-predict-returns).

**Further reading:** James Poterba and Lawrence Summers, [Mean Reversion in Stock Prices: Evidence and Implications](https://doi.org/10.1016/0304-405X(88)90021-9){:target="_blank"} (Journal of Financial Economics, 1988). Andrew Lo and Craig MacKinlay, [Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test](https://doi.org/10.1093/rfs/1.1.41){:target="_blank"} (Review of Financial Studies, 1988). Matthew Richardson, [Temporary Components of Stock Prices: A Skeptic's View](https://doi.org/10.1080/07350015.1993.10509948){:target="_blank"} (Journal of Business & Economic Statistics, 1993).

{% include ft-charts-script.html %}
