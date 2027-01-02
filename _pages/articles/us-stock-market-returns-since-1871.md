---
title: "US Stock Market Returns Since 1871: $1 Became $35,812"
seo_title: "US Stock Market Returns History: 1871 to 2024 After Inflation"
date: 2030-06-25 15:00:00 +0200
last_modified_at: 2029-01-16
permalink: /articles/us-stock-market-returns-since-1871
excerpt: "What a dollar put into American shares in 1871 became after inflation, where most of that return came from, and how long investors sometimes had to wait for it."
description: "US stock market returns history from 1871 to 2024: 7.1% a year after inflation with dividends, 2.6% without, 20-year returns from -0.2% to 13.6% and waits of up to 153 months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "The century and a half after 1871 brought the American stock market a depression, two world wars, years of high inflation and two bubbles. Through all of it, a patient investor kept a dollar in shares."
cover:
  image: /assets/images/articles/us-stock-market-returns-since-1871/cover.jpg
  alt: "Black and white photograph of a crowd of men in dark suits and bowler hats trading shares in the open air on Broad Street in New York in 1902, between horse-drawn carriages and tall stone office buildings."
  credit: "The Curb Market, Broad Street, New York, 1902, Benjamin J. Falk, public domain (Library of Congress, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Curb_Market,_Broad_St_LCCN2007661233.tif"
  position: "50% 60%"
  creator: "Benjamin J. Falk"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1871 the United States was six years past the end of its Civil War, and most of the shares traded in New York were those of railroads. Over the century and a half that followed, that market grew into the largest stock market in the world.

What happened to someone who put a dollar into American shares at the start and never took it out, and what was it like to hold on along the way? Robert Shiller of Yale keeps a monthly record of the US stock market back to 1871, with prices, dividends, profits and consumer prices, and I follow it here to December 2024.

## A Dollar Put Away in 1871

The price of the index leaves out two things that matter to an investor. Prices in the shops rose a great deal over these years, so what counts is buying power. Companies also paid out part of their profits as dividends, which could be put back into shares. What one dollar of January 1871 became after inflation, with dividends reinvested and without:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller_to_2025 = economics.get_shiller_stock_market_data()
shiller_to_2025 = shiller_to_2025[["Price", "Consumer Price Index", "Real Price", "Real Total Return Price"]].astype(float)

# one dollar of January 1871 after consumer prices, with dividends reinvested and without, to December 2025
dollar_to_2025 = shiller_to_2025[["Real Total Return Price", "Real Price"]] / shiller_to_2025[["Real Total Return Price", "Real Price"]].iloc[0]
return_per_year_to_2025 = dollar_to_2025.iloc[-1] ** (1 / ((len(dollar_to_2025) - 1) / 12)) - 1

# the same to December 2024, the first tab
shiller = shiller_to_2025.loc[:"2024-12"]
dollar = dollar_to_2025.loc[:"2024-12"]
years = (len(dollar) - 1) / 12
return_per_year = dollar.iloc[-1] ** (1 / years) - 1

# the return of each calendar year, December to December, with its rank among all years
econometrics = Econometrics(data=shiller["Real Total Return Price"].rename("Real total return"), start_date="1871-01-01", end_date="2024-12-31")

calendar_years = econometrics.get_window_change_by_year(from_month=12, to_month=12, column="Level")
calendar_years = calendar_years["Real total return"].loc["1872":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="ret-dollar" src="/assets/data/article-charts.json" label="One dollar invested in US shares in January 1871, after consumer prices, with dividends reinvested and without, to December 2024 and to December 2025, and the return per calendar year" code=code_dollar mcp="Using Robert Shiller's US stock market data, what were the real price and the real total return price of the S&P Composite index in January 1871, December 2024 and December 2025, and how many times did each of them grow?" %}

**With every dividend reinvested, the dollar grew to about $36,000 of the same buying power.**

That comes down to about 7% a year after inflation. On the price alone the dollar did far less, and the whole gap is the dividends and what they earned once reinvested.

Few single years looked like that average. Almost one year in three ended with a loss after inflation. The worst was 2008, in the middle of the financial crisis,[^crisis] and the best was 1933, when shares came back from the bottom of the Great Depression.

