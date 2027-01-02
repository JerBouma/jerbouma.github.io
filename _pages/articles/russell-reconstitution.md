---
title: "Russell Reconstitution: The Index Pays on the Day After"
seo_title: "The Russell Reconstitution Effect Tested on 31 Years of Data"
date: 2038-12-07 15:00:00 +0100
last_modified_at: 2038-12-07
permalink: /articles/russell-reconstitution
excerpt: "On the first trading day after its yearly rebuild, the Russell 2000 fell behind the S&P SmallCap 600 by about a quarter of a percentage point on average, in 26 of the 31 years from 1995 to 2025. The cost is small, but it comes back every June and sits inside the index."
description: "The Russell reconstitution effect tested from 1995 to 2025: the day after the yearly rebuild, the Russell 2000 lagged the S&P SmallCap 600 in 26 of 31 years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Once a year the funds that track the Russell indexes buy and sell hundreds of companies at the same closing price, on a day everyone knows in advance. I tested whether the index pays for being that predictable."
key_points:
  - "On the first trading day after its yearly rebuild, the Russell 2000 fell behind a comparable small-cap index in 26 of the 31 years from 1995 to 2025, by about a quarter of a percentage point on average."
  - "On the same day in other months the gap was at most half as large, which points to the rebuild as the cause."
  - "The cost is a few tenths of a point a year. The Russell 2000 fund earned less than its S&P counterpart over 25 years, but mostly because it holds different companies."
cover:
  image: /assets/images/articles/russell-reconstitution/cover.jpg
  alt: "A painting of a crowded New York street in the 1820s, full of carts, furniture and people carrying their belongings, with men lowering goods from the windows of red brick houses."
  credit: "Moving Day (in Little Old New York), unknown artist, about 1827, Metropolitan Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Moving_Day_(in_Little_Old_New_York)_MET_DP267686.jpg"
  position: "50% 60%"
  creator: "Unknown artist"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Friday 27 June 2025 more than $200 billion of US shares changed hands in the closing auctions of Nasdaq and the New York Stock Exchange.[^lseg] That was the day FTSE Russell rebuilt its US indexes, and the funds that follow them all traded at the same closing price.

Does the index pay for trading on a day the whole market knows in advance? It does, a little. I compared the Russell 2000 with the S&P SmallCap 600, an index of similar small companies that isn't rebuilt on that day. On the first trading day after the rebuild the Russell 2000 did worse in 26 of the 31 years from 1995 to 2025, by about a quarter of a percentage point on average. That is small next to a year's return, but it comes back every June and it sits inside the index, so even a fund that tracks the index perfectly carries it. I use the daily closes of both indices from 1995 to 2025 and of the two largest funds that track them from 2000.

## Everyone Knows When the Index Funds Trade

Once a year FTSE Russell ranks all US companies by market value and redraws its indexes: the largest 1,000 form the Russell 1000, the next 2,000 the Russell 2000. Companies that grew move up, companies that shrank move down, and new listings come in. The funds that track these indexes have to hold the new members from the moment they count, so they buy them at the close of reconstitution day, the last day with the old list.

In 1986 Andrei Shleifer showed that shares rose when they were added to the S&P 500, even though nothing about the company had changed.[^shleifer] Demand from index funds alone moved the price. Ananth Madhavan found the same around the Russell reconstitution in 2003, and put it down to temporary pressure from the index trade.[^madhavan] Antti Petajisto took the idea one step further in 2011. If the index buys its new members at a price that the trade itself pushed up, the index, and every fund that tracks it, pays for that when the price falls back. For the Russell 2000 he put this hidden cost at between about 0.4 and 0.8 percentage points a year.[^petajisto]

That gives a clear prediction: once the pressure lifts, the Russell 2000 should do worse than a comparable index in the days after the rebuild. The S&P SmallCap 600 is that comparison. It holds the same kind of companies, but a committee changes its members a few at a time through the year, so it has no big trading day of its own.

## The Russell 2000 Falls Behind the Day After

The two indices moved close together in the two weeks before reconstitution, and the gap opened on the first day with the new members:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^RUT", "^SP600"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-06-01", end_date="2025-12-31", benchmark_ticker=None)
closes = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
closes.index = closes.index.to_timestamp()
closes = closes.dropna()

