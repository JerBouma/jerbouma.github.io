---
title: "Brazil's Economic Miracle: 11% a Year, Paid For With Debt"
seo_title: "Brazil's Economic Miracle Explained: Growth, Debt and the Lost Decade"
date: 2037-09-08 15:00:00 +0200
last_modified_at: 2037-09-08
permalink: /articles/brazil-economic-miracle
excerpt: "From 1968 to 1973 Brazil's economy grew about 11% a year under a military government. It kept growing after the oil shock on borrowed money, and the 1980s took most of it back."
description: "Brazil's economic miracle of 1968 to 1973 in data: growth of about 11% a year, then borrowing through the oil shocks, a debt crisis and a decade without growth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A military government that took power in 1964 promised order and growth. For six years it delivered growth faster than almost anywhere in the world, and Brazilians would spend the next decade paying for how it kept going."
cover:
  image: /assets/images/articles/brazil-economic-miracle/cover.jpg
  alt: "A black and white photo taken from a boat in Guanabara Bay in May 1971, with the concrete piers of the Rio-Niterói bridge rising from the water under a cloudy sky, a crane on the right and mountains behind them."
  credit: "Construction of the Rio-Niterói bridge, 10 May 1971, Agência Nacional, Arquivo Nacional, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Constru%C3%A7%C3%A3o_da_Ponte_Rio-Niter%C3%B3i.tif"
  position: "50% 50%"
  creator: "Agência Nacional"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the night of 31 March 1964 army units in Minas Gerais began to march on Rio de Janeiro, and within days President João Goulart had fled to Uruguay. The generals who took over said they had come to save the country from communism and chaos. The economy gave them their argument: prices were rising about 90% a year, the government paid its bills by printing money, and the boom of the late 1950s, which had built a new capital in Brasília, had turned into a recession.

What did the generals do with the economy, and why did it end so badly? First they stopped the printing press, and then they let the economy run as fast as it could. From 1968 to 1973 Brazil grew about 11% a year, a pace that earned the name "economic miracle". When the oil price quadrupled at the end of 1973, the government chose to keep growing on borrowed dollars, and that choice set up the debt crisis of the 1980s. I follow it in the Global Macro Database, yearly from 1955.

## First the Generals Brought Inflation Down

The first military president, Humberto Castelo Branco, handed the economy to two economists, Roberto Campos and Octávio Gouveia de Bulhões. Their plan of November 1964, known as the PAEG, raised taxes, cut the deficit and created a central bank. It also did something that would shape Brazil for thirty years: it allowed debts, rents and later wages to be adjusted for inflation, a system called monetary correction. Savers could now lend to the government without losing their money to rising prices, so the state no longer had to print it.[^ayres] Wages were held down by decree, and unions were put under control. Prices answered within a few years:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1973-12-31")

inflation = economics.get_inflation_rate(countries="Brazil", period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="bem-inflation" src="/assets/data/article-charts.json" label="Inflation in Brazil, consumer prices, yearly from 1955 to 1973" code=code_inflation mcp="According to the Global Macro Database, what was the yearly inflation rate of consumer prices in Brazil in each year from 1955 to 1973?" %}

**Inflation fell from about 90% in the year of the coup to below 30% by 1967.**

The cost was a slow economy for three years and a lot of anger at the shrinking value of wages. In March 1967 a new general, Artur da Costa e Silva, became president and made Antônio Delfim Netto, a 38-year-old professor from São Paulo, his finance minister. Delfim thought the stabilisation had gone far enough. Inflation could be lived with now that everything was indexed, and what the country needed was growth.

## Then Brazil Grew Faster Than Almost Anyone

Delfim opened the taps. Banks were told to lend to industry and farmers, and to families who wanted to buy a car or a fridge on credit. From August 1968 the cruzeiro was devalued in small steps every few weeks, so that exporters never had to wait for one large devaluation. The state companies and the national development bank built steel mills, power plants and roads, and the government's development plan of 1972 added the Itaipu dam, the Trans-Amazonian Highway and the bridge across Guanabara Bay from Rio to Niterói.[^ayres] Foreign carmakers that had come in the 1950s, such as Volkswagen in São Paulo, turned out cars as fast as they could. The numbers soon looked like nothing Brazil had seen:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1985-12-31")

