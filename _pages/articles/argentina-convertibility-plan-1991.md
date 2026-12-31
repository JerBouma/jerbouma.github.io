---
title: "Argentina's Convertibility Plan: How a Law Stopped Inflation"
seo_title: "Argentina's Convertibility Plan of 1991 Explained"
date: 2037-01-13 15:00:00 +0100
last_modified_at: 2037-01-13
permalink: /articles/argentina-convertibility-plan-1991
excerpt: "On 1 April 1991 a law fixed the dollar at 10,000 australes. Prices stopped racing within months, but it took until August 1993 before they rose less than 10% a year."
description: "Argentina's convertibility plan of 1991 explained: a law fixed the dollar at 10,000 australes, and inflation fell from over 2,000% in 1990 to single digits."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Argentina had stopped its inflation twice in the 1980s, and twice it came back. In 1991 Congress tried something else: it wrote the price of the dollar into law."
cover:
  image: /assets/images/articles/argentina-convertibility-plan-1991/cover.jpg
  alt: "The stone palace of the Argentine Congress in Buenos Aires seen from the street, with its green dome and the round wing of the debating chamber behind a tall iron fence."
  credit: "Congreso de la Nación Argentina, view of the chamber wing, photo by Sergio Panei Pitrau (Gelpgim22), 8 January 2012, CC BY 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Congreso_de_la_Naci%C3%B3n_Argentina_-_Hemiciclo.JPG"
  position: "50% 20%"
  creator: "Sergio Panei Pitrau (Gelpgim22)"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On 1 April 1991 a new law took effect in Argentina. From that day the central bank had to sell a US dollar to anyone who asked for 10,000 australes, and the dollars it held had to be worth at least all the money it had issued.[^law] Congress had passed it a few days earlier. It was the plan of Domingo Cavallo, who had been economy minister for only two months.[^ieo] In February, before he could get it through, prices in the shops had risen by more than a quarter in a single month.

How did a law manage what two plans in the 1980s could not, and how quickly did it work? Prices stopped racing within months, but it took more than two years, until the summer of 1993, before they rose by less than a tenth a year. The reason was in the law itself: it took away the central bank's power to print money for the government, and it banned the clauses that pushed every price up with the last one. I follow the dollar and consumer prices month by month with data from the Bank for International Settlements, and output and jobs by year with the Global Macro Database, from 1985 to 1998.

## A Dollar for 10,000 Australes

Argentina came out of 1989 with [a hyperinflation](/articles/argentina-hyperinflation-1989) behind it and very little trust left in its own money. Savers kept dollars, and anyone with australes spent them quickly. At the turn of 1990 the government of Carlos Menem swapped people's time deposits for ten-year bonds, but the austral kept falling, and in February 1991 the price of a dollar rose by almost half in a few weeks:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="1993-12-31", rounding=12)

dollar = economics.get_exchange_rates(period="monthly")["Argentina"]
```
{% endcapture %}
{% include ft-chart.html id="cvp-dollar" src="/assets/data/article-charts.json" label="Price of a US dollar in Argentine pesos, monthly, 1990 to 1993" code=code_dollar mcp="What was the monthly exchange rate of the Argentine peso against the US dollar from January 1990 to December 1993, according to the Bank for International Settlements?" %}

**In 1990 the price of a dollar tripled, and after April 1991 it hardly moved at all.**

The law did three things. It fixed the rate and made the central bank stand behind it with its reserves, so a new austral could only come into the world against a dollar someone brought in. It ended the habit of tying contracts, rents and wages to past inflation: from April 1991 a debt in australes was paid at its face value, and every rule that allowed prices to be updated by an index was repealed.[^law] And it let the government give the currency a new name later on. That came on 1 January 1992, when the peso replaced the austral at 10,000 to one, so that a peso was worth a dollar.[^ieo]

A fixed rate on its own was not new. The Austral plan of 1985 had fixed one too, and it lasted about two years. What was new was that the rule was a law that a minister could not quietly bend, and that the money supply was tied to it.

## Prices Took More Than Two Years to Settle

Inflation had already come down a long way before the law. In March 1990 prices almost doubled in one month, and by December the monthly rise was about 5%. Then came the burst of February 1991. After the law took effect, no month went above about 3%:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2025-12-31", rounding=12)

prices = economics.get_consumer_price_index(period="monthly")["Argentina"]
monthly_rise = prices.pct_change().loc["1990-01":"1994-12"]

twelve_month_inflation = economics.get_inflation_rate(countries=["Argentina"], period="monthly")["Argentina"]
below_10_percent = twelve_month_inflation.loc["1991-04":][twelve_month_inflation.loc["1991-04":] < 0.10].index[0]
```
{% endcapture %}
{% include ft-chart.html id="cvp-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Argentina, monthly rise 1990 to 1994 and twelve-month rate 1991 to 1994 and 1991 to 2025" code=code_inflation mcp="What was the monthly consumer price inflation rate of Argentina, compared with the same month a year earlier, from January 1991 to December 2025, and in which month after April 1991 did it first fall below 10 percent?" %}

