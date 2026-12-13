---
title: "Dot-Com Bubble Explained: The Nasdaq's 78% Fall"
date: 2027-05-25 15:00:00 +0200
last_modified_at: 2027-05-25
permalink: /articles/dot-com-bubble-2000
excerpt: "Between 10 March 1995 and 10 March 2000 the Nasdaq Composite rose 6.3 times. By 9 October 2002 it had lost 77.9%, and the next record came on 23 April 2015."
description: "The dot-com bubble explained with daily data: the Nasdaq rose 6.3 times in five years, lost 77.9% in 647 trading days and needed 15 years for a new record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the late 1990s investors paid more for a dollar of earnings than in 1929. The fall that followed took two and a half years, and the way back took fifteen."
key_points:
  - "The Nasdaq Composite closed at a record 5,048.62 on 10 March 2000, 6.3 times its level of five years earlier. On 9 October 2002 it closed at 1,114.11, which is 77.9% lower."
  - "In December 1999 the S&P 500 cost 44.2 times its average earnings of the previous ten years, against a record of 32.6 before the 1990s and an average of 14.8 between 1881 and 1994."
  - "The next record close came on 23 April 2015, 3,802 trading days after the old one. After the record of November 2021 a fall of 36.4% was made good in 570 trading days, with earnings that held up."
cover:
  image: /assets/images/articles/dot-com-bubble-2000/cover.jpg
  alt: "Aerial photograph of Silicon Valley: rows of low office buildings and car parks along a motorway in north San Jose, with the towers of the city centre and a range of hills behind them."
  credit: "Silicon Valley, facing southward towards downtown San Jose, 1 June 2014, Coolcaesar, CC BY-SA 3.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Silicon_Valley,_facing_southward_towards_Downtown_San_Jose,_2014.jpg"
  position: "50% 60%"
  creator: "Coolcaesar"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On 10 March 2000 the Nasdaq Composite closed at a record of 5,048.62. Five years earlier, on 10 March 1995, it had closed at 802.22, so the index had risen 6.3 times.

What was the dot-com bubble, and how long did it take investors to get their money back? The record of March 2000 was followed by a fall of 77.9% in two and a half years, and the index did not close above 5,048.62 again until 23 April 2015. The rise had come from valuation far more than from profits, as investors paid a higher price for each dollar of earnings every year, on the expectation that the internet would deliver the earnings later. When that expectation gave way, there was little underneath the price to hold it. I follow the episode with the daily closes of the Nasdaq Composite from 1971 to 2025, Robert Shiller's monthly data on the earnings and valuation of the S&P 500, and the policy rate of the Federal Reserve.

## The Nasdaq Rose 6.3 Times in Five Years

The index needed 24 years, from its start at 100 in February 1971 to July 1995, to reach 1,000 points. It closed above 2,000 three years later, in July 1998, and from there the steps got shorter. It passed 3,000 on 3 November 1999, 4,000 on 29 December and 5,000 on 9 March 2000. The Nasdaq Composite from 1995 to 2003, with the S&P 500 next to it in the second tab:

{% capture code_index %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^IXIC", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2024-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nasdaq = closes["^IXIC"].dropna()
sp500 = closes["^GSPC"].dropna()

index = pd.DataFrame({"Nasdaq Composite": nasdaq, "S&P 500": sp500}).loc["1995-01-03":"2003-12-31"].dropna()

# both with 10 March 1995 at 100
rebased = index / index.loc["1995-03-10"] * 100

# the multiple over every stretch of 1,260 trading days, about five years
five_years = (nasdaq / nasdaq.shift(1260)).dropna()
largest = five_years.agg(["max", "idxmax"])
largest_outside = five_years[(five_years.index < "1996-01-01") | (five_years.index > "2003-12-31")].agg(["max", "idxmax"])

# the first close above each round number, and the rise from the low of 8 October 1998
first_closes = {level: nasdaq[nasdaq >= level].index[0] for level in (1000, 2000, 3000, 4000, 5000)}
from_1998_low = nasdaq.loc["2000-03-10"] / nasdaq.loc["1998-10-08"] - 1
```
{% endcapture %}
{% include ft-chart.html id="dc-index" src="/assets/data/article-charts.json" label="Daily close of the Nasdaq Composite, 1995 to 2003, and the Nasdaq Composite next to the S&P 500" code=code_index mcp="What was the daily close of the Nasdaq Composite (^IXIC) and of the S&P 500 (^GSPC) on 10 March 1995, 10 March 2000 and 9 October 2002, and by how much did each index change between those dates?" %}

**From 802.22 on 10 March 1995 to 5,048.62 on 10 March 2000 the Nasdaq Composite rose 6.3 times.** The S&P 500 rose 2.8 times over the same five years.

In the Nasdaq series from 1971 to 2024 no other five years come close. Outside the years 1996 to 2003, the largest rise over five years was 3.4 times, in the five years to March 2014, and that one started at the low of the financial crisis.

Most of the rise came at the end. On 8 October 1998, after Russia's default and the rescue of the hedge fund LTCM, the index closed at 1,419.12. In the 358 trading days from that low to the record it rose 255.8%, and in the calendar year 1999 alone it gained 85.6%. The index is weighted by market value, so its largest companies set most of its course.

## Investors Paid 44 Times Ten Years of Earnings

A price can rise because earnings rise, or because investors pay more for the same earnings. To see which it was, I use the cyclically adjusted price-to-earnings ratio of Robert Shiller, the price divided by the average earnings of the previous ten years, both adjusted for inflation. The ten-year average evens out the business cycle. Shiller's data covers the S&P 500 and has no earnings for the Nasdaq, so this is the valuation of the broad market and not of technology shares alone. The ratio from 1881 to 2003, with the price and the earnings in the second tab:

{% capture code_cape %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "P/E", "CAPE", "Long Interest Rate"]].astype(float)

# price divided by ten years of real earnings
cape = shiller["CAPE"].loc["1881-01":"2003-12"]
record_before_1990 = cape.loc[:"1989-12"].agg(["max", "idxmax"])
average_1881_1994 = cape.loc[:"1994-12"].mean()
first_above_1929 = cape[cape > record_before_1990["max"]].index[0]

# price, twelve-month earnings and their ratio, with December 1994 at 100
parts = shiller.loc["1994-12":"2003-12", ["Price", "Earnings", "P/E"]]
indexed = parts / parts.loc["1994-12"] * 100
change_to_1999 = parts.loc["1999-12"] / parts.loc["1994-12"] - 1

# the earnings yield on ten-year earnings next to the long-term interest rate
earnings_yield = 1 / shiller["CAPE"].loc["1999-12"]
long_rate = shiller["Long Interest Rate"].loc["1999-12"]
```
{% endcapture %}
{% include ft-chart.html id="dc-cape" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio of the S&P 500, 1881 to 2003, and its price and earnings from 1994 to 2003" code=code_cape mcp="According to Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P 500 in September 1929, December 1994, December 1996 and December 1999, and what was its average from 1881 to 1994?" %}

**In December 1999 the S&P 500 cost 44.2 times its average earnings of the previous ten years.** Until the 1990s the record had been 32.6, set in September 1929, and between 1881 and 1994 the ratio averaged 14.8. At the end of 1994 it stood at 19.9.

The split between earnings and valuation is easiest to see on the earnings of one year. Between December 1994 and December 1999 the price of the index rose 213.9% and its earnings per share over the previous twelve months rose 57.4%. The rest was the ratio between the two, which doubled to 29.7 from 14.9. Earnings growth of 57% in five years is good, but it is far short of a price that tripled.

Next to that, the ratio gave no signal about timing. On 5 December 1996 Alan Greenspan, the chairman of the Federal Reserve, asked in a speech how a central bank could know when "[irrational exuberance](https://www.federalreserve.gov/boarddocs/speeches/1996/19961205.htm){:target="_blank"}" had pushed up asset prices. The ratio was 27.7 that month. It passed the record of 1929 in July 1997, and from the end of that month the Nasdaq went on to rise another 3.2 times. An investor who sold on valuation then was right in the end, but looked wrong for almost three years.

Bonds made the price of shares stand out even more. In December 1999 the long-term government bond yield in Shiller's data was 6.3%, while a ratio of 44.2 comes down to an earnings yield of 2.3%. Shares only made sense at that price with far higher earnings in the years ahead.

## The Index Lost 77.9% in 647 Trading Days

The turn came without a single event to pin it on. The Federal Reserve had been raising its target for the federal funds rate since 30 June 1999, to 6.5% from 4.75% in six steps, and the last step came on 16 May 2000.

In the week of 10 to 14 April 2000 the Nasdaq lost 25.3%, and on the Friday of that week it fell 9.7%, its largest fall on one day since 19 October 1987. The distance of the index to its record from 2000 to 2002, with the number of large daily moves per year and the policy rate in the other tabs:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

toolkit = Toolkit(["^IXIC", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2024-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nasdaq = closes["^IXIC"].dropna()
sp500 = closes["^GSPC"].dropna()
days = list(nasdaq.index)

# each close as a percentage below the highest close up to that day
below_record = (nasdaq / nasdaq.cummax() - 1).loc["2000-01-03":"2002-12-31"]
fall = nasdaq.loc["2002-10-09"] / nasdaq.loc["2000-03-10"] - 1
trading_days = days.index("2002-10-09") - days.index("2000-03-10")
fall_sp500 = sp500.loc["2002-10-09"] / sp500.loc["2000-03-24"] - 1

# daily moves, and each move in units of the volatility of the 252 moves before it
econometrics = Econometrics(data=nasdaq.to_frame("Nasdaq"))

moves = econometrics.get_move_significance(rounding=6)
change = moves["Return"]["Nasdaq"].astype(float)
change.index = change.index.astype(str)
multiple = moves["Volatility Multiple"]["Nasdaq"].astype(float)
largest_since = moves["Largest Since"]["Nasdaq"]

# trading days per year with a move of 3% or more
large_days = pd.DataFrame({
    "Falls": {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] <= -0.03).sum() for year in range(1995, 2004)},
    "Rises": {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] >= 0.03).sum() for year in range(1995, 2004)},
})

