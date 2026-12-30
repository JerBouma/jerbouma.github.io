---
title: "Options Expiration Week Tested: The Lead Ended in 2008"
seo_title: "Options Expiration Week Returns: S&P 500 Tested, 1928 to 2025"
date: 2037-03-17 15:00:00 +0100
last_modified_at: 2037-03-17
permalink: /articles/options-expiration-week
excerpt: "From 1983 to 2008 the S&P 100 gained about 0.5% in the average options expiration week, against less than 0.1% in other weeks. From 2009 to 2025 that lead was gone, and across 1990 to 2025 expiry weeks did about as well as any other."
description: "The options expiration week effect tested on the S&P 100 and S&P 500, 1928 to 2025, and eight other markets: a lead in expiry weeks up to 2008 that then went away."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "In the week options expire, the banks that sold them unwind their hedges, and a well-known study found large US stocks did well in those weeks. Up to 2008 the data agrees. After that the lead went away."
key_points:
  - "From 1983 to 2008 the S&P 100 gained 0.47% in the average options expiration week against 0.06% in other weeks, a gap too large to be chance."
  - "From 2009 to 2019 expiry weeks did about as well as other weeks, and from 2020 to 2025 worse, so over 1990 to 2025 the S&P 500 gained 0.23% in expiry weeks against 0.17% in other weeks."
  - "Before listed options existed the same week of the month was ordinary, and eight other stock markets did no better in their expiry weeks from 2000 to 2025."
cover:
  image: /assets/images/articles/options-expiration-week/cover.jpg
  alt: "Seventeenth-century still life of a gilded mirror, a brass candlestick with a burnt-down candle, a vase of flowers, stacked books and a green hourglass with a clock face on a dark table."
  credit: "Still Life with a Mirror, a Candle and an Hourglass, Master of the Vanitas Texts, about 1650, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Master_of_the_Vanitas_Texts_Still_Life_With_a_Mirror,_a_Candle,_an_Hourglass.jpeg"
  position: "50% 60%"
  creator: "Master of the Vanitas Texts"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1983 to 2008 the S&P 100, the index of the largest US companies, gained 0.47% in the average week in which monthly options expire. In all other weeks it gained 0.06%.

That week runs up to the third Friday of the month, and a study by Chris Stivers and Licheng Sun made it known as a good week for large stocks with active options. Did it keep paying to own shares that week? Up to 2008 it did, and the gap was too large to be chance. From 2009 to 2025 the lead was gone, and over the whole period from 1990 to 2025 the S&P 500's expiry weeks did about as well as other weeks. A pattern that comes from how options are hedged can fade once enough traders know about it.

The textbook says that a calendar pattern anyone can see should be traded away once it is known, and that over time shares earn more than cash for the risk they carry. This test is about one week of the month. It doesn't test whether options make markets riskier, and nothing in it argues against holding shares. I use the weekly closing prices of the S&P 500 from 1928 and the S&P 100 from 1983, eight other stock indices from 2000 and Kenneth French's US market returns, all to December 2025.

## Expiry Weeks Did About as Well as Other Weeks

Stivers and Sun looked at the 100 largest US stocks, and found that their returns were high in the week of the third Friday and a little weak in the week after.[^ss13] Their explanation runs through the banks and trading firms that sell options. To stay neutral they hedge with shares, and as the options run out in the expiry week they unwind those hedges. When that means buying back shares they had sold short, prices get a push. For the S&P 500 as a whole, over 1990 to 2025, the week of the month made little difference:

{% capture code_weeks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)

historical = toolkit.get_historical_data(period="weekly")
weekly = historical["Return"].squeeze()
weekly.index = weekly.index.to_timestamp(how="end").normalize() - pd.Timedelta(days=2)  # each week labelled by its Friday
weekly = weekly.loc["1990-01-01":"2025-12-26"]

