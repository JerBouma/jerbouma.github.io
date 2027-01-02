---
title: "The Hurst Exponent Tested: Prices Forget, Risk Remembers"
seo_title: "Hurst Exponent of Stock Returns: S&P 500 Tested, 1928 to 2025"
date: 2038-08-03 15:00:00 +0200
last_modified_at: 2038-08-03
permalink: /articles/hurst-exponent
excerpt: "Measured properly, the direction of the S&P 500's daily moves from 1928 to 2025 had no long memory: its Hurst exponent was 0.51, what a market without memory gives. The memory was in the size of the moves, as calm and rough spells lasted for months."
description: "The Hurst exponent tested on the S&P 500, 1928 to 2025, and seven markets: no long memory in the direction of returns, strong memory in their size, and why one-year readings mislead."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The Hurst exponent promises to tell a trending market from one that reverts to the mean. A century of S&P 500 returns shows what it measures in stock prices, and where the memory really is."
key_points:
  - "Over almost a century of daily returns, the S&P 500's Hurst exponent was 0.51, what a market without memory gives. Its direction showed no long memory."
  - "About half of the high readings of the early studies came from the method, which reads well above 0.5 even for moves that have no memory at all."
  - "The memory is in the size of the moves: calm and rough spells last for months, in every one of seven markets, and that is what volatility models are built on."
cover:
  image: /assets/images/articles/hurst-exponent/cover.jpg
  alt: "Black and white woodcut of a round stone building, open at the top and partly cut away, with a tall column in the middle marked with numbers from 12 to 20 to read the water level, and hills along a river behind it."
  credit: "A Nilometer, from Athanasius Kircher, Oedipus Aegyptiacus, 1650s, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Kircher_oedipus_aegyptiacus_5_nilometer.png"
  position: "50% 55%"
  creator: "Athanasius Kircher"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Harold Edwin Hurst spent decades measuring the Nile for the Egyptian government. In 1951 he published what he had found in its yearly floods: wet years tended to follow wet years and dry years dry ones, over spans of decades, far more than independent years would allow. The number he used to measure it, later named after him, averaged about 0.73 across the rivers and other natural records he studied, where a series without memory gives 0.5.[^hurst]

Do stock prices have that kind of memory? For the direction of the market they did not. Measured properly, the S&P 500's daily returns from 1928 to 2025 had a Hurst exponent of 0.51, about what a market without memory gives. The memory was in the size of the moves instead, with an exponent of about 0.95. It matters because the exponent is sold as a way to tell a trending market from one that reverts, and because the memory of volatility, how large the swings are, sets how long risk stays high after a shock. I use the daily closes of the S&P 500 from 1928 to 2025 and of seven stock markets from 1990 to 2025.

## About Half of the Early Readings Came From the Method

The Hurst exponent measures whether a move tends to continue. At 0.5 each return is independent of the last, so the series has no memory. Above 0.5 a rise tends to be followed by more rises, so the price trends, and below 0.5 it tends to be taken back. It is read from how fast the swings widen as you look at longer stretches of the series.

Benoit Mandelbrot turned Hurst's method, the rescaled range, into a general tool in the late 1960s. In 1989 Edgar Peters applied it to US stock returns from 1950 to mid-1988 and concluded that they follow "a biased random walk", with part of each return influenced by the past.[^peters] The classic measure has a known flaw, though: on a short sample it reads above 0.5 even when there is no memory. To see how much, I kept the S&P 500's monthly moves from that period in their order and gave each a random direction, up or down, a thousand times. That keeps the size of every move and removes any memory of direction:

