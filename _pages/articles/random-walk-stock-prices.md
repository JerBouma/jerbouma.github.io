---
title: "Are Stock Prices a Random Walk? A Century of Tests"
seo_title: "Random Walk Test of Stock Prices: S&P 500, 1928 to 2025"
date: 2033-04-05 15:00:00 +0200
last_modified_at: 2034-01-10
permalink: /articles/random-walk-stock-prices
excerpt: "Over a century the S&P 500 came close to a random walk, but not in every period. From 1962 to 1985 the variance of a week's return was about 30% higher than five separate days would give, and from 1988 about 15% lower."
description: "Are stock prices a random walk? Variance ratio tests on the S&P 500, 1928 to 2025: daily moves carried on until the 1970s and partly reversed from 1988."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "If prices follow a random walk, yesterday's move says nothing about the next one, and risk grows with the square root of time. A century of daily S&P 500 closes shows when that held."
key_points:
  - "From 1928 to 2025 a week of S&P 500 returns varied almost exactly as much as five separate days would give (a variance ratio of 0.96, where a random walk gives 1), and from month to month its returns looked random in both periods tested."
  - "The century hides two opposite periods: from 1962 to 1985 the variance of a week's return was about 30% higher than five separate days would give, and from 1988 to 2025 about 15% lower."
  - "Both are too consistent to be chance, but yesterday's move never explained more than about 3.5% of the next day's, and since 1988 less than 1%."
cover:
  image: /assets/images/articles/random-walk-stock-prices/cover.jpg
  alt: "A colour photograph from above of the New York Stock Exchange trading floor, with brokers blurred in motion between trading posts, screens and paper slips on the wooden floor."
  credit: "Trading floor, New York Stock Exchange, Carol M. Highsmith, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Trading_floor,_New_York_Stock_Exchange,_New_York,_New_York_LCCN2011630168.tif"
  position: "50% 50%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1988 Andrew Lo and Craig MacKinlay published a paper with a blunt title: "Stock Market Prices Do Not Follow Random Walks". On weekly US returns from 1962 to 1985, the random walk was "strongly rejected" over the whole period and every part of it, for several indices and for groups of companies sorted by size.[^lm] On the S&P 500's daily closes over the same years, the variance of a week's return was about 30% higher than that of five separate days added up.

Are stock prices a random walk? Over the century from 1928 to 2025 as a whole, the S&P 500 came close, and from one month to the next its returns looked random in both periods I split it into. But the century hides two opposite periods. From the 1940s to the 1970s a day's move tended to carry on into the next days, and from 1988, the year of the paper, it tended to partly reverse. This matters because a risk model that turns daily volatility into monthly or yearly risk with the square root of time assumes a random walk. The test covers the S&P 500's daily closes from 1928 to 2025, Kenneth French's portfolios of small and big US companies, and four other stock indices from 1988, all to December 2025.

## Yesterday's Move Should Say Nothing About the Next

The idea is older than the stock indices it is tested on. In 1900 Louis Bachelier, a French mathematician, modelled prices on the Paris exchange as a sequence of independent moves, in which the past says nothing about the next step.[^bachelier] Eugene Fama later tied it to market efficiency: if prices already hold all public information, only news moves them, and news comes at random.[^fama]

The random walk makes one testable prediction. If each day's move is independent of the one before, the variance of returns over five days is exactly five times the variance of a single day. Lo and MacKinlay turned that into the variance ratio: the variance over a holding period divided by the variance of one day times the number of days. A random walk gives 1. A ratio above 1 means moves carry on, below 1 that they partly reverse. Over the full century, the S&P 500 stayed close to 1 at every holding period from two days to a year:

