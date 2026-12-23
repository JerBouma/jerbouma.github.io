---
title: "Russia's 1992 Price Liberalisation: Inflation of 1,600%"
seo_title: "Russia's 1992 Price Liberalisation and Inflation in Data"
date: 2033-11-29 15:00:00 +0100
last_modified_at: 2033-11-29
permalink: /articles/russia-price-liberalisation-1992
excerpt: "On 2 January 1992 Russia freed most of its prices at once. They more than tripled that month, and over the year as a whole the average price was about 17 times that of 1991."
description: "Russia's 1992 price liberalisation in data: prices rose 245% in January, inflation hit 1,592% for the year and the rouble fell to 4,600 per dollar."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When the Soviet Union came to an end, Russians had plenty of roubles and very little to spend them on. The new government decided to let prices find their own level."
cover:
  image: /assets/images/articles/russia-price-liberalisation-1992/cover.jpg
  alt: "Colour photograph from March 1992 of a street market in Russia: women in fur hats and winter coats crowd around a table with a weighing scale and a tray of fried pastries, with bread and cardboard boxes in the front and an old brick building behind them."
  credit: "A market in Russia, March 1992, photo Brian Kelley, CC BY-SA 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Market-russia-march-1992.jpg"
  position: "50% 45%"
  creator: "Brian Kelley"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

In the last weeks of 1991 the Soviet Union was coming apart, and Boris Yeltsin's Russia was about to inherit its shops. They were mostly empty. Prices were still set by the state, and even after a large one-off increase in the spring of 1991 people held far more roubles than there were goods to buy, so they kept them in drawers and savings books and stood in line for whatever arrived. On 3 December Yeltsin signed a decree that from 2 January 1992 most prices would be set by supply and demand.[^decree] Only energy and a short list of basic goods and services kept a price set by the state. His deputy prime minister for the economy, Yegor Gaidar, an economist of 35, was to make it work.

What happens when a country frees most of its prices on one day, with far more money around than goods? In Russia prices more than tripled in the first month, and then kept rising for four years, because the central bank went on printing money for the state factories. This is the story of what those years did to prices, to people's savings, to the rouble and to output. I follow it with the Global Macro Database, the OECD and the Bank for International Settlements, from 1985 to 2025.

## Prices Tripled in a Month and Kept Rising

Economists called the extra money the monetary overhang. Once prices were free, they would rise until the roubles people held matched the goods in the shops, and then the shops would fill again. A second decree at the end of January allowed anyone to trade, and people soon stood on the pavements selling whatever they had. David Lipton and Jeffrey Sachs, who advised the government, wrote that by the spring goods were flowing through the shops again rather than through the black market.[^lipton] The first jump was larger than nearly anyone had expected, and the rises that followed were not small either:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

# monthly consumer price index of the OECD, from January 1992
monthly = economics.get_consumer_price_index(period="monthly", oecd_source=True, rounding=10)["Russia"].astype(float).dropna()
monthly.index = monthly.index.astype(str)
per_month = monthly.pct_change().loc["1992-02":"1995-12"]

# yearly inflation of the Global Macro Database
inflation = economics.get_inflation_rate(period="yearly", rounding=8)["Russia"].astype(float)
inflation.index = inflation.index.astype(str)
to_2000 = inflation.loc["1985":"2000"]
to_2025 = inflation.loc["1985":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="rpl-prices" src="/assets/data/article-charts.json" label="Change in consumer prices in Russia on the month before, February 1992 to December 1995, and consumer price inflation in Russia per year, 1985 to 2000 and 1985 to 2025" code=code_prices mcp="What was the monthly consumer price index of Russia from the OECD from January 1992 to December 1995, by how much did it rise in each month, and what was the yearly inflation rate of Russia from 1985 to 2025 according to the Global Macro Database?" %}

**On average, prices in 1992 were about 17 times as high as in 1991.**

January alone brought a rise of about 245%.[^lipton] After that the monthly rises slowed to about a tenth by the summer, far more than most countries saw in a whole year. Then they picked up again in the autumn and stayed at about a fifth a month through most of 1993. A one-time jump should have stopped once higher prices had soaked up the extra money, so something must have kept adding new roubles.

The rises came down slowly over the following years. In 1996 prices still rose by close to half, and the next big rise came with the [default of 1998](/articles/russia-1998-default). In 2025 Russian prices rose by 8.7% on average.

## The Central Bank Kept the Money Coming

Freeing prices was one half of the plan. The other half was to stop creating new money, and that half went wrong. The state factories had lost their customers and their subsidies at once, and instead of paying each other they simply ran up debts to their suppliers. Their managers and the parliament argued that the economy was short of money, and the central bank agreed. In July 1992 Viktor Gerashchenko, who had run the Soviet state bank, became its head. From July to September alone, the new loans to banks and firms were larger than all the base money that had existed at the start of July.[^lipton] Base money is the money the central bank itself creates, as cash and as the reserves that banks hold with it.

