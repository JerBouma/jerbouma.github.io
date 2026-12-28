---
title: "The Marshall Plan: Did American Aid Rebuild Europe?"
seo_title: "Marshall Plan Economic Impact: Aid, Trade and Growth"
date: 2036-04-08 15:00:00 +0200
last_modified_at: 2036-04-08
permalink: /articles/marshall-plan
excerpt: "The United States gave Western Europe about $13 billion between 1948 and 1952. Britain received the most and grew the least: in the first years of the plan its economy grew by about a sixth, West Germany's by more than four fifths."
description: "The Marshall Plan in data: $13 billion of US aid, about 2% to 3% of the recipients' output a year, and why Britain got the most aid yet grew the slowest."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Two years after the war most of Western Europe had its factories running again, but it could no longer pay for the food, coal and machines it bought abroad. The United States offered to pay, on its own conditions."
cover:
  image: /assets/images/articles/marshall-plan/cover.jpg
  alt: "Black and white photograph of large bales stacked on a quay and under tarpaulins in a French port, with cargo ships, cranes and a hill with a church in the misty background."
  credit: "France, a port, between about 1948 and 1955, US foreign aid agency photograph, National Archives (NAID 541668), public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:France._(Port)_-_NARA_-_541668.tif"
  position: "50% 45%"
  creator: "US foreign aid agency (National Archives and Records Administration)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the afternoon of 5 June 1947 George Marshall, the American Secretary of State, spoke to a crowd in Harvard Yard. Europe, he said, needed far more food and goods from abroad than it could pay for, and the United States should help it back on its feet. "Our policy is directed not against any country or doctrine but against hunger, poverty, desperation and chaos," he said, and the initiative had to come from the Europeans themselves.[^speech]

How much did the money that followed really do? The aid came to about $13 billion over four years, roughly 2% to 3% of the receiving countries' output each year, while their economies grew far faster than that. Britain, the largest recipient, grew the slowest of the big four. The dollars mattered most for what they made possible. They paid for the imports that kept factories running, and they gave governments the room to fix their money and reopen trade with their neighbours without starving their voters. I follow it in the Global Macro Database, from 1938 to 2025.

## Factories Ran Again, but Europe Was Out of Dollars

The winter of 1946 to 1947 was one of the coldest in memory. Blizzards cut off coal deliveries, many British factories had to stop for weeks, and Britain came close to the edge economically.[^history] Even so, most of the war damage to production had been repaired by then. Most of Western Europe was producing about as much as before the war within two years of its end:

{% capture code_prewar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["United Kingdom", "France", "Italy"], inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)

# output after inflation with 1938, the last full year before the war, at 100
prewar = gdp / gdp.loc["1938"] * 100
data = prewar.loc["1938":"1948"]
```
{% endcapture %}
{% include ft-chart.html id="mpl-prewar" src="/assets/data/article-charts.json" label="Real GDP of the United Kingdom, France and Italy with 1938 at 100, 1938 to 1948" code=code_prewar mcp="What was the real GDP of the United Kingdom, France and Italy in each year from 1938 to 1948 according to the Global Macro Database, rebased to 100 in 1938?" %}

**By 1947 Britain and France produced more than in 1938, and Italy almost as much.**

Germany was the exception. It was occupied, split into four zones and short of almost everything, and its figures from before and after the war cover different borders, so I leave it out of the comparison with 1938. For the others the problem lay somewhere else. Much of what Europe needed to keep its factories going, such as wheat, coal, cotton, oil and machinery, could only be bought in the United States, and it had to be paid for in dollars. Before the war Europe had earned those dollars with exports and with income from investments abroad, and many of those investments had been sold to pay for the war.

Britain found out how thin its reserves were in the summer of 1947. Under the terms of an American loan it made the pound freely convertible into dollars in July, and holders of sterling around the world changed their pounds for dollars so fast that the government suspended convertibility again on 20 August, after five weeks.[^sterling]

## Exports Paid for Only Two Thirds of Imports

One simple way to see the dollar shortage is to divide what a country earned from its exports by what it spent on its imports. At 100% a country pays its own way; below that it has to borrow, sell assets or receive aid. In 1947 France and Italy earned about two thirds of what they spent abroad, and Britain about three quarters:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="2025-12-31")

countries = ["United Kingdom", "France", "Italy", "Germany"]
exports = economics.get_exports(countries=countries)
imports = economics.get_imports(countries=countries)

# exports as a share of imports, both in each country's own currency
cover = exports / imports
cover.index = cover.index.astype(str)
data = cover.loc["1946":"1956"]
```
{% endcapture %}
{% include ft-chart.html id="mpl-trade" src="/assets/data/article-charts.json" label="Exports as a share of imports of the United Kingdom, France, Italy and West Germany, 1946 to 1956" code=code_trade mcp="What were the exports and the imports of the United Kingdom, France, Italy and Germany in each year from 1946 to 1956 according to the Global Macro Database, and what share of each country's imports did its exports pay for?" %}

