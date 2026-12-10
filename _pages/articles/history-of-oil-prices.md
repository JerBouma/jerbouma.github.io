---
title: "History of Oil Prices: In Real Terms 1864 Beat 2008"
seo_title: "History of Oil Prices Since 1861, Adjusted for Inflation"
date: 2028-01-25 15:00:00 +0100
last_modified_at: 2028-01-25
permalink: /articles/history-of-oil-prices
excerpt: "A barrel of crude oil cost $8.06 in 1864, which is $161 in dollars of 2024 and more than in any later year. For the 93 years from 1880 to 1972 it averaged $25, and from 1974 to 2024 three times that."
description: "The history of oil prices from 1861 to 2024, adjusted for inflation: $161 a barrel in 1864, $25 on average from 1880 to 1972 and $77 from 1974 to 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Over 164 years the oil price had no steady trend. It had three periods with their own level, and the calm one in the middle was the exception."
key_points:
  - "A barrel of crude oil cost $8.06 in 1864, which is $161.06 in dollars of 2024, more than the average of any later year, including 2008 ($141.70) and 2011 ($155.15)."
  - "From 1880 to 1972 the barrel averaged $25.47 in dollars of 2024, and from 1974 to 2024 it averaged $77.18, three times as much."
  - "The calm did not last: the price was unchanged in 15 of the 23 years from 1948 to 1970, and from 1973 to 2024 it moved by more than 25% in 20 of the 52 years."
cover:
  image: /assets/images/articles/history-of-oil-prices/cover.jpg
  alt: "Sepia photograph of an oil field at Pithole in Pennsylvania in the 1860s, with large round wooden storage tanks, wooden derricks between the trees and horse-drawn wagons loaded with barrels."
  credit: "The United States Well at Pithole, Pennsylvania, 1860s, Frank Robbins, public domain (Library of Congress, one half of a stereo card, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:UnitedStatesWell-PitholePA.jpg"
  position: "50% 50%"
  creator: "Frank Robbins"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1864 a barrel of crude oil cost $8.06 on average in the United States. In dollars of 2024 that is $161, more than the average of any year after it, including 2008 and 2011.

Has oil become more expensive over time? Over 164 years it has not followed a steady trend. The price had three periods with their own level: an average of $70 a barrel in dollars of 2024 from 1861 to 1879, $25 over the 93 years from 1880 to 1972, and $77 from 1974 to 2024. A long-run average of the oil price is used in budgets, valuations and inflation scenarios, and an average that runs across these periods describes none of them. I follow the yearly price from 1861 to 2024 in the Bank of England's millennium of macroeconomic data, extended with the World Bank's commodity prices, and the monthly price of Brent from 1962.

## The Dearest Barrel Was Sold in 1864

The price of a barrel rose from $0.49 in 1861 to $80.71 in 2024, which is 165 times as much. Most of that comes from the dollar losing value, because US consumer prices rose 35.6 times over the same years. The price after consumer prices, in dollars of 2024, with the price in dollars of the time in the second tab:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1861-01-01", end_date="2024-12-31")

# the yearly price in dollars of the time: Bank of England to 2016, the World Bank's Brent price after it
oil = economics.get_millennium_of_macroeconomic_data(series="$ Oil prices")
oil = oil["$ Oil prices"].dropna().astype(float)
oil.index = oil.index.astype(str).astype(int)

brent = economics.get_commodity_prices(commodity="Crude oil Brent")
brent = brent["Crude oil Brent"].astype(float)
brent_per_year = brent.groupby(brent.index.year).mean()

price = pd.concat([oil.loc[:2016], brent_per_year.loc[2017:2024]])

# in dollars of 2024, with the yearly US consumer price index
consumer_prices = economics.get_consumer_price_index(countries="United States", period="yearly")
consumer_prices = consumer_prices["United States"].astype(float)
consumer_prices.index = consumer_prices.index.astype(str).astype(int)
consumer_prices = consumer_prices.loc[price.index]

real_price = price / consumer_prices * consumer_prices.loc[2024]

