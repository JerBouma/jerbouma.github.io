---
title: "Poland's Shock Therapy: Prices Rose 79% in One Month"
seo_title: "Poland's Shock Therapy of 1990: The Balcerowicz Plan in Data"
date: 2029-02-13 15:00:00 +0100
last_modified_at: 2029-02-13
permalink: /articles/poland-shock-therapy-1990
excerpt: "On 1 January 1990 Poland freed its prices and fixed the zloty at 9,500 per dollar. Consumer prices rose 79.4% that month and 4.0% in March, and output per person was back above its level of 1989 by 1994."
description: "Poland's shock therapy of 1990 in data: prices rose 79.4% in January, the zloty held at 9,500 per dollar for 16 months and output per person recovered by 1994."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Poland ended 1989 with a hyperinflation, empty shops and a currency nobody wanted to hold. Its new government changed the prices, the budget and the exchange rate on one day."
key_points:
  - "Consumer prices in Poland rose 79.4% in January 1990 and 4.0% in March, and the zloty stayed at 9,500 per dollar for 16 months."
  - "Real GDP per person fell 8.9% between 1989 and 1991 and passed its level of 1989 again in 1994. Hungary got there in 2000, and Russia was 34.4% below it in that year."
  - "Unemployment went to 16.4% in 1993 from 6.3% in 1990, and prices were 18.6% higher in December 1996 than a year before, so the last part of the inflation took years."
cover:
  image: /assets/images/articles/poland-shock-therapy-1990/cover.jpg
  alt: "Colour photograph from 1990 of the Palace of Culture and Science in Warsaw, a tall stone tower with smaller corner towers, seen from the square in front of it under a hazy blue sky."
  credit: "The Palace of Culture and Science in Warsaw in 1990, photo fdecomite, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Eastern_Europe_1990_(4523911471).jpg"
  position: "50% 60%"
  creator: "fdecomite"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 1 January 1990 the Polish government freed most prices, cut the subsidies that had kept them low and fixed the zloty at 9,500 to the dollar. Consumer prices rose 79.4% in that one month.

Can a country stop a hyperinflation and move to market prices on the same day? Poland did, and it paid for it. Prices rose 4.0% in March 1990, the exchange rate held for 16 months, and output per person fell 8.9% in two years and was back above its level of 1989 by 1994, sooner than in Hungary, Russia or Ukraine. The reason to do everything at once is that the parts need each other. Free prices only work with money that keeps its value, and money only keeps its value when the central bank stops paying for the budget. Unemployment, which officially had not existed, went to 16.4% in 1993. I follow prices, the zloty, output, jobs and debt from 1985 to 2000 with the monthly consumer prices of the OECD, the exchange rates of the Bank for International Settlements and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}.

## Prices Rose 79.4% in January 1990 and 4.0% in March

Poland went into 1990 with prices already running away. The last communist government had freed food prices in August 1989 while wages followed prices automatically and the central bank paid for the budget deficit. Consumer prices were on average 3.4 times as high in 1989 as in 1988, and the dollar went from 506 zloty in January 1989 to 5,235 in December at the official rate. In September 1989 a government led by Solidarity took office under Tadeusz Mazowiecki, with Leszek Balcerowicz as finance minister.

His programme had five parts, as his advisers David Lipton and Jeffrey Sachs described it a few months later. The budget would be balanced by cutting subsidies and investment. Credit would be kept tight with high interest rates. The zloty would be devalued, made convertible and then held. State firms would pay a heavy tax on wage rises above a norm. And prices would be free, apart from a few regulated ones such as public utilities. Consumer prices per month, with the change over twelve months on the second tab and the price level on the third:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1996-12-31")

# monthly consumer price index of the OECD
monthly = economics.get_consumer_price_index(period="monthly", oecd_source=True)["Poland"].astype(float)
monthly.index = monthly.index.astype(str)

per_month = monthly.pct_change().loc["1990-01":"1991-06"]
over_twelve_months = monthly.pct_change(12).loc["1990-12":"1996-12"]

