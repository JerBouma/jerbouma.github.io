---
title: "Do Stock Returns Revert to the Mean? 1871 to 2025"
seo_title: "Mean Reversion in Stock Returns: 150 Years of Data"
date: 2028-10-10 15:00:00 +0200
last_modified_at: 2027-06-10
permalink: /articles/stock-returns-mean-reversion
excerpt: "Over ten years, US shares swung less than a string of independent years would, which looks like mean reversion. But all of it came before 1946, and about one in eight random histories of the same length looks just as mean-reverting."
description: "Do stock returns revert to the mean? Tested on US shares from 1871 to 2025 and 16 markets: ten-year returns varied less than independent years would give, but only before 1946, and chance can produce as much."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "If bad years are made up for later, shares are less risky over a decade than their yearly swings suggest. Over 155 years of US data, that case is weaker than it looks."
key_points:
  - "Over ten-year holding periods, the yearly return on US shares after inflation varied about a sixth less than it would have if every year stood on its own."
  - "All of that came before 1946, a period that includes the Great Depression. After the war, US ten-year returns varied slightly more than independent years would give."
  - "About one in eight random histories of the same 155 years looks just as mean-reverting, so the US result could simply be chance."
cover:
  image: /assets/images/articles/stock-returns-mean-reversion/cover.jpg
  alt: "Painting of a calm, shallow sea at low tide under a grey sky, with a pale chalk cliff on the right, small figures on the wet sand and sunlight reflected in the water."
  credit: "Low Tide at Pourville, near Dieppe, Claude Monet, 1882, public domain (Cleveland Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Low_Tide_at_Pourville,_near_Dieppe.jpg"
  position: "50% 55%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Shares swing a lot from one year to the next. From 1871 to 2025 the yearly return on US shares after inflation was typically about 18 percentage points above or below its average. Over a decade, good and bad years partly cancel out, so the average return per year is far less uncertain, and that holds even if every year is independent of the one before.

The question is whether more than that happens. Do stock returns revert to the mean, so that a bad stretch makes a good one more likely? In the US data it looks that way at first, as ten-year returns varied less than independent years would give. But all of that comes from the years before 1946, up to the end of the Second World War. Also, about one in eight random histories of the same length looks just as mean-reverting, although in those no year has anything to do with the one before.

This matters because long-horizon risk models for pensions and insurance scale one-year risk to ten years with the square-root-of-time rule. It multiplies one-year risk by the square root of ten and assumes independent years. I use Robert Shiller's monthly US stock market data from 1871 to 2025 and the yearly returns of 16 markets in the Jordà-Schularick-Taylor Macrohistory Database, 1870 to 2020.

## Ten-Year Returns Varied Less Than Independent Years Allow