highest_years = real_price.sort_values(ascending=False).head(8)
years_above_100 = real_price[real_price > 100].index
average, median = real_price.mean(), real_price.median()
```
{% endcapture %}
{% include ft-chart.html id="oh-long" src="/assets/data/article-charts.json" label="Price of a barrel of crude oil per year in dollars of 2024 and in dollars of the time, 1861 to 2024" code=code_long mcp="Using the Bank of England's millennium of macroeconomic data, what was the dollar oil price in each year from 1861 to 2016, in dollars of the time and deflated with the consumer prices of the United States, and in which years was the deflated price highest?" %}

**In dollars of 2024 the barrel of 1864 cost $161.06, against $155.15 in 2011, the highest year after it, and $141.70 in 2008.** After consumer prices the price of 2024 was 4.6 times that of 1861, but 1861 was one of the cheapest years in the data and only eight of the 164 years were cheaper.

The early price moved between those two extremes within three years. Edwin Drake drilled the first commercial well at Titusville in Pennsylvania in August 1859, and by 1861 so many wells were flowing that oil at times sold for less than the wooden barrel it came in. Then the wells ran dry faster than new ones were found, demand for lamp oil kept growing and the Civil War pushed up all prices. From $0.49 in 1861 the price went to $8.06 in 1864.

Over the whole period the barrel averaged $46.73 in dollars of 2024, and in half of all years it cost less than $31.01. A price above $100 was rare. It happened in 16 of the 164 years: in 1864, 1865 and 1871, from 1979 to 1982, and then in nine of the 17 years from 2006 to 2022.

## For 93 Years the Barrel Averaged $25

The years above $100 lie at the two ends of the chart, and between them is a stretch of almost a century in which little seems to happen. The average price of each decade shows how different the middle was:

{% capture code_decades %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1861-01-01", end_date="2024-12-31")

oil = economics.get_millennium_of_macroeconomic_data(series="$ Oil prices")
oil = oil["$ Oil prices"].dropna().astype(float)
oil.index = oil.index.astype(str).astype(int)

brent = economics.get_commodity_prices(commodity="Crude oil Brent")
brent = brent["Crude oil Brent"].astype(float)
brent_per_year = brent.groupby(brent.index.year).mean()

price = pd.concat([oil.loc[:2016], brent_per_year.loc[2017:2024]])

consumer_prices = economics.get_consumer_price_index(countries="United States", period="yearly")
consumer_prices = consumer_prices["United States"].astype(float)
consumer_prices.index = consumer_prices.index.astype(str).astype(int)
consumer_prices = consumer_prices.loc[price.index]

real_price = price / consumer_prices * consumer_prices.loc[2024]

# the average of each decade, and of the periods in the text
per_decade = real_price.groupby(real_price.index // 10 * 10).mean()
periods = [(1861, 1879), (1880, 1972), (1974, 2024), (1986, 2003), (2004, 2014), (2015, 2024)]
per_period = {period: real_price.loc[period[0] : period[1]].mean() for period in periods}

# the trend per year from 1880 to 1972, from a straight line through the log of the price
trend = np.polyfit(np.arange(93), np.log(real_price.loc[1880:1972]), 1)[0]
```
{% endcapture %}
{% include ft-chart.html id="oh-decades" src="/assets/data/article-charts.json" label="Average price of a barrel of crude oil per decade in dollars of 2024, 1861 to 2024" code=code_decades mcp="Using the Bank of England's millennium of macroeconomic data, what was the dollar oil price deflated with the consumer prices of the United States in each year from 1880 to 2016, and what was its average from 1880 to 1972 and from 1974 to 2016?" %}

**From 1880 to 1972 the barrel averaged $25.47 in dollars of 2024, and from 1974 to 2024 it averaged $77.18, three times as much.** In the nine decades from the 1880s to the 1960s the average of a decade stayed between $18 and $33. The first 19 years, from 1861 to 1879, had averaged $70.26.

Within the 93 years the price did not rise. A straight line through it falls by 0.6% a year, and the lowest price of the whole series is the $13.41 of 1931, the year after the East Texas field was found and flooded a market that was already shrinking. A resource that cannot be replaced is expected to become dearer as it is used up. For almost a century new fields and better drilling kept ahead of that.

The periods also match who decided how much oil was pumped. By about 1880 Standard Oil refined most of the oil in the United States, and from the 1930s the Texas Railroad Commission set how much each well in Texas could produce. After 1945 a handful of large oil companies posted the price of Middle Eastern oil. In October 1973 the producing countries of OPEC began to set the price themselves, and the average of 1974 was $73.67, against $23.24 the year before. The data shows that the level changed when control changed hands. That one caused the other is my reading, and it is also the common one.

The years after 1974 are less of a piece than the 93 before. The barrel averaged $41.91 from 1986 to 2003, $117.58 from 2004 to 2014 and $76.92 from 2015 to 2024.

## In 15 of 23 Years the Price Did Not Move at All

The level is one half of the difference between the periods, and how much the price moved from year to year is the other. I measure that with the size of the yearly change, where a rise of 30% and a fall of 30% both count as 30%. The average size per decade, and in the second tab the change of every year:

