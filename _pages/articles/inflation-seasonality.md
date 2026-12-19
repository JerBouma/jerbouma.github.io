---
title: "Do January Inflation Prints Really Run High?"
seo_title: "Inflation Seasonality: Do January CPI Prints Run High?"
date: 2028-08-17 15:00:00 +0200
last_modified_at: 2028-08-17
permalink: /articles/inflation-seasonality
excerpt: "From 1990 to 2025 US consumer prices rose about 0.4% in the average January, twice an average month, while in the euro area and the UK January was the month prices fell most. After seasonal adjustment the US January lead was small, but core prices still came out ahead in about seven years in ten."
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
  - "Before seasonal adjustment, US prices rose about 0.4% in the average January, February and March, twice an average month, and fell slightly in November and December."
  - "In the euro area and the UK the calendar ran the other way in January: prices fell about 0.5% in the average January, the month of the winter sales."
  - "After seasonal adjustment, US core prices rose only a little faster in January than in other months, but January came out ahead in 25 of 36 years, and the first published figures showed more of an early-year lead than the revised ones."
cover:
  image: /assets/images/articles/inflation-seasonality/cover.jpg
  alt: "Black-and-white photograph of an old grocery store with a long wooden floor, glass counters and tins in bins on the right, shelves stacked to the ceiling with cans and jars, and two grocers behind the counter."
  credit: "Grocery store interior, Oxford, Ohio, Frank R. Snyder, undated, no known copyright restrictions (Miami University Libraries)"
  link: "https://commons.wikimedia.org/wiki/File:Grocery_store_interior_n.d._(3194462436).jpg"
  position: "50% 55%"
  creator: "Frank R. Snyder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the average January from 1990 to 2025, US consumer prices rose by about 0.4%, twice as much as in an average month, and in the average December they fell. In the euro area and in the UK, January was the month in which prices fell the most.

Do January inflation prints really run high? Before seasonal adjustment they do in the US, and in Europe they run low. Both come from the calendar of the shops and the bills. Once the season is taken out, US core prices still rose a little faster in January than in the rest of the year. The lead was small, about a fifth of a normal month's rise, but it showed up in about seven years out of ten. That matters because markets and central banks react to a single monthly figure, and a January surprise is read as news about inflation. The 12-month rate that central banks target compares each month with the same month a year earlier, so the seasons drop out of it. This test is about the one-month figures in between. I use the US consumer price index of the Bureau of Labor Statistics from 1990 to 2025, with the euro area from 1996 and the UK as a check.

## US Prices Rise Most in the First Months of the Year

Consumer prices have a calendar. Petrol gets dearer in the spring, shops cut prices before the holidays, and many prices are reset once a year at the turn of it. Statistics offices take that calendar out with seasonal adjustment: they estimate from past years how much each month normally differs and remove it. The Bureau of Labor Statistics does this with the X-13ARIMA-SEATS program of the US Census Bureau and publishes new seasonal factors every February, with the January figures.[^bls] If the adjustment works, no month should stand out in the adjusted data, while the raw data should show the same calendar year after year.

The raw calendar was clear in both all items and core prices, which leave out food and energy:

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

**Before adjustment, US prices rose about 0.4% to 0.5% in the average January, February and March, twice an average month, and fell slightly in November and December.** Core prices kept much the same calendar, high in the first quarter and lowest in December. January is not even the highest month in the raw data: March is, and February comes close.

So a raw January figure says little on its own. A rise of 0.4% is what an ordinary January looked like in these 36 years, and the same rise in November would have been very unusual.

## Petrol Sets the Spring, Services the New Year

The parts of the basket show where the calendar comes from:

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

**Energy rose about 2% a month from March to June and fell by about as much from October to December.** Petrol usually gets dearer towards the summer driving season and cheaper after it, and that swing sets the shape of the headline figure in the spring and the autumn. Goods also fell at the end of the year, about 0.4% to 0.5% in November and December, the months of the holiday discounts.

Services are where January stands out. They rose about 0.5% in the average January, against about 0.1% in the last three months of the year. My reading is that many service prices are set once a year, at the turn of it. The data shows the timing, though, not who changed which price.

## In Europe, January Is the Cheapest Month

The same test on another market gives an opposite January. The euro area's harmonised index and the UK's consumer price index both have a calendar of their own:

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

**In the average January, prices fell about 0.5% in both the euro area and the UK.** That is when the winter sales run, and it shows in the goods prices of the euro area, which fell about 0.8% in the average January from 2000. Prices then recovered in the spring, by about 0.8% in the average euro area March and 0.7% in the average UK April, the start of the UK tax year, when many household bills go up. July, the month of the summer sales, was the other month in which European prices fell.

The US index counts sales too, but its goods discounts fall in November and December, and in January energy and services push the other way. For anyone who compares countries on a single month, that makes a large difference. A European January print that looks like falling inflation is mostly the sales, and a US one that looks like rising inflation is mostly the new year.

## After Adjustment, January Keeps a Small Lead

Seasonal adjustment should remove all of this. The test is whether January still stands out in the adjusted figures, as the BLS revised them in February 2026:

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

**After adjustment, core prices rose only about a fifth faster in the average January than in the other months.** Averaged over 36 years, a lead that small could simply be chance. All items showed a lead of about the same size, also within what chance can produce. Across the twelve months, the adjusted data looks the way it should: no month far from the rest.

The lead also got smaller over time. Before 2008, the year the financial crisis broke, it was about twice as large as from 2008 onwards. My reading is that the seasonal factors, which are estimated from the data itself, gradually take in a lead that comes back every year, but the next section shows it did not disappear.

## January Came Out Ahead in Seven Years in Ten

The average can hide a pattern that a count shows. For each year, I took the adjusted core rise in January and subtracted the average of that year's other months:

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

