---
title: "Argentina's Hyperinflation of 1989: 3,079% in One Year"
seo_title: "Argentina's Hyperinflation of 1989 and 1990 in Data"
date: 2030-08-06 15:00:00 +0200
last_modified_at: 2029-02-13
permalink: /articles/argentina-hyperinflation-1989
excerpt: "In 1989 prices in Argentina almost tripled in a single month, after two plans to stop inflation had failed. The third plan tied the peso to the dollar by law."
description: "Argentina's hyperinflation of 1989 in data: prices rose 3,079.5% in a year and 196.6% in July 1989, base money grew 5,169%, and the peg of April 1991 ended it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By the late 1980s Argentines had lived with high inflation for more than a decade. Twice their government stopped it, and twice it came back worse."
cover:
  image: /assets/images/articles/argentina-hyperinflation-1989/cover.jpg
  alt: "The white stone top of an old bank building in Buenos Aires seen from the street, with a large clock under a pediment and a statue on each side."
  credit: "Clock on the central bank's building in Buenos Aires, built as the Banco Hipotecario de la Provincia de Buenos Aires, 2016, photo by Matías Profeta, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Canco_Central_de_la_Rep%C3%BAblica_Argentina.jpg"
  position: "50% 50%"
  creator: "Matías Profeta"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the winter of 1989 prices in Argentina changed from one week to the next. At the end of May shops were looted in several cities, and early in July the president handed power to his successor months before his term was over. That month the price level almost tripled. Argentina had stopped its inflation twice in the four years before, both times with a new plan that seemed to work. This is the story of why both failed, and of the third plan that held. I follow prices and the dollar month by month with data from the Bank for International Settlements, and yearly inflation, base money and output per person with the Global Macro Database, from 1970 to 1998.

## A Country That Had Learned to Live With Inflation

The hyperinflation of 1989 came at the end of a long run. In the early 1970s prices in Argentina rose by more than a third a year on average, which was high for the time but still something people could plan around. That changed in 1975, when the government of Isabel Perón devalued the peso and raised the prices of fuel, transport and electricity in one go, a shock known as the Rodrigazo after the economy minister, Celestino Rodrigo. How fast prices rose each year, from the early 1970s to well after the hyperinflation:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1995-12-31")

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")["Argentina"].astype(float)
inflation.index = inflation.index.astype(str)

before = inflation.loc["1970":"1974"].mean()
above_100 = (inflation.loc["1975":"1991"] > 1).sum()
times_1989 = 1 + inflation.loc["1989"]
per_month_1989 = times_1989 ** (1 / 12) - 1

# what 100 pesos of 1974 buy in each later year, and the price level with 1974 at 1
economics_from_1974 = Economics(start_date="1974-01-01", end_date="1995-12-31", rounding=12)

purchasing_power = economics_from_1974.get_purchasing_power(countries="Argentina", period="yearly")["Argentina"].astype(float)
purchasing_power.index = purchasing_power.index.astype(str)

price_level = 100 / purchasing_power

# the same yearly series after the hyperinflation, up to 2025
economics_to_2025 = Economics(start_date="1990-01-01", end_date="2025-12-31")

after_the_peg = economics_to_2025.get_inflation_rate(period="yearly")["Argentina"].astype(float)
after_the_peg.index = after_the_peg.index.astype(str)
after_the_peg = after_the_peg.loc["1992":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="arh-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Argentina per year on a log scale, 1970 to 1995, the consumer price level with 1974 at 1, 1974 to 1995, and inflation per year from 1992 to 2025" code=code_inflation mcp="What was the yearly inflation rate of Argentina in each year from 1970 to 2025 according to the Global Macro Database, and in how many of the years from 1975 to 1991 was it above 100 percent?" %}

**From 1975 to 1991 prices more than doubled in every year but one.**

Governments kept replacing the currency with a new one with fewer zeros. The peso argentino of 1983 replaced the old peso, the austral of 1985 replaced the peso argentino, and the peso of 1992 replaced the austral. Counting an earlier change in 1970, these reforms had taken thirteen zeros off the currency by 1992.[^bn][^bcra] Taken together, that means something that cost one peso in 1974 cost billions of them by 1991, counted as if the zeros had never been removed.

