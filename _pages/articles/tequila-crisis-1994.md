---
title: "Tequila Crisis 1994: How the Peso Lost Half Its Value"
seo_title: "Tequila Crisis 1994: Mexico's Peso Devaluation Explained"
date: 2026-12-15 15:00:00 +0100
last_modified_at: 2026-12-13
permalink: /articles/tequila-crisis-1994
excerpt: "On 20 December 1994, Mexico devalued the peso by 15%. Eighty days later it had lost 54% of its value. Inflation went to 52% within a year and output fell by a tenth."
description: "The Tequila crisis of 1994 in Mexico: the peso lost 54% of its value in 80 days, reserves fell to $6.4 billion, inflation reached 52% and real GDP fell 10.4%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Mexico meant to devalue the peso by 15% in December 1994 and ended up with a currency worth less than half. The data shows what ran out before the band broke and what the next year cost."
key_points:
  - "The peso went from 3.4662 per US dollar on 19 December 1994 to 7.60 on 9 March 1995, a loss of 54.4% of its value in 80 days."
  - "Mexico's reserves fell from $25.3 billion at the end of 1993 to $6.4 billion at the end of 1994, while it ran a current account deficit of 5.4% of GDP."
  - "Inflation rose from 7.1% to 52.0% in a year and real GDP fell 10.4% in two quarters, but output was back at its old level by the end of 1996."
cover:
  image: /assets/images/articles/tequila-crisis-1994/cover.jpg
  alt: "The stone building of the Bank of Mexico on a street corner in the centre of Mexico City, with pedestrians and cycle taxis on the crossing in front of it."
  credit: "The Bank of Mexico's main building in Mexico City, August 2021, ProtoplasmaKid, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Edificio_del_Banco_de_Mexico_2021.jpg"
  position: "50% 45%"
  creator: "ProtoplasmaKid"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 19 December 1994, a US dollar cost 3.4662 Mexican pesos. On 9 March 1995 it cost 7.60, which means the peso had lost 54% of its value in 80 days.

How does a currency that a central bank keeps inside a band lose half its value in under three months? Mexico had been borrowing about 5% of its GDP abroad each year, the reserves that defended the band had fallen from $25.3 billion to $6.4 billion, and much of the government's short-term debt was linked to the dollar. When the band was widened by 15%, investors who had trusted it left at once. A fixed exchange rate is a promise backed by reserves, so how large those reserves are compared with the money that can leave says how long the promise can last. I follow Mexico from 1988 to 2000 with the Bank for International Settlements' daily exchange rates and consumer prices, the Global Macro Database, the World Bank's reserve data and the OECD's figures on output and unemployment.

## The Peso Lost Half Its Value in 80 Days

Until December 1994, the peso traded inside a band set by the government, and the Bank of Mexico sold dollars whenever the peso reached the weak edge. Pesos per US dollar, daily:

{% capture code_peso %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1994-01-01", end_date="1996-12-31")

peso = economics.get_exchange_rates(period="daily")["Mexico"].dropna()
peso.index = peso.index.astype(str)

# the share of its dollar value the peso lost since 19 December 1994
value_lost = 1 - peso.loc["1994-12-19"] / peso
```
{% endcapture %}
{% include ft-chart.html id="tq-peso" src="/assets/data/article-charts.json" label="Mexican pesos per US dollar, daily, 1994 to 1996" code=code_peso mcp="Using the BIS daily exchange rates, how many Mexican pesos did a US dollar cost on each day from 1 December 1994 to 31 March 1995, and on which day was the peso at its weakest?" %}

On 20 December the government moved the weak edge of the band by 15%, to 4.0016 pesos per dollar, and the peso closed at 3.95. It was meant as a one-off devaluation. Instead, the central bank kept losing dollars for two more days, and on 22 December the government let the peso float. It closed at 4.85 that day and at 5.75 on 27 December.

**From 19 December 1994 to 9 March 1995, the peso went from 3.4662 to 7.60 per dollar, a loss of 54.4% of its value in 80 days.** A devaluation of 15% had turned into one more than three times as large, and the peso did not come back. It was at its weakest on 9 November 1995, at 8.05 per dollar, and ended 1996 at 7.8765. The fall in other Latin American markets that followed became known as the 'tequila effect', which is where the crisis got its name.

## Reserves Fell From $25 Billion to $6 Billion in a Year

A band like Mexico's holds for as long as the central bank has dollars to sell at its edge. Three yearly series show how the dollars ran out, the current account balance, the real exchange rate and the reserves:

{% capture code_setup %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1988-01-01", end_date="2000-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Mexico"])

real_exchange_rate = economics.get_real_effective_exchange_rate(countries=["Mexico"])
real_exchange_rate = real_exchange_rate / real_exchange_rate.loc["1990"].iloc[0] * 100

reserves = economics.get_foreign_exchange_reserves(countries=["Mexico"])

# the Federal Reserve's policy rate in 1994
policy_rate = economics.get_central_bank_policy_rate(period="daily")["United States"]
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["1994-01-01":"1994-12-31"].dropna()
```
{% endcapture %}
{% include ft-chart.html id="tq-setup" src="/assets/data/article-charts.json" label="Mexico's current account balance, real effective exchange rate and total reserves, 1988 to 2000" code=code_setup mcp="Using the Global Macro Database and the World Bank, what were the current account balance as a share of GDP, the real effective exchange rate and the total reserves of Mexico in each year from 1988 to 2000?" %}

The current account adds up a country's trade and income with the rest of the world, and a deficit has to be borrowed abroad. Mexico's deficit grew from 1.0% of GDP in 1988 to 5.4% in 1994. Over the same years Mexican prices rose faster than those of its trading partners while the peso barely moved, so by 1993 the real exchange rate was 27.5% above its level of 1990. Mexican goods had become expensive, and imports cheap.

Foreign investors paid for the gap by buying short-term government paper, and in 1994 they became harder to keep. The Federal Reserve raised its policy rate from 3% to 5.5% between February and November, so dollar assets paid more. On 23 March the presidential candidate Luis Donaldo Colosio was assassinated. To keep investors in, the government replaced peso bills with tesobonos, bills whose value was tied to the dollar, and according to the IMF's [history of the crisis](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"} their share of the outstanding debt went from 6% to 50% between February and November.

**Mexico's reserves fell from $25.3 billion at the end of 1993 to $6.4 billion at the end of 1994.** By then the government owed far more dollars at short notice than the central bank held, and a 15% devaluation showed everyone that the band could be moved after all. Jeffrey Sachs, Aaron Tornell and Andrés Velasco [argue](https://www.nber.org/papers/w5563){:target="_blank"} that the panic that followed fed on itself, and that it could only do so once the reserves were low and the short-term dollar debt was high. The yearly data only shows the levels, so the panic is their reading and mine.

## Inflation Went From 7% to 52% in a Year

A peso worth half as much makes every import twice as expensive in pesos, and that reached consumer prices within months. Inflation in Mexico, as the change in consumer prices on the same month a year earlier, and in the second tab the same series up to December 2025:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Mexico"])

# the first tab: the crisis years
crisis = inflation.loc["1993":"1998"]
```
{% endcapture %}
{% include ft-chart.html id="tq-inflation" src="/assets/data/article-charts.json" label="Inflation in Mexico, monthly, 1993 to 1998 and 1993 to 2025" code=code_inflation mcp="What was the inflation rate of Mexico, as the change in consumer prices on a year earlier, in each month from January 1993 to December 2025, and what was its average from 2002 to 2025?" %}

**Consumer price inflation rose from 7.1% in December 1994 to 52.0% in December 1995.** Inflation had come down from 11.3% in January 1993 while the band held, and that was lost in twelve months. Inflation did not fall below 20% again until July 1997.

After that it kept falling. It dropped below 5% in December 2001, and from 2002 to 2025 it averaged 4.5%, with a high of 8.7% in August 2022. In December 2025 it was 3.7%.

The price rises also undid part of the devaluation. Against the dollar the peso was worth 55% less at the end of 1995 than before the band broke, but the real exchange rate, which corrects for the difference in inflation, was 33% lower in 1995 than in 1994. In 1997 it was 13% lower, and in 2000 it was back above its level of 1994. A devaluation makes a country cheaper for as long as its own prices don't catch up, and in Mexico they caught up within five years.

## Output Fell 10% in Two Quarters, Then Recovered on Exports

The real economy took the hit in the first half of 1995. Real GDP of Mexico and the United States and, in the other tabs, Mexico's unemployment rate and its exports as a share of GDP:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1988-01-01", end_date="2000-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["Mexico", "United States"])
growth.index = growth.index.astype(str)

# the level of real GDP, with the fourth quarter of 1994 set to 100
real_gdp = (1 + growth.loc["1993Q1":"1997Q4"]).cumprod()
real_gdp = real_gdp / real_gdp.loc["1994Q4"] * 100

unemployment = economics.get_unemployment_rate(countries=["Mexico"])

exports_to_gdp = economics.get_exports_to_gdp_ratio(countries=["Mexico"])
```
{% endcapture %}
{% include ft-chart.html id="tq-gdp" src="/assets/data/article-charts.json" label="Real GDP of Mexico and the United States, and Mexico's unemployment rate and exports as a share of GDP" code=code_gdp mcp="What was the quarterly real GDP growth of Mexico and the United States from 1994 to 1997, and what was the monthly unemployment rate of Mexico from 1994 to 1996?" %}

Mexico's real GDP fell 4.6% in the first quarter of 1995 and 6.1% in the second, while the US economy kept growing. Unemployment went from 4.0% in December 1994 to 7.6% in August 1995.

On 31 January 1995 the United States and the IMF announced a support package that was put at $50 billion. The US Treasury lent $20 billion of it from its Exchange Stabilization Fund, and the IMF [approved](https://www.imf.org/external/np/sec/pr/1995/pr9510.htm){:target="_blank"} a credit of $17.8 billion a day later. The money let Mexico pay off the tesobonos as they fell due, and Mexico repaid the United States by January 1997, ahead of schedule.

**Mexico's real GDP fell 10.4% between the fourth quarter of 1994 and the second quarter of 1995, and was back at its old level in the fourth quarter of 1996.** The recovery came from abroad. Exports went from 12.8% of GDP in 1994 to 22.9% in 1995, and the current account deficit shrank from 5.4% of GDP to 0.4%. The cheaper peso, the North American Free Trade Agreement, in force since January 1994, and a growing US economy all pointed the same way. Which of the three did most is not something these series can tell.

## Then and Now: Thailand Repeated It in 1997

Two and a half years later the same thing happened in Asia. Thailand had held the baht at about 25 per dollar and let it float on 2 July 1997. The peso and the baht from the last day before each peg broke:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1994-01-01", end_date="1999-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# 500 trading days from the last day before the peg broke, that day = 100
peso = rates["Mexico"].dropna().loc["1994-12-19":].iloc[:501]
peso = (peso / peso.iloc[0] * 100).reset_index(drop=True)
baht = rates["Thailand"].dropna().loc["1997-07-01":].iloc[:501]
baht = (baht / baht.iloc[0] * 100).reset_index(drop=True)

# yearly inflation, for what happened to prices afterwards
inflation = economics.get_inflation_rate(countries=["Mexico", "Thailand"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="tq-then-now" src="/assets/data/article-charts.json" label="The Mexican peso and the Thai baht per US dollar in the 500 trading days after their pegs broke" code=code_then_now mcp="Using the BIS daily exchange rates, how did the Thai baht per US dollar move from 1 July 1997 to 30 June 1999, on which day was it weakest, and how does that compare with the Mexican peso from 19 December 1994 to 19 December 1996?" %}

The baht went from 24.52 per dollar on 1 July 1997 to 30.18 a day later and 56.10 on 12 January 1998. That is a loss of 56.3% of its value in about six months, almost exactly the peso's 56.9% at its weakest.

**After 500 trading days, a dollar cost 127% more pesos than before the peg broke, but only 50% more baht.** The baht won back a good part of its fall and the peso none of it, and the difference is in the prices. Thai inflation peaked at 8.0% in 1998, against 35.0% in Mexico in 1995, so Mexico needed a weaker peso just to stay where it was.

The series to watch for a fixed exchange rate under strain are the ones in the second chart: a current account deficit that keeps growing, a real exchange rate that rises behind the fixed rate, and reserves that are small next to the short-term debt in foreign currency. Mexico kept its floating peso afterwards. When the oil price fell from 2014, the dollar rose 39% against the peso in a year and a half, as described in [the oil price crash of 2014 to 2016](/articles/oil-price-crash-2014), and there was no band left to break.


### Data and method

**Source:** the Bank for International Settlements' daily US dollar exchange rates for the peso, 1994 to 1996, and the baht, 1997 to 1999, its policy rates for the Federal Reserve and its consumer prices for monthly inflation, 1993 to 1998; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the current account, the real effective exchange rate, exports to GDP and yearly inflation, 1988 to 2000; the World Bank's World Development Indicators for total reserves, from the IMF's International Financial Statistics; and the OECD for quarterly real GDP growth and monthly unemployment.

**How the series is built:** the exchange rate is pesos or baht per US dollar on each trading day. Reserves are the stock at the end of each year in current dollars, gold included. Inflation is the change in the consumer price index on the same month a year earlier. GDP growth is quarter on quarter, adjusted for inflation and seasonal patterns.

**What I did to it:** the loss in a currency's value is one minus the old rate divided by the new one. I rebased the real effective exchange rate from 2015 = 100 to 1990 = 100, chained the quarterly growth rates into a level of real GDP with the fourth quarter of 1994 at 100, and set each currency to 100 on the last trading day before its peg broke. Nothing else is adjusted.

**Limits:** the reserves and the current account are yearly, so they only show where Mexico stood at the end of 1993 and 1994. The weeks in which the reserves ran out are not in them. There are no Mexican interest rates in these datasets before 1997. The events and the debt figures come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James Boughton, "[Tequila Hangover: The Mexican Peso Crisis and Its Aftermath](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"}", chapter 10 of Tearing Down Walls: The International Monetary Fund 1990-1999 (IMF, 2012), for the crisis day by day from inside the IMF. Jeffrey Sachs, Aaron Tornell and Andrés Velasco, "[The Mexican Peso Crisis: Sudden Death or Death Foretold?](https://www.nber.org/papers/w5563){:target="_blank"}" (Journal of International Economics, 1996), on why low reserves and short-term dollar debt made a panic possible. Graciela Kaminsky and Carmen Reinhart, "[The Twin Crises: The Causes of Banking and Balance-of-Payments Problems](https://www.aeaweb.org/articles?id=10.1257/aer.89.3.473){:target="_blank"}" (American Economic Review, 1999), on why currency crises and banking crises so often come together.

{% include ft-charts-script.html %}
