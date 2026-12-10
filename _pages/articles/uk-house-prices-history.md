---
title: "UK House Prices: 115 Years Flat, Then Seven Times Higher"
seo_title: "History of UK House Prices, 1845 to 2016"
date: 2028-11-21 15:00:00 +0100
last_modified_at: 2028-11-21
permalink: /articles/uk-house-prices-history
excerpt: "After inflation a house in the United Kingdom cost the same in 1960 as in 1845. In the 56 years that followed, real house prices rose seven times."
description: "The history of UK house prices from 1845 to 2016: no real gain in the 115 years to 1960, then seven times higher by 2016, against earnings, mortgage rates and inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A house that gains value faster than prices in the shops is a habit of the last third of the Bank of England's 172 years of house prices. For more than a century before 1960 it gained nothing."
key_points:
  - "Real house prices in the United Kingdom stood at 99.9 in 1960 with 1845 at 100, and at 695 in 2016, which is seven times as high in 56 years."
  - "Against earnings per head a house cost 36% less in 2016 than in 1845, although that measure nearly doubled between 1996 and 2007."
  - "The four falls after 1945 took 22.5% to 38.1% off real prices, mostly through inflation: in money the largest fall was 13.0%, between 2007 and 2009."
cover:
  image: /assets/images/articles/uk-house-prices-history/cover.jpg
  alt: "A snow-covered lane winds past a red-brick villa with smoking chimneys and a row of new suburban houses, with three walkers under a bare tree."
  credit: "Camille Pissarro, Fox Hill, Upper Norwood, 1870, National Gallery, London, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Camille_Pissarro_-_Fox_Hill,_Upper_Norwood,_1870.jpg"
  position: "50% 60%"
  creator: "Camille Pissarro"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1960 a house in the United Kingdom cost, after inflation, what it had cost in 1845. With the real house price of 1845 at 100, the index stood at 99.9 a full 115 years later, and in between it had been as low as 33.

When did houses start to gain value, then? They did so after 1960. Between 1960 and 2016 real house prices rose seven times, which is 3.5% a year on top of inflation. The history of UK house prices matters because a mortgage, a pension that counts on the home and a bank's loan book all assume something about where prices go in the long run, and the long run has two very different halves. I follow them with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", which has a house price index from 1845 to 2016, and set it against consumer prices, earnings and mortgage rates from the same dataset.

## Real Prices Stood Still for 115 Years, Then Rose Seven Times

The real house price is the house price index divided by the consumer price index, so it says how the price of a house moved against the price of everything else a household buys. The first tab has it on a logarithmic scale, the second has house prices and consumer prices in money:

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

In money very little happened for a long time. Between 1845 and 1939 house prices rose 48% in total, and consumer prices doubled over the same years. After 1939 both went up without a pause, so by 2016 a house cost 619 times its price of 1845 and the household basket 89 times.

**Real house prices stood at 99.9 in 1960 and at 695 in 2016, which is seven times as high in 56 years.** The lowest year was 1918 at 33, after a fall of 71% from the high of 1899. From 1961 the index never came back to its level of 1845.

Katharina Knoll, Moritz Schularick and Thomas Steger found the same shape in 14 countries: real house prices that stayed constant from the nineteenth century to the middle of the twentieth and rose strongly after it. They attribute about 80% of the rise after the Second World War to the price of land. In their account railways and trams kept opening up cheap land around the cities until then, and afterwards the supply of building land stopped growing as fast as incomes. The dataset I use shows the timing of that for the United Kingdom, but not the cause.

## Against Earnings a House Cost a Third Less in 2016 Than in 1845

Consumer prices are one yardstick, pay is the other, and they give a different answer. House prices divided by earnings per head, again with 1845 at 100, and both in money on the second tab:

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

**Measured against earnings per head, a house cost 36% less in 2016 than in 1845, with the index at 64.** Earnings rose 971 times over those 172 years and house prices 619 times. The real gain of the first chart came on top of consumer prices, and pay rose faster than both.

Most of that fall came before 1920. The ratio reached its low of 18 in 1919, when the war had more than doubled pay and house prices had risen 13%. After that it kept to a narrow band for a long time, with an average of 37 between 1953 and 1996. A household of 1996 needed about as many years of pay for a house as one of 1960, even though the real price had nearly tripled, because real earnings had risen as much.

That changed in eleven years. Between 1996 and 2007 house prices rose 3.1 times and earnings 1.6 times, and the ratio went from 34 to 66. It was the highest since 1899 and the data ends in 2016 only a little below it.

## Mortgage Rates Went From 15% to 2.8%

What a buyer pays each year depends on the price and on the rate of the loan. The mortgage rate from 1853 on the first tab, and on the second tab the interest on the price of a house against earnings, which is the ratio of the previous chart multiplied by the mortgage rate:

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

For sixty years the rate hardly moved, with an average of 4.65% between 1853 and 1913. The inflation of the 1970s ended that. Between 1973 and 1990 the mortgage rate averaged 12.0% and it reached 15.02% in 1990, the highest of the series. The lowest is the last year, 2.84% in 2016.

**The interest on the price of a house, set against earnings, was 73% lower in 2016 than in 1989.** With 1853 at 100 it stood at 143 in 1989 and at 38 in 2016, while the price against earnings was 28% higher in 2016 than in 1989. A buyer of 2016 paid more years of pay for the house and far less of each year's pay in interest.

My reading is that the two belong together. When the rate falls, a buyer can carry a larger loan for the same monthly amount, and with a fixed number of houses that money ends up in the price. It also means the comparison flatters 2016. The measure leaves out the deposit and the repayment of the loan, and both grow with the price whatever the rate is.

## Real Falls of a Quarter Came With Small Falls in Money

