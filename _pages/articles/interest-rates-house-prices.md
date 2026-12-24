---
title: "Do Higher Interest Rates Lower House Prices?"
seo_title: "Interest Rates and House Prices: 17 Countries, 1971 to 2025"
date: 2034-10-03 15:00:00 +0200
last_modified_at: 2034-10-03
permalink: /articles/interest-rates-house-prices
excerpt: "In 17 rich countries from 1971 to 2025, real house prices rose almost 4% in the year after long-term interest rates fell, and were flat in the year after they rose."
description: "Do higher interest rates lower house prices? In 17 countries from 1971 to 2025, real prices rose almost 4% in the year after rates fell and were flat after rates rose."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Theory says a house is worth more when money is cheap. Half a century of data from 17 countries shows that rising rates did slow house prices, but later and less than the simple model predicts."
key_points:
  - "In 17 rich countries from 1971 to 2025, real house prices rose almost 4% in the year after long-term rates fell, and were flat in the year after they rose."
  - "The effect came about a year late, and it showed in 16 of the 17 countries. Japan was the exception."
  - "How far rates fell from 1995 to 2021 did not explain why real prices rose by about 30% in Germany and roughly quadrupled in New Zealand."
cover:
  image: /assets/images/articles/interest-rates-house-prices/cover.jpg
  alt: "Painting of a yellow corner house with green shutters on a sunny town square, a pink café next to it, a train crossing a bridge behind and a deep blue sky above."
  credit: "The Yellow House (The Street), Vincent van Gogh, 1888, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Vincent_van_Gogh_-_The_yellow_house_('The_street').jpg"
  position: "50% 45%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1981 the average 30-year mortgage in the United States carried a rate of 16.6%. Forty years later, in 2021, it was 3.0%, and the monthly payment on the same loan had fallen to less than a third. Over those forty years American house prices more than doubled after inflation.

Do higher interest rates lower house prices? In the data they did, but with a delay and by less than the textbook model suggests. In 17 rich countries from 1971 to 2025, real house prices rose almost 4% in the year after long-term interest rates fell, and were flat in the year after they rose. That matters for anyone who values property or lends against it, because the rate is the one input that moves for every buyer at the same time. I use the OECD's house prices and long-term interest rates for 17 countries, and Freddie Mac's mortgage rate for the United States, from 1971 to 2025. How housing did as an investment over the very long run is in [did housing earn as much as stocks](/articles/housing-vs-stocks).

## The Theory: A House Is Worth Its Rent Over the Cost of Money

James Poterba set out the model most economists use in 1984. Owning a home has a yearly cost, the user cost: the interest paid or given up on the money tied up in it, plus taxes and upkeep, minus the price gain the owner expects. In a market where buyers can choose between renting and owning, the price of a house settles where that yearly cost equals the rent.[^poterba] When interest rates fall, the user cost falls and the price a buyer can pay for the same rent goes up. Poterba used it to show how the inflation of the 1970s, which lowered the cost of owning after tax, could have raised US house prices.

So the prediction is plain: higher rates, lower house prices. Over the whole period the United States fits that broadly, with one large exception:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1971-01-01", end_date="2025-12-31")

mortgage_rate = economics.get_mortgage_rate_30_year()
mortgage_rate = mortgage_rate.groupby(mortgage_rate.index.asfreq("Q")).mean()

