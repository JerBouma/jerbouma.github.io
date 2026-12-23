---
title: "What Caused the 1929 Stock Market Crash and Its 86% Fall"
date: 2029-11-06 15:00:00 +0100
last_modified_at: 2028-08-15
permalink: /articles/stock-market-crash-1929
excerpt: "In the autumn of 1929 American shares crashed after years of buying with borrowed money, and the long fall that followed took 25 years to make good."
description: "What caused the 1929 stock market crash, in daily data: shares at 32.6 times ten-year earnings, a fall of 21.8% in two days and a loss of 86.2% by June 1932."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the late 1920s ordinary Americans bought shares with borrowed money while prices kept rising. The days in October 1929 that gave the crash its name were only the start."
cover:
  image: /assets/images/articles/stock-market-crash-1929/cover.jpg
  alt: "Black-and-white photograph of a dense crowd of men in hats and coats filling the street beside the New York Stock Exchange, with a policeman on the steps in the foreground."
  credit: "Crowds in the Wall Street district of New York, 24 October 1929, Associated Press, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Crowds_gathering_outside_New_York_Stock_Exchange.jpg"
  position: "50% 60%"
  creator: "Associated Press"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1929 the American stock market had been rising for most of a decade. The Dow Jones index had gone up six-fold since 1921, and ordinary people had come into the market through new brokerage houses, investment trusts (funds that hold shares for their investors) and margin accounts, which let them buy shares largely with borrowed money.[^fed29] Within a few weeks that autumn the mood turned to panic. This is the story of how that happened, and of why the worst of it came long after the days that gave the crash its name.

## Shares Bought With Borrowed Money

A buyer on margin typically put down a tenth of the price and borrowed the rest from a broker, with the shares as collateral. The broker in turn borrowed on the call money market, a market for loans that the lender could ask back at any time, where banks, companies and other lenders put growing sums to work.[^fed29] How much investors were willing to pay for a dollar of profit shows how far the optimism had gone. Robert Shiller's measure divides the price of the index by its average profits of the ten years before, both adjusted for inflation, so that one good or bad year does not distort it. By 1929 that ratio stood higher than at any time since the figures begin in 1881:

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

**By September 1929 shares cost more than twice what investors had paid, on average, for the same profits over the half century before.** The price had run far ahead of what the companies earned, and the ratio would not be that high again until the internet boom of the late 1990s.

The Federal Reserve saw the danger, but its leaders disagreed about what to do. The Board in Washington wanted to stop banks from lending to speculators by putting direct pressure on them. George Harrison of the Federal Reserve Bank of New York wanted to raise the interest rate instead, and the Board turned down his requests several times before it agreed in August 1929.[^fed29] By then brokers paid more than 8% a year for call money, while the companies whose shares were bought with it earned only about 5% of the share price a year. Holding shares on borrowed money only paid as long as prices kept going up.

## The Bankers Could Not Stop the Selling

The market reached its record in the middle of September, and for five weeks prices drifted lower without much alarm. In October the selling grew. A group of leading New York bankers, among them Charles Mitchell of National City Bank, publicly bought large blocks of shares at high prices to calm the market. It did not work, and investors began to sell in a rush.[^fed29] At the end of October the selling turned into a crash:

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

**On Monday 28 and Tuesday 29 October the index lost a fifth of its value.** Of all the days since 1928, only Black Monday of 19 October 1987, a crash I come back to at the end, was worse than that Monday. By the middle of November prices were almost half below the record.

Borrowed money is the usual explanation for the speed. When prices fall, a broker asks a margin buyer for more collateral. If the buyer can't deliver it, the broker sells the shares at whatever price the market offers, which pushes prices down further and puts the next margin buyer in trouble. That is my reading, taken from the accounts of the time. The daily prices show how fast it went, but not who sold.

When the crash came, the New York Fed acted largely on its own. It bought government securities, made it easier for banks to borrow from it, lowered its rate and told banks it would supply the money they needed. The Board and several other reserve banks complained that New York had gone beyond its authority, but the measures helped to contain the crisis in the short run.[^fed29]

