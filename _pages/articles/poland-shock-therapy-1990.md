---
title: "Poland's Shock Therapy: Prices Rose 79% in One Month"
seo_title: "Poland's Shock Therapy of 1990: The Balcerowicz Plan in Data"
date: 2033-07-19 15:00:00 +0200
last_modified_at: 2031-04-08
permalink: /articles/poland-shock-therapy-1990
excerpt: "On the first day of 1990 Poland freed its prices, cut its budget and fixed its currency, and then lived for years with what followed."
description: "Poland's shock therapy of 1990 in data: prices rose 79.4% in January, the zloty held at 9,500 per dollar for 16 months and output per person recovered by 1994."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Poland's first government after communism took over an economy in which money had almost stopped working, and it had to decide how fast to fix it."
cover:
  image: /assets/images/articles/poland-shock-therapy-1990/cover.jpg
  alt: "Colour photograph from 1990 of the Palace of Culture and Science in Warsaw, a tall stone tower with smaller corner towers, seen from the square in front of it under a hazy blue sky."
  credit: "The Palace of Culture and Science in Warsaw in 1990, photo fdecomite, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Eastern_Europe_1990_(4523911471).jpg"
  position: "50% 60%"
  creator: "fdecomite"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the autumn of 1989 the communist governments of Eastern Europe were falling one after another, and Poland was the first country where a government led by the opposition took office. Solidarity, the trade union that had been banned under martial law in 1981, now had a prime minister, Tadeusz Mazowiecki, and an economist of 42, Leszek Balcerowicz, as finance minister. People queued for the most ordinary goods, prices rose faster every month, and anyone who could saved in dollars.

The question Balcerowicz faced was whether to fix such an economy step by step or all at once. He chose all at once, and the plan that carries his name started on the first day of 1990. This is the story of that day and of the years after it: what the plan did to prices, the currency, factories and jobs, and why the country that took the hardest route ended up among the first to recover.

## Poland Had Run Out of Time

Poland had borrowed heavily in the West in the 1970s to build new factories, and by the 1980s it could no longer pay the interest. In the summer of 1989 the last communist government freed the prices of food, while wages rose automatically with prices and the central bank simply printed the money the budget was short of. Each price rise caused a wage rise, which caused the next price rise. Over 1989 a dollar came to cost about ten times as many zloty at the official rate.

The new government's advisers, David Lipton and Jeffrey Sachs, described the plan a few months later.[^lipton] The budget would be balanced by cutting subsidies. Borrowing would be made expensive. The zloty would be devalued, made freely exchangeable for foreign money and then held at a fixed rate. A heavy tax would stop state firms from raising wages above a set limit, and almost every price would be freed on the same day. The reasoning was that the parts needed each other: free prices only work with money that keeps its value, and money only keeps its value once the central bank stops paying for the budget. On New Year's Day all of it happened at once:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

# monthly consumer price index of the OECD
monthly = economics.get_consumer_price_index(period="monthly", oecd_source=True)["Poland"].astype(float)
monthly.index = monthly.index.astype(str)

per_month = monthly.pct_change().loc["1990-01":"1991-06"]
over_twelve_months = monthly.pct_change(12).loc["1990-12":"1996-12"]
since_1990 = monthly.pct_change(12).loc["1990-12":"2025-12"]

