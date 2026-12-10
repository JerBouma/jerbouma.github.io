---
title: "Black Monday 1987: What Happened When Stocks Fell 20.5%"
date: 2030-08-13 15:00:00 +0200
last_modified_at: 2030-08-13
permalink: /articles/black-monday-1987
excerpt: "On 19 October 1987 the S&P 500 fell 20.5% in one day, 19.4 times the volatility of the year before. Company earnings rose 20.9% that year and the record was back on 26 July 1989."
description: "What happened on Black Monday 1987, in daily data: the S&P 500 fell 20.5% on 19 October, 19.4 times a normal day, and set a record again within two years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "No day between 1928 and 2024 took more off American shares than 19 October 1987. The companies behind them earned more that year than the year before, which is why the loss lasted under two years."
key_points:
  - "The S&P 500 fell 20.5% on 19 October 1987, to 224.84 from 282.70. That was 19.4 times the standard deviation of its daily changes in the year before, and the next largest fall by that measure between 1929 and 2024 was 10.9 times."
  - "Shares had risen 39.1% between 31 December 1986 and the record of 25 August 1987, to 21.4 times earnings, while the long-term bond yield rose to 8.8% from 7.1%."
  - "The earnings of the index rose 20.9% in 1987 and 35.7% in 1988, and the index closed at a record again on 26 July 1989. Hong Kong and Australia, which fell by almost half, needed until 1991 and 1993 to get back to their level before the crash."
cover:
  image: /assets/images/articles/black-monday-1987/cover.jpg
  alt: "Black-and-white photograph of the floor of the Amsterdam stock exchange seen from above, with one trader putting an arm around another, a third looking on and two men writing at a desk with telephones."
  credit: "Amsterdam stock exchange after the fall in share prices, 21 October 1987, Bart Molendijk / Anefo, Nationaal Archief, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Effectenbeurs_Amsterdam_na_koersval,_Bestanddeelnr_934-1094.jpg"
  position: "50% 40%"
  creator: "Bart Molendijk / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On Monday 19 October 1987 the S&P 500 fell 20.5%, to 224.84 from 282.70 on the Friday before. Between 1928 and 2024 the next worst day was 28 October 1929, with a fall of 12.9%.

What happened on Black Monday, and why was the loss made good in under two years? Shares had become expensive next to bonds, the index had already lost 10.1% in the three trading days before, and on the Monday a large group of investors sold because prices were falling. Nothing happened to the companies. Their earnings rose 20.9% in 1987 and 35.7% in 1988, and the index closed at a record again on 26 July 1989. A fall in the price that investors pay for earnings can go very fast, and it can be undone when the earnings keep coming. I follow the episode with the daily closes of the S&P 500 from 1928 to 2024, the daily closes of five other share indices and Robert Shiller's monthly data on the earnings and valuation of American shares.

## Shares Rose 39.1% in Eight Months While Bond Yields Climbed

The index closed at a record of 336.77 on 25 August 1987, which was 39.1% above its close of 31 December 1986. Earnings did not explain that. On Shiller's monthly figures the price rose 32.5% between December 1986 and August 1987 and the earnings per share of the previous twelve months rose 6.2%, so most of the rise was a higher price for the same earnings. The index and the yield on shares next to the yield on bonds:

{% capture code_runup %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)

# five closes that jump 6% to 10% and are back the next day: errors in the series
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])

index = sp500.loc["1986-01-02":"1987-10-16"]
rise_to_record = sp500.loc["1987-08-25"] / sp500.loc["1986-12-31"] - 1
record_to_friday = sp500.loc["1987-10-16"] / sp500.loc["1987-08-25"] - 1
three_days = sp500.loc["1987-10-16"] / sp500.loc["1987-10-13"] - 1

# what shares earned as a percentage of their price, next to the long-term bond yield
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "Long Interest Rate", "P/E"]].astype(float)

yields = pd.DataFrame({"Earnings yield": 1 / shiller["P/E"], "Bond yield": shiller["Long Interest Rate"]})
yields["Gap"] = yields["Bond yield"] - yields["Earnings yield"]
gap_august_1987 = yields["Gap"].loc["1987-08"]
gap_1982_1986 = yields["Gap"].loc["1982-01":"1986-12"].mean()
yields = yields.loc["1982-01":"1987-10"]

