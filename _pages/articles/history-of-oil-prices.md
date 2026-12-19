---
title: "History of Oil Prices: In Real Terms 1864 Beat 2008"
seo_title: "History of Oil Prices Since 1861, Adjusted for Inflation"
date: 2029-02-27 15:00:00 +0100
last_modified_at: 2029-02-27
permalink: /articles/history-of-oil-prices
excerpt: "The price of a barrel of oil from the first wells in Pennsylvania to the war in Ukraine, after inflation, and who set it in each period."
description: "The history of oil prices from 1861 to 2024, adjusted for inflation: $161 a barrel in 1864, $25 on average from 1880 to 1972 and $77 from 1974 to 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The first oil wells were drilled in Pennsylvania just before the American Civil War. Since then the barrel has gone through booms, a long century of control and half a century of OPEC, and each period had a price of its own."
cover:
  image: /assets/images/articles/history-of-oil-prices/cover.jpg
  alt: "Sepia photograph of an oil field at Pithole in Pennsylvania in the 1860s, with large round wooden storage tanks, wooden derricks between the trees and horse-drawn wagons loaded with barrels."
  credit: "The United States Well at Pithole, Pennsylvania, 1860s, Frank Robbins, public domain (Library of Congress, one half of a stereo card, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:UnitedStatesWell-PitholePA.jpg"
  position: "50% 50%"
  creator: "Frank Robbins"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1859 Edwin Drake struck oil with a well of 69 feet near Titusville, in the hills of western Pennsylvania. Lamp oil had until then come from whales, lard or coal, and it was dear, so the news set off a rush. Drillers sank wells all over the region, and within two years so much oil came up that by the end of 1861 a barrel sold for next to nothing. What followed was more than a century and a half of booms, cartels, wars and crashes. Has oil become more expensive over all those years? I follow the price of a barrel from 1861 to 2024, after inflation, and look at who set it in each period.

## The Civil War Made Oil Dear

The glut did not last. Many of the first drillers gave up after the collapse of 1861, water flooded other wells, and from 1862 production fell. At the same time the Civil War raised the demand for almost everything, cut the North off from the turpentine of the South and brought a heavy tax on alcohol, which until then had competed with oil as a fuel for lamps.[^hamilton] Prices from so long ago only compare after inflation is taken out, so I put every year in dollars of 2024. What a barrel cost in the first years of the industry and in every year after:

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

**After inflation, the barrel of 1864 cost more than in any year since, the peaks of 2008 and 2011 included.** In dollars of 2024 it came to about $160.

In dollars of the time the price rose many times over between 1861 and 2024, but most of that is the dollar losing value, and 1861 itself was one of the cheapest years in the data. A price above $100 in dollars of 2024 was rare. It came in a few years of the Pennsylvania boom, around the turn to the 1980s, in the decade before 2015 and once more in 2022.

## A Century of Cheap Oil

After the war the boom and bust repeated a few times, until large new fields in Pennsylvania, and later in Texas, California and Oklahoma, made oil plentiful. By about 1880 Standard Oil refined most of the oil in the United States. Electric light replaced the oil lamp, and oil found new buyers in factories, railways and later cars. The average price per decade, after inflation:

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

**For almost a century, from 1880 to the early 1970s, a barrel cost about $25 in dollars of 2024.** The price did not rise over those years, it drifted slightly lower.

That is not what you would expect from a resource that cannot be replaced, which should become dearer as it is used up. For all those years new fields and better drilling kept ahead of the growing demand. The lowest price of the whole series came in 1931, in the Great Depression, when the giant East Texas field had just started to produce and flooded a market in which demand was falling. Regulators in Texas and Oklahoma answered by limiting how much each well could pump, and from the 1930s the Texas Railroad Commission decided how much oil came out of the largest producing state.

## Years in Which Nothing Moved

After the Second World War the Texas Railroad Commission forecast the demand for oil each month and set the output of the wells to match it, so discounts and premiums rarely lasted long enough to change the price. The price of Middle Eastern oil was posted by a handful of large oil companies and changed only when they chose to. How much the price moved from one year to the next, with a rise and a fall of the same size counted alike, decade by decade:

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

**From the late 1940s to 1970 the price was the same as the year before in two years out of three.**

That calm was the exception. Before it, in the age of Standard Oil, the price moved by about a fifth in an ordinary year, and it has done the same since the late 1980s, when oil came to be priced on the spot and futures markets. Part of the stillness also comes from how the price was recorded, since a posted price moves less than a traded one.

## OPEC Took Over and the Highs Stood for Decades

The calm ended in the autumn of 1973. Egypt and Syria attacked Israel in October, and the Arab members of OPEC stopped oil exports to the United States and other countries that supported Israel and cut their output.[^embargo] From then on the producing countries set the price instead of the oil companies, the price of a barrel jumped and Americans queued at petrol stations. Five years later the revolution in Iran halted much of its oil output, the Shah fled, and the queues came back.[^iran] Brent, the North Sea crude that serves as the benchmark for most of the world's oil, month by month after inflation, through the shocks of the 1970s and everything that came after them:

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

**The high reached at the end of 1979 was not passed for almost 30 years.**

