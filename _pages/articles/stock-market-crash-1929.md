---
title: "What Caused the 1929 Stock Market Crash and Its 86% Fall"
date: 2028-08-15 15:00:00 +0200
last_modified_at: 2028-08-15
permalink: /articles/stock-market-crash-1929
excerpt: "On 28 and 29 October 1929 the S&P 500 lost 21.8% in two days. By 1 June 1932 it was 86.2% below its record of 16 September 1929, and the next record came on 22 September 1954."
description: "What caused the 1929 stock market crash, in daily data: shares at 32.6 times ten-year earnings, a fall of 21.8% in two days and a loss of 86.2% by June 1932."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "The two days that gave the crash its name took a fifth off American shares. Most of the loss came in the two years after them, when company profits fell by three quarters."
key_points:
  - "The S&P 500 fell 12.9% on 28 October 1929 and 10.2% on 29 October, which is 21.8% in two days. On 1 June 1932 it closed at 4.40, 86.2% below its record of 31.86 on 16 September 1929."
  - "In September 1929 shares cost 32.6 times their average earnings of the previous ten years, against an average of 14.6 between 1881 and 1928, and brokers paid 8.5% for the loans behind them."
  - "On 10 April 1930 the index was back at 18.6% below its record. The fall of 83.0% that followed came with a fall in earnings of 74.5%. After the crash of 1987 earnings kept rising and the record was back in 485 trading days."
cover:
  image: /assets/images/articles/stock-market-crash-1929/cover.jpg
  alt: "Black-and-white photograph of a dense crowd of men in hats and coats filling the street beside the New York Stock Exchange, with a policeman on the steps in the foreground."
  credit: "Crowds in the Wall Street district of New York, 24 October 1929, Associated Press, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Crowds_gathering_outside_New_York_Stock_Exchange.jpg"
  position: "50% 60%"
  creator: "Associated Press"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Monday 28 October 1929 the S&P 500 fell 12.9%, and on Tuesday 29 October it fell another 10.2%. Six weeks earlier, on 16 September, the index had closed at a record of 31.86, and after those two days it stood at 20.43.

What caused the 1929 stock market crash, and why did it end 86.2% below the record? Shares had become expensive, at 32.6 times their average earnings of the previous ten years, and a large part of them had been bought with borrowed money that cost more than the shares earned. That explains how prices could fall by a fifth in two days. It does not explain the depth. By April 1930 the index had made up most of the crash, and the larger part of the loss came afterwards, when the profits of American companies fell by three quarters. Valuation and borrowed money decide how fast prices can fall, and the earnings of the years after decide how far. I follow the episode with the daily closes of the S&P 500 from 1928 to 2024, Robert Shiller's monthly data on its earnings and valuation from 1881, and the interest rates on brokers' loans collected by the National Bureau of Economic Research.

## Shares Cost 32.6 Times Ten Years of Earnings

Between December 1924 and September 1929 the price of the index tripled, a rise of 208.1%, while its earnings per share over the previous twelve months rose 66.9%. The rest was valuation: the price as a multiple of those earnings went to 20.2 from 10.9. A measure that looks through the business cycle is the cyclically adjusted price-to-earnings ratio of Robert Shiller, the price divided by the average earnings of the previous ten years, both adjusted for inflation. The ratio from 1881 to 1940, with the price and the earnings in the second tab:

{% capture code_cape %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Dividend", "Earnings", "P/E", "CAPE", "Long Interest Rate"]].astype(float)

# price divided by ten years of real earnings
cape = shiller["CAPE"].loc["1881-01":"1940-12"]
record_before_1929 = cape.loc[:"1927-12"].agg(["max", "idxmax"])
average_1881_1928 = cape.loc[:"1928-12"].mean()
next_above_1929 = shiller["CAPE"][(shiller.index > "1929-09") & (shiller["CAPE"] > cape.loc["1929-09"])].index[0]

# price, twelve-month earnings and their ratio, with December 1924 at 100
parts = shiller.loc["1924-12":"1932-12", ["Price", "Earnings", "P/E"]]
indexed = parts / parts.loc["1924-12"] * 100
change_to_1929 = parts.loc["1929-09"] / parts.loc["1924-12"] - 1

# what shares earned and paid in September 1929, next to the long-term interest rate
earnings_yield = 1 / shiller["P/E"].loc["1929-09"]
dividend_yield = shiller["Dividend"].loc["1929-09"] / shiller["Price"].loc["1929-09"]
long_rate = shiller["Long Interest Rate"].loc["1929-09"]
```
{% endcapture %}
{% include ft-chart.html id="c29-cape" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio of US shares, 1881 to 1940, and their price and earnings from 1924 to 1932" code=code_cape mcp="According to Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite in December 1924, September 1929 and June 1932, and what was its average from 1881 to 1928?" %}

**In September 1929 the index cost 32.6 times its average earnings of the previous ten years.** The record until then had been 25.2, set in June 1901, and between 1881 and 1928 the ratio averaged 14.6. It would not be higher than in 1929 until July 1997.

Next to that, a large part of the buying was done with borrowed money. A buyer on margin typically put down a tenth of the price and borrowed the rest from a broker, who borrowed it in turn on the call money market, according to the Federal Reserve's [history of the crash](https://www.federalreservehistory.org/essays/stock-market-crash-of-1929){:target="_blank"}. The loans on securities of the banks that reported to the Federal Reserve [rose to $7.65 billion in September 1929 from $5.92 billion in January 1927](https://fred.stlouisfed.org/series/M14074USM027NNBR){:target="_blank"}, and companies and other lenders outside the banks put growing sums into the same market.

The price of that money shows how much buyers counted on rising prices. The [rate on call money](https://fred.stlouisfed.org/series/M13001USM156NNBR){:target="_blank"} averaged 8.5% in September 1929, twice its 4.2% of January 1928, and in August the Federal Reserve Bank of New York had raised its discount rate to 6% from 5%.

The shares bought with that money paid a dividend of 3.0% of their price and earned 5.0%. Holding shares on borrowed money cost more than they brought in, so it only paid as long as prices went up.

## Two Days Took 21.8% off the Index

The fall started slowly. After the record of 16 September the index drifted down for five weeks, lost 5.9% on Wednesday 23 October and another 3.2% on the Thursday that became known as Black Thursday. On Friday 25 October it closed at 26.12, which was 18.0% below the record. The daily closes of the autumn of 1929, with the largest daily falls of the whole series and the number of large moves per year in the other tabs:

{% capture code_crash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)

# five closes that jump 6% to 10% and are back the next day: errors in the series
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])
days = list(sp500.index)

autumn = sp500.loc["1929-09-03":"1929-12-31"]
two_days = sp500.loc["1929-10-29"] / sp500.loc["1929-10-25"] - 1
record_to_low = sp500.loc["1929-11-13"] / sp500.loc["1929-09-16"] - 1
trading_days = days.index("1929-11-13") - days.index("1929-09-16")

# daily moves, and each move in units of the volatility of the 252 moves before it
econometrics = Econometrics(data=sp500.to_frame("S&P 500"))

moves = econometrics.get_move_significance(rounding=6)
change = moves["Return"]["S&P 500"].astype(float)
change.index = change.index.astype(str)
multiple = moves["Volatility Multiple"]["S&P 500"].astype(float)

# the 15 largest falls on one day, 1928 to 2024
largest_falls = change.sort_values().head(15)

# trading days per year with a move of 3% or more
large_days = pd.DataFrame({
    "Falls": {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] <= -0.03).sum() for year in range(1928, 1941)},
    "Rises": {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] >= 0.03).sum() for year in range(1928, 1941)},
})
```
{% endcapture %}
{% include ft-chart.html id="c29-crash" src="/assets/data/article-charts.json" label="Daily close of the S&P 500 in the autumn of 1929, its largest falls on one day between 1928 and 2024, and the days with a move of 3 percent or more per year" code=code_crash mcp="What was the daily close of the S&P 500 (^GSPC) on 16 September, 25 October, 28 October, 29 October and 13 November 1929, and how unusual was its daily move on 28 October 1929 in units of its trailing one-year volatility?" %}

**On 28 and 29 October 1929 the index fell to 20.43 from 26.12, a loss of 21.8% in two days.** Between 1928 and 2024 only 19 October 1987 was a worse day than that Monday, and the Tuesday ranks fourth. The Monday's fall was 9.2 times the standard deviation of the daily changes of the year before it, in a market that had already become restless. A fall of 20% from a record is the usual threshold for a bear market, and the index passed it on that Monday.

Borrowed money is the usual explanation for the speed. When prices fall, a broker asks a margin buyer for more collateral, and whoever can't deliver it is sold out at whatever price the market gives, which pushes prices down for the next buyer on margin. That is my reading, taken from the accounts of the time; the closes show how fast it went and not who sold.

The low of that autumn came on 13 November, at 17.66. That was 44.6% below the record, reached in 40 trading days, and it was exactly the close of 30 December 1927. In between, on 30 October, the index had risen 12.5% in a day.

The large moves stayed. In 1928 the index moved 3% or more on two trading days, in 1929 on 29, and of the 15 largest daily falls between 1928 and 2024, seven came between 1929 and 1933.

The central bank did what a central bank can do in a crash. The New York Fed bought government securities, made it easier for banks to borrow from it and lowered its discount rate, which averaged 4.5% in December 1929. Call money cost 4.8% that month.

## Most of the 86.2% Came After April 1930

At the end of 1929 the damage looked limited. The index closed the year at 21.45, which was 11.9% lower than a year before, and from the low of November it rose 46.8% to 25.92 on 10 April 1930. At that point it was 18.6% below its record. The index from 1928 to 1932, with its distance to the record and the earnings and dividends of its companies in the other tabs:

{% capture code_fall %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])

