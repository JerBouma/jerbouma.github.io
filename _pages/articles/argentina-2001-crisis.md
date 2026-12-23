---
title: "Argentina's 2001 Crisis: Peg, Corralito and Default"
seo_title: "Argentina 2001 Crisis Explained: Peg, Corralito, Default"
date: 2030-05-14 15:00:00 +0200
last_modified_at: 2028-12-19
permalink: /articles/argentina-2001-crisis
excerpt: "For ten years a peso in Argentina was worth a dollar, until a run on the banks, a default and a devaluation ended it within a few weeks."
description: "Argentina's 2001 crisis explained: the one-to-one peg, the corralito and the default. The peso lost 74.5% against the dollar and output per person fell 21.7%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In December 2001 Argentines could take only a small sum a week out of their own bank accounts. Within a month the country had a new president, unpaid creditors and no peg."
cover:
  image: /assets/images/articles/argentina-2001-crisis/cover.jpg
  alt: "The stone head office of the Banco de la Nación Argentina in Buenos Aires, with tall columns and a pediment, under a clear blue sky."
  credit: "Head office of the Banco de la Nación Argentina on the Plaza de Mayo, Buenos Aires, photo by Barcex, 12 December 2005, CC BY-SA 2.5 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Buenos_Aires-2672f-Banco_de_la_Naci%C3%B3n_Argentina.jpg"
  position: "50% 40%"
  creator: "Barcex"
  license: "https://creativecommons.org/licenses/by-sa/2.5/"
---

In the first days of December 2001, Argentines could no longer freely take their own savings out of the bank. The government had limited withdrawals to $250 a week per account, to stop a run that had already taken a fifth of all deposits out of the banks that year.[^ieo] Argentines called it the corralito, the little pen. Within three weeks there were deaths in the streets, the president had resigned and a new one announced that Argentina would stop paying its foreign debt.

For ten years before that, a peso had been worth exactly one dollar by law. This is the story of how that promise ended, and of why the same weakness came back long after the peg was gone.

## One Peso for One Dollar

At the end of the 1980s Argentina had lived through a hyperinflation. In 1989 prices rose more than thirtyfold in a single year. President Carlos Menem took office in the middle of it, and in 1991 his economy minister, Domingo Cavallo, brought in the Convertibility Law. From then on the central bank had to hold a dollar of reserves for every peso of cash it issued, so it could no longer print money to pay for the government's deficits. What prices did under that rule:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

# the change in the yearly average of consumer prices
inflation = economics.get_inflation_rate(countries="Argentina", period="yearly")["Argentina"]
inflation.index = inflation.index.astype(str)

under_the_peg = inflation.loc["1992":"2005"]
before_the_peg = inflation.loc["1980":"1992"]

average_1996_2001 = inflation.loc["1996":"2001"].mean()
prices_2001_against_1998 = (1 + inflation.loc["1999":"2001"]).prod() - 1

