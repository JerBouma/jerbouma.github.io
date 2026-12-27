---
title: "Lebanon's Collapse: How Prices Rose 70 Times in Seven Years"
seo_title: "Lebanon Economic Crisis 2019: How the Banks and the Pound Failed"
date: 2035-10-23 15:00:00 +0200
last_modified_at: 2035-10-23
permalink: /articles/lebanon-collapse-2019
excerpt: "From 2019 Lebanon's banks froze their dollar deposits, the state defaulted and the pound lost almost all of its value. By 2025 prices were about 70 times their level of 2018, and output in 2024 was more than a third smaller."
description: "Lebanon's economic crisis from 2019: how a banking system built on dollar deposits failed, why the pound lost 98% of its value and what it did to prices and output."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For two decades Lebanon lived on dollars sent home and deposited in its banks, at a fixed exchange rate that everyone trusted. In the autumn of 2019 the dollars stopped coming, and savers found out that most of their money was no longer there."
cover:
  image: /assets/images/articles/lebanon-collapse-2019/cover.jpg
  alt: "At night, families sit on the asphalt of a closed road in Beirut by candlelight, a small child among them, with Lebanese flags held up over a large crowd behind."
  credit: "Protesters on the Ring bridge in Beirut, 26 October 2019, photo by Nadim Kobeissi, CC BY-SA 4.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:LebanonProtestsRingBridge_Oct262019.jpg"
  position: "50% 55%"
  creator: "Nadim Kobeissi"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On the evening of 17 October 2019 the government of Lebanon announced a new tax on calls made over WhatsApp, and within hours tens of thousands of people were out in the streets of Beirut and other cities. The tax was withdrawn that same night, but the protests went on, against the political class as a whole. The banks closed their doors. When they opened again two weeks later, customers found that they could take out a few thousand dollars a week at most, under limits that each bank had set for itself.[^banks]

How could the savings of a whole country become stuck in its banks? For twenty years Lebanon paid for far more than it earned abroad with dollars deposited by Lebanese living overseas, and the banks lent most of those dollars on to the central bank and the state, which spent them. When new deposits stopped coming in 2019 the money could not be paid back, and the state and the pound went down with the banks. Prices rose about 70 times from 2018 to 2025, and output fell by more than a third. I follow Lebanon from 2000 to 2025 in the yearly series of the Global Macro Database, and set its crisis next to the one in Sri Lanka from 2022.

## A Fixed Pound Paid For With Deposits

In 1997, seven years after the end of its civil war, Lebanon fixed its pound at about 1,500 to the US dollar, and it kept it there for more than twenty years. Most prices, salaries and bank accounts could be in either currency, and for many people the difference did not matter. The country imported most of what it used, from fuel to food, and its exports were small. The gap was filled by money from abroad, much of it sent home or deposited by the large Lebanese diaspora, attracted by interest rates well above those in Europe or the United States:

{% capture code_deficit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2019-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Lebanon"])
debt = economics.get_government_debt_to_gdp_ratio(countries=["Lebanon"])
```
{% endcapture %}
{% include ft-chart.html id="lbc-deficit" src="/assets/data/article-charts.json" label="Current account balance and government debt of Lebanon as a share of GDP, yearly from 2000 to 2019" code=code_deficit mcp="In the Global Macro Database, what were the current account balance and the general government debt of Lebanon as a share of GDP in each year from 2000 to 2019, and what was the average current account balance over those years?" %}

**From 2000 to 2019 Lebanon spent abroad more than it earned by about a fifth of its output in an average year.**

A deficit that size can only last as long as the money keeps coming in. The banks took the dollars and put most of them with the Banque du Liban, the central bank, which needed them to hold the pound at its fixed rate, and with the state, whose debt was about one and a half times the country's output in these years. When deposits grew more slowly in the 2010s, the central bank paid the banks ever higher returns for new dollars, so that they could pay their depositors more. Each year the system needed more new money to pay the old. In 2022 the World Bank gave its report on Lebanon's public finances the title "Ponzi Finance?".[^ponzi]

## The Banks Closed and the State Defaulted

The crisis had been building for years, and the protests of October 2019 brought it into the open. Depositors who had been moving money abroad over the summer now rushed to do so, and the banks did not have the dollars. Parliament did not pass a law on capital controls. Each bank decided for itself how much a customer could take out and whether money could leave the country, and the dollars that stayed in the accounts could only be withdrawn in pounds, at rates far below what they were worth in the street.

Five months later the state stopped paying as well. On Saturday 7 March 2020 Prime Minister Hassan Diab said in a televised speech that Lebanon would not repay a $1.2 billion bond due the week after, the first default in the country's history.[^default] The government later stopped paying on all of its dollar bonds, which meant there was nobody left who could stand behind the deposits.

## The Pound Lost Almost All of Its Value

On paper nothing changed for more than three years. The official rate stayed at about 1,500 pounds to the dollar, while in the shops and at money changers a dollar cost many times more and prices followed the street rate. The central bank only moved the official rate to 15,000 in February 2023, a cut of 90% in the pound's value.[^devalue] In 2024 it was 89,500, close to what the market paid:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

exchange_rate = economics.get_exchange_rates(countries=["Lebanon"], period="yearly")
inflation = economics.get_inflation_rate(countries=["Lebanon"], period="yearly")

# what 100 pounds bought in each year at the average prices of 2018
economics_2018 = Economics(start_date="2018-01-01", end_date="2025-12-31")
purchasing_power = economics_2018.get_purchasing_power(countries=["Lebanon"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="lbc-pound" src="/assets/data/article-charts.json" label="Official exchange rate of the Lebanese pound, inflation and the purchasing power of the pound, yearly from 2015 to 2025" code=code_pound mcp="What were the official exchange rate of the Lebanese pound per US dollar and the inflation rate of Lebanon in each year from 2015 to 2025, and how much did 100 pounds of 2018 buy in each year from 2018 to 2025?" %}

**In 2025 a pound bought less than a seventieth of what it bought in 2018.**

Inflation went from almost nothing in 2019 to more than 200% in 2023, when prices tripled in a single year. For anyone paid in pounds, such as teachers, soldiers and civil servants, a monthly salary was soon worth a small fraction of what it had been. People who had kept their savings in dollar accounts lost most of them too, because they could only take them out in pounds at the old rates. The few who held dollars in cash, or abroad, were the only ones protected.

Prices calmed down once the official rate came close to the market rate and most shops priced in dollars. In 2025 they rose by about 15%, far less than in the years before, but still a pace at which prices double in five years.

## An Economy More Than a Third Smaller

The economy shrank in every year after 2018. Firms could not pay suppliers abroad, imports of fuel and medicine ran short, and electricity was cut to a few hours a day. On 4 August 2020 a store of ammonium nitrate exploded in the port of Beirut, killed more than 200 people and destroyed a large part of the city around it. The government resigned six days later. In 2021 the World Bank judged that Lebanon's crisis was likely to rank among the ten, and possibly the three, most severe crises in the world since the middle of the nineteenth century:[^wb2021]

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2024-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Lebanon"])
gdp.index = gdp.index.astype(str)

# real GDP with 2018, the last year before the crisis, at 100
output = gdp / gdp.loc["2018"] * 100
```
{% endcapture %}
{% include ft-chart.html id="lbc-gdp" src="/assets/data/article-charts.json" label="Real GDP of Lebanon, yearly from 2010 to 2024, 2018 = 100" code=code_gdp mcp="What was the inflation-adjusted gross domestic product of Lebanon in each year from 2010 to 2024, with 2018 set to 100, and in which year was it lowest?" %}

**By 2024 Lebanon's real output was about 38% below its level of 2018.**

Most of the fall came in 2019 and 2020. After that the economy stopped shrinking, but it did not grow back either. In April 2022 the government and the IMF agreed on a programme of about $3 billion over four years, on condition that Lebanon first passed laws on its banks, on capital controls and on who would carry the losses.[^imf2022] Parliament did not pass them in time, and the programme never started. In 2024 output fell again, by about 7%, when the war between Israel and Hezbollah reached Beirut and the south of the country in the autumn.

In 2024 Lebanon produced about three fifths of what it had produced in 2018, and five years after the banks closed the data shows no recovery.

## Then and Now: Sri Lanka Defaulted in 2022 and Recovered

Sri Lanka ran into a crisis with some of the same features two and a half years later. It had borrowed heavily abroad, its foreign reserves had dwindled to very little, and in March 2022 the central bank let the rupee fall. There were queues for fuel and power cuts of many hours a day. On 12 April 2022 Sri Lanka stopped paying its foreign debt, and in July President Gotabaya Rajapaksa left the country after protesters had taken over his residence. The central bank raised interest rates sharply, a new government raised taxes, and in March 2023 the IMF approved a loan of about $3 billion.[^imfsl] By December 2024 Sri Lanka had agreed with its bondholders on a smaller debt. Side by side, counted from the last year before each crisis:

{% capture code_srilanka %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2018-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Lebanon", "Sri Lanka"])
inflation = economics.get_inflation_rate(countries=["Lebanon", "Sri Lanka"], period="yearly")
gdp.index = gdp.index.astype(str)
inflation.index = inflation.index.astype(str)

# years from the year before the crisis: Lebanon from 2018, Sri Lanka from 2021, year 0 = 100
lebanon = gdp.loc["2018":"2022", "Lebanon"] / gdp.loc["2018", "Lebanon"] * 100
sri_lanka = gdp.loc["2021":"2025", "Sri Lanka"] / gdp.loc["2021", "Sri Lanka"] * 100
output = pd.DataFrame({"Lebanon": lebanon.values, "Sri Lanka": sri_lanka.values}, index=range(5))
prices = pd.DataFrame(
    {"Lebanon": inflation.loc["2018":"2022", "Lebanon"].values, "Sri Lanka": inflation.loc["2021":"2025", "Sri Lanka"].values},
    index=range(5),
)
```
{% endcapture %}
{% include ft-chart.html id="lbc-srilanka" src="/assets/data/article-charts.json" label="Real GDP and inflation of Lebanon from 2018 and Sri Lanka from 2021, by years from the year before the crisis" code=code_srilanka mcp="In the Global Macro Database, what were the inflation-adjusted GDP and the inflation rate of Lebanon in each year from 2018 to 2022 and of Sri Lanka from 2021 to 2025, with GDP set to 100 in 2018 for Lebanon and in 2021 for Sri Lanka?" %}

**Four years after its last normal year Sri Lanka produced as much as before the crisis, while Lebanon produced about a third less.**

Sri Lanka's inflation peaked at about 45% in 2022 and prices were falling slightly by 2024. The data shows how differently the two countries did, but it can't say why. Sri Lankans had most of their savings in rupees, so the largest losses fell on the state's foreign creditors, who could be dealt with in one negotiation. Lebanon's losses sat in the dollar deposits of its own people, and its leaders could not agree on who would take them. My reading is that this, more than the size of the shock, is why one country had a programme within a year and the other none in six.

For a professional, the warning signs in Lebanon were there long before 2019. A current account deficit of a fifth of output was paid for with deposits, and the banks lent most of those deposits on to the central bank and the state. Next to that, the rates paid on new deposits had to keep rising to bring the money in. In any country with a fixed currency, the figures to watch are how much of the deposits are in dollars and how much of them the banks have lent to the state, and once trouble starts, the gap between the official exchange rate and the one in the street.

[^banks]: [Al Jazeera, "Lebanon's banks reopen after two-week closure", 1 November 2019](https://www.aljazeera.com/news/2019/11/1/lebanons-banks-reopen-after-two-week-closure){:target="_blank"}
[^ponzi]: [World Bank, Lebanon Public Finance Report: Ponzi Finance?, August 2022](https://thedocs.worldbank.org/en/doc/1f1012470cef4e4e5d3080dc5ceda3c4-0280012022/lebanon-public-finance-report-ponzi-finance){:target="_blank"}
[^default]: [Al Jazeera, "Lebanon will default on its debt for the first time ever", 7 March 2020](https://www.aljazeera.com/economy/2020/03/07/lebanon-will-default-on-its-debt-for-the-first-time-ever/){:target="_blank"}
[^devalue]: [Al Jazeera, "Lebanon devalues official exchange rate by 90 percent", 1 February 2023](https://www.aljazeera.com/economy/2023/2/1/lebanon-devalues-official-exchange-rate-by-90-percent){:target="_blank"}
[^wb2021]: [World Bank, "Lebanon Sinking into One of the Most Severe Global Crises Episodes, amidst Deliberate Inaction", press release on the Lebanon Economic Monitor of Spring 2021](https://www.worldbank.org/en/news/press-release/2021/05/01/lebanon-sinking-into-one-of-the-most-severe-global-crises-episodes){:target="_blank"}
[^imf2022]: [IMF, "IMF Reaches Staff-Level Agreement on Economic Policies with Lebanon for a Four-Year Extended Fund Facility", press release 22/108, 7 April 2022](https://www.imf.org/en/news/articles/2022/04/07/pr22108-imf-reaches-agreement-on-economic-policies-with-lebanon-for-a-four-year-fund-facility){:target="_blank"}
[^imfsl]: [IMF, "IMF Executive Board Approves US$3 Billion Under the New Extended Fund Facility (EFF) Arrangement for Sri Lanka", press release 23/79, 20 March 2023](https://www.imf.org/en/news/articles/2023/03/20/pr2379-imf-executive-board-approves-under-the-new-eff-arrangement-for-sri-lanka){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for every series: the current account balance and government debt of Lebanon from 2000 to 2019, its official exchange rate and inflation from 2015 to 2025, its real GDP from 2010 to 2024, and the real GDP and inflation of Sri Lanka from 2021 to 2025. The events come from the sources listed above.

**How the series is built:** the exchange rate is the yearly average of the official rate, in pounds per US dollar, not the rate in the street. Inflation is the change in the average level of consumer prices over each year. Real GDP is total output at constant prices, not output per person. The current account balance and government debt are shares of each year's GDP.

**What I did to it:** I set real GDP to 100 in 2018, the last year before the crisis, and turned the inflation rates into the purchasing power of 100 pounds at the average prices of 2018. For the comparison with Sri Lanka I counted years from the last year before each crisis, 2018 for Lebanon and 2021 for Sri Lanka, and kept five years of each. The current account and debt end in 2019, because from 2020 their dollar parts are converted at an official rate the pound no longer traded at, which makes them misleading.

**Limits:** the data has no market exchange rate for the pound and no series of bank deposits, which carry most of the story. Real GDP for 2025 is not in the data yet. Lebanon's statistics during the crisis are estimates, and the share of the economy that ran in cash dollars makes output and prices harder to measure than usual. Sri Lanka and Lebanon differ in far more than the way they handled their debt.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Wissam Harake and Kamel Braham, [Lebanon Public Finance Report: Ponzi Finance?](https://thedocs.worldbank.org/en/doc/1f1012470cef4e4e5d3080dc5ceda3c4-0280012022/lebanon-public-finance-report-ponzi-finance){:target="_blank"} (World Bank, 2022), on how the deposits paid for the state and the central bank. Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen, "[The Global Macro Database: A New International Macroeconomic Dataset](https://doi.org/10.3386/w33714){:target="_blank"}" (NBER Working Paper 33714, 2025), on how the yearly series used here are put together.

{% include ft-charts-script.html %}
