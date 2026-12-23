---
title: "Weimar Germany's Hyperinflation: Prices Up a Billion Times"
seo_title: "Weimar Germany's Hyperinflation of 1923 Explained"
date: 2033-01-25 15:00:00 +0100
last_modified_at: 2030-10-08
permalink: /articles/weimar-hyperinflation-1923
excerpt: "In 1923 German money lost its value so fast that people spent their wages on the day they got them. A new note with a hard limit on lending to the government ended it within weeks."
description: "Weimar Germany's hyperinflation explained with data: prices rose 1.06 billion times in 1923 and 1.3 trillion times from 1913 to 1924, until the Rentenmark ended it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Germany came out of the First World War with a new republic, a large debt and a bill from the winners. How it paid them changed the life of everyone who had saved in marks."
cover:
  image: /assets/images/articles/weimar-hyperinflation-1923/cover.jpg
  alt: "Black and white photograph of a man in a dark suit in a bank vault, reaching up to a wall of bundled banknotes that is stacked higher than he is, with more bundles piled up to the ceiling behind him."
  credit: "In a Berlin Bank, 1923, Bain News Service, Library of Congress (LC-DIG-ggbain-36493), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:In_a_Berlin_Bank_LCCN2014716642.jpg"
  position: "60% 45%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1923 Germans spent a banknote on the day they got it, because by the next morning it would buy less. Germany had lost the war five years earlier. It had a new republic, named after the town of Weimar where its constitution was written, and it owed the winners a sum it could not pay. Its government spent more than it raised in taxes and covered the gap with money from the central bank. This is the story of how a large, industrial country printed its money into worthlessness, and of how it stopped within a few weeks.

## A War Paid For on Credit

When the war broke out in August 1914, Germany left the gold standard, which meant that a mark no longer had to be exchanged for a fixed amount of gold. The war was paid for with loans from its own citizens, on the assumption that whoever lost the war would pay the money back. By the end of the war prices in Germany had roughly tripled, while in France and Britain they had about doubled. That was a lot, but not out of the ordinary for a country at war. After the war prices did not settle down:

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

**Nearly all of the damage was done in a single year.**

Prices kept rising after the war, and in 1922 they began to run away. In 1923 they went up so fast that the yearly figures lose their meaning: by 1924 the price level was more than a trillion times that of 1913. The worst came in the autumn of 1923, when prices doubled within a matter of days.[^hanke] Savers saw it most clearly. By 1922, 100 marks put aside before the war bought what less than a single mark had bought in 1913, and a year later they bought nothing at all.

## The Central Bank Paid the Government's Bills

Germany was a republic with many debts and few ways to raise money. In May 1921 the Allies set the reparations it owed, the compensation for war damage, at 132 billion gold marks, to be paid in gold or foreign currency rather than in paper marks.[^bresciani] Taxes covered neither that bill nor the ordinary budget. The government issued short-term IOUs, known as Treasury bills, that hardly anyone wanted to buy, and the Reichsbank, the German central bank, bought them by printing new notes. Those who could get out of the mark did so early:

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

# the money stock at the prices of 1913
real_money = index["Money (M0)"] / index["Consumer prices"]
fall_in_1923 = real_money.loc["1923"] / real_money.loc["1922"] - 1

