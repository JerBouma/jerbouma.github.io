---
title: "Zimbabwe's Hyperinflation: How Its Dollar Became Worthless"
seo_title: "Zimbabwe's Hyperinflation of 2008 and the Switch to the US Dollar"
date: 2039-04-19 15:00:00 +0200
last_modified_at: 2039-04-19
permalink: /articles/zimbabwe-hyperinflation-2008
excerpt: "Prices in Zimbabwe rose about 1.4 trillion times between 2000 and 2008. It ended in 2009, when the government let people pay in US dollars and rand."
description: "Zimbabwe's hyperinflation explained in data: output per person halved after 1998, prices rose 1.4 trillion times by 2008 and the US dollar stopped it in 2009."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1990s Zimbabwe had one of the stronger economies of southern Africa. Ten years later its money was worth so little that nobody wanted to hold it for more than a day."
cover:
  image: /assets/images/articles/zimbabwe-hyperinflation-2008/cover.jpg
  alt: "A pedestrian street in central Harare in 2003, with people walking and sitting on the paving under a metal arch, office blocks and trees behind them and a soldier in uniform walking in the foreground."
  credit: "First Street, Harare, 2003, photo by Gary Bembridge, CC BY 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:First_Street,_Harare,_Zimbabwe.jpg"
  position: "50% 75%"
  creator: "Gary Bembridge"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the middle of January 2009 the Reserve Bank of Zimbabwe put a note of one hundred trillion Zimbabwe dollars into circulation. On the black market it was worth about 33 US dollars on its first day, and less each day after that.[^note] By then most shops in Harare only wanted US dollars or South African rand, and many had little left on their shelves to sell.

How does a country's money lose almost all of its value in less than ten years, and what made it stop? In Zimbabwe it stopped when the government allowed people to pay in other currencies, early in 2009, after which prices hardly rose at all. Long before that the economy that stood behind the Zimbabwe dollar had shrunk, and the government had turned to its central bank to pay the bills. I follow the episode with Zimbabwe's yearly inflation, exchange rate, output per person and government revenue in the Global Macro Database, from 1990 onwards.

## The Farms Were Taken and Output Halved

The trouble started in the late 1990s. On 14 November 1997, a day that came to be called Black Friday, the Zimbabwe dollar lost about 72% of its value against the US dollar, after President Robert Mugabe's government had promised large payments to veterans of the independence war that the budget did not have. In 1998 Zimbabwe sent troops to the war in the Democratic Republic of Congo, which cost money too.

In February 2000 voters rejected a new constitution in a referendum, the first defeat for Mugabe at the ballot box. Soon after, war veterans and supporters of the ruling party began to occupy the large commercial farms, most of them owned by white farmers, and the government turned that into a programme it called fast-track land reform.[^hrw] Those farms grew most of the tobacco, the country's main export, and much of its food. The new owners often lacked seed, fuel and credit, and a farm to which nobody held a secure title could no longer be pledged to a bank. Output fell year after year:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Zimbabwe"])["Zimbabwe"].astype(float)
per_person.index = per_person.index.astype(str)

# output per person, with 1998 at 100
level = per_person / per_person.loc["1998"] * 100
until_2009 = level.loc["1990":"2009"]
until_2025 = level.loc["1990":"2025"]

