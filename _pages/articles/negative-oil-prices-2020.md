---
title: "Why Did Oil Go Negative in 2020? A $55.90 Fall in a Day"
date: 2031-05-06 15:00:00 +0200
last_modified_at: 2029-08-14
permalink: /articles/negative-oil-prices-2020
excerpt: "In April 2020 the world had so much oil that, for one day, sellers of American crude paid buyers to take it away."
description: "Why oil went negative in 2020: the May WTI contract settled at -$37.63 on 20 April, a fall of $55.90 in a day, with storage at Cushing filling up. Brent stayed above $19."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the spring of 2020 the world stopped driving and flying, while the oil kept coming out of the ground. In one town in Oklahoma, the place where American oil changes hands, there was soon hardly any room left to put it."
cover:
  image: /assets/images/articles/negative-oil-prices-2020/cover.jpg
  alt: "The rust-brown steel wall of a large crude oil storage tank in Cushing, Oklahoma, with a staircase running diagonally up its side to a platform on the roof."
  credit: "Crude oil storage tank at a terminal in Cushing, Oklahoma, April 2010, roy.luck, CC BY 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Enbridge_tank_farm,_Cushing_OK.jpg"
  position: "50% 40%"
  creator: "roy.luck"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In March 2020 much of the world went into lockdown to slow the spread of Covid-19. Offices and schools closed, cars stayed in the driveway and many planes stayed on the ground. Oil, however, kept coming out of the ground, and in April the price of American crude oil did something nobody in the market had seen before. This is the story of that month, and of what it says about the prices that investors and risk managers look at.

## One Afternoon, Oil Was Worth Less Than Nothing

The oil price in the news is usually the price of a futures contract: a promise to buy or sell a number of barrels at a set place on a set date. For West Texas Intermediate (WTI), the American benchmark, that place is Cushing, a small town in Oklahoma where pipelines and storage tanks meet. The contract nearest to delivery over the spring of 2020:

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

**On Monday 20 April the May contract settled at minus $37.63 a barrel, so sellers paid buyers to take their oil.**

The contract stopped trading the next day, and anyone still holding it at that point had to collect real barrels in Cushing. On the Friday before, it had closed at about $18, already its lowest close in about eighteen years. According to the US Energy Information Administration it was the first negative price since the contract started trading in 1983.[^eia]

The day after, the price was back above zero, and once the June contract took over as the nearest one the market slowly recovered over the following two months. For anyone who measures risk the day has a lesson of its own. A percentage change stops meaning anything once a price goes below zero, and a model that assumes a price can only fall towards zero, as the standard formula for pricing options does, has no answer for it. That is why I give the fall in dollars.

## Lockdowns Left the World With Too Much Oil

The slide had started long before that Monday. In early March the talks between OPEC and Russia on oil output failed, and [a price war followed](/articles/oil-price-crash-2014) in the same weeks that the virus reached Europe and America. Then demand collapsed. The International Energy Agency estimated in the middle of April that the world would use more than a quarter less oil that month than a year earlier.[^iea] The monthly average prices of the three main benchmarks, WTI, Brent from the North Sea and Dubai from the Middle East:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil WTI", "Crude oil Brent", "Crude oil Dubai"], rounding=2)
prices.index = prices.index.astype(str)

# the first tab: 2019 and 2020
episode = prices.loc["2019-01":"2020-12"]

# the fall from the average of January 2020 to that of April 2020
fall_to_april = episode.loc["2020-04"] / episode.loc["2020-01"] - 1

# the second tab: up to December 2025
to_2025 = prices.loc["2019-01":"2025-12"]
december_2025 = to_2025.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="nop-monthly" src="/assets/data/article-charts.json" label="Monthly average price of Brent, Dubai and WTI crude oil, January 2019 to December 2020 and January 2019 to December 2025" code=code_monthly mcp="What were the World Bank's monthly average prices of WTI, Brent and Dubai crude oil in US dollars from January 2020 to June 2020, by how much did each fall between January and April 2020, and what were they from January 2019 to December 2025?" %}

**Between January and April all three lost about two thirds of their price, and WTI a little more than the others.**

The glut was a worldwide one. OPEC, Russia and their partners agreed in April to cut their output, but the cut only took effect in May, after the May contract had already stopped trading. Until then the oil that nobody burned had to be stored somewhere, and refineries, which turn crude oil into petrol and jet fuel, were running far below their usual pace because there were so few customers for what they made.

Prices did come back, and after Russia invaded Ukraine in 2022 they rose well above where they had been before the pandemic. In December 2025 WTI averaged about $58 a barrel, a level at which nobody had to worry about where to store one.

## The Tanks in Cushing Were Filling Up

If the whole world had too much oil, why did only the American price go below zero? The two main contracts end in different ways. Whoever holds the WTI contract at the end must take the oil in Cushing, an inland town where it arrives and leaves by pipeline. Brent is North Sea oil that is loaded onto ships, and a cargo at sea can sail to any port with a free tank. The price of both over the first half of 2020:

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

**Brent fell as well that month, but it never came close to zero.**

The Energy Information Administration reported that the tanks at Cushing were not completely full that week, but that much of the empty space had already been leased or promised to others.[^eia] A trader without a storage contract could not count on finding room. On the day of the negative price, WTI was about $63 a barrel cheaper than Brent, and a day later the gap was back to where it had been. Refiners use the two kinds of oil for much the same purpose, so a gap that size said something about the contract and very little about the oil itself.

