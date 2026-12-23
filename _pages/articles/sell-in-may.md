---
title: "Sell in May and Go Away"
seo_title: "Sell in May and Go Away: The Halloween Effect Tested"
date: 2027-08-03 15:00:00 +0200
last_modified_at: 2027-02-11
permalink: /articles/sell-in-may
excerpt: "Since 1950 the S&P 500 rose more than three times as much from November to April as from May to October. Selling in May still earned less than staying invested, because the summer months beat cash."
description: "Sell in May tested from 1872 to 2025: since 1950 the S&P 500 rose far more from November to April, but the summer still beat cash, so going away earned less."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The old market saying holds up in US data since 1950, but not before it, and the evidence since it was published is thin. Acting on it earned less than staying invested, because the summer months still beat cash."
key_points:
  - "Since 1950 the S&P 500 rose more than three times as much from November to April as from May to October, a gap too large to be chance. Before 1950 the pattern was absent."
  - "Since the pattern was published in 2002 the winter half led in almost every large stock market, but by a margin that could simply be chance."
  - "Selling in May earned less than staying invested, because the summer months still paid more than Treasury bills. It did lower the risk."
cover:
  image: /assets/images/articles/sell-in-may/cover.jpg
  alt: "Painting of a wheat harvest in summer, with workers cutting and binding sheaves and a group resting and eating under a pear tree, and a village and the sea in the distance."
  credit: "The Harvesters, Pieter Bruegel the Elder, 1565, public domain (Metropolitan Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder-_The_Harvesters_-_Google_Art_Project.jpg"
  position: "50% 70%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1950 to 2025 the S&P 500 rose 7.0% in the average half-year from November to April. In the average half-year from May to October it rose 2.1%, less than a third as much.

Does it pay to sell in May and go away? No. The pattern is real in the US data since 1950, but staying invested still earned more, because the summer months beat cash. Before 1950 there was no such pattern. Since it was published in 2002, the winter half has led in almost every large stock market, but by a margin that could simply be chance.

In theory stocks should earn more than cash in every part of the year, because investors want to be paid for the risk, and a pattern that everyone knows should fade once people trade on it. The test covers these two halves of the year only, before taxes, and says nothing about other ways of timing the market. I use the month-end prices of the S&P 500 from 1950, Robert Shiller's monthly data from 1871, eleven other stock indices and Kenneth French's US market returns, all to December 2025.

## Since 1950 the Winter Months Earned Far More

