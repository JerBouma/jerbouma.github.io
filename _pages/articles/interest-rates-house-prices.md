---
title: "Do Higher Interest Rates Lower House Prices?"
seo_title: "Interest Rates and House Prices: 17 Countries, 1971 to 2025"
date: 2034-10-03 15:00:00 +0200
last_modified_at: 2034-10-03
permalink: /articles/interest-rates-house-prices
excerpt: "In 17 rich countries from 1971 to 2025, house prices after inflation rose almost 4% in the year after long-term interest rates fell, and were flat in the year after they rose."
description: "Do higher interest rates lower house prices? In 17 countries from 1971 to 2025, prices after inflation rose almost 4% in the year after rates fell and were flat after rates rose."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Theory says a house is worth more when money is cheap. Half a century of data from 17 countries shows that after rates rose, house prices stopped gaining on inflation about a year later, although in money they mostly kept rising."
key_points:
  - "In 17 rich countries, house prices after inflation rose almost 4% in the year after long-term rates fell, and were flat in the year after they rose."
  - "The slowdown came about a year late, and it showed in almost every country. Japan was the exception."
  - "How far rates fell from 1995 to 2021 did not decide how big a country's boom was: prices after inflation rose by about 30% in Germany and roughly quadrupled in New Zealand."
cover:
  image: /assets/images/articles/interest-rates-house-prices/cover.jpg
  alt: "Painting of a yellow corner house with green shutters on a sunny town square, a pink café next to it, a train crossing a bridge behind and a deep blue sky above."
  credit: "The Yellow House (The Street), Vincent van Gogh, 1888, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Vincent_van_Gogh_-_The_yellow_house_('The_street').jpg"
  position: "50% 45%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1981 the rate on a new 30-year fixed mortgage in the United States averaged 16.6%. Forty years later, in 2021, it was 3.0%, and the monthly payment on the same loan had fallen to less than a third.

Do higher interest rates lower house prices? They do, but mildly and with a delay. In 17 rich countries from 1971 to 2025, house prices after inflation rose almost 4% in the year after long-term interest rates fell, and were flat in the year after they rose. That matters for anyone who values property or lends against it, because the rate is the one thing that changes for every buyer at the same time. I use the OECD's house prices and long-term interest rates for 17 countries, and Freddie Mac's mortgage rate for the United States, from 1971 to 2025. How housing did as an investment over the very long run is in [did housing earn as much as stocks](/articles/housing-vs-stocks).

## The Theory: Cheaper Money Makes a House Worth More

James Poterba set out the model most economists use in 1984.[^poterba] Owning a home has a yearly cost: the interest paid on the mortgage, or given up on the money tied up in the house, plus taxes and upkeep. A buyer who could also rent will pay up to the price at which that yearly cost matches the rent. When interest rates fall, owning gets cheaper, so a buyer can pay more for the same house.

So the theory predicts that higher rates mean lower house prices. Over the whole period the United States broadly fits that, with one large exception:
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

**Over four decades of falling mortgage rates, US house prices more than doubled after inflation.** The rate peaked in 1981, when the Federal Reserve under Paul Volcker kept rates very high to bring down inflation. Prices fell for a few years around that peak and then climbed as the rate came down.

The exception is the 2008 financial crisis. Prices peaked early in 2006 and lost more than a quarter in the years after, while mortgage rates were falling. That fall came from the bad loans made on the way up ([what caused the 2008 housing bubble](/articles/us-housing-bubble-2008)). One long trend and one crash don't make a test, though. For that I need many rises and falls in rates, in many countries.

## After Rates Rose, House Prices Stalled a Year Later

The OECD has house prices for 17 rich countries, most of them from 1971, and their long-term interest rate: what the government pays to borrow for about ten years, which mortgage rates tend to follow. I split every country and every year by whether that rate rose or fell over the year, and the year that followed looked very different:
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

**In the year after long-term rates fell, house prices after inflation rose by almost 4% on average, and in the year after they rose, prices were flat.** In the year of the change itself there was hardly a difference. My reading is that housing reacts slowly. A sale takes months to agree and complete, and most owners don't have to sell at all, so a higher rate shows up in prices about a year later.

With half a century of data from 17 countries, a gap that size is too large to be chance. It shows what followed a rise in rates, though, not what the rate alone caused. Rates tend to rise when an economy runs hot and inflation goes up, and part of what followed may come from that.

## Nearly Every Country Shows It

An average over 17 countries can hide a few large ones that carry it. So I made the same comparison for each country on its own:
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

**In 16 of the 17 countries, house prices after inflation grew less in the year after rates rose.** The difference was largest in New Zealand, Ireland and Australia, where prices grew about 7 percentage points less in the year after a rise than in the year after a fall, and smallest in Canada and the United States. Japan was the exception. Its data starts in 1989, at the top of its asset bubble, and its house prices then fell for most of two decades whatever rates did.

## How Far Rates Fell Did Not Decide How Far Prices Rose

From the mid-1990s to 2021 long-term rates fell in all 17 countries, in some far more than in others. If the rate decided the price, the countries where it fell most should have had the largest booms:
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

**The size of the fall in rates said nothing about the size of the boom.** Italy's rate fell the most, and its house prices after inflation ended about where they started. In Germany they rose by about 30%, and in New Zealand and Sweden they roughly quadrupled.

Rates still mattered. Within each country a rise in rates was followed by weaker prices, and prices rose in almost every country while rates fell everywhere, which is what the theory predicts. The rate just says little about which country gets the biggest boom, and that came from each country itself: how much it built, how easily its households could borrow, and how fast its population and incomes grew. Edward Glaeser, Joshua Gottlieb and Joseph Gyourko came to a similar answer for the US boom. Their estimate is that lower interest rates after inflation "can explain only one-fifth of the rise in prices from 1996 to 2006".[^ggg]

## Where It Misleads: Inflation and the 2022 Rate Rise

The first trap is inflation. Everything above is after inflation, and rates rose most often in years of high inflation, so in money house prices usually kept rising after a rate rise too. A rise in rates mostly stopped house prices from gaining on everything else. Only in about a quarter of the years after a rate rise did the price itself go down.

The second trap is to expect every rate rise to work the same way. From 2022 central banks raised rates to bring down the inflation that followed the pandemic, long-term rates rose in most of the 17 countries, and house prices went very different ways:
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

**From the end of 2021 to the end of 2025 house prices after inflation fell in most of the 17 countries, by about a quarter in New Zealand, but rose in the United States.** Part of the US answer is in how Americans borrow. Most US mortgages have a fixed rate for 30 years, and at the end of 2023 the average owner with a mortgage still paid about 4% while a new loan cost more than 7%. An owner who moved would have given up that cheap rate, so fewer homes came up for sale, and prices held up. That is my reading. The data shows the gap between the two rates, not how many owners stayed put because of it.

The main result also held when I left out parts of the data, such as the 1970s or the years 2022 and 2023, and it showed both before and after 2000.

## What This Means for a House Price Assumption

The textbook claim holds in this data: higher interest rates were followed by weaker house prices, in nearly every country and in every part of the period I tested. The slowdown was milder than the theory makes it sound. A rise in rates mostly stopped gains after inflation for a year or so, prices in money usually kept rising, and the data shows the timing, not the cause.

For a valuation or a credit model I would treat a rate rise as a reason to expect flat prices after inflation about a year later, and look elsewhere for the size of a boom or a fall: building, credit and incomes.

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