Most people who hold oil futures never plan to take any oil. They are investors and traders who sell before the last day, and only a very small share of contracts ends in a physical delivery. On 20 April the remaining holders had to sell, and the natural buyers were the firms with a tank at Cushing, who could name their price. The Commodity Futures Trading Commission, the American regulator of these markets, studied the trading of that day and found that far more positions in the May contract were still open than usual.[^cftc] That the sellers were forced is my reading of these facts. The prices show where things went wrong, and they can't show who sold.

## Investors Paid for It Long After

The negative price was gone within two days, but for many investors the damage lasted much longer. Most of them don't hold oil, and they don't hold one contract either. They hold futures through a fund, which has to sell each contract before it ends and buy a later one. A price chart of the nearest contract skips that step. The nearest WTI contract and the United States Oil Fund, an exchange-traded fund that holds WTI futures, with both at 100 at the end of 2019:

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

**Over 2020 the price of the nearest contract lost about a fifth, and the fund about two thirds.**

At the end of March the two were level, and the gap opened in April and never closed. That month the later contracts cost far more than the nearest one, because storing oil until June was worth a lot. A market like that is said to be in contango. A fund that moves from the cheap contract to the expensive one can buy fewer barrels with the same money. So when the price recovered later in the year, the fund owned less oil to benefit from the rise.

What I would keep from the episode is this split. The return on a futures position is the change in the price plus what the move from one contract to the next costs or earns, and in 2020 that second part was the larger one. I can't split the fund's shortfall exactly, because the fund could also choose which contracts it held and the prices don't show those choices.

## Then and Now: Cushing Had Set American Oil Apart Before

This was not the first time one Oklahoma town decided the American oil price. Ten years earlier the same hub held WTI below the world price for years. The difference between the monthly average prices of WTI and Brent from 2010 to 2024:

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

**From 2011 to early 2014 WTI was much cheaper than Brent, in the worst month by about $25 a barrel.**

Oil production in the middle of the United States had grown faster than the pipelines that could carry it on to the coast, and the Energy Information Administration put the diverging prices of those years down to such bottlenecks.[^bottleneck] After that the gap closed again.

Both episodes come from the same constraint, oil that can reach one inland hub more easily than it can leave. In 2011 the oil did find its way out, at a cost, and the market paid for it with a discount that lasted about three years. In 2020 there was no way out before the contract ended, and the whole adjustment landed on one settlement price.

For a price that is tied to one delivery point, I would watch the stocks at that point against the room in its tanks, the gap to a benchmark that isn't tied to it, and the difference between the nearest contract and the next one in the days before a contract ends. Monthly averages won't show it, since a month with one negative day still averages well above zero. And two episodes at one hub are no proof of a rule. They show what a full delivery point can do, and they can't say when it will happen again.

[^eia]: [US Energy Information Administration, "Low liquidity and limited available storage pushed WTI crude oil futures prices below zero", 27 April 2020](https://www.eia.gov/todayinenergy/detail.php?id=43495){:target="_blank"}
[^iea]: [International Energy Agency, Oil Market Report, April 2020](https://www.iea.org/reports/oil-market-report-april-2020){:target="_blank"}
[^cftc]: [Commodity Futures Trading Commission, interim staff report on WTI trading around 20 April 2020](https://www.cftc.gov/PressRoom/PressReleases/8315-20){:target="_blank"}
[^bottleneck]: [US Energy Information Administration, on the gap between WTI and Brent in 2011](https://www.eia.gov/todayinenergy/detail.php?id=6790){:target="_blank"}

### Data and method

**Source:** the daily open, high, low and close of the nearest NYMEX contract for WTI crude oil and the nearest ICE contract for Brent, and the daily closes of the United States Oil Fund on NYSE Arca, all via FinancialModelingPrep. The WTI prices run from 23 August 2000 to 31 December 2020, and I use the Brent prices and the fund for 2020. The World Bank's "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (The Pink Sheet), monthly averages from January 2010 to December 2025.

**How the series is built:** a front-month series chains the contracts nearest to delivery, so it changes contract around each expiry: the May 2020 contract until 21 April 2020 and the June contract from 22 April. The World Bank's prices are monthly averages of spot prices in US dollars per barrel, published with one decimal.

**What I did to it:** for 20 April 2020 the daily data gives the opening price of $17.73 as the close, and I replaced that one value with the settlement price of -$37.63 from the report of the Commodity Futures Trading Commission. Nothing else was changed. The gap is WTI minus Brent in dollars per barrel. The comparison with the fund sets both closes at 100 on 31 December 2019, and the fund's closes are adjusted for share splits. All prices are in dollars of the day, not adjusted for inflation.

**Limits:** the WTI and Brent contracts don't expire on the same day, so the daily gap around an expiry compares contracts for different delivery months. Closing prices leave out most of what happened within 20 April. The data has no prices for the single contract months, so the cost of moving from one contract to the next is shown through the fund and not measured directly. The stocks at Cushing, the fall in demand and the findings on who traded come from the sources named in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Adrian Fernandez-Perez, Ana-Maria Fuertes and Joëlle Miffre, "[The Negative Pricing of the May 2020 WTI Contract](https://doi.org/10.5547/01956574.44.1.afer){:target="_blank"}" (The Energy Journal, 2023), which tests the explanations for the settlement price of 20 April against each other. Commodity Futures Trading Commission, "[CFTC Staff Publishes Interim Report on NYMEX WTI Crude Contract Trading on and around April 20, 2020](https://www.cftc.gov/PressRoom/PressReleases/8315-20){:target="_blank"}" (23 November 2020), with the regulator's report on the trading day. US Energy Information Administration, "[Low liquidity and limited available storage pushed WTI crude oil futures prices below zero](https://www.eia.gov/todayinenergy/detail.php?id=43495){:target="_blank"}" (27 April 2020), with the storage figures for Cushing.

{% include ft-charts-script.html %}