growth = economics.get_gross_domestic_product(countries="Brazil", inflation_adjusted=True, growth=True)
```
{% endcapture %}
{% include ft-chart.html id="bem-growth" src="/assets/data/article-charts.json" label="Real GDP growth of Brazil, yearly from 1956 to 1985" code=code_growth mcp="According to the Global Macro Database, what was the real GDP growth of Brazil in each year from 1956 to 1985?" %}

**From 1968 to 1973 Brazil's economy grew about 11% a year, close to three times its pace of the decade before.**

It happened under the hardest years of the dictatorship. In December 1968 the government closed Congress and gave itself the power to rule by decree, and under General Emílio Garrastazu Médici, president from 1969, opponents were jailed, tortured and killed. The regime sold the boom as its proof of success, helped by the World Cup win of 1970. The gains were also spread very unevenly. The census of 1970 showed that the richest Brazilians had pulled further away from everyone else during the 1960s, as the economist Albert Fishlow found two years later.[^fishlow] Delfim's reply, which became famous, was that the cake had to grow before it could be shared.

## The Oil Shock Did Not Stop the Spending

At the end of 1973 the Arab oil producers cut supply and the price of oil quadrupled. Brazil bought most of its oil abroad, so its import bill jumped overnight. Most oil importers slowed down. Brazil's new president, General Ernesto Geisel, decided to grow through it instead. His second development plan of 1975 to 1979 poured money into steel, chemicals, ethanol from sugar cane and nuclear power, to make the country less dependent on imported oil. Much of it was paid for by state companies borrowing in dollars from Western banks, which had plenty of oil money to lend.[^ayres] Over the following years the debt piled up:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1964-01-01", end_date="1990-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries="Brazil")
current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Brazil")
```
{% endcapture %}
{% include ft-chart.html id="bem-debt" src="/assets/data/article-charts.json" label="Government debt of Brazil as a share of GDP, yearly from 1964 to 1990, and the current account balance as a share of GDP, yearly from 1975 to 1990" code=code_debt mcp="According to the Global Macro Database, what was the government debt as a percentage of GDP of Brazil in each year from 1964 to 1990, and what was its current account balance as a percentage of GDP from 1975 to 1990?" %}

**Government debt went from about a fifth of Brazil's output in 1973 to about two fifths in 1980.**

For a few years the bet seemed to work. From 1974 to 1980 the economy still grew by about 7% a year, slower than in the miracle years but faster than most of the world. Yet Brazil spent more abroad than it earned every year, and it covered the gap with new loans. By 1981 the state companies owed almost three quarters of the public sector's foreign debt.[^ayres] Most of those loans carried interest rates that moved with rates in New York and London, which meant the bill depended on decisions taken far from Brasília.

## The Bill Came in the 1980s

In 1979 the oil price doubled again, and the Federal Reserve under Paul Volcker raised US interest rates to fight inflation. The interest on Brazil's floating-rate loans rose with them, while the price of its exports fell in the world recession. In 1981 the economy shrank for the first time in decades. When Mexico ran out of dollars in August 1982 the banks stopped lending to all of Latin America, and Brazil fell behind on the interest on its foreign debt, a story told in [how the Latin American debt crisis of 1982 spread](/articles/latin-american-debt-crisis-1982).[^ayres] For ordinary Brazilians the result was a decade of going backwards:

{% capture code_lost %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2000-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="Brazil", usd=True)
inflation = economics.get_inflation_rate(countries="Brazil", period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="bem-lost" src="/assets/data/article-charts.json" label="Real GDP per person in Brazil in US dollars at constant prices, yearly from 1960 to 2000, and inflation of consumer prices, yearly from 1973 to 1994" code=code_lost mcp="According to the Global Macro Database, what was the real GDP per person of Brazil in US dollars at constant prices in each year from 1960 to 2000, and its yearly inflation rate from 1973 to 1994?" %}

**Brazilians produced less per person in 1990 than in 1980.**

Inflation came back as well, and this time the indexing that had made it bearable kept it going: every price rise of one month was written into wages, rents and contracts the next. By the late 1980s prices were rising by more than a thousand percent a year, and five plans to stop them failed in turn. The military handed power to a civilian president in 1985, in part because it could no longer run the economy it had built. Output per person only stayed above its level of 1980 from 1995, after the [Real plan of 1994 finally brought inflation down](/articles/plano-real-brazil-1994). My reading is that the miracle years were real growth, but the way the boom was kept going after 1973 made the fall deeper. The data shows the timing and the size, not how much each choice cost.

