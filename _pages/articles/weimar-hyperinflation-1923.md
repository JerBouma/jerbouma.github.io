---
title: "Weimar Germany's Hyperinflation: Prices Up a Billion Times"
seo_title: "Weimar Germany's Hyperinflation of 1923 Explained"
date: 2028-11-14 15:00:00 +0100
last_modified_at: 2028-11-14
permalink: /articles/weimar-hyperinflation-1923
excerpt: "Consumer prices in Germany were on average 1.06 billion times as high in 1923 as in 1922, and 1.3 trillion times as high in 1924 as in 1913. It ended within weeks, once the central bank stopped lending to the government."
description: "Weimar Germany's hyperinflation explained with data: prices rose 1.06 billion times in 1923 and 1.3 trillion times from 1913 to 1924, until the Rentenmark ended it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Germany paid for a lost war, for reparations and for an occupied Ruhr with new banknotes. The inflation that followed took nine years to build up and a few weeks to stop."
key_points:
  - "Consumer prices in Germany were on average 1.06 billion times as high in 1923 as in 1922, and the price level of 1924 was 1.3 trillion times that of 1913. From 1900 to 1913 prices had risen 2.0% a year."
  - "In 1923 prices rose 2.8 times as much as the money the Reichsbank issued, because nobody held on to a banknote. Real GDP per person fell 13.6% in that year and unemployment went to 10.2% from 1.5%."
  - "The Rentenmark of 15 November 1923 ended it, because the government could no longer borrow from the central bank. Inflation averaged 2.1% a year from 1926 to 1929, and the government debt had gone to 13.5% of GDP in 1925 from 42.1% in 1913, at the cost of everyone who had saved in marks."
cover:
  image: /assets/images/articles/weimar-hyperinflation-1923/cover.jpg
  alt: "Black and white photograph of a man in a dark suit in a bank vault, reaching up to a wall of bundled banknotes that is stacked higher than he is, with more bundles piled up to the ceiling behind him."
  credit: "In a Berlin Bank, 1923, Bain News Service, Library of Congress (LC-DIG-ggbain-36493), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:In_a_Berlin_Bank_LCCN2014716642.jpg"
  position: "60% 45%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1923 consumer prices in Germany were on average 1.06 billion times as high as in 1922. In the fourteen years before the First World War, from 1900 to 1913, they had risen 2.0% a year.

How does a country with one of the largest economies of its time get there, and how did it stop? Germany paid for the war with debt, and after the war the government covered its deficits with money from the Reichsbank, its central bank. By 1924 the price level was 1.3 trillion times that of 1913. The end came in a few weeks of November 1923, when a new bank with a fixed limit on its notes took over and the government lost its access to the printing press. An inflation of this size follows the budget, and it stops when the central bank stops paying for it. I follow prices, money, the dollar, output and the debt of Germany with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1900 to 1935, and Bulgaria from 1991 to 2003.

## Prices Rose 1.3 Trillion Times Between 1913 and 1924

Germany left the gold standard on 4 August 1914, and by 1918 prices were 3.1 times those of 1913, against 2.1 times in both France and the United Kingdom. The war itself explains little of what followed. Prices were 10.4 times the level of 1913 in 1920 and 150 times in 1922. Inflation per year on a log scale, with the price level on the second tab and what 100 marks buy on the third:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1925-12-31", rounding=25)

countries = ["Germany", "France", "United Kingdom"]

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")[countries].astype(float)
inflation.index = inflation.index.astype(str)

# the price level, with 1913 at 1
prices = economics.get_consumer_price_index(period="yearly")[countries].astype(float)
prices.index = prices.index.astype(str)
level = prices / prices.loc["1913"]

before_the_war = inflation["Germany"].loc["1900":"1913"].mean()
times_1922_to_1923 = 1 + inflation.loc["1923", "Germany"]
per_month_1923 = times_1922_to_1923 ** (1 / 12) - 1

# what 100 marks of 1913 buy in each later year
purchasing = Economics(start_date="1913-01-01", end_date="1923-12-31", rounding=25)

