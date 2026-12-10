---
title: "US Stock Market Returns Since 1871: $1 Became $35,812"
seo_title: "US Stock Market Returns History: 1871 to 2024 After Inflation"
date: 2028-01-04 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/us-stock-market-returns-since-1871
excerpt: "One dollar in US shares in January 1871 had the buying power of $35,812 by December 2024, or 7.1% a year after inflation. Without dividends it was $53, and the longest wait for a new high took 153 months."
description: "US stock market returns history from 1871 to 2024: 7.1% a year after inflation with dividends, 2.6% without, 20-year returns from -0.2% to 13.6% and waits of up to 153 months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "Over 154 years US shares returned about 7% a year after inflation. Most of that came from dividends, and there were stretches of more than a decade in which an investor got nothing at all."
key_points:
  - "One dollar invested in US shares in January 1871 had the buying power of $35,812 in December 2024 with dividends reinvested, which is 7.1% a year after inflation. Without the dividends it was $53, or 2.6% a year."
  - "The return per year over 20 years ran from -0.2%, in the 20 years to June 1921, to 13.6%, in the 20 years to April 2000, with a median of 6.8%."
  - "The longest wait for a new high after inflation lasted 153 months, from August 2000 to May 2013, and in 47 of the 153 calendar years the return was negative."
cover:
  image: /assets/images/articles/us-stock-market-returns-since-1871/cover.jpg
  alt: "Black and white photograph of a crowd of men in dark suits and bowler hats trading shares in the open air on Broad Street in New York in 1902, between horse-drawn carriages and tall stone office buildings."
  credit: "The Curb Market, Broad Street, New York, 1902, Benjamin J. Falk, public domain (Library of Congress, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Curb_Market,_Broad_St_LCCN2007661233.tif"
  position: "50% 60%"
  creator: "Benjamin J. Falk"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put into US shares in January 1871, with every dividend reinvested, had the buying power of $35,812 in December 2024. The same dollar without the dividends had the buying power of $53.

What did US shares return over the long run, and how long could an investor go without any return at all? With dividends reinvested the answer is 7.1% a year after inflation over 154 years, but that average hides five waits of more than seven years for a new high, the longest of them 153 months. A long-run average is what most return assumptions for shares are built on, so it matters how much of it came from dividends, how far 20-year periods lay apart and what the price paid at the start did to the result. I follow the S&P Composite index in Robert Shiller's monthly US stock market data, from January 1871 to December 2024.

## One Dollar Became $35,812 After Inflation

The index stood at 4.44 in January 1871 and at 6,010.91 in December 2024. Consumer prices rose 25.3 times over the same period, so the return that counts is the one after inflation, and it has to include the dividends, which the index leaves out. One dollar of January 1871 with dividends reinvested and without, both after consumer prices, and in the second tab the return of every calendar year:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["Price", "Consumer Price Index", "Real Price", "Real Total Return Price"]].astype(float)

# one dollar of January 1871 after consumer prices, with dividends reinvested and without
dollar = shiller[["Real Total Return Price", "Real Price"]] / shiller[["Real Total Return Price", "Real Price"]].iloc[0]
years = (len(dollar) - 1) / 12
return_per_year = dollar.iloc[-1] ** (1 / years) - 1

# the return of each calendar year, December to December, with its rank among all years
econometrics = Econometrics(data=shiller["Real Total Return Price"].rename("Real total return"), start_date="1871-01-01", end_date="2024-12-31")

calendar_years = econometrics.get_window_change_by_year(from_month=12, to_month=12, column="Level")
calendar_years = calendar_years["Real total return"].loc["1872":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="ret-dollar" src="/assets/data/article-charts.json" label="One dollar invested in US shares in January 1871, after consumer prices, with dividends reinvested and without, and the return per calendar year" code=code_dollar mcp="Using Robert Shiller's US stock market data, what were the real price and the real total return price of the S&P Composite index in January 1871 and in December 2024, and how many times did each of them grow?" %}

**With dividends reinvested the dollar grew 35,812 times after inflation, which is 7.1% a year.** Without the dividends it grew 53 times, or 2.6% a year. The two lines in the chart start at the same point and end a factor of 670 apart, and the whole difference is the dividends and what they earned after being reinvested.

