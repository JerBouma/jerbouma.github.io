---
title: "Russia's 2022 Rouble Rebound: From 120 to 51 per Dollar"
seo_title: "The Rouble in 2022: Sanctions, Capital Controls and the Rebound"
date: 2038-03-23 15:00:00 +0100
last_modified_at: 2038-03-23
permalink: /articles/russia-rouble-rebound-2022
excerpt: "After the invasion of Ukraine a dollar cost 120 roubles, and by the end of June 2022 it cost 51: capital controls kept money in Russia while export earnings kept coming in."
description: "The rouble in 2022: sanctions froze half of Russia's reserves and a dollar reached 120 roubles, then capital controls and a record trade surplus took it to 51 by June."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Four days into the war, the West froze the money Russia had saved for exactly this moment. Within four months the rouble was stronger than before the invasion, which surprised almost everyone who had watched it fall."
cover:
  image: /assets/images/articles/russia-rouble-rebound-2022/cover.jpg
  alt: "A black and yellow tugboat turns in blue water in the port of Novorossiysk, with container cranes, grain silos, a red-hulled tanker at the quay and dry hills behind."
  credit: "A view over Novorossiysk port, photo by Skelanard, 26 July 2014, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:A_view_over_Novorossiysk_port.jpg"
  position: "50% 55%"
  creator: "Skelanard"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Monday 28 February 2022, four days after Russian troops crossed into Ukraine, people in Moscow queued at cash machines to take out dollars while they still could. Over the weekend the United States and Europe had said they would bar their banks from dealing with Russia's central bank,[^treasury] which locked up the reserves it held abroad: about $300 billion, close to half of all its reserves, according to the finance minister.[^siluanov] That morning a dollar cost more than 100 roubles, against 80 the week before.

How did a currency under some of the heaviest sanctions ever placed on a large economy end up stronger by June than it was before the war? The short answer is that Russia made it very hard to buy dollars while dollars kept pouring in from oil and gas sales, and imports collapsed at the same time. The strong rouble of that summer said more about a closed economy than about trust in it, and within a year it was gone. I follow the episode with the daily exchange rates and policy rates of the Bank for International Settlements, Russian consumer prices and the yearly trade figures of the Global Macro Database, 2015 to 2025.

## Sanctions Froze Half the Reserves

A central bank keeps reserves above all so that it can buy its own currency when everyone else wants to sell it. The Bank of Russia had done exactly that in 2014, when falling oil and the first sanctions after the annexation of Crimea [halved the rouble](/articles/russian-ruble-crisis-2014), and it had spent the years since building up a larger pile. What it had not planned for was that much of that pile sat in the West, in dollars, euros and pounds held at other central banks. Once those were frozen, the bank could no longer step in, and the market knew it:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2022-01-01", end_date="2022-06-30")

rates = economics.get_exchange_rates(countries="Russia", period="daily")
rates.index = pd.PeriodIndex(rates.index).to_timestamp()
rouble = rates["Russia"].dropna()

# the level of the day before the invasion
pre_war = rouble.loc["2022-02-23"]
```
{% endcapture %}
{% include ft-chart.html id="rrb-fall" src="/assets/data/article-charts.json" label="Russian roubles per US dollar, daily, January to June 2022, with the level of 23 February 2022" code=code_fall mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from 3 January 2022 to 30 June 2022, and what was it on 23 February 2022?" %}

**In two weeks the rouble lost a third of its value in dollars.**

The fall stopped almost as fast as it started. By early April a dollar was cheaper than on the eve of the invasion, and at the end of June it cost about 51 roubles, fewer than at any time since 2015. Western companies were leaving Russia, Visa and Mastercard stopped working for Russian cards abroad in early March, and the economy was heading for recession. Savers who had not got their dollars out in time found that banks would only let them withdraw a limited amount in cash. A freely traded currency does not usually rise under those conditions, which is the first sign that the rouble of 2022 was no longer freely traded.

## A 20% Rate and a Wall Around the Rouble

The central bank answered on the same Monday. It more than doubled its key rate, the rate at which it lends to banks, from 9.5% to 20%, so that people would keep their money in roubles at the bank instead of swapping it for dollars.[^cbr2022] Next to that, the government put a wall around the rouble. Exporters had to sell 80% of the foreign currency they earned within three days, Russians could no longer send more than a small amount abroad, and foreign investors were not allowed to sell their Russian shares and bonds and take the money home.[^bofit] The Moscow stock exchange stayed shut for almost a month. Prices reacted to the weaker rouble all the same:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2023-12-31")

key_rate = economics.get_central_bank_policy_rate(countries="Russia", period="daily")
inflation = economics.get_inflation_rate(countries="Russia", period="monthly")

# the key rate at the end of each month, next to inflation
key_rate.index = pd.PeriodIndex(key_rate.index).to_timestamp()
key_rate = key_rate["Russia"].ffill().resample("ME").last()
key_rate.index = key_rate.index.to_period("M")
both = pd.DataFrame({"Key rate": key_rate, "Inflation": inflation["Russia"]})
```
{% endcapture %}
{% include ft-chart.html id="rrb-rate" src="/assets/data/article-charts.json" label="Russian key rate at the end of each month and Russian inflation, January 2021 to December 2023" code=code_rate mcp="What was the daily central bank policy rate of Russia from January 2021 to December 2023 according to the BIS, and what was Russian inflation in each month over that period?" %}

