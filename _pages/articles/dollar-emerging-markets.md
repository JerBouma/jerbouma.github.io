---
title: "Does a Strong Dollar Hurt Emerging Markets?"
seo_title: "The Dollar and Emerging Markets: Every Month From 1994 to 2025"
date: 2039-02-15 15:00:00 +0100
last_modified_at: 2039-02-15
permalink: /articles/dollar-emerging-markets
excerpt: "In the months in which the dollar rose most from 1994 to 2025, emerging market shares lost about twice as much as US shares. Most of that link dates from 2008, and shares in Europe and Japan lost just as much."
description: "Does a strong dollar hurt emerging markets? From 1994 to 2025 their shares lost about twice as much as US shares in the strongest dollar months, mostly since 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "When the dollar climbs, emerging markets are said to suffer, because so much of their borrowing is in dollars. Thirty years of monthly returns show how strong that link was, when it appeared and what it cannot tell you."
key_points:
  - "In the months in which the dollar rose most, emerging market shares lost about twice as much as US shares, and in the months in which it fell most they gained more than twice as much."
  - "Emerging market shares also fell in their own currency, so the damage went further than the exchange rate. The link has held since the financial crisis of 2008, also after economists described it."
  - "Shares in Europe and Japan, held in dollars, lost just as much when the dollar rose, and the dollar's move in one year said little about emerging markets in the next."
cover:
  image: /assets/images/articles/dollar-emerging-markets/cover.jpg
  alt: "A sepia photograph of a busy quay with horse carts stacked with sacks of coffee, workers in the foreground and the masts and loose sails of many sailing ships behind them."
  credit: "Marc Ferrez, Coffee being loaded in the port of Santos, about 1880, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cafe_porto_Santos_1880.jpg"
  position: "50% 62%"
  creator: "Marc Ferrez"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From the start of 2002 to the spring of 2008 the dollar lost two fifths of its value against the other major currencies. Over the same six years, $100 in an emerging markets index fund grew to about $400 with dividends, while $100 in an S&P 500 index fund grew to $130.

Does a strong dollar hurt emerging markets? Month by month, it did. In the months in which the dollar rose most, emerging market shares lost about twice as much as US shares. But most of that link dates from 2008, shares in Europe and Japan held in dollars fell just as far, and the dollar's move in one year told you little about the next. That matters for anyone who holds emerging markets next to US shares, because a rising dollar was one of the things that made them fall behind. I use the Vanguard emerging markets index fund with dividends from 1994, the stock market indices of seven emerging economies with the Bank for International Settlements' exchange rates, and the ICE US Dollar Index, all to December 2025.

## In the Strongest Dollar Months, Emerging Markets Fell Twice as Far

The idea comes from economists at the Bank for International Settlements (BIS). Valentina Bruno and Hyun Song Shin linked bank lending across borders to exchange rates in 2014.[^bs] With Stefan Avdjiev and Catherine Casanova they then found that a stronger dollar came with less dollar lending across borders and "lower real investment in emerging market economies".[^abcs] The reasoning is that companies and banks in those economies borrow a lot in dollars. When the dollar rises, their debts weigh more in their own currency, lenders pull back, and what they invest and earn falls with it. Their shares should then do worse than US shares when the dollar climbs.

The dollar index measures the dollar against six currencies of rich economies, with the euro the largest part, so no emerging market currency is in it. I sorted every month from 1994 to 2025 into ten equal groups, from the months in which the dollar fell most to those in which it rose most. The further the dollar rose, the worse emerging markets did:

{% capture code_tenths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["VEIEX", "VFINX", "DX-Y.NYB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
factors = toolkit.performance.get_factor_returns(region="Developed ex US", period="monthly")

# month-end closes with dividends reinvested; weekend rows are dropped
close = toolkit.get_historical_data()["Adj Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].resample("ME").last()
returns = close.pct_change().loc["1994-06":"2025-12"]
returns.columns = ["Emerging markets", "S&P 500", "Dollar index"]

# Kenneth French's market return of the developed markets outside the US, in dollars
factors.index = pd.to_datetime(factors.index.astype(str)).to_period("M").to_timestamp("M")
returns["Developed ex US"] = (factors["Mkt-RF"] + factors["RF"]).astype(float)

# ten groups of months by the dollar index's change, 1 = fell most, 10 = rose most
returns["Tenth"] = pd.qcut(returns["Dollar index"], 10, labels=False) + 1
print(returns.groupby("Tenth").mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="dem-tenths" src="/assets/data/article-charts.json" label="Average monthly return of emerging markets, developed markets outside the US and the S&P 500 by tenth of months ranked on the dollar index's change" code=code_tenths mcp="Using monthly returns with dividends of VEIEX and VFINX and the ICE US Dollar Index (DX-Y.NYB) from Yahoo Finance, and the Developed ex US market return (Mkt-RF plus RF) of the Fama-French factors, June 1994 to December 2025, sort the months into ten groups by the dollar index's change. What was the average return of each fund and of the Developed ex US market in each group?" %}

**In the tenth of months in which the dollar rose most, the emerging markets fund lost 3.6% on average, about twice as much as the S&P 500 fund.** In the tenth in which the dollar fell most it went the other way, and emerging markets gained more than twice as much as US shares. A gap of that size over 30 years of months is too large to be chance.

US shares also did worse when the dollar rose, because the dollar tends to climb when investors everywhere sell shares. Emerging markets simply moved further in the same direction.

## Emerging Market Shares Fell in Their Own Currency Too

A fund held in dollars loses in two ways when the dollar rises: the shares can fall in their own currency, and that currency buys fewer dollars. The second part is simple arithmetic. The first is what the BIS economists had in mind, because it would mean the companies themselves were hurt.

To separate the two I took the stock market indices of seven emerging economies (Brazil, Mexico, South Korea, Taiwan, India, Indonesia and China) in their own currencies, and their exchange rates against the dollar, from 1997. Shares everywhere follow Wall Street, so I first took out the part of each month's move that simply followed the S&P 500. What was left still went with the dollar, for emerging markets in the opposite direction from rich ones:

{% capture code_local %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics, Toolkit

emerging = {"^BVSP": "Brazil", "^MXX": "Mexico", "^KS11": "South Korea", "^TWII": "Taiwan", "^BSESN": "India", "^JKSE": "Indonesia", "000001.SS": "China"}
developed = {"^GDAXI": "Germany", "^FTSE": "United Kingdom", "^N225": "Japan", "^FCHI": "France", "^AXJO": "Australia"}

toolkit = Toolkit(["VFINX", "DX-Y.NYB"] + list(emerging) + list(developed), api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
economics = Economics(start_date="1997-01-01", end_date="2025-12-31")

history = toolkit.get_historical_data()
close, adjusted = history["Close"], history["Adj Close"]
close.index = adjusted.index = pd.to_datetime(close.index.astype(str))
close, adjusted = close[close.index.dayofweek < 5].resample("ME").last(), adjusted[adjusted.index.dayofweek < 5].resample("ME").last()

# units of each currency per US dollar, from the Bank for International Settlements
rates = economics.get_exchange_rates(countries=list(emerging.values())).astype(float)
rates.index = pd.to_datetime(rates.index.astype(str))
rates = rates.ffill().resample("ME").last()

months = slice("1997-08", "2025-12")
drivers = sm.add_constant(pd.DataFrame({"Dollar": close["DX-Y.NYB"].pct_change(), "S&P 500": adjusted["VFINX"].pct_change()}).loc[months])
shares = pd.DataFrame({name: close[ticker].pct_change() for ticker, name in {**emerging, **developed}.items()}).loc[months]
currencies = pd.DataFrame({name: (1 / rates[name]).pct_change() for name in emerging.values()}).loc[months]

# the change that came with a 10% rise in the dollar, beyond what the S&P 500 did the same month
for label, frame in [("Share prices in own currency", shares), ("Currencies in US dollars", currencies)]:
    slopes = {name: sm.OLS(frame[name], drivers, missing="drop").fit().params["Dollar"] * 0.1 for name in frame}
    print(label, pd.Series(slopes).round(3).to_dict())

# the average fall in the tenth of months in which the dollar rose most
strongest = drivers["Dollar"] >= drivers["Dollar"].quantile(0.9)
print(shares[list(emerging.values())][strongest].mean(axis=1).mean(), currencies[strongest].mean(axis=1).mean())
```
{% endcapture %}
{% include ft-chart.html id="dem-local" src="/assets/data/article-charts.json" label="Change in share prices in their own currency and in emerging market currencies for a 10 percent rise in the dollar index, beyond the S&P 500's move" code=code_local mcp="Using monthly closes from Yahoo Finance of the stock market indices of Brazil, Mexico, South Korea, Taiwan, India, Indonesia, China, Germany, the United Kingdom, Japan, France and Australia, of VFINX and of the ICE US Dollar Index (DX-Y.NYB), and the Bank for International Settlements exchange rates per US dollar, August 1997 to December 2025, how did each market's share prices in its own currency and each emerging market currency move with the dollar index, after allowing for the S&P 500's return in the same month?" %}

**Apart from what followed Wall Street, emerging market shares fell in their own currency when the dollar rose, while shares in Germany, France and Japan gained.** For every 10% the dollar rose beyond what Wall Street did, emerging market shares lost about 2% in their own currency, and their currencies fell against the dollar as well. In South Korea and Taiwan almost all of it was the currency.

Shares in Europe and Japan behave the other way because their exporters earn more in their own currency when it weakens against the dollar. That companies in emerging markets did worse instead fits the BIS reasoning about dollar debts. That is my reading: the data shows the pattern, and other things that move with the dollar, such as commodity prices, could explain part of it.

## The Link Has Been Strong Since 2008

The link was not there for the whole 30 years. One way to see when it held is the correlation, a number that measures how closely two series move together: it is 0 when they move independently and -1 when they always move in opposite directions. Measured over the five years to each month, the correlation of emerging markets with the dollar was close to zero until the financial crisis and far below zero after it:

{% capture code_corr %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["VEIEX", "VFINX", "DX-Y.NYB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Adj Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].resample("ME").last()
returns = close.pct_change().loc["1994-06":"2025-12"]

# the correlation with the dollar index over the five years to each month
rolling = pd.DataFrame({name: returns[ticker].rolling(60).corr(returns["DX-Y.NYB"]) for ticker, name in [("VEIEX", "Emerging markets"), ("VFINX", "S&P 500")]}).dropna()
print(rolling.resample("YE").last().round(2))

# the correlation before and after 2008, and from 2015
for start, end in [("1994-06", "2007-12"), ("2008-01", "2025-12"), ("2015-01", "2025-12")]:
    part = returns.loc[start:end]
    print(start, end, round(part["VEIEX"].corr(part["DX-Y.NYB"]), 2))
```
{% endcapture %}
{% include ft-chart.html id="dem-corr" src="/assets/data/article-charts.json" label="Rolling five-year correlation of the emerging markets fund and the S&P 500 fund with the dollar index" code=code_corr mcp="Using monthly returns with dividends of VEIEX and VFINX and the ICE US Dollar Index (DX-Y.NYB) from Yahoo Finance, June 1994 to December 2025, what was the correlation of each fund's monthly return with the dollar index's monthly change over rolling five-year windows?" %}

**Before 2008 emerging market returns and the dollar hardly moved together; from 2008 they moved clearly in opposite directions.** The Asian crisis of 1997 and the Russian default of 1998 hit emerging markets hard, but the dollar did not move with them in any steady way. After Lehman Brothers failed in September 2008, the two began to move against each other month after month, and that held with the crisis years themselves left out.

I chose the split at 2008 after looking at the data, which makes the change look sharper than it was. The same turn shows up in [the dollar as a safe haven](/articles/dollar-safe-haven), where the dollar began to rise in the worst months for US shares from 2008. A pattern found by researchers often weakens once it is published, so I also checked the years after Bruno and Shin's work appeared. The link was just as strong then.

## Over the Dollar's Long Swings, the Lead Changed Hands

Month by month the link is noisy, but it adds up over the dollar's long swings. The dollar peaked in January 2002, hit its low in March 2008 and then rose for most of the years since. Emerging markets did well against US shares only while it fell:

{% capture code_cycles %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["VEIEX", "VFINX", "DX-Y.NYB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Adj Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].resample("ME").last().loc["1994-05":"2025-12"]

# the emerging markets fund's growth relative to the S&P 500 fund's, May 1994 = 100
relative = (close["VEIEX"] / close["VEIEX"].iloc[0]) / (close["VFINX"] / close["VFINX"].iloc[0]) * 100

# each span between the dollar's high of January 2002, its low of March 2008 and its high of September 2022
edges = ["1994-05-31", "2002-01-31", "2008-03-31", "2022-09-30", "2025-12-31"]
for start, end in zip(edges[:-1], edges[1:]):
    print(start, end, (close.loc[end] / close.loc[start]).round(2).to_dict(), round(relative[end]))
```
{% endcapture %}
{% include ft-chart.html id="dem-cycles" src="/assets/data/article-charts.json" label="Emerging markets fund relative to the S&P 500 fund and the dollar index, 1994 to 2025" code=code_cycles mcp="Using month-end closes with dividends of VEIEX and VFINX and the ICE US Dollar Index (DX-Y.NYB) from Yahoo Finance, how much did each grow from May 1994 to January 2002, from January 2002 to March 2008, from March 2008 to September 2022 and from September 2022 to December 2025?" %}

**While the dollar fell from 2002 to 2008, the emerging markets fund grew fourfold; in the two periods in which it rose, US shares did far better.** From 2008, as the dollar rose by more than a third, $100 in US shares grew about sevenfold against less than twofold for emerging markets.

Over the whole period the S&P 500 fund did far better, and almost all of that gap came in the years when the dollar rose. That doesn't settle the long-run case for emerging markets. Their shares carry more risk, and the case for holding them rests on decades of returns in many countries, not on one fund's 31 years. In each of the dollar's long swings, emerging markets did better against US shares while it fell and worse while it rose, but three swings are few. After the dollar's high in September 2022, when the Federal Reserve was raising rates quickly, it fell by about a tenth, yet US shares, led by the largest technology companies, still did better than emerging markets to the end of 2025.

## Europe and Japan Lagged Just as Much, and a Year Says Little About the Next

Two results argue against reading too much into the dollar for emerging markets alone. The first is that they were not special. In the months in which the dollar rose most, shares in the rich economies outside the US, held in dollars, lost a little more than emerging markets did. The dollar index is built from the euro, the yen, the pound and other rich-country currencies, so a share in Frankfurt or Tokyo held in dollars loses almost by definition when the index rises. Emerging markets did no worse than those markets when the dollar rose. What is left for them is the fall of their share prices in their own currency.

The second is that the link works within the same month. Over whole calendar years it is weaker:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["VEIEX", "VFINX", "DX-Y.NYB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-05-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Adj Close"]
close.index = pd.to_datetime(close.index.astype(str))
yearly = close[close.index.dayofweek < 5].resample("YE").last().pct_change().loc["1995":"2025"]
yearly["Emerging minus S&P 500"] = yearly["VEIEX"] - yearly["VFINX"]

# the gap in years when the dollar rose and fell, and in the year after
rising = yearly["DX-Y.NYB"] > 0
print(yearly.groupby(rising)["Emerging minus S&P 500"].agg(["mean", "count"]).round(3))
print(yearly["Emerging minus S&P 500"].shift(-1).groupby(rising).mean().round(3))
```
{% endcapture %}
{% include ft-chart.html id="dem-years" src="/assets/data/article-charts.json" label="Calendar-year return of the emerging markets fund minus the S&P 500 fund against the change in the dollar index, 1995 to 2025" code=code_years mcp="Using year-end closes with dividends of VEIEX and VFINX and the ICE US Dollar Index (DX-Y.NYB) from Yahoo Finance, 1994 to 2025, what was each calendar year's return of VEIEX minus VFINX and the dollar index's change that year?" %}

**In years in which the dollar rose, emerging markets trailed US shares by about 9 percentage points on average, and in years in which it fell they led by about 6, a difference that could simply be chance.** The exceptions are large, and with only 31 years a few crises decide the average.

The dollar's move in one year also said little about how emerging markets did in the next. To use the link you would have to forecast the dollar first, which is hard in itself.

## What This Means for an International Allocator

From 1994 to 2025 emerging market shares did worst in the months when the dollar rose most, and the link has been strong since 2008. For a portfolio manager, that makes the dollar the first thing to move in a stress test of an emerging markets allocation: **a scenario with a sharply rising dollar should come with a fall in those markets about twice that of US shares.**

It also shows what a currency hedge can and can't do. In the tenth of months in which the dollar rose most, emerging market share prices fell about as much on average in their own currency as their currencies fell against the dollar. A hedge only removes the second part, so it would have taken away about half of the loss. Next to that, shares in Europe and Japan held in dollars lost as much in those months, so a dollar-based investor carries much of the same exposure in any foreign shares.

The data gives no timing rule, though. The dollar's rise hurt emerging markets in the same month it happened, not in the months or years after, and even then most of the ups and downs of emerging markets against US shares came from other things. That makes the dollar one exposure among several in the choice between emerging markets and US shares, and one worth putting in every stress test of it.

[^bs]: [Valentina Bruno and Hyun Song Shin, Cross-border banking and global liquidity, BIS Working Paper 458, 2014](https://www.bis.org/publ/work458.htm){:target="_blank"}
[^abcs]: [Stefan Avdjiev, Valentina Bruno, Catherine Casanova and Hyun Song Shin, The dollar exchange rate as a global risk factor: evidence from investment, BIS Working Paper 695, 2018](https://www.bis.org/publ/work695.htm){:target="_blank"}

### Data and method

**Source:** daily closes, adjusted for dividends, of the Vanguard Emerging Markets Stock Index Fund (VEIEX, Investor Shares) from May 1994 and of the Vanguard 500 Index Fund (VFINX), daily closes of the ICE US Dollar Index (DX-Y.NYB), and the price indices of the stock markets of Brazil (Bovespa), Mexico (IPC), South Korea (KOSPI), Taiwan (TAIEX), India (Sensex), Indonesia (Jakarta Composite), China (Shanghai Composite), Germany (DAX), the United Kingdom (FTSE 100), Japan (Nikkei 225), France (CAC 40) and Australia (ASX 200), all via Yahoo Finance; the Bank for International Settlements' daily exchange rates per US dollar; and the Developed ex US market return of the Kenneth R. French Data Library. All data runs to 31 December 2025.

**How the series is built:** the funds' returns include dividends and are after the funds' costs. VEIEX is an index fund of emerging market shares. The dollar index is a weighted average of the dollar against the euro, yen, pound, Canadian dollar, Swedish krona and Swiss franc; a rise means the dollar gained. The country indices are price indices without dividends. French's Developed ex US return is the value-weighted market return of the developed markets outside the US, in dollars, built as Mkt-RF plus RF.

**What I did to it:** returns are from month-end closes, June 1994 to December 2025 (379 months); weekend rows that the price history carries forward are dropped. The ten groups of months are ranked on the dollar index's monthly change. The gap between the emerging markets fund and the S&P 500 fund has a slope of -0.56 on the dollar's change (t-value 5.7 in size), and the strongest tenth against the other months a t-value of 2.6. The country test runs from August 1997, when every index has data: each market's monthly change is regressed on the dollar index's change and the S&P 500 fund's return; averaged over the seven emerging markets the slope is -0.22 for share prices (t-value 2.5 in size) and -0.37 for currencies (t-value 9.1), and over the five developed markets 0.26 for share prices (t-value 4.5). Without the S&P 500 in the regression the emerging market slopes are -0.69 and -0.49. The change in the emerging markets fund's slope on the dollar from 2008 has a t-value of 5.2 in size; the gap's slope on the dollar is -0.55 up to 2014 and -0.56 from 2015. The emerging markets fund minus French's developed markets has a slope of 0.04 on the dollar. The dollar's change accounts for about 8% of the month-to-month variation in the emerging markets fund's gap to the S&P 500 fund (17% from 2008) and about 10% across calendar years. In the strongest tenth of dollar months in the country panel, emerging market share prices fell 2.2% in their own currency and their currencies 2.0%. The dollar's highs and lows are found on month-end closes with a 20% rule. For calendar years, the difference between rising and falling dollar years has a t-value of 1.6, and for the year after 0.9.

**Limits:** one fund, one dollar index and 31 years. The dollar index leaves out the currencies of China, Mexico and other large trading partners, so it is a narrow measure of the dollar; I used it because it holds no emerging market currency, which keeps the test from being arithmetic for them. The country indices are equal-weighted in the averages, without dividends, and the Shanghai Composite was long closed to most foreign investors. The split at 2008 was chosen after looking at the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the fund and index prices, the Bank for International Settlements' exchange rates ([Economics docs](/projects/financetoolkit/docs/economics)) and Kenneth French's factor returns. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Maurice Obstfeld and Haonan Zhou, [The Global Dollar Cycle](https://www.brookings.edu/articles/the-global-dollar-cycle/){:target="_blank"} (Brookings Papers on Economic Activity, 2022), on how a stronger dollar has come with weaker growth and tighter financial conditions in emerging and developing economies. Boris Hofmann, Ilhyock Shim and Hyun Song Shin, [Bond risk premia and the exchange rate](https://www.bis.org/publ/work775.htm){:target="_blank"} (BIS Working Paper 775, 2019), which finds that it is the currency's rate against the dollar, not against a trade-weighted basket, that moves emerging market bond spreads. [Does diversification work in a crash?](/articles/diversification-in-a-crash), on how share markets move together when they fall.

{% include ft-charts-script.html %}
