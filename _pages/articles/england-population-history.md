---
title: "England's Population History: 1.7 Million to 55 Million"
seo_title: "England's Population History, 1086 to 2016"
date: 2030-10-22 15:00:00 +0200
last_modified_at: 2030-10-22
permalink: /articles/england-population-history
excerpt: "How England's population climbed from Domesday to the factory towns, fell by almost half after the Black Death, and what that did to the output of each person."
description: "England's population history in data: from 1.71 million in 1086 to 55.2 million in 2016, the 274 years it took to recover from 1348, and output per person."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of a thousand years the number of people in England rose and fell with harvests and epidemics. Then, within a single century, it took off."
cover:
  image: /assets/images/articles/england-population-history/cover.jpg
  alt: "Painting of a dense crowd on a racecourse under a wide sky: gentlemen in top hats, women in wide dresses, acrobats, beggars and carriages in the foreground, with a grandstand and thousands more people in the distance."
  credit: "The Derby Day, 1856 to 1858, William Powell Frith, Tate Britain, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:William_Powell_Frith_-_The_Derby_Day_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "William Powell Frith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1348 the Black Death reached England. Within three years the population had fallen by close to half, and over the next hundred years the plague kept coming back. England would not have as many people again until the reign of James I, almost three centuries later.

The plague is one chapter in a long story. For seven centuries the number of people in England moved slowly, up in good years and down in famines and epidemics, and then in the nineteenth century it took off. Population is the slowest series in economics and the one under every figure per person, so it is worth asking what all those people, and the ones who were missing, meant for the output of each of them. I follow England from the Domesday survey of 1086 to 2016 with the Bank of England's millennium of macroeconomic data,[^boe] and then look at Japan, where the number of people started to fall again in our own century.

## From Domesday to the Factory Towns

Twenty years after his conquest, William I sent commissioners around England to ask, manor by manor, who held the land, how many ploughs, mills and people it had and what it was worth.[^domesday] From the tenants and slaves the Domesday Book lists, historians have estimated ever since how many people lived in England: not quite two million. How the number of people in England grew from there, and from 1900 that of the whole United Kingdom:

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

# the England series stops in 2016; the whole United Kingdom up to 2025 for the third tab
uk = Economics(start_date="1900-01-01", end_date="2025-12-31")
uk_population = uk.get_population_statistics()["United Kingdom"].astype(float)
uk_population.index = uk_population.index.astype(str).astype(int)