**Prices rose by less than 10% a year for the first time in August 1993, more than two years after the law.**

A monthly rise of 2% sounds small, but over a year it adds up to more than a quarter. That is about where Argentina stood in the first months after the law. Prices of things that come from abroad or can be sold abroad, such as cars, clothes and grain, soon stopped rising, because they were set in dollars and the dollar stood still. Rents, school fees, haircuts and restaurant meals kept going up for longer. Their prices were set at home, and people still expected inflation, so they asked for more each time a contract ran out.

By 1994 the twelve-month rate was down to a few percent, and in the late 1990s prices even fell a little. The peg ended in January 2002, in [Argentina's crisis of 2001 and 2002](/articles/argentina-2001-crisis), and inflation slowly came back. In 2024 it was above 200% for most of the year, and in December 2025 consumer prices were about 32% higher than a year earlier.

## Argentina Became Expensive in Dollars

The inflation that was left over had a cost. With the dollar fixed, every rise in Argentine prices was also a rise in what Argentina cost in dollars, while prices in the United States rose only slowly:

{% capture code_dollar_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1991-01-01", end_date="1994-12-31", rounding=12)

prices = economics.get_consumer_price_index(period="monthly")[["Argentina", "United States"]]
dollar = economics.get_exchange_rates(period="monthly")["Argentina"]

# Argentine prices in dollars, against prices in the United States, with April 1991 at 100
in_dollars = pd.DataFrame({"Argentina": prices["Argentina"] / dollar, "United States": prices["United States"]}).loc["1991-04":"1994-12"]
in_dollars = in_dollars / in_dollars.loc["1991-04"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cvp-dollar-prices" src="/assets/data/article-charts.json" label="Consumer prices of Argentina in US dollars and of the United States, April 1991 = 100, monthly, 1991 to 1994" code=code_dollar_prices mcp="How much did the monthly consumer price index of Argentina and of the United States rise from April 1991 to December 1994, and how did the peso per dollar exchange rate change over that period, according to the Bank for International Settlements?" %}

**By the end of 1994 the same Argentine basket cost almost half as much again in dollars as in April 1991.**

In the United States the same kind of basket had become about a tenth dearer. The gap is the real appreciation of the peso: with the exchange rate fixed, all of Argentina's leftover inflation went into making the country more expensive than its trading partners. For a shop that sold imported goods that was good news, and for a factory that had to compete with them it was bad news. Exporters paid wages and rents that had risen by almost half in dollars, and sold at world prices that had hardly moved.

In the first years strong growth hid it. It became a real problem later in the decade, when the dollar rose against most other currencies and Brazil devalued in 1999, and the peso had to follow the one and could not follow the other.

## Growth Came Back, and So Did Unemployment

For most Argentines the first years of the plan felt like a recovery after a lost decade. Credit came back, and the government sold the companies it owned, from the telephone company and the airline to the oil company YPF, whose sale Congress allowed in 1992.[^ieo] At the end of 1992 Argentina also reached a deal with its bank lenders under the Brady Plan, the US scheme that swapped the bad loans of the 1980s for new bonds, which opened the door to foreign money again.[^ieo] Output grew quickly, though fewer people found work in it:

{% capture code_boom %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["Argentina"], inflation_adjusted=True)["Argentina"]
gdp.index = gdp.index.astype(str)
gdp = (gdp / gdp.loc["1990"] * 100).loc["1985":"1998"]

unemployment = economics.get_unemployment_rate(countries=["Argentina"], period="yearly")["Argentina"].loc["1985":"1998"]
```
{% endcapture %}
{% include ft-chart.html id="cvp-boom" src="/assets/data/article-charts.json" label="Real GDP of Argentina, 1990 = 100, and the unemployment rate, 1985 to 1998" code=code_boom mcp="What were the real GDP and the unemployment rate of Argentina in each year from 1985 to 1998, according to the Global Macro Database?" %}

**From 1991 to 1994 output grew by about a quarter, and unemployment doubled.**

Part of that growth was making up lost ground: in 1991 output was still a little below its level of 1987. The rise in unemployment looks odd next to it, but it fits what the plan did. The privatised companies cut the staff that the state had kept on, and factories that now faced cheap imports at a fixed exchange rate let workers go. My reading is that the plan bought stable prices with a labour market that adjusted through jobs, and the data shows the timing, not the cause.

The test came in early 1995. After [Mexico's devaluation of December 1994](/articles/tequila-crisis-1994), money left Argentina. Because every peso was backed by a dollar, money in the economy shrank with it, output fell, and in 1995 almost one in five people who wanted to work had no job. The peg held through it, at the price of a recession.

## Then and Now: Lithuania's Currency Board Took Longer

Three years after Argentina, Lithuania tied its new currency, the litas, to the dollar in the same way. In 1994 a law on the credibility of the litas fixed it at four to the dollar and required the central bank to back it with reserves, an arrangement known as a currency board. In 2002 it was moved over from the dollar to the euro.[^ecb] Both countries started from very high inflation, and they came down at different speeds:

{% capture code_lithuania %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2005-12-31")

inflation = economics.get_inflation_rate(countries=["Argentina", "Lithuania"], period="yearly")
inflation.index = inflation.index.astype(str)

# by years from the year each currency board started: 1991 for Argentina, 1994 for Lithuania
both = pd.DataFrame(
    {
        "Argentina, from 1991": inflation["Argentina"].loc["1990":"1997"].to_numpy(),
        "Lithuania, from 1994": inflation["Lithuania"].loc["1993":"2000"].to_numpy(),
    },
    index=range(-1, 7),
)
```
{% endcapture %}
{% include ft-chart.html id="cvp-lithuania" src="/assets/data/article-charts.json" label="Yearly inflation in Argentina from 1990 to 1997 and in Lithuania from 1993 to 2000, by years from the start of each currency board" code=code_lithuania mcp="What was the yearly consumer price inflation rate of Argentina from 1990 to 1997 and of Lithuania from 1993 to 2000, according to the Global Macro Database?" %}

**Argentina's inflation fell below 10% three years after its board started, and Lithuania's took four.**

In the year before its board, prices in Lithuania rose about fivefold, far less than Argentina's 1990, and yet they took longer to settle. My reading is that Lithuania was still leaving Soviet prices behind. Rents, heating and transport had been kept very cheap for decades, and as they were freed they kept rising long after the exchange rate stood still. In Argentina those prices had been market prices all along. Both boards brought inflation into single digits and kept it there for the rest of the decade. Lithuania kept its board until it joined the euro in 2015, and Argentina's broke under its debts.

For a professional who looks at a country that has just fixed its exchange rate to stop inflation, the monthly rate says the least, because it falls first. The twelve-month rate shows when the leftover inflation is gone, and prices at home measured in the anchor currency, against those of the country behind the anchor, show how much competitiveness the peg has used up on the way.

[^law]: [Ley 23.928 de Convertibilidad del Austral, 27 March 1991, articles 1, 4, 7 and 10](http://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/328/norma.htm){:target="_blank"}
[^ieo]: [IMF Independent Evaluation Office, The IMF and Argentina, 1991-2001, Appendix 9: Timeline of Selected Events, 1991-2002 (2004)](https://www.imf.org/External/NP/ieo/2004/arg/eng/pdf/app9.pdf){:target="_blank"}
[^ecb]: [European Central Bank, Convergence Report May 2006, Lithuania](https://www.ecb.europa.eu/pub/pdf/conrep/cr2006en.pdf){:target="_blank"}

### Data and method

**Source:** the monthly consumer price index of Argentina and the United States and the monthly price of a US dollar in pesos come from the Bank for International Settlements, 1990 to 2025. Yearly inflation of Argentina and Lithuania, real GDP and the unemployment rate of Argentina come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1985 to 2000.

**How the series is built:** the price of a dollar is the monthly average of the official rate, in the pesos of 1992 for the whole period, so an austral counts as a ten-thousandth of a peso. The monthly consumer price index is that of Greater Buenos Aires until 2016. Yearly inflation is the change in the average price level of a year on the year before. Real GDP is output at constant prices.

**What I did to it:** the monthly rise in prices is the change in the index on the month before, and the twelve-month rate the change on the same month a year earlier. For prices in dollars I divided the Argentine index by the price of a dollar and set April 1991 to 100 for both countries. Real GDP is set to 100 in 1990. For the comparison with Lithuania the years are counted from 1991 for Argentina and 1994 for Lithuania.

**Limits:** the official exchange rate of 1990 was not always the rate on the street. The unemployment rate of these years comes from a survey of the largest cities, not the whole country. The rules of the law, the dates of the reforms and the start of the Lithuanian board come from the sources listed at the foot of the page and are not in the data, and the explanations for the slow fall in prices and the rise in unemployment are my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the IMF Independent Evaluation Office, "[Report on the Evaluation of the Role of the IMF in Argentina, 1991-2001](https://www.imf.org/External/NP/ieo/2004/arg/eng/index.htm){:target="_blank"}" (2004), on the decade of convertibility from the IMF's side, with a timeline of the reforms. Francisco Buera and Juan Pablo Nicolini, "[The Monetary and Fiscal History of Argentina, 1960-2017](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-argentina-1960-2017){:target="_blank"}" (Federal Reserve Bank of Minneapolis, Staff Report 580, 2019), which follows the budget and the money behind each of the country's inflations.

{% include ft-charts-script.html %}
