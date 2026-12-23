---
title: "The Buffett Indicator Tested: Market Cap to GDP"
seo_title: "Buffett Indicator History: Market Cap to GDP Since 1951"
date: 2029-11-13 15:00:00 +0100
last_modified_at: 2027-10-21
permalink: /articles/buffett-indicator-market-cap-to-gdp
excerpt: "At the end of 2025 American companies were worth about three times GDP, far above the level Warren Buffett called playing with fire. High readings did come before weaker decades, but his fixed levels stopped working after the 1990s."
description: "The Buffett indicator tested on US data from 1951 to 2025 and sixteen countries: market cap to GDP told cheap markets from expensive ones until 2001, then its fixed levels stopped working."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Warren Buffett gave two levels with his favourite measure of the stock market, one to buy at and one to worry about. The economy they were based on changed soon after."
key_points:
  - "Up to 2001, US shares did far better in the ten years after the ratio was low than after it was high."
  - "From 1990 to 2015 a forecast made with the ratio was too pessimistic in every quarter."
  - "Company profits now take almost twice their old share of the US economy, so Buffett's levels no longer mean the same. Compared with its own recent past, the ratio still told better decades from worse ones."
cover:
  image: /assets/images/articles/buffett-indicator-market-cap-to-gdp/cover.jpg
  alt: "Painting of an enormous unfinished round tower that rises far above the town and the harbour around it."
  credit: "Pieter Bruegel the Elder, The Tower of Babel, 1563, Kunsthistorisches Museum, Vienna, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_The_Tower_of_Babel_(Vienna)_-_Google_Art_Project_-_edited.jpg"
  position: "50% 10%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2025 all American companies together were worth about three times the country's GDP. In December 2001 Warren Buffett wrote in [Fortune](https://fortune.com/2001/12/10/warren-buffett-stock-market/){:target="_blank"} that investors are 'playing with fire' when that ratio approaches 200%, or twice GDP.

Does the Buffett indicator work? It does tell expensive markets from cheap ones, and a high ratio has on average been followed by lower returns. The fixed levels that Buffett gave with it did not hold up. From 1990 to 2015, anyone who used the ratio to forecast the next ten years would have been too pessimistic in every quarter.

This matters because the ratio is mostly quoted as a level, and a level only says something when you know what is normal. I use American data from the end of 1951 to the end of 2025 and returns on shares in sixteen countries up to 2020. The test is about returns over ten years, so it says very little about the next year.

## The Ratio Rose Far Above Both of Buffett's Levels

Buffett called this ratio, the market value of all listed securities as a percentage of national output, 'probably the best single measure of where valuations stand at any given moment'. His reasoning is that shares can't grow faster than the economy forever. If they do, the line has to 'go straight off the top of the chart'.

He also gave two levels. When the ratio falls to 70% or 80%, he wrote, buying shares 'is likely to work very well for you', while near 200% it gets dangerous. From its low point in 1982 the ratio rose far above both:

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

**The ratio went from about a third of GDP in 1982 to about three times GDP at the end of 2025.** This series includes companies that aren't listed, because the Federal Reserve only shows the listed ones separately from 1996. At the end of 2025 listed companies alone were also well above Buffett's 200%.

The ratio has not been below 80% since the end of 1994. Even in early 2009, after one of the largest falls in share prices since the Great Depression, it only came close to that level.

## Low Readings Came Before Good Decades Until 2001

So what happened to people who bought when the ratio was low or high? For every quarter I take what American shares returned over the next ten years, with dividends and after inflation. Up to 2001 the difference between cheap and expensive starts was large:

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

**For purchases up to 2001, shares returned about 9% a year over the next ten years when the ratio started below 80%, and close to nothing when it started higher.** Most of those decades had already ended when Buffett wrote his article, so his advice was a fair summary of the fifty years before it.

After 2001 the ratio never came below 80%. Yet shares bought from 2002 to 2015 returned about 8% a year over the next ten years, almost as much as the cheap purchases before. Someone who waited for Buffett's buy level after his article would have waited in vain. The only exception is listed companies taken on their own, which were briefly below 80% around the turn of 2009. Those who simply stayed in earned about 7% a year after inflation up to the end of 2025.

## From 1990 Every Forecast Was Too Low

Sorting past returns is easy when you know how they ended. A fairer test is what the ratio would have told you at the time. For each quarter I take only the ten-year periods that had already ended by then, see how the ratio and the return that followed were linked, and turn that link into a forecast:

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

**From 1990 to 2015 the forecast was too low in every quarter, on average by about 8 percentage points a year.** At the end of 2010, for example, it said shares would lose a little each year, and they went on to return about 12% a year over the next ten years. Simply assuming the average return of all earlier decades would have been a better guess.

CAPE, the share price divided by the average earnings of the past ten years, had the same problem, but to a lesser extent. [The test of CAPE as a forecast](/articles/cape-ratio-predictive-power) goes further into that. A high reading still wasn't harmless: the forecast made at the end of 1999 pointed to a heavy loss, and shares did lose money over the decade that followed. So the ratio saw the danger, but it overstated it.

## Profits Took a Larger Share of the Economy

Why would a measure miss in the same direction for so long? The ratio has two parts: how much of the economy ends up as company profit, and how much investors pay for each dollar of that profit. Only the second one is a valuation. Both rose after 1982:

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

