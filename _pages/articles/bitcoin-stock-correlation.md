---
title: "Bitcoin and Stocks Tested: A Link That Began in 2020"
seo_title: "Bitcoin Correlation With Stocks and the Nasdaq, 2014 to 2025"
date: 2038-10-12 15:00:00 +0200
last_modified_at: 2038-10-12
permalink: /articles/bitcoin-stock-correlation
excerpt: "Early studies found that bitcoin moved on its own, apart from stocks. From 2014 to 2019 its correlation with the Nasdaq was close to zero, but from 2020 to 2025 it was about 0.4, and on the days the Nasdaq fell by more than 2% bitcoin fell in three out of four."
description: "Bitcoin's correlation with the Nasdaq and the S&P 500, 2014 to 2025: close to zero until 2019, about 0.4 from 2020, with bitcoin falling on most of the stock market's worst days."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The first studies of bitcoin found that its price went its own way, whatever stocks did. That made even a small holding look like a way to spread risk. I tested whether that held once the pandemic hit markets."
key_points:
  - "From 2014 to 2019 the correlation between the daily returns of bitcoin and the Nasdaq was close to zero; from 2020 to 2025 it was about 0.4."
  - "On the days the Nasdaq fell by more than 2%, bitcoin fell about as often as on any day before 2020, and on three in four of those days from 2020."
  - "The link is loose: in 2025 the correlation was close to 0.5, yet bitcoin ended the year 6% lower while the Nasdaq rose 20%."
cover:
  image: /assets/images/articles/bitcoin-stock-correlation/cover.jpg
  alt: "Rosa Bonheur's painting of two teams of oxen pulling ploughs side by side across a sloping field in the Nivernais, with the ploughmen walking beside them and a wooded hill behind."
  credit: "Ploughing in the Nivernais, Rosa Bonheur, 1849, Musée d'Orsay, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Rosa_Bonheur_-_Ploughing_in_Nevers_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Rosa Bonheur"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2014 to 2019 the daily moves of bitcoin and of the Nasdaq Composite had almost nothing to do with each other: their correlation was 0.01, about as close to no relation as two markets get. From 2020 to 2025 it was 0.40. Over the first six years a 1% move of the Nasdaq came with almost no move of bitcoin on average, and over the last six with a move of about 1%.

Did bitcoin stay apart from the stock market, as the first studies of it found? Until 2019 it did, but from the spring of 2020 it moved with stocks, and most of all on the days they fell hardest. That matters for anyone who holds it next to shares, because an asset that moves on its own lowers a portfolio's risk, and one that falls with it does not. I use the daily prices of bitcoin in dollars, the Nasdaq Composite and the S&P 500 from 2014 to December 2025.

## Early Studies Found Bitcoin Moved on Its Own

Correlation measures how closely two prices move together from one day to the next. At 1 they move in step and at 0 one says nothing about the other. The Nasdaq and the S&P 500, which share many of their companies, sit above 0.9.

In 2018 Dirk Baur, KiHoon Hong and Adrian Lee found that bitcoin was "uncorrelated with traditional asset classes such as stocks, bonds and commodities both in normal times and in periods of financial turmoil".[^baur] In the same year Yukun Liu and Aleh Tsyvinski found that cryptocurrencies "have no exposure to most common stock market and macroeconomic factors".[^liu] If that lasts, the textbook says a small holding lowers the risk of a portfolio of shares, because its ups and downs do not line up with theirs.