Those loans were also very cheap. The central bank's lending rate, called the refinancing rate, for years stayed far below the rise in prices over the previous twelve months:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2000-12-31")

policy = economics.get_central_bank_policy_rate(period="monthly")["Russia"].astype(float)
policy.index = policy.index.astype(str)

monthly = economics.get_consumer_price_index(period="monthly", oecd_source=True, rounding=10)["Russia"].astype(float).dropna()
monthly.index = monthly.index.astype(str)

rates = pd.DataFrame({"Policy rate": policy, "Inflation": monthly.pct_change(12)}).loc["1993-01":"1997-12"]
rates["Real rate"] = (1 + rates["Policy rate"]) / (1 + rates["Inflation"]) - 1

yearly_policy = economics.get_central_bank_policy_rate(period="yearly")["Russia"].astype(float)
yearly_inflation = economics.get_inflation_rate(period="yearly", rounding=8)["Russia"].astype(float)
yearly = pd.DataFrame({"Policy rate": yearly_policy, "Inflation": yearly_inflation})
yearly.index = yearly.index.astype(str)
yearly = yearly.loc["1992":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="rpl-rate" src="/assets/data/article-charts.json" label="Refinancing rate of the Central Bank of Russia and the change in consumer prices over twelve months, January 1993 to December 1997, the real refinancing rate after inflation, and both per year, 1992 to 2000" code=code_rate mcp="What was the central bank policy rate of Russia in each month from January 1993 to December 1997, and by how much were consumer prices in Russia higher than a year earlier in each of those months according to the OECD?" %}

**Until late 1995 a loan from the central bank cost less than the rise in prices.**

At the start of 1993 the bank lent at 80% a year, while prices had risen more than ninefold over the previous twelve months. Whoever borrowed roubles and bought goods with them came out far ahead, and whoever held roubles paid for it. Lipton and Sachs warned in the autumn of 1992 that this credit put Russia at real risk of hyperinflation.[^lipton] Gaidar left the government in December 1992, and the loans went on. The rate only rose above inflation in November 1995, once the government had begun to borrow from investors and the central bank no longer paid for the budget.

## Savings Were Gone Within Two Years

For a Russian family in 1991 saving meant cash at home or a book at Sberbank, the state savings bank. There were no shares or funds to buy. People had built up those savings over a working life in which prices hardly moved. This is what 1,000 roubles of 1991 could buy in the years after:

{% capture code_savings %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2000-12-31")

inflation = economics.get_inflation_rate(period="yearly", rounding=8)["Russia"].astype(float)
inflation.index = inflation.index.astype(str)

# the price level chained from the yearly inflation rates, 1991 = 1
level = (1 + inflation.loc["1986":"2000"]).cumprod()
level = level / level.loc["1991"]

buys = (1000 / level).loc["1988":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="rpl-savings" src="/assets/data/article-charts.json" label="What 1,000 roubles of 1991 bought at the average prices of each year, 1988 to 2000, and the consumer price level in Russia with 1991 at 1, 1988 to 2000" code=code_savings mcp="What was the yearly inflation rate of Russia from 1986 to 2000 according to the Global Macro Database, and how much did 1,000 roubles of 1991 buy in each of those years?" %}

**By 1993, 1,000 roubles saved in 1991 bought what 6 roubles had bought in 1991.**

Savings books paid interest, but far less than the rise in prices, so a deposit lost nearly as much as cash. By the government's own count, all the currency, the reserves of the banks and the household deposits at Sberbank together were worth about $8 billion at the market rate in September 1992, in a country of close to 150 million people.[^lipton]

This is also how the overhang disappeared. West Germany had cancelled most of its old money in the [currency reform of 1948](/articles/german-currency-reform-1948). In Russia nobody took the roubles away, and prices rose until they were worth almost nothing. In effect, the savings of households paid for the loans to the factories. It taught many Russians to keep what they saved in dollars, a habit that stayed long after the prices had calmed down.

## The Rouble Fell for Three Years, Then Held

On 1 July 1992 the central bank brought the different rates of the rouble together into one official rate,[^lipton] and from then on anyone could follow the value of the currency on the exchange in Moscow. It took more and more roubles to buy a dollar:

{% capture code_rouble %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2000-12-31")

# the BIS gives the rate in the rouble of 1998: times 1,000 for the rouble of the time
rouble = economics.get_exchange_rates(period="daily")["Russia"].astype(float).dropna()
rouble.index = pd.to_datetime(rouble.index.astype(str))
rouble = (rouble * 1000).loc["1992-07-01":"1996-12-31"]

real_rate = economics.get_real_effective_exchange_rate()["Russia"].astype(float)
real_rate.index = real_rate.index.astype(str)
real_rate = real_rate.loc["1990":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="rpl-rouble" src="/assets/data/article-charts.json" label="Roubles per US dollar, official rate, daily, July 1992 to December 1996, and the real effective exchange rate of the rouble per year, 1990 to 2000" code=code_rouble mcp="What was the daily exchange rate of Russia against the US dollar from July 1992 to December 1996 according to the BIS, and what was the real effective exchange rate of the rouble in each year from 1990 to 2000?" %}

**A dollar cost 125 roubles in July 1992 and about 4,600 at the end of 1995.**

The worst day came on 11 October 1994, when the rouble lost 27% in one day of trading before the central bank stepped in.[^rferl] Russians called it Black Tuesday. In 1995 the government changed course. It stopped asking the central bank to pay for the deficit, borrowed from investors instead, and in July 1995 it set a band within which the rouble could move against the dollar.[^band] Inflation came down to about 3% a month by the end of that year.

Still, Russian goods did not stay cheap for foreigners. In 1992 the rouble had fallen so far that they were very cheap. In the years after, prices in Russia rose much faster than the rouble fell, and by 1997 its goods were about seven times as dear as in 1992, compared with those of its trading partners. That dearer rouble, and the borrowing that held it up, gave way in the default of 1998.

## Output Fell for Seven Years

The jump in prices was not the only shock of those years. Russia also lost the rest of the Soviet Union as a market, the army stopped buying, and factories that had been built to supply a planned economy found that no one wanted what they made. The fall in output per person was deep and long:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Russia"].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)
level = gdp_per_person / gdp_per_person.loc["1989"] * 100

unemployment = economics.get_unemployment_rate(period="yearly")["Russia"].astype(float)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1992":"2000"]

lowest = level.loc["1989":"2000"].idxmin()
first_year_above_1989 = level.loc["1992":].gt(100).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="rpl-output" src="/assets/data/article-charts.json" label="Real GDP per person in Russia with 1989 at 100, 1985 to 2000 and 1985 to 2025, and unemployment in Russia, 1992 to 2000" code=code_output mcp="What was the real GDP per capita of Russia in each year from 1985 to 2025 according to the Global Macro Database, with 1989 set to 100, and what was its unemployment rate from 1992 to 2000?" %}

**By 1998 output per person was more than two fifths below its level of 1989.**

Output was already falling in 1990 and 1991, before a single price was freed, so the decree can't carry all of it. Next to that, the figures of these years counted the old factories well and the new kiosks, traders and small firms badly. My reading is that the loose money made the fall longer, because firms that should have closed were kept alive on central bank loans. The data shows when output fell, and it can't show why.

Unemployment rose slowly for such a fall, to about one in eight by 1999. Many firms kept their workers on the books and paid them months late, or in goods. Output only passed its level of 1989 again in 2007, with the oil boom of the 2000s, and in 2025 it was about two fifths above it.

## Then and Now: Argentina Freed Its Prices in December 2023

Three decades later another government took the same step. Javier Milei became president of Argentina on 10 December 2023, with monthly inflation above a tenth, price controls on many goods and an official exchange rate at which the peso was worth far more than on the street. Two days later his economy minister, Luis Caputo, announced that the official rate would go to 800 pesos to the dollar, which made the peso worth far less.[^batimes] On 20 December a decree scrapped the supply law under which the state had been able to set maximum prices.[^dnu] The International Monetary Fund expected the end of the price controls and the cheaper peso to push up prices at first, and noted that the government had committed to end the central bank's lending to the state.[^imf] Prices made one large jump and then slowed month by month:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2022-01-01", end_date="2025-12-31")

prices = economics.get_consumer_price_index(period="monthly", rounding=10)["Argentina"].astype(float).dropna()
prices.index = prices.index.astype(str)
per_month = prices.pct_change().loc["2023-01":"2025-12"]
over_twelve_months = prices.pct_change(12).loc["2023-01":"2025-12"]

peso = economics.get_exchange_rates(period="daily")["Argentina"].astype(float).dropna()
peso.index = pd.to_datetime(peso.index.astype(str))
peso = peso.loc["2023-01-01":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="rpl-then-now" src="/assets/data/article-charts.json" label="Change in consumer prices in Argentina on the month before and over twelve months, January 2023 to December 2025, and pesos per US dollar, official rate, daily, January 2023 to December 2025" code=code_then_now mcp="What was the monthly consumer price index of Argentina from January 2022 to December 2025, by how much did it rise in each month and over twelve months, and what was the daily exchange rate of Argentina against the US dollar from January 2023 to December 2025?" %}

**Prices in Argentina rose by a quarter in December 2023, and by May 2024 the monthly rise was down to about 4%.**

I think the difference with Russia lies in the second half of the plan. Argentina's government promised up front to stop paying for its budget with new money, and in the months after the jump the rises in prices kept getting smaller. In Russia they picked up again within a year. Over the whole of 2025 Argentine prices rose by about a third. That is a lot by most standards, but very little next to the more than 200% of two years before. Russia's jump of January 1992 was followed by four years of high inflation, because the money kept coming.

The series to watch in such an episode is the monthly rise in prices in the months after the jump. If it falls back quickly, the jump was the one-time correction it was meant to be. If it stays high, as it did in Russia in 1992 and 1993, someone is still printing the money, and the central bank's lending is the place to look.

[^decree]: [Decree of the President of the RSFSR No. 297 of 3 December 1991, "On measures to liberalise prices" (in Russian)](https://legalacts.ru/doc/ukaz-prezidenta-rsfsr-ot-03121991-n-297/){:target="_blank"}
[^lipton]: [David Lipton and Jeffrey Sachs, "Prospects for Russia's Economic Reforms", Brookings Papers on Economic Activity, 1992](https://www.brookings.edu/articles/prospects-for-russias-economic-reforms/){:target="_blank"}
[^rferl]: [Radio Free Europe/Radio Liberty, "Crash Course: The Ruble's Volatile Two Decades", 2014](https://www.rferl.org/a/history-of-ruble-crashes/26748845.html){:target="_blank"}
[^band]: [International Monetary Fund, news brief on Russia's exchange rate band, 6 July 1995](https://www.imf.org/en/News/Articles/2015/09/29/18/03/nb9517){:target="_blank"}
[^batimes]: [Buenos Aires Times, "Milei government confirms massive devaluation of peso", 12 December 2023](https://batimes.com.ar/news/economy/milei-government-confirms-massive-devaluation-of-peso.phtml){:target="_blank"}
[^dnu]: [Boletín Oficial de la República Argentina, Decree 70/2023, "Bases para la reconstrucción de la economía argentina", 21 December 2023 (in Spanish)](https://www.boletinoficial.gob.ar/detalleAviso/primera/301122/20231221){:target="_blank"}
[^imf]: [International Monetary Fund, press release 24/05 on Argentina, 10 January 2024](https://www.imf.org/en/news/articles/2024/01/10/pr2405-argentina-pr2405-imf-staff-authorities-reach-sla-seventh-review-under-eff-arrangement){:target="_blank"}

### Data and method

**Source:** the monthly consumer price index of Russia comes from the OECD, January 1992 to December 1997, and the refinancing rate of the Central Bank of Russia and the daily rouble and peso per US dollar from the Bank for International Settlements, 1992 to 2025. Yearly inflation, the central bank rate at the end of each year, real GDP per person, unemployment and the real effective exchange rate of Russia come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1985 to 2025. The monthly consumer price index of Argentina is the national index as published by the Bank for International Settlements, 2022 to 2025.

**How the series is built:** yearly inflation compares the average price level of a year with that of the year before. The exchange rates are the official rates. Real GDP per person is GDP at constant prices divided by the population, and the figures for Russia before 1992 are estimates for the republic within the Soviet Union.

**What I did to it:** the change per month and over twelve months is calculated from the monthly index. I multiplied the rouble rate by 1,000 to undo the redenomination of 1 January 1998, which made one new rouble of 1,000 old ones. The price level behind what 1,000 roubles bought is chained from the yearly inflation rates and set to 1 in 1991. The real rate is the refinancing rate corrected for inflation over twelve months. Output per person is set to 100 in 1989.

**Limits:** the OECD index starts in January 1992, so the jump of that month comes from the literature, not from the data. Statistics of the early 1990s in Russia measured the state sector far better than the new private trade, so the fall in output is probably overstated. What 1,000 roubles bought is the value of cash, before any interest. The decrees, the central bank loans of 1992, the value of the savings in dollars, the size of Black Tuesday, the rouble band and the measures in Argentina come from the sources and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Lipton and Jeffrey Sachs, "[Prospects for Russia's Economic Reforms](https://www.brookings.edu/articles/prospects-for-russias-economic-reforms/){:target="_blank"}" (Brookings Papers on Economic Activity, 1992), written by two advisers of the government in the first year of the reforms. Vincent Koen and Steven Phillips, "[Price Liberalization in Russia: Behavior of Prices, Household Incomes, and Consumption During the First Year](https://www.imf.org/en/Publications/Occasional-Papers/Issues/2016/12/30/Price-Liberalization-in-Russia-Behavior-of-Prices-Household-Incomes-and-Consumption-During-the-45){:target="_blank"}" (IMF Occasional Paper, 1993), on what the first year did to households. Anders Åslund, "[How Russia Became a Market Economy](https://www.brookings.edu/books/how-russia-became-a-market-economy/){:target="_blank"}" (Brookings, 1995), a full account of the reforms by another adviser of the government.

{% include ft-charts-script.html %}
