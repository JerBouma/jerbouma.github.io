---
title: "Argentina's Hyperinflation of 1989: 3,079% in One Year"
seo_title: "Argentina's Hyperinflation of 1989 and 1990 in Data"
date: 2028-01-18 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/argentina-hyperinflation-1989
excerpt: "Consumer prices in Argentina rose 3,079.5% in 1989, with 196.6% in the month of July alone. Two plans had stopped inflation before and lasted 25 months and seven months. The third, of April 1991, tied the peso to the dollar by law."
description: "Argentina's hyperinflation of 1989 in data: prices rose 3,079.5% in a year and 196.6% in July 1989, base money grew 5,169%, and the peg of April 1991 ended it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Argentina stopped its inflation three times in six years, each time with a fixed exchange rate. Twice the central bank kept paying for the budget, and the second failure ended with prices that tripled in a month."
key_points:
  - "Consumer prices in Argentina rose 3,079.5% in 1989 and 2,314.0% in 1990, and in six months of those two years they rose more than 50% in a month, with 196.6% in July 1989."
  - "Base money grew 5,169.2% in 1989. At the end of 1990 the base money people held bought 60.3% less than at the end of 1985."
  - "The Austral plan of June 1985 kept monthly inflation below 10% for 25 months and the Primavera plan of August 1988 for seven. After the Convertibility plan of April 1991 no month was above 3.1%."
cover:
  image: /assets/images/articles/argentina-hyperinflation-1989/cover.jpg
  alt: "The white stone top of an old bank building in Buenos Aires seen from the street, with a large clock under a pediment and a statue on each side."
  credit: "Clock on the central bank's building in Buenos Aires, built as the Banco Hipotecario de la Provincia de Buenos Aires, 2016, photo by Matías Profeta, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Canco_Central_de_la_Rep%C3%BAblica_Argentina.jpg"
  position: "50% 50%"
  creator: "Matías Profeta"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In July 1989 consumer prices in Argentina rose 196.6% in one month, which means the price level almost tripled between June and July. Over the whole of 1989 prices rose 3,079.5%, against 343.0% in 1988.

How does a country that had stopped its inflation twice in the four years before end up there? Both earlier plans fixed the exchange rate and froze prices, and under both the central bank kept creating money for the government. The Austral plan of June 1985 kept monthly inflation below 10% for 25 months and the Primavera plan of August 1988 for seven. The plan that ended it, in April 1991, tied the peso to the dollar by law and took away the central bank's freedom to create money. It matters because a fixed exchange rate stops prices in almost any country with very high inflation, and the first months of a plan that will fail look the same as those of a plan that will hold. I follow prices and the dollar per month with data from the Bank for International Settlements, and yearly inflation, base money and output per person with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, from 1970 to 1998.

## Prices More Than Doubled in 16 of 17 Years

