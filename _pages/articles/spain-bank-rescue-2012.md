---
title: "Spain's 2012 Bank Rescue: How the Savings Banks Failed"
seo_title: "Spain Bank Bailout 2012: How the Cajas Failed"
date: 2038-06-15 15:00:00 +0200
last_modified_at: 2038-06-15
permalink: /articles/spain-bank-rescue-2012
excerpt: "In June 2012 Spain asked the other euro countries for up to €100 billion for its banks and in the end borrowed €41 billion, most of it for the savings banks that had lent into a housing boom. House prices had fallen more than a third, and a quarter of the workforce had no job."
description: "Spain's 2012 bank bailout explained: how the cajas lent into the housing boom, why Bankia failed, what the €41 billion European loan did and what it cost."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For years Spain's savings banks were run by regional politicians and lent to builders as if house prices could only rise. When prices turned, the losses were too large for Spain to carry alone."
cover:
  image: /assets/images/articles/spain-bank-rescue-2012/cover.jpg
  alt: "Rows of new, empty apartment blocks behind an unfinished field and a long artificial canal lined with palm trees, under dark storm clouds, with a couple walking on the promenade."
  credit: "Residencial Francisco Hernando, Seseña, March 2009, Grupo Francisco Hernando, CC BY-SA 2.0 (Wikimedia Commons, cropped and resized)"
  link: "https://commons.wikimedia.org/wiki/File:Residencial_Francisco_Hernando_III.jpg"
  position: "50% 55%"
  creator: "Grupo Francisco Hernando"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

On Saturday 9 June 2012 Spain's economy minister, Luis de Guindos, told a press conference in Madrid that Spain would ask the other euro countries for money for its banks. They had just offered up to €100 billion on a conference call that afternoon. Two weeks earlier Bankia, the country's fourth-largest bank and the heir of Madrid's old savings bank, had asked the state for about €19 billion, the largest bank rescue in Spanish history. The state could not pay that and more without help.

How did savings banks with a century of local history bring down a country's finances? They had lent far more than Spain's economy earned, much of it to builders and buyers of new homes, and when house prices fell the loans went bad faster than the banks could cover them. In the end Spain borrowed about €41 billion from the European Stability Mechanism (ESM), the euro countries' rescue fund, and almost all the old savings banks disappeared. I follow it in the OECD's house prices and bond yields, the Bank for International Settlements' credit data and Eurostat's unemployment rates, from 1995 to 2025.

## Prices Tripled Before They Turned

Spain joined the euro in 1999, and its interest rates fell to close to German levels. Mortgages became cheap, the population grew with immigrants from Latin America, Eastern Europe and North Africa, and northern Europeans bought holiday homes on the coast. At the height of the boom Spain built more new homes in a year than France, Germany and Italy together. Prices rose every year:

{% capture code_houses %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2025-12-31", rounding=4)

nominal = economics.get_house_prices(countries="Spain", quarterly=True)
real = economics.get_house_prices(countries="Spain", quarterly=True, inflation_adjusted=True)

# both with the average of 1995 = 100
nominal = nominal / nominal.loc["1995Q1":"1995Q4"].mean() * 100
real = real / real.loc["1995Q1":"1995Q4"].mean() * 100
peak = real["Spain"].loc[:"2012Q4"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="sbr-houses" src="/assets/data/article-charts.json" label="House prices in Spain in euros and after inflation, average of 1995 = 100, quarterly, 1995 to 2014 and 1995 to 2025" code=code_houses mcp="According to the OECD, how did the house price index of Spain develop in each quarter from 1995 to 2025, in euros and after inflation, and in which quarter did it peak?" %}

**Between 1995 and the summer of 2007 Spanish house prices more than tripled in euros, and more than doubled after inflation.**

Then they fell for six years. In euros the index lost about a third, and after inflation about two fifths, much like the fall in the Nordic countries twenty years earlier ([the Nordic banking crisis](/articles/nordic-banking-crisis-1990s)). Many of the new homes found no buyer at all. Whole estates, such as the one built by Francisco Hernando in Seseña, south of Madrid, stood half empty for years.

Prices in euros were back above the 2007 peak by the start of 2024. In the last quarter of 2025 they were about a quarter above it, but after inflation they were still about a tenth below.

## The Cajas Lent Into the Boom

About half of that lending came from the cajas, the savings banks. Most were founded in the nineteenth century as charities to help ordinary people save, and they had no shareholders. Their boards were filled by regional governments, town councils, unions and depositors, which in practice gave local politicians a say over where the money went. Next to that, they had to give part of their profits to social causes in their region, such as museums and old people's homes. Through the boom they competed with the large banks by lending to developers and by opening branches far from home. Credit grew much faster than the economy:

{% capture code_credit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2016-12-31", rounding=4)

credit = economics.get_credit_to_gdp_ratio(countries=["Spain", "Euro Area"])
highest = credit["Spain"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="sbr-credit" src="/assets/data/article-charts.json" label="Total credit to the private non-financial sector of Spain and the euro area as a share of GDP, quarterly, 1995 to 2016" code=code_credit mcp="According to the BIS, what was the total credit to the private non-financial sector as a share of GDP of Spain and the euro area in each quarter from 1995 to 2016, and when was Spain's highest?" %}

**Spanish households and companies owed less than their country's yearly income in 1995, and more than twice it by 2010.**

The debt kept rising for three years after house prices turned, because half-finished projects still needed money and banks preferred to roll loans over rather than admit a loss. That is my reading of the later years, as the data shows the timing and not the motive. Much of the money had come from abroad. Spanish banks sold covered bonds, backed by their mortgages, to investors in the rest of Europe, and in the crisis those investors wanted their money back.

When the financial crisis of 2008 hit, the government first tried to solve it by mergers. Weak cajas were told to join stronger ones, and in December 2010 seven of them, led by Caja Madrid and Bancaja of Valencia, became Bankia. It listed on the stock exchange in July 2011, and many of its buyers were its own small customers. Rodrigo Rato, a former economy minister and former head of the International Monetary Fund (IMF), was its chairman.

## Bankia Broke in May 2012

In early May 2012 Rato resigned, and within days the state took control of Bankia. On 25 May the bank restated its results for 2011 from a profit to a large loss and asked for about €19 billion. Investors now wondered how much more the other banks would need and whether Spain, whose own debt was rising fast in the recession, could pay for it. The yield is the return investors ask for holding a government bond, and it rises with the risk of not being paid back in full:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2025-12-31", rounding=6)

yields = economics.get_long_term_interest_rate(countries=["Spain", "Italy", "Germany"], period="monthly")
peak_month = yields["Spain"].loc[:"2014-12"].idxmax()
gap = yields["Spain"] - yields["Germany"]
```
{% endcapture %}
{% include ft-chart.html id="sbr-yields" src="/assets/data/article-charts.json" label="Ten-year government bond yields of Spain, Italy and Germany, monthly, 2010 to 2014, and of Spain and Germany, 2010 to 2025" code=code_yields mcp="According to the OECD, what was the monthly ten-year government bond yield of Spain, Italy and Germany from January 2010 to December 2025, and in which month was the Spanish yield the highest?" %}

**In July 2012 investors asked almost 7% a year to lend to Spain for ten years, more than five percentage points above Germany.**

The European loan of June did not calm them at first. It was lent to the Spanish state, which passed it on to the banks, so it added to Spain's debt, and the euro countries' promise at the end of June that the ESM could one day lend to banks directly was never used for Spain. What turned the market was Mario Draghi's promise in late July that the European Central Bank would do "whatever it takes" to keep the euro together ([the speech](/articles/whatever-it-takes-draghi)). In December 2025 Spain's ten-year yield was about 3.3%, half a percentage point above Germany's and lower than Italy's.

## A Quarter of the Workforce Had No Job

The loans came with conditions, written down in July 2012. An outside consultant, Oliver Wyman, tested every bank, and in September it put the capital they would need in a deep recession at up to €59 billion, most of it at the banks the state already controlled.[^ow] The banks that needed money had to move their property loans and repossessed homes into a new company, Sareb, which the ESM itself calls a 'bad bank', at a steep discount.[^esm] Holders of the preference shares and subordinated debt of the rescued banks had to take losses first. Many of them were pensioners and small savers who had been sold these products at the branch as if they were deposits, and their protests outside bank offices went on for years.

The banks were cleaned up faster than the economy. In December 2012 and February 2013 the ESM paid out about €41 billion, well under the €100 billion on offer, and Spain left the programme at the end of 2013 without asking for more.[^ec] Jobs took much longer:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31", rounding=4)

unemployment = economics.get_unemployment_rate(countries=["Spain", "Euro Area"], period="monthly")
highest_month = unemployment["Spain"].loc[:"2016-12"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="sbr-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of Spain and the euro area, monthly, 2005 to 2016 and 2005 to 2025" code=code_jobs mcp="What was the monthly unemployment rate of Spain and the euro area from January 2005 to December 2025, and in which month was the Spanish rate the highest?" %}

**In February 2013 more than a quarter of Spain's labour force had no job, twice the rate of the euro area.**

The building industry had employed more than one Spaniard in ten at the top of the boom, and most of those jobs went with it. Young people were hit hardest, and many left for Germany, Britain and Latin America. Unemployment fell every year after 2013, but slowly. In December 2025 it was about 10%, the lowest since 2008 and still well above the 6% of the euro area. Of the 45 or so cajas before the crisis, nearly all had merged, been taken over or turned into ordinary banks, and Bankia itself was merged into CaixaBank in 2021.

## Then and Now: Germany's Prices Fell as Fast in 2022 and Then Stopped

In the summer of 2022 German house prices started to fall, after the European Central Bank raised its rates from below zero to 4% in a little over a year to bring inflation down. In 2023 prices were on average about 8% lower than in 2022, the largest yearly fall since the statistics office's series began in 2000.[^destatis] Measured from each country's peak in euros, the two falls began almost exactly alike:

{% capture code_germany %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31", rounding=4)

house_prices = economics.get_house_prices(countries=["Spain", "Germany"], quarterly=True)

# by quarters from each country's peak, peak = 100
spain = house_prices["Spain"].loc["2007Q3":"2014Q3"].reset_index(drop=True)
germany = house_prices["Germany"].loc["2022Q2":"2025Q4"].reset_index(drop=True)
spain = spain / spain.iloc[0] * 100
germany = germany / germany.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="sbr-germany" src="/assets/data/article-charts.json" label="House prices in euros in Spain from the third quarter of 2007 and in Germany from the second quarter of 2022, by quarters from the peak, peak = 100" code=code_germany mcp="According to the OECD, how did the nominal house price index of Spain develop in each quarter from 2007Q3 to 2014Q3, and that of Germany from 2022Q2 to 2025Q4, with the peak quarter set to 100?" %}

**Two years after their peaks, house prices in both countries were about a tenth lower. Then Germany's stopped falling, while Spain's kept falling for four more years, to about two thirds of the peak.**

I think the difference is in who had borrowed, and for what. German prices fell because mortgage rates rose, while people kept their jobs: German unemployment stayed below 4% through the whole fall. Spain's fall took away the building industry, then the jobs, and then the ability of families to pay their mortgages, which turned a price fall into bank losses. Next to that, Germany had not had a building boom financed by its banks, so there was no stock of empty new homes pressing on prices. The data shows the two paths and leaves the cause open, and Germany's series is much shorter. For the next housing bust, the series I would watch are credit against GDP, the share of jobs in construction and unemployment in the first year after prices turn.

[^ow]: [La Moncloa, Oliver Wyman estimates the Spanish banking system's capital needs at close to €60 billion, 28 September 2012](https://lamoncloa.gob.es/lang/en/gobierno/news/paginas/2012/20120928_spanishbanking.aspx){:target="_blank"}
[^esm]: [European Stability Mechanism, Spain's banks and the ESM's first programme](https://www.esm.europa.eu/publications/safeguarding-euro/spain-banks-esm-first-programme){:target="_blank"}
[^ec]: [European Commission, evaluation of the financial assistance programme for Spain](https://ec.europa.eu/dgs/economy_finance/evaluation/pdf/spain_final_report_en.pdf){:target="_blank"}
[^destatis]: [Destatis, residential property prices in 2023, press release of 22 March 2024](https://www.destatis.de/EN/Press/2024/03/PE24_114_61262.html){:target="_blank"}

### Data and method

**Source:** house prices are the OECD's quarterly analytical house price indicators for Spain and Germany, 1995 to 2025, and the 10-year government bond yields of Spain, Italy and Germany are the OECD's monthly long-term interest rates, 2010 to 2025. Credit is the Bank for International Settlements' total credit to the private non-financial sector as a share of GDP, quarterly, 1995 to 2016, and unemployment is Eurostat's harmonised monthly rate, 2005 to 2025. The amounts and dates of the programme come from the ESM, the European Commission and the sources listed above.

**How the series is built:** the house price index after inflation is the nominal index divided by consumer prices. Credit covers all loans and debt securities owed by households and non-financial companies, from any lender, at home or abroad. The yields are monthly averages of daily market yields, so single days went higher than the chart shows.

**What I did to it:** both house price series are set to 100 at their 1995 average. For the comparison with Germany I set each country's nominal index to 100 in the quarter of its peak (Spain 2007Q3, Germany 2022Q2) and counted quarters from there; Germany's runs 14 quarters, to the end of 2025. The gap with Germany is the Spanish yield minus the German one, in percentage points.

**Limits:** the data shows when prices, credit, yields and jobs moved, not why, and the explanations in the text are my reading of the events. National house price indices hide the regions: the coast and the new estates around Madrid fell far more than the centres of the large cities. How much of the losses came from the cajas rather than the commercial banks can't be read from these series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the OECD, BIS and Eurostat series directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jesús Fernández-Villaverde, Luis Garicano and Tano Santos, "[Political Credit Cycles: The Case of the Eurozone](https://doi.org/10.1257/jep.27.3.145){:target="_blank"}" (Journal of Economic Perspectives, 2013), on how cheap credit in the euro's first decade let countries like Spain put off reform. Tano Santos, "[Antes del Diluvio: The Spanish Banking System in the First Decade of the Euro](https://doi.org/10.7208/chicago/9780226443683.003.0006){:target="_blank"}" (in After the Flood, University of Chicago Press, 2017), on how the cajas were run and why they failed.

{% include ft-charts-script.html %}
