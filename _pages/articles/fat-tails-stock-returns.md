---
title: "Fat Tails in Stock Returns, Tested Since 1928"
seo_title: "Fat Tails in Stock Returns: Five-Sigma Days on the S&P 500"
date: 2028-07-18 15:00:00 +0200
last_modified_at: 2027-05-13
permalink: /articles/fat-tails-stock-returns
excerpt: "From 1928 to 2025 the S&P 500 moved more than five standard deviations on about a hundred days. The bell curve under most risk models expects one such day in about 7,000 years of trading."
description: "Fat tails in stock returns tested on the S&P 500 from 1928 to 2025: how often very large days came, how fat the tails are and what that does to Value at Risk."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Most risk models start from the bell curve. Benoit Mandelbrot argued in 1963 that markets break it. I used 98 years of the S&P 500 to test by how much, and whether his alternative fits better."
key_points:
  - "The S&P 500 had about a hundred very large days from 1928 to 2025, and the bell curve expects one such day in about 7,000 years of trading. Ordinary days fit the bell curve well."
  - "Calm and wild years explain part of that gap, but even measured against the past year's swings, very large days came in every decade and in all 11 stock markets tested."
  - "Large moves are less extreme than in the model Mandelbrot proposed, and over a whole year returns came close to normal. A Value at Risk (the loss a portfolio should exceed only on rare days) built on the bell curve was right for an ordinary bad day, but its one-in-a-hundred loss was exceeded twice as often as it should be."
cover:
  image: /assets/images/articles/fat-tails-stock-returns/cover.jpg
  alt: "Painting of lightning striking from dark storm clouds over the flat land outside Dordrecht, with its church tower and windmills on the horizon and cattle resting calmly in the foreground."
  credit: "Thunderstorm over Dordrecht, Aelbert Cuyp, 1645, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aelbert_Cuyp_Thunderstorm_over_Dordrecht.jpg"
  position: "50% 45%"
  creator: "Aelbert Cuyp"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From January 1928 to December 2025 the S&P 500 rose or fell by more than five standard deviations on 102 days. A standard deviation is the typical size of a day's move, about 1.2% for this index, so these were days of five times that or more, often called five-sigma days. A normal distribution, the bell curve under most textbook risk models, expects one such day in about 7,000 years of trading.

Fat tails mean that very large moves come far more often than the bell curve expects. How fat are they in stock returns, and what does that do to a risk model? The bell curve is a fair guide to an ordinary bad day, but it makes the rare, very bad day look close to impossible. Part of the gap comes from years that were far wilder than others. Even when each day is measured against the swings of the year before it, the very large days remain thousands of times more common than the bell curve allows. Mandelbrot proposed a model of his own with even heavier tails. Stock returns are less extreme than that, though, and over a whole year the fat tails almost disappear. I use the daily closes of the S&P 500 from 1928 to 2025 and of ten other stock markets from 2000 to 2025. This tests how large the moves of a single day can get. What stocks earn over the long run for that risk is a separate question.

## Very Large Days Came Far More Often Than the Bell Curve Allows

