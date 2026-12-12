---
title: "Why Was the Federal Reserve Created? Ten Crises in 94 Years"
seo_title: "Why Was the Federal Reserve Created? The Panics Before 1913"
date: 2026-12-22 15:00:00 +0100
last_modified_at: 2026-12-22
permalink: /articles/why-the-federal-reserve-was-created
excerpt: "Between 1814 and 1907 the United States had a banking crisis in ten separate years. In the last one, shares fell 38% and a private banker had to stop the run. Six years later the Federal Reserve Act was signed."
description: "Why the Federal Reserve was created in 1913: ten US banking crises in 94 years, $5.75 of money on every dollar of cash, and the panic of 1907, when shares fell 38%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of the nineteenth century the United States had thousands of banks and nobody who could lend them cash in a panic. The data shows how often that went wrong, and how little the new central bank helped the first time it mattered."
key_points:
  - "The United States had a banking crisis in ten separate years between 1814 and 1907. From 1867 to 1913 it had four, against two in the United Kingdom."
  - "Broad money per dollar of cash rose from $3.01 in 1880 to $5.75 in 1907, and in the panic of 1907 share prices fell 37.7% from their high of September 1906."
  - "The Federal Reserve Act was signed on 23 December 1913, but in the next banking crisis broad money fell 33.5% between 1929 and 1933, against 1.1% in 1908."
cover:
  image: /assets/images/articles/why-the-federal-reserve-was-created/cover.jpg
  alt: "A crowd of men in dark coats and bowler hats fills Wall Street in front of the columns of the Sub-Treasury building in New York during the panic of October 1907."
  credit: "A crowd on Wall Street during the panic of October 1907, photographer unknown, New York Public Library, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:1907_Panic.png"
  position: "50% 45%"
  creator: "Unknown photographer, New York Public Library"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 1814 and 1907, the United States had a banking crisis in ten separate years, which is about one every nine years. For most of that time it had no central bank: the charter of the Second Bank of the United States ran out in 1836, and the Federal Reserve Act was signed on 23 December 1913.

Why was the Federal Reserve created? By 1907 American banks had $5.75 of money outstanding for every dollar of cash, nobody could make more cash when depositors wanted theirs back, and in October of that year it took a private banker to stop a run in New York. A bank promises cash on demand and keeps only a fraction of it, so a banking system needs someone who can lend cash when everybody asks at once. I follow the United States from 1800 to 1940 with the Global Macro Database's crisis years, money supply and interest rates, and with Robert Shiller's monthly share prices.

## Ten Banking Crises in 94 Years

A banking crisis is counted here as a year that the Global Macro Database, which brings together the crisis dates of earlier researchers, marks as one with runs on banks or bank failures across the system. The running total of such years shows how the United States compares with the United Kingdom and Canada, up to 1940 and, in the second tab, up to 2025:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2025-12-31")

crises = economics.get_banking_crisis(countries=["United States", "United Kingdom", "Canada"])

# the running total of crisis years since 1800
crisis_count = crises.cumsum()
crisis_count.index = crisis_count.index.astype(str)

# the first tab: up to 1940
crisis_count_to_1940 = crisis_count.loc["1800":"1940"]

