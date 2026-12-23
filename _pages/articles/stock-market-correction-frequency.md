---
title: "Stock Market Corrections: A 10% Fall About Every Two Years"
seo_title: "Stock Market Correction Frequency: Every S&P 500 Fall of 10% Since 1928"
date: 2034-02-07 15:00:00 +0100
last_modified_at: 2034-02-07
permalink: /articles/stock-market-correction-frequency
excerpt: "From 1950 to 2025 the S&P 500 fell 10% or more 39 times, about once every two years, and two in three of those falls stopped before 20%. A random walk gives almost the same odds."
description: "Stock market correction frequency: the S&P 500 fell 10% or more 39 times from 1950 to 2025, about once every two years, and two in three falls stopped before 20%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A fall of 10% gets called a correction, and each one brings the question whether it is the start of something worse. Three-quarters of a century of daily closes shows how often they came and how often they went on."
key_points:
  - "From 1950 to 2025 the S&P 500 fell 10% or more 39 times, about once every two years, and two in three of those falls stopped before 20%."
  - "The chance that a fall went on to 20% was close to that of a random walk with the index's own rise and swings: about one in three from 10% down, and about six in ten from 15% down."
  - "The count depends on which high a fall is measured from: counted only from record highs, there were 24 falls, and almost half went on to 20%."
cover:
  image: /assets/images/articles/stock-market-correction-frequency/cover.jpg
  alt: "Black and white photograph of a wooden roller coaster with several rises and dips running along a pier over Lake Pontchartrain, with a pavilion, a lighthouse and a wooden deck in front."
  credit: "West End, New Orleans, Scenic Railway over Lake Pontchartrain, Detroit Publishing Co., about 1901, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:West_End_New_Orleans_Scenic_Railway_over_Lake_Pontchartrain.tif"
  position: "50% 45%"
  creator: "Detroit Publishing Co."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 8 April 2025 the S&P 500 closed about 19% below its record of February, six days after the United States announced sweeping new tariffs on its trading partners. By the end of June it was back at a record. It came close to the 20% that marks a bear market, but the fall stopped short, as most falls of 10% did.

How often does a fall of 10% happen, and how often does it turn into a bear market? From 1950 to 2025 the S&P 500 fell 10% or more 39 times, about once every two years, and two in three of those falls stopped before 20%. The chance of going on was close to that of a random walk, a market that rises on average and moves at random from one day to the next. This matters for anyone who sets a risk budget or has to explain a fall to a client: a fall of 10% was a normal part of owning shares, and the index still ended 2025 about 400 times higher than at the end of 1949, before dividends. I use the daily closes of the S&P 500 from 1928 to 2025, with 1950 as the start of the main sample.

## A Fall of 10% Came About Every Two Years

A correction has no official definition. The market convention calls a fall of 10% from a high a correction and a fall of 20% a bear market. For bear markets I use the same rule as in the article on [bear markets](/articles/bear-market-history): one starts at a high once the index has closed 20% below it, and it ends at its lowest close before a rise of 20% from there. Between two bear markets, a fall of 10% is measured from the highest close so far, and it is over once the index closes at that high again. Every bear market passed the 10% line on its way down, so each fall of 10% or more is counted once, either as one that stopped before 20% or as one that went on.

Most of them ended as a correction:

{% capture code_each %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))


def bear_markets(values, down=0.2, up=0.2):
    """(high, low) of every fall of 20% from a high, to the lowest close before a rise of 20%."""
    rows, state, peak, trough, start = [], "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((start, trough))
            state, peak = "bull", i
    return rows


def falls_from(values, first, last, line=0.10):
    """Falls of 10% from the highest close so far, each over once the index is back at that high."""
    rows, high, i = [], first, first + 1
    while i <= last:
        if values[i] >= values[high]:
            high, i = i, i + 1
            continue
        if values[i] <= values[high] * (1 - line):
            low, j = i, i
            while j <= last and values[j] < values[high]:
                if values[j] < values[low]:
                    low = j
                j += 1
            rows.append((high, low, j if j <= last else None))
            high, i = (j, j + 1) if j <= last else (last, last + 1)
            continue
        i += 1
    return rows


