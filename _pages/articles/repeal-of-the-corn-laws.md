---
title: "The Repeal of the Corn Laws: Effects on Prices and Wages"
seo_title: "Repeal of the Corn Laws: Effects on Prices and Wages"
date: 2029-03-20 15:00:00 +0100
last_modified_at: 2028-03-14
permalink: /articles/repeal-of-the-corn-laws
excerpt: "In 1846 Britain let in foreign grain to give its workers cheap bread. The bread stayed dear for a generation, and the workers gained in another way."
description: "The effects of the repeal of the Corn Laws in 1846: wheat cost one penny less 25 years later, consumer prices were 14.9% higher, import volumes tripled and real wages rose 13.6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1846, with famine in Ireland, Britain opened its ports to foreign grain. The campaigners had promised cheap bread, and what followed was not quite that."
cover:
  image: /assets/images/articles/repeal-of-the-corn-laws/cover.jpg
  alt: "Reapers cut and bind sheaves of wheat on a sloping field under tall trees and a sky of heavy clouds, in an oil painting by John Linnell from about 1860."
  credit: "Wheat, John Linnell, about 1860, National Gallery of Victoria, Melbourne, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:John_Linnell_-_Wheat_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "John Linnell"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1845 a new disease spoiled much of the potato crop in Ireland and across Europe. In Ireland, where the poor depended on the potato, it was the start of a famine. For years the Anti-Corn Law League had argued that the duties on foreign grain kept bread dear for the sake of the landowners. Now the Conservative prime minister, Robert Peel, whose own party stood for those duties, came round to the same view. In the summer of 1846 Parliament repealed the Corn Laws, as the laws setting those duties were known. This is the story of what free trade in grain did for the British worker it was meant to help.

## Foreign Wheat Kept Out at the Ports

The Corn Law of 1815 was passed in the year of Waterloo, when the wars with France ended and the price of wheat had started to fall. It kept foreign wheat out of the country until the home price was very high, and English farmers still went through twenty years of hard times.[^curtler] The historian C. R. Fay later called it the one serious break in centuries of corn-law policy, and it met protests from the start.[^sharp] In 1828 a sliding scale took its place, with a duty that went down as the price of wheat went up.

When prices rose again at the end of the 1830s, a group of Manchester merchants and manufacturers founded the League, led by Richard Cobden and John Bright. Their promise was cheap bread, and next to that a bigger market for their cloth: a country that could sell its grain in Britain would have the money to buy British goods. After the famine began Peel gave in. The duties were cut at once, and from 1849 only a small fixed duty of a shilling on each quarter of wheat, an old measure of grain, was left, which was dropped in 1869.

In the shops, the change the League had promised was slow to come:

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

**A generation after repeal, the British household paid more for its basket than before it.**

Consumer prices in the late 1860s were about a seventh higher than in the five years before 1846, and a quarter of wheat cost almost to the penny what it had cost then. For a few years it looked as if the League had been right, since wheat was cheap around 1851. Then the Crimean War, in which Britain and France fought Russia, cut off Russian grain, and by the middle of the 1850s wheat was dearer than in any year of the 1840s.

## Why Bread Stayed Dear

**The law had been worked around for years, and there was little cheap grain abroad to bring in.**

The Corn Laws had protected less than their tables of duties suggest. Foreign wheat could be landed and kept in bonded warehouses, where no duty was due until it was taken out, and merchants released it when the duty was at its lowest. The economic historian Paul Sharp shows that in one stretch of 1838 nearly all the wheat that came out of bond paid only the lowest duty of a shilling.[^sharp] Removing a law that had already been worked around could only lower the price so far.

Next to that, there was no large store of cheap grain abroad waiting to come in. Until 1846, according to the agricultural historian W. H. R. Curtler, Germany supplied more than half of the wheat Britain imported and the United States hardly any.[^curtler] The countries that would later send Britain most of its wheat were hardly in the trade yet.

