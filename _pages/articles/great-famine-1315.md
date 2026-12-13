---
title: "The Great Famine of 1315 to 1317: What It Cost England"
seo_title: "Great Famine of 1315: Causes and Economic Effects"
date: 2027-01-19 15:00:00 +0100
last_modified_at: 2027-01-19
permalink: /articles/great-famine-1315
excerpt: "Consumer prices in England rose 41.6% in 1316, after the rain of 1315 ruined two harvests in a row. Pay barely moved, and the real wage fell to the lowest level in eight centuries of data."
description: "The Great Famine of 1315 to 1317 in England: its causes and what it cost. Prices rose 41.6% in 1316, real wages fell by a third and output dropped 15.2% in two years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "It started to rain in the spring of 1315 and two harvests in a row failed. The Bank of England's millennium of data shows what that did to prices, pay and output in an economy that lived off its own grain."
key_points:
  - "Consumer prices in England rose 41.6% in 1316, the highest yearly rate in the Bank of England's data after the 49.7% of 1225."
  - "Earnings rose 2.5% between 1314 and 1316 while prices rose 51.4%, so the real wage fell 32.2%, to the lowest level of the series from 1209 to 2016."
  - "Real GDP fell 15.2% in two years. In 1800 prices rose just as much, by 57.3% in two years, and output grew 7.6%."
cover:
  image: /assets/images/articles/great-famine-1315/cover.jpg
  alt: "Two barefoot men in tunics swing wooden flails at a bound sheaf of grain on the ground, in the margin of a fourteenth-century English manuscript."
  credit: "Two men threshing a sheaf, Luttrell Psalter, c. 1325 to 1335, British Library Add MS 42130, f. 74v, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Two_men_threshing_sheaf_-_Luttrell_Psalter_(c.1325-1335),_f.74v_-_BL_Add_MS_42130.jpg"
  position: "50% 55%"
  creator: "Unknown illuminator, British Library"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1316, consumer prices in England rose 41.6%. In the Bank of England's record of inflation, which starts in 1210 and runs to 2016, only 1225 has a higher rate, at 49.7%.

What does a failed harvest cost an economy that lives off its own grain? In England it took about a third off the real wage and 15.2% off output within two years, and by 1325 the country had 12.2% fewer people. A harvest failure is a supply shock in its plainest form, where the same money chases less food, so it shows what such a shock does when nothing can be brought in from elsewhere. I follow England from 1300 to 1330 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and set it next to the failed harvests of 1799 and 1800.

## Prices Rose 41.6% in One Year

The rain started around Pentecost of 1315, in May, and according to the chroniclers it hardly stopped until the autumn. The grain did not ripen, and the harvest of 1316 was worse. The historian William Chester Jordan describes the same weather across northern Europe. Consumer price inflation is the change of the price of a household's basket on a year earlier, and in England that basket was mostly grain. The second tab has the same series up to 2016, and the third the price level, with the average of 1300 to 1314 at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price inflation", "Consumer price index"]
)
inflation = data["Consumer price inflation"].loc["1300":"2016"]

# the first tab: the famine years
famine = inflation.loc["1300":"1330"]

# the price level as an index with the average of 1300 to 1314 at 100
prices = data["Consumer price index"]
prices = prices / prices.loc["1300":"1314"].mean() * 100
prices = prices.loc["1300":"1330"]

# the highest yearly rates of the whole series
highest = data["Consumer price inflation"].sort_values(ascending=False).head(5)
```
{% endcapture %}
{% include ft-chart.html id="gf-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in England, 1300 to 1330 and 1300 to 2016, and the consumer price index, 1300 to 1330" code=code_prices mcp="What was consumer price inflation in England in each year from 1300 to 2016 according to the Bank of England's millennium of macroeconomic data, which years had the highest inflation, and what was its average from 1946 to 2016?" %}

Between 1300 and 1314 prices moved by 6.8% in an average year, up or down, so a bad year was nothing new. Before 1315 the largest rise of the century was 15.8%, in 1309.

**The 41.6% of 1316 came on top of a rise of 6.9% in 1315, which put prices 51.4% above their level of 1314.** They stayed there in 1317.

Thorold Rogers, who collected the prices in the manorial accounts in the 1860s, found a quarter of wheat at about 5 shillings and 6 pence in 1313 and at about 15 shillings on average in the two famine years, with single sales at 26 shillings and 8 pence. The Crown tried to hold prices down. An ordinance of March 1315 set maximum prices for oxen, cows, sheep, poultry and eggs, and it was withdrawn at the parliament of Lincoln in February 1316, as it had not worked.

No later year in the dataset has a higher rate than 1316, though 1528 comes close at 40.3%. A rise was often followed by a fall for centuries afterwards, and between 1331 and 1900 prices fell in almost half of the years. The last year in which they fell is 1933. From 1946 to 2016 they rose every year, by 5.0% on average, and in 2016, the last year in the dataset, inflation was 0.7%.

## Pay Stood Still, so the Real Wage Fell by a Third

Whether people could eat at those prices depended on their pay. The real consumption wage is the day wage of a labourer divided by the price of the basket, so it says how much food a day of work bought. The second tab splits it into earnings per head and consumer prices, all with 1300 to 1314 at 100:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real consumption wages", "Earnings per head", "Consumer price index"]
)

# the lowest real wages of the whole series, 1209 to 2016
lowest = data["Real consumption wages"].sort_values().head(5)

# as an index with the average of 1300 to 1314 at 100
data = data / data.loc["1300":"1314"].mean() * 100
data = data.loc["1300":"1330"]
```
{% endcapture %}
{% include ft-chart.html id="gf-wages" src="/assets/data/article-charts.json" label="Real consumption wages, earnings per head and consumer prices in England, 1300 to 1330" code=code_wages mcp="Using the Bank of England's millennium of macroeconomic data, how did real consumption wages, earnings per head and the consumer price index of England change between 1300 and 1330, and in which year of the whole series was the real consumption wage lowest?" %}