# the rise of the monthly price split into earnings and the multiple paid for them
split = shiller.loc["1987-08", ["Price", "Earnings", "P/E"]] / shiller.loc["1986-12", ["Price", "Earnings", "P/E"]] - 1
last_month_as_expensive = shiller["P/E"].loc[:"1987-07"][shiller["P/E"].loc[:"1987-07"] >= shiller["P/E"].loc["1987-08"]].index[-1]
```
{% endcapture %}
{% include ft-chart.html id="bm-runup" src="/assets/data/article-charts.json" label="Daily close of the S&P 500 from January 1986 to 16 October 1987, and the earnings yield of US shares next to the long-term bond yield from 1982 to October 1987" code=code_runup mcp="According to Robert Shiller's US stock market data, what were the price-to-earnings ratio of the S&P Composite and the long-term interest rate in December 1986, August 1987 and October 1987, and how much did the price and the earnings change between December 1986 and August 1987?" %}

**Between 31 December 1986 and 25 August 1987 the index rose 39.1%, to 21.4 times its earnings of the previous twelve months.** It had not been that expensive since December 1961. Bonds moved the other way in those months. The yield on 10-year Treasury bonds rose to 8.8% in August from 7.1% in January.

Set next to each other, the two say what a buyer of shares gave up. The earnings yield, the earnings as a percentage of the price, was 4.7% in August 1987, which is 4.1 percentage points less than a government bond paid. Between 1982 and 1986 that gap had averaged 2.1 percentage points. A higher bond yield lowers what future earnings are worth, and shares had gone up anyway.

The fall started before the Monday. On Wednesday 14 October news organisations reported a bill in the House of Representatives that would end tax benefits for the financing of takeovers, and the trade deficit for August came out above expectations, according to [Mark Carlson's history of the crash](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf){:target="_blank"} for the Federal Reserve Board. The index lost 10.1% in three days. On Friday 16 October it closed at 282.70, which was 16.1% below the record.

## The Fall Was 19.4 Times a Normal Day

A fall of 20.5% says little without the size of an ordinary day. In the year before 19 October 1987 the standard deviation of the daily changes of the index was 1.05%, so I express each change as a multiple of that figure for the 252 trading days before it. The closes of the autumn, with each day of the second half of 1987 by that measure and the largest falls of the whole series in the other tabs:

{% capture code_day %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])

autumn = sp500.loc["1987-08-03":"1987-12-31"]

# daily moves, and each move in units of the volatility of the 252 moves before it
econometrics = Econometrics(data=sp500.to_frame("S&P 500"))

moves = econometrics.get_move_significance(rounding=6)
moves.index = moves.index.astype(str)
change = moves["Return"]["S&P 500"].astype(float)
multiple = moves["Volatility Multiple"]["S&P 500"].astype(float)

second_half_1987 = multiple.loc["1987-07-01":"1987-12-31"]
normal_day = change.loc["1987-10-19"] / multiple.loc["1987-10-19"]

# the 12 largest falls of the series by that measure, and how many were beyond five
largest_falls = multiple.sort_values().head(12)
beyond_five = (multiple <= -5).sum(), multiple.notna().sum()

# trading days with a move of 3% or more in 1987, before the crash and from it
before = (change.loc["1987-01-01":"1987-10-16"].abs() >= 0.03).sum()
after = (change.loc["1987-10-19":"1987-12-31"].abs() >= 0.03).sum()
```
{% endcapture %}
{% include ft-chart.html id="bm-day" src="/assets/data/article-charts.json" label="Daily close of the S&P 500 from August to December 1987, its daily changes in units of volatility, and the 12 largest falls by that measure between 1929 and 2024" code=code_day mcp="How unusual was the daily move of the S&P 500 (^GSPC) on 16 October, 19 October and 26 October 1987 in units of its trailing one-year volatility, and what were its closes on those days?" %}

**The fall of 19 October 1987 was 19.4 times the standard deviation of the year before, and the next largest between 1929 and 2024 was 10.9 times, on 28 May 1962.** A fall of that size does not fit the statistics that risk models are built on.

Of the 24,109 trading days with a figure, 34 had a fall of more than five times. Under a normal distribution not one of them should have happened, which is [why a risk measure built on volatility alone understates days like these](/articles/risk-exposure-major-indices).

