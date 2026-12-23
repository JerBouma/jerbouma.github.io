---
title: "Do January Inflation Prints Really Run High?"
seo_title: "Inflation Seasonality: Do January CPI Prints Run High?"
date: 2032-05-04 15:00:00 +0200
last_modified_at: 2028-08-17
permalink: /articles/inflation-seasonality
excerpt: "Before seasonal adjustment, US consumer prices rose about twice as much in January as in an average month, while in the euro area and the UK January was the month prices fell most. After adjustment a small US January lead was left, and it showed up in about seven years in ten."
description: "Inflation seasonality tested on US, euro area and UK consumer prices, 1990 to 2025: why raw January prints run high and what is left after seasonal adjustment."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Every year the first inflation figures of the year raise the same question: is this new inflation or just January? I checked monthly consumer prices in the US, the euro area and the UK from 1990 to 2025, before and after seasonal adjustment."
key_points:
  - "Before seasonal adjustment, US prices rose about twice as much as in an average month in January, February and March, and fell slightly at the end of the year."
  - "In the euro area and the UK, January was the month in which prices fell most, because of the winter sales."
  - "After seasonal adjustment, US core prices rose only a little faster in January than in other months, but they did so in about seven years in ten, and the first published figures showed more of that lead than the revised ones."
cover:
  image: /assets/images/articles/inflation-seasonality/cover.jpg
  alt: "Black-and-white photograph of an old grocery store with a long wooden floor, glass counters and tins in bins on the right, shelves stacked to the ceiling with cans and jars, and two grocers behind the counter."
  credit: "Grocery store interior, Oxford, Ohio, Frank R. Snyder, undated, no known copyright restrictions (Miami University Libraries)"
  link: "https://commons.wikimedia.org/wiki/File:Grocery_store_interior_n.d._(3194462436).jpg"
  position: "50% 55%"
  creator: "Frank R. Snyder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the average January from 1990 to 2025, US consumer prices rose about twice as much as in an ordinary month. In the euro area and in the UK, January was the month in which prices fell the most.

Do January inflation prints, as each month's published figures are often called, really run high? In the raw figures they do in the US, while in Europe they run low. Both patterns come from the calendar of the shops and the bills, and statistics offices take that calendar out with seasonal adjustment. After that adjustment, US core prices, which leave out food and energy, still rose a little faster in January than in the rest of the year. The lead was small, but it showed up in about seven years out of ten.

That matters because markets and central banks react to a single monthly figure, and a January surprise is read as news about inflation. The yearly rate that central banks target compares each month with the same month a year earlier, so the seasons drop out of it. My test is about the change from one month to the next. I use the US consumer price index of the Bureau of Labor Statistics from 1990 to 2025, with the euro area from 1996 and the UK as a check.

## US Prices Rise Most in the First Months of the Year

Consumer prices have a calendar. Petrol gets dearer in the spring, shops cut prices before the holidays, and many prices are reset once a year, around New Year. Seasonal adjustment uses past years to estimate how much each month normally differs, and takes that difference out. The Bureau of Labor Statistics updates its estimates every February, with the January figures.[^bls] Before that step, the calendar is easy to see in all items as well as in core prices:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# the core index needs a FRED API key (FRED_API_KEY) for the years before the last three
economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

all_items = economics.get_consumer_price_index(countries="United States", period="monthly")
core = economics.get_consumer_price_index(countries="United States", period="monthly", measure="core")

# average one-month change in each calendar month, 1990 to 2025
calendar = {}
for name, index in {"All items": all_items, "Core": core}.items():
    change = index.iloc[:, 0].pct_change(fill_method=None).loc["1990":"2025"].dropna()
    calendar[name] = change.groupby(change.index.month).mean()
