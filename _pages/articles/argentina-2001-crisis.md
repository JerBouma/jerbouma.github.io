---
title: "Argentina's 2001 Crisis: Peg, Corralito and Default"
seo_title: "Argentina 2001 Crisis Explained: Peg, Corralito, Default"
date: 2027-12-21 15:00:00 +0100
last_modified_at: 2027-12-21
permalink: /articles/argentina-2001-crisis
excerpt: "On 23 December 2001 Argentina stopped paying its debt, and two weeks later the peg of one peso to one dollar was gone. By 26 June 2002 a peso had lost 74.5% of its dollar value and output per person was 21.7% below 1998."
description: "Argentina's 2001 crisis explained: the one-to-one peg, the corralito and the default. The peso lost 74.5% against the dollar and output per person fell 21.7%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The peg had ended a hyperinflation and held for more than ten years. It left Argentina with debts in dollars, an income in pesos and no exchange rate to adjust with."
key_points:
  - "A dollar cost one peso from April 1991 to January 2002 and 3.92 pesos on 26 June 2002, so a peso lost 74.5% of its dollar value in under six months."
  - "Output per person fell 21.7% between 1998 and 2002 and unemployment rose to 22.5% from 14.8%, while consumer prices fell only 2.3% in the three years to 2001."
  - "Government debt went to 147.2% of GDP in 2002 from 48.0% in 2001, and the exchange of 2005 turned $102.6 billion of claims into $35.3 billion of new bonds, with 76.15% of the eligible debt tendered."
cover:
  image: /assets/images/articles/argentina-2001-crisis/cover.jpg
  alt: "The stone head office of the Banco de la Nación Argentina in Buenos Aires, with tall columns and a pediment, under a clear blue sky."
  credit: "Head office of the Banco de la Nación Argentina on the Plaza de Mayo, Buenos Aires, photo by Barcex, 12 December 2005, CC BY-SA 2.5 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Buenos_Aires-2672f-Banco_de_la_Naci%C3%B3n_Argentina.jpg"
  position: "50% 40%"
  creator: "Barcex"
  license: "https://creativecommons.org/licenses/by-sa/2.5/"
---

On 23 December 2001 Adolfo Rodríguez Saá, elected president by Argentina's Congress that same day, announced that the country would stop paying its foreign debt. Two weeks later the law that had kept one peso equal to one dollar since April 1991 was no longer in force. On 26 June 2002 a dollar cost 3.92 pesos, which means a peso had lost 74.5% of its dollar value.

How does a peg that ended a hyperinflation end in a default and a freeze on bank deposits? The peso was tied to a dollar that kept rising while Brazil, Argentina's largest trading partner, let its own currency fall. With the exchange rate fixed, the only way left to become cheaper was lower prices and wages, and that came as four years of recession. Tax revenue fell with it, the debt was almost entirely in foreign currency, and depositors who could see where this was going took their money out of the banks. A fixed exchange rate moves the adjustment from the currency to output and jobs, and debts in a foreign currency make leaving the peg expensive. I follow the episode from 1980 to 2010 with the yearly series of the Global Macro Database, the daily exchange rates of the Bank for International Settlements, the World Bank's reserve figures and the OECD's consumer prices, and I take the dates and decisions from the evaluation of the International Monetary Fund's own watchdog.

## The Peg Took Inflation From 3,079% to Below 1%

The peg was the answer to a problem that was worse than a recession. Yearly inflation under the peg, and the decade before it in the second tab:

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

Consumer prices rose 3,079% in 1989 and another 2,314% in 1990. On 27 March 1991 Congress approved the Convertibility Law, which fixed the currency at 10,000 australes per dollar and, from January 1992, at one new peso per dollar. The central bank had to hold a dollar of reserves for every peso of cash it issued, so it could no longer print money to cover the government's deficit.

**Inflation was 3,079% in 1989, 24.9% in 1992 and 0.2% in 1996.** Over the six years from 1996 to 2001 it averaged minus 0.1%. Output per person grew 39.8% between 1990 and 1998.