**Inflation peaked at close to 18% in April 2022, and by then the central bank had already started cutting.**

Imported goods, from phones to car parts, became more expensive or vanished from the shelves, and prices jumped in March. But with the rouble recovering, the bank did not need its 20% rate for long. It cut in April and kept cutting, to 7.5% by September, below the rate of inflation. In May it lowered the share of export earnings that had to be sold from 80% to 50%,[^cbr50] and in June the rule was dropped altogether. By the summer the bank and the finance ministry were worried about the opposite problem, a rouble so strong that the budget's oil income, earned in dollars, was worth fewer roubles.

## Dollars Came In and Imports Stopped

An exchange rate is a price, set where those who want to buy dollars meet those who want to sell them. In 2022 both sides of that market changed at once. Oil and gas prices shot up after the invasion, so Russian exporters earned more dollars and euros than ever, and they had to sell much of it. Meanwhile the people who would normally buy foreign currency, importers, travellers and savers moving money abroad, were held back by sanctions, by the controls and by foreign companies that stopped selling to Russia. The yearly totals show how far apart the two sides moved:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2024-12-31")

# goods and services, from millions to billions of US dollars
exports = economics.get_exports(countries="Russia", usd=True) / 1_000
imports = economics.get_imports(countries="Russia", usd=True) / 1_000
```
{% endcapture %}
{% include ft-chart.html id="rrb-trade" src="/assets/data/article-charts.json" label="Russian exports and imports of goods and services, billions of US dollars, 2015 to 2024" code=code_trade mcp="What were the yearly exports and imports of goods and services of Russia in US dollars from 2015 to 2024 according to the Global Macro Database?" %}

**In 2022 Russia sold almost twice as much abroad as it bought, the widest gap since at least 1990.**

With so many dollars for sale and so few buyers allowed in, the price of a dollar had to fall, and the rouble rose. That is my reading of the summer of 2022, and it is also how the economists Guido Lorenzoni and Iván Werning explained it that spring: the strong rouble mostly showed that Russia could no longer spend its export earnings on imports. For Russian households it meant little. A stronger rouble does not help much when the goods you would buy with it are no longer on sale.

## The Rebound Was Gone by the Summer of 2023

The conditions that lifted the rouble did not last. At the end of 2022 Europe stopped buying Russian oil by sea and, with the other G7 countries, set a cap on the price at which Western shippers and insurers could carry it. Gas sales to Europe had largely stopped after the summer. At the same time imports came back, now through China, Turkey and Central Asia, and the government spent heavily on the war. Fewer dollars came in and more went out:

{% capture code_slide %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(countries="Russia", period="daily")
rates.index = pd.PeriodIndex(rates.index).to_timestamp()
rouble = rates["Russia"].dropna()

daily = rouble.loc["2022-01-01":"2023-12-31"]
monthly = rouble.resample("ME").mean()
```
{% endcapture %}
{% include ft-chart.html id="rrb-slide" src="/assets/data/article-charts.json" label="Russian roubles per US dollar, daily from 2022 to 2023 and by monthly average from 2021 to 2025, with the level of 23 February 2022" code=code_slide mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from January 2022 to December 2023, and what was its monthly average from January 2021 to December 2025?" %}

**By August 2023 a dollar cost more than 100 roubles, twice as many as in June 2022.**

On 15 August 2023 the central bank called an extra meeting and raised its rate from 8.5% to 12% in one step.[^cbr2023] It kept raising it to 16% by the end of the year, and exporters were again told to sell part of their earnings. The rouble steadied around 90 to the dollar, weaker than before the war but far from the panic of March 2022.

On 31 December 2025 a dollar cost 78 roubles, a little less than on the day before the invasion.

## Then and Now: In 2025 High Rates Held the Rouble Up

The next test came in November 2024. On 21 November the United States added Gazprombank to its sanctions list,[^gazprombank] one of the last large Russian banks through which foreign buyers still paid for gas, and a dollar went from 100 roubles to almost 110 within a week. This time there was no new wall of controls. The central bank stopped its own purchases of foreign currency for the rest of the year and kept its key rate at 21%, where it had been since October. Over 2025 it cut in steps to 16%, and the rouble rose instead of falling. The difference between the two episodes shows up in the key rate minus inflation, which is roughly what a saver earns in roubles after rising prices:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

key_rate = economics.get_central_bank_policy_rate(countries="Russia", period="daily")
inflation = economics.get_inflation_rate(countries="Russia", period="monthly")

# the key rate at the end of each month minus inflation
key_rate.index = pd.PeriodIndex(key_rate.index).to_timestamp()
key_rate = key_rate["Russia"].ffill().resample("ME").last()
key_rate.index = key_rate.index.to_period("M")
real_rate = key_rate - inflation["Russia"]
```
{% endcapture %}
{% include ft-chart.html id="rrb-then" src="/assets/data/article-charts.json" label="Russian key rate minus inflation, monthly, January 2021 to December 2025" code=code_then mcp="Using the BIS data, what was the Russian central bank policy rate at the end of each month from January 2021 to December 2025, and what was it minus Russian inflation in each of those months?" %}

**Through 2025 the key rate stayed about 10 points above inflation, where in 2022 it fell below inflation within two months.**

In 2022 the controls did the work, and the bank could let its rate drop below inflation while the rouble rose. In 2025 it was the rate. Holding roubles paid so well that fewer people wanted to swap them, and borrowing was so expensive that demand for imports cooled, which is my reading of the timing, and the data can't prove it. A dollar cost about a quarter fewer roubles at the end of 2025 than at the end of 2024. In December 2025 the key rate was 16% and inflation close to 6%.

For a currency that trades under capital controls, I would not take the exchange rate on its own as a sign of health. I would look at the trade surplus first, which shows how many dollars come in, and at the key rate minus inflation, which shows what the central bank pays to keep people in the currency. In 2022 the first was at a record and the second was negative, and the rouble was strong anyway, for as long as the surplus lasted.

[^treasury]: [US Treasury, Treasury Prohibits Transactions with Central Bank of Russia and Imposes Sanctions on Key Sources of Russia's Wealth, 28 February 2022](https://home.treasury.gov/news/press-releases/jy0612){:target="_blank"}
[^siluanov]: [Interfax, Russia denied access to $300 bln of its reserves, West trying to make China join sanctions - Siluanov, 13 March 2022](https://interfax.com/newsroom/top-stories/76603/){:target="_blank"}
[^cbr2022]: [Bank of Russia, Statement by Governor Elvira Nabiullina in follow-up to the Board of Directors meeting on 28 February 2022](https://cbr.ru/eng/press/event/?id=12730){:target="_blank"}
[^bofit]: [Bank of Finland Institute for Emerging Economies, weekly review, March 2022](https://www.bofit.fi/en/monitoring/weekly/2022/vw202209_1/){:target="_blank"}
[^cbr50]: [Bank of Russia, Bank of Russia extends period for sale of foreign currency earnings by exporters to 120 business days, 26 May 2022](https://www.cbr.ru/eng/press/event/?id=12908){:target="_blank"}
[^cbr2023]: [Bank of Russia, Bank of Russia increases key rate by 350 b.p. to 12.00% p.a., 15 August 2023](https://cbr.ru/eng/press/pr/?id=39489){:target="_blank"}
[^gazprombank]: [US Treasury, Treasury Sanctions Gazprombank and Takes Additional Steps to Curtail Russia's Use of the International Financial System, 21 November 2024](https://home.treasury.gov/news/press-releases/jy2725){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 2021 to 2025; Russian consumer prices (Rosstat) as republished by the Bank for International Settlements, 2021 to 2025; and exports and imports of goods and services in US dollars from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2015 to 2024.

**How the series is built:** the exchange rate is the number of roubles a dollar buys, the official rate the Bank of Russia sets for each day. The key rate is the rate of the bank's one-week auctions. Inflation is the consumer price index against the same month a year earlier. Exports and imports are yearly totals in dollars of the time.

**What I did to it:** I took the level of 23 February 2022, the day before the invasion, as the pre-war line, and measured what the rouble lost as one minus that level over the highest one. For the view up to 2025 I averaged the daily rate by month. The key rate is carried forward over days without a value and taken at the end of each month; subtracting inflation gives the key rate minus inflation. I converted exports and imports from millions to billions of dollars.

**Limits:** from 28 February 2022 the rouble traded under capital controls, so the official rate was not a price at which most people could actually buy dollars; for a while banks sold cash dollars well above it. The trade figures are yearly and hide the months in which imports collapsed and came back. The size of the frozen reserves and the details of the controls come from the documents in the sources, not from the series, and the claim that the trade surplus drove the rebound is a reading of the timing that the data can't prove on its own.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS and Global Macro Database data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Guido Lorenzoni and Iván Werning, "[A Minimalist Model for the Ruble During the Russian Invasion of Ukraine](https://www.nber.org/papers/w29929){:target="_blank"}" (NBER Working Paper 29929, 2022), on why the rouble rose while imports collapsed. Oleg Itskhoki and Dmitry Mukhin, "[Sanctions and the Exchange Rate](https://www.nber.org/papers/w30009){:target="_blank"}" (NBER Working Paper 30009, 2022), on how sanctions on imports and on exports move a currency in opposite directions.

{% include ft-charts-script.html %}