The usual explanation for the speed is a strategy called portfolio insurance. An investor with this insurance lowered the share of stocks in the portfolio as prices fell, mostly by selling index futures, and raised it as prices rose. It protects one investor. When many do the same, each fall brings out the next round of selling, and the three days before the Monday had given the models plenty to sell. Carlson describes one institution that sold $1.1 billion of shares that day in thirteen blocks. That is the reading of the official reports, and the closes show the speed and not who sold.

The index ended the Monday at its level of March 1986. It rose 5.3% on the Tuesday and 9.1% on the Wednesday, and fell 8.3% on the Monday after.

The large moves stayed for the rest of the year. In 1987 the index had moved 3% or more on one trading day before 19 October, and it did so on eight days between then and the end of the year.

## Hong Kong and Australia Lost Almost Half

Portfolio insurance was an American product, so it is worth looking at the markets that did not have it. Each index below is set at 100 on its last close before 19 October 1987, in its own currency:

{% capture code_world %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

markets = {
    "^GSPC": "United States", "^FTSE": "United Kingdom", "^N225": "Japan",
    "^HSI": "Hong Kong", "^AORD": "Australia", "^GSPTSE": "Canada",
}

# one index at a time, so that each keeps its own trading calendar
closes = {}
for ticker in markets:
    index_toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)
    close = index_toolkit.get_historical_data()["Close"].dropna().astype(float)
    close.index = close.index.astype(str)
    closes[ticker] = close

summary = {}
for ticker, close in closes.items():
    last_close = close.loc[:"1987-10-16"].iloc[-1]
    to_the_low = close.loc["1987-10-19":"1988-12-31"]
    summary[markets[ticker]] = {
        "Largest fall on one day": close.pct_change().loc["1987-10-19":"1987-12-31"].min(),
        "Fall to the low": to_the_low.min() / last_close - 1,
        "Date of the low": to_the_low.idxmin(),
        "First close above the level before the crash": close[(close.index > "1987-10-19") & (close > last_close)].index[0],
    }
summary = pd.DataFrame(summary).T

