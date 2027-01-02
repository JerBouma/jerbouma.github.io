---
title: "Bitcoin Volatility Tested: Calmer, but Four Times Stocks"
seo_title: "Bitcoin Volatility vs Stocks and Gold, 2011 to 2025"
date: 2038-09-28 15:00:00 +0200
last_modified_at: 2038-09-28
permalink: /articles/bitcoin-volatility
excerpt: "In the twelve years after a 2013 study called it a speculative investment, bitcoin's price swung about four times as much as the S&P 500 and gold. Its swings became a quarter smaller, about those of Tesla's shares, and its calmest year brought a fall of a third."
description: "Bitcoin volatility against stocks and gold, 2014 to 2025: about four times the S&P 500's, a quarter lower at the end than at the start, with falls of three quarters."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "In 2013 a finance professor measured bitcoin's price swings and concluded it behaved like a speculative investment rather than a currency. I tested whether those swings faded as the market grew."
key_points:
  - "From 2014 to 2025 bitcoin's price swung about four times as much as the S&P 500 and gold, measured as the volatility of daily returns."
  - "Its volatility came down by about a quarter, from 75% a year in 2014 to 2018 to 57% in 2021 to 2025, about as much as Tesla's shares swung."
  - "Calmer years did not mean small falls: bitcoin lost three quarters in 2022 and a third in 2025, and twelve years are too few to be sure the calm will last."
cover:
  image: /assets/images/articles/bitcoin-volatility/cover.jpg
  alt: "A hand-coloured etching of the Promenades Aériennes in the Jardin Beaujon in Paris, an early roller coaster whose two tracks curve down from a central tower, with riders, horsemen and strollers in the square in front and a windmill on the right."
  credit: "Promenades Aériennes, Jardin Beaujon, etching by Lerouge after L. Garneray, Paris, c. 1820, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Promenades_Aeriennes_Jardin_Baujon.jpg"
  position: "50% 60%"
  creator: "Lerouge after L. Garneray"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 2013 David Yermack, a finance professor at New York University, measured how much the price of bitcoin swung. Since the start of that year its volatility had been 133% a year, against about 10% for the euro or the yen and 22% for gold. Widely traded stocks, he added, move 20% to 30% a year, and "even very risky stocks rarely exhibit volatility as high as 100%".[^yermack] His conclusion was that bitcoin behaved like a speculative investment, not like a currency.

Did bitcoin calm down as its market grew? Somewhat, but never to the level of stocks or gold. In the twelve years after the study its price swung about four times as much as the S&P 500, its swings of the last five years were about a quarter smaller than those of the first five, and even its calmest year brought a fall of a third. That matters for anyone who holds it, because volatility sets how much of a portfolio an asset can take before it dominates the risk. I use the daily prices of bitcoin in dollars, the S&P 500, gold and, for comparison, Tesla's shares, from 2011, the first full year of bitcoin prices, to December 2025.

## Yermack Found the Swings of a Speculative Investment

Yermack's test was simple. A currency has to hold its value from one week to the next, or nobody can set prices in it or save in it. So he measured volatility: the standard deviation of the daily changes in price, scaled up to a year. As a rough guide, in two years out of three an asset with a volatility of 20% ends within 20% of its usual return, and in the third year further away.

On that measure bitcoin was an order of magnitude more volatile than the dollar's exchange rates with the euro, the yen, the pound and the Swiss franc, and it moved without any link to them. If bitcoin is a speculative investment, the fair comparison is with other investments: the stock market and gold, the older store of value it is most often compared with. The years after his study, 2014 to 2025, are the fresh test, because they hadn't happened when he wrote.

## Bitcoin Swung About Four Times as Much as Stocks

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

**From 2014 to 2025 bitcoin's volatility was 69% a year, about four times the 17% of the S&P 500 and the 15% of gold.**

The gap to stocks moved from year to year, partly because of stocks. It was smallest in 2020, when the pandemic shook stock markets and bitcoin swung as much as in other years, and in 2025, when the American tariffs of April sent the S&P 500 down and up again within weeks, while bitcoin had its calmest year in the data. That is why I follow bitcoin's own volatility over time more than its ratio to the S&P 500.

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

**Bitcoin's volatility averaged 75% a year in the five years after the study and 57% from 2021 to 2025, about a quarter lower.**

The later years were clearly calmer, while the S&P 500 swung a little more in them. Still, twelve years of a series that jumps from 50% to 95% and back are too few to be sure of a trend, and a fall this size could be chance. Bitcoin's volatility was above Yermack's 100% mark only in 2011 and 2013, before and in the year of his study, and from 2022 it swung less than Tesla's shares every year. Its market grew over those years, with futures, funds and far more buyers and sellers. That is my reading of why the swings fell; the data shows the timing, not the cause.

Next to that, the swings of a single volatile stock are far larger than those of a market. An index like the S&P 500 is calm partly because it holds 500 companies whose swings cancel out, and bitcoin is one asset on its own.

## Calmer Years Still Brought a Fall of a Third

Volatility describes the ordinary day. The other measure of risk is the [maximum drawdown](/articles/maximum-drawdown), the fall from a previous peak to the low that followed. Bitcoin's large booms each ended in a fall that took most of the gain back:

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

Two of those falls ran through the collapse of a large exchange: Mt. Gox, once the largest bitcoin exchange, stopped paying out its customers in February 2014, and FTX went bankrupt in November 2022, ten days before bitcoin's low. Each of those four falls was a little smaller than the one before. But 2022 shows what a calmer year can still hold: bitcoin swung less than in 2017 or 2021 and still ended three quarters below its peak. In 2025, its calmest year in the data, it lost about a third between its record in October and the year's low in November.