The idea was tested in 1988 by James Poterba and Lawrence Summers in [Mean Reversion in Stock Prices: Evidence and Implications](https://doi.org/10.1016/0304-405X(88)90021-9){:target="_blank"} (Journal of Financial Economics, 1988). On US returns from 1871 to 1986 and on 17 other markets they found that part of the swings in prices was temporary.

The spread of the return per year is how far it typically lands from its average. If every year is independent, which is called a random walk, that spread shrinks with the square root of the holding period: over ten years it is the one-year spread divided by about 3.2. If prices drift back toward a trend, it shrinks faster. That is what US shares did:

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

**Over ten years the return per year varied by about 4.8%, where independent years would give 5.7%, so about a sixth less.** The variance ratio, which the rest of this article uses, puts this in one number: variance is the spread squared, and the ratio divides the variance of ten-year returns by what independent years would give. A ratio of 1 means no mean reversion and a ratio below 1 points to some. For US shares over ten years it was 0.70.

## A Bad Decade Tended to Come Before a Better One

Eugene Fama and Kenneth French came at the question from the other side in [Permanent and Temporary Components of Stock Prices](https://doi.org/10.1086/261535){:target="_blank"} (Journal of Political Economy, 1988). They asked whether a poor few years were followed by a better few. Over 1871 to 2025 the answer depends on how far you look back:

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

**Over ten years the link was clear: a decade 10 percentage points above average was followed by one about 3.6 points below it.** The past decade explained a little over an eighth of the differences in the next decade's return.

Over the three to five years Fama and French studied, the link was so weak that it could simply be chance. The longer data points the same way as their result, but the effect is much smaller.

## The Pattern Ended After the Second World War

Myung Jig Kim, Charles Nelson and Richard Startz split the US data at the Second World War in [Mean Reversion in Stock Prices? A Reappraisal of the Empirical Evidence](https://doi.org/10.2307/2298009){:target="_blank"} (Review of Economic Studies, 1991), and found the mean reversion only before it. On the longer data the split looks the same:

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

**Before 1946 the ten-year variance ratio was 0.45, less than half of the 1 that independent years give, and from 1946 to 2025 it was 1.10, slightly above 1.** Over ten years there was no mean reversion in US shares after the war.

The years before 1946 include the Great Depression. With dividends and after inflation, US shares lost about three quarters of their value from their peak in September 1929 to the summer of 1932, and by late 1936 they were back above the 1929 peak. One fall and recovery of that size weighs heavily in 75 years of data. That is my reading, as the data shows where the low ratio sits but not why.

## Other Markets Did Not Follow the US Split

To see whether this was only an American story, I ran the same ten-year test on 16 markets, with yearly returns after inflation in each market's own currency, split at the same year:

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

**After the war most markets did show some mean reversion, and the United States was one of the few that did not.** Twelve of the 16 had a ratio below 1 from 1946 to 2020, with Denmark and Germany lowest. Before 1946 the markets were split about evenly between ratios below and above 1.

The evidence from elsewhere is weak, though. With only 75 years of data, a ratio below 1 comes up by chance as well, and the markets move together, so 16 of them are not 16 separate tests.

## Chance Alone Can Look Like Mean Reversion

The first trap is in the measure itself: over long holding periods in a short sample, the variance ratio tends to fall below 1 even when every year is independent. Matthew Richardson showed in [Temporary Components of Stock Prices: A Skeptic's View](https://doi.org/10.1080/07350015.1993.10509948){:target="_blank"} (Journal of Business & Economic Statistics, 1993) that the patterns behind the 1988 papers "should be expected under the null hypothesis of serial independence". In other words, they are what you would expect to see when years are independent. The paper built on earlier work with James Stock in [Drawing Inferences From Statistics Based on Multiyear Asset Returns](https://doi.org/10.1016/0304-405X(89)90086-X){:target="_blank"} (Journal of Financial Economics, 1989).

To see what chance does, I built 5,000 random histories by drawing calendar years from 1872 to 2025 at random, so a year can appear more than once. Each has the same ups and downs within a year, but no link from one year to the next. Chance alone already pushes the ratio below 1 over long holding periods, and US shares went lower still:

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

**About one in eight random histories was at least as mean-reverting over ten years as US shares, so the US result could simply be chance.**

Over 30 years the gap is harder to put down to chance, as only about one random history in a hundred came that low. But 155 years hold only five separate 30-year periods, so I wouldn't build much on it.

The second trap is the overlap. A ten-year return starting in one month shares almost all of its months with the one starting a month later, so 155 years hold only about 15 separate decades. That makes the link between one decade and the next look surer than it is: about one in eleven random histories showed one at least as strong. The same goes for the low ratio before 1946, which random histories of 75 years matched about as often.

## What This Means for a Long-Horizon Risk Model

Over 155 years, US shares were less risky over a decade than the square-root rule says. If that held for the future, a model that scales one-year risk to ten years would expect the return per year over a decade to swing by 5.7%, where US shares showed 4.8%. A pension fund or insurer relying on it would then hold more capital against shares than it needs.

**I don't think the data supports building that in.** About one in eight random histories shows as much, the whole effect sits before 1946, and after the war US ten-year returns varied slightly more than independent years would give. Other markets also split differently. For US shares, I would keep independent years and the square-root rule as the central case, and mean reversion is better kept as a scenario to test.

The things to watch are the variance ratio of your own market over long rolling windows and the valuation measures through which any mean reversion would have to work, such as CAPE (the price divided by ten years of average earnings) and the dividend yield. All figures here are after inflation and before costs and taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity after inflation for 16 countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are the average of the daily closes in each month, and the real total return price reinvests dividends and is deflated with the consumer price index. The Macrohistory returns include dividends and are deflated with each country's consumer prices, in local currency.

**What I did to it:** all returns are log returns. For the US, k-year returns run from every month to the same month k years later, so they overlap. The variance ratio divides the variance of k-year returns by k times the variance of one-year returns. I use one year rather than one month as the base because monthly averages of daily prices make neighbouring monthly returns move together, which would distort a ratio built on monthly returns. The Fama-French slopes are least-squares fits with Newey-West standard errors over as many lags as the horizon has months; the ten-year slope has a t-statistic of -3.3, those at three to five years -1.3 to -1.1. The random walks draw whole calendar years of monthly returns from 1872 to 2025 with replacement (seed 1988): 5,000 for the variance ratios, 2,000 for the slope, 3,000 for each half of the split. For the 16 markets I used calendar-year returns and only ten-year windows without a missing year, which leaves out Japan's 1946 and 1947.

**Limits:** 155 years hold about 15 separate decades and five separate 30-year periods, so long-horizon estimates are imprecise by construction. Drawing whole years keeps the volatility of each year but not the slow swings in volatility between years. The 16 markets are correlated with each other and start at different dates (1900 for Spain, Switzerland and the Netherlands). No costs or taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same Shiller data tested [how well CAPE predicted ten-year returns](/articles/cape-ratio-predictive-power) and [whether dividend yields predict returns](/articles/dividend-yield-predict-returns).

**Further reading:** James Poterba and Lawrence Summers, [Mean Reversion in Stock Prices: Evidence and Implications](https://doi.org/10.1016/0304-405X(88)90021-9){:target="_blank"} (Journal of Financial Economics, 1988). Andrew Lo and Craig MacKinlay, [Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test](https://doi.org/10.1093/rfs/1.1.41){:target="_blank"} (Review of Financial Studies, 1988). Matthew Richardson, [Temporary Components of Stock Prices: A Skeptic's View](https://doi.org/10.1080/07350015.1993.10509948){:target="_blank"} (Journal of Business & Economic Statistics, 1993).

{% include ft-charts-script.html %}