index = sp500.loc["1928-01-03":"1932-12-31"]

# each close as a percentage below the record of 16 September 1929
below_record = (sp500 / sp500.cummax() - 1).loc["1929-09-16":"1932-12-31"]
year_1929 = sp500.loc["1929-12-31"] / sp500.loc["1928-12-31"] - 1
rally = sp500.loc["1930-04-10"] / sp500.loc["1929-11-13"] - 1
after_rally = sp500.loc["1932-06-01"] / sp500.loc["1930-04-10"] - 1
total = sp500.loc["1932-06-01"] / sp500.loc["1929-09-16"] - 1

# the three later rallies of 20% or more on the way down
rallies = {
    f"{low} to {high}": sp500.loc[high] / sp500.loc[low] - 1
    for low, high in (("1930-12-16", "1931-02-24"), ("1931-06-02", "1931-06-26"), ("1931-10-05", "1931-11-09"))
}

# twelve-month earnings and dividends per share, with September 1929 at 100
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Dividend", "Earnings", "Consumer Price Index", "P/E", "CAPE"]].astype(float)

income = shiller.loc["1929-09":"1933-12", ["Earnings", "Dividend"]]
income = income / income.loc["1929-09"] * 100
change_1929_1932 = shiller.loc["1932-12", ["Earnings", "Dividend"]] / shiller.loc["1929-12", ["Earnings", "Dividend"]] - 1

# the fall of the monthly price split into earnings and the multiple paid for them
split = shiller.loc["1932-06", ["Price", "Earnings", "P/E"]] / shiller.loc["1929-09", ["Price", "Earnings", "P/E"]] - 1
consumer_prices = shiller["Consumer Price Index"].loc["1933-03"] / shiller["Consumer Price Index"].loc["1929-09"] - 1
```
{% endcapture %}
{% include ft-chart.html id="c29-fall" src="/assets/data/article-charts.json" label="Daily close of the S&P 500, 1928 to 1932, its distance to the record close of 16 September 1929, and the earnings and dividends per share of the index" code=code_fall mcp="What was the largest drawdown of the S&P 500 (^GSPC) between 16 September 1929 and 31 December 1932 and on which date was its low, and how far below its close of 16 September 1929 did it close on 10 April 1930?" %}

**From 10 April 1930 to 1 June 1932 the index fell 83.0%, to 4.40, which put it 86.2% below the record of September 1929.** It did not go in a straight line. Three more times the index rallied by 20% or more, the largest a rise of 30.6% in five weeks of the autumn of 1931, and each rally ended below the one before.

This second fall had a different cause from the first. In the autumn of 1929 earnings were at a record and the price fell because investors paid less for them. After April 1930 the earnings went. The twelve-month earnings per share of the index fell 74.5% between December 1929 and December 1932 and the dividends fell 48.5%. Banks failed by the thousand in those years and consumer prices fell 27.2% between September 1929 and March 1933, so companies sold less at lower prices while their debts stayed the same.

Splitting the fall shows both at work. On Shiller's monthly prices the index fell 84.8% between September 1929 and June 1932. Earnings were 67.1% lower, and the multiple paid for them halved. In June 1932 the ten-year ratio was 5.6, about a sixth of its level at the peak. How much of the depression the crash itself caused is a debate among economic historians that share prices can't settle. What the prices show is the order: first the valuation fell, and then the profits.

## The Record of 1929 Stood for 25 Years

A fall of 86.2% needs a rise of 624% to undo it. A drawdown, the distance of a price to its highest earlier level, shows how long that takes, which is [what volatility leaves out of a fall that runs over years](/articles/risk-exposure-major-indices). The level of September 1929 as a starting point, for the price in dollars, the price after consumer prices and the price after consumer prices with dividends reinvested:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Dividend", "Consumer Price Index", "Real Price", "Real Total Return Price"]].astype(float)

# price, price after consumer prices and the same with dividends reinvested, against September 1929
since_1929 = shiller.loc["1929-09":"1958-12", ["Price", "Real Price", "Real Total Return Price"]]
since_1929 = since_1929 / since_1929.loc["1929-09"] - 1
lowest = since_1929.agg(["min", "idxmin"])
first_above = since_1929.iloc[1:].apply(lambda column: column[column > 0].index[0])
dividend_yield_1932 = shiller["Dividend"].loc["1932-06"] / shiller["Price"].loc["1932-06"]

# the first daily close above the record of 16 September 1929
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])
days = list(sp500.index)
next_record = sp500[(sp500.index > "1929-09-16") & (sp500 > sp500.loc["1929-09-16"])].index[0]

# every fall of 20% or more from a record close, with the years to the next record
highest = sp500.cummax()
falls = []
start, below = 0, False
for position, level in enumerate(sp500.to_numpy()):
    if level >= highest.iloc[position]:
        if below:
            low = int(sp500.iloc[start : position + 1].to_numpy().argmin()) + start
            if sp500.iloc[low] / sp500.iloc[start] - 1 <= -0.20:
                falls.append({"Record": days[start], "Low": days[low], "Next record": days[position],
                              "Fall": sp500.iloc[low] / sp500.iloc[start] - 1,
                              "Years from record to record": (pd.Timestamp(days[position]) - pd.Timestamp(days[start])).days / 365.25})
        start, below = position, False
    else:
        below = True
falls = pd.DataFrame(falls)
```
{% endcapture %}
{% include ft-chart.html id="c29-recovery" src="/assets/data/article-charts.json" label="US shares as a percentage above or below their level of September 1929, in dollars, adjusted for consumer prices, and adjusted with dividends reinvested, 1929 to 1958" code=code_recovery mcp="On which date did the S&P 500 (^GSPC) first close above its record close of 16 September 1929, and according to Robert Shiller's US stock market data in which month was its real total return price first above the level of September 1929?" %}

