---
title: "Earnings Growth vs GDP Growth: The Two Percent Gap"
seo_title: "Earnings Growth vs GDP Growth Since 1871"
date: 2027-11-04 15:00:00 +0100
last_modified_at: 2027-11-04
permalink: /articles/earnings-growth-vs-gdp-growth
excerpt: "From 1880 to 2002 American earnings per share grew 1.5% a year after inflation, two points less than the economy. From 2002 to 2025 they grew 4.5% a year, two points more, and almost all of that lead came from a larger share of profits in the economy."
description: "Earnings per share against GDP in the US from 1871 to 2025: two points a year slower up to 2002, two points faster after it, and what the profit share explains."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Shareholders own the companies that exist, while part of the growth of an economy comes from companies that still have to be founded. For more than a century that cost them two points a year."
key_points:
  - "From 1880 to 2002 US earnings per share grew 1.5% a year after inflation and GDP 3.5%. From 2002 to 2025 it was 4.5% against 2.3%."
  - "Over the whole period earnings per share grew 2.0% a year, close to the 1.9% of GDP per person."
  - "Without the rise of profits from 6.6% to 10.4% of GDP, earnings per share would have grown 2.5% a year since 2002, hardly more than the economy."
cover:
  image: /assets/images/articles/earnings-growth-vs-gdp-growth/cover.jpg
  alt: "Painting of a crowded wedding meal in a barn, with two men carrying bowls of food on a door towards a long table while more guests push in at the back."
  credit: "Pieter Bruegel the Elder, The Peasant Wedding, 1568, Kunsthistorisches Museum, Vienna, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_Peasant_Wedding_-_Google_Art_Project_2.jpg"
  position: "50% 50%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1871 the companies in the American stock index earned $0.40 per share, and in 2025 they earned $235.81. That is 4.2% a year before inflation. The American economy grew 5.5% a year over the same period.

Why do earnings per share grow more slowly than the economy? Part of the growth comes from new companies and new shares, and existing shareholders don't own those. From 1880 to 2002 the gap was two percentage points a year after inflation. But from 2002 to 2025 it went the other way, with earnings per share growing two points faster than GDP.

This matters because a forecast of share returns nearly always has a growth rate in it, and GDP growth is the usual place to start. Slower earnings growth doesn't mean that shares were a poor investment. With dividends, American shares returned 7.1% a year after inflation from 1871 to 2025, far more than the 3.4% the economy grew. I use Robert Shiller's earnings data together with US GDP from 1871 to 2025, and British share prices up to 2016.

## Earnings Per Share Followed GDP per Person