def reconstitution_day(year, dates):
    """The last trading day with the old Russell members."""
    june_end = pd.Timestamp(f"{year}-06-30")
    if year <= 2003:  # the last trading day of June
        return dates[dates <= june_end][-1]
    fridays = pd.date_range(f"{year}-06-01", june_end, freq="W-FRI")
    return fridays[-1] if year <= 2006 else fridays[3]  # from 2007 the fourth Friday of June

paths = []
for year in range(1995, 2026):
    i = closes.index.get_loc(reconstitution_day(year, closes.index))
    window = closes.iloc[i - 10 : i + 11]
    start = window.iloc[10]
    paths.append((window["^RUT"] / start["^RUT"] - window["^SP600"] / start["^SP600"]).values)

average_path = pd.Series(np.mean(paths, axis=0), index=range(-10, 11))
```
{% endcapture %}
{% include ft-chart.html id="rcn-path" src="/assets/data/article-charts.json" label="Average gap in price return between the Russell 2000 and the S&P SmallCap 600 from ten trading days before to ten after the Russell reconstitution, 1995 to 2025" code=code_path mcp="What were the daily closes of ^RUT and ^SP600 from 13 June to 14 July 2025, and how far did the Russell 2000 move ahead of or behind the S&P SmallCap 600 on each trading day after 27 June 2025, the day of the Russell reconstitution?" %}

**On the first trading day after reconstitution, the Russell 2000 fell behind the S&P SmallCap 600 by about a quarter of a percentage point on average from 1995 to 2025.**

On an ordinary day the two indices end up almost level on average, so a quarter of a point stands out. The gap grew a little over the rest of the week and then part of it came back, which is what price pressure should leave behind: a drop once the trade is done and a partial recovery as the new members settle.

In any single year a quarter of a point is within the normal back and forth between two small-cap indices. What makes it a real effect is that it happened year after year.

## It Happened in Almost Every Year

The first day after reconstitution, year by year:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^RUT", "^SP600"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-06-01", end_date="2025-12-31", benchmark_ticker=None)
closes = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
closes.index = closes.index.to_timestamp()
closes = closes.dropna()

def reconstitution_day(year, dates):
    """The last trading day with the old Russell members."""
    june_end = pd.Timestamp(f"{year}-06-30")
    if year <= 2003:  # the last trading day of June
        return dates[dates <= june_end][-1]
    fridays = pd.date_range(f"{year}-06-01", june_end, freq="W-FRI")
    return fridays[-1] if year <= 2006 else fridays[3]  # from 2007 the fourth Friday of June

day_after = {}
for year in range(1995, 2026):
    i = closes.index.get_loc(reconstitution_day(year, closes.index))
    before, after = closes.iloc[i], closes.iloc[i + 1]
    day_after[year] = after["^RUT"] / before["^RUT"] - after["^SP600"] / before["^SP600"]

day_after = pd.Series(day_after)
```
{% endcapture %}
{% include ft-chart.html id="rcn-years" src="/assets/data/article-charts.json" label="Gap in price return between the Russell 2000 and the S&P SmallCap 600 on the first trading day after each Russell reconstitution, 1995 to 2025" code=code_years mcp="For each year from 2015 to 2025, what was the price return of ^RUT minus the price return of ^SP600 on the first trading day after the Russell reconstitution, the fourth Friday of June?" %}

**The Russell 2000 fell behind on the day after in 26 of the 31 years.**

The drop became a little smaller after 2007. That year Russell began to leave companies close to the border between its two indexes where they were, instead of moving them back and forth over small changes in size, so fewer companies switched each year.[^chang] Next to that, Madhavan's paper had made the trade widely known by then. The change between the two periods is small enough that it could simply be chance, and the drop itself did not go away.

## The Same Days in July Were Weak Too

If the drop comes from reconstitution, it shouldn't show up on the same day in months without one. So I took the fourth Friday of every other month and measured the same gap on the trading day after it, and most months came out close to level:

{% capture code_months %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^RUT", "^SP600"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-06-01", end_date="2025-12-31", benchmark_ticker=None)
closes = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
closes.index = closes.index.to_timestamp()
closes = closes.dropna()

