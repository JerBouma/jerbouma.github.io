---
title: "The Gold Rushes of 1848 and 1851: What They Did to Prices"
seo_title: "Gold Rush Inflation: Prices in Britain and America, 1850s"
date: 2034-06-13 15:00:00 +0200
last_modified_at: 2034-06-13
permalink: /articles/gold-rush-inflation-1850s
excerpt: "The gold of California and Australia ended 35 years of falling prices in Britain. Consumer prices settled almost a fifth higher, then stopped rising while the economy grew into the new money."
description: "Gold rush inflation in data: after the finds in California and Australia, British consumer prices rose almost a fifth, Australia's nearly doubled and America's rose an eighth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Within four years, gold was found in California and in Australia, and the world dug up more of it than ever before. Under the gold standard that was new money, and people expected prices to rise sharply."
cover:
  image: /assets/images/articles/gold-rush-inflation-1850s/cover.jpg
  alt: "Oil painting of a gold diggings in Victoria in the 1850s, with miners washing gold by a creek, canvas tents and a store flying British and American flags, a valley dug up into heaps of earth and blue mountains behind."
  credit: "Gold diggings, Ararat, Edward Roper, about 1858, State Library of New South Wales, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Edward_Roper_-_Gold_diggings,_Ararat,_1854.jpg"
  position: "50% 60%"
  creator: "Edward Roper"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1848 a carpenter named James Marshall saw flakes of gold in the channel of a sawmill he was building for John Sutter on the American River in California. By the next year tens of thousands of people had sailed or walked there, the forty-niners. In 1851 it happened again on the other side of the world, first near Bathurst in New South Wales and within months at Ballarat and Bendigo in Victoria, where the fields were richer still. In the 1850s the world dug up more than three and a half times as much gold a year as in the 1840s.[^gold]

Did all that gold raise prices in Britain and America? It did, but only once. British consumer prices had drifted down for 35 years after the Napoleonic Wars. The new gold ended that, and prices around 1860 were almost a fifth higher than around 1850, after which they stopped rising. Under the gold standard gold was the money itself, so a flood of new gold worked much like printing money, except that nobody decided how much. I follow it in the Bank of England's millennium dataset and the Global Macro Database, from 1815 to 1875.

## Gold Flowed Into British Pockets

Britain had paid its notes in gold since 1821, and its main coin was the gold sovereign. Diggers in California and Victoria sold their gold to merchants and banks, who shipped most of it to London, the market for gold of the time. There the Royal Mint struck it into sovereigns, and the new coins spread through the banks to shops and wage packets. Within five years Britain had far more coin in use:

{% capture code_coin %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="1870-12-31", rounding=None)

coin = economics.get_millennium_of_macroeconomic_data(series="Coin in circulation outside the Bank of England")
coin.index = coin.index.astype(str)
coin = coin.loc["1840":"1870"]

rise_1851_to_1856 = coin.loc["1856"] / coin.loc["1851"] - 1
```
{% endcapture %}
{% include ft-chart.html id="gw-coin" src="/assets/data/article-charts.json" label="Coin in circulation outside the Bank of England, 1840 to 1870" code=code_coin mcp="How much coin was in circulation outside the Bank of England in each year from 1840 to 1870 according to the Bank of England's millennium of macroeconomic data?" %}

**Coin in circulation in Britain grew by three fifths between 1851 and 1856.**

Many people expected that to end badly for anyone who lived on a fixed sum of gold. In 1859 the French economist Michel Chevalier wrote a book on the probable fall in the value of gold, which Richard Cobden, the free-trade campaigner, translated into English the same year.[^chevalier] He expected gold to lose much of its value against goods, so that lenders, landlords and people with a pension in pounds would lose and debtors would gain.

## Prices Stopped Falling and Rose by Almost a Fifth

For a generation prices in Britain had mostly gone one way. After the wars against Napoleon ended in 1815, the country went back to gold and prices sank, until around 1850 they were more than a quarter below where they had been after Waterloo. Soon after the Australian finds they turned:

{% capture code_uk %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1815-01-01", end_date="2025-12-31", rounding=None)

prices = economics.get_millennium_of_macroeconomic_data(series=["Consumer price index", "Wholesale/producer price index"])
prices.index = prices.index.astype(str)

# set the average of 1845 to 1849, before the gold arrived, to 100
prices = prices / prices.loc["1845":"1849"].mean() * 100
prices = prices.loc["1815":"1875"]
change = prices.loc["1858":"1862"].mean() / prices.loc["1849":"1852"].mean() - 1

# what a wage could buy
wages = economics.get_millennium_of_macroeconomic_data(series="Real consumption wages")
wages.index = wages.index.astype(str)
real_wage_1852_to_1854 = wages.loc["1854"] / wages.loc["1852"] - 1

# Jevons's comparison: 1860 to 1862 against 1845 to 1850
jevons_periods = prices.loc["1860":"1862"].mean() / prices.loc["1845":"1850"].mean() - 1

# the same comparison to 2025, with the Global Macro Database
consumer_prices = economics.get_consumer_price_index(period="yearly")[["United Kingdom", "United States"]]
consumer_prices.index = consumer_prices.index.astype(str)
consumer_prices = consumer_prices / consumer_prices.loc["1845":"1849"].mean() * 100
inflation_2025 = economics.get_inflation_rate(period="yearly")["United Kingdom"]
```
{% endcapture %}
{% include ft-chart.html id="gw-uk" src="/assets/data/article-charts.json" label="Consumer and wholesale prices in Britain, 1815 to 1875, and consumer prices in Britain and the United States, 1845 to 2025" code=code_uk mcp="What were the consumer price index and the wholesale price index of the United Kingdom in each year from 1815 to 1875 according to the Bank of England's millennium of macroeconomic data?" %}

