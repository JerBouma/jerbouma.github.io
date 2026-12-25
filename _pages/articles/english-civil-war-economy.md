---
title: "The English Civil War Economy: Flat Output, Dear Bread"
seo_title: "English Civil War Economy: Output, Prices and Real Wages"
date: 2035-04-10 15:00:00 +0200
last_modified_at: 2035-04-10
permalink: /articles/english-civil-war-economy
excerpt: "Nine years of civil war barely moved English output per person. The blow came from the harvests of the late 1640s: by 1648 a day of work bought about a quarter less than in 1642."
description: "The English Civil War economy in numbers: imports down by over 40%, output per person flat and real wages a quarter lower by 1648 as bad harvests drove up prices."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For nine years the armies of King and Parliament fought over England and lived off its farms. The country kept producing, but the years of dear bread in the middle of it hit ordinary people hard."
cover:
  image: /assets/images/articles/english-civil-war-economy/cover.jpg
  alt: "A painting of King Charles I in armour with his officers at a table outside a farmhouse under a large oak, studying a map, while a woman serves food and soldiers wait with horses behind them."
  credit: "Charles Landseer, The Eve of the Battle of Edge Hill, 1642, 1845, Walker Art Gallery, Liverpool, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Charles_Landseer_-_The_Eve_of_the_Battle_of_Edge_Hill,_1642_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Charles Landseer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 22 August 1642 Charles I raised his royal standard at Nottingham and called on his subjects to fight for him against Parliament. For the next four years armies of King and Parliament marched across England, besieged its towns and lived off its farms. A second war followed in 1648, the King was tried and beheaded in January 1649, and the last royalist army was beaten at Worcester in September 1651.

What did almost ten years of war at home do to the English economy? On average, less than you might expect. Trade fell hard and the state took far more in taxes, yet output per person in the war years was about the same as before the war. The worst years for ordinary people came after the first war was over, when the harvests failed and food became dear. I follow England from 1630 to 1670 with the Bank of England's "A millennium of macroeconomic data", and end with Spain's civil war of the 1930s, which cost far more.

## Imports Fell by Over 40%

Parliament held London, by far the largest port, and the navy, while the King held much of the north, the west and Wales. That cut both sides off from part of their markets. Newcastle, which shipped the coal London burned, stayed with the King until the Scots took it in 1644, and a carrier on the roads between the two halves of the country could lose his goods to whichever army he met. Trade with the continent went down with it:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

trade = economics.get_millennium_of_macroeconomic_data(series=["Export volumes", "Import volumes"])
trade.index = trade.index.astype(str)
trade = trade[["Export volumes", "Import volumes"]]

# as an index with the average of 1630 to 1639 at 100
trade = trade / trade.loc["1630":"1639"].mean() * 100
trade = trade.loc["1630":"1670"]
```
{% endcapture %}
{% include ft-chart.html id="ecw-trade" src="/assets/data/article-charts.json" label="Export and import volumes of England, 1630 to 1670, average of 1630 to 1639 = 100" code=code_trade mcp="Using the Bank of England's millennium of macroeconomic data, how did the export and import volumes of England change from 1630 to 1670, compared with their average of 1630 to 1639?" %}

**From 1642 to 1648 England imported little more than half of what it had in the 1630s, and exported about a quarter less.**

Imports fell furthest, and in the worst year, 1648, they were down by almost two thirds. Much of what England bought abroad, such as wine, sugar and silk, is what people can do without in a bad year. Exports were mainly woollen cloth, woven in villages all over the country, and some of it still reached the ports. By 1660, the year Charles II returned as king, both were above their level of the 1630s again.

## Output Per Person Hardly Moved

The armies themselves were the largest burden. Parliament paid its soldiers with new taxes: a weekly assessment on every county from early 1643 and, from July that year, an excise on beer, ale and many other goods.[^excise] Both sides quartered troops on households without paying and took horses, grain and cattle. By one estimate as many as 180,000 people died as a result of the wars, about one in 28 of the population.[^deaths] Yet the output of the country, divided by its people, shows little of it:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2025-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Population (England)"]
)
data.index = data.index.astype(str)

# real GDP per person, with the average of 1630 to 1639 at 100
per_head = data["Real GDP of England at market prices"] / data["Population (England)"]
index = per_head / per_head.loc["1630":"1639"].mean() * 100

# the Bank of England's series ends in 2016: carry it on with the growth of UK real GDP per person
uk = economics.get_real_gross_domestic_product_per_capita(countries="United Kingdom")["United Kingdom"]
uk.index = uk.index.astype(str)
growth = uk.loc["2017":"2025"] / uk.loc["2016"]

war_years = index.loc["1630":"1670"]
long_run = pd.concat([index.loc["1630":"2016"], index.loc["2016"] * growth])
```
{% endcapture %}
{% include ft-chart.html id="ecw-output" src="/assets/data/article-charts.json" label="Real GDP per person in England, 1630 to 1670 and 1630 to 2025, average of 1630 to 1639 = 100" code=code_output mcp="Using the Bank of England's millennium of macroeconomic data, how did real GDP per person of England change from 1630 to 2016 compared with its average of 1630 to 1639, and how much did real GDP per capita of the United Kingdom grow from 2016 to 2025 in the Global Macro Database?" %}