## The Ports Filled Up

Where the repeal does show up is in how much came in. Britain bought ever more from abroad, and sold more in return:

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

# imports as a share of GDP up to 2025, from the Global Macro Database
recent = Economics(start_date="1800-01-01", end_date="2025-12-31")
share = recent.get_imports_to_gdp_ratio(countries="United Kingdom")["United Kingdom"].astype(float)
share.index = share.index.astype(str)
share = share.loc["1830":"2025"]
before_repeal = share.loc["1841":"1845"].mean()
share_2025 = share.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="cl-trade" src="/assets/data/article-charts.json" label="Import and export volumes of the United Kingdom, 1830 to 1870, and imports as a share of GDP, 1830 to 2025" code=code_trade mcp="How did the import volumes and export volumes of the United Kingdom change between 1830 and 1870 in the Bank of England's millennium of macroeconomic data, as an index with the average of 1841 to 1845 at 100? And what were imports as a share of GDP of the United Kingdom from 1830 to 2025 according to the Global Macro Database?" %}

**In the 25 years after repeal the volume of goods Britain imported tripled.**

In the same years the population grew by about six million, so imports per head more than doubled. Seen that way, a price that held still is a result in itself. Far more people now had to be fed from the same English fields. What the price would have been with the ports closed cannot be read from the data, but my reading is that it would have been a good deal higher.

Exports grew even faster, which was the other half of the League's argument. A note of caution is due here, though. Trade was growing quickly before 1846 as well, and the railways and the steamship were at work in the same decades, so the repeal accounts for part of the tripling and the data cannot say which part. Trade responding to an opening long before prices do is a pattern that returned much later, when [China joined the WTO](/articles/china-wto-accession).

Britain stayed an open economy after that. Before repeal imports were worth about 15% of everything the country earned, and by the late 1860s almost twice that. The share dropped back in the 1930s, when the depression came and Britain gave up free trade, and in 2025 imports were 32% of GDP, not far from the level the Victorians reached within a generation of 1846.

## Some of the Gain Went Abroad

Opening a market as large as Britain's also changed what the rest of the world could ask for its goods. The terms of trade, export prices divided by import prices, say how much a country can buy abroad with what it sells. By the late 1850s Britain was paying more for what it bought, while its own goods had not become dearer:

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

**By the late 1850s a given amount of British exports paid for about an eighth less in imports than before repeal.**

This is what trade theory expects of a large buyer. Part of a duty is paid by the foreign seller, who accepts a lower price to get into the market. Take the duty away and that seller can ask more, so the gain is shared with farmers abroad. The higher import prices of the 1850s fit that, although the data cannot prove it. War played its part as well: the Crimean War in the 1850s, and in the 1860s the American Civil War, which made cotton far dearer.

## The Worker Gained Through Pay

Workers did end up better off all the same, because a factory hand or a labourer earned more than before:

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

**The real wage, which is pay divided by prices, rose about an eighth in the 25 years after repeal, and all of that came from higher pay.**

Earnings per head rose by about a third, and higher prices took part of that back. For a few years around 1850, low prices lifted the real wage, as the League had said they would, but by the middle of the 1850s that gain was gone. The gain that lasted came in the 1860s, with pay rising in an economy that sold far more abroad.

The repeal is often credited with the higher living standards of the Victorian worker, and the data doesn't contradict that. The route went through jobs and pay in the export industries, though, which is slower and less certain than a lower price in the shop.

## Then and Now: Cheap Bread Came From America

Cheap bread came a generation late, and for a different reason. In 1873 a financial crash in Vienna and New York came at the start of two decades of falling prices across Europe and America. In the same years railways opened up the American prairies and steamships carried their grain across the Atlantic at an ever lower cost. Prices fell and wages bought more:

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

**Between 1873 and 1896 the price of what Britain imported fell by two fifths, and the real wage rose by the same share.**

