---
title: "Germany's Trade Surplus: From Deficit to Almost 9% of GDP"
seo_title: "Germany's Trade Surplus After the Euro: How It Grew"
date: 2038-07-13 15:00:00 +0200
last_modified_at: 2038-07-13
permalink: /articles/germany-trade-surplus
excerpt: "In 2000 Germany spent more abroad than it earned. By 2016 its surplus was almost 9% of GDP, after years in which German pay stood still while it rose by a quarter in Spain."
description: "Germany's trade surplus explained in data: from a deficit in 2000 to almost 9% of GDP in 2016, as labour costs stood still and investment fell, and where it stood in 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When the euro started, Germany was the economy everyone worried about. Within a decade it sold far more to the rest of the world than it bought, and its neighbours and partners started to complain."
cover:
  image: /assets/images/articles/germany-trade-surplus/cover.jpg
  alt: "Aerial photograph of the Volkswagen plant in Emden in northern Germany in July 2010, with large factory halls next to fields of thousands of new cars parked in rows, waiting to be shipped, between green farmland."
  credit: "Aerial view of the Volkswagen plant in Emden, July 2010, Bin im Garten, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Flug_Emden_2010_085.JPG"
  position: "50% 50%"
  creator: "Bin im Garten"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

When the euro started in January 1999, Germany was the country people worried about. It grew more slowly than most other members, more than one in twelve of its workers had no job, and it still paid for rebuilding the east after reunification. In the newspapers it became 'the sick man of Europe'. And the country famous for its exports bought more from the rest of the world than it sold.

How did that country end up with one of the largest surpluses in the world? Within a few years of the euro, German wages stood still while they rose fast in Spain and Italy, and Germans invested less at home and saved more. By 2016 the surplus was almost 9% of GDP. It matters because a surplus on one side always means deficits elsewhere, and inside a currency union the countries with the deficits can't let their currency fall to close them. I follow the current account in the Global Macro Database from 1980 to 2025 and unit labour costs in the statistics of the OECD.

## From a Deficit to One of the Largest Surpluses

The current account is what a country earns from the rest of the world, through its exports and its income from abroad, minus what it spends there. Most people call a positive balance a trade surplus, and for Germany the two are close. West Germany had run a surplus for most of the 1980s. Then the wall came down, and from 1990 the country spent heavily on the east: money for roads, pensions and wages flowed in, and the new states bought far more than they produced. The balance turned negative and stayed there for a decade:

{% capture code_balance %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

balance = economics.get_current_account_balance_to_gdp_ratio(countries="Germany")
```
{% endcapture %}
{% include ft-chart.html id="gts-balance" src="/assets/data/article-charts.json" label="Current account balance of Germany as a percentage of GDP, 1980 to 2020 and 1980 to 2025" code=code_balance mcp="According to the Global Macro Database, what was the current account balance of Germany as a share of GDP in each year from 1980 to 2025?" %}

**In 2016 Germany's surplus was almost 9% of GDP, almost twice what West Germany had earned before the wall came down.**

So part of the story is a return. The deficit of the 1990s was the cost of reunification, which I wrote about in [the article on the Bundesbank after 1990](/articles/german-reunification-bundesbank), and once that bill shrank the old pattern came back. The balance was positive again from 2002. What was new is how far it went. After 2008 the surpluses of China and Japan shrank, while Germany's kept growing, and from 2016 to 2019 it was larger in dollars than either of theirs.

## Pay Stood Still While It Rose in Spain and Italy

What a country sells abroad depends a great deal on its costs. Unit labour costs measure what employers pay their staff, wages and social contributions together, for each unit of output. They stay flat when pay rises only as fast as output per hour. In Germany they hardly moved for almost a decade. Unions and employers agreed on small pay rises to save jobs, many companies left the industry-wide agreements or used clauses that let them pay less, and in March 2003 Chancellor Gerhard Schröder announced his Agenda 2010, which cut benefits for the long-term unemployed from January 2005 (the Hartz IV reform). Elsewhere in the euro area pay kept rising:

{% capture code_costs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

costs = economics.get_unit_labour_costs(countries=["Germany", "Italy", "Spain"])

# set the average of 1999 to 100
costs = costs / costs.loc["1999Q1":"1999Q4"].mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="gts-costs" src="/assets/data/article-charts.json" label="Unit labour costs of Germany, Italy and Spain, quarterly, 1999 to 2008 and 1999 to 2025" code=code_costs mcp="Using the OECD unit labour costs, how did the unit labour costs of Germany, Italy and Spain change from 1999 to 2025, with the average of 1999 set to 100?" %}

**By 2007 German labour costs were where they had been in 1999, while Spain's had risen by more than a quarter and Italy's by more than a fifth.**

A German car or machine became cheaper against a Spanish or Italian one every year, and with one currency there was no exchange rate left to undo that. At home the price was paid by workers: pay after inflation fell for many of them, and unemployment reached 11% in 2005 before it fell for more than a decade. Christian Dustmann and three co-authors argued in 2014 that the reforms were not the main cause. In their reading the way German unions, employers and works councils set pay let them react flexibly to the pressure, and that flexibility started well before Schröder's plan.[^dustmann] The costs data fits that: they were already flat from the mid-1990s.

After 2008 the roles turned. German pay rose faster than output per hour, while Spain cut its costs in the crisis. By 2025 the three countries had ended up almost level again, with German costs about 65% above 1999, Italy's about 63% and Spain's about 72%.

## Germans Saved More and Invested Less

Cheaper exports are only half of the story. A surplus also means that a country saves more of its income than it spends on new machines, buildings and homes at home, and lends the rest abroad. For Germany the two halves came one after the other:

{% capture code_saving %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1991-01-01", end_date="2020-12-31")

investment = economics.get_investment_to_gdp_ratio(countries="Germany")
balance = economics.get_current_account_balance_to_gdp_ratio(countries="Germany")

# what the country saves is what it invests plus what it lends abroad
saving = balance + investment
```
{% endcapture %}
{% include ft-chart.html id="gts-saving" src="/assets/data/article-charts.json" label="Saving and investment in Germany as a percentage of GDP, 1991 to 2020" code=code_saving mcp="According to the Global Macro Database, what were the investment to GDP ratio and the current account balance of Germany in each year from 1991 to 2020, and what was saving as their sum?" %}

**In the first years of the euro the surplus came from investment falling, from about 24% of GDP in 2000 to 19% in 2005, and after that from saving rising.**

In the early 2000s the building boom of the reunification years was over, and German companies held back. Some of the money that German banks and savers would have put into the home economy went to Spain, Ireland and the United States instead, where it financed the booms that ended in 2008. From 2005 the other half took over. Companies earned more on what they sold abroad and kept much of it. Next to that, the government cut its deficit and from 2014 ran a surplus. By 2018 Germany saved about 30% of its income and invested little more than a fifth.

## The South Closed Its Deficits and Germany Kept Its Surplus

The deficits on the other side were to a large part in Europe. When the euro crisis came, the countries that had borrowed had to stop, and they did so quickly. Spain's deficit closed within five years of 2007, mostly because it imported far less in a deep recession with one worker in four out of work, which I followed in [the article on Spain's bank rescue](/articles/spain-bank-rescue-2012). Germany's balance went the other way:

{% capture code_south %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2019-12-31")

balances = economics.get_current_account_balance_to_gdp_ratio(countries=["Germany", "Italy", "Spain"])
```
{% endcapture %}
{% include ft-chart.html id="gts-south" src="/assets/data/article-charts.json" label="Current account balances of Germany, Spain and Italy as a percentage of GDP, 1999 to 2019" code=code_south mcp="According to the Global Macro Database, what were the current account balances of Germany, Italy and Spain as a share of GDP in each year from 1999 to 2019?" %}

**From 2013 all three had a surplus, and by 2016 Germany's was larger than at any point before the crisis.**

So the adjustment was done by the south alone, with lower wages and fewer jobs. From then on Germany earned its surplus from the rest of the world, with cars for China and machines for the United States, and a euro that was weaker than a German currency would have been. That drew criticism from abroad. Ben Bernanke, who had left the Federal Reserve a year earlier, wrote in 2015 that the euro was "too weak (given German wages and production costs) to be consistent with balanced German trade", and that "in a slow-growing world that is short aggregate demand, Germany's trade surplus is a problem".[^bernanke] The European Commission and the IMF asked Germany for years to invest more at home. My reading is that the surplus was mostly the result of choices in pay and spending that made sense to each company and household, and that nobody in particular decided on it, which is also why it was so hard to change.

## Then and Now: Dearer Energy Cut the Surplus in 2022

A surplus also depends on what a country pays for what it buys. Germany imports almost all of its oil and gas, and for years it bought much of its gas from Russia at low prices. When Russia invaded Ukraine in February 2022 and cut its gas deliveries to Europe, those prices shot up, as I followed in [the article on Europe's gas prices](/articles/europe-gas-prices-2022). The terms of trade, the prices of what Germany sells abroad against the prices of what it buys, fell fast:

{% capture code_energy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

terms_of_trade = economics.get_terms_of_trade(countries="Germany")
balance = economics.get_current_account_balance_to_gdp_ratio(countries="Germany")

terms_of_trade = terms_of_trade.loc["2019-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="gts-energy" src="/assets/data/article-charts.json" label="Terms of trade of Germany, monthly, 2019 to 2025, and its current account balance as a percentage of GDP, 2015 to 2025" code=code_energy mcp="Using the OECD data, what were the terms of trade of Germany in each month from January 2019 to December 2025, and according to the Global Macro Database its current account balance as a share of GDP from 2015 to 2025?" %}

**By August 2022 each German export paid for about an eighth fewer imports than at the start of 2021, and the surplus fell from 7.0% of GDP in 2021 to 4.1% in 2022.**

Energy prices came down again in 2023, and the surplus recovered to 5.9% of GDP in 2024. In 2025, the year the United States raised its import tariffs, it was 4.5% of GDP, a first estimate. That is a surplus most countries would call large, but the balance of the world had moved: in dollars China's surplus was about three times Germany's in 2025.

For a professional watching for the next turn, the series to follow are the same ones that built the surplus: unit labour costs against the rest of the euro area, investment at home against saving, and the terms of trade for what energy does to the bill. In 2022 dearer energy took about three percentage points of GDP off the surplus within a year, and the pay restraint of a decade could not stop that.

[^dustmann]: [Christian Dustmann, Bernd Fitzenberger, Uta Schönberg and Alexandra Spitz-Oener, "From Sick Man of Europe to Economic Superstar: Germany's Resurgent Economy" (Journal of Economic Perspectives, 28(1), 2014, pages 167 to 188)](https://www.aeaweb.org/articles?id=10.1257/jep.28.1.167){:target="_blank"}
[^bernanke]: [Ben S. Bernanke, "Germany's trade surplus is a problem" (Brookings, 3 April 2015)](https://www.brookings.edu/articles/germanys-trade-surplus-is-a-problem/){:target="_blank"}

### Data and method

**Source:** the current account balances, investment and GDP in US dollars come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly from 1980 to 2025. Unit labour costs are the OECD's, quarterly from 1999 to 2025, and the terms of trade the OECD's, monthly from January 2019 to December 2025.

**How the series is built:** the current account is the balance of trade in goods and services plus the net income and transfers from abroad, as a share of nominal GDP. Up to 1990 the figures are for West Germany. Unit labour costs are the pay of employees, including social contributions, per unit of real output, in each country's own currency. The terms of trade are export prices divided by import prices, 2015 = 100.

**What I did to it:** I set unit labour costs to 100 at their average of 1999, the year the euro started. Saving is the current account balance plus gross investment, both as a share of GDP, so the gap between the two lines is the current account. The balances in dollars are the share of GDP times GDP in current US dollars, divided by 1,000 to turn millions into billions.

**Limits:** the 1999 base is a choice: German costs had risen fast after reunification, so Germany entered the euro with costs that were high against the others, and part of the restraint that followed made up for that. National balances don't show who bought from whom, so the charts can't say how much of the surplus was earned inside the euro area. Saving here is for the whole country and doesn't split households, companies and the government. The figures for 2025 are first estimates and may still be revised.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the OECD directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Christian Dustmann, Bernd Fitzenberger, Uta Schönberg and Alexandra Spitz-Oener's paper above, on how German pay setting changed from the 1990s. Ben Bernanke's [post of April 2015](https://www.brookings.edu/articles/germanys-trade-surplus-is-a-problem/){:target="_blank"}, for the case that the surplus was a problem for the rest of the world.

{% include ft-charts-script.html %}