Benoit Mandelbrot made the case for fat tails in [The Variation of Certain Speculative Prices](https://doi.org/10.1086/294632){:target="_blank"} (Journal of Business, 1963). Cotton prices, he showed, had far more large changes than a normal distribution allows. Eugene Fama found the same in the daily returns of the 30 Dow Jones stocks in [The Behavior of Stock-Market Prices](https://doi.org/10.1086/294743){:target="_blank"} (Journal of Business, 1965). The simplest test is to count the days with a very large move and set them against what the bell curve expects:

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

# the share of days within half a standard deviation of the average, and under a normal distribution
calm_days = (z.abs() < 0.5).mean()
calm_days_normal = 1 - 2 * stats.norm.sf(0.5)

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

**The S&P 500 moved more than five standard deviations on 102 days, where a normal distribution expects almost none.** For moves of two standard deviations the bell curve is about right, and further out the gap opens fast. The largest day was Black Monday, 19 October 1987, when the index fell by a fifth.

The bell curve also gets the quiet days wrong. More than half of all days were very calm, within half a standard deviation (about 0.6%) of the average, against less than two fifths under a normal distribution, so there are more calm days as well as more extreme ones. A number called excess kurtosis sums up how far the returns are from the bell curve in this way. It is zero for a normal distribution, and here it was about 17.

A Student t distribution, a bell curve with fatter tails, has the opposite problem when it is fitted to all 98 years: it expects more extreme days than there were. One fixed distribution has to cover both the wild 1930s and the calm 1960s, which hints at where much of the fat tail comes from.

## Measured Against Its Own Year, Five-Sigma Days Came in Every Decade

A standard deviation measured over 98 years mixes calm decades with wild ones. A risk model measures a day against the volatility of its own time, for example the swings of the past year. Counted that way, the very large days spread out over the decades:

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

**Against the past year's volatility, 61 days still moved more than five standard deviations, and every decade had at least three of them.** Measured against the whole period, more than half of the 102 days fell in the 1930s alone. So part of the fat tail comes from volatility that comes in runs, with wild years following wild years. Still, most of the fat tail remains, because the bell curve expects almost none of those 61 days either.

Measured against the past year, the six years from 2020 to 2025 already had more of these days than any full decade. Most came in the Covid crash of 2020, and three within a week in April 2025, when the US announced new import tariffs and then paused most of them.

A GARCH model goes a step further and updates its estimate of volatility every day, from the size of the latest moves. Measured against its forecast, about a quarter of the 102 days still moved more than five standard deviations. Black Monday was one of them, and no estimate of volatility made the evening before saw it coming.

## The Tails Were Fat, but Not as Fat as Mandelbrot Thought

Mandelbrot went further than fat tails. In the stable distributions he proposed, large moves are so common that the variance (the square of the standard deviation), and with it volatility, has no fixed value at all. Every model built on volatility and correlation would then be unreliable.

The tail index measures how quickly very large moves get rarer as they get larger. The smaller it is, the heavier the tail, and Mandelbrot's distributions need it below 2. His estimate for cotton was about 1.7. For the S&P 500 I used the Hill estimator, introduced by Bruce Hill in 1975, which reads the tail index from the largest days alone. It stayed above that limit:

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

**The tail index of the S&P 500's daily falls and rises ran from about 2.3 to 3.8, depending on how many of the largest days are used, and always stayed above Mandelbrot's limit of 2.** With the 100 or 200 largest days it was around 3, close to the "inverse cubic law" that Parameswaran Gopikrishnan, Martin Meyer, Luís Amaral and Eugene Stanley described in [Inverse Cubic Law for the Distribution of Stock Price Variations](https://doi.org/10.1007/s100510050292){:target="_blank"} (European Physical Journal B, 1998). They found a tail index of about 3 in the trade-by-trade prices of US stocks in 1994 and 1995. So the tails are fat, but the variance exists and volatility is a meaningful number.

Longer horizons point the same way. In Mandelbrot's model yearly returns would be as fat-tailed as daily ones. They were not. Among days and months, moves of more than three standard deviations came far more often than the bell curve expects, but among the 98 years there were none. The tails do fade as the days add up, which is what you would expect if the variance has a fixed value, but slowly: a month is still far from normal. Next to that, 98 years is a short sample for counting rare years.

## A Bell-Curve Value at Risk Was Exceeded Twice as Often as It Should Be

Value at Risk is the loss a portfolio should exceed only on a given share of days: a 99% Value at Risk should be exceeded on one day in a hundred. The common version takes the past year's volatility and a bell curve. I set it each day from the year before and compared it with two alternatives, a Student t distribution with fatter tails and the past year's own worst days. The bell-curve version held up for an ordinary bad day and fell apart for the rare one:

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

**At 99% the bell-curve Value at Risk was exceeded twice as often as it should be, and at 99.9% more than eight times as often.** At 95%, the loss that should be exceeded on one day in twenty, it was right. The rarer the loss you ask about, the worse the bell curve does. The breaches came in every decade, so no single crash drives the result.

From 99% upwards the Student t did best. At every level up to 99.9% it was exceeded less than one and a half times as often as it should be. The past year's own worst days did better than the bell curve at 99% but poorly further out, because one year holds too few extreme days to say what a one-in-a-thousand day looks like.

## One Day Can Move the Kurtosis, and the Yardstick Moves the Count

The first trap is the kurtosis itself. It gives the most extreme days a very large weight, so a single day can move it a lot: without Black Monday the S&P 500's excess kurtosis falls from about 17 to about 14. With a tail index below 4 the kurtosis may not even have a fixed value, which is why it jumps around from sample to sample. A count of days beyond a threshold, or the tail index, is a steadier guide.

The second trap is the yardstick. Depending on the volatility a day is measured against, the same history has about a hundred five-sigma days against the whole period, or about a quarter of that against a GARCH forecast. A headline that some day was "a 20-sigma event" says as much about the volatility it was measured against as about the day. For a risk model the past year's volatility is the fair yardstick, because that is what the model knew on the morning of the move.

The last check is whether this is an American quirk. I repeated the count in ten other stock markets from 2000 to 2025, against the past year's volatility:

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

**All 11 markets had at least nine five-sigma days from 2000 to 2025, where the bell curve expects almost none.** Their excess kurtosis was well above zero everywhere as well, so the fat tails are not a feature of the US or of one period. Unlike several market anomalies (patterns that traders could profit from), they also did not go away after Mandelbrot published. In the S&P 500 five-sigma days came less often after 1963 than before, but still more than a thousand times as often as the bell curve allows. My reading is that fat tails describe risk, which trading cannot remove the way it removes a mispricing.

## What This Means for Tail Risk

Over 98 years of the S&P 500, Mandelbrot was right that the bell curve fails in the tails: even measured against the past year's volatility, very large days came thousands of times as often as it allows. His own alternative went further than the data supports. The tail index stayed above 2, so volatility is a meaningful number, and over a whole year returns came close to normal.

For a professional the practical reading is that the bell curve is a fair model of the ordinary bad day and a poor one of the rare day. Its 99% Value at Risk was exceeded twice as often as it should be. Two steps close most of that gap. The first is to measure volatility over a recent period, or better with a GARCH model. The second is to use a distribution with fatter tails, such as a Student t. Beyond 99%, the expected shortfall says more than the Value at Risk itself. It is the average loss on the days when the Value at Risk is exceeded.

The series to watch is the count of days beyond four or five standard deviations of the past year, against the number the risk model assumes. Black Monday shows the limit. Even against a GARCH forecast it was a move of more than nine standard deviations, and no distribution fitted to the past puts a reliable probability on the largest day that has not happened yet.

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from December 1927 to December 2025 via Yahoo Finance, and of ten other stock market indices from January 1999 to December 2025: FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng, S&P/ASX 200, S&P/TSX Composite, Bovespa, KOSPI and BSE Sensex.

**How the series is built:** the indices are price indices without dividends, and daily returns are the change in the close. Each index is read on its own, so the holidays of one market are not filled in with flat days from another. The S&P 500 data has 24,616 trading days.

**What I did to it:** a standard deviation is that of daily returns, either over the whole period, over the 250 trading days before each day, or from a GARCH(1,1) model with a mean of zero and normal shocks fitted to all returns from 1928. The Student t distribution in the first chart is fitted to all returns by maximum likelihood and has 2.5 degrees of freedom; in the VaR test it has four degrees of freedom and is scaled to the past year's standard deviation. The Hill estimator uses the k largest falls or rises. Monthly and yearly returns are compounded from the daily ones. The comparisons with other markets start in January 2000, after a year of data for the first standard deviation.

**Limits:** the S&P 500 had about 90 stocks before March 1957 and the early index data is less precise. The VaR test uses a price index, a mean of zero and no portfolio changes, so it is a test of the distribution, not of a full risk system. The Hill estimate depends on how many of the largest days it uses, which is why the chart shows a range.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and calculates the [kurtosis, the Hill estimator and the Value at Risk](/projects/financetoolkit/docs/risk). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. How volatility comes in runs is the subject of [volatility clustering and GARCH](/articles/volatility-clustering-garch), and the largest days above are those of [the 1929 crash](/articles/stock-market-crash-1929), [Black Monday in 1987](/articles/black-monday-1987) and [the Covid crash of 2020](/articles/covid-stock-market-crash-2020).

**Further reading:** Robert Officer, [The Distribution of Stock Returns](https://doi.org/10.1080/01621459.1972.10481297){:target="_blank"} (Journal of the American Statistical Association, 1972). Rama Cont, [Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues](https://doi.org/10.1080/713665670){:target="_blank"} (Quantitative Finance, 2001). Bruce Hill, [A Simple General Approach to Inference About the Tail of a Distribution](https://doi.org/10.1214/aos/1176343247){:target="_blank"} (Annals of Statistics, 1975).

{% include ft-charts-script.html %}
