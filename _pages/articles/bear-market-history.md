---
title: "Bear Markets Since 1928: How Deep and How Long They Were"
seo_title: "Bear Market History: Every S&P 500 Fall of 20% Since 1928"
date: 2033-12-27 15:00:00 +0100
last_modified_at: 2033-12-27
permalink: /articles/bear-market-history
excerpt: "The S&P 500 had 27 bear markets from 1928 to 2025. The typical one took about a third off the index, and those that came with a recession fell further. Counted from record highs, the typical fall took twice as long."
description: "Bear market history: the S&P 500 fell 20% or more 27 times from 1928 to 2025, typically by about a third, and further when a recession came with it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A fall of 20% is the line most investors use for a bear market. Almost a century of daily closes shows how far and how long the S&P 500 fell once it crossed that line, and what made the difference."
key_points:
  - "The S&P 500 had 27 bear markets from 1928 to 2025, counting a 20% rebound as the end of one. The typical one took about a third off the index over about eight months."
  - "The 16 bear markets that came with a recession fell further: by about 39% in the typical case, against 29% for those without one."
  - "Counted from record highs instead, there were 12 falls of 20% or more: about as deep, but twice as long, at about 16 months from the record to the low."
cover:
  image: /assets/images/articles/bear-market-history/cover.jpg
  alt: "Painting of a mother bear and three cubs climbing and playing on a broken pine tree in a misty forest in the early morning."
  credit: "Morning in a Pine Forest, Ivan Shishkin and Konstantin Savitsky, 1889, public domain (Tretyakov Gallery, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Shishkin,_Ivan_-_Morning_in_a_Pine_Forest.jpg"
  position: "50% 55%"
  creator: "Ivan Shishkin and Konstantin Savitsky"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 23 March 2020 the S&P 500 closed 34% below its record of a month earlier, while the pandemic shut down one country after another. Measured from the high to the low, it was the shortest bear market in the index's history, at 33 days. In 1973 and 1974, when the oil embargo and inflation hit the economy, a fall of almost half took 21 months.

How deep and how long is a bear market? From 1928 to 2025 the S&P 500 fell 20% or more 27 times, and the typical fall took about a third off the index over about eight months. The bear markets that came with a recession fell further than the others. How long a bear market lasts depends a lot on how it is counted, though: measured from record highs, the typical fall took twice as long. That matters for anyone who puts a market fall into a stress test or a risk budget, because the history says what a plausible fall looks like. I use the daily closes of the S&P 500 from 1928 to 2025, the US recession dates, and Robert Shiller's monthly stock prices from 1871 as a check.

## The 20% Line Is a Rule of Thumb

A bear market has no official definition. The line of a 20% fall from a high is a market convention, and it is the one I use: a bear market starts at a high once the index has closed 20% below it, and it ends at its lowest close, once the index has risen 20% from that low. A rebound of 20% ends a bear market even when the index is still far below its old high, so the slide from 1929 to 1932 counts as several bear markets here, and the falls of 2000 to 2002 and 2007 to 2009 as two each.

Economists date bull and bear markets with fixed rules of their own. Adrian Pagan and Kirill Sossounov built an algorithm in 2003 that sorts a series of share prices into bull and bear periods, and found that "a pure random walk provides as good an explanation of bull and bear markets" as more complex models of returns.[^pagan] Asger Lunde and Allan Timmermann studied whether the chance that a bull or bear market ends depends on how long it has lasted.[^lunde]

By this rule the S&P 500 had 27 bear markets from 1928 to 2025. Almost half of them came in the fourteen years from the Wall Street Crash of 1929 to the early years of the Second World War:

{% capture code_index %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, rows = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((dates[start], dates[trough], values[trough] / values[start] - 1))
            state, peak = "bull", i
    return pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])


bears = bear_markets(close)
in_bear = pd.Series(False, index=close.index)
for peak, trough in zip(bears["Peak"], bears["Trough"]):
    in_bear.loc[peak:trough] = True

