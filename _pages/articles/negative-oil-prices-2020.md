---
title: "Why Did Oil Go Negative in 2020? A $55.90 Fall in a Day"
date: 2028-04-18 15:00:00 +0200
last_modified_at: 2026-12-10
permalink: /articles/negative-oil-prices-2020
excerpt: "On 20 April 2020 the May contract for WTI crude oil settled at -$37.63 a barrel, $55.90 below the previous close. Brent never closed below $19.33, and WTI averaged $16.50 over the month of April."
description: "Why oil went negative in 2020: the May WTI contract settled at -$37.63 on 20 April, a fall of $55.90 in a day, with storage at Cushing filling up. Brent stayed above $19."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "For one afternoon, sellers of American crude oil paid buyers to take it. The price that went below zero belonged to one contract, one day before it ended, at one town in Oklahoma."
key_points:
  - "The May 2020 contract for WTI crude oil settled at -$37.63 a barrel on 20 April 2020, $55.90 below its close of $18.27 on 17 April, after trading as low as -$40.32."
  - "The negative price was local: Brent's lowest close of 2020 was $19.33, and the gap between the two went from $9.81 to $63.20 and back to $9.32 in two trading days."
  - "It lasted a day in the futures price and far longer for investors: the front-month price ended 2020 down 20.5%, and a fund that holds WTI futures ended it down 67.8%."
cover:
  image: /assets/images/articles/negative-oil-prices-2020/cover.jpg
  alt: "The rust-brown steel wall of a large crude oil storage tank in Cushing, Oklahoma, with a staircase running diagonally up its side to a platform on the roof."
  credit: "Crude oil storage tank at a terminal in Cushing, Oklahoma, April 2010, roy.luck, CC BY 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Enbridge_tank_farm,_Cushing_OK.jpg"
  position: "50% 40%"
  creator: "roy.luck"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 20 April 2020 the May futures contract for West Texas Intermediate (WTI) crude oil settled at -$37.63 a barrel on the New York Mercantile Exchange. On the trading day before it had closed at $18.27, so the price fell $55.90 in one day and ended at a level where the seller pays the buyer.

Why did oil go negative in 2020? The contract stopped trading the next day, and whoever held it at that point had to take delivery of the barrels in Cushing, Oklahoma, where most of the tanks were full or already rented out. Holders who had nowhere to put the oil paid to get rid of the contract. This matters outside the oil market as well, because a futures price is the price of a good at one place on one date, and it can come loose from the price everywhere else when that place runs out of room. I follow the episode with the daily prices of the nearest WTI and Brent contracts in 2020, the World Bank's monthly oil prices from 2010 to 2024 and the daily closes of a fund that holds WTI futures.

## The May Contract Fell $55.90 in One Day

The fall of 20 April came at the end of a slide that had lasted more than three months. The contract nearest to delivery closed at $63.27 on 6 January 2020, its highest close of the year, and at $46.75 on 2 March. On 9 March, the Monday after [the talks between OPEC and Russia on oil output had failed](/articles/oil-price-crash-2014), it lost $10.15 in a day, which was 24.6%. The daily close and the lowest trade of each day from March to May:

{% capture code_daily %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CLUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-08-23", end_date="2020-12-31", benchmark_ticker=None)

history = toolkit.get_historical_data()

close = history["Close"].astype(float)
low = history["Low"].astype(float)
close.index = close.index.astype(str)
low.index = low.index.astype(str)

# the data repeats the opening price as the close of 20 April 2020: use the settlement price
close.loc["2020-04-20"] = -37.63

# the fall of 20 April, and the lowest close before 2020
fall = close.loc["2020-04-20"] - close.loc["2020-04-17"]
lowest_before = close.loc[:"2019-12-31"].agg(["min", "idxmin"])

close = close.loc["2020-03-02":"2020-05-29"]
low = low.loc["2020-03-02":"2020-05-29"]
```
{% endcapture %}
{% include ft-chart.html id="nop-daily" src="/assets/data/article-charts.json" label="Daily close and low of the front-month WTI crude oil futures contract, March to May 2020" code=code_daily mcp="What were the daily open, high, low and close of WTI crude oil futures (CLUSD) from 15 April 2020 to 24 April 2020, and on which days did the low of the day fall below zero?" %}

**From $18.27 on Friday 17 April to -$37.63 on Monday 20 April the contract fell $55.90, and at its lowest trade of the day it stood at -$40.32.**

According to the US Energy Information Administration it was [the first negative price since the contract started trading in 1983](https://www.eia.gov/todayinenergy/detail.php?id=43495){:target="_blank"}. The Friday close was already unusual. In the daily data, which starts in August 2000, the lowest close before 2020 was $17.45, on 15 November 2001.

The negative price lasted into a second day and then it was over. On 21 April, its last trading day, the May contract traded as low as -$16.74 and closed at $10.01. From 22 April the nearest contract was the one for June, which closed at $13.78 that day, and on 22 June the price was back above $40.

For anyone who measures risk the day has a second lesson, next to its size. A percentage change stops meaning anything once a price passes zero, and a model that assumes a price can only fall towards zero, as the standard option formula does, gives no answer for a day like this one, which is why I give the fall in dollars.

## Three Benchmarks Lost More Than 60% in Three Months

The contract fell this far because oil was piling up everywhere. Lockdowns took the cars off the roads and the planes out of the air within weeks, and the International Energy Agency estimated on 15 April that [demand in April was 29 million barrels a day lower than a year earlier](https://www.iea.org/reports/oil-market-report-april-2020){:target="_blank"}. The monthly averages of the three main benchmarks show how wide the fall was:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2020-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil WTI", "Crude oil Brent", "Crude oil Dubai"], rounding=2)
prices.index = prices.index.astype(str)
prices = prices.loc["2019-01":"2020-12"]

# the fall from the average of January 2020 to that of April 2020
fall_to_april = prices.loc["2020-04"] / prices.loc["2020-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nop-monthly" src="/assets/data/article-charts.json" label="Monthly average price of Brent, Dubai and WTI crude oil, January 2019 to December 2020" code=code_monthly mcp="What were the World Bank's monthly average prices of WTI, Brent and Dubai crude oil in US dollars from January 2020 to June 2020, and by how much did each fall between January and April 2020?" %}

**Between January and April 2020 the monthly average of Brent fell 63.4%, that of Dubai 63.5% and that of WTI 71.3%, to $16.50 a barrel.** So the glut was a worldwide one, and American oil came off slightly worse than the rest.

The producers did respond. OPEC and its partners agreed on 12 April to cut output by 9.7 million barrels a day, but the cut only took effect on 1 May, ten days after the May contract had stopped trading.

Until then the oil that nobody burned had to be stored. In the week to 17 April American refineries processed 12.8 million barrels a day, which the Energy Information Administration put at 24% less than a year earlier. The tanks at Cushing held 60 million barrels that week, against a working capacity of 76 million. That doesn't sound full, but the agency noted that part of the empty space had already been leased or promised to others. A trader without a storage contract couldn't count on it.

The April average of $16.50 also shows how little a monthly figure keeps of the negative day. It is one day of about 21 in the month, and the average gives no hint of a price below zero.

## Brent Never Closed Below $19.33

If the whole world had too much oil, why did only the American price go below zero? The two contracts end in different ways. A holder of the WTI contract at expiry [must take delivery of the oil in Cushing](https://www.eia.gov/todayinenergy/detail.php?id=43495){:target="_blank"}, an inland town where oil arrives and leaves by pipeline. Brent is North Sea oil that is loaded onto ships, and a cargo at sea can sail to any port with a free tank. Both nearest contracts over the first half of 2020, with the difference between them in the second tab:

{% capture code_brent %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CLUSD", "BZUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-31", end_date="2020-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# the data repeats the opening price as the WTI close of 20 April 2020: use the settlement price
close.loc["2020-04-20", "CLUSD"] = -37.63

close = close.dropna().loc["2020-01-02":"2020-06-30"]

# WTI minus Brent, in dollars per barrel
gap = close["CLUSD"] - close["BZUSD"]

lowest_brent = close["BZUSD"].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="nop-brent" src="/assets/data/article-charts.json" label="Daily close of the front-month WTI and Brent crude oil futures contracts, January to June 2020" code=code_brent mcp="What were the daily closes of Brent crude oil futures (BZUSD) and WTI crude oil futures (CLUSD) from 13 April 2020 to 30 April 2020, and what was the lowest daily close of Brent in 2020?" %}

**The lowest close of Brent in 2020 was $19.33, on 21 April, and on the day WTI settled at -$37.63 Brent closed at $25.57.** Brent fell that month as well, but it stayed a long way from zero.

The gap between the two shows how local the event was. In January and February WTI had traded $5.37 below Brent on average. The gap was $9.81 on 17 April, $63.20 on 20 April and $9.32 a day later. Refiners use the two grades for much the same purpose, so a difference of $63 between them says something about the contract and little about the oil.

Only about 1% of futures end in a physical delivery, by the Energy Information Administration's estimate, and most holders are investors and traders who sell before the last day. On 20 April those holders had to sell, and the natural buyers were the firms with a tank at Cushing, who could name their price. The Commodity Futures Trading Commission, which [studied the trading of that day](https://www.cftc.gov/PressRoom/PressReleases/8315-20){:target="_blank"}, found that the open interest in the May contract, the number of positions that had not been closed, was much higher than usual. That the sellers were forced is my reading of these facts. The prices show where the dislocation was, and they can't show who sold.

## The Fund Lost 67.8%, the Front Contract 20.5%

The negative price was gone within two days, and for investors the damage lasted much longer. Most of them do not hold oil. They hold futures, often through a fund, and a futures position has to be sold before it ends and replaced with a later contract. The price series of the nearest contract ignores that step. The series and the United States Oil Fund, an exchange-traded fund that holds WTI futures, both with the end of 2019 at 100:

{% capture code_fund %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CLUSD", "USO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-31", end_date="2020-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# the data repeats the opening price as the WTI close of 20 April 2020: use the settlement price
close.loc["2020-04-20", "CLUSD"] = -37.63

close = close.dropna().loc["2019-12-31":"2020-12-31"]

# as an index with 31 December 2019 at 100
indexed = close / close.loc["2019-12-31"] * 100

# the change over 2020, and from the fund's lowest close to the end of the year
change_2020 = close.loc["2020-12-31"] / close.loc["2019-12-31"] - 1
from_low = close.loc["2020-12-31"] / close.loc["2020-04-28"] - 1

# the day the nearest contract changed from May to June
roll_day = close.loc["2020-04-22"] / close.loc["2020-04-21"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nop-fund" src="/assets/data/article-charts.json" label="The front-month WTI futures price and the United States Oil Fund in 2020, end of 2019 = 100" code=code_fund mcp="By how much did WTI crude oil futures (CLUSD) and the United States Oil Fund (USO) change between their closes of 31 December 2019 and 31 December 2020, and between 28 April 2020 and 31 December 2020?" %}

**Over 2020 the price of the nearest contract fell 20.5%, to $48.52 from $61.06, and the fund fell 67.8%.**

At the end of March the two were level, both about 67% below the end of 2019. The gap opened in April and never closed. From the fund's lowest close on 28 April to the end of the year, the nearest contract went up almost four times and the fund gained 93.7%.

The change of contract on 22 April shows how that happens. The series goes from the May contract at $10.01 to the June contract at $13.78, a step up of 37.7%, and the fund fell 10.7% that day. A market in which the later contract costs more than the nearest one is in contango, and the contango was steep that month because storing oil until June was worth a lot. An investor who moves from the cheap contract to the dear one buys fewer barrels with the same money, and gets none of the rise that the chained series shows.

What I would keep from the episode is this split. The return on a futures position is the change in the price plus what the move from one contract to the next costs or earns. In 2020 the second part was the larger one. I can't split the fund's shortfall exactly, because the fund could also choose which contracts it held and the prices don't show those choices.

## Then and Now: In 2011 the Same Hub Cost WTI $25.30 a Barrel

Cushing had set American oil apart from the rest of the world before, in an episode that took years. The difference between the monthly averages of WTI and Brent from 2010 to 2024:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2024-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil WTI", "Crude oil Brent"], rounding=2)
prices.index = prices.index.astype(str)

# WTI minus Brent, in dollars per barrel
gap = prices["Crude oil WTI"] - prices["Crude oil Brent"]

# the widest month, and the averages of 2010, of 2011 to 2013 and of 2021 to 2024
widest = gap.agg(["min", "idxmin"])
averages = {period: gap.loc[start:end].mean() for period, (start, end) in {
    "2010": ("2010-01", "2010-12"), "2011 to 2013": ("2011-01", "2013-12"), "2021 to 2024": ("2021-01", "2024-12")}.items()}

# months between February 2011 and January 2014 with WTI more than $10 below Brent
months = (gap.loc["2011-02":"2014-01"] < -10).sum()
```
{% endcapture %}
{% include ft-chart.html id="nop-then-now" src="/assets/data/article-charts.json" label="Difference between the monthly average prices of WTI and Brent crude oil, 2010 to 2024" code=code_then_now mcp="What were the World Bank's monthly average prices of WTI and Brent crude oil from January 2010 to December 2024, and in which month was WTI furthest below Brent?" %}

**In September 2011 WTI averaged $25.30 a barrel less than Brent, after a year, 2010, in which the two had been $0.20 apart on average.**

Over 2011 to 2013 the gap averaged $14.90, and in 29 of the 36 months from February 2011 to January 2014 it was wider than $10. Production in the middle of the continent had grown faster than the pipelines that could carry the oil on to the coast, and the Energy Information Administration put the diverging prices of those years down to [such bottlenecks](https://www.eia.gov/todayinenergy/detail.php?id=6790){:target="_blank"}.

Both episodes come from the same constraint, oil that can reach one inland hub more easily than it can leave. In 2011 the oil did find its way out, at a cost, and the market paid for it with a discount that lasted three years. In 2020 there was no way out before the contract ended, and the whole adjustment landed on one settlement price. After that the gap was small again. From 2021 to 2024 it averaged $4.40, and its widest month was July 2022, at $9.00.

For a price that is tied to one delivery point, I would watch three things in the days before a contract ends: the stocks at that point against its working capacity, the gap to a benchmark that isn't tied to it, and the difference between the nearest contract and the next. Monthly data won't do for this. In April 2020, the month of a $63 gap, the monthly average gap was $6.80. And two episodes at one hub are no proof of a rule. They show what a full delivery point can do, and they can't say when it will happen again.

### Data and method

**Source:** the daily open, high, low and close of the nearest NYMEX contract for WTI crude oil and the nearest ICE contract for Brent, and the daily closes of the United States Oil Fund on NYSE Arca, all via FinancialModelingPrep. The WTI prices run from 23 August 2000 to 31 December 2020, and I use the Brent prices and the fund for 2020. The World Bank's "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (The Pink Sheet), monthly averages from January 2010 to December 2024.

**How the series is built:** a front-month series chains the contracts nearest to delivery, so it changes contract around each expiry: the May 2020 contract until 21 April 2020 and the June contract from 22 April. The World Bank's prices are monthly averages of spot prices in US dollars per barrel, published with one decimal.

**What I did to it:** for 20 April 2020 the daily data gives the opening price of $17.73 as the close, and I replaced that one value with the settlement price of -$37.63 from the report of the Commodity Futures Trading Commission. Nothing else was changed. The gap is WTI minus Brent in dollars per barrel. The comparison with the fund sets both closes at 100 on 31 December 2019, and the fund's closes are adjusted for share splits. All prices are in dollars of the day, not adjusted for inflation.

**Limits:** the WTI and Brent contracts don't expire on the same day, so the daily gap around an expiry compares contracts for different delivery months. Closing prices leave out most of what happened within 20 April. The data has no prices for the single contract months, so the cost of moving from one contract to the next is shown through the fund and not measured directly. The stocks at Cushing, the fall in demand and the findings on who traded come from the sources named in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Adrian Fernandez-Perez, Ana-Maria Fuertes and Joëlle Miffre, "[The Negative Pricing of the May 2020 WTI Contract](https://doi.org/10.5547/01956574.44.1.afer){:target="_blank"}" (The Energy Journal, 2023), which tests the explanations for the settlement price of 20 April against each other. Commodity Futures Trading Commission, "[CFTC Staff Publishes Interim Report on NYMEX WTI Crude Contract Trading on and around April 20, 2020](https://www.cftc.gov/PressRoom/PressReleases/8315-20){:target="_blank"}" (23 November 2020), with the regulator's report on the trading day. US Energy Information Administration, "[Low liquidity and limited available storage pushed WTI crude oil futures prices below zero](https://www.eia.gov/todayinenergy/detail.php?id=43495){:target="_blank"}" (27 April 2020), with the storage figures for Cushing.

{% include ft-charts-script.html %}