purchasing_power = purchasing.get_purchasing_power(period="yearly")["Germany"]
```
{% endcapture %}
{% include ft-chart.html id="wm-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in Germany per year, 1915 to 1925, and the consumer price level with 1913 at 1, 1913 to 1925, both on a log scale, and the purchasing power of 100 marks of 1913, 1913 to 1923" code=code_prices mcp="What was the yearly inflation rate of Germany in each year from 1914 to 1925 according to the Global Macro Database, and how many times higher was the consumer price index of 1924 than that of 1913?" %}

**The price level of 1924 was 1.3 trillion times that of 1913.** Nearly all of it came in one year. A rise of 1.06 billion times between 1922 and 1923 is the same as 465% a month, twelve months in a row.

The third tab shows the same years for a saver. By 1921 the 100 marks of 1913 bought what 7.48 marks had bought before the war, and by 1922 what 0.67 marks had bought. After that the line can't be told from zero.

The worst weeks came at the end. Economists use the definition of Phillip Cagan, for whom a hyperinflation starts in the month in which prices rise more than 50%. In the table of all known cases that Steve Hanke and Nicholas Krus put together, the German one peaks in October 1923 at 29,500% in a month, which means that prices doubled in less than four days.

## In 1923 Prices Rose 2.8 Times as Much as the Money Supply

Where did the money come from? The war had been paid for with bonds, on the assumption that the loser would pay. In May 1921 the Allies set the German reparations at 132 billion gold marks, to be paid in gold or foreign currency. Taxes covered neither that nor the ordinary budget, and the Reichsbank bought the Treasury bills that nobody else wanted with new notes. The money it issued, consumer prices and the price of a dollar, all with 1913 at 1, first to 1922 and with 1923 on the second tab:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1913-01-01", end_date="1923-12-31", rounding=25)

# M0: notes and coins plus the balances of banks at the Reichsbank
money = economics.get_money_supply()[("M0", "Germany")].astype(float)
prices = economics.get_consumer_price_index(period="yearly")["Germany"].astype(float)

# the database expresses German money in euros: back to the paper marks of the time,
# at 1.95583 marks per euro and a trillion paper marks per Reichsmark
dollar = economics.get_exchange_rates(period="yearly", gmdb_source=True)["Germany"].astype(float) * 1.95583e12

index = pd.DataFrame({"Money (M0)": money, "Consumer prices": prices, "Dollar in marks": dollar})
index.index = index.index.astype(str)
index = index / index.loc["1913"]

from_1918_to_1922 = index.loc["1922"] / index.loc["1918"]
from_1922_to_1923 = index.loc["1923"] / index.loc["1922"]
prices_against_money = from_1922_to_1923["Consumer prices"] / from_1922_to_1923["Money (M0)"]

# the money stock at the prices of 1913
real_money = index["Money (M0)"] / index["Consumer prices"]
fall_in_1923 = real_money.loc["1923"] / real_money.loc["1922"] - 1

# the money market rate, yearly average
short_rate = economics.get_short_term_interest_rate(period="yearly", gmdb_source=True)["Germany"]
```
{% endcapture %}
{% include ft-chart.html id="wm-money" src="/assets/data/article-charts.json" label="Money issued by the Reichsbank, consumer prices and the price of a US dollar in marks with 1913 at 1 on a log scale, 1913 to 1922 and 1913 to 1923, and marks per US dollar on a log scale, 1913 to 1923" code=code_money mcp="What were the M0 money supply and the consumer price index of Germany in each year from 1913 to 1923 according to the Global Macro Database, and by what factor did each rise between 1922 and 1923?" %}

Between 1918 and 1922 the three lines moved in a clear order. The money stock became 39 times as large and prices 49 times as high, while the dollar became 319 times as expensive. Whoever could get out of the mark did so long before the notes had lost their value in the shops.

In 1923 prices took over. On 11 January French and Belgian troops occupied the Ruhr because Germany was behind on its deliveries, and the government paid the workers and firms that stopped working there with new notes until 26 September. The money stock became 384 million times as large in that year. **Prices rose 2.8 times as much as the money supply in 1923**, so all the money in Germany together bought 63.7% less than the year before. People spent a note on the day they got it, and the faster they did, the more notes the government had to print to pay the same bills.

Borrowing was the other way out. The money market rate averaged 390.6% in 1923, which is next to nothing against prices that rise a billion times, so everyone with access to credit borrowed marks and bought goods or dollars. The yearly figures show the order of size and can't settle which came first, the fall of the mark abroad or the notes at home. Economists of the time argued about that, and Costantino Bresciani-Turroni, who was in Berlin for the Reparation Commission, put the budget first.

## Output per Person Fell 13.6% in 1923 After Three Years of Growth