real_house_prices = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)
print(mortgage_rate.tail(), real_house_prices.tail())
```
{% endcapture %}
{% include ft-chart.html id="irh-us" src="/assets/data/article-charts.json" label="US 30-year mortgage rate and real house prices, 1971 to 2025" code=code_us mcp="What were the US 30-year fixed mortgage rate, averaged per quarter, and the OECD's real house price index for the United States from 1971 to the end of 2025?" %}

**Over four decades of falling mortgage rates, real house prices more than doubled.** The rate peaked in 1981, when the Federal Reserve under Paul Volcker kept rates very high to bring down inflation. Real prices fell for a few years around that peak and then climbed as the rate came down.

The exception is the 2008 financial crisis. Real prices peaked early in 2006 and lost more than a quarter by 2011, while mortgage rates were falling. That fall came from the bad loans made on the way up ([what caused the 2008 housing bubble](/articles/us-housing-bubble-2008)). One long trend and one crash don't make a test, though. For that I need many rate rises and falls, in many countries.

## Rising Rates Stopped House Prices a Year Later

The OECD has long-term interest rates, mostly the yield on 10-year government bonds, and house prices for 17 rich countries, most of them from 1971. Each country and year counts once, split by whether the long-term rate rose or fell over the year, and the year that followed looked very different:

{% capture code_panel %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

countries = ["United States", "United Kingdom", "Germany", "France", "Netherlands", "Canada", "Australia", "Japan", "Sweden",
             "Spain", "Italy", "Denmark", "Norway", "Switzerland", "New Zealand", "Belgium", "Ireland"]

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

long_rate = economics.get_long_term_interest_rate(countries=countries)
real_house_prices = economics.get_house_prices(countries=countries, quarterly=True, inflation_adjusted=True)

# fourth-quarter values: the average long-term rate and the house price index
rate = long_rate.groupby(long_rate.index.asfreq("Q")).mean()
rate, prices = rate[rate.index.quarter == 4], real_house_prices[real_house_prices.index.quarter == 4]
rate.index, prices.index = rate.index.year, prices.index.year

panel = pd.concat([pd.DataFrame({"rose": rate[country].diff() > 0, "change": rate[country].diff(),
                                 "same_year": prices[country].pct_change(),
                                 "following_year": prices[country].pct_change().shift(-1)}).loc[1971:2024].dropna()
                   for country in countries])
print(panel.groupby("rose")[["same_year", "following_year"]].mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="irh-panel" src="/assets/data/article-charts.json" label="Real and nominal house price growth in the year long-term rates fell or rose and the year after, 17 countries, 1971 to 2025" code=code_panel mcp="For the United States, United Kingdom, Germany, France, Netherlands, Canada, Australia, Japan, Sweden, Spain, Italy, Denmark, Norway, Switzerland, New Zealand, Belgium and Ireland, what were the OECD long-term interest rates and real house prices (quarterly) from 1970 to 2025, so that I can compare house price growth in years when the fourth-quarter rate rose with years when it fell?" %}

**In the year after long-term rates fell, real house prices rose by 3.7% on average, and in the year after they rose, prices were flat.** In the year of the change itself there was hardly a difference. My reading is that housing reacts slowly. A sale takes months to agree and complete, and most owners don't have to sell at all, so a higher rate shows up in prices about a year later.

Over 820 country-years, a gap of almost 4 percentage points is too large to be chance, even though rates often rose in many countries in the same year. What it shows is the timing, though. Rates tend to rise when an economy runs hot and inflation goes up, and part of what followed may come from that and not from the rate itself.

## Sixteen of Seventeen Countries Show It

An average over 17 countries can hide a few large ones that carry it. Here every country had its own gap between the year after a rate rise and the year after a fall:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

countries = ["United States", "United Kingdom", "Germany", "France", "Netherlands", "Canada", "Australia", "Japan", "Sweden",
             "Spain", "Italy", "Denmark", "Norway", "Switzerland", "New Zealand", "Belgium", "Ireland"]

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

long_rate = economics.get_long_term_interest_rate(countries=countries)
real_house_prices = economics.get_house_prices(countries=countries, quarterly=True, inflation_adjusted=True)

rate = long_rate.groupby(long_rate.index.asfreq("Q")).mean()
rate, prices = rate[rate.index.quarter == 4], real_house_prices[real_house_prices.index.quarter == 4]
rate.index, prices.index = rate.index.year, prices.index.year

gap = {}
for country in countries:
    frame = pd.DataFrame({"change": rate[country].diff(),
                          "following_year": prices[country].pct_change().shift(-1)}).loc[1971:2024].dropna()
    growth = frame.groupby(frame["change"] > 0)["following_year"].mean()
    gap[country] = growth[True] - growth[False]
print(pd.Series(gap).sort_values().round(3))
```
{% endcapture %}
{% include ft-chart.html id="irh-countries" src="/assets/data/article-charts.json" label="Gap in real house price growth in the year after long-term rates rose and the year after they fell, by country, 1971 to 2025" code=code_countries mcp="For each of the United States, United Kingdom, Germany, France, Netherlands, Canada, Australia, Japan, Sweden, Spain, Italy, Denmark, Norway, Switzerland, New Zealand, Belgium and Ireland, how much lower was real house price growth (OECD, quarterly) in the year after the OECD long-term interest rate rose than in the year after it fell, from 1971 to 2025?" %}

**In 16 of the 17 countries real house prices grew less in the year after rates rose.** The gap was largest in New Zealand, Ireland and Australia, at about 7 percentage points, and smallest in Canada and the United States, at less than 2. Japan was the exception. Its data starts in 1989, at the top of its asset bubble, and its house prices then fell for most of two decades whatever rates did.

The small US gap fits how Americans borrow. Most US mortgages run at a fixed rate for 30 years, so a rate rise only reaches the buyers who take a new loan. In Australia, Britain and Scandinavia far more loans have a rate that follows the market or is fixed for only a few years, so a rise reaches existing owners much sooner. The data shows the difference between countries, and the mortgage types are my reading of it.