**In the war years from 1642 to 1651, output per person averaged about the same as in the seven years before the war.**

Part of the reason is what England produced. It was a country of farms, and the fighting was local and seasonal: armies met in a field for a day and moved on, and most villages never saw a battle. That does not make the war harmless. The figures are rebuilt from harvests, wool and other output, and they cannot show what the soldiers took, the houses that burned or the people who died. What they do show is that the country kept producing.

The bigger change came after the wars. In the mid-1650s, under Oliver Cromwell's Protectorate, output per person was about a quarter above its level of the 1630s. It did not last. In the political chaos after Cromwell died in 1658 it dropped back, and it took until the 1660s to get there again.

Over the long run the war hardly shows. In 2025 output per person in Britain was about 30 times what it had been in England in the 1630s, and most of that rise came after 1800.

## A Day of Work Bought a Quarter Less by 1648

The first war ended in 1646, when the King gave himself up to the Scots. Then the harvests failed, as they would again in the 1690s, when [war and dear bread came together at the time of the Great Recoinage](/articles/great-recoinage-1696). From 1647 to 1650 England went through a long harvest crisis, at the same time as Parliament, the army and the King fought over how the country should be ruled.[^hindle] A labourer's pay hardly changed, so the price of bread decided what a day of work could buy:

{% capture code_pay %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Earnings per head", "Real consumption wages"]
)
data.index = data.index.astype(str)
data = data[["Consumer price index", "Earnings per head", "Real consumption wages"]]

# as an index with the average of 1630 to 1639 at 100
index = data / data.loc["1630":"1639"].mean() * 100
index = index.loc["1630":"1670"]

wage_change = index.loc["1648", "Real consumption wages"] / index.loc["1642", "Real consumption wages"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ecw-pay" src="/assets/data/article-charts.json" label="Consumer prices, earnings per head and real consumption wages in England, 1630 to 1670, average of 1630 to 1639 = 100" code=code_pay mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index, earnings per head and real consumption wages of England change from 1630 to 1670, compared with their average of 1630 to 1639?" %}

**Prices rose by about a third between 1645 and 1648, and a day of work bought about a quarter less in 1648 than in 1642.**

The harvests set the price, and the war added to it. Armies had to be fed from the same counties where grain was short, and the excise put a tax on the beer that was part of a labourer's daily food. The Second Civil War of 1648 began with risings in Kent, Essex and Wales, in a year of dear bread and heavy taxes. That link is my reading of the timing, as the data cannot separate the weather from the war.

Then the harvests came good again. In the mid-1650s food was cheaper than at any time in the 1630s, and a day of work bought about 40% more than in that decade, which made these the best years for a labourer in the whole period.

## Then and Now: Spain's Civil War Took 15 Years to Recover From

Three centuries later Spain fought a civil war of its own, from July 1936 to April 1939, between the Republic and the army officers who rose against it under Francisco Franco. Next to England from 1642, it cost far more:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Population (England)"]
)
data.index = data.index.astype(str)
england = data["Real GDP of England at market prices"] / data["Population (England)"]

