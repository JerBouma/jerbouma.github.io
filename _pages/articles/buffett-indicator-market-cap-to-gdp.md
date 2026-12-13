---
title: "The Buffett Indicator Tested: Market Cap to GDP"
seo_title: "Buffett Indicator History: Market Cap to GDP Since 1951"
date: 2027-10-21 15:00:00 +0200
last_modified_at: 2027-10-21
permalink: /articles/buffett-indicator-market-cap-to-gdp
excerpt: "At the end of 2025 American companies were worth 305% of GDP, far above the 200% that Warren Buffett called playing with fire. High readings did come before weaker decades, but from 1990 to 2015 a forecast based on the ratio was too low in every quarter."
description: "The Buffett indicator tested on US data from 1951 to 2025 and sixteen countries: market cap to GDP sorted returns well until 2001 and then lost its scale."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Warren Buffett gave two levels with his favourite measure of the stock market, one to buy at and one to worry about. The economy they were based on changed soon after."
key_points:
  - "Up to 2001 US shares returned 9.3% a year after inflation in the ten years after a ratio below 80%, and 0.6% after a higher one."
  - "From 1990 to 2015 a forecast with the ratio was too low in every quarter, by 8.4 percentage points a year on average."
  - "Profits after tax went from an average of 6.2% of the US economy up to 2001 to 11.3% at the end of 2025, so the old levels no longer mean the same."
cover:
  image: /assets/images/articles/buffett-indicator-market-cap-to-gdp/cover.jpg
  alt: "Painting of an enormous unfinished round tower that rises far above the town and the harbour around it."
  credit: "Pieter Bruegel the Elder, The Tower of Babel, 1563, Kunsthistorisches Museum, Vienna, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_The_Tower_of_Babel_(Vienna)_-_Google_Art_Project_-_edited.jpg"
  position: "50% 10%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2025 all American companies together were worth 305% of the country's GDP. In December 2001 Warren Buffett wrote in [Fortune](https://fortune.com/2001/12/10/warren-buffett-stock-market/){:target="_blank"} that investors are 'playing with fire' when that ratio approaches 200%.

Does the Buffett indicator work? It does tell expensive markets from cheap ones, and expensive markets have on average been followed by lower returns. The levels that Buffett gave with it did not hold up. From 1990 to 2015 anyone who used the ratio to forecast the next ten years would have been too low in every quarter.

This matters because the ratio is mostly quoted as a level, and a level only says something when you know what is normal. I use American data from the end of 1951 to the end of 2025 and share returns of sixteen countries up to 2020. The test is about returns over ten years. It says very little about the next year.

## The Ratio Went From 36% to 305% of GDP

Buffett called the market value of all listed securities as a percentage of national output 'probably the best single measure of where valuations stand at any given moment'. His reasoning is that shares can't grow faster than the economy forever. If the economy grows by 5% a year and share prices by 10%, the line has to 'go straight off the top of the chart'.

He also gave two levels. Buying shares 'is likely to work very well for you' when the ratio falls to 70% or 80%, and near 200% it gets dangerous. The ratio since 1951:

{% capture code_ratio %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

# the market value of all US corporations as a share of GDP, at the end of each quarter
ratio = economics.get_stock_market_capitalization_to_gdp_ratio("United States", period="quarterly")["United States"]

# listed companies are only shown separately from the fourth quarter of 1996
listed = economics.get_stock_market_capitalization_to_gdp_ratio("United States", period="quarterly", listed_only=True)["United States"]
listed = listed.loc["1996Q4":]

lowest, highest = ratio.idxmin(), ratio.idxmax()
last_below_80 = ratio[ratio < 0.8].index[-1]
```
{% endcapture %}
{% include ft-chart.html id="bi-ratio" src="/assets/data/article-charts.json" label="Market value of US corporations as a share of GDP, 1951 to 2025" code=code_ratio mcp="What was the stock market capitalization to GDP ratio of the United States per quarter in the second quarter of 1982, the first quarter of 2000, the first quarter of 2009 and the fourth quarter of 2025, for all corporations and for listed companies only?" %}

**The ratio was 36% in the second quarter of 1982, 189% in the first quarter of 2000 and 305% at the end of 2025.** This series includes companies that aren't listed, because the Federal Reserve only shows them separately from the end of 1996. Listed companies alone were worth 264% of GDP at the end of 2025, so also without the private ones the ratio was well above Buffett's 200%.

The last time the full series was below 80% is the end of 1994. Even in early 2009, after one of the largest falls in share prices since the Great Depression, it was 85%. With listed companies only it did get there, for two quarters.

## Low Readings Came Before Good Decades Until 2001

So what happened to people who bought at these levels? For every quarter I take the return on American shares over the ten years after it, with dividends and after inflation. The averages per level of the ratio:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

ratio = economics.get_stock_market_capitalization_to_gdp_ratio("United States", period="quarterly")["United States"]

# the value of shares with dividends reinvested, after inflation, in the last month of each quarter
shiller = economics.get_shiller_stock_market_data().astype(float)
wealth = shiller.loc[shiller.index.month % 3 == 0, "Real Total Return Price"]
wealth.index = wealth.index.asfreq("Q")

next_ten_years = ((wealth.shift(-40) / wealth) ** (1 / 10) - 1).dropna()
start = ratio.loc[next_ten_years.index]

per_level = next_ten_years.groupby(pd.cut(start, [0, 0.6, 0.8, 1, 1.5, 9])).agg(["mean", "count"])

up_to_2001 = next_ten_years.loc[:"2001Q4"].groupby(start < 0.8).mean()
from_2002 = next_ten_years.loc["2002Q1":].groupby(start < 0.8).mean()
```
{% endcapture %}
{% include ft-chart.html id="bi-returns" src="/assets/data/article-charts.json" label="Return on US shares in the ten years after each level of market value to GDP" code=code_returns mcp="Using the quarterly stock market capitalization to GDP ratio of the United States and the real total return price in Robert Shiller's US stock market data, what were the ratio and the index in June 1982, March 2000, March 2009 and December 2015, and what was the index ten years after each?" %}

**For starts up to 2001, shares returned 9.3% a year after a ratio below 80% and 0.6% after a higher one.** Most of those decades were already complete when Buffett wrote his article, so his advice was a fair summary of the past fifty years.

After 2001 the comparison can't even be made, as no quarter was below 80%. The starts from 2002 to 2015 returned 8.3% a year on average, close to what the low readings gave before. Within those years the ratio hardly says anything about what came next.

Someone who waited from December 2001 for a ratio of 70% to 80% had two quarters to get in, the end of 2008 and March 2009, and only by looking at listed companies alone. Those who didn't wait earned 7.0% a year after inflation up to the end of 2025.

## From 1990 Every Forecast Was Too Low

Sorting past returns is easy when you know how they ended. A fairer test is what the ratio would have told you at the time. For each quarter I take the link between the ratio and the next ten years, only with decades that had already ended by then, and use it for a forecast:

{% capture code_forecast %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

ratio = economics.get_stock_market_capitalization_to_gdp_ratio("United States", period="quarterly")["United States"]

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller = shiller[shiller.index.month % 3 == 0]
shiller.index = shiller.index.asfreq("Q")
wealth = shiller["Real Total Return Price"]

data = pd.DataFrame({"Ratio": np.log(ratio), "CAPE": np.log(shiller["CAPE"])})
data["Return"] = (wealth.shift(-40) / wealth) ** (1 / 10) - 1

forecasts = {}
for position in range(79, data["Return"].count()):
    quarter = data.iloc[position]
    # only the periods of ten years that had ended by this quarter
    known = data.iloc[: position - 39]
    forecast = {"Return": quarter["Return"], "Average until then": known["Return"].mean()}
    for measure in ["Ratio", "CAPE"]:
        slope, level = np.polyfit(known[measure], known["Return"], 1)
        forecast[f"Forecast with {measure}"] = level + slope * quarter[measure]
    forecasts[data.index[position]] = forecast

forecasts = pd.DataFrame(forecasts).T
misses = forecasts.drop(columns="Return").rsub(forecasts["Return"], axis=0)
average_miss = misses.loc["1990Q1":].mean()
```
{% endcapture %}
{% include ft-chart.html id="bi-forecast" src="/assets/data/article-charts.json" label="Forecast of the ten-year return on US shares with market value to GDP and the return that followed, 1971 to 2015" code=code_forecast mcp="What were the quarterly stock market capitalization to GDP ratio of the United States and CAPE in Robert Shiller's US stock market data in December 1989, December 1999, December 2010 and December 2015, and how did the real total return price change in the ten years after each?" %}

**From 1990 to 2015 the forecast was too low in every quarter, by 8.4 percentage points a year on average.** At the end of 2010 it said that shares would lose 0.7% a year. They returned 11.8%.

The last quarter in which the forecast was too high is in 1985. Simply assuming the average of all earlier decades would have been a better guess than the ratio, with a miss that went in both directions. CAPE, the price over ten years of average earnings, had the same problem to a lesser extent and was 5.5 points too low. After 2001 it did remain better at telling the good starting points from the bad ones. [The test of CAPE as a forecast](/articles/cape-ratio-predictive-power) goes further into that.

That doesn't make a high valuation harmless. The forecast for the end of 1999 was a loss of 9.8% a year and shares did lose, by 3.2%. So the ratio did see the danger and overstated it.

## Profits Almost Doubled Their Share of the Economy

Why would a measure fail in the same direction for so long? The ratio has two parts: the share of the economy that ends up as company profit, and the price investors pay for a dollar of that profit. Only the second one is a valuation:

{% capture code_parts %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

ratio = economics.get_stock_market_capitalization_to_gdp_ratio("United States", period="quarterly")["United States"]

# profits after tax as a share of gross domestic income, which is GDP measured by what is earned
profit_share = economics.get_corporate_profits(share_of_income=True)["Profits After Tax"]
multiple = ratio / profit_share

average_share = profit_share.loc[:"2001Q4"].mean()
average_multiple = multiple.loc[:"2001Q4"].mean()

# the ratio at the end of 2025 with the old profit share
with_old_share = multiple["2025Q4"] * average_share

# how much of the rise since 1982 comes from profits
from_profits = np.log(profit_share["2025Q4"] / profit_share["1982Q2"]) / np.log(ratio["2025Q4"] / ratio["1982Q2"])
```
{% endcapture %}
{% include ft-chart.html id="bi-parts" src="/assets/data/article-charts.json" label="US profits after tax as a share of the economy and the market value per dollar of profit, 1951 to 2025" code=code_parts mcp="What were US corporate profits after tax as a share of gross domestic income in the second quarter of 1982, the fourth quarter of 2001, the fourth quarter of 2008 and the fourth quarter of 2025?" %}

**Profits after tax averaged 6.2% of the economy up to 2001 and were 11.3% at the end of 2025.** In the same article Buffett wrote that this share normally falls between 4% and 6.5%, and that going above it is rare. From 2009 onwards it was above 6.5% in every quarter.

With the old profit share and the prices of the end of 2025 the ratio would have been 165% instead of 305%. That is still high. Investors paid 27 times profits, against an average of 12 up to 2001, so the price of profits explains the larger part of the rise and the profit share about a third.

Part of those profits isn't American in the sense of GDP. What Apple earns in Europe counts in its market value and in the profits of the national accounts, and it isn't in American GDP. Dmitry Kuvshinov and Kaspar Zimmermann found a similar shift in [seventeen countries](https://ideas.repec.org/a/eee/jfinec/v145y2022i2p527-552.html){:target="_blank"}. Market value grew in line with GDP from 1870 to the 1980s and then tripled, and they see the growing share of profits that goes to listed companies as the main driver.

## The Level Can't Be Compared Between Countries

If 80% is cheap and 200% is dangerous, the same should hold elsewhere. The stock market value of eleven countries at the end of 2025, and in the second tab what shares returned in sixteen countries when the ratio was below or above its own average:

{% capture code_countries %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# the World Bank's yearly figures for listed domestic companies
economics = Economics(start_date="1975-01-01", end_date="2025-12-31", rounding=8)

level = economics.get_stock_market_capitalization_to_gdp_ratio(
    ["Switzerland", "South Africa", "United States", "Canada", "Japan", "South Korea", "Australia", "China", "Spain", "Germany", "Brazil"],
    period="yearly",
).loc["2025"]

countries = [
    "Australia", "Belgium", "Denmark", "Finland", "France", "Germany", "Italy", "Japan",
    "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland",
    "United Kingdom", "United States",
]

ratios = economics.get_stock_market_capitalization_to_gdp_ratio(countries, period="yearly").loc["1975":"2010"]

# the licence of this database is for non-commercial use
history = Economics(start_date="1900-01-01", end_date="2020-12-31", rounding=8)
shares = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)[countries]
next_ten_years = np.expm1(np.log1p(shares).rolling(10).mean().shift(-10))

data = pd.DataFrame({"Relative": (ratios / ratios.mean()).stack(), "Return": next_ten_years.stack()}).dropna()
country = data.index.get_level_values(1)
per_country = data.groupby([country, data["Relative"] < 1])["Return"].mean().unstack()
```
{% endcapture %}
{% include ft-chart.html id="bi-countries" src="/assets/data/article-charts.json" label="Stock market value as a share of GDP in eleven countries, and ten-year returns below and above each country's own average" code=code_countries mcp="What was the yearly stock market capitalization to GDP ratio of Switzerland, the United States, Japan, Germany and Brazil at the end of 2025, and using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real equity return of those that are in it in 2010 and 2020?" %}

Switzerland was at 241% and Germany at 57%, but Swiss shares weren't four times as expensive. Switzerland has companies such as Nestlé and Roche, which sell nearly everything abroad, while a large part of German business is in family companies without a listing. Hong Kong was at more than 1,400%, because many companies listed there do their business in mainland China.

**Between countries the level says next to nothing, and within a country it does.** In all sixteen countries shares returned more in the ten years after a ratio below that country's own average than after one above it, with 9.5% against 3.9% a year on average. Some of that gap is built in, because the average covers the whole period from 1975 to 2010 and nobody knew it at the start. It does support the basic idea that a lower price for the same economy goes together with a higher return.

## A Fixed Level of 80% or 200% Doesn't Last

That gives a simple repair for the United States as well. Instead of a fixed level I compare the ratio with its own average of the past twenty years, which anyone could calculate at the time:

{% capture code_own %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

ratio = economics.get_stock_market_capitalization_to_gdp_ratio("United States", period="quarterly")["United States"]

# the average of the past twenty years, known at every quarter
past_twenty_years = ratio.rolling(80).mean()
relative = (ratio / past_twenty_years).dropna()

shiller = economics.get_shiller_stock_market_data().astype(float)
wealth = shiller.loc[shiller.index.month % 3 == 0, "Real Total Return Price"]
wealth.index = wealth.index.asfreq("Q")
next_ten_years = ((wealth.shift(-40) / wealth) ** (1 / 10) - 1).dropna()

returns = {}
for start, end in [("1971Q3", "2015Q4"), ("1971Q3", "2001Q4"), ("2002Q1", "2015Q4")]:
    period = next_ten_years.loc[start:end]
    returns[f"{start} to {end}"] = period.groupby(relative.loc[period.index] < 1).agg(["mean", "count"])

# the same with fifteen years
relative_15 = (ratio / ratio.rolling(60).mean()).dropna()
returns_15 = next_ten_years.loc[relative_15.index[0]:].groupby(relative_15 < 1).mean()
```
{% endcapture %}
{% include ft-chart.html id="bi-own" src="/assets/data/article-charts.json" label="US market value to GDP against its average of the past twenty years, and ten-year returns below and above it" code=code_own mcp="What was the average quarterly stock market capitalization to GDP ratio of the United States over 1989 to 2008 and over 2006 to 2025, and what was the ratio at the end of 2008 and of 2025?" %}

**Below its own 20-year average the ratio was followed by 10.1% a year, and above it by 6.1%.** The order is the same for starts before and after 2001, which the fixed 80% couldn't show. With fifteen years instead of twenty the gap shrinks to 8.1% against 5.7%, so the choice of the window matters quite a bit.

A note of caution is due here. All of this comes from one country and only about seven separate periods of ten years. After 2001 there are just eight quarters below the average, and all of them are from 2008 to 2011. So it is really one event.

The second trap is the list of companies. With or without private companies, and with the Federal Reserve's or the World Bank's count, the ratio at the end of 2025 was 305%, 264% or 224%. A chart that uses one of these together with a level that was meant for another can be off by a lot.

The third is to read a high ratio as a forecast of a crash. Above its own past the ratio was still followed by a positive return on average, only a lower one. It did include the decades after 1999 and 2000, in which shares lost money after inflation.

## What This Means for a Return Assumption

For a long-term return assumption I would use the ratio to ask questions and take the number from elsewhere. At the end of 2025 it was 69% above its average of the past twenty years. History says that lower returns than average are more likely after that. How much lower is exactly what the ratio got wrong for twenty-five years.

The most useful question is which part is high. At the end of 2025 both were, with profits at 11.3% of the economy and a price of 27 times those profits. If the profit share went back to 6.2% at the same price per dollar of profit, the market value would fall by almost half compared with GDP. Anyone who thinks 305% is sustainable should be able to say why profits stay at this share, and anyone who calls it a bubble should say why they would fall.

I would therefore watch profits after tax as a share of the economy next to the ratio itself. Buffett was right that a market can't grow faster than its economy forever. But it did for more than forty years after 1982, and a limit without a date is hard to use in a plan. How much of the return came from higher valuations is in [the equity risk premium since 1871](/articles/equity-risk-premium-history).

### Data and method

**Source:** the market value of US corporations comes from the Federal Reserve's [Financial Accounts of the United States](https://www.federalreserve.gov/releases/z1/){:target="_blank"}, quarterly from the end of 1951 to the end of 2025. GDP, gross domestic income and profits are from the US Bureau of Economic Analysis. Share returns and CAPE come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. For other countries I use the World Bank's [market capitalization of listed domestic companies](https://data.worldbank.org/indicator/CM.MKT.LCAP.GD.ZS){:target="_blank"} from 1975 to 2025 and the returns of the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"}, which end in 2020.

**How the series is built:** the ratio is the market value of all corporate equities issued by US companies at the end of a quarter, divided by GDP at an annual rate. It includes private companies in all years, since the listed ones can only be separated from the fourth quarter of 1996. Profits are after tax, with the adjustments of the national accounts for inventories and depreciation, and include what US companies earn abroad.

**What I did to it:** returns are per year, after inflation and with dividends reinvested, over the forty quarters after each start. Shiller's prices are averages of the last month of a quarter. The forecasts use the logarithm of the ratio or CAPE and only periods of ten years that were complete at that moment. The profit share times the price per dollar of profit gives the ratio, apart from the small difference between GDP and gross domestic income.

**Limits:** the periods of ten years overlap, so there are far fewer independent observations than quarters. The national accounts are revised, and the figures used for the forecasts are the revised ones, which an investor at the time didn't have. The value of private companies is an estimate by the Federal Reserve.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Warren Buffett and Carol Loomis, [Warren Buffett on the Stock Market](https://fortune.com/2001/12/10/warren-buffett-stock-market/){:target="_blank"} (Fortune, 2001). Dmitry Kuvshinov and Kaspar Zimmermann, [The Big Bang: Stock Market Capitalization in the Long Run](https://ideas.repec.org/a/eee/jfinec/v145y2022i2p527-552.html){:target="_blank"} (Journal of Financial Economics, 2022). Their [working paper of 2018](https://mpra.ub.uni-muenchen.de/88581/){:target="_blank"} tests the ratio as a forecast of returns and calls it by Buffett's name.

{% include ft-charts-script.html %}
