---
title: "UK House Prices: 115 Years Flat, Then Seven Times Higher"
seo_title: "History of UK House Prices, 1845 to 2016"
date: 2030-04-02 15:00:00 +0200
last_modified_at: 2028-11-21
permalink: /articles/uk-house-prices-history
excerpt: "For more than a century a British house gained nothing on the price of everything else. Then, after the Second World War, that changed for good."
description: "The history of UK house prices from 1845 to 2016: no real gain in the 115 years to 1960, then seven times higher by 2016, against earnings, mortgage rates and inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Many British owners count on their home to gain value over the years. For most of the Victorian age and the first half of the twentieth century, a house did no such thing."
cover:
  image: /assets/images/articles/uk-house-prices-history/cover.jpg
  alt: "A snow-covered lane winds past a red-brick villa with smoking chimneys and a row of new suburban houses, with three walkers under a bare tree."
  credit: "Camille Pissarro, Fox Hill, Upper Norwood, 1870, National Gallery, London, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Camille_Pissarro_-_Fox_Hill,_Upper_Norwood,_1870.jpg"
  position: "50% 60%"
  creator: "Camille Pissarro"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the middle of the nineteenth century most British families rented their home from a private landlord, and towns were spreading out along new railway lines. A house was something you lived in, and for a long time it was a poor way to build wealth. That changed within one lifetime, and with it what a whole country expects from its homes.

I follow the story with the Bank of England's collection of long-run British data, which has a house price index from 1845 to 2016, next to consumer prices, pay and mortgage rates from the same source.[^boe] What did a house gain over those years, when did that start, and what paid for it?

## A Century in Which Houses Gained Nothing

The price of a house only means something next to the price of everything else. Divided by consumer prices, it becomes the real house price: how many baskets of shopping a house is worth. Real house prices in the United Kingdom since 1845, next to house prices and consumer prices in money:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["House price index", "Consumer price index"])
data.index = data.index.astype(str)
data = data[["House price index", "Consumer price index"]].loc["1845":"2016"]
data["Real house prices"] = data["House price index"] / data["Consumer price index"]

# as an index with 1845 at 100
index = data / data.loc["1845"] * 100

# the last year below the level of 1845, and the rise from 1960 to 2016
real = index["Real house prices"]
above_for_good = [year for year in real.index if (real.loc[year:] > 100).all()][0]
multiple = real.loc["2016"] / real.loc["1960"]
yearly_rate = multiple ** (1 / 56) - 1
```
{% endcapture %}
{% include ft-chart.html id="hp-real" src="/assets/data/article-charts.json" label="Real house prices, house prices and consumer prices in the United Kingdom, 1845 to 2016" code=code_real mcp="How did the house price index of the United Kingdom change from 1845 to 2016 in the Bank of England's millennium of macroeconomic data, in money and divided by the consumer price index, both as an index with 1845 at 100?" %}

For almost a century after 1845 the price of a house in money hardly moved. Railways and later trams kept opening up cheap land around the cities, so builders could always add another street at the edge of town.[^kss] The First World War broke that calm. Prices in the shops doubled, rents were frozen by law from 1915, and a house in London lost more than two thirds of its real value between the turn of the century and the end of the war.

**After inflation, a house in 1960 cost what it had cost in 1845, and over the next half-century it became seven times as expensive.**

Katharina Knoll, Moritz Schularick and Thomas Steger found the same pattern in 14 countries, and in their account most of the rise after the Second World War came from the price of land. Building land near the cities stopped growing as fast as people's incomes. The British data shows when that happened, but on its own it can't prove why.

## Pay Kept Ahead Until the Late 1990s

For a buyer the price of a house next to their pay matters more than its price next to prices in the shops. House prices divided by earnings per head since 1845, next to both in money:

{% capture code_earnings %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["House price index", "Earnings per head"])
data.index = data.index.astype(str)
data = data[["House price index", "Earnings per head"]].loc["1845":"2016"]
data["House prices against earnings"] = data["House price index"] / data["Earnings per head"]

# as an index with 1845 at 100
index = data / data.loc["1845"] * 100

ratio = index["House prices against earnings"]
average_1953_to_1996 = ratio.loc["1953":"1996"].mean()
rise_1996_to_2007 = ratio.loc["2007"] / ratio.loc["1996"] - 1
house_prices_1996_to_2007 = data["House price index"].loc["2007"] / data["House price index"].loc["1996"]
earnings_1996_to_2007 = data["Earnings per head"].loc["2007"] / data["Earnings per head"].loc["1996"]
```
{% endcapture %}
{% include ft-chart.html id="hp-earnings" src="/assets/data/article-charts.json" label="House prices divided by earnings per head in the United Kingdom, 1845 to 2016" code=code_earnings mcp="Using the Bank of England's millennium of macroeconomic data, how did the house price index of the United Kingdom divided by earnings per head change from 1845 to 2016, as an index with 1845 at 100?" %}