# the years themselves
crisis_years = {country: [str(year) for year in crises.index[crises[country] == 1]] for country in crises.columns}
```
{% endcapture %}
{% include ft-chart.html id="fed-crises" src="/assets/data/article-charts.json" label="Banking crises in the United States, the United Kingdom and Canada, running total, 1800 to 1940 and 1800 to 2025" code=code_crises mcp="Using the Global Macro Database, in which years between 1800 and 2025 did the United States, the United Kingdom and Canada have a banking crisis?" %}

**In the 94 years from 1814 to 1907, the United States had a banking crisis in ten of them.** The United Kingdom had eight such years up to 1913 and Canada three. The British total looks close to the American one, but six of the eight came before 1867.

The last of those six was in 1866, and after it the Bank of England came to accept that it should lend freely to sound banks in a panic, which is the rule Walter Bagehot wrote down in Lombard Street in 1873. From 1867 to 1913 the United Kingdom had two crisis years and the United States four. The data only gives the count and says nothing about the cause, but American reformers read it the same way: the commission that Congress set up after 1907 went to study the central banks of Europe.

The American count is on the low side. The Federal Reserve's own history [counts](https://www.federalreservehistory.org/essays/banking-panics-of-the-gilded-age){:target="_blank"} eight panics in New York between 1863 and 1913, and says that those of 1873, 1893 and 1907 spread through the whole country.

After the Federal Reserve Act the American count went up more slowly. From 1914 to 2025 the database marks four crisis years in the United States, which are 1930, 1984, 1990 and 2007, and four in the United Kingdom as well. In 2025 the American total since 1800 was 14 and the British total 12.

## Deposits Grew Almost Twice as Fast as the Cash Behind Them

American banks were easy to topple because so little cash stood behind their deposits. Cash is measured here as M0, notes and coin including what banks keep in reserve, and broad money as M2, which adds the deposits people hold at banks. Broad money per dollar of cash from 1880 to 1913:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1880-01-01", end_date="1913-12-31")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]

# dollars of broad money for every dollar of cash
money_per_dollar_of_cash = money["M2"] / money["M0"]

# both as an index, 1880 = 100
index = money[["M0", "M2"]] / money[["M0", "M2"]].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="fed-money" src="/assets/data/article-charts.json" label="Broad money per dollar of cash in the United States, 1880 to 1913" code=code_money mcp="What were the M0 and M2 money supply of the United States in each year from 1880 to 1913, and how many dollars of M2 were there for each dollar of M0?" %}

In 1880 there was $3.01 of broad money for every dollar of cash, and in 1907 there was $5.75. **Between 1880 and 1907 broad money grew to 5.7 times its size, and cash to 3.0 times.** The economy ran more and more on deposits, and each deposit was a promise to pay cash that the banks did not have for everybody at once.

The rules for banks made that worse. National banks could only issue notes against government bonds they held, so the amount of notes did not grow when the demand for them did. And banks in the countryside kept part of their reserves as deposits with banks in the cities, which in turn kept theirs in New York. When country banks needed cash, they drew it from New York, and the same dollar turned out to be the reserve of several banks.

A bank deposit works like a fixed exchange rate in this respect. Both are promises to pay on demand, and both hold for as long as the reserves last, which is what Mexico found out [when the reserves behind the peso ran out in 1994](/articles/tequila-crisis-1994).

## Short-Term Rates Swung Twice as Much as in Britain

If the amount of cash is fixed, a shortage shows up in what it costs to borrow. Every autumn farmers needed currency to bring their crops to market, the banks in New York lost reserves to the countryside, and short-term loans became expensive. The short-term interest rate of the United States next to that of the United Kingdom, where the Bank of England could lend:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1929-12-31")

rates = economics.get_short_term_interest_rate(countries=["United States", "United Kingdom"], period="yearly")
rates.index = rates.index.astype(str)

# the average rate, and the average size of the change from one year to the next
average_before = rates.loc["1870":"1913"].mean()
swing_before = rates.diff().abs().loc["1871":"1913"].mean()
swing_after = rates.diff().abs().loc["1916":"1929"].mean()
```
{% endcapture %}
{% include ft-chart.html id="fed-rates" src="/assets/data/article-charts.json" label="Short-term interest rates in the United States and the United Kingdom, yearly, 1870 to 1929" code=code_rates mcp="What was the yearly short-term interest rate of the United States and the United Kingdom from 1870 to 1929, and how large was its average change from one year to the next between 1870 and 1913?" %}

From 1870 to 1913 the American rate averaged 4.9% and the British rate 3.4%. **The American rate moved by 1.1 percentage points from one year to the next on average, and the British rate by 0.6.**