# output per person at constant prices
output = economics.get_real_gross_domestic_product_per_capita(countries="Argentina")["Argentina"]
output.index = output.index.astype(str)
growth_1990_1998 = output.loc["1998"] / output.loc["1990"] - 1
```
{% endcapture %}
{% include ft-chart.html id="arg-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Argentina from 1992 to 2005, and from 1980 to 1992 on a logarithmic axis" code=code_inflation mcp="What was the yearly consumer price inflation rate of Argentina in the Global Macro Database in each year from 1980 to 2005?" %}

**Within a few years prices in Argentina had almost stopped rising.**

For people who had just lived through the hyperinflation that was a great relief, and the economy grew quickly through most of the 1990s. The promise that a peso was a dollar also changed what people signed. Loans, deposits and government bonds were written in dollars, since under the law there was no difference, and economists at the World Bank later concluded that the peg brought stable prices and more lending at the price of a financial system that ran on dollars.[^wb]

## A Strong Dollar and a Cheap Brazil

The peg fixed the peso against the dollar and against nothing else. In the second half of the 1990s the dollar rose against most other currencies, and the peso rose with it. Then in January 1999 Brazil, Argentina's largest trading partner, let its own currency go, and the Brazilian real lost a large part of its value within weeks. Argentine goods became expensive for Brazilians almost overnight, and Brazilian goods cheap in Argentina. What followed for the people who made and sold them:

{% capture code_squeeze %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

# the peso against trading partners, corrected for inflation, with 1996 at 100
real_rate = economics.get_real_effective_exchange_rate(countries="Argentina")["Argentina"]
real_rate.index = real_rate.index.astype(str)
real_rate_indexed = real_rate.loc["1991":"2005"] / real_rate.loc["1996"] * 100

# output per person at constant prices, with 1998 at 100
output = economics.get_real_gross_domestic_product_per_capita(countries="Argentina")["Argentina"]
output.index = output.index.astype(str)
output_indexed = output.loc["1991":"2008"] / output.loc["1998"] * 100
fall_1998_2002 = output.loc["2002"] / output.loc["1998"] - 1

unemployment = economics.get_unemployment_rate(countries="Argentina", period="yearly")["Argentina"]
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1991":"2008"]

# the Brazilian real per dollar around its devaluation
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
real = rates["Brazil"].dropna()
value_lost = 1 - real.loc["1999-01-12"] / real.loc["1999-01-29"]
```
{% endcapture %}
{% include ft-chart.html id="arg-squeeze" src="/assets/data/article-charts.json" label="Real effective exchange rate of Argentina from 1991 to 2005, and real GDP per person and the unemployment rate from 1991 to 2008" code=code_squeeze mcp="What were the real effective exchange rate, the real GDP per capita and the yearly unemployment rate of Argentina in the Global Macro Database in each year from 1991 to 2008?" %}

**Without an exchange rate to move, the adjustment came through jobs and incomes.**

