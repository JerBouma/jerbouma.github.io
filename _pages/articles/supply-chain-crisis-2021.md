---
title: "What Caused the 2021 Supply Chain Crisis"
seo_title: "The 2021 Supply Chain Crisis Explained: Causes and Inflation"
date: 2028-09-12 15:00:00 +0200
last_modified_at: 2027-11-09
permalink: /articles/supply-chain-crisis-2021
excerpt: "In 2021 the factories had reopened, yet ships queued outside the ports and the prices of goods rose faster than most people had ever seen."
description: "The 2021 supply chain crisis explained: the pressure index hit a record 4.43 in December 2021, US retail sales ran 12% above 2020 and goods inflation reached 14.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 2021 the world came out of its lockdowns and wanted to buy things. Getting those things to the shops turned out to be the hard part."
cover:
  image: /assets/images/articles/supply-chain-crisis-2021/cover.jpg
  alt: "A satellite image of the ports of Los Angeles and Long Beach with dozens of cargo ships at anchor as small light dashes on the dark water of San Pedro Bay."
  credit: "Ships waiting to enter the ports of Los Angeles and Long Beach, 10 October 2021, European Union, Copernicus Sentinel-2 imagery (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Ships_queuing_to_enter_terminals_in_Los_Angeles_and_Long_Beach_(Copernicus).jpg"
  position: "50% 35%"
  creator: "European Union, Copernicus Sentinel-2 imagery"
  license: "https://commons.wikimedia.org/wiki/Template:Attribution-Copernicus"
---

In the autumn of 2021 a European satellite passed over the bay outside Los Angeles and Long Beach, the two ports through which a large part of what Americans buy from Asia arrives. It photographed more than seventy cargo ships lying at anchor, waiting for a berth, where one or two used to wait.[^ships] The lockdowns of the year before were over and the factories in China were working again. Still, orders took months to arrive and the prices of things in the shops rose faster than most people had ever seen. This is the story of where that queue came from, and of why it cleared long before the inflation it helped set off.

## The Factories Reopened and the Queues Grew

Economists at the Federal Reserve Bank of New York built a single measure of that strain early in 2022. It combines what it costs to ship goods by sea and air with the delivery times, backlogs and stocks that manufacturers report in seven large economies, from China and Japan to the euro area and the United States.[^gscpi] It is expressed in standard deviations, a measure of how far a month is from the average, so zero is an ordinary month and one is a clearly strained one. The index since 1998:

