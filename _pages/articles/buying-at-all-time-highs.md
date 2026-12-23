---
title: "Is It a Bad Time to Buy Stocks at an All-Time High?"
seo_title: "Buying at All-Time Highs: S&P 500 Records Since 1928 Tested"
date: 2032-05-25 15:00:00 +0200
last_modified_at: 2028-08-24
permalink: /articles/buying-at-all-time-highs
excerpt: "From 1928 to 2024 the S&P 500 rose about 8% in the year after a record close, the same as after any other day. What a record did come with was calm: in the month after one, the index swung about a quarter less."
description: "Is buying stocks at an all-time high a bad idea? S&P 500 record closes from 1928 to 2025 tested: the return and volatility after a record against any other day."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Many investors hold back when the market stands at a record and wait for a dip. I checked what followed every day the S&P 500 closed at a record since 1928."
key_points:
  - "The year after a record was as good as the year after any other day: the S&P 500 rose about 8% on average either way."
  - "The market was calmer after a record: in the following month it swung about a quarter less than after other days."
  - "A record gave no protection against a crash: about one in five was followed by a fall of a fifth or more within a year, and the record of 1929 took 25 years to come back."
cover:
  image: /assets/images/articles/buying-at-all-time-highs/cover.jpg
  alt: "Painting of a man in a dark coat seen from behind, standing on a rocky summit and looking out over a sea of fog with mountain peaks rising from it."
  credit: "Caspar David Friedrich, Wanderer above the Sea of Fog, about 1817, Hamburger Kunsthalle, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Caspar_David_Friedrich_-_Wanderer_above_the_sea_of_fog.jpg"
  position: "50% 20%"
  creator: "Caspar David Friedrich"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between the end of 1927 and the end of 2025 the S&P 500 closed at a record on about one trading day in 17. In 1995 alone it set 77 of them.

Is a record a bad time to buy? Over the next year it made no difference: the index rose about 8% on average after a record, the same as after any other day. A record did come with calmer markets, though not with less risk of a crash. That matters for anyone who keeps cash on the side when the market is at a high, waiting for a dip. History gives no sign that waiting led to a better start. I use the daily closes of the S&P 500 from 1928 to 2025, with five other stock markets as a check.

## Where the Fear of Buying at a Record Comes From

A record is the most visible price there is, and buying there feels like buying at the top. Psychologists call this anchoring: people judge a price against a reference point, even when that point says little about what comes next. In a 2012 paper, Jun Li and Jianfeng Yu tested it on the Dow Jones Industrial Average. They found that when the Dow was close to its highest level ever, it went on to earn less.[^ly]

The textbook view says a record should tell you nothing. In an efficient market, as Eugene Fama described it in 1970, prices already reflect what is known, so a past price, a record or not, tells you little about the next one.[^fama] Records are common enough to test that, but they come in runs, with long droughts between them:

{% capture code_records %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"]

# a record is a close above every earlier close
record = close >= close.cummax()
record.iloc[0] = False
records_per_year = record.groupby(close.index.year).sum()
```
{% endcapture %}
{% include ft-chart.html id="ath-records" src="/assets/data/article-charts.json" label="Days the S&P 500 closed at a record, per year, 1928 to 2025" code=code_records mcp="Using daily S&P 500 (^GSPC) closes from Yahoo Finance between 30 December 1927 and 31 December 1929, what was the drawdown from the highest close so far at the end of each month?" %}

**Records came in bunches, and after September 1929 there was not a single one for 25 years.** That long wait is the picture many investors carry with them. The record of September 1929 came about six weeks before the Wall Street crash. Shorter but still long breaks followed the records of 2000, when the dot-com bubble burst, and of 2007, the year before the financial crisis.

## A Record Was an Ordinary Day to Buy

To see whether a record was a worse starting point, I took every trading day from 1928 to 2024 and measured how much the index rose over the following year. I then grouped the days by how far the index stood below its record at the time. Whatever the starting point, the next year looked much the same:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"]

distance = close / close.cummax() - 1
next_year = close.shift(-252) / close - 1

groups = pd.cut(distance, [-1, -0.2, -0.1, -0.05, -1e-12, 1], labels=["More than 20% below", "10% to 20% below", "5% to 10% below", "Up to 5% below", "At a record"])
data = pd.DataFrame({"Group": groups, "Next year": next_year}).iloc[1:].dropna()

average_return = data.groupby("Group", observed=True)["Next year"].mean()
share_higher = data.groupby("Group", observed=True)["Next year"].apply(lambda x: (x > 0).mean())
```
{% endcapture %}
{% include ft-chart.html id="ath-returns" src="/assets/data/article-charts.json" label="Return of the S&P 500 over the next year, by how far it was below its record, 1928 to 2024" code=code_returns mcp="Using S&P 500 (^GSPC) closes from Yahoo Finance, what was the close at the end of each year from 1994 to 1998, and how much did the index rise in each of those years?" %}

**In the year after a record the S&P 500 rose about 8% on average, the same as in the year after any other day.** In both cases it was higher a year later about seven times in ten. Buying after a fall didn't clearly do better either.

So over the century as a whole, a record did not mean a worse year ahead. My reading is that two forces cancel out. A market at a record has been rising, and such momentum tends to carry on for a while. It has also often become expensive, which weighs on the years after.

## Markets Were Calmer After a Record

Where a record did make a difference was in how much the market moved. Volatility measures that: how far prices typically swing up and down, expressed per year. I measured it over the month after each day. The market was calmest after a record or just below one:

{% capture code_volatility %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"]
daily = close.pct_change()

distance = close / close.cummax() - 1
groups = pd.cut(distance, [-1, -0.2, -0.1, -0.05, -1e-12, 1], labels=["More than 20% below", "10% to 20% below", "5% to 10% below", "Up to 5% below", "At a record"])

# volatility of the next 21 trading days, scaled to a year
next_month_volatility = daily[::-1].rolling(21).std()[::-1].shift(-1) * np.sqrt(252)

# the deepest fall from a peak within the next 252 trading days
values = close.to_numpy()
fall = np.full(len(values), np.nan)
for i in range(len(values) - 252):
    window = values[i : i + 253]
    fall[i] = (window / np.maximum.accumulate(window) - 1).min()

data = pd.DataFrame({"Group": groups, "Volatility": next_month_volatility, "Fall": fall}, index=close.index).iloc[1:]
volatility = data.groupby("Group", observed=True)["Volatility"].mean()
chance_of_fall = data.dropna(subset=["Fall"]).groupby("Group", observed=True)["Fall"].apply(lambda x: (x <= -0.2).mean())
```
{% endcapture %}
{% include ft-chart.html id="ath-volatility" src="/assets/data/article-charts.json" label="Volatility of the S&P 500 in the next month and chance of a 20 percent fall within a year, by how far it was below its record" code=code_volatility mcp="Using daily S&P 500 (^GSPC) closes from Yahoo Finance from 1 January 2007 to 31 December 2009, what was the drawdown from the highest close so far at the end of each month?" %}

**In the month after a record the market swung about a quarter less than after other days, a gap too large to be chance.** The calm simply carried on from before. Quiet weeks tend to follow quiet weeks, as I showed in the article on [volatility clustering](/articles/volatility-clustering-garch), and markets mostly climb to records in quiet times. The wildest months came in the middle of long, deep falls, far below a record.

That calm didn't make a record safe. About one record in five was followed by a fall of 20% or more within a year, the usual threshold of a bear market. From a day just below a record the chance was about the same.

## A Record Can Take Decades to Come Back

The averages hide the cases that shape how people think about records. In 1929, and in Japan in 1989, a record was the top for decades:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"]

close.index = close.index.to_timestamp()

sp500 = close["^GSPC"].dropna()
nikkei = close["^N225"].dropna()

# each index against its record close, end of each month
peak_1929 = sp500.loc["1929"].idxmax()
peak_1989 = nikkei.loc["1989"].idxmax()
sp500_after = (sp500.loc[peak_1929:"1955-12-31"] / sp500[peak_1929] * 100).resample("ME").last()
nikkei_after = (nikkei.loc[peak_1989:] / nikkei[peak_1989] * 100).resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="ath-decades" src="/assets/data/article-charts.json" label="S&P 500 after its 1929 record and Nikkei 225 after its 1989 record, record close = 100" code=code_decades mcp="Using Nikkei 225 (^N225) closes from Yahoo Finance, what was the close at the end of each year from 1989 to 2024?" %}

**The S&P 500's record of 1929 took 25 years to come back, and Japan's record at the end of 1989 took 34.** By 1932 the S&P 500 had lost more than four fifths of its value, and the Nikkei 225, which peaked at the top of Japan's bubble economy, lost about as much by 2009. Both records came at the end of a long boom, with shares priced far above their earnings. My reading is that the warning sat in that price, which the [cyclically adjusted P/E](/articles/cape-ratio-predictive-power) measures, and not in the record itself.

The century-long average also hides how much the answer moved between periods and countries:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit


def after_record(ticker, skip):
    """Average return over the next 252 trading days after a record and after other days."""
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data(period="daily")["Close"].dropna()
    data = pd.DataFrame({"Record": close >= close.cummax(), "Next year": close.shift(-252) / close - 1}).iloc[skip:]
    return data


# the S&P 500 by period
sp500 = after_record("^GSPC", 1)
by_period = {f"{start} to {end}": sp500.loc[start:end].dropna().groupby("Record")["Next year"].mean() for start, end in [("1928", "1953"), ("1954", "1989"), ("1990", "2011"), ("2012", "2024")]}

# six markets, each on its own trading days; outside the US the first year of data only serves as history
by_market = {}
for ticker in ["^GSPC", "^N225", "^FTSE", "^GDAXI", "^GSPTSE", "^HSI"]:
    data = after_record(ticker, 1 if ticker == "^GSPC" else 252)
    by_market[ticker] = data.dropna().groupby("Record")["Next year"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ath-checks" src="/assets/data/article-charts.json" label="Return in the year after a record and after other days, by period and by market" code=code_checks mcp="Using daily closes from Yahoo Finance, what were the S&P 500 (^GSPC) and the S&P/TSX Composite (^GSPTSE) at the end of each year from 2012 to 2025?" %}

From 1990 to 2011 a record was followed by a clearly better year than other days were, mostly because nearly all records of that period fell in the boom of the 1990s. Since 2012 a record has been followed by a clearly worse year, which is the direction Li and Yu found. In other markets it was just as mixed: Japan and Germany did better after a record, Britain, Canada and Hong Kong did worse. More often than not a record came before a somewhat weaker year, but the tendency is slight at most, and too unsteady to plan around.

Counting dividends doesn't change the picture either. With dividends reinvested, the year after a record and the year after other days were again about the same.

## What This Means for Timing an Investment

The textbook view holds up well here. Stocks earn more than cash over time because they carry more risk, and in the short run their prices move close to randomly, so a record is neither a warning nor a promise. The year after a record was as good as the year after any other day, and records came in long runs, so a rule that waits for a dip can wait through years of rising prices. The articles on [lump sum versus dollar-cost averaging](/articles/dollar-cost-averaging-vs-lump-sum) and on [missing the best days](/articles/missing-best-days) show what that waiting cost.

What a record does change is measured risk. Markets are calm after a record, so any model that sizes a position by recent swings, such as [volatility targeting](/articles/volatility-targeting-strategy), will hold more equities at a record. That is reasonable for the month ahead, but it is no reason to go easier on a stress test, because about one record in five was still followed by a bear market within a year. For a long horizon the measure to watch is valuation, which carried the warning in 1929 and 1989, rather than the record itself.

[^ly]: [Li, J., and Yu, J. (2012). Investor attention, psychological anchors, and stock return predictability. Journal of Financial Economics, 104(2), 401-419](https://ideas.repec.org/a/eee/jfinec/v104y2012i2p401-419.html){:target="_blank"}
[^fama]: [Fama, E. F. (1970). Efficient Capital Markets: A Review of Theory and Empirical Work. Journal of Finance, 25(2), 383-417](https://doi.org/10.2307/2325486){:target="_blank"}

### Data and method

**Source.** Daily closes of the S&P 500 price index from 30 December 1927 to 31 December 2025, and of the Nikkei 225, FTSE 100, DAX, S&P/TSX Composite and Hang Seng from the start of their daily data, all from Yahoo Finance. The total return check uses the daily Fama-French market factor and risk-free rate from Kenneth R. French's data library. Data to 31 December 2025.

**How the series is built.** The 500-stock index started in March 1957; before that the series is the S&P 90, an index of 90 large companies. The price indices leave out dividends, except the DAX, which reinvests them. The other markets' indices are in their own currency.

**What I did to it.** A record is a close above every earlier close in the data, which gives 1,435 record days for the S&P 500. For each trading day I took the price return over the next 252 trading days, the annualised standard deviation of the daily returns over the next 21 trading days and the deepest fall from a peak within the next 252 trading days, so the last day with a full year after it is in December 2024. Records come in runs, so I grouped the days by calendar year to judge whether a gap could be chance: the gap in the next year's return has a t-value of 0.0 over 1928 to 2024, the gap in volatility one of -4.1. Outside the US the first year of each index only serves as history. The calm after a record also held in four of the five other markets.

**Limits.** The data starts at the end of 1927, so the records of 1928 are counted against a short history; leaving out 1928 and 1929 hardly changes the result. Overlapping one-year windows make the averages smoother than the number of days suggests. The test looks at the index as a whole, not at single stocks, where George and Hwang found that nearness to the high of the past year mattered. Li and Yu measured how close the Dow stood to its record on a sliding scale, where I only split the days into records and other days.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the [historical prices](/projects/financetoolkit/docs/toolkit) of the indices with Yahoo Finance as the source, and the Fama-French factor returns of its [performance module](/projects/financetoolkit/docs/performance). Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Li, J., and Yu, J. (2012). [Investor attention, psychological anchors, and stock return predictability](https://ideas.repec.org/a/eee/jfinec/v104y2012i2p401-419.html){:target="_blank"}. Journal of Financial Economics.
- George, T. J., and Hwang, C.-Y. (2004). [The 52-Week High and Momentum Investing](https://doi.org/10.1111/j.1540-6261.2004.00695.x){:target="_blank"}. Journal of Finance.

{% include ft-charts-script.html %}