## How Far Rates Fell Did Not Decide How Far Prices Rose

From the mid-1990s to 2021 long-term rates fell in all 17 countries, by between 3 and 11 percentage points. If the rate decided the price, the countries where it fell most should have had the largest booms:

{% capture code_cross %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

countries = ["United States", "United Kingdom", "Germany", "France", "Netherlands", "Canada", "Australia", "Japan", "Sweden",
             "Spain", "Italy", "Denmark", "Norway", "Switzerland", "New Zealand", "Belgium", "Ireland"]

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

long_rate = economics.get_long_term_interest_rate(countries=countries)
real_house_prices = economics.get_house_prices(countries=countries, quarterly=True, inflation_adjusted=True)

rate = long_rate.groupby(long_rate.index.asfreq("Q")).mean()
change = pd.DataFrame({"rate": rate.loc["2021Q4"] - rate.loc["1995Q4"],
                       "real_house_prices": real_house_prices.loc["2021Q4"] / real_house_prices.loc["1995Q4"] - 1})
print(change.round(3), change.corr().iloc[0, 1].round(2))
```
{% endcapture %}
{% include ft-chart.html id="irh-cross" src="/assets/data/article-charts.json" label="Change in long-term interest rates and in real house prices, 17 countries, 1995 to 2021" code=code_cross mcp="For the United States, United Kingdom, Germany, France, Netherlands, Canada, Australia, Japan, Sweden, Spain, Italy, Denmark, Norway, Switzerland, New Zealand, Belgium and Ireland, how much did the OECD long-term interest rate and the OECD real house price index change from the fourth quarter of 1995 to the fourth quarter of 2021?" %}

**The size of the fall in rates said nothing about the size of the boom.** Italy's rate fell the most, and its real house prices ended where they started. In Germany they rose by about 30%, in New Zealand and Sweden they roughly quadrupled. Across the 17 countries the correlation between the two was zero, which means that knowing how far a country's rate fell tells you nothing about how far its prices rose.

Cheap money did matter. Real prices rose in every country but Japan while rates fell everywhere, which is the direction the theory predicts. The falling rate pushed prices the same way everywhere, and how far they went came from each country itself: how much it built, how easily its households could borrow, and how fast its population and incomes grew. Edward Glaeser, Joshua Gottlieb and Joseph Gyourko came to a similar answer for the US boom. Their estimate is that lower real rates "can explain only one-fifth of the rise in prices from 1996 to 2006", because the simple user cost model predicts a far larger effect of rates than markets show.[^ggg]

## Where It Misleads: Inflation and the 2022 Rate Rise

The first trap is inflation. Everything above is after inflation. Before inflation, house prices still rose by almost 5% in the year after a rate rise, against about 6% after a fall. Rates rose most often in years of high inflation, and then a flat real price is still a rising price in money. So a rate rise usually stopped house prices from gaining on everything else, and only in about a quarter of the cases did the price itself go down the following year.

The second trap is to expect every rate rise to work the same way. In 2022, when central banks raised rates to bring down the inflation after the pandemic, long-term rates rose by about 2 to 3 percentage points in most of the 17 countries within two years, and real house prices went very different ways:

{% capture code_2022 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = ["United States", "United Kingdom", "Germany", "France", "Netherlands", "Canada", "Australia", "Japan", "Sweden",
             "Spain", "Italy", "Denmark", "Norway", "Switzerland", "New Zealand", "Belgium", "Ireland"]

economics = Economics(start_date="2013-01-01", end_date="2025-12-31")

real_house_prices = economics.get_house_prices(countries=countries, quarterly=True, inflation_adjusted=True)
change = real_house_prices.loc["2025Q4"] / real_house_prices.loc["2021Q4"] - 1

outstanding = economics.get_outstanding_mortgage_rates()
print(change.sort_values().round(3), outstanding[["Average Rate", "Market Rate"]].round(4))
```
{% endcapture %}
{% include ft-chart.html id="irh-2022" src="/assets/data/article-charts.json" label="Change in real house prices by country from 2021 to 2025, and the rate on new and outstanding US mortgages from 2013 to 2025" code=code_2022 mcp="How much did the OECD real house price index change from the fourth quarter of 2021 to the fourth quarter of 2025 in the United States, United Kingdom, Germany, France, Netherlands, Canada, Australia, Japan, Sweden, Spain, Italy, Denmark, Norway, Switzerland, New Zealand, Belgium and Ireland, and how did the US 30-year mortgage rate compare with the average rate on outstanding US mortgages from 2013 to 2025?" %}

**From the end of 2021 to the end of 2025 real house prices fell in 11 of the 17 countries, and by about a quarter in New Zealand, but rose by about 6% in the United States.** Part of the US answer is in the second tab. The average American with a mortgage kept paying about 4% while a new loan cost more than 7% at the end of 2023. An owner who moved would have given up that cheap rate, so fewer homes came up for sale, and with fewer homes on offer prices held up. That is my reading; the data shows the gap between the two rates, not how many owners stayed put because of it. In Germany, where most loans also have a long fixed rate, real prices fell by a fifth, so a fixed rate alone doesn't explain it either.

The sensitivity check runs the main result again on parts of the data. Before 2000 the gap between the year after a fall and the year after a rise was about 2.4 percentage points, and from 2000 on about 5.1. Without the 1970s it was 3.5, and without 2022 and 2023 it was 3.7. So the result doesn't hang on one decade or one episode.

## What This Means for a House Price Assumption

The textbook claim holds in this data: higher interest rates were followed by weaker house prices, in nearly every country and in every part of the period I tested. What it doesn't show is an effect as large as the simple model suggests. A rise in rates mostly stopped real gains for a year or so instead of pushing prices down at once, and how far rates moved over a long stretch didn't explain how far prices went.

For a valuation or a credit model I would treat the rate as the force that moves all housing markets in the same direction, with a lag of about a year, and look elsewhere for the size of the move: building, credit and incomes. Next to that, a rate rise reaches prices faster where loans follow the market, so the share of variable-rate loans belongs in the model too. The series to watch are the long-term rate itself and, in the United States, the gap between the rate on a new mortgage and the rate owners already pay. As long as that gap is wide, fewer homes come up for sale, and a rate rise does less to US prices than it does elsewhere.

[^poterba]: [James M. Poterba, Tax Subsidies to Owner-Occupied Housing: An Asset-Market Approach, Quarterly Journal of Economics (1984)](https://doi.org/10.2307/1883123){:target="_blank"}
[^ggg]: [Edward L. Glaeser, Joshua D. Gottlieb and Joseph Gyourko, Can Cheap Credit Explain the Housing Boom?, NBER Working Paper 16230 (2010)](https://ideas.repec.org/p/nbr/nberwo/16230.html){:target="_blank"}

### Data and method

**Source:** the OECD's house price indices (nominal and real, quarterly, seasonally adjusted, 2015 = 100) and long-term interest rates (monthly, mostly 10-year government bond yields) for 17 countries; Freddie Mac's Primary Mortgage Market Survey, the weekly 30-year fixed mortgage rate, via FRED; and the FHFA's National Mortgage Database for the average rate on outstanding US mortgages. 1970 to 2025 for most countries; Japan's house prices with rates from 1989, Italy from 1991, Sweden, Denmark, Norway and Spain from the 1980s.

**How the series is built:** the OECD's real index divides the nominal index by each country's consumers' expenditure deflator. Freddie Mac's rate is for conventional, conforming loans to borrowers with good credit and a 20% down payment.

**What I did to it:** a year's rate change is the fourth-quarter average of the long-term rate minus that of the year before. House price growth in the same year runs from one fourth quarter to the next, and in the following year from that fourth quarter to the one after. That gives 820 country-years from 1971 to 2024, 487 with a falling or level rate and 333 with a rising one. The gap of 3.7 percentage points in the following year has a t-value of 5.1 with standard errors clustered by year. Per percentage point of rate change, real house prices grew about 1.2% less in the following year. The monthly payment uses the yearly average rate on a $100,000 loan over 360 months.

**Limits:** the long-term rate outside the United States is a government bond yield, not a mortgage rate, and mortgage rates follow it with a spread that moves. National indices hide large differences between cities. Rate rises come with inflation and strong economies, so the comparison shows what followed a rate rise, not what the rate alone caused.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the OECD, FRED and FHFA data ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** James Poterba, [Tax Subsidies to Owner-Occupied Housing: An Asset-Market Approach](https://doi.org/10.2307/1883123){:target="_blank"} (Quarterly Journal of Economics, 1984), the user cost model. Charles Himmelberg, Christopher Mayer and Todd Sinai, [Assessing High House Prices: Bubbles, Fundamentals and Misperceptions](https://doi.org/10.1257/089533005775196769){:target="_blank"} (Journal of Economic Perspectives, 2005), on comparing the cost of owning with rents. Edward Glaeser, Joshua Gottlieb and Joseph Gyourko, [Can Cheap Credit Explain the Housing Boom?](https://ideas.repec.org/p/nbr/nberwo/16230.html){:target="_blank"} (NBER Working Paper 16230, 2010).

{% include ft-charts-script.html %}