The promise that a peso was a dollar also changed what people signed. Augusto de la Torre, Eduardo Levy Yeyati and Sergio Schmukler [conclude](https://ideas.repec.org/p/wbk/wbrwps/2980.html){:target="_blank"} that the currency board "did provide nominal stability and boosted financial intermediation, at the cost of endogenous financial dollarization". Loans, deposits and government bonds were written in dollars, because under the law there was no difference.

## With a Fixed Peso, Output per Person Fell 21.7%

The peg fixed the peso against the dollar and against nothing else. The real exchange rate, with output per person and unemployment in the other tabs:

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

The real effective exchange rate measures the peso against the currencies of Argentina's trading partners, weighted by trade and corrected for the difference in inflation. In 2001 it was 22.3% above its level of 1996, so Argentine goods had become that much more expensive abroad without the peso moving against the dollar at all.

Part of that was the dollar, which strengthened against the euro in those years. Next to that, Brazil devalued on 13 January 1999. A dollar cost 1.21 reais on 12 January and 2.07 on 29 January. The real lost 41.5% of its dollar value in 17 days, and with it 41.5% of its value in pesos.

A country with its own exchange rate would have let the currency fall. Under the peg the same correction had to come from lower prices and wages, and consumer prices fell only 2.3% between 1998 and 2001. **Output per person fell in each of the four years from 1999 to 2002, by 21.7% in total, and unemployment went to 22.5% in 2002 from 14.8% in 1998.**

Argentina had been through a smaller version before. After [Mexico's devaluation of December 1994 spread to other emerging markets](/articles/tequila-crisis-1994), output per person fell 4.1% in 1995 and unemployment reached 18.9%. That time growth was back in 1996. After 1998 it stayed away for four years.

## Nine-Tenths of the Debt Was in Foreign Currency

A recession of four years does to a budget what it does anywhere. Government debt and the budget balance up to 2001, with the reserves next to the money in the banks in the third tab:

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

Debt went to 48.0% of GDP in 2001 from 34.2% in 1998, and the deficit to 5.4% of GDP from 1.8%. Neither number looks alarming by itself. The IMF's own [review of the crisis](https://www.imf.org/external/np/pdr/lessons/100803.pdf){:target="_blank"} gives the figure that does. By the late 1990s it counts "ninety percent of the public debt denominated in foreign currency". **Nine-tenths of the debt was owed in dollars by a government that collected its taxes in pesos.** At one peso per dollar that made no difference. At any other rate the debt ratio would be a different number, and the spreads on Argentine bonds rose sharply in the third quarter of 2001.

The IMF lent more as the markets lent less. The arrangement of March 2000 was raised to about $14 billion in January 2001, as part of a [package of $39.7 billion](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr0103){:target="_blank"} from official and private lenders, and to [$21.57 billion](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr0137){:target="_blank"} in September. In June the government exchanged $30 billion of bonds for longer ones, the 'mega-swap', which lowered the payments of the first years and raised the ones after.

Depositors did their own arithmetic. The currency board held dollars against the cash in circulation, and the deposits at banks were several times larger than that. At the end of 2000 the reserves came to 31 cents for every peso of broad money, which is cash plus deposits. During 2001 broad money fell 24.7% and the reserves 42.1%, to $14.6 billion from $25.2 billion.

The Independent Evaluation Office of the IMF counts more than $3.6 billion of deposits lost in three days at the end of November, which brought the decline since January to $15 billion, a fifth of all deposits. On 1 December 2001 the government limited withdrawals to $250 a week per account. Argentines called it the corralito, the little pen. Four days later the IMF announced that it could not complete its review, so the $1.3 billion due that month was not paid out.

## A Peso Was Worth 25.5 US Cents by June 2002

From there it took three weeks. President Fernando de la Rúa resigned on 20 December after demonstrators had died in the protests, and the default followed on 23 December. Pesos per dollar from 2001 to 2003, with consumer prices in the second tab:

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

The Convertibility Law ceased to be in effect on 6 January 2002. For five weeks there was an official rate of 1.40 pesos for trade and a free rate for everything else, and when the market reopened with one rate the daily series shows 2.02 pesos per dollar on 12 February. **On 26 June 2002 a dollar cost 3.92 pesos, so a peso bought 25.5 US cents where it had bought a dollar in December.** On 30 December it stood at 3.42.

Prices followed at a distance. In December 2002 consumer prices were 40.9% higher than a year before, and the worst month was April with 10.4%. A dollar had become 242% more expensive over the same twelve months. With a fifth of the labour force out of work there was little room to pass on the whole devaluation, and that gap is the real depreciation the peg had made impossible. The real effective exchange rate fell 56.9% in 2002.

The debt did follow the dollar. Take the 48.0% of GDP of 2001, put nine-tenths of it in dollars at 3.42 pesos, and it becomes about 152% of an unchanged GDP. The database has 147.2% for 2002. That is a rough check, since nominal GDP rose and new debt was added, but the currency of the debt explains most of the jump.

Somebody had to carry the same mismatch inside the banks, which had lent and taken deposits in dollars. On 3 February 2002 the government converted dollar loans to pesos at one for one and dollar deposits at 1.40. The IMF's review says the measure "merely shifted the burden of the devaluation to the banking system", and from there to the taxpayer, who paid for the bonds that compensated the banks.

## Output Recovered by 2006 and Creditors Took a 65.6% Cut

Once the peso had fallen, the economy turned quickly. Government debt and the current account from 1995 to 2010, and in the third tab the running count of the sovereign debt crises the database has starting in Argentina:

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

The current account went from a deficit of 4.5% of GDP in 1998 to a surplus of 8.2% in 2002, at first because imports collapsed. Output per person grew 8.0% in 2003 and by about as much in each of the next two years, and it passed its level of 1998 in 2006. Unemployment was back at 11.6% in 2005.

The creditors waited longer. The government [announced the result of its exchange offer](https://www.argentina.gob.ar/sites/default/files/mfin_180305_anuncio_resultados.pdf){:target="_blank"} on 18 March 2005. Of $81.8 billion of eligible debt, 76.15% was tendered. **Eligible debt and unpaid interest of $102.6 billion became $35.3 billion of new bonds, 65.6% less.**

The debt ratio fell to 80.3% of GDP in 2005 from 117.9% the year before. The holders of the other 23.85% kept their old bonds and their claims.

Argentina had done this before. The database marks 11 years between 1816 and 2017 in which a default or restructuring began in Argentina: 1828, 1890, 1951, 1956, 1965, 1982, 1989, 1993, 2001, 2005 and 2014. Of the 62 countries it follows over the whole period none has more, with Ecuador and Mexico next at 10 each. The count depends on how the database dates a crisis, and the note behind the chart says how.

## Then and Now: A Floating Peso Did Not Protect the Debt Ratio in 2018

Seventeen years later Argentina had a floating exchange rate and ran into the same arithmetic. Pesos per dollar from 2018 to 2020, with government debt in the second tab:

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
```
{% endcapture %}
{% include ft-chart.html id="arg-then-now" src="/assets/data/article-charts.json" label="Argentine pesos per US dollar from January 2018 to December 2020, and government debt as a percentage of GDP from 2015 to 2020" code=code_then_now mcp="What was the daily exchange rate of the Argentine peso against the US dollar in the BIS data from 2 January 2018 to 30 December 2020, and what was the government debt of Argentina as a share of GDP in the Global Macro Database in each year from 2015 to 2020?" %}

A dollar cost 18.93 pesos on 29 December 2017 and 38.15 on 28 December 2018, so a peso lost 50.4% of its dollar value in a year. **Government debt went to 85.3% of GDP in 2018 from 57.0% in 2017.** The deficit of one year can't do that. The IMF's own look back at the period [describes](https://www.imf.org/en/News/Articles/2021/12/22/pr21401-argentina){:target="_blank"} an exchange rate that "continued to depreciate, increasing inflation and the peso value of public debt".

On 20 June 2018 the IMF [approved](https://www.imf.org/en/News/Articles/2018/06/20/pr18245-argentina-imf-executive-board-approves-us50-billion-stand-by-arrangement){:target="_blank"} an arrangement of $50 billion, which it raised to $57 billion in October and later called "the largest stand-by arrangement in the Fund's history". Four of the twelve planned reviews were completed before the programme went off track in August 2019, the month in which a dollar went from 45.17 pesos on the 9th to 57.88 on the 30th.

On 31 August 2020 the government [announced](https://www.argentina.gob.ar/noticias/la-republica-argentina-anuncia-los-resultados-del-canje-de-deuda-publica-externa-bajo-ley){:target="_blank"} that it had the consents to exchange or amend 99.01% of its bonds under foreign law. By 30 December 2020 a dollar cost 84.15 pesos, and debt stood at 103.8% of GDP after a year in which the pandemic had cut output as well.

There was no peg to defend in 2018 and no freeze on deposits, and the fall in the peso was spread over three years where the one of 2002 took six months. The debt ratio made most of its move in a single year all the same. My reading is that the currency of the debt mattered more in both episodes than the exchange rate regime, though two cases from one country can't settle that.

For a government that borrows in a currency it does not issue, I would therefore read the debt ratio at more than one exchange rate. The share of the debt in foreign currency says how far the ratio moves when the currency does, and the real effective exchange rate says how far the currency may have to go. Next to that come the reserves against the deposits that can leave, which told more about December 2001 than the reserves against the cash in circulation did.


### Data and method

**Source:** yearly inflation, real GDP per person, unemployment, the real effective exchange rate, government debt and the budget balance, the current account, the money supply and the sovereign debt crisis indicator from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1816 to 2020; the daily US dollar exchange rates of the Bank for International Settlements for Argentina and Brazil, 1999 to 2020; the World Bank's total reserves including gold, 1991 to 2001; and the OECD's monthly consumer price index for Argentina, 2001 to 2003.

**How the series is built:** the exchange rate is the number of pesos a dollar buys on each day. Inflation is the change in the yearly average of consumer prices, and output is GDP per person at constant prices. Debt, reserves and broad money are levels at the end of the year. The sovereign debt crisis indicator is 1 in a year in which a default or restructuring started and 0 otherwise.

**What I did to it:** I turned the exchange rate into the dollar value of a peso to measure what it lost. I rebased the real effective exchange rate to 1996, output per person to 1998 and consumer prices to December 2001. Reserves and broad money are converted from millions to billions. For the check on the debt ratio I multiplied nine-tenths of the 2001 ratio by the exchange rate of 30 December 2002 and left the rest in pesos. The count of crises per country uses only the countries with a figure in every year from 1816 to 2017.

**Limits:** the daily exchange rate has no figures between 9 January and 12 February 2002, so the first weeks after the peg are missing. The database's debt ratio differs from the one the IMF used at the time, which was 63% of GDP at the end of 2001 and about 135% a year later. The yearly averages hide the worst months of 2002. The share of debt in foreign currency, the deposit figures, the dates and the terms of the debt exchanges come from the documents named in the text and not from the series, and the exchange rate of 2019 and 2020 is the official one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Independent Evaluation Office of the IMF, "[The IMF and Argentina, 1991-2001](https://www.imf.org/external/np/ieo/2004/arg/eng/pdf/report.pdf){:target="_blank"}" (2004), with a day-by-day chronology of 2001 and 2002. International Monetary Fund, "[Lessons from the Crisis in Argentina](https://www.imf.org/external/np/pdr/lessons/100803.pdf){:target="_blank"}" (Policy Development and Review Department, 8 October 2003), on the build-up of debt in dollars under the currency board. Augusto de la Torre, Eduardo Levy Yeyati and Sergio Schmukler, "[Living and Dying with Hard Pegs: The Rise and Fall of Argentina's Currency Board](https://ideas.repec.org/p/wbk/wbrwps/2980.html){:target="_blank"}" (World Bank Policy Research Working Paper 2980, 2003), which argues that the advantages of hard pegs have been overstated.

{% include ft-charts-script.html %}