# the week of the third Friday (day 15 to 21) is the options expiration week
day = weekly.index.day
week_of_month = np.select([day <= 7, day <= 14, day <= 21, day <= 28], ["Ends 1st to 7th", "Ends 8th to 14th", "Ends 15th to 21st (expiry week)", "Ends 22nd to 28th (week after)"], "Ends 29th to 31st")
average = weekly.groupby(week_of_month).mean()
expiry, other = weekly[(day >= 15) & (day <= 21)], weekly[(day < 15) | (day > 21)]
print(average, expiry.mean(), other.mean())
```
{% endcapture %}
{% include ft-chart.html id="oxw-weeks" src="/assets/data/article-charts.json" label="S&P 500 average weekly return by the day of the month on which the week ends, 1990 to 2025" code=code_weeks mcp="Using the weekly returns of the S&P 500 index ^GSPC from Yahoo Finance from 1990 to December 2025, what was the average weekly return in the week of the third Friday of each month, in the week after it and in all other weeks?" %}

**From 1990 to 2025 the S&P 500 gained 0.23% in the average expiry week, against 0.17% in other weeks, a gap that could simply be chance.**

The week after expiry was a little weaker than the rest, also by a margin that could be chance. The week that did best ends early in the month, at the turn of the month, a pattern usually put down to pension money and salaries coming in. That pattern has [an article of its own](/articles/turn-of-the-month-effect). The quarterly expiry weeks, when index futures expire as well and [trading jumps on the Friday](/articles/triple-witching), did no better than the other months.

## The Lead Belonged to the Years Up to 2008

Stivers and Sun's first version of the study, from 2010, covered 1996 to 2008. The S&P 100 is the closest index to the stocks they studied, as its members have the most traded options. Split at the end of their data, the pattern turns around:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^OEX", "^GSPC"], start_date="1982-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)

historical = toolkit.get_historical_data(period="weekly")
weekly = historical["Return"]
weekly.index = weekly.index.to_timestamp(how="end").normalize() - pd.Timedelta(days=2)  # each week labelled by its Friday
weekly = weekly.loc["1983-01-01":"2025-12-26"]

day = weekly.index.day
group = np.select([(day >= 15) & (day <= 21), (day >= 22) & (day <= 28)], ["Expiry week", "Week after expiry"], "Other weeks")
period = pd.cut(weekly.index.year, [1982, 1995, 2008, 2025], labels=["1983 to 1995", "1996 to 2008 (study years)", "2009 to 2025"])

result = {}
for index in ["^OEX", "^GSPC"]:
    result[index] = weekly[index].groupby([period, group]).mean().unstack()
    # expiry weeks against all other weeks
    expiry = (day >= 15) & (day <= 21)
    result[index]["Other weeks"] = weekly[index][~expiry].groupby(period[~expiry]).mean()
print(result)
```
{% endcapture %}
{% include ft-chart.html id="oxw-periods" src="/assets/data/article-charts.json" label="S&P 100 and S&P 500 average weekly return in the expiry week, the week after and other weeks, 1983 to 1995, 1996 to 2008 and 2009 to 2025" code=code_periods mcp="Using the weekly returns of the S&P 100 index ^OEX and the S&P 500 index ^GSPC from Yahoo Finance, what was the average weekly return in the week of the third Friday of each month, in the week after it and in all other weeks, for 1983 to 1995, 1996 to 2008 and 2009 to 2025?" %}

**From 1983 to 2008 the S&P 100 gained 0.47% in the average expiry week against 0.06% in other weeks, and from 2009 to 2025 it gained 0.06% against 0.33%.**

Over the 26 years to 2008 the expiry week's lead is too large to be chance. The study's own years on their own are too short to say that, and the S&P 500, which also holds companies with less option trading, shows a smaller lead. The week after expiry was weak up to 2008 as well, the study's second prediction. From 2009 to 2019 expiry weeks did about as well as other weeks, and from 2020 to 2025 they did worse, also without the pandemic crash in March 2020. The change itself is too large to be chance when the data is split at the end of the study's sample, also without the crash weeks, and it gets less clear the later the split is put, in 2010 or 2013, when the study came out. So the pattern ended around the time it was studied, but the data can't say whether the study ended it.

That fits what David McLean and Jeffrey Pontiff found when they followed 97 published return patterns: they earned far less after the paper came out, as investors read the research and traded on it.[^mp16] Another reading is that the way options were traded and hedged changed over these years. The data shows the timing, not the cause.

## Before Listed Options, the Third Week Was Ordinary

