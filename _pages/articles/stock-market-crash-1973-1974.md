---
title: "1973-1974 Stock Market Crash: Profits Rose, Shares Fell 48%"
date: 2028-11-07 15:00:00 +0100
last_modified_at: 2028-11-07
permalink: /articles/stock-market-crash-1973-1974
excerpt: "Between 11 January 1973 and 3 October 1974 the S&P 500 fell 48.2%, while the earnings of its companies rose 39.2%. After inflation the loss was 53.5%, and it grew to 59.6% by July 1982."
description: "The 1973-1974 stock market crash in data: the S&P 500 fell 48.2% while earnings rose 39.2%, the Nifty Fifty lost half, and after inflation the loss lasted until 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "The favourite growth shares of 1972 were called one-decision stocks: you bought them and never sold. Two years later the market had halved, in a period when company profits kept growing."
key_points:
  - "The S&P 500 closed at a record of 120.24 on 11 January 1973 and at 62.28 on 3 October 1974, a fall of 48.2% in 436 trading days. The next record came on 17 July 1980."
  - "Between January 1973 and September 1974 the earnings per share of the index rose 39.2%, and the price paid for them fell to 7.5 times earnings from 18.1. Inflation went to 12.3% from 3.6%."
  - "After consumer prices the index lost 53.5% by December 1974 and 59.6% by July 1982. It was back at its level of January 1973 in August 1987, 175 months later."
cover:
  image: /assets/images/articles/stock-market-crash-1973-1974/cover.jpg
  alt: "Colour photograph of two office towers in lower Manhattan as dark silhouettes against a hazy orange sky, with the sun low behind them."
  credit: "Office buildings in lower Manhattan at sunset, May 1973, Chester Higgins Jr. for the Environmental Protection Agency's Documerica project, US National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:OFFICE_BUILDINGS_IN_LOWER_MANHATTAN_AT_SUNSET_-_NARA_-_548383.jpg"
  position: "50% 50%"
  creator: "Chester Higgins Jr."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 11 January 1973 the S&P 500 closed at a record of 120.24. On 3 October 1974, 436 trading days later, it closed at 62.28, which is 48.2% lower. Of the 12 falls of 20% or more from a record between 1928 and 2024, only those that started in 1929, 2000 and 2007 went deeper.

What caused the 1973-1974 stock market crash? Investors paid far less for the same profits. Between January 1973 and September 1974 the earnings per share of the index rose 39.2%, and the price paid for a dollar of those earnings fell by more than half, in the two years in which inflation went to 12.3% from 3.6%. The shares that had been bought at any price, the growth companies known as the Nifty Fifty, fell about as far as the rest. A market can lose half its value with profits intact when the rate at which those profits are valued changes, and inflation then takes a further part of what is left. I follow the episode with the daily closes of the S&P 500 and of 21 Nifty Fifty shares, and with Robert Shiller's monthly data on the earnings, valuation and consumer prices behind the index from 1950 to 2015.

## The Favourites Cost 41.9 Times Earnings, the Index 18.9

The Nifty Fifty were about 50 large American growth companies, among them IBM, Xerox, Polaroid, Coca-Cola and McDonald's, that institutional investors held as 'one-decision' shares: bought once and never sold. Jeremy Siegel, who studied the list kept by Morgan Guaranty Trust, found that in December 1972 these shares [cost 41.9 times their earnings on average, against 18.9 for the S&P 500](https://www.aaii.com/journal/article/valuing-growth-stocks-revisiting-the-nifty-fifty){:target="_blank"}. Polaroid stood at more than 90 times earnings and Xerox at 45.8.

The index as a whole was less extreme. A measure that looks through the business cycle is Shiller's cyclically adjusted price-to-earnings ratio, the price divided by the average earnings of the previous ten years, both adjusted for inflation. The ratio from 1950 to 1985, with the price against twelve-month earnings in the second tab:

