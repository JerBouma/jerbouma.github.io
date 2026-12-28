---
title: "Mitterrand's 1983 U-Turn: When France Chose the Franc"
seo_title: "Mitterrand's U-Turn of 1983: France's Turn to Austerity"
date: 2036-03-11 15:00:00 +0100
last_modified_at: 2036-03-11
permalink: /articles/mitterrand-u-turn-1983
excerpt: "In 1981 France elected a government that spent its way out of unemployment while its neighbours tightened. Within two years the franc had lost about a fifth against the D-mark, and in March 1983 Mitterrand chose austerity to keep it in Europe's exchange rate system."
description: "Mitterrand's U-turn of 1983 in data: how France's 1981 expansion led to deficits and three devaluations, and why the government reversed course to stay in the EMS."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "François Mitterrand won the presidency in 1981 on a promise to fight unemployment with higher wages, more public spending and the state in charge of the big banks and factories. Less than two years later his government faced a choice between that programme and its place in Europe."
cover:
  image: /assets/images/articles/mitterrand-u-turn-1983/cover.jpg
  alt: "Black-and-white photograph of François Mitterrand speaking at a lectern with several microphones during the 1981 presidential campaign, his right hand raised, in a checked jacket and tie against a dark curtain."
  credit: "Meeting de François Mitterrand à Caen, 7 April 1981, photo by Jacques Paillette, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Meeting_Fran%C3%A7ois_MITTERRAND_Caen_1981.jpg"
  position: "50% 35%"
  creator: "Jacques Paillette"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On 10 May 1981 François Mitterrand was elected president of France, the first man of the left to hold the office under the Fifth Republic. A month later his Socialist Party won a majority of its own in parliament, and the government of Pierre Mauroy, with four Communist ministers in it, set out to do what it had promised. It raised the minimum wage, family allowances and the lowest pensions, hired for the public sector, cut the working week to 39 hours, added a fifth week of paid holiday, lowered the retirement age to 60 and nationalised five large industrial groups and the big banks that were still in private hands.[^citeco]

Why did the same president, less than two years later, freeze wages, raise taxes and limit how much money his citizens could take on holiday? France had expanded on its own, at a time when its trading partners were fighting inflation with high interest rates. Much of the extra spending went on imports, the country ran up a deficit with the rest of the world, and the franc kept falling against the D-mark inside the European Monetary System. In March 1983 Mitterrand had to choose between his programme and the system, and he chose the system. I follow the episode in the yearly output, current account, inflation and unemployment of the Global Macro Database, the daily exchange rates of the Bank for International Settlements and the bond yields of the OECD, from 1978 to 1988, and set it next to Greece in 2015.

## France Grew While Its Neighbours Shrank

The plan was a familiar one. Unemployment had been rising since the oil shock of 1973, when the price of oil quadrupled in a few months, and the new government wanted to push demand up so that firms would hire again. The timing worked against it. In Washington Paul Volcker's Federal Reserve was holding interest rates near 20% to break American inflation, and in Bonn the government and the Bundesbank were tightening as well. Its largest customers were heading into recession:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1977-01-01", end_date="1988-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["France", "Germany", "United States"])
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["France", "Germany"])
gdp.index = gdp.index.astype(str)
current_account.index = current_account.index.astype(str)