If the expiry week did well because of options, it should not have done well before there were any. Listed stock options started in 1973, when the Chicago Board Options Exchange opened, and index options followed in 1983. Over the five years to each year, the gap between the third-Friday week and other weeks moved like this:

{% capture code_gap %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)

historical = toolkit.get_historical_data(period="weekly")
weekly = historical["Return"].squeeze()
weekly.index = weekly.index.to_timestamp(how="end").normalize() - pd.Timedelta(days=2)  # each week labelled by its Friday
weekly = weekly.loc["1928-01-01":"2025-12-26"]
expiry = (weekly.index.day >= 15) & (weekly.index.day <= 21)

# the average of the third-Friday weeks minus the average of all other weeks, over the five years to each year
gap = {}
for year in range(1932, 2026):
    window = (weekly.index.year > year - 5) & (weekly.index.year <= year)
    gap[year] = weekly[window & expiry].mean() - weekly[window & ~expiry].mean()
gap = pd.Series(gap)
```
{% endcapture %}
{% include ft-chart.html id="oxw-gap" src="/assets/data/article-charts.json" label="S&P 500 average weekly return in the week of the third Friday minus other weeks, over the five years to each year, 1932 to 2025" code=code_gap mcp="Using the weekly returns of the S&P 500 index ^GSPC from Yahoo Finance from 1928 to December 2025, for every year from 1932, what was the average return in the week of the third Friday of the month minus the average of all other weeks over the five years to that year?" %}

**From 1948 to 1972, before listed options, the third-Friday week gained 0.15% against 0.18% in other weeks, about the same.**

The gap swings both ways in every period, as averages over five years of weekly returns do. But only the years from the mid-1980s to 2008 show a lead that lasted, which is what an effect of options trading should look like.

The week after expiry was weak from 1948 to 1972 as well, by more than it was from 1983 to 2008, so its weakness can't be put down to options. My reading is that it belongs with the turn-of-the-month pattern: the week after expiry is the last full week before the month turns, and it is compared with weeks that hold the strong days around the turn.

## Other Markets Showed No Expiry-Week Lead

In Canada and Europe index options also expire on the third Friday, and in Japan on the second. If the unwinding of hedges lifts prices, those markets should show a lead in their expiry weeks too. From 2000 to 2025 they didn't:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

indices = {"^GSPC": 3, "^GSPTSE": 3, "^FTSE": 3, "^GDAXI": 3, "^FCHI": 3, "^AEX": 3, "^SSMI": 3, "^IBEX": 3, "^N225": 2}  # the Friday of the month on which options expire
toolkit = Toolkit(list(indices), start_date="1999-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"]
close.index = close.index.to_timestamp()

results = {}
for index, friday in indices.items():
    prices = close[index].dropna()
    prices = prices[prices.diff() != 0]  # leave out local holidays, on which the last price is repeated
    weekly = prices.resample("W-FRI").last().dropna().pct_change().loc["2000-01-01":"2025-12-26"]
    first = 7 * (friday - 1) + 1
    expiry = (weekly.index.day >= first) & (weekly.index.day <= first + 6)
    results[index] = {"Expiry week": weekly[expiry].mean(), "Other weeks": weekly[~expiry].mean()}
results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="oxw-markets" src="/assets/data/article-charts.json" label="Average weekly return in expiry weeks and other weeks in the S&P 500, S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35 and Nikkei 225, 2000 to 2025" code=code_markets mcp="Using daily closing prices from Yahoo Finance from 2000 to December 2025, what was the average weekly return in the week of the third Friday of each month against all other weeks for the S&P 500 ^GSPC, S&P/TSX ^GSPTSE, FTSE 100 ^FTSE, DAX ^GDAXI, CAC 40 ^FCHI, AEX ^AEX, SMI ^SSMI and IBEX 35 ^IBEX, and in the week of the second Friday for the Nikkei 225 ^N225?" %}

**Taken together, the eight markets outside the US gained 0.04% in the average expiry week and 0.10% in other weeks, a gap that could simply be chance.**

Of the nine markets, three did a little better in expiry weeks and six a little worse, and no single lead or shortfall stands out from chance. These years fall mostly after 2008, so they can't show whether Europe had the pattern when the US did. What they do show is that from 2000 to 2025 owning shares in expiry weeks didn't pay off in these markets as a group.

## Three Crash Weeks Move the Averages

Weekly averages over 36 years rest more on a few extreme weeks than they seem to. Two of the three worst weeks for the S&P 500 from 1990 to 2025 were expiry weeks: the week the New York Stock Exchange reopened after the attacks of 11 September 2001, and the week of the third Friday of March 2020, when the pandemic shut down economies. The other, in October 2008 after the collapse of Lehman Brothers, was an ordinary week. Without those three weeks, or with the middle week of each group, expiry weeks look a little better:

{% capture code_crash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=None)

historical = toolkit.get_historical_data(period="weekly")
weekly = historical["Return"].squeeze()
weekly.index = weekly.index.to_timestamp(how="end").normalize() - pd.Timedelta(days=2)  # each week labelled by its Friday
weekly = weekly.loc["1990-01-01":"2025-12-26"]
expiry = (weekly.index.day >= 15) & (weekly.index.day <= 21)

# the weeks of 21 September 2001, 10 October 2008 and 20 March 2020
crash = weekly.index.isin(pd.to_datetime(["2001-09-21", "2008-10-10", "2020-03-20"]))
result = pd.DataFrame({
    "Average, all weeks": [weekly[expiry].mean(), weekly[~expiry].mean()],
    "Average without three crash weeks": [weekly[expiry & ~crash].mean(), weekly[~expiry & ~crash].mean()],
    "Median week": [weekly[expiry].median(), weekly[~expiry].median()],
}, index=["Expiry week", "Other weeks"])

# small against large US stocks (Fama and French's SMB factor) in expiry weeks and other weeks
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-12-01", end_date="2025-12-31", rounding=None)
smb = toolkit.performance.get_factor_returns(["SMB"]).loc["1990-01-01":"2025-12-31"].squeeze()
smb.index = smb.index.to_timestamp()
smb = ((1 + smb).resample("W-FRI").prod() - 1).loc[:"2025-12-26"]
smb_expiry = (smb.index.day >= 15) & (smb.index.day <= 21)
print(smb[smb_expiry].mean(), smb[~smb_expiry].mean())
```
{% endcapture %}
{% include ft-chart.html id="oxw-crash" src="/assets/data/article-charts.json" label="S&P 500 average and median weekly return in expiry weeks and other weeks, with and without three crash weeks, 1990 to 2025" code=code_crash mcp="Using the weekly returns of the S&P 500 index ^GSPC from Yahoo Finance from 1990 to December 2025, what were the average and the median weekly return in the week of the third Friday of each month and in all other weeks, and what were the averages without the weeks ending 21 September 2001, 10 October 2008 and 20 March 2020?" %}