# each index with its last close before 19 October 1987 at 100
rebased = pd.DataFrame({markets[ticker]: close / close.loc[:"1987-10-16"].iloc[-1] * 100 for ticker, close in closes.items()})
rebased = rebased.loc["1987-10-01":"1987-12-31"].ffill()
```
{% endcapture %}
{% include ft-chart.html id="bm-world" src="/assets/data/article-charts.json" label="Share indices of the United States, the United Kingdom, Japan, Hong Kong, Australia and Canada from October to December 1987, with the last close before 19 October 1987 at 100" code=code_world mcp="What were the daily closes of the FTSE 100 (^FTSE), the Nikkei 225 (^N225), the Hang Seng (^HSI) and the All Ordinaries (^AORD) from 15 October to 30 October 1987, and how far did each fall between its close of 16 October 1987 and its lowest close before the end of 1987?" %}

**From their last close before the crash the Hang Seng fell 49.9% and Australia's All Ordinaries 46.3%, against 20.8% for the S&P 500.** Each figure runs to the lowest close of that market before the end of 1988.

The FTSE 100 lost 32.0%, Canada's index 21.1% and the Nikkei 225 20.2%. So the United States, where the selling strategy was used, had one of the smaller losses of the six.

The fall went round the clock. The All Ordinaries lost 25.0% on Tuesday 20 October and the Nikkei 14.9%, and the FTSE 100 lost more than a tenth on the Monday and again on the Tuesday. The Hong Kong exchange closed for the rest of the week, and the Hang Seng fell 33.3% on the day it reopened.

The way back differed more than the fall. The Nikkei was above its level before the crash on 6 April 1988 and the S&P 500 on 20 October 1988. The Hang Seng needed until 2 April 1991 and the All Ordinaries until 30 December 1993. A selling strategy used in New York and Chicago does not explain losses of almost half in markets without it. My reading is that it explains the speed in New York and that the size of the fall had a wider cause, and index closes can't say which.

## Earnings Rose 20.9% in the Year of the Crash

The low of the S&P 500 came on 4 December 1987, at 223.92, which was 33.5% below the record of August. Even so the index ended 1987 at 247.08, 2.0% above the close of 1986, because the fall took back a rise of the same year. The distance to the record, with the price next to the earnings and the length of every large fall in the other tabs:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])
days = list(sp500.index)

# each close as a percentage below the record of 25 August 1987
below_record = (sp500 / sp500.cummax() - 1).loc["1987-08-25":"1989-07-26"]
year_1987 = sp500.loc["1987-12-31"] / sp500.loc["1986-12-31"] - 1
next_record = sp500[(sp500.index > "1987-08-25") & (sp500 > sp500.loc["1987-08-25"])].index[0]
trading_days = days.index(next_record) - days.index("1987-08-25")

# price, twelve-month earnings and their ratio, with August 1987 at 100
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "P/E"]].astype(float)

parts = shiller.loc["1987-08":"1989-07"]
indexed = parts / parts.loc["1987-08"] * 100
split = parts.loc["1987-12"] / parts.loc["1987-08"] - 1
earnings_1987 = shiller["Earnings"].loc["1987-12"] / shiller["Earnings"].loc["1986-12"] - 1
earnings_1988 = shiller["Earnings"].loc["1988-12"] / shiller["Earnings"].loc["1987-12"] - 1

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
{% include ft-chart.html id="bm-recovery" src="/assets/data/article-charts.json" label="Distance of the S&P 500 to its record close of 25 August 1987 until 26 July 1989, its price, earnings and price-to-earnings ratio with August 1987 at 100, and the years from record to record after every fall of 20 percent or more" code=code_recovery mcp="What was the largest drawdown of the S&P 500 (^GSPC) between 25 August 1987 and 26 July 1989 and on which date was its low, and on which date did it first close above its close of 25 August 1987?" %}

**The earnings per share of the index were 20.9% higher in December 1987 than a year before, and they rose another 35.7% in 1988.** Splitting the fall shows where it came from. On Shiller's monthly prices the index was 26.8% lower in December 1987 than in August, while earnings were 13.8% higher. The whole fall, and more, was in the multiple, which went to 13.8 from 21.4.

The central bank spoke before the market opened on the Tuesday. The Federal Reserve said it was ready "[to serve as a source of liquidity](https://www.federalreservehistory.org/essays/stock-market-crash-of-1987){:target="_blank"} to support the economic and financial system", and its purchases of securities brought the federal funds rate to about 7% from over 7.5% the day before, according to Carlson. It also encouraged banks to keep lending to brokers on their usual terms. What that was worth can't be read from share prices.

With earnings rising, a lower multiple was enough. The index closed above its level of 16 October 1987 a year and a day after the crash, and on 26 July 1989 it closed at its first record since August 1987. That was 485 trading days after the old record, or 1.9 years.

That is short for a fall of this size. Between 1928 and 2024 the index fell 20% or more from a record 12 times. Three of those round trips were shorter and the one that began in 1929 took 25.0 years.

## Then and Now: In 1997 the Record Was Back in 28 Trading Days

The regulators' answer to 1987 was to stop trading when prices fall too fast. From 1988 a fall of 250 points in the Dow Jones Industrial Average halted trading on all securities markets for an hour, and a fall of 400 points for two hours. The first time these circuit breakers were used was Monday 27 October 1997. Both falls by trading day, with the close before each at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])
days = list(sp500.index)

# the index from 20 trading days before each fall to 61 after, with the close before the fall at 100
paths = {}
for label, day in (("1987", "1987-10-19"), ("1997", "1997-10-27")):
    position = days.index(day)
    paths[label] = pd.Series((sp500.iloc[position - 21 : position + 61] / sp500.iloc[position - 1] * 100).to_numpy(), index=range(-20, 62))
paths = pd.DataFrame(paths)

# the fall of 27 October 1997 in units of volatility, and the way back to the record of 7 October
econometrics = Econometrics(data=sp500.to_frame("S&P 500"))

moves = econometrics.get_move_significance(rounding=6)
moves.index = moves.index.astype(str)
fall_1997 = moves.loc["1997-10-27"]
below_record = sp500.loc["1997-10-27"] / sp500.loc["1997-10-07"] - 1
next_record = sp500[(sp500.index > "1997-10-27") & (sp500 > sp500.loc["1997-10-07"])].index[0]
trading_days = days.index(next_record) - days.index("1997-10-27")

# valuation at the time of each fall, and the earnings of the year after the fall of 1997
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Earnings", "CAPE"]].astype(float)

ten_year_ratio = shiller["CAPE"].loc[["1987-08", "1997-10"]]
earnings_after_1997 = shiller["Earnings"].loc["1998-10"] / shiller["Earnings"].loc["1997-10"] - 1
```
{% endcapture %}
{% include ft-chart.html id="bm-then-now" src="/assets/data/article-charts.json" label="The S&P 500 around its falls of 19 October 1987 and 27 October 1997, from 20 trading days before to 61 trading days after, with the close before each fall at 100" code=code_then_now mcp="How unusual was the daily move of the S&P 500 (^GSPC) on 27 October 1997 in units of its trailing one-year volatility, what was its close on 24, 27 and 28 October 1997, and on which date did it first close above its close of 7 October 1997?" %}

