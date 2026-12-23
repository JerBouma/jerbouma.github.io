---
title: "Great Depression Statistics: Output, Prices and Jobs"
date: 2031-08-19 15:00:00 +0200
last_modified_at: 2029-10-23
permalink: /articles/great-depression-statistics
excerpt: "In the early 1930s the American economy shrank for four years, prices fell with it and one worker in four lost their job. This is how it happened, and why some countries got out years before others."
description: "Great Depression statistics for the United States: output per person down 28.6% from 1929 to 1933, prices down 27.2%, unemployment at 24.9%, and the recovery."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the winter of 1932 lines of men waited for bread on the pavements of New York, little more than two years after the stock market crash of 1929. How the country got there, and how it got out again, is a story about prices as much as about jobs."
cover:
  image: /assets/images/articles/great-depression-statistics/cover.jpg
  alt: "Black-and-white photograph of a long line of men in coats, hats and caps on a New York pavement, the first of them holding out plates to two men handing out food from a doorway."
  credit: "Breadline in New York City, about February 1932, Franklin D. Roosevelt Library, National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Depression,_Breadlines-long_line_of_people_waiting_to_be_fed,_New_York_City,_in_the_absence_of_substantial_government..._-_NARA_-_196506.tif"
  position: "50% 35%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The 1920s had been good years for the United States. Factories turned out cars and radios, and share prices rose year after year, often bought with borrowed money. In October 1929 the stock market crashed, and over the next few years the trouble spread from Wall Street to the banks, the farms and the factories, and from America to most of the industrial world. This is the story of how deep the fall went, why it lasted as long as it did and why some countries got out years before others. I follow it with the yearly figures of the Global Macro Database and the monthly consumer prices in Robert Shiller's data.

## An Economy That Shrank for Four Years

In the years after the crash businesses cut back and farmers got less for their crops. Every year was worse than the one before, until the spring of 1933, when Franklin Roosevelt took office in the middle of a run on the banks. A simple way to measure how much poorer the country became is output per person: everything the economy produced, at constant prices, divided by the population. How that measure moved through the depression and the war, and how far it has come since:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["United States"])
per_person.index = per_person.index.astype(str)
per_person = per_person["United States"].astype(float)

# output per person with 1929 at 100, and its change per year
since_1925 = (per_person / per_person.loc["1929"] * 100).loc["1925":"2025"]
indexed = since_1925.loc["1925":"1945"]
change = per_person.pct_change().loc["1930":"1939"]
growth_1933_1937 = (per_person.loc["1937"] / per_person.loc["1933"]) ** (1 / 4) - 1

# GDP in dollars, its volume and its price level, with 1929 at 100
dollars = economics.get_gross_domestic_product(countries=["United States"])
dollars.index = dollars.index.astype(str)
volume = economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True)
volume.index = volume.index.astype(str)

split = pd.DataFrame({
    "GDP in dollars": dollars["United States"].astype(float),
    "Real GDP": volume["United States"].astype(float),
})
split["Price level"] = split["GDP in dollars"] / split["Real GDP"]
split = split.loc["1929":"1941"]
split = split / split.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dep-output" src="/assets/data/article-charts.json" label="Real GDP per person of the United States, 1925 to 1945 and 1925 to 2025, and GDP in dollars, real GDP and the price level, 1929 to 1941, all with 1929 at 100" code=code_output mcp="According to the Global Macro Database, what was the real GDP per capita of the United States in each year from 1929 to 1939, in which year was it first above its level of 1929 again, and what was it in 2025 with 1929 set to 100?" %}

**By 1933 the country produced more than a quarter less per person than in 1929.**

The way back started as soon as the fall stopped, and for four years it went quickly. By 1937 output per person was almost where it had been before the crash. Then the economy fell again, in a recession that the Federal Reserve's own history puts down to policy: the central bank had doubled the reserves banks had to hold, the Treasury kept incoming gold out of the money supply and a new payroll tax for Social Security started that year.[^r1937] Output per person passed its level of 1929 only in 1939, the year war broke out in Europe, ten years after the crash.