{% capture code_moves %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1861-01-01", end_date="2024-12-31")

oil = economics.get_millennium_of_macroeconomic_data(series="$ Oil prices")
oil = oil["$ Oil prices"].dropna().astype(float)
oil.index = oil.index.astype(str).astype(int)

brent = economics.get_commodity_prices(commodity="Crude oil Brent")
brent = brent["Crude oil Brent"].astype(float)
brent_per_year = brent.groupby(brent.index.year).mean()

price = pd.concat([oil.loc[:2016], brent_per_year.loc[2017:2024]])

# the change against the year before, in dollars of the time, and its average size per decade
change = price.pct_change().dropna()
size_per_decade = change.abs().groupby(change.index // 10 * 10).mean()

largest_rises = change.sort_values(ascending=False).head(4)
largest_falls = change.sort_values().head(4)

# years with a change of more than 25%, years without any change and the average size per period
more_than_a_quarter = {period: (change.loc[period[0] : period[1]].abs() > 0.25).sum() for period in [(1862, 1879), (1880, 1972), (1973, 2024)]}
unchanged_1948_to_1970 = (change.loc[1948:1970] == 0).sum()
size_per_period = {period: change.loc[period[0] : period[1]].abs().mean() for period in [(1880, 1947), (1948, 1972), (1986, 2024)]}
```
{% endcapture %}
{% include ft-chart.html id="oh-moves" src="/assets/data/article-charts.json" label="Average size of the yearly change of the crude oil price per decade and the change of each year, 1862 to 2024" code=code_moves mcp="Using the Bank of England's millennium of macroeconomic data, what was the dollar oil price in each year from 1945 to 1986 and by how much did it change against the year before, and in how many years from 1948 to 1970 did it not change at all?" %}

**In 15 of the 23 years from 1948 to 1970 the price was the same as the year before.** The average yearly change was 2.8% in the 1950s and 1.4% in the 1960s, against 77.3% in the 1860s and 46.6% in the 1970s.

The calm was the exception, and it came from how the price was set. The posted price of those years was fixed by the oil companies and changed only when they chose to. Before it, from 1880 to 1947, the price moved by 18.6% in an average year. From 1986 to 2024, when oil was priced on the spot and futures markets, it moved by 24.0%. A traded oil price moves by about a fifth in an ordinary year, in the age of Standard Oil as much as in the age of futures.

Large moves are common as well. From 1973 to 2024 the price changed by more than 25% in 20 of the 52 years, and in the first 18 years of the industry it did so in 11.

The four largest rises were those of 1974 (252%), 1863 (200%), 1864 (156%) and 1979 (125%). The four largest falls were all close to a half: 50.8% in 1878, 49.7% in 1873, 47.6% in 1986 and 47.0% in 2015, the year at the centre of [the fall of Brent by 72% between June 2014 and January 2016](/articles/oil-price-crash-2014).

## The High of November 1979 Stood for 28 Years

Yearly averages hide the highs, so for those I turn to the monthly price of Brent, the North Sea crude that serves as the benchmark for most of the world's oil. The drawdown, the distance of a price to its highest earlier level, shows how long a high stood. Brent after consumer prices, and in the second tab its distance to the highest earlier level:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2024-12-31")

# Brent per month in dollars of the time and in dollars of December 2024
brent = economics.get_commodity_prices(commodity="Crude oil Brent")
brent = brent["Crude oil Brent"].astype(float)

real_brent = economics.get_commodity_prices(commodity="Crude oil Brent", deflate_with="United States")
real_brent = real_brent["Crude oil Brent"].astype(float)
real_brent.index = real_brent.index.astype(str)
real_brent = real_brent.loc["1962-01":]

# the distance to the highest earlier level
below_the_high = real_brent / real_brent.cummax() - 1

months_until_passed = len(real_brent.loc["1979-11":"2008-05"]) - 1
lowest_after_1979 = below_the_high.loc["1979-11":"2008-05"].agg(["idxmin", "min"])
months_since_2008 = len(real_brent.loc["2008-07":]) - 1
lowest_after_2008 = below_the_high.loc["2008-07":].agg(["idxmin", "min"])
share_more_than_half_below = (below_the_high.loc["1979-11":] < -0.5).mean()
```
{% endcapture %}
{% include ft-chart.html id="oh-monthly" src="/assets/data/article-charts.json" label="Monthly price of Brent crude oil in dollars of December 2024 and its distance to the highest earlier level, 1962 to 2024" code=code_monthly mcp="Using the World Bank commodity price data, what was the monthly price of Brent crude oil deflated with the consumer prices of the United States from January 1979 to December 2024, in which months was it highest, and in which month did it first pass its level of November 1979 again?" %}

**The price of November 1979, $42.00 a barrel or $174.64 in dollars of December 2024, was not passed until May 2008, which is 342 months later.** At the lowest point, in December 1998, a barrel cost $9.80, and after consumer prices that was 89.2% below the high.

The high that replaced it came two months later. In July 2008 Brent averaged $133.90, or $192.12 in dollars of December 2024, and that level had not been reached again when the data ends in December 2024, 197 months later. In April 2020 the price stood 85.1% below it.

A high in the oil price is therefore a poor guide to what follows. From November 1979 to December 2024 the price after consumer prices was at less than half of its earlier high in 67.9% of all months, so a forecast that took the price of 1979 or of 2008 as the new level was too high for many years.

## Then and Now: The High of 2022 Stayed a Third Below 2008

The same measures can be put on a later rise in the price. Russia invaded Ukraine on 24 February 2022, and in June 2022 Brent averaged $120.10 a barrel. The 30 months after that high, to December 2024, next to the 30 months after the highs of November 1979 and July 2008:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2024-12-31")

real_brent = economics.get_commodity_prices(commodity="Crude oil Brent", deflate_with="United States")
real_brent = real_brent["Crude oil Brent"].astype(float)
real_brent.index = real_brent.index.astype(str)
months = list(real_brent.index)

# the 30 months after three highs, in dollars of December 2024
after = {}
for high in ["1979-11", "2008-07", "2022-06"]:
    position = months.index(high)
    after[high] = real_brent.iloc[position : position + 31].to_numpy()
after = pd.DataFrame(after)

below_the_high_of_2008 = after["2022-06"].iloc[0] / after["2008-07"].iloc[0] - 1
change_after_30_months = after.iloc[-1] / after.iloc[0] - 1
lowest = after.agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="oh-then-now" src="/assets/data/article-charts.json" label="Brent crude oil in dollars of December 2024 in the 30 months after the highs of November 1979, July 2008 and June 2022" code=code_then_now mcp="Using the World Bank commodity price data, what was the monthly price of Brent crude oil deflated with the consumer prices of the United States from June 2022 to December 2024, and how does the price of June 2022 compare with that of July 2008?" %}

**In dollars of December 2024 the high of June 2022 was $127.92, which is 33.4% below the high of July 2008.** For the year as a whole 2022 came to $107.01 in dollars of 2024, the 15th highest of the 164 years and the only one above $100 after 2014.

The high did not last either. Thirty months after June 2022 the price was $73.80, a fall of 42.3%. After November 1979 the fall over the same number of months was 33.6%, and after July 2008 it was 28.2%, though that line had first dropped by 67.5% within five months.

The average of 2024, $80.71, is close to the $77.18 that the barrel averaged from 1974 to 2024. Measured against its own period the price at the end of the data was an ordinary one, and measured against the 93 years before 1973 it was three times as high.

The series to watch are the price after consumer prices against the average of its period and the size of the yearly change, and both say that 2022 was a large move inside a period that had seen larger ones. How long a period lasts is something 164 years of prices cannot tell. The level changed around 1880 and again in 1973, when control over production changed hands, and both times an average taken from the period before was of no use in the next.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly dollar oil price, 1861 to 2016; the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), Brent, January 1960 to December 2024, of which I use the months from January 1962; US consumer prices per year from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} and per month from the Bureau of Labor Statistics.