Between 1314 and 1316, earnings per head rose 2.5% and prices rose 51.4%. Almost the whole fall of the real wage therefore came from prices. With so many people looking for work and food at the same time, there was no reason for an employer to pay more.

**The real wage fell 32.2% in two years, to 65.2 in 1316, the lowest value of the whole series from 1209 to 2016.** The year after, at 69.9, is the second lowest. For a labourer who already spent most of his pay on bread and ale, a third less food per day of work left very little, and that is for those who found work at all.

The fall did not last long. The harvest of 1318 was a good one, prices fell 44.2% between 1317 and 1319, and in 1319 the real wage stood at 118.0, well above where it had been before the rain.

## Output Fell 15.2% in Two Years

Less grain also meant less output, because farming was the largest part of the economy. Real GDP and real GDP per head, with 1300 to 1314 at 100:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Population (England)"]
)
data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]
data = data[["Real GDP of England at market prices", "Real GDP per head"]]

# as an index with the average of 1300 to 1314 at 100
data = data / data.loc["1300":"1314"].mean() * 100
data = data.loc["1300":"1330"]
```
{% endcapture %}
{% include ft-chart.html id="gf-output" src="/assets/data/article-charts.json" label="Real GDP and real GDP per head of England, 1300 to 1330" code=code_output mcp="How did real GDP of England and real GDP divided by the population of England change from 1300 to 1330 in the Bank of England's millennium of macroeconomic data, compared to the average of 1300 to 1314?" %}

**Real GDP fell 10.2% in 1315 and another 5.6% in 1316, which is 15.2% in two years.** With the good harvest of 1318 it was back at 101.4, so the loss of output itself was made up within three years.

A cattle disease that reached England in 1319 did more lasting damage. The historian Philip Slavin estimates that it killed around 62% of the cattle and oxen of England and Wales within two years. Oxen pulled the ploughs, so this took away the means to work the land. In 1321 the harvest failed once more, and real GDP fell 15.4% in that one year, more than in either famine year.

After that, total output and output per person went separate ways. Between 1325 and 1334 real GDP averaged 88.7 and real GDP per head 98.4, so the economy was about a tenth smaller while the people in it produced about as much each as before.

## One in Eight People Gone by 1325

How many died is the least certain number of the famine. The population of England, in millions:

{% capture code_population %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

population = economics.get_millennium_of_macroeconomic_data(series="Population (England)")
population = population.loc["1290":"1348"] / 1000  # in millions
```
{% endcapture %}
{% include ft-chart.html id="gf-population" src="/assets/data/article-charts.json" label="Population of England, 1290 to 1348" code=code_population mcp="How did the population of England change between 1290 and 1348, according to the Bank of England's millennium of macroeconomic data?" %}

**England had 4.69 million people in 1315 and 4.12 million in 1325, a fall of 12.2%, or about one in eight.** The dataset spreads that loss evenly over the ten years.

The manorial records that survive point to the famine years themselves: on several manors of the bishop of Winchester, in Essex and in Halesowen the population fell by 10% to 15% between 1316 and 1318, and no estimate for the whole country exists.

The recovery took a generation. By 1348 the population was back at 4.81 million, about 17% more than in 1325, and in that year the plague arrived. For those who lived, the two disasters ended very differently. After the famine the real wage was back where it started within three years, while [the Black Death doubled English real wages](/articles/black-death-economic-effects) over the century that followed. A famine that takes one in eight people over several years and leaves the survivors short of oxen and seed does not make labour scarce in the way a plague does.

## Then and Now: The Same Price Shock in 1800, Without the Famine

