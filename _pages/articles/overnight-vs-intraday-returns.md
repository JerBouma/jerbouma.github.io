---
title: "Do Stocks Earn Their Returns Overnight?"
seo_title: "Overnight vs Intraday Returns: SPY, 1993 to 2025"
date: 2033-04-26 15:00:00 +0200
last_modified_at: 2034-01-31
permalink: /articles/overnight-vs-intraday-returns
excerpt: "From 1993 to 2025 almost all of the gain in SPY, a fund that tracks the S&P 500, came while the New York market was closed. The lead was far smaller after 2008, and even a tiny trading cost took more than half of it."
description: "Overnight vs intraday returns of SPY, 1993 to 2025: most of the gain came while the market was closed, less after 2008, tested on seven other markets and after costs."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Stock prices move most while the market is open. Three decades of a fund that tracks the S&P 500 show that its gains mostly came while the market was closed."
key_points:
  - "From 1993 to 2025, $1 in SPY held only from each close to the next morning's open grew to about $23, and $1 held only while the market was open to about $1.23."
  - "After 2008 the night's lead in SPY was far smaller, and in the large US funds it could be chance, but in small US companies, Canada, Germany and Japan it stayed clear."
  - "Simply holding the fund day and night did best. Trading in and out every day to catch only the nights lost more than half of their gain, even at a tiny cost per trade."
cover:
  image: /assets/images/articles/overnight-vs-intraday-returns/cover.jpg
  alt: "Van Gogh's painting of a starry night sky over the river Rhône at Arles, with the yellow gas lights of the town reflected in the dark blue water."
  credit: "Starry Night Over the Rhône, Vincent van Gogh, 1888, public domain (Musée d'Orsay, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Starry_Night_Over_the_Rhone.jpg"
  position: "50% 50%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

SPY is the first US exchange-traded fund on the S&P 500. One dollar put into it when it started trading in January 1993 grew to about $28 by the end of 2025, with dividends reinvested. Almost all of that came while the New York market was closed. Held only from each day's close to the next morning's open, the dollar grew to about $23. Held only from the open to the close, it ended at about $1.23. The two parts multiply, which is how $23 and $1.23 make $28 together.

Do stocks earn their returns overnight? For this fund, mostly yes. The lead of the night was far smaller after 2008, though. It was also never an easy gain to take, since even a tiny cost for trading in and out every day took more than half of it. None of this changes the case for holding shares, because someone who simply held them earned both parts and did best. The split matters for anyone who trades at the open or the close, or who measures risk on daily prices. I use SPY's daily open and close from 1993 to 2025, seven other funds and indices in the US, Canada, Europe and Japan from 2008, and the S&P 500 index itself, all to December 2025.

## Most of the Gain Came While the Market Was Closed

I split every trading day in two. The overnight return runs from one day's close to the next day's opening price, and the trading-hours return from that open to the close, so together they make up the return of the whole day. Michael Cliff, Michael Cooper and Huseyin Gulen made this split for US stocks in a 2008 working paper titled "Like Night and Day",[^ccg] and later studies found the same higher return at night.[^lps]

Textbook finance gives no reason for this. Shares earn a return for the risk of holding them, and a holder carries that risk day and night. If anything, the hours in which prices move most should bring most of the return. In SPY the two parts went very different ways from the start:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data()
prices.index = pd.to_datetime(prices.index.astype(str))

# each dividend goes to the night on which the fund goes ex-dividend
factor = prices["Adj Close"] / prices["Close"]
returns = pd.DataFrame({
    "Held throughout": prices["Adj Close"].pct_change(),
    "Overnight only": prices["Open"] * factor / prices["Adj Close"].shift(1) - 1,
    "Trading hours only": prices["Close"] / prices["Open"] - 1,
}).dropna()