Twelve years of daily prices show whether that lasted, and they split in two:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# one ticker at a time, then bitcoin on the stock market's trading days, so a weekend counts in Monday's return
closes = {}
for ticker in ["BTC-USD", "^IXIC", "^GSPC"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

days = closes["^IXIC"].loc["2010-12-31":].index
prices = pd.DataFrame({ticker: close.reindex(days, method="ffill") for ticker, close in closes.items()})
returns = prices.pct_change().loc["2014":"2025"].dropna()

yearly = pd.DataFrame({
    year: {"Nasdaq Composite": group["BTC-USD"].corr(group["^IXIC"]), "S&P 500": group["BTC-USD"].corr(group["^GSPC"])}
    for year, group in returns.groupby(returns.index.year)
}).T

# the two halves with the Toolkit's correlation matrix, which pairs bitcoin with the days both traded
toolkit = Toolkit(["BTC-USD", "^IXIC", "^GSPC"], api_key=API_KEY, start_date="2013-12-31", end_date="2019-12-31", benchmark_ticker=None)
before = toolkit.performance.get_correlation_matrix(period="daily")

toolkit = Toolkit(["BTC-USD", "^IXIC", "^GSPC"], api_key=API_KEY, start_date="2019-12-31", end_date="2025-12-31", benchmark_ticker=None)
after = toolkit.performance.get_correlation_matrix(period="daily")
```
{% endcapture %}
{% include ft-chart.html id="bsc-years" src="/assets/data/article-charts.json" label="Correlation of bitcoin with the Nasdaq and the S&P 500 per year, 2014 to 2025" code=code_years mcp="What was the rolling 252-day correlation of the daily returns of bitcoin BTC-USD against the Nasdaq Composite ^IXIC, and of BTC-USD against the S&P 500 ^GSPC, from 2014 to 2025, sampled at the end of each year, with no benchmark?" %}

**From 2014 to 2019 bitcoin's correlation with the Nasdaq was close to zero in every year, and from 2020 to 2025 it was between about 0.2 and 0.6.**

The International Monetary Fund pointed out the change in January 2022, when three of its economists put the correlation with the S&P 500 at 0.01 for 2017 to 2019 and 0.36 for 2020 and 2021.[^imf] These prices give almost the same two numbers, and the four years that came after their post are the fresh test: from 2022 to 2025 the correlation with the S&P 500 was 0.41, a little higher again. The Nasdaq, with its larger share of technology companies, gives almost the same figures as the S&P 500, so I follow the Nasdaq from here.

## The Link Appeared in the Spring of 2020

Followed over a moving window of one year, the correlation jumped during the pandemic crash and never went back:

{% capture code_rolling %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

closes = {}
for ticker in ["BTC-USD", "^IXIC"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

days = closes["^IXIC"].loc["2010-12-31":].index
returns = pd.DataFrame({ticker: close.reindex(days, method="ffill") for ticker, close in closes.items()}).pct_change().dropna()

# the correlation over the previous 252 trading days, read at the end of each week
rolling = returns["BTC-USD"].rolling(252).corr(returns["^IXIC"]).loc["2014":"2025"]
weekly = rolling.groupby(rolling.index.to_period("W-FRI")).tail(1)

# the same without the single day of 12 March 2020, and 2020 to 2025 without February to April 2020
without_day = returns.drop(pd.Timestamp("2020-03-12"))
rolling_without_day = without_day["BTC-USD"].rolling(252).corr(without_day["^IXIC"])
after = returns.loc["2020":"2025"]
without_spring = after.drop(after.loc["2020-02":"2020-04"].index)
correlation_without_spring = without_spring["BTC-USD"].corr(without_spring["^IXIC"])
```
{% endcapture %}
{% include ft-chart.html id="bsc-rolling" src="/assets/data/article-charts.json" label="Rolling one-year correlation of bitcoin with the Nasdaq, 2014 to 2025" code=code_rolling mcp="What was the rolling 252-day correlation of the daily returns of bitcoin BTC-USD against the Nasdaq Composite ^IXIC from 2014 to 2025, sampled at the end of each week, with no benchmark?" %}

**Without the three months of the pandemic crash, the correlation from 2020 to 2025 was still about 0.36.**

A single day explains the jump. On 12 March 2020, the day after the World Health Organization called the coronavirus a pandemic, bitcoin lost more than a third of its value and the Nasdaq almost a tenth. One day like that moves a whole year's correlation. But leaving that day out, or the whole spring, hardly changes the result for the six years, so the link that started in the crash stayed.

It did not grow further when the first American funds holding bitcoin itself began trading in January 2024. The correlation was a little lower in the two years after than in the two years before, and in April 2024 the one-year figure fell close to zero before rising again. Why the link appeared is harder to say. My reading is that bitcoin came to be held more and more by the same kind of funds and traders that hold technology shares, who bought both with cheap money in 2020 and 2021 and sold both when rates rose in 2022. The data shows when the two began to move together, not why.

## Bitcoin Fell With Stocks on Their Worst Days

For a portfolio the days that matter are the bad ones. The Nasdaq fell by more than 2% on about 50 trading days from 2014 to 2019 and on about 125 from 2020 to 2025:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

closes = {}
for ticker in ["BTC-USD", "^IXIC"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

days = closes["^IXIC"].loc["2010-12-31":].index
returns = pd.DataFrame({ticker: close.reindex(days, method="ffill") for ticker, close in closes.items()}).pct_change().dropna()

results = {}
for label, (start, end) in {"2014 to 2019": ("2014", "2019"), "2020 to 2025": ("2020", "2025")}.items():
    period = returns.loc[start:end]
    falls = period[period["^IXIC"] < -0.02]
    results[label] = {
        "Bitcoin on those days": falls["BTC-USD"].mean(),
        "Nasdaq on those days": falls["^IXIC"].mean(),
        "Share of those days bitcoin fell": (falls["BTC-USD"] < 0).mean(),
        "Share of all days bitcoin fell": (period["BTC-USD"] < 0).mean(),
    }
results = pd.DataFrame(results)

# bitcoin's beta to the Nasdaq in each half
beta = {}
for label, (start, end) in {"2014 to 2019": ("2013-12-31", "2019-12-31"), "2020 to 2025": ("2019-12-31", "2025-12-31")}.items():
    toolkit = Toolkit(["BTC-USD"], api_key=API_KEY, start_date=start, end_date=end, benchmark_ticker="^IXIC")
    beta[label] = toolkit.performance.get_beta(period="all")
```
{% endcapture %}
{% include ft-chart.html id="bsc-falls" src="/assets/data/article-charts.json" label="Bitcoin on the days the Nasdaq fell by more than 2 percent, 2014 to 2019 and 2020 to 2025" code=code_falls mcp="What was the beta and the bull and bear beta of bitcoin BTC-USD against the Nasdaq Composite ^IXIC as benchmark over 2014 to 2019 and over 2020 to 2025, each as one value for the whole period?" %}

**From 2020 to 2025 bitcoin fell on three in four of the days the Nasdaq lost more than 2%, by about 3% on average.**

Before 2020 those days made no difference to bitcoin. It fell on about half of them, the same as on any other day, and its average move was close to zero. From 2020 a bad day for stocks was a bad day for bitcoin too. Its beta, the average move of bitcoin for each 1% move of the Nasdaq, rose from close to zero to about 1.

That is what took away most of the diversification. The textbook case for an asset that moves on its own is that it holds up when the rest falls, and from 2020 bitcoin didn't on the days when that was needed most. The same happens to stock markets of different countries, whose links are tightest in a crash, as in [diversification in a crash](/articles/diversification-in-a-crash).

## The Correlation Says Little About the Year's Result

A correlation of 0.4 is still a loose link. Squared, it says how much of bitcoin's daily ups and downs went with the Nasdaq's: about a sixth. The rest was bitcoin's own, so a year's results could still go far apart:

{% capture code_misleads %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

closes = {}
for ticker in ["BTC-USD", "^IXIC"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

days = closes["^IXIC"].loc["2010-12-31":].index
prices = pd.DataFrame({ticker: close.reindex(days, method="ffill") for ticker, close in closes.items()})

# the correlation on daily, weekly and monthly returns, on the stock market's trading days
horizons = {}
for name, rule in {"Daily": None, "Weekly": "W-FRI", "Monthly": "ME"}.items():
    row = {}
    for label, (start, end) in {"2014 to 2019": ("2014", "2019"), "2020 to 2025": ("2020", "2025")}.items():
        period = prices.loc[f"{int(start) - 1}-12-24":end]
        period = period if rule is None else period.resample(rule).last()
        returns = period.pct_change().loc[start:end].dropna()
        row[label] = returns["BTC-USD"].corr(returns["^IXIC"])
    horizons[name] = row
horizons = pd.DataFrame(horizons).T

# 2025: both rebased to 100 at the close of 2024
year = prices.loc["2024-12-31":"2025-12-31"]
year = year / year.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bsc-misleads" src="/assets/data/article-charts.json" label="Correlation of bitcoin with the Nasdaq by horizon, and both in 2025" code=code_misleads mcp="What was the correlation matrix of bitcoin BTC-USD and the Nasdaq Composite ^IXIC on weekly and on monthly returns over 2014 to 2019 and over 2020 to 2025, with no benchmark, and how did both prices move in 2025, rebased to 100 at the end of 2024?" %}

**In 2025 the daily correlation was close to 0.5, yet bitcoin ended the year 6% lower while the Nasdaq rose 20%.**

Correlation counts how closely the two moved the same way from day to day. Where each ended the year also depends on the size of its own moves. In 2025 bitcoin and the Nasdaq moved together often enough, but bitcoin's own swings were far larger: after its record in October it fell by about a third and ended the year below where it began, while stocks held their gain. So a high correlation says that a bad day for one is likely a bad day for the other, and little about whether a year will be good for both.

The level also depends on the horizon it is measured over. On monthly returns the correlation from 2020 to 2025 was above 0.5, on weekly returns closer to 0.3. Every horizon shows the same break in 2020, so the change is real, but a single figure for "the" correlation depends on that choice. The same goes for the window: over 2014 to 2025 as a whole the daily correlation was about 0.2, which is why [bitcoin's volatility](/articles/bitcoin-volatility) over those years could be called only loosely tied to stocks. That average mixes two periods that had little in common.

## What This Means for a Portfolio

The textbook is right that an asset moving on its own lowers a portfolio's risk, even when it swings far more than the rest. Bitcoin showed both sides of that. I added it in small amounts to a portfolio of the Nasdaq, rebalanced every day, and measured how much the portfolio's volatility, how far it moves up and down in a normal year, changed against the Nasdaq alone:

{% capture code_portfolio %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

closes = {}
for ticker in ["BTC-USD", "^IXIC"]:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-12-01", end_date="2025-12-31", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="daily")["Adj Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    closes[ticker] = close

days = closes["^IXIC"].loc["2010-12-31":].index
returns = pd.DataFrame({ticker: close.reindex(days, method="ffill") for ticker, close in closes.items()}).pct_change().dropna()


def change_in_volatility(nasdaq_vol, bitcoin_vol, correlation, weight):
    """Volatility of a mix with this weight in bitcoin and the rest in the Nasdaq, against the Nasdaq alone."""
    variance = ((1 - weight) * nasdaq_vol) ** 2 + (weight * bitcoin_vol) ** 2 + 2 * weight * (1 - weight) * correlation * nasdaq_vol * bitcoin_vol
    return np.sqrt(variance) / nasdaq_vol - 1


inputs = {}
for label, (start, end) in {"2014 to 2019": ("2014", "2019"), "2020 to 2025": ("2020", "2025")}.items():
    period = returns.loc[start:end]
    inputs[label] = (period["^IXIC"].std() * np.sqrt(252), period["BTC-USD"].std() * np.sqrt(252), period["BTC-USD"].corr(period["^IXIC"]))

weights = [i / 100 for i in range(0, 11)]
lines = pd.DataFrame({
    "2014 to 2019": [change_in_volatility(*inputs["2014 to 2019"], w) for w in weights],
    "2020 to 2025": [change_in_volatility(*inputs["2020 to 2025"], w) for w in weights],
    # the volatilities of 2020 to 2025 with the correlation of 2014 to 2019
    "Old correlation": [change_in_volatility(*inputs["2020 to 2025"][:2], inputs["2014 to 2019"][2], w) for w in weights],
}, index=[f"{w:.0%}" for w in weights])
```
{% endcapture %}
{% include ft-chart.html id="bsc-portfolio" src="/assets/data/article-charts.json" label="Change in the volatility of a Nasdaq portfolio with up to 10 percent in bitcoin, 2014 to 2019 and 2020 to 2025" code=code_portfolio mcp="What were the yearly volatility of the daily returns of bitcoin BTC-USD and the Nasdaq Composite ^IXIC and the correlation between them over 2014 to 2019 and over 2020 to 2025, with no benchmark?" %}

**From 2014 to 2019 a 5% holding of bitcoin made a Nasdaq portfolio about 2% calmer, and from 2020 to 2025 it made it a little more volatile.**

The higher correlation did that. With the swings of 2020 to 2025 and the correlation of the years before, the same 5% would have made the portfolio about 4% calmer. Before 2020 the calmest mix held about 4% in bitcoin, and from 2020 it held none.

For a professional that means treating bitcoin's link with stocks as something that changes with the period. A correlation measured over 2014 to 2019 described a market that no longer existed by the end of 2020, and next to the correlation it pays to check how bitcoin behaved on the stock market's bad days. From 2020 to 2025 bitcoin did not spread the risk of a portfolio of shares. A case for holding it had to rest on its own return. What would change that is a correlation back close to zero for several years in a row, including the stock market's falls.

[^baur]: [Dirk G. Baur, KiHoon Hong and Adrian D. Lee, Bitcoin: Medium of exchange or speculative assets?, Journal of International Financial Markets, Institutions and Money, 2018](https://ideas.repec.org/a/eee/intfin/v54y2018icp177-189.html){:target="_blank"}
[^liu]: [Yukun Liu and Aleh Tsyvinski, Risks and Returns of Cryptocurrency, NBER working paper 24877, 2018](https://ideas.repec.org/p/nbr/nberwo/24877.html){:target="_blank"}
[^imf]: [Tobias Adrian, Tara Iyer and Mahvash S. Qureshi, Crypto Prices Move More in Sync With Stocks, Posing New Risks, IMF Blog, 11 January 2022](https://www.imf.org/en/Blogs/Articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks){:target="_blank"}

### Data and method

**Source:** the daily price of bitcoin in US dollars and the daily closes of the Nasdaq Composite and the S&P 500 via FinancialModelingPrep, and of COMEX gold futures via Yahoo Finance, from December 2010 to 31 December 2025. The test covers 2014 to 2025.

**How the series is built:** each ticker is fetched on its own, and bitcoin is then read on the stock market's trading days, so its moves over a weekend or holiday count in the next trading day's return. Bitcoin's daily price is set at the end of a 24-hour day, a few hours after the New York close, so part of a day's news lands in the next day's bitcoin return. Correlations of bitcoin's return with the Nasdaq's on the day before or the day after were close to zero, so that gap hides little. The indices are prices without dividends.

**What I did to it:** correlations are Pearson correlations of daily returns within each calendar year, within 2014 to 2019 and 2020 to 2025, and over a rolling window of 252 trading days. The rise between the two halves is too large to be chance, and the block bootstrap behind that is in the rolling chart's note. The portfolio holds fixed weights, rebalanced daily, and its volatility comes from each half's volatilities and correlation. The line with the old correlation swaps only the correlation.

**Limits:** six years on each side are enough to show the break, but not to say whether the link of 2020 to 2025 will last. A correlation only measures moves in a straight line and hides how much larger bitcoin's moves were. Bitcoin's price differs a little between exchanges and data vendors.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the prices ([historical data docs](/projects/financetoolkit/docs/toolkit)) and calculates the [correlation matrix](/projects/financetoolkit/docs/performance) and the beta. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Dirk Baur, KiHoon Hong and Adrian Lee, [Bitcoin: Medium of exchange or speculative assets?](https://ideas.repec.org/a/eee/intfin/v54y2018icp177-189.html){:target="_blank"} (Journal of International Financial Markets, Institutions and Money 54, 2018), the early finding of no link; Yukun Liu and Aleh Tsyvinski, [Risks and Returns of Cryptocurrency](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html){:target="_blank"} (Review of Financial Studies, 2021), on what does drive crypto returns; and, on this site, [gold and stocks](/articles/gold-stock-correlation), an older asset whose link with shares also changed over time.

{% include ft-charts-script.html %}
