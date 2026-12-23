---
title: "Peru's Hyperinflation and the Fujishock of 1990"
seo_title: "Peru Hyperinflation 1990: The Fujishock in Data"
date: 2034-04-11 15:00:00 +0200
last_modified_at: 2034-04-11
permalink: /articles/peru-hyperinflation-fujishock-1990
excerpt: "In August 1990 a new government in Peru freed its prices in one night, and they became five times as high within the month. It ended the hyperinflation, but it took until 1997 to get inflation below 10%."
description: "Peru's hyperinflation in data: prices rose over 7,000% in 1990, the Fujishock made them five times as high in a month, and inflation fell below 10% only in 1997."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A president who promised growth without austerity left office with the worst inflation in Peru's history. His successor had campaigned against a shock cure, and then ordered one within two weeks."
cover:
  image: /assets/images/articles/peru-hyperinflation-fujishock-1990/cover.jpg
  alt: "Colour slide from 1988 of a market stall in Lima under a white awning, with heaps of brown and white potatoes, red onions and a basket of tomatoes on a green wooden counter."
  credit: "Potatoes, onions and tomatoes at a market in Lima, February 1988, Fukuda Tokuji, JIRCAS Library, CC BY 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:%E3%83%9E%E3%83%BC%E3%82%B1%E3%83%83%E3%83%88%E3%81%AE%E3%82%A4%E3%83%A2%EF%BC%8C%E3%82%BF%E3%83%9E%E3%83%8D%E3%82%AE%EF%BC%8C%E3%83%88%E3%83%9E%E3%83%88.jpg"
  position: "50% 55%"
  creator: "Fukuda Tokuji, JIRCAS Library"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In August 1990, less than two weeks after Alberto Fujimori became president of Peru, his prime minister and economy minister Juan Carlos Hurtado Miller went on television to say that the state would stop holding prices down. Petrol, which had been sold for the equivalent of 12 American cents a gallon, became thirty times as expensive overnight, and the consumer price index more than doubled in a single day.[^fujimori] In Peru it became known as the Fujishock.

How did a country get to the point where its prices had to be reset in one night, and did it work? The shock ended the hyperinflation within weeks, but not the inflation: prices still rose by about 4% a month at the end of 1991, and it took until 1997 to get inflation below 10% a year. It is what happens when a central bank pays a government's bills for long enough, and how slow the way back is. I follow it in the yearly figures of the Global Macro Database from 1980 and in the monthly consumer prices of the Bank for International Settlements.

## Two Good Years, Then Inflation Took Off

Alan García took office in July 1985, at 36, with a promise of growth without the austerity that the IMF asked of indebted countries. His government froze prices, fixed the exchange rate, lowered interest rates and taxes, and raised wages. It also decided that Peru would spend no more than 10% of its export earnings on its foreign debt.[^garcia] Factories had plenty of unused capacity after the recession of the early 1980s, so for a while it worked. Output grew fast and inflation came down, before it took off:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31", rounding=None)

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")["Peru"].astype(float)
inflation.index = inflation.index.astype(str)

to_1995 = inflation.loc["1980":"1995"]
to_2025 = inflation.loc["1980":"2025"]
first_below_10 = inflation.loc["1991":][inflation.loc["1991":] < 0.10].index[0]
```
{% endcapture %}
{% include ft-chart.html id="pfs-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Peru per year on a log scale, 1980 to 1995 and 1980 to 2025" code=code_inflation mcp="What was the yearly inflation rate of Peru in each year from 1980 to 2025 according to the Global Macro Database, and in which year after 1990 was it below 10 percent for the first time?" %}

**Inflation fell to below 80% in 1986, and in 1990 prices rose by more than 7,000%.**

The boom ran out of dollars. With wages up and prices frozen, people bought more imported goods, and by 1987 the central bank's reserves were close to gone. In his speech on Independence Day in July 1987, García announced that the state would take over the banks that it did not own yet.[^aprista] The courts slowed the plan down and it never fully went through. Businesses stopped investing all the same, and the government lost the trust of the people it needed to lend to it.

## The Central Bank Printed for Cheap Dollars

With no money from abroad and little from taxes, the government's bills ended up at the central bank. Part of that went through the budget, and part of it did not: the central bank sold dollars at several exchange rates, cheap ones for importers of food and medicine, and paid more for the dollars it bought than it received for the ones it sold. The Library of Congress study of Peru puts these losses, the "quasi-fiscal deficit", at about 4% of GDP by 1987.[^garcia] Next to that, government revenue fell from about a sixth of GDP in 1985 to a tenth in 1987, as taxes were cut and inflation ate what was still collected. The [Bolivian hyperinflation of 1985](/articles/bolivia-hyperinflation-1985) went through the same loop. From 1988 the money came faster every year:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="1995-12-31", rounding=None)

# base money at the end of each year, and the average price level of the year
money = economics.get_money_supply()["M0"]["Peru"].astype(float)
inflation = economics.get_inflation_rate(period="yearly")["Peru"].astype(float)
money.index = money.index.astype(str)
inflation.index = inflation.index.astype(str)

level = (1 + inflation).cumprod()
index = pd.DataFrame({"Base money": money / money.loc["1985"], "Consumer prices": level / level.loc["1985"]}) * 100
index = index.loc["1985":"1993"]
money_growth = money.pct_change().loc["1986":"1993"]

# government revenue and spending as a share of GDP
revenue = economics.get_government_revenue_to_gdp_ratio()["Peru"].astype(float)
spending = economics.get_government_expenditure_to_gdp_ratio()["Peru"].astype(float)
budget = pd.DataFrame({"Revenue": revenue, "Spending": spending})
budget.index = budget.index.astype(str)
budget = budget.loc["1980":"1995"]
```
{% endcapture %}
{% include ft-chart.html id="pfs-money" src="/assets/data/article-charts.json" label="Base money and consumer prices in Peru with 1985 at 100 on a log scale, 1985 to 1993, and government revenue and spending as a share of GDP, 1980 to 1995" code=code_money mcp="What was the M0 money supply of Peru at the end of each year from 1985 to 1993 according to the Global Macro Database and how much did it grow per year, and what were Peru's government revenue and expenditure as a share of GDP from 1980 to 1995?" %}

