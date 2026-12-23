---
title: "Do Commodity Prices Follow the Seasons?"
seo_title: "Commodity Seasonality: Harvest and Heating, Tested Since 1960"
date: 2032-04-13 15:00:00 +0200
last_modified_at: 2028-08-10
permalink: /articles/commodity-seasonality
excerpt: "From 1960 to 2025 US grain was cheapest at the harvest and about 5% to 6% dearer in its peak month, and European gas was dearest in the autumn. Funds that held futures earned little of that season, because the futures price already included it."
description: "Commodity seasonality tested on World Bank prices from 1960 to 2025: the harvest in maize, wheat and soybeans, winter in natural gas, and why futures did not pay."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Grain is cheap when the harvest comes in and gas is dear when the heating goes on. I checked how large those seasons were in commodity prices since 1960, and whether anyone who held futures got paid for them."
key_points:
  - "Maize, wheat and soybeans were cheapest at their harvest and about 5% to 6% dearer in their peak month. That is small, but it came back year after year."
  - "European gas was about a third dearer in the autumn than in the spring once it traded at a market price. Oil and gold, which have no harvest or heating season, showed no season beyond chance."
  - "Holding futures did not earn the season: the futures price already included it. From 2010 the corn price rose about 10% from the harvest to the next summer, a fund holding corn futures about 3%."
cover:
  image: /assets/images/articles/commodity-seasonality/cover.jpg
  alt: "Oil painting of a yellow wheat field under a large pale sun, with a single reaper cutting the grain in the middle and blue hills behind."
  credit: "Vincent van Gogh, Wheatfield with a Reaper, 1889, Van Gogh Museum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Vincent_van_Gogh_-_Wheatfield_with_a_reaper_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the average year from 1960 to 2025, a ton of US maize (corn) cost about 6% more in June than in September, when the new harvest starts to come in.

Do commodity prices really follow the seasons, and can anyone make money from it? They do follow them where you would expect it: grain was cheapest at the harvest and European gas dearest in the autumn. Holding futures, contracts to buy at a later date for a price agreed today, did not earn it, however: the futures market knew the calendar too, so a fund holding futures kept little of the seasonal rise. For anyone who reads monthly commodity prices, the season is mostly something to take out of the data before reading it as news. I use the World Bank's monthly commodity prices from 1960 to 2025.

## Grains Were Cheapest at the Harvest

The idea comes from the economics of storage. Most of a year's grain is harvested in a few weeks and eaten over twelve months, so someone has to store it, and storage costs money. Holbrook Working, an economist at Stanford's Food Research Institute, treated the gap between the price for later and for earlier delivery as a price of storage.[^working] It follows that grain is cheapest when the harvest comes in and gets dearer until the next crop is in sight.

Prices also rose with inflation over the decades, so I compare each month's price with the average of the twelve months around it. The three US crops followed the harvest calendar:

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
{% include ft-chart.html id="cms-grains" src="/assets/data/article-charts.json" label="Average price of US maize, wheat and soybeans in each calendar month, 1960 to 2025" code=code_grains mcp="Using the World Bank's monthly commodity prices, what were the prices of maize, US hard red winter wheat and soybeans in each month of 2024 and 2025?" %}

**Each crop was cheapest at its harvest and about 5% to 6% dearer in its peak month.** Maize and soybeans, harvested in the autumn, were cheapest in September and October. Wheat, cut in early summer, was cheapest in July.

That is not much: in a typical month these prices rose or fell by about as much. But the pattern came back year after year, so regularly that chance is not a likely explanation.

## Winter Gas Got Dearer Once Europe Had a Market Price

Natural gas has a season of its own. Demand peaks in winter, when homes are heated, while gas comes out of the ground at much the same pace all year, so the summer surplus goes into storage. Here the theory predicts a low price in spring and summer and a high one in winter. In Europe the World Bank price changed in 2015: until then it was mostly what importers paid under long-term contracts tied to the price of oil, and since then it is the price on the Dutch TTF hub, where gas trades every day.[^wb] The two kept very different calendars:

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
{% include ft-chart.html id="cms-gas" src="/assets/data/article-charts.json" label="Average natural gas price in each calendar month, in Europe and the United States" code=code_gas mcp="Using the World Bank's monthly commodity prices, what were the prices of natural gas in Europe and in the United States in each month of 2024 and 2025?" %}

