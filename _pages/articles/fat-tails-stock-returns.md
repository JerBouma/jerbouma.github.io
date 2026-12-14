---
title: "Fat Tails in Stock Returns, Tested Since 1928"
seo_title: "Fat Tails in Stock Returns: Five-Sigma Days on the S&P 500"
date: 2027-05-13 15:00:00 +0200
last_modified_at: 2027-05-13
permalink: /articles/fat-tails-stock-returns
excerpt: "From 1928 to 2025 the S&P 500 moved more than five standard deviations on 102 days. A normal distribution expects 0.014 such days over the same period, one in about 7,000 years of trading."
description: "Fat tails in stock returns tested on the S&P 500 from 1928 to 2025: 102 five-sigma days against 0.014 under a normal distribution, the tail index and VaR."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Most risk models start from the bell curve. Benoit Mandelbrot argued in 1963 that markets break it. I tested by how much on 98 years of the S&P 500, and whether his alternative fits better."
key_points:
  - "From 1928 to 2025 the S&P 500 moved more than five standard deviations on 102 days, against 0.014 expected under a normal distribution. Measured against the past year's volatility, 61 such days remained, with at least three in every decade and 10 from 2020 to 2025."
  - "The tail index of daily falls was between 2.3 and 3.3, above the limit of 2 that Mandelbrot's stable distributions require. Yearly returns came close to normal: none of the 98 years was more than three standard deviations from the average."
  - "A one-day 99% Value at Risk built on a normal distribution and the past year's volatility was breached on 495 days, against 244 expected. At 99.9% it was breached 8.5 times as often as it should have been."
cover:
  image: /assets/images/articles/fat-tails-stock-returns/cover.jpg
  alt: "Painting of lightning striking from dark storm clouds over the flat land outside Dordrecht, with its church tower and windmills on the horizon and cattle resting calmly in the foreground."
  credit: "Thunderstorm over Dordrecht, Aelbert Cuyp, 1645, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aelbert_Cuyp_Thunderstorm_over_Dordrecht.jpg"
  position: "50% 45%"
  creator: "Aelbert Cuyp"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From January 1928 to December 2025, the S&P 500 rose or fell by more than five standard deviations on 102 days. A normal distribution, the bell curve under most textbook risk models, expects 0.014 such days over the same 24,616 trading days, or one in about 7,000 years of trading.

How fat are the tails of stock returns, and what do they do to a risk model? The bell curve is a fair guide to an ordinary bad day, but it makes the rare, very bad day look close to impossible. Part of the gap comes from volatility that changes over time. Measured against the past year's volatility, 61 five-sigma days remain, still thousands of times what the bell curve allows. The tails are less extreme than Mandelbrot's own model said, though, and over a year they almost disappear. I use the daily closes of the S&P 500 from 1928 to 2025 and of ten other stock markets from 2000 to 2025. This tests how large the moves of a single day can get. What stocks earn over the long run for that risk is a separate question.

## The S&P 500 Moved More Than Five Standard Deviations on 102 Days

