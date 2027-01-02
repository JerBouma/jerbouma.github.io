---
title: "Eight Centuries of English Inflation, and When Prices Fell"
seo_title: "History of Inflation in England: 800 Years of Prices"
date: 2036-12-30 15:00:00 +0100
last_modified_at: 2036-12-30
permalink: /articles/english-inflation-history
excerpt: "From 1209 to 1913 English prices fell in almost one year in two, and only six decades before 1900 averaged more than 2% inflation a year. From 1934 to 2025 there was no calendar year in which they fell."
description: "The history of inflation in England since 1209: prices fell in almost half of all years before 1914, rose twelvefold in seven centuries, then ninetyfold in one."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of English history a dear year was followed by a cheap one, and a war by a fall in prices. Then, in the twentieth century, prices only went one way."
cover:
  image: /assets/images/articles/english-inflation-history/cover.jpg
  alt: "In a medieval painted initial, a man on a horse with a raised whip drags a baker lying on a wooden sledge, with a pair of scales for weighing bread hanging above them."
  credit: "A baker drawn on a hurdle for selling short-weight bread, illuminated initial, Bristol Record Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Baker_punishment.jpg"
  position: "50% 30%"
  creator: "Unknown medieval illuminator"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In late April 1316 the mayor of London had the bread of Godfrey le Rede weighed. His penny loaf was about a third lighter than the law allowed, and he was sentenced to the hurdle: tied to a sledge and dragged through the streets, the same punishment the cover of this article shows for a baker in Bristol.[^hurdle] Bread was sold at a fixed price of a penny or a halfpenny, and its weight was set from the price of grain. In 1316, after two summers of rain had ruined the harvest, that weight was very low, and bakers had every reason to cheat on it.

How unusual were years like that, and how often did prices rise for long? By the Bank of England's consumer price index, which runs from 1209, a year of dearer bread was common, but so was a year in which prices fell. Before the First World War they fell in almost one year in two, and inflation that lasted for decades came only a handful of times. I follow English prices from 1209 to 2016 in the Bank's millennium dataset, carried on to 2025 with the consumer price index of the United Kingdom.

## Prices Fell in Almost One Year in Two

The year of Godfrey's hurdle was the worst of what historians call the [Great Famine of 1315 to 1317](/articles/great-famine-1315). Most of what a household bought was bread, ale and other food, so the cost of living went up and down with the harvest. A wet summer made grain scarce and everything dearer, and a good one made it cheap again:

{% capture code_harvest %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

prices = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
prices.index = prices.index.year
prices = prices["Consumer price index"]

# the change in prices on the year before
change = prices.pct_change().loc[1210:1913]
years_with_falls = (change < 0).sum()
years_with_large_moves = (change.abs() > 0.10).mean()
```
{% endcapture %}
{% include ft-chart.html id="eih-harvest" src="/assets/data/article-charts.json" label="Yearly change in English consumer prices, 1210 to 1500 and 1210 to 1913" code=code_harvest mcp="By how much did the consumer price index of England change on the year before in each year from 1210 to 1913, in the Bank of England's millennium of macroeconomic data, and in how many of those years did prices fall?" %}

**From 1210 to 1913 prices fell in almost half of all years.**

In 1316 prices rose by about two fifths, and two years later, after a good harvest, they fell by about a quarter. Swings like that were normal. A rise in one year was usually taken back in the next, so the price of bread in 1500 was not much higher than it had been in 1300, two centuries and a plague later.

For the people who lived through it, a cheap year was good news. A labourer who bought his bread was better off, and the farmer who sold grain was worse off. What they did not know was money that kept losing its value year after year.

## Only Six Decades Before 1900 Had Inflation Above 2%

To see whether prices rose for long, the harvest swings have to come out. Averaging the price level over each decade does that, and the change from one decade to the next shows how fast prices rose underneath. Over more than six centuries, only a few decades stand out:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

prices = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
prices.index = prices.index.year
prices = prices["Consumer price index"]

# the index ends in 2016, so continue it with the yearly consumer prices of the United Kingdom
economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
recent.index = recent.index.year
prices = pd.concat([prices.loc[:2016], recent.loc[2017:] / recent.loc[2016] * prices.loc[2016]])

# the average price level of each full decade, and the yearly rate at which it changed on the decade before
decades = prices.loc[1210:2019].groupby(prices.loc[1210:2019].index // 10 * 10).mean()
per_decade = ((decades / decades.shift(1)) ** (1 / 10) - 1).dropna()

before_1900 = per_decade.loc[:1890]
decades_above_2 = (before_1900 > 0.02).sum()
decades_falling = (before_1900 < 0).sum()
after_1910 = (per_decade.loc[1910:] > 0.02).sum()
```
{% endcapture %}
{% include ft-chart.html id="eih-decades" src="/assets/data/article-charts.json" label="Average yearly change in English consumer prices by decade, 1220s to 2010s" code=code_decades mcp="Using the Bank of England's millennium of macroeconomic data, what was the average consumer price index of England in each decade from the 1210s to the 2010s, and at what yearly rate did it change from one decade to the next?" %}

**From the 1220s to the 1890s only six decades averaged more than 2% inflation a year, and in about a third of them prices fell.**

The highest of those decades is the 1550s. Henry VIII and the government of his son had mixed copper into the silver coins to pay for their wars, so the same silver made more shillings, and prices followed the coin. It was the worst stretch of the [price revolution of the sixteenth century](/articles/price-revolution-16th-century), when English prices rose about fivefold over a century and a half. Even that came to only about 1% a year on average, less than most central banks aim for.

The other five were short bursts. One came in the 1270s, and the rest came with a disaster: the famine of the 1310s, the Black Death of the 1350s, the run of bad harvests in the 1590s and the wars with revolutionary and Napoleonic France in the 1800s. After each of them inflation died down again. From the 1910s on, it was the other way round: nine of the eleven decades went above 2%.

## Wars Raised Prices, and Peace Brought Them Back Down

The French wars show how inflation worked under metal money. In 1797, with the country afraid of a French landing, the Bank of England was allowed to stop paying out gold for its notes ([the Bank Restriction Act](/articles/bank-restriction-act-1797)). The government borrowed heavily and the Bank lent to it in paper. When the war was won, Parliament put the pound back on gold at its old value, from 1821, and prices had to come down to fit:

{% capture code_level %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

prices = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
prices.index = prices.index.year
prices = prices["Consumer price index"]

# the index ends in 2016, so continue it with the yearly consumer prices of the United Kingdom
economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
recent.index = recent.index.year
prices = pd.concat([prices.loc[:2016], recent.loc[2017:] / recent.loc[2016] * prices.loc[2016]])

# as an index with 1209 at 100, shown on a log scale
prices = prices / prices.loc[1209] * 100

war_rise = prices.loc[1813] / prices.loc[1792]
peace_fall = prices.loc[1822] / prices.loc[1813] - 1
```
{% endcapture %}
{% include ft-chart.html id="eih-level" src="/assets/data/article-charts.json" label="Consumer prices in England, 1209 = 100, log scale, 1209 to 1913 and 1209 to 2025" code=code_level mcp="What was the consumer price index of England in each year from 1209 to 2016 in the Bank of England's millennium of macroeconomic data, as an index with 1209 at 100?" %}

**Prices doubled during the French wars, and within nine years of the peak they had lost more than a third of it.**

Under the gold standard a pound note could again be changed for a fixed weight of gold, so the Bank could not issue more of them than it could back, and when the economy grew faster than the stock of gold, prices fell. They did so once more over two decades from 1873, in [the long deflation of the late nineteenth century](/articles/long-deflation-1873-1896). In the 1900s the cost of living in England was only about half as high again as in the 1640s, two and a half centuries earlier.

Run on to 2025, the line shows that all of this was small next to what came after 1914.

## After 1933 Prices Did Not Fall in Any Year

The First World War broke the old pattern, though at first it looked like the French wars again. Prices rose about two and a half times from 1914 to 1920. Britain went back on gold in 1925 at the old rate ([Churchill's decision](/articles/churchill-gold-standard-1925)), and prices fell in every year from 1926 to 1933. The last of those falls came after September 1931, when [Britain left the gold standard](/articles/britain-leaves-gold-standard-1931) for good:

{% capture code_last %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

prices = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
prices.index = prices.index.year
prices = prices["Consumer price index"]

# the index ends in 2016, so continue it with the yearly consumer prices of the United Kingdom
economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
recent.index = recent.index.year
prices = pd.concat([prices.loc[:2016], recent.loc[2017:] / recent.loc[2016] * prices.loc[2016]])

change = prices.pct_change().loc[1900:2025]
years_with_falls_after_1933 = (change.loc[1934:] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="eih-last" src="/assets/data/article-charts.json" label="Yearly change in UK consumer prices, 1900 to 2025" code=code_last mcp="By how much did the consumer price index of the United Kingdom change on the year before in each year from 1900 to 2016 in the Bank of England's millennium of macroeconomic data, and in which years did prices fall?" %}

**From 1934 to 2025 there was no calendar year in which prices in Britain fell.**

With no gold behind it, the pound was worth what the Bank of England and the government made of it, and after 1945 governments of every colour promised to keep unemployment low, which a fall in prices made harder. Wages were set more and more in agreements with trade unions, and they were hardly ever cut. A shock still pushed prices up, as the oil price did twice in [the inflation of the 1970s](/articles/great-inflation-1970s), but nothing pushed them back down.

Over the twentieth century prices rose almost ninetyfold, against about twelvefold in the seven centuries before it. That does not mean people grew poorer: pay rose faster still, and [real wages in England](/articles/english-real-wages-800-years) went up more in that century than in all the earlier ones.

## Then and Now: In 2015 Prices Fell for a Few Months

By the 2010s the Bank of England had a target of 2% a year for consumer price inflation, and the Governor had to write an open letter to the Chancellor whenever inflation was more than a point away from it. Then the price of oil halved within months, from the summer of 2014 ([the oil price crash](/articles/oil-price-crash-2014)). Fuel, food and air fares got cheaper, and in February 2015 Mark Carney wrote to George Osborne to explain why inflation had fallen to 0.5%.[^letter] Two months later it went below zero:

{% capture code_2015 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2013-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["United Kingdom"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="eih-2015" src="/assets/data/article-charts.json" label="Consumer price inflation in the United Kingdom, monthly, 2013 to 2016 and 2013 to 2025" code=code_2015 mcp="What was the monthly consumer price inflation rate of the United Kingdom from January 2013 to December 2025, and in which months of 2015 was it below zero?" %}

**In the year to April 2015 British consumer prices fell by 0.1%, the first fall since 1960.**

The Office for National Statistics put the fall down mostly to cheaper transport, air and sea fares above all.[^ons] The Bank saw it as the passing effect of cheap oil and food, and it was right: inflation came back within months, and over the year 2015 as a whole prices still rose by a fraction. Before 1914 a dip of this size came in almost every other year, and nobody had to write a letter about it.

Seven years later the opposite came. After Russia invaded Ukraine in 2022, gas and electricity prices rose so fast that inflation reached 11.1% in October 2022. It came back down, but not to 2%: in December 2025 consumer prices were 3.4% higher than a year earlier.

For a professional, the long record shows that what counts as normal inflation depends on the money behind it. Under metal money prices had no trend to speak of and fell about as often as they rose. Since money became paper, the question has only been how fast they rise. The series I would watch is the average of inflation over ten years, which shows whether a target is kept over the long run. A single month below zero, like those of 2015, says far less.

[^hurdle]: [H. T. Riley (ed.), Memorials of London and London Life in the 13th, 14th and 15th Centuries, "Memorials: 1316", pages 118 to 123 (1868), British History Online](https://www.british-history.ac.uk/no-series/memorials-london-life/pp118-123){:target="_blank"}
[^letter]: [Bank of England, "Exchange of letters between the Governor and the Chancellor regarding CPI Inflation - February 2015", 12 February 2015](https://www.bankofengland.co.uk/letter/2015/cpi-inflation-february-2015){:target="_blank"}
[^ons]: [Office for National Statistics, "Consumer Price Inflation: April 2015", 19 May 2015](https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/2015-05-19){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the consumer price index from 1209 to 2016. For 2017 to 2025, the yearly consumer price index of the United Kingdom in the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The monthly inflation rate from 2013 to 2025 is the twelve-month rate of the consumer price index of the Office for National Statistics (series D7G7).

**How the series is built:** the Bank of England joins the work of economic historians to the official statistics. For the centuries before official figures, the index follows the prices paid by estates, colleges and hospitals for a basket of food, drink, fuel and clothing, with far more weight on bread and ale than a modern index. It covers England up to the eighteenth century and the United Kingdom after that.

**What I did to it:** I continued the index after 2016 with the yearly changes of the Global Macro Database, from the dataset's value of 2016. The yearly change is each year's index on the year before. For the decades I averaged the price level over each full decade from the 1210s to the 2010s, left out 1209 and 2020 to 2025 because they don't make a full decade, and spread the change from one decade to the next over ten years. The level chart sets 1209 to 100. The comparison of 1913 with the 1640s uses the decade averages of the 1640s and the 1900s.

**Limits:** everything before the nineteenth century is a reconstruction from the accounts that survive, and the basket is narrow, so single years move far more than a modern consumer price index would. The yearly figures hide what happened within a year: the twelve-month rate was briefly negative in 1960 and in 2015, though prices rose over each calendar year. The dates of the events around the series are not in the datasets; they come from the sources listed at the foot of the page.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gregory Clark, "[The Condition of the Working Class in England, 1209-2004](https://ideas.repec.org/a/ucp/jpolec/v113y2005i6p1307-1340.html){:target="_blank"}" (Journal of Political Economy, 2005), who builds a cost of living index over the same eight centuries. Michael Bordo and Andrew Filardo, "[Deflation in a historical perspective](https://www.bis.org/publ/work186.htm){:target="_blank"}" (BIS Working Papers 186, 2005), on two centuries of falling prices sorted into good and bad ones. David Hackett Fischer, *The Great Wave: Price Revolutions and the Rhythm of History* (Oxford University Press, 1996), on the long waves of prices in Europe since the Middle Ages.

{% include ft-charts-script.html %}
