---
title: "Brazil's Plano Real: From 47% a Month to 2% in 1994"
seo_title: "Plano Real: How Brazil Ended Its Inflation in 1994"
date: 2028-06-20 15:00:00 +0200
last_modified_at: 2028-06-20
permalink: /articles/plano-real-brazil-1994
excerpt: "Consumer prices in Brazil rose 47.4% in June 1994 and 1.9% in August. Five plans with price freezes had failed before. The Plano Real froze nothing: it let the country move its wages and prices into a new unit of account four months before that unit became the currency."
description: "Brazil's Plano Real of 1994 in data: monthly inflation fell from 47.4% in June to 1.9% in August, after 14 years above 100% a year and five failed plans."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Brazil froze its prices five times between 1986 and 1991 and inflation came back within nine months each time. The sixth plan froze nothing and started with a unit that nobody could pay with."
key_points:
  - "Consumer prices in Brazil rose 47.4% in June 1994, 6.8% in July and 1.9% in August, after one real replaced 2,750 cruzeiros reais on 1 July 1994."
  - "Yearly inflation was above 100% in each of the 14 years from 1981 to 1994. Five plans between 1986 and 1991 kept the monthly rate below 10% for nine months at most."
  - "The managed exchange rate behind the real ended on 15 January 1999. The real lost 45.0% against the dollar in seven weeks, and inflation over 12 months peaked at 8.9% in December 1999."
cover:
  image: /assets/images/articles/plano-real-brazil-1994/cover.jpg
  alt: "A tall office tower of dark glass blocks around a pale concrete core, seen from below against a clear evening sky, with a lit street lamp on the left."
  credit: "Head office of the Banco Central do Brasil in Brasília, February 2015, photo by Senado Federal, CC BY 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Edif%C3%ADcio_sede_do_Banco_Central_do_Brasil_(16607833736).jpg"
  position: "50% 50%"
  creator: "Senado Federal"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In June 1994 consumer prices in Brazil rose 47.4% in one month. In July they rose 6.8% and in August 1.9%, and over the twelve months that followed the average was 2.0% a month.

How did Brazil stop an inflation that five plans between 1986 and 1991 had failed to stop? The Plano Real did it without a price freeze. On 1 March 1994 the government introduced a unit of account that followed the dollar from day to day, and for four months wages and contracts were set in it and prices were quoted in it, while people kept paying in the old money. On 1 July 1994 that unit became the currency, the real. It matters because inflation at this level keeps itself going: every wage and price follows last month's inflation, and a plan has to break that link without leaving half the country behind the other half. I follow prices and the dollar with data from the Bank for International Settlements, and yearly inflation and output per person with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, from 1950 to 2017.

## Prices More Than Doubled in 14 Years in a Row

The 47.4% of June 1994 was the end of a very long run. Consumer prices in Brazil rose more than 10% in each of the 44 years from 1953 to 1996, with an average of 33.8% a year from 1953 to 1979. Inflation per year, on a log scale:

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

**Prices more than doubled in each of the 14 years from 1981 to 1994, with 2,947.7% in 1990 as the highest.** In the monthly index, the price level of June 1994 was about 105 billion times that of January 1980. In the twelve months before the real, prices rose 4,922.5%.

A country can only live with numbers like these when almost everything is indexed. Brazil had adjusted government bonds, taxes, rents and wages for past inflation since the 1960s, which the Brazilians call *correção monetária*. It protected people who had a bank account or a contract, and it also meant that last month's inflation was written into this month's wages and prices. Economists in Rio de Janeiro named this inertial inflation in the early 1980s. With it, inflation no longer needs a new cause each month, because the memory of the old one is enough.

## Five Plans Kept Inflation Below 10% for Nine Months at Most

The first answer to inertia was a price freeze. If every price follows the last one, freezing all of them on the same day should stop the chain. Monthly inflation from 1985 to 1996 shows how that went:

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

The Cruzado plan of 28 February 1986 froze prices and replaced 1,000 cruzeiros with one cruzado. Monthly inflation went from 12.7% in February to 0.8% in April, and it was back at 11.7% in December. **The Cruzado plan kept monthly inflation below 10% for nine months, and none of the four plans after it managed more than three.** The Bresser plan of June 1987 got three months, the Verão plan of January 1989 two, the Collor plan of March 1990 one and the second Collor plan of January 1991 two.

Each failure was worse than the one before. Prices rose more than 50% a month from December 1989 to March 1990, with 82.4% in March, and the Collor plan that followed blocked most of the money in bank accounts for 18 months. From January 1987 to June 1994 monthly inflation was above 10% in 82 of 90 months.

On the day of a freeze some prices and wages have just been raised and others were due the week after, so it locks in winners and losers. The losers push to catch up as soon as it is loosened, and by then shops have learned to raise prices early before the next freeze comes. Next to that, the government's deficit was still there in all five cases.