def all_falls(close, line=0.10):
    """Every fall of 10% or more, counted once: those inside bull markets and the bear markets."""
    values, dates = close.to_numpy(), close.index
    bears = bear_markets(values)
    rows, first = [], 0
    for high, low in bears:
        rows += [(h, lo, b, False) for h, lo, b in falls_from(values, first, high, line)]
        first = low
    rows += [(h, lo, b, False) for h, lo, b in falls_from(values, first, len(values) - 1, line)]
    for high, low in bears:
        back = np.where(values[low:] >= values[high])[0]
        rows.append((high, low, low + back[0] if len(back) else None, True))
    out = []
    for high, low, back, bear in rows:
        cross = high + np.argmax(values[high:] <= values[high] * (1 - line))
        out.append({"High": dates[high], "Low": dates[low], "Cross": dates[cross], "Back": dates[back] if back is not None else pd.NaT, "Fall": values[low] / values[high] - 1, "Bear": bear})
    return pd.DataFrame(out).sort_values("High").reset_index(drop=True)


falls = all_falls(close)
since = falls[falls["High"] >= "1950-01-01"]
months_back = (since["Back"] - since["Cross"]).dt.days / 30.44

print(falls)
print(len(since), since["Bear"].sum(), since.loc[~since["Bear"], "Fall"].median())
print(months_back.median(), (months_back <= 6).mean(), (months_back <= 12).mean())
```
{% endcapture %}
{% include ft-chart.html id="cfq-each" src="/assets/data/article-charts.json" label="Fall from the high to the low of every S&P 500 fall of 10% or more, stopped before 20% or went on, 1950 to 2025 and 1928 to 2025" code=code_each mcp="What were the daily closes of the S&P 500 index ^GSPC from 1928 to 2025, using Yahoo Finance data?" %}

**From 1950 to 2025 the S&P 500 fell 10% or more about once every two years, and 26 of the 39 falls stopped before 20%.** The typical one of those took about 14% off the index. Most of them were also over within months. Counted from the day the index first closed 10% below its high, half of all 39, bear markets included, were back at the old high within about six months.

The years before 1950 were a different market. In the Depression and the war years, from 1928 to 1949, the index fell 10% or more 26 times, and more than half of those falls went on to 20%.

## A Random Walk Gives About the Same Odds

The idea to test against is the random walk. Eugene Fama described stock prices in 1965 as a series in which each change is independent of the ones before it, so that past moves say nothing about the next one.[^fama] Adrian Pagan and Kirill Sossounov later found that a random walk explains the bull and bear markets in share prices about as well as more complex models do.[^pagan] If prices move like that, a fall of 10% carries no message of its own. The chance that it goes on to 20% before the index is back at its high then depends only on how far the index has already fallen, how much it rises on average and how much it swings.

For a random walk with the S&P 500's own average rise and daily swings since 1950, that chance is about three in ten from 10% down. The index came close to it at almost every depth:

{% capture code_odds %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))


def bear_markets(values, down=0.2, up=0.2):
    """(high, low) of every fall of 20% from a high, to the lowest close before a rise of 20%."""
    rows, state, peak, trough, start = [], "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((start, trough))
            state, peak = "bull", i
    return rows


def falls_from(values, first, last, line=0.10):
    """Falls of 10% from the highest close so far, each over once the index is back at that high."""
    rows, high, i = [], first, first + 1
    while i <= last:
        if values[i] >= values[high]:
            high, i = i, i + 1
            continue
        if values[i] <= values[high] * (1 - line):
            low, j = i, i
            while j <= last and values[j] < values[high]:
                if values[j] < values[low]:
                    low = j
                j += 1
            rows.append((high, low))
            high, i = (j, j + 1) if j <= last else (last, last + 1)
            continue
        i += 1
    return rows


def all_falls(close, line=0.10):
    """Every fall of 10% or more, counted once: those inside bull markets and the bear markets."""
    values, dates = close.to_numpy(), close.index
    bears = bear_markets(values)
    rows, first = [], 0
    for high, low in bears:
        rows += falls_from(values, first, high, line)
        first = low
    rows += falls_from(values, first, len(values) - 1, line) + bears
    return pd.DataFrame([(dates[h], values[lo] / values[h] - 1) for h, lo in rows], columns=["High", "Fall"])


def record_high_falls(close, line=0.10):
    """Falls of 10% or more counted from record closes only."""
    values, dates = close.to_numpy(), close.index
    return pd.DataFrame([(dates[h], values[lo] / values[h] - 1) for h, lo in falls_from(values, 0, len(values) - 1, line)], columns=["High", "Fall"])


# a random walk with the index's daily drift and volatility since 1950 (in logs): the chance that,
# once it is a share x below its high, it reaches 20% below before it gets back to the high
log_returns = np.log(close.loc["1950-01-01":]).diff().dropna()
k = -2 * log_returns.mean() / log_returns.var()

falls = all_falls(close)
falls = falls[falls["High"] >= "1950-01-01"]
records = record_high_falls(close)
records = records[records["High"] >= "1950-01-01"]

for depth in [0.10, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19]:
    random_walk = (1 - (1 - depth) ** k) / (1 - 0.8**k)
    any_high = falls.loc[falls["Fall"] <= -depth, "Fall"]
    record = records.loc[records["Fall"] <= -depth, "Fall"]
    print(depth, (any_high <= -0.2).mean(), (record <= -0.2).mean(), random_walk)
```
{% endcapture %}
{% include ft-chart.html id="cfq-odds" src="/assets/data/article-charts.json" label="Share of S&P 500 falls that went on to 20% by how far the index had already fallen, against a random walk, 1950 to 2025" code=code_odds mcp="What were the daily closes of the S&P 500 index ^GSPC from January 1950 to December 2025, using Yahoo Finance data?" %}

