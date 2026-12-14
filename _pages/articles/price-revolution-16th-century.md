---
title: "The Price Revolution: Why English Prices Rose Fivefold"
seo_title: "Price Revolution of the 16th Century: Causes and Effects"
date: 2027-03-02 15:00:00 +0100
last_modified_at: 2027-03-02
permalink: /articles/price-revolution-16th-century
excerpt: "In the sixteenth century everything in England became dearer, decade after decade. People blamed landlords, merchants and the king's mint, and labourers paid for it."
description: "The price revolution of the 16th century in England: prices rose 5.4 times between 1500 and 1650, the coin stock 14 times, and the real wage of a labourer halved."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Around 1500 the cost of living in England was much the same as it had been for decades. Then everything became dearer, and nobody could agree on who was to blame."
cover:
  image: /assets/images/articles/price-revolution-16th-century/cover.jpg
  alt: "A man in a dark fur-trimmed coat weighs gold coins on a small balance at a green table, while his wife in a red dress looks up from an illuminated book to watch."
  credit: "Quentin Matsys, The Moneylender and His Wife, 1514, Musée du Louvre, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Massysm_Quentin_—_The_Moneylender_and_his_Wife_—_1514.jpg"
  position: "50% 45%"
  creator: "Quentin Matsys"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Around 1500 a family in England paid about the same for its food, fuel and clothing as its grandparents had done. The [Black Death](/articles/black-death-economic-effects) had killed a large part of the population a century and a half earlier, so there was land enough for those who were left, and their work was well paid. Then prices started to rise, and they kept rising until the middle of the seventeenth century.

Historians call it the price revolution, and it reached all of Europe. The people who lived through it blamed landlords, merchants, the king's mint and the silver of the Americas. I follow England from 1450 to 1700 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", to see which of them had a point and who ended up paying for it.

## A Dearth of All Things, With Scarcity of Nothing

People knew what a bad harvest did. Grain became expensive, and after a good summer it was cheap again. What puzzled them in the sixteenth century was a "[dearth](https://www.cai.cam.ac.uk/library/featured-books/commons-and-commonweal){:target="_blank"}", as they called it, "of all things though there be scarcity of nothing". The price of a household's basket, most of it food, over those years and over the centuries that followed:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

prices = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
prices.index = prices.index.astype(str)
prices = prices["Consumer price index"]

# the average of each decade, and the yearly rate at which it changed on the decade before
decades = prices.groupby(lambda year: f"{year[:3]}0s").mean()
per_decade = ((decades / decades.shift(1)) ** (1 / 10) - 1).loc["1450s":"1690s"]

# the price level as an index with the average of 1450 to 1499 at 100
prices = prices / prices.loc["1450":"1499"].mean() * 100
multiple = prices.loc["1640":"1649"].mean() / 100
yearly_rate = multiple ** (1 / 150) - 1

# the index ends in 2016, so continue it with the yearly changes of the United Kingdom's consumer prices
economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

recent = economics.get_consumer_price_index(countries=["United Kingdom"], period="yearly")["United Kingdom"]
recent.index = recent.index.astype(str)
to_2025 = pd.concat([prices.loc["1450":"2016"], recent.loc["2017":] / recent.loc["2016"] * prices.loc["2016"]])

# the first tab: the price revolution
prices = prices.loc["1450":"1700"]

# what 100 pounds of 1500 bought in each later year
economics = Economics(start_date="1500-01-01", end_date="1650-12-31")

purchasing_power = economics.get_purchasing_power(countries="United Kingdom", period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="pr-prices" src="/assets/data/article-charts.json" label="Consumer prices in England from 1450 to 1700 and to 2025, their rate of change per decade and the purchasing power of 100 pounds of 1500" code=code_prices mcp="How did the consumer price index of England change from 1450 to 1700 in the Bank of England's millennium of macroeconomic data, as an index with the average of 1450 to 1499 at 100, how did it continue to 2016 and the consumer price index of the United Kingdom from 2016 to 2025, and what did 100 pounds of 1500 buy in the United Kingdom in each year up to 1650?" %}

**Over a century and a half the cost of living in England rose about fivefold.**

In an average year that came to only about 1%, which is less than most central banks aim for. It did not come evenly, however. There were quiet decades and there were bad ones, such as the 1520s, the 1550s and the 1590s, and after each of them prices stayed at their new level.

