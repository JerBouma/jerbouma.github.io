---
title: "Bitcoin Volatility Tested: Calmer, but Four Times Stocks"
seo_title: "Bitcoin Volatility vs Stocks and Gold, 2011 to 2025"
date: 2038-09-28 15:00:00 +0200
last_modified_at: 2038-09-28
permalink: /articles/bitcoin-volatility
excerpt: "A 2013 study called bitcoin a speculative investment because its price swung so much. In the twelve years after it, bitcoin's swings became about a quarter smaller, close to those of Tesla's shares, but stayed about four times those of the S&P 500, and even its calmest year brought a fall of a third."
description: "Bitcoin volatility against stocks and gold, 2014 to 2025: about four times the S&P 500's, a quarter lower at the end than at the start, and still with falls of three quarters."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "In 2013 a finance professor measured bitcoin's price swings and concluded it behaved like a speculative investment rather than a currency. I tested whether those swings faded as the market grew."
key_points:
  - "From 2014 to 2025 bitcoin's price swung about four times as much as the S&P 500, while gold swung about as much as stocks."
  - "Its swings became about a quarter smaller over those years, about as large as those of Tesla's shares."
  - "Calmer years still brought large falls: by November 2022 bitcoin was three quarters below its peak, and in 2025, its calmest year, it fell by a third from its October record."
cover:
  image: /assets/images/articles/bitcoin-volatility/cover.jpg
  alt: "A hand-coloured etching of the Promenades Aériennes in the Jardin Beaujon in Paris, an early roller coaster whose two tracks curve down from a central tower, with riders, horsemen and strollers in the square in front and a windmill on the right."
  credit: "Promenades Aériennes, Jardin Beaujon, etching by Lerouge after L. Garneray, Paris, c. 1820, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Promenades_Aeriennes_Jardin_Baujon.jpg"
  position: "50% 60%"
  creator: "Lerouge after L. Garneray"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 2013 David Yermack, a finance professor at New York University, measured how much the price of bitcoin swung. He used volatility, a measure of how far a price moves up and down in a normal year. Since the start of 2013 bitcoin's volatility had been about six times that of gold, and even very risky stocks, he noted, rarely swing that much.[^yermack] His conclusion was that bitcoin behaved like a speculative investment, not like a currency.

Did bitcoin calm down as its market grew? Somewhat, but never to the level of stocks or gold. In the twelve years after the study its price swung about four times as much as the S&P 500, its swings became about a quarter smaller, and even its calmest year brought a fall of a third. That matters for anyone who holds it, because an asset that swings this much takes a large share of a portfolio's risk, even in a small amount. I use the daily prices of bitcoin in dollars, the S&P 500, gold and Tesla's shares, from 2011, the first full year of bitcoin prices, to December 2025.

## Yermack Found the Swings of a Speculative Investment

Yermack's test was simple. A currency has to hold its value from one week to the next, or nobody can set prices in it or save in it. So he measured volatility: how much the price changes from one day to the next, scaled up to a year. As a rough guide, in two years out of three an asset with a volatility of 20% ends within 20% of its usual return.

Bitcoin swung more than ten times as much as the dollar's exchange rates with the euro, the yen, the pound and the Swiss franc. If it is a speculative investment, the fair comparison is with other investments: the stock market, and gold, the older store of value it is most often compared with. The years after his study, 2014 to 2025, are the fresh test, because they hadn't happened when he wrote.

## Bitcoin Swung Far More Than Stocks and Gold

