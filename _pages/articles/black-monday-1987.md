---
title: "Black Monday 1987: What Happened When Stocks Fell 20.5%"
date: 2032-11-02 15:00:00 +0100
last_modified_at: 2030-08-13
permalink: /articles/black-monday-1987
excerpt: "On one Monday in October 1987 American shares lost a fifth of their value. Less than two years later they were at a record again."
description: "What happened on Black Monday 1987, in daily data: the S&P 500 fell 20.5% on 19 October, 19.4 times the size of a normal day's move, and set a record again within two years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the autumn of 1987 American shares had been rising for five years and new computer strategies promised investors a floor under their losses. One Monday in October tested that promise."
cover:
  image: /assets/images/articles/black-monday-1987/cover.jpg
  alt: "Black-and-white photograph of the floor of the Amsterdam stock exchange seen from above, with one trader putting an arm around another, a third looking on and two men writing at a desk with telephones."
  credit: "Amsterdam stock exchange after the fall in share prices, 21 October 1987, Bart Molendijk / Anefo, Nationaal Archief, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Effectenbeurs_Amsterdam_na_koersval,_Bestanddeelnr_934-1094.jpg"
  position: "50% 40%"
  creator: "Bart Molendijk / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the summer of 1987 Wall Street had been rising for five years. Pension funds had brought new money into shares, tax breaks on the debt used for takeovers had lifted the price of any company that might be bought, and a new kind of computer trading promised large investors that they could limit their losses if the market turned.[^carlson] On Monday 19 October 1987 the market turned, and the S&P 500 had the worst day in its history.

What happened that day, and why did it do so little lasting harm? I follow the episode with the daily closes of the S&P 500 from the late 1920s, the closes of five other stock markets and Robert Shiller's monthly data on the earnings of American companies.

## A Bull Market That Ran Ahead of Its Profits

Through the first months of 1987 share prices climbed far faster than the profits of the companies behind them, and some commentators warned in the press that the market had become too expensive.[^carlson] At the same time interest rates were rising around the world. A growing American trade deficit and a weaker dollar raised fears of inflation, and of higher interest rates at home to fight it. Prices kept going up all the same:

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

**By August a buyer of American shares paid more for each dollar of profit than at any time since the early 1960s.** That might have been easier to defend if savings had paid little, but bond yields had risen over those same months. One way to compare the two is the earnings yield, the profit of a share as a percentage of its price. In August 1987 a 10-year government bond paid about four percentage points more than that, roughly twice the usual gap of the years before. A higher bond yield also makes profits that lie years ahead worth less today, and shares had risen anyway.

The selling began on a Wednesday in the middle of October. A committee of the House of Representatives had filed a bill to end the tax benefits of financing takeovers with debt, which made it less likely that many companies would be bought at a premium. The same morning the trade deficit for August came out well above expectations, so the dollar fell and interest rates rose.[^carlson] Shares fell for the rest of the week, and by Friday's close the index had lost a sixth of its value since the summer. On the Saturday, Treasury Secretary James Baker publicly threatened to let the dollar fall further to narrow the trade deficit.[^fedhistory]

## Selling That Fed on Itself

The new computer trading was called portfolio insurance. A fund that bought it followed a model that cut the share of stocks in its portfolio as prices fell and raised it as they rose, mostly by selling or buying futures on the stock index in Chicago rather than the shares themselves. For a single investor this could work like a floor under the losses. The worry was about many investors doing it at once, and a week before the crash the Wall Street Journal had printed it: in a falling market, this strategy "could snowball into a stunning rout for stocks".[^carlson] The three days of losses had left the models with plenty still to sell when the market opened on Monday:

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

**Nothing in the history of the index comes close to that Monday.** A fall is easiest to judge next to the size of an ordinary day, which is what volatility measures: how far the index usually moves from one day to the next. By that yardstick Black Monday was almost twice as extreme as the next worst day since 1929, and far beyond what the bell curve that most risk models start from allows. That is [why a risk measure built on volatility alone understates days like these](/articles/risk-exposure-major-indices).