The early years of the inflation were good years for German industry. Real GDP per person grew 27.7% between 1919 and 1922, and unemployment was 1.5% in 1922. Output per person with 1913 at 100, next to France and the United Kingdom on the second tab and with unemployment on the third:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1913-01-01", end_date="1929-12-31")

countries = ["Germany", "France", "United Kingdom"]

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[countries].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = gdp_per_person / gdp_per_person.loc["1913"] * 100

growth_1919_to_1922 = gdp_per_person.loc["1922"] / gdp_per_person.loc["1919"] - 1
change_in_1923 = gdp_per_person.loc["1923"] / gdp_per_person.loc["1922"] - 1
above_1913 = {country: level[country].loc["1914":][level[country].loc["1914":] > 100].index[0] for country in countries}

unemployment = economics.get_unemployment_rate(period="yearly")[countries].astype(float)
unemployment.index = unemployment.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="wm-output" src="/assets/data/article-charts.json" label="Real GDP per person with 1913 at 100 in Germany and in Germany, France and the United Kingdom, 1913 to 1929, and unemployment in Germany, 1913 to 1929" code=code_output mcp="What was the real GDP per capita of Germany, France and the United Kingdom in each year from 1913 to 1929 according to the Global Macro Database, and what was the unemployment rate of Germany in 1922, 1923 and 1924?" %}

The United Kingdom is the useful comparison for those years. It pushed prices down after 1920 to get the pound back to its old value in gold, and its output per person fell 12.4% between 1919 and 1922, with unemployment at 9.7% in 1922. In Germany debts in marks melted away, wages lagged behind prices and exporters sold cheaply abroad, and for a while that looked like the better deal.

**In 1923 real GDP per person in Germany fell 13.6%, and unemployment went to 10.2% from 1.5%.** When prices change by the hour, a firm can't set a wage or sign a contract, and farmers stopped selling food for notes. The occupation of the Ruhr took away the largest coal and steel region in the same months, and the data can't separate the two. Output per person passed the level of 1913 again in 1927. France got there in 1924.

## The Rentenmark Ended It in Weeks Because the Lending Stopped

On 15 November 1923 the Rentenbank opened and issued a new currency, the Rentenmark. The law allowed it to lend the government at most 1.2 billion Rentenmarks, and from that day the Reichsbank no longer took the government's Treasury bills. On 20 November the paper mark was fixed at 4.2 trillion to the dollar and one Rentenmark at a trillion paper marks, which made a dollar worth 4.20 Rentenmarks, the rate of before the war. Inflation per year from 1925, with interest rates on the second tab and money against prices on the third:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1923-01-01", end_date="1929-12-31", rounding=25)

inflation = economics.get_inflation_rate(period="yearly")["Germany"].astype(float)
short_rate = economics.get_short_term_interest_rate(period="yearly", gmdb_source=True)["Germany"].astype(float)
long_rate = economics.get_long_term_interest_rate(period="yearly", gmdb_source=True)["Germany"].astype(float)
money = economics.get_money_supply()[("M0", "Germany")].astype(float)
prices = economics.get_consumer_price_index(period="yearly")["Germany"].astype(float)

after = pd.DataFrame({"Inflation": inflation, "Short-term rate": short_rate, "Long-term rate": long_rate, "Money (M0)": money, "Consumer prices": prices})
after.index = after.index.astype(str)

average_1926_to_1929 = after["Inflation"].loc["1926":"1929"].mean()

