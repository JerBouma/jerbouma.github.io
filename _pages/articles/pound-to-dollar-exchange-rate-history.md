---
title: "Pound to Dollar Exchange Rate History: $4.56 to $1.28"
seo_title: "Pound to Dollar Exchange Rate History Since 1791"
date: 2030-10-29 15:00:00 +0100
last_modified_at: 2029-04-10
permalink: /articles/pound-to-dollar-exchange-rate-history
excerpt: "For well over a century a pound bought almost five dollars, until wars, devaluations and British inflation wore most of that away."
description: "The pound to dollar exchange rate history from 1791 to 2024: from $4.56 to $1.28, a fall of 72%, through the gold standard, three devaluations and the float."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For more than a century the pound and the dollar were tied to each other through gold. What happened after that tie broke says a great deal about prices in both countries."
cover:
  image: /assets/images/articles/pound-to-dollar-exchange-rate-history/cover.jpg
  alt: "Watercolour of the steamship Great Eastern at anchor in a calm bay with four smaller ships around it, flying British and American flags from their masts under a hazy sky."
  credit: "The Atlantic Telegraph Cable Fleet Assembled at Berehaven, 1866, Robert Charles Dudley, CC0 (The Metropolitan Museum of Art, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Atlantic_Telegraph_Cable_Fleet_Assembled_at_Berehaven_(Southwest_Coast_of_Ireland)-_Ships,_the_Great_Eastern,_H.M.S._Terrible,_the_Alby,_the_Medway_and_the_William_Cory_MET_DP119840.jpg"
  position: "50% 60%"
  creator: "Robert Charles Dudley"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the 1790s the young United States had only just made the dollar its money, and a pound sterling bought about four and a half of them. In 2024 a pound bought about one and a quarter dollars. Did the pound lose that value bit by bit over two centuries, or did something happen at particular moments? And how much of it was a real loss for someone holding pounds?

## In the Gold Years Only Wars Moved the Rate

For most of the nineteenth century both countries promised to pay out their money in a fixed weight of gold, and so the price of one in the other was set by the gold in them. The rate kept returning to the same level for well over a century before it started on its long way down:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

# the yearly rate of the Bank of England, 1791 to 2016
pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)

# the daily rate of the BIS is pounds per dollar: its inverse, averaged per year, extends the series to 2024
daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()

pound = pd.concat([pound.loc[:2016], per_year.loc[2017:2024]])

fall = pound.loc[2024] / pound.loc[1791] - 1
highest_years = pound.sort_values(ascending=False).head(4)
last_year_above_4 = pound[pound > 4].index.max()
last_year_above_2 = pound[pound > 2].index.max()
```
{% endcapture %}
{% include ft-chart.html id="gbp-long" src="/assets/data/article-charts.json" label="US dollars for one pound sterling per year, 1791 to 2024" code=code_long mcp="Using the Bank of England's millennium of macroeconomic data, how many US dollars did one pound buy in each year from 1791 to 2016, in which years was the rate highest and lowest, and what was the last year in which a pound bought more than 4 dollars?" %}

**Twice a war made one of the two countries stop paying out gold for its notes.**

The first time it was Britain. In 1797, with the country at war with revolutionary France and a French landing in Wales setting off a run on the Bank of England's gold, the government told the Bank to stop paying out, and it took until 1821 to return to gold. That story is told in the article on [the Bank Restriction Act of 1797](/articles/bank-restriction-act-1797). The second time it was the United States. To pay for the Civil War the United States stopped paying gold for its notes at the end of 1861 and printed the 'greenbacks', paper dollars that were worth less than the gold they had stood for.[^gold] In 1864 a pound cost almost ten of those paper dollars, twice its usual price. It was the dollar that had fallen, and when the United States went back to gold in 1879 the rate returned to where it had been.

## Merchants Kept the Rate in Line

Under gold, the price of a pound in dollars had a natural level. Both currencies were a weight of gold, and the number of dollars with the same gold content as one pound, about $4.87, is called the parity.[^gold] In the decades before the First World War the rate hardly ever left it:

{% capture code_gold %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)

# the distance to the parity of $4.8665, the dollars with the gold content of one pound
distance = pound / 4.8665 - 1

gold_standard = distance.loc[1879:1913]
furthest_below, furthest_above = gold_standard.min(), gold_standard.max()
years_within_half_a_percent = (gold_standard.abs() < 0.005).sum()

before_the_civil_war = distance.loc[1821:1861]
years_within_two_percent = (before_the_civil_war.abs() < 0.02).sum()

# the average size of the change from one year to the next
change = pound.pct_change().abs()
average_change = change.loc[1879:1913].mean()
```
{% endcapture %}
{% include ft-chart.html id="gbp-gold" src="/assets/data/article-charts.json" label="Distance of the yearly dollar rate of the pound to its gold parity of 4.8665 dollars, 1821 to 1931" code=code_gold mcp="Using the Bank of England's millennium of macroeconomic data, how many US dollars did one pound buy in each year from 1879 to 1913, and how far was each year from the gold parity of 4.8665 dollars?" %}

