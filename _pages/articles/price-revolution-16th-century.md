---
title: "The Price Revolution: Why English Prices Rose Fivefold"
seo_title: "Price Revolution of the 16th Century: Causes and Effects"
date: 2027-03-02 15:00:00 +0100
last_modified_at: 2027-03-02
permalink: /articles/price-revolution-16th-century
excerpt: "By the 1640s consumer prices in England were 5.4 times as high as in the second half of the fifteenth century. That is 1.1% a year, and it was enough to halve the real wage."
description: "The price revolution of the 16th century in England: prices rose 5.4 times between 1500 and 1650, the coin stock 14 times, and the real wage of a labourer halved."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a century and a half prices in England rose by about 1% a year, which nobody alive had seen before. The Bank of England's millennium of data shows where the money came from and who paid for it."
key_points:
  - "Consumer prices in England averaged 5.4 times as much in the 1640s as between 1450 and 1499, a rise of 1.1% a year over 150 years."
  - "Earnings per head rose 2.7 times over the same period, so the real wage of a labourer halved, and it did not return to its fifteenth-century average until 1865."
  - "The coin in circulation grew 13.9 times and output 2.5 times. The fastest decade, the 1550s at 4.3% a year, followed the debasement of the English coinage and not the silver of the Americas."
cover:
  image: /assets/images/articles/price-revolution-16th-century/cover.jpg
  alt: "A man in a dark fur-trimmed coat weighs gold coins on a small balance at a green table, while his wife in a red dress looks up from an illuminated book to watch."
  credit: "Quentin Matsys, The Moneylender and His Wife, 1514, Musée du Louvre, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Massysm_Quentin_—_The_Moneylender_and_his_Wife_—_1514.jpg"
  position: "50% 45%"
  creator: "Quentin Matsys"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the 1640s, consumer prices in England were on average 5.4 times as high as in the second half of the fifteenth century. Spread over 150 years that is a rise of 1.1% a year, which is below the 2% that central banks would later take as their target.

Why did prices rise several-fold in a country that had known stable prices for a century? The coin in circulation grew 13.9 times while the economy produced 2.5 times as much, and pay did not keep up: earnings rose 2.7 times, so the real wage of a labourer halved. Historians call it the price revolution, and it shows what slow inflation does when it lasts for generations and pay rises half as much. I follow England from 1450 to 1700 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and set it next to the United Kingdom between 1963 and 1982.

## Prices Rose 5.4 Times, at 1.1% a Year

Between 1450 and 1509 the price level hardly moved. The consumer price index is the price of a household's basket, most of it food, and with the average of 1450 to 1499 at 100 every decade up to the 1500s averaged between 97 and 106. The second tab runs the same index to 2025, the third has the yearly rate at which each decade's average changed on the decade before it, and the fourth what £100 of 1500 bought:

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

**In the 1640s the index averaged 537, which is 5.4 times its level of 1450 to 1499 and a rise of 1.1% a year.** That sounds slow, but a pound lost value in every generation, and by 1650 £100 bought what £14.93 had bought in 1500.

The rise came in steps. Prices rose 1.6% a year in the 1520s, 4.3% a year in the 1550s and 2.5% a year in the 1590s, and in between there were decades in which they hardly moved.

After the 1640s the rise stopped. Between 1650 and 1699 the index averaged 528, slightly below the 537 of the 1640s.

Prices also rose little in the two centuries that followed. In 1914 the index stood at 868, which is a rise of 0.2% a year since the 1640s. Most of the increase came later, at 4.3% a year from 1914, and in 2025 consumer prices were 942 times as high as in the second half of the fifteenth century.

