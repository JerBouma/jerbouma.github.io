---
title: "China's Reform and Opening: Output per Person Rose 12-Fold"
seo_title: "China Economic Reform 1978: How Output per Person Rose 12-Fold"
date: 2036-06-03 15:00:00 +0200
last_modified_at: 2036-06-03
permalink: /articles/china-reform-and-opening
excerpt: "After the reforms that began in 1978, China's output per person rose about twelve times in thirty years, and exports went from a twentieth of GDP to more than a third."
description: "China's economic reform of 1978 explained: family farms, special economic zones, freed prices and the Southern Tour, with output per person, exports and inflation from 1952 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "At the end of 1978 China was poor, closed and only two years past the death of Mao Zedong. A group of farmers and a party leader who had been purged twice set it on a different course."
cover:
  image: /assets/images/articles/china-reform-and-opening/cover.jpg
  alt: "A dusty building site in Shenzhen in 1982, with piles of rubble and a concrete pipe in the foreground, a large hoarding showing planned tower blocks, a new apartment block behind it and hills in the distance."
  credit: "Shenzhen in 1982, Robert Schediwy, CC BY-SA 3.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Shenchen_in_1982.jpg"
  position: "50% 50%"
  creator: "Robert Schediwy"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In late 1978 the farmers of Xiaogang, a poor village in Anhui province, met in secret and agreed to split the land of their collective farm into family plots. Each family would hand over its share of the state's grain quota and keep whatever it grew beyond that. It was against the rules of the people's communes, and the 18 men who agreed to it knew they could be punished for it. A year later the village harvested about six times as much grain as before.[^xiaogang]

A few weeks after that meeting, in December 1978, the leaders of the Communist Party met in Beijing and decided to put the economy first. How far did China get from there? In the thirty years that followed, the output of the average Chinese person rose about twelve times, and a country that sold almost nothing abroad became one of the largest exporters in the world. The story matters because it was done step by step, with trials in one village or one city that were copied once they worked, and with setbacks that nearly stopped it. I follow it with the Global Macro Database's estimates of output, exports and prices from 1952 to 2008, and up to 2025 where it says where things stand.

## The Farmers Went First, and Output Took Off

When Mao Zedong died in 1976, China had been through two disasters of its own making. The Great Leap Forward of 1958, a campaign to overtake Britain in steel and grain within a few years, ended in a famine in which tens of millions of people died. The Cultural Revolution from 1966 closed universities and turned the country against its own officials. Deng Xiaoping, who had been purged twice in those years, was by the end of 1978 the leading figure in the party. The meeting of its Central Committee that December called on the whole party to "concentrate its main energy and efforts on advancing agriculture as fast as possible".[^plenum]

It did not yet allow what Xiaogang had done. That came from below: other villages in Anhui and Sichuan did the same, their harvests grew, and in the spring of 1980 Deng spoke up for villages that set their grain quotas by household, saying their output had gone up quickly.[^deng1980] Within a few years family farming had spread across the country and the communes were wound up. What that did to output:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