spain = economics.get_real_gross_domestic_product_per_capita(countries="Spain")["Spain"]
spain.index = spain.index.astype(str)

# by years from the start of the war, with the average of the five years before it at 100
then = england.loc["1637":"1662"] / england.loc["1637":"1641"].mean() * 100
later = spain.loc["1931":"1956"] / spain.loc["1931":"1935"].mean() * 100
then.index = later.index = range(-5, 21)

both = pd.DataFrame({"England from 1642": then, "Spain from 1936": later})
```
{% endcapture %}
{% include ft-chart.html id="ecw-then-now" src="/assets/data/article-charts.json" label="Real GDP per person in England and Spain by years from the start of their civil wars" code=code_then_now mcp="How did real GDP per person change in England from 1637 to 1662 and in Spain from 1931 to 1956, each compared with its average of the five years before its civil war began (1642 and 1936)?" %}

**Spain's output per person fell by almost a third in the first two years of its war, and only returned to its pre-war level in 1951.**

Much of the difference is in what a war could destroy. In the 1640s there was little to lose beyond houses, livestock and the harvest, and a plundered farm could produce again the next year. Spain in the 1930s had railways, factories and mines, its cities were bombed, and both armies kept men from their work for three years. After 1939 Franco's government also tried to make Spain self-sufficient and closed it off from foreign trade. England's output had hardly dropped, while Spain needed a decade and a half to make up its loss.

For anyone looking at a country at war with itself, output per person against its level before the war is the first series to follow. Next to that, food prices and real wages show what the war does to the people who are not fighting. In England in the 1640s the two told different stories, with output that barely moved while dear bread made wage earners poorer.

[^excise]: [British History Online, Acts and Ordinances of the Interregnum, 1642-1660: the excise ordinance of 22 July 1643](https://www.british-history.ac.uk/no-series/acts-ordinances-interregnum/pp202-214){:target="_blank"}
[^deaths]: [Pan Macmillan, "A short guide to the English Civil War", 10 June 2015](https://www.panmacmillan.com/blogs/history/a-short-guide-to-the-english-civil-war){:target="_blank"}
[^hindle]: [Steve Hindle, "Dearth and the English revolution: the harvest crisis of 1647-50", Economic History Review, 2008](https://ideas.repec.org/a/bla/ehsrev/v61y2008is1p64-98.html){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), England from 1630 to 2016, and the Global Macro Database for real GDP per person of the United Kingdom from 2016 to 2025 and of Spain from 1931 to 1956.

**How the series is built:** real GDP of England is the estimate of Broadberry, Campbell, Klein, Overton and van Leeuwen, built up from the output of farming, industry and services. The consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Earnings per head is average nominal pay. Export and import volumes are reconstructions for England, and in the 1640s and 1650s they move at a steady rate between some years.

**What I did to it:** I divided real GDP by the population of England and indexed it, prices, earnings, the real wage and trade to their average of 1630 to 1639. For the long view I carried the series from 2016 to 2025 with the growth of UK real GDP per person in the Global Macro Database. For the two civil wars I set the average of the five years before each war, 1637 to 1641 and 1931 to 1935, to 100. The war averages compare 1642 to 1651 with 1635 to 1641 for output, and 1642 to 1648 with the 1630s for trade.

**Limits:** all figures for the 17th century are reconstructions. Output per person cannot show plunder, quartering or deaths, trade is filled in between benchmark years, and single years of prices move with the harvest by a fifth or more. The long view joins England to the United Kingdom from 2017, and Spain's series is a different reconstruction from England's, so the comparison is about the shape of the two paths more than their exact depth.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Stephen Broadberry, Bruce Campbell, Alexander Klein, Mark Overton and Bas van Leeuwen, "[British Economic Growth, 1270-1870](https://doi.org/10.1017/CBO9781107707603){:target="_blank"}" (Cambridge University Press, 2015), the source of the output series. Steve Hindle, "[Dearth and the English revolution: the harvest crisis of 1647-50](https://ideas.repec.org/a/bla/ehsrev/v61y2008is1p64-98.html){:target="_blank"}" (Economic History Review, 2008), on the dearth of the late 1640s and how it coincided with the political crisis.

{% include ft-charts-script.html %}