**How the series is built:** the yearly price follows three crudes: the average US price from 1861 to 1944, Arabian Light posted at Ras Tanura from 1945 to 1983 and dated Brent from 1984. The World Bank prices are monthly averages in US dollars per barrel.

**What I did to it:** I extended the yearly series from 2017 to 2024 with the average of the twelve monthly Brent prices of the World Bank. Over the years the two share, 1984 to 2016, they differ by 0.4% on average and by 2.5% at most. I divided the yearly price by the yearly US consumer price index and set it to dollars of 2024, and the monthly price by the monthly index, in dollars of December 2024. The yearly change is taken on the price in dollars of the time, and its size is the absolute value. A straight line through the logarithm of the price gives the trend from 1880 to 1972. A high counts as passed in the first month above it.

**Limits:** the three crudes are not the same oil and were not priced in the same way, and a posted price moves less than a traded one, so part of the calm between 1945 and 1970 comes from how the price was recorded. Consumer prices before 1913 are a reconstruction. Yearly and monthly averages hide the extremes of single days. The periods are my own division of the series: moving a boundary by a few years changes the averages a little and leaves the order of the three the same.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://www.nber.org/papers/w16790){:target="_blank"}" (NBER Working Paper 16790, 2011), for what happened in each of the large price rises since 1859. Eyal Dvir and Kenneth S. Rogoff, "[Three Epochs of Oil](https://www.nber.org/papers/w14927){:target="_blank"}" (NBER Working Paper 14927, 2009), which finds the same division of the real oil price since 1861 into three periods.

{% include ft-charts-script.html %}
