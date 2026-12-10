---
title: "England's Population History: 1.7 Million to 55 Million"
seo_title: "England's Population History, 1086 to 2016"
date: 2030-10-22 15:00:00 +0200
last_modified_at: 2030-10-22
permalink: /articles/england-population-history
excerpt: "England had 4.81 million people in 1348 and did not have that many again until 1622, 274 years later. Between 1086 and 2016 the population grew 32 times, and most of that came after 1800."
description: "England's population history in data: from 1.71 million in 1086 to 55.2 million in 2016, the 274 years it took to recover from 1348, and output per person."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For seven centuries the number of people in England barely moved by the standards of what came later, and once it fell by more than half. The Bank of England's millennium of data shows what each of those turns did to the output of a person."
key_points:
  - "The population of England grew from 1.71 million in 1086 to 55.2 million in 2016, which is 32 times. The nineteenth century added 21.6 million people, against 6.9 million in the 714 years before it."
  - "England had 4.81 million people in 1348 and 1.90 million in 1450. It passed the level of 1348 again in 1622, 274 years later."
  - "In the 1620s England had 3.2% more people than before the plague and each of them produced 41.3% more. The figures before the first census of 1801 are reconstructions, so the levels of single years are estimates."
cover:
  image: /assets/images/articles/england-population-history/cover.jpg
  alt: "Painting of a dense crowd on a racecourse under a wide sky: gentlemen in top hats, women in wide dresses, acrobats, beggars and carriages in the foreground, with a grandstand and thousands more people in the distance."
  credit: "The Derby Day, 1856 to 1858, William Powell Frith, Tate Britain, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:William_Powell_Frith_-_The_Derby_Day_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "William Powell Frith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1348 England had 4.81 million people. It did not have that many again until 1622, which is 274 years later.

How did a country that lost more than half of its people get to 55.2 million, and what did the number of people do to what each of them produced? Between 1086 and 2016 the population of England grew 32 times, but the nineteenth century alone added more than three times as many people as the seven centuries before it. Until the seventeenth century more people went together with a lower output per person, and after that the two rose together. Population is the slowest series in economics and the one under every figure per person, so a mistake about it lasts for decades. I follow England from the Domesday survey of 1086 to 2016 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and Japan from 1990 to 2024.

## The Nineteenth Century Added 21.6 Million People

The Domesday survey of 1086 is the first count from which the population of England can be estimated, at 1.71 million. In 2016 it was 55.2 million. Over 930 years that is a growth of 0.37% a year, a rate at which a population doubles every 186 years. The population on a log scale, with the growth a year per period on the second tab:

{% capture code_long %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data()
data.index = data.index.astype(str).astype(int)

# the dataset counts people in thousands
population = data["Population (England)"].astype(float) / 1000

times_as_many = population[2016] / population[1086]
growth_a_year = (population[2016] / population[1086]) ** (1 / (2016 - 1086)) - 1

# growth a year between the first and the last year of each period
periods = [(1086, 1348), (1348, 1450), (1450, 1650), (1650, 1750), (1750, 1800), (1800, 1850), (1850, 1900), (1900, 1950), (1950, 2016)]
growth = {f"{first} to {last}": (population[last] / population[first]) ** (1 / (last - first)) - 1 for first, last in periods}

added_1086_to_1800 = population[1800] - population[1086]
added_1800_to_1900 = population[1900] - population[1800]
growth_1800_to_1900 = (population[1900] / population[1800]) ** (1 / 100) - 1

# the first year with at least 10, 20, 30, 40 and 50 million people
milestones = {millions: population[population >= millions].index[0] for millions in (10, 20, 30, 40, 50)}
```
{% endcapture %}
{% include ft-chart.html id="pop-long" src="/assets/data/article-charts.json" label="Population of England in millions on a log scale, 1086 to 2016, and the growth of the population a year per period" code=code_long mcp="What was the population of England in 1086, 1348, 1450, 1800, 1900 and 2016 according to the Bank of England's millennium of macroeconomic data, and how many times larger was it in 2016 than in 1086?" %}

The average says little about any single century. From 1086 to 1800 the population grew 0.23% a year, and from 1800 to 1900 it grew 1.26% a year. **The nineteenth century added 21.6 million people to England, against 6.9 million in the 714 years before it.** The line passed 10 million in 1813, 20 million in 1866 and 30 million in 1900.

After 1900 the pace went back to what it had been in the Middle Ages. Between 1950 and 2016 the population grew 0.44% a year, close to the 0.40% of 1086 to 1348. The difference is in the size of the country it applies to: at 0.40% a year medieval England added 3.1 million people in 262 years, and at 0.44% the England of 1950 added 13.8 million in 66 years.

## It Took 274 Years to Get Back to the Population of 1348

The medieval growth ended in two steps. In the famine years from 1315 to 1325 the population fell 12.2%, and it had made that up when the [Black Death](/articles/black-death-economic-effects) arrived. Between 1348 and 1351 England went from 4.81 million people to 2.60 million. The population from 1300 to 1650, with the level of 1348:

{% capture code_recovery %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data()
data.index = data.index.astype(str).astype(int)

population = data["Population (England)"].astype(float) / 1000
recovery = population.loc[1300:1650]

famine = population[1325] / population[1315] - 1

lowest_year = population.loc[1349:1700].idxmin()
below_1348 = population[lowest_year] / population[1348] - 1

# the first year after the plague with more people than in 1348
later = population.loc[1352:]
back_in = later[later > population[1348]].index[0]
years_it_took = back_in - 1348

growth_1450_to_1650 = (population[1650] / population[1450]) ** (1 / 200) - 1

# the high of the seventeenth century and the year it was passed again
high_year = population.loc[1622:1700].idxmax()
low_after = population.loc[high_year:1750].min()
passed_again = population.loc[high_year + 1:][population.loc[high_year + 1:] > population[high_year]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="pop-recovery" src="/assets/data/article-charts.json" label="Population of England in millions, 1300 to 1650, with the level of 1348" code=code_recovery mcp="In which year did the population of England first exceed its level of 1348 again, and in which year between 1349 and 1700 was it lowest, according to the Bank of England's millennium of macroeconomic data?" %}

The fall did not stop in 1351. The plague came back every ten to twenty years, and the population kept shrinking for a century, to 1.90 million in 1450. That is 60.4% below the level of 1348 and not far above the 1.71 million of Domesday, almost four centuries earlier.

**From that low the population grew 0.51% a year, and it passed the level of 1348 in 1622, 274 years after the plague.** That growth rate is faster than the 0.40% of the centuries before 1348. The recovery took so long because a hundred years of decline came first and because half a percent a year needs 135 years to double a population.

It did not last either. The population reached 5.40 million in 1655, fell back to 4.94 million in 1684 and passed the level of 1655 again in 1715. The England of 1700 had 5.20 million people, a tenth more than the England of 1300.

## The Same Number of People Produced 41.3% More Each

What did all this do to output? The usual reading of these centuries is that of Thomas Malthus: land is fixed, so more people means less for each, and fewer people means more. Real GDP per person, the output of a year at constant prices divided by the population, tests that. Population and output per person with the years before the plague at 100, and from 1700 on the second tab:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data()
data.index = data.index.astype(str).astype(int)

population = data["Population (England)"].astype(float) / 1000
real_gdp = data["Real GDP of England at market prices"].astype(float)
real_per_person = real_gdp / population

both = pd.DataFrame({"Population": population, "Real GDP": real_gdp, "Real GDP per person": real_per_person})

# the average of the years before the plague, 1340 to 1347, at 100
medieval = both / both.loc[1340:1347].mean() * 100

decade_1400s = medieval.loc[1400:1409].mean()
decade_1620s = medieval.loc[1620:1629].mean()
from_1650s_to_1690s = both.loc[1690:1699].mean() / both.loc[1650:1659].mean() - 1

# from 1700, with the average of 1700 to 1709 at 100
modern = both.loc[1700:2016] / both.loc[1700:1709].mean() * 100

from_1800s_to_1900s = both.loc[1900:1909].mean() / both.loc[1800:1809].mean()
```
{% endcapture %}
{% include ft-chart.html id="pop-output" src="/assets/data/article-charts.json" label="Population and real GDP per person in England with the average of 1340 to 1347 at 100, 1270 to 1700, and with the average of 1700 to 1709 at 100 on a log scale, 1700 to 2016" code=code_output mcp="Using the Bank of England's millennium of macroeconomic data, how did the population of England and the real GDP of England divided by that population change from 1270 to 1700, each as an index with the average of 1340 to 1347 at 100?" %}

The first half of the chart is Malthus as he wrote it. In the 1400s the population was 55.6% lower than before the plague and output per person 39.7% higher. The survivors had the best land, the same number of mills and animals, and fewer mouths per acre. Total output was 38.0% lower, so England was a smaller economy with richer people in it.

The years after 1500 do not fit that reading. **In the 1620s England had 3.2% more people than before the plague, and each of them produced 41.3% more.** The gain of the empty century was kept when the land filled up again. The day wage did fall back in those years, so the output was held up by more days of work per person and by trades outside farming: cloth, coal, shipping and a London that grew many times over. That is my reading of the literature; the data shows the levels and can't say which of those carried it.

After 1650 the old link is gone. Between the 1650s and the 1690s the population fell 4.3% and output per person rose 40.6%, which fewer people on the same land can't explain. In the nineteenth century, on the second tab, the population became 3.5 times as large between the 1800s and the 1900s and output per person 2.1 times.

## Output per Person Rose 36 Times and Prices 829 Times

Income over centuries has to be cleared of prices first. In 1086 the output of England was about £0.43 million for 1.71 million people, which is five shillings each. Nominal GDP per person, the output of a year at the prices of that year, was £1.01 in 1270 and £30,186 in 2016. Nominal and real GDP per person with 1270 at 100, and the real figure in pounds on the second tab:

{% capture code_per_person %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data()
data.index = data.index.astype(str).astype(int)

population = data["Population (England)"].astype(float) / 1000

# GDP is in millions of pounds and the population in millions, so this is pounds per person
nominal_per_person = data["Nominal GDP of England at market prices"].astype(float) / population
real_per_person = data["Real GDP of England at market prices"].astype(float) / population

per_person = pd.DataFrame({"Nominal": nominal_per_person, "Real": real_per_person}).loc[1270:2016]
index = per_person / per_person.loc[1270] * 100

times_nominal = index.loc[2016, "Nominal"] / 100
times_real = index.loc[2016, "Real"] / 100
times_prices = times_nominal / times_real

domesday = nominal_per_person[1086]

real_growth_1270_to_1700 = (real_per_person[1700] / real_per_person[1270]) ** (1 / (1700 - 1270)) - 1
real_growth_1700_to_2016 = (real_per_person[2016] / real_per_person[1700]) ** (1 / (2016 - 1700)) - 1
```
{% endcapture %}
{% include ft-chart.html id="pop-per-person" src="/assets/data/article-charts.json" label="Nominal and real GDP per person in England with 1270 at 100 on a log scale, 1270 to 2016, and real GDP per person in pounds of 2013 on a log scale" code=code_per_person mcp="Using the Bank of England's millennium of macroeconomic data, what were the nominal GDP of England at market prices, the real GDP of England at market prices and the population of England in 1270, 1700 and 2016, and what was GDP per person in each of those years?" %}

**Nominal GDP per person rose 29,800 times between 1270 and 2016, of which output per person was 36 times and prices 829 times.** A nominal series over such a period is a chart of the price level and little else, which is the reason every long comparison in this article is in real terms or in people.

The real line has the same break as the population. From 1270 to 1700 real GDP per person grew 0.17% a year and roughly doubled in 430 years, from £806 to £1,668 in pounds of 2013. From 1700 to 2016 it grew 0.91% a year and became 17 times as large. Less than one percent a year is a small number, and kept up for 316 years it is what separates the two periods.

## Then and Now: Japan Lost 4.2 Million People and Produced More

A falling population returned as a question for rich countries in the twenty-first century, without a plague. Japan had 128.0 million people in 2008, its highest figure, and 123.8 million in 2024. The population of Japan from 1990 to 2024, with output on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2024-12-31")

population = economics.get_population_statistics()["Japan"].astype(float)
real_per_person = economics.get_real_gross_domestic_product_per_capita()["Japan"].astype(float)

japan = pd.DataFrame({"Population": population, "Real GDP per person": real_per_person})
japan.index = japan.index.astype(str).astype(int)
japan["Real GDP"] = japan["Real GDP per person"] * japan["Population"]

highest_year = japan["Population"].idxmax()
fewer_people = japan.loc[2024, "Population"] - japan.loc[highest_year, "Population"]

# with 2008 at 100
since = japan.loc[2000:2024] / japan.loc[2008] * 100
change_2008_to_2024 = japan.loc[2024] / japan.loc[2008] - 1
```
{% endcapture %}
{% include ft-chart.html id="pop-then-now" src="/assets/data/article-charts.json" label="Population of Japan in millions, 1990 to 2024, and real GDP, real GDP per person and population of Japan with 2008 at 100, 2000 to 2024" code=code_then_now mcp="What were the population and the real GDP per capita of Japan in each year from 2008 to 2024 according to the Global Macro Database, and by how much did each change between 2008 and 2024?" %}

That is 4.2 million people fewer, or 3.3%, in sixteen years. **Real GDP per person in Japan was 11.9% higher in 2024 than in 2008, and total real GDP 8.2% higher.** The gap between those two figures is the population, and it is the same gap as in the England of the 1400s, where output per person rose while the economy shrank. Japan's fall was small enough for the total to keep growing.

The mechanism is a different one. England after 1348 had the same land for fewer people. Japan's output does not depend on land, and its fall in population comes from few births, so the people who are missing are the young and the share of pensioners rises. The data here shows the totals and says nothing about ages.

For anyone who reads the growth figure of a country, the English numbers give three things to keep apart. The first is output per person against total output: a living standard follows the first, and tax revenue, the sales of a company and the ability to carry a debt follow the second. The second is the population itself, because it moves slowly and far. England's 1.26% a year in the nineteenth century was more than half of the growth of its economy in those years. The third is how long a turn lasts. The fall that started in 1348 went on for a century and took 274 years to undo, so a trend in births or deaths that is ten years old has barely started.


### Data and method

**Source:** the population of England, 1086 to 2016, and the nominal and real GDP of England at market prices, 1270 to 2016 (nominal GDP also for 1086), come from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1). The population and real GDP per person of Japan, 1990 to 2024, come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen).