The 7.1% is an average that few single years came close to. Of the 153 calendar years from 1872 to 2024, 47 ended with a loss after inflation. The worst was 2008, with a loss of 39.3%, and the best was 1933, with a gain of 53.2%.

## Dividends Supplied 4.3 of the 7.1 Percentage Points

The return on a share has three parts: the dividend that is paid out, the growth of the earnings, and the change in what investors pay for a dollar of those earnings, the price-to-earnings ratio. The dividend yield, the earnings and dividends after inflation, and the price-to-earnings ratio on the earnings of the past twelve months:

{% capture code_parts %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["Price", "Dividend", "Real Price", "Real Dividend", "Real Earnings", "Real Total Return Price", "P/E"]].astype(float)
shiller.index = shiller.index.astype(str)
years = (len(shiller) - 1) / 12

dividend_yield = shiller["Dividend"] / shiller["Price"]
yield_per_period = {period: dividend_yield.loc[period[0] : period[1]].mean() for period in [("1871-01", "1949-12"), ("1950-01", "1989-12"), ("1990-01", "2024-12")]}

# earnings and dividends per share after consumer prices, January 1871 = 1
income = shiller[["Real Earnings", "Real Dividend"]] / shiller[["Real Earnings", "Real Dividend"]].iloc[0]

# the parts of the return per year
total = (shiller["Real Total Return Price"].iloc[-1] / shiller["Real Total Return Price"].iloc[0]) ** (1 / years) - 1
price = (shiller["Real Price"].iloc[-1] / shiller["Real Price"].iloc[0]) ** (1 / years) - 1
dividends = (1 + total) / (1 + price) - 1
earnings_growth = income["Real Earnings"].iloc[-1] ** (1 / years) - 1
valuation_change = (shiller["P/E"].iloc[-1] / shiller["P/E"].iloc[0]) ** (1 / years) - 1


# the same split before and after December 1949
def per_year(column, start, end):
    span = (int(end[:4]) - int(start[:4])) + (int(end[5:]) - int(start[5:])) / 12
    return (shiller[column].loc[end] / shiller[column].loc[start]) ** (1 / span) - 1


before_1950 = {column: per_year(column, "1871-01", "1949-12") for column in ["Real Total Return Price", "Real Price"]}
after_1950 = {column: per_year(column, "1949-12", "2024-12") for column in ["Real Total Return Price", "Real Price"]}
```
{% endcapture %}
{% include ft-chart.html id="ret-parts" src="/assets/data/article-charts.json" label="Dividend yield, real earnings and dividends, and the price-to-earnings ratio of the S&P Composite index, 1871 to 2024" code=code_parts mcp="Using Robert Shiller's US stock market data, what were the dividend, the price, the real earnings and the price-to-earnings ratio of the S&P Composite index in January 1871, December 1949 and December 2024, and what was the dividend yield in each of those months?" %}

**Of the 7.1% a year, 4.3 percentage points came from dividends and 2.6 from the price.** The two compound, which is why they add up to a little less than the total.

The price part splits further. Earnings per share grew 2.0% a year after inflation, and the price-to-earnings ratio rose to 28.6 from 11.1, which added 0.6% a year. Over 154 years the change in valuation was the smallest of the three parts, although it decided most of what happened within any 20 of them.

The split was not the same throughout. From January 1871 to December 1949 shares returned 6.4% a year after inflation, and the price supplied 0.9 percentage points of that. From December 1949 to December 2024 the return was 7.8% a year and the price supplied 4.5 percentage points.

The dividend yield averaged 5.3% in the first period and 2.0% between 1990 and 2024. From the 1980s companies returned more of their cash by buying back their own shares, and that shows up in the price instead of in the dividend. The data shows the shift from dividend to price, and that buybacks explain it is my reading.

## The Longest Wait for a New High Was 153 Months

A return of 7.1% a year doubles buying power in about ten years, and yet there were decades without any gain. A drawdown, the distance of a price to its highest earlier level, shows how deep the falls were and how long they lasted, which is [what volatility leaves out of a fall that runs over years](/articles/risk-exposure-major-indices). The index after inflation against its highest earlier level, with dividends reinvested and without:

{% capture code_below %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
consumer_prices = shiller["Consumer Price Index"].astype(float)
consumer_prices.index = consumer_prices.index.astype(str)
shiller = shiller[["Real Total Return Price", "Real Price"]].astype(float)
shiller.index = shiller.index.astype(str)

# the change in consumer prices during two of the waits
prices_1929_to_1933 = consumer_prices.loc["1933-03"] / consumer_prices.loc["1929-09"] - 1
prices_1973_to_1985 = consumer_prices.loc["1985-01"] / consumer_prices.loc["1973-01"]

# the distance to the highest earlier level
below_the_high = shiller / shiller.cummax() - 1
share_of_months_below = (below_the_high < 0).mean()
share_more_than_a_fifth_below = (below_the_high < -0.2).mean()


# every stretch below an earlier high: the high, the month it was passed, the months between and the deepest point
def waits(column):
    stretches, high = [], None
    for position, (month, distance) in enumerate(below_the_high[column].items()):
        if distance < 0 and high is None:
            high = shiller.index[position - 1]
        if distance == 0 and high is not None:
            stretch = below_the_high[column].loc[high:month]
            stretches.append((high, month, len(stretch) - 1, stretch.min(), stretch.idxmin()))
            high = None
    return sorted(stretches, key=lambda stretch: -stretch[2])


longest_with_dividends = waits("Real Total Return Price")[:5]
longest_price_only = waits("Real Price")[:5]
```
{% endcapture %}
{% include ft-chart.html id="ret-below" src="/assets/data/article-charts.json" label="Distance of US shares after consumer prices to their highest earlier level, with dividends reinvested and without, 1871 to 2024" code=code_below mcp="Using Robert Shiller's US stock market data, in which month between 1871 and 2024 was the real total return price of the S&P Composite index furthest below its highest earlier level, how far below was it, and in which month did it pass that earlier level again?" %}