Benoit Mandelbrot made the case in [The Variation of Certain Speculative Prices](https://doi.org/10.1086/294632){:target="_blank"} (Journal of Business, 1963). Cotton prices, he showed, had far more large changes than a normal distribution allows. Eugene Fama found the same in the daily returns of the 30 Dow Jones stocks in [The Behavior of Stock-Market Prices](https://doi.org/10.1086/294743){:target="_blank"} (Journal of Business, 1965). The simplest test is to count. One standard deviation of the S&P 500's daily return was 1.19% from 1928 to 2025. The number of days beyond two to ten of them, next to what a normal distribution and a Student t distribution (a bell curve with fatter tails) expect:

{% capture code_tails %}
```python
# pip install financetoolkit
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()

# each day's return in standard deviations of all daily returns from 1928 to 2025
mean, sd = sp500.mean(), sp500.std()
z = (sp500 - mean) / sd
days = len(sp500)

# a Student t distribution fitted to the same returns
df, loc, scale = stats.t.fit(sp500)

tails = pd.DataFrame({
    "S&P 500": {k: (z.abs() > k).sum() for k in range(2, 11)},
    "Normal distribution": {k: days * 2 * stats.norm.sf(k) for k in range(2, 11)},
    "Student t": {k: days * (stats.t.sf(mean + k * sd, df, loc, scale) + stats.t.cdf(mean - k * sd, df, loc, scale)) for k in range(2, 11)},
})
excess_kurtosis = stats.kurtosis(sp500)
```
{% endcapture %}
{% include ft-chart.html id="fat-tails" src="/assets/data/article-charts.json" label="Number of days the S&P 500 moved more than 2 to 10 standard deviations, against a normal and a Student t distribution, 1928 to 2025" code=code_tails mcp="What were the excess kurtosis and the Hill tail index of the daily returns of the S&P 500 ^GSPC from January 1928 to December 2025?" %}

**The S&P 500 moved more than five standard deviations on 102 days, 50 falls and 52 rises, where a normal distribution expects 0.014.** At two standard deviations the bell curve is about right, with 1,148 days against 1,120 expected. Further out the gap opens fast, and six days even went beyond ten. The largest was Black Monday, 19 October 1987, a fall of 20.5% or 17.2 standard deviations.

The bell curve also gets the quiet days wrong. On 57% of days the index moved less than half a standard deviation, against 38% for a normal distribution, so there are more very calm days as well as more extreme ones. The excess kurtosis sums this up in one number, which is zero for a normal distribution and was 17.3 here.

The Student t distribution, fitted to the same returns, has the opposite problem. It expects 130 days beyond five standard deviations and 23 beyond ten, more than happened. One fixed distribution has to cover both the 1930s and the 1960s, and that points to where much of the fat tail comes from.

## Measured Against Its Own Year, Five-Sigma Days Came in Every Decade

A standard deviation measured over 98 years mixes calm decades with wild ones. A risk model measures a day against the volatility of its own time, for example the standard deviation of the past 250 trading days. Counted that way, by decade:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()


def decade(year):
    return "1928 to 1929" if year < 1930 else "2020 to 2025" if year >= 2020 else f"{year // 10 * 10}s"


# against the standard deviation of 1928 to 2025, and against that of the 250 trading days before each day
whole_period = (sp500 - sp500.mean()) / sp500.std()
past_year = (sp500 / sp500.rolling(250).std().shift(1)).dropna()

five_sigma_days = {
    "Against 1928 to 2025": (whole_period.abs() > 5).groupby(whole_period.index.year.map(decade)).sum(),
    "Against the past year": (past_year.abs() > 5).groupby(past_year.index.year.map(decade)).sum(),
}
```
{% endcapture %}
{% include ft-chart.html id="fat-decades" src="/assets/data/article-charts.json" label="Days with an S&P 500 move beyond five standard deviations per decade, against the whole period's and the past year's volatility, 1928 to 2025" code=code_decades mcp="What was the excess kurtosis of the daily returns of the S&P 500 ^GSPC in each year from 1928 to 2025?" %}

**Against the past year's volatility, 61 days moved more than five standard deviations, and every decade had at least three of them.** Against the volatility of the whole period, 59 of the 102 fell in the 1930s alone and the 1970s had none. That concentration comes from volatility that moves in clusters, which is what GARCH models describe. But a normal distribution still expects only 0.014 days over the period, so a volatility that is updated with the past year leaves most of the fat tail in place.

The six years from 2020 to 2025 had 10 such days, already more than any full decade. Seven came in 2020 and the other three within a week in April 2025: falls on the 3rd and 4th, the two days after the US announced its new import tariffs, and a rise of 9.5% on the 9th, the day most of them were paused.

Next to that, a GARCH(1,1) model updates the volatility every day. Measured against its daily forecast, 26 days moved beyond five standard deviations, and none of the three in April 2025 was among them. So about three quarters of the original 102 come from volatility that changes over time, and about a quarter are shocks that even a daily volatility estimate did not see coming. Black Monday was one of those, at 19.4 standard deviations of the past year and 9.3 of the GARCH forecast.

## The Tail Index Was Near 3, Above Mandelbrot's Limit of 2

Mandelbrot went further than fat tails. He proposed stable distributions, in which the chance of a move larger than x falls as x to the power minus alpha, the tail index, with alpha below 2. Below 2 the variance is infinite, so volatility, correlation and every model built on them would be unreliable. His estimate for cotton was about 1.7. The Hill estimator, introduced by Bruce Hill in 1975, reads the tail index from the largest moves alone; the smaller it is, the heavier the tail. For the S&P 500, against the number of largest days used:

{% capture code_hill %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Hill tail index of the daily falls (left tail) and rises (right tail), from the 50 to the 1,000 largest days
tail_index = pd.DataFrame({
    tail: {k: toolkit.risk.get_hill_estimator(period="daily", k=k, tail=side).loc["Hill Tail Index", "^GSPC"] for k in range(50, 1001, 10)}
    for tail, side in (("Falls", "left"), ("Rises", "right"))
})
```
{% endcapture %}
{% include ft-chart.html id="fat-hill" src="/assets/data/article-charts.json" label="Hill estimate of the tail index of the S&P 500's daily falls and rises against the number of largest days used, 1928 to 2025" code=code_hill mcp="What was the Hill tail index of the daily falls and of the daily rises of the S&P 500 ^GSPC from January 1928 to December 2025, using the 250 largest days?" %}

**Over the 100 to 1,000 largest days, the tail index of the falls was between 2.3 and 3.3 and that of the rises between 2.4 and 3.1, above Mandelbrot's limit of 2.** With the 250 largest days it was 2.9 for the falls and 2.7 for the rises. That is close to the "inverse cubic law" that Parameswaran Gopikrishnan, Martin Meyer, Luís Amaral and Eugene Stanley found in [Inverse Cubic Law for the Distribution of Stock Price Variations](https://doi.org/10.1007/s100510050292){:target="_blank"} (European Physical Journal B, 1998), a tail index of about 3 in every trade of US stocks in 1994 and 1995. So the data points to a variance that exists. The kurtosis needs a tail index above 4 and may not exist, which would explain why it jumps around from sample to sample.

Longer horizons point the same way. A stable distribution keeps its shape when returns are added up, so yearly returns would be as fat-tailed as daily ones. They were not. Moves beyond three standard deviations, 0.27% of the time under a normal distribution, made up 1.7% of days, 1.3% of months and none of the 98 years. The tails fade as the days add up, as they should when the variance is finite, but they do so slowly: a month is still far from normal. And 98 years is a short sample for counting rare ones.

## A Normal Value at Risk Was Breached Twice as Often as It Should Be

Value at Risk is the loss a portfolio should exceed only on a given share of days, 1% for a 99% VaR. The common version takes the past year's standard deviation and a normal distribution. I set it each day from the 250 days before, and compared it with a Student t distribution with four degrees of freedom and with the plain quantile of the past year's returns. How often each was breached, as a multiple of how often it should have been:

{% capture code_var %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()

# one-day VaR set from the 250 trading days before each day, with a mean of zero
past_sd = sp500.rolling(250).std().shift(1)
known = past_sd.notna()

breaches = {}
for confidence in (0.95, 0.99, 0.995, 0.999):
    alpha = 1 - confidence
    var = {
        "Normal": stats.norm.ppf(alpha) * past_sd,
        "Student t": stats.t.ppf(alpha, 4) * np.sqrt(2 / 4) * past_sd,
        "Past year": sp500.rolling(250).quantile(alpha).shift(1),
    }
    breaches[f"{100 * confidence:g}%"] = {name: (sp500[known] < level[known]).mean() / alpha for name, level in var.items()}
breaches = pd.DataFrame(breaches).T
```
{% endcapture %}
{% include ft-chart.html id="fat-var" src="/assets/data/article-charts.json" label="Breaches of a one-day Value at Risk of the S&P 500 at four confidence levels from 95 to 99.9 percent as a multiple of the expected number, normal, Student t and historical, 1928 to 2025" code=code_var mcp="Backtest the one-day gaussian Value at Risk at a 0.01 tail probability of the S&P 500 ^GSPC from January 1928 to December 2025: how many breaches were there against the number expected?" %}

**At 99% the normal VaR was breached on 495 days against 244 expected, 2.0 times as often as it should be, and at 99.9% on 207 days against 24, 8.5 times.** At 95% it was right, with about 1,200 breaches as expected. As in the first chart, the bell curve fits the ordinary bad day and fails on the rare one, and the rarer the day a model is asked about, the worse it does. On the days it was breached at 99%, the loss averaged 1.4 times the VaR.

The Student t with four degrees of freedom held at about 1.4 times the expected number at every level from 99% to 99.9%, the best of the three. The past year's returns did better than the normal distribution at 99% (1.6 times) and worse further out (5.4 times at 99.9%), because a year of 250 days holds too few extreme days to read a 1-in-1,000 quantile from. The breaches came in every decade, between 35 and 66 per full decade, so no single crash drives the result.

## One Day Moves the Kurtosis, and the Yardstick Moves the Count

The first trap is the kurtosis itself. It weighs each day by the fourth power of its distance from the mean, so a single day can move it a lot. Without 19 October 1987, the excess kurtosis of the S&P 500 from 1928 to 2025 falls from 17.3 to 14.1. A tail index or a count of days beyond a threshold is a steadier measure of how fat the tails are, and the tail index near 3 says why: the kurtosis of such a distribution may not exist at all.

The second trap is the yardstick. The same S&P 500 history gives 102 five-sigma days against the whole period's volatility, 61 against the past year's and 26 against a GARCH forecast. A headline that some day was "a 20-sigma event" says as much about the volatility it was measured against as about the day. For a risk model the past-year figure is the fair one, because that is the volatility the model had on the morning of the move.

As a sensitivity check I repeated the count in ten other markets from 2000 to 2025, and in the S&P 500 before and after Mandelbrot's paper. Against the past year's volatility:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from scipy import stats

from financetoolkit import Toolkit

markets = {"^GSPC": "S&P 500", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^FCHI": "CAC 40", "^N225": "Nikkei 225", "^HSI": "Hang Seng",
           "^AXJO": "S&P/ASX 200", "^GSPTSE": "S&P/TSX Composite", "^BVSP": "Bovespa", "^KS11": "KOSPI", "^BSESN": "BSE Sensex"}


def daily_returns(ticker):
    # one index per Toolkit, so no other market's holidays are filled in
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-04", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    prices = toolkit.get_historical_data(period="daily")
    close = prices["Close"].squeeze()
    close.index = close.index.to_timestamp()
    return close.pct_change().dropna()


rows = {}
for ticker, name in markets.items():
    returns = daily_returns(ticker)
    past_year = (returns / returns.rolling(250).std().shift(1)).loc["2000-01-01":]
    rows[name] = {"Five-sigma days": (past_year.abs() > 5).sum(), "Excess kurtosis": stats.kurtosis(returns.loc["2000-01-01":])}
by_market = pd.DataFrame(rows).T.sort_values("Five-sigma days", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="fat-markets" src="/assets/data/article-charts.json" label="Days beyond five standard deviations of the past year and excess kurtosis of daily returns in 11 stock markets, 2000 to 2025" code=code_markets mcp="What was the excess kurtosis of the daily returns of the S&P 500 ^GSPC, the FTSE 100 ^FTSE, the DAX ^GDAXI, the Nikkei 225 ^N225 and the Hang Seng ^HSI from January 2000 to December 2025?" %}

**All 11 markets had between 9 and 20 five-sigma days from 2000 to 2025, where a normal distribution expects 0.004 each, and their excess kurtosis ran from 6.2 for the DAX to 16.1 for the S&P/TSX Composite.** The fat tails are not a feature of the US or of one period. They also did not disappear once they were published, as several market anomalies did. In the S&P 500, five-sigma days against the past year came 33 times per 10,000 days from 1928 to 1962 and 21 times from 1963 to 2025. That is fewer, but still more than a thousand times what the bell curve allows. My reading is that fat tails describe risk, which trading cannot remove the way it removes a mispricing.

## What This Means for Tail Risk

Over 98 years of the S&P 500, Mandelbrot was right that the bell curve fails in the tails: 102 days moved more than five standard deviations against 0.014 expected, and 61 did so even against the past year's volatility. His own alternative went further than the data. The tail index was near 3, which fits a finite variance, and returns came close to normal at a yearly horizon.

For a professional the practical reading is that the normal distribution is a fair model of the ordinary bad day and a poor one of the rare day. A 95% one-day VaR from a normal distribution was right, the 99% one was breached twice as often as it should be, and the 99.9% one 8.5 times. Two steps close most of the gap. The first is measuring volatility over a recent window, or better with a GARCH model. The second is a distribution with fatter tails, such as a Student t with about four degrees of freedom, which kept breaches at 1.4 times the expected number. Beyond the 99th percentile, the expected shortfall, the average loss on the days past the VaR, says more about the loss than the VaR itself.

The series to watch are the count of days beyond four or five standard deviations of the past year, against what the risk model assumes, and the tail index of a recent window. Black Monday shows the limit. It was 9.3 standard deviations of even a GARCH forecast, and no distribution fitted to the past puts a reliable probability on the largest day that has not happened yet.

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from December 1927 to December 2025 via Yahoo Finance, and of ten other stock market indices from January 1999 to December 2025: FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng, S&P/ASX 200, S&P/TSX Composite, Bovespa, KOSPI and BSE Sensex.

**How the series is built:** the indices are price indices without dividends, and daily returns are the change in the close. Each index is read on its own, so the holidays of one market are not filled in with flat days from another. The S&P 500 data has 24,616 trading days.

**What I did to it:** a standard deviation is that of daily returns, either over the whole period, over the 250 trading days before each day, or from a GARCH(1,1) model with a mean of zero and normal shocks fitted to all returns from 1928. The Student t distribution in the first chart is fitted to all returns by maximum likelihood and has 2.5 degrees of freedom; in the VaR test it has four degrees of freedom and is scaled to the past year's standard deviation. The Hill estimator uses the k largest falls or rises. Monthly and yearly returns are compounded from the daily ones. The comparisons with other markets start in January 2000, after a year of data for the first standard deviation.

**Limits:** the S&P 500 had about 90 stocks before March 1957 and the early index data is less precise. The VaR test uses a price index, a mean of zero and no portfolio changes, so it is a test of the distribution, not of a full risk system. The Hill estimate depends on how many of the largest days it uses, which is why the chart shows a range.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and calculates the [kurtosis, the Hill estimator and the Value at Risk](/projects/financetoolkit/docs/risk). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. How volatility comes in runs is the subject of [volatility clustering and GARCH](/articles/volatility-clustering-garch), and the largest days above are those of [the 1929 crash](/articles/stock-market-crash-1929), [Black Monday in 1987](/articles/black-monday-1987) and [the Covid crash of 2020](/articles/covid-stock-market-crash-2020).

**Further reading:** Robert Officer, [The Distribution of Stock Returns](https://doi.org/10.1080/01621459.1972.10481297){:target="_blank"} (Journal of the American Statistical Association, 1972). Rama Cont, [Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues](https://doi.org/10.1080/713665670){:target="_blank"} (Quantitative Finance, 2001). Bruce Hill, [A Simple General Approach to Inference About the Tail of a Distribution](https://doi.org/10.1214/aos/1176343247){:target="_blank"} (Annals of Statistics, 1975).

{% include ft-charts-script.html %}
