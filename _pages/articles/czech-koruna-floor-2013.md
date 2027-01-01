---
title: "The Czech Koruna Floor: Three and a Half Years at 27"
seo_title: "The Czech Koruna Floor of 2013: Why Prague Weakened Its Currency"
date: 2038-03-09 15:00:00 +0100
last_modified_at: 2038-03-09
permalink: /articles/czech-koruna-floor-2013
excerpt: "In November 2013 the Czech National Bank pushed the koruna down to 27 per euro and held it there until April 2017, buying €75 billion of foreign currency to keep it from rising."
description: "The Czech koruna floor of 2013 to 2017: with rates at zero, the Czech National Bank weakened its currency to 27 per euro to fight deflation and bought €75 billion to hold it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "With interest rates at zero and prices close to falling, Prague reached for the one tool it had left. It worked, though far more slowly than the bank had planned, and ending it cost more than starting it."
cover:
  image: /assets/images/articles/czech-koruna-floor-2013/cover.jpg
  alt: "A bronze statue on the roof of the Czech National Bank in Prague, a woman holding up a torch while riding a lion, against a clear blue sky, with a row of floodlights on the roof beside it."
  credit: "Sculpture on the Czech National Bank, Prague, photo by Aqwis, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:CzechNationalBankSculpture.jpg"
  position: "40% 35%"
  creator: "Aqwis"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On 7 November 2013 the Czech National Bank set out to make its own currency cheaper. It told the markets it would sell koruna and buy euros for as long as it took to keep a euro close to 27 koruna.[^nov2013] By the end of the day a euro cost about 4% more koruna than the day before, and the price stayed at 27 or just above it for three and a half years.

Why would a central bank want a weaker currency, and did it get what it wanted? Its interest rate was already as low as it could go, and prices were rising more slowly every month. A cheaper koruna was meant to push up the price of imports and help exporters, and so lift inflation back to the 2% target. It did, but only after three years, and the bank ended up buying foreign currency worth €75 billion, most of it in the months before it let go. I follow the episode with the daily exchange rates and policy rates of the Bank for International Settlements, Eurostat's consumer prices and the World Bank's figures for reserves, 2008 to 2025.

## The Central Bank Had Run Out of Rate Cuts

The Czech Republic sells most of what it makes abroad, much of it to Germany, in cars and car parts above all. When the euro area fell back into recession in 2012, during its debt crisis, the Czech economy shrank with it. The central bank cut its two-week repo rate, the rate that steers what banks pay for money, three times that year. On 1 November 2012 it cut it to 0.05%, a level it called technical zero.[^zero] Over the following year inflation kept falling:

{% capture code_zero %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2013-10-31")

policy = economics.get_central_bank_policy_rate(countries="Czech Republic", period="daily")
inflation = economics.get_inflation_rate(countries="Czech Republic", period="monthly")

# the policy rate at the end of each month, next to inflation
policy.index = pd.PeriodIndex(policy.index).to_timestamp()
policy = policy["Czech Republic"].ffill().resample("ME").last()
policy.index = policy.index.to_period("M")
zero = pd.DataFrame({"Policy rate": policy, "Inflation": inflation["Czech Republic"]})
```
{% endcapture %}
{% include ft-chart.html id="ckf-zero" src="/assets/data/article-charts.json" label="Czech policy rate at the end of each month and Czech inflation, January 2008 to October 2013" code=code_zero mcp="What was the daily central bank policy rate of the Czech Republic from January 2008 to October 2013 according to the BIS, and what was Czech inflation in each month over that period?" %}

**In a year inflation fell from above 3% to below 1%, and the interest rate could go no lower.**

Central bankers fear that situation. When prices start to fall, people put off buying, companies put off hiring and debts weigh more every year, and a central bank whose rate is already at zero has little left to push back with. By the autumn of 2013 the Czech bank saw a real danger that the economy would slip into falling prices.[^lookback] It could have bought bonds, as the Federal Reserve and the Bank of England did. It chose the exchange rate instead, the tool the economist Lars Svensson had long argued a small open economy at zero rates should use.

## A Euro Cost 27 Koruna From One Day to the Next

The bank chose a floor. It would let the koruna be weaker than 27 per euro, but not stronger, and because it creates koruna itself, it could sell as many as the market wanted to buy. The board said so in plain words at its meeting: "The CNB will intervene in the foreign exchange market to weaken the koruna so as to keep the exchange rate of the koruna against the euro close to CZK 27/EUR."[^nov2013] The market moved at once:

{% capture code_floor %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2025-12-31")

dollar = economics.get_exchange_rates(countries=["Czech Republic", "Euro Area"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# koruna per euro: koruna per dollar divided by euros per dollar
koruna = (dollar["Czech Republic"] / dollar["Euro Area"]).dropna()
daily = koruna.loc["2012-01-01":"2018-12-31"]
monthly = koruna.resample("ME").mean()
```
{% endcapture %}
{% include ft-chart.html id="ckf-floor" src="/assets/data/article-charts.json" label="Czech koruna per euro with the floor of 27, daily from 2012 to 2018 and by monthly average from 2012 to 2025" code=code_floor mcp="Using the daily BIS exchange rates of the Czech koruna and the euro against the US dollar, how many koruna did one euro cost on each day from January 2012 to December 2018, and on average in each month from January 2012 to December 2025?" %}

**The koruna lost about 4% against the euro in a day, and then sat just above 27 for three and a half years.**

In the first two weeks the bank bought foreign currency for about 200 billion koruna, some €7 billion at the new rate.[^cnb200] After that it had almost nothing to do. The promise itself held the rate: nobody wanted to bet on a stronger koruna against a central bank that could print without limit, and until the summer of 2015 the koruna stayed above 27 without any help.[^lookback] For Czech households the change was easy to feel. A holiday abroad, a German car or a tank of petrol cost more the day after the decision than the day before.

The koruna never went back to where it started. It rose after the floor ended, and on 31 December 2025 a euro cost 24.24 koruna, less than on the day before the floor was set.

## Prices Took Three Years to Follow

The weaker koruna was meant to lift inflation within about a year. But the world moved the other way. The price of oil halved in the second half of 2014, as [American shale output met an OPEC that would not cut](/articles/oil-price-crash-2014), and prices in the euro area, where the Czech Republic buys most of its imports, were barely rising. A currency 4% weaker was small next to that:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="Czech Republic", period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="ckf-inflation" src="/assets/data/article-charts.json" label="Czech inflation against the 2% target, monthly, 2012 to 2018 and 2012 to 2025" code=code_inflation mcp="What was the monthly inflation rate of the Czech Republic from January 2012 to December 2025?" %}

