---
title: "Pound to Dollar Exchange Rate History: $4.56 to $1.28"
seo_title: "Pound to Dollar Exchange Rate History Since 1791"
date: 2028-02-15 15:00:00 +0100
last_modified_at: 2028-02-15
permalink: /articles/pound-to-dollar-exchange-rate-history
excerpt: "A pound bought $4.56 in 1791 and $1.28 in 2024, which is 72% less. After consumer prices in both countries the fall is 9.7%, and nearly all of it came after 1931."
description: "The pound to dollar exchange rate history from 1791 to 2024: from $4.56 to $1.28, a fall of 72%, through the gold standard, three devaluations and the float."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For 140 years the pound hardly moved against the dollar, and then it lost three quarters of its value. Most of that fall follows from what happened to prices in Britain and the United States."
key_points:
  - "A pound bought $4.56 on average in 1791 and $1.28 in 2024, a fall of 71.9%, and the last year above $4 was 1948."
  - "Under the gold standard from 1879 to 1913 the yearly rate was never more than 0.8% from the parity of $4.8665, and three devaluations then took the official rate to $2.40 by 1967."
  - "After consumer prices the fall from 1791 to 2024 is 9.7%, but that anchor works slowly: the rate after prices moved between 82.7 and 150.3 with the average of 1879 to 1913 at 100."
cover:
  image: /assets/images/articles/pound-to-dollar-exchange-rate-history/cover.jpg
  alt: "Watercolour of the steamship Great Eastern at anchor in a calm bay with four smaller ships around it, flying British and American flags from their masts under a hazy sky."
  credit: "The Atlantic Telegraph Cable Fleet Assembled at Berehaven, 1866, Robert Charles Dudley, CC0 (The Metropolitan Museum of Art, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Atlantic_Telegraph_Cable_Fleet_Assembled_at_Berehaven_(Southwest_Coast_of_Ireland)-_Ships,_the_Great_Eastern,_H.M.S._Terrible,_the_Alby,_the_Medway_and_the_William_Cory_MET_DP119840.jpg"
  position: "50% 60%"
  creator: "Robert Charles Dudley"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1791 a pound sterling bought $4.56 on average. In 2024 it bought $1.28, which is 71.9% less.

Did the pound lose that value bit by bit over 233 years? For the first 140 of them it lost nothing. Until 1931 the rate kept returning to the same level, and from 1879 to 1913 it was never more than 0.8% away from its gold parity. The fall came afterwards, first in three devaluations that took the official rate to $2.40 by 1967, and then in a floating rate from 1972. Most of it follows from prices, because British consumer prices rose 3.2 times as much as American ones, and after consumer prices the pound of 2024 was 9.7% below that of 1791. Anyone who holds assets in another currency for decades depends on that link between prices and the exchange rate, and on how long the rate can stay away from it. I follow the yearly rate from 1791 to 2024 in the Bank of England's millennium of macroeconomic data, extended with the daily rates of the Bank for International Settlements, which start in 1953.

## A Pound Bought $4.56 in 1791 and $1.28 in 2024

Both currencies exist under the same name over the whole period, which makes this one of the few exchange rates that can be followed for more than two centuries. Dollars for one pound per year:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

# the yearly rate of the Bank of England, 1791 to 2016
pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)

# the daily rate of the BIS is pounds per dollar: its inverse, averaged per year, extends the series to 2024
daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()

pound = pd.concat([pound.loc[:2016], per_year.loc[2017:2024]])