**From 10% down, one in three falls went on to 20%, and from 15% down about six in ten did, close to what a random walk gives.** A fall of 10% therefore said little about the next 10% beyond what the index's normal ups and downs already imply. The deeper a fall went, the likelier it was to go on, but that follows from the arithmetic, as the closer the index is to the 20% line, the shorter the way left.

The random walk only misses at the very end. Several falls turned within a point or so of 20%, such as those of 1990, 1998, 2011 and 2018, so from 19% down the index went on far less often than a random walk would. That gap is too large to be chance, and it is my reading that buyers, or central banks, stepped in at those levels. The data shows the turn, not its cause.

## The Falls Came in Bunches

Once every two years is an average, and the falls did not keep to it. After the summer of 1990, when Iraq invaded Kuwait, the index went seven years without a new fall of 10%, until the Asian financial crisis reached Wall Street in October 1997. Five more followed in the next five years, through the end of the dot-com bubble, and then came another quiet stretch that lasted until the financial crisis began in late 2007:

{% capture code_dd %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))

# the lowest close of each week against the highest close since January 1950
weekly_low = close.resample("W-FRI").min()
weekly_high = close.cummax().resample("W-FRI").max()
below_high = (weekly_low / weekly_high - 1).dropna()
below_high.index = close.index.to_series().resample("W-FRI").max().loc[below_high.index]  # the week's last trading day