**How the series is built:** the first census of England was held in 1801. Before that the population is reconstructed from benchmarks, such as the Domesday survey of 1086, the poll tax returns of 1377 and the parish registers from 1541, with the years in between filled in at a steady rate. Real GDP before 1870 is built up from the output of farming, industry and services, and is at the prices of 2013.

**What I did to it:** the dataset counts people in thousands and GDP in millions of pounds, so I converted the population to millions and divided GDP by it to get pounds per person. Growth rates a year are compound rates between the first and the last year of a period. Output per person before 1700 is compared as the average of ten years (eight for 1340 to 1347), because a single harvest moves a single year. The rise in prices between 1270 and 2016 is the rise in nominal GDP per person divided by that in real GDP per person. Japan's real GDP is real GDP per person multiplied by the population.

**Limits:** the level of a single year before 1541 is an estimate between benchmarks, so the low of 1450 and the year 1622 could each be off by years, and historians differ on the size of the medieval population by a million or more. The dataset has no births, deaths, ages or migration, so the causes named in the text (the returning plague, work outside farming, few births in Japan) come from the literature. Pounds of 2013 for the Middle Ages measure the amount produced and say little about how such an income compares with a later one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Stephen Broadberry, Bruce Campbell, Alexander Klein, Mark Overton and Bas van Leeuwen, "[British Economic Growth, 1270–1870](https://doi.org/10.1017/CBO9781107707603){:target="_blank"}" (Cambridge University Press, 2015), the reconstruction of population and output behind the early centuries of the dataset. Gregory Clark, "[The long march of history: Farm wages, population, and economic growth, England 1209–1869](https://ideas.repec.org/a/bla/ehsrev/v60y2007i1p97-135.html){:target="_blank"}" (Economic History Review, 2007), a different estimate of the medieval population, made from wages.

{% include ft-charts-script.html %}