# real GDP per person of China and India, Global Macro Database, 1978 = 100
per_person = economics.get_real_gross_domestic_product_per_capita(countries=["China", "India"])
per_person.index = per_person.index.astype(str).str[:4]
rebased = per_person / per_person.loc["1978"] * 100
rebased = rebased.loc["1952":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cro-output" src="/assets/data/article-charts.json" label="Real GDP per person in China and India, 1952 to 2008 and 1952 to 2025, 1978 = 100" code=code_output mcp="Using the Global Macro Database, what was the real GDP per person of China and India in each year from 1952 to 2025, rebased to 100 in 1978?" %}

**From 1978 to 2008 the output of the average Chinese person rose about twelve times, against less than three times in India.**

China was not standing still before 1978. Output per person almost tripled from the early 1950s, but with a collapse of about a third in the famine years and with little to show for it in what people could buy. What changed after 1978 was that growth kept going, year after year, at a pace that doubled output per person about every eight years. Farms came first because they were the quickest win: most Chinese still worked the land, and a family that could sell its extra grain had a reason to grow more of it.

One caution: these figures rest on China's official statistics. Harry Wu, who has rebuilt them from the ground up, finds that the economy grew by about 8% a year from 1978 to 2018 instead of the official 9.5%.[^wu] That would make the rise smaller, but it would still be one of the fastest on record. By 2025 output per person was about 36 times its level of 1978.

## The Doors Opened on the Coast

The second experiment was with the outside world. In 1980 China opened its first special economic zones: Shenzhen, a small border town across the river from Hong Kong, Zhuhai next to Macau, Shantou, and Xiamen across the strait from Taiwan. Inside them foreign companies could build factories, pay lower taxes and hire workers on contracts, things that were unthinkable in the rest of the country. Most of the early money came from Hong Kong, whose own factories were running out of space and cheap labour. In 1984 fourteen coastal cities were given similar rights. It changed how much China sold abroad:

{% capture code_exports %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2008-12-31")

# exports of goods and services as a share of GDP, Global Macro Database
exports = economics.get_exports_to_gdp_ratio(countries=["China", "India"])
```
{% endcapture %}
{% include ft-chart.html id="cro-exports" src="/assets/data/article-charts.json" label="Exports as a share of GDP in China and India, 1970 to 2008" code=code_exports mcp="Using the Global Macro Database, what were the exports of China and India as a share of their GDP in each year from 1970 to 2008?" %}

**China's exports rose from about 5% of GDP in 1978 to about 35% in 2007.**

For a country of China's size that is very unusual. Large economies tend to sell most of what they make at home, and India, the other giant, sold far less of its output abroad. The rise came in two steps: a steady climb through the 1980s and early 1990s as the coast filled with factories, and a second, steeper one after China joined the World Trade Organization in 2001, which is the subject of [another article](/articles/china-wto-accession). The zones were also a lesson for the rest of the country. Shenzhen showed what a city run on market rules could look like, and other cities asked for the same.

## Freeing Prices Brought Inflation and Unrest

The hardest part was prices. For decades the state had set the price of almost everything, from grain to steel. In the 1980s China let goods that a factory or farm made beyond its plan be sold at market prices, while the rest kept the fixed price. This dual-track system let markets grow next to the plan, but it also meant that an official with access to goods at the plan price could sell them on at the market price and pocket the difference.

In the summer of 1988 the leadership said it would free most prices in one go. People who expected prices to jump rushed to buy whatever they could and took their savings out of the banks, and by the autumn the plan was shelved. Prices rose anyway:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1978-01-01", end_date="2000-12-31")

# yearly change in consumer prices in China
inflation = economics.get_inflation_rate(countries="China", period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="cro-prices" src="/assets/data/article-charts.json" label="Inflation in China, yearly, 1978 to 2000" code=code_prices mcp="What was the yearly inflation rate of China in each year from 1978 to 2000?" %}

**Inflation went from a few percent at the start of the 1980s to almost 19% in 1988 and 24% in 1994.**

Rising prices and anger about officials who got rich from the two prices were among the reasons students and workers filled Tiananmen Square in Beijing in the spring of 1989. The army cleared the square on 4 June 1989, and in the months that followed the leadership tightened credit and reform stalled. Inflation fell back to about 3% in 1990, but the economy slowed with it. The second peak came after reform had restarted, when banks lent freely again, and only ended after Zhu Rongji, then vice-premier, cut back lending from 1993. By the end of the 1990s prices were falling.

## Deng's Southern Tour Restarted Reform

By 1991 the party's conservatives were arguing that markets had brought inflation, corruption and the protests, and that the country should go back to the plan. Deng, then 87 and without any formal post, answered with a trip. In January and February 1992 he visited Wuchang, Shenzhen, Zhuhai and Shanghai and told local officials to move faster. "Planning and market forces are both means of controlling economic activity", he said, and the proportion of one to the other "is not the essential difference between socialism and capitalism".[^south] His speeches were printed in the newspapers, and that October the party congress adopted the aim of a "socialist market economy". Growth went with it:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1977-01-01", end_date="2025-12-31")

# yearly growth of real GDP of China, Global Macro Database
gdp = economics.get_gross_domestic_product(countries="China", inflation_adjusted=True, gmdb_source=True)
growth = gdp.pct_change().loc["1978":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cro-growth" src="/assets/data/article-charts.json" label="Real GDP growth in China, 1978 to 2008 and 1978 to 2025" code=code_growth mcp="Using the Global Macro Database, what was the yearly growth of real GDP of China in each year from 1978 to 2025?" %}

**Growth fell to about 4% a year in 1989 and 1990 and was back at 14% in 1992.**

From there the reforms went into the parts of the economy that the 1980s had left alone. On 1 January 1994 China merged its official exchange rate with the market rate, at 8.7 yuan per dollar, which the Reserve Bank of Australia describes as a devaluation of about 35%.[^rba] Later in the 1990s tens of millions of workers lost their jobs in state companies that were closed, sold or merged. Over the thirty years from 1978 the economy grew by about 10% a year on average, and the slowest years came right after Tiananmen.

That pace did not last. As the economy grew larger and its population older, growth slowed after 2010, and in 2025 it was 5.0%, about half the average of the reform years.

## Then and Now: Vietnam's Reform Paid Off More Slowly

Vietnam is the closest later case. Like China it was a poor communist country with collective farms and a planned economy, and in December 1986, at its Sixth Party Congress, its party adopted a reform known as Doi Moi, or renovation.[^doimoi] It went down much the same road: family farms, foreign factories and prices set by the market. Over the same thirty years after each reform:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["China", "Vietnam"])
per_person.index = per_person.index.astype(str).str[:4]

# real GDP per person in the 30 years after 1978 (China) and 1986 (Vietnam), year of reform = 100
china = per_person["China"].loc["1978":"2008"]
vietnam = per_person["Vietnam"].loc["1986":"2016"]
paths = pd.DataFrame({
    "China from 1978": (china / china.iloc[0] * 100).to_numpy(),
    "Vietnam from 1986": (vietnam / vietnam.iloc[0] * 100).to_numpy(),
})
```
{% endcapture %}
{% include ft-chart.html id="cro-then" src="/assets/data/article-charts.json" label="Real GDP per person in the 30 years after reform in China (from 1978) and Vietnam (from 1986)" code=code_then_now mcp="Using the Global Macro Database, how did the real GDP per person of China change in the 30 years after 1978 and that of Vietnam in the 30 years after 1986, with the year of reform as 100?" %}

**In thirty years Vietnam's output per person rose about four and a half times, against about twelve times in China.**

That is still a fast rise, faster than India's after 1978, and Vietnam went on to become one of the large exporters of electronics. Part of the difference is the start: Vietnam came out of decades of war and had very high inflation in the late 1980s, while China in 1978 already had a large industry to build on. It is my reading that this explains much of the gap; the data shows how fast each grew, not why.

For a professional the two cases say what to watch when a planned economy opens up: whether farm output and exports rise in the first years, and whether inflation stays under control once prices are freed. In China the second nearly ended the reforms in 1989. What carried them through was that each step had first been tried in one village or one zone, so there was evidence that it worked before it was applied everywhere.

[^xiaogang]: [China Daily, Xiaogang village and the household contract system, 16 October 2018](https://www.chinadaily.com.cn/a/201810/16/WS5bc53d56a310eff3032828b4.html){:target="_blank"}
[^plenum]: [Communique of the Third Plenary Session of the 11th Central Committee of the Communist Party of China, 22 December 1978 (Beijing Review)](https://www.bjreview.com/nation/txt/2009-05/26/content_197538.htm){:target="_blank"}
[^deng1980]: [Deng Xiaoping, "To Build Socialism We Must First Develop the Productive Forces", 1980 (Marxists Internet Archive)](https://www.marxists.org/reference/archive/deng-xiaoping/1980/101.htm){:target="_blank"}
[^wu]: [Harry X. Wu and Yuan Li, "Exploring the hidden price effect in China's official GDP estimates", VoxEU, 2022 (RIETI)](https://www.rieti.go.jp/en/columns/v01_0181.html){:target="_blank"}
[^south]: [Deng Xiaoping, "Excerpts From Talks Given In Wuchang, Shenzhen, Zhuhai and Shanghai", 1992 (Marxists Internet Archive)](https://www.marxists.org/reference/archive/deng-xiaoping/1992/179.htm){:target="_blank"}
[^rba]: [Reserve Bank of Australia, "Financial Reform in Australia and China", Research Discussion Paper 2014-10, Appendix B](https://www.rba.gov.au/publications/rdp/2014/2014-10/appendix-b.html){:target="_blank"}
[^doimoi]: [Nhan Dan, "Sixth Party Congress ushers in historic Doi Moi reform", 15 January 2016](https://en.nhandan.vn/sixth-party-congress-ushers-in-historic-doi-moi-reform-post38626.html){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen, for real GDP, real GDP per person, exports as a share of GDP and inflation of China, India and Vietnam, yearly from 1952 to 2025.

**How the series is built:** the database combines national statistics, the IMF, the World Bank and long-run historical sources into one yearly series per country. Real GDP per person is in each country's own constant prices, and exports are goods and services in current prices as a share of GDP in current prices. For China the figures rest on the official statistics of the National Bureau of Statistics.

**What I did to it:** real GDP per person is rebased to 1978 = 100 for China and India, and to the year of reform = 100 for the comparison of China from 1978 with Vietnam from 1986. Real GDP growth is the change in real GDP from the year before. Inflation is shown as the database gives it.

**Limits:** China's official growth figures are disputed, and estimates that rebuild them find slower growth after 1978, by about one percentage point a year or more. Because each country is measured in its own prices, the charts compare growth, not living standards. Exports as a share of GDP jump in 1994 partly because of the exchange-rate change of that January, which raised the value of exports in yuan. The events and dates in the text come from the sources cited, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Barry Naughton, The Chinese Economy: Adaptation and Growth (MIT Press, second edition 2018). Ronald Coase and Ning Wang, How China Became Capitalist (Palgrave Macmillan, 2012). Justin Yifu Lin, "Rural Reforms and Agricultural Growth in China" (American Economic Review, 1992), on how much of the farm boom came from family farming.

{% include ft-charts-script.html %}
