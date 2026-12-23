---
title: "Brazil's Plano Real: From 47% a Month to 2% in 1994"
seo_title: "Plano Real: How Brazil Ended Its Inflation in 1994"
date: 2031-11-11 15:00:00 +0100
last_modified_at: 2029-12-18
permalink: /articles/plano-real-brazil-1994
excerpt: "For years Brazil lived with prices that rose every month, and five plans failed to stop them. In 1994 the sixth one started with a currency nobody could pay with."
description: "Brazil's Plano Real of 1994 in data: monthly inflation fell from 47.4% in June to 1.9% in August, after 14 years above 100% a year and five failed plans."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By the early 1990s Brazilians had seen one plan after another try to stop their inflation. The one that worked began with a unit of money that existed only on paper."
cover:
  image: /assets/images/articles/plano-real-brazil-1994/cover.jpg
  alt: "A tall office tower of dark glass blocks around a pale concrete core, seen from below against a clear evening sky, with a lit street lamp on the left."
  credit: "Head office of the Banco Central do Brasil in Brasília, February 2015, photo by Senado Federal, CC BY 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Edif%C3%ADcio_sede_do_Banco_Central_do_Brasil_(16607833736).jpg"
  position: "50% 50%"
  creator: "Senado Federal"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the first half of 1994 prices in Brazil rose by something like 40% a month. A wage paid at the start of the month bought far less by the end of it. Most Brazilians had lived like this for as long as they had been working, and five plans since 1986 had promised to end it. This is the story of the sixth, the Plano Real, which did something different, and of what happened when the new currency was tested.

## A Country That Learned to Live With Inflation

Rising prices were nothing new in Brazil. From the 1950s onwards consumer prices went up by more than a tenth almost every year, and in the 1980s things got far worse. Inflation per year, on a log scale:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2000-12-31", rounding=12)

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")["Brazil"].astype(float)
inflation.index = inflation.index.astype(str)

above_10 = (inflation.loc["1953":"1996"] > 0.10).sum()
average_to_1979 = inflation.loc["1953":"1979"].mean()
above_100 = (inflation.loc["1981":"1994"] > 1).sum()
highest_year = inflation.idxmax()

# the price level of June 1994 as a multiple of January 1980
prices = economics.get_consumer_price_index(period="monthly")["Brazil"].astype(float)
prices.index = prices.index.astype(str)

times_since_1980 = prices.loc["1994-06"] / prices.loc["1980-01"]
year_to_june_1994 = prices.loc["1994-06"] / prices.loc["1993-06"] - 1
```
{% endcapture %}
{% include ft-chart.html id="brl-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Brazil per year on a log scale, 1950 to 2000" code=code_inflation mcp="What was the yearly inflation rate of Brazil in each year from 1980 to 1998 according to the Global Macro Database, and in how many of the years from 1981 to 1994 was it above 100 percent?" %}

**From 1981 to 1994 prices more than doubled every single year.**

A country can only live with numbers like these when almost everything is indexed. Since the 1960s Brazil had adjusted government bonds, taxes, rents and wages for past inflation, which the Brazilians call *correção monetária*. It protected people who had a contract or a bank account, but it also meant that last month's inflation was written into this month's wages and prices. Economists in Rio de Janeiro called this 'inertial' inflation in the early 1980s.[^arida] Once it is in place, inflation no longer needs a new cause each month, because the memory of the old one is enough to keep it going.

## Five Price Freezes Came and Went

The first answer to inertia was a freeze. If every price follows the one before, freezing all of them on the same day should break the chain. Monthly inflation from 1985 to 1996 shows how that went:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# rounding=12 keeps the index of the 1980s, which is a tiny number in reais
economics = Economics(start_date="1984-12-01", end_date="1996-12-31", rounding=12)

prices = economics.get_consumer_price_index(period="monthly")["Brazil"].astype(float)
prices.index = prices.index.astype(str)

monthly = prices.pct_change().loc["1985-01":"1996-12"]

# the months below 10% after the Cruzado plan of 28 February 1986
after_cruzado = monthly.loc["1986-03":]
back_above_10 = after_cruzado[after_cruzado > 0.10].index[0]
months_below_10 = len(after_cruzado.loc[:back_above_10]) - 1

above_50 = monthly[monthly > 0.50]
above_10_from_1987 = (monthly.loc["1987-01":"1994-06"] > 0.10).sum()
```
{% endcapture %}
{% include ft-chart.html id="brl-monthly" src="/assets/data/article-charts.json" label="Consumer price inflation in Brazil per month, January 1985 to December 1996" code=code_monthly mcp="How much did the monthly consumer price index of Brazil from the Bank for International Settlements rise in each month from January 1986 to January 1987, and in which month after March 1986 was the rise above 10 percent for the first time?" %}

