---
title: "The 2022 Fertilizer Price Spike: Gas First, Then the War"
seo_title: "Fertilizer Prices 2022: Why Urea and Potash Hit Records"
date: 2034-10-17 15:00:00 +0200
last_modified_at: 2034-10-17
permalink: /articles/fertilizer-price-spike-2022
excerpt: "Urea cost more than three times as much in November 2021 as at the start of that year, three months before Russia invaded Ukraine. Potash followed with a record of $1,202 a tonne in April 2022."
description: "Fertilizer prices in 2022: European gas tripled urea before the invasion of Ukraine, potash hit $1,202 a tonne, and a tonne of urea cost 3.6 tonnes of maize."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Fertilizer is made from natural gas and dug out of mines in a handful of countries. In 2021 and 2022 both sources failed at once, and farmers everywhere paid for it."
cover:
  image: /assets/images/articles/fertilizer-price-spike-2022/cover.jpg
  alt: "The towers and chimneys of a fertilizer plant in silhouette against an orange evening sky, with the sun setting behind the tallest tower and a mountain ridge in the distance."
  credit: "Fertilizer plant near El Centro, California, May 1972, Charles O'Rear for the EPA's Documerica project, public domain (National Archives via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:FERTILIZER_PLANT_NEAR_EL_CENTRO_-_NARA_-_548851.jpg"
  position: "50% 45%"
  creator: "Charles O'Rear"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 15 September 2021 CF Industries shut its two fertilizer plants in Britain, because the natural gas they run on had become too expensive. Two days later Yara, the Norwegian company that is one of the largest fertilizer makers in Europe, said it would cut about two fifths of its European ammonia production for the same reason.[^yara] The closures in Britain also stopped the carbon dioxide those plants make on the side, which slaughterhouses and food packers depend on, and within a week the government agreed to pay part of the running costs of the plant at Billingham for three weeks.

That autumn was the start of the largest rise in fertilizer prices in decades. How did a fertilizer cost three or four times as much within a year, and what did the war in Ukraine add to it? The answer is that it came in two waves. Expensive gas and export limits made nitrogen fertilizer dear well before the invasion, and the war then hit potash and phosphate, which come from a few countries' mines. Farmers were squeezed hardest in late 2021, before grain prices caught up. This is that story, told with the World Bank's monthly commodity prices from 1960 to 2025, next to the second rise of 2025.

## Gas Made Nitrogen Dear Before the War

Plants need nitrogen more than any other nutrient, and almost all nitrogen fertilizer starts as ammonia, made from the nitrogen in the air and hydrogen that is usually taken from natural gas. Gas is both the fuel and the raw material, so when gas gets dearer, so does every tonne of urea, the most traded nitrogen fertilizer. In 2021 gas in Europe got dearer very quickly, as stocks were low after a cold winter and Russia sent less through its pipelines. Factories that could not pass the cost on stopped:

{% capture code_gas %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2023-12-31")

prices = economics.get_commodity_prices(commodity=["Natural gas Europe", "Urea"])
prices.index = prices.index.astype(str)

# each price against its own average of 2019 and 2020 = 100
rebased = prices / prices.loc["2019-01":"2020-12"].mean() * 100

urea_rise_in_2021 = prices.loc["2021-11", "Urea"] / prices.loc["2021-01", "Urea"]
```
{% endcapture %}
{% include ft-chart.html id="fz-gas" src="/assets/data/article-charts.json" label="Natural gas in Europe and urea by month, 2019 to 2023, average of 2019 and 2020 = 100" code=code_gas mcp="Using the World Bank commodity price data, what were the monthly prices of natural gas in Europe and of urea from January 2019 to December 2023, and how many times their average of 2019 and 2020 did each reach?" %}

**Urea cost more than three times as much in November 2021 as in January, three months before Russia invaded Ukraine.**

The rise in Europe spread to the rest of the world through trade. Plants elsewhere kept running on cheaper gas, but with less coming out of Europe, buyers around the world had to bid for fewer cargoes. Exporters then held back. In October 2021 China, one of the largest sellers of urea and phosphate, started to hold up fertilizer shipments with new inspections,[^china] and from December Russia limited its exports of nitrogen fertilizer with quotas for six months.[^quota]

Gas does not explain the fall, though. Gas in Europe reached its peak in August 2022, at more than 17 times its level of 2019 and 2020, when urea had already fallen back by more than a third from its high in the spring. Higher prices had cut what farmers bought. The World Bank put the easing down in part to weak demand, as farmers cut back on how much fertilizer they put on their fields.[^ease] For what happened to gas itself, see [Europe's 2022 gas price spike](/articles/europe-gas-prices-2022).

## The War Took Potash Off the Market

Potash is different. It is the potassium that plants need next to nitrogen and phosphorus, and it is mined, mostly in Canada, Russia and Belarus. Russia and Belarus together sold about two fifths of the world's potash.[^wb] Belarus was already under Western sanctions after its government crushed the protests that followed the election of 2020, and early in 2022 Lithuania stopped carrying Belarusian potash by rail to its port of Klaipėda, through which most of it went. Then Russia invaded Ukraine on 24 February:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Urea", "DAP", "Potassium chloride"])
prices.index = prices.index.astype(str)

to_2023 = prices.loc["2019-01":"2023-12"]
to_2025 = prices.loc["2019-01":"2025-12"]
highest_month = prices.idxmax()

# after US inflation, in dollars of December 2025
real = economics.get_commodity_prices(commodity=["Urea", "DAP", "Potassium chloride"], deflate_with="United States")
real.index = real.index.astype(str)
real_highest_month = real.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="fz-prices" src="/assets/data/article-charts.json" label="Urea, DAP and potash prices by month, 2019 to 2023 and 2019 to 2025" code=code_prices mcp="Using the World Bank commodity price data, what were the monthly prices of urea, DAP and potassium chloride from January 2019 to December 2025, in which month was each at its highest since 1960, and which months were highest after US inflation?" %}

**Potash reached $1,202 a tonne in April 2022, almost five times its average of 2019 and 2020 and a record even after inflation.**

Phosphate rose with potash in the first weeks of the war, as Russia also makes about an eighth of the world's exports of phosphate fertilizer. Urea had its highest price in dollars in April 2022, at $925 a tonne. After inflation, though, urea was dearer in 1974, after the first oil crisis, and in the food price crisis of 2008, and so was DAP, the most used phosphate fertilizer.

Most of it went as quickly as it came. By the end of 2022 urea and potash cost about half their spring highs, and in 2024 they were much closer to where they had been before the rise. DAP stayed high for longer.

## Farmers Were Squeezed Hardest in Late 2021

A high price for fertilizer matters less to a farmer when the crop sells well too. One simple way to measure it is to ask how many tonnes of maize a farmer must sell to buy one tonne of urea. Before 2021 that was usually a little more than one tonne. In the autumn of 2021 urea had tripled while maize had not moved much:

{% capture code_ratio %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Urea", "Maize", "Wheat US HRW"])
prices.index = prices.index.astype(str)

# tonnes of maize that buy a tonne of urea
urea_in_maize = prices["Urea"] / prices["Maize"]

highest_month = urea_in_maize.idxmax()
average_to_2020 = urea_in_maize.loc[:"2020-12"].mean()

grains = prices[["Wheat US HRW", "Maize"]].loc["2019-01":"2023-12"]
```
{% endcapture %}
{% include ft-chart.html id="fz-ratio" src="/assets/data/article-charts.json" label="Tonnes of maize per tonne of urea by month, 1960 to 2025, and wheat and maize prices, 2019 to 2023" code=code_ratio mcp="Using the World Bank commodity price data, how many tonnes of maize did a tonne of urea cost each month from January 1960 to December 2025, which month was the highest, and what were the monthly prices of wheat (US HRW) and maize from 2019 to 2023?" %}

**In November 2021 a tonne of urea cost 3.6 tonnes of maize, the most since the World Bank's records begin in 1960.**

The war made grain dearer as well. Ukraine and Russia sell a large share of the world's wheat and maize, and with Ukraine's ports closed, wheat and maize cost more than twice their level of 2019 and 2020 by the spring of 2022. The food price index of the UN's Food and Agriculture Organization reached its highest level on record in March.[^fao] So when urea had its highest price in April, it cost less maize than in November, though still more than twice the usual amount.

The worst months for farmers who buy fertilizer to grow grain therefore came before the war, when the price of their crop had not caught up yet. Only once before had urea cost more than three tonnes of maize, in the summer and autumn of the [2008 food price crisis](/articles/food-price-crisis-2008).

## Then and Now: In 2025 Urea Cost as Much Maize as in 2022

In 2025 fertilizer prices rose a second time, for reasons that looked much like those of 2021. In June Israel and Iran went to war. Israel shut two of its offshore gas fields, the gas it sends to Egypt dropped, and most of Egypt's urea plants stopped.[^egypt] From 1 July the European Union put tariffs on fertilizer from Russia and Belarus, which rise every year until 2028.[^eu] Both fertilizers rose through the summer:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Urea", "DAP", "Maize"])
prices.index = prices.index.astype(str)

later = prices[["Urea", "DAP"]].loc["2023-01":"2025-12"]

urea_in_maize = prices["Urea"] / prices["Maize"]
august_2025 = urea_in_maize.loc["2025-08"]
december_2025 = urea_in_maize.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="fz-then-now" src="/assets/data/article-charts.json" label="Urea and DAP prices by month, 2023 to 2025" code=code_then_now mcp="Using the World Bank commodity price data, what were the monthly prices of urea and DAP from January 2023 to December 2025, and how many tonnes of maize did a tonne of urea cost in April 2022, August 2025 and December 2025?" %}

**In August 2025 a tonne of urea cost 2.7 tonnes of maize, as much as in April 2022, while its price in dollars was little more than half as high.**

Measured in dollars, 2025 looks small next to 2022. Maize had become much cheaper after the large harvests of 2023 and 2024, though, so for a farmer the squeeze was for a few months as tight as in the spring of 2022. It also lasted a far shorter time. In December 2025 urea cost $392 a tonne, about two thirds more than in 2019 and 2020, and a tonne of it cost 1.9 tonnes of maize, well above the long-run average but far below the highs. DAP was at $628, about twice its price before the rise.