**On 22 September 1954 the index closed at 32.00, its first close above the record of 16 September 1929, 25 years later.** Between 1928 and 2024 it fell 20% or more from a record 12 times, and the second longest of those round trips, after the record of January 1973, took seven and a half years.

Those 25 years overstate what an investor went through, for two reasons that the price index leaves out. Prices in the shops fell along with shares, so the loss in purchasing power was smaller than the loss in dollars. And companies kept paying dividends, which bought far more shares at the prices of 1932. At the low of June 1932 the dividends of the previous twelve months were 13.8% of the price.

With both counted, an investor who had bought in September 1929 and reinvested every dividend was back at the purchasing power of the start in November 1936, a little over seven years later. That did not last, because shares fell again in 1937. The same measure was 44.8% below its start in April 1942, and it was above it again in January 1945.

Inflation then worked the other way. After the Second World War consumer prices rose quickly, and by September 1954 they were 54.9% above their level of 1929. The price alone, adjusted for consumer prices, was back at its level of September 1929 only in November 1958.

## Then and Now: After 1987 the Record Was Back in 485 Trading Days

The crash that looks most like October 1929 on the day itself is 19 October 1987, when the index fell 20.5%, its largest fall on one day between 1928 and 2024. That fall was 19.4 times the volatility of the year before, against 9.2 times in 1929. Both falls over the 500 trading days after the record, with the earnings and the valuation in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])
days = list(sp500.index)

# the change since each record close, by trading day
paths = {}
for label, record in (("1929", "1929-09-16"), ("1987", "1987-08-25")):
    position = days.index(record)
    paths[label] = pd.Series((sp500.iloc[position : position + 501] / sp500.iloc[position] - 1).to_numpy())
paths = pd.DataFrame(paths)

fall_1987 = sp500.loc["1987-12-04"] / sp500.loc["1987-08-25"] - 1
days_to_record = days.index("1989-07-26") - days.index("1987-08-25")
run_up_1987 = sp500.loc["1987-08-25"] / sp500.iloc[days.index("1987-08-25") - 428] - 1
run_up_1929 = sp500.loc["1929-09-16"] / sp500.loc["1927-12-30"] - 1

# earnings and valuation over the 36 months after each record
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Earnings", "CAPE"]].astype(float)
months = list(shiller.index)

after = {}
for label, month in (("1929", "1929-09"), ("1987", "1987-08")):
    position = months.index(month)
    after[f"Earnings {label}"] = (shiller["Earnings"].iloc[position : position + 37] / shiller["Earnings"].iloc[position] * 100).to_numpy()
    after[f"CAPE {label}"] = shiller["CAPE"].iloc[position : position + 37].to_numpy()