## A Unit of Account Came Four Months Before the Currency

Fernando Henrique Cardoso became minister of finance in May 1993 and brought in a group of economists, among them Pérsio Arida and André Lara Resende, who had proposed in 1984 to end inertia with a second, indexed currency next to the old one. Their plan had three steps. The first was the budget, with a fund written into the constitution on 1 March 1994 that freed part of the revenue it had earmarked. The second was the *unidade real de valor*, the URV, on 1 March 1994.

The URV was a unit you could count in and not pay with. Its value in cruzeiros reais, the currency of the day, was set every day and kept close to one dollar. Wages were converted into URV on 1 March, at their average buying power of the four months before. New contracts of more than 30 days had to be written in URV from 15 March, and shops quoted prices in both units. Payment was still in cruzeiros reais, at the rate of the day. The price of a dollar in cruzeiros reais shows what the URV looked like from the old currency, with monthly inflation on the second tab:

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

A dollar cost 331 cruzeiros reais on 3 January 1994 and 2,698 on 29 June. It rose on 118 of the 122 trading days in between, by 1.7% a day on average. Everything quoted in URV stood still against the dollar over those months, while the money people paid with lost about 30% of its buying power every month. By the end of June most of the economy was counting in a stable unit. One real stood for 2.75 trillion of the cruzeiros of 1985, after three currency changes that each took off three zeros.

**On 1 July 1994 one real replaced 2,750 cruzeiros reais, the value of the URV on its last day, and monthly inflation went from 47.4% in June to 6.8% in July and 1.9% in August.** No price was frozen. The difference with the five earlier plans is that wages had gone into the new unit at their own average and prices had four months to line up with it, so nobody started the new currency with a wage or a price to catch up on. That is my reading of it and the usual one in the literature. The data shows the drop, and that it held: the highest month in the first year was 2.8%.

## The Real Lost 45% in 1999 and Inflation Stayed Below 9%