fall = pound.loc[2024] / pound.loc[1791] - 1
highest_years = pound.sort_values(ascending=False).head(4)
last_year_above_4 = pound[pound > 4].index.max()
last_year_above_2 = pound[pound > 2].index.max()
```
{% endcapture %}
{% include ft-chart.html id="gbp-long" src="/assets/data/article-charts.json" label="US dollars for one pound sterling per year, 1791 to 2024" code=code_long mcp="Using the Bank of England's millennium of macroeconomic data, how many US dollars did one pound buy in each year from 1791 to 2016, in which years was the rate highest and lowest, and what was the last year in which a pound bought more than 4 dollars?" %}

**From $4.56 in 1791 to $1.28 in 2024 the pound lost 71.9% against the dollar.** The chart has two halves. To the left of 1931 the line keeps coming back to the same level, and to the right of it the line goes down in steps and does not come back.

The highest point of the series is a fall of the dollar. In 1864 a pound cost $9.97, twice the usual rate, and the reason is that the United States had stopped paying its notes in gold at the end of 1861 to pay for the Civil War. The rate of those years is in paper dollars, the greenbacks, and it came back to the old level when gold payments were resumed on 1 January 1879.

The early years moved for a similar reason on the British side. The Bank of England did not pay its notes in gold between 1797 and 1821, and in that period the yearly rate went as low as $3.62 in 1812 and as high as $5.22 in 1816.

After 1948 no year had a rate above $4, and after 2007 no year had one above $2. The lowest yearly average of the whole series is the $1.24 of 2022.

## Under Gold the Rate Stayed Within 0.8% of $4.87

Why did the rate keep returning to the same level? Both countries defined their currency as a weight of gold. The number of dollars with the same gold content as one pound is called the parity, and from 1837 it was $4.8665. The distance of the yearly rate to that parity, with the years from 1879 to 1913 in the second tab:

{% capture code_gold %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)

# the distance to the parity of $4.8665, the dollars with the gold content of one pound
distance = pound / 4.8665 - 1

gold_standard = distance.loc[1879:1913]
furthest_below, furthest_above = gold_standard.min(), gold_standard.max()
years_within_half_a_percent = (gold_standard.abs() < 0.005).sum()

before_the_civil_war = distance.loc[1821:1861]
years_within_two_percent = (before_the_civil_war.abs() < 0.02).sum()

# the average size of the change from one year to the next
change = pound.pct_change().abs()
average_change = change.loc[1879:1913].mean()
```
{% endcapture %}
{% include ft-chart.html id="gbp-gold" src="/assets/data/article-charts.json" label="Distance of the yearly dollar rate of the pound to its gold parity of 4.8665 dollars, 1821 to 1931" code=code_gold mcp="Using the Bank of England's millennium of macroeconomic data, how many US dollars did one pound buy in each year from 1879 to 1913, and how far was each year from the gold parity of 4.8665 dollars?" %}

**From 1879 to 1913 the yearly rate was never more than 0.8% away from $4.8665, and in 34 of the 35 years it was within 0.5%.** The rate changed by 0.2% in an average year. No government had to defend that level, because anyone could do it for a profit. When a pound became much cheaper in dollars than its gold content, it paid to buy pounds, exchange them for gold at the Bank of England and ship the gold to New York. The cost of shipping, insurance and lost interest was well under 1% of the amount, and that cost set how far the rate could move.

The earlier gold period was less tight. From 1821 to 1861 the rate stayed within 2% of the parity in 37 of the 41 years, which fits a time when the crossing took weeks and the price in London was known in New York only when a ship arrived. In July 1866 the first lasting telegraph cable across the Atlantic was completed, and the rate between the pound and the dollar got its trading name, 'cable', from it.

## Three Steps Took the Pound From $4.86 to $2.40

The First World War ended that system for a while. The rate was held near $4.76 with borrowed dollars during the war, fell to $3.66 on average in 1920 once the support stopped, and was brought back to the old parity in April 1925. On 21 September 1931 Britain left gold for good. The yearly rate from 1913 to 1972:

{% capture code_steps %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)
pound = pound.loc[1913:1972]

# leaving gold in September 1931, and the dollar's own devaluation of 1933 and 1934
fall_1930_to_1932 = pound.loc[1932] / pound.loc[1930] - 1

# the three official rates after the parity of $4.8665
step_1939 = 4.03 / 4.8665 - 1
step_1949 = 2.80 / 4.03 - 1
step_1967 = 2.40 / 2.80 - 1
all_three = 2.40 / 4.8665 - 1