## Then and Now: The Second Boom Was Smaller and Ended the Same Way

Brazil had a second boom in the 2000s. Under President Luiz Inácio Lula da Silva, high prices for iron ore, soya and oil raised incomes, and after the 2008 crisis the government pushed the state again: the national development bank lent heavily to large companies, and Petrobras invested in the new oil fields found deep under the sea. Growth slowed from 2012, and the government hid part of its deficits in the accounts of state banks, which led to the removal of President Dilma Rousseff in 2016.[^ayres] Set side by side from the year before each boom, 1967 and 2003, the two look like this:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1967-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries="Brazil", inflation_adjusted=True)["Brazil"]
per_person = economics.get_real_gross_domestic_product_per_capita(countries="Brazil", usd=True)

# real GDP with the year before each boom = 100, 22 years from each start
first_boom = gdp.loc["1967":"1989"] / gdp.loc["1967"] * 100
second_boom = gdp.loc["2003":"2025"] / gdp.loc["2003"] * 100
```
{% endcapture %}
{% include ft-chart.html id="bem-then" src="/assets/data/article-charts.json" label="Real GDP of Brazil with the year before each boom = 100, by years from 1967 and from 2003, 22 years, and real GDP per person in US dollars at constant prices, yearly from 2000 to 2025" code=code_then mcp="According to the Global Macro Database, what was the real GDP of Brazil in each year from 1967 to 1989 and from 2003 to 2025, and its real GDP per person in US dollars at constant prices from 2000 to 2025?" %}

**Ten years in, the miracle had made the economy about two and a half times as large, and the second boom about one and a half times.**

The second boom was much milder, at about 4% a year, but it ended the same way. In 2015 and 2016 the economy shrank by about 3% a year, a fall even deeper than that of the early 1980s, and output per person dropped by almost a tenth. In 2025 Brazil produced about $9,500 per person, only a few percent more than in 2013, and the economy grew about 2% that year. Government debt, about a fifth of output when the miracle ended, was close to 90% in 2024. For a country that grows on state credit and foreign money, the series I would watch are the current account and the debt of the government and its companies, more than the growth rate of the good years.

[^ayres]: [João Ayres, Márcio Garcia, Diogo Guillen and Patrick Kehoe, The Monetary and Fiscal History of Brazil, 1960-2016, Federal Reserve Bank of Minneapolis Staff Report 575, 2018](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-brazil-1960-2016){:target="_blank"}
[^fishlow]: [Albert Fishlow, Brazilian Size Distribution of Income, American Economic Review 62(2), 1972](https://econpapers.repec.org/article/aeaaecrev/v_3a62_3ay_3a1972_3ai_3a2_3ap_3a391-402.htm){:target="_blank"}

### Data and method

**Source:** real GDP, real GDP per person, inflation, government debt and the current account are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly, for Brazil from 1955 to 2025.

**How the series is built:** real GDP is GDP at constant prices, and real GDP per person is that divided by the population and converted to US dollars by the database. Inflation is the yearly change of consumer prices. Government debt is the gross debt of the general government, and the current account the balance of trade, income and transfers with the rest of the world, both as a share of nominal GDP. The current account starts in 1975, and government debt ends in 2024.

**What I did to it:** nothing beyond selecting the years, except in the last chart, where real GDP is set to 100 in the year before each boom, 1967 and 2003, and both are lined up by years from that start over 22 years. The averages in the text are simple averages of the yearly growth rates.

**Limits:** the official price index of 1973 was later found to understate inflation that year, so the low point of 1973 is probably too low. Government debt does not hold all of the debt of the state companies, which did much of the borrowing in the 1970s. The figures for 2025 are the database's first estimates. These series show when and how fast Brazil grew and borrowed, not which policy caused how much of it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Albert Fishlow, "[Brazilian Size Distribution of Income](https://econpapers.repec.org/article/aeaaecrev/v_3a62_3ay_3a1972_3ai_3a2_3ap_3a391-402.htm){:target="_blank"}", American Economic Review (1972), the paper that started the debate on who gained from the miracle. João Ayres, Márcio Garcia, Diogo Guillen and Patrick Kehoe, "[The Monetary and Fiscal History of Brazil, 1960-2016](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-brazil-1960-2016){:target="_blank"}" (2018), on how the reforms of 1964 and the borrowing of the 1970s led to the high inflation that followed.

{% include ft-charts-script.html %}