print(below_high)
```
{% endcapture %}
{% include ft-chart.html id="cfq-dd" src="/assets/data/article-charts.json" label="How far the S&P 500 was below its highest close since 1950, lowest close of each week, 1950 to 2025" code=code_dd mcp="How far below its highest close since 1950 was the S&P 500 index ^GSPC each week from 1950 to 2025, using daily Yahoo Finance closes?" %}

**The random walk got the odds right but not the timing: the index had fewer falls of 10% than a random walk, and much longer quiet stretches.** I ran a random walk with the same average rise and swings 300 times over the same 76 years. The typical run had about 50 falls of 10%, and only about one run in 40 had a quiet stretch as long as seven years.

The market's swings come in calm and turbulent spells, as the article on [volatility clustering](/articles/volatility-clustering-garch) shows. Falls of 10% came mostly in the turbulent spells, often several close together, and a calm spell could last for years without one.

## Where It Misleads

### Counted From Record Highs, Almost Half Went On

Which high a fall is measured from changes both numbers. Counted only from record closes, the S&P 500 fell 10% or more 24 times from 1950 to 2025, about once every three years, and 11 of those falls went on to 20%, almost half. Against the same random walk, the index then went on more often than expected from 10% down, so the close fit holds for one way of counting and not for the other.

The rule I use also counts falls that start from the high of a rebound inside a long decline. The fall from August to October 2002 is the clearest case. It counts as one that stopped before 20%, because it started from a rebound after the low of July 2002, yet measured from the record of March 2000 it was the last leg of the bear market after the dot-com bubble. What holds under both rules is that more than half of the falls of 10% stopped before 20%.

### Monthly Averages Miss Half the Falls

Robert Shiller's monthly stock prices, which many long-run studies use, are averages of the daily closes in each month. That smooths away the fastest falls: by the same rule they hold only 20 falls of 10% or more since 1950, against 39 in the daily closes. The fall of early 2020, from a record in February to a low a month later while the pandemic spread, shrinks to less than 20% in monthly averages. The share that went on, about a third, is about the same in both, so the monthly data changes how often a fall happens and not the odds once one has started.

## What This Means for a Risk Budget

Shares rose over the long run, and falls of 10% were part of the way up: from 1950 to 2025 the S&P 500 had one about every two years and still rose about 400 times, before dividends. Two in three of those falls stopped before 20%, and half were back at the old high within about six months of crossing the 10% line.

**A fall of 10% on its own said little about what came next: the chance that it went on to 20% was about that of a random walk with the index's own rise and swings.** For a stress test or a risk budget, that makes a fall of 10% an ordinary event, with one in three as a fair historical base rate for a bear market from there. It rests on 39 falls, a small sample, and it moves with the counting rule, to almost one in two when falls are measured only from record highs.

The random walk does fail on the timing. Falls came in bunches in turbulent spells and were absent for years in calm ones. In my reading, a measure of how turbulent the market already is tells more about the chance of the next fall than the time since the last one. The base rate would change if falls went on to 20% far more often than one in three for a long stretch, as they did from 1928 to 1949, when the index barely rose and swung much more.

[^fama]: [Eugene F. Fama, Random Walks in Stock Market Prices, Financial Analysts Journal 21(5), 1965](https://doi.org/10.2469/faj.v21.n5.55){:target="_blank"}
[^pagan]: [Adrian Pagan and Kirill Sossounov, A simple framework for analysing bull and bear markets, Journal of Applied Econometrics 18(1), 2003](https://ideas.repec.org/a/jae/japmet/v18y2003i1p23-46.html){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 index (^GSPC) from Yahoo Finance, 30 December 1927 to 31 December 2025, and Robert Shiller's monthly US stock market data, January 1950 to December 2025, as a check.

**How the series are built:** the S&P 500 is a price index without dividends. Before March 1957, when the 500-stock index began, the daily series is its smaller predecessor. Shiller's price is the monthly average of the daily closes.

**What I did to it:** a bear market starts at a high once the index has closed 20% below it, and ends at the lowest close before the index has risen 20% from it, the same 27 bear markets as in the article on bear markets. Between two bear markets, a fall of 10% is measured from the highest close so far and is over once the index closes at that high again, so each fall of 10% or more is counted once. The main sample takes the falls with a high from 1950. The time back to the high is counted from the first close 10% below it. The random walk has the daily drift and volatility of the index's log prices from 1950 to 2025, 7.9% and 15.8% a year, and its chance of reaching 20% below a high before getting back to it follows from the gambler's ruin formula with drift, given in the chart's note. For the timing, I simulated that random walk 300 times over 76 years and counted its falls by the same rule. The record-high count measures every fall of 10% from a record close until the record is regained.

**Limits:** 39 falls since 1950 are a small sample, and the 13 that went on to 20% are the same 13 behind every bar of the odds chart. The 10% and 20% lines are conventions, and the counts change with them and with the high a fall is measured from. The index leaves out dividends and inflation, and the random walk leaves out the calm and turbulent spells of real markets.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the S&P 500's prices and Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene F. Fama, [Random Walks in Stock Market Prices](https://doi.org/10.2469/faj.v21.n5.55){:target="_blank"} (Financial Analysts Journal, 1965). Adrian Pagan and Kirill Sossounov, [A simple framework for analysing bull and bear markets](https://ideas.repec.org/a/jae/japmet/v18y2003i1p23-46.html){:target="_blank"} (Journal of Applied Econometrics, 2003). Asger Lunde and Allan Timmermann, [Duration Dependence in Stock Prices: An Analysis of Bull and Bear Markets](https://ideas.repec.org/a/bes/jnlbes/v22y2004p253-273.html){:target="_blank"} (Journal of Business & Economic Statistics, 2004).

{% include ft-charts-script.html %}
