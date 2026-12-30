---
title: "Indonesia's 1960s Hyperinflation: Prices Rose 1,136% in 1966"
seo_title: "Indonesia Hyperinflation 1966: Causes and How It Ended"
date: 2037-04-21 15:00:00 +0200
last_modified_at: 2037-04-21
permalink: /articles/indonesia-hyperinflation-1966
excerpt: "In 1966 prices in Indonesia were on average about twelve times as high as a year before. A new government balanced the budget from 1967, and by 1969 inflation was down to about 15%."
description: "Indonesia's hyperinflation of the 1960s in data: why prices rose 1,136% in 1966, how Suharto's government balanced the budget, and how 1998 compares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Under Sukarno, Indonesia's government spent far more than it collected and the central bank paid the difference. By the time the students took to the streets, nobody knew how fast prices were rising."
cover:
  image: /assets/images/articles/indonesia-hyperinflation-1966/cover.jpg
  alt: "The white tiled front of the Bank Indonesia building in Jakarta in 1963, with a covered entrance, a metal fence along the pavement, two long red and yellow banners and trees on the left under a blue sky."
  credit: "The Bank Indonesia building in Jakarta, April 1963, photo by Sherwin Carlquist, CC BY 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:(White_facade_and_fencing_of_Central_Bank_of_Indonesia,_Indonesia)_-_DPLA_-_90b782fd35107409f66ec5ee5e827201.jpg"
  position: "50% 60%"
  creator: "Sherwin Carlquist"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In November 1965 the government of President Sukarno raised the price of petrol from 4 rupiah a litre to 250, and in December it announced a further rise, together with dearer bus and train tickets and postage. On 10 January 1966 students at the University of Indonesia in Jakarta answered with a protest that spread through the city and on to Bogor, where Sukarno was to meet his ministers. They had three demands: ban the Communist Party, purge the government, and bring prices down.[^vde]

Why were prices in Indonesia in 1966 on average twelve times as high as a year before, and how did they stop? For years the government had spent far more than it collected, and the central bank printed the difference. A new government under General Suharto balanced the budget from 1967, and by 1969 inflation was down to about 15%, but it took about three years, much longer than the [few weeks it took Bolivia in 1985](/articles/bolivia-hyperinflation-1985). It matters because once a government pays its bills with new money, the taxes it collects lose their value before they come in, and the gap gets wider every year. I follow prices, the budget and output in the Global Macro Database from 1955 to 1975, with monthly prices from the Bank for International Settlements for a second episode in 1998.

## Prices Passed 100% a Year in 1962 and Kept Rising

From the mid-1950s Indonesia lived with inflation of a few tens of percent in most years. In 1962, the year of Sukarno's campaign to take West New Guinea from the Netherlands, it passed 100% for the first time since at least 1940, and it did not come back below that while he was in power:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")["Indonesia"].astype(float)
inflation.index = inflation.index.astype(str)

# the price level, with 1960 at 100
level = (1 + inflation.loc["1955":"1975"]).cumprod()
level = level / level.loc["1960"] * 100

times_1966 = 1 + inflation.loc["1966"]
times_1961_to_1968 = level.loc["1968"] / level.loc["1961"]
in_2025 = inflation.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="ihi-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in Indonesia per year and the price level with 1960 = 100, 1955 to 1975, and inflation per year from 1955 to 2025, on a log scale" code=code_prices mcp="According to the Global Macro Database, what was the yearly consumer price inflation rate of Indonesia in each year from 1955 to 2025, and in which year was it highest?" %}

**In 1966 the average price level was about twelve times that of 1965.**

Few people knew the figure at the time. The central bank had stopped publishing its annual reports in 1960 and the newspapers printed no inflation rates, so households saw it only in what rice, kerosene and cloth cost at the market. The numbers only came out in the spring of 1966, when the new government told parliament how bad things were.[^vde] Economists keep the word hyperinflation, strictly speaking, for prices that rise by half or more within a month. In 1966 Indonesia's rose by about a fifth a month, roughly eightfold over the year itself, which is below that bar, but the name has stuck to this episode.

Indonesia has not come close to it again. In 2025 consumer prices rose about 2%, less than in any year since the early 1950s except 2021.

## The Government Spent Three Rupiah for Every One It Collected

Sukarno called his system Guided Democracy, and its economy served his politics. The army grew for the West New Guinea campaign, Dutch and later British and American firms were taken over and handed to military managers, and from 1963 Indonesia fought a "confrontation" against the new federation of Malaysia, which put an end to a plan, backed by the International Monetary Fund, to cut the deficit. From 1962 the governor of the central bank was also a minister in Sukarno's cabinet, and nothing stood in the way of its lending to the government.[^vde] What fell fastest was the money coming in:

{% capture code_budget %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1975-12-31")

revenue = economics.get_government_revenue_to_gdp_ratio(countries="Indonesia")
deficit = economics.get_government_deficit_to_gdp_ratio(countries="Indonesia")

# the deficit as a positive number, and spending as revenue plus the deficit
deficit = -deficit
spending = revenue + deficit
spent_per_rupiah_collected = spending / revenue
```
{% endcapture %}
{% include ft-chart.html id="ihi-budget" src="/assets/data/article-charts.json" label="Government revenue and deficit of Indonesia as a share of GDP, yearly, 1955 to 1975" code=code_budget mcp="According to the Global Macro Database, what were the government revenue and the government deficit of Indonesia as a share of GDP in each year from 1955 to 1975?" %}

**Revenue fell from about a tenth of GDP to about 3.5% in the mid-1960s, while spending stayed close to a tenth.**

The gap opened on the revenue side. Part of it is simple arithmetic: taxes are assessed and paid with a delay, and with prices rising a few hundred percent a year, a tax bill had lost most of its value by the time it was paid. That part is my own reading of the numbers. The economic historian Pierre van der Eng points to the people who had to collect it. Civil servants whose pay no longer bought enough rice took second jobs or asked for bribes, the income tax brackets were never raised with prices, and evasion was widespread. The central bank covered the gap with advances, and the new money pushed prices up again.

## The Budget Closed in 1967, Prices Followed in 1969

In the early hours of 1 October 1965 a group of officers killed six senior army generals in Jakarta and announced a revolutionary council. General Suharto put down the move within a day, and the army blamed the Communist Party for it. In the five months that followed, anti-communist Indonesians killed about half a million people, nearly all of them linked to the Communist Party or the wider left.[^cribb] On 11 March 1966 Sukarno handed executive power to Suharto, who put the Sultan of Yogyakarta, Hamengkubuwono IX, in charge of the economy, with economists of the University of Indonesia as his advisers.

The first months showed how hard it is to stop. Money still grew "as fast as the printing presses can turn out new notes", a correspondent of the Far Eastern Economic Review wrote in June 1966, and in July the government tripled the pay of civil servants. The turn came in the autumn. The central bank raised its interest rates steeply in October, a tax drive brought in more revenue, building on Sukarno's prestige projects stopped, and at the end of the year parliament passed a balanced budget for 1967. Creditor countries agreed to reschedule about $2.4 billion of foreign debt, and new aid came in.[^vde] With the budget closed, the economy that had stalled for most of the decade started to grow again:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1975-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="Indonesia")["Indonesia"]

# real GDP per person with 1960 = 100, and its change per year
per_person.index = per_person.index.astype(str)
level = per_person / per_person.loc["1960"] * 100
growth = per_person.pct_change()
```
{% endcapture %}
{% include ft-chart.html id="ihi-output" src="/assets/data/article-charts.json" label="Real GDP per person in Indonesia with 1960 = 100, yearly, 1955 to 1975" code=code_output mcp="According to the Global Macro Database, what was the real GDP per capita of Indonesia in each year from 1955 to 1975, and by how much did it change in each year?" %}

**In 1968 output per person rose about 8%, the fastest in almost two decades.**

Prices took longer than the budget. Inflation fell in the first half of 1967 but picked up again, and on yearly averages it stayed above 100% in both 1967 and 1968 before it dropped to about 15% in 1969. Bolivia stopped its printing with one decree and saw prices settle within weeks. Indonesia closed its budget first, phased out its many exchange rates and trade restrictions step by step, and saw inflation come down by 1969 while the economy was already growing again. The stabilisation itself came without a deep slump: at its lowest, in 1967, output per person was about 7% below its level of 1961.

## Then and Now: In 1998 Prices Jumped Again, With the Budget in Order

Indonesia's next burst of inflation came in the [Asian financial crisis of 1997](/articles/asian-financial-crisis-1997). The rupiah lost more than four fifths of its dollar value between the summer of 1997 and the summer of 1998, imported goods and food became far more expensive, and in May 1998, after riots in Jakarta, Suharto resigned. Counted from the year of the highest inflation, prices in 1998 rose far less than in 1966 and calmed down sooner:

{% capture code_1998 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1962-01-01", end_date="2004-12-31")

inflation = economics.get_inflation_rate(period="yearly")["Indonesia"].astype(float)
inflation.index = inflation.index.astype(str)

# from four years before to six years after the year of highest inflation
from_1966 = inflation.loc["1962":"1972"].reset_index(drop=True)
from_1998 = inflation.loc["1994":"2004"].reset_index(drop=True)

monthly_economics = Economics(start_date="1997-01-01", end_date="2000-12-31")

twelve_month = monthly_economics.get_inflation_rate(period="monthly")["Indonesia"]
rupiah_per_dollar = monthly_economics.get_exchange_rates(period="monthly")["Indonesia"]

# the budget in 1965 and 1998, as a share of GDP
revenue = economics.get_government_revenue_to_gdp_ratio(countries="Indonesia")
deficit = economics.get_government_deficit_to_gdp_ratio(countries="Indonesia")
```
{% endcapture %}
{% include ft-chart.html id="ihi-1998" src="/assets/data/article-charts.json" label="Consumer price inflation in Indonesia per year around 1966 and 1998, and the twelve-month inflation rate and rupiah per US dollar, monthly, 1997 to 2000" code=code_1998 mcp="What was the yearly consumer price inflation rate of Indonesia from 1962 to 1972 and from 1994 to 2004 according to the Global Macro Database, and what were Indonesia's monthly twelve-month inflation rate and rupiah per US dollar exchange rate from January 1997 to December 2000, and its government revenue and deficit as a share of GDP in 1965 and 1998?" %}

**In 1998 prices rose about 58%, and two years later inflation was down to about 4%.**

The budget was in far better shape than in the 1960s. In 1965 the deficit was more than 6% of GDP and paid for with new money. In 1998 it was about 2%, and the government collected about 13% of GDP in revenue, almost four times the share of the mid-1960s. Most of the price rise came in through the currency, and it faded once the rupiah won back part of its value in the autumn of 1998: by the autumn of 1999 prices were less than 2% higher than a year before. In May 1999 a new law made the central bank independent and barred it from giving credit to the government at all.[^law] For a country in Indonesia's position, the series I would watch are government revenue as a share of GDP, the central bank's lending to the government and the exchange rate. In the 1960s it was the first two that went wrong, and in 1998 the exchange rate.

[^vde]: [Pierre van der Eng, "Causes and Consequences of Hyperinflation: The Case of Indonesia during the 1960s" (Australian National University, Centre for Economic History, Discussion Paper 2026-06, November 2026)](https://cbe.anu.edu.au/researchpapers/CEH/WP202606.pdf){:target="_blank"}
[^cribb]: [Robert Cribb and Michele Ford, "The killings of 1965-66" (Inside Indonesia, edition 99, January 2010)](https://insideindonesia.org/the-killings-of-1965-66){:target="_blank"}
[^law]: [Law of the Republic of Indonesia No. 23 of 1999 on Bank Indonesia, 17 May 1999, Article 56 (Ministry of Finance legal database, in Indonesian)](https://jdih.kemenkeu.go.id/api/download/FullText/1999/23TAHUN1999UU.htm){:target="_blank"}

### Data and method

**Source:** yearly consumer price inflation, government revenue and the government deficit as a share of GDP, and real GDP per person of Indonesia come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1955 to 1975, with inflation up to 2025 and the years 1994 to 2004. The monthly twelve-month inflation rate, 1997 to 2000, comes from the Bank for International Settlements, and the monthly rupiah per US dollar from the OECD's financial market statistics.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before, chained across the redenomination announced in December 1965, when 1,000 old rupiah became one new rupiah. Real GDP per person is GDP at constant prices divided by the population. The twelve-month rate compares each month's price level with the same month a year earlier, and the exchange rate is a monthly average.

**What I did to it:** the price level is the yearly inflation rates multiplied together, with 1960 set to 100. Real GDP per person is set to 100 in 1960. The deficit is shown as a positive number, and spending is revenue plus the deficit. For the comparison with 1998 the years are counted from the year of the highest inflation, 1966 and 1998, from four years before to six years after.

**Limits:** Indonesia published almost no economic statistics between 1960 and 1966, so the figures for those years were put together afterwards and are rough. Ratios to GDP are also rough in years when prices rose several hundred percent. The data shows when revenue fell and prices rose, not why. The events, the measures of the new government and the order of cause and effect come from the historical literature and are my reading of it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database, BIS and OECD series directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Pierre van der Eng, "[Causes and Consequences of Hyperinflation: The Case of Indonesia during the 1960s](https://ideas.repec.org/p/auu/hpaper/140.html){:target="_blank"}" (ANU Centre for Economic History, Discussion Paper 2026-06), which rebuilds the money supply, prices and output of the 1960s and uses foreign press reports to show how people lived through it. Thomas Sargent, "[The Ends of Four Big Inflations](https://www.nber.org/chapters/c11452){:target="_blank"}" (in Robert Hall, ed., Inflation: Causes and Effects, NBER, 1982), on how Austria, Hungary, Poland and Germany stopped their hyperinflations of the 1920s by changing how the government was financed.

{% include ft-charts-script.html %}