**The Cruzado plan of 1986 held inflation down for nine months, and none of the four plans after it lasted more than three.**

The Cruzado plan froze prices and replaced the cruzeiro with a new currency, the cruzado, and for most of 1986 it seemed to work. By the end of the year inflation was back. None of the plans that followed, in 1987, 1989, 1990 and 1991, held for anywhere near as long. The harshest was the Collor plan of 1990, when the new president blocked most of the money in Brazilians' bank accounts for a year and a half.[^ayres]

Each freeze failed for much the same reason. On the day it starts, some prices and wages have just been raised and others were due to go up the week after, so it locks in winners and losers. The losers push to catch up as soon as the freeze is loosened, and shops learn to raise their prices early, before the next one comes. Next to that, the government kept spending more than it took in, so nothing underneath had changed.

## A Currency You Could Count In but Not Pay With

In May 1993 Fernando Henrique Cardoso, a sociologist, became minister of finance. He brought in a group of economists, among them Pérsio Arida and André Lara Resende, who had argued years before that the way out of inertia was a second, indexed currency next to the old one. Their plan started with the budget: a fund written into the constitution freed part of the tax revenue that had been earmarked for fixed purposes. Then, on 1 March 1994, came the *unidade real de valor*, the URV.

The URV was a unit you could count in but not pay with. Its value in cruzeiros reais, the currency of the day, was set every day and kept close to one dollar. Wages were converted into URV at their average buying power over the four months before, and new contracts of more than a month had to be written in it.[^urv] Shops showed prices in both units, while people kept paying in the old money at the rate of the day. Seen from the old money, the URV climbed for four months, and the price of a dollar climbed with it almost every day:

{% capture code_urv %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-12-01", end_date="1995-12-31", rounding=12)

# the BIS gives the whole series in reais; one real replaced 2,750 cruzeiros reais
dollar = economics.get_exchange_rates(period="daily")["Brazil"].astype(float).dropna()
dollar.index = dollar.index.astype(str)

cruzeiros_reais = dollar.loc["1994-01-03":"1994-06-30"] * 2750
change_per_day = cruzeiros_reais.pct_change().dropna()

days_up = (change_per_day > 0).sum()
average_per_day = change_per_day.mean()

prices = economics.get_consumer_price_index(period="monthly")["Brazil"].astype(float)
prices.index = prices.index.astype(str)

monthly = prices.pct_change().loc["1993-01":"1995-12"]
first_year = monthly.loc["1994-08":"1995-07"].mean()
```
{% endcapture %}
{% include ft-chart.html id="brl-urv" src="/assets/data/article-charts.json" label="Price of a US dollar in cruzeiros reais per day, 3 January to 30 June 1994, and consumer price inflation in Brazil per month, January 1993 to December 1995" code=code_urv mcp="How much did the monthly consumer price index of Brazil from the Bank for International Settlements rise in each month of 1994, and what was the average monthly rise from August 1994 to July 1995?" %}

**On 1 July 1994 the URV became the real, and within two months monthly inflation fell from almost 50% to below 2%.**

In URV terms, prices stood still over those months. By the end of June most of the economy was already counting in a stable unit, so swapping the cash in people's pockets was only the last step. No price was frozen. The difference with the five earlier plans is that wages had gone into the new unit at their recent average and prices had months to line up with it. As a result, nobody began with the new currency while still waiting to catch up on a wage or a price. That is my reading and the usual one in the literature. The data shows the drop and that it held, but it can't show why.

## Holding On to the Dollar Until 1999

A new currency needs something to hold it in place, and the real got the dollar. At first the central bank let the real be worth even more than a dollar. After [Mexico's devaluation of December 1994](/articles/tequila-crisis-1994) scared investors away from Latin America, it moved to a band, a range within which the real was allowed to trade, and let the real slide a little each month.[^franco] For four years the real then moved only slowly, until the start of 1999:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1994-07-01", end_date="1999-12-31", rounding=12)

dollar = economics.get_exchange_rates(period="daily")["Brazil"].astype(float).dropna()
dollar.index = dollar.index.astype(str)

lowest_day = dollar.idxmin()
last_day_below_one = dollar[dollar < 1].index[-1]
slide = dollar.loc["1999-01-12"] / dollar.loc["1994-07-01"] - 1
real_lost = 1 - dollar.loc["1999-01-12"] / dollar.loc["1999-03-03"]

# the policy rate at the end of each month next to inflation over 12 months
policy = economics.get_central_bank_policy_rate()["Brazil"].astype(float).dropna()
policy.index = policy.index.astype(str)
policy = policy.groupby(policy.index.str[:7]).last()

prices = economics.get_consumer_price_index(period="monthly")["Brazil"].astype(float)
prices.index = prices.index.astype(str)

rates = pd.DataFrame({"Policy rate": policy, "Inflation over 12 months": prices.pct_change(12)}).loc["1996-01":"1999-12"]
average_1996_to_1998 = rates.loc["1996-01":"1998-12"].mean()
prices_since_the_real = prices.loc["1998-12"] / prices.loc["1994-07"] - 1
```
{% endcapture %}
{% include ft-chart.html id="brl-real" src="/assets/data/article-charts.json" label="Price of a US dollar in reais per day, 1 July 1994 to 31 December 1999, and the policy rate of the central bank of Brazil next to consumer price inflation over 12 months, January 1996 to December 1999" code=code_real mcp="What was the exchange rate of the Brazilian real per US dollar on each day from 11 January 1999 to 5 March 1999 according to the Bank for International Settlements, and on which day was it highest?" %}

**Holding up the exchange rate took very high interest rates, year after year.**

Prices in Brazil were still rising faster than in America, so the country slowly became expensive for the rest of the world. To keep money coming in, the central bank kept its rate far above inflation, and it raised it further each time a crisis abroad scared investors, as in 1997, when the Asian currencies collapsed. After Russia defaulted on its debt in the summer of 1998, money left Brazil faster than a loan from the International Monetary Fund could replace it. In January 1999 the band was given up, and in seven weeks the real lost almost half of its value against the dollar.

In the Brazil of the 1980s a fall like this would have been in every wage and price within months. This time inflation over twelve months stayed below a tenth. My reading is that this is because monthly indexation had ended: the law behind the real no longer allowed contracts to be adjusted for inflation more than once a year.[^lei9069] A weak economy and a very high policy rate held prices down as well. From the middle of 1999 the central bank steered by an inflation target, with the real left to float.[^target]

## Growth Came Back With Stable Prices

Most countries pay for the end of a high inflation with a recession, but Brazil did not in the first years of the real:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1979-01-01", end_date="2000-12-31")

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Brazil"].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = (gdp_per_person / gdp_per_person.loc["1980"] * 100).loc["1980":]
growth = gdp_per_person.pct_change().loc["1981":]

below_1980 = level.loc["1992"] / 100 - 1
three_years = gdp_per_person.loc["1995"] / gdp_per_person.loc["1992"] - 1
after = growth.loc["1996":"1999"].mean()
since_1995 = gdp_per_person.loc["1999"] / gdp_per_person.loc["1995"] - 1
```
{% endcapture %}
{% include ft-chart.html id="brl-output" src="/assets/data/article-charts.json" label="Real GDP per person in Brazil with 1980 at 100, 1980 to 2000, and its change per year, 1981 to 2000" code=code_output mcp="What was the real GDP per capita of Brazil in each year from 1992 to 1999 according to the Global Macro Database, and how much did it change in each of those years?" %}

**In the three years around the real, output per person grew by about a tenth.**

That came after a decade of foreign debt problems and failed plans, in which output per person had gone backwards. When prices stop rising by 40% a month, a wage keeps its value until the end of the month, and people without an indexed bank account gained most from that. They started to buy, and spending rose quickly in the second half of 1994.

The years after show the cost of the exchange rate. From 1996 to 1999 output per person hardly grew at all. The data can't say how much of that was due to the high interest rates that defended the real and how much to the shocks from Asia and Russia. The two are hard to separate anyway, because high rates were the answer to those shocks for as long as the exchange rate had to hold.

## Then and Now: Two More Falls of the Real

After 1999 the real had no fixed rate to lean on, and it was tested twice more. In 2002 investors doubted whether the next government would keep paying the public debt, in the months before Luiz Inácio Lula da Silva won the presidential election. In 2014 and 2015 Brazil went through a deep recession and a budget crisis. The price of a dollar from 2000 to 2017, with inflation and the policy rate on the second and third tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31", rounding=12)

dollar = economics.get_exchange_rates(period="daily")["Brazil"].astype(float).dropna()
dollar.index = dollar.index.astype(str)
dollar = dollar.loc["2000-01-03":"2017-12-29"]

# the fall of the real in 2002 and from 2014 to 2015, from its strongest day to its weakest
lost_2002 = 1 - dollar.loc["2002-04-11"] / dollar.loc["2002-10-22"]
lost_2015 = 1 - dollar.loc["2014-06-27"] / dollar.loc["2015-09-24"]

prices = economics.get_consumer_price_index(period="monthly")["Brazil"].astype(float)
prices.index = prices.index.astype(str)
twelve_months = prices.pct_change(12).loc["2000-01":]

policy = economics.get_central_bank_policy_rate()["Brazil"].astype(float).dropna()
policy.index = policy.index.astype(str)
policy = policy.groupby(policy.index.str[:7]).last()

to_2025 = pd.DataFrame({"Inflation over 12 months": twelve_months, "Policy rate": policy}).loc["2000-01":"2025-12"]
rates = to_2025.loc["2000-01":"2017-12"]

peak_2003 = twelve_months.loc["2002":"2004"].max()
peak_2016 = twelve_months.loc["2015":"2017"].max()
highest_month = prices.pct_change().loc["2000-01":"2017-12"].max()

# where inflation stood at the end of 2025, and its peak after the pandemic
december_2025 = twelve_months.loc["2025-12"]
peak_2022 = twelve_months.loc["2020":"2025"].agg(["max", "idxmax"])
```
{% endcapture %}
{% include ft-chart.html id="brl-then-now" src="/assets/data/article-charts.json" label="Price of a US dollar in reais per day, 3 January 2000 to 29 December 2017, and consumer price inflation over 12 months next to the policy rate of the central bank of Brazil, January 2000 to December 2025" code=code_then_now mcp="What was the highest exchange rate of the Brazilian real per US dollar in 2002 and in 2015 according to the Bank for International Settlements, and on which days were those highs, and how much did Brazil's consumer price index rise in the 12 months to December 2025?" %}

**Both times the real lost more than 40% of its value, and inflation came back down within about two years.**

Each time the central bank raised its rate and kept it high until prices calmed down, which is what the inflation target asked of it. After the pandemic inflation rose again, as it did in most of the world, and the bank raised its rate once more. In December 2025 inflation over twelve months was 4.3%, with the policy rate at 15%.

For anyone who looks at a country that has just brought down high inflation, the first year says little, because a freeze and a new currency both bring inflation down fast. The real test comes with the first large fall of the currency. The series to watch then is inflation over twelve months next to the size of the fall, and how long it takes to come back down. If contracts start to follow last month's prices again, that is where it would show first.

[^arida]: [Pérsio Arida and André Lara-Resende, Inertial Inflation and Monetary Reform in Brazil, PUC-Rio, 1985](https://www.econ.puc-rio.br/api/uploads/adm/trabalhos/files/td85.pdf){:target="_blank"}
[^ayres]: [Ayres, Garcia, Guillen and Kehoe, The Monetary and Fiscal History of Brazil, 1960-2016, Federal Reserve Bank of Minneapolis, 2018](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-brazil-1960-2016){:target="_blank"}
[^urv]: [Law 8,880 of 27 May 1994 on the URV, articles 10 and 19 (Portuguese)](https://www.planalto.gov.br/ccivil_03/leis/l8880.htm){:target="_blank"}
[^franco]: [Gustavo Franco, The Real Plan and the Exchange Rate, Princeton Essays in International Finance 217, 2000](https://ies.princeton.edu/pdf/E217.pdf){:target="_blank"}
[^lei9069]: [Law 9,069 of 29 June 1995 on the Plano Real, article 28 (Portuguese)](https://www.planalto.gov.br/ccivil_03/leis/l9069.htm){:target="_blank"}
[^target]: [Decree 3,088 of 21 June 1999 on inflation targets (Portuguese)](https://www.planalto.gov.br/ccivil_03/decreto/d3088.htm){:target="_blank"}

### Data and method

**Source:** the monthly consumer price index of Brazil, the daily price of a US dollar in reais and the central bank's policy rate come from the Bank for International Settlements, 1980 to 2017, and up to December 2025 for the third tab of the last chart. Yearly inflation and real GDP per person come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1950 to 2000.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The monthly index and the dollar rate are in reais for the whole period, also for the years of the cruzeiro, the cruzado, the cruzado novo and the cruzeiro real. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the monthly rate is the change in the index on the month before, and inflation over 12 months the change on the same month a year before. The dollar rate of the first half of 1994 is multiplied by 2,750 to show it in cruzeiros reais. What the real lost is one minus the dollar rate at the start divided by the dollar rate at the end. The policy rate is the last value of each month. Output per person is set to 100 in 1980.

**Limits:** the dollar rate is the one the Bank for International Settlements reports and it can differ a little from the official rate of a day: on 30 June 1994 it gives 2,681 cruzeiros reais where the URV was 2,750. The policy rate in the database is not comparable before 1996, so I left those years out. The contents and dates of the plans, the working of the URV and the events of 1999, 2002 and 2015 come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Joao Ayres, Marcio Garcia, Diogo Guillen and Patrick Kehoe, "[The Monetary and Fiscal History of Brazil, 1960-2016](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-brazil-1960-2016){:target="_blank"}" (Federal Reserve Bank of Minneapolis, Staff Report 575, 2018), which follows the budget, the debt and the money behind each plan. Gustavo Franco, "[The Real Plan and the Exchange Rate](https://ies.princeton.edu/pdf/E217.pdf){:target="_blank"}" (Princeton Essays in International Finance 217, 2000), the account of the exchange rate policy by the central bank president who left on 13 January 1999. Pérsio Arida and André Lara-Resende, "[Inertial Inflation and Monetary Reform in Brazil](https://www.econ.puc-rio.br/api/uploads/adm/trabalhos/files/td85.pdf){:target="_blank"}" (PUC-Rio, Texto para Discussão 85, 1985), the proposal for an indexed currency next to the old one.

{% include ft-charts-script.html %}