```
{% endcapture %}
{% include ft-chart.html id="ise-us" src="/assets/data/article-charts.json" label="US consumer prices by calendar month, not seasonally adjusted, 1990 to 2025" code=code_us mcp="What was the monthly change in the US consumer price index, all items and core, in each month of 2024 and 2025, before seasonal adjustment?" %}

**Before adjustment, US prices rose about twice as much as in an average month in January, February and March, and fell slightly in November and December.** Core prices kept much the same calendar. January isn't even the top month in the raw data, as March rose a little more.

So a raw January figure says little on its own. A monthly rise of about 0.4% is what an ordinary January looked like in these years, while the same rise in November would have been very unusual.

## Petrol Sets the Spring, Services the New Year

Splitting the basket into its parts shows where that calendar comes from:

{% capture code_parts %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# the components need a FRED API key (FRED_API_KEY) for the years before the last three
economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

calendar = {}
for measure in ["energy", "goods", "services"]:
    index = economics.get_consumer_price_index(countries="United States", period="monthly", measure=measure)
    change = index.iloc[:, 0].pct_change(fill_method=None).loc["1990":"2025"].dropna()
    calendar[measure] = change.groupby(change.index.month).mean()
```
{% endcapture %}
{% include ft-chart.html id="ise-parts" src="/assets/data/article-charts.json" label="US consumer prices by calendar month for energy, goods and services, 1990 to 2025" code=code_parts mcp="What was the monthly change in the US consumer price index for energy, goods and services in each month of 2024 and 2025, before seasonal adjustment?" %}

**Petrol drives the swings in the spring and the autumn, and services do much of the work in January.** Energy prices rose about 2% a month in the spring and fell by about as much towards the end of the year, because petrol gets dearer before the summer driving season and cheaper after it. Goods prices also fell in November and December, the months of the holiday discounts.

Services rose about 0.5% in the average January, against about 0.1% in the last months of the year. My reading is that many service prices are set once a year, around New Year, but the data only shows the timing, not who changed which price.

## In Europe, January Is the Cheapest Month

In the euro area and the UK, the year starts the other way round:

{% capture code_europe %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

prices = economics.get_consumer_price_index(countries=["United States", "Euro Area", "United Kingdom"], period="monthly")

# average one-month change per calendar month; the euro area starts in 1996
change = prices.pct_change(fill_method=None).loc["1990":"2025"]
calendar = change.groupby(change.index.month).mean()

# euro area goods prices, where the sales show, from 2000
goods = economics.get_consumer_price_index(countries="Euro Area", period="monthly", measure="goods")
goods_change = goods.iloc[:, 0].pct_change(fill_method=None).loc["2000":"2025"].dropna()
goods_calendar = goods_change.groupby(goods_change.index.month).mean()
```
{% endcapture %}
{% include ft-chart.html id="ise-europe" src="/assets/data/article-charts.json" label="Consumer prices by calendar month in the US, the euro area and the UK" code=code_europe mcp="What was the monthly change in consumer prices in the United States, the Euro Area and the United Kingdom in each month of 2024 and 2025?" %}

**January, the month of the winter sales, saw prices fall about 0.5% on average in both the euro area and the UK.** The sales show most in goods prices, which in the euro area fell about 0.8% in the average January. Prices picked up again in the spring, in the UK most of all in April, the start of the UK tax year, when many household bills go up. Prices in both also fell in July, the month of the summer sales.

The US index counts sales too, but in the US the discounts come in November and December, and in January energy and services push prices up. So when a European January figure looks like falling inflation, it is mostly the sales. When a US one looks like rising inflation, it is mostly the new year.

## After Adjustment, January Keeps a Small Lead

If seasonal adjustment works, no month should stand out once it is done. In the figures as the BLS revised them in February 2026, hardly any did:

{% capture code_sa %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# the seasonally adjusted history needs a FRED API key (FRED_API_KEY)
economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

# horizon=1 gives the seasonally adjusted one-month change, annualized
all_items = economics.get_inflation_rate(countries="United States", measure="all", horizon=1)
core = economics.get_inflation_rate(countries="United States", measure="core", horizon=1)

calendar = {}
for name, rate in {"All items": all_items, "Core": core}.items():
    change = ((1 + rate.iloc[:, 0]) ** (1 / 12) - 1).loc["1990":"2025"].dropna()
    calendar[name] = change.groupby(change.index.month).mean()

# core: January against the other months, before and after 2008
core_change = ((1 + core.iloc[:, 0]) ** (1 / 12) - 1).loc["1990":"2025"].dropna()
for start, end in [("1990", "2007"), ("2008", "2025")]:
    half = core_change.loc[start:end]
    january, other = half[half.index.month == 1].mean(), half[half.index.month != 1].mean()
```
{% endcapture %}
{% include ft-chart.html id="ise-sa" src="/assets/data/article-charts.json" label="US consumer prices by calendar month after seasonal adjustment" code=code_sa mcp="What was the seasonally adjusted monthly change in US consumer prices, all items and core, in each month of 2024 and 2025?" %}

**After adjustment, US core prices rose only about a fifth faster in the average January than in the other months.** On average over these years, a lead that small could simply be chance, and the rest of the year looks the way it should, with no month far from the others.

The lead also got smaller. Before 2008, the year the financial crisis broke, it was about twice as large as after. My reading is that the seasonal factors, the monthly corrections that are estimated from the data itself, slowly absorb a lead that comes back every year. It didn't go away, though, as the next section shows.

## January Came Out Ahead in Most Years

An average can hide how often something happens. For each year, I compared the adjusted core rise in January with the average of that year's other months:

{% capture code_jan %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# the seasonally adjusted history needs a FRED API key (FRED_API_KEY)
economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

core = economics.get_inflation_rate(countries="United States", measure="core", horizon=1)

change = ((1 + core.iloc[:, 0]) ** (1 / 12) - 1).loc["1990":"2025"].dropna()

# January minus the average of the year's other months
gap = {}
for year in range(1990, 2026):
    months = change.loc[str(year)]
    gap[year] = months[months.index.month == 1].mean() - months[months.index.month != 1].mean()
```
{% endcapture %}
{% include ft-chart.html id="ise-jan" src="/assets/data/article-charts.json" label="US core prices in January against the rest of the year, seasonally adjusted, 1990 to 2025" code=code_jan mcp="What was the seasonally adjusted monthly change in US core consumer prices in each month of 2023, 2024 and 2025?" %}

**January came out ahead of the rest of its year in about seven years out of ten, and in each of the last four.** A fair coin would only rarely land on one side that often, so this regularity is unlikely to be chance, even though the size of the lead could be. The average lead is pulled down by a few years such as 2021, when the economy reopened after the pandemic and prices took off later in the year.

## The First Prints Showed More of the Lead Than the Revised Data

All of the adjusted figures above are revised ones. The BLS re-estimates its seasonal factors every year, which can change five years of adjusted figures, while markets react to the number as it was first published. Economists at the Federal Reserve looked at those first figures from 2003 to 2019. In about seven years out of ten, core inflation was higher in the first half of the year than in the second. In the revised data, either half was as likely to come out higher.[^fed] So the first prints showed more of an early-year lead than this test does, and the revisions took most of it out afterwards.

There is also a gap in the data. The BLS could not publish most of its October 2025 figures because of the lapse in federal funding that autumn, so October and November 2025 are missing here.[^shutdown] That doesn't change the picture in the averages, but anyone who rebuilds the series should leave those months out rather than fill them.

## What This Means for Reading an Inflation Print

The textbook view holds up. The yearly inflation rate isn't distorted by the seasons, and seasonal adjustment takes out nearly all of the calendar in the monthly figures. What it leaves in the US is a small January lead in core prices. On average it could be chance, but January came out ahead in most years, and the lead was larger in the first published figures than in the revised ones.

For anyone reading a January print, the raw figure is best compared with the same month in earlier years. A rise of about 0.4% is an ordinary US January, and a fall of about 0.5% an ordinary European one. The adjusted figure deserves a small allowance for the January lead, and February and March say more about a new trend than January alone. The adjusted figure will also be revised, and the first published figures showed more of an early-year lead than the revised ones, so a January surprise is best judged against earlier Januaries as they were first published.

[^bls]: [U.S. Bureau of Labor Statistics, Seasonal adjustment in the CPI: questions and answers](https://www.bls.gov/cpi/seasonal-adjustment/questions-and-answers.htm){:target="_blank"}
[^fed]: [Peneva, E., Sadée, N., and Vine, D. (2026). Residual Seasonality in Core Consumer Price Inflation: An Update. FEDS Notes, Board of Governors of the Federal Reserve System, 11 December 2026](https://www.federalreserve.gov/econres/notes/feds-notes/residual-seasonality-in-core-consumer-price-inflation-an-update-20261211.html){:target="_blank"}
[^shutdown]: [U.S. Bureau of Labor Statistics, 2025 federal government shutdown: impact on the CPI](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi.htm){:target="_blank"}

### Data and method

**Source.** The US consumer price index for all urban consumers (CPI-U) of the Bureau of Labor Statistics, all items, core (all items less food and energy), energy, goods and services, January 1989 to December 2025, not seasonally adjusted, and its seasonally adjusted all items and core indices. The euro area harmonised index of consumer prices (HICP) of Eurostat from January 1996 and the UK consumer prices index (CPI) of the Office for National Statistics from January 1989, both not seasonally adjusted. Data to 31 December 2025.

**How the series is built.** The US all-items index comes through the Bank for International Settlements, which republishes the CPI-U on a 2010 = 100 base, and the components and the seasonally adjusted indices come from the BLS through FRED. The BLS adjusts with the X-13ARIMA-SEATS program of the US Census Bureau. The seasonally adjusted figures are the revised ones, with the seasonal factors the BLS re-estimated in February 2026. October 2025 was not published, so the US one-month changes of October and November 2025 are missing.

**What I did to it.** For every month I took the one-month percentage change of the index and averaged it per calendar month over 1990 to 2025 (the euro area from 1996). The seasonally adjusted series comes as an annualized one-month change, which I turned back into a one-month change. To test whether the calendar months differ by more than chance I ran an analysis of variance on the one-month changes by calendar month (p below 0.0001 for every raw series; 0.48 for adjusted all items and 0.91 for adjusted core). For January against the other months I used a Welch t-test (adjusted core t = 1.76 over 1990 to 2025, 1.84 before 2008 and 0.77 from 2008) and, for the count of years in which January beat the rest of its year, a binomial test (25 of 36, p = 0.03).

**Limits.** The test uses the revised seasonally adjusted data only. The first published figures, which markets react to, can't be rebuilt correctly from first-release index levels, because the January figure is published with new seasonal factors and the December figure before it with the old ones. The Federal Reserve note cited above uses the figures as they were first published. The calendar months are averages over 36 years, in which inflation itself ran from close to zero to the surge of 2021 and 2022. The causes named for each season (the driving season, the sales, the new year's prices) are readings of the timing, not tested.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the price indices come from its [consumer price index](/projects/financetoolkit/docs/economics/consumer-price-index) and the seasonally adjusted changes from its [inflation rate](/projects/financetoolkit/docs/economics/inflation-rate) in the economics module. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Peneva, E., and Sadée, N. (2019). [Residual Seasonality in Core Consumer Price Inflation: An Update](https://doi.org/10.17016/2380-7172.2318){:target="_blank"}. FEDS Notes, Board of Governors of the Federal Reserve System.
- Peneva, E., Sadée, N., and Vine, D. (2026). [Residual Seasonality in Core Consumer Price Inflation: An Update](https://www.federalreserve.gov/econres/notes/feds-notes/residual-seasonality-in-core-consumer-price-inflation-an-update-20261211.html){:target="_blank"}. FEDS Notes, Board of Governors of the Federal Reserve System.
- U.S. Bureau of Labor Statistics. [Seasonal adjustment in the CPI](https://www.bls.gov/cpi/seasonal-adjustment/){:target="_blank"}.

{% include ft-charts-script.html %}