lowest_and_highest_1950_to_1966 = pound.loc[1950:1966].agg(["min", "max"])
```
{% endcapture %}
{% include ft-chart.html id="gbp-steps" src="/assets/data/article-charts.json" label="US dollars for one pound sterling per year, 1913 to 1972" code=code_steps mcp="Using the Bank of England's millennium of macroeconomic data, how many US dollars did one pound buy in each year from 1913 to 1972, and by how much did the rate fall between 1930 and 1932, between 1948 and 1950 and between 1966 and 1968?" %}

Leaving gold did not lower the pound for long. The average of 1932 was $3.50, which is 27.9% below 1930, but in 1933 and 1934 the United States devalued the dollar against gold as well, and in 1934 a pound bought $5.04 again.

The lasting falls were official decisions. At the outbreak of war in September 1939 the rate was fixed at $4.03, on 18 September 1949 it was lowered to $2.80, and on 18 November 1967 to $2.40. **Together the three steps took the pound from $4.8665 to $2.40, a fall of 50.7%.**

Between the steps the rate hardly moved, and from 1950 to 1966 the yearly average stayed between $2.79 and $2.81. A fixed rate does not adjust in small amounts. It holds while the reserves last and then moves by 14.3% or 30.5% over a weekend, which is the same pattern as [the Mexican peso losing half its value in 80 days after its band broke in December 1994](/articles/tequila-crisis-1994).

## From 1972 to 2024 the Pound Ranged Between $1.04 and $2.58

On 23 June 1972 the British government let the pound float, which means that the market sets the rate and nobody promises a level. The rate on every trading day from then to the end of 2024:

{% capture code_float %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2024-12-31")

# the BIS quotes pounds per dollar: the inverse is dollars per pound
daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)

floating = daily.loc["1972-06-23":"2024-12-31"]

highest_and_lowest = floating.agg(["idxmax", "max", "idxmin", "min"])
fall_1980_to_1985 = floating.loc["1985-02-26"] / floating.loc["1980-10-24"] - 1
fall_2007_to_2009 = floating.loc["2009-01-23"] / floating.loc["2007-11-08"] - 1
share_of_days_below_2 = (floating < 2).mean()
largest_daily_falls = floating.pct_change().sort_values().head(5)

# the average size of the change of the yearly average from one year to the next
per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()
average_change = per_year.pct_change().abs().loc[1973:2024].mean()
```
{% endcapture %}
{% include ft-chart.html id="gbp-float" src="/assets/data/article-charts.json" label="US dollars for one pound sterling on each trading day, 23 June 1972 to 31 December 2024" code=code_float mcp="Using the daily exchange rates of the Bank for International Settlements, how many US dollars did one pound buy on each trading day from 23 June 1972 to 31 December 2024, and on which days was the rate highest and lowest?" %}

**The highest quote of the floating pound is the $2.5833 of 4 June 1973 and the lowest the $1.0385 of 26 February 1985.** The first quote of the float was $2.50 and the last of 2024 was $1.2530, so over these 52 years the pound halved once more.

It did so with swings that the fixed rates never had. The pound went from $2.4540 on 24 October 1980 to its low of February 1985, a fall of 57.7%, and from $2.1066 on 8 November 2007 to $1.3631 on 23 January 2009, a fall of 35.3%.

The yearly average changed by 6.5% in an ordinary year, against 0.2% under gold. On 87.4% of the trading days in the chart a pound cost less than $2.

## After Prices the Pound of 2024 Was 9.7% Below 1791

A pound that buys fewer dollars is not worth less to its holder if those dollars buy more goods than before. The rate after consumer prices, also called the real exchange rate, takes that into account: it is dollars per pound, multiplied by British consumer prices and divided by American ones. Both rates, with the average of the gold standard years 1879 to 1913 at 100:

{% capture code_real %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)

daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()

