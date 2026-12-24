---
title: "Maximum Sharpe Portfolios: One Point Moved Half the Money"
seo_title: "Why Maximum Sharpe Portfolios Are Unstable, Tested Since 1926"
date: 2034-11-28 15:00:00 +0100
last_modified_at: 2034-11-28
permalink: /articles/maximum-sharpe-portfolio-instability
excerpt: "Raise the expected return of long corporate bonds by one percentage point, less than the uncertainty after 40 years of data, and the maximum Sharpe portfolio of six Vanguard funds moved half its money. Its Sharpe ratio fell by only 5%, because many very different mixes were almost equally good."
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
  - "One percentage point more in the expected return of long corporate bonds, less than its own uncertainty after almost 40 years, moved half of a six-fund maximum Sharpe portfolio, out of long Treasuries and high yield bonds."
  - "The new portfolio's Sharpe ratio on the original estimates was only 5% lower, and four in five portfolios from 500 resampled histories came within a tenth of the best one: many different mixes were almost equally good."
  - "Re-estimated every December on five years of data, the portfolio moved a third of its money a year. With a century of US data the same one-point test still moved up to 90% of it."
cover:
  image: /assets/images/articles/maximum-sharpe-portfolio-instability/cover.jpg
  alt: "A painting of a boy in a brown coat at a green table, his hands holding two playing cards over a row of cards he has stood on their edges, with coins and a loose card on the table."
  credit: "Jean-Baptiste-Siméon Chardin, The House of Cards (Boy Playing with Cards), about 1740, Uffizi, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Chardin,_Jean-Baptiste-Sim%C3%A9on,_Boy_Playing_with_Cards.jpg"
  position: "50% 50%"
  creator: "Jean-Baptiste-Siméon Chardin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Estimated on monthly returns from June 1986 to December 2025, the long-only maximum Sharpe portfolio of six Vanguard funds held 27% in US large caps, 28% in long Treasuries and 44% in high yield bonds. Raise the expected return of long corporate bonds by one percentage point a year, less than the uncertainty in that estimate after almost 40 years, and half the money moves: Treasuries drop to nothing and corporate bonds take 49%.

Why are maximum Sharpe portfolios so unstable? Because near the top of the efficient frontier many very different mixes are almost equally good, so a small change in the inputs is enough to pick another one. The portfolio after that one-point change had a Sharpe ratio only 5% below the original, measured on the original estimates. With the true expected returns and risks the optimiser finds the best mix, as the textbook says, and nothing here questions that spreading money over assets lowers risk. What I test is what happens to the weights when those inputs are estimated, which they always are. That matters for anyone who rebalances to an optimiser's output, because a jump in the weights is a trade. I use six Vanguard funds covering US and international shares, Treasuries, corporate bonds and high yield from 1986 to 2025, and Kenneth French's US size and value portfolios from 1926.

## One Point Moved Half the Portfolio