# the four rallies of 20% or more on the way down
rallies = {
    f"{low} to {high}": nasdaq.loc[high] / nasdaq.loc[low] - 1
    for low, high in (("2000-05-23", "2000-07-17"), ("2001-01-02", "2001-01-24"), ("2001-04-04", "2001-05-22"), ("2001-09-21", "2002-01-04"))
}

# the federal funds target
economics = Economics(start_date="1999-01-01", end_date="2002-12-31")

policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
policy.index = policy.index.astype(str)
policy = policy.reindex(nasdaq.index).ffill().loc["1999-01-04":"2002-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="dc-fall" src="/assets/data/article-charts.json" label="Distance of the Nasdaq Composite to its record close, 2000 to 2002, days with a move of 3 percent or more per year, and the federal funds target" code=code_fall mcp="What was the largest drawdown of the Nasdaq Composite (^IXIC) between 10 March 2000 and 31 December 2002 and on which date was its low, and how unusual was its daily move on 14 April 2000 in units of its trailing one-year volatility?" %}

**Between 10 March 2000 and 9 October 2002 the index fell to 1,114.11 from 5,048.62, a loss of 77.9% in 647 trading days.**

The S&P 500 lost 49.1% between its own record of 24 March 2000 and the same low. A fall of 20% from a record is the usual threshold for a bear market, and the Nasdaq passed it on 12 April 2000, 23 trading days after its record.

The fall was also hard to sit through because it did not go in a straight line. On the way down the index rallied by 20% or more four times, and the largest of those rallies was a rise of 44.7% between 21 September 2001 and 4 January 2002. Each one peaked below the peak of the one before.

The daily moves show the same unrest. In 1995 the index had moved 3% or more on one trading day. In 2000 it did so on 75 days, and in 2001 on 58.

Lower interest rates did not stop it. On 3 January 2001 the Fed [lowered its target by half a percentage point](https://www.federalreserve.gov/boarddocs/press/general/2001/20010103/){:target="_blank"} between two meetings, and the Nasdaq rose 14.2% that day, the largest daily rise in the series from 1971 to 2024. Ten more cuts followed that year, to 1.75% on 11 December 2001. The index ended 2001 at 61.4% below its record and went on falling for another nine months.

By then the earnings had fallen as well. The twelve-month earnings per share of the S&P 500 fell 54.0% between September 2000 and December 2001. So the fall in share prices started as a fall in valuation and was then confirmed by profits. At its lowest, in February 2003, the ten-year ratio of the S&P 500 was 21.2, which is less than half its peak and still well above the 14.8 it had averaged before 1995.

## The Next Record Came 15 Years Later

A fall of 77.9% needs a rise of 353% to undo it. A drawdown, the distance of a price to its highest earlier level, shows how long that takes, which is [what volatility leaves out of a fall that runs over months](/articles/risk-exposure-major-indices). The Nasdaq against its close of 10 March 2000, in dollars and adjusted for consumer prices:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2025-12-31", benchmark_ticker=None)

nasdaq = toolkit.get_historical_data()["Close"].dropna().astype(float)
nasdaq.index = nasdaq.index.astype(str)
days = list(nasdaq.index)

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

consumer_prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)
consumer_prices.index = consumer_prices.index.astype(str)

# each close divided by the consumer prices of its month, with March 2000 at 1
deflator = pd.Series(nasdaq.index.str[:7].map(consumer_prices).to_numpy(), index=nasdaq.index) / consumer_prices.loc["2000-03"]
record = nasdaq.loc["2000-03-10"]
since_record = pd.DataFrame({"In dollars": nasdaq / record - 1, "After consumer prices": nasdaq / deflator / record - 1})
since_to_2025 = since_record.loc["2000-03-10":"2025-12-31"]
since_record = since_to_2025.loc[:"2018-01-31"]

# the first close above the record, in dollars and after consumer prices
first_above = since_record[since_record > 0].apply(lambda column: column.first_valid_index())
days_to_record = days.index(first_above["In dollars"]) - days.index("2000-03-10")
lowest = since_record.agg(["min", "idxmin"])

# where the index closed 2025, as a multiple of the record, in dollars and after consumer prices
end_of_2025 = since_to_2025.iloc[-1] + 1

# every fall of 20% or more from a record close up to 2024, with the trading days to the next record
history = nasdaq.loc[:"2024-12-31"]
highest = history.cummax()
falls = []
start, below = 0, False
for position, level in enumerate(history.to_numpy()):
    if level >= highest.iloc[position]:
        if below:
            low = int(history.iloc[start : position + 1].to_numpy().argmin()) + start
            if history.iloc[low] / history.iloc[start] - 1 <= -0.20:
                falls.append({"Record": days[start], "Low": days[low], "Next record": days[position],
                              "Fall": history.iloc[low] / history.iloc[start] - 1, "Days from record to record": position - start})
        start, below = position, False
    else:
        below = True
falls = pd.DataFrame(falls)
```
{% endcapture %}
{% include ft-chart.html id="dc-recovery" src="/assets/data/article-charts.json" label="The Nasdaq Composite as a percentage above or below its close of 10 March 2000, in dollars and adjusted for consumer prices, 2000 to January 2018 and 2000 to 2025" code=code_recovery mcp="On which date did the Nasdaq Composite (^IXIC) first close above its record close of 10 March 2000, how many trading days was that after the record, how far below that record did it close on 31 October 2007 and on 9 March 2009, and how many times that record was its close on 31 December 2025, in dollars and adjusted for consumer prices with Robert Shiller's data?" %}

**The first close above the record of March 2000 came on 23 April 2015, at 5,056.06, which is 3,802 trading days and a little over 15 years later.**

Between 1971 and 2024 the index fell 20% or more from a record 12 times. The second longest of those round trips, after the record of January 1973, took 1,428 trading days.

The first recovery did not get far. At its highest close before the financial crisis, on 31 October 2007, the index was 43.4% below the record of 2000. On 9 March 2009 it was 74.9% below it, almost back at the low of 2002. Consumer prices had risen in the meantime, so in purchasing power the low of 2009 was the deeper of the two, at 79.8% below the record.

Inflation also moves the date of the recovery. Consumer prices rose 38.2% between March 2000 and April 2015, so the record of 2015 was a record in dollars only. Adjusted for consumer prices the index first closed above its level of March 2000 on 19 January 2018, almost 18 years after the peak. Dividends work the other way, and the index does not include them.

The index went much further in the years after. In December 2025 it closed at 23,241.99, which is 4.6 times its record of March 2000, or 2.4 times after consumer prices.

## Then and Now: After 2021 the Record Was Back in 570 Days

The fall that looks most like it came two decades later. On 19 November 2021 the Nasdaq closed at a record of 16,057.44, three times its level of five years before, and the ten-year ratio of the S&P 500 was 38.6 that month, its highest since 2000. The index then fell 36.4%, to a low on 28 December 2022. Both falls over the 1,000 trading days after the record, with the earnings and the valuation of the S&P 500 in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2024-12-31", benchmark_ticker=None)

nasdaq = toolkit.get_historical_data()["Close"].dropna().astype(float)
nasdaq.index = nasdaq.index.astype(str)
days = list(nasdaq.index)

# the change since each record close, by trading day, the second one up to its next record
paths = {}
for label, record, next_record in (("2000", "2000-03-10", None), ("2021", "2021-11-19", "2024-02-29")):
    position = days.index(record)
    end = days.index(next_record) + 1 if next_record else position + 1001
    paths[label] = pd.Series((nasdaq.iloc[position:end] / nasdaq.iloc[position] - 1).to_numpy())
paths = pd.DataFrame(paths)

fall_2022 = nasdaq.loc["2022-12-28"] / nasdaq.loc["2021-11-19"] - 1
days_to_low = days.index("2022-12-28") - days.index("2021-11-19")
days_to_record = days.index("2024-02-29") - days.index("2021-11-19")
five_years_before = nasdaq.loc["2021-11-19"] / nasdaq.iloc[days.index("2021-11-19") - 1260]

# earnings and valuation of the S&P 500 over the 36 months after each record
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Earnings", "CAPE", "Long Interest Rate"]].astype(float)
months = list(shiller.index)

after = {}
for label, month in (("2000", "2000-03"), ("2021", "2021-11")):
    position = months.index(month)
    after[f"Earnings {label}"] = (shiller["Earnings"].iloc[position : position + 37] / shiller["Earnings"].iloc[position] * 100).to_numpy()
    after[f"CAPE {label}"] = shiller["CAPE"].iloc[position : position + 37].to_numpy()
after = pd.DataFrame(after)

long_rates = shiller["Long Interest Rate"].loc[["2000-03", "2021-11"]]
```
{% endcapture %}
{% include ft-chart.html id="dc-then-now" src="/assets/data/article-charts.json" label="The Nasdaq Composite after its record closes of 10 March 2000 and 19 November 2021, with the earnings and valuation of the S&P 500 after each" code=code_then_now mcp="How far did the Nasdaq Composite (^IXIC) fall from its record close of 19 November 2021 to its low of 28 December 2022, on which date did it first close above that record again, and how does that compare with its fall from 10 March 2000 to 9 October 2002?" %}

**After the record of November 2021 the index was back at a record on 29 February 2024, 570 trading days later, against 3,802 trading days after the record of March 2000.**

The fall was less than half as deep, 36.4% against 77.9%, and it was over after 277 trading days. On day 277 after the record of 2000 the index was 61.9% down and had 370 trading days of falling still to go.

The starting points were closer than the outcomes. Both records came after years of rising technology shares, at a valuation of the broad market far above its long-run average, and with a central bank that was about to raise rates or was already doing so. The run-up before 2021 was half the size, three times in five years against 6.3 times.

The largest difference was in the earnings. Twenty-one months after the record of 2000 the twelve-month earnings of the S&P 500 were 51.5% below their level in the record month. After the record of 2021 they were never more than 9.3% below it, and after 36 months they were 8.7% above it.

The valuation followed. The ten-year ratio fell to 21.2 after 2000 and to 27.1 after 2021, and three years after the record of 2021 it was back at 37.4.

My reading of these two episodes is that a high valuation says how far prices can fall, and little about when or whether they will, although two is a small sample. What I would watch next to a high ratio is the earnings underneath it. In 2000 a large part of the price rested on profits that had yet to be made, and when the profits of the whole market halved, there were fifteen years between one record and the next. In 2021 the profits were there and kept growing, and the same kind of fall was made good in a little over two years. The ten-year ratio, the twelve-month earnings and the long-term interest rate show which of the two a market is in, though only the earnings of the years after can settle it.


### Data and method

**Source:** the daily closes of the Nasdaq Composite from 5 February 1971 to 31 December 2025 and of the S&P 500 from that day to 31 December 2024, from Nasdaq and S&P Dow Jones Indices via FinancialModelingPrep. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, 1881 to 2025: price, earnings, consumer prices, the long-term interest rate and the cyclically adjusted price-to-earnings ratio of the S&P 500. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1999 to 2002.

**How the series is built:** both indices are price indices without dividends. The Nasdaq Composite holds every share listed on the Nasdaq exchange, weighted by market value, and started at 100 on 5 February 1971. Shiller's price is the average of the daily closes in a month, his earnings are the reported earnings per share of the previous twelve months, interpolated between quarters, and his ten-year ratio divides the real price by the average real earnings of the previous ten years. The policy rate is the federal funds target on the day a change took effect.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record, and days are trading days, with the record as day 0. A five-year multiple is the close divided by the close 1,260 trading days earlier. Daily moves are percentage changes of the close, and the volatility a move is compared with is the standard deviation of the 252 changes before it. For the series after consumer prices I divided each close by the consumer price index of its month, with March 2000 at 1. In the last chart the earnings of the S&P 500 are set at 100 in the month of each Nasdaq record.

**Limits:** the valuation and the earnings are those of the S&P 500, because there is no long earnings series for the Nasdaq Composite, where valuations were higher and many companies had no earnings at all. The index of 2015 was not the index of 2000, as companies that failed dropped out and new ones came in, so the recovery of the index is not the recovery of a portfolio bought at the peak. Monthly consumer prices are applied to daily closes. What the Fed did comes from the sources named in the text, and its effect can't be measured from the prices.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Campbell and Robert Shiller, "[Valuation Ratios and the Long-Run Stock Market Outlook](https://doi.org/10.3905/jpm.24.2.11){:target="_blank"}" (The Journal of Portfolio Management, 1998), which used the ten-year ratio two years before the peak to argue that returns would be poor. Eli Ofek and Matthew Richardson, "[DotCom Mania: The Rise and Fall of Internet Stock Prices](https://doi.org/10.1111/1540-6261.00560){:target="_blank"}" (The Journal of Finance, 2003), on the valuation of internet shares and the part that expiring lock-ups played in the turn. Markus Brunnermeier and Stefan Nagel, "[Hedge Funds and the Technology Bubble](https://doi.org/10.1111/j.1540-6261.2004.00690.x){:target="_blank"}" (The Journal of Finance, 2004), which shows that hedge funds held technology shares on the way up instead of betting against them.

{% include ft-charts-script.html %}