A series that rises seven times in 56 years also fell often. The distance of house prices from their highest earlier year, after inflation on the first tab and in money on the second:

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

After 1945 real house prices fell four times by more than a fifth: 38.1% between 1948 and 1958, 28.8% between 1973 and 1977, 26.8% between 1989 and 1995 and 22.5% between 2007 and 2012.

On the second tab those years are hard to find. Between 1973 and 1977 house prices rose 34% in money, and they only lost in real terms because consumer prices rose 89%.

**In money the largest fall after 1955 was 13.0%, between 2007 and 2009, against 22.5% after inflation.** House prices fell in seven of the 62 years from 1955 to 2016. An owner who looked at the asking prices in the street saw a market that almost never went down, and an owner who compared them with the shops lost a quarter four times in one lifetime.

The fall of 1899 to 1918 was of another kind. Prices in money came down by more than a third before the war, and the war then doubled consumer prices while rents were frozen by law from 1915. This part of the index covers London only, so I would take the size of it as an indication.

## Then and Now: After 2022 Prices Held in Money and Lost 9%

The Bank of England's dataset stops in 2016, and the next fall came in the same way as the earlier ones. The OECD's house price index for the United Kingdom, in money and after inflation, with the first quarter of 2022 at 100, and Bank Rate on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2016-01-01", end_date="2024-12-31")

house_prices = economics.get_house_prices(countries="United Kingdom", quarterly=True)
real_house_prices = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)

prices = house_prices.join(real_house_prices, lsuffix=" (in money)", rsuffix=" (real)")
prices = prices.loc["2016Q4":"2024Q4"]

# as an index with the first quarter of 2022 at 100
prices = prices / prices.loc["2022Q1"] * 100

# Bank Rate at the end of each month
bank_rate = economics.get_central_bank_policy_rate(period="daily")
bank_rate = bank_rate["United Kingdom"].loc["2016-12-01":"2024-12-31"]
bank_rate = bank_rate.groupby(bank_rate.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="hp-then-now" src="/assets/data/article-charts.json" label="House prices in the United Kingdom in money and after inflation, and Bank Rate, 2016 to 2024" code=code_then_now mcp="How did nominal and inflation-adjusted house prices in the United Kingdom change per quarter from the fourth quarter of 2016 to the fourth quarter of 2024 according to the OECD, as an index with the first quarter of 2022 at 100, and what was the Bank of England's policy rate at the end of each month over that period?" %}

Real house prices reached their high in the first quarter of 2022. Between December 2021 and August 2023 the Bank of England raised Bank Rate to 5.25% from 0.10%, part of [the rise in policy rates that five large economies met with very different real interest rates](/articles/macroeconomic-indicators-finance-toolkit). In money, house prices gave up 2.5% between the fourth quarter of 2022 and the fourth quarter of 2023 and then rose again.

**In the fourth quarter of 2024 house prices were 5.2% higher in money than in the first quarter of 2022, and 8.9% lower after inflation.** The low was the first quarter of 2024, at 9.8% below the high. That is less than half of the falls of 1989 and 2007, and it came about the same way, with inflation doing the work and prices in money holding.

Set against 172 years, the seven times after 1960 is the exception, and it rests on a mortgage rate that fell to 2.84% from 15.02%. From 2.84% a rate has no room to fall another 12 percentage points. For anyone who has to assume a growth rate for house prices over decades, in a mortgage book or a retirement plan built on the home, the series to watch are house prices against earnings and the mortgage rate together, as the interest measure above does. What would break the pattern of quiet real falls is a period without inflation, because then a fall of a quarter has to show up in the price itself, as it did before 1914.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): the house price index, the consumer price index and earnings per head from 1845 to 2016, and mortgage rates from 1853. For 2016 to 2024 the OECD's analytical house price indicators (nominal and real, quarterly) and the policy rate of the Bank of England as published by the Bank for International Settlements.

**How the series is built:** the house price index is a splice of several sources. From 1845 to 1894 an index of building costs stands in for house prices. From 1895 to 1938 it follows Luke Samy's index for London, the years 1939 to 1942 are interpolated, and from 1943 it follows national indices, ending with the official UK House Price Index. The mortgage rate is the midpoint of the Halifax Building Society's range of rates up to 1922 and published averages of lenders' rates after it.

**What I did to it:** I divided the house price index by the consumer price index for real house prices and by earnings per head for the price against earnings, and set 1845 to 100 for each. The seven times is the real index of 2016 divided by that of 1960, and the 3.5% a year spreads it over 56 years. The interest measure is the price against earnings multiplied by the mortgage rate, with 1853 at 100. A fall is the distance from the highest earlier year. For the last section I set the first quarter of 2022 to 100 and took Bank Rate at the end of each month.

**Limits:** before 1895 the index follows what it cost to build a house and says nothing about land. With 1895 as the start instead of 1845, real house prices in 1960 stood 3.2% higher, so the long flat period doesn't depend on those years. The index doesn't correct for quality before the modern indices, and a house of 2016 is larger and better equipped than one of 1845. Earnings per head are those of one person, and many households of 2016 bought with two incomes. The OECD index is a different series from the Bank of England's and the two aren't joined.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Katharina Knoll, Moritz Schularick and Thomas Steger, "[No Price Like Home: Global House Prices, 1870-2012](https://www.aeaweb.org/articles?id=10.1257/aer.20150501){:target="_blank"}" (American Economic Review, 2017), on real house prices in 14 countries and the part of land in their rise. Luke Samy, "[Indices of House Prices and Rent Prices of Residential Property in London, 1895-1939](https://ideas.repec.org/p/oxf/esohwp/_134.html){:target="_blank"}" (Oxford Economic and Social History Working Papers, 2015), the index behind the years 1895 to 1938.

{% include ft-charts-script.html %}
