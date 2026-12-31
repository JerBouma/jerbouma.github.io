---
title: "Spain's Moncloa Pacts: Pay Set by the Inflation to Come"
seo_title: "Moncloa Pacts of 1977: How Spain Fought Its Inflation"
date: 2037-02-10 15:00:00 +0100
last_modified_at: 2037-02-10
permalink: /articles/moncloa-pacts-1977
excerpt: "In October 1977 every party in Spain's new parliament agreed to limit pay rises to the inflation expected for the next year. Prices had been rising by about 28% a year, and by the end of 1978 the rate was about 16%."
description: "The Moncloa Pacts of 1977 in data: how Spain's parties tied pay to expected inflation after Franco, inflation fell from 28% to about 16% and unemployment rose."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Two years after Franco died, Spain had its first elected parliament in four decades and some of the fastest inflation in Western Europe. Its parties sat down in the prime minister's residence to decide who would carry the cost of bringing it down."
cover:
  image: /assets/images/articles/moncloa-pacts-1977/cover.jpg
  alt: "Black-and-white photograph of Adolfo Suárez in a dark suit signing a magazine for supporters during the election campaign of June 1977, surrounded by men in suits and a woman with sunglasses in her hair."
  credit: "Adolfo Suárez signing autographs during the Spanish elections, 13 June 1977, Anefo, CC0 (Nationaal Archief via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Spaanse_verkiezingen_president_Adolfo_Suarez_deelt_handtekeningen_uit,_achter_h,_Bestanddeelnr_929-2261.jpg"
  position: "50% 35%"
  creator: "Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 25 October 1977 the leaders of every party in Spain's new parliament signed a set of agreements in the Moncloa palace in Madrid, the residence of the prime minister, Adolfo Suárez. Four months earlier Spain had held its first free general election since 1936. The communists of Santiago Carrillo, the socialists of Felipe González, Suárez's centre party and the Catalan and Basque nationalists put their names under one economic programme, and all but the conservatives of Manuel Fraga also signed a political one that ended censorship and recognised the freedom of assembly.[^gec]

Why would parties that had been on opposite sides of a dictatorship agree to hold down pay? Prices in Spain were rising by more than a quarter a year, far faster than in the large economies around it, and the pay deals of the time simply followed the inflation of the year before, which kept the rise going. The pacts broke that link: pay for 1978 would follow the inflation the government expected for that year. Inflation fell from about 28% in the summer of 1977 to about 16% at the end of 1978, but it then stuck at that level for years while unemployment rose to a fifth of the workforce. I follow the episode in the yearly inflation and unemployment of the Global Macro Database, the monthly consumer prices of the Bank for International Settlements and its daily exchange rates, from 1970 to 1990, and set it next to the wage agreement Spain made in 2023.

## Inflation Reached 25% Two Years After Franco

Francisco Franco died in November 1975 after almost four decades in power. His last governments had met the oil shock of 1973, when the Arab producers cut their sales to the West and the price of oil quadrupled within months, by keeping much of the rise away from consumers instead of passing it on. How the shock hit the rest of the world is told in [the article on the 1973 oil crisis](/articles/oil-crisis-1973). In the uncertain years after his death the caretaker governments had little room to tighten, while workers who had been kept out of free trade unions for decades pressed for higher pay. Spain ended up with inflation that other European countries had already left behind:

{% capture code_europe %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1985-12-31")

inflation = economics.get_inflation_rate(countries=["Spain", "Italy", "France", "Germany"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1970":"1985"]
```
{% endcapture %}
{% include ft-chart.html id="mcl-europe" src="/assets/data/article-charts.json" label="Consumer price inflation in Spain, Italy, France and Germany, yearly from 1970 to 1985" code=code_europe mcp="According to the Global Macro Database, what was yearly consumer price inflation in Spain, Italy, France and Germany from 1970 to 1985?" %}

**In 1977 consumer prices in Spain rose by about 25%, more than twice as fast as in France and more than six times as fast as in West Germany.**

Among the large economies of Western Europe only Italy came close. In both countries pay deals were tied to past inflation, so a jump in prices in one year was written into the wages of the next, and from there into prices again. For Spain there was also an outside cost. The country bought most of its oil abroad, and with prices at home rising so much faster than those of its trading partners, its exports became dearer every year while the peseta was held at a rate that markets no longer believed.

## The Peseta Lost a Fifth of Its Value in a Day

Suárez's centre party won the election of 15 June 1977 without a majority of its own. He made the economist Enrique Fuentes Quintana his deputy prime minister for the economy, and the new team started with the exchange rate. On 12 July the government let the peseta fall:

{% capture code_peseta %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1976-04-01", end_date="1979-12-31")

dollar = economics.get_exchange_rates(countries=["Spain"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# the BIS gives the peseta in euros per dollar at the fixed rate of 1999;
# 166.386 pesetas per euro turn it back into pesetas per dollar
pesetas = (dollar["Spain"] * 166.386).dropna()
```
{% endcapture %}
{% include ft-chart.html id="mcl-peseta" src="/assets/data/article-charts.json" label="Pesetas per US dollar, daily from April 1976 to December 1979" code=code_peseta mcp="Using the daily BIS exchange rates against the US dollar for Spain, converted back at 166.386 pesetas per euro, how many pesetas did a dollar cost on 8 July 1977, on 12 July 1977 and on 29 December 1978?" %}

**A dollar cost about 70 pesetas before the devaluation and about 87 after it, so the peseta lost about a fifth of its value overnight.**

A devaluation makes a country's exports cheaper and its imports dearer, and for a country that imports its oil that means a new round of price rises at home. If wages then follow those prices up, the advantage is gone within a year. Fuentes Quintana therefore wanted an agreement on pay and money that the new parties, and the unions close to them, would support, so that the devaluation would not simply be eaten up by higher wages.

## The Pacts Tied Pay to the Inflation Still to Come

The talks took most of October. Their main rule was short: the total pay bill of a firm could rise by 20% in 1978, or by 22% with seniority and promotions counted, with more room for the lowest wages. Pay would only be reviewed if prices rose by more than 11.5% in the first half of 1978.[^palomeque] Next to the pay rule, the parties agreed on the right to form unions and on rules that let firms dismiss up to 5% of their staff.[^gec]

Until then, pay deals in Spain had been set on the inflation of the past year. The pacts set them on the inflation expected for the year ahead, which was well below the rate of close to 30% that prices were rising at when they were signed.[^perez] The unions had not been at the table. Comisiones Obreras, the largest union and close to the communists, backed the pacts afterwards,[^araya] while the socialist UGT kept its distance.[^gec] Prices showed the change within months:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1980-12-31")

inflation = economics.get_inflation_rate(countries=["Spain"], period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1976-01":"1980-12"]
```
{% endcapture %}
{% include ft-chart.html id="mcl-monthly" src="/assets/data/article-charts.json" label="Change in consumer prices in Spain over twelve months, monthly from January 1976 to December 1980" code=code_monthly mcp="According to the Bank for International Settlements, what was the twelve-month change in consumer prices in Spain in each month from January 1976 to December 1980?" %}

**Inflation peaked at about 28% in August 1977 and was close to 16% by the end of 1978.**

A note of caution is due here. Part of the peak came from the devaluation itself, which pushed up import prices in the summer of 1977, and that jump dropped out of the twelve-month comparison a year later. By the end of 1978 the peseta had also gained back all it had lost against the dollar. So the data shows the timing, not how much of the fall the pacts were responsible for. What the sources do show is that the pay limits held. They were binding for the state and public companies and only advice for private firms, but a firm that went over them lost its tax breaks and its access to official credit, and the review clause was never triggered.[^palomeque]

## Unemployment Paid for the Rest

The pacts were meant for one year, and the next step down proved far harder. The second oil shock of 1979, when [the revolution in Iran tripled the price of oil](/articles/oil-crisis-1979), arrived just as the agreement ran out. Inflation is the yearly change in the average level of consumer prices, and the unemployment rate the share of the workforce without a job and looking for one:

{% capture code_jobs %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Spain"], period="yearly")
unemployment = economics.get_unemployment_rate(countries=["Spain"], gmdb_source=True)
inflation.index = inflation.index.astype(str)
unemployment.index = unemployment.index.astype(str)

spain = pd.DataFrame({"Inflation": inflation["Spain"], "Unemployment": unemployment["Spain"]})
to_1990 = spain.loc["1970":"1990"]
to_2025 = spain.loc["1970":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mcl-jobs" src="/assets/data/article-charts.json" label="Consumer price inflation and the unemployment rate in Spain, yearly, 1970 to 1990 and 1970 to 2025" code=code_jobs mcp="According to the Global Macro Database, what were consumer price inflation and the unemployment rate in Spain in each year from 1970 to 2025?" %}

**Inflation stayed around 15% until 1982 and only fell below 10% in 1985, by which time more than a fifth of the workforce was out of work.**

The anti-inflation policy of the pacts was not taken up again in earnest until 1983, by the first socialist government of Felipe González.[^perez] In the years in between, firms shed workers on a large scale. Much of Spanish industry, from shipyards to steel, had grown up behind high tariffs, and dearer oil and an opening economy hit it at the same time. My reading is that the pacts gave the new democracy calm in its first year and a first step down in inflation. Bringing prices in line with the rest of Europe took the rest of the 1980s, and much of that cost was carried by the people who lost their jobs.

Unemployment peaked in 1985 and was still about 16% in 1990. In 2025 Spanish consumer prices rose 2.7% on average, and 10.5% of the workforce was out of work, about half the level of 1985.

## Then and Now: Spain Signed a Wage Agreement Again in 2023

Since 2010 employers and unions in Spain have agreed national pay guidelines between themselves, without the government. The fifth of them came after the jump in energy prices that followed Russia's invasion of Ukraine in February 2022. In May 2023 the employers' federations CEOE and CEPYME and the two big unions, Comisiones Obreras and UGT, signed an agreement for collective bargaining that advised pay rises of 4% for 2023 and 3% for 2024 and 2025, with up to one point more in a year when December inflation came out higher.[^aenc] By then the worst of the price rise was over:

{% capture code_recent %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2020-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Spain"], period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["2021-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="mcl-2023" src="/assets/data/article-charts.json" label="Change in consumer prices in Spain over twelve months, monthly from January 2021 to December 2025" code=code_recent mcp="According to Eurostat's HICP, what was the twelve-month change in consumer prices in Spain in each month from January 2021 to December 2025?" %}

**Inflation peaked at almost 11% in July 2022 and was below 3% when the agreement was signed in May 2023.**

The timing of the two agreements was very different. In 1977 the pay limit came while prices were still rising at close to 30% a year. In 2023 inflation had already fallen, largely because energy became cheaper again, and the agreement was meant to keep the catch-up in pay from starting a second round of price rises. It was also advice for the negotiators of each sector, which no law made binding. Prices kept rising at around 3% a year after it, and in December 2025 Spanish consumer prices were 3.0% higher than a year earlier.

For a professional, the Moncloa Pacts show that when inflation is high, the way pay is set matters next to the level of interest rates. As long as pay follows the inflation of the year before, a jump in prices is passed on into the next year. Next to inflation itself, I would therefore watch the pay rises agreed in collective agreements and how much of them is linked to past inflation, and unemployment to see what bringing the rate down costs.

[^gec]: [Gran Enciclopèdia Catalana, "pactes de la Moncloa"](https://www.enciclopedia.cat/gran-enciclopedia-catalana/pactes-de-la-moncloa){:target="_blank"}
[^palomeque]: [M. Carlos Palomeque López, "La negociación colectiva en España, 1978-1979", Revista de Política Social 135, 1982](https://dialnet.unirioja.es/descarga/articulo/2495334.pdf){:target="_blank"}
[^perez]: [José Ignacio Pérez Infante, "Negociación colectiva y salarios: aspectos metodológicos, evolución y situación actual", Arxius de Ciències Socials 18, 2008](https://www.uv.es/sociolog/arxius/ARXIUS%2018/06.%20PEREZ.pdf){:target="_blank"}
[^araya]: [Rodrigo Araya Gómez, "«Asegurar el pan y la libertad». La postura de Comisiones Obreras ante el pacto de la Moncloa", Historia del Presente 14, 2009](https://revistas.uned.es/index.php/HDP/article/download/41073/29541/118155){:target="_blank"}
[^aenc]: [Boletín Oficial del Estado, V Acuerdo para el Empleo y la Negociación Colectiva, 31 May 2023](https://boe.es/boe/dias/2023/05/31/pdfs/BOE-A-2023-12870.pdf){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly consumer price inflation in Spain, Italy, France and Germany and the unemployment rate in Spain, 1970 to 2025; the Bank for International Settlements for the monthly consumer prices of Spain, 1976 to 1980, and the daily exchange rate of the peseta against the US dollar, April 1976 to 1979; Eurostat's harmonised index of consumer prices for Spain, 2021 to 2025. The events come from the sources listed above.

**How the series is built:** the yearly inflation rate is the change in the average level of consumer prices from one year to the next, and the monthly rate the change over the past twelve months. The Bank for International Settlements gives the peseta in euros per dollar at the fixed rate of 1999. The unemployment rates of the database before and from 1977 do not join smoothly, which points to a change of source, so the years up to 1976 are drawn as a separate, dashed line.

**What I did to it:** I multiplied the exchange rate back by 166.386 pesetas per euro to get pesetas per dollar. Nothing else is changed: the inflation and unemployment rates are shown as the sources publish them.

**Limits:** the yearly figures hide the timing within each year, so the effect of the devaluation of July 1977 and of the pacts of October is spread over two years in the yearly chart. The monthly inflation rate measures prices against the same month a year earlier, so a one-off jump in prices keeps the rate high for twelve months and then drops out of it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** José Ignacio Pérez Infante, "[Negociación colectiva y salarios](https://www.uv.es/sociolog/arxius/ARXIUS%2018/06.%20PEREZ.pdf){:target="_blank"}" (Arxius de Ciències Socials, 2008), on how Spanish pay setting moved from past to expected inflation after the pacts and what it did to wages over three decades. M. Carlos Palomeque López, "[La negociación colectiva en España, 1978-1979](https://dialnet.unirioja.es/descarga/articulo/2495334.pdf){:target="_blank"}" (Revista de Política Social, 1982), on the pay rules of the pacts and how collective bargaining worked under them.

{% include ft-charts-script.html %}
