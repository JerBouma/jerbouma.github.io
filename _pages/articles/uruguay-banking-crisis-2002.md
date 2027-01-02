---
title: "Uruguay's 2002 Banking Crisis: How Argentina Emptied Its Banks"
seo_title: "Uruguay 2002 Banking Crisis: The Run From Argentina"
date: 2038-02-09 15:00:00 +0100
last_modified_at: 2038-02-09
permalink: /articles/uruguay-banking-crisis-2002
excerpt: "After Argentina froze its bank accounts in December 2001, the run moved across the River Plate, and within seven months Uruguay's foreign reserves had fallen from about $3 billion to $650 million."
description: "Uruguay's 2002 banking crisis explained: Argentine depositors, the float of the peso, the bank holiday of July 2002, the US bridge loan and the 2003 debt exchange."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For decades Argentines kept their savings in dollars in Montevideo, out of reach of their own governments. In 2002 they came to take them back, and Uruguayans followed them to the counter."
cover:
  image: /assets/images/articles/uruguay-banking-crisis-2002/cover.jpg
  alt: "Black and white photograph of the entrance of the head office of the Banco de la República in Montevideo: tall fluted stone columns on square bases, closed carved wooden doors and a wide flight of steps."
  credit: "Banco de la República, calle Cerrito esquina Zabala, Montevideo, 1932, Centro de Fotografía de Montevideo, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Banco_de_la_Rep%C3%BAblica_-_0735FMHA.tif"
  position: "50% 60%"
  creator: "Centro de Fotografía de Montevideo"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Tuesday 30 July 2002 the banks of Uruguay did not open. The government had declared a bank holiday, because in the days before more than $100 million a day had been leaving them, and the central bank was running out of dollars to pay it out. At the end of 2001 it had held about $3 billion of foreign reserves. By early August about $650 million was left.[^aug]

How did a crisis in Argentina empty the banks of the country across the river? Argentines had long kept their dollars in Montevideo, and when their own banks froze their accounts at the end of 2001, they drew on those savings first. Uruguayans then saw what could happen and took out their own, until the state had to close the banks, let the peso go and borrow from Washington to open them again. It shows how fast a bank run spreads when deposits are in dollars and the central bank cannot print them. I use the Global Macro Database for GDP, prices, jobs and debt from 1960 to 2025, the Bank for International Settlements for the daily exchange rate and the World Bank for foreign reserves.

## The Economy Had Been Shrinking Since 1999

Uruguay was known as the Switzerland of South America. It had strict banking secrecy, a stable democracy and banks that took deposits in dollars, and much of that money came from Argentina. At the end of 2001 deposits of people who lived outside Uruguay came to $6.6 billion, a large sum for an economy of a little over three million people.[^march]

The economy itself was in trouble well before the run. In January 1999 [Brazil let its currency fall](/articles/brazil-devaluation-1999), and Uruguay's biggest customers suddenly found its goods expensive. Next to that, Argentina, the other big neighbour, went into its own long recession. Uruguay's output fell year after year:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["Uruguay", "Argentina"], inflation_adjusted=True)
gdp.index = gdp.index.astype(str)

# 1998 = 100
rebased = gdp / gdp.loc["1998"] * 100
```
{% endcapture %}
{% include ft-chart.html id="uy2-gdp" src="/assets/data/article-charts.json" label="Real GDP of Uruguay and Argentina, 1998 = 100" code=code_gdp mcp="Using the Global Macro Database, what was the real GDP of Uruguay and Argentina each year from 1996 to 2025, rebased to 1998 = 100?" %}

**By 2002 Uruguay's economy was about a seventh smaller than in 1998.**

So the banks were hit at a moment when the country had no growth to lean on. A recession had already made borrowers weaker and the government's debt larger, and the run turned that into a crisis of the banks and of the currency at the same time.

## Argentines Took Their Dollars Out First

In December 2001 Argentina limited how much cash people could take out of their own banks, the [corralito](/articles/argentina-2001-crisis). In January 2002 it gave up the peg of the peso to the dollar. Argentines who needed money, or who feared the same would happen next door, went to Montevideo for the dollars they had kept there.

Uruguay's two largest private banks were both closely tied to Argentina. In February 2002 the central bank took over one of them, the subsidiary of an Argentine bank, and the capital of the other had been drained by an alleged fraud.[^march] From then on Uruguayans began to take out their savings as well, and the central bank paid for the withdrawals with its reserves:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2025-12-31")

# millions of US dollars, end of year
reserves = economics.get_foreign_exchange_reserves(countries=["Uruguay"])
```
{% endcapture %}
{% include ft-chart.html id="uy2-reserves" src="/assets/data/article-charts.json" label="Foreign reserves of Uruguay" code=code_reserves mcp="Using the World Bank data, what were the total foreign exchange reserves of Uruguay at the end of each year from 1995 to 2025, in US dollars?" %}

