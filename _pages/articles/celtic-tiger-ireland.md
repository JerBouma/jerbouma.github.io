---
title: "Ireland's Celtic Tiger: How a Poor Country Caught Up"
seo_title: "The Celtic Tiger Explained: How Ireland Caught Up With Britain"
date: 2036-07-29 15:00:00 +0200
last_modified_at: 2036-07-29
permalink: /articles/celtic-tiger-ireland
excerpt: "In 1987 Ireland produced about two-thirds as much per person as Britain, and its young people were leaving by the tens of thousands. Twelve years later it produced more per person than Britain did."
description: "The Celtic Tiger explained: how Ireland went from debt, emigration and 19% unemployment in 1987 to more output per person than Britain by the late 1990s, and what drove it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For more than a century Ireland's young people had left to find work abroad. In the 1990s the work came to Ireland instead, and with it a decade of growth that no other country in Western Europe matched."
cover:
  image: /assets/images/articles/celtic-tiger-ireland/cover.jpg
  alt: "The Intel chip plant at Leixlip seen across trees on a winter afternoon: dark brown factory buildings and tall chimney towers, with red, green and yellow construction cranes against a pale blue sky."
  credit: "Intel, Leixlip, Co. Kildare, 4 December 2021, photo by Leimanbhradain, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Intel-3338,_Leixlip,_Co._Kildare,_Ireland.jpg"
  position: "50% 50%"
  creator: "Leimanbhradain"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In 1989 about 44,000 more people left Ireland than moved there, in a country of three and a half million.[^emigration] Most of them were young, and they went to London, Boston and Sydney because there was no work for them at home. Almost one in five Irish workers had no job, and the government owed almost as much as the whole economy produced in a year. Five years later a London economist at Morgan Stanley, Kevin Gardiner, wrote a report on the same country and called it 'The Irish Economy: A Celtic Tiger', after the fast-growing economies of East Asia.[^tiger]

How did one of the poorest countries of Western Europe catch up with its neighbours in about a decade? It sold the world what foreign factories made on its soil. A low tax on company profits, a place inside the European single market and a young, English-speaking workforce brought in American firms, while a deal on wages and hard cuts in public spending in 1987 made room for them to grow. I follow it in the Global Macro Database, yearly from 1980.

## In 1987 the State Owed More Than the Economy Produced

The trouble went back to the late 1970s, when governments borrowed to cut taxes and hire public servants in the hope that growth would pay for it.[^hw] The oil shock of 1979 and the high interest rates that followed ended that hope. Taxes went up in the early 1980s, but the interest kept adding to the debt, and by the time Charles Haughey's Fianna Fáil government took office in March 1987 it was larger than a year of the country's output:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2007-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries="Ireland")
```
{% endcapture %}
{% include ft-chart.html id="cel-debt" src="/assets/data/article-charts.json" label="Government debt of Ireland as a share of GDP, yearly from 1980 to 2007" code=code_debt mcp="According to the Global Macro Database, what was the government debt of Ireland as a percentage of GDP in each year from 1980 to 2007?" %}

**In 1987 Irish government debt was about 110% of GDP, the highest it would be until the bank crisis two decades later.**

The new government cut spending hard. Ray MacSharry, the finance minister, cut so deeply that he became known as 'Mac the Knife'. In the autumn of 1987 the government, employers, unions and farmers agreed the Programme for National Recovery: unions accepted pay rises of 2.5% a year for three years, and the government cut income tax in return.[^pnr] It was the first of a series of such deals that ran for twenty years. Next to that, the cuts came at a good moment, with falling interest rates and a growing British economy buying Irish goods, so the economy grew while the state brought its deficit down. How much the cuts themselves did for growth is a question economists disagree on, and these series can't settle it, because they show the timing and not the cause.

## Foreign Factories Turned Ireland Into an Exporter

The growth itself came from abroad. From the start of the 1980s Ireland taxed the profits of manufacturing firms at only 10%, and its Industrial Development Authority went looking for American companies that wanted a base in Europe.[^tax] In 1989 Intel chose a former stud farm at Leixlip, west of Dublin, for its European base, and it made its first chips there in 1993.[^intel] Computer makers, software firms and drug companies followed. When the European single market opened at the start of 1993, a factory in Ireland could sell across the whole European Community without customs checks. Ireland also offered something the other poorer members of the European Union could not: workers who spoke English, many of them from the first generation to go to secondary school for free, from 1967. Exports grew far faster than the economy:

{% capture code_exports %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2007-12-31")

exports = economics.get_exports_to_gdp_ratio(countries=["Ireland", "United Kingdom"])
```
{% endcapture %}
{% include ft-chart.html id="cel-exports" src="/assets/data/article-charts.json" label="Exports of goods and services of Ireland and the United Kingdom as a share of GDP, yearly from 1980 to 2007" code=code_exports mcp="According to the Global Macro Database, what were the exports of goods and services of Ireland and the United Kingdom as a percentage of GDP in each year from 1980 to 2007?" %}