# yearly price level of the Global Macro Database, 1988 = 100
yearly = economics.get_consumer_price_index(period="yearly")["Poland"].astype(float)
yearly.index = yearly.index.astype(str)
level = (yearly / yearly.loc["1988"] * 100).loc["1985":"1996"]
```
{% endcapture %}
{% include ft-chart.html id="pst-prices" src="/assets/data/article-charts.json" label="Change in consumer prices in Poland on the month before, January 1990 to June 1991, the change over twelve months, December 1990 to December 1996 and to December 2025, and the price level per year with 1988 at 100, 1985 to 1996" code=code_prices mcp="What was the monthly consumer price index of Poland from the OECD from December 1989 to December 2025, by how much did it rise in each month from January 1990 to June 1991, and by how much was it higher than a year earlier in each December from 1990 to 2025?" %}

**In January 1990 prices rose by close to 80%, and by March the rise had slowed to about 4% a month.**

The jump was meant to happen. Lipton and Sachs called it "a one-time corrective inflation".[^lipton] People held far more zloty than there were goods to buy at the old prices, and one large price rise made that money worth less. West Germany had solved the same problem in 1948 by [replacing the Reichsmark and cancelling most of the savings](/articles/german-currency-reform-1948), and Poland let prices do that work instead. Within weeks the shops filled up. Wages could not follow because of the tax, so on paper people's pay now bought far less. Lipton and Sachs warned against reading that as an equal fall in living standards. In an economy of shortages, part of your pay is money you cannot spend, because the goods are not in the shops. A lower real wage can then partly mean that the queues are gone.

Stopping a hyperinflation and getting back to ordinary price rises turned out to be two different jobs. The first took three months, and the second took the rest of the decade: prices were still more than a tenth higher at the end of 1997 than a year before. After that, inflation in Poland mostly stayed low, until the energy prices that followed Russia's invasion of Ukraine pushed it to almost a fifth early in 2023. In December 2025 it was 2.4%.

## A Fixed Zloty Gave Everyone Something to Hold On To

The plan needed a fixed point that people could see every day, and that was the exchange rate. From the first of January a firm could buy dollars for its imports at one official rate, without asking permission, and Western governments put up a stabilisation fund of $1 billion to defend it.[^lipton] For a currency that had lost almost all its value against the dollar in the year before, it was a bold promise. The rate held:

{% capture code_zloty %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1996-12-31")

# the BIS gives the rate in the zloty of 1995: times 10,000 for the zloty of the time
zloty = economics.get_exchange_rates(period="monthly")["Poland"].astype(float)
zloty.index = zloty.index.astype(str)
zloty = (zloty * 10000).loc["1988-01":"1994-12"]

real_rate = economics.get_real_effective_exchange_rate()["Poland"].astype(float)
exports = economics.get_exports_to_gdp_ratio()["Poland"].astype(float)
current_account = economics.get_current_account_balance_to_gdp_ratio()["Poland"].astype(float)

yearly = pd.DataFrame({"Real exchange rate": real_rate, "Exports": exports, "Current account": current_account})
yearly.index = yearly.index.astype(str)
yearly = yearly.loc["1985":"1996"]

real_rise_1991 = yearly.loc["1991", "Real exchange rate"] / yearly.loc["1990", "Real exchange rate"] - 1
```
{% endcapture %}
{% include ft-chart.html id="pst-zloty" src="/assets/data/article-charts.json" label="Zloty per US dollar by month, January 1988 to December 1994, the real effective exchange rate of the zloty per year, 1985 to 1996, and exports and the current account balance of Poland as a share of GDP, 1985 to 1996" code=code_zloty mcp="What was the monthly exchange rate of Poland against the US dollar from January 1989 to December 1991, and what were its real effective exchange rate, exports to GDP ratio and current account balance to GDP ratio in each year from 1988 to 1993?" %}

**The zloty stayed at 9,500 to the dollar for almost a year and a half.**

The fixed rate worked because it had started at a very cheap level. Polish goods suddenly sold well abroad, and firms that had lost their customers at home found new ones in the West. That advantage wore off as Polish prices kept rising while the rate stood still, and by 1991 Polish goods had become more than 50% more expensive for foreigners. In the spring of 1991 the government devalued the zloty, and after that it moved the rate in small steps. A fixed rate can stop a hyperinflation quickly, [as it did in Bolivia in 1985](/articles/bolivia-hyperinflation-1985), and it has to be given up in time when prices keep rising faster than abroad.

## The Factories Paid for the Full Shops

The state firms lost their subsidies and their cheap credit at the same moment, households had less to spend, and the trade with the Soviet Union and its allies was falling apart. Output fell, and the question at the time was whether a country that went more slowly would do better:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2000-12-31")

countries = ["Poland", "Hungary", "Russia", "Ukraine"]

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[countries].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = gdp_per_person.loc["1989":"2000"] / gdp_per_person.loc["1989"] * 100
growth = gdp_per_person["Poland"].pct_change().loc["1986":"2000"]

lowest = level.min()
first_year_above_1989 = level.loc["1990":].gt(100).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="pst-output" src="/assets/data/article-charts.json" label="Real GDP per person with 1989 at 100 in Poland, Hungary, Russia and Ukraine, 1989 to 2000, and the change in real GDP per person in Poland per year, 1986 to 2000" code=code_output mcp="What was the real GDP per capita of Poland, Hungary, Russia and Ukraine in each year from 1989 to 2000 according to the Global Macro Database, with 1989 set to 100?" %}