A country with its own currency would have let it fall. Under the peg the only way to become cheaper again was for prices and wages to come down, and that happens slowly and painfully. The economy shrank in every year from 1999 to 2002, and by the end of those years output per person was about a fifth lower than in 1998. Argentina had been through a smaller version of this after [Mexico's devaluation of 1994 spread to other emerging markets](/articles/tequila-crisis-1994), but then growth had come back within a year. This time it stayed away for four years, and in 2002 more than one in five people who wanted to work had no job.

## Lenders and Savers Lost Faith

A long recession does to a government budget what it does anywhere: tax income falls, spending on the people out of work rises, and the government borrows to fill the gap. As the recession dragged on, the debt grew and the dollars behind the peso began to leave the country:

{% capture code_debt %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

debt_ratio = economics.get_government_debt_to_gdp_ratio(countries="Argentina")["Argentina"]
debt_ratio.index = debt_ratio.index.astype(str)
debt_ratio = debt_ratio.loc["1991":"2001"]

# revenue minus spending as a share of GDP
balance = economics.get_government_deficit_to_gdp_ratio(countries="Argentina")["Argentina"]
balance.index = balance.index.astype(str)
balance = balance.loc["1991":"2001"]

# total reserves including gold, from millions to billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries="Argentina")["Argentina"] / 1_000
reserves.index = reserves.index.astype(str)

# broad money (M3), from millions to billions of pesos
money = economics.get_money_supply(countries="Argentina")
money.index = money.index.astype(str)
broad_money = money["M3"]["Argentina"] / 1_000

together = pd.DataFrame({"Broad money": broad_money, "Reserves": reserves}).loc["1991":"2001"]
change_2001 = together.loc["2001"] / together.loc["2000"] - 1
reserves_per_peso = together["Reserves"] / together["Broad money"]
```
{% endcapture %}
{% include ft-chart.html id="arg-debt" src="/assets/data/article-charts.json" label="Government debt and budget balance of Argentina as a percentage of GDP from 1991 to 2001, and reserves next to broad money" code=code_debt mcp="What were the government debt and the government budget balance of Argentina as a share of GDP in the Global Macro Database in each year from 1991 to 2001, and what were its total reserves including gold according to the World Bank and its M3 money supply in those years?" %}

By itself the debt did not look alarming compared with that of many rich countries. What made it dangerous was the currency it was owed in. **The government owed nine-tenths of its debt in dollars while it collected its taxes in pesos.**[^lessons] At one peso per dollar that made no difference. With a weaker peso the debt would be a much larger number, and lenders knew it, so the interest Argentina had to pay climbed through 2001.

In March of that year Cavallo came back as economy minister, the man who had built the peg ten years earlier. He brought in emergency taxes, swapped maturing bonds for longer ones and promised a budget without a deficit, while the IMF twice raised the amount it lent.[^ieo] None of it stopped the savers. The reserves were there to back the cash in circulation, but the deposits in the banks were several times larger. Not every saver could be paid in dollars at the same time. Over 2001 the reserves fell by about two fifths.

## The Corralito and the End of the Peg

The last run came at the end of November 2001, when billions of dollars of deposits left the banks in three days. The government answered with the corralito on 1 December, and a few days later the IMF said it could not complete its review of Argentina's programme, so its next payment would not come.[^ieo] Mass demonstrations against the freeze on savings followed, with people banging pots and pans in the streets of Buenos Aires. On 19 December the government declared a state of emergency and Cavallo resigned, and on 20 December President Fernando de la Rúa resigned after demonstrators had been killed.

Four presidents followed him in about ten days. The second of them, Adolfo Rodríguez Saá, announced on 23 December that Argentina would stop paying its foreign debt. The fourth, Eduardo Duhalde, ended convertibility in the first week of January 2002. Once the peso could move, it did:

{% capture code_peso %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
peso = rates["Argentina"].dropna().loc["2001-01-02":"2003-12-30"]

# what a peso lost of its value in dollars, from one dollar under the peg
peak = peso.loc["2002-01-02":"2002-12-30"]
value_lost_at_peak = 1 - 1 / peak.max()
value_lost_end_2002 = 1 - 1 / peso.loc["2002-12-30"]

# consumer prices with December 2001 at 100
prices = economics.get_consumer_price_index(countries="Argentina")["Argentina"].dropna()
prices.index = prices.index.astype(str)
prices_indexed = prices.loc["2001-01":"2003-12"] / prices.loc["2001-12"] * 100
largest_month = prices.pct_change().loc["2002-01":"2002-12"].max()

# the debt ratio of 2001 at the exchange rate of the end of 2002, with 90% of it in dollars
debt_ratio = economics.get_government_debt_to_gdp_ratio(countries="Argentina")["Argentina"]
debt_ratio.index = debt_ratio.index.astype(str)
at_new_rate = debt_ratio.loc["2001"] * (0.1 + 0.9 * peso.loc["2002-12-30"])
```
{% endcapture %}
{% include ft-chart.html id="arg-peso" src="/assets/data/article-charts.json" label="Argentine pesos per US dollar from January 2001 to December 2003, and consumer prices with December 2001 at 100" code=code_peso mcp="What was the daily exchange rate of the Argentine peso against the US dollar in the BIS data from 2 January 2001 to 30 December 2003, and how did the OECD consumer price index of Argentina move from January 2001 to December 2003?" %}

**By the middle of 2002 a peso had lost three quarters of its value in dollars.**

Prices in the shops followed at a distance, and rose by about 40% during 2002. That was far less than the rise in the price of a dollar, because so many people were out of work that shops and employers could not pass the whole devaluation on. The gap made Argentina much cheaper compared with other countries. This was the fall in costs that the peg had made impossible, and it came in months instead of years.

The banks were left with the same mismatch as the government. They had taken deposits and made loans in dollars, and in February 2002 the government turned dollar loans into pesos at one for one and dollar deposits at 1.40. Borrowers were spared, savers lost a large part of their dollars, and the IMF later wrote that the measure "merely shifted the burden of the devaluation to the banking system".[^lessons] From the banks the burden moved on to the taxpayer, who paid for the bonds that compensated them.

## Recovery, and a Bill for the Creditors

Once the peso had fallen, the economy turned quickly. Exports became competitive again and imports collapsed, so Argentina sold more to the world than it bought. The debt was another matter. Most of it was in dollars, so when the peso fell, the debt measured against an economy counted in pesos about tripled. It took years to settle, for the creditors and for the country:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

debt_ratio = economics.get_government_debt_to_gdp_ratio(countries="Argentina")["Argentina"]
debt_ratio.index = debt_ratio.index.astype(str)
debt_ratio = debt_ratio.loc["1995":"2010"]

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Argentina")["Argentina"]
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1995":"2010"]

# 1 in a year in which a sovereign debt crisis started
crises = economics.get_sovereign_debt_crisis()
crises.index = crises.index.astype(str)
crises = crises.loc["1816":"2017"]
default_years = crises["Argentina"]
running_count = default_years.cumsum()

# the countries the database follows over the whole period, by number of crises
complete = crises.loc[:, crises.notna().all()]
ranking = complete.sum().sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="arg-after" src="/assets/data/article-charts.json" label="Government debt and current account balance of Argentina as a percentage of GDP from 1995 to 2010, and the running count of sovereign debt crises started from 1816 to 2017" code=code_after mcp="What were the government debt and the current account balance of Argentina as a share of GDP in the Global Macro Database in each year from 1995 to 2010, and in which years from 1816 to 2017 does its sovereign debt crisis indicator mark Argentina?" %}

Output per person grew quickly from 2003 and passed its level of 1998 in 2006. The creditors waited longer. In 2005 the government offered to swap the defaulted bonds for new ones worth far less, and most bondholders accepted.[^exchange2005] **The bondholders who accepted the offer gave up about two thirds of what they had been owed.** The rest kept their old bonds and their claims, and some of them would fight Argentina in the courts for many years.

It was not the first time. The Global Macro Database counts eleven years since 1816 in which a default or restructuring of Argentina's debt began, more than for any other country it follows over that whole period.

## Then and Now: A Floating Peso Did Not Protect the Debt in 2018

Seventeen years later Argentina had no peg, no limit on bank withdrawals and an exchange rate that was free to move. In 2018 the peso came under heavy pressure all the same. In June the IMF approved a loan of $50 billion, which it later called "the largest stand-by arrangement in the Fund's history".[^imf2018] What the peso and the debt did around it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
peso = rates["Argentina"].dropna()

# what a peso lost of its value in dollars
lost_in_2018 = 1 - peso.loc["2017-12-29"] / peso.loc["2018-12-28"]
lost_to_2020 = 1 - peso.loc["2017-12-29"] / peso.loc["2020-12-30"]

peso = peso.loc["2018-01-02":"2020-12-30"]

debt_ratio = economics.get_government_debt_to_gdp_ratio(countries="Argentina")["Argentina"]
debt_ratio.index = debt_ratio.index.astype(str)
debt_ratio = debt_ratio.loc["2015":"2020"]

# where the peso stands: the same series up to December 2025, the last close of each month
import pandas as pd

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = pd.to_datetime(rates.index.astype(str))
peso_to_2025 = rates["Argentina"].dropna().loc["2001-01-01":"2025-12-31"].resample("ME").last()
peso_to_2025.index = peso_to_2025.index.strftime("%Y-%m")
```
{% endcapture %}
{% include ft-chart.html id="arg-then-now" src="/assets/data/article-charts.json" label="Argentine pesos per US dollar from January 2018 to December 2020 and from 2001 to December 2025, and government debt as a percentage of GDP from 2015 to 2020" code=code_then_now mcp="What was the daily exchange rate of the Argentine peso against the US dollar in the BIS data from 2 January 2018 to 30 December 2020, what was it at the end of each month from January 2001 to December 2025, and what was the government debt of Argentina as a share of GDP in the Global Macro Database in each year from 2015 to 2020?" %}

**In 2018 a peso lost half its value in dollars and the government's debt rose by half against the size of the economy.**

A budget deficit alone could not raise the debt that much in a single year. The IMF's own look back at the programme describes an exchange rate that "continued to depreciate, increasing inflation and the peso value of public debt".[^imf2021] The programme went off track in August 2019, and in 2020 the government restructured its foreign bonds once more. My reading is that the currency of the debt mattered more in both episodes than the exchange rate regime, though two crises in one country can't settle that.

The fall did not stop there. In December 2023, days after Javier Milei became president, his new economy minister announced a package that more than doubled the official price of a dollar overnight.[^imf2023] In December 2025 a dollar cost about 1,460 pesos. For a government that borrows in a currency it does not print, I would therefore look at its debt at more than one exchange rate. Next to that, I would compare the reserves with the deposits that can leave. In December 2001 that told far more than comparing them with the cash in circulation.

[^wb]: [Augusto de la Torre, Eduardo Levy Yeyati and Sergio Schmukler, Living and Dying with Hard Pegs, World Bank, 2003](https://ideas.repec.org/p/wbk/wbrwps/2980.html){:target="_blank"}
[^ieo]: [Independent Evaluation Office of the IMF, The IMF and Argentina, 1991-2001, 2004](https://www.imf.org/external/np/ieo/2004/arg/eng/pdf/report.pdf){:target="_blank"}
[^lessons]: [International Monetary Fund, Lessons from the Crisis in Argentina, 2003](https://www.imf.org/external/np/pdr/lessons/100803.pdf){:target="_blank"}
[^exchange2005]: [Ministry of Economy of Argentina, results of the debt exchange, 18 March 2005](https://www.argentina.gob.ar/sites/default/files/mfin_180305_anuncio_resultados.pdf){:target="_blank"}
[^imf2018]: [International Monetary Fund, approval of the stand-by arrangement, 20 June 2018](https://www.imf.org/en/News/Articles/2018/06/20/pr18245-argentina-imf-executive-board-approves-us50-billion-stand-by-arrangement){:target="_blank"}
[^imf2021]: [International Monetary Fund, ex-post evaluation of the 2018 arrangement, 22 December 2021](https://www.imf.org/en/News/Articles/2021/12/22/pr21401-argentina){:target="_blank"}
[^imf2023]: [International Monetary Fund, statement on Argentina, 12 December 2023](https://www.imf.org/en/News/Articles/2023/12/12/pr23441-imf-spokesperson-statement-on-argentina){:target="_blank"}


### Data and method

**Source:** yearly inflation, real GDP per person, unemployment, the real effective exchange rate, government debt and the budget balance, the current account, the money supply and the sovereign debt crisis indicator from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1816 to 2020; the daily US dollar exchange rates of the Bank for International Settlements for Argentina and Brazil, 1999 to 2025; the World Bank's total reserves including gold, 1991 to 2001; and the OECD's monthly consumer price index for Argentina, 2001 to 2003.

**How the series is built:** the exchange rate is the number of pesos a dollar buys on each day. Inflation is the change in the yearly average of consumer prices, and output is GDP per person at constant prices. Debt, reserves and broad money are levels at the end of the year. The sovereign debt crisis indicator is 1 in a year in which a default or restructuring started and 0 otherwise.

**What I did to it:** I turned the exchange rate into the dollar value of a peso to measure what it lost. I rebased the real effective exchange rate to 1996, output per person to 1998 and consumer prices to December 2001. For the peso from 2001 to 2025 I kept the last daily rate of each month, which was 1,459.42 pesos per dollar on 30 December 2025. Reserves and broad money are converted from millions to billions. For the check on the debt ratio I multiplied nine-tenths of the 2001 ratio by the exchange rate of 30 December 2002 and left the rest in pesos. The count of crises per country uses only the countries with a figure in every year from 1816 to 2017.

**Limits:** the daily exchange rate has no figures between 9 January and 12 February 2002, so the first weeks after the peg are missing. The database's debt ratio differs from the one the IMF used at the time, which was 63% of GDP at the end of 2001 and about 135% a year later. The yearly averages hide the worst months of 2002. The share of debt in foreign currency, the deposit figures, the dates and the terms of the debt exchanges come from the sources in the notes and not from the series, and the exchange rate from 2019 to 2025 is the official one, which for long stretches sat below the rates Argentines paid in parallel markets.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Independent Evaluation Office of the IMF, "[The IMF and Argentina, 1991-2001](https://www.imf.org/external/np/ieo/2004/arg/eng/pdf/report.pdf){:target="_blank"}" (2004), with a day-by-day chronology of 2001 and 2002. International Monetary Fund, "[Lessons from the Crisis in Argentina](https://www.imf.org/external/np/pdr/lessons/100803.pdf){:target="_blank"}" (Policy Development and Review Department, 8 October 2003), on the build-up of debt in dollars under the currency board. Augusto de la Torre, Eduardo Levy Yeyati and Sergio Schmukler, "[Living and Dying with Hard Pegs: The Rise and Fall of Argentina's Currency Board](https://ideas.repec.org/p/wbk/wbrwps/2980.html){:target="_blank"}" (World Bank Policy Research Working Paper 2980, 2003), which argues that the advantages of hard pegs have been overstated.

{% include ft-charts-script.html %}