**Consumer prices averaged almost a fifth more in 1858 to 1862 than in 1849 to 1852.**

The peak came in the middle of the decade, when the Crimean War against Russia and a run of poor harvests drove up the price of grain at the same time. Prices fell back after the war and after the [Panic of 1857](/articles/panic-of-1857), but they did not return to their level of before the gold. Wholesale prices, of grain, cotton, iron and coal, rose more than a quarter. Workers felt it first: pay rose more slowly than prices, and what a wage could buy fell by about a tenth between 1852 and 1854. By 1858 it had caught up again.

The question of how much gold had lost in value led William Stanley Jevons, then a young economist in Manchester, to build one of the first price indices. He compared the average prices of a long list of goods in 1860 to 1862 with those of 1845 to 1850. "The lowest estimate of the fall that I arrive at is 9 per cent," he wrote in 1863, adding that "in my own opinion the fall is nearer 15 per cent."[^jevons] That was far less than Chevalier had feared. On the same years, consumer prices in the Bank of England's dataset rose about a tenth and wholesale prices about a fifth, so his estimate sits between the two.

Under gold, a rise of a fifth in a decade was a lot. In the First World War prices rose that much in a single year, and again in 1975, long after Britain left gold for good in 1931. In 2025 British consumer prices were about a hundred times their level of the late 1840s, and they rose 3.4% in that year alone.

## Australia Felt It Far More Than America

The closer to the diggings, the larger the shock. In Victoria whole towns emptied as clerks, sailors and shepherds left for the goldfields, ships lay in Melbourne's bay without crews, and everything that had to be carried to the diggings cost several times its price in the city. Consumer prices in Australia and America, next to Britain, against their level of the years before the Australian finds:

{% capture code_abroad %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1801-01-01", end_date="1860-12-31", rounding=None)

# Australia's consumer price index, and an American price level built from the yearly inflation rates
consumer_prices = economics.get_consumer_price_index(period="yearly")
inflation = economics.get_inflation_rate(period="yearly")
consumer_prices.index = consumer_prices.index.astype(str)
inflation.index = inflation.index.astype(str)

australia = consumer_prices["Australia"]
united_states = (1 + inflation["United States"].loc["1801":]).cumprod()

britain = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
britain.index = britain.index.astype(str)
britain = britain["Consumer price index"]

# the average of 1848 to 1851 is 100
for name, series in [("Australia", australia), ("United States", united_states), ("Britain", britain)]:
    rebased = series / series.loc["1848":"1851"].mean() * 100
    print(name, rebased.loc["1845":"1860"].round(1).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="gw-abroad" src="/assets/data/article-charts.json" label="Consumer prices in Australia, the United States and Britain, 1845 to 1860" code=code_abroad mcp="What were the yearly inflation rates of Australia and the United States in each year from 1845 to 1860 according to the Global Macro Database?" %}

**Prices in Australia almost doubled between 1852 and 1855, while in America they rose by about an eighth.**

Australia's prices came down slowly once the first rush was over and more ships, farms and roads supplied the goldfields, and in 1860 they were still about a third above where they had started. In America, California was a small part of a far larger economy, and much of its gold left the country again to pay for imports from Europe. Its prices peaked in 1857, the year of the panic, and in the three years after it they were less than a tenth above their level of before the Australian finds.

## The Economy Grew Into the New Gold

Why did prices make one step up and then stop, while gold kept coming? Part of the answer is that the economy grew as fast as the gold arrived. The 1850s and 1860s were the years of the railway boom, the steamship and free trade, and every extra sale needed coins and banknotes to pay for it. Coin, output and prices in Britain, against their level of 1851:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1845-01-01", end_date="1875-12-31", rounding=None)

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Coin in circulation outside the Bank of England",
        "Real UK GDP at market prices, geographically-consistent",
        "GDP deflator at market prices",
    ]
)
data.index = data.index.astype(str)