**Profits after tax took about 6% of the economy on average up to 2001 and about 11% at the end of 2025.** In the same article Buffett wrote that this share normally stays between 4% and 6.5% and rarely goes above it. Since 2009 it has been above that in every quarter.

Still, the price of profits did more of the work. At the end of 2025 investors paid about 27 times profits, more than twice the average up to 2001, and that explains about two thirds of the rise in the ratio since 1982. The higher profit share explains the other third.

Some of those profits are earned outside the American economy. What Apple earns in Europe counts in its market value and in the profits of the national accounts, but not in American GDP. Dmitry Kuvshinov and Kaspar Zimmermann found a similar shift in [seventeen countries](https://ideas.repec.org/a/eee/jfinec/v145y2022i2p527-552.html){:target="_blank"}, where market values grew in line with GDP until the 1980s and much faster after. They see the growing share of profits that goes to listed companies as the main driver.

## Only a Country's Own Past Tells Cheap From Expensive

If 80% is cheap and 200% is dangerous, the same should hold elsewhere. It doesn't, because the level depends a lot on what kind of companies a country has:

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

At the end of 2025 Switzerland's listed companies were worth more than twice its GDP and Germany's a bit more than half, but that doesn't make Swiss shares four times as expensive. Switzerland has companies such as Nestlé and Roche, which sell nearly everything abroad, while a large part of German business is in family companies without a listing.

**Comparing the level between countries says next to nothing, but comparing it with a country's own past does say something.** In all sixteen countries shares returned more in the ten years after the ratio was below that country's own average than after it was above it. That gap is partly built in, because the average was only known afterwards. Even so, it supports the basic idea that paying less for the same economy goes together with a higher return.

## Against Its Own Past, the Ratio Told Better Decades From Worse

The same idea gives a simple repair for the United States. Instead of a fixed level, I compare the ratio with its own average of the past twenty years, which anyone could calculate at the time:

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

**When the ratio was below its own 20-year average, shares returned about 10% a year over the next ten years, and when it was above, about 6%.** Below did better than above both before and after 2001. The fixed level of 80% couldn't show that, since the ratio never fell below it after 2001. With a shorter window of fifteen years the gap gets smaller, so the choice of window matters.

A note of caution is due here. The whole test rests on one country and only about seven separate ten-year periods. Next to that, the few quarters below the average after 2001 all fall in the crisis years from 2008 to 2011, so they are really one event.

A high ratio is also no forecast of a crash. When the ratio was above its own past average, the return that followed was still positive on average, only lower.

## What This Means for a Return Assumption

For a long-term return assumption I would use the ratio to ask questions and take the number from elsewhere. At the end of 2025 it was about two thirds above its average of the past twenty years, so history says a lower return than usual is more likely. How much lower is exactly what the ratio got wrong for twenty-five years.

The most useful question is which of its two parts is high, and at the end of 2025 both were. If profits went back to their old share of the economy at the same price per dollar of profit, the ratio would fall by almost half. Anyone who thinks today's level can last should be able to say why profits stay this high, and anyone who calls it a bubble should say why they would fall.

I would therefore watch profits as a share of the economy next to the ratio itself. Buffett was right that a market can't grow faster than its economy forever. But the market did outgrow the economy for more than forty years after 1982, and a limit without a date is hard to use in a plan. How much of the return came from higher valuations is covered in [the equity risk premium since 1871](/articles/equity-risk-premium-history).

### Data and method

**Source:** the market value of US corporations comes from the Federal Reserve's [Financial Accounts of the United States](https://www.federalreserve.gov/releases/z1/){:target="_blank"}, quarterly from the end of 1951 to the end of 2025. GDP, gross domestic income and profits are from the US Bureau of Economic Analysis. Share returns and CAPE come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. For other countries I use the World Bank's [market capitalization of listed domestic companies](https://data.worldbank.org/indicator/CM.MKT.LCAP.GD.ZS){:target="_blank"} from 1975 to 2025 and the returns of the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"}, which end in 2020.

**How the series is built:** the ratio is the market value of all corporate equities issued by US companies at the end of a quarter, divided by GDP at an annual rate. It includes private companies in all years, since the listed ones can only be separated from the fourth quarter of 1996. Profits are after tax, with the adjustments of the national accounts for inventories and depreciation, and include what US companies earn abroad.

**What I did to it:** returns are per year, after inflation and with dividends reinvested, over the forty quarters after each start. Shiller's prices are averages of the last month of a quarter. The forecasts use the logarithm of the ratio or CAPE and only periods of ten years that were complete at that moment. The profit share times the price per dollar of profit gives the ratio, apart from the small difference between GDP and gross domestic income.

**Limits:** the periods of ten years overlap, so there are far fewer independent observations than quarters. The national accounts are revised, and the figures used for the forecasts are the revised ones, which an investor at the time didn't have. The value of private companies is an estimate by the Federal Reserve.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Warren Buffett and Carol Loomis, [Warren Buffett on the Stock Market](https://fortune.com/2001/12/10/warren-buffett-stock-market/){:target="_blank"} (Fortune, 2001). Dmitry Kuvshinov and Kaspar Zimmermann, [The Big Bang: Stock Market Capitalization in the Long Run](https://ideas.repec.org/a/eee/jfinec/v145y2022i2p527-552.html){:target="_blank"} (Journal of Financial Economics, 2022). Their [working paper of 2018](https://mpra.ub.uni-muenchen.de/88581/){:target="_blank"} tests the ratio as a forecast of returns and calls it by Buffett's name.

{% include ft-charts-script.html %}