{% capture code_valuation %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Dividend", "P/E", "CAPE"]].astype(float)

# price divided by ten years of real earnings, and by twelve-month earnings
valuation = shiller.loc["1950-01":"1985-12", ["CAPE", "P/E"]]
at_record = shiller.loc["1973-01", ["CAPE", "P/E"]]
average_1881_1972 = shiller["CAPE"].loc["1881-01":"1972-12"].mean()
high_before = shiller["CAPE"].loc["1950-01":"1972-12"].agg(["max", "idxmax"])
dividend_yield = shiller["Dividend"].loc["1972-12"] / shiller["Price"].loc["1972-12"]

# the rise of the index from its low of 26 May 1970 to the record of 11 January 1973
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
rise = sp500.loc["1973-01-11"] / sp500.loc["1970-05-26"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nf-valuation" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio and price-to-earnings ratio of US shares, 1950 to 1985" code=code_valuation mcp="According to Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite in January 1966, January 1973 and December 1974, and what was its average from 1881 to 1972?" %}

**In December 1972 the Nifty Fifty cost 41.9 times their earnings, more than twice the 18.9 of the index.** On ten-year earnings the index stood at 18.7 in January 1973. That was above its average of 15.2 between 1881 and 1972 and below the 24.1 of January 1966, so the market as a whole was dear without being at a record.

The gap between the two tells where the optimism sat. The index had risen 73.5% from its low of 26 May 1970 to the record, and a large part of the money had gone to a short list of companies whose profits had grown every year. The reasoning was that for a company that keeps growing, the price you pay matters little. With a dividend of 1.1% of the price on the Nifty Fifty, according to Siegel, nearly all of the return had to come from that growth.

## The Index Lost 48.2% in 436 Trading Days

There was no single day that gave this fall its name. The index fell 17.4% in 1973 and 29.7% in 1974, month after month, with rallies in between. The daily closes from 1972 to 1975, with the distance to the record in the second tab:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)

index = sp500.loc["1972-01-03":"1975-12-31"]

# each close against the record of 11 January 1973, to the next record
below_record = (sp500 / sp500.loc["1973-01-11"] - 1).loc["1973-01-11":"1980-07-17"]
fall = sp500.loc["1974-10-03"] / sp500.loc["1973-01-11"] - 1
trading_days = days.index("1974-10-03") - days.index("1973-01-11")
first_20_percent = below_record[below_record <= -0.20].index[0]
years = sp500.groupby(sp500.index.str[:4]).last().pct_change().loc["1973":"1975"]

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
{% include ft-chart.html id="nf-fall" src="/assets/data/article-charts.json" label="Daily close of the S&P 500, 1972 to 1975, and its distance to the record close of 11 January 1973 until the next record in July 1980" code=code_fall mcp="What was the largest drawdown of the S&P 500 (^GSPC) between 11 January 1973 and 31 December 1975, on which date was its low, and on which date did it first close above its close of 11 January 1973 again?" %}

**From the record of 11 January 1973 to the low of 3 October 1974 the index fell 48.2%, in 436 trading days.** A fall of 20% from a record is the usual threshold for a bear market, and the index passed it on 27 November 1973, five weeks after the Arab oil producers announced their embargo. The embargo and the production cuts that came with it [nearly quadrupled the price of oil](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}, to $11.65 a barrel in January 1974 from $2.90, and the American economy was in recession [from November 1973 to March 1975](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}.

The way back took far longer than the way down. From the low the index rose 44.8% by the end of 1975, and that left it 25.0% below the record. Its first close above 120.24 came on 17 July 1980, seven and a half years after the record. A drawdown, the distance of a price to its highest earlier level, measures that wait, which is [what volatility leaves out of a fall that runs over years](/articles/risk-exposure-major-indices).

## Disney Lost 81.4%, and the Favourites Fell as Far as the Index

The favourites fell with the rest of the market. Of the Nifty Fifty, 21 have a daily price history under the same listing from 1972. Their change in price between the record and the low of the index, with the same shares held to the end of 1982 in the second tab:

{% capture code_shares %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

tickers = ["DIS", "AXP", "KO", "MCD", "PEP", "XRX", "BAX", "BMY", "GE", "IFF", "IBM",
           "PFE", "MRK", "MMM", "MO", "PG", "JNJ", "TXN", "HAL", "LLY", "SLB"]

companies = Toolkit(tickers, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-01", end_date="1982-12-31", benchmark_ticker=None)

shares = companies.get_historical_data()["Close"].astype(float)
shares.index = shares.index.astype(str)
shares = shares[tickers].ffill()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-01", end_date="1982-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)

# from the record close of the index to its lowest close
change = (shares.loc["1974-10-03"] / shares.loc["1973-01-11"] - 1).sort_values()
index_change = sp500.loc["1974-10-03"] / sp500.loc["1973-01-11"] - 1
summary = {"mean": change.mean(), "median": change.median(), "fell more than the index": (change < index_change).sum()}

# an equal amount in each share on 11 January 1973, never traded, next to the index
held = (shares.loc["1973-01-11":"1982-12-31"] / shares.loc["1973-01-11"]).mean(axis=1) * 100
basket = pd.DataFrame({"21 shares": held, "S&P 500": sp500.loc["1973-01-11":"1982-12-31"] / sp500.loc["1973-01-11"] * 100}).dropna()
lowest = basket.agg(["min", "idxmin"])
below_start_in_1982 = (shares.loc["1982-12-31"] < shares.loc["1973-01-11"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="nf-shares" src="/assets/data/article-charts.json" label="Change in the price of 21 Nifty Fifty shares and the S&P 500 between 11 January 1973 and 3 October 1974, and the shares held in equal amounts until the end of 1982" code=code_shares mcp="How much did the share prices of Walt Disney (DIS), Coca-Cola (KO), McDonald's (MCD), IBM and Xerox (XRX) and the S&P 500 (^GSPC) change between their closes of 11 January 1973 and 3 October 1974?" %}

**Walt Disney lost 81.4% between those two dates, and the 21 shares lost 50.9% on average, against 48.2% for the index.** American Express, Coca-Cola, McDonald's and PepsiCo each lost between 64.8% and 73.6%. At the other end stood the two oil service companies on the list, Schlumberger and Halliburton, which lost 18.0% and 32.7% in the months in which the oil price quadrupled.

The favourites did not protect their holders, and they did not fall much further than the rest either. In total 13 of the 21 fell more than the index. The 21 flatter the list, because the companies that were taken over or went bankrupt later are not among them, and Polaroid, Avon Products and Eastman Kodak belong to that group.

Held without trading, an equal amount in each of the 21 shares was worth 48.7% of the starting sum on 4 October 1974. It was back above that sum on 28 July 1980, the same month as the index, and at the end of 1982 it stood 24.5% above it, against 17.0% for the index. Eight of the 21 shares were below their price of January 1973 at that point, and Xerox was 75.3% below it. Siegel followed the full list to August 1998 and found that it had returned 12.2% a year and nearly matched the S&P 500. On his numbers the group as a whole was worth roughly what was paid for it in 1972, which says little about any single name on it.

## Earnings Rose 39.2% While the Multiple Fell 58.7%

A share price is the earnings per share times the multiple investors pay for them, so a fall in the price can be split into those two parts. The split from January 1973, with inflation and what shares and bonds yielded in the second tab:

{% capture code_split %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "Consumer Price Index", "Long Interest Rate", "P/E"]].astype(float)

# price, twelve-month earnings and their ratio, with January 1973 at 100
parts = shiller.loc["1973-01":"1976-12", ["Price", "Earnings", "P/E"]]
indexed = parts / parts.loc["1973-01"] * 100
split = parts.loc["1974-09"] / parts.loc["1973-01"] - 1

# earnings after consumer prices, and the fall in earnings that followed
real_earnings = shiller["Earnings"] / shiller["Consumer Price Index"]
real_change = real_earnings.loc["1974-09"] / real_earnings.loc["1973-01"] - 1
after_peak = shiller["Earnings"].loc["1975-09"] / shiller["Earnings"].loc["1974-09"] - 1

# inflation over twelve months, the 10-year bond yield and the earnings yield of shares
rates = pd.DataFrame({
    "Inflation": shiller["Consumer Price Index"].pct_change(12),
    "Bond yield": shiller["Long Interest Rate"],
    "Earnings yield": 1 / shiller["P/E"],
}).loc["1968-01":"1982-12"]
```
{% endcapture %}
{% include ft-chart.html id="nf-split" src="/assets/data/article-charts.json" label="Price, earnings and price-to-earnings ratio of US shares from January 1973 to December 1976, and US inflation, the 10-year bond yield and the earnings yield of shares from 1968 to 1982" code=code_split mcp="According to Robert Shiller's US stock market data, what were the price, the twelve-month earnings per share and the price-to-earnings ratio of the S&P Composite in January 1973 and in September 1974?" %}

**Between January 1973 and September 1974 the earnings per share of the index rose 39.2% and the multiple paid for them fell 58.7%, to 7.5 from 18.1.** The monthly price fell 42.5% over those months, so the whole of the fall, and more, came from the multiple. Even after consumer prices the earnings were 17.2% higher.

Inflation is the usual explanation for a multiple that falls this far. Consumer prices were 3.6% higher than a year before in January 1973 and 12.3% higher in December 1974. The yield on a 10-year government bond rose to 8.04% in September 1974 from 6.46%, and the earnings yield of shares, the earnings divided by the price, went to 13.4% from 5.5%. Investors asked for a far higher return on shares than before, and a higher required return on the same earnings means a lower price.

Why they asked for that much more is an open question. Franco Modigliani and Richard Cohn argued in 1979 that investors made a mistake, by valuing earnings that grow with inflation at an interest rate that already includes inflation. Others read the low multiples as payment for the risks of the decade. The data shows the timing, with the multiple and inflation moving in opposite directions, and it can't tell the two explanations apart.

The profits did give way later. In the twelve months to September 1975 the earnings per share fell 14.8%, which was the recession arriving in the accounts. By then the index was already well above its low.

## After Inflation the Loss Was 53.5%, and 59.6% by 1982

A fall of 48.2% in dollars understates what happened to the buying power of an investor, because consumer prices rose 21.8% between January 1973 and December 1974. The level of January 1973 as a starting point, for the price in dollars, the price after consumer prices and the price after consumer prices with dividends reinvested:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Consumer Price Index", "Real Price", "Real Total Return Price"]].astype(float)

# price, price after consumer prices and the same with dividends reinvested, against January 1973
since_1973 = shiller.loc["1973-01":"1992-12", ["Price", "Real Price", "Real Total Return Price"]]
since_1973 = since_1973 / since_1973.loc["1973-01"] - 1
lowest = since_1973.agg(["min", "idxmin"])
first_above = since_1973.iloc[1:].apply(lambda column: column[column > 0].index[0])
last_below = since_1973.apply(lambda column: column[column < 0].index[-1])

consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].loc["1973-01"]
```
{% endcapture %}
{% include ft-chart.html id="nf-real" src="/assets/data/article-charts.json" label="US shares as a percentage above or below their level of January 1973, in dollars, adjusted for consumer prices, and adjusted with dividends reinvested, 1973 to 1992" code=code_real mcp="According to Robert Shiller's US stock market data, how far did the real price of the S&P Composite fall between January 1973 and December 1974 and between January 1973 and July 1982, and in which month was it first above its level of January 1973 again?" %}

**After consumer prices the index was 53.5% below its level of January 1973 in December 1974, and 59.6% below it in July 1982.** The first number belongs to the bear market and the second to the rest of the decade. In July 1980 the price in dollars was back at its level of 1973, and after consumer prices it was 47.9% below it.

The low after inflation came in July 1982, when consumer prices stood at 2.3 times their level of January 1973. Between the record of January 1973 and the next one in July 1980 the index went nowhere in dollars, and consumer prices rose 94.1% over those years.

Dividends made up part of it. With every dividend reinvested the loss after inflation was 50.1% in December 1974, and that investor was back at the buying power of the start in January 1985, twelve years later. The price alone, after consumer prices, first passed its level of January 1973 in August 1987, 175 months after the record, and it fell back under it in the crash of that October. It stayed above from April 1991.

## Then and Now: After 2000 the Same Loss Came From Earnings

The fall that looks most like 1973 in size started on 24 March 2000, when the S&P 500 closed at a record of 1,527.46. On 9 October 2002, 637 trading days later, it was 49.1% lower, against 48.2% after 436 days in 1974. Both falls by trading day, with the price after inflation and the earnings in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)