growth = (1 + returns).cumprod().resample("ME").last()
print(growth.tail())
```
{% endcapture %}
{% include ft-chart.html id="ovn-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in SPY held throughout, only overnight and only during trading hours, 1993 to 2025" code=code_growth mcp="Split the daily returns of SPY from 29 January 1993 to 31 December 2025 into overnight returns (close to next open, dividends included) and trading-hours returns (open to close). What was the compounded return per year of each, and what did 1 dollar grow to in each?" %}

**$1 held only overnight grew to about $23, and $1 held only during trading hours to about $1.23.** The night was also the calmer part. Its volatility, how widely the return swings around its average, was about a third lower than during trading hours.

At first sight that breaks the rule that a higher return comes with more risk. My reading is that the night carries a risk that volatility misses. Most earnings announcements and the news from Asia and Europe arrive while the New York exchange is closed, and the trading that happens outside its hours is thin and costly, so whoever holds shares overnight mostly has to wait for the open to sell. Terrence Hendershott, Dmitry Livdan and Dominik Rösch found that riskier stocks earned more than safer ones at night, and not during the day.[^hlr] In that reading the overnight gain is the reward for holding shares through the hours in which selling them is hardest.

## The Gap Was Far Smaller After 2008

A pattern that gets published can shrink once traders act on it. 2008 is the year "Like Night and Day" came out, and also the year of the financial crisis, when Lehman Brothers failed. The two periods on either side of it look quite different:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data()
prices.index = pd.to_datetime(prices.index.astype(str))

factor = prices["Adj Close"] / prices["Close"]
returns = pd.DataFrame({
    "Overnight": prices["Open"] * factor / prices["Adj Close"].shift(1) - 1,
    "Trading hours": prices["Close"] / prices["Open"] - 1,
}).dropna()

periods = {"1993 to 2007": ("1993", "2007"), "2008 to 2025": ("2008", "2025"), "1993-99": ("1993", "1999"), "2000s": ("2000", "2009"), "2010s": ("2010", "2019"), "2020-25": ("2020", "2025")}

# compounded return per year of 252 trading days
yearly = {name: (1 + returns.loc[start:end]).prod() ** (252 / len(returns.loc[start:end])) - 1 for name, (start, end) in periods.items()}
print(pd.DataFrame(yearly).T)
```
{% endcapture %}
{% include ft-chart.html id="ovn-periods" src="/assets/data/article-charts.json" label="Yearly return of SPY overnight and during trading hours, 1993 to 2007 against 2008 to 2025, and by decade" code=code_periods mcp="Split the daily returns of SPY into overnight returns (close to next open, dividends included) and trading-hours returns (open to close). What was the compounded return per year of each from 29 January 1993 to 31 December 2007, and from 1 January 2008 to 31 December 2025?" %}

**Before 2008 the trading hours lost money on balance and the nights earned all of the gain. From 2008 to 2025 both made money, with the nights earning about twice as much: 7.2% a year against 3.5%.** Before 2008 the gap was too large to be chance. From 2008 the nights were still ahead, but by a margin that could simply be chance.

Whether the paper had anything to do with that is hard to say, as the data shows when the gap shrank and not why. The shrinking could itself be chance, and the years after 2008 also brought cheaper and faster trading.

## In Four Other Markets the Nights Stayed Clearly Ahead

SPY and the other large US funds are among the most heavily traded securities in the world, so they are where a pattern would be traded away first. Using each market's own close and open, I made the same split from 2008 for seven other funds and indices in the US, Canada, Europe and Japan. The nights were ahead in all of them, and by far in some:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

markets = {"SPY": "S&P 500 (SPY)", "QQQ": "Nasdaq-100 (QQQ)", "DIA": "Dow Jones (DIA)", "IWM": "Russell 2000 (IWM)", "XIU.TO": "S&P/TSX 60 (XIU)", "^GDAXI": "DAX", "^STOXX50E": "Euro Stoxx 50", "^N225": "Nikkei 225"}

yearly = {}
for ticker, name in markets.items():
    # each market on its own, so no market gets the holidays of another
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.index = pd.to_datetime(prices.index.astype(str))
    factor = prices["Adj Close"] / prices["Close"]
    returns = pd.DataFrame({
        "Overnight": prices["Open"] * factor / prices["Adj Close"].shift(1) - 1,
        "Trading hours": prices["Close"] / prices["Open"] - 1,
    }).dropna().loc["2008":"2025"]
    yearly[name] = (1 + returns).prod() ** (252 / len(returns)) - 1

print(pd.DataFrame(yearly).T)
```
{% endcapture %}
{% include ft-chart.html id="ovn-markets" src="/assets/data/article-charts.json" label="Yearly return overnight and during trading hours from 2008 to 2025 in eight markets in the US, Canada, Germany, the euro area and Japan" code=code_markets mcp="For SPY, QQQ, DIA, IWM, XIU.TO, the DAX (^GDAXI), the Euro Stoxx 50 (^STOXX50E) and the Nikkei 225 (^N225), split the daily returns from 1 January 2008 to 31 December 2025 into overnight returns (close to next open) and trading-hours returns (open to close). What was the compounded return per year of each?" %}

**In small US companies, Canada, Germany and Japan the trading hours lost money from 2008 to 2025, while the nights earned about 9% to 12% a year.** For these four the gap is unlikely to be chance. For the funds of large US companies and for the Euro Stoxx 50 it could be, so the pattern was least clear where trading is heaviest.

## Even a Tiny Trading Cost Took More Than Half the Gain

The obvious trade is to hold SPY only at night, which means buying it at every close and selling it at every open, about 252 times a year. Each of these round trips, one purchase and one sale, costs a commission and the spread, the gap between the buying and the selling price. A cost of a hundredth of a percent, one basis point, looks like nothing on a single trade, but the average night only earned about four of them:

{% capture code_traps %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

overnight = {}
for ticker in ["SPY", "^GSPC"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    prices = toolkit.get_historical_data()
    prices.index = pd.to_datetime(prices.index.astype(str))
    factor = prices["Adj Close"] / prices["Close"]
    overnight[ticker] = (prices["Open"] * factor / prices["Adj Close"].shift(1) - 1).dropna()

# 1 dollar held only overnight in SPY, after a cost of 0, 1 and 2 basis points per round trip
for cost in [0, 0.0001, 0.0002]:
    print(cost, (1 + overnight["SPY"] - cost).prod())

# the overnight return per year of the fund and of the index itself
print(pd.DataFrame({ticker: (1 + values).groupby(values.index.year).prod() - 1 for ticker, values in overnight.items()}))
```
{% endcapture %}
{% include ft-chart.html id="ovn-traps" src="/assets/data/article-charts.json" label="Growth of 1 dollar in SPY held only overnight after trading costs, and the overnight return of the S&P 500 index against SPY by year" code=code_traps mcp="If you had bought SPY at every close and sold it at every next open from 29 January 1993 to 31 December 2025, with dividends included, what would 1 dollar have grown to with no costs, and after a cost of 1 and of 2 basis points per round trip?" %}