By the summer of 1549 tempers had run high. In Norfolk thousands of people pulled down the hedges and fences with which landowners had closed off common land, and under the farmer Robert Kett they [camped outside Norwich](https://research.ncl.ac.uk/wastesandstrays/wastesandstraysblog/ketts-rebellion){:target="_blank"} until an army defeated them. That same summer somebody, most likely the scholar and statesman Sir Thomas Smith, wrote "[A Discourse of the Common Weal of this Realm of England](https://www.cai.cam.ac.uk/library/featured-books/commons-and-commonweal){:target="_blank"}". In it a knight, a merchant, a farmer, a cap maker and a doctor discuss the high prices, and each of them has a good explanation for why he had to charge more.

The rise ended around 1650, and prices then moved rather little until the First World War. The large increase came after that. In 2025 the same basket cost more than 900 times as much as in the second half of the fifteenth century.

## More Hands, Dearer Bread

Whether higher prices hurt depends on what somebody earns and sells. A farmer with grain to spare [gained from them](https://internetshakespeare.uvic.ca/Library/SLT/society/husbandry/famine.html){:target="_blank"}. A labourer who lived off a day wage and bought his bread had to hope that his pay would follow. What such a day wage could buy, with pay, prices and the size of the population next to it:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real consumption wages", "Earnings per head", "Consumer price index", "Population (England)"]
)
data.index = data.index.astype(str)

# the lowest real wages after the Black Death, and the first year back above the average of 1450 to 1499
wage = data["Real consumption wages"]
lowest = wage.loc["1350":].sort_values().head(5)
first_year_back = wage.loc["1650":][wage.loc["1650":] > wage.loc["1450":"1499"].mean()].index[0]

population = data["Population (England)"].loc["1450":"1700"] / 1000  # in millions

# as an index with the average of 1450 to 1499 at 100
index = data.drop(columns="Population (England)")
index = index / index.loc["1450":"1499"].mean() * 100
index = index.loc["1450":"1700"]
```
{% endcapture %}
{% include ft-chart.html id="pr-wages" src="/assets/data/article-charts.json" label="Real consumption wages, earnings per head, consumer prices and the population of England, 1450 to 1700" code=code_wages mcp="Using the Bank of England's millennium of macroeconomic data, how did real consumption wages, earnings per head and the consumer price index of England change between 1450 and 1700 compared with their average of 1450 to 1499, and how did the population of England change?" %}

**By the 1640s a day of work bought half of what it had bought before the rise began.**

Pay did go up, only far too slowly. The low point came in 1597, when a run of [extremely wet growing seasons](https://www.campop.geog.cam.ac.uk/blog/2024/08/29/hansel-and-gretel/){:target="_blank"} had ruined the crops across western and central Europe. It was the last famine that struck England as a whole, and it was worst in the uplands and the remote parts of the country. Around that time England built up a system of poor laws, under which every parish had to raise taxes to support its own poor.

Why did pay stay behind for so long? My reading is that there were simply many more workers. The population more than doubled between 1500 and 1650, and the economy grew about as fast, so there was no more to go round per person than before. With more hands on the same land, food became expensive and labour cheap. The law pushed in the same direction, because the Statute of Artificers of 1563 had the justices of the peace [set wages](https://www.cambridge.org/core/books/publications-of-the-bedfordshire-historical-record-society/bedfordshire-wage-assessment-of-1684/26809A921900BAF4F98803B479C28790){:target="_blank"}, and what they set was a maximum.

The loss lasted much longer than the price revolution itself. It took until 1865, when there were railways all over the country, before a day of work bought more again than it had in the fifteenth century.

## A Mountain of Silver in the Andes

In France the same argument was going on. A royal official, the lord of Malestroit, held that prices only seemed higher because the coins contained less gold and silver than before. In 1568 the jurist [Jean Bodin](https://plato.stanford.edu/entries/bodin/){:target="_blank"} answered him that the main cause was the abundance of gold and silver itself. When there is more money and not more to buy, money becomes worth less. Economists would repeat that for centuries.

Much of the new silver came from the Americas. In 1545 the Spanish had come upon the silver of [Potosí](https://press-files.anu.edu.au/downloads/press/p66561/mobile/ch07s04.html){:target="_blank"}, high in the Andes, and for some decades from the 1570s about half of the world's silver came out of that one mountain. The ore was refined with mercury from another mine in Peru, Huancavelica, where men drafted from their villages were poisoned by it. The silver was shipped to Seville and spent all over Europe, and England earned its share through trade, mostly by selling cloth abroad. The coin in England next to what the economy produced and what it cost:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Coin in circulation outside the Bank of England",
        "Real GDP of England at market prices",
        "GDP deflator at market prices",
        "Nominal GDP of England at market prices",
    ]
)
data.index = data.index.astype(str)
data = data[[column for column in data.columns if "growth rate" not in column]]

# velocity: how many times a year the coin stock paid for the output of the economy
velocity = data["Nominal GDP of England at market prices"] / data["Coin in circulation outside the Bank of England"]
velocity_before, velocity_1630s, velocity_1640s = (
    velocity.loc["1450":"1499"].mean(), velocity.loc["1630":"1639"].mean(), velocity.loc["1640":"1649"].mean()
)

# as an index with the average of 1450 to 1499 at 100
index = data.drop(columns="Nominal GDP of England at market prices")
index = index / index.loc["1450":"1499"].mean() * 100
by_1630s, by_1640s = index.loc["1630":"1639"].mean(), index.loc["1640":"1649"].mean()
index = index.loc["1450":"1700"]
```
{% endcapture %}
{% include ft-chart.html id="pr-money" src="/assets/data/article-charts.json" label="Coin in circulation, real GDP, the GDP deflator and the velocity of coin in England, 1450 to 1700" code=code_money mcp="Using the Bank of England's millennium of macroeconomic data, how did coin in circulation, real GDP of England, the GDP deflator and nominal GDP of England change from 1450 to 1700, each compared with its average of 1450 to 1499, and what was nominal GDP divided by coin in circulation in each year?" %}

**The coin in circulation grew about fourteenfold, and the economy to two and a half times its size.**

That is more than enough new money to account for the whole rise in prices, so on the totals Bodin was right. The estimate is a rough one, though, and it leans on the 1640s, when the mint was very busy. If I stop a decade earlier, the coin explains most of the rise and leaves some of it for other causes.

The dates fit less well. Prices in England were already going up in the 1520s, a generation before the Spanish found Potosí. Part of the answer lies closer to home, in the Tyrol, Saxony and Bohemia, where [new silver mines](https://www.economics.utoronto.ca/workingPapers/UT-ECIPA-MUNRO-99-02.pdf){:target="_blank"} had been producing more and more silver since the 1470s. And the worst decade of all, the 1550s, had a cause that was entirely English.

## Old Coppernose Waters Down the Coin

Henry VIII was short of money for [his wars](https://www.royalmint.com/collect/coin-history-and-tradition/debasement-and-tudor-coinage/){:target="_blank"}. In 1544 his mint began to replace part of the silver in the coins with copper, so that the same silver made more shillings and the Crown kept the difference. The thin layer of silver wore off first on the highest part of the portrait, and the king became known as 'Old Coppernose'. The government of his young son Edward VI carried on with it, until the worst coins were only a quarter silver. The coin in circulation, counted at face value, and consumer prices around those years:

{% capture code_debasement %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Coin in circulation outside the Bank of England", "Consumer price index"]
)
data.index = data.index.astype(str)

# as an index with 1543 at 100, the last year before the debasement
data = data / data.loc["1543"] * 100
data = data.loc["1535":"1565"]
```
{% endcapture %}
{% include ft-chart.html id="pr-debasement" src="/assets/data/article-charts.json" label="Coin in circulation and consumer prices in England, 1535 to 1565" code=code_debasement mcp="How did coin in circulation and the consumer price index of England change from 1535 to 1565 in the Bank of England's millennium of macroeconomic data, as an index with 1543 at 100?" %}

**Within seven years the face value of English coin had nearly doubled, and the silver in it had not.**

The economy hardly grew in that time, so the extra coins went into prices. [Sellers asked for more](https://www.cam.ac.uk/research/features/naughty-money-clippers-and-coiners-in-16th-century-england){:target="_blank"} because they expected the coins to lose value, and at times English money was refused altogether. The doctor in the Discourse of 1549 already saw it that way. In his view the knight, the merchant and the farmer were all reacting to the same thing, which was what the government had done to the coin.

Elizabeth I made good money one of the first aims of her reign. In 1560 [stamping irons](https://www.cam.ac.uk/research/features/naughty-money-clippers-and-coiners-in-16th-century-england){:target="_blank"} went out to the mayors of the towns, and in front of everybody the better shillings were marked with a portcullis and the worse ones with a greyhound. The bad coins were then called in and [struck again](https://www.royalmintmuseum.org.uk/collection/medals/elizabethan-recoinage-medal/){:target="_blank"} at the old standard.

The old prices did not come back with the old coins. When Smith went through his papers again in the 1570s, the doctor was given a [second explanation](https://www.cai.cam.ac.uk/library/featured-books/commons-and-commonweal){:target="_blank"} for why everything was still so dear, and this time it was the silver and gold of the New World.

## Then and Now: In the 1970s Pay Kept Up

Four centuries later the British went through another fivefold rise in prices, and it took them less than twenty years. Much of it fell in the 1970s, the decade in which the price of oil [jumped twice](/articles/oil-crisis-1979). Pay and prices between 1963 and 1982, with the real wage on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Consumer price index",
        "Earnings per head",
        "Real consumption wages",
        "Real UK GDP at market prices, geographically-consistent",
        "Population (GB+NI)",
    ]
)
data.index = data.index.astype(str)
data = data[[column for column in data.columns if "growth rate" not in column]]
data["Real GDP per head"] = data.iloc[:, 3] / data["Population (GB+NI)"]

# as an index with 1963 at 100
data = data / data.loc["1963"] * 100
data = data.loc["1963":"1982"]

yearly_rate_later = (data["Consumer price index"].loc["1982"] / 100) ** (1 / 19) - 1
```
{% endcapture %}
{% include ft-chart.html id="pr-then-now" src="/assets/data/article-charts.json" label="Consumer prices, earnings per head and real consumption wages in the United Kingdom, 1963 to 1982" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index, earnings per head and real consumption wages of the United Kingdom change from 1963 to 1982, as an index with 1963 at 100?" %}

**This time pay rose faster than prices, and a day of work bought over three quarters more at the end than at the start.**

High inflation did a great deal less harm to somebody who lived off a wage than the slow rise under the Tudors had done.

The difference lies in what there was to share. Between 1963 and 1982 the British economy produced far more per person, while the population grew very little, and wage earners, many of them organised in unions, could claim their part. The labourers of the sixteenth century had nothing extra to claim and little to bargain with. That is my reading of the two periods, as the data only shows the outcome.

So when prices rise, the rate of inflation says rather little about who pays for it. I would put pay next to it, and then the number of people looking for work and what each of them produces. Had pay in England kept up, the price revolution would have cost its labourers very little.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1450 to 1700 for England and 1963 to 1982 for the United Kingdom, with the full real wage series (1209 to 2016) for the lowest values and the year of recovery. The long price index uses the same dataset up to 2016 and the United Kingdom's consumer prices in the Global Macro Database from 2017 to 2025. The purchasing power of £100 uses the same consumer price index through the Global Macro Database.

**How the series is built:** the consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Real GDP is rebuilt per sector from manorial, tithe, trade and probate records. Coin in circulation is the estimate of Nuno Palma, the face value of the gold and silver coin in the country, built from mint output and benchmark counts. Population is interpolated between benchmark years before 1541.

**What I did to it:** I indexed every series to its average of 1450 to 1499, the half century before prices started to rise, and compared it with averages of ten years, because single years move with the harvest. The yearly rate of 1.1% spreads the rise to the 1640s over 150 years. Velocity is nominal GDP divided by the coin in circulation. To bring the price index to 2025, I continued the value of 2016 with the yearly changes of the Global Macro Database. For the debasement I set 1543 to 100 and for the later comparison 1963, the year from which prices rose 5.4 times up to 1982. The silver content of the coinage and the mining output are quoted from Munro's papers and are not in the dataset.

**Limits:** all figures before 1700 are reconstructions, and the coin stock is the weakest of them. It leaves out credit, such as bills and sales on account, which grew in this period and would show up here as higher velocity. The real wage is that of a labourer paid by the day and assumes the same number of working days in every year. The data covers England, while prices rose all over Europe. With the 1630s as the end point, prices are 5.2 times their level of 1450 to 1499 and the real wage is 52% lower.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** N. J. Mayhew, "[Population, money supply, and the velocity of circulation in England, 1300-1700](https://www.jstor.org/stable/2598402){:target="_blank"}" (Economic History Review, 1995), which sets money against population for the whole period. Nuno Palma, "[Reconstruction of money supply over the long run: the case of England, 1270-1870](https://ideas.repec.org/a/bla/ehsrev/v71y2018i2p373-392.html){:target="_blank"}" (Economic History Review, 2018), the source of the coin series. John Munro, "[The Monetary Origins of the 'Price Revolution': South German Silver Mining, Merchant-Banking, and Venetian Commerce, 1470-1540](https://www.economics.utoronto.ca/workingPapers/UT-ECIPA-MUNRO-99-02.pdf){:target="_blank"}" (University of Toronto working paper, 1999, revised 2003), on the silver that came before the American mines. Jack Goldstone, "[Urbanization and Inflation: Lessons from the English Price Revolution of the Sixteenth and Seventeenth Centuries](https://www.jstor.org/stable/2779085){:target="_blank"}" (American Journal of Sociology, 1984), for the view that population and towns raised velocity.

{% include ft-charts-script.html %}