**Output per person fell by almost a tenth in two years and was back above its level of 1989 by 1994.**

Hungary was the comparison people made at the time. It reformed step by step, and its output per person only returned to the level of 1989 in 2000. Russia and Ukraine, which went through the break-up of the Soviet Union as well, were still far below it in that year.

That comparison is no proof that speed made the difference. Poland had kept its private farms under communism, it had part of its debt cancelled, and it did not have to build a new state. My reading is that doing the painful part in one year gave new private firms stable money and free prices to work with early, and they carried the growth after 1992. The data shows that the fast reformer had the shortest fall, and it can't show the cause. How deep the fall was is also uncertain. Andrew Berg and Jeffrey Sachs argued in 1992 that the official figures of the time overstated it, since they counted the state factories and missed most of the new shops and traders.[^berg]

## Work Disappeared, and So Did the Reformers

Under communism there had been no unemployment in the statistics. State firms kept more people on the payroll than they had work for, and when they had to pay their own way, they let them go:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2000-12-31")

unemployment = economics.get_unemployment_rate(period="yearly")[["Poland", "Hungary"]].astype(float)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1990":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="pst-jobs" src="/assets/data/article-charts.json" label="Unemployment in Poland as a share of the labour force, 1990 to 2000, and unemployment in Poland and Hungary, 1990 to 2000" code=code_jobs mcp="What was the unemployment rate of Poland and Hungary in each year from 1990 to 2000 according to the Global Macro Database?" %}

**By 1993 about one in six Poles who wanted a job had none.**

Next to that, the growth that came later did not bring those jobs back for good. Unemployment eased for some years, but by 2000 it was almost as high as it had been at its worst. Balcerowicz left the government at the end of 1991. In the election of September 1993 voters handed power to the Democratic Left Alliance, the successor of the communist party, together with the Polish People's Party. The new government did not bring the price controls back, which says something about how far the change had gone in four years.

## Creditors Cut the Bill in Half

Poland also started out owing more than it could pay, most of it in foreign currency to Western governments and banks. Government debt measured against the size of the economy:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1986-01-01", end_date="2000-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio()["Poland"].astype(float)
debt_to_gdp.index = debt_to_gdp.index.astype(str)
debt_to_gdp = debt_to_gdp.loc["1986":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="pst-debt" src="/assets/data/article-charts.json" label="Government debt of Poland as a share of GDP, 1986 to 2000" code=code_debt mcp="What was the government debt to GDP ratio of Poland in each year from 1986 to 2000 according to the Global Macro Database?" %}

**Government debt went from close to nine tenths of GDP in 1990 to about a third in 2000.**

In April 1991 the creditor governments, which deal with such debts together in the Paris Club, agreed to cancel half of their claims in stages.[^paris] It was an exception they made in that year for Poland and Egypt, and an agreement with the commercial banks followed in 1994. Anyone who holds Poland up as the model should count this in. A government paying interest in dollars on a debt worth most of a year's national income has far less room to keep its budget tight than one that owes half as much.

## Then and Now: Czechoslovakia Started From Calm

A year after Poland, on the first day of 1991, Czechoslovakia freed most of its prices in one step, with Václav Klaus as finance minister and a devalued, fixed koruna. The starting point was very different. Czechoslovak prices had been stable under communism, and there was no hyperinflation to stop. Freed prices made one big jump there too, and then rose far more slowly:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="1996-12-31")

countries = ["Czech Republic", "Poland"]

inflation = economics.get_inflation_rate(period="yearly")["Czech Republic"].astype(float)
inflation.index = inflation.index.astype(str)

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[countries].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)
level = gdp_per_person / gdp_per_person.loc["1989"] * 100