Shares had a good year in 2025 as well, gaining about an eighth after inflation. In December 2025 the dollar of 1871 had the buying power of about $40,000, which kept the return over the whole period at about 7% a year.

## Dividends Did Most of the Work

A share makes money for its owner in three ways. The company pays out a dividend, its profits grow, and investors may become willing to pay more for each dollar of those profits, which is what the price-to-earnings ratio measures. The dividend yield, earnings and dividends after inflation, and the price-to-earnings ratio:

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

**Well over half of the return came from the dividends.**

For most of the first eighty years a share paid out about a twentieth of its price every year. Profits per share grew more slowly than many would guess, about 2% a year after inflation. Next to that, what investors paid for those profits rose over the whole period, but slowly enough to be the smallest of the three parts. Over a stretch of twenty years, though, it was often the part that decided the outcome.

From the 1950s the dividend yield, the dividend as a share of the price, fell. Between 1990 and 2024 it was less than half of what it had been before 1950. Companies kept handing cash back to their shareholders. From the 1980s they did more of it by buying back their own shares, which lifts the price instead of paying a dividend. The data shows the shift from dividends to price. That buybacks explain it is my reading.

## Years Under Water

At about 7% a year, buying power doubles roughly every ten years, but investors did not get it in a straight line. A drawdown is how far shares stand below their highest earlier level. It shows how deep the falls went and how long it took to get back, which is [what volatility leaves out of a fall that runs over years](/articles/risk-exposure-major-indices-finance-toolkit). Shares after inflation against their highest earlier level, with dividends reinvested and on price alone:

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

**The longest wait for a new high started at the top of the internet bubble in 2000 and lasted more than twelve years.**

Shares fell when the bubble in technology companies burst, recovered part of the way and fell again in the financial crisis. At the low in the spring of 2009 an investor who had bought at the top and reinvested every dividend had lost about half of their buying power, and it took until 2013 to win it back.

The deepest fall came earlier. In the 1920s Americans bought shares with borrowed money on a large scale, and prices soared until they broke in October 1929.[^crash] By the summer of 1932, in the depths of the Great Depression, shares stood about three quarters below their high. Prices in the shops fell sharply in those years too, so with the dividends reinvested an investor had their old buying power back by late 1936. On the price alone the high of 1929 was not passed again until 1958.

The wait that started in 1973 had a different cause. That autumn Arab oil producers stopped selling oil to the United States and the price of oil shot up, in the middle of a long period of high inflation that only ended in the early 1980s.[^inflation] Share prices in dollars fell less than in 1929, but consumer prices rose so fast that it was 1985 before shares made up the lost buying power.

## What Twenty Years of Saving Gave

For someone saving for a pension the question is what a stretch of twenty years delivered, and the data has one such stretch ending in every month from 1891. The return per year after inflation over the 20 years to each month, and over 10 and 30 years:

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

**Twenty years in shares usually came close to the long-run average, and the worst stretches gave almost nothing.**

The worst 20 years ended in 1921. They included the First World War. Consumer prices roughly doubled during the war and just after it, and a dollar put in at the start was worth a little less at the end. The best 20 years ended in the spring of 2000, at the top of the internet bubble, and turned a dollar into almost thirteen. Something close to the worst happened again in the 20 years to 1982, which ran through the inflation of the 1970s and gave next to nothing.

Only one of all these stretches ended with a loss, which sounds more reassuring than it is. Stretches that end a month apart share almost all of their months, so the data holds only seven or eight truly separate ones.

The length matters a great deal. Over ten years about one stretch in nine lost money after inflation, the worst of them the ten years to the spring of 2009. Over 30 years none did.

## The Price Paid at the Start

How a 20-year stretch turned out had a lot to do with how expensive shares were when it started. John Campbell and Robert Shiller measured that with the cyclically adjusted price-to-earnings ratio, or CAPE: the price divided by the average profit of the past ten years, both after inflation, so that one very good or very bad year does not move it. The ratio in every month, and what the 20 years from each month returned:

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

**Investors who started when shares were cheap earned more than twice as much a year over the next 20 years as those who started when they were dear.**