## A Calm Winter, Then the Profits Went

At the end of 1929 the damage looked limited. Prices recovered over the winter, and by the spring of 1930 the index was less than a fifth below its record. Ford did slow production and send workers home, and people put off buying cars and other goods on credit, but as late as the autumn of 1930 a recovery seemed near.[^fed29] The hope of a recovery did not last:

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

**From that spring the index fell for more than two years, until it stood 86% below its record of 1929.** It did not go in a straight line. Three more times prices rallied by a fifth or more, and each rally ended lower than the one before.

This second fall had a different cause from the first. In the autumn of 1929 company profits were at a record, and prices fell because investors were no longer willing to pay as much for them. From 1930 the profits themselves collapsed, and by the end of 1932 they were about three quarters lower. The banking panics of the early 1930s closed thousands of banks, and prices in the shops fell. Companies sold less, and at lower prices, while their debts stayed the same.

How much of the Great Depression, the long slump of the 1930s, the crash itself caused is still debated among economic historians, and some see it as a symptom of a downturn that had already begun in the summer of 1929.[^fed29] Share prices can't settle that. What they do show is the order: first the valuation fell, and then the profits.

## A Quarter of a Century Back to the Record

A fall that deep needs the price to rise more than sevenfold before it is made good. How long that took depends on whether you count the change in shop prices and the dividends:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Dividend", "Consumer Price Index", "Real Price", "Real Total Return Price"]].astype(float)

# price, price after consumer prices and the same with dividends reinvested, against September 1929
since_1929 = shiller.loc["1929-09":"1958-12", ["Price", "Real Price", "Real Total Return Price"]]
since_1929 = since_1929 / since_1929.loc["1929-09"] - 1

# the same three as an index with September 1929 at 100, to December 2025
to_2025 = shiller.loc["1929-09":"2025-12", ["Price", "Real Price", "Real Total Return Price"]]
to_2025 = to_2025 / to_2025.loc["1929-09"] * 100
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
{% include ft-chart.html id="c29-recovery" src="/assets/data/article-charts.json" label="US shares against their level of September 1929, in dollars, adjusted for consumer prices, and adjusted with dividends reinvested, 1929 to 1958 and 1929 to 2025" code=code_recovery mcp="On which date did the S&P 500 (^GSPC) first close above its record close of 16 September 1929, and according to Robert Shiller's US stock market data in which month was its real total return price first above the level of September 1929, and how many times their level of September 1929 were its price, real price and real total return price in December 2025?" %}

**The index did not close above its record of 1929 until September 1954, 25 years later.** That is how the crash is usually remembered, but it overstates what a patient investor went through. Prices in the shops fell along with shares, so the loss in purchasing power was smaller than the loss in dollars. Next to that, companies kept paying dividends, which bought many more shares at the low prices of 1932.

With both counted, someone who had bought at the top and reinvested every dividend was back where they started late in 1936. That did not last. A new recession in 1937 sent shares down again, and during the Second World War the same investor fell far behind once more, before getting back above the start in 1945. After the war shop prices worked against shareholders. They rose quickly, so the share price alone, adjusted for them, was back only in 1958.

Over the long run the record of 1929 became a footnote. In December 2025 the index stood at about 219 times its level of September 1929 in dollars, and about 12 times after consumer prices. With dividends reinvested, the investor who had bought at the top in 1929 had about 370 times the purchasing power they started with.

## Then and Now: 1987 Fell Harder and Came Back Faster

Almost sixty years later, on Black Monday in October 1987, the index lost a fifth of its value in a single day, and for a few weeks it looked like 1929 all over again. What happened next was very different:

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

**After 1987 the index was at a new record in less than two years, and at the same point after 1929 it was more than half below its record.** Two things set 1987 apart. In August 1987, measured against ten years of profits, shares cost only a little over half as much as in September 1929. And the Federal Reserve spoke on the first morning after the crash, saying it was ready "to serve as a source of liquidity to support the economic and financial system".[^fed87]