**Inflation reached the 2% target only in December 2016, three years after the floor was set.**

The bank kept telling the market that the floor would stay at least until a certain date, and it moved that date out several times. Whether the floor prevented a fall in prices can't be read from one country's line, since nobody knows what Czech inflation would have been without it. What the line does show is that inflation stayed close to zero through 2014 and 2015, while core inflation, which leaves out food and energy, rose above 1% from late 2014.[^lookback] That was the bank's argument for holding on: the prices it could influence were moving, and the ones it couldn't were not.

In December 2025 Czech inflation was 1.7%, close to the target again after the much larger swing that came with the war in Ukraine.

## The Money Came Just Before the Exit

Once inflation had returned, the floor turned into a one-way bet. An investor who bought koruna at 27 could lose little, because the bank would not let the koruna get weaker, and stood to gain as soon as it was allowed to rise. From July 2015 the bank had to buy euros again, and its purchases grew as the expected end came closer:[^lookback]

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

# total reserves including gold, from millions to billions of US dollars
reserves = economics.get_foreign_exchange_reserves(countries="Czech Republic") / 1_000
```
{% endcapture %}
{% include ft-chart.html id="ckf-reserves" src="/assets/data/article-charts.json" label="Total reserves of the Czech Republic including gold, billions of US dollars, end of year, 2008 to 2025" code=code_reserves mcp="What were the total reserves including gold of the Czech Republic at the end of each year from 2008 to 2025 according to the World Bank?" %}

**Czech reserves rose by about 70% in 2017, the year the floor ended.**

By March 2017 the bank had bought €75 billion in all, ten times what it needed in November 2013.[^lookback] On 6 April 2017, at an extraordinary meeting called soon after the last promised date had passed, it ended the floor with immediate effect.[^exit] Because everyone had expected it, there was no jump. The koruna rose by about 1% on the day and by about 6% by the end of the year, a very different exit from [Switzerland's in January 2015](/articles/swiss-franc-unpeg-2015), which came without warning. The cost showed up on the bank's books instead: euros bought at 27 koruna were worth fewer koruna once the koruna rose.

## Then and Now: In 2022 the Bank Held the Koruna Up

Five years later the Czech bank was defending its currency from the other side. After Russia invaded Ukraine in February 2022, investors sold the currencies of countries close to the war, and the koruna lost about 5% against the euro in a week. Inflation was already high, and a weaker currency would have pushed it higher still. The bank raised its rate to 7% by the end of June, and on 12 May it said it would sell euros to stop the fall: "The goal is to prevent a longer-term weakening of the koruna in a situation of high inflation."[^may2022] The two tools worked together:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2023-12-31")

dollar = economics.get_exchange_rates(countries=["Czech Republic", "Euro Area"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()
koruna = (dollar["Czech Republic"] / dollar["Euro Area"]).dropna()

policy = economics.get_central_bank_policy_rate(countries="Czech Republic", period="daily")
```
{% endcapture %}
{% include ft-chart.html id="ckf-then" src="/assets/data/article-charts.json" label="Czech koruna per euro and the Czech policy rate, daily, January 2021 to December 2023" code=code_then mcp="Using the daily BIS data, how many Czech koruna did one euro cost on each day from January 2021 to December 2023, and what was the Czech central bank policy rate over that period?" %}