pound = pd.concat([pound.loc[:2016], per_year.loc[2017:2024]])

# the rate after consumer prices: dollars per pound times British prices, divided by American prices
consumer_prices = economics.get_consumer_price_index(countries=["United Kingdom", "United States"], period="yearly")
consumer_prices = consumer_prices.astype(float)
consumer_prices.index = consumer_prices.index.astype(str).astype(int)
relative_prices = consumer_prices["United Kingdom"] / consumer_prices["United States"]
after_prices = pound * relative_prices

# both with the average of 1879 to 1913 at 100
index = pd.DataFrame({"Dollars per pound": pound, "After consumer prices": after_prices})
index = index / index.loc[1879:1913].mean() * 100

change_1791_to_2024 = index.loc[2024] / index.loc[1791] - 1
change_1913_to_2024 = index.loc[2024] / index.loc[1913] - 1
price_rise_since_1913 = consumer_prices.loc[2024] / consumer_prices.loc[1913]
years_within_a_fifth = index["After consumer prices"].loc[1879:].between(80, 120).sum()

# how fast a distance to the average disappears: the half-life from a regression on the year before
log = np.log(after_prices)
deviation = (log - log.mean()).to_numpy()
persistence = np.polyfit(deviation[:-1], deviation[1:], 1)[0]
half_life_in_years = np.log(0.5) / np.log(persistence)
```
{% endcapture %}
{% include ft-chart.html id="gbp-real" src="/assets/data/article-charts.json" label="Dollar rate of the pound before and after consumer prices in both countries, 1791 to 2024, average of 1879 to 1913 = 100" code=code_real mcp="Using the Bank of England's millennium of macroeconomic data, what were the dollar rate of the pound and the real dollar rate of the pound in each year from 1791 to 2016, and by how much did each change over the whole period?" %}

**Between 1791 and 2024 the pound lost 71.9% against the dollar and 9.7% after consumer prices.** The sum is easiest to follow from 1913, the last year of the gold standard, because consumer prices are measured better from then on.

Between 1913 and 2024 British prices rose 107.7 times and American prices 31.7 times, which is 3.4 times as much. The pound fell 73.7% against the dollar over those years, and after prices about a seventh of that fall is left.

So the long fall of the pound is mostly a record of higher inflation in Britain than in the United States. This idea is known as purchasing power parity: over long periods an exchange rate moves to offset the difference in inflation between two countries. The chart supports it for two centuries, and it also shows how loose the link is within one.

With 1879 to 1913 at 100, the rate after prices went as low as 82.7 in 1950 and as high as 150.3 in 1980, and in 120 of the 146 years from 1879 it was between 80 and 120.

A distance to the average of the whole period halved in about 3.4 years. That number comes from a simple regression of each year on the year before, and other methods and price indices give longer periods, so I would take it as an order of size.

The devaluations read differently in this chart. Before the step of 1949 the rate after prices stood at 111.6, and before that of 1967 at 115.2. After 18 years at $2.80 British prices had risen enough to make the pound dear again, and the devaluation brought the rate after prices back to 97.9 in 1968.

The float did the same without a decision. From 150.3 in 1980 the rate after prices fell to 89.0 in 1985.

## Then and Now: After the 2016 Referendum the Pound Fell 18.9% Without a Peg

A later fall shows what a step looks like when the market sets the rate. On 23 June 2016 the United Kingdom voted to leave the European Union, and the result became known in the night after. The pound in the 390 trading days after that date, to 29 December 2017, next to the same number of days after the devaluation of 1967:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2024-12-31")

daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
days = list(daily.index)

# the 390 trading days after the last quote before each fall, with that quote at 100
number_of_days = days.index("2017-12-29") - days.index("2016-06-23")
after = {}
for last_quote in ["1967-11-17", "2016-06-23"]:
    position = days.index(last_quote)
    after[last_quote] = daily.iloc[position : position + number_of_days + 1].to_numpy()
after = pd.DataFrame(after)
index = after / after.iloc[0] * 100

first_day = index.iloc[1]
lowest = index.agg(["min", "idxmin"])
last_day = index.iloc[-1]
```
{% endcapture %}
{% include ft-chart.html id="gbp-then-now" src="/assets/data/article-charts.json" label="US dollars per pound in the 390 trading days after 17 November 1967 and after 23 June 2016, last quote before the fall = 100" code=code_then_now mcp="Using the daily exchange rates of the Bank for International Settlements, how many US dollars did one pound buy on each trading day from 23 June 2016 to 29 December 2017, by how much did the rate fall on 24 June 2016, and on which day was it lowest?" %}