Once the hyperinflation was over, prices hardly moved in the late 1990s. Inflation returned after the peg ended in 2002 and climbed through the 2010s, and in 2023 and 2024 it was above 100% again, for the first time since 1991. Even then no month came close to the rates of 1989. In 2025 prices rose about 43%.

## Two Plans Stopped Prices for a While

Raúl Alfonsín became president in December 1983, the first elected president after seven years of military rule, and he inherited inflation of several hundred percent a year. In June 1985 his government launched the Austral plan: a new currency, a freeze of wages and prices, and a fixed price for the dollar. Three years later, in August 1988, came the Primavera plan, a weaker version with price controls and a managed exchange rate. Monthly inflation around both plans, with the third plan of 1991 next to them:

{% capture code_plans %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1984-01-01", end_date="1994-12-31", rounding=12)

prices = economics.get_consumer_price_index(period="monthly")["Argentina"].astype(float)
prices.index = prices.index.astype(str)
monthly = prices.pct_change()


def around(series: pd.Series, month: str, before: int, after: int) -> pd.Series:
    """The series from some months before a month to some months after it, by months since that month."""
    position = series.index.get_loc(month)
    part = series.iloc[position - before : position + after + 1]
    return pd.Series(part.to_numpy(), index=range(-before, after + 1))


plans = pd.DataFrame(
    {
        "Austral, June 1985": around(monthly, "1985-06", 6, 30),
        "Primavera, August 1988": around(monthly, "1988-08", 6, 30),
        "Convertibility, April 1991": around(monthly, "1991-04", 6, 30),
    }
)

first_year = plans.loc[1:12].mean()
third_year = around(monthly, "1991-04", 0, 36).loc[25:36].mean()
austral_back_above_10 = plans["Austral, June 1985"].loc[1:][plans["Austral, June 1985"].loc[1:] > 0.10].index[0]
highest_after_the_peg = plans["Convertibility, April 1991"].loc[1:].max()
```
{% endcapture %}
{% include ft-chart.html id="arh-plans" src="/assets/data/article-charts.json" label="Consumer price inflation in Argentina per month from six months before to 30 months after the Austral plan of June 1985, the Primavera plan of August 1988 and the Convertibility plan of April 1991" code=code_plans mcp="How much did the monthly consumer price index of Argentina from the Bank for International Settlements rise in each month from June 1985 to July 1987, and in which month after June 1985 was the rise above 10 percent for the first time?" %}

**Both plans brought inflation down within weeks, and neither could keep it there.**

The Austral plan worked for about two years. The freeze was loosened in 1986, prices crept up, and by the middle of 1987 monthly inflation was above 10% again. The Primavera plan held for about half a year. What both plans had left alone was the central bank. It kept creating money for the government's deficit and, according to economists who have studied these years, also to cover much of the high interest that banks paid on deposits. The frozen prices were sitting on top of money that kept growing.

## The Winter of 1989

Early in February 1989 the austral fell sharply against the dollar and the Primavera plan broke down. The presidential election of May was won by Carlos Menem, the Peronist candidate, and in the weeks after it the price of food rose so fast that crowds looted supermarkets in Rosario and around Buenos Aires. The government declared a state of siege for a month, and in July Alfonsín handed over to Menem months ahead of schedule.[^riots] Consumer prices per month:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# rounding=12 keeps the index of the 1980s, which is a tiny number in the pesos of 1992
economics = Economics(start_date="1987-01-01", end_date="1991-12-31", rounding=12)

prices = economics.get_consumer_price_index(period="monthly")["Argentina"].astype(float)
prices.index = prices.index.astype(str)

monthly = prices.pct_change().loc["1988-01":"1991-12"]

above_50 = monthly[monthly > 0.50]
times_in_a_year = prices.loc["1990-03"] / prices.loc["1989-03"]
december_to_december = prices.loc["1989-12"] / prices.loc["1988-12"] - 1
year_before_the_peg = prices.loc["1991-03"] / prices.loc["1990-03"] - 1
```
{% endcapture %}
{% include ft-chart.html id="arh-monthly" src="/assets/data/article-charts.json" label="Consumer price inflation in Argentina per month, January 1988 to December 1991" code=code_monthly mcp="How much did the monthly consumer price index of Argentina from the Bank for International Settlements rise in each month from January 1989 to March 1990, and in which of those months did it rise more than 50 percent?" %}

**In July 1989 the price level almost tripled in a single month.**

Economists call it a hyperinflation when prices rise more than 50% in a month, a line drawn by Phillip Cagan in the 1950s. Argentina crossed it in two bursts of three months. The first ended after Menem's government devalued and then held the dollar steady, and by October monthly inflation was down to a few percent. That calm lasted only a few months. At the end of December, with prices rising fast again, the government announced what became known as the Bonex plan: time deposits (savings put away for a fixed term) above a million australes were swapped for government bonds that would be repaid only ten years later.[^bonex] It ended the high interest the central bank had been paying for, at the expense of the savers. After a second burst in early 1990, the worst of it was over, though prices still rose almost fourfold in the following year.

## Money Nobody Wanted to Keep

Base money is the money a central bank creates itself: the notes and coins, plus what banks hold with it. How base money, prices and the dollar moved from the Austral plan onwards:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1984-01-01", end_date="1995-12-31", rounding=12)

# base money at the end of each year
money = economics.get_money_supply()["M0"]["Argentina"].astype(float)
money.index = money.index.astype(str)

# the consumer price index and the price of a dollar in December of each year
prices = economics.get_consumer_price_index(period="monthly")["Argentina"].astype(float)
dollar = economics.get_exchange_rates(period="monthly")["Argentina"].astype(float)
prices.index = prices.index.astype(str)
dollar.index = dollar.index.astype(str)
prices = pd.Series({month[:4]: value for month, value in prices.items() if month.endswith("-12")})
dollar = pd.Series({month[:4]: value for month, value in dollar.items() if month.endswith("-12")})

levels = pd.DataFrame({"Base money": money, "Consumer prices": prices, "Price of a dollar": dollar}).loc["1985":"1995"]
index = levels / levels.loc["1985"] * 100
change = levels.pct_change()

real_base_money = index["Base money"] / index["Consumer prices"] * 100
fall_to_1990 = real_base_money.loc["1990"] / 100 - 1
rise_to_1994 = real_base_money.loc["1994"] / real_base_money.loc["1990"] - 1
```
{% endcapture %}
{% include ft-chart.html id="arh-money" src="/assets/data/article-charts.json" label="Base money, consumer prices and the price of a US dollar in Argentina with 1985 at 100 on a log scale, and base money divided by consumer prices, 1985 to 1995" code=code_money mcp="What was the M0 money supply of Argentina at the end of each year from 1985 to 1995 according to the Global Macro Database, and how much did it grow in each of those years?" %}

**The faster the central bank printed, the less of its money people were willing to hold.**

In 1989 base money grew more than fiftyfold, and people tried to get rid of it as fast as they could. Someone who expects prices to rise by half within a month spends their pay the day they get it, or changes it into dollars. Divided by prices, base money shows how much buying power households and banks kept in australes. This is called real base money, and it fell by more than half between 1985 and 1990. With less of its money held, every new batch the central bank printed pushed prices up faster, and the government got less out of the printing press each year and had to run it harder.

## A Law That Tied the Peso to the Dollar

Domingo Cavallo became minister of economy early in 1991, and within two months Congress passed the Convertibility law. From April a dollar cost 10,000 australes, the central bank had to sell dollars at that rate to anyone who asked, and its reserves, the dollars and other foreign money it holds, had to be worth at least the whole of the base money.[^law] In practice the central bank could no longer create money to lend to the government. A year later the austral made way for a new peso, worth one dollar. In the first months of the Convertibility plan inflation came down much as it had under the Austral plan of 1985, but after April 1991 no month went above about 3%.

**The earlier plans had fixed the price of the dollar, and this one also took away the printing press.**

My reading is that this was the difference that counted, and the money in those years supports it. Real base money rose again from 1991. Every new peso was issued against a dollar someone brought to the central bank, so fast money growth now meant people coming back to the currency.

## A Lost Decade for Living Standards

The years of very high inflation were also years in which Argentines got poorer. How output per person moved from 1970 to the late 1990s:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1998-12-31")

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Argentina"].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = gdp_per_person / gdp_per_person.loc["1980"] * 100
growth = gdp_per_person.pct_change()

fall = level.loc["1990"] / 100 - 1
lowest_year = level.idxmin()
growth_after = growth.loc["1991":"1994"].mean()
back_above_1980 = level.loc["1981":][level.loc["1981":] > 100].index[0]
```
{% endcapture %}
{% include ft-chart.html id="arh-output" src="/assets/data/article-charts.json" label="Real GDP per person in Argentina with 1980 at 100, 1970 to 1998, and its change per year, 1975 to 1998" code=code_output mcp="What was the real GDP per capita of Argentina in each year from 1980 to 1998 according to the Global Macro Database, and how much did it change in each of those years?" %}

**In 1990 output per person was about a fifth lower than in 1980.**

Not all of that loss was due to inflation. Like the rest of Latin America, Argentina lost access to foreign loans in 1982, when Mexico could no longer pay its debts, and it paid interest on a large foreign debt for the rest of the decade. The data can't separate the effect of the debt from that of inflation, and the two fed each other, because that interest was one of the bills the central bank ended up paying.

The recovery after 1991 was fast, and by 1994 output per person was back above its level of 1980. Then [Mexico's devaluation of December 1994 spread to other emerging markets](/articles/tequila-crisis-1994) and money left Argentina. Because every peso was backed by a dollar, each dollar that left the country took money out of the economy, which shrank in 1995. Stable prices came with a rule that passed a foreign shock straight on to the economy at home.

## Then and Now: Brazil Took the Same Road in 1994

Three years later it was Brazil's turn to fight very high inflation, with prices rising by close to half in a month. On 1 July 1994 it introduced a new currency, the real, with a dollar rate it managed closely.[^real] How prices in both countries behaved in the months after each plan:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="1998-12-31", rounding=12)

prices = economics.get_consumer_price_index(period="monthly")[["Argentina", "Brazil"]].astype(float)
dollar = economics.get_exchange_rates(period="monthly")[["Argentina", "Brazil"]].astype(float)
prices.index = prices.index.astype(str)
dollar.index = dollar.index.astype(str)
monthly = prices.pct_change()


def around(series: pd.Series, month: str, before: int, after: int) -> pd.Series:
    """The series from some months before a month to some months after it, by months since that month."""
    position = series.index.get_loc(month)
    part = series.iloc[position - before : position + after + 1]
    return pd.Series(part.to_numpy(), index=range(-before, after + 1))


# inflation per month by months since the plan: Argentina to September 1995, Brazil to December 1998
inflation = pd.DataFrame({"Argentina, from April 1991": around(monthly["Argentina"], "1991-04", 12, 53), "Brazil, from July 1994": around(monthly["Brazil"], "1994-07", 12, 53)})
first_year = inflation.loc[1:12].mean()

# the price of a dollar, with the month of the plan at 100
rate = pd.DataFrame({"Argentina, from April 1991": around(dollar["Argentina"], "1991-04", 0, 53), "Brazil, from July 1994": around(dollar["Brazil"], "1994-07", 0, 53)})
rate = rate / rate.loc[0] * 100

# prices and the dollar over the same 53 months
prices_argentina = prices["Argentina"].loc["1995-09"] / prices["Argentina"].loc["1991-04"] - 1
prices_brazil = prices["Brazil"].loc["1998-12"] / prices["Brazil"].loc["1994-07"] - 1
dollar_change = rate.loc[53] / 100 - 1
brazil_last_year = prices["Brazil"].loc["1998-12"] / prices["Brazil"].loc["1997-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="arh-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation per month in Argentina by months since April 1991 and in Brazil by months since July 1994, and the price of a US dollar in pesos and reais with the month of each plan at 100" code=code_then_now mcp="How much did the monthly consumer price index of Brazil from the Bank for International Settlements rise in June 1994, in July 1994 and per month on average from August 1994 to July 1995, and how much did it rise from December 1997 to December 1998?" %}

**Brazil's prices came down as quickly as Argentina's had, to about 2% a month within a year.**

The two plans differed in how they treated the exchange rate. Argentina's peso hardly moved against the dollar, while Brazil's real first gained against it and from 1995 slid a little at a time. In both countries prices at home kept rising for years after the rate was fixed, because inflation comes down over months and not in a day, so both currencies became expensive compared with the rest of the world. In the end both pegs broke. Brazil devalued the real sharply in January 1999, and Argentina gave up its rate of one peso to the dollar in January 2002, in the middle of a default.

For anyone who looks at a country that has just fixed its exchange rate to stop inflation, the monthly price index tells you the least, because every plan in this article brought monthly inflation down within three months. It is better to watch how fast base money grows compared with the central bank's reserves. That shows whether the bank has stopped paying for the budget. Real base money is worth watching too, because it rises when people trust the currency again. A slower measure comes after that: how much prices at home have risen since the rate was fixed, which is the price exporters pay for the peg.

[^bn]: [Francisco Buera and Juan Pablo Nicolini, The Monetary and Fiscal History of Argentina, 1960-2017, Federal Reserve Bank of Minneapolis Staff Report 580](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-argentina-1960-2017){:target="_blank"}
[^bcra]: [Banco Central de la República Argentina, Billetes y monedas, emisiones anteriores](https://www.bcra.gob.ar/billetes-y-monedas-emisiones-anteriores/){:target="_blank"}
[^riots]: [Human Rights Watch, World Report 1989: Argentina](https://www.hrw.org/legacy/reports/1989/WR89/Argentin.htm){:target="_blank"}
[^bonex]: [Chequeado, ¿Qué fue el Plan Bonex?](https://chequeado.com/el-explicador/que-fue-el-plan-bonex/){:target="_blank"}
[^law]: [Ley 23.928 de Convertibilidad del Austral, 27 March 1991](http://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/328/norma.htm){:target="_blank"}
[^real]: [Agência Brasil, Plano Real, que segurou inflação, completa 25 anos, 30 June 2019](https://agenciabrasil.ebc.com.br/economia/noticia/2019-06/plano-real-que-segurou-inflacao-completa-25-anos){:target="_blank"}

### Data and method

**Source:** the monthly consumer price index of Argentina and Brazil and the monthly price of a US dollar in both currencies come from the Bank for International Settlements, 1984 to 1998. Yearly inflation, base money (M0) and real GDP per person of Argentina come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1970 to 1998, and yearly inflation also from 1992 to 2025.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The monthly index for Argentina is that of Greater Buenos Aires. Base money is measured at the end of the year, in the pesos of 1992 for the whole period, also for the years of the austral and the currencies before it. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the monthly rate is the change in the index on the month before. The price level since 1974 is 100 divided by the purchasing power of 100 pesos of 1974. For the comparison of the plans the months are counted from June 1985, August 1988, April 1991 and, for Brazil, July 1994. Base money, the price index of December and the dollar rate of December are set to 100 in 1985, and real base money is the first divided by the second. Output per person is set to 100 in 1980. The dollar rates of 0.80 and 652.5 australes are the database's figures in pesos multiplied by 10,000.

**Limits:** the dollar rate follows the official market, and the dollar on the street cost more in several of these years. The Global Macro Database shows a budget surplus for Argentina from 1985 to 1987, which doesn't fit what the literature says about those years, so I left the budget out of the charts. The contents and dates of the plans, the events of 1989 and the rules of the Convertibility law come from the historical literature and are not in the data. Where the text says one peso for one dollar, the data shows 0.98 to 1.00 pesos per dollar after April 1991.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Francisco Buera and Juan Pablo Nicolini, "[The Monetary and Fiscal History of Argentina, 1960-2017](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-argentina-1960-2017){:target="_blank"}" (Federal Reserve Bank of Minneapolis, Staff Report 580, 2019), which follows the budget, the debt and the money behind each of the country's inflations and counts the thirteen zeros. Rudiger Dornbusch and Juan Carlos de Pablo, "[Debt and Macroeconomic Instability in Argentina](https://econpapers.repec.org/bookchap/nbrnberch/7519.htm){:target="_blank"}" (in Developing Country Debt and the World Economy, NBER, 1989), a chapter on the foreign debt and the instability of the 1980s, published in the year of the hyperinflation.

{% include ft-charts-script.html %}
