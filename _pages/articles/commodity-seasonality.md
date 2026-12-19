---
title: "Do Commodity Prices Follow the Seasons?"
seo_title: "Commodity Seasonality: Harvest and Heating, Tested Since 1960"
date: 2028-08-10 15:00:00 +0200
last_modified_at: 2028-08-10
permalink: /articles/commodity-seasonality
excerpt: "From 1960 to 2025 US maize, wheat and soybeans were cheapest around their harvest and about 5% to 6% dearer in their peak month. A fund that held corn futures earned little of that, and a natural gas fund lost money over the season that lifted the gas price."
description: "Commodity seasonality tested on World Bank prices from 1960 to 2025: the harvest in maize, wheat and soybeans, winter in natural gas, and why futures did not pay."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Grain is cheap when the harvest comes in and gas is dear when the heating goes on. I checked how large those seasons were in 66 years of commodity prices, and whether anyone who held futures got paid for them."
key_points:
  - "Maize, wheat and soybeans were cheapest around their harvest and about 5% to 6% dearer in their peak month, a season about as large as one ordinary month's price move."
  - "Natural gas in Europe swung by about a third over the year once it traded at a market price, with the low in May and the high in autumn. For oil and gold the months differed by no more than chance."
  - "Futures already price the season in: from 2010 the corn spot price rose about 10% on average from the harvest to the next May and June, a fund holding corn futures 3%."
cover:
  image: /assets/images/articles/commodity-seasonality/cover.jpg
  alt: "Oil painting of a yellow wheat field under a large pale sun, with a single reaper cutting the grain in the middle and blue hills behind."
  credit: "Vincent van Gogh, Wheatfield with a Reaper, 1889, Van Gogh Museum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Vincent_van_Gogh_-_Wheatfield_with_a_reaper_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the average year from 1960 to 2025, a ton of US maize at the Gulf ports cost about 6% more in June than in September, when the new harvest starts to come in. Winter wheat, which is cut in early summer, was cheapest in July and dearest around the turn of the year.

Do commodity prices really follow the seasons, and can anyone earn that? The grains did follow them, by about as much as an ordinary month's price move, and European gas swung by about a third over the year once it traded at a market price. Holding futures did not capture it, because the futures market already priced the season in. For a buyer, a producer or an economist who reads monthly price data, it means taking the season into account without expecting to be paid for it. I use the World Bank's monthly commodity prices from 1960 to 2025.

## Grains Were Cheapest at the Harvest

The idea comes from the economics of storage. Most of a year's grain is harvested in a few weeks and eaten over twelve months, so someone has to store it, and storage costs money: the warehouse, the interest on the money tied up, the insurance. Holbrook Working, an economist at Stanford's Food Research Institute, treated the gap between the price for later and for earlier delivery as a price of storage.[^working] It predicts that prices are lowest when the harvest comes in and rise through the storage season by about what it costs to keep the grain, until the next crop is in sight.

To see a season in prices that also rose with inflation over the decades, I compare each month's price with its trend, the average of the twelve months around it, and average that gap per calendar month. The three US crops followed the harvest calendar:

{% capture code_grains %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Maize", "Wheat US HRW", "Soybeans"])

# each month's log price against its centred 12-month moving average, averaged per calendar month
log_prices = np.log(prices)
trend = log_prices.rolling(12, center=True).mean().rolling(2).mean().shift(-1)
gap = (log_prices - trend).dropna()
seasonal = np.exp(gap.groupby(gap.index.month).mean()) - 1
```
{% endcapture %}
{% include ft-chart.html id="cms-grains" src="/assets/data/article-charts.json" label="Seasonal pattern of US maize, wheat and soybean prices, 1960 to 2025" code=code_grains mcp="Using the World Bank's monthly commodity prices, what were the prices of maize, US hard red winter wheat and soybeans in each month of 2024 and 2025?" %}

**Maize was about 6% dearer in June than in September, and wheat and soybeans showed a gap of about 5% between their dearest and cheapest months.** Maize and soybeans, both harvested in the autumn, bottomed in September and October. Wheat bottomed in July, right after its harvest, and peaked in the winter.

That is not much next to how much these prices move: in a typical month they rose or fell by about 6%. But it came back year after year. Of the 65 harvests from 1960 to 2024, maize cost more in the following May and June than at the harvest in 43, about two in three, and by about 9% on average. Across 66 years and twelve calendar months, a pattern this regular is too large to be chance.

## Winter Gas Got Dearer Once Europe Had a Market Price

Natural gas has a season of its own. Demand peaks in winter, when homes are heated, while gas comes out of the ground at much the same pace all year. The surplus of the summer goes into storage and comes out again from November. Here too the theory predicts a low price in the spring and summer, when the storage is being filled, and a high one in the winter. In Europe the World Bank price changed its meaning in 2015. Until then it was mostly what importers paid under long-term contracts linked to the price of oil, and from April 2015 it is the price on the Dutch TTF hub, where gas trades every day.[^wb] The two kept very different calendars:

{% capture code_gas %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1991-01-01", end_date="2025-12-31")

gas = economics.get_commodity_prices(commodity=["Natural gas Europe", "Natural gas US"])

log_prices = np.log(gas)
trend = log_prices.rolling(12, center=True).mean().rolling(2).mean().shift(-1)
gap = (log_prices - trend).dropna()

# Europe under oil-linked contracts and on the TTF hub, and the US Henry Hub price
contract = gap.loc[:"2015-03", "Natural gas Europe"]
hub = gap.loc["2015-04":, "Natural gas Europe"]
europe_contract = np.exp(contract.groupby(contract.index.month).mean()) - 1
europe_hub = np.exp(hub.groupby(hub.index.month).mean()) - 1
united_states = np.exp(gap["Natural gas US"].groupby(gap.index.month).mean()) - 1
```
{% endcapture %}
{% include ft-chart.html id="cms-gas" src="/assets/data/article-charts.json" label="Seasonal pattern of natural gas prices in Europe and the United States" code=code_gas mcp="Using the World Bank's monthly commodity prices, what were the prices of natural gas in Europe and in the United States in each month of 2024 and 2025?" %}

**On the hub, European gas was about a third dearer in October than in May.** Under the contracts the gap was about 6%, and that could simply be chance: a price tied to oil, with a lag of months, had no reason to follow the weather. The season only showed once the price was set by the gas itself. The energy crisis of 2021 and 2022, when Russia cut its supply and European gas set records, doesn't explain it either: without those two years the gap stays close to a third.

The US price at Henry Hub swung by about 13% from its low in March to its high in December, with winter dearer than spring in 24 of 34 years. Yet gas moved by about 15% in a typical month, so even this season could be chance. Storage, a cold or a warm winter and the shale boom after 2008 moved the price far more than the calendar did.

## Oil and Gold Kept No Calendar

The same theory says where to expect no season: in commodities that are produced and used at an even pace all year, or that are hardly used up at all. Crude oil is pumped every day, gold is mostly stored rather than consumed, and copper goes into building and wiring all year round:

{% capture code_controls %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1964-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil Brent", "Gold", "Copper"])

# each series from the first year its price moved from month to month
starts = {"Crude oil Brent": "1980", "Gold": "1974", "Copper": "1964"}
seasonal = {}
for name, start in starts.items():
    log_price = np.log(prices[name].loc[start:])
    trend = log_price.rolling(12, center=True).mean().rolling(2).mean().shift(-1)
    gap = (log_price - trend).dropna()
    seasonal[name] = np.exp(gap.groupby(gap.index.month).mean()) - 1
```
{% endcapture %}
{% include ft-chart.html id="cms-controls" src="/assets/data/article-charts.json" label="Seasonal pattern of Brent oil, gold and copper prices" code=code_controls mcp="Using the World Bank's monthly commodity prices, what were the prices of Brent crude oil, gold and copper in each month of 2024 and 2025?" %}

**For oil and gold, the gap between the dearest and the cheapest month could simply be chance.** Oil's gap was about 6% and gold's about 3%. Copper showed a rise in the spring, the building season, that was too regular to be chance before the 1990s and faded after them.

Next to that, oil and gold are a check on the method. Had they come out with a season as clear as the grains, my way of measuring it would have found patterns in noise. They didn't, which makes me trust the harvest and the heating season more.

## The Harvest Held Up for Maize, Less for Wheat and Soybeans

A pattern found in one long period can rest on a few decades in it. Futures markets grew, storage got cheaper and South America became a second harvest for soybeans and maize, with its crops coming in during the northern spring. So I split the years in two halves, 1960 to 1992 and 1993 to 2025:

{% capture code_halves %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Maize", "Wheat US HRW", "Soybeans"])

log_prices = np.log(prices)
trend = log_prices.rolling(12, center=True).mean().rolling(2).mean().shift(-1)
gap = (log_prices - trend).dropna()

first = gap.loc["1960":"1992"]
second = gap.loc["1993":"2025"]
seasonal_first = np.exp(first.groupby(first.index.month).mean()) - 1
seasonal_second = np.exp(second.groupby(second.index.month).mean()) - 1
```
{% endcapture %}
{% include ft-chart.html id="cms-halves" src="/assets/data/article-charts.json" label="Seasonal pattern of US grain prices, 1960 to 1992 and 1993 to 2025" code=code_halves mcp="Using the World Bank's monthly commodity prices, what were the prices of maize, US hard red winter wheat and soybeans in each month of 1991 and 1992?" %}

**Maize kept its season in both halves, with a gap of about 6% before 1993 and 7% after.** For wheat and soybeans the gap shrank from about 6% and 7% to about 4%, and in the second half it could be chance. My reading is that a second harvest in the south evens out the year for soybeans, while maize depends mostly on the US crop, but the data can't prove that.

## A Fund Holding Futures Did Not Earn the Season

The trap is to read the seasonal price as a return. A spot price that rises by about 9% from the harvest to the next summer looks like money left on the table. But the futures market knows the calendar too. At harvest a contract for delivery next July already costs more than grain for delivery now, by about the cost of storing it until then, so whoever buys the future pays for the season up front. Fama and French found seasonal swings in that gap between spot and futures prices.[^ff]

Funds that hold futures have only traded for part of the period, from 2007 for natural gas and from 2010 for corn. Over the same seasons, the funds kept little of what the spot price gained:

{% capture code_fund %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2007-01-01", end_date="2025-12-31")

spot = economics.get_commodity_prices(commodity=["Maize", "Natural gas US"])

toolkit = Toolkit(["CORN", "UNG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-04-01", end_date="2025-12-31", benchmark_ticker=None)

funds = toolkit.get_historical_data(period="daily")["Adj Close"]

# monthly averages of the funds, like the World Bank's monthly averages
funds_monthly = funds.groupby(funds.index.asfreq("M")).mean()

# maize: September-October to the next May-June, from the harvest of 2010
maize = {}
for year in range(2010, 2025):
    harvest = [f"{year}-09", f"{year}-10"]
    summer = [f"{year + 1}-05", f"{year + 1}-06"]
    maize[year] = {
        "Spot": spot.loc[summer, "Maize"].mean() / spot.loc[harvest, "Maize"].mean() - 1,
        "Fund": funds_monthly.loc[summer, "CORN"].mean() / funds_monthly.loc[harvest, "CORN"].mean() - 1,
    }

# natural gas: March-April to December-January, from 2008
gas = {}
for year in range(2008, 2025):
    spring = [f"{year}-03", f"{year}-04"]
    winter = [f"{year}-12", f"{year + 1}-01"]
    gas[year] = {
        "Spot": spot.loc[winter, "Natural gas US"].mean() / spot.loc[spring, "Natural gas US"].mean() - 1,
        "Fund": funds_monthly.loc[winter, "UNG"].mean() / funds_monthly.loc[spring, "UNG"].mean() - 1,
    }
```
{% endcapture %}
{% include ft-chart.html id="cms-fund" src="/assets/data/article-charts.json" label="Seasonal price change of maize and natural gas, spot price against a fund holding futures" code=code_fund mcp="What were the daily prices of the Teucrium Corn Fund (CORN) and the United States Natural Gas Fund (UNG) from September 2023 to June 2024?" %}

**From the harvest to the next May and June, the corn spot price rose by about 10% on average from 2010, the corn fund by about 3%.** For gas the gap was larger. From spring to winter the Henry Hub price rose by about 20% on average from 2008, while the gas fund lost about 15%. Every month the fund swapped an expiring contract for a later one that cost more, and that price for later gas is where the season had gone.

Two caveats keep this in proportion. With 15 and 17 years the averages are rough, but the direction is clear: the corn fund trailed the spot price in 13 of its 15 seasons and the gas fund in all 17. And the test covers one season, not the long-run return on commodities: over decades, futures as a whole have earned a premium of their own, which has nothing to do with the calendar. On why holding futures and holding the commodity are two different things, see [the long-run returns of commodities](/articles/commodities-long-term-returns).

## What This Means for Reading Commodity Prices

The textbook view holds on both counts. Commodity prices do follow the seasons where the theory of storage says they should: grains around their harvest, gas around the heating season once it has a market price of its own. Oil and gold, which have no harvest and no winter peak in demand, showed nothing beyond chance, and copper's spring rise faded after the early 1990s. And a pattern that predictable did not hand out a free return: it was priced into the futures, and holding them earned little or none of it.

For a professional, the season matters as a way of reading data rather than as a trade. A fall in the maize price in September or a rise in gas in October is partly the calendar, and taking out the season, as statistics offices do with consumer prices, avoids reading it as news. For a company that buys grain or gas, the season is the price of storage: it can store the grain or gas and earn the season, or buy forward and pay it. The size to keep in mind is the one in the data, a few percent for the grains and a third for European gas, against monthly moves that are often larger.

[^working]: [Working, H. (1949). The Theory of Price of Storage. American Economic Review, 39(6), 1254-1262](https://www.jstor.org/stable/1816601){:target="_blank"}
[^wb]: [World Bank, Commodity Markets: monthly prices (Pink Sheet data), Description of the series](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}
[^ff]: [Fama, E. F., and French, K. R. (1987). Commodity Futures Prices: Some Evidence on Forecast Power, Premiums, and the Theory of Storage. Journal of Business, 60(1), 55-73](https://doi.org/10.1086/296385){:target="_blank"}

### Data and method

**Source.** Monthly commodity prices of the World Bank (the Pink Sheet), January 1960 to December 2025: US maize (no. 2 yellow, Gulf ports), US hard red winter wheat (no. 2, Gulf export price), soybeans, natural gas at Henry Hub and in Europe, Brent crude oil, gold and copper. Daily prices of the Teucrium Corn Fund (CORN, from June 2010) and the United States Natural Gas Fund (UNG, from April 2007) from FinancialModelingPrep. Data to 31 December 2025.

**How the series is built.** Each World Bank price is the average of the month, in US dollars. The European gas price is an average import border price, mostly under oil-linked contracts, until March 2015 (with a spot component from April 2010), and the Dutch TTF hub price from April 2015. The soybean series changed its basis several times, from a Rotterdam price to a US Gulf price in 2025. Henry Hub was a regulated wellhead price that hardly moved within a year until the late 1980s, so the US gas series starts in 1991. Oil starts in 1980, gold in 1974 and copper in 1964, the first years their prices moved from month to month.

**What I did to it.** For each price I took the log, subtracted a centred 12-month moving average (the classical 2x12 ratio-to-moving-average method), averaged the result per calendar month and turned it back into a percentage, so that a trend or inflation doesn't show as a season. The last and first six months of each series have no centred average and drop out. To test whether the calendar months differ by more than chance, I ran an analysis of variance on the monthly log price changes by calendar month. The p-values are in the chart notes (maize below 0.0001, wheat 0.004, soybeans 0.002, Henry Hub 0.09, TTF 0.017, Brent 0.19, gold 0.20). For the funds I averaged the daily adjusted closes per month, so the fund and the World Bank price cover the same days, and compared the September-October average with the next May-June (maize) and the March-April average with the December-January one (gas).

**Limits.** Monthly averages smooth the price within each month, so the season is measured on averages and not on the price on a given day. The spot prices are export or hub prices, not what a farmer or a household paid. The fund test covers 15 and 17 seasons of one fund each, and a fund's return includes its fees and the interest on its cash, besides the futures. With about 13 commodities looked at, one or two could show a season by chance, so I keep to those where storage gives a reason to expect one, or none.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the World Bank prices come from its [commodity prices](/projects/financetoolkit/docs/economics/commodity-prices) in the economics module and the fund prices from its historical data. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Working, H. (1949). [The Theory of Price of Storage](https://www.jstor.org/stable/1816601){:target="_blank"}. American Economic Review.
- Fama, E. F., and French, K. R. (1987). [Commodity Futures Prices: Some Evidence on Forecast Power, Premiums, and the Theory of Storage](https://doi.org/10.1086/296385){:target="_blank"}. Journal of Business.
- Gorton, G., and Rouwenhorst, K. G. (2004). [Facts and Fantasies about Commodity Futures](https://doi.org/10.3386/w10595){:target="_blank"}. NBER Working Paper 10595.

{% include ft-charts-script.html %}