**A pound cost $1.4870 on 23 June 2016 and $1.2066 on 16 January 2017, which is 18.9% less.** The first day took 7.8%, the largest fall on one day in the floating period to 2024.

In 1967 the whole move came at once. The last quote at the old rate was $2.7816 and the first at the new one $2.4254, and 390 trading days later the pound stood at 85.9% of its old level. In 2016 nobody chose the new level, and the market took 146 trading days to find the low. On 29 December 2017 the pound was at $1.3517, or 90.9% of the rate on the day of the vote, and on none of the days in between had it been back above the $1.3704 of the first day after it.

The rate after prices fell with it. Its yearly average went from 106.2 in 2015 to 89.5 in 2017, with 1879 to 1913 at 100. That is close to the 89.0 of 1985 and above the 82.7 of 1950, so the pound after the referendum was cheap by the measure of two centuries without being outside what the series had seen before.

The series to watch is therefore the rate after consumer prices against its own long average, and how far and how long it has been away from it. This rests on the two countries staying alike. If one of them became much more productive than the other for a long time, the average itself would move, and the 233 years in the data would say little about the level to expect.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly dollar rate of the pound, 1791 to 2016; the daily [US dollar exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} of the Bank for International Settlements, 10 August 1953 to 31 December 2024; yearly consumer prices of the United Kingdom and the United States from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, 1791 to 2024.

**How the series is built:** the yearly rate is an average over the year in US dollars per pound. The daily rate is one quote per trading day, published as pounds per dollar to four decimals. The parity of $4.8665 follows from the gold content of the two currencies from 1837.

**What I did to it:** I took the inverse of the daily series to get dollars per pound and extended the yearly series from 2017 to 2024 with the average of the daily quotes of each year. Over the years the two sources share, 1954 to 2016, they differ by 0.1% on average and by 0.6% at most. The rate after consumer prices is the yearly rate multiplied by British consumer prices and divided by American ones, and both rates are set to 100 at their average of 1879 to 1913. The half-life comes from a regression of the logarithm of the rate after prices, measured against its average of 1791 to 2024, on its value a year earlier. The falls in the daily series are measured from quote to quote.

**Limits:** a yearly average spreads a devaluation over two years and hides the extremes of single days. Consumer prices before 1913 are reconstructions, and the Bank of England's own real dollar rate, which uses other price series, lies lower before 1871. The official rates of 1939, 1949 and 1967 and the dates of the gold standard come from the historical record, not from the data. The comparison is with the dollar only, and part of every move belongs to the dollar.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James R. Lothian and Mark P. Taylor, "[Real Exchange Rate Behavior: The Recent Float from the Perspective of the Past Two Centuries](https://doi.org/10.1086/262031){:target="_blank"}" (Journal of Political Economy 104(3), 1996), which tests purchasing power parity on the dollar rate of the pound from 1791. Lawrence H. Officer, "[Between the Dollar-Sterling Gold Points](https://doi.org/10.1017/CBO9780511559723){:target="_blank"}" (Cambridge University Press, 1996), on the parity and the cost of shipping gold. Alain Naef, "[An Exchange Rate History of the United Kingdom, 1945-1992](https://doi.org/10.1017/9781108878333){:target="_blank"}" (Cambridge University Press, 2022, open access), on the fixed rates and the first twenty years of the float.

{% include ft-charts-script.html %}
