---
title: "South Africa's 1985 Debt Standstill: When the Banks Left"
seo_title: "South Africa 1985 Debt Crisis: The Debt Standstill Explained"
date: 2038-06-01 15:00:00 +0200
last_modified_at: 2038-06-01
permalink: /articles/south-africa-debt-standstill-1985
excerpt: "In the summer of 1985 foreign banks stopped renewing their loans to South Africa, the rand lost a third of its value in six weeks and on 1 September the government froze repayments on about $14 billion of debt."
description: "South Africa's 1985 debt crisis explained: the state of emergency, the Rubicon speech, the rand's fall, the debt standstill of 1 September 1985 and what it cost."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The government of South Africa owed foreign banks little of its own. Its banks and companies owed them a great deal, most of it due within a year, and in 1985 the lenders decided apartheid was a risk they no longer wanted."
cover:
  image: /assets/images/articles/south-africa-debt-standstill-1985/cover.jpg
  alt: "Colour photograph of central Johannesburg in 1988 seen from above: office towers and blocks of flats in the foreground, flat yellow mine dumps and suburbs behind them under a hazy sky."
  credit: "View south-southwest from the Hillbrow Tower, Johannesburg, 1988, by Hmvh, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:JSMviewSSW1988.jpg"
  position: "50% 60%"
  creator: "Hmvh"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Sunday 1 September 1985 South Africa's finance minister, Barend du Plessis, told the world that the country would stop repaying its foreign loans. The currency and stock markets had been shut since the Wednesday before, after the rand fell to a record low. The freeze covered about $14 billion of short-term debt, owed to more than 300 Western banks.[^mm]

How does a country with a small government debt end up refusing to pay its lenders? South Africa's banks and companies had borrowed abroad for short periods, and the loans were renewed as a matter of routine. When the state of emergency and a disappointing speech by the president made foreign banks decide not to renew them, there were not enough dollars in the country to pay them back. It shows how quickly short-term foreign debt can turn a political crisis into a financial one. I use the World Bank's gold prices and reserves, the daily exchange rate from the Bank for International Settlements and the Global Macro Database for output and the balance of payments, 1975 to 2025.

## Gold Stopped Paying the Bills After 1980

For most of the twentieth century South Africa paid its way in the world with gold, its largest export. In January 1980 the price of an ounce [peaked above $600](/articles/gold-peak-1980), and the country was flush with dollars. Then the price fell back:

{% capture code_gold %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1990-12-31")

prices = economics.get_commodity_prices()
gold = prices["Gold"]
```
{% endcapture %}
{% include ft-chart.html id="sad-gold" src="/assets/data/article-charts.json" label="Gold price, 1975 to 1990" code=code_gold mcp="Using the World Bank commodity price data, what was the monthly price of gold in US dollars per ounce from January 1975 to December 1990?" %}

**By 1985 gold sold for less than half of its price at the start of 1980.**

The economy shrank in 1982 and 1983, and the country bought more from the world than it sold, which had to be paid for with money from abroad. Many American banks had already stopped lending to the government itself, under pressure from campaigners at home. They lent to South African banks and companies instead, and much of it for a year or less.[^mm] As long as the loans were rolled over when they fell due, that did not matter.

## The Banks Stopped Rolling Over the Loans

The mood changed in the middle of 1985. Protests in the townships had grown for a year, and on 20 July the government declared a state of emergency in 36 districts, among them the Eastern Cape and the area around Johannesburg and Pretoria.[^emergency] Foreign banks began to refuse to renew their loans when they fell due. Many expected President P.W. Botha to announce real reform at a party congress in Durban on 15 August, in what became known as the Rubicon speech. He offered little and rejected the calls from abroad to end apartheid.[^rubicon] The rand had been falling for two years, since the dollar was strong and gold weak, and now it dropped fast:

{% capture code_rand %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1983-01-01", end_date="2025-12-31")

rand = economics.get_exchange_rates(countries=["South Africa"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="sad-rand" src="/assets/data/article-charts.json" label="South African rand per US dollar" code=code_rand mcp="Using the BIS exchange rates, how many South African rand did a US dollar cost each day from July 1984 to December 1986, and at the end of each month up to December 2025?" %}

**From the state of emergency to the end of August the rand lost a third of its value against the dollar.**

Every loan that was not renewed had to be paid back in dollars, and every South African company that owed dollars tried to buy them at the same time. After 27 August the government closed the currency market and the Johannesburg Stock Exchange. On the Sunday after it announced the standstill, and brought back the financial rand, a separate and cheaper exchange rate for foreigners selling South African shares, so that they could not take their money out at the ordinary rate either.[^dekock]

The rand never went back. At the end of 1985 a dollar cost close to three rand, against about one at the start of 1983, and on 31 December 2025 it cost about 16.5.

## A Country That Had to Export Its Capital

The freeze was meant to last four months. It did not solve the problem, since the banks still wanted their money and would not lend new money. In February 1986 the creditors agreed with the government, through the Swiss mediator Fritz Leutwiler, to extend most of the loans, as long as South Africa paid back a small share of them every year.[^mm] Further rounds followed into the early 1990s. Mexico and much of [Latin America had been through the same in 1982](/articles/latin-american-debt-crisis-1982), when foreign banks stopped lending to them.

To repay debt without new loans, a country has to sell more to the world than it buys. South Africa's current account, the balance of its trade and income with the rest of the world, flipped almost overnight:

{% capture code_payments %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1995-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["South Africa"])
reserves = economics.get_foreign_exchange_reserves(countries=["South Africa"])
debt_crisis = economics.get_sovereign_debt_crisis(countries=["South Africa"])
```
{% endcapture %}
{% include ft-chart.html id="sad-payments" src="/assets/data/article-charts.json" label="South Africa's current account and foreign reserves" code=code_payments mcp="Using the Global Macro Database and the World Bank, what were the current account balance of South Africa as a share of GDP and its foreign exchange reserves at the end of each year from 1975 to 1995, and in which years did it have a sovereign debt crisis?" %}

**From a deficit of about 2% of GDP in 1984, the current account went to a surplus of almost 4% the year after.**

The Reserve Bank and the treasury got there with high interest rates and tight budgets, which cut what firms and households bought from abroad, and the weaker rand made imports dearer too. The current account stayed in surplus for almost ten years. The governor of the Reserve Bank put it plainly in 1986: "By force of circumstances South Africa has therefore become a capital-exporting country."[^dekock] Next to that, the reserves were no help. At the end of 1985 they came to about $2 billion, a fraction of the debt that was falling due.

## Living Standards Fell for a Decade

A country that sends its savings abroad has less left to invest and spend at home. The economy barely grew in the second half of the 1980s, while the population grew quickly, and in 1986 the United States and Europe added trade sanctions to the banks' refusal to lend. Output per person shows what that meant for an ordinary South African:

{% capture code_person %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["South Africa"])
per_person.index = per_person.index.astype(str)

# 1981 = 100
rebased = per_person / per_person.loc["1981"] * 100
inflation = economics.get_inflation_rate(countries=["South Africa"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="sad-person" src="/assets/data/article-charts.json" label="Real GDP per person in South Africa, 1981 = 100" code=code_person mcp="Using the Global Macro Database, what was the real GDP per person of South Africa each year from 1975 to 2025, rebased to 1981 = 100, and what was its yearly inflation rate?" %}

**By 1993 output per person was about a quarter lower than in 1981.**

The standstill was not the only cause. The lower gold price, the unrest and the sanctions all weighed on the same years, and the data cannot separate them. In my reading the loss of foreign credit made all of it worse, because it forced the country to send savings abroad just when it needed to invest them.

It took until 2006 for output per person to pass its level of 1981 again. In 2025 it was only about 4% higher than in 1981, and below its peak of 2013.

## Then and Now: In 2015 the Rand Fell and Nothing Froze

On the evening of 9 December 2015 President Jacob Zuma fired his finance minister, Nhlanhla Nene, and named a little-known member of parliament in his place.[^nene] Nene had just turned down a plan of the board of the state airline, whose chair was close to Zuma, and the rand fell to a record low. Four days later Zuma gave the job to Pravin Gordhan, a former finance minister, instead. Set next to 1985, the fall was far smaller:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2016-12-31")

rand = economics.get_exchange_rates(countries=["South Africa"], period="daily")

# dollars per rand, first day = 100, 60 trading days
value = 1 / rand["South Africa"].dropna()
path_1985 = value.loc["1985-07-19":].iloc[:61]
path_2015 = value.loc["2015-12-09":].iloc[:61]
path_1985 = path_1985 / path_1985.iloc[0] * 100
path_2015 = path_2015 / path_2015.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="sad-then" src="/assets/data/article-charts.json" label="Value of the rand in US dollars, 1985 and 2015" code=code_then mcp="Using the BIS exchange rates, how much did the South African rand lose against the US dollar in the 60 trading days after 19 July 1985 and after 9 December 2015?" %}

**In the weeks after Nene was fired the rand lost at most about an eighth of its value, against a third in 1985.**

This time the country did not run out of dollars. The Reserve Bank held about $46 billion of reserves at the end of 2015, far more than the $2 billion of 1985. The numbers I would watch for the next shock are how much of the country's foreign debt falls due within a year and how that compares with its reserves, the gap that made 1985 a debt crisis.

[^mm]: [Ellen Hosmer, Bankrupting Apartheid, Multinational Monitor, 15 April 1986](https://multinationalmonitor.org/hyper/issues/1986/0415/hosmer.html){:target="_blank"}
[^emergency]: [South African History Online, State of Emergency 1985](https://sahistory.org.za/article/state-emergency-1985){:target="_blank"}
[^rubicon]: [South African History Online, P.W. Botha gives his Rubicon speech, 15 August 1985](https://sahistory.org.za/dated-event/south-african-president-p-w-botha-his-rubicon-speech-rejects-western-pleas-abolish){:target="_blank"}
[^dekock]: [Gerhard de Kock, The capital outflow: present situation and prospects, South African Reserve Bank Quarterly Bulletin, 1986](https://www.resbank.co.za/content/dam/sarb/publications/quarterly-bulletins/quarterly-bulletin-publications/1986/5234/03The-capital-outflow---present-situation-and-prospects.pdf){:target="_blank"}
[^nene]: [Mail & Guardian, Nhlanhla Nene removed as finance minister, 9 December 2015](https://mg.co.za/article/2015-12-09-nhlanhla-nene-removed-as-finance-minister){:target="_blank"}

### Data and method

**Source:** the World Bank's Commodity Price Data (the Pink Sheet) for the monthly price of gold, 1975 to 1990; the Bank for International Settlements for the daily price of a US dollar in rand, 1983 to 2025; the World Bank's total reserves including gold, from the IMF's International Financial Statistics, 1975 to 2015; and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the current account as a share of GDP, real GDP per person, inflation and the years of sovereign debt crises, 1975 to 2025.

**How the series is built:** gold is the monthly average London price in dollars per troy ounce. The exchange rate is the commercial rand. The financial rand of 1985 to 1995 is not in the series. Real GDP per person is in constant rand. The sovereign debt crisis years are the database's yes-or-no flags.

**What I did to it:** I rebased output per person to 1981 = 100, its peak before the crisis, and divided reserves by a thousand to show billions of dollars. For the longer tab of the exchange rate chart I kept the last daily rate of each month. For Then and Now I turned the rate into dollars per rand and set the first day of each episode to 100, 19 July 1985 (the last trading day before the state of emergency) and 9 December 2015 (the rate of that day was set before the announcement). The days without a rate while the markets were closed in 1985 are left out, not filled in.

**Limits:** the data has no series of South Africa's foreign debt by maturity or borrower, so the amounts of the standstill come from the sources cited. Yearly figures hide how fast the crisis moved within 1985. Why output per person fell for so long is my reading of the timing, not something the data proves. The figures for 2025 are early estimates.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mahavishnu Padayachee, "[South Africa's International Financial Relations, 1970-1987: History, Crisis and Transformation](https://researchspace.ukzn.ac.za/bitstream/10413/6517/1/Padayachee_Mahavishnu_1989.pdf){:target="_blank"}" (PhD thesis, University of Natal, 1989), on the loans, the IMF and the banks before and after the standstill. Gerhard de Kock's 1986 address in the sources above gives the Reserve Bank's own account of the capital outflow.

{% include ft-charts-script.html %}