# yearly price level of the Global Macro Database, 1988 = 100
yearly = economics.get_consumer_price_index(period="yearly")["Poland"].astype(float)
yearly.index = yearly.index.astype(str)
level = (yearly / yearly.loc["1988"] * 100).loc["1985":"1996"]
```
{% endcapture %}
{% include ft-chart.html id="pst-prices" src="/assets/data/article-charts.json" label="Change in consumer prices in Poland on the month before, January 1990 to June 1991, the change over twelve months, December 1990 to December 1996, and the price level per year with 1988 at 100, 1985 to 1996" code=code_prices mcp="What was the monthly consumer price index of Poland from the OECD from December 1989 to June 1991, and by how much did it rise in each month?" %}

**Consumer prices rose 79.4% in January 1990, 23.0% in February and 4.0% in March.** The jump was meant to happen. Lipton and Sachs called it "a one-time corrective inflation": people held more zloty than there were goods to buy at the old prices, and one large price rise made that money worth less. West Germany had solved the same problem in 1948 by [replacing the Reichsmark and cancelling most of the savings](/articles/german-currency-reform-1948), and Poland let prices do that work.

Wages could not follow because of the tax, so the wage bought far less on paper. Lipton and Sachs warned against reading that as an equal fall in living standards. In an economy of shortages a wage is partly a claim on goods that are not in the shop, and a lower real wage can simply mean that the queues are gone.

The second tab shows what the first three months did not solve. Prices were 247.1% higher in December 1990 than a year before, 61.0% in December 1991 and 18.6% in December 1996. The hyperinflation was over by the spring of 1990, and getting from there to an ordinary inflation rate took the rest of the decade.

## The Zloty Held at 9,500 per Dollar for 16 Months

The fixed exchange rate was the anchor of the plan. On 1 January 1990 the official rate went to 9,500 zloty per dollar from 6,500, and from that day a firm could buy dollars for its imports at that one rate without asking permission. Western governments put up a stabilisation fund of $1 billion to defend it, next to a loan of $700 million from the IMF. The zloty per dollar, with the real exchange rate on the second tab and trade on the third:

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

**The official rate stayed at 9,500 zloty per dollar from January 1990 until 16 May 1991.** A currency that had lost nine tenths of its value against the dollar during 1989 did not move for 16 months.

Prices kept rising while the rate stood still. Between December 1989 and April 1991 consumer prices rose to 4.5 times their level, so Polish goods became much dearer abroad. The real effective exchange rate, which corrects the rate for the difference in inflation with the trading partners, was 55.7% higher in 1991 than in 1990. On 17 May 1991 the dollar was set at 11,100 zloty, and after that the rate was moved up in small steps.

The third tab shows why the peg could start so low. Exports were 26.3% of GDP in 1990, against 18.7% in 1989, and the current account had a surplus of 4.6% of GDP. The zloty had been fixed at a cheap rate, and firms that could not sell at home sold abroad. By 1993 the current account showed a deficit of 6.0% of GDP. A fixed rate stops a hyperinflation quickly, [as it did in Bolivia in 1985](/articles/bolivia-hyperinflation-1985), and it has to be given up in time when prices keep rising faster than abroad.

## Output per Person Fell 8.9% and Was Back by 1994

The shops filled within weeks, and the factories took much longer. State firms lost their subsidies and their cheap credit at once, households had less to spend, and trade with the Soviet Union was falling apart. Output per person with 1989 at 100, next to Hungary, Russia and Ukraine, with the growth per year on the second tab:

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

**Polish real GDP per person fell 8.9% between 1989 and 1991 and passed its level of 1989 again in 1994.** It grew 6.9% in 1995, and in 2000 it was 41.5% above 1989.

Hungary is the comparison people made at the time. It reformed step by step, and its inflation was never higher than 34.8% a year. Its output per person was at its lowest in 1993, 17.1% below 1989, and passed that level only in 2000. Russia was 34.4% below its level of 1989 in 2000 and Ukraine 57.6%.

That comparison is no proof that speed did it. Poland had kept its private farms under communism, it got part of its debt cancelled, and it did not go through the break-up of a state as the Soviet republics did. My reading is that doing the painful part in one year gave new private firms stable money and free prices to work with early, and they carried the growth after 1992. The data shows that the fast reformer had the shortest fall. It can't show the cause.

How deep the fall was is also uncertain. The official figures of the time showed a much larger drop in 1990 and 1991. Andrew Berg and Jeffrey Sachs argued in 1992 that those figures overstated it, since they counted the state factories and missed most of the new shops and traders.

## Unemployment Went to 16.4% From 6.3%

The cost shows most clearly in jobs. Before 1990 state firms had kept more people on the payroll than they had work for, and unemployment did not exist in the statistics. Unemployment as a share of the labour force, with Hungary on the second tab:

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

**Unemployment in Poland was 6.3% in 1990 and 16.4% in 1993.** Hungary came to 11.3% in that year. Polish unemployment was 16.1% in 2000, after eight years of growth. So output grew for years without the jobs coming back.

The reformers lost office over it. Balcerowicz left the government at the end of 1991, and the election of 19 September 1993 was won by the Democratic Left Alliance, the successor of the communist party, together with the Polish People's Party. The new government did not bring the price controls back.

## Debt Fell to 36.2% of GDP From 87.7%

Poland also started with a debt it could not pay. It had borrowed heavily in the West in the 1970s, and most of what the government owed was in foreign currency. Government debt as a share of GDP:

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

**Government debt was 87.7% of GDP in 1990 and 36.2% in 2000.** In 1991 the governments Poland owed money to, which work together in the Paris Club, agreed to cancel about half of their claims in stages, an exception they made for Poland and Egypt in that year. An agreement with the commercial banks followed in 1994. The chart shows it in the step from 81.8% of GDP in 1993 to 47.3% in 1995.

Anyone who holds Poland up as the model should count this in. A government that has to pay interest on 87.7% of GDP in foreign currency has far less room to keep its budget tight than one that owes half of that.

## Then and Now: Czechoslovakia Did the Same a Year Later With Less Inflation

On 1 January 1991 Czechoslovakia freed most of its prices in one step, with Václav Klaus as finance minister and a devalued, fixed koruna, as Poland had done a year before. The starting point was different. Czechoslovak prices had been stable, with inflation of 1.4% in 1989, where Poland came out of a hyperinflation. Inflation in the Czech lands per year, with output per person next to Poland on the second tab and unemployment on the third:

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

**Czech consumer prices rose 57.7% in 1991 and 11.1% in 1992.** The freed prices made one step and inflation stayed near that lower level, apart from 1993, when a new value added tax pushed it to 20.8%. In Poland prices were still 44.7% higher in December 1992 than a year before. My reading is that a country with no hyperinflation behind it has no habit of expecting the next price rise, so one step could stay one step.

The other two tabs show a different trade-off. Czech output per person fell 12.4% between 1989 and 1992 and was back at its level of 1989 in 1996, two years after Poland. Unemployment did not go above 4.2% in any year to 1996. The Czech lands lost fewer jobs and took longer to recover. I read those two facts together: firms that would have closed in Poland were kept going, which saved jobs and held growth back. The data shows them side by side and does not prove the link.

For a country that frees its prices and stabilises its money in one go, three series say most. The first is the monthly price change in the third month, since that is when the one-time jump should be over. In Poland it was 4.0%. The second is how far prices rise against a fixed exchange rate, since that decides how long the rate can last. Poland's 16 months ended with prices at 4.5 times their level. The third is unemployment after two or three years, when voters have their say. Poland voted its reformers out in 1993 with unemployment at 16.4%, and the free prices and the convertible zloty stayed.


### Data and method

**Source:** the monthly consumer price index of Poland comes from the OECD, January 1989 to December 1996, and the zloty per US dollar from the Bank for International Settlements, monthly averages and daily rates, 1988 to 1994. The yearly consumer price index, the real effective exchange rate, exports and the current account as a share of GDP, real GDP per person, unemployment, government debt as a share of GDP and yearly inflation of Poland, Hungary, the Czech Republic, Russia and Ukraine come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1985 to 2000.

**How the series is built:** the monthly price index is not seasonally adjusted and, for these years, is published in whole steps of a small number. The exchange rate is the official rate. Real GDP per person is GDP at constant prices divided by the population. The Czech series covers the Czech part of Czechoslovakia to 1992 and the Czech Republic after it.

**What I did to it:** the change per month and over twelve months is calculated from the monthly index, the first from January 1990 and the second from December 1990, since the index of 1989 is too coarse to divide by. I multiplied the exchange rate by 10,000 to undo the redenomination of 1 January 1995, which made one new zloty of 10,000 old ones. The yearly price level is set to 100 in 1988 and output per person to 100 in 1989. The fall of the zloty in 1989 compares the monthly averages of January and December.

**Limits:** the monthly figures of 1990 can be about one percentage point off because of the rounding in the index, and the first months a few points. Lipton and Sachs give 78.6% for January 1990 from the finance ministry, where the index gives 79.4%. Output of the first years is a later reconstruction and differs from the official figures of the time. The database's unemployment figure for 1994 is lower than the registered figures of the time and probably holds a change of source. The five parts of the programme, the rate of 6,500, the stabilisation fund, the debt agreements and the political dates come from the literature and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Lipton and Jeffrey Sachs, "[Creating a Market Economy in Eastern Europe: The Case of Poland](https://www.brookings.edu/articles/creating-a-market-economy-in-eastern-europe-the-case-of-poland/){:target="_blank"}" (Brookings Papers on Economic Activity, 1990), by two advisers of the Polish government, written in the first months of the plan. Andrew Berg and Jeffrey Sachs, "[Structural Adjustment and International Trade in Eastern Europe: The Case of Poland](https://doi.org/10.2307/1344514){:target="_blank"}" (Economic Policy, 1992), on how much output really fell. Leszek Balcerowicz, "[Understanding Postcommunist Transitions](https://doi.org/10.1353/jod.1994.0053){:target="_blank"}" (Journal of Democracy, 1994), his own account of why he chose speed.

{% include ft-charts-script.html %}
