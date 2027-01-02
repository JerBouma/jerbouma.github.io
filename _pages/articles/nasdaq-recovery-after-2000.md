---
title: "Nasdaq Recovery After 2000: Back in 15 Years, Past Bonds in 20"
seo_title: "Nasdaq Recovery After 2000: The Peak Buyer Over 25 Years"
date: 2038-10-26 15:00:00 +0200
last_modified_at: 2038-10-26
permalink: /articles/nasdaq-recovery-after-2000
excerpt: "Bought at its record of March 2000, the Nasdaq needed 15 years to get back and 20 years to pass bonds. After 25 years, $100 in a Nasdaq-100 fund was still worth about a fifth less than $100 in an S&P 500 fund."
description: "The Nasdaq recovery after 2000 tested: 15 years back to the record, 20 years to pass bonds, and still behind the S&P 500 after 25 years, but only for buyers at the very top."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Four days after the Nasdaq's record of March 2000, the author of the best-known book on holding shares for the long run warned that the largest technology stocks were a bad bet. I followed a buyer of that day for 25 years."
key_points:
  - "Bought at its record of March 2000, the Nasdaq Composite needed 15 years to get back there, and about 18 years after inflation."
  - "A Nasdaq-100 fund only got ahead of a bond fund in 2020, twenty years later. After that it left bonds far behind."
  - "After 25 years the same fund was still worth about a fifth less than an S&P 500 fund. That was true only for buyers at the very top: a year earlier or later, it came out ahead."
cover:
  image: /assets/images/articles/nasdaq-recovery-after-2000/cover.jpg
  alt: "A painting of an imagined classical city at its height: white marble temples and colonnades around a harbour full of sailing ships, with a triumphal procession crossing a bridge and crowds on the terraces."
  credit: "The Course of Empire: The Consummation of Empire, Thomas Cole, 1836, New-York Historical Society, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cole_Thomas_The_Consummation_The_Course_of_the_Empire_1836.jpg"
  position: "50% 45%"
  creator: "Thomas Cole"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 14 March 2000 Jeremy Siegel, a finance professor at Wharton and the author of *Stocks for the Long Run*, wrote in the Wall Street Journal that the large technology stocks were "a sucker bet".[^siegel] Nine of the largest American companies were priced at more than 100 times their earnings. He had looked back at the favourite growth stocks of the early 1970s, and none of those priced above 50 times earnings had kept up with the S&P 500 over the next quarter century. Four days earlier the Nasdaq Composite, the index of the market where most of those companies were listed, had closed at its record.

Does a long enough wait make up for buying at the top? For the Nasdaq it did, but slowly, and not fully. The index needed 15 years to get back to its record and 20 years to beat bonds, and 25 years later a buyer of that day was still behind the broad market. The textbook view that shares beat bonds over long periods holds up in this test. The test also shows how much the day of purchase mattered: a buyer a few months earlier or later did better than the broad market. I follow a buyer of 10 March 2000 to December 2025, with funds that hold the largest Nasdaq companies, the S&P 500 and American bonds, dividends and interest included.

## Siegel's Two Claims Pointed Different Ways

Siegel's book, first published in 1994, made the case that over long periods shares had done far better than bonds and cash, despite long spells of losses along the way.[^wharton] An investor who could wait would be paid for it. That is the well-known advice to think in decades.

His column of March 2000 added a condition. A company priced at 50 or 60 times its earnings needs its profits to grow fast for many years, which few large companies manage. So for a buyer on the day of the record his two claims point different ways. The long run should still get that buyer back, and past bonds. But the expensive part of the market should trail the market as a whole for a very long time.

Whether waiting makes shares safer is an old debate. Zvi Bodie showed in 1995 that the cost of insuring against shares earning less than a safe asset goes up with the horizon, so a long horizon alone does not remove the risk. A buyer on the day of the Nasdaq's record is a good case to see what that risk looked like in practice.

## Fifteen Years to Get Back to the Record

After the [dot-com bubble](/articles/dot-com-bubble-2000) burst, the Nasdaq lost almost four fifths of its value by October 2002, and then it took more than a decade to climb back:

{% capture code_index %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^IXIC"], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)
nasdaq = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
nasdaq.index = nasdaq.index.to_timestamp()

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
consumer_prices = economics.get_shiller_stock_market_data(rounding=None)["Consumer Price Index"]

after_inflation = nasdaq / consumer_prices.reindex(nasdaq.index.to_period("M")).to_numpy()

# both series from the record close of 10 March 2000 = 100
nominal = nasdaq.loc["2000-03-10":] / nasdaq.loc["2000-03-10"] * 100
real = after_inflation.loc["2000-03-10":] / after_inflation.loc["2000-03-10"] * 100

first_back = nominal.iloc[1:][nominal.iloc[1:] >= 100].index[0]
first_back_real = real.iloc[1:][real.iloc[1:] >= 100].index[0]
last_below_real = real[real < 100].index[-1]

# dividends, like for like: the Nasdaq-100 index against the QQQ fund that follows it
nasdaq_100 = Toolkit(["^NDX"], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)
qqq = Toolkit(["QQQ"], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
first_back_after_2003 = {}
for name, toolkit in [("Nasdaq-100", nasdaq_100), ("QQQ", qqq)]:
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    rebased = close.loc["2000-03-10":] / close.loc["2000-03-10"]
    first_back_after_2003[name] = rebased.loc["2003":][rebased.loc["2003":] >= 1].index[0]

# the fund with dividends and after inflation, as in the recovery times of American shares since 1871
qqq_real = close / consumer_prices.reindex(close.index.to_period("M")).to_numpy()
qqq_real = qqq_real.loc["2000-03-10":] / qqq_real.loc["2000-03-10"]
qqq_back_real = qqq_real.loc["2003":][qqq_real.loc["2003":] >= 1].index[0]
```
{% endcapture %}
{% include ft-chart.html id="nqr-index" src="/assets/data/article-charts.json" label="The Nasdaq Composite from its record of 10 March 2000 to December 2025, in dollars and after inflation" code=code_index mcp="What was the daily close of the Nasdaq Composite ^IXIC from 10 March 2000 to 31 December 2025, rebased to 100 on 10 March 2000, with no benchmark, and on which day did it first close above its close of 10 March 2000?" %}

**The Nasdaq Composite first closed above its record of March 2000 on 23 April 2015, fifteen years later.**

After inflation the wait was close to 18 years, and even then the index dipped below its old level once more in the crash of early 2020, when the pandemic spread. Dividends hardly shortened the wait, because the companies of the Nasdaq paid out little of their profits.

That is slow even by the standards of American history. Half of the large falls of American shares since 1871 were [made up within about four years](/articles/stock-market-recovery-time), counting dividends and inflation. Counted the same way, a fund on the largest Nasdaq companies bought on the day of the record needed more than four times as long.

## Bonds Stayed Ahead for Twenty Years

Getting the money back is one test. The other is whether the wait paid more than a safe alternative. I put $100 into three funds at the close of 10 March 2000, with dividends and interest reinvested. The first holds the Nasdaq-100, the 100 largest companies on the Nasdaq outside finance. The second holds the S&P 500, and the third the broad market for American bonds. The bond fund went up almost every year, while the share funds fell far behind it and needed well over a decade to catch up:

{% capture code_bonds %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

funds = {}
for ticker, source in [("QQQ", "YahooFinance"), ("VBMFX", "YahooFinance"), ("SPY", None)]:
    # QQQ's history at FinancialModelingPrep misses 2000 to 2006, so it comes from Yahoo Finance
    extra = {"enforce_source": source} if source else {}
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None, **extra)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    funds[ticker] = close

funds = pd.DataFrame(funds).loc["2000-03-10":].ffill().dropna()
growth = funds / funds.iloc[0] * 100  # value of $100 invested at the close of 10 March 2000

nasdaq_last_behind = growth.index[growth["QQQ"] < growth["VBMFX"]][-1]
sp500_last_behind = growth.index[growth["SPY"] < growth["VBMFX"]][-1]
later = growth.loc["2003":]
nasdaq_first_ahead = later.index[later["QQQ"] >= later["VBMFX"]][0]
sp500_first_ahead = later.index[later["SPY"] >= later["VBMFX"]][0]
years = (growth.index[-1] - growth.index[0]).days / 365.25
return_a_year = (growth.iloc[-1] / 100) ** (1 / years) - 1
```
{% endcapture %}
{% include ft-chart.html id="nqr-bonds" src="/assets/data/article-charts.json" label="Value of $100 in a Nasdaq-100 fund, an S&P 500 fund and a bond fund bought on 10 March 2000, to December 2025" code=code_bonds mcp="What was the cumulative return, with dividends, of QQQ, SPY and the Vanguard Total Bond Market Index Fund VBMFX from 10 March 2000 to 31 December 2025, with the prices from Yahoo Finance and no benchmark, and on which day did QQQ first pass VBMFX after 2002?" %}

**The Nasdaq-100 fund first passed the bond fund in the summer of 2020, more than twenty years after the record.**

After that it left bonds far behind: by the end of 2025 the $100 had grown to about $630, against $265 in the bond fund. So Siegel's first claim held up even for the worst day to buy. It just took far longer than many investment plans assume.

The broad market was no quick winner either. The S&P 500 fund passed the bond fund only in early 2017, almost 17 years after the record. It had fallen by about half twice in that time, after 2000 and again in the financial crisis of 2008, while bonds kept paying interest.

## Twenty-Five Years On, the Broad Market Stayed Ahead

Siegel's second claim was about the expensive stocks against the rest. To test it I measure what the Nasdaq-100 fund was worth for every $100 in the S&P 500 fund, both bought on the day of the record, so that below $100 the Nasdaq buyer was behind. The gap opened fast and closed only in part:

{% capture code_gap %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

nasdaq_100 = Toolkit(["QQQ"], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
sp500 = Toolkit(["SPY"], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)

closes = {}
for name, toolkit in [("QQQ", nasdaq_100), ("SPY", sp500)]:
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[name] = close

funds = pd.DataFrame(closes).loc["2000-03-10":].ffill().dropna()
growth = funds / funds.iloc[0]

# value of $100 in the Nasdaq-100 fund for every $100 in the S&P 500 fund
relative = growth["QQQ"] / growth["SPY"] * 100
widest_gap, end_value = relative.min(), relative.iloc[-1]
```
{% endcapture %}
{% include ft-chart.html id="nqr-gap" src="/assets/data/article-charts.json" label="Value of $100 in a Nasdaq-100 fund for every $100 in an S&P 500 fund, both bought on 10 March 2000, to December 2025" code=code_gap mcp="From 10 March 2000 to 31 December 2025, what was the cumulative return with dividends of QQQ and of SPY, with the prices from Yahoo Finance and no benchmark, and how much was $100 in QQQ worth for every $100 in SPY at the end of each year?" %}

**At the end of 2025, the Nasdaq-100 fund bought on the day of the record was worth about $82 for every $100 in the S&P 500 fund.**

By the autumn of 2002 it had been worth less than a third of the S&P 500 fund. From then on the Nasdaq-100 did far better, with the rise of the large American technology companies, and it almost tripled against the broad market. That was still not enough, because a holding that has fallen to a third of the alternative has to grow three times as much just to draw level, and 23 years were too few for that.

The Nasdaq-100 is not Siegel's list of expensive companies: it holds far more of them and replaced many of its members over the years. So this tests the expensive part of the market as an index, not his list.

## A Year Earlier or Later Changed the Answer

A single starting day can tell a misleading story, so I repeated the comparison for every month of purchase from 1999 to 2003, each followed to the end of 2025. The record sat in a narrow window in which the Nasdaq-100 lost:

{% capture code_start %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

funds = {}
for ticker, source in [("QQQ", "YahooFinance"), ("VBMFX", "YahooFinance"), ("SPY", None)]:
    extra = {"enforce_source": source} if source else {}
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None, **extra)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    funds[ticker] = close

funds = pd.DataFrame(funds).ffill()
month_ends = funds.resample("ME").last().loc["1999-03":"2003-12"]
years = pd.Series([(funds.index[-1] - day).days / 365.25 for day in month_ends.index], index=month_ends.index)

# return a year from the close of each month to 31 December 2025
return_a_year = (funds.iloc[-1] / month_ends).pow(1 / years, axis=0) - 1
```
{% endcapture %}
{% include ft-chart.html id="nqr-start" src="/assets/data/article-charts.json" label="Return a year to December 2025 of a Nasdaq-100 fund, an S&P 500 fund and a bond fund, by month of purchase, March 1999 to December 2003" code=code_start mcp="What was the return a year, with dividends, of QQQ, SPY and VBMFX from the end of March 1999, the end of March 2000 and the end of March 2001 to 31 December 2025, with the prices from Yahoo Finance and no benchmark?" %}

**Bought a year before the record or a year after it, the Nasdaq-100 fund did better than the S&P 500 fund by 2025.**

Only the buyers at the end of February and March 2000 came out behind. So it was the buyer who paid the highest price of the boom who trailed, and a buyer a few months either side did not. From almost every month in the chart, the riskier index earned more, as theory says it should.

## What This Means for a Long-Horizon Assumption

The textbook claim held up in this test. A buyer on the worst day of the Nasdaq's boom got the money back, after inflation too, and ended far ahead of bonds. The cost was the wait, as the Nasdaq-100 fund needed two decades to beat bonds, in a market that did well afterwards.

For a professional that means two things. An assumption such as "shares beat bonds over 10 or 15 years" is a statement about the average start, and from the most expensive weeks of 2000 even the broad market took almost 17 years. A plan that starts at a high valuation should be tested on such a path. Next to that, buying the expensive part of the market carried a second risk: around the record, Siegel's warning held up, and the buyer was still behind the broad market after 25 years. That result rests on a narrow window, though. Bought a few months earlier or later, the same index came out ahead, so my reading is that it says more about how extreme the peak was than about technology shares in general.

[^siegel]: [Jeremy J. Siegel, Big-Cap Tech Stocks Are a Sucker Bet, Wall Street Journal, 14 March 2000 (reprint)](https://internetional.se/siegel.htm){:target="_blank"}
[^wharton]: [Knowledge at Wharton, Jeremy Siegel: His Bet Is Still on Stocks, 19 March 2001](https://knowledge.wharton.upenn.edu/article/jeremy-siegel-his-bet-is-still-on-stocks/){:target="_blank"}

### Data and method

**Source:** the daily closes of the Nasdaq Composite from January 2000 and of the SPDR S&P 500 ETF (SPY) via FinancialModelingPrep; the daily adjusted closes of the Invesco QQQ Trust (QQQ), which follows the Nasdaq-100, and of the Vanguard Total Bond Market Index Fund (VBMFX) via Yahoo Finance; US consumer prices from Robert Shiller's monthly stock market data. All to 31 December 2025.

**How the series is built:** the funds use adjusted closes, so dividends and interest are reinvested and their fees are taken off. The Composite is a price index without dividends. QQQ comes from Yahoo Finance because FinancialModelingPrep's history of the fund misses the years 2000 to 2006.

**What I did to it:** every comparison starts at the close of 10 March 2000, the Composite's record; QQQ's own record came on 27 March. Values are rebased to 100 on that day and shown weekly. Real values divide each daily close by the consumer price index of its month. "Back" is the first close at or above the starting value, and "for good" the day after the last close below it; both dates are in the chart notes. Returns a year are compounded from the close of each month to 31 December 2025.

**Limits:** one market and one boom: the test says what a long wait did after the most expensive day of the American technology boom, not what it does in general. The Nasdaq-100 fund and the S&P 500 fund share many of their largest companies, which makes the gap between them smaller than that between technology and the rest. Fund data carries the fees of these funds; an index with no costs would have done a little better.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the prices ([historical data docs](/projects/financetoolkit/docs/toolkit)) and Shiller's data ([economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Zvi Bodie, [On the Risk of Stocks in the Long Run](https://rpc.cfainstitute.org/research/financial-analysts-journal/1995/on-the-risk-of-stocks-in-the-long-run){:target="_blank"} (Financial Analysts Journal, 1995), on why a long horizon does not remove the risk of shares; Jeremy Siegel's column of 14 March 2000, linked above, with his table of the largest technology companies and their earnings multiples; and, on this site, [how long stock markets took to recover](/articles/stock-market-recovery-time) after every large fall since 1871.

{% include ft-charts-script.html %}