A new currency needs something that holds it in place, and the real got the dollar. The central bank set a ceiling of one real for a dollar and let the real rise below it. A dollar cost 0.828 reais on 14 October 1994 and stayed below one real until 11 June 1996. After [Mexico's devaluation of December 1994](/articles/tequila-crisis-1994) the bank made its band formal, in March 1995, and let the real slide a little each month. The price of a dollar per day, with the policy rate and inflation on the second tab:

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

On 12 January 1999 a dollar cost 1.2108 reais, 27.5% more than on the first day of the real. Consumer prices had risen 59.2% between July 1994 and December 1998, so Brazil had become expensive for the rest of the world. Holding the rate took high interest. The policy rate at the end of the month averaged 25.7% from 1996 to 1998, against inflation of 8.7% on average over the same months, and it was 46.0% in November 1997 after the Asian devaluations. The current account went from a deficit of 0.2% of GDP in 1994 to 4.0% in 1998.

After Russia's default of August 1998 money left faster than a loan from the International Monetary Fund could replace it. The band was widened on 13 January 1999 and given up on 15 January. **By 3 March 1999 a dollar cost 2.20 reais, which means the real had lost 45.0% of its dollar value in seven weeks, and inflation over 12 months peaked at 8.9% in December 1999.**

In the Brazil of the 1980s a fall of the currency like this would have been in every wage and price within a few months. In 1999 that didn't happen, and my reading is that the end of indexation is why. The law behind the real no longer allowed contracts to be adjusted for inflation more than once a year. The economy was also weak and the policy rate was 42.0% at the end of March 1999, and both held prices down as well. From June 1999 the central bank steered on an inflation target, with a floating real.

## Output per Person Grew 10.4% in Three Years

Most countries pay for the end of a high inflation with a recession, and in its first years Brazil did not. Real GDP per person with 1980 at 100, with the change per year on the second tab:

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

In 1992 output per person was 7.7% below 1980, after a decade of foreign debt problems and failed plans. **From 1992 to 1995 it grew 10.4%, with 4.2% in 1994, the year of the real.** When prices stop rising 40% a month, a wage keeps its value until the end of the month, and people who had no indexed bank account gained most from that. Spending rose quickly in the second half of 1994.

The years after show the cost of the exchange rate. Output per person grew 0.1% a year on average from 1996 to 1999, and in 1999 it was 0.5% above 1995. The data can't split that between the interest rates that defended the real and the shocks from Asia and Russia, but the first were the answer to the second for as long as the rate had to hold.

## Then and Now: The Real Lost More Than 40% Twice and Inflation Peaked at 17.2%

After 1999 the real had no exchange rate to lean on, and it was tested twice more. The price of a dollar from 2000 to 2017, with inflation and the policy rate on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2017-12-31", rounding=12)

dollar = economics.get_exchange_rates(period="daily")["Brazil"].astype(float).dropna()
dollar.index = dollar.index.astype(str)
dollar = dollar.loc["2000-01-03":]

# the fall of the real in 2002 and from 2014 to 2015, from its strongest day to its weakest
lost_2002 = 1 - dollar.loc["2002-04-11"] / dollar.loc["2002-10-22"]
lost_2015 = 1 - dollar.loc["2014-06-27"] / dollar.loc["2015-09-24"]

prices = economics.get_consumer_price_index(period="monthly")["Brazil"].astype(float)
prices.index = prices.index.astype(str)
twelve_months = prices.pct_change(12).loc["2000-01":]

policy = economics.get_central_bank_policy_rate()["Brazil"].astype(float).dropna()
policy.index = policy.index.astype(str)
policy = policy.groupby(policy.index.str[:7]).last()

rates = pd.DataFrame({"Inflation over 12 months": twelve_months, "Policy rate": policy}).loc["2000-01":"2017-12"]

peak_2003 = twelve_months.loc["2002":"2004"].max()
peak_2016 = twelve_months.loc["2015":"2017"].max()
highest_month = prices.pct_change().loc["2000-01":].max()
```
{% endcapture %}
{% include ft-chart.html id="brl-then-now" src="/assets/data/article-charts.json" label="Price of a US dollar in reais per day, 3 January 2000 to 29 December 2017, and consumer price inflation over 12 months next to the policy rate of the central bank of Brazil, January 2000 to December 2017" code=code_then_now mcp="What was the highest exchange rate of the Brazilian real per US dollar in 2002 and in 2015 according to the Bank for International Settlements, and on which days were those highs?" %}

In 2002 investors doubted whether the next government would pay the public debt. A dollar went from 2.27 reais on 11 April to 3.97 on 22 October, five days before Luiz Inácio Lula da Silva won the election, so the real lost 42.9%. From 27 June 2014 to 24 September 2015, in a deep recession and a budget crisis, a dollar went from 2.20 to 4.21 reais and the real lost 47.8%.

**Inflation over 12 months peaked at 17.2% in May 2003 and at 10.7% in January 2016.** The central bank raised its policy rate to 26.5% in February 2003 and to 14.25% in July 2015, and inflation was below 8% again in January 2004 and at 2.9% in December 2017. The highest single month in these 18 years was 3.0%, in November 2002. Before the real, Brazil had not had a month that low since October 1986.

For anyone who looks at a country after a stabilisation, the first year says little, because a freeze and a new currency both bring inflation down fast. The test comes with the first large fall of the currency after it. The series to watch then is inflation over 12 months next to the size of the fall, and how many months it takes to come back down. In Brazil a fall of more than 40% gave a peak of 8.9%, 17.2% and 10.7% in three tries. If contracts start to follow last month's prices again, that number goes up, and it would show there before it shows anywhere else.


### Data and method

**Source:** the monthly consumer price index of Brazil, the daily price of a US dollar in reais and the central bank's policy rate come from the Bank for International Settlements, 1980 to 2017. Yearly inflation and real GDP per person come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1950 to 2000. The current account figures in the text are from the same database.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The monthly index and the dollar rate are in reais for the whole period, also for the years of the cruzeiro, the cruzado, the cruzado novo and the cruzeiro real. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the monthly rate is the change in the index on the month before, and inflation over 12 months the change on the same month a year before. The dollar rate of the first half of 1994 is multiplied by 2,750 to show it in cruzeiros reais. What the real lost is one minus the dollar rate at the start divided by the dollar rate at the end. The policy rate is the last value of each month. Output per person is set to 100 in 1980.

**Limits:** the dollar rate is the one the Bank for International Settlements reports and it can differ a little from the official rate of a day: on 30 June 1994 it gives 2,681 cruzeiros reais where the URV was 2,750. The policy rate in the database is not comparable before 1996, so I left those years out. The contents and dates of the plans, the working of the URV and the events of 1999, 2002 and 2015 come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Joao Ayres, Marcio Garcia, Diogo Guillen and Patrick Kehoe, "[The Monetary and Fiscal History of Brazil, 1960-2016](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-brazil-1960-2016){:target="_blank"}" (Federal Reserve Bank of Minneapolis, Staff Report 575, 2018), which follows the budget, the debt and the money behind each plan. Gustavo Franco, "[The Real Plan and the Exchange Rate](https://ies.princeton.edu/pdf/E217.pdf){:target="_blank"}" (Princeton Essays in International Finance 217, 2000), the account of the exchange rate policy by the central bank president who left on 13 January 1999. Pérsio Arida and André Lara-Resende, "[Inertial Inflation and Monetary Reform in Brazil](https://www.econ.puc-rio.br/api/uploads/adm/trabalhos/files/td85.pdf){:target="_blank"}" (PUC-Rio, Texto para Discussão 85, 1985), the proposal for an indexed currency next to the old one.

{% include ft-charts-script.html %}