# the change since each record close, by trading day
paths = {}
for label, record in (("1973", "1973-01-11"), ("2000", "2000-03-24")):
    position = days.index(record)
    paths[label] = pd.Series((sp500.iloc[position : position + 701] / sp500.iloc[position] - 1).to_numpy())
paths = pd.DataFrame(paths)
lowest = paths.agg(["min", "idxmin"])

# the real price and the twelve-month earnings over the 180 months after each monthly high
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "Consumer Price Index", "Real Price", "P/E", "CAPE"]].astype(float)
months = list(shiller.index)

after = {}
for label, month in (("1973", "1973-01"), ("2000", "2000-08")):
    position = months.index(month)
    after[f"Real price {label}"] = (shiller["Real Price"].iloc[position : position + 181] / shiller["Real Price"].iloc[position] - 1).to_numpy()
    after[f"Earnings {label}"] = (shiller["Earnings"].iloc[position : position + 181] / shiller["Earnings"].iloc[position] * 100).to_numpy()
after = pd.DataFrame(after)
months_to_recover = {label: int((after[f"Real price {label}"].iloc[1:] > 0).idxmax()) for label in ("1973", "2000")}

# the fall from August 2000 to February 2003 split into earnings and the multiple
split_2000 = shiller.loc["2003-02", ["Price", "Earnings", "P/E"]] / shiller.loc["2000-08", ["Price", "Earnings", "P/E"]] - 1
consumer_prices = shiller["Consumer Price Index"].loc["2003-02"] / shiller["Consumer Price Index"].loc["2000-08"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nf-then-now" src="/assets/data/article-charts.json" label="The S&P 500 after its record closes of 11 January 1973 and 24 March 2000, with its price after inflation and its earnings after each" code=code_then_now mcp="How far did the S&P 500 (^GSPC) fall from its record close of 24 March 2000 to its low of 9 October 2002, and how does that compare with its fall from 11 January 1973 to 3 October 1974?" %}

**Between August 2000 and February 2003 the earnings per share of the index fell 44.6% and the multiple paid for them hardly moved, at 28.5 against 28.0.** The monthly price fell 43.7% over those months, about as much as the 43.4% between January 1973 and December 1974. In 1974 investors had paid less than half as much for profits that were intact, and after 2000 they paid the same multiple for profits that had nearly halved.

The start was different as well. In August 2000 the index cost 42.9 times its ten-year earnings, against 18.7 in January 1973, and the high valuations were spread over the technology part of the whole market where in 1972 they sat in a list of 50 names. Inflation played almost no part: consumer prices rose 6.0% between August 2000 and February 2003, against 21.8% in the two years after January 1973.

After inflation the two episodes lasted about equally long. The price after consumer prices was back at its level of August 2000 in November 2014, 171 months later, and after 1973 that took 175 months. On the way it fell to 58.6% below the start in March 2009, in the next bear market, which is close to the 59.6% of July 1982.

Two episodes are a small sample, and that is the main limit of this comparison. What they share is that a fall by half in the index took about 14 years to make good in buying power, by two different routes. What I would watch is which route a fall is taking. The price-to-earnings ratio next to inflation and the 10-year bond yield shows whether the multiple is carrying the loss, as in 1974, and the twelve-month earnings show whether the profits are, as in 2002. Next to that, a loss that runs over years should be read after consumer prices. On the same monthly prices the loss of 1974 was 43.4% in dollars and 53.5% in buying power.


### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, from S&P Dow Jones Indices via FinancialModelingPrep, and the daily closing prices of 21 shares from 1 December 1972 to 31 December 1982 from the same provider. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, 1881 to 2015: price, earnings, dividends, consumer prices, the 10-year government bond yield, the real price, the real total return price and the cyclically adjusted price-to-earnings ratio. The valuation of the Nifty Fifty, its dividend yield and its return to 1998 come from Jeremy Siegel's study linked in the text.

**How the series is built:** the S&P 500 is a price index without dividends. Shiller's price is the average of the daily closes in a month, his earnings and dividends are those of the previous twelve months, interpolated between quarterly figures, and his ten-year ratio divides the real price by the average real earnings of the previous ten years. His real total return price reinvests the dividends every month. The share prices are adjusted for later share splits and leave out dividends.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record. The 21 shares are the Nifty Fifty names for which the provider has a daily history under the same listing from 1972: Walt Disney, American Express, Coca-Cola, McDonald's, PepsiCo, Xerox, Baxter, Bristol-Myers, General Electric, International Flavors & Fragrances, IBM, Pfizer, Merck, 3M, Philip Morris, Procter & Gamble, Johnson & Johnson, Texas Instruments, Halliburton, Eli Lilly and Schlumberger. Their average is a plain average, and the held portfolio puts an equal amount in each on 11 January 1973 and never trades. Inflation is the change in consumer prices over twelve months, and the earnings yield is the inverse of the price-to-earnings ratio. In the last chart month 0 is the month with the highest monthly average price, January 1973 and August 2000, which for 2000 is five months after the daily record.

**Limits:** there was never an official Nifty Fifty list, and the 21 shares are the ones that kept their listing, so the companies that did worst afterwards are missing. Monthly averages show smaller falls than daily closes: 43.4% against 48.2% for 1973 to 1974. The return with dividends leaves out taxes and costs. The split into earnings and multiple is an accounting identity and says nothing about cause, and the link with inflation rests on timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeremy Siegel, "[Valuing Growth Stocks: Revisiting the Nifty Fifty](https://www.aaii.com/journal/article/valuing-growth-stocks-revisiting-the-nifty-fifty){:target="_blank"}" (AAII Journal, 1998), which follows the 50 shares from December 1972 to August 1998 and asks what price each was worth in hindsight. Franco Modigliani and Richard Cohn, "[Inflation, Rational Valuation and the Market](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"}" (Financial Analysts Journal, 1979), which argues that investors undervalued shares in the 1970s by discounting real earnings at nominal interest rates. Eugene Fama and William Schwert, "[Asset Returns and Inflation](https://doi.org/10.1016/0304-405X(77)90014-9){:target="_blank"}" (Journal of Financial Economics, 1977), which measures how poorly shares did as a hedge against inflation.

{% include ft-charts-script.html %}
