---
title: "The 2008 Food Price Crisis: Why Rice Nearly Tripled"
seo_title: "2008 Food Price Crisis: Causes and Why Rice Nearly Tripled"
date: 2028-04-04 15:00:00 +0200
last_modified_at: 2027-08-03
permalink: /articles/food-price-crisis-2008
excerpt: "In 2008 the world grew more rice than ever, and still its price nearly tripled within half a year."
description: "The causes of the 2008 food price crisis: rice went from $329 to $907 a tonne in six months after exporters banned sales, while wheat and maize doubled."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 2008 the price of food became a political crisis in many countries. The grain that rose most was the one the world was not short of."
cover:
  image: /assets/images/articles/food-price-crisis-2008/cover.jpg
  alt: "A field of ripening yellow-green rice in northern Thailand with a bamboo walkway and a thatched hut, and forested hills behind it."
  credit: "Rice paddy with bamboo bridge in Pai, Thailand, 2019, Eerin25, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Rice_paddy_in_Thailand.jpg"
  position: "50% 60%"
  creator: "Eerin25"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the autumn of 2007 there was more rice in the world than ever before. The harvest of that year was a record, and the price of Thai white rice, the benchmark for rice sold from one country to another, had hardly moved in three years. Wheat and maize were a different matter. They had been getting dearer for more than a year, and countries that buy their grain abroad were paying far more for bread and animal feed than they were used to.

Half a year later rice cost more than it had ever cost in dollars, and in a number of countries the price of food had turned into a political problem. How could the one grain that was plentiful become the hardest to buy? The answer lies with a few governments and with the way rice is traded.

## Rice Was the Last Grain to Move

For years rice had been the quiet one of the three grains that feed most of the world. While wheat and maize became much dearer, a tonne of Thai rice stayed within a narrow band, and few people outside the trade paid it any attention. That changed in the last months of the year:

{% capture code_grains %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

grains = economics.get_commodity_prices(commodity=["Rice Thai 5%", "Wheat US HRW", "Maize"])
grains.index = grains.index.astype(str)
grains = grains.loc["2005-01":"2025-12"]

# the years around the crisis
crisis = grains.loc[:"2010-12"]

# how many times each price rose from its starting month to its peak
rice = grains.loc["2008-04", "Rice Thai 5%"] / grains.loc["2007-10", "Rice Thai 5%"]
wheat = grains.loc["2008-03", "Wheat US HRW"] / grains.loc["2007-05", "Wheat US HRW"]
maize = grains.loc["2008-06", "Maize"] / grains.loc["2007-07", "Maize"]
```
{% endcapture %}
{% include ft-chart.html id="fp-grains" src="/assets/data/article-charts.json" label="Rice, wheat and maize prices, 2005 to 2025" code=code_grains mcp="What were the monthly prices of Thai 5 percent rice, US hard red winter wheat and maize in the World Bank commodity price data from January 2005 to December 2025, how many times did rice rise between October 2007 and April 2008, and what did rice cost in December 2025?" %}

**Within six months rice nearly tripled, and most of the rise came in the spring of 2008.**

The old record in dollars dated from 1974, the world food crisis that followed poor harvests and the first oil shock, and it had stood for 34 years. Rice went past it in a single month.

The price never got back to that height. It came down within the year and rose again in later years without getting close. In December 2025 a tonne of Thai rice cost $424, less than half of what it cost in April 2008.

## Drought, Fuel and Fertilizer Lifted Wheat and Maize

Wheat and maize had their own reasons to rise, and they had little to do with rice. A long drought in Australia, one of the large wheat exporters, cut its harvest by more than half in the season of 2006 to 2007.[^drought] In the United States a growing share of the maize crop went into ethanol, about a quarter by the season of 2007 to 2008, which left less of it for food and feed.[^ethanol] Next to that, growing any crop became more expensive:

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

**The phosphate fertilizer DAP rose more than any of the grains, to more than four times its price at the start of 2007.**

Oil reaches the price of food in two ways. It raises the cost of diesel, transport and fertilizer, and the dearer oil is, the more it pays to turn maize into fuel. How much each of these mattered is still argued over. Donald Mitchell of the World Bank estimated that energy, fertilizer and the weak dollar caused 25% to 30% of the rise in food prices, and that most of the rest came from biofuels and what followed from them.[^mitchell] Derek Headey and Shenggen Fan gave more weight to oil and the dollar. Oil, fertilizer and grain prices all went up and then came down, which fits both views and can't settle the argument. When the financial crisis broke in the autumn of 2008, oil, DAP and urea fell in the same months, and the next long fall of oil is the subject of [the 2014 oil price crash](/articles/oil-price-crash-2014).

## Rice Rose When the Exporters Stopped Selling

Rice had no such shortage. The harvest of 2007 was a record and stocks were not falling.[^harvest] What sets rice apart is how little of it is traded. Most countries eat the rice they grow, only a small share of the world's crop crosses a border, and a handful of countries sell most of that. Against its own price of 2006, rice only began to climb once wheat had already run far ahead:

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

**Around the time rice began to climb, one exporter after another stopped selling.**

India, one of the largest sellers, banned exports of ordinary rice in October 2007 to keep the price down at home. It replaced the ban with a minimum export price a few weeks later and banned exports again in the spring. Vietnam stopped new sales and Egypt banned its exports as well. Tom Slayton has set out the whole sequence day by day.[^slayton] Each government acted for its own consumers, and every ban left the importers fewer sellers to buy from. The Philippines, the largest buyer in the world, kept holding tenders and in April paid more than $1,000 a tonne.

Will Martin and Kym Anderson estimate that governments shielding their home markets in this way explain almost half of the rise in the world rice price between 2006 and 2008. The spike ended with an announcement as well. In June 2008 Japan said it would release part of its stock of imported rice to the world market. According to Slayton that rice was never shipped, but the announcement seems to have been enough to calm the buyers, and by December the price had fallen back a long way.

## A Record in Dollars, Far From One in Real Terms

A record in dollars is easy to set after three decades of inflation. Restated in the dollars of one fixed month, the rice price of 2008 looks rather different:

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

**Corrected for inflation, rice in 2008 cost a third of what it had cost in 1974.**

It was still the highest real price in more than a quarter of a century, and wheat tells the same story. For the people who had to buy it, the comparison with 1974 meant little. People compare the price of rice with what they paid a year or two before, and rice had been cheap for a long time. Against its average of the early 2000s, the price of April 2008 was about three and a half times what buyers were used to.

## Families That Import Their Food Paid the Most

A world price in dollars only matters to a household once it reaches the shop, and it got there fastest in countries that import their staple food and where food takes a large part of the budget. Egypt was the largest buyer of wheat in the world at the time, and the Philippines of rice. Consumer prices in these two countries behaved very differently from those in the United States:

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

**In Egypt inflation nearly doubled in 2008, to about 18%.**

In the Philippines it rose from a much lower level and nearly tripled, while in the United States it went up by about one point. The gap is mostly a matter of what people spend their money on. A family that spends half its income on food feels a doubling of grain prices in a way that a family spending a tenth of it hardly does.

These rates cover everything a household buys, fuel included, so they overstate what the grains alone did, and they say nothing about who within a country paid. The United Nations counted protests and riots over food prices in countries as different as Egypt, Haiti, Indonesia and Senegal.[^un] A year later inflation had eased in Egypt and the Philippines, although in Egypt it stayed high.

## Then and Now: Russia Banned Wheat and Rice Stayed Calm

Two years later the grain market had its next shock. In the summer of 2010 Russia had its worst drought in half a century, and in August the government banned grain exports for almost a year.[^russia] It was the same kind of decision that had driven up rice in 2008, this time for wheat:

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

**In the eight months after June 2010 wheat more than doubled again, while rice rose by only about a fifth.**

No round of rice bans followed. The Food and Agriculture Organization wrote that large supplies in the main exporting countries had shielded rice from the rise in wheat and maize,[^fao] and importers had no reason to buy ahead.

For a grain that is traded thinly, the harvest says less about the price than what the few countries that sell it decide to do. For a shock of this kind I would look at the export policy of the largest sellers first and only then at the crop reports. Next to that I would watch how much of the crop is traded at all, the price in real terms and inflation in the countries that import their staple food. Two episodes are a small sample, so I would not call it a rule.

[^drought]: [Australian Bureau of Statistics, the 2006-07 wheat harvest](https://www.abs.gov.au/ausstats/abs@.nsf/mediareleasesbyCatalogue/955B20C5CA2041D9CA2576FF0018693C){:target="_blank"}
[^ethanol]: [USDA Economic Research Service, ethanol and maize use](https://www.ers.usda.gov/publications/pub-details?pubid=40464){:target="_blank"}
[^mitchell]: [Donald Mitchell, A Note on Rising Food Prices, World Bank, 2008](https://documents1.worldbank.org/curated/en/229961468140943023/pdf/WP4682.pdf){:target="_blank"}
[^harvest]: [FAO, Food Outlook, the rice harvest of 2007](https://www.fao.org/4/ai466e/ai466e05.htm){:target="_blank"}
[^slayton]: [Tom Slayton, Rice Crisis Forensics, Center for Global Development, 2009](https://www.cgdev.org/sites/default/files/1421260_file_Slayton_Rice_Crisis_Forensics_FINAL.pdf){:target="_blank"}
[^un]: [United Nations, Report on the World Social Situation 2011, chapter 4](https://www.un.org/esa/socdev/rwss/docs/2011/chapter4.pdf){:target="_blank"}
[^russia]: [The Moscow Times on the grain export ban, 5 August 2010](https://www.themoscowtimes.com/2010/08/05/grain-export-ban-ordered-by-putin-a455){:target="_blank"}
[^fao]: [FAO, Food Outlook, June 2011](https://www.fao.org/4/al978e/al978e00.pdf){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2012, and to December 2025 for the first chart; yearly inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2003 to 2012; and the monthly US consumer price index of the Bank for International Settlements, 1962 to 2012.

**How the series is built:** every price is the average of a month in US dollars per tonne, and for crude oil per barrel. Rice is Thai white rice with 5% broken grains, wheat is US hard red winter wheat and maize is US No. 2 yellow. The oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude. Inflation is the change in the yearly average of consumer prices.

**What I did to it:** I restated the rice and wheat prices in dollars of December 2012 with the US consumer price index, starting in 1962 because the index has gaps before that. For the chart against 2006, each price is divided by its own average of that year. For the comparison of 2007 and 2010, each line is the monthly price divided by the price of the starting month.

**Limits:** these are export prices in dollars. What a household paid depended on the exchange rate, on tariffs and subsidies and on the local harvest, and in many countries the price in the shop moved far less than the world price. Monthly averages hide the daily extremes, and one grade of Thai rice stands in for a market with many grades and origins. The data shows the timing and the size of the moves. The part played by biofuels, by export bans and by stocks comes from the sources named in the text and not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Tom Slayton, "[Rice Crisis Forensics: How Asian Governments Carelessly Set the World Rice Market on Fire](https://www.cgdev.org/sites/default/files/1421260_file_Slayton_Rice_Crisis_Forensics_FINAL.pdf){:target="_blank"}" (Center for Global Development Working Paper 163, 2009), with a dated chronology of every ban and tender. Will Martin and Kym Anderson, "[Export Restrictions and Price Insulation During Commodity Price Booms](https://econpapers.repec.org/article/oupajagec/v_3a94_3ay_3a2012_3ai_3a2_3ap_3a422-427.htm){:target="_blank"}" (American Journal of Agricultural Economics, 2012), the source of the estimates that governments shielding their home markets explain 45% of the rise in the world rice price between 2006 and 2008 and 30% of the rise for wheat. Derek Headey and Shenggen Fan, "[Anatomy of a Crisis: The Causes and Consequences of Surging Food Prices](https://econpapers.repec.org/article/blaagecon/v_3a39_3ay_3a2008_3ai_3as1_3ap_3a375-391.htm){:target="_blank"}" (Agricultural Economics, 2008), which weighs the explanations against each other.

{% include ft-charts-script.html %}
