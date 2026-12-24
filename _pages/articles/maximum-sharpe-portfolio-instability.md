---
title: "Maximum Sharpe Portfolios: One Point Moved Half the Money"
seo_title: "Why Maximum Sharpe Portfolios Are Unstable, Tested Since 1926"
date: 2034-11-28 15:00:00 +0100
last_modified_at: 2034-11-28
permalink: /articles/maximum-sharpe-portfolio-instability
excerpt: "Raise the expected return of one bond fund by a single percentage point, less than 40 years of data can pin down, and the maximum Sharpe portfolio of six Vanguard funds moved half its money. The new mix was almost as good as the old one, so the optimiser had little reason to prefer either."
description: "Why are maximum Sharpe portfolios unstable? Tested on six Vanguard funds from 1986 and US portfolios from 1926: one point in one expected return moved half the money."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The maximum Sharpe portfolio is the textbook answer to how to mix assets, but its weights are known to jump when the inputs change a little. I tested how far they jump, and what that costs, on 40 years of fund returns and a century of US shares."
key_points:
  - "One percentage point more in the expected return of long corporate bonds, less than 40 years of data can measure, moved half of a six-fund maximum Sharpe portfolio."
  - "The new mix was almost as good as the old one. Many very different portfolios come close to the best, so small errors in the inputs decide which one the optimiser picks."
  - "Set again every December on five years of data, the portfolio moved a third of its money a year, and even a century of US data did not make it steady."
cover:
  image: /assets/images/articles/maximum-sharpe-portfolio-instability/cover.jpg
  alt: "A painting of a boy in a brown coat at a green table, his hands holding two playing cards over a row of cards he has stood on their edges, with coins and a loose card on the table."
  credit: "Jean-Baptiste-Siméon Chardin, The House of Cards (Boy Playing with Cards), about 1740, Uffizi, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Chardin,_Jean-Baptiste-Sim%C3%A9on,_Boy_Playing_with_Cards.jpg"
  position: "50% 50%"
  creator: "Jean-Baptiste-Siméon Chardin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The maximum Sharpe portfolio is the mix of assets that earns the most return above Treasury bills for each unit of risk. Estimated on monthly returns from June 1986 to December 2025, the version made of six Vanguard funds held about a quarter each in US large caps and long Treasuries and a little under half in high yield bonds. Raise the expected return of long corporate bonds by one percentage point a year, less than 40 years of data can pin down, and half the money moves: the Treasuries go and corporate bonds take their place.

Why are maximum Sharpe portfolios so unstable? Because near the top many very different mixes are almost equally good, so a small change in the inputs is enough to pick another one. With the true expected returns and risks the optimiser finds the best mix, as the textbook says, and spreading money over assets still lowers risk. What I test is what happens when those inputs are estimated, which they always are, and that matters for anyone who rebalances to an optimiser's output, because every jump in the weights is a trade. I use six Vanguard funds covering US and international shares, Treasuries, corporate bonds and high yield from 1986 to 2025, and Kenneth French's US size and value portfolios from 1926.

## One Point Moved Half the Portfolio