The saying is old in London. [Sven Bouman and Ben Jacobsen](https://doi.org/10.1257/000282802762024683){:target="_blank"} tested it in the American Economic Review of November 2002, where they called it the Halloween indicator. They looked at 37 stock markets from 1970 to 1998, and in 36 of them November to April earned more than May to October. Since 1950 the US market has followed the saying, with most of its strongest months between November and April:

{% capture code_halves %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1949-10-01", end_date="2025-12-31")

historical = toolkit.get_historical_data(period="monthly", enforce_source="YahooFinance")
returns = historical["Close"]["^GSPC"].pct_change().loc["1949-11":"2025-12"]
winter_months = (returns.index.month >= 11) | (returns.index.month <= 4)

# the average return per calendar month, January 1950 to December 2025
calendar = returns.loc["1950-01":]
per_month = calendar.groupby(calendar.index.month).mean()

# November to April (labelled by the year it ends) and May to October, compounded per half-year
winter = returns[winter_months]
winter_year = np.where(winter.index.month >= 11, winter.index.year + 1, winter.index.year)
winter_halves = ((1 + winter).groupby(winter_year).prod() - 1).loc[1950:2025]
summer = returns[~winter_months]
summer_halves = ((1 + summer).groupby(summer.index.year).prod() - 1).loc[1950:2025]
t_value = (winter_halves.mean() - summer_halves.mean()) / np.sqrt(winter_halves.var() / len(winter_halves) + summer_halves.var() / len(summer_halves))

# the average summer half with October 1987 and August 1998 set to zero
summer_clean = summer.copy()
summer_clean.loc[["1987-10", "1998-08"]] = 0
summer_halves_clean = ((1 + summer_clean).groupby(summer_clean.index.year).prod() - 1).loc[1950:2025]

# one dollar held only in the winter months or only in the summer months
winter_only = (1 + calendar.where((calendar.index.month >= 11) | (calendar.index.month <= 4), 0)).cumprod()
summer_only = (1 + calendar.where((calendar.index.month >= 5) & (calendar.index.month <= 10), 0)).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="sim-halves" src="/assets/data/article-charts.json" label="Average return of the S&P 500 per calendar month and the value of one dollar held only from November to April or only from May to October, January 1950 to December 2025" code=code_halves mcp="What was the average monthly return of the S&P 500 index ^GSPC from November to April, and from May to October, between January 1950 and December 2025, based on the month-end Close price?" %}

**From 1950 to 2025 the S&P 500 rose 7.0% in the average November to April and 2.1% in the average May to October.** That difference is too large to be chance, and the winter half beat the summer that followed it in about seven of every ten years. September is the only month with a clear average loss.

These are averages, and single years can go the other way. The best summer half since 1950 was the one of 2025.

## Before 1950 the Winter Had No Edge

A pattern found in data from 1970 should also show up in the years before it. Robert Shiller's data on the S&P Composite index goes back to 1871, which gives almost eight decades before 1950 to check:

{% capture code_decades %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
returns = shiller["Price"].pct_change().loc["1871-11":"2025-12"]
winter_months = (returns.index.month >= 11) | (returns.index.month <= 4)

winter = returns[winter_months]
winter_year = np.where(winter.index.month >= 11, winter.index.year + 1, winter.index.year)
winter_halves = ((1 + winter).groupby(winter_year).prod() - 1).loc[1872:2025]
summer = returns[~winter_months]
summer_halves = ((1 + summer).groupby(summer.index.year).prod() - 1).loc[1872:2025]

# November to April minus May to October, per decade and before and after 1950
gap = winter_halves - summer_halves
per_decade = gap.groupby(gap.index // 10 * 10).mean()
before = winter_halves.loc[:1949].mean(), summer_halves.loc[:1949].mean()
after = winter_halves.loc[1950:].mean(), summer_halves.loc[1950:].mean()
```
{% endcapture %}
{% include ft-chart.html id="sim-decades" src="/assets/data/article-charts.json" label="Return of the S&P Composite index from November to April minus May to October, per decade and before and after 1950, 1872 to 2025" code=code_decades mcp="What was the average monthly change of the Shiller S&P Composite price from November to April, and from May to October, between January 1872 and December 1949?" %}

**From 1872 to 1949 the winter half returned 1.2% on average and the summer half 2.1%, so the winter had no edge at all.** That small summer lead could simply be chance, and the winter came out ahead in exactly half of those years. In the 1930s the summers were clearly the better half of the year.

After 1950 the winter led in every full decade up to the 2010s. Since 2020 the summer has led again, because in 2020 and in 2025 stocks had fallen by April and recovered over the summer. Six years are too few to call the pattern over.

Shiller's data gives nearly the same result after 1950 as the S&P 500's own prices, so the change around 1950 doesn't come from switching data. Bouman and Jacobsen saw the pattern in British data far back in time, but in the longest US data it starts around the middle of the 20th century. The data can't tell why it started then.

## After 2002 the Winter Still Led, by Too Little to Be Sure

The cleanest test of a published pattern is how it did in the data that came after it. Bouman and Jacobsen's sample ended in 1998 and their article appeared in November 2002, so the years from 2003 to 2025 all came after it. Twelve stock markets, from New York to Mumbai, have had those 23 years to show whether it holds:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-09-01", end_date="2025-12-31")

historical = toolkit.get_historical_data(period="monthly", enforce_source="YahooFinance")
returns = historical["Close"][indices].pct_change().loc["2002-11":"2025-12"]

# November to April (winters ending in 2003 to 2025) against May to October (2003 to 2025)
table = {}
for ticker in indices:
    r = returns[ticker]
    winter_months = (r.index.month >= 11) | (r.index.month <= 4)
    winter = r[winter_months]
    winter_year = np.where(winter.index.month >= 11, winter.index.year + 1, winter.index.year)
    winter_halves = ((1 + winter).groupby(winter_year).prod() - 1).loc[2003:2025]
    summer = r[~winter_months]
    summer_halves = ((1 + summer).groupby(summer.index.year).prod() - 1).loc[2003:2025]
    table[ticker] = {"November to April": winter_halves.mean(), "May to October": summer_halves.mean()}
table = pd.DataFrame(table).T
table["Gap"] = table["November to April"] - table["May to October"]
```
{% endcapture %}
{% include ft-chart.html id="sim-markets" src="/assets/data/article-charts.json" label="Average return from November to April and from May to October of twelve stock indices, 2003 to 2025" code=code_markets mcp="What were the monthly returns of the FTSE 100 ^FTSE, the DAX ^GDAXI, the CAC 40 ^FCHI and the Nikkei 225 ^N225 between November 2002 and December 2025, and how did the average November to April compare with May to October?" %}

**In 11 of the 12 markets the winter half beat the summer half, but in none of them by enough to rule out chance.** The typical lead was about 2.5 percentage points per half-year, and the S&P 500's was much smaller than over the whole period since 1950. Only India's Sensex did better in the summer.

That nearly all markets point the same way counts for less than it seems, because they rise and fall together: all twelve fell in the summers of 2008, 2011 and 2015. Even when the twelve are averaged together, the winter's lead is still small enough to be chance.

## The Summer Months Still Beat Cash

The saying tells you to go away, which means holding cash, so the summer also has to be compared with Treasury bills, the short-term loans to the US government that pay close to the interest rate of the day. Kenneth French's returns for the whole US market include dividends, so they show what a dollar that went away every May really earned:

{% capture code_strategy %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"]
month = factors.index.asfreq("M")
market = ((1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1).loc["1950-01":"2025-12"]
bills = ((1 + factors["RF"]).groupby(month).prod() - 1).loc["1950-01":"2025-12"]

# the market from November to April, Treasury bills from May to October
winter_months = (market.index.month >= 11) | (market.index.month <= 4)
sell_in_may = pd.Series(np.where(winter_months, market, bills), index=market.index)

# the same with a cost of 0.25% at each switch, in May and in November
switches = (market.index.month == 5) | (market.index.month == 11)
sell_in_may_after_costs = sell_in_may - np.where(switches, 0.0025, 0)

summary = {}
for name, returns in [("Held all year", market), ("Sell in May", sell_in_may), ("Sell in May after costs", sell_in_may_after_costs)]:
    growth = (1 + returns).cumprod()
    excess = returns - bills
    summary[name] = {
        "Return per year": growth.iloc[-1] ** (12 / len(returns)) - 1,
        "Volatility": returns.std() * np.sqrt(12),
        "Sharpe ratio": excess.mean() / excess.std() * np.sqrt(12),
        "Largest fall": (growth / growth.cummax() - 1).min(),
    }
summary = pd.DataFrame(summary).T
```
{% endcapture %}
{% include ft-chart.html id="sim-strategy" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market held all year or held from November to April with Treasury bills from May to October, and the fall of each below its earlier high, January 1950 to December 2025" code=code_strategy mcp="Using Kenneth French's US market return and one-month Treasury bill rate (daily, compounded to months), what was the compound return per year, volatility, Sharpe ratio and maximum drawdown of the market between January 1950 and December 2025, and of holding it only from November to April with Treasury bills from May to October?" %}

**From 1950 to 2025 the US market returned 11.6% a year when held all year, and 10.6% a year when swapped for Treasury bills every May.** That is because the summer half, with dividends, still earned about 3% on average, against about 2% for bills. Over 76 years that difference left the investor who went away every summer with about half as much money, and trading costs widen the gap a little more.

However, selling in May did carry less risk, as you would expect from half a year in cash. Its ups and downs were about a third smaller, and its worst fall from an earlier high was about 29% against 50% for holding the market. Measured against the risk it took, it even did a little better than the market. An investor would have to borrow to turn that into more money, and without borrowing still ends up with less.

Before 1950 the rule did even worse. From 1926 to 1949 its return per year was only about a third of that from holding the market, because in the 1930s the summers were the good half of the year.

[Edwin Maberly and Raylene Pierce](https://econjwatch.org/158){:target="_blank"} argued that the US result rested on two crashes, those of October 1987 and August 1998. With those two months set to zero the average summer half improves a little, but the winter's lead stays too large to be chance, so the pattern after 1950 doesn't rest on two crashes.

## What This Means for a Seasonal Allocation

Since 1950 the S&P 500 made most of its price gain from November to April, but the summer months still paid more than cash. Before 1950 the pattern was absent in the US data, and the markets tested after 2002 don't settle whether it is still there.

For how you split your money between shares and cash, the effect is mostly on risk. Moving to cash in the summer half cut the ups and downs by about a third and the worst fall by about two fifths, but it earned less than staying invested before and after 1950, and trading costs and taxes come on top.

The figure to watch is the average summer half of a broad index over the past ten years, compared with the return on bills. As long as the summer beats cash, going away costs money, however large the winter's lead is.

### Data and method

**Source:** the S&P 500 month-end prices from 1949 to December 2025 and those of eleven other stock indices from 2002 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. Robert Shiller's [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, January 1871 to December 2025. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are month-end price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. Shiller's prices are monthly averages of daily closes. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I compounded the monthly returns into half-years from November to April, labelled by the year in which April falls, and from May to October, and compared the averages with a t-value that allows for different variances; I call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. For the out-of-sample test I took the winters ending in 2003 to 2025 and the summers of the same years, and tested the average of the twelve markets per year as one series. For the strategy I compounded French's daily returns into months and held the market from November to April and bills from May to October, with switches at the month-end. The cost of 0.25% per switch is an assumption, not a measured cost.

**Limits:** 76 half-years per side in the US after 1950, and 23 per market after 2002, are not many, and the markets in the out-of-sample test move together. Index returns are before costs and taxes. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads index prices, Shiller's data and French's files directly ([economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Sven Bouman and Ben Jacobsen, [The Halloween Indicator, 'Sell in May and Go Away': Another Puzzle](https://doi.org/10.1257/000282802762024683){:target="_blank"} (American Economic Review, 2002). Ben Jacobsen and Cherry Zhang, [The Halloween Indicator, 'Sell in May and Go Away': Everywhere and All the Time](https://doi.org/10.2139/ssrn.2154873){:target="_blank"} (working paper, 2012). Edwin Maberly and Raylene Pierce, [Stock Market Efficiency Withstands another Challenge: Solving the 'Sell in May/Buy after Halloween' Puzzle](https://econjwatch.org/158){:target="_blank"} (Econ Journal Watch, 2004).

{% include ft-charts-script.html %}