**From 1879 to the First World War the rate never even moved 1% away from the parity.**

No government had to defend that level, because merchants and bankers did it for a profit. When a pound became much cheaper in dollars than the gold in it, it paid to buy pounds, change them into gold at the Bank of England and ship the gold to New York. The cost of shipping, insurance and the interest lost on the way was well under 1%, and that cost set how far the rate could stray. Before the Civil War the band was a little wider, at a time when the crossing took weeks and news from London reached New York only when a ship arrived. In 1866 the steamship Great Eastern laid the first lasting telegraph cable across the Atlantic, and traders call the rate between the pound and the dollar 'cable' after it.

## Three Devaluations Cut the Pound in Half

The First World War ended that world. Britain kept the rate close to its old level during the war with borrowed dollars, let it fall once the support stopped, and brought it back to the old parity in 1925. The return did not last. In September 1931, in the middle of the Great Depression and after weeks in which foreign money was pulled out of London, the Chancellor Philip Snowden told Parliament that "we had no alternative but to suspend the gold convertibility of the currency".[^1931] Over the next forty years the pound went down in steps:

{% capture code_steps %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)
pound = pound.loc[1913:1972]

# leaving gold in September 1931, and the dollar's own devaluation of 1933 and 1934
fall_1930_to_1932 = pound.loc[1932] / pound.loc[1930] - 1

# the three official rates after the parity of $4.8665
step_1939 = 4.03 / 4.8665 - 1
step_1949 = 2.80 / 4.03 - 1
step_1967 = 2.40 / 2.80 - 1
all_three = 2.40 / 4.8665 - 1

lowest_and_highest_1950_to_1966 = pound.loc[1950:1966].agg(["min", "max"])
```
{% endcapture %}
{% include ft-chart.html id="gbp-steps" src="/assets/data/article-charts.json" label="US dollars for one pound sterling per year, 1913 to 1972" code=code_steps mcp="Using the Bank of England's millennium of macroeconomic data, how many US dollars did one pound buy in each year from 1913 to 1972, and by how much did the rate fall between 1930 and 1932, between 1948 and 1950 and between 1966 and 1968?" %}

**Each fixed rate held for as long as there were reserves to defend it, and then fell in one step.**

The fall of 1931 was undone within a few years, because in 1933 and 1934 President Roosevelt cut the gold value of the dollar as well. The steps that stayed were official. At the outbreak of the Second World War the rate was fixed at $4.03. In 1949, with Britain short of dollars to pay for imports, it was lowered to $2.80, and in November 1967, after years of trade deficits and runs on sterling, Harold Wilson's government lowered it once more, to $2.40.[^callaghan] That story has its own article, [the 1967 pound devaluation](/articles/pound-devaluation-1967).

In between the steps the rate hardly moved, and each step came over a weekend, once the government had decided it could no longer hold the old rate. The Mexican peso went the same way when [its band broke in December 1994](/articles/tequila-crisis-1994).

## The Market Took Over in 1972

The system of fixed rates set up after the Second World War, with the dollar tied to gold and the other currencies tied to the dollar, came apart in the early 1970s, after the United States stopped exchanging dollars for gold in August 1971. In June 1972, during another run on sterling, the Chancellor Anthony Barber announced that "as a temporary measure, sterling will be allowed to float".[^float] It has floated ever since, which means the market sets the rate every day and nobody promises a level:

{% capture code_float %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2024-12-31")

# the BIS quotes pounds per dollar: the inverse is dollars per pound
daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)

floating = daily.loc["1972-06-23":"2024-12-31"]

highest_and_lowest = floating.agg(["idxmax", "max", "idxmin", "min"])
fall_1980_to_1985 = floating.loc["1985-02-26"] / floating.loc["1980-10-24"] - 1
fall_2007_to_2009 = floating.loc["2009-01-23"] / floating.loc["2007-11-08"] - 1
share_of_days_below_2 = (floating < 2).mean()
largest_daily_falls = floating.pct_change().sort_values().head(5)

# the average size of the change of the yearly average from one year to the next
per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()
average_change = per_year.pct_change().abs().loc[1973:2024].mean()
```
{% endcapture %}
{% include ft-chart.html id="gbp-float" src="/assets/data/article-charts.json" label="US dollars for one pound sterling on each trading day, 23 June 1972 to 31 December 2024" code=code_float mcp="Using the daily exchange rates of the Bank for International Settlements, how many US dollars did one pound buy on each trading day from 23 June 1972 to 31 December 2024, and on which days was the rate highest and lowest?" %}

