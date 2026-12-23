---
title: "The 1967 Pound Devaluation: From $2.80 to $2.40"
seo_title: "1967 Pound Devaluation: Why Sterling Fell to $2.40"
date: 2030-01-29 15:00:00 +0100
last_modified_at: 2028-10-10
permalink: /articles/pound-devaluation-1967
excerpt: "In November 1967 Britain gave up the fight for its exchange rate and cut the pound against the dollar. The government had borrowed for three years to avoid it, and people soon felt it in the shops."
description: "The 1967 pound devaluation from $2.80 to $2.40: why a 14.3% cut followed 17 years of higher inflation, Bank Rate at 8%, and what happened to trade and prices."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For three years a Labour government borrowed abroad and raised interest rates to defend the pound. In the autumn of 1967 it ran out of ways to do so, and the Prime Minister went on television to explain what that meant for the pound in your pocket."
cover:
  image: /assets/images/articles/pound-devaluation-1967/cover.jpg
  alt: "Colour photograph of Harold Wilson with a pipe in his mouth, seated on a sofa, listening to Lyndon Johnson, who leans towards him in a dark suit below a gilt picture frame."
  credit: "President Lyndon B. Johnson meets Prime Minister Harold Wilson at the White House, 29 July 1966, photo by Yoichi Okamoto, LBJ Library, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lyndon_B._Johnson_meets_with_Prime_Minister_Harold_Wilson_C2537-5.jpg"
  position: "50% 30%"
  creator: "Yoichi Okamoto"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of Saturday 18 November 1967 the British government announced that the pound would no longer be worth $2.80. From the Monday it would be worth $2.40. Harold Wilson's Labour government had come to power in the autumn of 1964 and had spent the three years since then trying to avoid exactly this, with loans from other central banks, higher interest rates and cuts at home. The next evening Wilson went on television to explain to the country what had happened and what it meant for them.

How does a government lose a fight over its own currency, and what does a cheaper pound do to the people who earn and spend it? The answer starts long before that weekend, in the years after the war when the rate of $2.80 was set.

## The Rate Britain Had Promised to Keep

After the Second World War most Western countries tied their currencies to the dollar under the Bretton Woods system. Each currency had a fixed price in dollars, and its central bank bought or sold it to keep the market close to that price. For Britain the price had been $2.80 since 1949, when the pound was cut from about four dollars. The pound in dollars from the end of the war:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

# the yearly rate in the Bank of England's millennium dataset
yearly_rate = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
yearly_rate.index = yearly_rate.index.astype(str)
yearly_rate = yearly_rate.loc["1945":"1976"]

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes pounds per dollar, so the price of a pound in dollars is its inverse
pound = 1 / rates["United Kingdom"].dropna()

fall_of_the_par_value = 2.40 / 2.80 - 1
fall_in_the_data = pound.loc["1967-11-20"] / pound.loc["1967-11-17"] - 1
largest_falls = pound.pct_change().loc[:"1972-12-29"].nsmallest(2)

# what other currencies did against the dollar in the week of the devaluation
others = 1 / rates[["Denmark", "Spain", "Germany", "France", "Netherlands", "Italy", "Switzerland"]]
change_in_the_week = others.loc["1967-11-24"] / others.loc["1967-11-17"] - 1

daily_rate = pound.loc["1953-08-10":"1972-12-29"]
around_the_devaluation = pound.loc["1967-09-01":"1968-03-29"]