**In 1990 base money grew about fiftyfold, after twentyfold in 1989.**

Base money is the notes and coins in circulation plus what banks hold at the central bank, the money that only the central bank can create. Prices ran even further ahead of it, because nobody wanted to hold intis, the currency Peru had introduced only in 1985. Whoever got paid spent the money that day or changed it into dollars on the street, and that pushed prices up faster than the printing alone would have.

## The First Shock Failed, the Second Held

García tried to stop it himself. In September 1988 his government announced an austerity package that raised the prices the state controlled, and García did not appear in public for more than a month afterwards.[^aprista] Prices more than doubled that month, and then kept rising almost as fast as before:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1987-01-01", end_date="1992-12-31", rounding=None)

# per month: the change in the consumer price index on the month before
prices = economics.get_consumer_price_index(period="monthly")["Peru"].astype(float)
prices.index = prices.index.astype(str)
monthly = prices.pct_change().loc["1988-01":"1992-12"]

august_1990 = monthly.loc["1990-08"]
highest_after = monthly.loc["1990-09":].max()
end_of_1991 = monthly.loc["1991-10":"1991-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="pfs-monthly" src="/assets/data/article-charts.json" label="Change in the consumer price index of Peru on the month before, on a log scale, January 1988 to December 1992" code=code_monthly mcp="How much did the consumer price index of Peru rise in each month from January 1988 to December 1992, and what were the rises in September 1988 and August 1990?" %}

**In August 1990 prices became five times as high in one month, and after that the monthly rise never went back above 25%.**

The difference was what happened after the price rises. In 1988 the budget gap, the cheap dollars and the central bank's credit stayed, so the new prices were soon eaten up again. Fujimori, who had beaten the writer Mario Vargas Llosa in the election by warning against exactly this kind of shock, did all of it at once in August 1990. Price controls ended, the state firms charged what their goods cost, and the several exchange rates became one. The government promised to spend no more than it collected and to stop the central bank's cheap credit for farmers and for the exchange rates.[^fujimori] Prices jumped once, and from then on there was much less new money to push them further.

Hyperinflation ended within weeks, but inflation came down slowly. Prices still more than doubled during 1991, and in July of that year the government replaced the inti with the nuevo sol, worth a million intis. In June 1990 the economist Jeffrey Sachs had described Peru as "slipping away from the rest of the world", and getting back took most of the decade.[^aprista]

## Income Fell by Almost a Third

The cost of all this showed up in how much people earned and could buy:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2010-12-31", rounding=None)

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Peru"].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

# real GDP per person with 1987 at 100
income = gdp_per_person / gdp_per_person.loc["1987"] * 100
income = income.loc["1980":"2010"]
back_above_1987 = income.loc["1988":][income.loc["1988":] > 100].index[0]
```
{% endcapture %}
{% include ft-chart.html id="pfs-income" src="/assets/data/article-charts.json" label="Real GDP per person in Peru with 1987 at 100, 1980 to 2010" code=code_income mcp="What was the real GDP per capita of Peru in each year from 1980 to 2010 according to the Global Macro Database, and in which year was it back above its level of 1987?" %}

**Income per person fell by about 30% from 1987 to 1990, and it got back to its level of 1987 only in 2006.**

Most of that fall came before the Fujishock, in the two years of hyperinflation, when firms could no longer plan from one month to the next. The shock itself added to the pain at first: the year after it was flat, and 1992, the year Fujimori shut down Congress with the support of the army, was the lowest point. At the same time the guerrillas of the Shining Path were at the height of their war against the state, which kept investors away as much as inflation did. Growth came back only from 1993, once prices had steadied.

## Then and Now: The Central Bank Held the Line in 2022

The constitution of 1993 made Peru's central bank independent and barred it from lending to the government, and from 2002 it has set itself a target for inflation, since 2007 of 2% a year. That was tested when food and energy prices rose around the world in 2021 and 2022. In June 2022 Peruvian prices were almost 9% higher than a year before, the fastest rise since 1997. The bank had started raising its rate in August 2021, and kept going:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2018-01-01", end_date="2025-12-31", rounding=None)

# inflation: the change in the consumer price index on the same month a year before
prices = economics.get_consumer_price_index(period="monthly")["Peru"].astype(float)
policy_rate = economics.get_central_bank_policy_rate(period="monthly")["Peru"].astype(float)
prices.index = prices.index.astype(str)
policy_rate.index = policy_rate.index.astype(str)

now = pd.DataFrame({"Inflation": prices.pct_change(12), "Policy rate": policy_rate}).loc["2019-01":"2025-12"]
peak = now["Inflation"].idxmax(), now["Inflation"].max()
december_2025 = now.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="pfs-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in Peru over twelve months and the central bank's monthly policy rate, January 2019 to December 2025" code=code_then_now mcp="What was the twelve-month change in the consumer price index of Peru and the central bank policy rate of Peru in each month from January 2019 to December 2025, and in which month was inflation highest?" %}

**The policy rate went from 0.25% to 7.75%, and by the spring of 2024 inflation was back under 3%.**

The cause and the size were very different from 1990: a price shock from abroad, of a few percent, against a government that printed money for years. Both episodes turn on the central bank. In 2022 it could raise its rate without being asked to pay for the budget, which the central bank of the 1980s could not do. In December 2025 prices were 1.5% higher than a year before.

For anyone who follows a country with fast-rising prices, the monthly price index shows the problem last. The series to watch are the central bank's lending to the government, losses it makes outside the budget (cheap exchange rates for favoured imports are the usual one), and tax revenue as a share of GDP. A price shock like the one of 1988 only holds when those change with it, which is what made the difference in 1990.

[^garcia]: [Library of Congress, Peru: A Country Study (1992), The Garcia Government](https://countrystudies.us/peru/68.htm){:target="_blank"}
[^aprista]: [Library of Congress, Peru: A Country Study (1992), The Garcia Government, 1985-90](https://countrystudies.us/peru/93.htm){:target="_blank"}
[^fujimori]: [Library of Congress, Peru: A Country Study (1992), The Fujimori Government](https://countrystudies.us/peru/69.htm){:target="_blank"}

### Data and method

**Source:** yearly inflation, base money (M0), government revenue and spending as a share of GDP and real GDP per person of Peru come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1980 to 2025. The monthly consumer price index, 1987 to 2025, and the central bank's policy rate, 2019 to 2025, come from the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. Monthly inflation is the change in the consumer price index on the month before, and inflation over twelve months the change on the same month a year earlier. Base money is measured at the end of the year, in soles for the whole period. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level is the yearly inflation rates multiplied together, with 1985 at 100, and base money is set to 100 in the same year. Real GDP per person is set to 100 in 1987, its peak before the crisis. The monthly consumer price index is read without rounding, because in the late 1980s its values are tiny fractions of the 2020 base.

**Limits:** yearly figures can't split 1990 into the months before and after August, so the fall in income that year belongs partly to the hyperinflation and partly to the shock. The losses of the central bank on its exchange rates are not in the government figures of the database, which is why the recorded deficit looks small next to the money that was printed. The contents of the packages of 1985, 1988 and 1990, the bank nationalisation and the central bank's losses come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Ricardo Lago, "[The Illusion of Pursuing Redistribution through Macropolicy: Peru's Heterodox Experience, 1985-1990](https://www.nber.org/books-and-chapters/macroeconomics-populism-latin-america/illusion-pursuing-redistribution-through-macropolicy-perus-heterodox-experience-1985-1990){:target="_blank"}" (in Dornbusch and Edwards, The Macroeconomics of Populism in Latin America, NBER, 1991), on how García's programme was built and why it broke down. César Martinelli and Marco Vega, "[Monetary and Fiscal History of Peru, 1960-2010: Radical Policy Experiments, Inflation, and Stabilization](https://bfi.uchicago.edu/working-paper/monetary-and-fiscal-history-of-peru-1960-2010-radical-policy-experiments-inflation-and-stabilization/){:target="_blank"}" (Becker Friedman Institute, 2018), on fifty years of budgets, central bank financing and the stabilisation after 1990.

{% include ft-charts-script.html %}