fall_by_2008 = 1 - level.loc["2008"] / 100
below_1998_in_2025 = 1 - level.loc["2025"] / 100
```
{% endcapture %}
{% include ft-chart.html id="zhi-income" src="/assets/data/article-charts.json" label="Real GDP per person in Zimbabwe with 1998 at 100, 1990 to 2009 and 1990 to 2025" code=code_income mcp="What was the real GDP per capita of Zimbabwe in each year from 1990 to 2025 according to the Global Macro Database, and how far below its level of 1998 was it in 2008 and in 2025?" %}

**By 2008 output per person in Zimbabwe was less than half of what it had been in 1998.**

Falls of that size are usually seen in countries at war. It matters for what came after, because a currency is only worth what people can buy with it. With every year fewer goods were produced in Zimbabwe, while the amount of money chasing them grew ever faster.

## The Central Bank Paid the Government's Bills

In late 2003 Gideon Gono became governor of the Reserve Bank of Zimbabwe. Under him the central bank took over much of what a government normally pays for through its budget. It paid for seed, fertiliser and equipment for the new farmers and lent cheaply to state companies, with money it created itself. Because that spending ran through the central bank, the official budget deficit stayed small on paper.

The printing also shrank what the government collected. A tax that is set in one month and paid a few months later is worth far less by the time it arrives when prices rise every week, an effect named after the economists Julio Olivera and Vito Tanzi. Revenue fell away:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2012-12-31")

revenue = economics.get_government_revenue_to_gdp_ratio(countries=["Zimbabwe"])["Zimbabwe"].astype(float)
revenue.index = revenue.index.astype(str)
revenue = revenue.loc["1995":"2012"]

in_2004 = revenue.loc["2004"]
in_2008 = revenue.loc["2008"]
```
{% endcapture %}
{% include ft-chart.html id="zhi-revenue" src="/assets/data/article-charts.json" label="General government revenue of Zimbabwe as a share of GDP, 1995 to 2012" code=code_revenue mcp="What was the government revenue of Zimbabwe as a share of GDP in each year from 1995 to 2012 according to the Global Macro Database?" %}

**In 2008 the government of Zimbabwe collected revenue worth only about 1% of GDP, against more than a tenth in the late 1990s.**

With almost no taxes coming in, the printing press was left as the only way to pay soldiers, teachers and nurses. The more the central bank printed, the faster prices rose, and the faster prices rose, the less the next round of taxes was worth.

## Prices Rose More Than a Trillionfold

By 2007 people spent their money the day they got it, or changed it into US dollars in the street, where the rate was many times the official one. In June 2007 the government ordered shops to cut their prices by about half, and businessmen and market traders were arrested for charging too much. Within days the shelves that normally held maize meal, cooking oil and sugar were empty, because nobody could sell at those prices without a loss.[^shelves] The central bank kept cutting zeros off the currency, three in August 2006 and ten in August 2008, and kept printing notes with more zeros on them:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2008-12-31")

inflation = economics.get_inflation_rate(period="yearly", countries=["Zimbabwe"])["Zimbabwe"].astype(float)
dollar = economics.get_exchange_rates(period="yearly", countries=["Zimbabwe"])["Zimbabwe"].astype(float)
inflation.index = inflation.index.astype(str)
dollar.index = dollar.index.astype(str)

# the price level, with 2000 at 1
level = (1 + inflation.loc["1996":"2008"]).cumprod()
level = level / level.loc["2000"]

# the price of one US dollar in Zimbabwe dollars, with 2000 at 1 (the database chains the redenominations)
dollar = dollar.loc["1995":"2008"] / dollar.loc["2000"]