# the money market rate, yearly average
short_rate = economics.get_short_term_interest_rate(period="yearly", gmdb_source=True)["Germany"]
```
{% endcapture %}
{% include ft-chart.html id="wm-money" src="/assets/data/article-charts.json" label="Money issued by the Reichsbank, consumer prices and the price of a US dollar in marks with 1913 at 1 on a log scale, 1913 to 1922 and 1913 to 1923, and marks per US dollar on a log scale, 1913 to 1923" code=code_money mcp="What were the M0 money supply and the consumer price index of Germany in each year from 1913 to 1923 according to the Global Macro Database?" %}

From 1920 to 1922 the price of a dollar ran ahead of both the money supply and prices in the shops. Merchants and banks that dealt abroad saw the mark lose its value long before a baker did.

In January 1923 French and Belgian troops occupied the Ruhr, Germany's coal and steel region, because Germany had fallen behind on its deliveries. The government called on the workers there to stop working and paid their wages with new notes for most of the year. **From the summer of 1922 prices rose faster than the quantity of paper money.**[^bresciani] Nobody wanted to hold a mark for long, and the faster people spent, the more notes the government needed to pay the same bills. Anyone who could borrow marks did so and bought goods or dollars, since the debt would be worth nothing by the time it had to be repaid. The yearly figures can't settle which came first, the fall of the mark abroad or the printing at home. Economists of the time argued about that, and Costantino Bresciani-Turroni, who saw it from Berlin for the Reparation Commission, argued that the budget deficit came first.[^bresciani]

## Good Years for Industry, Until the Collapse

For a while the inflation looked like a good deal. Debts in marks melted away, wages lagged behind prices and German exporters could sell cheaply abroad. Hardly anyone was out of work in 1922. Britain had chosen the opposite path, pushing its prices down to bring the pound back to its old value in gold, and it paid for that with years of high unemployment. Then 1923 came, and the German advantage was gone within months:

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

**In 1923 output per person fell by about a seventh, and unemployment went from almost nothing to about one worker in ten.**

When prices changed by the hour, firms couldn't set a wage or sign a contract, and farmers stopped selling their food for notes that would be worthless by the time they spent them. The occupation of the Ruhr took away the largest industrial region in the same months, and the data can't separate its damage from that of the inflation. It took until 1927 before output per person was back above its level of 1913. France, on the winning side, was there in 1924.

## A New Note With a Limit

On 15 November 1923 a new bank, the Rentenbank, issued a new currency, the Rentenmark. It was said to be backed by a mortgage on German land and industry, which nobody could ever have collected. What counted was that the law set a fixed limit on what the Rentenbank could lend the government, and that from the same day the Reichsbank stopped buying the government's Treasury bills.[^sargent] A few days later the paper mark was fixed at a trillion to the Rentenmark, which put a dollar back at the same number of marks as before the war.

In December the government asked the Rentenbank for more credit, and the bank refused. With no printing press left to turn to, the government had to close the gap in its budget: taxes were set in terms of gold, many civil servants lost their jobs, and the Dawes Plan of 1924 spread the reparations over a longer period and came with a foreign loan. In the summer of 1924 the Reichsmark, tied to gold, took over from the Rentenmark at one for one. Prices calmed down almost at once:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1923-01-01", end_date="2025-12-31", rounding=25)

inflation = economics.get_inflation_rate(period="yearly")["Germany"].astype(float)
short_rate = economics.get_short_term_interest_rate(period="yearly", gmdb_source=True)["Germany"].astype(float)
long_rate = economics.get_long_term_interest_rate(period="yearly", gmdb_source=True)["Germany"].astype(float)
money = economics.get_money_supply()[("M0", "Germany")].astype(float)
prices = economics.get_consumer_price_index(period="yearly")["Germany"].astype(float)

after = pd.DataFrame({"Inflation": inflation, "Short-term rate": short_rate, "Long-term rate": long_rate, "Money (M0)": money, "Consumer prices": prices})
after.index = after.index.astype(str)

# the same yearly inflation up to the latest complete year, and the years after the Rentenmark
since_1925 = after["Inflation"].loc["1925":"2025"]
after = after.loc[:"1929"]

average_1926_to_2025 = since_1925.loc["1926":].mean()
highest_after_1950 = since_1925.loc["1950":].agg(["max", "idxmax"])
in_2025 = since_1925.loc["2025"]

average_1926_to_1929 = after["Inflation"].loc["1926":"1929"].mean()

# money and prices with 1924 at 100
since_1924 = after[["Money (M0)", "Consumer prices"]].loc["1924":] / after[["Money (M0)", "Consumer prices"]].loc["1924"] * 100
```
{% endcapture %}
{% include ft-chart.html id="wm-after" src="/assets/data/article-charts.json" label="Consumer price inflation in Germany per year, 1925 to 1929 and 1925 to 2025, short-term and long-term interest rates in Germany, 1924 to 1929, and money issued by the central bank and consumer prices with 1924 at 100, 1924 to 1929" code=code_after mcp="What was the yearly inflation rate of Germany in each year from 1925 to 2025, and what were its short-term and long-term interest rates in each year from 1924 to 1929, according to the Global Macro Database?" %}

