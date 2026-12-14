---
title: "The 2008 Food Price Crisis: Why Rice Nearly Tripled"
seo_title: "2008 Food Price Crisis: Causes and Why Rice Nearly Tripled"
date: 2027-08-03 15:00:00 +0200
last_modified_at: 2027-08-03
permalink: /articles/food-price-crisis-2008
excerpt: "Thai rice went from $329 a tonne in October 2007 to $907 in April 2008, 2.8 times as much, in a season with a record harvest. Wheat and maize had doubled before it, and fertilizer rose more than any grain."
description: "The causes of the 2008 food price crisis: rice went from $329 to $907 a tonne in six months after exporters banned sales, while wheat and maize doubled."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "There was no shortage of rice in 2008. Wheat and maize had become expensive, large rice exporters stopped selling one after the other, and importers bought what was left at any price."
key_points:
  - "Thai rice, the benchmark of the export market, went from $329 a tonne in October 2007 to $907 in April 2008, 2.8 times as much, and three quarters of that rise came in the last two months."
  - "Wheat had already doubled, to $440 a tonne in March 2008 from $196 in May 2007, and the fertilizer DAP rose to 4.3 times its price of January 2007."
  - "In dollars of December 2012 the rice price of April 2008 was $969, a third of the $2,887 of April 1974, and by December 2008 rice was back at $532."
cover:
  image: /assets/images/articles/food-price-crisis-2008/cover.jpg
  alt: "A field of ripening yellow-green rice in northern Thailand with a bamboo walkway and a thatched hut, and forested hills behind it."
  credit: "Rice paddy with bamboo bridge in Pai, Thailand, 2019, Eerin25, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Rice_paddy_in_Thailand.jpg"
  position: "50% 60%"
  creator: "Eerin25"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In October 2007 a tonne of Thai white rice, the benchmark of the export market, cost $329 on average. Six months later, in April 2008, it cost $907, which is 2.8 times as much and more than rice had ever cost in dollars.

What caused the food price crisis of 2007 and 2008? Wheat and maize had been rising for more than a year, on poor harvests, the demand for biofuels and the cost of oil and fertilizer. Rice only followed when the governments of large exporting countries stopped their sales abroad, in a season in which the world harvested more rice than ever before. It shows that the price of a staple food can depend more on what a few exporters decide than on the size of the crop. I follow the grains, their inputs and the consumer prices behind them from 2005 to 2012, with the World Bank's monthly commodity prices and the inflation rates of the Global Macro Database.

## Rice Almost Tripled in Six Months

The three grains that feed most of the world did not rise together. Wheat and maize moved first and rice came last, and then went furthest. The monthly prices of Thai rice, US wheat and US maize, in US dollars per tonne, and in the second tab the same prices up to December 2025:

{% capture code_grains %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

grains = economics.get_commodity_prices(commodity=["Rice Thai 5%", "Wheat US HRW", "Maize"])
grains.index = grains.index.astype(str)
grains = grains.loc["2005-01":"2025-12"]

# the first tab: the years around the crisis
crisis = grains.loc[:"2010-12"]

# how many times each price rose from its starting month to its peak
rice = grains.loc["2008-04", "Rice Thai 5%"] / grains.loc["2007-10", "Rice Thai 5%"]
wheat = grains.loc["2008-03", "Wheat US HRW"] / grains.loc["2007-05", "Wheat US HRW"]
maize = grains.loc["2008-06", "Maize"] / grains.loc["2007-07", "Maize"]
```
{% endcapture %}
{% include ft-chart.html id="fp-grains" src="/assets/data/article-charts.json" label="Rice, wheat and maize prices, 2005 to 2010 and 2005 to 2025" code=code_grains mcp="What were the monthly prices of Thai 5 percent rice, US hard red winter wheat and maize in the World Bank commodity price data from January 2005 to December 2025, how many times did rice rise between October 2007 and April 2008, and what did rice cost in December 2025?" %}

Wheat went from $196 a tonne in May 2007 to $440 in March 2008, and maize from $147 in July 2007 to $287 in June 2008. Both roughly doubled. Rice hardly moved for a long time. From January 2005 to October 2007 it stayed between $277 and $329.

**Thai rice went from $329 a tonne in October 2007 to $907 in April 2008, 2.8 times as much.** Three quarters of that rise came in the last two months, from $465 in February. The old record, $604 in April 1974, had stood for 34 years and was passed in a single month.

Up to December 2025 rice never again cost as much as in April 2008. Its highest price after 2008 was $660 a tonne in January 2024, and in December 2025 it was $424, less than half of the $907 of April 2008.

## Fertilizer and Oil Rose More Than Wheat and Maize

Wheat and maize had reasons to rise that had little to do with rice. Drought [cut Australia's wheat harvest by 57%](https://www.abs.gov.au/ausstats/abs@.nsf/mediareleasesbyCatalogue/955B20C5CA2041D9CA2576FF0018693C){:target="_blank"} in the season of 2006 to 2007, to 10.8 million tonnes. In the United States ethanol took [about 24% of the maize used](https://www.ers.usda.gov/publications/pub-details?pubid=40464){:target="_blank"} in the season of 2007 to 2008, up from 10% five years earlier. Next to that, growing any crop became more expensive. The prices of the three main fertilizers and, in the second tab, of crude oil:

{% capture code_inputs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2012-12-31")

inputs = economics.get_commodity_prices(commodity=["DAP", "Urea", "Potassium chloride", "Crude oil average"])
inputs.index = inputs.index.astype(str)
inputs = inputs.loc["2005-01":"2010-12"]

# how many times each price rose from January 2007 to its peak
dap = inputs.loc["2008-07", "DAP"] / inputs.loc["2007-01", "DAP"]
urea = inputs.loc["2008-08", "Urea"] / inputs.loc["2007-01", "Urea"]
oil = inputs.loc["2008-07", "Crude oil average"] / inputs.loc["2007-01", "Crude oil average"]
```
{% endcapture %}
{% include ft-chart.html id="fp-inputs" src="/assets/data/article-charts.json" label="Fertilizer and crude oil prices, 2005 to 2010" code=code_inputs mcp="What were the monthly prices of DAP, urea, potassium chloride and the average crude oil price in the World Bank commodity price data from January 2005 to December 2010, and how many times did each rise between January 2007 and its peak in 2008?" %}

**The phosphate fertilizer DAP cost $1,076 a tonne in July 2008, 4.3 times its price of $249 in January 2007.**

Urea, the nitrogen fertilizer made from natural gas, went to 2.8 times its price over the same period, and crude oil from $53.50 a barrel to $132.80. None of the three grains rose as much as DAP.

Oil affects the price of food in two ways. It raises the cost of diesel, transport and fertilizer, and it makes it more attractive to turn maize into fuel. How much of the rise in food prices each of them explains is disputed. Donald Mitchell of the World Bank [gave energy, fertilizer and the weak dollar 25% to 30% of it](https://documents1.worldbank.org/curated/en/229961468140943023/pdf/WP4682.pdf){:target="_blank"} and put most of the rest down to biofuels and what followed from them, while Derek Headey and Shenggen Fan gave more weight to oil and the dollar. The prices in this chart show that the inputs rose together with the grains, but they can't settle that argument. The inputs also fell together: urea was at $240 in December 2008 and oil at $41.30, and its next long fall is the subject of [the 2014 oil price crash](/articles/oil-price-crash-2014).

## Rice Rose When the Exporters Stopped Selling

Rice had none of these problems. The harvest of 2007 was [a record, 1.5% above that of 2006](https://www.fao.org/4/ai466e/ai466e05.htm){:target="_blank"}, and stocks were not falling. However, rice has a thin export market, because only 6% to 7% of the world's rice crosses a border and a handful of countries sell most of it. The three grains set against their own average price of 2006, which makes the order of events visible:

{% capture code_sequence %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2012-12-31")

grains = economics.get_commodity_prices(commodity=["Rice Thai 5%", "Wheat US HRW", "Maize"])
grains.index = grains.index.astype(str)

# each price against its own average of 2006
indexed = grains / grains.loc["2006-01":"2006-12"].mean() * 100
indexed = indexed.loc["2007-01":"2008-12"]
```
{% endcapture %}
{% include ft-chart.html id="fp-sequence" src="/assets/data/article-charts.json" label="Rice, wheat and maize prices against their average of 2006, 2007 to 2008" code=code_sequence mcp="Using the World Bank commodity price data, what were the monthly prices of Thai 5 percent rice, US hard red winter wheat and maize from January 2007 to December 2008 when the average price of each in 2006 is set to 100?" %}

**In October 2007 wheat stood at 174 and rice at 108, with 2006 at 100; in April 2008 rice stood at 297 and wheat at 189.**

The export bans fall in the months in between, and Tom Slayton has [set them out day by day](https://www.cgdev.org/sites/default/files/1421260_file_Slayton_Rice_Crisis_Forensics_FINAL.pdf){:target="_blank"}. India, which sold about a sixth of the rice traded in 2007, banned the export of ordinary rice on 9 October 2007 to keep its own prices down, replaced the ban with a minimum price three weeks later and banned exports again on 1 April 2008. Vietnam stopped new export sales in February 2008 and Egypt banned its exports on 27 March. Each ban left less rice for the importers. The Philippines, the largest buyer in the world, kept tendering and on 17 April paid more than $1,000 a tonne.

Each government protected its own consumers, and together they drove up the price for everyone else. Will Martin and Kym Anderson [estimate](https://documents1.worldbank.org/curated/en/583201468337175309/pdf/WPS5645.pdf){:target="_blank"} that governments shielding their home markets explain 45% of the rise in the world rice price between 2006 and 2008, and 30% of the rise in wheat.

The spike also ended with an announcement. On 2 June 2008 Japan's prime minister said that Japan would release more than 300,000 tonnes of its imported rice to the world market. According to Slayton that rice was never shipped, but Thai rice averaged $757 in June and $532 in December.

## In Real Terms Rice Stayed Far Below Its 1974 Peak

A record in dollars is easy to set after 34 years of inflation. The real price corrects for that: each month's price is restated in the dollars of one fixed month with US consumer prices. Rice in dollars of the day and in dollars of December 2012, with wheat in the second tab:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2012-12-31")

nominal = economics.get_commodity_prices(commodity=["Rice Thai 5%", "Wheat US HRW"])
nominal.index = nominal.index.astype(str)

# in dollars of December 2012, the last month of the period
real = economics.get_commodity_prices(commodity=["Rice Thai 5%", "Wheat US HRW"], deflate_with="United States", rounding=2)
real.index = real.index.astype(str)
real = real.loc["1962-01":"2012-12"]

# the peak of 2008 as a share of the peak of 1974, and the last month before 2008 with a higher real price
rice_share = real.loc["2008-04", "Rice Thai 5%"] / real.loc["1974-04", "Rice Thai 5%"]
wheat_share = real.loc["2008-03", "Wheat US HRW"] / real.loc["1974-02", "Wheat US HRW"]
rice = real.loc[:"2008-03", "Rice Thai 5%"]
last_month_above = rice[rice > real.loc["2008-04", "Rice Thai 5%"]].index[-1]

# the average real rice price from 2000 to 2006
average_2000_2006 = real.loc["2000-01":"2006-12", "Rice Thai 5%"].mean()
```
{% endcapture %}
{% include ft-chart.html id="fp-real" src="/assets/data/article-charts.json" label="Rice and wheat prices in dollars of the day and in dollars of December 2012, 1962 to 2012" code=code_real mcp="Using the World Bank commodity price data with an end date of 31 December 2012, what was the price of Thai 5 percent rice deflated with United States consumer prices in April 1974 and in April 2008, and in which month before 2008 was the real price last higher than in April 2008?" %}

**In dollars of December 2012 the rice price of April 2008 was $969 a tonne, a third of the $2,887 of April 1974.** It was the highest real price in 26 years, since November 1981.

The same holds for wheat, which cost $473 in March 2008 against $1,073 in February 1974.

For the people buying it, 2008 was a large shock all the same. They compare the price of food with what they paid the year before, and rice had been cheap for a long time. Between 2000 and 2006 it averaged $280 in the same dollars, so the price of April 2008 was about three and a half times what buyers were used to.

## Inflation Doubled in Egypt and the Philippines

World prices in dollars only matter to a household once they arrive in the shop. They arrived fastest in countries that import their staple food and where food takes a large part of the budget. Consumer price inflation in Egypt, [the world's largest wheat importer](https://www.meed.com/food-subsidies-soar-as-wheat-hits-high/){:target="_blank"} at the time, the Philippines and, for comparison, the United States:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2012-12-31")

inflation = economics.get_inflation_rate(countries=["Egypt", "Philippines", "United States"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["2003":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="fp-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Egypt, the Philippines and the United States, 2003 to 2012" code=code_inflation mcp="What was the yearly consumer price inflation rate of Egypt, the Philippines and the United States from 2003 to 2012 in the Global Macro Database, and how much did each rise between 2007 and 2008?" %}

**Inflation in Egypt rose to 18.3% in 2008 from 9.5% in 2007, and in the Philippines to 8.2% from 3.0%.**

In the United States it went to 3.8% from 2.9%. The difference is mostly a matter of what people spend their money on. A household that spends half its income on food feels a doubling of grain prices in a way that a household spending a tenth of it does not.

These are rates for everything a household buys, with fuel in them as well as food, so they overstate what the grains alone did. They also say nothing about who within a country paid. The United Nations [counted protests and riots over food prices](https://www.un.org/esa/socdev/rwss/docs/2011/chapter4.pdf){:target="_blank"} in countries as different as Egypt, Haiti, Indonesia and Senegal. A year later the rates were back down, to 11.9% in Egypt and 4.2% in the Philippines.

## Then and Now: In 2010 Wheat Doubled and Rice Rose by a Fifth

Two years later the grain market had its next shock. In the summer of 2010 Russia had its worst drought in 50 years, and on 5 August the government [announced a ban on grain exports](https://www.themoscowtimes.com/2010/08/05/grain-export-ban-ordered-by-putin-a455){:target="_blank"} from 15 August, which lasted until 1 July 2011. The three grains from 2010 to 2012 and, in the second tab, their path set against rice after October 2007, with the starting month at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2012-12-31")

grains = economics.get_commodity_prices(commodity=["Rice Thai 5%", "Wheat US HRW", "Maize"])
grains.index = grains.index.astype(str)
later = grains.loc["2010-01":"2012-12"]


def path(column, start, months=24):
    after = grains.loc[start:, column].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)


# the price in the 24 months after each starting month, with that month at 100
paths = pd.DataFrame({
    "Rice from October 2007": path("Rice Thai 5%", "2007-10"),
    "Wheat from June 2010": path("Wheat US HRW", "2010-06"),
    "Rice from June 2010": path("Rice Thai 5%", "2010-06"),
})
```
{% endcapture %}
{% include ft-chart.html id="fp-then-now" src="/assets/data/article-charts.json" label="Rice, wheat and maize prices from 2010 to 2012, and their path after October 2007 and June 2010" code=code_then_now mcp="Using the World Bank commodity price data, how did the monthly prices of US hard red winter wheat, maize and Thai 5 percent rice move from June 2010 to February 2011, and how does the path of rice in the 24 months after June 2010 compare with the 24 months after October 2007 when both starting months are set to 100?" %}

Wheat went from $158 a tonne in June 2010 to $348 in February 2011, and maize from $153 to $319 in April 2011. Both more than doubled, as they had in 2008.

**Eight months after June 2010 wheat was at 221% of its starting price and rice at 119%, while rice had been at 276% six months after October 2007.** This time no new round of rice bans followed. The Food and Agriculture Organization [wrote in June 2011](https://www.fao.org/4/al978e/al978e00.pdf){:target="_blank"} that large supplies in the main exporting countries had shielded rice from the rise in wheat and maize. Importers had no reason to buy ahead.

Taken together, the two episodes say that the harvest is a poor guide to the price of a grain that is traded thinly. In 2008 there was plenty of rice and the price almost tripled, and in 2010 wheat was short and rice hardly moved. For a shock of this kind I would watch the export policy of the few largest sellers before the crop reports, then the share of the crop that is traded at all, the price in real terms instead of in dollars of the day, and inflation in the countries that import their staple food.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2012, and to December 2025 for the second tab of the first chart; yearly inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2003 to 2012; and the monthly US consumer price index of the Bank for International Settlements, 1962 to 2012.

**How the series is built:** every price is the average of a month in US dollars per tonne, and for crude oil per barrel. Rice is Thai white rice with 5% broken grains, wheat is US hard red winter wheat and maize is US No. 2 yellow. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude. Inflation is the change in the yearly average of consumer prices.

**What I did to it:** I restated the rice and wheat prices in dollars of December 2012 with the US consumer price index, starting in 1962 because the index has gaps before that. For the chart against 2006, each price is divided by its own average of that year. For the comparison of 2007 and 2010, each line is the monthly price divided by the price of the starting month.

**Limits:** these are export prices in dollars. What a household paid depended on the exchange rate, on tariffs and subsidies and on the local harvest, and in many countries the price in the shop moved far less than the world price. Monthly averages hide the daily extremes, and one grade of Thai rice stands in for a market with many grades and origins. The data shows the timing and the size of the moves. The part played by biofuels, by export bans and by stocks comes from the sources named in the text and not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Tom Slayton, "[Rice Crisis Forensics: How Asian Governments Carelessly Set the World Rice Market on Fire](https://www.cgdev.org/sites/default/files/1421260_file_Slayton_Rice_Crisis_Forensics_FINAL.pdf){:target="_blank"}" (Center for Global Development Working Paper 163, 2009), with a dated chronology of every ban and tender. Will Martin and Kym Anderson, "[Export Restrictions and Price Insulation During Commodity Price Booms](https://econpapers.repec.org/article/oupajagec/v_3a94_3ay_3a2012_3ai_3a2_3ap_3a422-427.htm){:target="_blank"}" (American Journal of Agricultural Economics, 2012), the source of the 45% and 30% estimates. Derek Headey and Shenggen Fan, "[Anatomy of a Crisis: The Causes and Consequences of Surging Food Prices](https://econpapers.repec.org/article/blaagecon/v_3a39_3ay_3a2008_3ai_3as1_3ap_3a375-391.htm){:target="_blank"}" (Agricultural Economics, 2008), which weighs the explanations against each other.

{% include ft-charts-script.html %}