**From May to October 2022 a euro stayed between 24.3 and 24.9 koruna, held there with the reserves of the floor years.**

This time the bank could only spend what it had, and what it had came from 2017. Czech reserves fell by about a fifth in 2022, part of it sales and part the euro's fall against the dollar, in which the figures are counted. From October the bank no longer needed to step in, and in August 2023 it formally ended the interventions.[^aug2023] Prices calmed more slowly: Czech inflation peaked at close to a fifth at the start of 2023.

The two episodes show what a currency promise costs on each side. Holding a currency down can go on as long as a central bank accepts a growing pile of foreign assets and the loss on them when it stops. Holding it up ends when the reserves run out, and a bank that built them up in the quiet years has more time than one that did not. For a country that runs its policy through the exchange rate, I would watch its reserves first, and then the gap between its interest rate and the euro area's.

[^zero]: [Czech National Bank, CNB cuts interest rates to record low, 1 November 2012](https://www.cnb.cz/en/cnb-news/press-releases/CNB-cuts-interest-rates-to-record-low-00002){:target="_blank"}
[^nov2013]: [Czech National Bank, Minutes of the Bank Board meeting on 7 November 2013](https://www.cnb.cz/en/monetary-policy/bank-board-decisions/CNB-Board-decisions-2013-1383829140000-00001/?tab=record){:target="_blank"}
[^cnb200]: [Czech National Bank, The CNB buys foreign exchange worth about CZK 200 billion, 25 November 2013](https://cnb.cz/en/cnb-news/press-releases/The-CNB-buys-foreign-exchange-worth-about-CZK-200-billion-00001){:target="_blank"}
[^lookback]: [Jan Filáček and Petr Král, A look back at the discontinued exchange rate commitment, Czech National Bank](https://www.cnb.cz/en/monetary-policy/inflation-reports/boxes-and-annexes-contained-in-inflation-reports/A-look-back-at-the-discontinued-exchange-rate-commitment){:target="_blank"}
[^exit]: [Czech National Bank, CNB ends exchange rate commitment, 6 April 2017](https://www.cnb.cz/en/cnb-news/press-releases/5d36fae9-3a7c-11e8-a804-5254004e4603){:target="_blank"}
[^may2022]: [Czech National Bank, CNB intervenes on the FX market against depreciation of the koruna, 12 May 2022](https://www.cnb.cz/en/cnb-news/press-releases/CNB-intervenes-on-the-FX-market-against-depreciation-of-the-koruna-00002){:target="_blank"}
[^aug2023]: [Czech National Bank, Statement of the Bank Board, 3 August 2023](https://www.cnb.cz/en/monetary-policy/bank-board-decisions/CNB-Board-decisions-1691074800000/?tab=statement){:target="_blank"}

### Data and method

**Source:** daily exchange rates and central bank policy rates from the Bank for International Settlements, 2008 to 2025; the monthly harmonised index of consumer prices from Eurostat, 2008 to 2025; and total reserves including gold from the World Bank, which takes them from the IMF's International Financial Statistics, 2008 to 2025.

**How the series is built:** the BIS gives each currency per US dollar, so koruna per euro is the koruna per dollar divided by the euros per dollar on the same day. The Czech policy rate is the Czech National Bank's two-week repo rate. Inflation is the harmonised index against the same month a year earlier; the bank's 2% target is set for the national consumer price index, which moves close to it. Reserves are levels at the end of each year in US dollars.

**What I did to it:** I averaged the daily koruna rate by month for the view up to 2025 and drew the floor of 27 next to it. The policy rate is carried forward over days without a value, and the first chart keeps its value at the end of each month. I converted reserves from millions to billions of dollars.

**Limits:** the amounts the bank bought and sold come from its own releases in the sources, not from the charts. Reserves in dollars move with the euro and the gold price as well as with purchases and sales, so they show the size of the interventions only roughly. The effect of the floor on inflation can't be read from the data, because there is no Czech Republic without a floor to compare with.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS, Eurostat and World Bank data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Lars E.O. Svensson, "[The Zero Bound in an Open Economy: A Foolproof Way of Escaping from a Liquidity Trap](https://econpapers.repec.org/RePEc:ime:imemes:v:19:y:2001:i:s1:p:277-312){:target="_blank"}" (Bank of Japan, Monetary and Economic Studies, 2001), the case for a currency floor at zero rates. Michal Franta, Tomáš Holub, Petr Král, Ivana Kubicová, Kateřina Šmídková and Bořek Vašíček, "[The Exchange Rate as an Instrument at Zero Interest Rates: The Case of the Czech Republic](https://www.cnb.cz/en/economic-research/research-publications/research-and-policy-notes/The-Exchange-Rate-as-an-Instrument-at-Zero-Interest-Rates-The-Case-of-the-Czech-Republic-00001/){:target="_blank"}" (Czech National Bank Research and Policy Notes 3/2014), the bank's own account of why it chose the floor.

{% include ft-charts-script.html %}
