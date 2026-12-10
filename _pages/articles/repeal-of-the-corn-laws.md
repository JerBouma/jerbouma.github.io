---
title: "The Repeal of the Corn Laws: Effects on Prices and Wages"
seo_title: "Repeal of the Corn Laws: Effects on Prices and Wages"
date: 2027-08-03 15:00:00 +0200
last_modified_at: 2026-12-10
permalink: /articles/repeal-of-the-corn-laws
excerpt: "Twenty-five years after Britain repealed the Corn Laws in 1846, wheat cost 54s 8d a quarter, one penny less than before. Import volumes had tripled and the real wage was 13.6% higher."
description: "The effects of the repeal of the Corn Laws in 1846: wheat cost one penny less 25 years later, consumer prices were 14.9% higher, import volumes tripled and real wages rose 13.6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Free trade in grain was sold to British workers as cheap bread. The bread took a generation to get cheaper, and by then cheap shipping was the cause."
key_points:
  - "British wheat averaged 54s 8d a quarter between 1866 and 1870, against 54s 9d in the five years before the repeal of 1846, and consumer prices were 14.9% higher."
  - "Import volumes tripled over those 25 years and the real wage rose 13.6%, because earnings per head went up 30.6%."
  - "Prices fell after 1873, when cheap grain arrived from overseas: import prices dropped 40.0% by 1896 and the real wage rose 40.0%."
cover:
  image: /assets/images/articles/repeal-of-the-corn-laws/cover.jpg
  alt: "Reapers cut and bind sheaves of wheat on a sloping field under tall trees and a sky of heavy clouds, in an oil painting by John Linnell from about 1860."
  credit: "Wheat, John Linnell, about 1860, National Gallery of Victoria, Melbourne, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:John_Linnell_-_Wheat_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "John Linnell"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 1866 and 1870 a quarter of British wheat cost 54 shillings and 8 pence on average. In the five years before the Corn Laws were repealed on 26 June 1846, it had cost 54 shillings and 9 pence.

What did the repeal of the Corn Laws do to prices and wages? For the price of bread it did very little for a generation, and consumer prices in the late 1860s were 14.9% above their level before repeal. The change was in the quantity: import volumes tripled in 25 years and the real wage rose 13.6%, on higher pay. A tariff is only one of the things that hold a price up, so removing it can change how much is traded long before it changes what the buyer pays. I follow prices, trade and wages from 1830 to 1870 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and then the fall in prices between 1873 and 1896.

## Prices Were 14.9% Higher 25 Years After Repeal

The Corn Law of 1815 kept foreign wheat out of Britain as long as the home price was below 80 shillings a quarter, and from 1828 a sliding scale replaced that with a duty that went down as the price went up. The Anti-Corn Law League, founded in 1838, campaigned against it with the promise of cheaper bread. After the potato crop failed in 1845 the prime minister, Robert Peel, gave in. The House of Commons passed his bill on 15 May 1846 by 327 votes to 229. The duties were cut at once, and from 1 February 1849 only a fixed duty of 1 shilling a quarter was left, which stayed until 1 June 1869.

Consumer prices before and after, with the average of the five years before repeal at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Wholesale/producer price index"]
)

# as an index with the average of 1841 to 1845, the five years before repeal, at 100
prices = data / data.loc["1841":"1845"].mean() * 100
prices = prices.loc["1830":"1870"]

# the average of 1866 to 1870, and the years after repeal with prices under the base
late_1860s = prices.loc["1866":"1870"].mean()
below_base = prices["Consumer price index"].loc["1846":"1870"]
below_base = below_base[below_base < 100]
```
{% endcapture %}
{% include ft-chart.html id="cl-prices" src="/assets/data/article-charts.json" label="Consumer and wholesale prices in the United Kingdom, 1830 to 1870" code=code_prices mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index and the wholesale price index of the United Kingdom develop from 1830 to 1870, as an index with the average of 1841 to 1845 at 100?" %}

**Consumer prices averaged 114.9 between 1866 and 1870, which is 14.9% above the five years before repeal.** Of the 25 years from 1846 to 1870, only the four from 1849 to 1852 came in under the base.

The price of wheat itself moved the same way. In the yearly averages that W. H. R. Curtler reprints in his [history of English agriculture](https://www.gutenberg.org/files/16594/16594-h/16594-h.htm){:target="_blank"}, wheat fell to 38 shillings and 6 pence in 1851, which looked like the cheap bread that had been promised. Then the Crimean War cut off Russian grain and the price went to 74 shillings and 8 pence in 1855, higher than in any year of the 1840s. Over the whole of 1846 to 1870 the average was 52 shillings and 8 pence, two shillings under that of the five years before repeal.

Two things explain why so little happened. The economic historian Paul Sharp [shows](https://www.economics.ku.dk/research/publications/wp/2006/0614.pdf){:target="_blank"} that the law protected less than its duty table suggests, because merchants kept foreign wheat in bonded warehouses and released it when the duty was at its lowest. In one stretch of 1838 that he documents, 96.6% of the wheat released paid 1 shilling a quarter. Next to that, there was no large store of cheap grain abroad waiting to come in. Until 1846, Curtler writes, Germany supplied more than half of Britain's imported wheat and the United States hardly any.

## Import Volumes Tripled

The repeal shows up in the quantities. A volume index measures how much was traded with the price changes taken out. Import and export volumes on the same base:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Import volumes", "Export volumes", "Population (GB+NI)"]
)
data = data.drop(columns=[column for column in data.columns if "growth rate" in column])

# growth of import volumes per year in the 25 years before and after 1845
before = (data["Import volumes"].loc["1845"] / data["Import volumes"].loc["1820"]) ** (1 / 25) - 1
after = (data["Import volumes"].loc["1870"] / data["Import volumes"].loc["1845"]) ** (1 / 25) - 1

# as an index with the average of 1841 to 1845 at 100
trade = data / data.loc["1841":"1845"].mean() * 100
trade = trade.loc["1830":"1870"]
late_1860s = trade.loc["1866":"1870"].mean()
```
{% endcapture %}
{% include ft-chart.html id="cl-trade" src="/assets/data/article-charts.json" label="Import and export volumes of the United Kingdom, 1830 to 1870" code=code_trade mcp="How did the import volumes and export volumes of the United Kingdom change between 1830 and 1870 in the Bank of England's millennium of macroeconomic data, as an index with the average of 1841 to 1845 at 100?" %}