The dataset has a later pair of failed harvests to compare with. In 1799 and 1800 the English harvests were, in the words of the price historian Thomas Tooke, "very deficient", and in March 1801 a quarter of wheat cost 156 shillings on average, about twice its price at the end of that year. Consumer prices, the real wage and real GDP around both episodes, with 1314 and 1798 at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Real consumption wages", "Real GDP of England at market prices"]
)
data.index = data.index.astype(str)


def years_around(series, year, before=2, after=5):
    # the series from two years before to five years after, with the year itself at 100
    window = series.loc[str(year - before) : str(year + after)]
    return pd.Series((window / series.loc[str(year)] * 100).values, index=range(-before, after + 1))


then_now = {
    name: pd.DataFrame({"From 1314": years_around(data[name], 1314), "From 1798": years_around(data[name], 1798)})
    for name in data.columns
}
```
{% endcapture %}
{% include ft-chart.html id="gf-then-now" src="/assets/data/article-charts.json" label="Consumer prices, real wages and real GDP of England around 1315 to 1316 and 1799 to 1800" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, compare the consumer price index, real consumption wages and real GDP of England from 1312 to 1319 with 1796 to 1803, each as an index with 1314 and 1798 at 100." %}

The price shock was about the same size. Prices rose 57.3% between 1798 and 1800, against 51.4% between 1314 and 1316, and the real wage fell 29.5%, against 32.2%.

**Real GDP grew 7.6% between 1798 and 1800, where it had fallen 15.2% between 1314 and 1316.** The population grew as well, by 2.2% in those two years. According to the economic historian Bruce Campbell, who compares both episodes, death rates rose by no more than 8% to 9% in 1800 and 1801.

Three things were different, and how much each one counted is my reading, as the data only shows the outcome. Farming was a smaller part of the economy by 1800, so a bad harvest took less out of total output. Grain could be bought abroad: Tooke gives 1.26 million quarters of wheat and flour imported in the year to September 1800 and 1.42 million in 1801, with Parliament guaranteeing importers a minimum price. And the parishes paid poor relief, which the economic historian George Boyer [puts at](https://eh.net/encyclopedia/english-poor-laws/){:target="_blank"} 1.04 million people in 1802 to 1803, or 11.4% of the population of England and Wales.

Prices rose by about as much from 1798 to 1800 as from 1314 to 1316, and the outcomes were far apart. For a harvest failure, or any other shock to the supply of food, the price therefore only tells you how large the shock is. The series to watch next to it are the real wage of the poorest workers, the volume of imports and what the state spends on relief, as they show how it ends.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1290 to 1348 and 1796 to 1803 for England, with the full length of the inflation series (1210 to 2016) and the real wage series (1209 to 2016) for the rankings.

**How the series is built:** the consumer price index follows a basket of food, fuel and clothing, and the real consumption wage divides the day wage of labourers by it. Real GDP is rebuilt per sector from manorial, tithe and trade records. Population is estimated for benchmark years and interpolated between them.

**What I did to it:** I indexed prices, pay, the real wage and output to the average of 1300 to 1314, the fifteen years before the rain. Real GDP per head is real GDP divided by population. For the comparison with 1800 I set 1314 and 1798 to 100, the last year before prices rose, and took two years before and five years after. The wheat prices, the import figures and the mortality and relief figures are quoted from the works named in the text and are not in the dataset.

**Limits:** all figures for the fourteenth century are reconstructions. The fall of the population is known for 1315 and 1325 only, so the deaths per year cannot be read from it, and real GDP per head carries the same uncertainty. The real wage is that of a labourer in work, which understates the loss of those who found none. The data covers England, while the famine hit all of northern Europe. With 1310 to 1314 as the base, which includes two expensive years, the real wage of 1316 is 29.5% below average instead of 34.8%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** William Chester Jordan, "[The Great Famine: Northern Europe in the Early Fourteenth Century](https://press.princeton.edu/books/paperback/9780691058917/the-great-famine){:target="_blank"}" (Princeton University Press, 1996), the standard history of the famine. Ian Kershaw, "[The Great Famine and Agrarian Crisis in England 1315-1322](https://academic.oup.com/past/article-abstract/59/1/3/1459749){:target="_blank"}" (Past & Present, 1973), on the English manors and the years after 1317. Bruce Campbell, "[Four famines and a pestilence: harvest, price, and wage variations in England, 13th to 19th centuries](https://pureadmin.qub.ac.uk/ws/files/1641202/4_Famines_a_pestilence.pdf){:target="_blank"}" (2009), which compares 1315 to 1317 with 1800 to 1801. Philip Slavin, "[The Great Bovine Pestilence and its economic and environmental consequences in England and Wales, 1318-50](https://storre.stir.ac.uk/handle/1893/30401){:target="_blank"}" (Economic History Review, 2012), on the cattle disease.

{% include ft-charts-script.html %}