Harry Markowitz showed in [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (1952) that the best mix of assets depends on their expected returns and on how they move together. Risk here is volatility, which measures how much a return swings around its average. The expected return above Treasury bills divided by that volatility is the Sharpe ratio, and the maximum Sharpe portfolio is the mix with the highest one. Michael Best and Robert Grauer studied how much its weights depend on the expected returns in [On the Sensitivity of Mean-Variance-Efficient Portfolios to Changes in Asset Means](https://doi.org/10.1093/rfs/4.2.315){:target="_blank"} (1991). Their abstract puts it plainly: "A surprisingly small increase in the mean of just one asset drives half the securities from the portfolio."

I ran a similar test on the six funds. The expected return of each fund is its average return above Treasury bills from 1986 to 2025, and its risk and how it moves with the others come from the same months. No weight may go below zero. Then I moved one fund's expected return up or down by one percentage point a year and left everything else as it was.

For long Treasuries, long corporate bonds and high yield, one point was enough to reshuffle the portfolio:

{% capture code_shift %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.portfolio import get_maximum_sharpe_weights

funds = ["VFINX", "NAESX", "VWIGX", "VUSTX", "VWESX", "VWEHX"]

toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"][funds].loc["1986-06":"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0).dropna()

expected_returns, covariance = excess.mean() * 12, excess.cov() * 12
estimated = get_maximum_sharpe_weights(expected_returns, covariance)
print("As estimated:", estimated.round(3).to_dict())

for fund in funds:
    for change in (0.01, -0.01):
        shifted = expected_returns.copy()
        shifted[fund] += change
        weights = get_maximum_sharpe_weights(shifted, covariance)
        moved = (weights - estimated).abs().sum() / 2
        print(fund, change, weights.round(3).to_dict(), "share moved:", round(moved, 3))

print("Standard error of each expected return:", (excess.std() * 12**0.5 / (len(excess) / 12) ** 0.5).round(4).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="msi-shift" src="/assets/data/article-charts.json" label="Weights of the maximum Sharpe portfolio of six Vanguard funds, as estimated and with one fund's expected return one percentage point higher or lower" code=code_shift mcp="What are the long-only maximum Sharpe weights of VFINX, NAESX, VWIGX, VUSTX, VWESX and VWEHX from monthly returns from June 1986 to December 2025, with the 13-week Treasury bill as the risk-free rate, and the expected return and volatility of each fund?" %}

**One point more for long corporate bonds moved about half of the portfolio.** By the share moved I mean the part of the money that changes hands between the two portfolios. The whole Treasury holding went to corporate bonds: the two funds moved so closely together that the optimiser treats them almost as one asset and gives the weight to whichever looks a little better. One point less for high yield moved almost as much.

That one point is small next to what the data can tell. After almost 40 years, the expected return of long corporate bonds is still uncertain by about one and a half percentage points either way, and the optimiser takes it as exact.

## The Sharpe Ratio Hardly Changed

Best and Grauer found a second thing, and it explains why this happens: "the portfolio's expected return and standard deviation are virtually unchanged". The same holds here. Measured on the original estimates, the portfolio with half its money in other funds had a Sharpe ratio only about 5% lower.

Richard Michaud, who called this [the Markowitz optimization enigma](https://doi.org/10.2469/faj.v45.n1.31){:target="_blank"} in 1989, later proposed to resample: simulate many histories that could have happened instead and find the best portfolio for each. I drew 500 such histories from the actual months and judged every portfolio found by the estimates of the real one:

{% capture code_flat %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_maximum_sharpe_weights, get_resampled_efficient_weights

funds = ["VFINX", "NAESX", "VWIGX", "VUSTX", "VWESX", "VWEHX"]

toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"][funds].loc["1986-06":"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0).dropna()

expected_returns, covariance = excess.mean() * 12, excess.cov() * 12
estimated = get_maximum_sharpe_weights(expected_returns, covariance)

# one maximum Sharpe portfolio for each of 500 histories drawn from the same months
draws = get_resampled_efficient_weights(excess, expected_returns, covariance, periods_per_year=12, objective="maximum_sharpe", resamples=500, resampling="bootstrap", seed=0)


def sharpe(weights):
    return (weights @ expected_returns) / np.sqrt(weights @ covariance @ weights)


moved = draws.apply(lambda weights: (weights - estimated).abs().sum() / 2, axis=1)
sharpes = draws.apply(sharpe, axis=1)
print("Median share moved:", round(moved.median(), 3), "| more than a third moved:", round((moved > 1 / 3).mean(), 3))
print("Within a tenth of the best Sharpe ratio:", round((sharpes >= 0.9 * sharpe(estimated)).mean(), 3))
print("Average (resampled) weights:", draws.mean().round(3).to_dict())
print("Standard deviation of each weight:", draws.std().round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="msi-flat" src="/assets/data/article-charts.json" label="Share of the portfolio moved and Sharpe ratio of 500 maximum Sharpe portfolios from resampled histories of six Vanguard funds" code=code_flat mcp="What are the resampled maximum Sharpe weights of VFINX, NAESX, VWIGX, VUSTX, VWESX and VWEHX from bootstrap draws of monthly returns from June 1986 to December 2025, with the 13-week Treasury bill as the risk-free rate, and how much does each weight vary across the draws?" %}

**In the typical history more than a quarter of the money sat in other funds, yet four in five portfolios came within a tenth of the best Sharpe ratio.** The weight in high yield bonds alone lay anywhere between nothing and about four fifths. When many mixes are almost equally good, the noise in the data decides which one the optimiser picks.

Michaud's answer is to hold the average of all those portfolios, which here kept the shape of the original but put a little in every fund.

## Expected Returns Did the Damage

Vijay Chopra and William Ziemba compared how errors in each input change the optimal portfolio in [The Effect of Errors in Means, Variances, and Covariances on Optimal Portfolio Choice](https://doi.org/10.3905/jpm.1993.409440){:target="_blank"} (1993). I moved each input by a typical estimation error, which is how far its estimate could easily be off by chance.

An error of that size in an expected return moved the portfolio far more than the same kind of error in a volatility:

{% capture code_errors %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_maximum_sharpe_weights

funds = ["VFINX", "NAESX", "VWIGX", "VUSTX", "VWESX", "VWEHX"]

toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"][funds].loc["1986-06":"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0).dropna()

expected_returns, covariance = excess.mean() * 12, excess.cov() * 12
estimated = get_maximum_sharpe_weights(expected_returns, covariance)

volatility = np.sqrt(np.diag(covariance))
error_return = excess.std() * np.sqrt(12) / np.sqrt(len(excess) / 12)
error_volatility = volatility / np.sqrt(2 * len(excess))

for i, fund in enumerate(funds):
    by_return, by_volatility = [], []
    for sign in (1, -1):
        shifted = expected_returns.copy()
        shifted[fund] += sign * error_return[fund]
        by_return.append((get_maximum_sharpe_weights(shifted, covariance) - estimated).abs().sum() / 2)
        scaled = covariance.copy()
        factor = (volatility[i] + sign * error_volatility[i]) / volatility[i]
        scaled.loc[fund, :] *= factor
        scaled.loc[:, fund] *= factor
        by_volatility.append((get_maximum_sharpe_weights(expected_returns, scaled) - estimated).abs().sum() / 2)
    print(fund, "share moved by the expected return:", round(np.mean(by_return), 3), "by the volatility:", round(np.mean(by_volatility), 3))
```
{% endcapture %}
{% include ft-chart.html id="msi-errors" src="/assets/data/article-charts.json" label="Share of the maximum Sharpe portfolio of six Vanguard funds moved by a typical estimation error in one fund's expected return or volatility" code=code_errors mcp="How uncertain are the expected returns of VFINX, NAESX, VWIGX, VUSTX, VWESX and VWEHX estimated from monthly returns from June 1986 to December 2025: what are the standard error and the confidence interval of each?" %}

**A typical error in one expected return moved about a fifth of the portfolio, and the same kind of error in a volatility moved almost nothing.** Forty years of monthly returns measure a volatility well, but not an expected return: the roughly 8% a year that US large caps earned above Treasury bills could easily have been 6% or 11% with a different run of luck. That is why the [minimum variance portfolio](/articles/minimum-variance-portfolio), which needs no expected returns at all, is far steadier.

## Every Year Another Portfolio

In practice an optimiser is run again as new data comes in. I set the weights every December from the five years before, a common choice, and compared them with the year before.

The portfolio rarely looked the same two years running:

{% capture code_rolling %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_maximum_sharpe_weights, get_minimum_variance_weights

funds = ["VFINX", "NAESX", "VWIGX", "VUSTX", "VWESX", "VWEHX"]

toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"][funds].loc["1986-06":"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = returns.sub(rf.loc[returns.index].values, axis=0).dropna()

maximum_sharpe, minimum_variance = {}, {}
for t in range(60, len(excess) + 1):
    if excess.index[t - 1].month == 12:
        window = excess.iloc[t - 60 : t]
        year = excess.index[t - 1].year
        maximum_sharpe[year] = get_maximum_sharpe_weights(window.mean() * 12, window.cov() * 12)
        minimum_variance[year] = get_minimum_variance_weights(window.cov() * 12)

for name, weights in (("Maximum Sharpe", pd.DataFrame(maximum_sharpe).T), ("Minimum variance", pd.DataFrame(minimum_variance).T)):
    moved = (weights.diff().abs().sum(axis=1) / 2).iloc[1:]
    print(name, "share moved a year:", round(moved.mean(), 3))
    print(weights.round(2))
```
{% endcapture %}
{% include ft-chart.html id="msi-rolling" src="/assets/data/article-charts.json" label="Weights of the maximum Sharpe and minimum variance portfolios of six Vanguard funds set each December from the five years before" code=code_rolling mcp="What were the long-only maximum Sharpe weights of VFINX, NAESX, VWIGX, VUSTX, VWESX and VWEHX from monthly returns from January 2003 to December 2007, and from January 2004 to December 2008, with the 13-week Treasury bill as the risk-free rate?" %}

**From one December to the next, the maximum Sharpe portfolio moved a third of its money on average, and its largest holding changed in more than half of the years.** At the end of 2007, after five strong years abroad, it held mostly international shares. A year later, after the collapse of Lehman Brothers turned the slide into a financial crisis, it held almost everything in long Treasuries. And from December 2022, after a year in which rising rates sank bonds and shares together, it held only US large caps. Each portfolio was a fair summary of the five years before it.

The minimum variance portfolio, which looks only at risk, moved about a ninth of its money a year. It did not swing between whole asset classes. How these swings play out after trading costs, against simply splitting the money equally, is the subject of [the 1/N portfolio against optimisation](/articles/1-n-portfolio-vs-mean-variance).

## A Century of Data Did Not Settle It

More data should calm the weights, and it does, but slowly. With twenty years in each window instead of five, the portfolio still moved about an eighth of its money a year.

Kenneth French's six US portfolios, sorted on company size and on value, go back to 1926. Even with almost a century of data, one point on one expected return moved most of the portfolio:

{% capture code_century %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit
from financetoolkit.portfolio import get_maximum_sharpe_weights

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

portfolios = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly").loc[:"2025-12"]
rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"]
excess = portfolios.sub(rf.loc[portfolios.index].values, axis=0).dropna()

expected_returns, covariance = excess.mean() * 12, excess.cov() * 12
estimated = get_maximum_sharpe_weights(expected_returns, covariance)
best = (estimated @ expected_returns) / np.sqrt(estimated @ covariance @ estimated)
print("As estimated:", estimated.round(3).to_dict(), "Sharpe ratio:", round(best, 3))

for portfolio in excess.columns:
    for change in (0.01, -0.01):
        shifted = expected_returns.copy()
        shifted[portfolio] += change
        weights = get_maximum_sharpe_weights(shifted, covariance)
        moved = (weights - estimated).abs().sum() / 2
        loss = 1 - (weights @ expected_returns) / np.sqrt(weights @ covariance @ weights) / best
        print(portfolio, change, "share moved:", round(moved, 3), "Sharpe ratio lost:", round(loss, 3))
```
{% endcapture %}
{% include ft-chart.html id="msi-century" src="/assets/data/article-charts.json" label="Weights of the maximum Sharpe portfolio of six US size and value portfolios, as estimated and with one expected return one percentage point higher or lower" code=code_century mcp="Give me the yearly returns of Kenneth French's six US portfolios formed on size and book-to-market from 1927 to 2025." %}

**With data from 1926 to 2025, one point more for small companies between growth and value moved 90% of the portfolio, and cost only about 4% of its Sharpe ratio.** All six hold US shares and move closely together, so they are even closer substitutes than the funds, and a century of data still leaves each expected return uncertain by about two percentage points.

The funds have a trap of their own. High yield bonds trade less often than shares, so their monthly prices move more smoothly than their value does, which makes their volatility look lower than it is and helps explain why both optimisers liked them. The same flaw affects any thinly traded asset, such as credit, property or private equity.

A swing from one portfolio to an almost equally good one costs trading and very little expected return. It does make the portfolio hard to defend, because it changes this much on a point nobody can measure.

## What This Means for an Optimised Allocation

The maximum Sharpe portfolio is the right answer to the question Markowitz asked, and on the estimates the mix of funds did clearly better than any single fund. The instability comes from the inputs. Near the top many mixes are almost equally good, so the optimiser's pick depends on expected returns that even a century of data cannot pin down to within a point or two. That is my reading of these tests, which cover six funds and six US portfolios.

Before trading on an optimiser's weights, I would move each expected return by a point and see how much of the portfolio moves. If half of it does, the weights are a guess and should be presented as one, as a range or a resampled average. Next to that, limits on each weight, a minimum variance objective or expected returns that start from market weights keep expected returns from doing all the work.

### Data and method

**Source:** monthly total returns, with dividends reinvested, of six Vanguard funds from Yahoo Finance: 500 Index (VFINX), Small-Cap Index (NAESX), International Growth (VWIGX), Long-Term Treasury (VUSTX), Long-Term Investment-Grade (VWESX) and High-Yield Corporate (VWEHX), June 1986 to December 2025. The one-month Treasury bill rate and the six US portfolios formed on size and book-to-market, value-weighted, July 1926 to December 2025, from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}.

**How the series is built:** the fund returns are the changes in the adjusted closing price at each month end. Some of the funds are actively managed, so they stand in for asset classes and are not indices themselves. French's six portfolios split NYSE, AMEX and Nasdaq shares every June at the median NYSE market value and at the 30th and 70th percentiles of book-to-market.

**What I did to it:** expected returns are average monthly returns above the Treasury bill rate times 12, and the covariance is the sample covariance times 12. The maximum Sharpe and minimum variance portfolios are long only and fully invested. The share moved between two portfolios is half the sum of the absolute differences in weight. The one-point test moves one expected return by one percentage point a year, keeping all other inputs. A standard error is the volatility over the square root of the number of years for an expected return (1.1 to 3.2 percentage points for the funds) and about the volatility over the square root of twice the number of months for a volatility. The resampling draws 475 months with replacement 500 times (seed 0). The yearly portfolios use the 60, 120 or 240 months up to each December, and the change from one December to the next ignores the drift of weights within the year. With 120 months the maximum Sharpe portfolio still moved about a fifth of its money a year, and with 240 months about an eighth. On the 60-month windows a cap of 40% on any one fund brought it from a third to about a quarter.

**Limits:** six funds and six portfolios are small sets, and with more assets there are more estimates to get wrong. Monthly prices of high yield bonds are smoothed, which understates their volatility (the autocorrelation of their monthly returns is 0.16). The one-point and resampling tests measure the weights and the Sharpe ratio on the estimates, not returns after the fact, and Best and Grauer's own tests and data differ from mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the fund prices and Kenneth French's data and calculates the maximum Sharpe, minimum variance and resampled weights ([Portfolio docs](/projects/financetoolkit/docs/portfolio)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Richard Michaud, [The Markowitz Optimization Enigma: Is 'Optimized' Optimal?](https://doi.org/10.2469/faj.v45.n1.31){:target="_blank"} (Financial Analysts Journal, 1989). Vijay Chopra and William Ziemba, [The Effect of Errors in Means, Variances, and Covariances on Optimal Portfolio Choice](https://doi.org/10.3905/jpm.1993.409440){:target="_blank"} (Journal of Portfolio Management, 1993). Mark Kritzman, [Are Optimizers Error Maximizers?](https://doi.org/10.3905/jpm.2006.644197){:target="_blank"} (Journal of Portfolio Management, 2006).

{% include ft-charts-script.html %}
