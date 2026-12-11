---
title: "The 1967 Pound Devaluation: From $2.80 to $2.40"
seo_title: "1967 Pound Devaluation: Why Sterling Fell to $2.40"
date: 2028-10-10 15:00:00 +0200
last_modified_at: 2028-10-10
permalink: /articles/pound-devaluation-1967
excerpt: "On 18 November 1967 the British government cut the pound from $2.80 to $2.40, 14.3% less. Prices had risen twice as fast as in the United States since 1950, and the reserves were smaller than the credit needed to defend the rate."
description: "The 1967 pound devaluation from $2.80 to $2.40: why a 14.3% cut followed 17 years of higher inflation, Bank Rate at 8%, and what happened to trade and prices."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For three years a government borrowed and raised interest rates to keep a pound at $2.80. The data shows why the rate could not hold, and what the 'pound in your pocket' bought once it was gone."
key_points:
  - "On 18 November 1967 the pound was cut from $2.80 to $2.40, 14.3% less. The first quote of Monday 20 November was $2.4254, the largest one-day fall of the daily series from 1953 to 1972."
  - "Consumer prices rose 4.0% a year in the United Kingdom from 1951 to 1967 and 2.0% in the United States, so by 1966 the pound was 3.4% dearer after inflation than before the devaluation of 1949."
  - "Import prices rose 11.1% in 1968 and the current account stayed in deficit that year. It reached a surplus of 0.8% of GDP in 1969, and inflation went from 1.9% in November 1967 to 5.9% in December 1968."
cover:
  image: /assets/images/articles/pound-devaluation-1967/cover.jpg
  alt: "Colour photograph of Harold Wilson with a pipe in his mouth, seated on a sofa, listening to Lyndon Johnson, who leans towards him in a dark suit below a gilt picture frame."
  credit: "President Lyndon B. Johnson meets Prime Minister Harold Wilson at the White House, 29 July 1966, photo by Yoichi Okamoto, LBJ Library, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lyndon_B._Johnson_meets_with_Prime_Minister_Harold_Wilson_C2537-5.jpg"
  position: "50% 30%"
  creator: "Yoichi Okamoto"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Saturday 18 November 1967 the British government announced that a pound would buy $2.40 instead of $2.80, 14.3% less. The rate of $2.80 had stood since September 1949, and the government of Harold Wilson had spent the three years since its election in October 1964 borrowing abroad and raising interest rates to keep it.

Why did the rate have to go? Consumer prices had risen 4.0% a year in the United Kingdom from 1951 to 1967 and 2.0% a year in the United States, so at an unchanged exchange rate British goods became dearer abroad every year. A fixed rate holds as long as the central bank can buy every pound that is offered at that price, and the reserves of the United Kingdom were smaller than the $3 billion of credit that came with the devaluation. I follow the episode from 1945 to 1972 with the Bank of England's millennium dataset, the daily exchange rates and policy rates of the Bank for International Settlements, the OECD's monthly consumer prices and the World Bank's reserve data.

## The Pound Lost 14.3% Over a Weekend