# the yearly change in real GDP
growth = gdp.pct_change().loc["1978":"1988"]
current_account = current_account.loc["1978":"1988"]
```
{% endcapture %}
{% include ft-chart.html id="mit-growth" src="/assets/data/article-charts.json" label="Real GDP growth of France, Germany and the United States and the current account of France and Germany as a share of GDP, yearly from 1978 to 1988" code=code_growth mcp="According to the Global Macro Database, what was the yearly real GDP growth of France, Germany and the United States from 1978 to 1988, and the current account balance of France and Germany as a share of GDP in the same years?" %}

**In 1982 the French economy grew by about 2.4%, while West Germany's and America's shrank.**

For a year that looked like a success. Much of the extra money went abroad, however. French households spent their higher wages and benefits on goods that were partly made in Germany, Italy and Japan, while French exporters found fewer buyers in countries that were cutting back. By 1982 France paid the rest of the world about 3% of its output more than it earned from it, while Germany moved into a surplus. A deficit like that has to be paid for by borrowing abroad or by selling the central bank's reserves of foreign currency, and France did both.

## The Franc Was Devalued Three Times in Eighteen Months

France had been a member of the European Monetary System since its start in 1979. Each currency had a central rate against the others and could only move a little either side of it, and a country that could not hold its rate had to ask the other members for a new one. How that system worked from 1979 to the euro is the subject of [the article on the European Monetary System](/articles/european-monetary-system-1979). For France under Mitterrand, the rate that mattered was the one against the D-mark, and it moved in steps:

{% capture code_franc %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="1984-12-31")

dollar = economics.get_exchange_rates(countries=["France", "Germany"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# both are given in euros per dollar at the fixed rates of 1999;
# 6.55957 francs and 1.95583 D-marks per euro turn them back into francs per D-mark
francs_per_mark = (dollar["France"] * 6.55957 / (dollar["Germany"] * 1.95583)).dropna()
```
{% endcapture %}
{% include ft-chart.html id="mit-franc" src="/assets/data/article-charts.json" label="French francs per D-mark, daily from January 1980 to December 1984" code=code_franc mcp="Using the daily BIS exchange rates against the US dollar for France and Germany, converted back at 6.55957 francs and 1.95583 D-marks per euro, how many French francs did a D-mark cost on 8 May 1981, on 22 March 1983 and on 31 December 1984?" %}

**A D-mark cost about 2.37 francs on the last trading day before the election and about 3.00 after the devaluation of March 1983, so in less than two years the franc lost about a fifth of its value against the German currency.**

The first devaluation came in October 1981, the second in June 1982.[^hansard] Each one made French goods cheaper abroad for a while, but with prices in France rising by more than 10% a year and wages following prices automatically, the advantage was gone within months. So the second devaluation came with a freeze of prices and wages until the end of October 1982, under a law that also prepared the end of the automatic link between pay and prices.[^freeze] Jacques Delors, the finance minister, called for a pause in the reforms. The direction had started to change in the summer of 1982, well before the moment that gave the U-turn its name.[^fulla]

## Mitterrand Chose Europe Over His Programme

The third crisis came in March 1983. The left lost badly in the local elections in the middle of the month, the franc was again at the bottom of its band, and the reserves to defend it were running low. For more than a week Mitterrand weighed two options. One group of ministers and advisers wanted to leave the system, let the franc float and protect French industry from imports, so that the programme of 1981 could go on. Delors and Mauroy argued that a floating franc would fall far, that interest rates would have to rise even further to stop it, and that France would lose its place next to Germany at the centre of the European Community.

Mitterrand chose to stay. At a meeting of the finance ministers in Brussels the D-mark was revalued and the franc devalued, which together moved the franc about 8% against the D-mark, the smallest of the three steps. Four days later, on 25 March, the government announced its austerity plan. It was meant to take about 65 billion francs out of domestic demand in 1983, through a compulsory loan to the state from better-off taxpayers of a tenth of their income tax, an extra levy on incomes for the social security system and a limit on the foreign currency a French tourist could take abroad, kept track of in a small booklet, the *carnet de change*.[^rigueur] [^slate]

The decision is remembered as the *tournant de la rigueur*, the turn to austerity. The government stayed on its new course and Mauroy stayed in office until July 1984, when Laurent Fabius replaced him and the Communist ministers left.

## Inflation Came Down, Unemployment Did Not

The point of the new course was to bring French inflation down to German levels, so that the franc would no longer need to be devalued. That part worked, slowly. Inflation is the yearly change in the average level of consumer prices, and the unemployment rate the share of the workforce without a job and looking for one:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["France"], period="yearly")
unemployment = economics.get_unemployment_rate(countries=["France"], gmdb_source=True)
inflation.index = inflation.index.astype(str)
unemployment.index = unemployment.index.astype(str)