**Import volumes averaged 308.5 between 1866 and 1870, three times the level of the five years before repeal.** The population grew 29.0% in the same years, so imports per head more than doubled. For wheat and flour alone, Curtler gives an average of 2.2 million quarters a year from 1837 to 1846 and 4.4 million from 1848 to 1853.

Seen that way, a flat price is a result. Britain had about 6 million more people to feed in the late 1860s than in the early 1840s, and they ate bread that cost what it had cost before. What the price would have been with the ports closed cannot be read from the data. With that many more mouths and the same fields, my reading is that it would have been a good deal higher.

Exports went up even more, to 333.5. That was the other half of the League's argument, which came from the cotton manufacturers of Manchester: a country that is allowed to sell its grain in Britain has the money to buy British cloth. Trade answering to an opening before prices do is a pattern that returned much later, when [China's exports rose to 36% of GDP after its WTO entry](/articles/china-wto-accession).

A note of caution is due here. Trade was growing fast before 1846 as well: import volumes rose 3.8% a year between 1820 and 1845 and 4.4% a year between 1845 and 1870. The railways and the steamship were at work in the same decades, so the repeal accounts for part of the tripling, and the series cannot say which part.

## Britain Paid More for What It Bought

Opening a market of that size also moved the price abroad. The terms of trade are export prices divided by import prices, so a fall means that a given amount of exports pays for fewer imports. The first tab has the ratio, the second its two parts:

{% capture code_terms %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Terms of Trade", "Import prices", "Export prices"]
)

# as an index with the average of 1841 to 1845 at 100
terms = data / data.loc["1841":"1845"].mean() * 100
terms = terms.loc["1830":"1870"]

# five-year averages after repeal
late_1850s = terms.loc["1856":"1860"].mean()
late_1860s = terms.loc["1866":"1870"].mean()
```
{% endcapture %}
{% include ft-chart.html id="cl-terms" src="/assets/data/article-charts.json" label="Terms of trade, import prices and export prices of the United Kingdom, 1830 to 1870" code=code_terms mcp="What happened to the terms of trade, import prices and export prices of the United Kingdom between 1830 and 1870 according to the Bank of England's millennium of macroeconomic data, as an index with the average of 1841 to 1845 at 100?" %}

**Between 1856 and 1860 the terms of trade averaged 87.0, which is 13.0% below the five years before repeal.** Import prices were 14.9% higher by then, while export prices were back where they had started, at 99.9.

This is what trade theory expects of a large buyer. Part of a tariff is paid by the foreign seller, who has to accept a lower price to get into the market. Take the tariff away and that seller's price goes up, so the gain of the repeal is shared with the farmers abroad. The higher import prices of the 1850s fit that, although the data cannot prove it.

Other things raised import prices as well. The Crimean War pushed up import prices in the middle of the 1850s, and the American Civil War did the same for cotton in the 1860s. By the years from 1866 to 1870 the terms of trade were back at 94.8.

## The Real Wage Rose 13.6%, and Pay Did the Work

So the worker did not get cheaper bread. The real consumption wage, which is pay divided by consumer prices, went up all the same. The second tab splits it into earnings per head and prices:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real consumption wages", "Earnings per head", "Consumer price index"]
)

# as an index with the average of 1841 to 1845 at 100
wages = data / data.loc["1841":"1845"].mean() * 100
wages = wages.loc["1830":"1870"]

# five-year averages after repeal
around_1850 = wages.loc["1849":"1852"].mean()
late_1860s = wages.loc["1866":"1870"].mean()
```
{% endcapture %}
{% include ft-chart.html id="cl-wages" src="/assets/data/article-charts.json" label="Real consumption wages, earnings per head and consumer prices in the United Kingdom, 1830 to 1870" code=code_wages mcp="Using the Bank of England's millennium of macroeconomic data, how did real consumption wages, earnings per head and the consumer price index of the United Kingdom change between 1830 and 1870, as an index with the average of 1841 to 1845 at 100?" %}

