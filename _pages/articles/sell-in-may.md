---
title: "Sell in May and Go Away"
seo_title: "Sell in May and Go Away: The Halloween Effect Tested"
date: 2027-02-11 15:00:00 +0100
last_modified_at: 2027-02-11
permalink: /articles/sell-in-may
excerpt: "From 1950 to 2025 the S&P 500 rose 7.0% in the average November to April and 2.1% in the average May to October. Before 1950 there was no such gap, and selling in May still earned less than holding the market."
description: "Sell in May tested from 1872 to 2025: the S&P 500 rose 7.0% from November to April and 2.1% from May to October after 1950, with no gap before it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The old market saying holds up in US data from 1950, but not before it, and the evidence since 2002 is thin. Acting on it earned less than staying invested, because the summer months beat cash."
key_points:
  - "From 1950 to 2025 the S&P 500 rose 7.0% in the average November to April and 2.1% in the average May to October, a difference too large to be chance. From 1872 to 1949 the pattern was absent."
  - "After Bouman and Jacobsen published the pattern in 2002, November to April beat May to October in 11 of 12 stock markets from 2003 to 2025, by a median 2.5 percentage points per half-year, which could simply be chance."
  - "From 1950 to 2025 the US market returned 11.6% a year held all year and 10.6% when it was swapped for Treasury bills every May, before costs."
cover:
  image: /assets/images/articles/sell-in-may/cover.jpg
  alt: "Painting of a wheat harvest in summer, with workers cutting and binding sheaves and a group resting and eating under a pear tree, and a village and the sea in the distance."
  credit: "The Harvesters, Pieter Bruegel the Elder, 1565, public domain (Metropolitan Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder-_The_Harvesters_-_Google_Art_Project.jpg"
  position: "50% 70%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1950 to 2025 the S&P 500 rose 7.0% in the average half-year from November to April. In the average half-year from May to October it rose 2.1%. A dollar held in the index only in the winter months grew to $118 over those 76 years, and a dollar held only in the summer months to $3.44.

Does it pay to sell in May and go away? No, staying invested earned more, because the summer months still beat cash. The pattern itself is real in the US data from 1950, but it didn't exist before that. Since it was published in 2002 the winter half has led in 11 of 12 stock markets, by a margin that could simply be chance.

In theory stocks should on average earn more than cash in every part of the year, because investors want to be paid for the risk, and a pattern that everyone knows should disappear. The saying gets repeated every spring, and a pattern this consistent is easily mistaken for a strategy. The test covers the two halves of the calendar year only, before taxes. It doesn't say anything about other ways of timing the market. I use the month-end prices of the S&P 500 from 1950, Robert Shiller's monthly data from 1871, eleven other stock indices and Kenneth French's US market returns, all to December 2025.

## November to April Earned 7.0%, May to October 2.1%