The two tabs are close to mirror images: where the ratio was low, the return that followed was usually high. Shares were cheapest at the end of 1920, after the slump that followed the war, and the twenty years after that were good ones. They were dearest at the end of 1999. Three years before that, the chairman of the Federal Reserve, Alan Greenspan, had asked in a speech how anyone could know when "irrational exuberance has unduly escalated asset values".[^greenspan] Shares kept rising for three more years.

CAPE is a poor tool for timing all the same. Even from the dearest starting points most 20-year stretches still made money, and CAPE was above its long-run average almost without a break from 1990 to 2024. A long loss did not follow every time.

The whole record deserves some care as well. The United States came out of the twentieth century with the largest stock market in the world, and markets that were closed or wiped out by war and revolution have no series like this one.[^dimson] A long-run return taken from the US is a figure from a market that did well, and it may be too high as an expectation for another country or another century.

## Then and Now: The Record of 1999 Gave Half the Average

The dearest start in the data, the end of 1999, has a full twenty years behind it. Shares after inflation with dividends reinvested in the 20 years after their highs of 1929, 1973 and 2000:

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

**From the end of 1999 shares returned about 4% a year after inflation, close to what the dearest starting points gave on average.**

It was a rough road. Ten years after the top of 2000 an investor had lost almost a third of their buying power, more than at the same point after 1929 or 1973. In the second ten years investors became willing to pay more for each dollar of profit again, as they had in the 1980s after the high of 1973, and that made up the loss and more. After 1929 it went the other way. Profits grew strongly during and after the Second World War, but investors paid less and less for them, and twenty years after the crash shares were barely higher than at the top.

The series to watch are the ones the return splits into: the dividend yield, the growth of profits after inflation, and CAPE for what investors pay for them. At the end of 2024 CAPE stood close to 38, a level reached before only in the bubble of the late 1990s and briefly in 2021. Over 154 years of one country's history, a start that dear has gone together with 20-year returns below the long-run average, with a wide range around that.

[^crisis]: [Federal Reserve History, The Great Recession and its aftermath](https://www.federalreservehistory.org/essays/great-recession-of-200709){:target="_blank"}
[^crash]: [Federal Reserve History, Stock Market Crash of 1929](https://www.federalreservehistory.org/essays/stock-market-crash-of-1929){:target="_blank"}
[^inflation]: [Federal Reserve History, The Great Inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}
[^greenspan]: [Alan Greenspan, The Challenge of Central Banking in a Democratic Society, 5 December 1996](https://www.federalreserve.gov/boarddocs/speeches/1996/19961205.htm){:target="_blank"}
[^dimson]: [Dimson, Marsh and Staunton, Triumph of the Optimists, Princeton University Press, 2002](https://press.princeton.edu/books/hardcover/9780691091945/triumph-of-the-optimists){:target="_blank"}

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2024, and to December 2025 for the second tab of the first chart: the price, dividend and earnings of the S&P Composite index, the consumer price index, the real price, the real total return price, the price-to-earnings ratio and the cyclically adjusted price-to-earnings ratio (from January 1881).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month. The real total return price reinvests one twelfth of the yearly dividend each month and divides by consumer prices. Dividends and earnings are sums over twelve months.

**What I did to it:** I set the real price and the real total return price to 1 in January 1871 and turned growth over a period into a return per year with the number of months divided by twelve. The part of the return that came from dividends is the return with dividends divided by the return on price alone, and the price part is split into the growth of real earnings and the change in the price-to-earnings ratio. The return of a calendar year runs from December to December. A wait is counted from the month of a high to the first month above it. The fifths of CAPE are five groups of equal size over the 1,488 starting months from January 1881 to December 2004.

**Limits:** nobody could buy this index for most of the period. The returns carry no costs and no taxes, and the first index fund for private investors dates from the 1970s. Before 1926 the index covers fewer companies and was put together afterwards by the Cowles Commission. Monthly averages make falls smaller and waits a little shorter than daily closes would. It is the history of one market, and of the one that grew into the largest.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Shiller's [data page](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, which describes how the series are built and is the source of every number here. Elroy Dimson, Paul Marsh and Mike Staunton, [Triumph of the Optimists](https://press.princeton.edu/books/hardcover/9780691091945/triumph-of-the-optimists){:target="_blank"} (Princeton University Press, 2002), for a century of returns in sixteen countries next to the United States.

{% include ft-charts-script.html %}
