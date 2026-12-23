---
title: "Earnings Growth vs GDP Growth: The Two Percent Gap"
seo_title: "Earnings Growth vs GDP Growth Since 1871"
date: 2029-12-25 15:00:00 +0100
last_modified_at: 2027-11-04
permalink: /articles/earnings-growth-vs-gdp-growth
excerpt: "For more than a century American earnings per share grew about two points a year slower than the economy, because new companies and new shares took part of the growth. Since 2002 they have grown about two points faster, mostly because profits took a larger share of the economy."
description: "Earnings per share against GDP in the US from 1871 to 2025: two points a year slower up to 2002, two points faster after it, and why a larger share of profits explains most of that."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Shareholders own the companies that exist, while part of the growth of an economy comes from companies that still have to be founded. For more than a century that cost them two points a year."
key_points:
  - "For more than a century US earnings per share grew about two points a year slower than the economy. Since 2002 they have grown about two points faster."
  - "Over the whole period earnings per share grew about as fast as GDP per person, around 2% a year after inflation."
  - "Most of the recent lead came from profits taking a larger share of the economy, and that share can't keep rising forever."
cover:
  image: /assets/images/articles/earnings-growth-vs-gdp-growth/cover.jpg
  alt: "Painting of a crowded wedding meal in a barn, with two men carrying bowls of food on a door towards a long table while more guests push in at the back."
  credit: "Pieter Bruegel the Elder, The Peasant Wedding, 1568, Kunsthistorisches Museum, Vienna, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_Peasant_Wedding_-_Google_Art_Project_2.jpg"
  position: "50% 50%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1871 the companies in the American stock index earned 40 cents per share, and in 2025 they earned about $236. The American economy grew faster still, and for most of that time the profit per share fell further behind it.

Why would the profit per share grow more slowly than the economy? Part of the growth comes from new companies and new shares, which existing shareholders don't own. For more than a century that cost shareholders about two percentage points of growth a year, after inflation. Since 2002 it has gone the other way, with earnings per share growing about two points a year faster than the economy.

This matters because a forecast of share returns nearly always has a growth rate in it, and GDP growth is the usual place to start. Slower earnings growth doesn't mean that shares were a poor investment. With dividends included, American shares returned about 7% a year after inflation from 1871 to 2025. I use Robert Shiller's earnings data together with US GDP from 1871 to 2025, and British share prices up to 2016.

## Earnings Per Share Followed GDP per Person