{% capture code_pressure %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2025-12-31")

pressure = economics.get_supply_chain_pressure_index()
pressure.index = pressure.index.astype(str)
pressure = pressure["World"]

# the first tab runs to December 2024, the third to December 2025
since_1998 = pressure.loc[:"2024-12"]
pandemic = pressure.loc["2019-01":"2023-12"]

# the highest month before 2020, the highest of all and the lowest
before_2020 = pressure.loc[:"2019-12"].idxmax(), pressure.loc[:"2019-12"].max()
peak = pressure.idxmax(), pressure.max()
low = pressure.idxmin(), pressure.min()

# the months above 2, and the first month below zero after the peak
above_two = pressure[pressure > 2].index
below_zero = pressure.loc["2022-01":][pressure.loc["2022-01":] < 0].index[0]

# December 2025, and the highest month since the index fell below zero in 2023
december_2025 = pressure.loc["2025-12"]
highest_since_2023 = pressure.loc["2023-02":].idxmax(), pressure.loc["2023-02":].max()
```
{% endcapture %}
{% include ft-chart.html id="sc-pressure" src="/assets/data/article-charts.json" label="Global Supply Chain Pressure Index, 1998 to 2024, 2019 to 2023 and 1998 to 2025" code=code_pressure mcp="What was the New York Fed Global Supply Chain Pressure Index in each month from January 1998 to December 2025, what was its highest value before 2020 and in which month, when did it peak, in which month after the peak did it first fall below zero, and what was it in December 2025?" %}

**At the end of 2021 the strain was nearly three times as high as in the worst month before the pandemic.**

That earlier high came in the spring of 2011, after the earthquake and tsunami in Japan stopped car and electronics plants, and it was gone within two months. The pandemic brought two separate rises. The first came in the spring of 2020, when lockdowns closed factories in China and then in Europe and North America. By the autumn of that year the index was back at an ordinary level. The second rise began at the end of 2020 and lasted well over a year, at a time when most factories had reopened. Something other than closed factories has to explain it.

## Households Bought Things Instead of Trips

What changed was what people spent their money on. Travel, restaurants, concerts and sports were closed off or felt unsafe. Next to that, the government's relief payments and wider unemployment benefits kept incomes up.[^cares] The money went to furniture, electronics, cars and home improvement. Retail sales adjusted for consumer prices show how much Americans bought, wherever it was made, and industrial production shows what American factories, mines and utilities made. The chart sets both against February 2020, the last month before the pandemic shut down much of the United States:

{% capture code_demand %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2024-12-31")

sales = economics.get_retail_sales(inflation_adjusted=True)["United States"]
output = economics.get_industrial_production_index()["United States"]
sales.index, output.index = sales.index.astype(str).str[:7], output.index.astype(str).str[:7]

# both as an index with February 2020 = 100
demand = pd.DataFrame({"Real retail sales": sales, "Industrial production": output})
demand = demand / demand.loc["2020-02"] * 100

march_2021 = demand.loc["2021-03"]
rest_of_2021 = demand.loc["2021-03":"2021-12"].mean()
in_2022 = demand.loc["2022-01":"2022-12"].mean()

# the largest rise in real retail sales over 13 months before the pandemic
largest_before = (sales / sales.shift(13) - 1).loc[:"2020-02"].max()
# and the yearly growth in the five years to February 2020
usual = (sales.loc["2020-02"] / sales.loc["2015-02"]) ** (1 / 5) - 1
```
{% endcapture %}
{% include ft-chart.html id="sc-demand" src="/assets/data/article-charts.json" label="Real retail sales and industrial production in the United States, February 2020 = 100, 2019 to 2022" code=code_demand mcp="Using US retail sales adjusted for inflation and the US industrial production index, how did both develop in each month from January 2019 to December 2022 when indexed to 100 in February 2020, and how far above or below February 2020 were they in March 2021?" %}

**A year into the pandemic Americans bought about a seventh more in the shops than before it, while their own factories made slightly less.**

In normal years such sales grow by a few percent, and the jump of 2021 was larger than any before it in the data, which starts in 1992. It did not fade either. Through the rest of 2021 and all of 2022, sales stayed about an eighth above where they had been before the pandemic, and American factories needed until the spring of 2022 to make as much as before it.

The difference had to come by ship, much of it from China, which had become the world's workshop after it [joined the WTO in 2001](/articles/china-wto-accession). A container port, a shipping line or a chip factory is planned for a few percent of growth a year, and none of them can add an eighth to what it handles in a few months. Outbreaks that slowed Chinese ports for weeks at a time in 2021 made it worse, but a system with that much more to carry would have been short of ships and berths without them.

## The Metals in Those Goods Became Scarce Too

The same buying reached the materials the goods are made of. Tin is the solder on every circuit board, aluminium goes into cars, cans and packaging, and copper into wiring and motors. Their monthly prices against their average of 2019:

{% capture code_inputs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2024-12-31")

metals = economics.get_commodity_prices(commodity=["Tin", "Aluminum", "Copper"])
metals.index = metals.index.astype(str)

# the highest monthly tin price since 1960, in US dollars per tonne
tin_record = metals["Tin"].idxmax(), metals["Tin"].max()

# each price as an index with the average of 2019 = 100
index = metals / metals.loc["2019-01":"2019-12"].mean() * 100
index = index.loc["2019-01":"2023-12"]

low_2020 = index.loc["2020-04"]
end_2021 = index.loc["2021-12"]
```
{% endcapture %}
{% include ft-chart.html id="sc-inputs" src="/assets/data/article-charts.json" label="Prices of tin, aluminium and copper, average of 2019 = 100, 2019 to 2023" code=code_inputs mcp="Using the World Bank commodity prices, what were the monthly prices of tin, aluminum and copper from January 2019 to December 2023 as an index with the average of 2019 at 100, and how high was each in December 2021?" %}

**By the end of 2021 tin cost twice as much as it had in 2019.**

Copper and aluminium were about half as expensive again. In the months of 2020 in which mines, smelters and factories were closed, all three prices had fallen, and they rose when the buying came back, which points to demand more than to closed mines and smelters. Tin went on to the highest monthly price in the World Bank's data, which goes back to 1960. Of the three, it is the metal most tied to electronics, one of the things households bought much more of in those years.

## The Shortage Reached the Shops

If goods are short, their prices should rise first, while haircuts and rents carry on as before. The Bureau of Labor Statistics splits the consumer price index into goods, which it calls commodities, and services. Inflation of both, as the change on the same month a year earlier:

{% capture code_inflation %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the history of these two indices before the last three years needs a free FRED API key:
# Economics(start_date="1957-01-01", end_date="2024-12-31", fred_api_key="...")
economics = Economics(start_date="1957-01-01", end_date="2024-12-31")

goods = economics.get_inflation_rate("United States", measure="goods")["United States"]
services = economics.get_inflation_rate("United States", measure="services")["United States"]
inflation = pd.DataFrame({"Goods": goods, "Services": services})
inflation.index = inflation.index.astype(str)

december_2021 = inflation.loc["2021-12"]
peaks = inflation.loc["2019-01":].idxmax(), inflation.loc["2019-01":].max()
highest_before = inflation["Goods"].loc[:"2020-12"].idxmax(), inflation["Goods"].loc[:"2020-12"].max()
average_2010s = inflation.loc["2010-01":"2019-12"].mean()

# the months in which goods prices rose faster than services prices
goods_ahead = inflation[inflation["Goods"] > inflation["Services"]].loc["2019-01":].index
share_1990_2019 = (inflation["Goods"] > inflation["Services"]).loc["1990-01":"2019-12"].mean()

# how closely goods inflation followed the pressure index of some months earlier, 2019 to 2024
pressure = economics.get_supply_chain_pressure_index()["World"]
pressure.index = pressure.index.astype(str)
correlation = {lag: pressure.loc["2019-01":"2024-12"].corr(inflation["Goods"].shift(-lag).loc["2019-01":"2024-12"]) for lag in range(0, 7)}
```
{% endcapture %}
{% include ft-chart.html id="sc-inflation" src="/assets/data/article-charts.json" label="Goods and services inflation in the United States, 2019 to 2024 and since 1957" code=code_inflation mcp="What was US consumer price inflation for goods and for services in each month from January 2019 to December 2024, when did each peak, and in which months did goods prices rise faster than services prices?" %}

**For almost two years goods prices rose faster than services prices, which in normal times rarely happens.**

Factories get more efficient faster than hairdressers and landlords do, so goods usually become dearer more slowly than services. In 2021 that turned around. By the end of the year goods cost about 12% more than a year before, and in the spring of 2022 goods inflation reached the highest level in the series. Some caution is due with that record, because petrol counts as a good, and the oil price rose after Russia invaded Ukraine in February 2022.

How much of this was a shortage of supply and how much a surge in demand can't be read from two lines. Adam Shapiro of the Federal Reserve Bank of San Francisco sorted the categories of consumer spending by whether their prices and quantities moved together (a sign of demand) or apart (a sign of supply), and found that supply explained about half of the rise in inflation up to the spring of 2022.[^shapiro] The pressure index itself is built with the part that follows demand taken out, so it can only tell part of the story of those prices.

## The Ports Cleared but Inflation Moved On

The queues were gone within about a year. Through 2022 the index came down, and early in 2023 it fell below zero, which means transport and factories were less strained than in an average month. Tin, which had risen most, was back near its 2019 price by the autumn of 2022, and by the summer of 2023 goods were cheaper than a year before. Americans still bought far more than before the pandemic, but their purchases had stopped growing in the spring of 2021. My reading is that this was enough: once the amount to be carried stopped rising, the extra ships and longer hours at the ports caught up with it. The data shows the timing and can't prove that explanation.

**Services inflation peaked a year after the supply strain did, and it came down far more slowly.**

At its highest, early in 2023, services prices rose by more than 7% a year, while goods inflation was coming down fast. Rents and wages had started to follow the general rise in prices, and those don't come down when a port clears. For anyone trying to understand the inflation of those years, this is where the supply chain story reaches its limit: it explains the first year well and the second year poorly.

## Then and Now: Two Canals Lost Traffic and Goods Prices Fell

In 2023 and 2024 world shipping was disrupted again, this time on the supply side alone. A drought lowered the lake that feeds the locks of the Panama Canal, and from the summer of 2023 the canal authority cut the number of ships allowed through each day. From November 2023 attacks on ships in the Red Sea kept much of the traffic away from the Suez Canal, and ships sailed around Africa instead. Ships per day through both canals:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2022-01-01", end_date="2024-12-31")

canals = economics.get_chokepoint_transits(chokepoints=["Panama Canal", "Suez Canal"])
canals = canals.xs("Total", axis=1, level=1)
canals.index = canals.index.astype(str)

# the average number of ships per day, by month and by year
per_day = canals.groupby(canals.index.str[:7]).mean().loc["2023-01":"2024-12"]
per_year = canals.groupby(canals.index.str[:4]).mean().loc["2023":"2024"]
january = per_day.loc["2024-01"] / per_day.loc["2023-01"] - 1

pressure = economics.get_supply_chain_pressure_index()["World"]
pressure.index = pressure.index.astype(str)
pressure_2024 = pressure.loc["2024-01":"2024-12"].min(), pressure.loc["2024-01":"2024-12"].max()

goods = economics.get_inflation_rate("United States", measure="goods")["United States"]
goods.index = goods.index.astype(str)
goods_2024 = goods.loc["2024-01":"2024-12"].min(), goods.loc["2024-01":"2024-12"].max()

# real retail sales in 2024 against 2023
sales = economics.get_retail_sales(inflation_adjusted=True)["United States"]
sales.index = sales.index.astype(str)
sales_2024 = sales.loc["2024-01":"2024-12"].mean() / sales.loc["2023-01":"2023-12"].mean() - 1
```
{% endcapture %}
{% include ft-chart.html id="sc-then-now" src="/assets/data/article-charts.json" label="Ships per day through the Panama Canal and the Suez Canal, the Global Supply Chain Pressure Index and US goods inflation, 2023 and 2024" code=code_then_now mcp="Using the IMF PortWatch chokepoint transits, what was the average number of ships per day through the Panama Canal and the Suez Canal in each month of 2023 and 2024, and what were the New York Fed Global Supply Chain Pressure Index and US goods inflation in each month of 2024?" %}

**At the start of 2024 the Suez Canal carried about a third fewer ships than a year before and the Panama Canal two fifths fewer, and the prices of goods hardly reacted.**

Two of the main routes of world trade were restricted in the same months, which had not happened in 2021, and deliveries took longer. Yet the pressure index never rose much above zero in 2024, and goods cost about the same as a year before. The difference was on the side of demand. Americans bought slightly less in 2024 than in 2023, so there were ships free to sail the longer routes. A disruption of supply raised prices in 2021 because it met demand that already exceeded what ships, ports and factories could handle.

The pressure index stayed close to zero through most of 2025 and rose at the end of the year. In December 2025 it stood at 0.55, about half a standard deviation above an ordinary month and its highest since January 2023, but far below the strain of four years earlier.

For the next episode I would watch retail sales after inflation against their own trend, next to the pressure index. The first says whether demand is running ahead, the second whether transport and factories are keeping up. Goods inflation is usually lower than services inflation, so when it runs higher, that is a sign that the strain has reached the shops.

[^ships]: [EU Space Programme, Copernicus image of the day, 14 October 2021](https://eu-space.europa.eu/components/earth-observation-copernicus/image-of-the-day/ships-queuing-enter-terminals-los-angeles-and-long-beach){:target="_blank"}
[^gscpi]: [Benigno, di Giovanni, Groen and Noble, Liberty Street Economics, 4 January 2022](https://libertystreeteconomics.newyorkfed.org/2022/01/a-new-barometer-of-global-supply-chain-pressures/){:target="_blank"}
[^cares]: [US Treasury, about the CARES Act](https://home.treasury.gov/policy-issues/coronavirus/about-the-cares-act){:target="_blank"}
[^shapiro]: [Adam Hale Shapiro, FRBSF Economic Letter 2022-15](https://www.frbsf.org/research-and-insights/publications/economic-letter/2022/06/how-much-do-supply-and-demand-drive-inflation/){:target="_blank"}

### Data and method

**Source:** the Federal Reserve Bank of New York's [Global Supply Chain Pressure Index](https://www.newyorkfed.org/research/policy/gscpi){:target="_blank"}, January 1998 to December 2024, and to December 2025 for the third tab of the first chart; the US Census Bureau's advance monthly retail and food services sales and the Federal Reserve's G.17 industrial production index, 1992 to 2024; the Bureau of Labor Statistics' consumer price index for all urban consumers, commodities and services, 1957 to 2024; the World Bank's commodity price data (the Pink Sheet), 1960 to 2024; and IMF PortWatch's [daily chokepoint transits](https://portwatch.imf.org/pages/chokepoints){:target="_blank"}, 2023 and 2024.

**How the series is built:** the pressure index is the common component of 27 series on transport costs and on manufacturers' delivery times, backlogs and purchased stocks, after the part of each series that is explained by demand is removed. Retail sales and industrial production are seasonally adjusted, the price indices are not. PortWatch counts a ship on the day it crosses the boundary drawn around a canal, read from the position signals ships broadcast.

**What I did to it:** I divided retail sales by the consumer price index for all items of the same month and set them and industrial production to 100 in February 2020. The metal prices are monthly averages in US dollars per tonne, divided by their average over 2019. Inflation is the change in each price index on the same month a year earlier. For the canals I divided each month's transits by its number of days.

**Limits:** retail sales include restaurants and are deflated with all consumer prices, so they approximate the volume of goods bought and do not measure it exactly. Industrial production covers the United States only, while many of the goods came from Asia. Goods in the consumer price index include food and petrol, and the peak of March 2022 carries the oil price. The New York Fed estimates the whole index again with each release, so its monthly values can shift by a few hundredths. Over 2019 to 2024 goods inflation moved most closely with the pressure index of four months earlier (a correlation of 0.79 on 72 monthly values), which shows that the two moved together and no more than that. The explanations I give for why the pressure ended and why 2024 differed are a reading and are not tested here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gianluca Benigno, Julian di Giovanni, Jan J. J. Groen and Adam I. Noble, "[The GSCPI: A New Barometer of Global Supply Chain Pressures](https://www.newyorkfed.org/research/staff_reports/sr1017){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 1017, May 2022), and their shorter "[A New Barometer of Global Supply Chain Pressures](https://libertystreeteconomics.newyorkfed.org/2022/01/a-new-barometer-of-global-supply-chain-pressures/){:target="_blank"}" (Liberty Street Economics, 4 January 2022). Adam Hale Shapiro, "[How Much Do Supply and Demand Drive Inflation?](https://www.frbsf.org/research-and-insights/publications/economic-letter/2022/06/how-much-do-supply-and-demand-drive-inflation/){:target="_blank"}" (FRBSF Economic Letter 2022-15, 21 June 2022).

{% include ft-charts-script.html %}