This time nearly all of the gain came from lower prices, since pay hardly rose. The economic historian Kevin O'Rourke, who studied this "grain invasion", finds that cheaper transport closed much of the gap between American and British grain prices, and that the cheap grain raised real wages in Britain and lowered rents across Europe.[^orourke] Other European countries put up duties to protect their farmers. Britain kept the choice it had made in 1846, and wheat came in duty-free until the Wheat Act of 1932, apart from a short duty during the Boer War.[^sharp] The cost fell on the land: Curtler puts the loss of British farmers' capital in these years at between 30% and 50%.[^curtler]

The two episodes belong together. The repeal decided that foreign grain could come in, and it took a fall in shipping costs thirty years later for there to be enough of it to move the price. When a country removes a tariff, I would watch the volume of trade first, then the terms of trade, which show how much of the gain goes abroad, and then whether a rise in the real wage comes from pay or from prices. Whether the price in the shop follows depends on how much the rest of the world can supply, and on what it costs to bring it in.


[^sharp]: [Paul Sharp, "1846 and All That: The Rise and Fall of British Wheat Protection in the Nineteenth Century", University of Copenhagen, 2006](https://www.economics.ku.dk/research/publications/wp/2006/0614.pdf){:target="_blank"}
[^curtler]: [W. H. R. Curtler, "A Short History of English Agriculture", Clarendon Press, 1909](https://www.gutenberg.org/files/16594/16594-h/16594-h.htm){:target="_blank"}
[^orourke]: [Kevin H. O'Rourke, "The European Grain Invasion, 1870–1913", Journal of Economic History, 1997](https://doi.org/10.1017/S0022050700019537){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1830 to 1870 and 1870 to 1896, with 1820 to 1845 for the growth of import volumes before repeal. Imports as a share of GDP, 1830 to 2025, from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} of Müller, Xu, Lehbib and Chen (2025).

**How the series is built:** the consumer price index follows a household basket, and the real consumption wage divides pay by it. Import and export volumes cover all goods. The terms of trade are export prices over import prices. The import share of GDP is at current prices.

**What I did to it:** I indexed every series to the average of 1841 to 1845, the five years before the Act of 26 June 1846, and compared that with five-year averages after it, because single years swing with the harvest. The import share of GDP is shown as it is, from 1830 to 2025, the latest year in the database. For the years after 1873 the base is 1873 itself, the year consumer prices reached their high, and the lines end in 1896, the year of their low. The wheat prices and the quantities of wheat and flour are quoted from Curtler, the dates and duties of the Corn Laws from Sharp, and neither is in the dataset. I averaged Curtler's yearly wheat prices over the same five-year periods; they are in the notes of the price charts.

**Limits:** the data shows what happened after repeal, not what would have happened without it. Import volumes and import prices are those of all goods, not of grain alone. War years (1854 to 1856, 1861 to 1865) and the failed harvests of 1846 and 1847 sit inside the period. With 1845 alone as the base instead of the five-year average, consumer prices in 1870 are 13.1% higher and the real wage 15.7%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Paul Sharp, "[1846 and All That: The Rise and Fall of British Wheat Protection in the Nineteenth Century](https://www.economics.ku.dk/research/publications/wp/2006/0614.pdf){:target="_blank"}" (University of Copenhagen, Discussion Paper 06-14, 2006), on how much protection the Corn Laws gave in each year. Kevin H. O'Rourke, "[The European Grain Invasion, 1870–1913](https://doi.org/10.1017/S0022050700019537){:target="_blank"}" (Journal of Economic History, 1997), on cheap grain, rents and wages after 1870. W. H. R. Curtler, "[A Short History of English Agriculture](https://www.gutenberg.org/files/16594/16594-h/16594-h.htm){:target="_blank"}" (Clarendon Press, 1909), with the yearly corn prices from 1771 to 1907 in its third appendix.

{% include ft-charts-script.html %}