**Without the three crash weeks the S&P 500 gained 0.30% in the average expiry week against 0.18% in other weeks, still a gap that could simply be chance.**

So the crash weeks don't decide the verdict over 1990 to 2025, but they do decide how large the gap looks, and a different set of dates could tilt it either way. The median week, which no single crash can move, also favours expiry weeks, by 0.45% against 0.25%.

The second trap is the index itself. Stivers and Sun compared stocks with a lot of option trading with stocks with little, and an index of 500 companies blends both. Large stocks did a little better than small ones in expiry weeks from 1990 to 2025, as the study would expect, but by a margin that could be chance as well.

## A Rule Built on It Earned Less Than the Market

The simplest way to use the pattern is to own shares from the Friday before each expiry week to the expiry Friday, and to hold Treasury bills, short-term loans to the US government, the rest of the time. Over 1990 to 2025 that left the money in cash most of the time:

{% capture code_rule %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return, with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1990-01-01":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

# in the market from Monday to Friday of the week of the third Friday, in bills otherwise
friday = market.index + pd.to_timedelta((4 - market.index.dayofweek) % 7, unit="D")
on = np.asarray((friday.day >= 15) & (friday.day <= 21))
first_day = on & ~np.r_[False, on[:-1]]  # an assumed 0.1% per round trip, charged once per expiry week
strategies = pd.DataFrame({
    "Market": market,
    "Expiry weeks only": np.where(on, market, bills),
    "Expiry weeks after costs": np.where(first_day, market - 0.001, np.where(on, market, bills)),
    "Treasury bills": bills,
}, index=market.index)
per_year = (1 + strategies).prod() ** (1 / 36) - 1
growth = (1 + strategies).groupby(strategies.index.year).prod().cumprod()
```
{% endcapture %}
{% include ft-chart.html id="oxw-rule" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the US stock market all the time, in expiry weeks only with Treasury bills otherwise, before and after costs, and in Treasury bills, 1990 to 2025" code=code_rule mcp="Using Kenneth French's daily US market return and Treasury bill rate from 1990 to December 2025, what was the yearly return of holding the market only from Monday to Friday of the week of the third Friday of each month and Treasury bills on all other days, against holding the market all the time and holding bills?" %}

**Owning shares only in expiry weeks earned 4.8% a year, against 10.9% for holding the market and 2.7% for bills.**

The rule beat cash, because it was in shares for about a quarter of the trading days and shares rose over these years. After an assumed cost of 0.1% for each trade in and out, it earned 3.5% a year. And for each unit of risk it took, it earned about half as much as the market did, so the result doesn't rest only on time spent in cash. Most of the market's gains came in the other three quarters of the trading days, which the rule spent in bills.

## What This Means for Trade Timing

In the largest US stocks the options expiration week did clearly better than other weeks from 1983 to 2008. From 2009 the lead was gone, and over 1990 to 2025 as a whole the S&P 500's expiry weeks did about as well as other weeks. The same week was ordinary before listed options, and the other markets did no better in their expiry weeks after 2000. For a professional, the data from 2009 to 2025 gives no reason to time purchases or rebalancing around the expiry week, and a lead that lasted about 25 years and then went away is a good reason to distrust calendar patterns found in older data. What would change that reading is a lead in expiry weeks that returns for several years in a row, across the large stocks with the most option trading.

[^ss13]: [Chris Stivers and Licheng Sun, Returns and Option Activity over the Option-Expiration Week for S&P 100 Stocks, Journal of Banking & Finance, 2013](https://doi.org/10.1016/j.jbankfin.2013.07.030){:target="_blank"}
[^mp16]: [R. David McLean and Jeffrey Pontiff, Does Academic Research Destroy Stock Return Predictability?, Journal of Finance, 2016](https://doi.org/10.1111/jofi.12365){:target="_blank"}

### Data and method

**Source:** the weekly closing prices of the S&P 500 from January 1928 and the S&P 100 from August 1982, and the daily closing prices of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35 and Nikkei 225 from November 1999, all to December 2025, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1990 to December 2025.

**How the series is built:** the index returns are price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** a week runs from one Friday's close to the next, or to the Thursday when the Friday was a holiday. The expiry week is the week whose Friday is the third of the month (the second for the Nikkei 225); the week after is the week of the fourth Friday. The last week used ends on 26 December 2025. Until 1952 the New York Stock Exchange also traded on Saturdays, which count with the week they close. I compared expiry weeks with all other weeks with a t-value that allows for different variances, and the change after 2008 with a regression with robust standard errors, and call a result too large to be chance from a t-value of 2; the t-values are in the charts' notes. For the other indices I left out the days on which Yahoo Finance repeats the last price because the market was closed. The trading rule's cost of 0.1% per round trip is assumed, not measured.

**Limits:** the split at the end of 2008 is the end of the sample of the study's 2010 version, not a date picked from this data, but the change is less clear with a split in 2010 or 2013. An index blends stocks with heavy and light option trading, so it is a weaker test than the study's comparison of single stocks. Index returns are before costs and taxes, and an index can't be bought at its exact closing level.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Xiaoyan Ni, Neil Pearson and Allen Poteshman, [Stock Price Clustering on Option Expiration Dates](https://doi.org/10.1016/j.jfineco.2004.08.005){:target="_blank"} (Journal of Financial Economics, 2005), on how hedging pulls share prices towards strike prices on expiry days. Benjamin Golez and Jens Jackwerth, [Pinning in the S&P 500 Futures](https://doi.org/10.1016/j.jfineco.2012.06.010){:target="_blank"} (Journal of Financial Economics, 2012), on how S&P 500 futures were pulled towards or pushed away from strike prices around expiry.

{% include ft-charts-script.html %}