**From 1926 to 1929 inflation averaged about 2% a year.**

The central bank kept issuing money after 1924, and that money grew far faster than prices did. That is the point Thomas Sargent made about the four great inflations that ended in Central Europe in those years: the printing did not stop.[^sargent] What had changed was the backing of the new notes: gold, foreign currency and loans to business, where before it had been government debt. Germans trusted the money again and wanted to hold it, so there was room for more of it. Lenders were slower to forget, and interest rates stayed high for a few years after prices had settled.

Yearly inflation never came near that of 1923 again in the century that followed, although the years after the Second World War brought another currency reform in 1948. The highest year after 1950 was 2022, when energy prices jumped after Russia invaded Ukraine. In 2025 consumer prices in Germany rose 2.3%.

## Savers Paid the Bill

A government that owes marks gains when the mark loses its value. Germany's debt can be measured on either side of the inflation, though not during it, since the figures for those years are missing:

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

**Germany came out of the inflation owing a third of what it had owed before the war, measured against the size of its economy.**

France and Britain, on the winning side, were carrying debts far larger than a whole year's output and would be paying off their war for decades. In Germany the inflation had all but wiped out the war loans, and a law of 1925 gave their holders back only a small part.

The other side of that gain is the saver. A war bond, a mortgage loan, a life insurance policy and a savings account all promised a number of marks, and each of them was worth nothing by November 1923. Whoever owed marks, or owned a house, a farm, a factory or shares, came through with most of what they had. Stable prices after 1924 did not restore that value, and new rules in 1924 and 1925 gave back only part of it. Mortgages were as a rule revalued at 25% of their old gold value, payable from 1932, and savings deposits at a rate that differed by region, from 17% to 29% in Prussia. Government loans, the war loans among them, were exchanged at 2.5% of their face value, and those who had bought before July 1920 could get 12.5%, paid as their new bonds were drawn by lot over thirty years.[^bresciani] The reparations, which were owed in gold, were not touched by the inflation at all.

## Then and Now: Bulgaria Shut the Same Door in 1997

Some seventy years later Bulgaria went through its own hyperinflation. In late 1996 about a third of its banking system had been shut down, and the central bank had kept the rest going with fresh money while it also paid for the government's deficit.[^gulde] Early in 1997 the lev collapsed and prices more than tripled in a single month:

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

On 1 July 1997 Bulgaria started a currency board. The lev was fixed at 1,000 to the Deutsche Mark, every lev in circulation had to be covered by foreign reserves, and the central bank's financing of the budget was brought to an end.[^gulde] **Through 1998 prices hardly rose at all.** The gap in the budget closed as well: 1997 brought a small surplus, where there had been deficits every year since 1991.

The two countries anchored their money differently. Germany put a ceiling on what its new bank could lend the government and went back to gold a year later, and Bulgaria tied its money to that of another country. What they share is that the government lost the central bank as a lender on a known date, and that the budget was closed in the same months. A fixed exchange rate alone doesn't do that, which [Mexico found out in December 1994](/articles/tequila-crisis-1994), when its reserves ran out behind a rate it had promised to hold.