Over the whole period pay rose even faster than house prices. Most of that happened before 1920, a large part of it in the First World War, when wages shot up and house prices barely followed. After that the ratio stopped falling, and from the 1950s to the mid-1990s it went up and down without a lasting trend. A family of 1996 needed about as many years of pay for a house as one of 1960, even though the real price had nearly tripled in between, because their real income had grown as much.

**From the mid-1990s to the eve of the financial crisis, the price of a house against pay nearly doubled.**

Those were calm years. Inflation was low, the Bank of England was given control over interest rates in 1997, and borrowing became cheaper than it had been in a generation. By 2016 a house still cost about a third fewer years of pay than in 1845, but far more than it had cost the parents of the buyers of that time.

## Cheaper Loans Went Into the Price

What a buyer pays each year depends on the price and on the interest on the loan. For most of the Victorian age that interest was set by building societies such as the Halifax, and it hardly changed. The mortgage rate since 1853, next to the interest on a loan for the full price of a house, set against earnings:

{% capture code_mortgage %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["House price index", "Earnings per head", "Mortgage rates"])
data.index = data.index.astype(str)
data = data[["House price index", "Earnings per head", "Mortgage rates"]].loc["1853":"2016"]

mortgage_rate = data["Mortgage rates"]
average_1853_to_1913 = mortgage_rate.loc["1853":"1913"].mean()
average_1973_to_1990 = mortgage_rate.loc["1973":"1990"].mean()

# the interest on the price of a house against earnings per head, with 1853 at 100
interest = data["House price index"] / data["Earnings per head"] * mortgage_rate
interest = interest / interest.loc["1853"] * 100
change_1989_to_2016 = interest.loc["2016"] / interest.loc["1989"] - 1
```
{% endcapture %}
{% include ft-chart.html id="hp-mortgage" src="/assets/data/article-charts.json" label="Mortgage rates in the United Kingdom and the interest on the price of a house against earnings per head, 1853 to 2016" code=code_mortgage mcp="What were mortgage rates in the United Kingdom from 1853 to 2016 according to the Bank of England's millennium of macroeconomic data, and how did the house price index divided by earnings per head and multiplied by the mortgage rate change over those years?" %}

The inflation of the 1970s ended a century of steady rates. Lenders had to charge double-digit interest to keep up with rising prices. At the end of the boom of the late 1980s interest rates were raised to cool an overheating economy, and in 1990 the average mortgage rate reached 15%. After Britain left the European exchange rate mechanism in 1992 rates came down, and after the financial crisis they fell to the lowest of the whole series.

**A buyer in 2016 paid more years of pay for a house than one in 1989, but about three quarters less of each year's pay in interest.**

My reading is that the higher price and the lower rate belong together. When the rate falls, a buyer can carry a larger loan for the same monthly payment, and with a limited number of houses that money ends up in the price. That also means the comparison flatters 2016. The measure leaves out the deposit and the repayment of the loan, and both grow with the price whatever the rate is.

## Inflation Hid the Falls From Owners

A price that rises seven times in half a century still has bad years. How far house prices stood below their earlier high, after inflation and in money:

{% capture code_falls %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["House price index", "Consumer price index"])
data.index = data.index.astype(str)
data = data[["House price index", "Consumer price index"]].loc["1845":"2016"]
data["Real house prices"] = data["House price index"] / data["Consumer price index"]

# the distance from the highest earlier year
falls = data / data.cummax() - 1
falls = falls[["Real house prices", "House price index"]]

# from the high to the low of each fall after 1945: house prices, consumer prices and real house prices
periods = {"1948 to 1958": ("1948", "1958"), "1973 to 1977": ("1973", "1977"), "1989 to 1995": ("1989", "1995"), "2007 to 2012": ("2007", "2012")}
changes = {name: data.loc[end] / data.loc[start] - 1 for name, (start, end) in periods.items()}

# the years from 1955 in which house prices fell in money
yearly_change = data["House price index"].pct_change().loc["1955":]
years_with_a_fall = yearly_change[yearly_change < 0].index
```
{% endcapture %}
{% include ft-chart.html id="hp-falls" src="/assets/data/article-charts.json" label="House prices in the United Kingdom below their highest earlier year, after inflation and in money, 1845 to 2016" code=code_falls mcp="Using the Bank of England's millennium of macroeconomic data, how far was the house price index of the United Kingdom below its highest earlier year in each year from 1845 to 2016, in money and divided by the consumer price index?" %}