Inside the exchange the system broke down. Many specialists, the traders who had to keep a market in each stock, did not start trading in their shares during the first hour because there were so many more sellers than buyers. Trades were reported more than an hour late, so investors did not know whether their orders had gone through. One large institution sold shares in thirteen blocks of just under $100 million each over the day.[^carlson] Many of the largest sellers ran portfolio insurance, which is why the official reports pointed to it for the speed of the fall. The daily closing prices show that speed, but not who sold.

## The Crash Went Round the World

If computer selling in New York and Chicago caused the crash, the markets that did not use it should have done better. They did not, and the fall moved from one time zone to the next. Each market from its last close before the crash:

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

**Hong Kong and Australia lost about half of their value, more than twice as much as New York.** Because of the great storm in the south of England, London had published no index on the Friday before. Its index then fell more than a tenth on the Monday and again on the Tuesday. The Hong Kong exchange shut for the rest of the week, and when it opened again its index lost a third in one day.

The way back was even more uneven than the fall. Tokyo was above its level before the crash within six months, while Hong Kong took until 1991 and Australia until the end of 1993. A selling strategy used in New York does not explain losses of half in markets that hardly knew it. My reading is that portfolio insurance explains the speed of the fall in New York, but that the size of the fall had a wider cause, one that index closes alone can't name.

## The Fed Kept the Money Flowing

Before the markets opened on the Tuesday, the Federal Reserve put out one sentence. Alan Greenspan had been its chairman for barely two months, and the statement said the Fed affirmed "its readiness to serve as a source of liquidity to support the economic and financial system".[^fedhistory] Next to that, the New York Fed telephoned the heads of the large banks and urged them to keep lending to brokers, who needed cash to settle the losses of the day before. Citicorp's lending to securities firms rose to several times its usual level that day.[^carlson] Trading stayed chaotic. Index futures and options in Chicago stopped for about an hour around midday, and in the afternoon one company after another announced that it would buy back its own shares. How the prices came back, and what happened to the profits underneath them:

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

**The companies behind the index earned more in the year of the crash than the year before, and more again the year after.** Their profits rose by about a fifth in 1987 and by more than a third in 1988. What fell was the price investors were willing to pay for those profits, which went from about 21 times earnings in August to about 14 by December. Once that adjustment was made, rising profits were enough to carry the index up again, and it set a new record in the summer of 1989.

The crash was not followed by a recession or by a banking crisis.[^fedhistory] What the Fed's statement and phone calls were worth can't be read from share prices, so I leave open how much credit they deserve.

## Then and Now: The First Test of the Circuit Breakers

The official answer to 1987 was to stop trading when prices fall too fast, so that buyers and sellers get time to think. From 1988 a large fall in the Dow Jones Industrial Average halted trading on all American markets. These circuit breakers were first used on Monday 27 October 1997, a week after the Asian financial crisis had reached Hong Kong and its index had collapsed. The two falls side by side:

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

# the index from the year of the crash to the end of 2025, month-end closes
recent = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-12-01", end_date="2025-12-31", benchmark_ticker=None)
since_1987 = recent.get_historical_data()["Close"].dropna().astype(float)
since_1987.index = since_1987.index.astype(str)
times_before_the_crash = since_1987.loc["2025-12-31"] / since_1987.loc["1987-10-16"]
since_1987 = since_1987.loc["1987-01-01":"2025-12-31"]
since_1987 = since_1987.groupby(since_1987.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="bm-then-now" src="/assets/data/article-charts.json" label="The S&P 500 around its falls of 19 October 1987 and 27 October 1997, from 20 trading days before to 61 trading days after, with the close before each fall at 100, and its month-end close from January 1987 to December 2025" code=code_then_now mcp="How unusual was the daily move of the S&P 500 (^GSPC) on 27 October 1997 in units of its trailing one-year volatility, what was its close on 24, 27 and 28 October 1997, on which date did it first close above its close of 7 October 1997, and what were its closes on 16 October 1987 and 31 December 2025?" %}