**Once it traded on the hub, European gas was about a third dearer in the autumn than in the spring.** Under the oil-linked contracts there was hardly a season, which makes sense: a price tied to oil had no reason to follow the weather. Nor is the hub season only the work of the energy crisis of 2021 and 2022, when Russia cut its supply: without those two years it stays close to a third.

The US price at Henry Hub was also dearer in winter, by about 13%, but it often moved that much in a single month, so this season could simply be chance. A cold or warm winter and the shale boom after 2008 moved the price far more than the calendar did.

## Oil and Gold Kept No Calendar

The same theory says where to expect no season: in commodities that are produced and used at an even pace all year, or hardly used up at all. Crude oil is pumped every day, gold is mostly kept rather than consumed, and copper goes into building and wiring all year round:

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
{% include ft-chart.html id="cms-controls" src="/assets/data/article-charts.json" label="Average oil, gold and copper prices in each calendar month" code=code_controls mcp="Using the World Bank's monthly commodity prices, what were the prices of Brent crude oil, gold and copper in each month of 2024 and 2025?" %}

**For oil and gold, the differences between the months could simply be chance.** Copper had a spring rise, in the building season, but it faded after the early 1990s.

Next to that, oil and gold are a check on the method. Had they shown a season as clear as the grains, my way of measuring would have been finding patterns in noise. They didn't, which makes me trust the harvest and heating seasons more.

## The Harvest Held Up for Maize, Less for Wheat and Soybeans

A pattern found over 66 years can come from just a few of those decades. Futures markets grew, storage got cheaper and South America added a second harvest of soybeans and maize, which comes in during the northern spring. So I split the years in two halves, before and after 1993:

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

# dearest month against cheapest month in each period
swing_first = (1 + seasonal_first).max() / (1 + seasonal_first).min() - 1
swing_second = (1 + seasonal_second).max() / (1 + seasonal_second).min() - 1
```
{% endcapture %}
{% include ft-chart.html id="cms-halves" src="/assets/data/article-charts.json" label="Gap between the dearest and cheapest calendar month of US grain prices, 1960 to 1992 and 1993 to 2025" code=code_halves mcp="Using the World Bank's monthly commodity prices, what were the prices of maize, US hard red winter wheat and soybeans in each month of 1991 and 1992?" %}

**Maize's gap between its dearest and cheapest month was about 6% in the earlier period and 8% in the later one.** For wheat and soybeans the gap fell from about 6% and 7% to about 4%, and in the later period it could be chance. My reading is that the second harvest in the south evens out the year for soybeans, while maize still depends mostly on the US crop, but the data can't prove that.

## A Fund Holding Futures Did Not Earn the Season

The trap is to read the season as a return. A price that rises every year from the harvest to the next summer looks like money left on the table. But the futures market knows the calendar too. At harvest a contract for delivery next July already costs more than grain delivered now, by about the cost of storing it, so whoever buys the futures contract pays for the season up front. Fama and French found these seasonal swings in the gap between the spot price, for delivery now, and futures prices.[^ff]

Funds that hold futures have only traded since 2007 for gas and 2010 for corn, and over the same seasons they kept little of what the spot price gained:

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

# averages over the years, for the Average tab
average = {
    "Maize": {key: sum(year[key] for year in maize.values()) / len(maize) for key in ("Spot", "Fund")},
    "Natural gas": {key: sum(year[key] for year in gas.values()) / len(gas) for key in ("Spot", "Fund")},
}
```
{% endcapture %}
{% include ft-chart.html id="cms-fund" src="/assets/data/article-charts.json" label="Price change over the season of maize and natural gas, commodity price against a fund holding futures" code=code_fund mcp="What were the daily prices of the Teucrium Corn Fund (CORN) and the United States Natural Gas Fund (UNG) from September 2023 to June 2024?" %}

**From the harvest to the next summer, the corn price rose by about 10% on average, the corn fund by about 3%.** For gas it was worse: from spring to winter the US gas price rose by about a fifth, while the gas fund lost money. Every month the fund swapped an expiring contract for a later one that cost more, and that higher price for later gas is where the season went.

With about 15 years per fund the averages are rough, but the fund trailed the spot price in nearly every season. The test covers the calendar only: over decades commodity futures as a whole have earned a premium of their own, which has nothing to do with the seasons. On why holding futures and holding the commodity are two different things, see [the long-run returns of commodities](/articles/commodities-long-term-returns).