Harry Markowitz showed in [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (1952) that the best mix of assets depends on their expected returns and on how they move together. The maximum Sharpe portfolio is the mix with the highest expected return above Treasury bills for each unit of risk, measured as volatility. Michael Best and Robert Grauer studied how much its weights depend on the expected returns in [On the Sensitivity of Mean-Variance-Efficient Portfolios to Changes in Asset Means](https://doi.org/10.1093/rfs/4.2.315){:target="_blank"} (1991). Their abstract puts it plainly: "A surprisingly small increase in the mean of just one asset drives half the securities from the portfolio."

I ran a similar test on the six funds. The expected return of each fund is its average return above Treasury bills from 1986 to 2025, and its risk and co-movement come from the same months. No weight may go below zero. Then I moved one fund's expected return up or down by one percentage point a year and left everything else as it was.

For the two bond funds and high yield, one point was enough to reshuffle the portfolio:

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

**One point more for long corporate bonds moved about half of the portfolio, and one point less for high yield moved 44%.** I measure the share moved as the part of the money that changes hands between the two portfolios. The whole Treasury holding went to corporate bonds, its close substitute: the two had a correlation of 0.86, so the optimiser treats them almost as one asset and gives the weight to whichever looks a little better. The rest of the new corporate bond holding came out of high yield. Small caps and international shares sat at zero and stayed there, because one point was not enough to bring them in.

That point is small next to what the data can tell. After almost 40 years, the expected return of long corporate bonds is uncertain by about 1.5 percentage points either way, and that of US large caps by about 2.4 points. The optimiser takes each estimate as exact.

## The Sharpe Ratio Hardly Changed

Best and Grauer found a second thing, and it explains why this happens: "the portfolio's expected return and standard deviation are virtually unchanged". The same holds here. The portfolio after the one-point change for corporate bonds had a Sharpe ratio of 0.63 on the original estimates, against 0.66 for the original portfolio, about 5% less for half the money in other funds.

Richard Michaud, who called this [the Markowitz optimization enigma](https://doi.org/10.2469/faj.v45.n1.31){:target="_blank"} in 1989, later proposed to resample: simulate many histories that could have happened instead and find the optimal portfolio of each. I drew 500 such histories of 475 months from the actual months and measured every portfolio found with the estimates of the real one:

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

**In the typical history more than a quarter of the money sat in other funds, while four in five portfolios came within a tenth of the best Sharpe ratio.** In nine of ten draws the weight in high yield bonds lay somewhere between nothing and about four fifths, and the weight in long Treasuries between nothing and about half. This is what a flat top of the frontier means. When many mixes are almost equally good on the estimates, the noise in the data decides which one the optimiser picks.

Michaud's answer is to hold the average of all those portfolios. Here it kept the original's shape, about 29% in US large caps, 24% in long Treasuries and 40% in high yield, but with a little in every fund.

## Expected Returns Did the Damage

Vijay Chopra and William Ziemba compared how errors in each input change the optimal portfolio in [The Effect of Errors in Means, Variances, and Covariances on Optimal Portfolio Choice](https://doi.org/10.3905/jpm.1993.409440){:target="_blank"} (1993). To make that comparison fair on the funds, I moved each input by a typical estimation error: how far its estimate could easily be off by chance, which is much smaller for a volatility than for an expected return.

An error of that size in an expected return moved the portfolio far more than the same error in a volatility:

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

**An ordinary error in one expected return moved about a fifth of the portfolio on average, and the same kind of error in a volatility moved less than 2%.** A volatility can be measured well from 40 years of monthly returns. An expected return cannot: the 8.4% a year that US large caps earned above Treasury bills could easily have been 6% or 11% with a different run of luck. The optimiser leans on exactly the input it knows least about, which is why a portfolio that needs no expected returns, the [minimum variance portfolio](/articles/minimum-variance-portfolio), is far steadier.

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

**From one December to the next, the maximum Sharpe portfolio moved a third of its money on average, and its largest holding changed in more than half of the years.** At the end of 2007 it held about 60% in international shares, after five strong years abroad. A year later, after the collapse of Lehman Brothers turned the slide into a financial crisis, it held 95% in long Treasuries. And from December 2022, after a year in which rising rates sank bonds and shares together, it held only US large caps. Each portfolio was a fair summary of the five years before it.

The minimum variance portfolio moved about a ninth of its money a year. It changed too, because risk changes, but it did not swing between whole asset classes on a few years of returns. How these swings play out after trading costs, against simply splitting the money equally, is the subject of [the 1/N portfolio against optimisation](/articles/1-n-portfolio-vs-mean-variance).

## A Century of Data Did Not Settle It

More data should calm the weights, and it does, but slowly. With ten years in each window instead of five, the portfolio still moved about a fifth of its money a year, and with twenty years about an eighth. On the five-year windows, a cap of 40% on any one fund brought it from a third to about a quarter.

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

**With data from 1926 to 2025, one point more for small companies between growth and value moved 90% of the portfolio, at a cost of about 4% of its Sharpe ratio.** The estimate held 58% in small value and 42% in large growth shares. The six portfolios all hold US shares and move closely together, so they are even closer substitutes than the funds, and a century still leaves each expected return uncertain by about two percentage points.

The funds have a trap of their own. High yield bonds trade less often than shares, so their monthly prices move more smoothly than their value does, and a fund's returns from one month carry over into the next. That makes their volatility look lower than it is. It helps explain why both optimisers liked them, and why the minimum variance portfolio of the whole period held about 72% in high yield. Any optimiser that uses risk from monthly prices of thinly traded assets, such as credit, property or private equity, inherits the same flaw.

The share moved says nothing by itself about returns. A swing from one portfolio to an almost equally good one costs trading and very little expected return. It does make the portfolio hard to defend, because it changes this much on a point nobody can measure, which is a weak base for a mandate or an investment committee.

## What This Means for an Optimised Allocation

The maximum Sharpe portfolio is the right answer to the question Markowitz asked, and on the estimates the mix of funds did better than any one of them: a Sharpe ratio of 0.66, against about 0.55 for the best single fund. The instability comes from the inputs. Near the top of the frontier many mixes are almost equally good, so the optimiser's pick depends on expected returns that even 40 or 100 years of data cannot pin down to within a point or two.

For a professional I would take a few things from this. Before trading on an optimiser's weights, move each expected return by a point and see how much of the portfolio moves. If half of it does, the weights are a guess and should be presented as one. Report a range of weights or a resampled average rather than a single portfolio, and judge a new allocation by its Sharpe ratio on the old estimates, not by how different its weights look. And keep expected returns from doing all the work, with limits on each weight, with a minimum variance objective that needs none, or with expected returns that start from market weights rather than from a few years of history.

### Data and method

**Source:** monthly total returns, with dividends reinvested, of six Vanguard funds from Yahoo Finance: 500 Index (VFINX), Small-Cap Index (NAESX), International Growth (VWIGX), Long-Term Treasury (VUSTX), Long-Term Investment-Grade (VWESX) and High-Yield Corporate (VWEHX), June 1986 to December 2025. The one-month Treasury bill rate and the six US portfolios formed on size and book-to-market, value-weighted, July 1926 to December 2025, from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}.

**How the series is built:** the fund returns are the changes in the adjusted closing price at each month end. Some of the funds are actively managed, so they stand in for asset classes and are not indices themselves. French's six portfolios split NYSE, AMEX and Nasdaq shares every June at the median NYSE market value and at the 30th and 70th percentiles of book-to-market.

**What I did to it:** expected returns are average monthly returns above the Treasury bill rate times 12, and the covariance is the sample covariance times 12. The maximum Sharpe and minimum variance portfolios are long only and fully invested. The share moved between two portfolios is half the sum of the absolute differences in weight. The one-point test moves one expected return by one percentage point a year, keeping all other inputs. A standard error is the volatility over the square root of the number of years for an expected return (1.1 to 3.2 percentage points for the funds) and about the volatility over the square root of twice the number of months for a volatility. The resampling draws 475 months with replacement 500 times (seed 0). The yearly portfolios use the 60, 120 or 240 months up to each December, and the change from one December to the next ignores the drift of weights within the year.

**Limits:** six funds and six portfolios are small sets, and with more assets there are more estimates to get wrong. Monthly prices of high yield bonds are smoothed, which understates their volatility (the autocorrelation of their monthly returns is 0.16). The one-point and resampling tests measure the weights and the Sharpe ratio on the estimates, not returns after the fact, and Best and Grauer's own tests and data differ from mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the fund prices and Kenneth French's data and calculates the maximum Sharpe, minimum variance and resampled weights ([Portfolio docs](/projects/financetoolkit/docs/portfolio)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Richard Michaud, [The Markowitz Optimization Enigma: Is 'Optimized' Optimal?](https://doi.org/10.2469/faj.v45.n1.31){:target="_blank"} (Financial Analysts Journal, 1989). Vijay Chopra and William Ziemba, [The Effect of Errors in Means, Variances, and Covariances on Optimal Portfolio Choice](https://doi.org/10.3905/jpm.1993.409440){:target="_blank"} (Journal of Portfolio Management, 1993). Mark Kritzman, [Are Optimizers Error Maximizers?](https://doi.org/10.3905/jpm.2006.644197){:target="_blank"} (Journal of Portfolio Management, 2006).

{% include ft-charts-script.html %}