**The longest wait ran from August 2000 to May 2013: 153 months in which an investor who reinvested every dividend had less buying power than at the start.** At the lowest point, in March 2009, the loss was 51.8%. The wait from January 1973 to January 1985 lasted 144 months and went 50.1% deep, and that one was mostly inflation, because consumer prices more than doubled in those twelve years.

The deepest fall was a shorter one. In June 1932 shares stood 76.8% below their high of September 1929, and by November 1936 the loss was made up, after 86 months. That only holds with dividends reinvested, and it was helped by consumer prices that fell 27% between September 1929 and March 1933. On price alone, after inflation, the level of September 1929 was not passed until November 1958, which is 350 months later.

Over the whole period shares were below an earlier high in 75.9% of all months, and more than 20% below it in 26.4% of them. An investor was under water three months out of four.

## Over 20 Years the Return Ran From -0.2% to 13.6% a Year

The question for a pension saver is what a period of 20 years gave, and the data holds 1,608 of them, one ending in every month from January 1891. The return per year after inflation over the 20 years to each month, with periods of 10 and 30 years in the other tabs:

{% capture code_rolling %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
with_dividends = shiller["Real Total Return Price"].astype(float)
with_dividends.index = with_dividends.index.astype(str)

# the return per year over the 10, 20 and 30 years that end in each month
rolling = {}
for years in [10, 20, 30]:
    rolling[years] = ((with_dividends / with_dividends.shift(12 * years)) ** (1 / years) - 1).dropna()

lowest = {years: (returns.idxmin(), returns.min()) for years, returns in rolling.items()}
highest = {years: (returns.idxmax(), returns.max()) for years, returns in rolling.items()}
median = {years: returns.median() for years, returns in rolling.items()}
periods_with_a_loss = {years: (int((returns < 0).sum()), len(returns)) for years, returns in rolling.items()}

# what one dollar became over the worst, the median and the best 20 years
dollar_after_20_years = [(1 + rate) ** 20 for rate in (rolling[20].min(), rolling[20].median(), rolling[20].max())]
```
{% endcapture %}
{% include ft-chart.html id="ret-rolling" src="/assets/data/article-charts.json" label="Return per year after consumer prices of US shares with dividends reinvested over periods of 10, 20 and 30 years, to December 2024" code=code_rolling mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in June 1901, June 1921, April 1980 and April 2000, and what return per year does that give over each of those two periods of 20 years?" %}

**The return over 20 years ran from -0.2% a year, in the 20 years to June 1921, to 13.6% a year, in the 20 years to April 2000.** In money, the worst 20 years turned a dollar into 96 cents of buying power and the best into $12.84.

The median was 6.8% a year, which makes $3.72 out of a dollar. The 20 years to March 1982 gave 0.3% a year, so the low of 1921 was not a one-off from a distant century.

Only one of the 1,608 periods of 20 years ended with a loss, but that says less than it seems to. Periods that end a month apart share almost all of their months, so the 1,608 are closer to seven or eight separate observations than to a large sample.

The other tabs show how much the length matters. Over ten years, 193 of the 1,728 periods ended with a loss, which is 11.2%, and the worst lost 5.9% a year to March 2009. Over 30 years none did, and the lowest return was 1.9% a year, in the 30 years to June 1932.

## The Cheapest Fifth of Starting Points Returned 9.5%, the Dearest 4.0%

Where a 20-year period ended up had a lot to do with the price paid at its start. The measure for that is the cyclically adjusted price-to-earnings ratio, or CAPE, which John Campbell and Robert Shiller introduced: the price divided by the average earnings of the past ten years, both after inflation, so that one good or bad year of earnings does not move it. CAPE in every month, and in the second tab the return over the 20 years that followed:

{% capture code_cape %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["CAPE", "Real Total Return Price"]].astype(float)
shiller.index = shiller.index.astype(str)

cape = shiller["CAPE"].dropna()

# the return per year over the 20 years that start in each month
next_20_years = ((shiller["Real Total Return Price"].shift(-240) / shiller["Real Total Return Price"]) ** (1 / 20) - 1).dropna()
after_lows_and_highs = next_20_years.loc[["1901-06", "1920-12", "1929-09", "1966-01", "1980-04"]]
months_above_average = (cape.loc["1990-01":] > cape.mean()).sum()

# the starting months in five groups of equal size, from the lowest CAPE to the highest
pairs = pd.DataFrame({"CAPE": cape, "Next 20 years": next_20_years}).dropna()
pairs["Fifth"] = pd.qcut(pairs["CAPE"], 5, labels=False) + 1
fifths = pairs.groupby("Fifth").agg(lowest_cape=("CAPE", "min"), highest_cape=("CAPE", "max"), average=("Next 20 years", "mean"), worst=("Next 20 years", "min"), best=("Next 20 years", "max"))

correlation = pairs["CAPE"].corr(pairs["Next 20 years"])
```
{% endcapture %}
{% include ft-chart.html id="ret-cape" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio of US shares, 1881 to 2024, and the return per year over the 20 years from each month" code=code_cape mcp="Using Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite index in December of every tenth year from 1890 to 2020, and in which months between 1881 and 2024 was it at its highest and at its lowest?" %}

CAPE averaged 17.5 between January 1881 and December 2024. It was lowest in December 1920, at 4.8, and highest in December 1999, at 44.2.

The two tabs are close to mirror images. The low of December 1920 was followed by 20 years of 9.6% a year and the lows of the early 1980s by up to 13.6%, while the highs of June 1901, September 1929 and January 1966 were each followed by 20 years of less than 2% a year.

**In the fifth of starting months with the lowest CAPE, below 10.8, the next 20 years returned 9.5% a year on average. In the fifth with the highest, above 20.2, they returned 4.0%.** The worst result from a cheap start was 4.9% a year, which is more than the average from a dear one.

The link is loose enough to be of little use for timing. The 20-year returns after a CAPE above 20.2 ran from -0.2% to 7.9% a year, and CAPE was above its own long-run average in 398 of the 420 months from 1990 to 2024 without a long period of loss following each time. It also rests on one country. The United States came out of the twentieth century as the largest stock market in the world, and markets that were closed or wiped out by war and revolution do not have a series like this one. A long-run return taken from the US is therefore a figure from a market that did well, and it may be too high as an expectation for another market or another century.

## Then and Now: The Record Valuation of 1999 Gave 3.8% a Year

The highest CAPE in the data, the 44.2 of December 1999, has its 20 years behind it. Shares after inflation, with dividends reinvested, in the 240 months after their high of August 2000, next to the same months after the highs of September 1929 and January 1973:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["CAPE", "Real Earnings", "Real Total Return Price"]].astype(float)
shiller.index = shiller.index.astype(str)
months = list(shiller.index)

# the 240 months after three highs, high = 100
after = {}
for high in ["1929-09", "1973-01", "2000-08"]:
    position = months.index(high)
    after[high] = (shiller["Real Total Return Price"].iloc[position : position + 241] / shiller["Real Total Return Price"].loc[high] * 100).to_numpy()
after = pd.DataFrame(after)

# CAPE and real earnings over the second ten years after each high
second_ten_years = {high: shiller.loc[[start, end], ["CAPE", "Real Earnings"]] for high, start, end in [("1929-09", "1939-09", "1949-09"), ("1973-01", "1983-01", "1993-01"), ("2000-08", "2010-08", "2020-08")]}

# the 20 years from the record CAPE of December 1999
cape_1999 = shiller["CAPE"].loc["1999-12"]
return_from_1999 = (shiller["Real Total Return Price"].loc["2019-12"] / shiller["Real Total Return Price"].loc["1999-12"]) ** (1 / 20) - 1

# the months before December 2024 with a higher CAPE than that month
cape_2024 = shiller["CAPE"].loc["2024-12"]
higher_before = shiller["CAPE"].loc[:"2024-11"][shiller["CAPE"].loc[:"2024-11"] > cape_2024]
```
{% endcapture %}
{% include ft-chart.html id="ret-then-now" src="/assets/data/article-charts.json" label="US shares after consumer prices with dividends reinvested in the 240 months after the highs of September 1929, January 1973 and August 2000" code=code_then_now mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in December 1999 and December 2019, what return per year does that give, and what was the CAPE in December 1999?" %}

**From December 1999 to December 2019 shares returned 3.8% a year after inflation, against a median of 6.8% for all periods of 20 years.** That is close to the 4.0% that the dearest fifth of starting points gave on average, from a valuation that had no precedent.

The road there was the longest wait in the data. Ten years after the high of August 2000 an investor had 69.7 for every 100 put in, lower than at the same point after 1929 (86.7) or 1973 (84.2).

After 20 years the three look very different. The high of 2000 had grown to 222.6 and that of 1973 to 248.9, while the high of 1929 stood at 108.6, a gain of 0.4% a year. The second ten years made up for the first after 1973 and after 2000, and both times the valuation did most of the work.

CAPE rose to 20.3 from 8.8 between January 1983 and January 1993, and to 31.2 from 19.8 between August 2010 and August 2020. After 1929 it went the other way. Earnings after inflation grew 74% between September 1939 and September 1949, and CAPE fell to 9.9 from 16.5.

The series to watch are the ones this article split the return into: the dividend yield, the growth of earnings after inflation, and CAPE as the measure of what is paid for them. The data ends in December 2024 with a CAPE of 37.7, a level that only 28 earlier months exceeded, all of them between July 1998 and November 2000 or in the second half of 2021. On the record of 154 years, a start at such a level has gone together with 20-year returns below the long-run 7.1%, with a wide range around that, and one history of one country cannot narrow it.


### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2024: the price, dividend and earnings of the S&P Composite index, the consumer price index, the real price, the real total return price, the price-to-earnings ratio and the cyclically adjusted price-to-earnings ratio (from January 1881).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month. The real total return price reinvests one twelfth of the yearly dividend each month and divides by consumer prices. Dividends and earnings are sums over twelve months.

**What I did to it:** I set the real price and the real total return price to 1 in January 1871 and turned growth over a period into a return per year with the number of months divided by twelve. The part of the return that came from dividends is the return with dividends divided by the return on price alone, and the price part is split into the growth of real earnings and the change in the price-to-earnings ratio. The return of a calendar year runs from December to December. A wait is counted from the month of a high to the first month above it. The fifths of CAPE are five groups of equal size over the 1,488 starting months from January 1881 to December 2004.

**Limits:** nobody could buy this index for most of the period. The returns carry no costs and no taxes, and the first index fund for private investors dates from the 1970s. Before 1926 the index covers fewer companies and was put together afterwards by the Cowles Commission. Monthly averages make falls smaller and waits a little shorter than daily closes would. It is the history of one market, and of the one that grew into the largest.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Shiller's [data page](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, which describes how the series are built and is the source of every number here. Elroy Dimson, Paul Marsh and Mike Staunton, [Triumph of the Optimists](https://press.princeton.edu/books/hardcover/9780691091945/triumph-of-the-optimists){:target="_blank"} (Princeton University Press, 2002), for a century of returns in sixteen countries next to the United States.

{% include ft-charts-script.html %}