Every year after the study bitcoin stayed far above both:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# one ticker at a time, so bitcoin's weekends are not filled into the stock market's calendar
volatility = {}
for ticker in ["BTC-USD", "^GSPC", "GC=F"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    # daily returns within each year, scaled by the days the asset trades (365 for bitcoin, 252 for the others)
    volatility[ticker] = toolkit.risk.get_volatility(period="yearly").squeeze()

yearly = pd.DataFrame(volatility)
yearly.index = yearly.index.astype(str)
yearly = yearly.loc["2011":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="btv-years" src="/assets/data/article-charts.json" label="Volatility of bitcoin, the S&P 500 and gold per year, 2011 to 2025" code=code_years mcp="What was the yearly volatility of the daily returns of bitcoin BTC-USD, the S&P 500 ^GSPC and gold futures GC=F from 2011 to 2025, with no benchmark?" %}

**From 2014 to 2025 bitcoin's price swung about four times as much as the S&P 500, and gold swung about as much as stocks.**

The gap moved from year to year, mostly because stocks did. It was smallest in 2020, when the pandemic shook stock markets, and in 2025, when the American tariffs of April sent the S&P 500 down and up again within weeks. That is why I follow bitcoin's own swings over time rather than its ratio to stocks.

## The Swings Became Those of a Volatile Stock

Set against one of the most volatile large American shares, bitcoin ended up in the same range:

{% capture code_tesla %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

volatility = {}
for ticker in ["BTC-USD", "^GSPC", "TSLA"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    volatility[ticker] = toolkit.risk.get_volatility(period="yearly").squeeze()

yearly = pd.DataFrame(volatility)
yearly.index = yearly.index.astype(str)
yearly = yearly.loc["2011":"2025"]

first_five, last_five = yearly.loc["2014":"2018"].mean(), yearly.loc["2021":"2025"].mean()

# the trend: a straight line through the logarithm of bitcoin's yearly volatility
logs = np.log(yearly.loc["2014":, "BTC-USD"].values)
trend = sm.OLS(logs, sm.add_constant(np.arange(len(logs)))).fit()
change_per_year = np.exp(trend.params[1]) - 1
```
{% endcapture %}
{% include ft-chart.html id="btv-tesla" src="/assets/data/article-charts.json" label="Volatility of bitcoin, Tesla and the S&P 500 per year, 2011 to 2025" code=code_tesla mcp="What was the yearly volatility of the daily returns of bitcoin BTC-USD, Tesla TSLA and the S&P 500 ^GSPC from 2011 to 2025, with no benchmark, and what was the average for 2014 to 2018 and for 2021 to 2025?" %}

**Bitcoin's volatility was about a quarter lower from 2021 to 2025 than in the first five years after the study.**

From 2022 it swung less than Tesla's shares every year. Its market grew over those years, with futures, funds and far more buyers and sellers. That is my reading of why the swings fell, because the data only shows when they fell. Twelve yearly values are also few, so part of the decline could simply be chance.

Next to that, a single asset swings more than a whole market. The S&P 500 is calm partly because it holds 500 companies whose ups and downs cancel out, and bitcoin is one asset on its own.

## Calmer Years Still Brought Large Falls

Volatility describes the ordinary day. The other measure of risk is the [maximum drawdown](/articles/maximum-drawdown), how far the price falls from a previous peak before it recovers. Bitcoin's large booms each ended in a fall that took most of the gain back:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

falls = {}
for ticker in ["BTC-USD", "^GSPC", "GC=F"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    drawdown = toolkit.risk.get_drawdown_series(period="daily").squeeze()
    drawdown.index = drawdown.index.to_timestamp()
    falls[ticker] = drawdown.loc["2011":"2025"]

# the lowest point of each month, to keep the chart light
monthly = pd.DataFrame({ticker: series.resample("ME").min() for ticker, series in falls.items()})
worst = monthly.min()
```
{% endcapture %}
{% include ft-chart.html id="btv-falls" src="/assets/data/article-charts.json" label="Fall of bitcoin, the S&P 500 and gold from their previous peak, monthly, 2011 to 2025" code=code_falls mcp="What was the drawdown series, the fall from the previous peak, of bitcoin BTC-USD, the S&P 500 ^GSPC and gold futures GC=F from December 2010 to December 2025, with no benchmark, and what was each one's deepest fall?" %}

**Bitcoin fell by more than three quarters four times between 2011 and 2022, while the worst fall of the S&P 500 in those years was a third.**

After a fall of three quarters, the price has to quadruple to be back at the peak. Two of those falls ran through the collapse of a large exchange: Mt. Gox, once the largest bitcoin exchange, stopped paying out its customers in February 2014, and FTX went bankrupt in November 2022, ten days before bitcoin's low. Even its calmest year in the data brought a large fall: in 2025 it lost about a third between its record in October and its low in November.

Gold, often seen as the safe asset, fell by more than two fifths from its peak of 2011 to its low at the end of 2015, the story of [why gold peaked in 2011](/articles/gold-peak-2011), and still far less than bitcoin's falls.

## Daily Swings Understate the Monthly Risk

The figures so far are measured on daily price changes. Over longer spells the stock market calmed down, while bitcoin swung as much as on single days:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

closes = {}
for ticker in ["^GSPC", "BTC-USD"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

# bitcoin on the S&P 500's trading days, so both are measured over the same spells
days = closes["^GSPC"].loc["2010-12-31":].index
returns = pd.DataFrame({ticker: np.log(close.reindex(days, method="ffill")).diff() for ticker, close in closes.items()})
returns = returns.loc["2014":"2025"].dropna()  # the years after Yermack's study

horizons = {"Daily": (returns, 252), "Weekly": (returns.resample("W-FRI").sum(), 52), "Monthly": (returns.resample("ME").sum(), 12)}
volatility = pd.DataFrame({name: data.std() * np.sqrt(periods) for name, (data, periods) in horizons.items()})
```
{% endcapture %}
{% include ft-chart.html id="btv-horizon" src="/assets/data/article-charts.json" label="Volatility of bitcoin and the S&P 500 on daily, weekly and monthly returns, 2014 to 2025" code=code_horizon mcp="What was the volatility of bitcoin BTC-USD and the S&P 500 ^GSPC from 2014 to 2025 measured on daily, on weekly and on monthly returns, each scaled to a year, with no benchmark?" %}

**Measured on monthly returns, bitcoin swung about five times as much as the S&P 500, against four times on daily returns.**

Part of the stock market's daily moves reversed within the month, so its monthly swings were smaller than its daily ones suggest. Bitcoin's daily moves did not reverse that way. For a holder who looks at the portfolio once a month or once a quarter, the gap with stocks is larger than the daily figures show.

## What This Means for Position Sizing

The textbook says an asset adds to a portfolio's risk through two things: its own swings and how closely it moves with the rest. Bitcoin moved only loosely with stocks from 2014 to 2025, which keeps a small holding's effect down. Its large swings did the opposite, and its share of the risk, the part of the portfolio's ups and downs that came from bitcoin, grew faster than its share of the money:

{% capture code_sizing %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

closes = {}
for ticker in ["^GSPC", "BTC-USD"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

days = closes["^GSPC"].loc["2010-12-31":].index
daily = pd.DataFrame({ticker: np.log(close.reindex(days, method="ffill")).diff() for ticker, close in closes.items()})
daily = daily.loc["2014":"2025"].dropna()  # the years after Yermack's study
monthly = daily.resample("ME").sum()


def bitcoin_share(returns, weight):
    """Bitcoin's share of the portfolio's variance: its weight times its covariance with the portfolio."""
    covariance = returns[["^GSPC", "BTC-USD"]].cov().to_numpy()
    weights = np.array([1 - weight, weight])
    return weights[1] * (covariance @ weights)[1] / (weights @ covariance @ weights)


shares = pd.DataFrame({"daily": [bitcoin_share(daily, w) for w in [0.01, 0.02, 0.03, 0.05, 0.10]],
                       "monthly": [bitcoin_share(monthly, w) for w in [0.01, 0.02, 0.03, 0.05, 0.10]]},
                      index=["1%", "2%", "3%", "5%", "10%"])
```
{% endcapture %}
{% include ft-chart.html id="btv-sizing" src="/assets/data/article-charts.json" label="Bitcoin's share of the risk of a portfolio of bitcoin and the S&P 500, by weight, 2014 to 2025" code=code_sizing mcp="What were the risk contributions of bitcoin BTC-USD and the S&P 500 ^GSPC from 2014 to 2025 for portfolios with 1, 2, 3, 5 and 10 percent in bitcoin and the rest in the S&P 500, measured on daily and on monthly returns, with no benchmark?" %}

**With 5% in bitcoin and the rest in the S&P 500, bitcoin carried about an eighth of the portfolio's risk, measured on monthly returns.**

A 1% holding hardly changed the portfolio, and at 10% bitcoin carried more than a quarter of the risk. That is what the textbook predicts for an asset with a loose link to the rest and very large swings, and it is why a holding like this is better sized by its share of the risk than by the money put in. A [volatility target](/articles/volatility-targeting-strategy) works the same way for a whole portfolio.

Yermack's verdict of 2013 held up in the data to 2025. Bitcoin's swings became smaller, about as large as those of a very volatile single stock, and over the twelve years as a whole they were about four times those of stocks. For anyone who holds it, that means measuring its risk over the period in which the portfolio is reviewed, and planning for falls of three quarters, which ended each of its large booms from 2011 to 2022. A calmer year says little about the size of the next fall.

[^yermack]: [David Yermack, Is Bitcoin a Real Currency? An Economic Appraisal, working paper, New York University, December 2013](https://www.stern.nyu.edu/sites/default/files/assets/documents/con_046391.pdf){:target="_blank"}

### Data and method

**Source:** the daily price of bitcoin in US dollars from December 2010 and the daily closes of the S&P 500 and of Tesla's shares, adjusted for splits, via FinancialModelingPrep, and the daily closes of COMEX gold futures via Yahoo Finance, all to 31 December 2025.

**How the series is built:** each ticker is fetched on its own, so bitcoin keeps its weekends and the stock market its own trading days. Returns are daily changes of the close; the S&P 500 and gold are prices without dividends. Bitcoin's prices of 2011 rest on thin trading, with a few days missing.

**What I did to it:** yearly volatility is the standard deviation of the daily returns within each year, scaled by the square root of 365 for bitcoin and of 252 for the others. Drawdowns are measured from the highest close since December 2010. For the horizons and the portfolio, bitcoin is measured from one S&P 500 trading day to the next, with log returns summed to weeks and months and every horizon scaled the same way. Bitcoin's share of the risk is its weight times its covariance with the portfolio, divided by the portfolio's variance, with fixed weights. The trend of bitcoin's volatility is a straight line through the logarithm of its yearly values; its t-value is in the chart's note. The test covers 2014 to 2025, the years after Yermack's study; the charts of the yearly volatility and the falls start in 2011.

**Limits:** twelve years are few for a trend, and volatility carries over from one year to the next, which makes a trend look surer than it is. The falls of stocks and gold are the worst of these years only: both fell further before 2011. Bitcoin's price differs a little between exchanges and data vendors, most in its early years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the prices ([historical data docs](/projects/financetoolkit/docs/toolkit)) and calculates the [volatility](/projects/financetoolkit/docs/risk) and the drawdowns. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Yermack, [Is Bitcoin a Real Currency? An Economic Appraisal](https://ideas.repec.org/p/nbr/nberwo/19747.html){:target="_blank"} (NBER working paper 19747, 2013, published in the Handbook of Digital Currency, 2015); Dirk Baur and Thomas Dimpfl, [The Volatility of Bitcoin and Its Role as a Medium of Exchange and a Store of Value](https://ideas.repec.org/a/spr/empeco/v61y2021i5d10.1007_s00181-020-01990-5.html){:target="_blank"} (Empirical Economics, 2021), who find bitcoin almost ten times as volatile as the main exchange rates; and, on this site, [volatility clustering and GARCH](/articles/volatility-clustering-garch), the reason calm and stormy years follow each other.

{% include ft-charts-script.html %}