High prices taught the world to use less oil. Demand fell in the early 1980s, and Saudi Arabia shut in most of its production to hold the price up, until it gave up in 1986 and pumped more again, and the price collapsed. When the Asian financial crisis of 1997 and 1998 hit demand, the barrel fell to its lowest level in decades. Then strong growth of the world economy, with oil output that no longer kept up, pushed it to a new high in the summer of 2008, just before the financial crisis brought it down again. That high had not been passed by the end of 2024, after [the fall of 2014 to 2016](/articles/oil-price-crash-2014) and the collapse in the pandemic of 2020.

After 1973 the barrel cost about three times as much on average as in the century before. The data shows that the level changed when control over supply changed hands. That one caused the other is my reading, and it is also the common one, but the prices alone can't prove it.

## Then and Now: The High of 2022 Stayed Below 2008

The latest jump came with Russia's invasion of Ukraine in February 2022. Russia was one of the largest exporters of oil, buyers in Europe turned away from it, and by June Brent was at its highest in years. How the price came down after that high, next to how it came down after the highs of 1979 and 2008:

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

# where it stands: from the high of June 2022 to December 2025, in dollars of December 2025
economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

real_brent = economics.get_commodity_prices(commodity="Crude oil Brent", deflate_with="United States")
real_brent = real_brent["Crude oil Brent"].astype(float)
real_brent.index = real_brent.index.astype(str)

since_2022 = real_brent.loc["2022-06":"2025-12"]
december_2025 = real_brent.loc["2025-12"]
against_june_2022 = december_2025 / real_brent.loc["2022-06"] - 1
against_july_2008 = december_2025 / real_brent.loc["2008-07"] - 1
```
{% endcapture %}
{% include ft-chart.html id="oh-then-now" src="/assets/data/article-charts.json" label="Brent crude oil after inflation in the 30 months after the highs of November 1979, July 2008 and June 2022, and from June 2022 to December 2025" code=code_then_now mcp="Using the World Bank commodity price data, what was the monthly price of Brent crude oil deflated with the consumer prices of the United States from June 2022 to December 2025, and how does the price of December 2025 compare with those of June 2022 and July 2008?" %}

**After inflation the high of 2022 was a third below that of 2008, and it did not last either.** Within two and a half years the price had lost about two fifths.

The second tab follows the price through 2025, when the fall went on. In December 2025 a barrel of Brent cost about $63, about half of its price in June 2022 after inflation and less than a third of the high of July 2008.

Over 164 years the price had three periods with a level of their own: the wild early years, the cheap and controlled century, and the dearer and restless half century since 1973. The series I would watch are the price after inflation against the average of its own period and the size of the yearly change, and both say that 2022 was a large move inside a period that had seen larger ones. How long a period lasts is something these prices cannot tell, and each time the level changed, an average from the period before was of little use in the next.


[^hamilton]: [James D. Hamilton, "Historical Oil Shocks" (2011), on the first wells in Pennsylvania and the oil shock of the Civil War](https://econweb.ucsd.edu/~jhamilton/oil_history.pdf){:target="_blank"}
[^embargo]: [Federal Reserve History, "Oil Shock of 1973–74"](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}
[^iran]: [Federal Reserve History, "Oil Shock of 1978–79"](https://www.federalreservehistory.org/essays/oil-shock-of-1978-79){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly dollar oil price, 1861 to 2016; the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), Brent, January 1960 to December 2025, of which I use the months from January 1962 and those of 2025 only in the second tab of the last chart; US consumer prices per year from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} and per month from the Bureau of Labor Statistics.

**How the series is built:** the yearly price follows three crudes: the average US price from 1861 to 1944, Arabian Light posted at Ras Tanura from 1945 to 1983 and dated Brent from 1984. The World Bank prices are monthly averages in US dollars per barrel.

**What I did to it:** I extended the yearly series from 2017 to 2024 with the average of the twelve monthly Brent prices of the World Bank. Over the years the two share, 1984 to 2016, they differ by 0.4% on average and by 2.5% at most. I divided the yearly price by the yearly US consumer price index and set it to dollars of 2024, and the monthly price by the monthly index, in dollars of December 2024, and in dollars of December 2025 for the second tab of the last chart. The yearly change is taken on the price in dollars of the time, and its size is the absolute value. A straight line through the logarithm of the price gives the trend from 1880 to 1972. A high counts as passed in the first month above it.

**Limits:** the three crudes are not the same oil and were not priced in the same way, and a posted price moves less than a traded one, so part of the calm between 1945 and 1970 comes from how the price was recorded. Consumer prices before 1913 are a reconstruction. Yearly and monthly averages hide the extremes of single days. The periods are my own division of the series: moving a boundary by a few years changes the averages a little and leaves the order of the three the same.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://www.nber.org/papers/w16790){:target="_blank"}" (NBER Working Paper 16790, 2011), for what happened in each of the large price rises since 1859. Eyal Dvir and Kenneth S. Rogoff, "[Three Epochs of Oil](https://www.nber.org/papers/w14927){:target="_blank"}" (NBER Working Paper 14927, 2009), which finds the same division of the real oil price since 1861 into three periods.

{% include ft-charts-script.html %}