added_2016_to_2025 = uk_population[2025] - uk_population[2016]
uk_growth_1950_to_2016 = (uk_population[2016] / uk_population[1950]) ** (1 / 66) - 1
uk_growth_2016_to_2025 = (uk_population[2025] / uk_population[2016]) ** (1 / 9) - 1
```
{% endcapture %}
{% include ft-chart.html id="pop-long" src="/assets/data/article-charts.json" label="Population of England in millions on a log scale, 1086 to 2016, the growth of the population a year per period, and the population of the United Kingdom, 1900 to 2025" code=code_long mcp="What was the population of England in 1086, 1348, 1450, 1800, 1900 and 2016 according to the Bank of England's millennium of macroeconomic data, and how many times larger was it in 2016 than in 1086? And what was the population of the United Kingdom in 2016 and in 2025?" %}

**The nineteenth century added three times as many people to England as the seven centuries before it.**

Medieval England was a country of villages, and how many people it could hold depended on the harvest and on disease. Between the Conquest and 1800 the population grew by about a quarter of a percent a year on average, too slowly for anyone to notice in a lifetime. The first census, in 1801, was taken in a country that was starting to change, with cotton mills, canals and later railways, and with towns that grew fast around them.[^census] Over the next hundred years the population grew more than five times as fast as before, and the line on the chart turns steeply upward.

After 1900 the growth slowed, and after 1950 it was back at about the pace of the Middle Ages. Because the country was so much larger by then, that slow rate added far more people each year than it had in the thirteenth century.

The Bank of England's count for England stops in 2016. For the whole United Kingdom, on the third tab, the line runs on: in 2025 it had about 70 million people, some four million more than in 2016. That is a faster pace than the United Kingdom had in the decades after 1950, with one pause in 2020, the year of the pandemic, when the growth almost stopped.

## The Plague That Kept Coming Back

The medieval growth ended in two blows. First came the Great Famine, when years of rain ruined the harvests and a cattle plague followed, and England lost more than a tenth of its people. It had about made that up when the [Black Death](/articles/black-death-economic-effects) arrived. The population from 1300 to 1650, with the level of 1348:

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

**The plague did not strike once, and the population kept shrinking for a century after it first arrived.**

New outbreaks came every decade or two, each before the country had made up for the last. By the middle of the fifteenth century England had not many more people than at Domesday, almost four centuries earlier.

The recovery started in the second half of the fifteenth century and gathered pace under the Tudors, faster than the growth before the plague. It still took until the 1620s to pass the level of 1348. A hundred years of decline came first, and even half a percent a year needs more than a century to double a population. Then it stalled once more: in the second half of the seventeenth century the population fell back for some decades, and it only passed its old high again early in the eighteenth.

## Fewer People, Richer People

What did all this mean for the people who lived through it? The usual reading of these centuries goes back to Thomas Malthus, who argued in 1798 that population tends to grow faster than the food to feed it.[^malthus] With the land fixed, more people means less for each and fewer people means more. Real GDP per person, the output of a year at constant prices divided by the population, puts that to the test. Population and output per person, with the years before the plague at 100:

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

**For the survivors of the plague, Malthus was right.**

In the 1400s England had less than half of the people it had before the plague, and each of them produced about two fifths more. The survivors had the best land, the same mills and animals, and fewer mouths per acre. The economy as a whole was smaller, but the people in it were better off.

## When the Old Rule Stopped Working

By Malthus's reasoning that gain should have disappeared once the land filled up again. **In the 1620s England had as many people as before the plague, and each of them still produced about two fifths more.**

The day wage of a farm labourer did fall again in those years,[^clark] so I read the higher output as coming from more days of work per person and from trades outside farming: cloth, coal, shipping and a London that grew many times over. That is my reading of the literature;[^broadberry] the data shows the levels and can't say which of those carried it.

After 1650 the old link was gone altogether. In the second half of the seventeenth century the population shrank a little and output per person still rose strongly, which fewer people on the same land can't explain. In the nineteenth century, on the second tab, population and output per person both rose fast at the same time.

## Seven Centuries of Prices

Income over such a long stretch has to be cleared of prices first. At Domesday the output of England came to about five shillings a person. GDP per person at the prices of each year and at constant prices, from 1270:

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

**Almost all of the rise in income counted in pounds is a rise in prices.**

Between 1270 and 2016 output per person grew some 36 times, and prices more than 800 times. A nominal series over such a period is a chart of the price level and little else, which is why every long comparison in this article is in real terms or in people.

The real line has the same break as the population. Before 1700 output per person roughly doubled in four centuries. After 1700 it grew by just under one percent a year, and kept up for three centuries, that small rate is what separates the two periods.

## Then and Now: Japan Shrinks Without a Plague

A falling population came back as a question for rich countries in this century, this time without any plague. Japan's population peaked in 2008, the year of the financial crisis, and fell after it. Deaths there have outnumbered births for well over a decade.[^japan] The population of Japan since 1990, and what its output did in the same years:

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

**Japan had about three percent fewer people in 2024 than in 2008, and each of them produced about a ninth more.**

As in England after the plague, output per person rose while the number of people fell. The difference is that England's economy shrank as a whole, while Japan's fall in people was small enough for its total output to keep growing. The mechanism is a different one too. England after 1348 had the same land for fewer people. Japan's output doesn't depend on land, and its fall comes from few births, so the people who are missing are the young: close to three in ten people in Japan were 65 or older in 2024.[^japan]

For anyone who reads the growth figure of a country, England's story is a reminder to keep two things apart. A living standard follows output per person, while tax revenue, the sales of a company and the ability to carry a debt follow total output, so a shrinking population can make people richer and a country's debts heavier at the same time. Next to that, population moves slowly and far. The fall that started in 1348 went on for a century and took almost three to undo, so a trend in births or deaths that is ten years old has barely started.

[^boe]: [Bank of England, A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}
[^domesday]: [The National Archives, Domesday Book research guide](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/domesday-book/){:target="_blank"}
[^census]: [Office for National Statistics, 200 years of the census](https://www.ons.gov.uk/census/2011census/howourcensusworks/aboutcensuses/censushistory/200yearsofthecensus){:target="_blank"}
[^malthus]: [Thomas Malthus, An Essay on the Principle of Population (1798), Project Gutenberg](https://www.gutenberg.org/ebooks/4239){:target="_blank"}
[^clark]: [Gregory Clark, The long march of history: Farm wages, population, and economic growth, England 1209–1869 (Economic History Review, 2007)](https://ideas.repec.org/a/bla/ehsrev/v60y2007i1p97-135.html){:target="_blank"}
[^broadberry]: [Stephen Broadberry and others, British Economic Growth, 1270–1870 (Cambridge University Press, 2015)](https://doi.org/10.1017/CBO9781107707603){:target="_blank"}
[^japan]: [Statistics Bureau of Japan, Population Estimates as of 1 October 2024](https://www.stat.go.jp/english/data/jinsui/2024np/index.html){:target="_blank"}


### Data and method

**Source:** the population of England, 1086 to 2016, and the nominal and real GDP of England at market prices, 1270 to 2016 (nominal GDP also for 1086), come from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1). The population of the United Kingdom, 1900 to 2025, and the population and real GDP per person of Japan, 1990 to 2024, come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen).

**How the series is built:** the first census of England was held in 1801. Before that the population is reconstructed from benchmarks, such as the Domesday survey of 1086, the poll tax returns of 1377 and the parish registers from 1541, with the years in between filled in at a steady rate. Real GDP before 1870 is built up from the output of farming, industry and services, and is at the prices of 2013.

**What I did to it:** the dataset counts people in thousands and GDP in millions of pounds, so I converted the population to millions and divided GDP by it to get pounds per person. Growth rates a year are compound rates between the first and the last year of a period. Output per person before 1700 is compared as the average of ten years (eight for 1340 to 1347), because a single harvest moves a single year. The rise in prices between 1270 and 2016 is the rise in nominal GDP per person divided by that in real GDP per person. Japan's real GDP is real GDP per person multiplied by the population. The Bank of England's series for England ends in 2016, so the years up to 2025 are those of the whole United Kingdom; I keep the two apart and don't join them into one line.

**Limits:** the level of a single year before 1541 is an estimate between benchmarks, so the low of 1450 and the year 1622 could each be off by years, and historians differ on the size of the medieval population by a million or more. The dataset has no births, deaths, ages or migration, so the causes named in the text (the returning plague, work outside farming, few births in Japan) come from the sources in the notes. Pounds of 2013 for the Middle Ages measure the amount produced and say little about how such an income compares with a later one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Stephen Broadberry, Bruce Campbell, Alexander Klein, Mark Overton and Bas van Leeuwen, "[British Economic Growth, 1270–1870](https://doi.org/10.1017/CBO9781107707603){:target="_blank"}" (Cambridge University Press, 2015), the reconstruction of population and output behind the early centuries of the dataset. Gregory Clark, "[The long march of history: Farm wages, population, and economic growth, England 1209–1869](https://ideas.repec.org/a/bla/ehsrev/v60y2007i1p97-135.html){:target="_blank"}" (Economic History Review, 2007), a different estimate of the medieval population, made from wages.

{% include ft-charts-script.html %}