# where the pound stands: the average of the daily rate in each month up to December 2025
monthly_rate = pound.loc["1953-08-10":"2025-12-31"]
monthly_rate = monthly_rate.groupby(monthly_rate.index.str[:7]).mean()
```
{% endcapture %}
{% include ft-chart.html id="p67-pound" src="/assets/data/article-charts.json" label="US dollars per pound, yearly from 1945 to 1976, daily from 1953 to 1972, daily around the devaluation of November 1967 and monthly from 1953 to 2025" code=code_pound mcp="What was the dollar exchange rate of the pound in the Bank of England's millennium of macroeconomic data in each year from 1945 to 1976, what was the daily BIS exchange rate of the United Kingdom against the US dollar from 1 September 1967 to 29 March 1968 expressed as dollars per pound, by how much did it change between 17 November and 20 November 1967, and what was its average in December 2025?" %}

**When the markets opened on Monday 20 November, the pound bought about an eighth fewer dollars than on the Friday before.** It was the largest fall in a single day in the two decades of the fixed rate, and for the next four years the pound stayed close to its new price.

In 1949 much of the world had followed Britain down. This time few did. Spain and Denmark cut their currencies in the same week, while the D-mark, the French franc and the other large European currencies stayed where they were. That was what the Chancellor of the Exchequer, James Callaghan, had hoped for. He told the House of Commons that the new rate gave Britain "a substantial competitive advantage without leading other countries to follow us".[^hansard]

The new fixed rate lasted less than five years. In the summer of 1972 the pound was allowed to float, and the market has set its price ever since. In the strong-dollar years of the mid-1980s it fell to about $1.10, and in December 2025 a pound bought $1.34 on average, a little more than half of the rate that was set in 1967.

## Prices Had Undone the Devaluation of 1949

A fixed exchange rate says nothing about what happens to prices on either side of it. If British prices rise faster than American ones while the exchange rate stays the same, British goods slowly become dearer for Americans, and American goods cheaper for the British. The real exchange rate measures that: it is the dollar rate of the pound adjusted for the difference in consumer prices, and it rises when British goods get dearer. The pound before and after that adjustment, from the years just before the cut of 1949:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1976-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(series=["$/£ exchange rate", "Real $/£ exchange rate"])
millennium.index = millennium.index.astype(str)
millennium = millennium.loc["1948":"1972"]

# the yearly rate before and after the difference in consumer prices, with 1950 at 100
nominal_and_real = millennium / millennium.loc["1950"] * 100

real = millennium["Real $/£ exchange rate"]
real_1966_against_1948 = real.loc["1966"] / real.loc["1948"] - 1
real_1968_against_1966 = real.loc["1968"] / real.loc["1966"] - 1

# consumer prices of both countries with 1950 at 100, from the yearly inflation rates
inflation = economics.get_inflation_rate(countries=["United Kingdom", "United States"], period="yearly")
inflation.index = inflation.index.astype(str)
average_inflation = inflation.loc["1951":"1967"].mean()

price_levels = (1 + inflation.loc["1951":"1972"]).cumprod() * 100
price_levels.loc["1950"] = 100.0
price_levels = price_levels.sort_index()
```
{% endcapture %}
{% include ft-chart.html id="p67-real" src="/assets/data/article-charts.json" label="Nominal and real dollar rate of the pound, 1948 to 1972, and consumer prices in the United Kingdom and the United States, 1950 to 1972" code=code_real mcp="What were the nominal and the real dollar exchange rate of the pound in the Bank of England's millennium of macroeconomic data in each year from 1948 to 1972, and what was the yearly inflation rate of the United Kingdom and the United States from 1951 to 1972?" %}

**By the middle of the 1960s British goods were again as dear in dollars as they had been before the cut of 1949.** The nominal rate had not moved in all those years, so the change came from prices. In the seventeen years before the devaluation British consumer prices rose about twice as fast as American ones.

The devaluation of 1967 undid roughly half of the rise in the real rate since 1950. A note of caution is due here, as the real rate compares Britain with one country only, and Britain traded more with Europe than with the United States.

## Small Deficits, Thin Reserves

The trade figures that brought the pound down were modest. The current account is the country's balance with the rest of the world on trade and income. That balance, and the reserves the Bank of England held to defend the rate:

{% capture code_current %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1976-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

# the current account and the balance of trade in goods and services, as a share of GDP
balances = millennium.loc[
    "1950":"1972",
    [
        "Current account (as a % of nominal GDP)",
        "Trade deficit (as a % of nominal GDP)",
    ],
]

average_1950_to_1967 = balances.loc["1950":"1967", "Current account (as a % of nominal GDP)"].mean()

# total reserves including gold at the end of the year, in millions of US dollars
reserves = economics.get_foreign_exchange_reserves(countries="United Kingdom")
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["1960":"1972"]
```
{% endcapture %}
{% include ft-chart.html id="p67-current" src="/assets/data/article-charts.json" label="Current account and trade balance of the United Kingdom as a share of GDP, 1950 to 1972, and total reserves at the end of each year from 1960 to 1972" code=code_current mcp="In the Bank of England's millennium of macroeconomic data, what were the current account and the trade deficit of the United Kingdom as a share of GDP in every year from 1950 to 1972, and what were the total reserves including gold of the United Kingdom at the end of each year from 1960 to 1972 according to the World Bank?" %}

**In its worst years of the 1960s Britain spent about one per cent of its income more abroad than it earned there, and that was enough.**

The reason lies in the reserves. A fixed rate holds as long as the central bank can buy every pound that is offered at that price, and the Bank of England had less than $3 billion in reserves at the end of 1967, part of it borrowed. Next to that, the pound was a reserve currency. Many countries, most of them in the Commonwealth, kept their own savings in London, and those balances were several times larger than what the Bank held against them. Every bad month for trade made those holders wonder whether their pounds would keep their value, and selling by some of them made it more likely that they would not.

Wilson's government met four runs on the pound, or waves of selling, between the autumn of 1964 and 1967, and each time it borrowed from other central banks to get through it.[^bordo] In 1967 the bad news piled up. In June came the Six-Day War between Israel and its neighbours, after which the Suez Canal stayed closed, and in the autumn dock strikes held up exports. Wilson named all three in his broadcast.[^bbc]

## Each Run Was Met With a Higher Bank Rate

The other tool a government has is the interest rate, because a higher rate pays people to keep their money in the currency. Bank Rate was the rate at which the Bank of England lent to the London money market. Every move in it from the late 1950s until the pound floated:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1976-12-31")

# Bank Rate on each day
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
bank_rate = policy_rates["United Kingdom"].dropna()

# the days on which the rate changed
changes = bank_rate[bank_rate.diff() != 0].loc["1957-01-01":"1972-06-30"]
highest_before = bank_rate.loc[:"1967-11-17"].max()

bank_rate = bank_rate.loc["1957-01-01":"1972-06-30"]
```
{% endcapture %}
{% include ft-chart.html id="p67-rate" src="/assets/data/article-charts.json" label="Bank Rate of the Bank of England, daily from 1957 to 1972" code=code_rate mcp="What was the central bank policy rate of the United Kingdom in the daily BIS data from 1 January 1957 to 30 June 1972, on which days did it change, and what was its highest level before 20 November 1967?" %}

**With the devaluation Bank Rate went to 8%, higher than at any time since the war.** The history of the rate is a record of the pound's troubles: it jumps when the currency is sold and comes down in small steps once the selling stops. In the weeks before the devaluation it was raised twice, and that did not stop the selling.

Raising the rate after giving up the old price looks odd at first. A devaluation only works if people believe the new rate will hold, and the measures Callaghan announced were meant to convince them. Next to the higher rate came limits on bank lending, larger deposits for cars bought on hire purchase and slower growth in public spending, including on defence. The government also applied to the IMF for a standby loan, and with the credits of other central banks it had around $3 billion to defend the new rate, more than its own reserves.[^hansard] The rate stayed at 8% until the spring of 1968.

## The Pound in Your Pocket Bought Less

In his broadcast Wilson said that the pound was now worth less abroad, and added a sentence that was quoted back at him for years: "It does not mean, of course, that the pound here in Britain, in your pocket or purse or in your bank, has been devalued."[^bbc] What the cheaper pound did to the prices Britain paid and charged abroad, and to prices in its shops:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1976-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

# prices and volumes of imports and exports, with the year of the devaluation at 100
trade_prices = millennium.loc["1964":"1972", ["Import prices", "Export prices"]]
trade_prices = trade_prices / trade_prices.loc["1967"] * 100

trade_volumes = millennium.loc["1964":"1972", ["Export volumes", "Import volumes"]]
trade_volumes = trade_volumes / trade_volumes.loc["1967"] * 100

# the current account in millions of pounds and as a share of GDP
current_account = millennium.loc["1966":"1971", ["Current account", "Current account (as a % of nominal GDP)"]]

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United Kingdom"].pct_change(12).loc["1966-01":"1972-12"]
```
{% endcapture %}
{% include ft-chart.html id="p67-after" src="/assets/data/article-charts.json" label="Import and export prices, export and import volumes and consumer price inflation of the United Kingdom, 1964 to 1972" code=code_after mcp="In the Bank of England's millennium of macroeconomic data, what were import prices, export prices, export volumes, import volumes and the current account of the United Kingdom in each year from 1964 to 1972, and what was the change on a year earlier of the OECD monthly consumer price index of the United Kingdom in each month from January 1966 to December 1972?" %}

**Within a year prices in the shops were rising about three times as fast as before the devaluation.** Britain imported much of its food and raw materials, and those now cost more pounds. Callaghan had been plainer than Wilson in the House of Commons, where he warned of "a small but noticeable rise in prices".[^hansard]

Trade improved, but slowly. In the first year exports grew strongly, but imports cost more, and the deficit was about as large as before. Economists call this pattern the J-curve: the balance gets worse or stays the same before the volumes catch up. The turn came in 1969, when Britain again earned more abroad than it spent there, and the surplus grew until 1971.

The gain did not last, and my reading is that prices are the reason again. Inflation kept rising into the early 1970s, and by 1972 the real rate was almost back where it had been in 1966. Wages, the budget and world prices all moved in those years as well, so the data shows the order of events and can't prove the cause.

## Then and Now: In 1992 the Pound Fell as Far and Prices Did Not Follow

Twenty-five years later a British government gave up a fixed rate again. In 1990 the pound had joined the Exchange Rate Mechanism, which tied the European currencies to each other and, in practice, to the D-mark. On 16 September 1992, the day that became known as Black Wednesday, the government gave up the defence and the pound left. The pound, prices and the Bank of England's rate after both dates:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1995-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes pounds per dollar, so the price of a pound in dollars is its inverse
pound = 1 / rates["United Kingdom"].dropna()

# the BIS gives the D-mark before 1999 in euros at the fixed rate of 1.95583 D-marks per euro
pound_in_marks = (pound * rates["Germany"] * 1.95583).dropna()

policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rate = policy_rates["United Kingdom"].dropna()
policy_rate = policy_rate.reindex(pound.index.union(policy_rate.index)).ffill().reindex(pound.index)

index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United Kingdom"].pct_change(12)


def around(series, last_day, before, after, rebase=False):
    labels = list(series.index)
    position = labels.index(last_day)
    path = series.iloc[position - before : position + after + 1]
    if rebase:
        path = path / series.loc[last_day] * 100
    return pd.Series(path.to_numpy(), index=range(-before, after + 1))


# the pound from 60 trading days before the last day at the old rate to 320 after, that day at 100
pound_paths = pd.DataFrame(
    {
        "1967, in dollars": around(pound, "1967-11-17", 60, 320, rebase=True),
        "1992, in D-marks": around(pound_in_marks, "1992-09-16", 60, 320, rebase=True),
    }
)

# inflation from 12 months before the devaluation to 36 months after
inflation_paths = pd.DataFrame(
    {
        "From November 1967": around(inflation, "1967-11", 12, 36),
        "From September 1992": around(inflation, "1992-09", 12, 36),
    }
)

# the Bank of England's rate on the same trading days
rate_paths = pd.DataFrame(
    {
        "1967": around(policy_rate, "1967-11-17", 60, 320),
        "1992": around(policy_rate, "1992-09-16", 60, 320),
    }
)

# the yearly figures of the two episodes
millennium = economics.get_millennium_of_macroeconomic_data(series=["Unemployment rate", "Import prices"])
millennium.index = millennium.index.astype(str)
unemployment = millennium.loc[["1967", "1992"], "Unemployment rate"]
import_prices_1968 = millennium.loc["1968", "Import prices"] / millennium.loc["1967", "Import prices"] - 1
import_prices_1993 = millennium.loc["1993", "Import prices"] / millennium.loc["1992", "Import prices"] - 1
```
{% endcapture %}
{% include ft-chart.html id="p67-then-now" src="/assets/data/article-charts.json" label="The pound, consumer price inflation and the Bank of England's rate around the devaluations of November 1967 and September 1992" code=code_then_now mcp="What was the daily BIS exchange rate of the United Kingdom and of Germany against the US dollar from 24 June 1992 to 16 December 1993, by how much did the pound change against the D-mark between 16 September 1992 and 24 February 1993, on which days did the central bank policy rate of the United Kingdom change in 1992 and 1993, and what was the change on a year earlier of the OECD monthly consumer price index of the United Kingdom from September 1991 to September 1995?" %}

**Over the following months the pound lost about a sixth against the D-mark, a little more than the cut of 1967, and this time inflation kept falling.**

The Bank of England also did the opposite of what it had done in 1967. Instead of raising its rate to defend the new price, it cut it several times over the following months, and import prices rose less than they had after 1967.

The yearly data points to one difference between the two. In 1967 about one in thirty people in the British workforce was out of work, and in 1992, after a long recession, about one in ten was. In an economy with little spare labour, dearer imports end up in wages and then in all other prices, and the advantage of a lower rate is gone within a few years. In 1992, with so many people out of work, that did not happen. That is my reading of two episodes, and two cases don't prove it. A fixed rate, or peg, that is held with borrowed reserves fails in the same way each time, as [Mexico's peso did in 1994](/articles/tequila-crisis-1994). To follow what a devaluation does afterwards, I would watch the real exchange rate, which shows how much of the cut is left, and the import price index, which moves first. Next to that, I would watch the unemployment rate, as a sign of how easily higher import prices pass into wages.