American borrowers paid more for short-term money and knew less about what it would cost a year later. The yearly average was 10.3% in 1873 and 1.8% in 1904.

These yearly figures do not show the Federal Reserve calming things down. From 1915 to 1929 the American rate moved by 1.2 points a year on average, with the First World War and a rate of 7.7% in 1920 in between. The pattern within the year did change. Jeffrey Miron [found](https://ideas.repec.org/a/aea/aecrev/v76y1986i1p125-40.html){:target="_blank"} that the seasonal movements in interest rates declined substantially after 1914, and so did the frequency of panics. That is his result from data within the year, and yearly averages can't reproduce it.

## In 1907 Shares Fell 38% and a Private Banker Stopped the Run

The crisis that led to the Federal Reserve began on 16 October 1907, when two speculators, F. Augustus Heinze and Charles Morse, failed in an attempt to corner the stock of United Copper. The president of the Knickerbocker Trust Company turned out to be an associate of Morse, and depositors started to take their money out. On 22 October, after they had withdrawn nearly $8 million, the trust suspended payments. Share prices by month and, in the second tab, the unemployment rate by year:

{% capture code_panic %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1913-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shares = shiller.loc["1905-01":"1910-12", "Price"]

# the fall from the highest month to the lowest month after it
high = shares.loc["1906-01":"1907-12"].idxmax()
low = shares.loc[high:"1908-12"].idxmin()
fall = shares[low] / shares[high] - 1
fall_before_the_run = shares["1907-09"] / shares[high] - 1

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="fed-1907" src="/assets/data/article-charts.json" label="US share prices, monthly, 1905 to 1910, and the unemployment rate, yearly, 1900 to 1913" code=code_panic mcp="Using Robert Shiller's stock market data, what was the US stock price index in each month from January 1905 to December 1910, and how far did it fall from its highest month in 1906 to its lowest month in 1907?" %}

**The S&P Composite fell 37.7% between its monthly average of September 1906 and that of November 1907.** Most of that came before the run. In September 1907 the index was already 25.7% below its high, so the panic hit a market that had been falling for a year. The cost showed up in jobs a year later, when unemployment went from 2.8% in 1907 to 8.0% in 1908.

Jon Moen and Ellis Tallman describe what happened in between in the Federal Reserve's [history of the panic](https://www.federalreservehistory.org/essays/panic-of-1907){:target="_blank"}. The rate on overnight loans to stockbrokers jumped from 9.5% to 70% on the day the Knickerbocker closed and reached 100% two days later. There was no public institution to turn to, so J.P. Morgan collected cash from large banks and companies and decided who would get it. On 26 October the banks of the New York Clearing House restricted the payment of deposits in cash.

Congress acted within months. The Aldrich-Vreeland Act of 30 May 1908 set up the National Monetary Commission. In November 1910 Senator Nelson Aldrich and five others drafted a plan for a central bank at Jekyll Island. On 23 December 1913 President Woodrow Wilson signed the Federal Reserve Act, which says in [its title](https://www.federalreserve.gov/aboutthefed/officialtitle-preamble.htm){:target="_blank"} what it is for: 'to furnish an elastic currency, to afford means of rediscounting commercial paper'. The twelve Reserve Banks opened on 16 November 1914.

## Then and Now: The Fed Did Not Stop the Banking Crisis of 1930

The next banking crisis in the data came in 1930, when the Federal Reserve was sixteen years old, and it went far worse than the one that had led to its creation. Broad money in the six years after 1907 and after 1929:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]
money.index = money.index.astype(str)

# broad money in the six years from 1907 and from 1929, with the first year = 100
after_1907 = (money.loc["1907":"1913", "M2"] / money.loc["1907", "M2"] * 100).reset_index(drop=True)
after_1929 = (money.loc["1929":"1935", "M2"] / money.loc["1929", "M2"] * 100).reset_index(drop=True)

# cash, and broad money per dollar of cash
cash_1929_to_1933 = money.loc["1933", "M0"] / money.loc["1929", "M0"] - 1
money_per_dollar_of_cash = money["M2"] / money["M0"]

# share prices and unemployment in the second crisis
shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shares = shiller.loc["1929-01":"1933-12", "Price"]
fall = shares.min() / shares.max() - 1

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="fed-then-now" src="/assets/data/article-charts.json" label="US broad money in the six years after 1907 and after 1929" code=code_then_now mcp="How did the M2 money supply of the United States change from 1907 to 1913 and from 1929 to 1935, and what happened to M0 over the same years?" %}