Profits also went in opposite directions. A year after the record of 1987 the earnings of the index were almost half higher, while a year after the record of 1929 they were more than a quarter lower.

So the size of a crash says little about what follows it. The worst day in the series was made good in under two years, and the second worst opened a fall that took 25 years to make good. That is my reading of two episodes, and two is a small sample. What I would watch after a crash is the starting valuation and then the profits: the ten-year ratio shows how much of the price rests on optimism, and the profits of the following year show whether the economy underneath is giving way. Next to that, the cost of borrowing against shares compared with what they earn shows how many holders can be forced to sell. In 1929 both the high valuation and the costly borrowing were visible before October.

[^fed29]: [Federal Reserve History, "Stock Market Crash of 1929"](https://www.federalreservehistory.org/essays/stock-market-crash-of-1929){:target="_blank"}
[^fed87]: [Federal Reserve History, "Stock Market Crash of 1987"](https://www.federalreservehistory.org/essays/stock-market-crash-of-1987){:target="_blank"}

### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, from S&P Dow Jones Indices via FinancialModelingPrep. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, 1881 to 2024, and to December 2025 for the second tab of the fourth chart: price, earnings, dividends, consumer prices, the real total return price and the cyclically adjusted price-to-earnings ratio. The rates on call money, the discount rate of the Federal Reserve Bank of New York and the loans on securities of reporting member banks are monthly series of the NBER Macrohistory Database, read from FRED: the [rate on call money](https://fred.stlouisfed.org/series/M13001USM156NNBR){:target="_blank"} and the [loans on securities](https://fred.stlouisfed.org/series/M14074USM027NNBR){:target="_blank"}.

**How the series is built:** before March 1957 the S&P 500 is its predecessor, a composite of 90 shares that was calculated daily. It is a price index without dividends. Shiller's price is the average of the daily closes in a month, his earnings and dividends are those of the previous twelve months, interpolated between yearly figures for these years, and his ten-year ratio divides the real price by the average real earnings of the previous ten years. His real total return price reinvests the dividends every month.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record. Daily moves are percentage changes of the close, and the volatility a move is compared with is the standard deviation of the 252 changes before it. I left out five closes (7 January 1931, 16 April, 16 May and 16 August 1935 and 10 October 1938) that jump 6% to 10% and are back the next day, which I read as errors in the series. In the last chart the earnings are set at 100 in the month of each record, and the run-up before each record is measured over 428 trading days, the distance from the first close in the series to the record of 1929.

**Limits:** the daily series has no Saturday sessions, which the exchange held until 1952, so a Monday's change includes the Saturday before and counts of trading days in those years are counts of weekdays. The index of 1929 held 90 large companies, and the index of 1954 was not the same set. The return with dividends leaves out taxes and costs and assumes an investor who never had to sell. The loans on securities cover the banks that reported to the Federal Reserve and not the lenders outside them, and the three NBER series are not part of the charts. What the Federal Reserve and the bankers did comes from the sources in the notes, and its effect can't be measured from the prices.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene White, "[The Stock Market Boom and Crash of 1929 Revisited](https://doi.org/10.1257/jep.4.2.67){:target="_blank"}" (Journal of Economic Perspectives, 1990), which weighs the explanations for the boom and the crash and finds that most of them carry little. Peter Rappoport and Eugene White, "[Was There a Bubble in the 1929 Stock Market?](https://doi.org/10.1017/S0022050700013486){:target="_blank"}" (The Journal of Economic History, 1993), which uses the rates on brokers' loans as evidence of what lenders thought of share prices. Ellen McGrattan and Edward Prescott, "[The 1929 Stock Market: Irving Fisher Was Right](https://doi.org/10.1111/j.0020-6598.2004.00295.x){:target="_blank"}" (International Economic Review, 2004), which argues the opposite case, that shares were not overvalued in 1929.

{% include ft-charts-script.html %}
