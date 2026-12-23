---
title: "The 2018 US-China Trade War: China Sold Around the Tariffs"
seo_title: "US-China Trade War 2018: Effects on Trade, the Yuan and Soybeans"
date: 2034-05-23 15:00:00 +0200
last_modified_at: 2034-05-23
permalink: /articles/us-china-trade-war-2018
excerpt: "The tariffs of 2018 and 2019 cut what the United States bought from China by a sixth in a year. China's sales to the rest of the world kept growing, and by 2025 they were half as large again as in 2018."
description: "The 2018 US-China trade war in data: US imports from China fell 17% in 2019, the yuan lost an eighth, soybeans almost a fifth, and China's exports rose 53% to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 2018 the United States set out to shrink its trade deficit with China by taxing what China sold it. China answered in kind, and the fight lasted until a deal in January 2020."
cover:
  image: /assets/images/articles/us-china-trade-war-2018/cover.jpg
  alt: "Two container ships stacked with containers under green gantry cranes at a terminal of the Port of Los Angeles, with the Vincent Thomas Bridge and a docked cruise ship in the background."
  credit: "View of Port of Los Angeles with container ships, 2021, Downtowngal, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:View_of_Port_of_Los_Angeles_with_container_ships.jpg"
  position: "50% 35%"
  creator: "Downtowngal"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

Just after midnight on 6 July 2018, American customs began charging a duty of 25% on about $34 billion a year of Chinese goods, from machine parts to medical equipment. Within hours China put the same duty on the same amount of American goods, and soybeans were at the top of its list. The two largest economies in the world were in a trade war, and it went on in rounds for a year and a half.

What did the tariffs do to trade between them? In 2019 the United States bought about a sixth less from China than in 2018, the yuan fell by an eighth against the dollar and American farmers lost their largest customer. China's sales to the rest of the world kept rising all the same. Tariffs between two countries change who trades with whom far more than how much a country sells in total. I follow it in the monthly trade figures of the US Census Bureau, the daily exchange rates of the Bank for International Settlements and the World Bank's commodity prices, from 2016 to 2025.

## The Tariffs Came in Rounds

The fight began with a long American complaint. A seven-month investigation by the US Trade Representative accused China of forcing American companies to hand over their technology in return for access to its market, and on 22 March 2018 President Trump announced that he would answer it with tariffs.[^ustr] The first round came in July, a second in August, and in September a duty of 10% on another $200 billion of goods, raised to 25% in May 2019. Each time China replied with duties of its own. By early 2020 the average American tariff on Chinese goods was about 19%, more than six times what it had been in January 2018.[^bown]

Importers first rushed to bring goods in before each round. Then the orders fell away:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2020-12-31")

# US trade in goods with China, monthly, in millions of dollars
trade = economics.get_bilateral_trade("United States", partner="China")

# the sum of the last 12 months, in billions of dollars
trade_12_months = trade[["Imports", "Exports"]].rolling(12).sum().loc["2016-01":"2020-12"] / 1000
```
{% endcapture %}
{% include ft-chart.html id="tw-trade" src="/assets/data/article-charts.json" label="US imports of goods from China and exports of goods to China, sum of the last 12 months, 2016 to 2020" code=code_trade mcp="What were the monthly US imports of goods from China and US exports of goods to China from January 2015 to December 2020 according to the US Census Bureau?" %}

**In 2019 the United States bought 17% less from China than in 2018.**

American sales to China fell too, by almost a fifth from 2017 to 2019, because China's duties hit farm goods, cars and aircraft. The deficit that the tariffs were meant to close did shrink, from $418 billion in 2018 to $343 billion in 2019. Almost all of that came from Americans buying less.

The importer pays the duty at the border. Unless Chinese sellers cut their prices to make up for it, the cost lands on American buyers, and in 2018 they hardly did. A study of the first year found that the tariffs were passed on in full to the prices Americans paid for the goods.[^amiti] The cost fell on American companies and their customers, and what China lost was mainly orders.

## The Yuan Absorbed Part of the Blow

China could also ease the pain of its exporters through a weaker currency. A yuan that buys fewer dollars makes Chinese goods cheaper in dollars and earns an exporter more yuan for every dollar it is paid. The yuan began to fall in the weeks before the first tariffs:

{% capture code_yuan %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2017-01-01", end_date="2020-12-31")

# yuan per US dollar, daily, from the Bank for International Settlements
yuan = economics.get_exchange_rates("China", period="daily")
```
{% endcapture %}
{% include ft-chart.html id="tw-yuan" src="/assets/data/article-charts.json" label="Chinese yuan per US dollar, daily, 2017 to 2020" code=code_yuan mcp="What was the daily exchange rate of the Chinese yuan per US dollar from January 2017 to December 2020 according to the Bank for International Settlements?" %}

**Between February 2018 and September 2019 the yuan lost an eighth of its value against the dollar.**

For a Chinese seller that made up for about half of a 25% duty. In August 2019, after Trump announced duties on almost everything else China sold to the United States, the yuan went past 7 per dollar, for the first time since 2008. The US Treasury named China a currency manipulator the same day.[^treasury] Treasury dropped the label five months later, two days before the two sides signed a deal.

## Soybean Farmers Lost Their Largest Buyer

China aimed its duties at American farms. Soybeans, grown mostly in the Midwest, were the largest American farm export to China. China's buyers turned to Brazil, and American soybean sales to China fell from about $12 billion in 2017 to about $3 billion in 2018.[^phase] The world price fell with them:

{% capture code_soy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2016-01-01", end_date="2020-12-31")

# monthly average price of soybeans in US dollars per metric ton, World Bank Pink Sheet
soybeans = economics.get_commodity_prices("Soybeans")
```
{% endcapture %}
{% include ft-chart.html id="tw-soy" src="/assets/data/article-charts.json" label="Price of soybeans, US dollars per metric ton, monthly, 2016 to 2020" code=code_soy mcp="What was the monthly price of soybeans in US dollars per metric ton from January 2016 to December 2020 according to the World Bank?" %}

**Soybeans lost almost a fifth of their price between April and September 2018.**

Washington sent farmers aid payments in 2018 and again in 2019. The fight paused with what both sides called a phase one deal, signed on 15 January 2020. The United States halved one of its later duties, and China promised to buy $200 billion more of American goods and services over two years than it had in 2017. Then the pandemic came. China bought only 58% of what the deal set out, and none of the extra amount.[^phase] Soybeans did recover in late 2020, partly because China was rebuilding its pig herds after an outbreak of swine fever and needed the feed.

## Then and Now: China's Exports Grew Anyway

Most of the tariffs stayed in place after 2020, and in 2025 the United States raised them again. In April 2025 the duties on Chinese goods went above 100% for a few weeks, until a truce agreed in Geneva in May brought them down again.[^bown] Seven years after the first tariffs, the two lines had moved far apart:

{% capture code_around %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

# China's exports of goods and services to the whole world, in millions of US dollars
china_exports = economics.get_exports("China", usd=True)["China"]

# US imports of goods from China, monthly, added up to years
trade = economics.get_bilateral_trade("United States", partner="China")
us_imports = trade["Imports"].groupby(trade.index.year).sum()

# both as an index, 2017 = 100
china_index = china_exports / china_exports.loc["2017"] * 100
us_index = us_imports / us_imports.loc[2017] * 100
```
{% endcapture %}
{% include ft-chart.html id="tw-around" src="/assets/data/article-charts.json" label="China's exports to the world and US imports from China, 2017 = 100, 2015 to 2025" code=code_around mcp="What were China's exports in US dollars each year from 2015 to 2025 according to the Global Macro Database, and the yearly US imports of goods from China over the same years according to the US Census Bureau?" %}

**In 2025 China sold half as much again to the world as in 2018, while it sold the United States two fifths less.**

In 2025 the United States bought $309 billion of goods from China, the least since 2009, the year after the financial crisis. China's total exports reached about $4 trillion all the same. Its factories found buyers in Europe, Southeast Asia and the developing world, and part of what used to go straight to America now went through Vietnam or Mexico first, often after final assembly there. In both rounds the duties changed the route the goods took, and the bilateral figures made the change look larger than it was. The series to watch are a country's exports to the world next to its exports to the country that raised the duty, the exchange rate between the two, and the prices of the goods the other side chooses to hit back at.

[^ustr]: [Office of the United States Trade Representative, "President Trump Announces Strong Actions to Address China's Unfair Trade", 22 March 2018](https://ustr.gov/about-us/policy-offices/press-office/press-releases/2018/march/president-trump-announces-strong){:target="_blank"}
[^bown]: [Chad P. Bown, "US-China Trade War Tariffs: An Up-to-Date Chart", Peterson Institute for International Economics](https://www.piie.com/research/piie-charts/us-china-trade-war-tariffs-date-chart){:target="_blank"}
[^amiti]: [Mary Amiti, Stephen J. Redding and David E. Weinstein, "The Impact of the 2018 Tariffs on Prices and Welfare", Journal of Economic Perspectives, 2019](https://www.aeaweb.org/articles?id=10.1257/jep.33.4.187){:target="_blank"}
[^treasury]: [US Department of the Treasury, "Treasury Designates China as a Currency Manipulator", 5 August 2019](https://home.treasury.gov/news/press-releases/sm751){:target="_blank"}
[^phase]: [Chad P. Bown, "China bought none of the extra $200 billion of US exports in Trump's trade deal", Peterson Institute for International Economics, 2022](https://www.piie.com/blogs/realtime-economic-issues-watch/china-bought-none-extra-200-billion-us-exports-trumps-trade){:target="_blank"}

### Data and method

**Source:** US trade in goods with China comes from the US Census Bureau (U.S. International Trade in Goods and Services, through FRED), monthly from 2005 to 2025; the yuan per dollar from the Bank for International Settlements, daily; the soybean price from the World Bank's Commodity Price Data (the Pink Sheet), monthly; China's exports from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly.

**How the series is built:** the Census figures are goods only, at customs value and not seasonally adjusted. China's exports in the Global Macro Database cover goods and services, converted to dollars by the database. The soybean price is that of US soybeans delivered to Rotterdam.

**What I did to it:** the monthly trade figures are added up over the last twelve months for the first chart and over calendar years for the last one. In the last chart both series are set to 100 in 2017, the last full year before the tariffs, because they measure different things and can only be compared by how they changed.

**Limits:** US imports from China and China's exports to the United States differ, because goods shipped through Hong Kong and other places are counted differently by the two sides. Goods that are assembled in a third country after the tariffs no longer count as Chinese in the American figures, so part of the fall in US imports from China is a change of label. The data shows when trade moved, not how much of each move the tariffs caused.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Pablo Fajgelbaum, Pinelopi Goldberg, Patrick Kennedy and Amit Khandelwal, "[The Return to Protectionism](https://doi.org/10.1093/qje/qjz036){:target="_blank"}" (Quarterly Journal of Economics, 2020), on who bore the cost of the tariffs of 2018 in the United States. Caroline Freund, Aaditya Mattoo, Alen Mulabdic and Michele Ruta, "[Is US trade policy reshaping global supply chains?](https://doi.org/10.1016/j.jinteco.2024.104011){:target="_blank"}" (Journal of International Economics, 2024), on where the trade went after the tariffs.

{% include ft-charts-script.html %}