Seen from much further away, the depression is a deep dent in a long climb. The war years pushed output far above anything seen before, and it kept rising after them, through the oil crises and the financial crisis of 2008. In 2025 real GDP per person in the United States was about seven times its level of 1929.

## Falling Prices Made Every Debt Heavier

Output was only half of the problem. While the volume of goods fell, so did their price, and that is easy to mistake for good news. For anyone who owed money it was the opposite. A farmer with a mortgage, a family paying off a car or a company with a bank loan still owed the same number of dollars, while the price of their crops, their wages or their products kept falling. How prices and the money people held moved in those years:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# monthly consumer prices with September 1929 at 100
consumer_prices = shiller["Consumer Price Index"].astype(float)
indexed = (consumer_prices / consumer_prices.loc["1929-09"] * 100).loc["1925-01":"1941-12"]
low = indexed.loc["1929-09":].agg(["min", "idxmin"])

# what a debt fixed in dollars weighed in goods at the low, and the long-term interest rate
real_debt = consumer_prices.loc["1929-09"] / consumer_prices.loc["1933-03"] - 1
long_rate = shiller["Long Interest Rate"].astype(float).loc["1929-09":"1933-03"].agg(["min", "max"])

# yearly change in consumer prices
inflation = economics.get_inflation_rate(countries=["United States"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1925":"1941"]

# the money supply and the monetary base with 1929 at 100
money = economics.get_money_supply(countries=["United States"])
money.index = money.index.astype(str)
money.columns = [column[0] for column in money.columns]
money = money.loc["1925":"1941", ["M2", "M0"]].astype(float)
money = money / money.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dep-prices" src="/assets/data/article-charts.json" label="Consumer prices of the United States, monthly, 1925 to 1941, with September 1929 at 100, and the money supply M2 and the monetary base M0 with 1929 at 100" code=code_prices mcp="According to Robert Shiller's US stock market data, what was the US consumer price index in September 1929 and in March 1933, and by how much did it fall between those two months?" %}

**Prices fell for three and a half years, and debts did not fall with them.**

By the spring of 1933 consumer prices were more than a quarter below their level in the autumn of the crash. To pay a fixed debt, people had to give up far more of what they earned than they had planned to, so they cut their spending, which pushed prices and incomes down again. Interest rates were no help, because a rate of a few percent on a loan is a heavy burden when every dollar is worth more each year.

One cause of the falling prices lay with the banks. The money supply, the cash and bank deposits held by the public, shrank by about a third, even though the central bank added to the money it created itself. The banks explain the gap between the two. Thousands of them failed in a series of panics. Depositors who were afraid of losing their savings took their money out as cash, and the banks that survived held on to every reserve they had.[^fed] The Federal Reserve did not stop it, so the amount of money the public could spend kept shrinking.

## One Worker in Four Was Out of a Job

For most people the depression was felt through their jobs. There was no national unemployment insurance yet, so those without work depended on savings, family, charity and the breadlines of the cities, like the one in the photograph above. The yearly unemployment rate from 1925 to 1945:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly", gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"].astype(float).loc["1925":"1945"]

rise = unemployment.loc["1933"] - unemployment.loc["1929"]
years_above_14 = unemployment[unemployment > 0.14].index
first_below_1929 = unemployment[(unemployment.index > "1929") & (unemployment < unemployment.loc["1929"])].index[0]
```
{% endcapture %}
{% include ft-chart.html id="dep-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of the United States, yearly average, 1925 to 1945" code=code_jobs mcp="According to the Global Macro Database, what was the yearly unemployment rate of the United States in each year from 1929 to 1943, and in which year was it highest?" %}

**At the bottom one in four Americans who wanted a job could not find one, where in 1929 it had been about one in thirty.**

Jobs came back far more slowly than output. In 1937, when output per person was almost back at its old level, the unemployment rate was still well above anything seen before the crash, and the new recession pushed it up again. By then there were more people who wanted to work, and each worker produced more, so making as much as in 1929 no longer needed all of them. The rate only fell below its level of 1929 in 1943, when the country was at war and millions of men were in the armed forces.

## Leaving Gold Opened the Way Out

The depression reached every industrial country, but how hard it hit each one had much to do with its currency. Under the gold standard a currency was worth a fixed amount of gold. A country that lost gold had to let its money supply shrink and its prices and wages fall, and it could not lower interest rates on its own. The United Kingdom gave up gold in September 1931, after a run on the pound.[^panics] The United States followed in the spring of 1933, when Roosevelt stopped the conversion of dollars into gold.[^gold] France and the Netherlands held on until the autumn of 1936. How output and prices moved in the four countries:

{% capture code_world %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

countries = ["United Kingdom", "United States", "France", "Netherlands"]

# output per person with 1929 at 100
per_person = economics.get_real_gross_domestic_product_per_capita(countries=countries)
per_person.index = per_person.index.astype(str)
per_person = per_person.astype(float).loc["1929":"1939"]
per_person = per_person / per_person.loc["1929"] * 100
lowest = per_person.agg(["min", "idxmin"])

# consumer prices with 1929 at 100
prices = economics.get_consumer_price_index(countries=countries, period="yearly")
prices.index = prices.index.astype(str)
prices = prices.astype(float).loc["1929":"1939"]
prices = prices / prices.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dep-world" src="/assets/data/article-charts.json" label="Real GDP per person and consumer prices of the United Kingdom, the United States, France and the Netherlands, 1929 to 1939, with 1929 at 100" code=code_world mcp="According to the Global Macro Database, how did the real GDP per capita of the United Kingdom, the United States, France and the Netherlands develop from 1929 to 1939 with 1929 set to 100, and in which year was each country lowest?" %}

**The sooner a country left gold, the sooner its output began to grow again.**

Britain, first to leave, saw its output per person fall by less than a tenth and was above its level of 1929 again by 1934. The Netherlands, which held on longest, kept falling for seven years, to almost a third below its level of 1929 at the low, a deeper fall than the American one. Prices explain why. As long as a country defended the fixed value of its currency in gold, its prices tended to fall, and the deflation that did so much damage in the United States went on. A fixed exchange rate that is held too long tends to end with a break of some kind, which is also [how Mexico's peg to the dollar ended in December 1994](/articles/tequila-crisis-1994).

Four countries do not prove this. Britain also came into the depression with more unemployment and less of a boom behind it than the United States. The pattern is the same one Barry Eichengreen and Jeffrey Sachs found when they compared the European countries of the 1930s, where those that devalued early recovered early.[^es]

## Then and Now: 2008 Took a Different Path

Nearly eighty years later the United States had another crisis that started with failing banks. House prices had risen for years on loans that many borrowers could not repay, and when they fell in 2007 and 2008, banks and investment firms that held those loans failed or had to be rescued. At the time it was called the worst crisis since the Great Depression. Both episodes over the ten years after their last good year, 1929 and 2007:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["United States"])
unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly", gmdb_source=True)
prices = economics.get_consumer_price_index(countries=["United States"], period="yearly")
money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]

series = {
    "Output per person": per_person["United States"],
    "Unemployment rate": unemployment["United States"],
    "Consumer prices": prices["United States"],
    "Money supply (M2)": money["M2"],
}

# the ten years after 1929 and after 2007, levels with the starting year at 100
after = {}
for name, data in series.items():
    data = data.astype(float)
    data.index = data.index.astype(str)
    for start in ("1929", "2007"):
        years = [str(int(start) + step) for step in range(11)]
        window = data.loc[years]
        if name != "Unemployment rate":
            window = window / window.loc[start] * 100
        after[f"{name}, from {start}"] = window.to_numpy()
after = pd.DataFrame(after)
```
{% endcapture %}
{% include ft-chart.html id="dep-then-now" src="/assets/data/article-charts.json" label="Real GDP per person, unemployment rate, consumer prices and money supply of the United States over the ten years after 1929 and after 2007" code=code_then_now mcp="According to the Global Macro Database, what was the real GDP per capita and the yearly unemployment rate of the United States in each year from 2007 to 2017, and how far did real GDP per capita fall below its level of 2007?" %}

**After 2008 the fall in output was far smaller, and prices and the money supply kept rising.**

Output per person fell a few percent and was back at its old level by 2013. Prices fell in only one year and then by very little. The money held by the public grew instead of shrinking, because there was no fixed value in gold to defend, deposits were insured and the central bank bought assets on a large scale. Bank failures, which in the early 1930s had dragged the money supply down with them, did not do so this time. Unemployment still took about a decade to get back to where it had been before the crisis, so on jobs the two episodes are less different than on output.

My reading is that what happens to prices decides which of these two paths a downturn takes. With prices stable, a fall in output is made good in a few years. When prices fall by a quarter and incomes in dollars fall with them, every debt grows and the fall feeds itself. That rests on two episodes in one country and four countries in the 1930s, which is a small sample. Still, in a downturn that starts with failing banks I would watch the money held by the public and the price level more than share prices or the first fall in output. Deposits that shrink while the central bank adds money, and consumer prices that fall for a second year in a row, are the signs of the early 1930s.

[^r1937]: [Federal Reserve History, "Recession of 1937–38"](https://www.federalreservehistory.org/essays/recession-of-1937-38){:target="_blank"}
[^fed]: [Federal Reserve History, "The Great Depression"](https://www.federalreservehistory.org/essays/great-depression){:target="_blank"}
[^panics]: [Federal Reserve History, "Banking Panics of 1931–33"](https://www.federalreservehistory.org/essays/banking-panics-1931-33){:target="_blank"}
[^gold]: [Federal Reserve History, "Roosevelt's Gold Program"](https://www.federalreservehistory.org/essays/roosevelts-gold-program){:target="_blank"}
[^es]: [Barry Eichengreen and Jeffrey Sachs, "Exchange Rates and Economic Recovery in the 1930s", The Journal of Economic History, 1985](https://doi.org/10.1017/S0022050700035178){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen (NBER Working Paper 33714, 2025), yearly, 1925 to 1945 and 2007 to 2017, and up to 2025 for the third tab of the first chart, the latest year the database reports: real GDP per person, GDP in dollars and at constant prices, the consumer price index, the unemployment rate and the money supply of the United States, and real GDP per person and consumer prices of the United Kingdom, France and the Netherlands. Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly, for the consumer price index and the long-term interest rate from 1925 to 1941.

**How the series is built:** the database joins national statistics and reconstructed historical series into one yearly series per country and connects the sources by their growth rates. For the 1930s that means estimates made afterwards: national accounts did not exist in 1929 and the United States had no monthly labour force survey before 1940. Shiller's consumer price index is the index of the Bureau of Labor Statistics.

**What I did to it:** I set each series at 100 in 1929, or in September 1929 for the monthly prices, and in 2007 for the comparison. The price level in the split of GDP is GDP in dollars divided by real GDP. The weight of a fixed debt in goods is the price index of September 1929 divided by that of March 1933, and its size against income is 100 divided by the index of GDP in dollars in 1933. The real interest rate is the long-term rate plus the yearly fall in consumer prices. Changes in the unemployment rate are in percentage points. Nothing else is adjusted.

**Limits:** yearly averages hide the turning points inside a year, so the lows of 1933 are those of a year and not of March 1933, when the banks were closed. The unemployment series counts people on government work programmes as unemployed, which makes the rates of 1934 to 1941 higher than a count that treats them as employed. Real GDP per person in each country's own currency compares the course of output, not living standards between countries. The dates on which countries left gold and the causes of the recession of 1937 to 1938 come from the sources in the notes and can't be read from these series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Barry Eichengreen and Jeffrey Sachs, "[Exchange Rates and Economic Recovery in the 1930s](https://doi.org/10.1017/S0022050700035178){:target="_blank"}" (The Journal of Economic History, 1985), on why the countries that devalued early recovered early. Christina Romer, "[What Ended the Great Depression?](https://doi.org/10.1017/S002205070001189X){:target="_blank"}" (The Journal of Economic History, 1992), which finds that nearly all of the American recovery before 1942 came from monetary expansion. Gary Richardson, "[The Great Depression](https://www.federalreservehistory.org/essays/great-depression){:target="_blank"}" (Federal Reserve History, 2013), a short account of the bank failures and of what the central bank did and did not do.

{% include ft-charts-script.html %}
