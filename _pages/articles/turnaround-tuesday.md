---
title: "Turnaround Tuesday"
seo_title: "Turnaround Tuesday Tested: S&P 500, 1953 to 2025"
date: 2037-02-17 15:00:00 +0100
last_modified_at: 2037-02-17
permalink: /articles/turnaround-tuesday
excerpt: "From 1980 to 2025 the S&P 500 rose 0.20% on the average Tuesday after a falling Monday and fell 0.02% after a rising one. Before 1980 a falling Monday was followed by more falls, and no other weekday turned around the same way."
description: "Turnaround Tuesday tested on the S&P 500 from 1953 to 2025 and in twelve markets: a real bounce after falling Mondays since 1980, but trading it earned far less than holding."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Traders say that a stock market that falls on Monday tends to win some of it back on Tuesday. For the last four decades the data agrees, but only on Tuesdays, with much of it after large falls, and by too little to beat holding the market."
key_points:
  - "From 1980 to 2025 the S&P 500 rose 0.20% on the average Tuesday after a falling Monday and fell 0.02% after a rising one; before 1980 it was the other way round."
  - "The other weekdays showed no such bounce after a fall, and in twelve other stock markets from 2000 to 2025 the Tuesday after a falling Monday also did better than after a rising one."
  - "Being in the US market only on those Tuesdays, and in Treasury bills otherwise, earned 7.4% a year from 1980 to 2025 before costs, against 12.2% for holding the market all the time."
cover:
  image: /assets/images/articles/turnaround-tuesday/cover.jpg
  alt: "Painting of a boxing match under bright lights: one boxer in purple shorts stands at the ropes while the other falls backwards through them onto the spectators at ringside, with the referee leaning on the ropes on the right."
  credit: "Dempsey and Firpo, George Bellows, 1924, public domain (Whitney Museum of American Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bellows_George_Dempsey_and_Firpo_1924.jpg"
  position: "50% 22%"
  creator: "George Bellows"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Monday 19 October 1987 the S&P 500 fell 20.5%, its largest fall in a single day. On the Tuesday it rose 5.3%. That is the best-known case of what traders call Turnaround Tuesday: a market that sells off at the start of the week wins part of it back the next day.

Does the stock market turn around on Tuesdays? From 1980 to 2025 it did, on average. The S&P 500 rose 0.20% on the average Tuesday after a falling Monday and fell 0.02% after a rising one, a difference too large to be chance. Before 1980 it was the other way round, and on the other weekdays a fall was never followed by the same bounce. Much of it came after large falls, and someone who was in the market only on those Tuesdays earned far less than someone who stayed in all the time.

The textbook says that prices should follow something close to a random walk, so a pattern this easy to see should be traded away, and that shares pay a reward for their risk over cash in the long run. This test is about one day of the week. It says nothing against holding shares: the market rose over these years with its bad Mondays included. I use the daily closing prices of the S&P 500 from 1953, Kenneth French's daily US market returns from 1927 and twelve other stock indices from 2000, all to December 2025.

## A Falling Monday Came Before a Rise From 1980

The name comes from traders. Bloomberg describes it as the days "when markets rebound from a selloff at the start of the week".[^bloomberg] The research behind it is older. Hendrik Bessembinder and Michael Hertzel found in 1993 that the return on the second trading day after a weekend tends to move against the return on the first, in more than a century of US share prices.[^bh] In the S&P 500 the answer depends on the decades you look at:

{% capture code_split %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# Yahoo Finance has the index further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()

# each day's return next to the return of the trading day before it
returns = close.pct_change().dropna()
weekday = pd.Series(returns.index.dayofweek, index=returns.index)
days = pd.DataFrame({"Return": returns, "Before": returns.shift(1), "Weekday": weekday, "Weekday before": weekday.shift(1)}).loc["1953":"2025"]

# Tuesdays that follow a Monday session, split by the sign of Monday's change
tuesdays = days[(days["Weekday"] == 1) & (days["Weekday before"] == 0)]
for first, last in [("1953", "1979"), ("1980", "2025"), ("1993", "2025")]:
    x = tuesdays.loc[first:last]
    fell, rose = x[x["Before"] < 0]["Return"], x[x["Before"] > 0]["Return"]
    print(first, last, fell.mean(), rose.mean(), (fell > 0).mean(), (rose > 0).mean())
```
{% endcapture %}
{% include ft-chart.html id="ttu-split" src="/assets/data/article-charts.json" label="Average S&P 500 price change on Tuesdays after a falling and after a rising Monday, 1953 to 1979 and 1980 to 2025" code=code_split mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between 1953 and December 2025, what was the average price change on Tuesdays that followed a falling Monday and on Tuesdays that followed a rising Monday, for 1953 to 1979 and for 1980 to 2025?" %}

**From 1980 to 2025 the S&P 500 rose 0.20% on the average Tuesday after a falling Monday and fell 0.02% after a rising one.** It rose on 56% of those Tuesdays, against 48% after a rising Monday.

From 1953 to 1979 the Tuesday did the opposite. After a falling Monday it lost 0.07% on average and after a rising one it gained 0.11%, so a bad start to the week tended to get worse. The turnaround also held after Bessembinder and Hertzel published, which is the usual test for a pattern that people can trade on: from 1993 to 2025 the Tuesday after a falling Monday averaged 0.19%.

## Only Tuesday Turned Around

If Tuesday is special, the other days of the week should not show the same thing. A simple way to see that is the gap between the day after a fall and the day after a rise. Above zero, prices turned around, and below zero they kept going the same way. In the US market since 1927, Tuesday broke away from the other weekdays in the 1980s:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return, with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]

weekday = pd.Series(market.index.dayofweek, index=market.index)
days = pd.DataFrame({"Return": market, "Before": market.shift(1), "Weekday": weekday, "Weekday before": weekday.shift(1)}).iloc[1:]

def gap(x):
    return x[x["Before"] < 0]["Return"].mean() - x[x["Before"] > 0]["Return"].mean()

rows = {}
for decade in range(1920, 2030, 10):
    x = days[(days.index.year >= max(decade, 1927)) & (days.index.year < decade + 10)]
    tuesdays = x[(x["Weekday"] == 1) & (x["Weekday before"] == 0)]
    later = x[(x["Weekday"] >= 2) & (x["Weekday"] <= 4) & (x["Weekday before"] == x["Weekday"] - 1)]
    rows[f"{decade}s"] = {"Tuesday": gap(tuesdays), "Wednesday to Friday": gap(later)}
gaps = pd.DataFrame(rows).T
```
{% endcapture %}
{% include ft-chart.html id="ttu-decades" src="/assets/data/article-charts.json" label="US stock market return on the day after a fall minus after a rise, Tuesdays against Wednesdays to Fridays, per decade, 1927 to 2025" code=code_decades mcp="Using Kenneth French's daily US market return from 1927 to December 2025, per decade, what was the average return on Tuesdays after a falling Monday minus after a rising Monday, and the same for Wednesdays to Fridays after a falling day minus after a rising day?" %}

**From 1980 to 2025 the gap was about a quarter of a percentage point larger on Tuesday than on the other weekdays, too large to be chance; before 1980 Tuesday was no different from them.**

Up to the 1970s a fall was followed by a weaker day on every weekday, with the 1930s as the one exception for Tuesday. A common explanation is that many shares in the index did not trade every day, so a fall showed up in their prices a day late and the index seemed to keep moving. Andrew Lo and Craig MacKinlay found the same lean in weekly index returns up to the mid-1980s. From the 1980s Tuesday moved to the other side, while Wednesday to Friday stayed below it in every decade. Why it changed around 1980 the data doesn't say. It also means the bounce is not the [Monday effect](/articles/monday-effect) seen from the other side: the weak average Monday had largely gone by the 1990s, while the Tuesday after a falling Monday kept doing better.

## The Bounce Was Largest After Large Falls

A Monday that falls 0.1% and one that falls 5% are both "falling Mondays". The larger the Monday fall, the larger the Tuesday that followed:

{% capture code_size %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()

returns = close.pct_change().dropna()
weekday = pd.Series(returns.index.dayofweek, index=returns.index)
days = pd.DataFrame({"Return": returns, "Before": returns.shift(1), "Weekday": weekday, "Weekday before": weekday.shift(1)}).loc["1980":"2025"]

tuesdays = days[(days["Weekday"] == 1) & (days["Weekday before"] == 0)]
later = days[(days["Weekday"] >= 2) & (days["Weekday"] <= 4) & (days["Weekday before"] == days["Weekday"] - 1)]

# the size of the fall the day before: 2% or more, 1% to 2%, 0.5% to 1%, less than 0.5%, or a rise
bins = [-np.inf, -0.02, -0.01, -0.005, 0, np.inf]
labels = ["Fell 2% or more", "Fell 1% to 2%", "Fell 0.5% to 1%", "Fell less than 0.5%", "Rose"]
by_size = pd.DataFrame({
    "Tuesday": tuesdays.groupby(pd.cut(tuesdays["Before"], bins, labels=labels))["Return"].mean(),
    "Wednesday to Friday": later.groupby(pd.cut(later["Before"], bins, labels=labels))["Return"].mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="ttu-size" src="/assets/data/article-charts.json" label="Average S&P 500 price change on Tuesdays and on Wednesdays to Fridays by the size of the change the day before, 1980 to 2025 and 1953 to 1979" code=code_size mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between 1980 and December 2025, what was the average price change on Tuesdays after Monday falls of 2 percent or more, 1 to 2 percent, 0.5 to 1 percent and less than 0.5 percent, and after a rising Monday?" %}

**From 1980 to 2025 the S&P 500 rose 0.89% on the average Tuesday after a Monday fall of 2% or more, against about 0.16% on the other weekdays after a fall that large.**

There were only 89 such Mondays in 46 years, and their Tuesdays gave about two fifths of all the gains that followed a falling Monday. The smaller falls still mattered, though. After a Monday fall of less than 2% the Tuesday averaged 0.13%, which is small but still too large to be chance against the Tuesdays after a rising Monday. On Wednesday to Friday the bounce after a fall of the same size was much smaller.

## Twelve Other Markets Showed It Too

A pattern that only shows up in one index can be a fluke of that index. From Toronto to Sydney, the Tuesday after a falling Monday did better from 2000 to 2025:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN", "^AXJO"]
toolkit = Toolkit(indices, start_date="1999-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")

gaps = {}
for index in indices:
    close = historical["Close"][index].dropna()
    close.index = close.index.to_timestamp()
    # leave out local holidays, on which the last price is repeated
    close = close[close.diff() != 0]
    returns = close.pct_change().dropna()
    weekday = pd.Series(returns.index.dayofweek, index=returns.index)
    days = pd.DataFrame({"Return": returns, "Before": returns.shift(1), "Weekday": weekday, "Weekday before": weekday.shift(1)}).loc["2000":"2025"]
    tuesdays = days[(days["Weekday"] == 1) & (days["Weekday before"] == 0)]
    gaps[index] = tuesdays[tuesdays["Before"] < 0]["Return"].mean() - tuesdays[tuesdays["Before"] > 0]["Return"].mean()
gaps = pd.Series(gaps).sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="ttu-markets" src="/assets/data/article-charts.json" label="Tuesday price change after a falling Monday minus after a rising Monday in twelve stock indices, 2000 to 2025" code=code_markets mcp="Using the daily closing prices from Yahoo Finance of the FTSE 100 ^FTSE, the DAX ^GDAXI, the CAC 40 ^FCHI, the AEX ^AEX, the Nikkei 225 ^N225 and the S&P/ASX 200 ^AXJO from 2000 to December 2025, what was the average price change on Tuesdays after the index fell on Monday and after it rose on Monday?" %}

**In all twelve markets the Tuesday after a falling Monday did better than the Tuesday after a rising one, by about 0.12 percentage points on average.**

Twelve out of twelve sounds stronger than it is, because these markets share many of their bad days. On its own the gap was large enough to rule out chance in five of them, among them London, Amsterdam and Sydney. Taken together, with the shared days counted once, it was too large to be chance. The six European markets, which trade at the same hours, give the same answer when they are averaged into one market. On Wednesday to Friday the markets showed no such bounce. In Tokyo, Hong Kong or Seoul the Tuesday session closes before New York opens, so there it follows the US Monday as well as its own.

## Trading It Earned Less Than Staying Invested

The obvious way to use the pattern is to buy at the close of a falling Monday and sell at Tuesday's close, and to hold Treasury bills, short-term loans to the US government, the rest of the time. That rule beat cash and fell far behind the market:

{% capture code_trade %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the signal: Tuesdays after the S&P 500 fell on Monday
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
returns = close.pct_change().dropna()
weekday = pd.Series(returns.index.dayofweek, index=returns.index)
signal = returns.index[(weekday == 1) & (weekday.shift(1) == 0) & (returns.shift(1) < 0)]

# Kenneth French's daily US market return, with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1980":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

# in the market on those Tuesdays and in bills otherwise, before and after an assumed 0.1% per round trip
on = market.index.isin(signal)
strategies = pd.DataFrame({
    "Market all the time": market,
    "Tuesdays after a falling Monday": np.where(on, market, bills),
    "The same after costs": np.where(on, market - 0.001, bills),
    "Treasury bills": bills,
}, index=market.index)
per_year = (1 + strategies).prod() ** (1 / 46) - 1
growth = (1 + strategies).groupby(strategies.index.year).prod().cumprod()
```
{% endcapture %}
{% include ft-chart.html id="ttu-trade" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the US stock market, in the market only on Tuesdays after a falling Monday, and in Treasury bills, 1980 to 2025" code=code_trade mcp="Using Kenneth French's daily US market return and Treasury bill rate and the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the yearly return from 1980 to December 2025 of holding the market only on Tuesdays after the S&P 500 fell on Monday and bills on all other days, against holding the market all the time?" %}

**From 1980 to 2025 being in the market only on Tuesdays after a falling Monday earned 7.4% a year, against 4.0% for bills and 12.2% for holding the market all the time.**

The rule beat bills because it was in shares on 22 days a year that did well. But on those days it earned about 0.15 percentage points above bills per trade, which is small enough for trading costs to take a large part of it. With an assumed cost of 0.1% per trade the rule earned 5.1% a year, and before 1980 it fell behind bills even before costs. The swings on those Tuesdays were only a little larger than on an ordinary day, so extra risk explains little of the extra return. That is my reading. The data shows the return, not what investors were paid for.

For a long-term investor the comparison that counts is the last one. Holding the market all the time earned almost five percentage points a year more than the rule, because it also collected the return of all the other days.

## A Few Crash Weeks Carry Much of It

The largest bounces came in the worst weeks the market had, which makes the average look more reliable than it is. Most of the largest Monday falls were followed by a strong Tuesday:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()

returns = close.pct_change().dropna()
weekday = pd.Series(returns.index.dayofweek, index=returns.index)
days = pd.DataFrame({"Tuesday": returns, "Monday": returns.shift(1), "Weekday": weekday, "Weekday before": weekday.shift(1)}).loc["1980":"2025"]
tuesdays = days[(days["Weekday"] == 1) & (days["Weekday before"] == 0)]

# the twelve largest Monday falls and the Tuesday after each
worst = tuesdays.nsmallest(12, "Monday")[["Monday", "Tuesday"]].sort_index()

# the gap without the years 2008 and 2020
for x in [tuesdays, tuesdays[~tuesdays.index.year.isin([2008, 2020])]]:
    print(x[x["Monday"] < 0]["Tuesday"].mean(), x[x["Monday"] > 0]["Tuesday"].mean())

# the gap per decade
for first, last in [("1980", "1989"), ("1990", "1999"), ("2000", "2009"), ("2010", "2019"), ("2020", "2025")]:
    x = tuesdays.loc[first:last]
    print(first, last, x[x["Monday"] < 0]["Tuesday"].mean() - x[x["Monday"] > 0]["Tuesday"].mean())
```
{% endcapture %}
{% include ft-chart.html id="ttu-falls" src="/assets/data/article-charts.json" label="S&P 500 price change on the twelve Mondays with the largest falls from 1980 to 2025 and on the Tuesday after each" code=code_falls mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between 1980 and December 2025, which twelve Mondays had the largest falls, and what was the price change on the Tuesday after each?" %}

**After ten of the twelve largest Monday falls the S&P 500 rose on Tuesday, but without the years 2008 and 2020 the bounce was smaller, 0.15% against 0.20%.**

Those twelve include Black Monday in 1987, the crisis weeks of the autumn of 2008, when Lehman Brothers had failed, and two Mondays in March 2020, while the pandemic spread. Without 2008 and 2020 the gap is still too large to be chance, so it does not rest on two years alone. A Tuesday bounce was also no sign that the fall was over. A week after Black Monday the index lost another 8.3% on a Monday, and in 2008 and 2020 the bounces came in the middle of a much larger fall.

The second trap is time. Decade by decade the gap was large in the 1980s, the 2000s and from 2020, but in the 2010s, a calm decade for shares, it was close to zero. A pattern that depends on how many bad Mondays a decade brings can disappear for ten years.

## What This Means for Trade Timing

Turnaround Tuesday passed the test. From 1980 to 2025 the S&P 500 did better on the Tuesday after a falling Monday than after a rising one, the other weekdays did not show it, twelve other markets did, and it lasted after Bessembinder and Hertzel published it in 1993. But it was the other way round before 1980, much of it came after large falls in crisis weeks, and the gain per trade was small enough for trading costs to take a large part of it. For a professional it is no reason to change an allocation: holding the market all the time earned far more than holding it only on those Tuesdays. At most it is a fact to know when a planned trade falls in a week that started badly, together with the fact that the days after a large fall swing hard both ways. The figure to watch is the gap per decade, and whether it stays above zero in calm decades as well as in the ones with crashes.

[^bloomberg]: [Richard Henderson, 'Turnaround Tuesday' rebound in stocks doesn't mean market meltdown is over, Bloomberg via Fortune, 6 August 2024](https://fortune.com/2024/08/06/textbook-turnaround-tuesday-rebound-stock-prices-market-meltdown-over/){:target="_blank"}
[^bh]: [Hendrik Bessembinder and Michael Hertzel, Return Autocorrelations around Nontrading Days, Review of Financial Studies, 1993](https://doi.org/10.1093/rfs/6.1.155){:target="_blank"}

### Data and method

**Source:** the daily closing prices of the S&P 500 from January 1950 to December 2025 and those of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35, Nikkei 225, Hang Seng, KOSPI, Sensex and S&P/ASX 200 from December 1999 to December 2025, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** a Tuesday counts when it follows a Monday session, so Tuesdays after a Monday holiday and Mondays that closed unchanged are left out. The S&P 500 starts in 1953, the first full year after the New York Stock Exchange stopped trading on Saturdays; French's data starts in 1927. I compared the Tuesday's return after a falling and a rising Monday with a t-value that allows for different variances, and the gap on Tuesday against the gap on Wednesday to Friday with a regression with robust standard errors; I call a result too large to be chance from a t-value of 2. The t-values are in the charts' notes. For the other indices I left out the days on which Yahoo Finance repeats the last price because the market was closed, and the result for all twelve together uses standard errors clustered by date. The trading rule buys at the Monday close that gives the signal and sells at Tuesday's close, with French's returns; the cost of 0.1% per round trip is assumed, not measured.

**Limits:** the split at 1980 comes from looking at the data, so the change of sign is clearer in hindsight than it would have been at the time. The bounce rests heavily on a few crisis weeks, and the 2010s show almost nothing. Index returns are before costs and taxes, and an index can't be bought at its exact closing level. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Hendrik Bessembinder and Michael Hertzel, [Return Autocorrelations around Nontrading Days](https://doi.org/10.1093/rfs/6.1.155){:target="_blank"} (Review of Financial Studies, 1993). Jeffrey Jaffe, Randolph Westerfield and Christopher Ma, [A Twist on the Monday Effect in Stock Prices: Evidence from the U.S. and Foreign Stock Markets](https://doi.org/10.1016/0378-4266(89)90035-6){:target="_blank"} (Journal of Banking and Finance, 1989), on weak Mondays after a falling week. Andrew Lo and Craig MacKinlay, [Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test](https://doi.org/10.1093/rfs/1.1.41){:target="_blank"} (Review of Financial Studies, 1988). For the reversal of a whole month's winners and losers, [the short-term reversal](/articles/short-term-reversal).

{% include ft-charts-script.html %}