unemployment = economics.get_unemployment_rate(period="yearly")[countries].astype(float)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1990":"1996"]
```
{% endcapture %}
{% include ft-chart.html id="pst-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in the Czech lands per year, 1989 to 1996, real GDP per person with 1989 at 100 in the Czech lands and Poland, 1989 to 1996, and unemployment in the Czech lands and Poland, 1990 to 1996" code=code_then_now mcp="What were the yearly inflation rate of the Czech Republic from 1989 to 1996, and the real GDP per capita and unemployment rate of the Czech Republic and Poland in each year from 1989 to 1996, according to the Global Macro Database?" %}

**Czech prices rose by more than half in 1991 and by about a tenth in 1992.**

In Poland prices were still rising by more than 40% a year at the end of 1992. My reading is that people in a country with no hyperinflation behind it are not used to expecting the next price rise, so a single jump could stay a single jump. The faster rise of 1993 came from a new value added tax.

The Czech lands made a different trade-off on jobs. Their output took two years longer than Poland's to get back to the level of 1989, and unemployment did not go much above 4% in those years. Firms that would have closed in Poland were kept going, which saved jobs and held growth back. That is how I read the two facts together, and the data shows them side by side without proving the link.

Balcerowicz later explained why he had chosen speed: a new government has a short period in which people will accept hardship, and he wanted to use it before it was over.[^balcerowicz] Poland's voters did turn against the reformers within four years, and what they had built stayed in place after them.

[^lipton]: [David Lipton and Jeffrey Sachs, "Creating a Market Economy in Eastern Europe: The Case of Poland", Brookings Papers on Economic Activity, 1990](https://www.brookings.edu/articles/creating-a-market-economy-in-eastern-europe-the-case-of-poland/){:target="_blank"}
[^berg]: [Andrew Berg and Jeffrey Sachs, "Structural Adjustment and International Trade in Eastern Europe: The Case of Poland", Economic Policy, 1992](https://doi.org/10.2307/1344514){:target="_blank"}
[^paris]: [Paris Club, agreement with Poland of 21 April 1991](https://clubdeparis.org/en/sites/clubdeparis/accueil/pays-accords-signes/recherche-accords-signes/fiches/p/pologne-21-avril-1991.html){:target="_blank"}
[^balcerowicz]: [Leszek Balcerowicz, "Understanding Postcommunist Transitions", Journal of Democracy, 1994](https://doi.org/10.1353/jod.1994.0053){:target="_blank"}

### Data and method

**Source:** the monthly consumer price index of Poland comes from the OECD, January 1989 to December 2025, and the zloty per US dollar from the Bank for International Settlements, monthly averages and daily rates, 1988 to 1994. The yearly consumer price index, the real effective exchange rate, exports and the current account as a share of GDP, real GDP per person, unemployment, government debt as a share of GDP and yearly inflation of Poland, Hungary, the Czech Republic, Russia and Ukraine come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1985 to 2000.

**How the series is built:** the monthly price index is not seasonally adjusted and, for these years, is published in whole steps of a small number. The exchange rate is the official rate. Real GDP per person is GDP at constant prices divided by the population. The Czech series covers the Czech part of Czechoslovakia to 1992 and the Czech Republic after it.

**What I did to it:** the change per month and over twelve months is calculated from the monthly index, the first from January 1990 and the second from December 1990, since the index of 1989 is too coarse to divide by. I multiplied the exchange rate by 10,000 to undo the redenomination of 1 January 1995, which made one new zloty of 10,000 old ones. The yearly price level is set to 100 in 1988 and output per person to 100 in 1989. The fall of the zloty in 1989 compares the monthly averages of January and December.

**Limits:** the monthly figures of 1990 can be about one percentage point off because of the rounding in the index, and the first months a few points. Lipton and Sachs give 78.6% for January 1990 from the finance ministry, where the index gives 79.4%. Output of the first years is a later reconstruction and differs from the official figures of the time. The database's unemployment figure for 1994 is lower than the registered figures of the time and probably holds a change of source. The five parts of the programme, the rate of 6,500, the stabilisation fund, the debt agreements and the political dates come from the literature and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Lipton and Jeffrey Sachs, "[Creating a Market Economy in Eastern Europe: The Case of Poland](https://www.brookings.edu/articles/creating-a-market-economy-in-eastern-europe-the-case-of-poland/){:target="_blank"}" (Brookings Papers on Economic Activity, 1990), by two advisers of the Polish government, written in the first months of the plan. Andrew Berg and Jeffrey Sachs, "[Structural Adjustment and International Trade in Eastern Europe: The Case of Poland](https://doi.org/10.2307/1344514){:target="_blank"}" (Economic Policy, 1992), on how much output really fell. Leszek Balcerowicz, "[Understanding Postcommunist Transitions](https://doi.org/10.1353/jod.1994.0053){:target="_blank"}" (Journal of Democracy, 1994), his own account of why he chose speed.

{% include ft-charts-script.html %}
