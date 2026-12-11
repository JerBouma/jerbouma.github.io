---
title: "The 1918 Flu and the Economy: 675,000 Dead, Output Up 9%"
seo_title: "Economic Impact of the 1918 Flu Pandemic on Markets and Output"
date: 2030-03-12 15:00:00 +0100
last_modified_at: 2030-03-12
permalink: /articles/1918-flu-pandemic-economy
excerpt: "The 1918 flu killed about 675,000 Americans, and in its deadliest months share prices rose 6.9% while the economy grew 9.0% over the year. In India, where far more died, output fell 10.5%."
description: "The economic impact of the 1918 flu pandemic in data: US share prices rose 6.9% in the deadliest months and real GDP grew 9.0% in 1918, while India's output fell 10.5%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The influenza of 1918 killed more people than the war it arrived in. In the American figures for share prices, output and jobs it is hard to find, and the reason says a lot about how a pandemic costs an economy money."
key_points:
  - "About 675,000 Americans died in the pandemic, most of them in the autumn of 1918, and the S&P Composite averaged 8.06 in November 1918 against 7.54 in September, 6.9% higher."
  - "Real GDP of the United States grew 9.0% in 1918 with unemployment at 1.4%, while India's real GDP fell 10.5% in the same year."
  - "The slump came two years later with falling prices, which were 15.8% lower in June 1921 than a year before, and in 2020 American output fell 2.1% in a pandemic with about a sixth of the death rate of 1918."