{% capture code_horizon %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

# the holding periods in trading days: 2 days, a week, 2 weeks, a month, 3 months, 6 months, a year
ratios = {}
for days in [2, 5, 10, 21, 63, 126, 252]:
    ratios[days] = toolkit.econometrics.get_variance_ratio_test(q=days).loc["Variance Ratio", "^GSPC"]

print(ratios)
```
{% endcapture %}
{% include ft-chart.html id="rwk-horizon" src="/assets/data/article-charts.json" label="Variance ratio of the S&P 500 by holding period from two days to a year, 1928 to 2025" code=code_horizon mcp="Using the daily closes of the S&P 500 (^GSPC) from 30 December 1927 to 31 December 2025, what was the Lo-MacKinlay variance ratio over 2, 5 and 10 trading days?" %}

**Over five days the ratio was 0.96, about where a random walk would put it.** That is the textbook result, and for most purposes it holds: knowing what the S&P 500 did over the past days told you very little about what it would do next.

## Daily Moves Carried On, Then Reversed

The same five-day ratio, measured on the daily returns of each decade on its own, moved far from 1 in both directions:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

decades = {"1928-39": ("1927-12-30", "1939-12-31")}
decades.update({f"{year}s": (f"{year - 1}-12-31", f"{year + 9}-12-31") for year in range(1940, 2020, 10)})
decades["2020-25"] = ("2019-12-31", "2025-12-31")

ratios = {}
for decade, (start, end) in decades.items():
    toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None, enforce_source="YahooFinance")
    ratios[decade] = toolkit.econometrics.get_variance_ratio_test(q=5).loc["Variance Ratio", "^GSPC"]

print(ratios)
```
{% endcapture %}
{% include ft-chart.html id="rwk-decades" src="/assets/data/article-charts.json" label="Five-day variance ratio of the S&P 500 per decade from 1928 to 2025" code=code_decades mcp="For each decade from 1928-1939, the 1940s and so on to 2020-2025, what was the Lo-MacKinlay variance ratio over five days of the S&P 500 (^GSPC), using daily closes and with data to 31 December 2025?" %}

**Over Lo and MacKinlay's own years, 1962 to 1985, the ratio was 1.31, and from 1988 to 2025 it was 0.85.** In the first period a rise on one day made a rise on the following days a little more likely, so a week's return varied more than five separate days would give. In the second, part of a day's move tended to be taken back. The ratio was below 1 in most years from 1988 and in almost none from 1962 to 1985, so both results are too consistent to be chance.

Both are also small next to the noise of a single day. From 1962 to 1985, yesterday's return explained about 3.5% of the variation in the next day's return, and from 1988 less than 1%. So the random walk describes a single day well, and the variance ratio picks up the small link that builds up when days are added into weeks.

## Small Companies Carried the Old Pattern

Lo and MacKinlay found that small companies did most of the rejecting.[^lm] Kenneth French's daily portfolios of small and big US companies show the same split, and show how it changed:

{% capture code_size %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

portfolios = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_book_to_market_6")

small = portfolios[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].astype(float).mean(axis=1)
big = portfolios[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].astype(float).mean(axis=1)


def variance_ratio(returns, q=5):
    # the Lo-MacKinlay variance ratio, as in toolkit.econometrics.get_variance_ratio_test
    x = returns.dropna().to_numpy()
    n, mean = len(x), x.mean()
    sums = np.convolve(x, np.ones(q), "valid")
    return ((sums - q * mean) ** 2).sum() / (q * (n - q + 1) * (1 - q / n)) / (((x - mean) ** 2).sum() / (n - 1))


decades = [("1928-39", "1928", "1939")] + [(f"{year}s", str(year), str(year + 9)) for year in range(1940, 2020, 10)] + [("2020-25", "2020", "2025")]
for decade, start, end in decades:
    print(decade, round(variance_ratio(small.loc[start:end]), 3), round(variance_ratio(big.loc[start:end]), 3))
```
{% endcapture %}
{% include ft-chart.html id="rwk-size" src="/assets/data/article-charts.json" label="Five-day variance ratio of small and big US companies per decade from 1928 to 2025" code=code_size mcp="For each decade from 1928-1939 to 2020-2025, what was the Lo-MacKinlay variance ratio over five days of the daily returns of Kenneth French's six portfolios formed on size and book-to-market, with data to 31 December 2025? Give the average of the three small and of the three big portfolios." %}

**From 1962 to 1985 the small-company ratio was 1.85, against 1.38 for big companies.** Small companies kept a ratio far above 1 through the 1980s and 1990s, while big companies were already close to it. From 2000 both fell below 1. It also explains why the S&P 500 of large companies, measured on weekly returns as Lo and MacKinlay did, looked like a random walk from 1962 to 1985, with a ratio of about 1.00.

The likely reason is how often shares traded. Many small companies didn't trade every day, so their last recorded price was often a day or more old. When the market moved, their prices caught up on the following days, and that shows up as a move that carries on. Lo and MacKinlay argued that infrequent trading alone could not explain their result. Still, the pattern faded as trading got cheaper and faster, which fits that explanation. That is my reading: the data shows when the pattern faded, not why.

## Old Prices and Crisis Weeks Shape the Ratio

The first trap is that an index is not always a price anyone could trade. A ratio above 1 built from old prices of small companies is not a move that a buyer could have caught. Four more indices, one of them of small US companies, show where the old pattern lasted and that the reversal was not only American:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

indices = {"^GSPC": "S&P 500", "^RUT": "Russell 2000", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^N225": "Nikkei 225"}
periods = {"1988 to 1999": ("1987-12-30", "1999-12-31"), "2000 to 2025": ("1999-12-30", "2025-12-31")}

ratios = {}
for ticker, name in indices.items():
    for period, (start, end) in periods.items():
        toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None, enforce_source="YahooFinance")
        ratios[(name, period)] = toolkit.econometrics.get_variance_ratio_test(q=5).loc["Variance Ratio", ticker]

print(ratios)
```
{% endcapture %}
{% include ft-chart.html id="rwk-markets" src="/assets/data/article-charts.json" label="Five-day variance ratio of the S&P 500, Russell 2000, FTSE 100, DAX and Nikkei 225 from 1988 to 1999 and from 2000 to 2025" code=code_markets mcp="What was the Lo-MacKinlay variance ratio over five days, on daily closes, of the S&P 500 (^GSPC), Russell 2000 (^RUT), FTSE 100 (^FTSE), DAX (^GDAXI) and Nikkei 225 (^N225), once from 1988 to 1999 and once from 2000 to 2025, with data to 31 December 2025?" %}

**From 2000 to 2025 all five indices had a ratio below 1, from 0.82 for the S&P 500 to 0.95 for the DAX.** For the DAX and the Nikkei 225 the gap from 1 could be chance, and for the other three it is too large to be. In the 1990s the Russell 2000 of small US companies still showed the old pattern at 1.50, while the S&P 500 was below 1. The reversal of recent decades is in traded prices as well: SPY, a fund that tracks the S&P 500, had a ratio of 0.83 from 1993 to 2025, against 0.84 for the index.

The second trap is that a few weeks of panic carry a large part of the result. In the financial crisis of 2008 and 2009, and in the spring of 2020, when the pandemic closed down economies, the S&P 500 swung back and forth by several percent a day. Without those periods its ratio from 1988 to 2025 is 0.91 instead of 0.85, so they account for about two fifths of the distance from 1. The rest is spread over ordinary years.

The third trap is size. Yesterday's move explained less than 1% of the next day's from 1988, and that is before any trading costs. The variance ratio is a good way to detect a pattern across many days, but it says little about whether it was worth trading on.

## Over a Month the Square-Root Rule Missed by a Seventh

Where the ratio does matter is in risk. A risk model often measures volatility on daily returns and scales it to a longer period by the square root of time: a month of 21 trading days gets the daily volatility times about 4.6. That rule is exact only for a random walk, and the variance ratio says by how much it missed:

{% capture code_scaling %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

periods = {"1962 to 1985": ("1962-06-29", "1985-12-31"), "1988 to 2025": ("1987-12-31", "2025-12-31")}

# how far the volatility over the holding period was above or below the daily volatility times the square root of its days
gaps = {}
for period, (start, end) in periods.items():
    toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None, enforce_source="YahooFinance")
    for days in [5, 10, 21, 63, 126, 252]:
        ratio = toolkit.econometrics.get_variance_ratio_test(q=days).loc["Variance Ratio", "^GSPC"]
        gaps[(period, days)] = ratio ** 0.5 - 1

print(gaps)
```
{% endcapture %}
{% include ft-chart.html id="rwk-scaling" src="/assets/data/article-charts.json" label="S&P 500 volatility over holding periods from a week to a year against the square-root rule, 1962 to 1985 and 1988 to 2025" code=code_scaling mcp="For the S&P 500 (^GSPC), what was the Lo-MacKinlay variance ratio over 5 and 10 trading days on daily closes, once from July 1962 to December 1985 and once from January 1988 to December 2025, with data to 31 December 2025? How much higher or lower than the square-root rule does that make the volatility over a week and over two weeks?" %}

**From 1988 to 2025 the S&P 500's volatility over a month was about 15% lower than its daily volatility scaled by the square root of time, and from 1962 to 1985 about 16% higher.** Over three months the gap from 1988 grew to about a fifth. So the square-root rule overstated risk over a month in the recent period and understated it in the earlier one, by about the same amount.

Most of the gap builds up within the first month. Measured on monthly returns instead of daily ones, the S&P 500 looked like a random walk in both periods, with a two-month ratio of 1.02 from 1962 to 1985 and 0.99 from 1988, so one month's return was about as independent of the last as a random walk says. The longer pattern, whether bad decades are followed by better ones, is a separate question that I tested in [whether stock returns revert to the mean](/articles/stock-returns-mean-reversion).

## What This Means for Scaling Daily Risk

The textbook view holds for what most investors care about: the S&P 500's past moves told very little about its next ones, and over the century from 1928 to 2025 its five-day variance ratio was 0.96, close to a random walk. Lo and MacKinlay were right that the strict random walk failed in their data, and it failed again after them, in the other direction. Neither deviation explained more than a few percent of a day's move, and a rejected random walk is not the same as a market that is easy to predict.

For a professional the practical point is the scaling of risk. A daily volatility or value-at-risk scaled to a month with the square root of time assumes a ratio of 1, and from 1988 to 2025 the S&P 500's ratio over a month was about 0.73, so actual monthly volatility was about 15% below what the rule gave. From 1962 to 1985 it was about 16% above it. The safer route is to measure risk on returns over the horizon itself, such as weekly or monthly returns, and to treat the daily-to-monthly conversion as an assumption to check with a variance ratio on the portfolio's own data. The ratio sat above 1 from the 1940s to the 1970s and below it from the 1990s, so a ratio measured on one period says little about the next.

[^lm]: [Andrew W. Lo and A. Craig MacKinlay, Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test, Review of Financial Studies, 1988](https://doi.org/10.1093/rfs/1.1.41){:target="_blank"}
[^bachelier]: [Louis Bachelier, Théorie de la spéculation, Annales scientifiques de l'École Normale Supérieure, 1900](http://www.numdam.org/item/ASENS_1900_3_17__21_0/){:target="_blank"}
[^fama]: [Eugene F. Fama, Efficient Capital Markets: A Review of Theory and Empirical Work, Journal of Finance, 1970](https://doi.org/10.2307/2325486){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 (^GSPC) from 30 December 1927, the Russell 2000 (^RUT) from September 1987, the FTSE 100 (^FTSE) from January 1984, the DAX (^GDAXI) from December 1987, the Nikkei 225 (^N225) from January 1965 and the SPY fund from February 1993, all via Yahoo Finance. Next to that, the daily returns of the six portfolios formed on size and book-to-market in Kenneth R. French's Data Library, from July 1926. All of it runs to 31 December 2025.

**How the series is built:** the indices are price indices in their own currency, except the DAX, which includes dividends. Dividends hardly move a ratio over days and weeks. Small and big companies are the bottom and top half of NYSE market values each June, and each group is the average of its three portfolios (low, middle and high book-to-market), value-weighted inside each. French's daily returns have four decimals.

**What I did to it:** the variance ratio is the one of Lo and MacKinlay (1988), on simple daily returns: the variance of overlapping returns over q trading days, with their unbiased divisor, divided by q times the variance of one-day returns. A month is 21 trading days, three months 63 and a year 252. Each index is fetched on its own, so that no index gets another market's holidays as days without a move. The decades and periods use only the returns inside them. The test of whether a ratio differs from 1 is Lo and MacKinlay's version that allows volatility to change over time: z of 8.2 for 1962 to 1985 and -3.0 for 1988 to 2025 at five days, both far beyond chance. The share of the next day's variation that yesterday explains is the squared first-order autocorrelation of daily returns (0.19 for 1962 to 1985, -0.08 from 1988). The crisis check leaves out 2008, 2009 and 15 February to 30 June 2020. The monthly check uses month-end closes and a ratio over two months, the weekly check Friday closes (a two-week ratio of 1.00 for 1962 to 1985). The two periods leave out 1986 and 1987, the years between Lo and MacKinlay's data and their paper, which hold the crash of October 1987 (a five-day ratio of 0.88 over those two years).

**Limits:** the variance ratio summarises how returns are linked over a few days in one number and doesn't show which days carry it. Ratios over long holding periods rest on few independent stretches, and a decade of daily data holds only about 500 separate weeks. The indices before the 1980s include shares that didn't trade every day, so their closes are partly old prices. No trading costs are taken into account.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the index prices and French's portfolios and runs the Lo-MacKinlay test ([Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Andrew W. Lo and A. Craig MacKinlay, [Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test](https://doi.org/10.1093/rfs/1.1.41){:target="_blank"} (Review of Financial Studies, 1988), the test used here. Eugene F. Fama, [Efficient Capital Markets: A Review of Theory and Empirical Work](https://doi.org/10.2307/2325486){:target="_blank"} (Journal of Finance, 1970). [Do stock returns revert to the mean?](/articles/stock-returns-mean-reversion), on the variance ratio over years and decades.


{% include ft-charts-script.html %}