After the Second World War real house prices fell by more than a fifth four times: in the decade after 1948, in the mid-1970s when the oil shock sent inflation to its highest level since the war, after the boom of the late 1980s, and after the financial crisis. In money most of those falls are hard to find. In the mid-1970s house prices still rose by about a third in money, and only lost because prices in the shops rose nearly three times as much.

**In money the worst fall after the war was 13%, in the financial crisis that began with the run on Northern Rock in 2007.**

The early 1990s are the exception people remember, when owners found that their loans were larger than what their house was worth. For the rest, an owner who looked at asking prices in the street saw a market that hardly ever went down. The fall before 1918 was of another kind, a long slide in money as well, but this part of the index covers London only, so I would take its size as an indication.[^samy]

## Then and Now: After 2022 Inflation Did the Work Again

The Bank of England's dataset stops in 2016, and the next fall came six years later. After the pandemic prices in the shops rose faster than they had in decades, and from the end of 2021 the Bank of England raised Bank Rate from 0.1% to 5.25%, part of [the rise in policy rates that five large economies met with very different real interest rates](/articles/macroeconomic-indicators-finance-toolkit). In the autumn of 2022 a government budget unsettled the bond market so badly that the Bank had to step in to calm it.[^gilt] House prices in the United Kingdom since 2016, in money and after inflation with the start of 2022 at 100, next to Bank Rate:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2016-01-01", end_date="2025-12-31")

house_prices = economics.get_house_prices(countries="United Kingdom", quarterly=True)
real_house_prices = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)

prices = house_prices.join(real_house_prices, lsuffix=" (in money)", rsuffix=" (real)")
prices = prices.loc["2016Q4":"2025Q4"]

# as an index with the first quarter of 2022 at 100
prices = prices / prices.loc["2022Q1"] * 100

# the first tab stops at the fourth quarter of 2024, the second runs to the fourth quarter of 2025
prices_to_2024 = prices.loc[:"2024Q4"]

