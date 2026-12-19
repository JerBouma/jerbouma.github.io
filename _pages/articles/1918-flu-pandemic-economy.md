---
title: "The 1918 Flu and the Economy: 675,000 Dead, Output Up 9%"
seo_title: "Economic Impact of the 1918 Flu Pandemic on Markets and Output"
date: 2030-03-12 15:00:00 +0100
last_modified_at: 2030-03-12
permalink: /articles/1918-flu-pandemic-economy
excerpt: "The influenza of 1918 killed about 675,000 Americans, and the American economy hardly showed it. In India, where far more people died, output did fall."
description: "The economic impact of the 1918 flu pandemic in data: US share prices rose 6.9% in the deadliest months and real GDP grew 9.0% in 1918, while India's output fell 10.5%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 1918 a new kind of influenza swept through the United States while its soldiers were fighting in France. What it did to the economy depended on what people were allowed to keep doing."
cover:
  image: /assets/images/articles/1918-flu-pandemic-economy/cover.jpg
  alt: "A black and white photograph of a large wooden hall filled with rows of camp beds, with sick soldiers lying under blankets and men in white gowns sitting and standing between them."
  credit: "Emergency hospital during the influenza epidemic, Camp Funston, Kansas, about 1918, Otis Historical Archives, National Museum of Health and Medicine, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Emergency_hospital_during_Influenza_epidemic,_Camp_Funston,_Kansas_-_NCP_1603.jpg"
  position: "50% 55%"
  creator: "Otis Historical Archives, National Museum of Health and Medicine"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The United States had been at war since the spring of 1917, and by 1918 its factories, shipyards and mines were working flat out to supply the army in France. A new influenza had already passed through army camps that spring, and in the autumn it came back far deadlier. It spread across the country within weeks, and it killed young adults, the people who did the work, as often as the old and the very young. By the time it had run its course, the Centers for Disease Control and Prevention put the toll at about 675,000 Americans.[^cdc]

A disaster on that scale should show up in the economic figures. In the United States it is surprisingly hard to find, while in India it is plain to see. The difference between the two says a lot about how a pandemic costs an economy money, and I follow it with Robert Shiller's monthly share prices and the Global Macro Database, from the years before the war to 2020.

## Investors Looked Past the Autumn Wave

The flu came in three waves, in the spring of 1918, the autumn and the winter that followed, and the autumn wave did most of the killing, with October the worst month. On Wall Street, the news that mattered most that autumn came from France:

{% capture code_stocks %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2021-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the S&P Composite, the monthly average of daily closing prices
price = shiller["Price"].loc["1916-01":"1921-12"]
autumn_1918 = price["1918-11"] / price["1918-09"] - 1

# the same index in the prices of January 1916
cpi = shiller["Consumer Price Index"].loc["1916-01":"1921-12"]
after_inflation = price / cpi * cpi["1916-01"]
autumn_1918_after_inflation = after_inflation["1918-11"] / after_inflation["1918-09"] - 1

earnings = shiller["Earnings"].loc["1916-01":"1921-12"]
```
{% endcapture %}
{% include ft-chart.html id="flu-stocks" src="/assets/data/article-charts.json" label="Share prices in the United States, monthly, January 1916 to December 1921, before and after inflation, and the earnings per share of the S&P Composite" code=code_stocks mcp="In Robert Shiller's US stock market data, what were the price, the earnings and the consumer price index of the S&P Composite for each month from January 1916 to December 1921, and how much higher was the price in November 1918 than in September 1918?" %}

**Share prices were higher when the autumn wave ended than when it began.** They rose about 7% between September and November, and part of that rise was only inflation. The large falls in those years have other causes. The deepest came in 1917, the year the United States entered the war and taxed company profits to pay for it, when the index lost about a third.

The obvious reason why investors looked past the flu is the war itself. The Armistice was signed on 11 November 1918, in the middle of the autumn wave, and the end of the fighting mattered more for profits than an illness that passed through a city in a few weeks. That is my reading, and monthly prices can't separate the two. Robert Barro, José Ursúa and Joanna Weng did find a cost when they looked across many countries: where more people died of the flu, shares earned less after inflation.[^barro]

## The Factories Kept Running

The yearly output figures tell the same story as the share market. Real GDP is the output of the whole country after inflation, and in the year of the pandemic it grew faster than in almost any other year of the early twentieth century:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2021-12-31")

# real GDP in millions of dollars at constant prices
gdp = economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)
growth = gdp["United States"].pct_change().loc["1910":"1923"]

unemployment = economics.get_unemployment_rate(countries=["United States"], gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"].loc["1910":"1923"]
```
{% endcapture %}
{% include ft-chart.html id="flu-output" src="/assets/data/article-charts.json" label="Change in real GDP of the United States, yearly, 1910 to 1923, and the unemployment rate" code=code_output mcp="What was the yearly growth of the real GDP of the United States from 1910 to 1923 according to the Global Macro Database, and what was the unemployment rate in each of those years?" %}

**American output grew about 9% in 1918, and hardly anyone who wanted work was without it.** A year hides a lot, though, and the monthly record does show the flu. The National Bureau of Economic Research dates a recession from August 1918 to March 1919, which covers the autumn and winter waves.[^nber] François Velde went through the weekly and monthly series that survive, such as industrial output, retail sales and business failures, and found a downturn that was short and mild. Factory output dropped and was back within months, shops were hardly touched, and he puts most of the downturn on the end of the war rather than on the flu.[^velde]

The reason is in what was closed and for how long. Howard Markel and his co-authors went through the records of 43 American cities, and most of them closed schools and banned gatherings at the same time, usually for about four weeks.[^markel] Nobody proposed to close the factories, since the country was at war. So the flu took workers away for the days or weeks they were ill, and some of them for good, but it did not stop production. With so many young workers dead, the ones who were left became scarcer, and scarce labour pushes wages up. It is the same mechanism, on a far smaller scale, as [the rise of English wages after the Black Death](/articles/black-death-economic-effects).

## The Slump Came With the Peace

The hard years in American output are 1920 and 1921, when the economy went through a short but deep recession. Because they follow the pandemic so closely, the flu is often blamed for them. Prices point to another cause, the war's inflation and the way it was ended:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2021-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the change in the consumer price index on the same month a year before
inflation = shiller["Consumer Price Index"].pct_change(12).loc["1914-01":"1922-12"]

highest = inflation.idxmax(), inflation.max()
lowest = inflation.idxmin(), inflation.min()
```
{% endcapture %}
{% include ft-chart.html id="flu-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, monthly, January 1914 to December 1922, change on the same month a year before" code=code_prices mcp="In Robert Shiller's US stock market data, what was the consumer price index for each month from January 1913 to December 1922, and in which months was its change on a year before the highest and the lowest?" %}

**Prices had been rising fast for years, and in 1921 they fell almost as fast.** Inflation was a product of the war. It had been high since 1916, long before the autumn wave, and by the summer of 1920 prices were about twice what they had been before the war began. The Federal Reserve had kept its rates low to help the Treasury sell its war loans. Once those were placed it raised them, and the Federal Reserve Bank of New York's discount rate reached 7% in June 1920, the month in which inflation peaked.[^fed]

What followed is the slump people remember. Output fell for two years, unemployment rose to more than one in ten workers, and the share index lost about a third of its value from its high of 1919. None of this needs the flu to explain it, and Britain went through the same sequence of inflation, higher rates and falling prices in the same years. A caution belongs here, because the data shows the order of events and no more: the worst of the flu was over by the spring of 1919, and what a pandemic does to an economy years later is not something yearly figures can rule out.

## Where the Flu Did Cost Output

The United States got off lightly. Barro and his co-authors estimate that about 2% of the world's population died of the flu between 1918 and 1920, and the share of Americans who died was a quarter of that. In India it was about ten times the American rate, the highest of any large country:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2021-12-31")

countries = ["India", "Switzerland", "Sweden", "Netherlands", "Norway", "Denmark", "Spain", "United States"]
gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)

four = ["United States", "India", "Sweden", "Spain"]
indexed = (gdp[four] / gdp.loc["1917", four] * 100).loc["1913":"1923"]

change_in_1918 = gdp.pct_change().loc["1918"].sort_values()

# the six countries that stayed out of the war
neutral = ["Switzerland", "Sweden", "Netherlands", "Norway", "Denmark", "Spain"]
average_1917 = gdp[neutral].pct_change().loc["1917"].mean()
average_1918 = gdp[neutral].pct_change().loc["1918"].mean()
```
{% endcapture %}
{% include ft-chart.html id="flu-countries" src="/assets/data/article-charts.json" label="Real GDP of the United States, India, Sweden and Spain, yearly, 1913 to 1923, 1917 = 100, and the change in real GDP in 1918 in eight countries" code=code_countries mcp="What was the yearly growth of the real GDP of India, Switzerland, Sweden, the Netherlands, Norway, Denmark, Spain and the United States from 1916 to 1921 according to the Global Macro Database?" %}

**India's output fell by about a tenth in 1918, and came back the next year.** No fighting took place there, and most people worked on the land, where nobody could take over the work of the sick at harvest time. It is not a clean test, because the monsoon of 1918 failed as well and a yearly figure can't tell the two apart.

The countries that stayed out of the war, such as Sweden, Switzerland and Spain, look like a second test and turn out to be a poor one. Their output fell in 1918, but it had already fallen in 1917, before the flu, when the blockade and the submarine war cut their trade. Barro and his co-authors use the different death rates of many countries to separate the flu from the war, and estimate that the pandemic lowered output per person in the typical country by about 6%. Next to that estimate the United States is the exception, with a low death rate, a war economy at home and no fighting on its own soil.

## Then and Now: Fewer Deaths, More Closed Doors

The next pandemic of that size reached the United States in early 2020. This time the toll was far lower. About 351,000 Americans died of Covid-19 that year, a sixth of the 1918 rate once the larger population is taken into account.[^covid] Yet people were told to stay home for months, and offices, shops and restaurants closed:

{% capture code_2020 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)
growth = gdp["United States"].pct_change()
growth_2015_2021 = growth.loc["2015":"2021"]
growth_2015_2025 = growth.loc["2015":"2025"]

# real GDP of 2025 against 2019
level_2025_on_2019 = gdp.loc["2025", "United States"] / gdp.loc["2019", "United States"] - 1

unemployment = economics.get_unemployment_rate(countries=["United States"], gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"].loc["2015":"2021"]

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
price = shiller["Price"].loc["2019-01":"2021-12"]
march_on_february = price["2020-03"] / price["2020-02"] - 1
```
{% endcapture %}
{% include ft-chart.html id="flu-2020" src="/assets/data/article-charts.json" label="Change in real GDP of the United States, yearly, 2015 to 2021 and 2015 to 2025, the unemployment rate, and the S&P Composite, monthly, January 2019 to December 2021" code=code_2020 mcp="What was the yearly growth of the real GDP of the United States from 2015 to 2025 according to the Global Macro Database, what was the unemployment rate in those years, and what was the monthly price of the S&P Composite in Robert Shiller's data from January 2019 to December 2021?" %}

**The pandemic that killed far fewer people cost far more output in its first year.** American output fell about 2% in 2020, and unemployment jumped within weeks, something the closed schools of 1918 never caused. Share prices fell sharply in March and were back above their February level by the summer.

Output made up the loss within a year and kept growing after that. In 2025 it grew about 2%, and the American economy was about 15% larger than in 2019.

So for someone who has to judge what an epidemic will cost, the death toll says rather little about output. How much of the economy is shut and for how long says far more, and so does whatever else is going on at the time. In 1918 that was a war that kept every factory running and an inflation that ended in the slump of 1921. These are two episodes, and the first can't be separated from its war, so I would not put a number on the next one from them.

[^cdc]: [Centers for Disease Control and Prevention, the 1918 pandemic](https://archive.cdc.gov/www_cdc_gov/flu/pandemic-resources/1918-pandemic-h1n1.html){:target="_blank"}
[^barro]: [Robert Barro, José Ursúa and Joanna Weng, The Coronavirus and the Great Influenza Pandemic (NBER, 2020)](https://ideas.repec.org/p/nbr/nberwo/26866.html){:target="_blank"}
[^nber]: [National Bureau of Economic Research, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}
[^velde]: [François Velde, What Happened to the US Economy During the 1918 Influenza Pandemic? (Journal of Economic History, 2022)](https://ideas.repec.org/a/cup/jechis/v82y2022i1p284-326_8.html){:target="_blank"}
[^markel]: [Howard Markel and others, Nonpharmaceutical Interventions Implemented by US Cities During the 1918-1919 Influenza Pandemic (JAMA, 2007)](https://jamanetwork.com/journals/jama/fullarticle/208354){:target="_blank"}
[^fed]: [US House of Representatives, Federal Reserve Structure and the Development of Monetary Policy: 1915-1935 (1971)](https://fraser.stlouisfed.org/files/docs/historical/monetary_policy/FR_structure/HR_92_1_121971.pdf){:target="_blank"}
[^covid]: [Centers for Disease Control and Prevention, Mortality in the United States, 2020](https://www.cdc.gov/nchs/products/databriefs/db427.htm){:target="_blank"}

### Data and method

**Source:** [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index, its earnings and the consumer price index, for 1914 to 1922 and 2019 to 2021; and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for real GDP, unemployment and population, for 1910 to 1923 and 2015 to 2025. The death tolls, the dates of the recessions, the closures of cities and the Federal Reserve's rates come from the sources in the notes.

**How the series is built:** Shiller's index before 1926 is the Cowles Commission's reconstruction of American share prices, as the monthly average of daily closes, and his consumer price index is that of the Bureau of Labor Statistics from 1913. The Global Macro Database joins historical reconstructions of national accounts to the modern ones, per country and per year.

**What I did to it:** I compared the monthly share index of November 1918 with September, divided the index by consumer prices with January 1916 as the base, and took the change of consumer prices over twelve months. Real GDP became a yearly change, and an index with 1917 = 100 for four countries. The death rates of 1918 and 2020 are the tolls of the Centers for Disease Control and Prevention divided by the database's population of 103.3 million and 331.8 million.

**Limits:** yearly output can't show a downturn of a few months, and the pandemic's worst months share the year 1918 with ten months of war production. Monthly averages of share prices hide the days. Output of this period is reconstructed long after the fact, and for India and the smaller European countries the margins are wide. The estimates of deaths differ a lot between studies, most of all for India.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barro, José Ursúa and Joanna Weng, "[The Coronavirus and the Great Influenza Pandemic](https://ideas.repec.org/p/nbr/nberwo/26866.html){:target="_blank"}" (NBER Working Paper 26866, 2020), with the death rates per country. François Velde, "[What Happened to the US Economy During the 1918 Influenza Pandemic? A View Through High-Frequency Data](https://ideas.repec.org/a/cup/jechis/v82y2022i1p284-326_8.html){:target="_blank"}" (Journal of Economic History, 2022). Sergio Correia, Stephan Luck and Emil Verner, "[Pandemics Depress the Economy, Public Health Interventions Do Not](https://ideas.repec.org/a/cup/jechis/v82y2022i4p917-957_1.html){:target="_blank"}" (Journal of Economic History, 2022).

{% include ft-charts-script.html %}
