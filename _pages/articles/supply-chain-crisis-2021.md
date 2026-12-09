---
title: "What Caused the 2021 Supply Chain Crisis"
seo_title: "The 2021 Supply Chain Crisis Explained: Causes and Inflation"
date: 2027-05-30 09:00:00 +0200
last_modified_at: 2027-05-30
permalink: /articles/supply-chain-crisis-2021
excerpt: "In December 2021 the Global Supply Chain Pressure Index reached 4.43 standard deviations above its average, where the record before 2020 was 1.55. American households were buying 12% more than before the pandemic, and goods prices rose 12.1% in a year."
description: "The 2021 supply chain crisis explained: the pressure index hit a record 4.43 in December 2021, US retail sales ran 12% above 2020 and goods inflation reached 14.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Ships waited outside ports and factories waited for parts through all of 2021. The data points to households that bought far more goods than the world was set up to deliver, more than to factories that stood still."
key_points:
  - "The Global Supply Chain Pressure Index peaked at 4.43 standard deviations above its average in December 2021. Its highest value before 2020 was 1.55, in April 2011."
  - "Real retail sales in the United States were 14.3% higher in March 2021 than in February 2020, and industrial production was 2.9% lower. Goods inflation reached 12.1% in December 2021, against 4.0% for services."
  - "The index was back below zero in February 2023 and goods prices were falling by June 2023, while services inflation was 5.7% in that month."
cover:
  image: /assets/images/articles/supply-chain-crisis-2021/cover.jpg
  alt: "A satellite image of the ports of Los Angeles and Long Beach with dozens of cargo ships at anchor as small light dashes on the dark water of San Pedro Bay."
  credit: "Ships waiting to enter the ports of Los Angeles and Long Beach, 10 October 2021, European Union, Copernicus Sentinel-2 imagery (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Ships_queuing_to_enter_terminals_in_Los_Angeles_and_Long_Beach_(Copernicus).jpg"
  position: "50% 35%"
  creator: "European Union, Copernicus Sentinel-2 imagery"
  license: "https://commons.wikimedia.org/wiki/Template:Attribution-Copernicus"
---

In December 2021 the Global Supply Chain Pressure Index of the Federal Reserve Bank of New York stood at 4.43 standard deviations above its average. Before 2020 it had never been higher than 1.55, in the month after the Japanese earthquake of March 2011.

What caused the supply chain crisis of 2021? Closed factories and ports had a part in it, but the larger part was demand. In March 2021 American households bought 14.3% more in shops, after inflation, than in February 2020, and they kept buying about 12% more for the two years that followed. Factories, ships and ports were built for the old amount. That matters for how such an episode is read: a shortage that comes from demand shows up in prices, and it ends when spending stops growing or capacity catches up. I follow it with the New York Fed's index from 1998 to 2024, retail sales, industrial production and consumer prices in the United States, and the World Bank's metal prices.

## The Pressure Index Reached 4.43 in December 2021

The index combines 27 series on what it costs to move goods by sea and air and on the delivery times, backlogs and stocks that manufacturers report in seven economies. It is expressed in standard deviations from its average, so 0 is an ordinary month and 1 a strained one. The index since 1998, with the years around the pandemic in the second tab:

{% capture code_pressure %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2024-12-31")

pressure = economics.get_supply_chain_pressure_index()
pressure.index = pressure.index.astype(str)
pressure = pressure["World"]

# the highest month before 2020, the highest of all and the lowest
before_2020 = pressure.loc[:"2019-12"].idxmax(), pressure.loc[:"2019-12"].max()
peak = pressure.idxmax(), pressure.max()
low = pressure.idxmin(), pressure.min()

# the months above 2, and the first month below zero after the peak
above_two = pressure[pressure > 2].index
below_zero = pressure.loc["2022-01":][pressure.loc["2022-01":] < 0].index[0]
```
{% endcapture %}
{% include ft-chart.html id="sc-pressure" src="/assets/data/article-charts.json" label="Global Supply Chain Pressure Index, 1998 to 2024 and 2019 to 2023" code=code_pressure mcp="What was the New York Fed Global Supply Chain Pressure Index in each month from January 1998 to December 2024, what was its highest value before 2020 and in which month, when did it peak, and in which month after the peak did it first fall below zero?" %}

**The index peaked at 4.43 in December 2021, nearly three times its highest value before 2020.** That earlier high, 1.55 in April 2011, followed an earthquake and tsunami that stopped car and electronics plants in Japan, and it was gone within two months.

The pandemic years have two peaks, and they are not the same event. The first came in April 2020, at 3.38, when lockdowns closed factories in China and then in Europe and North America. By October 2020 the index was back at 0.08, an ordinary month. The second rise started from there and lasted much longer: the index stayed above 2 in every month from March 2021 to June 2022. In the autumn of that first year the queues became visible from orbit. A European Union satellite image of 10 October 2021 shows [more than 70 ships](https://eu-space.europa.eu/components/earth-observation-copernicus/image-of-the-day/ships-queuing-enter-terminals-los-angeles-and-long-beach){:target="_blank"} waiting outside the ports of Los Angeles and Long Beach, where one or two used to wait.

The first peak fits the story of shut factories. The second came when most factories had reopened, so something else has to explain it.

## Americans Bought 14% More While Factories Made Less

The second rise came with a jump in spending on things. Households could not spend on travel, restaurants and events, their incomes were supported by the government, and the money went to furniture, electronics, cars and home improvement. Retail sales adjusted for consumer prices measure that demand, and industrial production measures what American factories, mines and utilities made. Both against their level of February 2020:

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

**In March 2021 real retail sales were 14.3% above February 2020, and industrial production was 2.9% below it.** In the five years before the pandemic real sales had grown 1.8% a year, and the largest rise over any 13 months in the data, which starts in 1992, had been 8.3%.

Sales did not fall back. They averaged 12.5% above February 2020 from March to December 2021 and the same in 2022. Industrial production averaged 1.6% below over those ten months of 2021 and was not back at its old level until March 2022. So for a year the country bought about an eighth more goods than before while making slightly fewer, and the difference had to come by ship, much of it from China, whose exports had [risen from 22% to 36% of GDP after it joined the WTO in 2001](/articles/china-wto-accession).

That is where the queues came from. A container port, a shipping line or a chip factory is planned for a few percent of growth a year and can't add an eighth to its capacity in months. Closures made it worse in places, such as the weeks in which Chinese ports worked at reduced capacity after local outbreaks in 2021. But a system with 12% more to carry would have been short of ships and berths without them.

## The Metals in Those Goods Cost Up to Twice as Much

The same demand reached the materials that the goods are made of. Tin is the solder on every circuit board, aluminium goes into cars and packaging, and copper into wiring and motors. Their monthly prices against the average of 2019:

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

In April 2020, the month of the lockdowns, all three were between 16% and 20% below their 2019 average. **By December 2021 tin cost 2.1 times its 2019 average, copper 1.6 times and aluminium 1.5 times.** Tin went on to $43,983 a tonne in February 2022, the highest monthly price in the World Bank's data, which starts in 1960.

Tin rose most, and of the three it is the metal most tied to electronics, which households bought a lot more of in those years. The timing points the same way. In the months of 2020 in which mines, smelters and factories were closed the prices fell, and they rose when the buying came back.

## Goods Prices Rose 12.1% in a Year, Services 4.0%

A shortage of goods should raise the prices of goods and leave services alone at first, and that is what consumer prices show. The Bureau of Labor Statistics splits the consumer price index into goods, which it calls commodities, and services. Inflation of both, as the change on the same month a year earlier, with the history since 1957 in the second tab:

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

**In December 2021, the month the pressure index peaked, goods prices were 12.1% higher than a year before and services prices 4.0%.** In the ten years to 2019 the averages had been 0.9% for goods and 2.3% for services. Goods prices normally rise less than services prices, because factories get more efficient faster than hairdressers and landlords do. Between 1990 and 2019 goods inflation was the higher of the two in about one month in five. From January 2021 to October 2022 it was higher in all 22 months.

Goods inflation peaked at 14.2% in March 2022, three months after the index. That is the highest value in the series, which starts in 1957, and above the 13.7% of March 1980. Some caution is due with that last step, because petrol is part of goods and the oil price rose after Russia invaded Ukraine on 24 February 2022.

How much of the inflation was supply and how much demand can't be read from these two lines. Adam Shapiro of the Federal Reserve Bank of San Francisco sorted the categories of consumer spending by whether their prices and quantities moved together or apart, and found that [supply factors explain about half](https://www.frbsf.org/research-and-insights/publications/economic-letter/2022/06/how-much-do-supply-and-demand-drive-inflation/){:target="_blank"} of the rise in inflation up to the spring of 2022. The pressure index itself is built with the demand part taken out, which is one reason it should not be read as the whole story of those prices.

## The Pressure Was Gone by February 2023, Services Inflation Was Not

The shortage ended within about a year. The index fell from 4.43 in December 2021 to 1.34 a year later and was below zero in February 2023, at -0.24. In May 2023 it reached -1.56, the lowest value in the data. The metals were back near their 2019 prices before that: tin stood 4% above its 2019 average in October 2022.

Goods prices followed. In June 2023 they were 1.2% lower than a year before. Retail sales had not fallen. In December 2022 they were 9.5% above February 2020 in real terms, but they had stopped growing in the spring of 2021. My reading is that this was enough. Once the amount to be carried no longer rose, two years of added ships and longer port hours caught up with it. The data shows the timing and can't prove that explanation.

**Services inflation went the other way and peaked at 7.6% in January 2023, thirteen months after the pressure index.** It was 5.7% in June 2023, when goods prices were falling. Rents and wages had started to rise with the general price level, and those don't come down when a port clears. For anyone who followed inflation in those years this is the limit of the supply chain story: it explains the first year well and the second year poorly.

## Then and Now: In 2024 Two Canals Lost Traffic and Goods Prices Fell

In 2023 and 2024 world shipping was disrupted again, this time on the supply side alone. A drought lowered the lake that feeds the locks of the Panama Canal, and the canal authority cut the number of daily passages from the summer of 2023. From November 2023 attacks on ships in the Red Sea kept much of the traffic away from the Suez Canal. Ships per day through both canals, with the pressure index and goods inflation in the other tabs:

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

**In January 2024 the Panama Canal carried 19.5 ships a day, 40% fewer than a year earlier, and the Suez Canal 48.0, down 32%.** Over the whole of 2024 the Suez Canal averaged 39.6 ships a day against 73.7 in 2023. Two of the main routes of world trade were restricted in the same months, which did not happen in 2021.

The pressure index stayed between -0.97 and 0.20 in every month of 2024, and goods inflation in the United States between -1.3% and 0.6%. Ships sailed around Africa, deliveries took longer, and consumer prices of goods did not react.

The difference with 2021 is on the demand side. Real retail sales in 2024 were 2.1% lower than in 2023, so there were ships free to sail the longer routes. A disruption of supply raised prices in 2021 because it met demand that already exceeded capacity. For the next episode I would watch three of the series used here together. Real retail sales against their own trend say whether demand is running ahead. The pressure index says whether transport and factories are keeping up. And the gap between goods and services inflation, which is negative in ordinary years, says whether the strain has reached consumer prices.


### Data and method

**Source:** the Federal Reserve Bank of New York's [Global Supply Chain Pressure Index](https://www.newyorkfed.org/research/policy/gscpi){:target="_blank"}, January 1998 to December 2024; the US Census Bureau's advance monthly retail and food services sales and the Federal Reserve's G.17 industrial production index, 1992 to 2024; the Bureau of Labor Statistics' consumer price index for all urban consumers, commodities and services, 1957 to 2024; the World Bank's commodity price data (the Pink Sheet), 1960 to 2024; and IMF PortWatch's [daily chokepoint transits](https://portwatch.imf.org/pages/chokepoints){:target="_blank"}, 2023 and 2024.

**How the series is built:** the pressure index is the common component of 27 series on transport costs and on manufacturers' delivery times, backlogs and purchased stocks, after the part of each series that is explained by demand is removed. Retail sales and industrial production are seasonally adjusted, the price indices are not. PortWatch counts a ship on the day it crosses the boundary drawn around a canal, read from the position signals ships broadcast.

**What I did to it:** I divided retail sales by the consumer price index for all items of the same month and set them and industrial production to 100 in February 2020. The metal prices are monthly averages in US dollars per tonne, divided by their average over 2019. Inflation is the change in each price index on the same month a year earlier. For the canals I divided each month's transits by its number of days.

**Limits:** retail sales include restaurants and are deflated with all consumer prices, so they approximate the volume of goods bought and do not measure it exactly. Industrial production covers the United States only, while many of the goods came from Asia. Goods in the consumer price index include food and petrol, and the peak of March 2022 carries the oil price. The New York Fed estimates the whole index again with each release, so its monthly values can shift by a few hundredths. Over 2019 to 2024 goods inflation moved most closely with the pressure index of four months earlier (a correlation of 0.79 on 72 monthly values), which shows that the two moved together and no more than that. The explanations I give for why the pressure ended and why 2024 differed are a reading and are not tested here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gianluca Benigno, Julian di Giovanni, Jan J. J. Groen and Adam I. Noble, "[The GSCPI: A New Barometer of Global Supply Chain Pressures](https://www.newyorkfed.org/research/staff_reports/sr1017){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 1017, May 2022), and their shorter "[A New Barometer of Global Supply Chain Pressures](https://libertystreeteconomics.newyorkfed.org/2022/01/a-new-barometer-of-global-supply-chain-pressures/){:target="_blank"}" (Liberty Street Economics, 4 January 2022). Adam Hale Shapiro, "[How Much Do Supply and Demand Drive Inflation?](https://www.frbsf.org/research-and-insights/publications/economic-letter/2022/06/how-much-do-supply-and-demand-drive-inflation/){:target="_blank"}" (FRBSF Economic Letter 2022-15, 21 June 2022).

{% include ft-charts-script.html %}