In the sixteenth century people noticed the rise and looked for somebody to blame, such as landlords, grain hoarders and merchants who exported too much. In 1568 the French jurist [Jean Bodin](https://plato.stanford.edu/entries/bodin/){:target="_blank"} gave the answer that economists would repeat for centuries, which is that the main cause of the high prices was the abundance of gold and silver.

## Pay Rose 2.7 Times, so the Real Wage Halved

What the higher prices did to a household depends on its pay. The real consumption wage is the day wage of a labourer divided by the price of the basket, so it says what a day of work bought. The second tab splits it into earnings per head and consumer prices, and the third has the population:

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

Pay did rise, only far less than prices. In the 1640s earnings per head averaged 267 and prices 537, both against 100 for 1450 to 1499.

**That left the real wage at 50 in the 1640s, half of what a day of work had bought in the second half of the fifteenth century.** The worst single year was 1597, after a run of bad harvests, at 40. That is the lowest value in the data after 1350, the years in which [the Black Death made labour scarce and doubled English real wages](/articles/black-death-economic-effects). The growth of the population took that gain away again. The loss was also not made up when prices stopped rising. The real wage first came back above its average of 1450 to 1499 in 1865.

Why did pay lag for so long? My reading is that there were simply many more workers. England had 2.20 million people in 1500 and 5.31 million in 1650, and total output grew about as fast as the population, so real GDP per head in the 1640s was 2.5% below its level of 1450 to 1499. With more hands on the same land, food became expensive and labour cheap. The law pushed in the same direction, because the Statute of Artificers of 1563 had the justices of the peace [assess wages](https://www.cambridge.org/core/books/publications-of-the-bedfordshire-historical-record-society/bedfordshire-wage-assessment-of-1684/26809A921900BAF4F98803B479C28790){:target="_blank"}, and what they set were maximum wages.

## The Coin Stock Grew 13.9 Times

Bodin's answer can be checked with the equation of exchange: the stock of money times the number of times it is spent in a year, its velocity, equals the price level times real output. If the money stock grows faster than output and velocity stays the same, prices rise by the difference. Coin in circulation, real GDP and the GDP deflator, which is the price of everything produced, on a logarithmic scale:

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

**Between the average of 1450 to 1499 and the 1640s the coin in circulation grew 13.9 times and real GDP 2.5 times.** With an unchanged velocity that gives a price level 5.5 times as high.

The deflator rose 4.4 times, because velocity fell from 4.9 to 3.8. On these numbers there was more than enough new money to explain the whole rise in prices.

The result depends on the last decade, though. The coin stock in the data grows by two thirds between the 1630s and the 1640s, when the mint was very busy. Up to the 1630s coin had grown 8.2 times and output 2.4 times, which gives prices 3.5 times as high where the deflator shows 4.3 times. Coin explains most of the rise in either case, and how much is left for other causes depends on an estimate that is rough.

Much of the new silver came from the Americas. The Spanish started mining the silver mountain of Potosí, in what was then Peru, in 1545, and the silver that reached Seville was spent across Europe. England earned its share through trade, mostly by selling cloth abroad.

## The Fastest Decade Came From the English Mint

The timing fits American silver less well than the totals do. Prices were already rising in the 1520s, a generation before Potosí, and the fastest decade of the whole period was the 1550s. Coin in circulation and consumer prices around those years, with 1543 at 100:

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

Between 1544 and 1551 Henry VIII and the government of his son Edward VI paid for their wars by striking more coins out of the same silver. The silver content of the coinage was cut in steps from 92.5% to 25% in April 1551, and the Crown kept the difference. Historians call it the [Great Debasement](https://www.royalmint.com/collect/coin-history-and-tradition/debasement-and-tudor-coinage/){:target="_blank"}.

**The face value of the coin in circulation went from 100 in 1543 to 198 in 1550, and consumer prices stood at 168 in 1551.**

Output hardly grew in those years, so the new coins could only go into prices. Between the 1540s and the 1550s the coin stock grew 45% and the deflator 47%, with real GDP 1% higher. The author of "[A Discourse of the Common Weal of this Realm of England](https://www.cai.cam.ac.uk/library/featured-books/commons-and-commonweal){:target="_blank"}", written in 1549 and attributed to Sir Thomas Smith, already blamed the coin.

The earlier rise has a European cause as well. The silver mines of central Europe, in the Tyrol, Saxony and Bohemia, produced more than four times as much a year in the late 1530s as in the early 1470s, according to the economic historian John Munro, and the English coin stock of the 1510s was already 53% above its average of 1450 to 1499. American silver carried the rise after 1560, once Elizabeth I had called in the debased coins, from November of that year, and struck them again at the old standard.

## Then and Now: The Same Rise in 19 Years, With Pay Ahead of Prices

The dataset has a second period in which prices rose 5.4 times, and it took a fraction of the time. Earnings per head and consumer prices in the United Kingdom between 1963 and 1982, with 1963 at 100, and the real wage on the second tab:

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

Consumer prices in 1982 were 5.4 times those of 1963. That is 9.3% a year for 19 years, against 1.1% a year for 150.

**Earnings per head rose 9.6 times in those 19 years, so the real wage ended 78% higher, where it had halved in the price revolution.** The much faster inflation did far less harm to people who lived off their pay.

The difference lies in what happened to output per person. Between 1963 and 1982 real GDP per head of the United Kingdom grew 48% and the population 5%, so there was more to share out and wage earners, many of them organised in unions, could claim it. Between 1500 and 1650 the population more than doubled and output per head stood still. That is my reading of the two periods, as the data only shows the outcome.

For anyone who looks at a period of inflation, the rate therefore says little about who pays for it. A rate as low as 1.1% a year halved the real wage because it lasted for five generations and pay rose half as much. The series to put next to the price index are earnings per head, the growth of the labour force and output per person. Had English pay kept up with prices, labourers would have lost little from the price revolution.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1450 to 1700 for England and 1963 to 1982 for the United Kingdom, with the full real wage series (1209 to 2016) for the lowest values and the year of recovery. The long price index uses the same dataset up to 2016 and the United Kingdom's consumer prices in the Global Macro Database from 2017 to 2025. The purchasing power of £100 uses the same consumer price index through the Global Macro Database.

**How the series is built:** the consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Real GDP is rebuilt per sector from manorial, tithe, trade and probate records. Coin in circulation is the estimate of Nuno Palma, the face value of the gold and silver coin in the country, built from mint output and benchmark counts. Population is interpolated between benchmark years before 1541.

**What I did to it:** I indexed every series to its average of 1450 to 1499, the half century before prices started to rise, and compared it with averages of ten years, because single years move with the harvest. The yearly rate of 1.1% spreads the rise to the 1640s over 150 years. Velocity is nominal GDP divided by the coin in circulation. To bring the price index to 2025, I continued the value of 2016 with the yearly changes of the Global Macro Database. For the debasement I set 1543 to 100 and for the later comparison 1963, the year from which prices rose 5.4 times up to 1982. The silver content of the coinage and the mining output are quoted from Munro's papers and are not in the dataset.

**Limits:** all figures before 1700 are reconstructions, and the coin stock is the weakest of them. It leaves out credit, such as bills and sales on account, which grew in this period and would show up here as higher velocity. The real wage is that of a labourer paid by the day and assumes the same number of working days in every year. The data covers England, while prices rose all over Europe. With the 1630s as the end point, prices are 5.2 times their level of 1450 to 1499 and the real wage is 52% lower.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** N. J. Mayhew, "[Population, money supply, and the velocity of circulation in England, 1300-1700](https://www.jstor.org/stable/2598402){:target="_blank"}" (Economic History Review, 1995), which sets money against population for the whole period. Nuno Palma, "[Reconstruction of money supply over the long run: the case of England, 1270-1870](https://ideas.repec.org/a/bla/ehsrev/v71y2018i2p373-392.html){:target="_blank"}" (Economic History Review, 2018), the source of the coin series. John Munro, "[The Monetary Origins of the 'Price Revolution': South German Silver Mining, Merchant-Banking, and Venetian Commerce, 1470-1540](https://www.economics.utoronto.ca/workingPapers/UT-ECIPA-MUNRO-99-02.pdf){:target="_blank"}" (University of Toronto working paper, 1999, revised 2003), on the silver that came before the American mines. Jack Goldstone, "[Urbanization and Inflation: Lessons from the English Price Revolution of the Sixteenth and Seventeenth Centuries](https://www.jstor.org/stable/2779085){:target="_blank"}" (American Journal of Sociology, 1984), for the view that population and towns raised velocity.

{% include ft-charts-script.html %}