Both episodes show the same weak points: a fertilizer made from gas, and mines in a few countries that can be cut off by a war or a sanction. The series to watch are the price of gas in Europe for nitrogen, the export rules of China, Russia and Belarus for phosphate and potash, and the price of fertilizer measured in grain, which says more about what farmers will put on their fields than the price in dollars.

[^yara]: [Yara International, "Yara curtails ammonia production due to increased natural gas prices", 17 September 2021](https://kommunikasjon.ntb.no/pressemelding/17915925/yara-curtails-ammonia-production-due-to-increased-natural-gas-prices?publisherId=4954260){:target="_blank"}; [CF Industries, "UK operations update", 15 September 2021](https://www.cfindustries.com/newsroom/2021/uk-operations-update){:target="_blank"}; [UK government, "Government secures agreement to ensure CO2 supplies", 21 September 2021](https://www.gov.uk/government/news/government-secures-agreement-to-ensure-co2-supplies){:target="_blank"}
[^china]: [Farm Policy News, University of Illinois, "Fertilizer exports from China face curbs as crop acreage levels garner attention", 19 October 2021](https://farmpolicynews.illinois.edu/2021/10/fertilizer-exports-from-china-face-curbs-as-crop-acreage-levels-garners-attention/){:target="_blank"}
[^quota]: [Global Trade Alert, "Russian Federation: Temporary export quota on fertilizer"](https://globaltradealert.org/intervention/99682-russian-federation-temporary-export-quota-on-fertilizer){:target="_blank"}
[^ease]: [John Baffes and Wee Chian Koh, "Fertilizer prices ease but affordability and availability issues linger", World Bank Data Blog, 5 January 2023](https://blogs.worldbank.org/en/opendata/fertilizer-prices-ease-affordability-and-availability-issues-linger){:target="_blank"}
[^wb]: [John Baffes and Wee Chian Koh, "Fertilizer prices expected to remain higher for longer", World Bank Data Blog, 11 May 2022](https://blogs.worldbank.org/en/opendata/fertilizer-prices-expected-remain-higher-longer){:target="_blank"}
[^fao]: [Food and Agriculture Organization, "FAO Food Price Index posts significant leap in March", 8 April 2022](https://www.fao.org/newsroom/detail/fao-food-price-index-posts-significant-leap-in-march/en){:target="_blank"}
[^egypt]: [Agribusiness Global, "Egypt urea production shuts down as Israel-Iran conflict hits gas supply", 16 June 2025](https://www.agribusinessglobal.com/markets/africa-middle-east/egypt-urea-production-shuts-down-as-israel-iran-conflict-hits-gas-supply/){:target="_blank"}
[^eu]: [European Commission, Access2Markets, "EU increases tariff duties on Russian and Belarusian imports of agricultural products and fertilizers"](https://trade.ec.europa.eu/access-to-markets/en/news/eu-increases-tariff-duties-russian-and-belarusian-imports-agricultural-products-and-fertilizers){:target="_blank"}

### Data and method

**Source:** monthly prices of urea, DAP (diammonium phosphate), potassium chloride (potash), natural gas in Europe, US maize and US hard red winter wheat come from the World Bank's Commodity Price Data (The Pink Sheet), January 1960 to December 2025. US consumer prices for the comparison after inflation come from the US Bureau of Labor Statistics.

**How the series is built:** each price is the average of a month in US dollars, per tonne for the fertilizers and grains and per million British thermal units for gas. Urea is prilled urea at the port of export, the Black Sea until February 2022 and the Middle East from March 2022. Potash is the price delivered to Brazil from January 2020 and at Vancouver before. DAP is the price at the US Gulf, natural gas the Dutch TTF price, maize US yellow maize at the Gulf ports.

**What I did to it:** gas and urea are set to 100 at their own average of 2019 and 2020. Urea priced in maize is the price of a tonne of urea divided by that of a tonne of maize, month by month. The comparisons after inflation use US consumer prices, in dollars of December 2025.

**Limits:** these are world market prices at a few ports. Farmers pay local prices with transport, taxes and dealers' margins on top, and many buy months before they use the fertilizer. The two changes of benchmark, for potash in 2020 and urea in 2022, mean the records of the 2020s and those of earlier decades are not measured at the same place. The causes I give for each move come from the sources. The data itself shows only the timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Suzanne Jenkins, "[How the Russia-Ukraine War Helped Fuel Record Fertilizer Prices](https://www.stlouisfed.org/publications/regional-economist/2022/oct/russia-ukraine-war-record-fertilizer-prices){:target="_blank"}" (Federal Reserve Bank of St. Louis, Regional Economist, 2022), on gas, trade and the US farmer. IFPRI, "[Global fertilizer trade 2021-2023: What happened after war-related price spikes?](https://www.ifpri.org/blog/global-fertilizer-trade-2021-2023-what-happened-after-war-related-price-spikes){:target="_blank"}", on how trade in each fertilizer shifted after the invasion.

{% include ft-charts-script.html %}