# Bank Rate at the end of each month
bank_rate = economics.get_central_bank_policy_rate(period="daily")
bank_rate = bank_rate["United Kingdom"].loc["2016-12-01":"2025-12-31"]
bank_rate = bank_rate.groupby(bank_rate.index.asfreq("M")).last()
bank_rate_to_2024 = bank_rate.loc[:"2024-12"]
```
{% endcapture %}
{% include ft-chart.html id="hp-then-now" src="/assets/data/article-charts.json" label="House prices in the United Kingdom in money and after inflation, 2016 to 2025, and Bank Rate, 2016 to 2024" code=code_then_now mcp="How did nominal and inflation-adjusted house prices in the United Kingdom change per quarter from the fourth quarter of 2016 to the fourth quarter of 2025 according to the OECD, as an index with the first quarter of 2022 at 100, and what was the Bank of England's policy rate at the end of each month from December 2016 to December 2025?" %}

In money, prices gave up only a little in 2023 and then rose again. After inflation they lost about a tenth between early 2022 and early 2024. That is less than half as deep as the falls that began in 1989 and 2007, and this time too rising prices in the shops did the work.

**In the fourth quarter of 2025 house prices were 7.5% higher in money than at the start of 2022, and about 10% lower after inflation.** By December 2025 the Bank had cut Bank Rate back to 3.75%.

Set against 172 years, the rise after 1960 is the exception, and much of it rests on a mortgage rate that fell from 15% to below 3%. From there, the rate has no room to fall that far again. For anyone who has to assume a growth rate for house prices over decades, in a mortgage book or a retirement plan built on the home, the series to watch are house prices against earnings and the mortgage rate together, as the interest measure above does. What would break the pattern of quiet real falls is a period without inflation, because then a fall of a fifth has to show up in the price itself, as it did before 1914.

[^boe]: [Bank of England, A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}
[^kss]: [Knoll, Schularick and Steger, No Price Like Home: Global House Prices, 1870-2012, American Economic Review, 2017](https://www.aeaweb.org/articles?id=10.1257/aer.20150501){:target="_blank"}
[^samy]: [Luke Samy, Indices of House Prices and Rent Prices of Residential Property in London, 1895-1939, 2015](https://ideas.repec.org/p/oxf/esohwp/_134.html){:target="_blank"}
[^gilt]: [Bank of England, Bank of England announces gilt market operation, 28 September 2022](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): the house price index, the consumer price index and earnings per head from 1845 to 2016, and mortgage rates from 1853. For 2016 to 2025 the OECD's analytical house price indicators (nominal and real, quarterly) and the policy rate of the Bank of England as published by the Bank for International Settlements.

**How the series is built:** the house price index is a splice of several sources. From 1845 to 1894 an index of building costs stands in for house prices. From 1895 to 1938 it follows Luke Samy's index for London, the years 1939 to 1942 are interpolated, and from 1943 it follows national indices, ending with the official UK House Price Index. The mortgage rate is the midpoint of the Halifax Building Society's range of rates up to 1922 and published averages of lenders' rates after it.

**What I did to it:** I divided the house price index by the consumer price index for real house prices and by earnings per head for the price against earnings, and set 1845 to 100 for each. The seven times is the real index of 2016 divided by that of 1960. The interest measure is the price against earnings multiplied by the mortgage rate, with 1853 at 100. A fall is the distance from the highest earlier year. For the last section I set the first quarter of 2022 to 100 and took Bank Rate at the end of each month. The first tab of that chart is the original period to the fourth quarter of 2024, the second runs the same index to the fourth quarter of 2025.

**Limits:** before 1895 the index follows what it cost to build a house and says nothing about land. With 1895 as the start instead of 1845, real house prices in 1960 stood 3.2% higher, so the long flat period doesn't depend on those years. The index doesn't correct for quality before the modern indices, and a house of 2016 is larger and better equipped than one of 1845. Earnings per head are those of one person, and many households of 2016 bought with two incomes. The OECD index is a different series from the Bank of England's and the two aren't joined.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Katharina Knoll, Moritz Schularick and Thomas Steger, "[No Price Like Home: Global House Prices, 1870-2012](https://www.aeaweb.org/articles?id=10.1257/aer.20150501){:target="_blank"}" (American Economic Review, 2017), on real house prices in 14 countries and the part of land in their rise. Luke Samy, "[Indices of House Prices and Rent Prices of Residential Property in London, 1895-1939](https://ideas.repec.org/p/oxf/esohwp/_134.html){:target="_blank"}" (Oxford Economic and Social History Working Papers, 2015), the index behind the years 1895 to 1938.

{% include ft-charts-script.html %}