## What This Means for Reading Commodity Prices

The data agrees with the textbook on both points. Commodity prices follow the seasons where the theory of storage says they should: grain around its harvest, and gas around the heating season once it has a market price of its own. Oil and gold showed nothing beyond chance. And a pattern that predictable did not hand out a free return, because it was already in the futures price.

For a professional, the season is a way of reading data rather than a trade. A fall in the maize price in September or a rise in gas in October is partly the calendar, and taking the season out, as statistics offices do with consumer prices, avoids reading it as news. For a company that buys grain or gas, the season is the price of storage: it can store and earn it, or buy forward and pay it. The sizes to keep in mind are a few percent for the grains, often less than one month's move, and about a third for European gas.

[^working]: [Working, H. (1949). The Theory of Price of Storage. American Economic Review, 39(6), 1254-1262](https://www.jstor.org/stable/1816601){:target="_blank"}
[^wb]: [World Bank, Commodity Markets: monthly prices (Pink Sheet data), Description of the series](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}
[^ff]: [Fama, E. F., and French, K. R. (1987). Commodity Futures Prices: Some Evidence on Forecast Power, Premiums, and the Theory of Storage. Journal of Business, 60(1), 55-73](https://doi.org/10.1086/296385){:target="_blank"}

### Data and method

**Source.** Monthly commodity prices of the World Bank (the Pink Sheet), January 1960 to December 2025: US maize (no. 2 yellow, Gulf ports), US hard red winter wheat (no. 2, Gulf export price), soybeans, natural gas at Henry Hub and in Europe, Brent crude oil, gold and copper. Daily prices of the Teucrium Corn Fund (CORN, from June 2010) and the United States Natural Gas Fund (UNG, from April 2007) from FinancialModelingPrep. Data to 31 December 2025.

**How the series is built.** Each World Bank price is the average of the month, in US dollars. The European gas price is an average import border price, mostly under oil-linked contracts, until March 2015 (with a spot component from April 2010), and the Dutch TTF hub price from April 2015. The soybean series changed its basis several times, from a Rotterdam price to a US Gulf price in 2025. Henry Hub was a regulated wellhead price that hardly moved within a year until the late 1980s, so the US gas series starts in 1991. Oil starts in 1980, gold in 1974 and copper in 1964, the first years their prices moved from month to month.

**What I did to it.** For each price I took the log, subtracted a centred 12-month moving average (the classical 2x12 ratio-to-moving-average method), averaged the result per calendar month and turned it back into a percentage, so that a trend or inflation doesn't show as a season. The first and last six months of each series have no centred average and drop out. To test whether the calendar months differ by more than chance, I ran an analysis of variance on the monthly log price changes by calendar month. The p-values are in the chart notes (maize below 0.0001, wheat 0.004, soybeans 0.002, Henry Hub 0.09, TTF 0.017, Brent 0.19, gold 0.20). For the funds I averaged the daily adjusted closes per month, so the fund and the World Bank price cover the same days, and compared the September-October average with the next May-June (maize) and the March-April average with the December-January one (gas).

**Limits.** Monthly averages smooth the price within each month, so the season is measured on averages and not on the price on a given day. The spot prices are export or hub prices, not what a farmer or a household paid. The fund test covers 15 and 17 seasons of one fund each, and a fund's return includes its fees and the interest on its cash, besides the futures. With about 13 commodities looked at, one or two could show a season by chance, so I keep to those where storage gives a reason to expect one, or none.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the World Bank prices come from its [commodity prices](/projects/financetoolkit/docs/economics/commodity-prices) in the economics module and the fund prices from its historical data. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Working, H. (1949). [The Theory of Price of Storage](https://www.jstor.org/stable/1816601){:target="_blank"}. American Economic Review.
- Fama, E. F., and French, K. R. (1987). [Commodity Futures Prices: Some Evidence on Forecast Power, Premiums, and the Theory of Storage](https://doi.org/10.1086/296385){:target="_blank"}. Journal of Business.
- Gorton, G., and Rouwenhorst, K. G. (2004). [Facts and Fantasies about Commodity Futures](https://doi.org/10.3386/w10595){:target="_blank"}. NBER Working Paper 10595.

{% include ft-charts-script.html %}