def start_day(year, month, dates):
    """June: the Russell reconstitution day. Other months: the fourth Friday."""
    month_end = pd.Timestamp(f"{year}-{month:02d}-01") + pd.offsets.MonthEnd(0)
    fridays = pd.date_range(f"{year}-{month:02d}-01", month_end, freq="W-FRI")
    if month == 6 and year <= 2003:
        return dates[dates <= month_end][-1]
    if month == 6 and year <= 2006:
        return fridays[-1]
    return dates[dates <= fridays[3]][-1]

def gap(day, days_after):
    i = closes.index.get_loc(day)
    start, end = closes.iloc[i], closes.iloc[i + days_after]
    return end["^RUT"] / start["^RUT"] - end["^SP600"] / start["^SP600"]

rows = []
for year in range(1995, 2026):
    for month in range(1, 13):
        day = start_day(year, month, closes.index)
        if closes.index.get_loc(day) + 5 < len(closes):
            rows.append({"month": month, "day after": gap(day, 1), "week after": gap(day, 5)})

by_month = pd.DataFrame(rows).groupby("month").mean()
```
{% endcapture %}
{% include ft-chart.html id="rcn-months" src="/assets/data/article-charts.json" label="Average gap in price return between the Russell 2000 and the S&P SmallCap 600 on the day and in the week after the fourth Friday of each month, 1995 to 2025" code=code_months mcp="What was the price return of ^RUT minus the price return of ^SP600 on the trading day after the fourth Friday of every month of 2024 and 2025?" %}

**On the day after, the June lag was twice as large as in any other month.**

Two months were weak as well, at about half the June size. December has an easy explanation, because the S&P 600 changes some members then and many investors sell losing shares before the year ends. July I can't explain from this data: it may be a late part of the same unwinding, or something else that sets the two indices apart a month after the rebuild. Over the whole week July was almost as weak as June, so I read the day after as the cost of reconstitution and not the full week, which mixes in whatever happens in July.

## The Funds' Long Gap Is Mostly Something Else

Over the long run the Russell 2000 earned less than the S&P 600, so it is tempting to blame the yearly rebuild. The two largest funds that track them, with dividends reinvested, ended 25 years far apart:

{% capture code_funds %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IWM", "IJR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-05-26", end_date="2025-12-31", benchmark_ticker=None)
prices = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Adj Close"]
prices.index = prices.index.to_timestamp()
prices = prices.dropna()

value_of_100 = 100 * prices / prices.iloc[0]
month_end = value_of_100.groupby(value_of_100.index.to_period("M")).last()

years = (prices.index[-1] - prices.index[0]).days / 365.25
yearly_return = (prices.iloc[-1] / prices.iloc[0]) ** (1 / years) - 1
```
{% endcapture %}
{% include ft-chart.html id="rcn-funds" src="/assets/data/article-charts.json" label="Value of $100 invested in the iShares Russell 2000 fund and the iShares Core S&P Small-Cap fund with dividends reinvested, May 2000 to December 2025" code=code_funds mcp="What was the total return with dividends of IWM and IJR from 26 May 2000 to 31 December 2025, and the compound yearly return of each?" %}

**From 2000 to 2025 the Russell 2000 fund earned almost 1.4 points a year less than the S&P 600 fund.**

The days around reconstitution account for only a few tenths of a point of that each year. Most of the rest comes from holding different companies: the S&P 600 only takes in companies that have made a profit, while the Russell 2000 holds every company of the right size, including many young ones that lose money.

The part that does come from the rebuild reaches the people who hold the fund. Around reconstitution the Russell 2000 fund fell behind by about as much as its index did, because a fund that tracks an index buys at the same closing prices.

## What This Means for a Portfolio Manager

An index fund remains a cheap way to hold a whole market, and this test doesn't change that. It shows something narrower. An index that trades on a day everyone knows pays for it. The Russell 2000 gave up about a quarter of a point on the day after its rebuild in most years, a cost of a few tenths of a point a year, at the low end of what Petajisto estimated for the years before 2005.