print(bears)
print(len(bears), in_bear.mean())
```
{% endcapture %}
{% include ft-chart.html id="bmh-index" src="/assets/data/article-charts.json" label="S&P 500 index on a log scale with its 27 bear markets from the high to the low, 1928 to 2025" code=code_index mcp="What were the daily closes of the S&P 500 index ^GSPC from 1928 to 2025, using Yahoo Finance data?" %}

**From the high to the low, the S&P 500 spent about a fifth of its trading days from 1928 to 2025 in a bear market.** After the war they came far less often: 15 in the eight decades from 1946, against 12 from 1929 to 1942. The worst single one by this count was the fall from late 1931 to the summer of 1932, at the bottom of the Depression, when the index lost 62% in seven months.

## A Typical Bear Market Took a Third in Eight Months

The median bear market, the one in the middle when they are lined up, took 33% off the index over about eight months from the high to the low. Two in three reached their low within a year, and eight of the 27 fell by more than 40%. After 1945 the falls were a little smaller and slower, with a median of 28% over about a year.

The economy made the largest difference. A bear market counts here as one with a recession when the US economy was in recession at any point between its high and its low, which holds for 16 of the 27:

{% capture code_each %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
economics = Economics(start_date="1927-01-01", end_date="2025-12-31")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))

recession = economics.get_recession_indicator()["United States"].astype(int)
recession.index = pd.to_datetime(recession.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, rows = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((dates[start], dates[trough], values[trough] / values[start] - 1))
            state, peak = "bull", i
    return pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])


bears = bear_markets(close)
bears["Months"] = (bears["Trough"] - bears["Peak"]).dt.days / 30.44

# a recession month anywhere from the month of the high to the month of the low
bears["Recession"] = [
    recession.loc[peak.to_period("M").to_timestamp():trough.to_period("M").to_timestamp()].sum() > 0
    for peak, trough in zip(bears["Peak"], bears["Trough"])
]

print(bears)
print(bears.groupby("Recession")[["Fall", "Months"]].median())
```
{% endcapture %}
{% include ft-chart.html id="bmh-each" src="/assets/data/article-charts.json" label="Fall and length in months of each S&P 500 bear market, with and without a recession, 1929 to 2022" code=code_each mcp="What were the daily closes of the S&P 500 index ^GSPC from 1928 to 2025 using Yahoo Finance data, and in which months of those years was the United States in recession according to the NBER recession indicator?" %}

**The bear markets with a recession fell by about 39% in the typical case, against 29% for those without one.** That gap is unlikely to be chance. They also lasted a little longer, about ten months against seven and a half, but that difference could simply be chance. The falls without a recession were often sharp and short, such as the crash of October 1987, when the index lost about a third in less than four months and the economy kept growing.

After 1945 the gap in the fall was smaller and rests on only 15 bear markets, so on its own it could be chance. But the two deepest falls after the war, in 1973 and 1974 and in the financial crisis of 2007 and 2008, both came with a recession.

## The Longer It Ran, the Closer the Low

Do bear markets wear out? In the working paper version of their study, Lunde and Timmermann found that "the longer a bear market has lasted, the higher is its termination probability".[^lunde] The S&P 500's own 27 bear markets point the same way. For each age I took the bear markets that had lasted at least that long and counted how many reached their low within the next six months:

{% capture code_age %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, rows = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((dates[start], dates[trough], values[trough] / values[start] - 1))
            state, peak = "bull", i
    return pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])


bears = bear_markets(close)
months = ((bears["Trough"] - bears["Peak"]).dt.days / 30.44).to_numpy()

# of the bear markets that had lasted at least k months, the share whose low came within six more
for k in range(0, 16, 3):
    alive = (months >= k).sum()
    ended = ((months >= k) & (months < k + 6)).sum()
    print(k, alive, ended, ended / alive)