The hyperinflation of 1989 came at the end of a long run. Inflation in Argentina was 38.3% a year on average from 1970 to 1974, which was high for the time and still something people could plan around. In 1975 it was 182.8%, and it stayed above 100% until 1986. Inflation per year on a log scale, with the price level on the second tab:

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
```
{% endcapture %}
{% include ft-chart.html id="arh-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Argentina per year on a log scale, 1970 to 1995, and the consumer price level with 1974 at 1, 1974 to 1995" code=code_inflation mcp="What was the yearly inflation rate of Argentina in each year from 1970 to 1995 according to the Global Macro Database, and in how many of the years from 1975 to 1991 was it above 100 percent?" %}

**Prices more than doubled in 16 of the 17 years from 1975 to 1991, with 3,079.5% in 1989 and 2,314.0% in 1990.** The one exception is 1986, the first full year of the Austral plan, with 90.1%. The figure for 1989 means that the average price level of that year was 31.8 times that of 1988, which is the same as a rise of 33.4% a month, twelve months in a row.

The second tab adds the years up. Something that cost one peso in 1974 cost about 33.4 billion pesos in 1991, counted as if the currency had stayed the same, which it had not. The peso argentino of June 1983 replaced 10,000 old pesos, the austral of June 1985 replaced 1,000 pesos argentinos, and the peso of 1992 replaced 10,000 australes. Francisco Buera and Juan Pablo Nicolini count thirteen zeros removed from the currency between 1969 and 1991.

## Six Months Above 50%, With 196.6% in July 1989

A yearly average hides how the worst of it came, which was in two bursts of three months. Economists use the definition of Phillip Cagan, who called it a hyperinflation when prices rise more than 50% in a month. The change in consumer prices per month:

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

**Six months were above Cagan's line: May, June and July 1989 with 78.5%, 114.5% and 196.6%, and January, February and March 1990 with 79.2%, 61.6% and 95.5%.** In March 1990 the price level was 204 times that of March 1989.

The first burst came with a change of government. The Primavera plan broke down in February 1989, when the austral fell sharply against the dollar. Carlos Menem won the presidential election of 14 May, shops were looted at the end of that month and a state of emergency was declared on 29 May. President Raúl Alfonsín handed over on 8 July, five months before the end of his term. The new government devalued, and the dollar was at 652.5 australes from August to November in the data. By October monthly inflation was 5.6%.

That calm lasted four months. Prices rose 40.1% in December 1989, and on 28 December the government announced what became known as the Bonex plan. Time deposits above 1 million australes were turned into government bonds that would be repaid in 1999. Banks had been paying very high interest on deposits of a week or a month, and according to the literature on these years the central bank created much of the money for it. The forced exchange ended that, at the cost of the savers. After 95.5% in March 1990 came 11.4% in April. The hyperinflation was over, but prices rose another 287.3% in the twelve months to March 1991.

## Two Plans Stopped Prices for 25 Months and Seven Months

Argentina already knew how to stop prices by then. It had done so in June 1985 and again in August 1988. Monthly inflation from six months before each plan to 30 months after it, with the plan of April 1991 next to the two earlier ones:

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

The Austral plan brought a new currency, a freeze of wages and prices, and a dollar fixed at 0.80 australes. Prices had risen 30.5% in June 1985 and rose 3.4% a month on average in the twelve months after. The freeze was loosened in 1986 and inflation crept up, and in July 1987, the 25th month, it was above 10% again.

The Primavera plan of August 1988 was a weaker copy, with a price agreement and a managed exchange rate. Monthly inflation went from 27.6% in August to 5.7% in November, and it was 17.0% in March 1989, seven months after the start.

**After the Convertibility plan of April 1991 no month was above 3.1%.** Monthly inflation averaged 1.9% in the first twelve months and 0.4% in the third year. In its first year the line is hard to tell from that of the Austral plan, so the price index of the first year says little about whether a plan will hold. Anyone who has to judge a stabilisation while it is under way needs something else to go on.

The difference was in the rules behind the exchange rate. Domingo Cavallo became minister of economy on 1 February 1991, and from April the law set the dollar at 10,000 australes, which became one peso in 1992. Anyone could change australes into dollars at that rate, and the central bank had to hold a dollar of reserves for every peso of base money. It could no longer create money to lend to the government. The two earlier plans had fixed the exchange rate and left the central bank free to do that. My reading is that this was the difference that counted, and the amount of money in those years supports it.

## Base Money Grew 5,169% in 1989

Base money is the money a central bank creates itself, the notes and coins plus what banks hold with it. Base money, consumer prices and the price of a dollar, all with 1985 at 100, with base money divided by prices on the second tab:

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

Base money grew 34.7% in 1986, the first full year of the Austral plan, 94.7% in 1987 and 417.8% in 1988. A price freeze holds against that kind of money growth for a year or two at most. **In 1989 base money grew 5,169.2%, and prices rose 4,923.6% from December to December.** The official price of a dollar in December 1989 was 111 times that of a year before.

The second tab shows what people did with that money. Real base money is base money divided by the price level, so it measures the buying power that households and banks were willing to keep in australes. At the end of 1990 it was 60.3% below the end of 1985. People who expect prices to rise by half within a month spend their pay the day they get it or change it into dollars, and then the same amount of printing pushes prices up faster than before. That is why a government in this position gets less out of the printing press each year and has to run it harder.

After April 1991 the same mechanism ran the other way. Base money grew 116.3% in 1991 and 40.7% in 1992, while prices rose 84.0% and 17.5% from December to December. Under the law every new peso was issued against a dollar that someone brought to the central bank, so this growth was people coming back to the currency. At the end of 1994 real base money was 84.2% above the end of 1990. Fast money growth therefore means the opposite of what it meant before the plan, as long as the reserves grow with it.

## Output per Person Was 21.0% Lower in 1990 Than in 1980

The years of very high inflation were also years in which the country got poorer. Real GDP per person with 1980 at 100, with the change per year on the second tab:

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

**Real GDP per person in 1990 was 21.0% below 1980, the lowest level of the whole period from 1970 to 1998.** It fell 8.6% in 1989 and 3.9% in 1990, the two years of the hyperinflation. Not all of the decade's loss belongs to inflation. Argentina stopped getting foreign loans in 1982 like the rest of Latin America, and it paid interest on a large foreign debt through the 1980s. The data can't split the two, and they fed each other, because the interest was one of the bills the central bank ended up paying.

The recovery was fast. Output per person grew 6.3% a year on average from 1991 to 1994 and passed the level of 1980 in 1994. The next year it fell 4.1%, when [Mexico's devaluation of December 1994 spread to other emerging markets](/articles/tequila-crisis-1994) and money left Argentina. With every peso backed by a dollar, dollars that leave make the money supply smaller, and base money fell 18.8% in 1995. Stable prices had come with a rule that passes a foreign shock straight on to the economy at home.

## Then and Now: Brazil Stopped 47.4% a Month in July 1994

Three years later Brazil stood where Argentina had been. Its prices rose 47.4% in June 1994, and on 1 July 1994 the government introduced a new currency, the real, with a dollar rate it managed closely. The two countries by months since the month of the plan, with the price of a dollar on the second tab:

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

**Brazil went from 47.4% in June 1994 to 6.8% in July, and to 2.0% a month on average in the twelve months after.** Argentina had averaged 1.9% in its first twelve months, so the two lines are close from the start. In the twelve months to December 1998 prices in Brazil rose 1.7%.

The second tab shows where the two plans differed. Argentina's peso didn't move. Brazil let the real slide a little each month, and in December 1998 a dollar cost 28.9% more reais than in July 1994. Prices at home rose much more than that in both countries, because inflation came down over months and not in a day. In the 53 months after each plan consumer prices rose 52.6% in Argentina, with a dollar that cost 2.3% more, and 59.2% in Brazil. Both countries became expensive compared with the rest of the world, and both pegs ended that way. Brazil let the real float in January 1999, and Argentina gave up one peso for one dollar in January 2002, in the middle of a default.

For anyone who looks at a country that has just fixed its exchange rate to stop inflation, the monthly price index is the series that says least. All three Argentine plans and the Brazilian one show a fall to a few percent a month within a quarter. The series to watch are the growth of base money next to the central bank's reserves, which shows whether the bank has stopped paying for the budget, and real base money, which rises when people trust the currency again. After that comes the slower one, how much prices at home have risen since the rate was fixed. That gap is what the peg has cost the exporters, and it kept growing in Argentina for as long as the peg stood.


### Data and method

**Source:** the monthly consumer price index of Argentina and Brazil and the monthly price of a US dollar in both currencies come from the Bank for International Settlements, 1984 to 1998. Yearly inflation, base money (M0) and real GDP per person of Argentina come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1970 to 1998.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The monthly index for Argentina is that of Greater Buenos Aires. Base money is measured at the end of the year, in the pesos of 1992 for the whole period, also for the years of the austral and the currencies before it. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the monthly rate is the change in the index on the month before. The price level since 1974 is 100 divided by the purchasing power of 100 pesos of 1974. For the comparison of the plans the months are counted from June 1985, August 1988, April 1991 and, for Brazil, July 1994. Base money, the price index of December and the dollar rate of December are set to 100 in 1985, and real base money is the first divided by the second. Output per person is set to 100 in 1980. The dollar rates of 0.80 and 652.5 australes are the database's figures in pesos multiplied by 10,000.

**Limits:** the dollar rate follows the official market, and the dollar on the street cost more in several of these years. The Global Macro Database shows a budget surplus for Argentina from 1985 to 1987, which doesn't fit what the literature says about those years, so I left the budget out of the charts. The contents and dates of the plans, the events of 1989 and the rules of the Convertibility law come from the historical literature and are not in the data. Where the text says one peso for one dollar, the data shows 0.98 to 1.00 pesos per dollar after April 1991.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Francisco Buera and Juan Pablo Nicolini, "[The Monetary and Fiscal History of Argentina, 1960-2017](https://www.minneapolisfed.org/research/staff-reports/the-monetary-and-fiscal-history-of-argentina-1960-2017){:target="_blank"}" (Federal Reserve Bank of Minneapolis, Staff Report 580, 2019), which follows the budget, the debt and the money behind each of the country's inflations and counts the thirteen zeros. Rudiger Dornbusch and Juan Carlos de Pablo, "[Debt and Macroeconomic Instability in Argentina](https://econpapers.repec.org/bookchap/nbrnberch/7519.htm){:target="_blank"}" (in Developing Country Debt and the World Economy, NBER, 1989), a chapter on the foreign debt and the instability of the 1980s, published in the year of the hyperinflation.

{% include ft-charts-script.html %}