**At a cost of one basis point per round trip, the overnight-only dollar grew to about $10 instead of $23.** Simply holding the fund, with no daily trading at all, gave $28.

Measuring the night also needs an opening price at which someone actually traded. In common data sources, the opening price of the S&P 500 index was for years just the previous day's close, so an overnight return measured on the index itself shows almost nothing before the mid-2000s. A fund such as SPY does not have that problem.

## What This Means for Trade Timing

The textbook view that shares pay their holders for the risk holds up. They paid well over these 33 years, and the investor who simply held them through day and night earned the most. What the split shows is when that return arrived. In SPY all of it came between the close and the next open before 2008, and the larger part from 2008. In small US companies, Canada, Germany and Japan the nights still earned all of it from 2008.

For a professional the practical point is timing. A portfolio that buys at the open and sells at the close is out of the market for the hours that paid, and an order moved from one day's close to the next day's open misses a night. Next to that, risk measured on daily closing prices mixes two very different parts of the day. And on its own the overnight lead was no strategy, since after even a tiny cost it fell well below simply holding.

[^ccg]: [Michael Cliff, Michael J. Cooper and Huseyin Gulen, Return Differences between Trading and Non-Trading Hours: Like Night and Day, working paper, 2008](https://doi.org/10.2139/ssrn.1004081){:target="_blank"}
[^lps]: [Dong Lou, Christopher Polk and Spyros Skouras, A Tug of War: Overnight Versus Intraday Expected Returns, working paper, 2015](https://conference.nber.org/conf_papers/f78239/f78239.pdf){:target="_blank"}
[^hlr]: [Terrence Hendershott, Dmitry Livdan and Dominik Rösch, Asset pricing: A tale of night and day, Journal of Financial Economics, 2020](https://doi.org/10.1016/j.jfineco.2020.06.006){:target="_blank"}

### Data and method

**Source:** daily open, close and adjusted close of the SPDR S&P 500 ETF Trust (SPY) from 29 January 1993, the Invesco QQQ, SPDR Dow Jones Industrial Average (DIA), iShares Russell 2000 (IWM) and iShares S&P/TSX 60 (XIU) funds, the DAX, Euro Stoxx 50 and Nikkei 225 indices and the S&P 500 index (^GSPC), all via Yahoo Finance, to 31 December 2025.

**How the series is built:** the overnight return runs from one trading day's close to the next day's opening price, the trading-hours return from that open to the close, each in the market's own hours and currency. The opening price is the open as reported by Yahoo Finance. The funds' adjusted closes include dividends; the DAX is a total return index, the Euro Stoxx 50 and the Nikkei 225 are price indices.

**What I did to it:** the opening price is scaled by the day's ratio of adjusted close to close, so that a dividend counts on the night the fund goes ex-dividend and the two parts multiply exactly to the close-to-close return with dividends. Returns per year are compounded over 252 trading days. Each market is fetched on its own, so no market gets another's holidays as days without a move. Whether a gap could be chance is a t-test on the daily difference between the overnight and trading-hours returns: t-values of 3.2 from 1993 to 2007 and 0.7 from 2008 to 2025 for SPY, and 2.1 to 3.3 for the Russell 2000, S&P/TSX 60, DAX and Nikkei 225 from 2008. The trading-cost check subtracts a fixed cost from every night's return. IVV, a second fund on the S&P 500, gives the same split as SPY over the dates both traded (from May 2000).

**Limits:** the reported open can differ from the price of the opening auction or the average of the first half hour of trading, which some studies use instead. The costs are a fixed amount per round trip; taxes, the price impact of large orders and the cost of moving cash every day are left out. Before 2008 the US result rests on SPY alone, and the markets outside the US start in 2008.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the daily open, close and adjusted close of each fund and index ([Toolkit docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Dong Lou, Christopher Polk and Spyros Skouras, [A tug of war: Overnight versus intraday expected returns](https://doi.org/10.1016/j.jfineco.2019.03.011){:target="_blank"} (Journal of Financial Economics, 2019), on which return patterns are earned overnight and which during the day. Nina Boyarchenko, Lars C. Larsen and Paul Whelan, [The Overnight Drift](https://www.newyorkfed.org/research/staff_reports/sr917){:target="_blank"} (Federal Reserve Bank of New York Staff Report 917, 2020), on US equity futures around the opening hours of European markets. [Are stock prices a random walk?](/articles/random-walk-stock-prices), on how daily returns are linked.


{% include ft-charts-script.html %}