In 1908 broad money was 1.1% below its level of 1907, and a year later it was 9.7% above it. **Between 1929 and 1933, broad money fell 33.5%.**

Cash was 20.1% higher in 1933 than in 1929, so the money that disappeared was deposits. Banks failed, people held notes instead, and broad money per dollar of cash went from $8.99 to $4.98, which undid thirty years of the rise in the second chart.

Share prices fell 84.8% between September 1929 and June 1932, and unemployment reached 24.9% in 1933, three times its level of 1908.

The Act had given the country a bank that could make cash in a panic, and left it to the people running it whether to do so. In 1930 over 8,000 commercial banks were members of the Federal Reserve System and nearly 16,000 were not, and the Reserve Banks disagreed about whom to help. Gary Richardson [describes](https://www.federalreservehistory.org/essays/banking-panics-1930-31){:target="_blank"} how the Atlanta bank lent widely while the St. Louis bank refused to lend for the benefit of banks outside the system. The Federal Reserve's own history calls its failure to stem the decline in the supply of money its 'most serious sin of omission'.

For a banking system under strain, the series to watch is the one in the second chart. Money per dollar of cash rises slowly for decades while confidence lasts. When it falls within a year or two, deposits are being turned back into cash, and how far it falls depends on whether the central bank lends.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the banking crisis years of the United States and the United Kingdom, 1800 to 2025, and of Canada, 1800 to 2020, the M0 and M2 money supply of the United States, 1880 to 1935, the short-term interest rates of the United States and the United Kingdom, 1870 to 1929, and the US unemployment rate, 1900 to 1933; Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"} for the S&P Composite by month, 1905 to 1933.

**How the series is built:** the database marks a year as a banking crisis from the datings of earlier research and joins historical sources for money and interest rates into one series per country. Interest rates are the average of each year. Shiller's share prices are monthly averages of daily closing prices.

**What I did to it:** I added up the crisis years since 1800 into a running total, divided M2 by M0, and set M2 to 100 in 1907 and in 1929. The swing of an interest rate is the average size of its change from one year to the next, in percentage points. The fall in share prices runs from the highest month to the lowest month after it. Nothing else is adjusted.

**Limits:** researchers date banking crises differently, and this database leaves out the panic of 1893, so the count of ten is a low one. Money and unemployment before 1914 are estimates made afterwards. Everything except the share prices is yearly, so the weeks of a panic are not in the data. The events and the figures for October 1907 and for 1930 come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jon Moen and Ellis Tallman, "[The Panic of 1907](https://www.federalreservehistory.org/essays/panic-of-1907){:target="_blank"}" (Federal Reserve History, 2015), for the run on the trust companies day by day. Jeffrey Miron, "[Financial Panics, the Seasonality of the Nominal Interest Rate, and the Founding of the Fed](https://ideas.repec.org/a/aea/aecrev/v76y1986i1p125-40.html){:target="_blank"}" (American Economic Review, 1986), on what the Federal Reserve changed in interest rates within the year. Milton Friedman and Anna Schwartz, [A Monetary History of the United States, 1867-1960](https://press.princeton.edu/books/paperback/9780691003542/a-monetary-history-of-the-united-states-1867-1960){:target="_blank"} (Princeton University Press, 1963), for the money supply through every panic from 1873 to 1933.

{% include ft-charts-script.html %}