**Irish exports went from about half the size of GDP in 1987 to almost as large as GDP in 2000.**

A ratio close to 100% sounds impossible, but exports are counted at their full value and GDP only counts what was added in Ireland. A computer assembled in Limerick from chips and screens made elsewhere adds to exports the full price of the computer. Britain, a much larger economy that makes more for itself, sold about a quarter of its output abroad over the whole period. European money helped as well. From 1989 the European Community doubled its structural funds for its poorer regions, and in Ireland they paid for roads and training. The foreign firms did most of the work, and that left Ireland dependent on decisions made in boardrooms in California and New York.

## The Jobs Came and the Emigrants Came Home

For most Irish families the boom meant work. In the 1980s many young people went abroad because there was nothing for them at home, and at the end of the decade so many left that the population shrank. The cuts and the pay deal of 1987 did not change that at first: unemployment was as high in 1991 as in 1987, and only from the middle of the 1990s did the new firms, and the shops, builders and services around them, hire in large numbers:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2007-12-31")

unemployment = economics.get_unemployment_rate(countries=["Ireland", "United Kingdom"], gmdb_source=True)
population = economics.get_population_statistics(countries="Ireland", gmdb_source=True)
```
{% endcapture %}
{% include ft-chart.html id="cel-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of Ireland and the United Kingdom and population of Ireland, yearly from 1980 to 2007" code=code_jobs mcp="According to the Global Macro Database, what were the unemployment rates of Ireland and the United Kingdom and the population of Ireland in each year from 1980 to 2007?" %}

**Irish unemployment fell from about 15% in 1994 to under 5% in 2000, below Britain's.**

The people who had left started coming back, and from the late 1990s they were joined by newcomers from the rest of Europe, most of all after Poland and nine other countries joined the European Union in 2004. Ireland had about 3.5 million people at the end of the 1980s and about 4.4 million by 2007. For a country that had lost people to emigration for most of the 150 years since the Famine of the 1840s, that was a very large change: the 1990s were the decade in which young people could stay.

## By the Late 1990s Ireland Produced More per Person Than Britain

From 1995 to 2000 the Irish economy grew by close to 10% a year, a pace normally seen in East Asia and not in Western Europe. Output per person, the measure of how much an economy produces for each resident, rose with it. Ireland had always measured itself against Britain, its former ruler and its largest trading partner:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Ireland", "United Kingdom", "Germany"], usd=True)
per_person_to_2008 = per_person.loc["1985":"2008"]
per_person_to_2025 = per_person.loc["1985":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cel-gdp" src="/assets/data/article-charts.json" label="Real GDP per person of Ireland, the United Kingdom and Germany in US dollars at constant prices, yearly from 1985 to 2008 and from 1985 to 2025" code=code_gdp mcp="According to the Global Macro Database, what was the real GDP per person in US dollars at constant prices of Ireland, the United Kingdom and Germany in each year from 1985 to 2025?" %}

**Ireland's output per person went from about two-thirds of Britain's in 1987 to more than Britain's in 1999.**

That comparison flatters Ireland somewhat. Part of what foreign firms produced in Ireland left the country as profits, so the income of Irish residents, measured by gross national product, was smaller than GDP, and the gap between the two was larger in Ireland than in any other industrial country.[^hw] On either measure the 1990s were the decade in which Ireland caught up.

After 2000 the boom changed character. The factories added jobs more slowly, and the growth moved into building houses, paid for by Irish banks that borrowed cheaply abroad once Ireland was in the euro. That second boom ended in the crash of 2008 (see [the Irish property crash](/articles/ireland-property-crash-2008)), and output per person fell back by about a tenth. The ground won in the 1990s, an economy built on exports, held through it. In 2025 Ireland's GDP per person was about $105,000, more than twice Britain's, though much of that last step comes from the accounts of multinationals rather than from Irish pay packets.

## Then and Now: In 2015 Ireland Grew a Quarter on Paper

The foreign firms that made the Celtic Tiger also make Irish figures hard to read, and in 2015 that went to an extreme. A handful of large drug and technology companies moved the ownership of their patents and other intellectual property to their Irish companies. The profits that came with them were counted in Irish GDP, even though few new jobs or factories came along:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2004-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product(countries=["Ireland", "United Kingdom"], inflation_adjusted=True, growth=True)
growth = growth.loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cel-growth" src="/assets/data/article-charts.json" label="Real GDP growth of Ireland and the United Kingdom, yearly from 2005 to 2025" code=code_growth mcp="According to the Global Macro Database, by how much did the real GDP of Ireland and the United Kingdom grow in each year from 2005 to 2025?" %}

**In 2015 Ireland's real GDP grew by about 25%, while Britain's grew by about 2%.**

When the Central Statistics Office published the figure in July 2016, at first as 26.3%, few people believed it, and the economist Paul Krugman called it 'leprechaun economics'.[^krugman] A review group was set up that autumn, and from July 2017 the office also publishes modified gross national income, which leaves out most of the profits and assets that are in Ireland only on paper.[^cso] It is the same mechanism that lifted Ireland in the 1990s, foreign companies choosing it for their profits as well as their plants, and once Ireland was rich it made the headline figure much less useful. For judging the Irish economy after 2015, the series I would watch are employment and modified national income, and how much of the corporation tax comes from a handful of very large firms.

[^emigration]: [Central Statistics Office, Population and Labour Force Projections 2017-2051, migration assumptions](https://www.cso.ie/en/releasesandpublications/ep/p-plfp/populationandlabourforceprojections2017-2051/migrationassumptions/){:target="_blank"}
[^tiger]: [The Irish Times, The man who coined the term Celtic Tiger avoids clichés like the plague, 2017](https://www.irishtimes.com/business/economy/the-man-who-coined-the-term-celtic-tiger-avoids-clich%C3%A9s-like-the-plague-1.3047877){:target="_blank"}
[^pnr]: [The Irish Times, 20 years of social partnership agreements, 1987-2007, 4 August 2008](https://www.irishtimes.com/news/20-years-of-social-partnership-agreements-1987-2007-1.926032){:target="_blank"}
[^tax]: [The Irish Times, Ireland's 12.5% corporate tax rate: Calling time after 24 years, 2021](https://www.irishtimes.com/news/politics/ireland-s-12-5-corporate-tax-rate-calling-time-after-24-years-1.4694268){:target="_blank"}
[^intel]: [The Irish Times, How Intel ended up investing billions in Ireland, 2021](https://www.irishtimes.com/business/technology/how-intel-ended-up-investing-billions-in-ireland-1.4520200){:target="_blank"}
[^hw]: [Patrick Honohan and Brendan Walsh, Catching Up with the Leaders: The Irish Hare, Brookings Papers on Economic Activity (2002)](https://www.brookings.edu/articles/catching-up-with-the-leaders-the-irish-hare/){:target="_blank"}
[^krugman]: [The Irish Times, Do not be fooled by bizarre fiction of CSO growth figures, 13 July 2016](https://www.irishtimes.com/business/economy/do-not-be-fooled-by-bizarre-fiction-of-cso-growth-figures-1.2719555){:target="_blank"}
[^cso]: [Central Statistics Office, National Income and Expenditure 2017, frequently asked questions](https://www.cso.ie/en/methods/nationalaccounts/din/nie2017faq/){:target="_blank"}

### Data and method

**Source:** government debt, exports, unemployment, population, real GDP per person and real GDP growth are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly, for Ireland, the United Kingdom and Germany from 1980 to 2025.

**How the series is built:** government debt is general government gross debt as a share of nominal GDP. Exports are exports of goods and services as a share of nominal GDP. Unemployment is the share of the labour force without work and looking for it. Real GDP per person is GDP at constant prices divided by the population, converted to US dollars by the database, so it shows growth in real terms and a rough comparison of levels at market exchange rates. The OECD's GDP per person at purchasing power parity tells the same story, with Ireland passing the United Kingdom in 1998.

**What I did to it:** nothing beyond selecting the years. The charts start in 1980, or 1985 for output per person, so the crisis of the 1980s is visible before the boom.

**Limits:** Irish GDP includes the profits of foreign multinationals that leave the country, which makes it larger than what Irish residents earn, already in the 1990s and far more so after 2015. The comparison of levels across countries depends on the exchange rate used for the conversion. These series show the timing of the boom and its size, not which policy caused how much of it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Patrick Honohan and Brendan Walsh, "[Catching Up with the Leaders: The Irish Hare](https://www.brookings.edu/articles/catching-up-with-the-leaders-the-irish-hare/){:target="_blank"}", Brookings Papers on Economic Activity (2002), on what caused the boom and how much of it was catching up. The Economic Statistics Review Group, "[Report of the Economic Statistics Review Group](https://www.cso.ie/en/media/csoie/newsevents/documents/reportoftheeconomicstatisticsreviewgroup/Economic_Statistics_Review_%28ESRG%29_Report_Dec_2016.pdf){:target="_blank"}" (Central Statistics Office, December 2016), on why Irish GDP stopped measuring Irish incomes and the measures that replaced it.

{% include ft-charts-script.html %}