**On 27 October 1997 the index fell 6.9% and it closed at a record again on 5 December, 28 trading days later.** The fall was 7.2 times the standard deviation of the year before. It followed a week in which the Hang Seng lost 23.3% in four trading days, so this fall came from abroad as well.

The halts worked differently from what their designers had in mind, because the thresholds were in points and the Dow had more than tripled. The 250 points of 1988 had been 12% of the index, and the 350 points that applied in 1997 were reached at a fall of 4.54%, according to the [trading analysis of the Securities and Exchange Commission](https://www.sec.gov/news/studies/tradrep.htm){:target="_blank"}.

Trading stopped for half an hour at 2:36 in the afternoon, and a second threshold ended the session at 3:30, half an hour early. The Dow closed 7.18% lower. From 15 April 1998 the thresholds were percentages, starting at a fall of 10%.

The next day the index rose 5.1%. Valuation does not explain the fast recovery, because shares were far more expensive than ten years before: the price was 32.9 times the average earnings of the previous ten years in October 1997, against 18.3 in August 1987. Earnings do not explain it either. They were 5.9% lower twelve months later.

So a single day, however large, says little about what follows. The largest fall in the series was undone in under two years and one a third of its size in six weeks, while the smaller falls of October 1929 opened a loss that took 25 years. Two episodes are a small sample, and that is my reading of them. What I would watch after such a day is first the size of the move next to the volatility before it, which shows whether selling fed on itself. After that it is the earnings of the following year, and whether banks keep lending to the firms that have to settle the losses. In 1987 the first was extreme and the other two held.


### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, from S&P Dow Jones Indices via FinancialModelingPrep, and the daily closes of the FTSE 100, the Nikkei 225, the Hang Seng, the All Ordinaries and the S&P/TSX Composite from the same provider. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly: price, earnings, the long-term interest rate, the price-to-earnings ratio and the cyclically adjusted price-to-earnings ratio.

**How the series is built:** all six indices are price indices without dividends, in their own currency. Shiller's price is the average of the daily closes in a month, his earnings are those of the previous twelve months and his long-term interest rate is the yield on 10-year Treasury bonds. His ten-year ratio divides the real price by the average real earnings of the previous ten years.

**What I did to it:** daily moves are percentage changes of the close, and the volatility a move is compared with is the standard deviation of the 252 changes before it. I left out five closes of the S&P 500 (7 January 1931, 16 April, 16 May and 16 August 1935 and 10 October 1938) that jump 6% to 10% and are back the next day, which I read as errors in the series. A fall is counted from a record close to the lowest close before the next record. Each index in the third chart is divided by its last close before 19 October 1987, which for the FTSE 100 is the close of 15 October, and a market without trading on a day keeps its last close. The earnings yield is the inverse of the price-to-earnings ratio.

**Limits:** the indices are in local currency, so the comparison leaves out what exchange rates did to a foreign investor. Six markets are not the world, and the choice follows what the data provider has for 1987. The closes say nothing about trading during the day, when on 19 and 20 October many shares did not trade for hours. What the Federal Reserve, the exchanges and the regulators did comes from the sources named in the text, and its effect can't be measured from the prices. The figures for the Dow Jones Industrial Average are from the report of the Securities and Exchange Commission and are not in the charts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mark Carlson, "[A Brief History of the 1987 Stock Market Crash with a Discussion of the Federal Reserve Response](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf){:target="_blank"}" (Finance and Economics Discussion Series 2007-13, Federal Reserve Board), which goes through the week hour by hour and through what the central bank did. Richard Roll, "[The International Crash of October 1987](https://doi.org/10.2469/faj.v44.n5.19){:target="_blank"}" (Financial Analysts Journal, 1988), which compares the falls of 23 national markets and the trading arrangements of each. Robert Shiller, "[Investor Behavior in the October 1987 Stock Market Crash: Survey Evidence](https://doi.org/10.3386/w2446){:target="_blank"}" (NBER Working Paper 2446, 1987), a survey of investors on what they thought and did in the days of the crash.

{% include ft-charts-script.html %}