**France paid its own way again by 1949, and West Germany went from less than half in 1948 to more than nine tenths by 1953.**

This is the gap the Marshall Plan filled. Congress passed the law in April 1948, and an American agency in Washington, the Economic Cooperation Administration, worked with a European one in Paris, the Organisation for European Economic Co-operation, to share out the money. The dollars mostly bought food, fuel, raw materials and machines. The governments then sold those goods to their own firms and farmers, and the local money they received went into what were called counterpart funds, which were spent on roads, power stations and housing or used to pay off government debt. By the middle of 1952 the United States had spent about $13.3 billion this way.[^crs]

Over the whole plan that came to about a tenth of the receiving countries' output, so between 2% and 3% a year.[^bdf] Italy is the one of the four where the gap did not close in the 1950s: its exports kept paying for about four fifths of its imports.

## Britain Got the Most Aid and Grew the Slowest

The money was not shared out evenly. Britain received about a quarter of it, France about a fifth, and Italy and West Germany a little more than a tenth each.[^crs] If the dollars themselves had driven the recovery, Britain should have grown fastest. The four economies grew at very different speeds:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["United Kingdom", "France", "Italy", "Germany"], inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)

# output after inflation with 1947, the last year before the aid, at 100
growth = gdp / gdp.loc["1947"] * 100
first_years = growth.loc["1947":"1960"]
to_2025 = growth.loc["1947":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mpl-growth" src="/assets/data/article-charts.json" label="Real GDP of the United Kingdom, France, Italy and West Germany with 1947 at 100, 1947 to 1960 and 1947 to 2025" code=code_growth mcp="What was the real GDP of the United Kingdom, France, Italy and Germany in each year from 1947 to 2025 according to the Global Macro Database, rebased to 100 in 1947?" %}

**From 1947 to 1952 Britain's economy grew by about a sixth, France's and Italy's by more than two fifths and West Germany's by more than four fifths.**

That does not mean the aid was wasted in Britain. Its economy was already above its pre-war size and had few idle workers or factories to bring back, and it put its counterpart funds back into the Treasury to balance the budget. West Germany started from far lower and had more to recover. In June 1948 it also [replaced its worthless money and freed most prices](/articles/german-currency-reform-1948), and the shops filled up within days. The data shows how fast each economy grew, not how much of that came from the aid.

Over the long run the order stayed much the same. In 2025 the German economy was more than thirteen times as large as in 1947, with East Germany part of it since 1991. France's was about eleven times as large, Italy's about nine and a half times and Britain's a little over six times.

## The Conditions Mattered More Than the Dollars

Economists have long asked how a sum of 2% to 3% of output could do so much. In an often cited paper Bradford DeLong and Barry Eichengreen argued that the aid was too small to have sped up the recovery by paying for investment or for repairs. Its real effect came through the conditions attached to it, which pushed the mixed economies of Western Europe towards more markets and fewer controls. They called it history's most successful structural adjustment programme.[^delong] The aid came on condition that a country stabilised its finances and its money and ended its price and production controls,[^bdf] and the American goods it brought in made those steps easier for voters to accept.

Next to that, the plan reopened trade inside Europe. In 1947 most countries traded with each other through bilateral deals, because nobody wanted to be paid in a currency that could buy nothing. The Organisation for European Economic Co-operation asked its members to scrap their import quotas, and by 1955 nine tenths of them were gone. In 1950 the members set up the European Payments Union, a clearing system for what they owed each other, with $350 million from the United States to start it.[^crs] Trade between them almost doubled between 1947 and 1951, and by 1953 Western Europe's deficit with the dollar area had all but gone.

## Then and Now: After 2020 the Poorer Recipients Grew Faster

In July 2020, with the pandemic still raging, the leaders of the European Union agreed on a recovery fund of €750 billion in prices of 2018, borrowed by the EU itself.[^ngeu] Like Marshall aid, most of it was paid out against conditions: each government wrote a plan of reforms and investments, and the money only came when it delivered them. The grants were shared out with a formula that favoured countries with a lower income per person.[^bruegel] Spain and Italy, two of the countries hit hardest by the pandemic, came back faster than Germany in the years that followed:

{% capture code_ngeu %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["Spain", "Italy", "France", "Germany"], inflation_adjusted=True, gmdb_source=True)
gdp.index = gdp.index.astype(str)

# output after inflation with 2019, the year before the pandemic, at 100
since = gdp / gdp.loc["2019"] * 100
data = since.loc["2019":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mpl-ngeu" src="/assets/data/article-charts.json" label="Real GDP of Spain, Italy, France and Germany with 2019 at 100, 2019 to 2025" code=code_ngeu mcp="What was the real GDP of Spain, Italy, France and Germany in each year from 2019 to 2025 according to the Global Macro Database, rebased to 100 in 2019?" %}

**By 2025 Spain's economy was a tenth larger than in 2019 and Italy's about 6% larger, while Germany's was no larger at all.**

Here too the timing doesn't prove the cause. Spain gained from the return of tourism, and German industry was hit hard by the jump in gas prices after Russia invaded Ukraine in 2022. As in 1948, the money came with reforms attached, and those are harder to see in the growth figures than the money itself. For anyone who follows such a programme, the series I would watch are how much of the money is actually paid out against the promised reforms, and whether investment as a share of output rises in the countries that receive the most.

[^speech]: [George C. Marshall, speech at Harvard University, 5 June 1947, transcript, George C. Marshall Foundation](https://www.marshallfoundation.org/the-marshall-plan/speech/){:target="_blank"}
[^history]: [George C. Marshall Foundation, "History of the Marshall Plan"](https://www.marshallfoundation.org/the-marshall-plan/history/){:target="_blank"}
[^sterling]: [The Ambassador in the United Kingdom (Douglas) to the Secretary of State, telegram of 20 August 1947, Foreign Relations of the United States, 1947, Volume III](https://history.state.gov/historicaldocuments/frus1947v03/d41){:target="_blank"}
[^crs]: [Curt Tarnoff, "The Marshall Plan: Design, Accomplishments, and Significance", Congressional Research Service, R45079, updated 18 January 2018](https://www.congress.gov/crs_external_products/R/PDF/R45079/R45079.3.pdf){:target="_blank"}
[^bdf]: [Jean-Baptiste Gossé, Aymeric Schneider and Roger Vicquéry, "Lessons from the Marshall Plan for the European Recovery Plan", Banque de France, 29 October 2021](https://www.banque-france.fr/en/publications-and-statistics/publications/lessons-marshall-plan-european-recovery-plan){:target="_blank"}
[^delong]: [J. Bradford DeLong and Barry Eichengreen, "The Marshall Plan: History's Most Successful Structural Adjustment Program", UC Berkeley working paper, 1991](https://ideas.repec.org/p/cdl/econwp/qt3b1108bj.html){:target="_blank"}
[^ngeu]: [European Commission, "Recovery plan for Europe"](https://commission.europa.eu/strategy-and-policy/recovery-plan-europe_en){:target="_blank"}
[^bruegel]: [Zsolt Darvas, "Having the cake, but slicing it differently: how is the grand EU recovery fund allocated?", Bruegel, 23 July 2020](https://bruegel.org/2020/07/having-the-cake-how-eu-recovery-fund/){:target="_blank"}

### Data and method

**Source:** real GDP, exports and imports by country are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly from 1938 to 2025. The aid amounts are those of the US Agency for International Development as given in the Congressional Research Service report: $13.3 billion from 3 April 1948 to 30 June 1952, of which $3.19 billion went to the United Kingdom, $2.71 billion to France, $1.51 billion to Italy and $1.39 billion to West Germany. The size of the aid relative to output, about 10.5% of the recipients' GDP over 1948 to 1952, is the Banque de France's estimate.

**How the series is built:** GDP after inflation is in each country's own currency at constant prices. The German series covers the western zones and West Germany from 1946 and unified Germany from 1991, joined by growth rates; before the war it covers the German Reich, which is why Germany is left out of the comparison with 1938. Exports and imports are of goods and services in current prices, in each country's own currency. The figures for 2025 are estimates.

**What I did to it:** I set real GDP to 100 in 1938, in 1947 and in 2019, and divided exports by imports for each country and year. In 1947 the United Kingdom stood at 113, France at 102 and Italy at 96 against 1938. Against 1947, the United Kingdom stood at 116 in 1952 and 155 in 1960, France at 144 and 210, Italy at 145 and 233 and West Germany at 185 and 339, and in 2025 the United Kingdom stood at about 640, Italy at about 950, France at about 1,130 and Germany at about 1,360. Exports paid for 75% of British, 68% of French and 68% of Italian imports in 1947, and for 47% of West German imports in 1948. Against 2019, real GDP in 2025 stood at 110 in Spain, 106 in Italy, 105 in France and 100 in Germany.

**Limits:** the exports and imports cover trade with every country, not only with the dollar area, so they show the strain on each country's payments only in broad terms. The aid amounts differ a little between sources, as no official total per country was ever agreed. The growth figures show how fast each economy recovered; how much of it was due to the aid can't be read from them, and the explanation of the conditions comes from the economic historians cited, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** J. Bradford DeLong and Barry Eichengreen, "[The Marshall Plan: History's Most Successful Structural Adjustment Program](https://ideas.repec.org/p/cdl/econwp/qt3b1108bj.html){:target="_blank"}" (1991), on why the aid mattered for the policies it bought more than for the money. Curt Tarnoff, "[The Marshall Plan: Design, Accomplishments, and Significance](https://www.congress.gov/crs_external_products/R/PDF/R45079/R45079.3.pdf){:target="_blank"}" (Congressional Research Service, 2018), on how the programme was run and what it reached.

{% include ft-charts-script.html %}