times_2007_to_2008 = level.loc["2008"] / level.loc["2007"]
times_2000_to_2008 = level.loc["2008"]
```
{% endcapture %}
{% include ft-chart.html id="zhi-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in Zimbabwe per year, the price level with 2000 at 1 and the price of one US dollar in Zimbabwe dollars with 2000 at 1, all on a log scale, 1995 to 2008" code=code_prices mcp="What was the yearly inflation rate of Zimbabwe in each year from 1995 to 2008 and the yearly exchange rate of the Zimbabwe dollar against the US dollar from 1995 to 2007 according to the Global Macro Database?" %}

**On average, prices in 2008 were about 1.4 trillion times as high as in 2000.**

Most of that came at the end. The average price level of 2007 was several million times that of 2000, and 2008 added a multiple of hundreds of thousands on top. A yearly average hides how fast it went in the last months of 2008, when official figures stopped coming out. Next to that, the price of a US dollar in Zimbabwe dollars rose just as fast, which is what you would expect once shopkeepers set their prices in dollars and only converted them at the street rate of the day.

## The US Dollar Brought Prices to a Halt

On 29 January 2009 the acting finance minister, Patrick Chinamasa, presented a budget that allowed anyone to pay, sell and keep accounts in foreign currencies, the US dollar and the rand among them.[^budget] It made legal what most shops were already doing. A government of national unity took office a few weeks later, with Tendai Biti of the opposition as finance minister, and in April the Zimbabwe dollar was set aside altogether. From then on the government could spend only what it collected in taxes or borrowed, because nobody could print US dollars in Harare.

Prices stopped rising, and output came back:

{% capture code_dollar %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2018-12-31")

inflation = economics.get_inflation_rate(period="yearly", countries=["Zimbabwe"])["Zimbabwe"].astype(float)
per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Zimbabwe"])["Zimbabwe"].astype(float)
inflation.index = inflation.index.astype(str)
per_person.index = per_person.index.astype(str)

after = pd.DataFrame({"Inflation": inflation, "Growth": per_person.pct_change()}).loc["2009":"2018"]

growth_2009_to_2012 = after.loc["2009":"2012", "Growth"].mean()
growth_2013_to_2018 = after.loc["2013":"2018", "Growth"].mean()
```
{% endcapture %}
{% include ft-chart.html id="zhi-dollar" src="/assets/data/article-charts.json" label="Consumer price inflation and the growth of real GDP per person in Zimbabwe per year, 2009 to 2018" code=code_dollar mcp="What were the yearly inflation rate and the yearly growth of real GDP per capita of Zimbabwe in each year from 2009 to 2018 according to the Global Macro Database?" %}

**In the four years after the switch output per person grew by about 14% a year, and prices rose by about 4% a year.**

Part of that growth was simply the economy coming back from a very low level, as farms, factories and shops could buy inputs again and pay their staff in money that kept its value. It slowed to about 1% a year from 2013, and in 2014 to 2016 prices even fell. A country that uses another country's money gives up its own interest rate and its own exchange rate. Zimbabwe could not make its exports cheaper when the US dollar rose, and its central bank could not lend to banks in trouble, because it had no dollars to lend.

## Then and Now: Its Own Money Came Back and Fell Again

The dollar years did not last. To make up for a shortage of cash, the central bank issued bond notes from 2016 that were meant to be worth a US dollar each, and the balances in Zimbabwe's banks were treated the same way. Early in 2019 the government let them trade as a currency of their own, and on 24 June 2019 it made that new Zimbabwe dollar the only legal tender.[^2019] It lost value as soon as it floated, and in April 2024 it was replaced by a new currency, the Zimbabwe Gold or ZiG, backed by the central bank's gold and foreign reserves. The new money went the way of the old one, only more slowly:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2018-01-01", end_date="2025-12-31")

dollar = economics.get_exchange_rates(period="yearly", countries=["Zimbabwe"])["Zimbabwe"].astype(float)
inflation = economics.get_inflation_rate(period="yearly", countries=["Zimbabwe"])["Zimbabwe"].astype(float)
dollar.index = dollar.index.astype(str)
inflation.index = inflation.index.astype(str)

# the price of one US dollar in Zimbabwe's currency, with 2018 at 1 (the ZiG chained at its conversion rate)
back = pd.DataFrame({"Dollar": dollar / dollar.loc["2018"], "Inflation": inflation}).loc["2018":"2025"]

dollar_in_2025 = dollar.loc["2025"]
inflation_in_2025 = inflation.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="zhi-then" src="/assets/data/article-charts.json" label="Price of one US dollar in Zimbabwe's currency with 2018 at 1 on a log scale, and consumer price inflation in Zimbabwe per year, 2018 to 2025" code=code_then_now mcp="What was the yearly exchange rate of Zimbabwe's currency against the US dollar and the yearly inflation rate of Zimbabwe in each year from 2018 to 2025 according to the Global Macro Database?" %}

**Within two years of getting its own currency back, Zimbabwe had inflation of more than 500% again.**