**January came out ahead of the rest of its year in 25 of the 36 years, and in each year from 2022 to 2025.** A coin would land that often on one side only rarely, so this regularity is unlikely to be chance even though the average lead could be. The average is pulled down by a few years such as 2021, when prices took off through the rest of the year as the economy reopened after the pandemic and January was left far behind.

## The First Prints Showed More of the Lead Than the Revised Data

All of the adjusted figures above are the revised ones. The BLS re-estimates its seasonal factors every year, and those calculations can revise five years of adjusted figures. What markets reacted to was the first published number. Economists at the Federal Reserve found that in the first published data, core inflation was higher in the first half of the year in about 70% of the years from 2003 to 2019, while in the revised data it was as likely to be higher in the second half.[^fed] So the first prints carried more of an early-year lead than this test shows, and the revisions took most of it out afterwards. Testing on the revised data alone understates what a reader of the monthly releases saw at the time.

There is also a gap in the data. The BLS could not publish most of its October 2025 indices because of the lapse in federal funding that autumn, so October and November 2025 are missing here.[^shutdown] It changes nothing in the averages, but anyone who rebuilds this series should drop those months rather than fill them.

## What This Means for Reading an Inflation Print

The textbook view holds up. The 12-month inflation rate is not distorted by the seasons, and seasonal adjustment takes out nearly all of the calendar in the monthly figures. What it leaves behind in the US is small, a January rise in core prices about a fifth larger than in other months, but regular enough that January came out ahead in most years, and larger in the first published numbers than in the revised ones.

For a professional reading a January print, the raw figure is best compared with the same month in earlier years. A 0.4% rise is an ordinary US January and a 0.5% fall an ordinary European one. The adjusted figure deserves some allowance for a January lead of a few hundredths of a point, and February and March say more about a new trend than January alone. Keep in mind as well that the adjusted figure will be revised, so a January surprise is best judged against the revised history of earlier years rather than against what was first published at the time.

[^bls]: [U.S. Bureau of Labor Statistics, Seasonal adjustment in the CPI: questions and answers](https://www.bls.gov/cpi/seasonal-adjustment/questions-and-answers.htm){:target="_blank"}
[^fed]: [Peneva, E., Sadée, N., and Vine, D. (2026). Residual Seasonality in Core Consumer Price Inflation: An Update. FEDS Notes, Board of Governors of the Federal Reserve System, 11 December 2026](https://www.federalreserve.gov/econres/notes/feds-notes/residual-seasonality-in-core-consumer-price-inflation-an-update-20261211.html){:target="_blank"}
[^shutdown]: [U.S. Bureau of Labor Statistics, 2025 federal government shutdown: impact on the CPI](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi.htm){:target="_blank"}

### Data and method

**Source.** The US consumer price index for all urban consumers (CPI-U) of the Bureau of Labor Statistics, all items, core (all items less food and energy), energy, goods and services, January 1989 to December 2025, not seasonally adjusted, and its seasonally adjusted all items and core indices. The euro area harmonised index of consumer prices (HICP) of Eurostat from January 1996 and the UK consumer prices index (CPI) of the Office for National Statistics from January 1989, both not seasonally adjusted. Data to 31 December 2025.

**How the series is built.** The US all-items index comes through the Bank for International Settlements, which republishes the CPI-U on a 2010 = 100 base, and the components and the seasonally adjusted indices come from the BLS through FRED. The seasonally adjusted figures are the revised ones, with the seasonal factors the BLS re-estimated in February 2026. October 2025 was not published, so the US one-month changes of October and November 2025 are missing.

**What I did to it.** For every month I took the one-month percentage change of the index and averaged it per calendar month over 1990 to 2025 (the euro area from 1996). The seasonally adjusted series comes as an annualized one-month change, which I turned back into a one-month change. To test whether the calendar months differ by more than chance I ran an analysis of variance on the one-month changes by calendar month (p below 0.0001 for every raw series; 0.48 for adjusted all items and 0.91 for adjusted core). For January against the other months I used a Welch t-test (adjusted core t = 1.76 over 1990 to 2025, 1.84 before 2008 and 0.77 from 2008) and, for the count of years in which January beat the rest of its year, a binomial test (25 of 36, p = 0.03).

**Limits.** The test uses the revised seasonally adjusted data only. The first published figures, which markets react to, can't be rebuilt correctly from first-release index levels, because the January figure is published with new seasonal factors and the December figure before it with the old ones. The Federal Reserve note cited above uses the figures as they were first published. The calendar months are averages over 36 years, in which inflation itself ran from close to zero to the surge of 2021 and 2022. The causes named for each season (the driving season, the sales, the new year's prices) are readings of the timing, not tested.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the price indices come from its [consumer price index](/projects/financetoolkit/docs/economics/consumer-price-index) and the seasonally adjusted changes from its [inflation rate](/projects/financetoolkit/docs/economics/inflation-rate) in the economics module. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Peneva, E., and Sadée, N. (2019). [Residual Seasonality in Core Consumer Price Inflation: An Update](https://doi.org/10.17016/2380-7172.2318){:target="_blank"}. FEDS Notes, Board of Governors of the Federal Reserve System.
- Peneva, E., Sadée, N., and Vine, D. (2026). [Residual Seasonality in Core Consumer Price Inflation: An Update](https://www.federalreserve.gov/econres/notes/feds-notes/residual-seasonality-in-core-consumer-price-inflation-an-update-20261211.html){:target="_blank"}. FEDS Notes, Board of Governors of the Federal Reserve System.
- U.S. Bureau of Labor Statistics. [Seasonal adjustment in the CPI](https://www.bls.gov/cpi/seasonal-adjustment/){:target="_blank"}.

{% include ft-charts-script.html %}