**Without a promise to hold it, the pound moved more in an ordinary year than it had in decades under gold.**

The swings were large in both directions. In the early 1980s the pound lost more than half of its dollar value in less than five years, as the dollar soared, and in February 1985 a pound bought barely more than a dollar. During the financial crisis of 2008 it lost about a third in little over a year. Over half a century of floating the pound halved once more, and on most days it bought less than $2.

## Prices Explain Most of the Fall

A pound that buys fewer dollars isn't worth less to the person who holds it if those dollars buy more than before. The rate after consumer prices, also called the real exchange rate, takes that into account by adjusting the rate for the prices in both countries. The idea behind it is called [purchasing power parity](/articles/purchasing-power-parity): over long periods an exchange rate should move to make up for the difference in inflation between two countries. Once prices are taken into account, most of the pound's long fall disappears:

{% capture code_real %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1791-01-01", end_date="2024-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound = pound["$/£ exchange rate"].dropna().astype(float)
pound.index = pound.index.astype(str).astype(int)

daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
per_year = daily.groupby(daily.index.str[:4].astype(int)).mean()

pound = pd.concat([pound.loc[:2016], per_year.loc[2017:2024]])

# the rate after consumer prices: dollars per pound times British prices, divided by American prices
consumer_prices = economics.get_consumer_price_index(countries=["United Kingdom", "United States"], period="yearly")
consumer_prices = consumer_prices.astype(float)
consumer_prices.index = consumer_prices.index.astype(str).astype(int)
relative_prices = consumer_prices["United Kingdom"] / consumer_prices["United States"]
after_prices = pound * relative_prices

# both with the average of 1879 to 1913 at 100
index = pd.DataFrame({"Dollars per pound": pound, "After consumer prices": after_prices})
index = index / index.loc[1879:1913].mean() * 100

change_1791_to_2024 = index.loc[2024] / index.loc[1791] - 1
change_1913_to_2024 = index.loc[2024] / index.loc[1913] - 1
price_rise_since_1913 = consumer_prices.loc[2024] / consumer_prices.loc[1913]
years_within_a_fifth = index["After consumer prices"].loc[1879:].between(80, 120).sum()

# how fast a distance to the average disappears: the half-life from a regression on the year before
log = np.log(after_prices)
deviation = (log - log.mean()).to_numpy()
persistence = np.polyfit(deviation[:-1], deviation[1:], 1)[0]
half_life_in_years = np.log(0.5) / np.log(persistence)
```
{% endcapture %}
{% include ft-chart.html id="gbp-real" src="/assets/data/article-charts.json" label="Dollar rate of the pound before and after consumer prices in both countries, 1791 to 2024, average of 1879 to 1913 = 100" code=code_real mcp="Using the Bank of England's millennium of macroeconomic data, what were the dollar rate of the pound and the real dollar rate of the pound in each year from 1791 to 2016, and by how much did each change over the whole period?" %}

**Measured by what it buys, the pound of 2024 was worth only about a tenth less in dollars than the pound of 1791.**

Since 1913 prices in Britain rose more than three times as much as prices in the United States, and nearly all of the pound's fall against the dollar in those years is that difference.

The link is loose, though. The rate after prices can stay well above or below its average for years, as it did in 1980, when the pound bought far more in America than usual, and five years later, when it bought less than usual. The devaluations look different in this light as well. After eighteen years at $2.80, British prices had risen enough to make the pound dear again, and the step of 1967 brought the rate after prices back to about where it had been in the gold standard years. The float did the same in the 1980s, only without anyone deciding it.

## Then and Now: A Referendum Instead of a Devaluation

On 23 June 2016 the United Kingdom voted to leave the European Union, a result that markets had not expected and that became known during the night. The next day the pound had its largest fall on a single day since it started to float:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2025-12-31")

daily = economics.get_exchange_rates(countries="United Kingdom", period="daily")
daily = 1 / daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
days = list(daily.index)

# the 390 trading days after the last quote before each fall, with that quote at 100
number_of_days = days.index("2017-12-29") - days.index("2016-06-23")
after = {}
for last_quote in ["1967-11-17", "2016-06-23"]:
    position = days.index(last_quote)
    after[last_quote] = daily.iloc[position : position + number_of_days + 1].to_numpy()
after = pd.DataFrame(after)
index = after / after.iloc[0] * 100

first_day = index.iloc[1]
lowest = index.agg(["min", "idxmin"])
last_day = index.iloc[-1]

# the second tab: the daily rate from the day of the vote to the end of 2025
since_vote = daily.loc["2016-06-23":"2025-12-31"]
lowest_since_vote = since_vote.agg(["idxmin", "min"])
days_back_at_the_vote_level = (since_vote.iloc[1:] >= since_vote.iloc[0]).sum()
december_2025 = daily.loc["2025-12-01":"2025-12-31"].mean()
```
{% endcapture %}
{% include ft-chart.html id="gbp-then-now" src="/assets/data/article-charts.json" label="US dollars per pound in the 390 trading days after 17 November 1967 and after 23 June 2016, last quote before the fall = 100, and from 23 June 2016 to 31 December 2025" code=code_then_now mcp="Using the daily exchange rates of the Bank for International Settlements, how many US dollars did one pound buy on each trading day from 23 June 2016 to 31 December 2025, by how much did the rate fall on 24 June 2016, on which day was it lowest, and what was the average in December 2025?" %}

**In 1967 the government picked the new level over a weekend, while in 2016 the market took more than half a year to find it.**

Once the new rate of 1967 was in place, the pound stayed close to it. After the referendum it kept falling for months, as investors tried to work out what leaving would mean for trade and for the City of London, and its low in the first year and a half came early in 2017. Adjusted for prices it was cheap by the standard of two centuries, though no cheaper than in 1985.

Up to the end of 2025 the pound never got back to where it had been on the day of the vote. Its lowest point came in September 2022, after a budget of large unfunded tax cuts made investors sell British government bonds and the Bank of England had to step in, a story told in the article on [the gilt crisis of 2022](/articles/uk-gilt-crisis-2022).[^boe] In December 2025 a pound bought about $1.34 on average, around a tenth less than on the day of the referendum.

What I would watch is the rate after consumer prices against its own long average, and how far and how long it has been away from it. Using that average as a guide rests on the two countries staying alike. If one of them became much more productive than the other for a long time, the average itself would move, and two centuries of data would say little about the level to expect.

[^gold]: [Lawrence H. Officer, "Gold Standard", EH.net Encyclopedia of Economic and Business History](https://eh.net/encyclopedia/gold-standard/){:target="_blank"}
[^1931]: [Hansard, House of Commons, "Gold Standard (Amendment) Bill", 21 September 1931](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"}
[^callaghan]: [James Callaghan, statement on the exchange rate, House of Commons, 20 November 1967](https://api.parliament.uk/historic-hansard/commons/1967/nov/20/lbexchange-rate){:target="_blank"}
[^float]: [Hansard, House of Commons, "£ Sterling", 23 June 1972](https://api.parliament.uk/historic-hansard/commons/1972/jun/23/lb-sterling){:target="_blank"}
[^boe]: [Bank of England, gilt market operation, 28 September 2022](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly dollar rate of the pound, 1791 to 2016; the daily [US dollar exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} of the Bank for International Settlements, 10 August 1953 to 31 December 2024, and to 31 December 2025 for the second tab of the last chart; yearly consumer prices of the United Kingdom and the United States from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, 1791 to 2024.

**How the series is built:** the yearly rate is an average over the year in US dollars per pound. The daily rate is one quote per trading day, published as pounds per dollar to four decimals. The parity of $4.8665 follows from the gold content of the two currencies from 1837.

**What I did to it:** I took the inverse of the daily series to get dollars per pound and extended the yearly series from 2017 to 2024 with the average of the daily quotes of each year. Over the years the two sources share, 1954 to 2016, they differ by 0.1% on average and by 0.6% at most. The rate after consumer prices is the yearly rate multiplied by British consumer prices and divided by American ones, and both rates are set to 100 at their average of 1879 to 1913. The half-life comes from a regression of the logarithm of the rate after prices, measured against its average of 1791 to 2024, on its value a year earlier. The falls in the daily series are measured from quote to quote.

**Limits:** a yearly average spreads a devaluation over two years and hides the extremes of single days. Consumer prices before 1913 are reconstructions, and the Bank of England's own real dollar rate, which uses other price series, lies lower before 1871. The official rates of 1939, 1949 and 1967 and the dates of the gold standard come from the historical record, not from the data. The comparison is with the dollar only, and part of every move belongs to the dollar.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James R. Lothian and Mark P. Taylor, "[Real Exchange Rate Behavior: The Recent Float from the Perspective of the Past Two Centuries](https://doi.org/10.1086/262031){:target="_blank"}" (Journal of Political Economy 104(3), 1996), which tests purchasing power parity on the dollar rate of the pound from 1791. Lawrence H. Officer, "[Between the Dollar-Sterling Gold Points](https://doi.org/10.1017/CBO9780511559723){:target="_blank"}" (Cambridge University Press, 1996), on the parity and the cost of shipping gold. Alain Naef, "[An Exchange Rate History of the United Kingdom, 1945-1992](https://doi.org/10.1017/9781108878333){:target="_blank"}" (Cambridge University Press, 2022, open access), on the fixed rates and the first twenty years of the float.

{% include ft-charts-script.html %}