In the 1990s investors were told that real earnings growth of 5% would be 'easy to achieve'. William Bernstein and Robert Arnott answered that in September 2003 with [Earnings Growth: The Two Percent Dilution](https://www.researchaffiliates.com/publications/journal-papers/faj-2003-earnings-growth-the-two-percent-dilution){:target="_blank"}. Their point is that total profits can keep up with the economy, while the profit per share can't, because the number of shares keeps growing. New companies come to the market and existing ones issue more stock. They called this dilution and estimated it at 2% a year.

They also noticed that earnings per share grew at about the same pace as GDP per person, which is a rough measure of productivity. Earnings can nearly disappear in a single bad year, so I use averages of ten years:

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

**After inflation the economy became 117 times as large, and earnings per share 17 times.** GDP per person became 16 times as large. Over the whole period the growth rates are 3.3% a year for the economy, 2.0% for earnings per share and 1.9% for GDP per person, so the second observation of Bernstein and Arnott describes the full history very well.

That it worked for so long is partly luck. Bradford Cornell pointed out in [Economic Growth and Equity Investing](https://doi.org/10.2469/faj.v66.n1.5){:target="_blank"} that the two only match because the population and the number of shares happened to grow at about the same pace. If one of them changes, the match is gone. The second tab shows how far the lines drifted apart for decades at a time.

## After the Warning, Earnings Per Share Pulled Ahead

Bernstein and Arnott wrote that earnings 'must grow slower than GDP'. Their data ended around 2001, so the years after it are a fair test. The growth up to 2002 and after it, and in the other tabs the growth over every period of thirty, twenty and forty years:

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

**Earnings per share grew 1.5% a year up to 2002 against 3.5% for GDP, and 4.5% after it against 2.3%.** So the two percent was measured correctly, and the next twenty-three years produced the same gap with the opposite sign.

How unusual is that? In every period of thirty years that ended before 2014 the economy grew faster than earnings per share, and in every one that ended from 2014 onwards it was the other way around. Periods of twenty years had reversed before, around the First World War and in the late 1960s, and both times it didn't last.

The rule may therefore well come back. Periods of thirty years overlap a lot, and all twelve that went against it contain the same years after 2002.

## A Larger Share of Profits Explains Most of the Lead

Earnings per share can outgrow the economy in two ways. Companies together can take a larger share of national income as profit, or each share can get a larger part of those profits. The national accounts have the profits of all American companies, which makes it possible to separate the two:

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

Up to 2002 profits kept pace with GDP and the per-share part cost shareholders 1.6 points a year, which is close to what the theory says. After 2002 that cost disappeared. And profits grew two points a year faster than the economy, from an average of 6.6% of GDP in the ten years to 2002 to 10.4% in the ten years to 2025.

**Without that larger share of profits, earnings per share would have grown 2.5% a year since 2002, hardly more than the economy.** A share of profits can't rise forever, as it can't go above the whole economy and wages have to be paid from the same income. The same shift also pushed up [the value of all companies against GDP](/articles/buffett-indicator-market-cap-to-gdp).

The per-share part is harder to interpret. Companies that buy back shares lower the number of shares, which works against dilution. But it also moves when the largest companies do better than the rest, or when they write down assets that the national accounts leave out. My guess is that all of these played a part, but this data can't separate them.

## British Share Prices Stayed Behind Their Economy

Is this reversal American? Bernstein and Arnott found that dividends per share grew more slowly than the economy in all sixteen countries they looked at. For the United Kingdom, the Bank of England has share prices and GDP over a similar period, up to 2016:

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

**British share prices grew 0.6% a year after inflation up to 2002 and 0.3% after it, while the economy grew 2.0% in both periods.** They were ahead of the economy until the First World War and lost that lead after it, and over the whole period they were also behind GDP per person. Nothing like the American lead after 2002 shows up here.

A note of caution is due, because prices aren't earnings. They fall behind when investors start to pay less for a pound of profit, and the years to 2016 include the financial crisis. The total return was much higher than these numbers as well, since the dividends come on top.

## The First Year Can Double the Growth Rate

The lead after 2002 can be made to look large or small by choosing the first year. Growth of earnings per share up to 2025 for every first year from 1990 to 2010:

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

**Counted from 2002 earnings per share grew 7.3% a year, and counted from 2006 only 3.4%.** The first starts at a low point after the dot-com crash and the second close to a high one. Starting in 2008, when companies wrote off a large part of their assets, gives 15%. With averages of ten years the range is 4.2% to 5.5%.

For all these first years earnings per share grew faster than GDP, so the first year only changes the size of the lead.

The second trap is to compare real with nominal. Nominal GDP growth of 5.5% next to real earnings growth of 2.1% makes the gap look far larger than it is. A third one is to use earnings growth as the return on shares. The return also includes the dividend and any change in what investors pay for a dollar of earnings, and those parts are in [the equity risk premium since 1871](/articles/equity-risk-premium-history).

## What This Means for an Earnings Forecast

A long-term forecast of earnings per share needs three assumptions: the growth of the economy, the change in the profit share and the growth in the number of shares. The last two are easily forgotten. With the 2.3% growth of 2002 to 2025, a profit share that stays where it is and the old cost of 1.6 points a year, earnings per share would grow 0.7% a year after inflation. With no such cost it's 2.3%.

To repeat the 4.5% of the period after 2002, profits would have to keep growing two points a year faster than the economy. From 10.4% of GDP that gives about 16% after another twenty-three years. I find that hard to defend as a base case, although 10.4% would have looked just as hard to defend in 2002.

I would therefore take GDP growth as the ceiling for a neutral assumption and GDP per person as the more careful one, which is what 145 years of data come down to. What would change my mind is a per-share part that stays around zero for another decade while the profit share doesn't rise. That would mean that the dilution Bernstein and Arnott described has really gone.

### Data and method

**Source:** earnings per share come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, GDP and population from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, both from 1871 to 2025. Profits after tax of all US corporations are from the US Bureau of Economic Analysis, from 1947. The British data is from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (v3.1), which ends in 2016.

**How the series is built:** earnings are the reported earnings per share of the S&P Composite over the twelve months to December. The index holds the largest listed companies, which also earn money abroad, while GDP counts what is produced in the country by everyone.

**What I did to it:** everything is corrected for inflation with the price index of GDP, which is nominal GDP divided by real GDP. Growth is measured between averages of ten years, except where the text says single years. The parts in the third chart use logarithmic growth rates, so that they add up. The return on shares is Shiller's real total return price, which uses consumer prices.

**Limits:** earnings before 1926 come from a study the Cowles Commission published in 1939, long after the fact. The per-share part is what is left over, so it holds differences in accounting and in the list of companies next to the number of shares. The period after 2002 is short, with little more than two separate decades.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** William Bernstein and Robert Arnott, [Earnings Growth: The Two Percent Dilution](https://www.researchaffiliates.com/publications/journal-papers/faj-2003-earnings-growth-the-two-percent-dilution){:target="_blank"} (Financial Analysts Journal, 2003). Bradford Cornell, [Economic Growth and Equity Investing](https://doi.org/10.2469/faj.v66.n1.5){:target="_blank"} (Financial Analysts Journal, 2010). Philip Straehl and Roger Ibbotson, [The Long-Run Drivers of Stock Returns: Total Payouts and the Real Economy](https://econpapers.repec.org/RePEc:taf:ufajxx:v:73:y:2017:i:3:p:32-52){:target="_blank"} (Financial Analysts Journal, 2017), who find that payouts including buybacks grew in line with productivity per share and in line with GDP in total.

{% include ft-charts-script.html %}