```
{% endcapture %}
{% include ft-chart.html id="bmh-age" src="/assets/data/article-charts.json" label="Share of S&P 500 bear markets that reached their low within the next six months, by the months since the high, 1929 to 2022" code=code_age mcp="What were the daily closes of the S&P 500 index ^GSPC from January 1928 to December 2025, using Yahoo Finance data?" %}

**Of the bear markets that had run for a year, about four in five reached their low within the next six months, against about one in three at the start.** By this count none took longer than 21 months to reach its low.

The first months are partly low by construction, because a fall needs time to reach 20% before it counts. And with 27 bear markets, of which only nine lasted a year, the older ages rest on a handful of cases. Counted from record highs, the pattern is the same but much weaker: of the seven falls that had run a year, three reached their low within the next six months.

The low itself is only clear in hindsight. By the rule used here, a bear market is over once the index is 20% above its low, and in the typical case that took about two months. After the low of 1947 it took a full year, and after the low of October 2022 about eight months. So even where a bear market was old, nothing in the record dated its low while it happened.

## Where It Misleads

### Counted From Record Highs, They Lasted Twice as Long

The 20% rebound rule cuts the longest falls into pieces. The other common way to count is from a record high to the lowest close before that record is regained, whatever the rebounds in between. That gives 12 falls of 20% or more from 1928 to 2025 instead of 27, and the slide that began in the Wall Street Crash becomes one fall of 86% that took almost three years to reach its low. The typical fall was about as deep as before, about a third, but it took twice as long:

{% capture code_records %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
economics = Economics(start_date="1927-01-01", end_date="2025-12-31")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))

recession = economics.get_recession_indicator()["United States"].astype(int)
recession.index = pd.to_datetime(recession.index.astype(str))


def falls_from_records(close, threshold=0.2):
    """Every fall of 20% or more from a record close, to the lowest close before the record is regained."""
    values, dates, rows, peak, k = close.to_numpy(), close.index, [], 0, 0
    while k < len(values):
        if values[k] >= values[peak]:
            peak, k = k, k + 1
            continue
        back = k
        while back < len(values) and values[back] < values[peak]:
            back += 1
        low = peak + int(np.argmin(values[peak:back]))
        if values[low] / values[peak] - 1 <= -threshold:
            rows.append((dates[peak], dates[low], values[low] / values[peak] - 1))
        peak, k = (back, back + 1) if back < len(values) else (peak, len(values))
    return pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])


falls = falls_from_records(close)
falls["Months"] = (falls["Trough"] - falls["Peak"]).dt.days / 30.44
falls["Recession"] = [
    recession.loc[peak.to_period("M").to_timestamp():trough.to_period("M").to_timestamp()].sum() > 0
    for peak, trough in zip(falls["Peak"], falls["Trough"])
]

print(falls)
print(falls[["Fall", "Months"]].median())
print(falls.groupby("Recession")["Fall"].median())
```
{% endcapture %}
{% include ft-chart.html id="bmh-records" src="/assets/data/article-charts.json" label="Fall and months to the low of each S&P 500 fall of 20 percent or more from a record high, 1929 to 2022" code=code_records mcp="How far below its previous record close did the S&P 500 index ^GSPC close on each trading day from 1928 to 2025, as a drawdown, using Yahoo Finance data?" %}

Counted this way, the typical fall took about 16 months from the record to the low, and the bust of the dot-com bubble from 2000 to 2002 took two and a half years. The falls with a recession again fell further, by about 42% against 27%, but with only 12 falls that gap could be chance.

### Seven Falls Stopped Just Short of the Line

The count depends on a round number. Seven falls of the S&P 500 stopped between 18% and 20%, and so are not in the 27. Among them were the fall of 1990, when Iraq invaded Kuwait (19.9%), the autumn of 2018, while the Fed raised rates (19.8%), and the spring of 2025, around the US tariff announcements of April (18.9%). For a portfolio they hurt about as much as the smaller bear markets, such as the 21% of 1948 and 1949. A risk model that only looks at "bear markets" leaves them out.

### Monthly Averages Miss the Fastest Ones

The longer history makes a good check, but it changes the count. Robert Shiller's data goes back to 1871, with each month's price the average of its daily closes. That smooths the fastest falls away: from 1928 the same rule finds 14 bear markets in the monthly prices instead of 27, and the fall of early 2020 is not one of them. Measured the same monthly way, the bear markets before 1928 fell about as far as the later ones, by about a third in the typical case, but took far longer to reach their low:

{% capture code_monthly %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.to_datetime(shiller.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest month before a rise of 20% from that low."""
    values, dates, rows = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((dates[start], dates[trough], values[trough] / values[start] - 1))
            state, peak = "bull", i
    return pd.DataFrame(rows, columns=["Peak", "Trough", "Fall"])


for column in ["Price", "Real Price"]:
    bears = bear_markets(shiller[column].astype(float))
    bears["Months"] = (bears["Trough"].dt.year - bears["Peak"].dt.year) * 12 + bears["Trough"].dt.month - bears["Peak"].dt.month
    early, late = bears[bears["Peak"] < "1928-01-01"], bears[bears["Peak"] >= "1928-01-01"]
    print(column, len(early), early[["Fall", "Months"]].median().tolist(), len(late), late[["Fall", "Months"]].median().tolist())
```
{% endcapture %}
{% include ft-chart.html id="bmh-monthly" src="/assets/data/article-charts.json" label="Fall of each bear market in Robert Shiller's monthly US stock prices, in price and after inflation, 1871 to 2025" code=code_monthly mcp="Using Robert Shiller's US stock market data, what were the monthly Price and Real Price of US stocks from 1871 to 2025?" %}

Before 1928 the typical bear market took more than three years to reach its low, against about 15 months from 1928 in the same monthly data. The economy of the nineteenth century had long slumps, such as the one that followed the Panic of 1873, and the stock market fell with them. After inflation the count from 1928 rises from 14 to 18. The extra falls were smaller in price, such as those of 1956 and 1966, and the years of high inflation from 1976 to 1980, when prices fell by less than a fifth but lost about 30% after inflation.

## What This Means for a Stress Test

Bear markets are a regular part of owning shares, and so is the recovery from them: the S&P 500 had 27 of them from 1928 to 2025, and it ended the period far above the high before each one. The typical bear market took about a third off the index, and the deepest took more than half, or 86% counted from the record of 1929.

For a stress test or a risk budget, that argues for a fall of about a third as the ordinary case and of half or more as the severe one, with the severe case tied to a recession. **The bear markets with a recession fell about ten percentage points further, so the severe case belongs in the recession scenario.** The length is less certain than the depth: about eight months from the high to the low by one count and about 16 by the other, with the longest falls taking two and a half to three years. Next to that, a stress test should assume the low is only known months after it happened.

What would change the finding is a deep fall without a recession, or a run of long bear markets like those in the monthly data of the nineteenth century. The series to watch next to the index are the recession indicators, keeping in mind that the NBER dates a recession only months after it starts.

[^pagan]: [Adrian Pagan and Kirill Sossounov, A simple framework for analysing bull and bear markets, Journal of Applied Econometrics 18(1), 2003](https://ideas.repec.org/a/jae/japmet/v18y2003i1p23-46.html){:target="_blank"}
[^lunde]: [Asger Lunde and Allan Timmermann, Duration Dependence in Stock Prices: An Analysis of Bull and Bear Markets, Econometric Society World Congress 2000 working paper (published in the Journal of Business & Economic Statistics, 2004)](https://ideas.repec.org/p/ecm/wc2000/1216.html){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 index (^GSPC) from Yahoo Finance, 30 December 1927 to 31 December 2025; the US business cycle dates of the National Bureau of Economic Research as a monthly recession indicator; and Robert Shiller's monthly US stock market data, January 1871 to December 2025.

**How the series are built:** the S&P 500 is a price index without dividends. Before March 1957, when the 500-stock index began, the daily series is its smaller predecessor. Shiller's price is the monthly average of the daily closes, and his real price divides it by the consumer price index.

**What I did to it:** a bear market starts at a high once the index has closed 20% below it, and ends at the lowest close before the index has risen 20% from it; the next high after that rise starts the search for the next one. The length runs from the high to the low, in months of 30.44 days. A bear market counts as one with a recession when any month from its high to its low is an NBER recession month. The near misses are the falls of 15% to 20% found by the same rule with 15% lines. The count from record highs runs from a record close to the lowest close before that record is regained. The test of the two groups is a Mann-Whitney rank test, in the chart's note.

**Limits:** 27 bear markets are a small sample, and the result for the later ages rests on a handful of them. The rule's 20% lines are a convention: other lines, or a rule that counts a fall only from a record high, give other counts and lengths. The index leaves out dividends, which were large before the 1960s, and inflation.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the S&P 500's prices, the NBER dates and Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Adrian Pagan and Kirill Sossounov, [A simple framework for analysing bull and bear markets](https://ideas.repec.org/a/jae/japmet/v18y2003i1p23-46.html){:target="_blank"} (Journal of Applied Econometrics, 2003). Asger Lunde and Allan Timmermann, [Duration Dependence in Stock Prices: An Analysis of Bull and Bear Markets](https://ideas.repec.org/a/bes/jnlbes/v22y2004p253-273.html){:target="_blank"} (Journal of Business & Economic Statistics, 2004).

{% include ft-charts-script.html %}