Six months after its launch the ZiG was devalued by about 43%.[^zig] Even so, inflation never came near the scale of 2008, as the US dollar stayed in use next to the local money and people had somewhere to go. In 2025 the average price level was about 80% above that of 2024, and a US dollar cost about 27 ZiG on average. Output per person was still about a sixth below its level of 1998.

For anyone who follows a country where inflation starts to run, the price index is the last place it shows. The things to watch are how much the central bank lends to the government or spends on its behalf, tax revenue as a share of GDP, and the gap between the official exchange rate and the rate in the street. In Zimbabwe all three moved years before prices ran out of control.

[^note]: [RNZ, "Zimbabwe set to issue 100 trillion dollar note" (17 January 2009)](https://www.rnz.co.nz/news/world/5242/zimbabwe-set-to-issue-100-trillion-dollar-note){:target="_blank"}
[^hrw]: [Human Rights Watch, "Fast Track Land Reform in Zimbabwe" (March 2002)](https://www.hrw.org/reports/2002/zimbabwe/ZimLand0302.htm){:target="_blank"}
[^shelves]: [Mail & Guardian, "Shelves empty in Zim amid govt crackdown" (3 July 2007)](https://mg.co.za/article/2007-07-03-shelves-empty-in-zim-amid-govt-crackdown/){:target="_blank"}
[^budget]: [RNZ, "Foreign currency now allowed in Zimbabwe" (30 January 2009)](https://www.rnz.co.nz/news/world/5423/foreign-currency-now-allowed-in-zimbabwe){:target="_blank"}
[^2019]: [Reuters via Daily Maverick, "Zimbabwe declares interim RTGS dollar its sole legal currency" (24 June 2019)](https://www.dailymaverick.co.za/article/2019-06-24-zimbabwe-declares-interim-rtgs-dollar-its-sole-legal-currency/){:target="_blank"}
[^zig]: [Al Jazeera, "Zimbabwe's gold-backed currency loses half its value: why, and what's next?" (24 October 2024)](https://www.aljazeera.com/news/2024/10/24/zimbabwes-gold-backed-currency-loses-half-its-value-why-and-whats-next){:target="_blank"}


### Data and method

**Source:** yearly consumer price inflation, the exchange rate against the US dollar, real GDP per person and general government revenue as a share of GDP of Zimbabwe come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1990 to 2025.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The exchange rate is the price of one US dollar in Zimbabwe's currency, averaged over the year and chained across the redenominations of 2006, 2008 and 2009 and the switch to the ZiG in 2024, in the currency of the latest year. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level is the yearly inflation rates multiplied together, with 2000 set to 1. The exchange rate is set to 1 in 2000 and, for the later episode, in 2018. Output per person is set to 100 in 1998, the last year before it began to fall. Growth per year is the change in real GDP per person on the year before.

**Limits:** the database has no exchange rate for 2008 and no government revenue for 1998 to 2001. All figures for 2007 and 2008 are rough: official statistics stopped in the second half of 2008, the official exchange rate was far from the street rate, and shares of GDP mean little when the value of GDP in local money changes by a factor of thousands within a year. Yearly averages can't show the last months of 2008, when the rise in prices was fastest. The events of the land reform, the price order of 2007, the budget of 2009 and the currency changes of 2019 and 2024 come from the sources in the notes and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Steve Hanke and Alex Kwok, "[On the Measurement of Zimbabwe's Hyperinflation](https://ideas.repec.org/a/cto/journl/v29y2009i2p353-364.html){:target="_blank"}" (Cato Journal, 2009), who estimate the monthly rise in prices in the last months of 2008 from share prices, when official figures were no longer published. Joseph Noko, "[Dollarization: The Case of Zimbabwe](https://ideas.repec.org/a/cto/journl/v31y2011i2p339-365.html){:target="_blank"}" (Cato Journal, 2011), on the first two years with the US dollar.

{% include ft-charts-script.html %}