**Over 2002 three quarters of the country's foreign reserves were gone.**

In early June the president, Jorge Batlle, was recorded off the record in a television interview calling Argentines "a bunch of thieves". Within days he travelled to Buenos Aires to apologise to President Eduardo Duhalde in person.[^batlle]

## The Peso Was Let Go in June

Until then the central bank kept the peso inside a band against the dollar, which it moved down step by step. From 20 June 2002 it stopped defending the band and let the peso float.[^june] With reserves draining, it no longer had the dollars to hold the line:

{% capture code_peso %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2001-01-01", end_date="2025-12-31")

peso = economics.get_exchange_rates(countries=["Uruguay"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="uy2-peso" src="/assets/data/article-charts.json" label="Uruguayan pesos per US dollar" code=code_peso mcp="Using the BIS exchange rates, how many Uruguayan pesos did a US dollar cost each day from January 2001 to December 2003, and what was the weakest rate after the float of 20 June 2002?" %}

**At its weakest, in September 2002, a dollar cost almost twice as many pesos as on the day before the float.**

A cheaper peso usually helps a small exporter. In Uruguay it also hurt, because so much was in dollars: most deposits, many loans to households and firms that earned in pesos, and most of the government's debt. Every fall of the peso made those debts larger against the incomes that had to pay them, which is why the float alone did not stop the run.

## Six Days With the Banks Shut

The bank holiday that started on 30 July lasted until Monday 5 August. In those days the government, Congress and the IMF put together a plan.[^aug] Three insolvent private banks, Banco Comercial, Banco de Montevideo with Caja Obrera, and Banco de Crédito, would be closed and wound down. Sight and savings accounts in dollars at the two state banks, the Banco República and the mortgage bank, would be paid out in full from a new fund. Their time deposits in dollars were stretched by law to between one and three years, at a higher interest rate.

To fill the fund before the IMF's money arrived, the US Treasury lent Uruguay $1.5 billion. It was drawn on the day the banks reopened and paid back four days later.[^treasury] Households paid the price in the years after:

{% capture code_people %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries=["Uruguay"], period="yearly")
inflation = economics.get_inflation_rate(countries=["Uruguay"], period="yearly")
banking_crisis = economics.get_banking_crisis(countries=["Uruguay"])
```
{% endcapture %}
{% include ft-chart.html id="uy2-people" src="/assets/data/article-charts.json" label="Unemployment and inflation in Uruguay" code=code_people mcp="Using the Global Macro Database, what were the unemployment rate of Uruguay from 1990 to 2010 and its inflation rate from 1960 to 2025, and in which years did Uruguay have a banking crisis?" %}

**In 2003 about one in six Uruguayans who wanted a job could not find one.**

Prices also rose again. The country had spent the 1990s bringing inflation down from above 100% a year to about 4%, and the cheaper peso pushed it back to almost 20% in 2003, as imports cost more. It was the second banking crisis since 1960 in the Global Macro Database, after the one of 1981.

## Bondholders Waited Five Years Longer

Much of the government's debt was in dollars as well, so the fall of the peso and of output together more than doubled it against the size of the economy. Argentina had stopped paying its creditors. Uruguay chose another route:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=["Uruguay"])
```
{% endcapture %}
{% include ft-chart.html id="uy2-debt" src="/assets/data/article-charts.json" label="Government debt of Uruguay as a share of GDP" code=code_debt mcp="Using the Global Macro Database, what was the government debt of Uruguay as a share of GDP each year from 1995 to 2025?" %}

**At its peak in 2003 the government's debt was about as large as a year of the country's output.**

In the spring of 2003 the government asked its bondholders to swap their bonds for new ones that ran about five years longer, at much the same interest rate. The exchange was voluntary, and 93% of the investors took part.[^exchange] The amounts owed were not cut, and the country got time. Growth came back in 2003, and by 2006 output was above its level of 1998 again.

In 2025 the economy was about three quarters larger than in 1998, and output per person about two thirds larger, as the population grew only slowly. Government debt was about two thirds of GDP, below the peak of 2003 but well above where it stood before the crisis.

## Then and Now: Argentina's Next Crisis Passed Uruguay By

Argentina had another crisis in 2018 and 2019. The peso lost about half its value in 2018, the country went back to the IMF, and in September 2019 it brought back controls on buying dollars. Its output fell in both years. Across the river the reaction was far smaller this time:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2013-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product(countries=["Uruguay", "Argentina"], inflation_adjusted=True, growth=True)
```
{% endcapture %}
{% include ft-chart.html id="uy2-then" src="/assets/data/article-charts.json" label="Real GDP growth of Uruguay and Argentina, 2014 to 2025" code=code_then mcp="Using the Global Macro Database, what was the yearly real GDP growth of Uruguay and Argentina from 2014 to 2025?" %}

**Uruguay's economy barely grew in 2018 and 2019, and this time it did not shrink.**

There was no run on its banks either. In my reading, the lessons of 2002 explain much of that. The peso floats, so there is no band to defend, and the central bank holds far more reserves than it did: at the end of 2025 they came to about $19 billion, six times the level of 2001. What does not show in these series is who owns the deposits. The series I would watch for the next Argentine crisis are Uruguay's reserves, the share of its deposits held by people abroad and the price of a dollar in pesos, which was about 39 at the end of 2025.

[^aug]: [Government of Uruguay, Letter of Intent to the IMF, 4 August 2002](https://www.imf.org/external/np/loi/2002/ury/03/index.htm){:target="_blank"}
[^march]: [Government of Uruguay, Letter of Intent to the IMF, 12 March 2002](https://www.imf.org/External/NP/LOI/2002/ury/01/index.htm){:target="_blank"}
[^batlle]: [MercoPress, I'm sorry, 4 June 2002](https://en.mercopress.com/2002/06/04/i-m-sorry){:target="_blank"}
[^june]: [Government of Uruguay, Letter of Intent to the IMF, 18 June 2002](https://www.imf.org/external/np/loi/2002/ury/02/index.htm){:target="_blank"}
[^treasury]: [US Treasury, statement on the repayment of the bridge loan to Uruguay, 12 August 2002](https://home.treasury.gov/news/press-releases/po3345){:target="_blank"}
[^exchange]: [Government of Uruguay, Letter of Intent to the IMF, 27 June 2003](https://www.imf.org/external/np/loi/2003/ury/03/index.htm){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly real GDP, real GDP per person, inflation, unemployment, government debt to GDP and the years of banking crises of Uruguay and Argentina, 1960 to 2025; the Bank for International Settlements for the daily price of a US dollar in Uruguayan pesos, January 2001 to December 2025; the World Bank's total reserves including gold, from the IMF's International Financial Statistics, 1995 to 2025.

**How the series is built:** real GDP is in constant prices of the national currency. Inflation is the yearly change in consumer prices and unemployment the yearly average share of the labour force without a job. The banking crisis years are the database's yes-or-no flags, which follow the chronologies of Reinhart and Rogoff and of Laeven and Valencia. Reserves are counted at the end of each year.

**What I did to it:** I rebased real GDP to 1998 = 100 for both countries and divided reserves by a thousand to show billions of dollars. For the longer tab of the exchange rate chart I kept the last daily rate of each month. The BIS series has no rate on a few days, among them 19 June 2002, the day before the float, so the rate before the float is that of 18 June.

**Limits:** yearly figures hide how fast the crisis moved within 2002: reserves at the end of the year were higher than their low in August. The data has no series of deposits by who owns them, so the run itself comes from the IMF documents cited. The figures for 2025 are early estimates. Why Uruguay came through 2018 and 2019 better is my reading of the timing, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Luis de la Plaza and Sophie Sirtaine, "[An analysis of the 2002 Uruguayan banking crisis](https://ideas.repec.org/p/wbk/wbrwps/3780.html){:target="_blank"}" (World Bank Policy Research Working Paper 3780, 2005), on how the run went bank by bank. Gaston Gelos, Alejandro Lopez Mejia and Marco Piñón-Farah, "[Macroeconomic Implications of Financial Dollarization: The Case of Uruguay](https://www.imf.org/en/publications/occasional-papers/issues/2016/12/31/macroeconomic-implications-of-financial-dollarization-the-case-of-uruguay-21761){:target="_blank"}" (IMF Occasional Paper, 2008), on why deposits in dollars made the crisis so deep.

{% include ft-charts-script.html %}