Gold, often seen as the safe asset, fell by more than two fifths from its peak of 2011 to its low at the end of 2015, the story of [why gold peaked in 2011](/articles/gold-peak-2011). Bitcoin's falls were of another order: after a fall of three quarters, the price has to quadruple to be back at the peak.

## Daily Swings Understate the Monthly Risk

Two choices in the measurement change bitcoin's number by a lot. The first is the scaling to a year. Bitcoin trades on all seven days of the week, so its daily volatility is scaled by the square root of 365, where stocks use 252 trading days. With the stock-market factor bitcoin's volatility from 2014 to 2025 drops from 69% to 58%, and it looks a sixth calmer than it was.

The second is the horizon. Measured over longer spells, bitcoin swung as much as on single days, while the S&P 500 calmed down:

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

**On monthly returns bitcoin's volatility was about five times that of the S&P 500, against four times on daily returns.**

The stock market's daily moves partly reversed within a month, so its monthly swings were smaller than its daily ones suggest. Bitcoin's daily moves did not reverse that way. For a holder who looks at the portfolio once a month or once a quarter, the gap with stocks is larger than the daily figures show. In the thinly traded early years it was larger still, because bitcoin's moves then ran on from one day to the next.

The start of the data matters as much. In 2011 to 2013 few people traded bitcoin and its price moved in jumps, with a volatility of more than 100% in two of the three years. Starting there, bitcoin swung about five times as much as stocks on daily returns and seven times on monthly returns, and its swings look halved by the end instead of a quarter lower. Those were the years of a young market with few buyers and sellers, which is why the test starts in 2014.

## What This Means for Position Sizing

The textbook says an asset adds to a portfolio's risk through two things: its own volatility and how closely it moves with the rest. Bitcoin had only a loose link with stocks from 2014 to 2025, which keeps a small holding's share down. Its volatility pushed that share up faster than the weight:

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

**With 5% in bitcoin and the rest in the S&P 500, bitcoin carried about 8% of the portfolio's risk on daily returns and 12% on monthly returns.**

A 1% holding hardly changed the portfolio. At 10%, bitcoin carried between a fifth and more than a quarter of the risk, depending on the horizon. This is what the textbook predicts for an asset with a loose link to the rest and a very high volatility, and it is why a holding like this is better sized by the share of the risk it takes than by its weight. A [volatility target](/articles/volatility-targeting-strategy) works the same way for a whole portfolio.

Yermack's verdict of 2013 held up in the data to 2025. Bitcoin's swings became smaller, about as large as those of a very volatile single stock, and they stayed about four times those of stocks and gold. For a professional, the measurement follows from that: scale bitcoin's volatility by 365 days, measure at the horizon the portfolio is reviewed, and plan for falls of three quarters, which ended each of its large booms from 2011 to 2022. A lower volatility in a calm year says little about the next fall.

[^yermack]: [David Yermack, Is Bitcoin a Real Currency? An Economic Appraisal, working paper, New York University, December 2013](https://www.stern.nyu.edu/sites/default/files/assets/documents/con_046391.pdf){:target="_blank"}

### Data and method

**Source:** the daily price of bitcoin in US dollars from December 2010 and the daily closes of the S&P 500 and of Tesla's shares, adjusted for splits, via FinancialModelingPrep, and the daily closes of COMEX gold futures via Yahoo Finance, all to 31 December 2025.

**How the series is built:** each ticker is fetched on its own, so bitcoin keeps its weekends and the stock market its own trading days. Returns are daily changes of the close; the S&P 500 and gold are prices without dividends. Bitcoin's prices of 2011 rest on thin trading, with a few days missing.

**What I did to it:** yearly volatility is the standard deviation of the daily returns within each year, scaled by the square root of 365 for bitcoin and of 252 for the others. Drawdowns are measured from the highest close since December 2010. For the horizons and the portfolio, bitcoin is measured from one S&P 500 trading day to the next, with log returns summed to weeks and months and every horizon scaled the same way. Bitcoin's share of the risk is its weight times its covariance with the portfolio, divided by the portfolio's variance, with fixed weights. The trend of bitcoin's volatility is a straight line through the logarithm of its yearly values; its t-value is in the chart's note. The test covers 2014 to 2025, the years after Yermack's study; the charts of the yearly volatility and the falls start in 2011.

**Limits:** twelve years are few for a trend, and volatility carries over from one year to the next, which makes a trend look surer than it is. The falls of stocks and gold are the worst of these years only: both fell further before 2011. Bitcoin's price differs a little between exchanges and data vendors, most in its early years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the prices ([historical data docs](/projects/financetoolkit/docs/toolkit)) and calculates the [volatility](/projects/financetoolkit/docs/risk) and the drawdowns. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** David Yermack, [Is Bitcoin a Real Currency? An Economic Appraisal](https://ideas.repec.org/p/nbr/nberwo/19747.html){:target="_blank"} (NBER working paper 19747, 2013, published in the Handbook of Digital Currency, 2015); Dirk Baur and Thomas Dimpfl, [The Volatility of Bitcoin and Its Role as a Medium of Exchange and a Store of Value](https://ideas.repec.org/a/spr/empeco/v61y2021i5d10.1007_s00181-020-01990-5.html){:target="_blank"} (Empirical Economics, 2021), who find bitcoin almost ten times as volatile as the main exchange rates; and, on this site, [volatility clustering and GARCH](/articles/volatility-clustering-garch), the reason calm and stormy years follow each other.

{% include ft-charts-script.html %}