cover:
  image: /assets/images/articles/1918-flu-pandemic-economy/cover.jpg
  alt: "A black and white photograph of a large wooden hall filled with rows of camp beds, with sick soldiers lying under blankets and men in white gowns sitting and standing between them."
  credit: "Emergency hospital during the influenza epidemic, Camp Funston, Kansas, about 1918, Otis Historical Archives, National Museum of Health and Medicine, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Emergency_hospital_during_Influenza_epidemic,_Camp_Funston,_Kansas_-_NCP_1603.jpg"
  position: "50% 55%"
  creator: "Otis Historical Archives, National Museum of Health and Medicine"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In November 1918 the S&P Composite index of American shares averaged 8.06, which was 6.9% more than in September. In the month between them the influenza pandemic killed [an estimated 195,000 Americans](https://archive.cdc.gov/www_cdc_gov/flu/pandemic-resources/1918-commemoration/pandemic-timeline-1918.htm){:target="_blank"}. Over all of its waves the Centers for Disease Control and Prevention put the toll at [about 675,000 in the United States](https://archive.cdc.gov/www_cdc_gov/flu/pandemic-resources/1918-pandemic-h1n1.html){:target="_blank"}.

What did the 1918 flu do to the economy? In the yearly figures of the United States, very little: real GDP grew 9.0% in 1918 and the unemployment rate was 1.4%. The slump came in 1920 and 1921, together with falling prices, and the pandemic had passed by then. A pandemic costs output in two ways, through the people who can no longer work and through the activity that is stopped to avoid infection, and in 1918 the second was small in a country that was producing for a war. Where the first was much larger, as in India, output did fall. I follow the episode from 1910 to 1923 with Robert Shiller's monthly share prices and the Global Macro Database, and set it next to the United States in 2020.

## Share Prices Rose 6.9% in the Deadliest Months

The flu came to the United States in three waves, in the spring of 1918, the autumn and the winter that followed, and the autumn wave did most of the killing, with October the worst month. Share prices from 1916 to 1921, with the same index after inflation in the second tab and company earnings in the third:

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

**The index averaged 7.54 in September 1918 and 8.06 in November, a rise of 6.9%.** In no month from October 1918 to the end of 1919 was it below its September level, and in July 1919 it stood at 9.51.

Part of that rise is inflation. Consumer prices went up 3.8% in those two months alone, so after inflation the index gained 3.0%. Either way the deadliest weeks of the pandemic are a small rise on a chart that has two large falls in it, and both have other causes. The first ran from November 1916 to December 1917, when the index lost 33% in the year the United States entered the war and taxed company profits to pay for it. The second started in the summer of 1919.

The war is the obvious reason why investors looked past the flu. The Armistice was signed on 11 November 1918, in the middle of the autumn wave, and the end of the fighting mattered more for profits than an illness that passed through a city in a few weeks. That is my reading, and the monthly averages can't separate the two. Robert Barro, José Ursúa and Joanna Weng did find a cost in [their study of 48 countries](https://ideas.repec.org/p/nbr/nberwo/26866.html){:target="_blank"}: where more people died of the flu, the return on shares after inflation was lower.

## American Output Grew 9.0% in 1918

The output figures agree with the share market. The change in real GDP per year, which is the output of the country after inflation, with the unemployment rate in the second tab:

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

**The real GDP of the United States grew 9.0% in 1918, and 0.8% in 1919.** Between 1901 and 1940 only five years had faster growth than 1918. Unemployment was 1.4% of the labour force in both years, the lowest of the period in the chart.

A year hides a lot, and the monthly record does show the flu. The National Bureau of Economic Research dates [a recession from August 1918 to March 1919](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}, seven months that cover the autumn and winter waves. François Velde went through the weekly and monthly series that survive, such as industrial output, retail sales and business failures, and [found a recession that was short and moderate](https://ideas.repec.org/a/cup/jechis/v82y2022i1p284-326_8.html){:target="_blank"} next to the one of 1920 and 1921. Industrial output fell sharply and was back within months, retail trade was hardly touched, and he puts most of the downturn on the end of the war.

The reason is in what was closed and for how long. Cities shut their schools and banned public gatherings. [Howard Markel and his co-authors](https://jamanetwork.com/journals/jama/fullarticle/208354){:target="_blank"} went through 43 American cities and found that combination in 34 of them, for a median of four weeks. Factories, shipyards and mines kept working, because the country was at war and nobody proposed to stop them. So the pandemic took workers away for the days or weeks they were ill, and about 0.65% of the population for good, but it did not stop production.

The dead were also young for an epidemic. Mortality was high among people of 20 to 40, the ages at which people work. That made labour scarcer, which pushes wages up for those who are left, and Thomas Garrett found [faster wage growth in manufacturing](https://www.stlouisfed.org/-/media/project/frbstl/stlouisfed/files/pdfs/community-development/research-reports/pandemic_flu_report.pdf){:target="_blank"} between 1914 and 1919 in the cities and states where more people had died. It is the same mechanism, on a far smaller scale, as [the doubling of English real wages after the Black Death](/articles/black-death-economic-effects).

## The Slump Came in 1920, With Falling Prices

The bad years of the chart above are 1920 and 1921, and the flu is often blamed for them because they follow it so closely. The price figures point to another cause. Consumer price inflation in the United States per month, as the change on the same month a year before:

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

**Inflation reached 23.7% in June 1920, and a year later prices were 15.8% lower than they had been in that month.**

The inflation was the war's. It passed 10% in October 1916, two years before the autumn wave, and it averaged 17% over the months of 1918. Consumer prices in June 1920 were a little more than twice those of January 1914. The Federal Reserve had kept its rates low to help the Treasury sell its war loans, and once those were placed it raised them. The discount rate of the Federal Reserve Bank of New York [went to 7% on 1 June 1920](https://fraser.stlouisfed.org/files/docs/historical/monetary_policy/FR_structure/HR_92_1_121971.pdf){:target="_blank"}, the month in which inflation peaked.

What followed is the slump people remember. Real GDP fell 0.9% in 1920 and 2.3% in 1921, unemployment went from 1.4% to 11.7%, and the share index lost 32% between July 1919 and August 1921. Company earnings per share fell from 0.93 at the end of 1919 to 0.29 at the end of 1921.

None of this needs the flu to explain it. Britain went through the same sequence of inflation, higher rates and falling prices in the same two years. A caution belongs here, because the data shows the order of events and no more than that: the worst of the pandemic was over by the spring of 1919, the recession began in January 1920, and what a pandemic does to an economy years later is not something yearly figures can rule out.

## India Lost 10.5% of Its Output in 1918

The United States got off lightly. Barro, Ursúa and Weng estimate that 2.1% of the world's population died of the flu between 1918 and 1920, about 40 million people. For the United States they arrive at 0.5%, and for India at 5.2%, the highest rate of the large countries. Real GDP of four countries with 1917 set to 100, and the change in 1918 for a wider group in the second tab:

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

**India's real GDP fell 10.5% in 1918, the largest fall of any year between 1901 and 1946 in this series.** In 1919 it rose 11.4% and was back within 0.3% of its level of 1917.

India is as close to a clean case as the period offers. No fighting took place there, and most of its people worked on the land, where nobody could take over the work of the sick at harvest time. It is not entirely clean, because the monsoon of 1918 failed as well and the two can't be told apart in a yearly figure.

The countries that stayed out of the war look like a second test and turn out to be a poor one. Their output fell by 5.4% on average in 1918, but it had fallen by 6.2% in 1917, before the flu, when the blockade and the submarine war cut their trade. Barro and his co-authors use the differences in death rates between countries to separate the flu from the war. They estimate that the pandemic lowered GDP per person in the typical country by 6%, and consumption by 8%.

Set against that estimate, the American figures are the exception. The country had a low death rate, a war boom at home and no fighting on its soil, and its yearly output shows nothing.

## Then and Now: In 2020 Fewer Died and Output Fell

The next pandemic of that size reached the United States in early 2020. The same yearly series for 2015 to 2021, with unemployment and share prices in the other tabs:

{% capture code_2020 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2021-12-31")

gdp = economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)
growth = gdp["United States"].pct_change().loc["2015":"2021"]

unemployment = economics.get_unemployment_rate(countries=["United States"], gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"].loc["2015":"2021"]

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
price = shiller["Price"].loc["2019-01":"2021-12"]
march_on_february = price["2020-03"] / price["2020-02"] - 1
```
{% endcapture %}
{% include ft-chart.html id="flu-2020" src="/assets/data/article-charts.json" label="Change in real GDP of the United States, yearly, 2015 to 2021, the unemployment rate, and the S&P Composite, monthly, January 2019 to December 2021" code=code_2020 mcp="What was the yearly growth of the real GDP of the United States from 2015 to 2021 according to the Global Macro Database, what was the unemployment rate in those years, and what was the monthly price of the S&P Composite in Robert Shiller's data from January 2019 to December 2021?" %}

**American real GDP fell 2.1% in 2020, and unemployment averaged 8.1% against 3.7% the year before.** The share index averaged 19.1% less in March 2020 than in February, was above its February level again in August, and ended 2021 43% higher.

The death toll ran the other way. About 351,000 Americans [died of Covid-19 in 2020](https://www.cdc.gov/nchs/products/databriefs/db427.htm){:target="_blank"}, which is 0.11% of the population, a sixth of the rate of 1918. So the pandemic that killed far fewer people cost far more output in its first year. In 2020 people stayed home and governments closed workplaces for months, and that stopped activity on a scale the four weeks of closed schools in 1918 never did. Whether closing more costs more is a separate question. Sergio Correia, Stephan Luck and Emil Verner compared American cities in 1918 and found that [those which intervened faster and more strictly did not do worse afterwards](https://ideas.repec.org/a/cup/jechis/v82y2022i4p917-957_1.html){:target="_blank"}.

For someone who has to judge the cost of an epidemic, the two episodes point to the same series. The number of deaths says little about output. Hours worked, unemployment and how much of the economy is shut say much more, and they moved within weeks in 2020 where the yearly figures of 1918 show nothing. What else is going on matters as much, and in 1918 that was a war that kept every factory running and an inflation that ended in the slump of 1921. These are two episodes, and the first can't be separated from its war, so I would not put a number on the next one from them.

### Data and method

**Source:** [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index, its earnings and the consumer price index, for 1914 to 1922 and 2019 to 2021; and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for real GDP, unemployment and population, for 1910 to 1923 and 2015 to 2021. The death tolls, the dates of the recessions and the closures of cities come from the sources linked in the text.

**How the series is built:** Shiller's index before 1926 is the Cowles Commission's reconstruction of American share prices, as the monthly average of daily closes, and his consumer price index is that of the Bureau of Labor Statistics from 1913. The Global Macro Database joins historical reconstructions of national accounts to the modern ones, per country and per year.

**What I did to it:** I compared the monthly share index of November 1918 with September, divided the index by consumer prices with January 1916 as the base, and took the change of consumer prices over twelve months. Real GDP became a yearly change, and an index with 1917 = 100 for four countries. The death rates of 1918 and 2020 are the tolls of the Centers for Disease Control and Prevention divided by the database's population of 103.3 million and 331.8 million.

**Limits:** yearly output can't show a downturn of a few months, and the pandemic's worst months share the year 1918 with ten months of war production. Monthly averages of share prices hide the days. Output of this period is reconstructed long after the fact, and for India and the smaller European countries the margins are wide. The estimates of deaths differ a lot between studies, most of all for India.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barro, José Ursúa and Joanna Weng, "[The Coronavirus and the Great Influenza Pandemic](https://ideas.repec.org/p/nbr/nberwo/26866.html){:target="_blank"}" (NBER Working Paper 26866, 2020), with the death rates per country. François Velde, "[What Happened to the US Economy During the 1918 Influenza Pandemic? A View Through High-Frequency Data](https://ideas.repec.org/a/cup/jechis/v82y2022i1p284-326_8.html){:target="_blank"}" (Journal of Economic History, 2022). Sergio Correia, Stephan Luck and Emil Verner, "[Pandemics Depress the Economy, Public Health Interventions Do Not](https://ideas.repec.org/a/cup/jechis/v82y2022i4p917-957_1.html){:target="_blank"}" (Journal of Economic History, 2022).

{% include ft-charts-script.html %}