after = pd.DataFrame(after)
```
{% endcapture %}
{% include ft-chart.html id="c29-then-now" src="/assets/data/article-charts.json" label="The S&P 500 after its record closes of 16 September 1929 and 25 August 1987, with its earnings and valuation after each" code=code_then_now mcp="How far did the S&P 500 (^GSPC) fall from its record close of 25 August 1987 to its low of 4 December 1987, on which date did it first close above that record again, and how does that compare with its fall from 16 September 1929 to 1 June 1932?" %}

**After the record of August 1987 the index was back at a record on 26 July 1989, 485 trading days later, and on day 485 after the record of 1929 it was 56.8% below it.** The low of 1987 came on 4 December, at 33.5% below the record, which is less than the 44.6% of November 1929. Up to that point the two lines are hard to tell apart, and after it they go separate ways.

The run-up had been of the same order. In the 428 trading days before its record of 25 August 1987 the index rose 60.4%, against 80.4% in the 428 trading days before the record of 1929, which go back to the first close in the series.

Two things differed at the start and one after it. In August 1987 the index cost 18.3 times its ten-year earnings, a little over half the 32.6 of September 1929. The central bank also spoke on the first morning: on 20 October 1987 the Federal Reserve said it was ready "[to serve as a source of liquidity](https://www.federalreservehistory.org/essays/stock-market-crash-of-1987){:target="_blank"} to support the economic and financial system".

And the earnings went the other way. Twelve months after the record of 1987 the earnings per share of the index were 45.5% higher than in the record month, and twelve months after the record of 1929 they were 27.2% lower. After three years the gap was 40.3% up against 70.4% down.

So the size of a crash says little about what follows it. The worst day in the series was made good in under two years, and the second worst opened a fall that took 25. That is my reading of two episodes, and two is a small sample. What I would watch after a crash is the starting valuation and then the earnings: the ten-year ratio shows how much of the price rests on optimism, and the twelve-month earnings of the following year show whether the economy underneath is giving way. Next to that, the cost of borrowing against shares compared with what they yield shows how many holders can be forced to sell. In 1929 the first and the last of these were visible before October, and the fall in earnings followed in the year after.


### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, from S&P Dow Jones Indices via FinancialModelingPrep. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, 1881 to 2024: price, earnings, dividends, consumer prices, the real total return price and the cyclically adjusted price-to-earnings ratio. The rates on call money, the discount rate of the Federal Reserve Bank of New York and the loans on securities of reporting member banks are monthly series of the NBER Macrohistory Database, read from FRED at the links in the text.

**How the series is built:** before March 1957 the S&P 500 is its predecessor, a composite of 90 shares that was calculated daily. It is a price index without dividends. Shiller's price is the average of the daily closes in a month, his earnings and dividends are those of the previous twelve months, interpolated between yearly figures for these years, and his ten-year ratio divides the real price by the average real earnings of the previous ten years. His real total return price reinvests the dividends every month.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record. Daily moves are percentage changes of the close, and the volatility a move is compared with is the standard deviation of the 252 changes before it. I left out five closes (7 January 1931, 16 April, 16 May and 16 August 1935 and 10 October 1938) that jump 6% to 10% and are back the next day, which I read as errors in the series. In the last chart the earnings are set at 100 in the month of each record, and the run-up before each record is measured over 428 trading days, the distance from the first close in the series to the record of 1929.

**Limits:** the daily series has no Saturday sessions, which the exchange held until 1952, so a Monday's change includes the Saturday before and counts of trading days in those years are counts of weekdays. The index of 1929 held 90 large companies, and the index of 1954 was not the same set. The return with dividends leaves out taxes and costs and assumes an investor who never had to sell. The loans on securities cover the banks that reported to the Federal Reserve and not the lenders outside them, and the three NBER series are not part of the charts. What the Federal Reserve did comes from the sources named in the text, and its effect can't be measured from the prices.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene White, "[The Stock Market Boom and Crash of 1929 Revisited](https://doi.org/10.1257/jep.4.2.67){:target="_blank"}" (Journal of Economic Perspectives, 1990), which weighs the explanations for the boom and the crash and finds that most of them carry little. Peter Rappoport and Eugene White, "[Was There a Bubble in the 1929 Stock Market?](https://doi.org/10.1017/S0022050700013486){:target="_blank"}" (The Journal of Economic History, 1993), which uses the rates on brokers' loans as evidence of what lenders thought of share prices. Ellen McGrattan and Edward Prescott, "[The 1929 Stock Market: Irving Fisher Was Right](https://doi.org/10.1111/j.0020-6598.2004.00295.x){:target="_blank"}" (International Economic Review, 2004), which argues the opposite case, that shares were not overvalued in 1929.

{% include ft-charts-script.html %}