[^hansard]: [James Callaghan, statement on the exchange rate, House of Commons, 20 November 1967](https://api.parliament.uk/historic-hansard/commons/1967/nov/20/lbexchange-rate){:target="_blank"}
[^bbc]: [BBC On This Day, 19 November 1967: Wilson defends 'pound in your pocket'](http://news.bbc.co.uk/onthisday/hi/dates/stories/november/19/newsid_3208000/3208396.stm){:target="_blank"}
[^bordo]: [Michael Bordo, Ronald MacDonald and Michael Oliver, Sterling in Crisis: 1964-1967, NBER Working Paper 14657, 2009](https://www.nber.org/papers/w14657){:target="_blank"}


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the yearly nominal and real dollar rate, the current account, the trade balance, import and export prices and volumes and unemployment, 1945 to 1993; the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1953 to 1993, and the exchange rate up to December 2025 for the last tab of the first chart; the OECD's monthly consumer price index, 1966 to 1995; yearly inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1951 to 1972; and the World Bank's total reserves, which come from the IMF's International Financial Statistics, 1960 to 1972.

**How the series is built:** the exchange rate is one quote per trading day, published as pounds per dollar to four decimals. The policy rate is Bank Rate on the days the source shows a new rate, so the 8% that was announced on Saturday 18 November 1967 appears on Monday 20 November. The real dollar rate is the Bank of England's own series, the yearly rate adjusted for consumer prices in both countries. Reserves are the end-of-year total including gold, and they include borrowed money.

**What I did to it:** I took the inverse of the BIS series to get dollars per pound, multiplied the pound by the German series and by 1.95583 to get D-marks per pound, rebased the nominal and real rate to 1950 and the trade prices and volumes to 1967, built the two price levels from the yearly inflation rates, calculated monthly inflation as the change of the index on the same month a year earlier and converted the reserves from millions of dollars to dollars. The last tab of the first chart is the average of the daily rate in each month. For the comparison of 1967 and 1992 each line is the pound divided by its quote on the last day at the old rate, 17 November 1967 in dollars and 16 September 1992 in D-marks.

**Limits:** the balance of payments figures are the revised ones, which differ from what ministers saw in 1967. Reserves on one day a year hide what the Bank of England spent and borrowed in between, and say nothing about the pounds that other countries held in London. The real rate compares prices with the United States only. The amounts of the credits, the measures of 18 November and the quotations come from the sources in the notes and are not in the datasets. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Alain Naef, "[The 1967 Devaluation and the Fall of the Gold Pool](https://doi.org/10.1017/9781108878333.011){:target="_blank"}" and "[The Consequences of the Devaluation](https://doi.org/10.1017/9781108878333.012){:target="_blank"}", chapters 10 and 11 of An Exchange Rate History of the United Kingdom, 1945-1992 (Cambridge University Press, 2022, open access), on what the Bank of England did in the currency market before and after. Michael Bordo, Ronald MacDonald and Michael Oliver, "[Sterling in Crisis: 1964-1967](https://www.nber.org/papers/w14657){:target="_blank"}" (NBER Working Paper 14657, 2009), on the four runs on the pound that came before the devaluation and the credits that ended each of them.

{% include ft-charts-script.html %}