Under the Bretton Woods system each currency had a fixed price in dollars, the par value, and its central bank kept the market rate within 1% of it. For the pound that meant between $2.78 and $2.82. Dollars per pound from 1945 to 1976, with the daily rate under the two par values in the second tab and the months around the devaluation in the third:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1976-12-31")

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
```
{% endcapture %}
{% include ft-chart.html id="p67-pound" src="/assets/data/article-charts.json" label="US dollars per pound, yearly from 1945 to 1976, daily from 1953 to 1972 and daily around the devaluation of November 1967" code=code_pound mcp="What was the dollar exchange rate of the pound in the Bank of England's millennium of macroeconomic data in each year from 1945 to 1976, what was the daily BIS exchange rate of the United Kingdom against the US dollar from 1 September 1967 to 29 March 1968 expressed as dollars per pound, and by how much did it change between 17 November and 20 November 1967?" %}

**The last quote at the old rate was $2.7816 on Friday 17 November, and the first at the new one $2.4254 on Monday 20 November, 12.8% lower.** That is the largest one-day fall of the daily series between 1953 and 1972. The next largest is the 2.8% of 23 June 1972, the day the pound was allowed to float. The par value itself went down by 14.3%, a little more than the market rate, because the pound had been trading at the bottom of its old band and opened near the top of the new one.

It was the second cut since the war. In September 1949 the pound had gone from $4.03 to $2.80, which is 30.5%. Then much of the world followed, and this time few did. In the week of the devaluation the Spanish peseta lost 13.9% against the dollar and the Danish krone 6.9%, while the D-mark, the French franc, the guilder, the lira and the Swiss franc all stayed within 0.2% of where they were. On Monday 20 November the Chancellor of the Exchequer, James Callaghan, [told the House of Commons](https://api.parliament.uk/historic-hansard/commons/1967/nov/20/lbexchange-rate){:target="_blank"} that the new rate "gives us a substantial competitive advantage without leading other countries to follow us". The data bears that out for the countries Britain competed with most.

## Prices Had Undone the Devaluation of 1949

A fixed exchange rate says nothing about what happens to prices on either side of it. The real exchange rate does: it is the dollar rate of the pound adjusted for the difference between British and American consumer prices, and it rises when British goods get dearer compared with American ones. The nominal and the real rate with 1950 at 100, and the two price levels in the second tab:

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

**By 1966 the real rate stood at 139.3, above the 134.7 of 1948, so the pound was 3.4% dearer after inflation than before the devaluation of 1949.** The nominal rate had not moved in those sixteen years. All of the rise came from prices: with 1950 at 100, British consumer prices were at 188.2 in 1966 and American prices at 134.9.

That is the decomposition behind the 14.3%. The cut of 1949 had made British goods about a quarter cheaper against American ones, and two percentage points of extra inflation a year had used that up by the middle of the 1960s. The devaluation of 1967 brought the real rate to 118.4 in 1968, 15.0% below 1966. That gave back roughly half of what had been lost since 1950. A caution is due here: the real rate compares consumer prices with one country, and Britain traded more with Europe than with the United States.

## A Deficit of 0.7% of GDP Was Enough

The deficits that brought the rate down were small. The current account, the country's balance with the rest of the world on trade and income, and the trade balance as a share of GDP, with the reserves in the second tab:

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

**The current account deficit of 1967 was 0.7% of GDP, and the largest of the decade, in 1964, was 1.0%.** Over the whole period from 1950 to 1967 the current account was in surplus on average, by 0.4% of GDP. Measured by these numbers alone, nothing in the British accounts looks like a country about to lose its exchange rate.

The second tab shows why it was enough. The reserves were $2.7 billion at the end of 1967, against $3.8 billion at the end of 1960, and part of that was borrowed from other central banks. The pound was also a reserve currency: other countries, most of them in the Commonwealth, kept their own reserves in London, and those balances were several times larger than what the Bank of England held against them. With so little behind the rate, a deficit of a few hundred million pounds or a bad month for trade was a reason to sell. In 1967 the bad months came together. In [his broadcast of 19 November](http://news.bbc.co.uk/onthisday/hi/dates/stories/november/19/newsid_3208000/3208396.stm){:target="_blank"} Wilson named the war in the Middle East in June, the closure of the Suez Canal that followed it and the dock strikes of the autumn, which held up exports. According to the BBC's report of that day the Bank of England had spent £200 million of its reserves on the last Friday alone.

## Bank Rate Went to 8%

Before a government gives up a fixed rate it uses the interest rate, because a higher rate pays people to hold the currency. Bank Rate was the rate at which the Bank of England lent to the London money market. That rate from 1957 to 1972, with 1966 to 1969 in the second tab:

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

**Bank Rate went from 5.5% in May 1967 to 6% on 19 October, 6.5% on 9 November and 8% with the devaluation.** In the daily series, which starts in 1946, the rate had not been above 7% before. It had been raised to 7% four times, in September 1957, July 1961, November 1964 and July 1966, and each of those was a defence of the pound. The chart reads as a record of them: the rate jumps when the currency is sold and comes down in small steps once the selling stops.

The 8% came after the rate had been given up, which looks odd at first. A devaluation only works if the new rate is believed, and the measures that Callaghan announced with it were meant for that: the higher Bank Rate, limits on bank lending and on hire purchase, and £400 million taken off the planned growth of public spending. Next to that came the credit. The government applied to the IMF for a standby of $1.4 billion, and with the facilities of other central banks the total came to about $3 billion, more than the reserves themselves. The rate stayed at 8% until 21 March 1968.

## The Pound in Your Pocket Bought Less

In his broadcast Wilson said that the pound abroad was worth 14% or so less, and added: "It does not mean, of course, that the pound here in Britain, in your pocket or purse or in your bank, has been devalued." Import and export prices in pounds, with trade volumes in the second tab and consumer price inflation in the third:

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

**Import prices rose 11.1% in 1968, and consumer prices were 5.9% higher in December 1968 than a year earlier, against 1.9% in November 1967.** A country that imports much of its food and raw materials cannot devalue abroad only. Callaghan had been plainer in the House of Commons, where he said the country "must expect in the coming months a small but noticeable rise in prices".

The trade figures moved in the order that textbooks call the J-curve. Imports cost more at once, while the volumes take time. So in 1968 exports grew 12.3% in volume and the current account was no better than the year before, a deficit of 0.7% of GDP in both years. The turn came in 1969, with a surplus of 0.8% of GDP, and by 1971 the surplus was 1.6%.

In pounds the current account went from a deficit of £298 million in 1967 to a surplus of £411 million in 1969. Callaghan's aim on 20 November had been an improvement "of at least £500 million a year", and the change over those two years was £709 million.

The gain did not last, and my reading is that prices are the reason again. Inflation was 7.9% in November 1970, three years after the devaluation, and the real rate was back at 135.3 in 1972, close to the 139.3 of 1966. On 23 June 1972 the pound was floated. The data shows that sequence and cannot prove the cause: wages, the budget and world prices all moved in those years as well.

## Then and Now: In 1992 the Pound Fell as Far and Prices Did Not Follow

Twenty-five years later a British government gave up a fixed rate again. On 16 September 1992 the pound left the Exchange Rate Mechanism of the European Monetary System, in which it had a central rate of 2.95 D-marks. The pound around both dates, with consumer price inflation in the second tab and the Bank of England's rate in the third:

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

**A pound cost 2.7781 D-marks on 16 September 1992 and 2.3335 on 24 February 1993, 16.0% less, against the 14.3% of 1967.**

In 1967 the fall happened in one step and stayed: 320 trading days later the pound stood at 86.1% of its old level. In 1992 the market set the new rate, and after the same number of days the pound was at 91.6%.

What came after differs more than the falls do. Consumer price inflation was 3.7% in September 1992, 2.7% a year later and 1.9% two years later, where it had gone from 1.9% to 5.2% and 5.4% after November 1967.

Import prices did rise, by 8.5% in 1993 against 11.1% in 1968. The Bank of England's rate went the other way as well: it was 9.88% on the day the pound left and 5.88% on 26 January 1993, while in 1967 it had been raised to 8%.

The yearly data points to one difference between the two. Unemployment was 3.4% in 1967 and 10.0% in 1992. In an economy with little spare labour, dearer imports end up in wages and then in all other prices, and the advantage of the lower rate is gone within a few years. With a tenth of the workforce out of work that did not happen. That is my reading of the two episodes, and two cases do not prove it. A peg held with borrowed reserves fails in the same way each time, as [Mexico's peso did in 1994](/articles/tequila-crisis-1994). For what a devaluation does afterwards I would therefore watch the real exchange rate next to the nominal one, which shows how much of the cut is left, and the import price index, which moves first. Next to that comes the unemployment rate, as a measure of how easily higher import prices pass into wages.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the yearly nominal and real dollar rate, the current account, the trade balance, import and export prices and volumes and unemployment, 1945 to 1993; the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1953 to 1993; the OECD's monthly consumer price index, 1966 to 1995; yearly inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1951 to 1972; and the World Bank's total reserves, which come from the IMF's International Financial Statistics, 1960 to 1972.

**How the series is built:** the exchange rate is one quote per trading day, published as pounds per dollar to four decimals. The policy rate is Bank Rate on the days the source shows a new rate, so the 8% that was announced on Saturday 18 November 1967 appears on Monday 20 November. The real dollar rate is the Bank of England's own series, the yearly rate adjusted for consumer prices in both countries. Reserves are the end-of-year total including gold, and they include borrowed money.

**What I did to it:** I took the inverse of the BIS series to get dollars per pound, multiplied the pound by the German series and by 1.95583 to get D-marks per pound, rebased the nominal and real rate to 1950 and the trade prices and volumes to 1967, built the two price levels from the yearly inflation rates, calculated monthly inflation as the change of the index on the same month a year earlier and converted the reserves from millions of dollars to dollars. For the comparison of 1967 and 1992 each line is the pound divided by its quote on the last day at the old rate, 17 November 1967 in dollars and 16 September 1992 in D-marks.

**Limits:** the balance of payments figures are the revised ones, which differ from what ministers saw in 1967. Reserves on one day a year hide what the Bank of England spent and borrowed in between, and say nothing about the pounds that other countries held in London. The real rate compares prices with the United States only. The amounts of the credits, the measures of 18 November and the quotations come from the sources linked in the text and are not in the datasets. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Alain Naef, "[The 1967 Devaluation and the Fall of the Gold Pool](https://doi.org/10.1017/9781108878333.011){:target="_blank"}" and "[The Consequences of the Devaluation](https://doi.org/10.1017/9781108878333.012){:target="_blank"}", chapters 10 and 11 of An Exchange Rate History of the United Kingdom, 1945-1992 (Cambridge University Press, 2022, open access), on what the Bank of England did in the currency market before and after. Michael Bordo, Ronald MacDonald and Michael Oliver, "[Sterling in Crisis: 1964-1967](https://www.nber.org/papers/w14657){:target="_blank"}" (NBER Working Paper 14657, 2009), on the four runs on the pound that came before the devaluation and the credits that ended each of them.

{% include ft-charts-script.html %}