**The fall of 1997 was about a third the size of Black Monday, and the index was at a record again about six weeks later.** The halts did not work out as their designers had planned. Their thresholds were set in points, and by 1997 the Dow had more than tripled, so they now kicked in after a much smaller fall. Trading stopped for half an hour in the afternoon, a second threshold ended the session early, and the next day the index bounced back.[^sec] From the spring of 1998 the thresholds were set as percentages of the index.

Shares in 1997 were in fact far more expensive next to their past profits than they had been in 1987, and the profits of the following year fell. So neither valuation nor earnings explain the quick recovery of 1997, and a single day, however large, says little about what follows. After a day like that I would look first at whether the selling fed on itself, then at how profits fared the next year and at whether banks kept lending to the firms that had to pay for the losses. In 1987 the first went as badly as it ever has, while profits and bank lending held up. Two episodes are a small sample, and that is my reading of them.

At the end of December 2025 the S&P 500 stood about 24 times higher than on the Friday before Black Monday, in prices alone and without dividends.

[^carlson]: [Mark Carlson, A Brief History of the 1987 Stock Market Crash, Federal Reserve Board, 2007](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf){:target="_blank"}
[^fedhistory]: [Federal Reserve History, Stock Market Crash of 1987](https://www.federalreservehistory.org/essays/stock-market-crash-of-1987){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, Trading Analysis of October 27 and 28, 1997](https://www.sec.gov/news/studies/tradrep.htm){:target="_blank"}

### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, and up to 31 December 2025 for the second tab of the last chart, from S&P Dow Jones Indices via FinancialModelingPrep, and the daily closes of the FTSE 100, the Nikkei 225, the Hang Seng, the All Ordinaries and the S&P/TSX Composite from the same provider. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly: price, earnings, the long-term interest rate, the price-to-earnings ratio and the cyclically adjusted price-to-earnings ratio.

**How the series is built:** all six indices are price indices without dividends, in their own currency. Shiller's price is the average of the daily closes in a month, his earnings are those of the previous twelve months and his long-term interest rate is the yield on 10-year Treasury bonds. His ten-year ratio divides the real price by the average real earnings of the previous ten years.

**What I did to it:** daily moves are percentage changes of the close, and the volatility a move is compared with is the standard deviation of the 252 changes before it. I left out five closes of the S&P 500 (7 January 1931, 16 April, 16 May and 16 August 1935 and 10 October 1938) that jump 6% to 10% and are back the next day, which I read as errors in the series. A fall is counted from a record close to the lowest close before the next record. Each index in the third chart is divided by its last close before 19 October 1987, which for the FTSE 100 is the close of 15 October, and a market without trading on a day keeps its last close. The earnings yield is the inverse of the price-to-earnings ratio.

**Limits:** the indices are in local currency, so the comparison leaves out what exchange rates did to a foreign investor. Six markets are not the world, and the choice follows what the data provider has for 1987. The closes say nothing about trading during the day, when on 19 and 20 October many shares did not trade for hours. What the Federal Reserve, the exchanges and the regulators did comes from the sources in the notes, and its effect can't be measured from the prices. The figures for the Dow Jones Industrial Average are from the report of the Securities and Exchange Commission and are not in the charts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mark Carlson, "[A Brief History of the 1987 Stock Market Crash with a Discussion of the Federal Reserve Response](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf){:target="_blank"}" (Finance and Economics Discussion Series 2007-13, Federal Reserve Board), which goes through the week hour by hour and through what the central bank did. Richard Roll, "[The International Crash of October 1987](https://doi.org/10.2469/faj.v44.n5.19){:target="_blank"}" (Financial Analysts Journal, 1988), which compares the falls of 23 national markets and the trading arrangements of each. Robert Shiller, "[Investor Behavior in the October 1987 Stock Market Crash: Survey Evidence](https://doi.org/10.3386/w2446){:target="_blank"}" (NBER Working Paper 2446, 1987), a survey of investors on what they thought and did in the days of the crash.

{% include ft-charts-script.html %}