# 1851 is 100
data = data / data.loc["1851"] * 100
data = data.loc["1845":"1875"]
print(data.loc[["1856", "1860", "1870"]].round(0))
```
{% endcapture %}
{% include ft-chart.html id="gw-money" src="/assets/data/article-charts.json" label="Coin in circulation, real GDP and the GDP deflator in Britain, 1845 to 1875, with 1851 at 100" code=code_money mcp="What were the coin in circulation outside the Bank of England, real UK GDP at market prices and the GDP deflator in 1851, 1856, 1860 and 1870 according to the Bank of England's millennium of macroeconomic data?" %}

**By 1870 Britain had more than twice the coin of 1851, and the prices of what it produced were only about a fifth higher.**

Output grew by about three fifths in those years, so most of the new coin paid for more goods, and only a smaller part went into higher prices. Next to that, gold spread over far more than Britain. France used both gold and silver as money, and as gold became cheaper its people paid with gold coins and sold their silver, much of which went to India and China to pay for tea, silk and cotton. That is my reading of why the gold did not do what Chevalier expected: the data shows how much money and output grew, but not where each sovereign went.

## Then and Now: South African Gold Did It Again, More Slowly

The next flood of gold came forty years later. After 1873 prices in Britain and America fell for more than two decades, in what was called the [Long Depression](/articles/long-deflation-1873-1896). Then gold was found on the Witwatersrand in South Africa in 1886, a new process using cyanide got far more gold out of its rock, and in 1896 prospectors struck gold in the Klondike in Canada. By 1913 the world produced more than three times as much gold a year as in 1891.[^gold] British prices after both floods, from a low year:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1801-01-01", end_date="1913-12-31", rounding=None)

prices = economics.get_millennium_of_macroeconomic_data(series="Consumer price index")
prices.index = prices.index.astype(str)
prices = prices["Consumer price index"]

# 100 in 1851 and in 1896, by years from then
from_1851 = [prices.loc[str(1851 + year)] / prices.loc["1851"] * 100 for year in range(18)]
from_1896 = [prices.loc[str(1896 + year)] / prices.loc["1896"] * 100 for year in range(18)]

# American prices from 1896 to 1913, built from the yearly inflation rates
inflation = economics.get_inflation_rate(period="yearly")["United States"]
inflation.index = inflation.index.astype(str)
united_states = (1 + inflation.loc["1801":]).cumprod()
us_1896_to_1913 = united_states.loc["1913"] / united_states.loc["1896"] - 1
```
{% endcapture %}
{% include ft-chart.html id="gw-then" src="/assets/data/article-charts.json" label="Consumer prices in Britain by years from 1851 and from 1896, with both years at 100" code=code_then mcp="What was the consumer price index of the United Kingdom in each year from 1851 to 1868 and from 1896 to 1913 according to the Bank of England's millennium of macroeconomic data?" %}

**From 1896 to 1913 consumer prices rose about 18% in Britain and in America.**

That is about as much as after the first gold rushes, but it took 17 years where the rise of the 1850s came mostly in five. By then the world economy was much larger, and more countries had put their money on gold, so the new gold was spread over far more. In both waves prices went up in a step, and nobody decided how big it would be. That depended on how much gold was dug up and how fast trade grew to take it in. The series that tell how such a wave works out are the growth of money against the growth of real output, and the price indices of the countries that receive the money first.

[^gold]: [Canada Year Book 1939, world production of gold, from the Director of the United States Mint](https://www66.statcan.gc.ca/eng/1939/193904100338_p.%20338.pdf){:target="_blank"}
[^chevalier]: [Michel Chevalier, On the Probable Fall in the Value of Gold, translated by Richard Cobden (Manchester, 1859)](https://archive.org/details/onprobablefallin00chev){:target="_blank"}
[^jevons]: [W. Stanley Jevons, A Serious Fall in the Value of Gold Ascertained (1863), in Investigations in Currency and Finance](https://archive.org/details/investigationsin00jevo){:target="_blank"}

### Data and method

**Source:** British consumer prices, wholesale prices, real wages, coin in circulation, real GDP and the GDP deflator come from the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly. Consumer prices of Australia and the United States, and of Britain after 2016, come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen). World gold production is from the Canada Year Book of 1939.

**How the series is built:** the consumer price indices follow what a household bought, mostly food in the 19th century. Wholesale prices cover goods traded in bulk. Coin in circulation is the coin held outside the Bank of England, mostly gold sovereigns. The GDP deflator is the price of everything the economy produced. The American price level is built from the Global Macro Database's yearly inflation rates.

**What I did to it:** I set the price indices to 100 at the average of 1845 to 1849 for Britain and of 1848 to 1851 for the comparison with Australia and America, the years before the Australian finds. The rise in British prices compares the average of 1858 to 1862 with that of 1849 to 1852, to keep the Crimean War years out. For the money chart and the comparison with 1896, the base is a single year. The comparison with America stops in 1860, before the paper money of the Civil War.

**Limits:** price indices before 1900 are reconstructions by historians from the prices of a limited set of goods, and the Australian one is less certain than the British. The war and the harvests of the 1850s moved prices in the same years as the gold, so the data can't separate the two exactly. The dates and events around the series are not in the datasets. They come from the sources listed at the foot of the page.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** W. Stanley Jevons, "[Investigations in Currency and Finance](https://archive.org/details/investigationsin00jevo){:target="_blank"}" (1884), which collects his papers on the value of gold, including the one of 1863 and its index of prices. Michel Chevalier, "[On the Probable Fall in the Value of Gold](https://archive.org/details/onprobablefallin00chev){:target="_blank"}" (1859), for the fear of the time.

{% include ft-charts-script.html %}