**The real wage averaged 113.6 between 1866 and 1870, a rise of 13.6% in 25 years.** Earnings per head were 30.6% higher and consumer prices 14.9%, so the whole gain came from pay and prices took part of it back.

For a few years it went the way the League had said it would. Between 1849 and 1852 prices were low, earnings were flat at 100.8 and the real wage averaged 109.1. By 1854 it was back at 100.0. What lasted came later, in the 1860s, with pay rising in an economy that sold three times as much abroad.

The split matters for how the episode is remembered. The repeal is often credited with the higher living standards of the Victorian worker, and the data doesn't contradict that. But the route went through employment and pay in the export industries, which is a slower and less certain route than a lower price in the shop.

## Then and Now: Cheap Bread Came After 1873

The fall in prices that the campaigners had expected did come, a generation late and with a different cause. From the 1870s railways and steamships brought American grain to Europe at an ever lower cost. Prices, wages and import volumes with 1873 at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Import prices",
        "Consumer price index",
        "Wholesale/producer price index",
        "Real consumption wages",
        "Earnings per head",
        "Import volumes",
    ]
)
data = data.drop(columns=[column for column in data.columns if "growth rate" in column])

# as an index with 1873, the year consumer prices reached their high, at 100
later = data / data.loc["1873"] * 100
later = later.loc["1870":"1896"]

# the change between 1873 and 1896
change = later.loc["1896"] / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="cl-then-now" src="/assets/data/article-charts.json" label="Import prices, consumer prices, real wages, earnings and import volumes of the United Kingdom, 1870 to 1896" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did import prices, the consumer price index, real consumption wages, earnings per head and import volumes of the United Kingdom change between 1873 and 1896, as an index with 1873 at 100?" %}

**Import prices fell 40.0% between 1873 and 1896 and consumer prices 23.5%.** Wheat went from 58 shillings and 8 pence a quarter in 1873 to 22 shillings and 10 pence in 1894.

The real wage rose 40.0% while earnings per head went up only 7.2%, so this time nearly all of the gain came from prices.

Kevin O'Rourke, who studied this [grain invasion](https://doi.org/10.1017/S0022050700019537){:target="_blank"}, finds that falling transport costs closed much of the gap between American and British grain prices, and that the cheap grain raised real wages in Britain and lowered rents across Europe. Other countries protected their farmers. Britain kept the rule of 1846: wheat came in free of duty until 1932, apart from a little over a year in 1902 and 1903. The cost fell on the land. Curtler puts the loss of farmers' capital in these years at 30% to 50%, with rents and land values down by a similar share.

The two episodes belong together. The repeal of 1846 decided that foreign grain could come in, and it took a fall in transport costs thirty years later for there to be enough of it to move the price. When a tariff is removed, the first series to watch is therefore the volume of trade. After that come the terms of trade, which show how much of the gain goes abroad, and the split of the real wage into pay and prices. Whether the price in the shop follows depends on how much the rest of the world can supply and on what it costs to ship it.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1830 to 1870 and 1870 to 1896, with 1820 to 1845 for the growth of import volumes before repeal.

**How the series is built:** the consumer price index follows a household basket, and the real consumption wage divides pay by it. Import and export volumes cover all goods. The terms of trade are export prices over import prices.

**What I did to it:** I indexed every series to the average of 1841 to 1845, the five years before the Act of 26 June 1846, and compared that with five-year averages after it, because single years swing with the harvest. For the years after 1873 the base is 1873 itself, the year consumer prices reached their high, and the lines end in 1896, the year of their low. The wheat prices and the quantities of wheat and flour are quoted from Curtler, the dates and duties of the Corn Laws from Sharp, and neither is in the dataset. I averaged Curtler's yearly wheat prices over the same five-year periods.

**Limits:** the data shows what happened after repeal, not what would have happened without it. Import volumes and import prices are those of all goods, not of grain alone. War years (1854 to 1856, 1861 to 1865) and the failed harvests of 1846 and 1847 sit inside the period. With 1845 alone as the base instead of the five-year average, consumer prices in 1870 are 13.1% higher and the real wage 15.7%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Paul Sharp, "[1846 and All That: The Rise and Fall of British Wheat Protection in the Nineteenth Century](https://www.economics.ku.dk/research/publications/wp/2006/0614.pdf){:target="_blank"}" (University of Copenhagen, Discussion Paper 06-14, 2006), on how much protection the Corn Laws gave in each year. Kevin H. O'Rourke, "[The European Grain Invasion, 1870–1913](https://doi.org/10.1017/S0022050700019537){:target="_blank"}" (Journal of Economic History, 1997), on cheap grain, rents and wages after 1870. W. H. R. Curtler, "[A Short History of English Agriculture](https://www.gutenberg.org/files/16594/16594-h/16594-h.htm){:target="_blank"}" (Clarendon Press, 1909), with the yearly corn prices from 1771 to 1907 in its third appendix.

{% include ft-charts-script.html %}