# money and prices with 1924 at 100
since_1924 = after[["Money (M0)", "Consumer prices"]].loc["1924":] / after[["Money (M0)", "Consumer prices"]].loc["1924"] * 100
```
{% endcapture %}
{% include ft-chart.html id="wm-after" src="/assets/data/article-charts.json" label="Consumer price inflation in Germany per year, 1925 to 1929, short-term and long-term interest rates in Germany, 1924 to 1929, and money issued by the central bank and consumer prices with 1924 at 100, 1924 to 1929" code=code_after mcp="What was the yearly inflation rate of Germany in each year from 1925 to 1929, and what were its short-term and long-term interest rates in each year from 1924 to 1929, according to the Global Macro Database?" %}

**Inflation was 8.6% in 1925 and averaged 2.1% a year from 1926 to 1929.** The Rentenmark was said to be backed by a mortgage on German land and industry, which nobody could have collected. What counted was the limit. When the government asked the Rentenbank for more credit in December 1923, the bank refused, and the budget had to close. Taxes were set in gold terms, a large part of the civil service was dismissed, and the Dawes Plan of 1924 spread the reparations over a longer period and came with a foreign loan. On 30 August 1924 the Reichsmark, tied to gold, replaced the Rentenmark at one for one.

The third tab is the part that surprises. The money issued by the central bank grew 54.5% between 1924 and 1929, and prices rose 17.9%. This is the point Thomas Sargent made about the four hyperinflations that ended in those years: the printing didn't have to stop, and it did not. What had changed is what stood against the new notes, which was gold, foreign currency and commercial bills where it used to be government debt. People held money again, so there was room for more of it.

The cost shows on the second tab. The money market rate averaged 11.1% in 1924 with stable prices, and came down to 4.9% in 1926. Lenders wanted to be paid for a risk they had just lived through.

## The Debt Fell to 13.5% of GDP, and Savers Paid for It

A government that owes marks gains from an inflation, and the size of that gain is in the debt figures. The database has no German debt figure from 1914 to 1924, so the chart shows the years on either side. Government debt as a share of GDP, with France and the United Kingdom on the second tab:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1935-12-31")

countries = ["Germany", "France", "United Kingdom"]

debt_to_gdp = economics.get_government_debt_to_gdp_ratio()[countries].astype(float)
debt_to_gdp.index = debt_to_gdp.index.astype(str)

before_and_after = debt_to_gdp.loc[["1913", "1925"]]
```
{% endcapture %}
{% include ft-chart.html id="wm-debt" src="/assets/data/article-charts.json" label="Government debt of Germany as a share of GDP, 1900 to 1935, with no figures for 1914 to 1924, and government debt of Germany, France and the United Kingdom as a share of GDP, 1910 to 1930" code=code_debt mcp="What was the government debt to GDP ratio of Germany, France and the United Kingdom in 1913 and in 1925 according to the Global Macro Database?" %}

**The German government debt was 13.5% of GDP in 1925, against 42.1% in 1913.** In between lay a war that the two winners in the chart were paying off for decades. In 1925 the debt of the United Kingdom was 176.0% of GDP and that of France 171.7%. Germany's war bonds had been converted at a trillion to one, like every other claim in marks.

The other side of that is the saver. A war bond, a mortgage loan, a life insurance policy and a savings account all promised a number of marks, and each of them was worth nothing by November 1923. Whoever owed marks, or owned a house, a farm, a factory or shares, came through with most of it. For an investor this is what the yearly inflation figures understate. Stable prices after 1924 gave nothing back, and the reparations, which were owed in gold, were not touched by the inflation at all.

## Then and Now: Bulgaria Ended Its 1997 Hyperinflation With the Same Rule

In February 1997 consumer prices in Bulgaria rose 242% in one month. Several banks had failed in 1996, and the central bank had lent both to the banks and to the government, whose deficit was 8.1% of GDP that year. The lev went from 71 per dollar on 2 January 1996 to 2,937 on 12 February 1997. Consumer prices with December 1996 at 100, with the lev on the second tab and the government balance on the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1991-01-01", end_date="2003-12-31", rounding=10)

# consumer prices per month, with December 1996 at 100
prices = economics.get_consumer_price_index()["Bulgaria"].astype(float)
prices.index = prices.index.astype(str)
prices = prices.loc["1996-12":"1998-12"]
prices = prices / prices.loc["1996-12"] * 100

per_month = prices.pct_change()
during_1997 = prices.loc["1997-12"] / prices.loc["1996-12"] - 1
during_1998 = prices.loc["1998-12"] / prices.loc["1997-12"] - 1

# the source expresses the lev in euros: back to the leva of the time, at 1,955.83 per euro
lev_per_dollar = economics.get_exchange_rates()["Bulgaria"].dropna().astype(float) * 1955.83
lev_per_dollar.index = lev_per_dollar.index.astype(str)
lev_per_dollar = lev_per_dollar.loc["1996-01-01":"1998-12-31"]

# the government balance as a share of GDP: negative is a deficit
balance = economics.get_government_deficit_to_gdp_ratio()["Bulgaria"].astype(float)
balance.index = balance.index.astype(str)

