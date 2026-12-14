---
title: "The Black Death's Economic Effects on English Wages"
seo_title: "The Black Death's Economic Effects on Wages"
date: 2026-11-17
last_modified_at: 2026-12-14
permalink: /articles/black-death-economic-effects
excerpt: "In 1348 the plague reached England and emptied its villages. The workers who survived could suddenly ask for more, and their king tried to forbid it."
description: "Economic effects of the Black Death in England: population fell 46% in three years and real wages doubled, from the Bank of England's data since 1086."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When the plague had passed, the fields of England were still there and many of the people who worked them were not. For the survivors that changed what a day's work was worth."
cover:
  image: /assets/images/articles/black-death-economic-effects/cover.jpg
  alt: "A scorched landscape in which an army of skeletons sweeps across the countryside and cuts down people of every rank."
  credit: "The Triumph of Death, c. 1562, Pieter Bruegel the Elder, Museo del Prado, public domain"
  link: "https://commons.wikimedia.org/wiki/File:The_Triumph_of_Death_by_Pieter_Bruegel_the_Elder.jpg"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1348 England was a crowded country at war with France. Most people lived off the land, and there were [so many of them](https://www.bbc.co.uk/history/british/middle_ages/blacksocial_01.shtml){:target="_blank"} that a lord who needed his fields ploughed could nearly always find someone to do it cheaply. The older ones remembered the [Great Famine](https://www.campop.geog.cam.ac.uk/blog/2024/08/29/hansel-and-gretel/){:target="_blank"} of their youth, when the harvest failed three years in a row and people starved. And there were [rumours of a terrible disease](https://www.bbc.co.uk/history/british/middle_ages/black_01.shtml){:target="_blank"} moving through Europe.

What happened next was a catastrophe for nearly everyone who lived through it. It also left the survivors in a position few English labourers had ever been in, as the fields and the ploughs were all still there and there were far fewer people to work them. This is the story of what they did with that and what became of it later. The figures come from the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", which reaches back to 1086.

## A Ship Brought the Plague to Dorset

According to a [chronicle kept by the friars of Lynn](https://www.bbc.co.uk/history/british/middle_ages/black_01.shtml){:target="_blank"}, a sailor had caught it in Gascony and brought it along on a ship that came into the port of Melcombe in Dorset that June. From there it went to Bristol and reached London in the autumn. People fell ill and were often dead within days. Gloucester [closed itself off from the people of Bristol](https://elfinspell.com/ChaucerEngland2a.html){:target="_blank"}, which did not help, and in January the king's parliament was called off because it was too dangerous to gather. The population of England, in millions:

{% capture code_population %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

population = economics.get_millennium_of_macroeconomic_data(series="Population (England)")
population = population.loc["1300":"1500"] / 1000  # in millions
```
{% endcapture %}
{% include ft-chart.html id="bd-population" src="/assets/data/article-charts.json" label="Population of England, 1300 to 1500" code=code_population mcp="How did the population of England change between 1300 and 1500, according to the Bank of England's millennium of macroeconomic data?" %}

**In three years England lost almost half of its people.**

Nor was that the end of it. Plague came back in 1361, and chroniclers called that outbreak [the mortality of children](https://www.bbc.co.uk/history/british/middle_ages/black_01.shtml){:target="_blank"}, because it took so many of the young. The historian Philip Slavin even argues that this [second wave](https://www.stir.ac.uk/research/hub/publication/2233876){:target="_blank"} did more lasting damage to the population than the first. A country that keeps losing its children can't grow back, and a century later there were even fewer people in England.

## The Sheep Had No Shepherds

Henry Knighton, a canon in Leicester who wrote his chronicle a generation later, describes what the countryside looked like: "[Sheep and cattle went wandering over fields and through crops, and there was no one to go and drive or gather them](https://sites.uwm.edu/carlin/?p=887){:target="_blank"}." In the autumn crops were left to rot for want of people to bring them in. Anyone who could still hold a scythe could name a price, and landlords started to [let tenants off part of their rent](https://elfinspell.com/ChaucerEngland2a.html){:target="_blank"} out of fear that they would leave.

What counts for a worker is what the wage buys. The real wage measures that: the pay for a day's work divided by the price of what workers bought, mostly food, fuel and clothing. With the years just before the plague at 100:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

wages = economics.get_millennium_of_macroeconomic_data(series="Real consumption wages")

# the plague waves: the average real wage of the ten years after the first plague
# year compared to the ten years before, in %
real_wage = wages["Real consumption wages"]


def wave_change(year, window=10):
    before = real_wage.loc[str(year - window) : str(year - 1)].mean()
    after = real_wage.loc[str(year + 1) : str(year + window)].mean()
    return (after / before - 1) * 100


waves = {year: wave_change(year) for year in [1348, 1361, 1369, 1375]}
any_year = sum(wave_change(year) for year in range(1260, 1691)) / len(range(1260, 1691))

# as an index with the average of 1340 to 1347 at 100
wages = wages / wages.loc["1340":"1347"].mean() * 100
wages = wages.loc["1300":"1550"]
```
{% endcapture %}
{% include ft-chart.html id="bd-wages" src="/assets/data/article-charts.json" label="Real consumption wages in England, 1300 to 1550" code=code_wages mcp="What happened to real consumption wages in England between 1300 and 1550, using the Bank of England's millennium of macroeconomic data, and in which year did they peak?" %}

**A century after the plague, a day's work bought about twice as much as before it.**

It could be seen on the table. On manors that fed their workers during the harvest, the meal had once been mostly bread, made of barley or rye, with some cheese. By the fifteenth century it had turned into [wheat bread, beef and a good deal of ale](https://www.medievalists.net/2010/10/changes-in-diet-in-the-late-middle-ages-the-case-of-harvest-workers/){:target="_blank"}. That each new outbreak pushed pay up further, by thinning out the workforce again, is my reading. The data shows the timing and can't prove the cause.

## The King Ordered Pay Back to the Old Level

For the people who paid the wages this was a disaster, and they had the ear of the king. In June 1349, with the plague still raging, Edward III issued the [Ordinance of Labourers](https://sourcebooks.fordham.edu/seth/ordinance-labourers.asp){:target="_blank"}. Everyone fit to work and under sixty, without land or a trade, had to work for whoever asked, at the pay that was normal before the plague, or go to jail. Two years later parliament turned it into a [statute](https://www.bbc.co.uk/history/british/middle_ages/blacksocial_01.shtml){:target="_blank"}. Pay and consumer prices in the century around it, with the years just before the plague at 100:

{% capture code_pay_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Earnings per head", "Consumer price index"]
)

# as an index with the average of 1340 to 1347 at 100
data = data / data.loc["1340":"1347"].mean() * 100
data = data.loc["1330":"1450"]
```
{% endcapture %}
{% include ft-chart.html id="bd-pay-prices" src="/assets/data/article-charts.json" label="Earnings per head and consumer prices in England, 1330 to 1450" code=code_pay_prices mcp="Compare earnings per head and the consumer price index of England from 1330 to 1450 in the Bank of England's millennium of macroeconomic data, both as an index with the average of 1340 to 1347 at 100." %}

**Pay more than doubled in the end, while prices came out only a little higher.**

Knighton writes that the labourers were "[so arrogant and hostile that they paid no heed to the King's mandate](https://elfinspell.com/ChaucerEngland2a.html){:target="_blank"}", and that whoever wanted them had to give them what they asked or lose the harvest. The king fined abbots and knights who paid too much and locked up workers, many of whom fled into the woods. It didn't work, since no landowner could do without people at harvest time, whatever the law said. At Farnham in Surrey a carpenter who was paid three pence before the plague [got five](https://www.bbc.co.uk/history/british/middle_ages/blacksocial_01.shtml){:target="_blank"} some twenty years later.

The anger over those laws did not go away. It was [one of the grievances](https://www.worldhistory.org/Peasants%27_Revolt/){:target="_blank"} behind the Peasants' Revolt of 1381, next to a new poll tax, when a crowd led by Wat Tyler marched on London and [demanded of the young Richard II](https://sourcebooks.fordham.edu/source/anon1381.asp){:target="_blank"} that no one in England should be a serf any longer. Tyler was killed in front of the king and the revolt collapsed, but pay did not go back to where the law wanted it.

## Workers Took Part of the Gain as Rest

The ordinance also complains about people who would rather "[beg in idleness, than by labor to get their living](https://sourcebooks.fordham.edu/seth/ordinance-labourers.asp){:target="_blank"}". That is how it looked to an employer. For a labourer who could earn a year's living in fewer days than his father, it made sense to stop earlier. Weekly hours and, in the second tab, real pay per hour next to the real wage:

{% capture code_hours %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Average weekly hours worked", "Earnings per head", "Consumer price index", "Real consumption wages"]
)
hours = data["Average weekly hours worked"].loc["1300":"1650"]

# weekly earnings per hour worked, divided by consumer prices
data["Real pay per hour"] = data["Earnings per head"] / data["Average weekly hours worked"] / data["Consumer price index"]
pay = data[["Real pay per hour", "Real consumption wages"]]

# as an index with the average of 1340 to 1347 at 100
pay = pay / pay.loc["1340":"1347"].mean() * 100
pay = pay.loc["1330":"1450"]
```
{% endcapture %}
{% include ft-chart.html id="bd-hours" src="/assets/data/article-charts.json" label="Weekly hours worked and real pay per hour in England, 1300 to 1650" code=code_hours mcp="Using the Bank of England's millennium of macroeconomic data, how did average weekly hours worked in England change between 1300 and 1650, and what happened to earnings per head divided by weekly hours and by the consumer price index between 1330 and 1450?" %}

**By 1380 the working week was about a fifth shorter than in the year the plague arrived.**

Hours had already been falling since the famine, and after the plague they stayed low for generations. With fewer hours and better pay, an hour of work gained even more in value than a day of it.

## A Smaller Country That Was Better Off

Much of the rest of the economy simply shrank. [Whole villages were left empty](https://elfinspell.com/ChaucerEngland2a.html){:target="_blank"}, and Knighton thought that many of them would never be lived in again. Output, output per person and exports, with the years just before the plague at 100:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Real GDP of England at market prices", "Population (England)", "Export volumes"]
)
data["Real GDP per head"] = data["Real GDP of England at market prices"] / data["Population (England)"]
data = data[["Real GDP of England at market prices", "Real GDP per head", "Export volumes"]]

# as an index with the average of 1340 to 1347 at 100
data = data / data.loc["1340":"1347"].mean() * 100
data = data.loc["1330":"1450"]
```
{% endcapture %}
{% include ft-chart.html id="bd-output" src="/assets/data/article-charts.json" label="Real GDP, real GDP per head and export volumes of England, 1330 to 1450" code=code_output mcp="How did real GDP, real GDP per head and export volumes of England change from 1330 to 1450 in the Bank of England's millennium of macroeconomic data, compared to the average of 1340 to 1347?" %}

**By the early fifteenth century England as a whole produced far less, and each person in it over a third more.**

The people who were left could give up the poorest soil and work the good fields. Land had become cheap, and a farmer with some ambition could [take over the fields of neighbours who had died](https://www.bbc.co.uk/history/british/middle_ages/blacksocial_01.shtml){:target="_blank"}. Some of it was fenced off for sheep, which need far fewer hands than grain. That helps to explain why exports, mostly wool and woollen cloth, held up much better than the number of people. With more and better land to work each worker also brought in more, which is how employers could afford the higher pay.

## The Dead Left Their Silver Behind

The plague took people and left their money, so the same coins were now shared among far fewer hands. The gold and silver coin in use in England, per person and, in the second tab, in total:

{% capture code_coin %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Coin in circulation outside the Bank of England", "Population (England)"]
)
data = data.loc["1300":"1500"]

# coin in £ million and population in thousands, so this is £ per person
data["Coin per person"] = data["Coin in circulation outside the Bank of England"] * 1_000_000 / (data["Population (England)"] * 1000)
```
{% endcapture %}
{% include ft-chart.html id="bd-coin" src="/assets/data/article-charts.json" label="Coin in circulation in England, per person and in total, 1300 to 1500" code=code_coin mcp="Using the Bank of England's millennium of macroeconomic data, how did coin in circulation and coin in circulation per person in England change between 1300 and 1500?" %}

**A generation after the plague there was more than four times as much coin per person.**

You would expect that much money to push up prices, and in the first years it looked that way. By 1380, however, consumer prices were back at about their level of 1348. The total amount of coin had gone up too, so the dead can't explain all of it. It didn't last either. In the fifteenth century silver and gold ran short across Europe, which the historian John Day called "[The Great Bullion Famine](https://academic.oup.com/past/article-abstract/79/1/3/1435469){:target="_blank"}", and much of the coin disappeared again.

## When the People Came Back, the Gains Went

For generations after the plague good pay was normal. Then, in the sixteenth century, England filled up again. The [population roughly doubled](https://oyc.yale.edu/history/hist-251/lecture-12){:target="_blank"} between the 1520s and the 1640s, faster than in most of Europe. Population and the real wage up to 1700, and in the second tab up to 2016:

{% capture code_long_run %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Population (England)", "Real consumption wages"]
)

# as an index with the average of 1340 to 1347 at 100
data = data / data.loc["1340":"1347"].mean() * 100
data = data.loc["1250":"2016"]

# the first tab: until the population had come back
until_1700 = data.loc["1250":"1700"]
```
{% endcapture %}
{% include ft-chart.html id="bd-long-run" src="/assets/data/article-charts.json" label="Population and real wages in England, 1250 to 1700 and 1250 to 2016" code=code_long_run mcp="Compare the population of England and the real consumption wage from 1250 to 2016 in the Bank of England's millennium of macroeconomic data, both as an index with the average of 1340 to 1347 at 100. When were both back at their levels from before the Black Death, and where did they stand in 2016?" %}

**By the time of the Stuart kings a day's work bought no more than it had before the plague.**

No law was needed for it this time. There were more mouths to feed and more people looking for work, food became dearer and pay could not keep up. The extra time off went as well. Output per person hardly fell in those years, so somebody else must have received the difference. The data doesn't say who, although landowners are the likely candidates, as land was scarce once more and many of them [raised their rents](https://oyc.yale.edu/history/hist-251/lecture-9){:target="_blank"}.

Thomas Malthus described this pattern in [his essay of 1798](https://www.gutenberg.org/ebooks/4239){:target="_blank"}: when there are more workers than work, pay falls and food gets dearer. He had centuries of history on his side, and yet it stopped being true not long after. During the nineteenth century, while Britain industrialised, wages and population began to rise together. In 2016, the last year of the dataset, the real wage was almost twenty times its level before the plague, in a country with almost twelve times as many people.

## Then and Now: War Made Labour Scarce Again

In the First World War it was the army that took the workers away. Millions of men left for the front, and from 1916 [single men could be conscripted](https://www.thegazette.co.uk/all-notices/content/100501){:target="_blank"}. The government asked employers to [take on women](https://nrscotland.gov.uk/learning-and-events/first-world-war/the-munitionettes-and-the-work-of-women-in-the-first-world-war/){:target="_blank"} in their place, against the wishes of many of the men who were still there, and unemployment all but vanished. The share of national income that goes to workers, the unemployment rate and weekly hours in the United Kingdom:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Labour share, whole economy excluding rents", "Unemployment rate", "Average weekly hours worked"]
)
data = data.loc["1905":"1925"]
```
{% endcapture %}
{% include ft-chart.html id="bd-then-now" src="/assets/data/article-charts.json" label="Labour share, unemployment rate and weekly hours in the UK, 1905 to 1925" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did the labour share of income, the unemployment rate and average weekly hours worked in the UK change between 1905 and 1925?" %}

**Workers' share of national income went from two thirds before the war to about three quarters in 1920.**

Once again part of the gain was taken as time off. After the war the eight-hour day spread quickly, and [more than four million British workers](https://www.ilo.org/resource/article/convention-no-1-landmark-workers-rights){:target="_blank"} got shorter days. The shortage itself was over by 1921, when a deep slump put many of them out of work, yet the shorter week stayed.

A factory can replace people with machines more easily than a medieval farm could, but the mechanism is the same. When workers are scarce I would look at unemployment, at hours and at labour's share of income together, because pay alone shows only part of what they gain. I did that for [five large economies after 2022](/articles/macroeconomic-indicators-finance-toolkit), when central banks raised their interest rates.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), 1250 to 2016 for England and 1905 to 1925 for the UK.

**How the series is built:** population is estimated for benchmark years and interpolated between them. Earnings and the real wage are based on daily wage rates of English labourers for the early centuries and on earnings in the UK for the modern period, and hours before 1770 on Humphries and Weisdorf (2016). Exports are mostly wool and woollen cloth, in 2013 prices, and coin is an end-of-year estimate in pounds of the time.

**What I did to it:** I indexed most series to the average of 1340 to 1347 and averaged the noisy ones over periods. Real pay per hour is earnings per head divided by weekly hours and by the consumer price index. Real GDP and exports are divided by population, and for coin per person I converted coin from millions of pounds and population from thousands before dividing. For the plague waves I compared the average real wage of the ten years after the first plague year with the ten years before, and the baseline does this for every year from 1260 to 1690. The windows overlap: the ten years after 1361 include the wave of 1369.

**Limits:** the figures are reconstructions, and the hours series is tentative. The real wage tracks particular groups of workers and one basket of goods. The plague figures cover England only, while the plague hit all of Europe. The plague-wave comparison rests on four waves, and with five-year windows instead of ten the 1369 wave shows a fall of 3.1%. The dataset is no longer updated and ends in 2016.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Stephen Broadberry, Bruce Campbell, Alexander Klein, Mark Overton and Bas van Leeuwen, "[British Economic Growth, 1270-1870](https://kar.kent.ac.uk/45320/){:target="_blank"}" (Cambridge University Press, 2015), the reconstruction of output and population that the dataset's early figures draw on. Jane Humphries and Jacob Weisdorf, "[Unreal Wages? Real Income and Economic Growth in England, 1260-1850](https://researchonline.lse.ac.uk/id/eprint/90328/){:target="_blank"}" (The Economic Journal, 2019), on why day wages overstate medieval incomes. Philip Slavin, "[Plague Strikes Back: The Pestis Secunda of 1361-62 and Its Demographic Consequences in England and Wales](https://www.stir.ac.uk/research/hub/publication/2233876){:target="_blank"}" (Journal of Medieval and Early Modern Studies, 2024), on the second wave.

{% include ft-charts-script.html %}