In the 1990s investors were told that real earnings growth of 5% would be 'easy to achieve'. William Bernstein and Robert Arnott answered in September 2003 with [Earnings Growth: The Two Percent Dilution](https://www.researchaffiliates.com/publications/journal-papers/faj-2003-earnings-growth-the-two-percent-dilution){:target="_blank"}. Total profits can keep up with the economy, they argued, but the profit per share can't, because the number of shares keeps growing. New companies come to the market and existing ones issue more stock. They called this dilution and put it at about 2% a year.

They also noticed that earnings per share grew at about the same pace as GDP per person, the size of the economy divided by the population. Earnings can nearly disappear in a bad year, so I use averages of ten years, all after inflation. Over almost a century and a half the profit per share kept up with GDP per person and fell far behind the economy as a whole:

{% capture code_levels %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
earnings = shiller.loc[shiller.index.month == 12, "Earnings"]
earnings.index = earnings.index.year

nominal_gdp = economics.get_gross_domestic_product("United States", gmdb_source=True)["United States"]
real_gdp = economics.get_gross_domestic_product("United States", inflation_adjusted=True)["United States"]
population = economics.get_population_statistics("United States")["United States"]
for series in [nominal_gdp, real_gdp, population]:
    series.index = series.index.year

# everything after inflation, with the price index of GDP
yearly = pd.DataFrame({
    "Earnings per share": earnings / (nominal_gdp / real_gdp),
    "GDP": real_gdp,
    "GDP per person": real_gdp / population,
})

averages = yearly.rolling(10).mean().dropna()
index = averages / averages.loc[1880] * 100

against_gdp = index["Earnings per share"] / index["GDP"] * 100
against_gdp_per_person = index["Earnings per share"] / index["GDP per person"] * 100
```
{% endcapture %}
{% include ft-chart.html id="egd-levels" src="/assets/data/article-charts.json" label="US earnings per share, GDP and GDP per person after inflation, 1880 to 2025" code=code_levels mcp="In Robert Shiller's US stock market data, what were the trailing twelve-month earnings in December 1871, December 2002 and December 2025, and what were the GDP, the inflation-adjusted GDP and the population of the United States in those years?" %}

**Earnings per share grew about as fast as GDP per person, around 2% a year after inflation.** The economy as a whole grew more than 3% a year over the same years.

That match is partly luck. Bradford Cornell pointed out in [Economic Growth and Equity Investing](https://doi.org/10.2469/faj.v66.n1.5){:target="_blank"} that it only holds because the population and the number of shares happened to grow at about the same pace, and for decades at a time the two did drift apart.

## After the Warning, Earnings Per Share Pulled Ahead

Bernstein and Arnott wrote that earnings 'must grow slower than GDP'. Their data ended around 2001, so the years after it are a fair test, and they turned out to be the years in which the rule stopped working:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
earnings = shiller.loc[shiller.index.month == 12, "Earnings"]
earnings.index = earnings.index.year

nominal_gdp = economics.get_gross_domestic_product("United States", gmdb_source=True)["United States"]
real_gdp = economics.get_gross_domestic_product("United States", inflation_adjusted=True)["United States"]
population = economics.get_population_statistics("United States")["United States"]
for series in [nominal_gdp, real_gdp, population]:
    series.index = series.index.year

averages = pd.DataFrame({
    "Earnings per share": earnings / (nominal_gdp / real_gdp),
    "GDP": real_gdp,
    "GDP per person": real_gdp / population,
}).rolling(10).mean().dropna()

periods = {
    f"{start} to {end}": (averages.loc[end] / averages.loc[start]) ** (1 / (end - start)) - 1
    for start, end in [(1880, 2002), (2002, 2025), (1880, 2025)]
}

windows, ahead = {}, {}
for years in [30, 20, 40]:
    windows[years] = ((averages / averages.shift(years)) ** (1 / years) - 1).dropna()
    ahead[years] = (windows[years]["Earnings per share"] > windows[years]["GDP"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="egd-growth" src="/assets/data/article-charts.json" label="Growth of US earnings per share, GDP and GDP per person before and after 2002" code=code_growth mcp="Using the December earnings in Robert Shiller's US stock market data and the nominal and inflation-adjusted GDP of the United States, what were the average of 1871 to 1880, of 1993 to 2002 and of 2016 to 2025?" %}

**Up to 2002 earnings per share grew about two points a year slower than the economy, and since then about two points faster.** So Bernstein and Arnott had measured the two points correctly, and the years after their paper produced the same gap the other way around.

Measured over thirty years at a time, the economy had grown faster than earnings per share in every period that ended before 2014. Shorter reversals happened before, around the First World War and in the late 1960s, and they didn't last. The recent one rests on a single stretch of years after 2002, so the old rule may well come back.

## A Larger Share of Profits Explains Most of the Lead

Earnings per share can outgrow the economy in two ways. Companies together can take a larger share of national income as profit, or each share can get a larger part of those profits because fewer new shares are issued. The national accounts record the profits of all American companies, which makes it possible to tell the two apart:

{% capture code_parts %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
earnings = shiller.loc[shiller.index.month == 12, "Earnings"]
earnings.index = earnings.index.year

nominal_gdp = economics.get_gross_domestic_product("United States", gmdb_source=True)["United States"]
real_gdp = economics.get_gross_domestic_product("United States", inflation_adjusted=True)["United States"]
profits = economics.get_corporate_profits(period="yearly")["Profits After Tax"]
for series in [nominal_gdp, real_gdp, profits]:
    series.index = series.index.year

averages = pd.DataFrame({
    "Earnings per share": earnings, "GDP": nominal_gdp,
    "Profits": profits, "Prices": nominal_gdp / real_gdp,
}).rolling(10).mean().dropna()

parts = {}
for start, end in [(1956, 2002), (2002, 2025)]:
    # logarithmic growth, so that the parts add up
    growth = np.log(averages.loc[end] / averages.loc[start]) / (end - start)
    parts[f"{start} to {end}"] = {
        "GDP": growth["GDP"] - growth["Prices"],
        "Profit share": growth["Profits"] - growth["GDP"],
        "Per share": growth["Earnings per share"] - growth["Profits"],
        "Earnings per share": growth["Earnings per share"] - growth["Prices"],
    }
parts = pd.DataFrame(parts)

# profits are in billions and GDP in millions of dollars
profit_share = averages["Profits"] * 1000 / averages["GDP"]
per_share = averages["Earnings per share"] / averages["Profits"]
per_share = per_share / per_share[1956] * 100

# growth of earnings per share since 2002 if profits had kept the share of GDP they had
real_earnings = averages["Earnings per share"] / averages["Prices"]
with_old_share = (real_earnings[2025] * profit_share[2002] / profit_share[2025] / real_earnings[2002]) ** (1 / 23) - 1
```
{% endcapture %}
{% include ft-chart.html id="egd-parts" src="/assets/data/article-charts.json" label="The parts of the growth of US earnings per share before and after 2002" code=code_parts mcp="What were the yearly corporate profits after tax of the United States in 1956, 2002 and 2025, the nominal GDP in those years, and the December earnings in Robert Shiller's US stock market data?" %}

Up to 2002 total profits grew about as fast as the economy, and new shares cost existing shareholders about one and a half points a year, close to what Bernstein and Arnott estimated. After 2002 that cost disappeared, and profits went from about a fifteenth of GDP to about a tenth.

**Without that larger share of profits, earnings per share would have grown about 2.5% a year since 2002, hardly more than the economy.** The share of profits can't rise forever, as it can't go above the whole economy and wages have to be paid from the same income. The same shift also pushed up [the value of all companies against GDP](/articles/buffett-indicator-market-cap-to-gdp).

Why the cost of new shares disappeared is harder to say. Buybacks lower the number of shares, but the per-share part also moves when the largest companies do better than the rest, or when companies write down assets. My guess is that all of these played a part, but this data can't separate them.

## British Share Prices Stayed Behind Their Economy

Is this reversal only American? Bernstein and Arnott found that dividends per share grew more slowly than the economy in all sixteen countries they looked at. In the United Kingdom, where the Bank of England has share prices and GDP up to 2016, shareholders never caught up:

{% capture code_uk %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1860-01-01", end_date="2016-12-31", rounding=8)

britain = economics.get_millennium_of_macroeconomic_data(
    series=["Share prices", "Nominal UK GDP at market prices", "GDP deflator at market prices", "Population (GB+NI)"]
).astype(float)
britain.index = britain.index.year

prices = britain["GDP deflator at market prices"]
real_gdp = britain["Nominal UK GDP at market prices"] / prices

averages = pd.DataFrame({
    "Share prices": britain["Share prices"] / prices,
    "GDP": real_gdp,
    "GDP per person": real_gdp / britain["Population (GB+NI)"],
}).rolling(10).mean().loc[1880:]
index = averages / averages.loc[1880] * 100

growth = {
    f"{start} to {end}": (averages.loc[end] / averages.loc[start]) ** (1 / (end - start)) - 1
    for start, end in [(1880, 2002), (2002, 2016), (1880, 2016)]
}
```
{% endcapture %}
{% include ft-chart.html id="egd-uk" src="/assets/data/article-charts.json" label="UK share prices, GDP and GDP per person after inflation, 1880 to 2016" code=code_uk mcp="In the Bank of England's millennium of macroeconomic data, what were the share prices, the nominal UK GDP at market prices and the GDP deflator at market prices in 1880, 2002 and 2016?" %}

**After inflation British share prices grew less than 1% a year, both before and after 2002, while the economy grew about 2%.** Nothing like the American lead after 2002 shows up here.

A note of caution is due, because prices aren't earnings. Share prices fall behind earnings when investors pay less for each pound of profit, and they leave out the dividends that shareholders receive on top.

## The First Year Can Double the Growth Rate

The lead after 2002 can be made to look large or small by picking the year to start counting from, because earnings in a single year can be far above or below normal:

{% capture code_starts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1971-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
earnings = shiller.loc[shiller.index.month == 12, "Earnings"]
earnings.index = earnings.index.year

nominal_gdp = economics.get_gross_domestic_product("United States", gmdb_source=True)["United States"]
real_gdp = economics.get_gross_domestic_product("United States", inflation_adjusted=True)["United States"]
for series in [nominal_gdp, real_gdp]:
    series.index = series.index.year

real_earnings = earnings / (nominal_gdp / real_gdp)
averages = real_earnings.rolling(10).mean()

growth = pd.DataFrame({
    start: {
        name: (series[2025] / series[start]) ** (1 / (2025 - start)) - 1
        for name, series in {"Single years": real_earnings, "Ten-year averages": averages, "GDP": real_gdp}.items()
    }
    for start in range(1990, 2011)
}).T
```
{% endcapture %}
{% include ft-chart.html id="egd-starts" src="/assets/data/article-charts.json" label="Growth of US earnings per share up to 2025 for first years from 1990 to 2010" code=code_starts mcp="In Robert Shiller's US stock market data, what were the December earnings and the consumer price index in 2002, 2006, 2008 and 2025?" %}

**Counted from 2002 earnings per share grew about 7% a year, and counted from 2006 less than half that.** Both figures compare single years. Earnings were at a low in 2002, after the dot-com crash, and close to a high in 2006. Averages of ten years, which I use everywhere else, move far less, and from every first year earnings per share still grew faster than GDP.

Two other traps are common. One is to compare earnings after inflation with GDP before inflation, which makes the gap look far larger. The other is to treat earnings growth as the return on shares, which also includes the dividend and any change in what investors pay for a dollar of earnings. Returns are the subject of [the equity risk premium since 1871](/articles/equity-risk-premium-history).

## What This Means for an Earnings Forecast

A long-term forecast of earnings per share needs three assumptions: how fast the economy grows, whether profits take a larger share of it, and how fast the number of shares grows. The last two are easily forgotten. If the economy grew as it did after 2002, the profit share stayed put and new shares cost what they did before, earnings per share would grow less than 1% a year after inflation.

To repeat the pace of the years after 2002, profits would have to rise from about a tenth of GDP to about a sixth over the next twenty-three years. I find that hard to defend as a base case, although a tenth would have looked just as hard to defend in 2002.

I would therefore treat GDP growth as the most a neutral forecast should assume, and growth of GDP per person as the more careful choice. What would change my mind is another decade in which new shares cost nothing while profits don't take a larger share. That would mean the dilution Bernstein and Arnott described has really gone.

### Data and method

**Source:** earnings per share come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, GDP and population from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, both from 1871 to 2025. Profits after tax of all US corporations are from the US Bureau of Economic Analysis, from 1947. The British data is from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (v3.1), which ends in 2016.

**How the series is built:** earnings are the reported earnings per share of the S&P Composite over the twelve months to December. The index holds the largest listed companies, which also earn money abroad, while GDP counts what is produced in the country by everyone.

**What I did to it:** everything is corrected for inflation with the price index of GDP, which is nominal GDP divided by real GDP. Growth is measured between averages of ten years, except where the text says single years. The parts of the growth use logarithmic growth rates, so that they add up. The return on shares is Shiller's real total return price, which uses consumer prices.

**Limits:** earnings before 1926 come from a study the Cowles Commission published in 1939, long after the fact. The per-share part is what is left over, so it holds differences in accounting and in the list of companies next to the number of shares. The period after 2002 is short, with little more than two separate decades.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** William Bernstein and Robert Arnott, [Earnings Growth: The Two Percent Dilution](https://www.researchaffiliates.com/publications/journal-papers/faj-2003-earnings-growth-the-two-percent-dilution){:target="_blank"} (Financial Analysts Journal, 2003). Bradford Cornell, [Economic Growth and Equity Investing](https://doi.org/10.2469/faj.v66.n1.5){:target="_blank"} (Financial Analysts Journal, 2010). Philip Straehl and Roger Ibbotson, [The Long-Run Drivers of Stock Returns: Total Payouts and the Real Economy](https://econpapers.repec.org/RePEc:taf:ufajxx:v:73:y:2017:i:3:p:32-52){:target="_blank"} (Financial Analysts Journal, 2017), who find that payouts including buybacks grew in line with productivity per share and in line with GDP in total.

{% include ft-charts-script.html %}