before = balance.loc["1991":"1996"].mean()
after = balance.loc["1997":"2003"].mean()
```
{% endcapture %}
{% include ft-chart.html id="wm-then-now" src="/assets/data/article-charts.json" label="Consumer prices in Bulgaria with December 1996 at 100, monthly to December 1998, leva per US dollar, daily, 2 January 1996 to 30 December 1998, and the government balance of Bulgaria as a share of GDP, 1991 to 2003" code=code_then_now mcp="What was the government deficit of Bulgaria as a share of GDP in each year from 1991 to 2003, and what was its yearly inflation rate in each year from 1996 to 2003, according to the Global Macro Database?" %}

On 1 July 1997 Bulgaria started a currency board. The lev was fixed at 1,000 to the Deutsche Mark, every lev in circulation had to be covered by foreign reserves, and the central bank was no longer allowed to lend to the government. **Consumer prices rose 1.6% between December 1997 and December 1998, after 547.7% in the twelve months before.**

The budget closed in the same year. The government had run a deficit of 5.2% of GDP on average from 1991 to 1996. It had a surplus of 1.5% in 1997, and a surplus of 0.4% on average from 1997 to 2003.

The two stabilisations used different anchors. Germany put a ceiling on a new note and went back to gold a year later, and Bulgaria tied its currency to that of another country. What they share is that the government lost the central bank as a lender on a known date, and that the budget was closed in the same months. A fixed exchange rate alone doesn't do that, which [Mexico found out in December 1994](/articles/tequila-crisis-1994), when its reserves ran out behind a rate it had promised to hold.

For anyone who looks at a country with very high inflation, the German numbers point to three series. The first is who buys the government's debt, because an inflation of this kind needs a central bank that pays the deficit. The second is money against prices: once prices rise faster than the money stock, as in Germany in 1923, people are running from the currency and printing more brings in less. The third is the budget after the reform, because a new currency holds for as long as the lending stays shut, and the Rentenmark would have gone the way of the mark if the Rentenbank had said yes in December 1923.


### Data and method

**Source:** yearly inflation, the consumer price index, the M0 money supply, the dollar exchange rate, real GDP per person, unemployment, short-term and long-term interest rates and government debt and balance as a share of GDP of Germany, France, the United Kingdom and Bulgaria come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1900 to 1935 and 1991 to 2003. Monthly consumer prices of Bulgaria come from Eurostat and the daily exchange rate of the lev from the Bank for International Settlements, 1996 to 1998.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before, chained across the currency reforms of 1923 and 1924. M0 is the notes and coins in circulation plus the balances that banks hold at the central bank. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level, the money stock and the dollar are set to 1 in 1913 and output per person to 100 in 1913. The database expresses German and Bulgarian money in euros, so I converted the dollar rate back to paper marks at 1.95583 marks per euro and a trillion paper marks per Reichsmark, and the lev at 1,955.83 old leva per euro. The monthly rate for 1923 is the twelfth root of the yearly rise. The money stock at the prices of 1913 is the money index divided by the price index. The inflation of 1924 is left out of the bar chart of the years after the Rentenmark, and money and prices are set to 100 in 1924 there. The German figures are read with 25 decimals, because a price index that ends near 15 starts at a hundred-billionth of a unit.

**Limits:** the figures for 1914 to 1924 are reconstructions, and a yearly average hides the months in which everything happened: the peak month, the dates and the terms of the Rentenmark, the reparations and the Ruhr come from the literature. The database has no German debt figure from 1914 to 1924 and no bond yield for 1922 and 1923. It does not say on which day of the year the money stock is measured, so the gap between money and prices in a single year is an order of size. The German debt of 1925 leaves out the reparations.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thomas Sargent, "[The Ends of Four Big Inflations](https://ideas.repec.org/h/nbr/nberch/11452.html){:target="_blank"}" (in Inflation: Causes and Effects, NBER, 1982), on how the inflations of Germany, Austria, Hungary and Poland stopped and why the money stock kept growing afterwards. Costantino Bresciani-Turroni, "[The Economics of Inflation: A Study of Currency Depreciation in Post-War Germany](https://archive.org/details/economicsofinfla0000bres){:target="_blank"}" (1937), the account from inside the Reparation Commission, with the monthly data. Anne-Marie Gulde, "[The Role of the Currency Board in Bulgaria's Stabilization](https://www.imf.org/external/pubs/ft/fandd/1999/09/gulde.htm){:target="_blank"}" (Finance & Development, IMF, 1999), on the banking crisis of 1996 and the design of the board. Steve Hanke and Nicholas Krus, "[World Hyperinflations](https://www.cato.org/working-paper/world-hyperinflations){:target="_blank"}" (Cato Working Paper 8, 2012), the table of all known hyperinflations with their peak month.

{% include ft-charts-script.html %}