{% capture code_peters %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1949-12-30", end_date="1988-06-30", benchmark_ticker=None, enforce_source="YahooFinance")

classic = toolkit.risk.get_hurst_exponent(method="rescaled_range", period="monthly", corrected=False)
corrected = toolkit.risk.get_hurst_exponent(method="rescaled_range", period="monthly", corrected=True)
lo_test = toolkit.econometrics.get_long_memory_test(method="modified_rescaled_range", period="monthly")

# the same monthly moves in the same order, each with a random sign, 1,000 times
close = toolkit.get_historical_data(period="daily")["Close"]
month_end = close.groupby(close.index.asfreq("M")).last()
month_end.index = month_end.index.to_timestamp(how="end").to_period("D")
returns = np.log(month_end).diff().dropna().values
rng = np.random.default_rng(0)
paths = {}
for i in range(1000):
    flipped = (returns - returns.mean()) * rng.choice([-1.0, 1.0], len(returns)) + returns.mean()
    paths[f"F{i}"] = np.exp(np.concatenate([[0.0], np.cumsum(flipped)]))
paths = pd.DataFrame(paths, index=month_end.index)

memory_free = Toolkit(tickers=list(paths.columns), historical=pd.concat({"Close": paths, "Adj Close": paths}, axis=1), start_date=str(paths.index[0]), end_date=str(paths.index[-1]), benchmark_ticker=None)

classic_memory_free = memory_free.risk.get_hurst_exponent(method="rescaled_range", corrected=False).mean()
corrected_memory_free = memory_free.risk.get_hurst_exponent(method="rescaled_range", corrected=True).mean()
```
{% endcapture %}
{% include ft-chart.html id="hst-peters" src="/assets/data/article-charts.json" label="Hurst exponent of the S&P 500's monthly returns, classic and corrected, against the same moves without memory, 1950 to 1988 and 1928 to 2025" code=code_peters mcp="What was the Hurst exponent of the S&P 500 (^GSPC) from its monthly returns between January 1966 and December 2025, with the classic rescaled range method both uncorrected and corrected?" %}

**The classic measure gave about 0.7 for the S&P 500 over the years Peters studied, and about 0.6 for the same moves without any memory.** So about half of the distance above 0.5 came from the method itself. A corrected version of the measure still leaves a gap between the index and the memory-free moves. Andrew Lo showed in 1991 that the rescaled range also picks up returns that carry on for a few months, an effect that dies out long before the decades Hurst had in mind. His test allows for that, and with it he found "no evidence of long-range dependence" in US stock returns.[^lo] On the period Peters studied, it finds none either.

## Over a Century of Days, No Long Memory

With almost 25,000 trading days from 1928 to 2025, the question can be asked more precisely. I measured the exponent of the S&P 500's daily returns in three ways, and compared each with the same daily moves given a random direction. Each gives a number close to 0.5:

{% capture code_daily %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

rescaled_range = toolkit.risk.get_hurst_exponent(method="rescaled_range")
generalized = toolkit.risk.get_hurst_exponent(method="generalized")
detrended_fluctuation = toolkit.risk.get_hurst_exponent(method="detrended_fluctuation")

lo_test = toolkit.econometrics.get_long_memory_test(method="modified_rescaled_range")
```
{% endcapture %}
{% include ft-chart.html id="hst-daily" src="/assets/data/article-charts.json" label="Hurst exponent of the S&P 500's daily returns in three ways, against the same moves without memory, 1928 to 2025" code=code_daily mcp="What was the Hurst exponent of the daily returns of the S&P 500 (^GSPC) from January 1966 to December 2025 with the rescaled range, generalized and detrended fluctuation methods, and does Lo's modified rescaled range test find long memory?" %}

**All three gave about 0.5, well within what the same daily moves with a random direction gave.** Those memory-free moves keep every calm and stormy year where it was, so the comparison is fair. Lo's test finds no long memory either. Over a century, the direction of the S&P 500 had no memory that lasted beyond a few days.

Over a few days the moves were not quite independent, though. From the 1940s to the 1970s a day's move tended to carry on for a few days, and since the late 1980s it has tended to be partly reversed, as I found in [Are Stock Prices a Random Walk?](/articles/random-walk-stock-prices). A test for long memory does not pick up effects that short.

## The Memory Is in the Size of the Moves

The size of a move is a different matter. A day's move without its sign, however far the market went up or down, is a simple measure of how rough the market was, and that roughness comes in long spells. I measured the memory of the direction and of the size with the same method, in the S&P 500 since 1928 and in seven markets since 1990:

{% capture code_size %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Toolkit

memory = {}
for ticker, start in [("^GSPC", "1927-12-30"), ("^GSPC", "1989-12-29"), ("^FTSE", "1989-12-29"), ("^GDAXI", "1989-12-29"), ("^FCHI", "1989-12-29"), ("^N225", "1989-12-29"), ("^HSI", "1989-12-29"), ("^AXJO", "1989-12-29")]:
    market = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

    close = market.get_historical_data(period="daily")["Close"].squeeze().dropna()
    returns = np.log(close).diff().dropna()
    returns = returns[returns != 0]
    returns.index = returns.index.to_timestamp()

    econometrics = Econometrics(data=pd.DataFrame({"Returns": returns, "Size": returns.abs()}), changes="none")

    memory[(ticker, start[:4])] = econometrics.get_long_memory_test(method="local_whittle").loc["Hurst Exponent"]

memory = pd.DataFrame(memory).T
```
{% endcapture %}
{% include ft-chart.html id="hst-size" src="/assets/data/article-charts.json" label="Hurst exponent of daily returns and of the size of daily moves, S&P 500 from 1928 and seven markets from 1990, to 2025" code=code_size mcp="Using the local Whittle long memory test, what is the Hurst exponent of the daily returns of the S&P 500 (^GSPC), FTSE 100 (^FTSE), DAX (^GDAXI), Nikkei 225 (^N225) and Hang Seng (^HSI) from January 1990 to December 2025, and is there long memory in the returns?" %}

**In every market the direction of the moves had no long memory, and their size had a lot.** For the S&P 500 since 1928 the size of the moves came out at about 0.95, and in every market it was far above what chance gives. Zhuanxin Ding, Clive Granger and Robert Engle described exactly this in 1993: the direction of the S&P 500's returns is hardly linked from one day to the next, while their size stays linked over very long spans.[^dge]

For a risk manager this is the useful half of the Hurst idea. A turbulent month is followed by more turbulent months, and the effect fades slowly, over many months rather than days. It is why volatility models such as GARCH let a shock die out over months, which I tested in [Volatility Clustering and GARCH](/articles/volatility-clustering-garch).

## Where It Misleads: One Year of Data Is Too Little

Traders often compute the exponent over the past year and read a value below 0.45 as a market that reverts and above 0.55 as one that trends. Measured at each year end over the past year, the S&P 500's readings spread widely. The same test on each year's own moves with a random direction shows what that spread is worth:

{% capture code_year %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

one_year = toolkit.risk.get_hurst_exponent(method="rescaled_range", rolling=252)
one_year = one_year.groupby(one_year.index.year).last().loc[1929:2025]

# each year's 252 daily moves in the same order with a random sign, 20 times per year
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
returns = np.log(close).diff().dropna()
rng = np.random.default_rng(0)
paths = {}
for year in one_year.index:
    window = returns.loc[:f"{year}-12-31"].iloc[-252:].values
    for i in range(20):
        flipped = (window - window.mean()) * rng.choice([-1.0, 1.0], 252) + window.mean()
        paths[f"Y{year}F{i}"] = np.exp(np.concatenate([[0.0], np.cumsum(flipped)]))
paths = pd.DataFrame(paths, index=pd.period_range("2000-01-03", periods=253, freq="D"))

memory_free_years = Toolkit(tickers=list(paths.columns), historical=pd.concat({"Close": paths, "Adj Close": paths}, axis=1), start_date=str(paths.index[0]), end_date=str(paths.index[-1]), benchmark_ticker=None)

one_year_memory_free = memory_free_years.risk.get_hurst_exponent(method="rescaled_range")
```
{% endcapture %}
{% include ft-chart.html id="hst-year" src="/assets/data/article-charts.json" label="Hurst exponent of the S&P 500 over the past year at each year end, against the same moves without memory, 1929 to 2025" code=code_year mcp="What was the rolling Hurst exponent of the S&P 500 (^GSPC) over 252 trading days with the rescaled range method, at each year end from 1966 to 2025, and what were its lowest, highest and average values?" %}

**A year of moves without any memory spread just as widely as the S&P 500, and read below 0.5 on average.** About four years in ten, such a market falls under the usual 0.45 line for a reverting market, so a low reading on a year of data says very little.

The second trap is the frequency. On monthly returns from 1928 to 2025, the corrected rescaled range read higher than almost all of the same moves with a random direction, because monthly returns before 1970 carried on a little from one month to the next. The other measures put the same data within chance. A high reading from one method is therefore a reason to check it with the others first.

## What This Means for a Risk Manager

The result agrees with the textbook view of markets: the direction of stock returns is close to unpredictable from their own past, and their volatility comes in spells. Over a century of daily data the S&P 500's returns had no long memory of the kind Hurst found in the Nile, and neither did six other markets since 1990. About half of the memory in the early readings came from the method itself, and Lo's test found no long memory in the rest. This is a test of long memory in index returns, though. It does not rule out effects over a few days, or patterns in single stocks, factors or other assets.

For a trading rule I would therefore not use the exponent to decide whether a market trends or reverts. On a year of data a market without memory gives readings as wide as the real one, mostly below 0.5, so the usual lines at 0.45 and 0.55 mislead. Where the exponent helps is risk. The size of the moves has strong memory, so a volatility forecast should let a shock fade over months, and a stress scenario should assume that a rough quarter is more likely to be followed by another one.

What would change my mind is an exponent of the returns that stays above the memory-free range with all three measures, in several markets and on data after the study that found it. On daily data since 1928, none of the three came close to that.

[^hurst]: [Harold Edwin Hurst, Long-Term Storage Capacity of Reservoirs, Transactions of the American Society of Civil Engineers 116, 1951](https://doi.org/10.1061/TACEAT.0006518){:target="_blank"}
[^peters]: [Edgar E. Peters, Fractal Structure in the Capital Markets, Financial Analysts Journal 45(4), 1989](https://doi.org/10.2469/faj.v45.n4.32){:target="_blank"}
[^lo]: [Andrew W. Lo, Long-Term Memory in Stock Market Prices, Econometrica 59(5), 1991](https://web.mit.edu/Alo/www/Papers/lo-91.html){:target="_blank"}
[^dge]: [Zhuanxin Ding, Clive W. J. Granger and Robert F. Engle, A Long Memory Property of Stock Market Returns and a New Model, Journal of Empirical Finance 1(1), 1993](https://doi.org/10.1016/0927-5398(93)90006-D){:target="_blank"}

[^gh]: [Clive W. J. Granger and Namwon Hyung, Occasional Structural Breaks and Long Memory with an Application to the S&P 500 Absolute Stock Returns, Journal of Empirical Finance 11(3), 2004](https://doi.org/10.1016/j.jempfin.2003.03.001){:target="_blank"}

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from 30 December 1927 to 31 December 2025, and of the FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng and S&P/ASX 200 from 29 December 1989 (the CAC 40 from March 1990, the S&P/ASX 200 from November 1992) to 31 December 2025, all via Yahoo Finance.

**How the series is built:** the indices are price indices without dividends. Returns are daily log changes in the close; monthly returns use the last close of each month. The size of a move is the absolute daily return.

**What I did to it:** the rescaled range uses the correction of Anis and Lloyd (1976) as modified by Peters (1994), except where the text says classic. The generalized Hurst exponent is the one of Di Matteo, Aste and Dacorogna (2005) with q = 2 and lags up to 20, detrended fluctuation analysis the one of Peng and co-authors (1994) with a straight-line trend. The local Whittle estimator (Robinson, 1995) uses the lowest square root of n frequencies; its Hurst exponent is d + 0.5. The memory-free paths keep the returns in their order, take out the mean, give each return a random sign and add the mean back: 1,000 paths for monthly data, 500 for daily and 20 per year for the one-year readings, all with a fixed seed. For the seven markets, each index is read on its own trading days, and days without a change in the close are left out.

**Limits:** price indices leave out dividends, which hardly move the exponent of daily returns. The S&P 500 had about 90 stocks before March 1957. Long memory in the size of the moves can also be produced by occasional shifts in the level of volatility, such as the calmer markets after the 1930s, and the estimators can't tell the two apart, as Clive Granger and Namwon Hyung showed for the S&P 500.[^gh] Either way, a shock to volatility fades slowly. Lo's test has been criticised for rejecting long memory too rarely, which is why the text leans on three measures and the memory-free paths.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and calculates the [Hurst exponent](/projects/financetoolkit/docs/risk/hurst-exponent) and the long memory tests. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Lo's paper above, for the modified rescaled range and why the classic one overstates memory. Granger and Hyung, [Occasional Structural Breaks and Long Memory with an Application to the S&P 500 Absolute Stock Returns](https://doi.org/10.1016/j.jempfin.2003.03.001){:target="_blank"} (Journal of Empirical Finance, 2004). On this site, [Are Stock Prices a Random Walk?](/articles/random-walk-stock-prices), on the short-term carry-on and reversal of daily moves.

{% include ft-charts-script.html %}
