---
title: "Iron Ore and China's Building Boom: From $200 to $40"
seo_title: "Iron Ore Prices and China's Building Boom, 2003 to 2015"
date: 2037-09-22 15:00:00 +0200
last_modified_at: 2037-09-22
permalink: /articles/iron-ore-china-boom
excerpt: "China's steel mills pushed the price of iron ore to almost $200 a tonne in 2008, broke the yearly price talks that had run for decades and then watched the price fall to $40 by the end of 2015."
description: "Iron ore and China's building boom: the price of a tonne went from about $67 in 2006 to $197 in 2008, ended the yearly contract talks and fell to $40 in 2015."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For decades the price of iron ore was settled once a year, in quiet talks between a few miners and the steel mills of Japan and Europe. Then China started building cities, and the old way of setting the price could not survive it."
cover:
  image: /assets/images/articles/iron-ore-china-boom/cover.jpg
  alt: "A long iron ore train with red wagons heaped with ore curves through red earth at a mine in the Pilbara, with a low hill behind it."
  credit: "Brockman 4 train 7, photo by Calistemon, 9 June 2012, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Brockman_4_train_7.JPG"
  position: "50% 50%"
  creator: "Calistemon"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In February 2005 the Brazilian miner CVRD, later renamed Vale, and Nippon Steel agreed on the price of iron ore for the year ahead. It was 71.5% higher than the year before, the largest rise anyone in the trade could remember.[^cvrd2005] That deal was made the way such deals had been made for decades: one big miner and one big steel mill sat down once a year, and the rest of the industry followed their price. Behind the jump was a new buyer that was growing faster than any before it, China.

How did China's building boom change the price of the ore that steel is made of, and what happened when it slowed down? In a few years the spot price, the price paid for a cargo on the day, went from about $67 a tonne to almost $200, and the old system of yearly prices broke under it. Then the miners opened new mines just as China needed less, and by the end of 2015 a tonne cost about $40. I follow the iron ore price month by month with the World Bank's commodity data from 2006 to 2025, and China's investment and Australia's exports by year with the Global Macro Database.

## China Built on a Scale Never Seen Before

Steel is made from iron ore and coking coal, and most of China's steel went into buildings, roads, railways, bridges and factories. Economists measure this kind of spending as fixed investment: money spent on things that last for years. In most rich countries it is about a fifth of what the economy produces each year. In China it went far above that:

{% capture code_investment %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2016-12-31")

investment = economics.get_fixed_investment_to_gdp_ratio(countries=["China"])
```
{% endcapture %}
{% include ft-chart.html id="ioc-investment" src="/assets/data/article-charts.json" label="Fixed investment in China as a share of GDP, yearly, 1990 to 2016" code=code_investment mcp="What was China's fixed investment (gross fixed capital formation) as a share of GDP in each year from 1990 to 2016, according to the Global Macro Database?" %}

**By 2013 China put about 44% of everything it produced back into buildings, infrastructure and machinery.**

Two things pushed it up. After China joined the World Trade Organization in December 2001, export factories and the ports and roads to serve them went up all along the coast. At the same time hundreds of millions of people moved from the countryside to the cities, and every one of them needed somewhere to live and a way to get to work. When the financial crisis hit the rest of the world in 2008, Beijing announced a stimulus of four trillion yuan, mostly for railways, roads and other building, which pushed investment up even further.[^treasury]

China's steel mills grew with it. In 2003 China made about 220 million tonnes of crude steel, then a record for any single country.[^steel2003] By 2014 it made more than 820 million tonnes, about half of all the steel in the world.[^steel2014] China had some iron ore of its own, but it was poor in iron and costly to mine, so most of the extra ore came by ship from Australia and Brazil.

## The Price Talks Could Not Keep Up

The yearly price had worked when demand grew slowly. Mills in Japan and Europe signed long contracts, the miners planned their mines around them, and one price a year was enough. China's mills, many of them small, bought more and more of their ore on the spot market instead, at whatever price a ship's cargo fetched that week. When demand runs ahead of the mines, the spot price shows it first:

{% capture code_contract %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2006-01-01", end_date="2010-12-31")

iron_ore = economics.get_commodity_prices(commodity="Iron ore cfr spot")
```
{% endcapture %}
{% include ft-chart.html id="ioc-contract" src="/assets/data/article-charts.json" label="Spot price of iron ore delivered to China, US dollars per tonne, monthly, 2006 to 2010" code=code_contract mcp="What was the monthly spot price of iron ore delivered to China from January 2006 to December 2010 according to the World Bank Pink Sheet, and in which month was it highest?" %}

**In early 2008 a tonne of ore on the spot market in China cost almost three times as much as two years before.**

The yearly talks tried to follow. In February 2008 Vale agreed a rise of 65% with the steel mills of Japan and South Korea, and a few months later Rio Tinto got even more from China's Baosteel.[^vale2008] But the spot price was far above those contracts, and the miners saw every tonne sold at the contract price as money left on the table. Then the crisis of late 2008 turned it around: within a year the spot price had fallen to about a third, and now the mills wanted to pay less than the contract.

The talks of 2009 went badly. China's steel association led the talks for its mills, it never reached a deal, and in July 2009 Chinese authorities detained Stern Hu, an executive of Rio Tinto, and three Chinese colleagues, who were later convicted of bribery and of stealing commercial secrets. In the spring of 2010 Vale and BHP Billiton signed contracts with prices set every three months from the spot price, and the rest of the industry soon followed.[^quarterly] After decades of one price a year, the market now set the price of iron ore.

## The Miners Dug More Just as China Slowed

With prices this high, the big three miners, Vale, Rio Tinto and BHP, spent heavily on new mines, railways and ports, and newcomers joined them. Fortescue Metals shipped its first ore from the Pilbara in Western Australia in May 2008,[^fortescue] and the Roy Hill mine sent its first cargo at the end of 2015. New mines take years to plan and build, so much of that new supply arrived just as China's building slowed down. After inflation, the price went through two peaks before it fell:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2006-01-01", end_date="2025-12-31")

iron_ore = economics.get_commodity_prices(commodity="Iron ore cfr spot", deflate_with="United States")
```
{% endcapture %}
{% include ft-chart.html id="ioc-price" src="/assets/data/article-charts.json" label="Real price of iron ore delivered to China, in US dollars per tonne of December 2025, monthly, 2006 to 2016 and 2006 to 2025" code=code_price mcp="What was the monthly spot price of iron ore delivered to China from January 2006 to December 2025 according to the World Bank Pink Sheet, deflated with the US consumer price index to dollars of December 2025?" %}

**After inflation, iron ore lost about four fifths of its value between the peak of 2011 and the end of 2015.**

The stimulus of 2008 brought the price back quickly, and in early 2011 it was close to the peak of 2008 again. After that China's economy grew more slowly, and more of its growth came from services and less from building. China's steel output stopped growing for a while after 2014, and the miners kept adding supply into a market that no longer needed it. In December 2015 a tonne of ore cost $40.5, about a fifth of its peak.

The price recovered from there and, after a second boom in 2021, settled lower again. In December 2025 a tonne cost about $105, around the level of the late 2010s after inflation and about a third of the peak of 2008.

## Australia Rode the Boom

Few countries gained as much from all of this as Australia. It is the world's largest producer and exporter of iron ore,[^rba] and most of its ore went to China. When the price of what a country sells rises much faster than the price of what it buys, it can pay for far more imports with the same shipments:

{% capture code_australia %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2016-12-31")

exports = economics.get_exports(countries=["Australia"], usd=True) / 1000
```
{% endcapture %}
{% include ft-chart.html id="ioc-australia" src="/assets/data/article-charts.json" label="Exports of Australia in billions of US dollars, yearly, 2000 to 2016" code=code_australia mcp="What were the yearly exports of goods and services of Australia in US dollars from 2000 to 2016, according to the Global Macro Database?" %}

**Australia's exports in US dollars more than tripled between 2003 and 2011.**

Iron ore was not the only reason. Coal, which the same Chinese steel mills burned, rose as well, and so did gold and gas, and a stronger Australian dollar made every export worth more in US dollars. But the iron ore mines of the Pilbara were at the centre of it, and the boom in building them drew workers and money to one of the emptiest corners of the country.

The other side showed when the price fell. Exports in dollars fell by about a quarter between 2011 and 2015, the Australian dollar lost a large part of its gains and the wave of mine building came to an end. Because the mines kept shipping, the volume of ore leaving Australia kept growing even as the money it earned shrank.

## Then and Now: The Peak of 2021 Fell Faster but Held Higher

The boom came back once more. In January 2019 a tailings dam at Vale's mine near Brumadinho in Brazil collapsed and killed about 270 people, and Vale shut down several mines to check its other dams. Then China met the pandemic with another round of building, and in the first half of 2021 the price rose above $200 again. Seen from each peak, the two falls look rather different:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2011-01-01", end_date="2025-12-31")

iron_ore = economics.get_commodity_prices(commodity="Iron ore cfr spot")["Iron ore cfr spot"]
iron_ore.index = iron_ore.index.astype(str)

# the price by months from each peak, peak = 100
peaks = pd.DataFrame(
    {
        "From February 2011": (iron_ore.loc["2011-02":].iloc[:55] / iron_ore.loc["2011-02"] * 100).to_numpy(),
        "From June 2021": (iron_ore.loc["2021-06":].iloc[:55] / iron_ore.loc["2021-06"] * 100).to_numpy(),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="ioc-then" src="/assets/data/article-charts.json" label="Spot price of iron ore by months from the peaks of February 2011 and June 2021, peak month = 100" code=code_then mcp="Using the World Bank Pink Sheet, how did the monthly spot price of iron ore delivered to China move in the 54 months after February 2011 and in the 54 months after June 2021, when the price in each peak month is set to 100?" %}

**Within five months of its peak of June 2021 the price had more than halved, a fall that took over three years after 2011.**

This time Beijing itself pulled the brake. It told the steel mills to cut output to meet its pollution and carbon goals, and it had already tightened the rules on how much property developers could borrow. In December 2021 Evergrande, one of the largest of them, was declared in default.[^evergrande] Building slowed, and China's steel output fell in 2021.

After that first drop the price held at about half of its peak, and it was about $105 in December 2025, while the fall after 2011 went on for almost five years. The price only shows the timing, so the cause is my reading, but the difference fits the supply side: after 2011 a wave of new mines was still coming, while after 2021 the miners added far less new supply. For a professional who follows China, the iron ore price is one of the quickest signs of how much it is building. Next to that, the new supply the big miners plan to add says a lot about how long a fall in the price can last.

[^cvrd2005]: [SteelOrbis, CVRD discloses iron ore prices for 2005 (22 February 2005)](https://www.steelorbis.com/steel-news/latest-news/cvrd-discloses-iron-ore-prices-for-2005-151049.htm){:target="_blank"}
[^treasury]: [Australian Treasury, China's stimulus package, in Chinese macroeconomic management through the crisis and beyond (2011)](https://treasury.gov.au/publication/chinese-macroeconomic-management-through-the-crisis-and-beyond/2011-01-chinese-macroeconomic-management-through-the-crisis-and-beyond/4-chinas-stimulus-package){:target="_blank"}
[^steel2003]: [SteelOrbis, Global crude steel output reaches a record level in 2003 (20 January 2004)](https://www.steelorbis.com/steel-prices/steel-matters/global-crude-steel-output-reaches-a-record-level-in-2003-150195.htm){:target="_blank"}
[^steel2014]: [World Steel Association, World crude steel output rose by 1.2% in 2014 (22 January 2015), via AIST](https://aist.org/world-crude-steel-output-rose-by-1-2-in-2014){:target="_blank"}
[^vale2008]: [Domain-B, Vale raises iron ore prices by 65% (21 February 2008)](https://www.domain-b.com/industry/Mining/20080221_prices.html){:target="_blank"}
[^quarterly]: [MercoPress, Main traders agree on quarterly contracts for iron ore (31 March 2010)](https://en.mercopress.com/2010/03/31/main-traders-agree-on-quarterly-contracts-for-iron-ore-but-no-mention-of-china){:target="_blank"}
[^fortescue]: [Government of Western Australia, Premier applauds FMG's historic first shipment of iron ore (15 May 2008)](https://www.wa.gov.au/government/media-statements/Carpenter%20Labor%20Government/Premier-applauds-FMG%27s-historic-first-shipment-of-iron-ore-20080515){:target="_blank"}
[^rba]: [Reserve Bank of Australia, The recent increase in iron ore prices and implications for the Australian economy, Statement on Monetary Policy, August 2019, Box B](https://www.rba.gov.au/publications/smp/2019/aug/box-b-the-recent-increase-in-iron-ore-prices-and-implications-for-the-australian-economy.html){:target="_blank"}
[^evergrande]: [The National, Fitch downgrades Evergrande and declares developer in default (9 December 2021)](https://www.thenationalnews.com/business/2021/12/09/fitch-downgrades-evergrande-and-declares-developer-in-default-as-restructuring-looms){:target="_blank"}

### Data and method

**Source:** the monthly iron ore price comes from the World Bank's Commodity Price Data (the Pink Sheet), 2006 to 2025. China's fixed investment and Australia's exports come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1990 to 2016.

**How the series is built:** from 2006 the World Bank's iron ore price is the spot price of fines delivered to a Chinese port, in US dollars per dry tonne: ore with 63.5% iron until November 2008 and 62% from December 2008. Before 2006 the same series holds the yearly contract price of Vale's ore at the Brazilian port in US cents per unit of iron content, which is a different price in a different unit, so I start the charts in 2006. Fixed investment is gross fixed capital formation as a share of GDP. Exports are goods and services in US dollars of each year.

**What I did to it:** I turned the iron ore price into dollars of December 2025 with the US consumer price index for the long chart, divided Australia's exports by 1,000 to show billions of dollars and, for the comparison of the two falls, set the price to 100 in the month of each peak, February 2011 and June 2021, and counted 54 months from there. The 71.5% rise of 2005 is the change in the yearly contract price, which the series holds for 2004 and 2005.

**Limits:** the price is that of one grade of ore at Chinese ports, and the big miners sold much of their ore on contracts that differed from it in some years. Fixed investment covers all buildings, infrastructure and machinery, not only what uses steel, and Australia's exports include far more than iron ore. China's steel output, the price talks, the dam collapse and the default come from the sources at the foot of the page, not from the data, and the reading of why the two falls differ is mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the Reserve Bank of Australia's box of August 2019 linked above, on what the price of iron ore means for Australia's income and its government budget. Ross Garnaut, "[The Contemporary China Resources Boom](https://onlinelibrary.wiley.com/doi/10.1111/j.1467-8489.2012.00581.x){:target="_blank"}" (Australian Journal of Agricultural and Resource Economics, 2012), on why China's growth drew so heavily on Australian ore. The World Steel Association's yearly figures on crude steel output by country, which show how China's share of the world grew.

{% include ft-charts-script.html %}