No tracking report shows this cost, because the fund follows the index exactly and the index carries it. It belongs in the choice of a small-cap benchmark, next to the fee and the rules on which companies get in, and it is one reason why a fund that follows its index less strictly around the rebuild can end up slightly ahead of it. FTSE Russell announced in December 2025 that its US indexes would be rebuilt twice a year from December 2026.[^semi] Smaller trades each time should mean less pressure, but only the data after 2025 can say whether the yearly cost falls. The gap on the day after a rebuild is the number to watch.

[^lseg]: [FTSE Russell, Russell reconstitution June 2026: larger leaders, stronger small caps](https://www.lseg.com/en/insights/ftse-russell/russell-reconstitution-june-2026-larger-leaders-stronger-small-caps){:target="_blank"}
[^shleifer]: [Andrei Shleifer, Do Demand Curves for Stocks Slope Down?, Journal of Finance (1986)](https://doi.org/10.1111/j.1540-6261.1986.tb04518.x){:target="_blank"}
[^madhavan]: [Ananth Madhavan, The Russell Reconstitution Effect, Financial Analysts Journal (2003)](https://doi.org/10.2469/faj.v59.n4.2545){:target="_blank"}
[^petajisto]: [Antti Petajisto, The index premium and its hidden cost for index funds, Journal of Empirical Finance (2011)](https://ideas.repec.org/a/eee/empfin/v18y2011i2p271-288.html){:target="_blank"}
[^chang]: [Yen-Cheng Chang, Harrison Hong and Inessa Liskovich, Regression Discontinuity and the Price Effects of Stock Market Indexing, NBER Working Paper 19290 (2013)](https://www.nber.org/papers/w19290){:target="_blank"}
[^semi]: [FTSE Russell, Russell US indexes move to semi-annual reconstitution (17 December 2025)](https://www.lseg.com/en/ftse-russell/research/russell-us-indexes-move-to-semi-annual-reconstitution){:target="_blank"}

### Data and method

**Source:** daily closes of the Russell 2000 (FTSE Russell) and the S&P SmallCap 600 (S&P Dow Jones Indices) from June 1994, and daily closes with dividends of the iShares Russell 2000 (IWM) and iShares Core S&P Small-Cap (IJR) funds from 26 May 2000, all via Yahoo Finance and to 31 December 2025.

**How the series is built:** both indices are price indices, without dividends, which makes almost no difference over a day or a week. The S&P SmallCap 600 was launched in 1994, so the test starts with the reconstitution of 1995. Reconstitution day is the last trading day with the old members: the last trading day of June to 2003, the last Friday of June from 2004 to 2006 and the fourth Friday of June from 2007, when FTSE Russell's rule moves a last Friday on the 29th or 30th to the week before. For the years before 2007 I checked these days against the trading volume of US shares, which peaks on them.

**What I did to it:** for each year the gap is the price return of the Russell 2000 minus that of the S&P SmallCap 600, from the close of reconstitution day to the close one and five trading days later. The check on other months uses the fourth Friday, or the trading day before it. The average gap on the day after had a t-value of -3.6 over the 31 years, and the difference between 1995 to 2006 and 2007 to 2025 a t-value of -1.1. For the funds I use the return with dividends from the first trading day of IWM and IJR.

**Limits:** the Finance Toolkit has no lists of Russell members, so the test looks at the index as a whole and can't show which companies were pushed up or down; Madhavan and Petajisto measured that with the member lists. The S&P SmallCap 600 also changes some members on the third Friday of June, which, if anything, makes the gap smaller. The weak week in July has no explanation in this data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index and fund prices ([toolkit docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns its data.

**Further reading:** the papers by Madhavan and by Petajisto, linked above; Honghui Chen, Gregory Noronha and Vijay Singal, [Index Changes and Losses to Index Fund Investors](https://rpc.cfainstitute.org/research/financial-analysts-journal/2006/index-changes-and-losses-to-index-fund-investors){:target="_blank"} (Financial Analysts Journal, 2006), on what the S&P 500 and Russell 2000 funds lost to index changes; and, on this site, [the size effect](/articles/small-cap-effect), on whether small companies earned more after the effect was found in 1981.

{% include ft-charts-script.html %}