For anyone who looks at a country with very high inflation, the first question the German story raises is who buys the government's debt, because an inflation of this kind needs a central bank that pays the deficit. Next to that, it is worth watching money against prices: once prices rise faster than the money stock, as in Germany in 1923, people are running from the currency and printing more brings in less. A new currency then holds for as long as the central bank refuses to lend to the government, and the Rentenmark would have gone the way of the mark if the Rentenbank had said yes in December 1923.

[^hanke]: [Steve Hanke and Nicholas Krus, World Hyperinflations, Cato Working Paper 8, 2012](https://www.cato.org/working-paper/world-hyperinflations){:target="_blank"}
[^bresciani]: [Costantino Bresciani-Turroni, The Economics of Inflation, 1937](https://archive.org/details/economicsofinfla0000bres){:target="_blank"}
[^sargent]: [Thomas Sargent, The Ends of Four Big Inflations, NBER, 1982](https://ideas.repec.org/h/nbr/nberch/11452.html){:target="_blank"}
[^gulde]: [Anne-Marie Gulde, The Role of the Currency Board in Bulgaria's Stabilization, IMF, 1999](https://www.imf.org/external/pubs/ft/fandd/1999/09/gulde.htm){:target="_blank"}

### Data and method

**Source:** yearly inflation, the consumer price index, the M0 money supply, the dollar exchange rate, real GDP per person, unemployment, short-term and long-term interest rates and government debt and balance as a share of GDP of Germany, France, the United Kingdom and Bulgaria come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1900 to 1935 and 1991 to 2003, and German inflation up to 2025. Monthly consumer prices of Bulgaria come from Eurostat and the daily exchange rate of the lev from the Bank for International Settlements, 1996 to 1998.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before, chained across the currency reforms of 1923 and 1924. M0 is the notes and coins in circulation plus the balances that banks hold at the central bank. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level, the money stock and the dollar are set to 1 in 1913 and output per person to 100 in 1913. The database expresses German and Bulgarian money in euros, so I converted the dollar rate back to paper marks at 1.95583 marks per euro and a trillion paper marks per Reichsmark, and the lev at 1,955.83 old leva per euro. The monthly rate for 1923 is the twelfth root of the yearly rise. The money stock at the prices of 1913 is the money index divided by the price index. The inflation of 1924 is left out of the bar chart of the years after the Rentenmark, and money and prices are set to 100 in 1924 there. The German figures are read with 25 decimals, because a price index that ends near 15 starts at a hundred-billionth of a unit.

**Limits:** the figures for 1914 to 1924 are reconstructions, and a yearly average hides the months in which everything happened: the peak month, the dates and the terms of the Rentenmark, the reparations, the Ruhr, the revaluation of old debts and the comparison of prices with money from the summer of 1922 come from the literature. The database has no German debt figure from 1914 to 1924 and no bond yield for 1922 and 1923. It does not say on which day of the year the money stock is measured, so the gap between money and prices in a single year is an order of size. The German debt of 1925 leaves out the reparations.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thomas Sargent, "[The Ends of Four Big Inflations](https://ideas.repec.org/h/nbr/nberch/11452.html){:target="_blank"}" (in Inflation: Causes and Effects, NBER, 1982), on how the inflations of Germany, Austria, Hungary and Poland stopped and why the money stock kept growing afterwards. Costantino Bresciani-Turroni, "[The Economics of Inflation: A Study of Currency Depreciation in Post-War Germany](https://archive.org/details/economicsofinfla0000bres){:target="_blank"}" (1937), the account from inside the Reparation Commission, with the monthly data. Anne-Marie Gulde, "[The Role of the Currency Board in Bulgaria's Stabilization](https://www.imf.org/external/pubs/ft/fandd/1999/09/gulde.htm){:target="_blank"}" (Finance & Development, IMF, 1999), on the banking crisis of 1996 and the design of the board. Steve Hanke and Nicholas Krus, "[World Hyperinflations](https://www.cato.org/working-paper/world-hyperinflations){:target="_blank"}" (Cato Working Paper 8, 2012), the table of all known hyperinflations with their peak month.

{% include ft-charts-script.html %}