france = pd.DataFrame({"Inflation": inflation["France"], "Unemployment": unemployment["France"]})
to_1988 = france.loc["1978":"1988"]
to_2025 = france.loc["1978":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mit-prices" src="/assets/data/article-charts.json" label="Consumer price inflation and the unemployment rate in France, yearly, 1978 to 1988 and 1978 to 2025" code=code_prices mcp="According to the Global Macro Database, what were consumer price inflation and the unemployment rate in France in each year from 1978 to 2025?" %}

**French inflation fell from more than 13% in 1980 and 1981 to below 3% by 1986, while unemployment rose to about 9% of the workforce.**

The new policy had a name of its own, competitive disinflation. Wages were no longer raised in line with prices, public companies lost much of their state support and the franc was held steady against the D-mark, so that French costs would slowly fall behind those of its neighbours. A note of caution is due here. Inflation also fell in Britain and the United States in the same years, and oil became far cheaper in 1986, so the turn of 1983 was not the only reason. The data shows the timing, not how much of it came from the policy.

The cost was a decade of high unemployment. Firms that had to compete with a strong franc cut jobs, and it took until the end of the 1980s before unemployment came down at all. In 2025 French consumer prices rose 0.9%, and 7.6% of the workforce was unemployed.

## Then and Now: Greece Turned in Six Months

Greece went through the same choice in 2015, inside a far tighter system. The left-wing Syriza party of Alexis Tsipras won the election of January 2015 on a promise to end the austerity of the rescue programmes that Greece had lived under since 2010. In a currency union there is no rate to devalue, so the pressure showed up in the price at which the country could borrow and in the money leaving its banks. By the end of June the banks were closed and withdrawals limited, and in a referendum on 5 July the voters rejected the terms of the lenders. A week later Tsipras accepted harsher terms than the ones they had rejected, in return for a third rescue programme.[^summit] Counted from the month of each election, the extra yield that lenders asked on ten-year government bonds above Germany's:

{% capture code_greece %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

france = Economics(start_date="1981-01-01", end_date="1984-12-31")
greece = Economics(start_date="2014-12-01", end_date="2018-12-31")

france_rates = france.get_long_term_interest_rate(countries=["France", "Germany"], period="monthly")
greece_rates = greece.get_long_term_interest_rate(countries=["Greece", "Germany"], period="monthly")
france_rates.index = france_rates.index.astype(str)
greece_rates.index = greece_rates.index.astype(str)

# the ten-year yield minus Germany's, 36 months from the month of each election
france_gap = (france_rates["France"] - france_rates["Germany"]).loc["1981-05":"1984-05"]
greece_gap = (greece_rates["Greece"] - greece_rates["Germany"]).loc["2015-01":"2018-01"]
gaps = pd.DataFrame({"France from May 1981": france_gap.values, "Greece from January 2015": greece_gap.values}, index=range(37))
```
{% endcapture %}
{% include ft-chart.html id="mit-greece" src="/assets/data/article-charts.json" label="Ten-year government bond yield of France from May 1981 and of Greece from January 2015 minus Germany's, by months from the election, 36 months" code=code_greece mcp="According to the OECD, what was the ten-year government bond yield of France minus that of Germany in each month from May 1981 to May 1984, and of Greece minus Germany from January 2015 to January 2018?" %}

**In the three months after the election the Greek gap widened from about 9 to about 12 percentage points, while the French gap stayed between about 6 and 7.5 points all the way to March 1983.**

France paid for its doubt slowly, with a franc that fell in steps and reserves that ran down, and its bond market hardly showed it. Greece had no currency of its own to absorb the pressure, so its bond market and its banks took all of it, and the government turned in half a year instead of two. In both cases the gap narrowed in the years after the turn.

For a professional, the episode shows what a fixed exchange rate asks of a government that wants to spend more than its neighbours. Next to the exchange rate against the anchor currency, I would watch the current account, the central bank's reserves and the gap in bond yields with the anchor country: they show the strain long before a government admits it.

[^citeco]: [Cité de l'économie (Citéco), "France's left-wing economic policy and the subsequent austerity turn, 1981 to 1983"](https://www.citeco.fr/10000-years-history-economics/contemporary-world/frances-left-wing-economic-policy-and-the-subsequent-austerity-turn){:target="_blank"}
[^hansard]: [House of Commons, written answer on the realignments of the exchange rate mechanism, 19 May 1992 (Hansard)](https://api.parliament.uk/historic-hansard/written-answers/1992/may/19/exchange-rates){:target="_blank"}
[^freeze]: [Conseil constitutionnel, decision 82-143 DC of 30 July 1982 on the law on prices and incomes](https://www.conseil-constitutionnel.fr/decision/1982/82143DC.htm){:target="_blank"}
[^fulla]: [Mathieu Fulla, "The Neoliberal Turn that Never Was: Breaking with the Standard Narrative of Mitterrand's tournant de la rigueur", Contemporary European History, 2023](https://www.cambridge.org/core/journals/contemporary-european-history/article/neoliberal-turn-that-never-was-breaking-with-the-standard-narrative-of-mitterrands-tournant-de-la-rigueur/3778A0634A1F77EBC344DDB6D08227CC){:target="_blank"}
[^rigueur]: [Encyclopædia Universalis, "23-31 mars 1983: mise en place du plan de rigueur"](https://www.universalis.fr/evenement/23-31-mars-1983-mise-en-place-du-plan-de-rigueur/){:target="_blank"}
[^slate]: [Slate.fr, "En 2015, la Grèce contrôle ses capitaux. En 1983, la France contrôlait les changes"](https://www.slate.fr/story/103665/2015-grece-capitaux-1983-france-controlait-changes){:target="_blank"}
[^summit]: [Council of the European Union, Euro Summit of 12 July 2015 on Greece](https://www.consilium.europa.eu/en/meetings/euro-summit/2015/07/12/){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for real GDP, the current account, consumer price inflation and unemployment, 1978 to 2025; the Bank for International Settlements for the daily exchange rates of the franc and the D-mark against the US dollar, 1980 to 1984; the OECD for the monthly ten-year government bond yields of France, Greece and Germany, 1981 to 1984 and 2015 to 2018. The events come from the sources listed above.

**How the series is built:** real GDP is total output at constant prices and the current account a share of output in the same year, both for West Germany until 1990. The Bank for International Settlements gives the franc and the D-mark in euros per dollar, converted at the fixed rates of 1999. The unemployment rate of the database follows the OECD from 1983 and an older series before, which runs at a higher level, so the older part is drawn as a separate, dashed line. The bond yields are monthly averages.

**What I did to it:** I turned the yearly level of real GDP into its yearly change. I multiplied the two exchange rates back by 6.55957 francs and 1.95583 D-marks per euro and divided them to get the franc price of a D-mark. For the comparison with Greece I took each country's ten-year yield minus Germany's in the same month and counted the months from the election, May 1981 for France and January 2015 for Greece. There is no Greek yield for July 2015, so that month is a gap.

**Limits:** the yearly figures hide the timing within each year, so the effect of the measures of June 1982 and March 1983 is spread over two years in the charts. The bond yield gap of France in 1981 to 1983 says less about the doubt in the franc than the Greek gap does about Greece, because French capital controls kept much of the pressure out of the bond market and the franc could still be devalued.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Sachs and Charles Wyplosz, "[The Economic Consequences of President Mitterrand](https://doi.org/10.2307/1344584){:target="_blank"}" (Economic Policy, 1986), the classic account of the expansion and why it ran into the external constraint. Mathieu Fulla, "[The Neoliberal Turn that Never Was](https://www.cambridge.org/core/journals/contemporary-european-history/article/neoliberal-turn-that-never-was-breaking-with-the-standard-narrative-of-mitterrands-tournant-de-la-rigueur/3778A0634A1F77EBC344DDB6D08227CC){:target="_blank"}" (Contemporary European History, 2023), on why the turn of 1983 was neither as sudden nor as liberal as it is usually told.

{% include ft-charts-script.html %}