The saying is old in London, and [Sven Bouman and Ben Jacobsen](https://doi.org/10.1257/000282802762024683){:target="_blank"} tested it in the American Economic Review of November 2002 under the name the Halloween indicator. In 37 stock markets from 1970 to 1998 they found returns from November to April higher than from May to October in 36, and in the United Kingdom they traced the effect back to 1694. The average price return of the S&P 500 in each calendar month, and in the second tab the value of a dollar held only in one half of the year:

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

**Over the 76 years from 1950 to 2025 the S&P 500 rose 7.0% in the average November to April and 2.1% in the average May to October.** The difference is too large to be chance, and the winter half beat the summer half that followed it in 72% of years. Of the six winter months only February is below the average month of 0.7%. Of the six summer months only July and October are above it, and September is the only month with a clear average loss.

Calendar patterns in a broad index are often too small to tell apart from chance. Here the winter return is more than three times the summer return, measured over 76 years of a large-company index. That is an average, and single years can go the other way. The best summer half since 1950 was that of 2025, with a gain of 22.8%.

## Before 1950 the Winter Had No Edge

A pattern found in data from 1970 should also show up in the years before it. Shiller's data of the S&P Composite index goes back to 1871. The winter return minus the summer return per decade, and in the second tab the averages before and after 1950:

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

**From 1872 to 1949 November to April returned 1.2% on average and May to October 2.1%.** The small summer lead could simply be chance, and the winter half came out ahead in exactly half of the 78 years. Only three of the eight decades before 1950 had a winter lead, and the 1930s had a summer lead of 9.6 percentage points.

Every full decade from the 1950s to the 2010s had a winter lead. The years from 2020 to 2025 have a summer lead again, of 3.9 percentage points, because of 2020 and 2025. In both years stocks had fallen by April and recovered over the summer. Six years are too few to call the pattern over.

Over the whole period after 1950 the same data gives 6.8% against 2.5%, close to the S&P 500's month-end prices, so the break doesn't come from Shiller's series. It does make it harder to see this as a permanent feature of markets. Bouman and Jacobsen saw it in the United Kingdom far back in time, but in the longest US data the pattern starts around the middle of the 20th century. The data can't tell why it started then.

## After 2002 the Winter Led in 11 of 12 Markets

The cleanest test of a published pattern is the data that came after it. Bouman and Jacobsen's sample ended in 1998 and the article appeared in November 2002, so the years from 2003 to 2025 are new to it. The average return from November to April and from May to October of twelve stock indices over those 23 years:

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

**In 11 of the 12 indices November to April beat May to October from 2003 to 2025, by a median 2.5 percentage points per half-year.** In the CAC 40 the winter half returned 5.6% on average and the summer half 0.0%. The S&P 500 had a much smaller gap than in its long history, at 5.8% against 4.3%. The one exception is India's Sensex, which rose 11.7% in the average summer half.

With 23 years per market, the gap in each of the twelve could simply be chance. That 11 of 12 point the same way counts for less than it seems, because these markets rise and fall together. For example, all twelve fell in the summers of 2008, 2011 and 2015. Taken together as one average, the gap is still small enough to be chance. One year also moves it a lot: in 2025 the summer half beat the winter half in 10 of the 12 markets, and without that year the median gap was 3.8 percentage points.

## Summer Months Beat Treasury Bills

The saying tells you to go away, which means holding cash, so the summer also has to be compared with Treasury bills. The value of a dollar in the US stock market held all year, and held from November to April with one-month Treasury bills in the other months, with dividends and interest reinvested, and in the second tab how far each fell below its earlier high:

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

**Held all year the US market returned 11.6% a year from 1950 to 2025, and swapped for Treasury bills every May 10.6%.** The summer half earned 3.3% on average with dividends, against 2.0% for bills. A dollar held all year ended at $4,142, and one that went away every summer at $2,185, about half as much. With a cost of 0.25% at each of the two switches a year, the return falls to 10.1%.

Next to that, the strategy carried far less risk, as you would expect from half a year in cash. Its volatility was 10.3% against 14.9% and its largest fall 29.4% against 50.2%. Its return above bills per unit of volatility, the Sharpe ratio, was higher too. But an investor who can't take on leverage still ends up with less money.

In the years before 1950 the strategy did even worse. From July 1926 to December 1949 the same rule returned 2.2% a year against 6.0% for holding the market, because in the 1930s the summers were the good half of the year.

As a sensitivity check I set the two months to zero that [Edwin Maberly and Raylene Pierce](https://econjwatch.org/158){:target="_blank"} argued carried the US result, the crash of October 1987 and the fall of August 1998. The average S&P 500 summer half then rises from 2.1% to 2.6%, still far below the winter's 7.0% and a gap too large to be chance. In the data from 1950 to 2025 the pattern therefore doesn't rest on two crashes.

## What This Means for a Seasonal Allocation

From 1950 to 2025 the S&P 500 earned most of its price gain from November to April, but the summer months still paid more than Treasury bills. Before 1950 the pattern was absent in the US data, and the markets tested after 2002 don't settle whether it is still there.

For an asset allocation the effect is mostly on risk. Moving to cash in the summer half cut volatility by about a third and the largest fall by about two fifths, but it earned less than staying invested both before and after 1950, and trading costs widened the difference. A seasonal tilt gives up the summer's lead over bills, 1.3 percentage points in the average year, and pays trading costs and taxes on top.

The series to watch is the average summer half of a broad index against the return on bills over a rolling ten years. As long as the summer beats cash, going away costs money, no matter how large the winter's lead is.

### Data and method

**Source:** the S&P 500 month-end prices from 1949 to December 2025 and those of eleven other stock indices from 2002 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. Robert Shiller's [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, January 1871 to December 2025. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are month-end price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. Shiller's prices are monthly averages of daily closes. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I compounded the monthly returns into half-years from November to April, labelled by the year in which April falls, and from May to October, and compared the averages with a t-value that allows for different variances; I call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. For the out-of-sample test I took the winters ending in 2003 to 2025 and the summers of the same years, and tested the average of the twelve markets per year as one series. For the strategy I compounded French's daily returns into months and held the market from November to April and bills from May to October, with switches at the month-end. The cost of 0.25% per switch is an assumption, not a measured cost.

**Limits:** 76 half-years per side in the US after 1950, and 23 per market after 2002, are not many, and the markets in the out-of-sample test move together. Index returns are before costs and taxes. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads index prices, Shiller's data and French's files directly ([economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Sven Bouman and Ben Jacobsen, [The Halloween Indicator, 'Sell in May and Go Away': Another Puzzle](https://doi.org/10.1257/000282802762024683){:target="_blank"} (American Economic Review, 2002). Ben Jacobsen and Cherry Zhang, [The Halloween Indicator, 'Sell in May and Go Away': Everywhere and All the Time](https://doi.org/10.2139/ssrn.2154873){:target="_blank"} (working paper, 2012). Edwin Maberly and Raylene Pierce, [Stock Market Efficiency Withstands another Challenge: Solving the 'Sell in May/Buy after Halloween' Puzzle](https://econjwatch.org/158){:target="_blank"} (Econ Journal Watch, 2004).

{% include ft-charts-script.html %}
