---
title: "Daylight Saving Time and Stocks: Two Crashes Made the Gap"
seo_title: "Daylight Saving Time and the Stock Market Tested, 1967 to 2025"
date: 2037-05-12 15:00:00 +0200
last_modified_at: 2037-05-12
permalink: /articles/daylight-saving-time-stocks
excerpt: "From 1967 to 1997 the S&P 500 fell 0.36% on the average weekend the clocks changed, against 0.04% on other weekends. Two crash Mondays made most of that gap, and after 1997 it was gone."
description: "The daylight saving time effect tested on the S&P 500 from 1967 to 2025 and thirteen other markets: a gap that rests on two crashes, and none after 1997."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A well-known study from 2000 found that shares fell on the weekends the clocks changed, and blamed the lost sleep. I tested it on almost sixty years of S&P 500 prices and on thirteen other markets."
key_points:
  - "From 1967 to 1997 the S&P 500 fell 0.36% on the average weekend the clocks changed, against 0.04% on other weekends."
  - "Two Mondays made most of that gap: the second fall after the crash of October 1987 and the Asian crisis sell-off of October 1997. Without them the gap was less than a tenth of a percentage point."
  - "From 1998 to 2025 none of fourteen stock markets showed a gap too large to be chance, so the pattern did not last."
cover:
  image: /assets/images/articles/daylight-saving-time-stocks/cover.jpg
  alt: "Black and white photo in the US Capitol: a man on a step turns the hands of a large wall clock with an eagle on top, while three senators in dark suits stand in front of it."
  credit: "Senate Sergeant at Arms Charles Higgins turns forward the Ohio Clock for the first Daylight Saving Time, 1918, Harris & Ewing, Library of Congress, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Senate_Sergeant_at_Arms_Charles_Higgins_turns_forward_the_Ohio_Clock_for_the_first_Daylight_Saving_Time,_while_Senators_William_Calder_(NY),_William_Saulsbury,_Jr._(DE),_and_Joseph_T._LOC_hec.13949.jpg"
  position: "50% 40%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2000 three Canadian economists, Mark Kamstra, Lisa Kramer and Maurice Levi, reported in the American Economic Review that US shares did badly on the two weekends a year the clocks change. On those weekends the market fell two to five times as much as on an ordinary weekend, which they put at a loss of $31 billion in a single day on the New York, American and NASDAQ exchanges.

Do stocks really fall when the clocks change? In the years they studied, the S&P 500 did: from 1967 to 1997 it fell 0.36% on the average clock-change weekend, against 0.04% on other weekends. Two crash Mondays made most of that gap, though, one in the weeks after the crash of October 1987 and one in the Asian financial crisis of 1997, and from 1998 to 2025 there was no gap worth the name in the S&P 500 or in thirteen other markets.

The textbook expects that outcome. Share prices should move close to a random walk, so a date anyone can look up in a calendar should not move them in a predictable way. This test looks only at index prices over a weekend. Whether a lost hour of sleep makes people decide worse is a question for sleep research, and nothing here says it doesn't. I use the daily closing prices of the S&P 500 from 1967 and those of thirteen other stock indices from 1998, all to December 2025.

## The Clock-Change Weekends Were Weaker in the Years They Studied

The idea comes from sleep research. A change of the clocks upsets people's sleep for a few days, and studies found more traffic accidents on the days after it. Kamstra, Kramer and Levi argued that the same disruption could make investors more anxious, so that "they may prefer safer investments and shun risk in trades during the trading day following a disturbance in their sleep patterns".[^kkl] They compared the weekends the clocks changed with all other weekends, from Friday's close to Monday's close.

I do the same with the S&P 500. The weekends the clocks changed were clearly weaker in the years of their study, and far less so after them:

{% capture code_periods %}
```python
# pip install financetoolkit
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd
from financetoolkit import Toolkit

# Yahoo Finance has the index further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1966-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()

# the dates the clocks changed in New York, from the time zone database
zone, changes = ZoneInfo("America/New_York"), []
day = datetime(1966, 1, 1, 12)
while day.year <= 2025:
    if (day + timedelta(days=1)).replace(tzinfo=zone).utcoffset() != day.replace(tzinfo=zone).utcoffset():
        changes.append(pd.Timestamp((day + timedelta(days=1)).date()))
    day += timedelta(days=1)

# every weekend: from the last close before the Sunday to the first close after it
rows = []
for sunday in pd.date_range("1967-01-01", "2025-12-31", freq="W-SUN"):
    after = close.index.searchsorted(sunday)
    first, last = close.index[after - 1], close.index[after]
    if (last - first).days <= 5:
        clocks = any(first < change <= last for change in changes)
        rows.append((sunday, close.iloc[after] / close.iloc[after - 1] - 1, clocks))
weekends = pd.DataFrame(rows, columns=["sunday", "change", "clocks"]).set_index("sunday")

average = pd.DataFrame({
    period: weekends.loc[first:last].groupby("clocks")["change"].mean()
    for period, (first, last) in {"1967 to 1997": ("1967", "1997"), "1998 to 2025": ("1998", "2025")}.items()
}).T.rename(columns={True: "Weekends the clocks changed", False: "All other weekends"})
```
{% endcapture %}
{% include ft-chart.html id="dst-periods" src="/assets/data/article-charts.json" label="Average S&P 500 price change over the weekends the clocks changed and over all other weekends, 1967 to 1997 and 1998 to 2025" code=code_periods mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1967 to December 2025, what was the average price change from Friday's close to Monday's close on the weekends the clocks changed for daylight saving time in New York, and on all other weekends, from 1967 to 1997 and from 1998 to 2025?" %}

**From 1967 to 1997 the S&P 500 fell 0.36% on the average weekend the clocks changed, against 0.04% on other weekends.**

That is about what Kamstra, Kramer and Levi found for the same index and the same years. From 1998 to 2025 the clock-change weekends fell 0.04% on average and the other weekends rose 0.02%, a gap far too small to tell apart from chance. With only two clock changes a year, though, even 28 years can't rule out a small effect. The data after 1997 shows no effect, but it can't prove that there is none.

## Two Crash Mondays Made Most of the Gap

Two years after the study, Michael Pinegar of Brigham Young University pointed out that two weekends carried its result.[^pin] Taken one by one, almost every clock-change weekend was ordinary, with three falls that stand far apart from the rest:

{% capture code_mondays %}
```python
# pip install financetoolkit
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()

# the dates the clocks went forward (spring) or back (autumn) in New York
zone, changes = ZoneInfo("America/New_York"), {}
day = datetime(1966, 1, 1, 12)
while day.year <= 2025:
    before, after = day.replace(tzinfo=zone).utcoffset(), (day + timedelta(days=1)).replace(tzinfo=zone).utcoffset()
    if after != before:
        changes[pd.Timestamp((day + timedelta(days=1)).date())] = "spring" if after > before else "autumn"
    day += timedelta(days=1)

# the price change over each clock-change weekend
rows = []
for change, season in changes.items():
    after = close.index.searchsorted(change)
    if 0 < after < len(close) and change.year >= 1967:
        rows.append((close.index[after], season, close.iloc[after] / close.iloc[after - 1] - 1))
clock_weekends = pd.DataFrame(rows, columns=["monday", "season", "change"]).set_index("monday")
```
{% endcapture %}
{% include ft-chart.html id="dst-mondays" src="/assets/data/article-charts.json" label="S&P 500 price change over every weekend the clocks changed, 1967 to 2025" code=code_mondays mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the price change from the close before to the close after each weekend the clocks changed for daylight saving time in New York, from 1967 to December 2025, and which were the three largest falls?" %}

**Without the Mondays of October 1987 and October 1997, the gap from 1967 to 1997 shrinks from 0.32 to less than 0.08 percentage points.**

Neither fall had much to do with the clocks. On 26 October 1987 markets around the world dropped again a week after [Black Monday](/articles/black-monday-1987), and the S&P 500 lost 8.3%. On 27 October 1997 the [Asian financial crisis](/articles/asian-financial-crisis-1997) reached Wall Street, and the New York Stock Exchange halted trading twice. The third large fall, in March 2020, came as the pandemic spread and an oil price war broke out. The typical clock-change weekend looked like any other: the index fell on 46% of them, against 49% of other weekends.

## The Hour of Sleep Lost in Spring Did Not Stand Out

Only the spring change costs an hour of sleep. In the autumn the clocks go back and people gain an hour. Kamstra, Kramer and Levi expected both to matter, because sleep researchers find that a change in either direction upsets the body clock, as jet lag does when you fly east or west. Still, if sleep drives the effect, the spring weekends are where it should be easiest to see:

{% capture code_season %}
```python
# pip install financetoolkit
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()

# the dates the clocks went forward (spring) or back (autumn) in New York
zone, changes = ZoneInfo("America/New_York"), {}
day = datetime(1966, 1, 1, 12)
while day.year <= 2025:
    before, after = day.replace(tzinfo=zone).utcoffset(), (day + timedelta(days=1)).replace(tzinfo=zone).utcoffset()
    if after != before:
        changes[pd.Timestamp((day + timedelta(days=1)).date())] = "Clocks forward (spring)" if after > before else "Clocks back (autumn)"
    day += timedelta(days=1)

# every weekend, labelled by the clock change in it
rows = []
for sunday in pd.date_range("1967-01-01", "2025-12-31", freq="W-SUN"):
    after = close.index.searchsorted(sunday)
    first, last = close.index[after - 1], close.index[after]
    if (last - first).days <= 5:
        season = next((s for change, s in changes.items() if first < change <= last), "All other weekends")
        rows.append((sunday, close.iloc[after] / close.iloc[after - 1] - 1, season))
weekends = pd.DataFrame(rows, columns=["sunday", "change", "season"]).set_index("sunday")

by_season = pd.DataFrame({
    "1967 to 1997": weekends.loc["1967":"1997"].groupby("season")["change"].mean(),
    "1998 to 2025": weekends.loc["1998":"2025"].groupby("season")["change"].mean(),
}).T
```
{% endcapture %}
{% include ft-chart.html id="dst-season" src="/assets/data/article-charts.json" label="Average S&P 500 price change over the weekends the clocks went forward, went back, and all other weekends, 1967 to 1997 and 1998 to 2025" code=code_season mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the average price change over the weekends the clocks went forward in spring, the weekends they went back in autumn and all other weekends in New York, from 1967 to 1997 and from 1998 to 2025?" %}

**From 1967 to 1997 the autumn weekends fell 0.53% on average and the spring weekends 0.18%, so the weekend that costs sleep was the milder one.**

After 1997 the order turned around. The spring weekends fell 0.31% on average and the autumn weekends rose, but the spring figure rests on March 2020 again: without that one weekend it is a fall of 0.04%, the same as a normal weekend. A real sleep effect would show up in the spring weekends of both periods, which it did not.

## Other Markets Showed No Gap After 1997

The study's own check was to look abroad, where the clocks change on other dates. Its data ended in the late 1990s, so the years after it are a fresh test. From 1998 to 2025 the gap was small in all fourteen markets I looked at:

{% capture code_markets %}
```python
# pip install financetoolkit
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd
from financetoolkit import Toolkit

# each index with the time zone of its exchange
markets = {"^GSPC": "America/New_York", "^GSPTSE": "America/Toronto", "^FTSE": "Europe/London", "^GDAXI": "Europe/Berlin",
           "^FCHI": "Europe/Paris", "^AEX": "Europe/Amsterdam", "^SSMI": "Europe/Zurich", "^IBEX": "Europe/Madrid",
           "^ATX": "Europe/Vienna", "FTSEMIB.MI": "Europe/Rome", "^BFX": "Europe/Brussels", "^AXJO": "Australia/Sydney",
           "^MXX": "America/Mexico_City", "^BVSP": "America/Sao_Paulo"}

gaps = {}
for index, time_zone in markets.items():
    # one index at a time, so no market's holidays are filled with another's trading days
    index_toolkit = Toolkit([index], start_date="1966-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    prices = index_toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    prices.index = prices.index.to_timestamp()

    # the dates the clocks changed in that market
    zone, changes = ZoneInfo(time_zone), []
    day = datetime(1997, 1, 1, 12)
    while day.year <= 2025:
        if (day + timedelta(days=1)).replace(tzinfo=zone).utcoffset() != day.replace(tzinfo=zone).utcoffset():
            changes.append(pd.Timestamp((day + timedelta(days=1)).date()))
        day += timedelta(days=1)

    rows = []
    for sunday in pd.date_range("1998-01-01", "2025-12-31", freq="W-SUN"):
        after = prices.index.searchsorted(sunday)
        first, last = prices.index[after - 1], prices.index[after]
        if (last - first).days <= 5:
            rows.append((prices.iloc[after] / prices.iloc[after - 1] - 1, any(first < change <= last for change in changes)))
    weekends = pd.DataFrame(rows, columns=["change", "clocks"])
    average = weekends.groupby("clocks")["change"].mean()
    gaps[index] = average[True] - average[False]
gaps = pd.Series(gaps).sort_values()
```
{% endcapture %}
{% include ft-chart.html id="dst-markets" src="/assets/data/article-charts.json" label="Average price change over clock-change weekends minus other weekends, fourteen stock indices, 1998 to 2025" code=code_markets mcp="Using the daily closing prices from Yahoo Finance of the S&P 500 ^GSPC, the S&P/TSX ^GSPTSE, the FTSE 100 ^FTSE, the DAX ^GDAXI, the CAC 40 ^FCHI and the S&P/ASX 200 ^AXJO from 1998 to December 2025, what was the average price change over the weekends the clocks changed for daylight saving time in each market, against all other weekends?" %}

**None of the fourteen markets showed a gap from 1998 to 2025 that was too large to be chance.**

The clock-change weekends were a little weaker in ten of them, but that is less than it seems. Most European countries change their clocks on the same two weekends, so a bad Monday in Europe counts nine times. Taken as one average per weekend across the markets whose clocks changed, the clock-change weekends did slightly better than the others. The two markets that broke the pattern the most, Mexico and Brazil, did so in the other direction.

## A Week Earlier, Black Monday Weighed More

How rare was a gap of 0.36% in the years of the study? To check, I swapped each clock-change weekend for a random weekend from the four weeks around it, and repeated that 10,000 times. Weekends from the same time of year sometimes did just as badly:

{% capture code_random %}
```python
# pip install financetoolkit
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()

# the dates the clocks changed in New York
zone, changes = ZoneInfo("America/New_York"), []
day = datetime(1966, 1, 1, 12)
while day.year <= 2025:
    if (day + timedelta(days=1)).replace(tzinfo=zone).utcoffset() != day.replace(tzinfo=zone).utcoffset():
        changes.append(pd.Timestamp((day + timedelta(days=1)).date()))
    day += timedelta(days=1)

rows = []
for sunday in pd.date_range("1967-01-01", "1997-12-31", freq="W-SUN"):
    after = close.index.searchsorted(sunday)
    first, last = close.index[after - 1], close.index[after]
    if (last - first).days <= 5:
        rows.append((sunday, close.iloc[after] / close.iloc[after - 1] - 1, any(first < change <= last for change in changes)))
weekends = pd.DataFrame(rows, columns=["sunday", "change", "clocks"]).set_index("sunday")

# swap each clock-change weekend for a random other weekend within four weeks of it, 10,000 times
rng = np.random.default_rng(1967)
other = weekends[~weekends["clocks"]]
draws = np.vstack([
    rng.choice(other["change"].values[np.abs((other.index - sunday).days) <= 28], 10000)
    for sunday in weekends.index[weekends["clocks"]]
]).mean(axis=0)
actual = weekends[weekends["clocks"]]["change"].mean()
share_as_low = (draws <= actual).mean()
```
{% endcapture %}
{% include ft-chart.html id="dst-random" src="/assets/data/article-charts.json" label="Average S&P 500 price change over random weekends near each clock change, 10,000 draws, 1967 to 1997 and 1998 to 2025" code=code_random mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1967 to 1997, what was the average price change over the weekends one week before and one week after each daylight saving time clock change in New York, against the clock-change weekends themselves?" %}

**In the years of the study, about one draw in sixteen did as badly as the clock-change weekends.**

That makes the gap of those years unusual, but it is the same two crashes again. The weekends one week before the clock changes did even worse, a fall of 0.46% on average from 1967 to 1997, because 19 October 1987 was one of them. After 1997 about a third of the draws were as low as the clock-change weekends, which is what you expect when there is no effect at all.

## What This Means for Reading an Event Study

The daylight saving effect did not pass the test. The gap was there in the years it was found, at about the size the study reported, but two crash Mondays made most of it, the spring weekends that cost sleep were not the weak ones, and after 1997 no market showed it. That is no reason to change an allocation or the timing of a trade.

The wider lesson is about events that come only a few times a year. With sixty weekends, one crash decides the average, and which weekend a crash lands on is luck. Before trusting such a result I would look at the median as well as the average, drop the largest move or two, try nearby dates as a placebo and check the years after the study. The [Monday effect](/articles/monday-effect), the [full moon effect](/articles/full-moon-effect) and [Turnaround Tuesday](/articles/turnaround-tuesday) are three more calendar patterns tested that way.

[^kkl]: [Mark J. Kamstra, Lisa A. Kramer and Maurice D. Levi, Losing Sleep at the Market: The Daylight Saving Anomaly, American Economic Review, 2000 (author's copy)](https://www.lisakramer.com/aer-daylightsaving.pdf){:target="_blank"}
[^pin]: [J. Michael Pinegar, Losing Sleep at the Market: Comment, American Economic Review, 2002 (copy on Lisa Kramer's site)](https://www.lisakramer.com/aer-daylightsaving-comment.pdf){:target="_blank"}

### Data and method

**Source:** the daily closing prices of the S&P 500 from December 1966 to December 2025 and those of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35, ATX, FTSE MIB, BEL 20, S&P/ASX 200, IPC Mexico and Bovespa from December 1997 to December 2025, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. The dates of the clock changes come from the IANA time zone database, read with Python's zoneinfo, for the time zone of each exchange.

**How the series is built:** the index returns are price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. Each index is read on its own, so its holidays stay holidays.

**What I did to it:** following Kamstra, Kramer and Levi, a weekend runs from the last close before a Sunday to the first close after it, normally Friday to Monday and Friday to Tuesday when Monday was a holiday; weekends with a longer break are left out. A weekend counts as a clock-change weekend when the clocks changed between those two closes. The US sample starts in 1967, the year the Uniform Time Act of 1966 took effect and set common dates for the clock changes, and includes the early spring changes of January 1974 and February 1975, made during the oil crisis. The split at 1997 is the end of the study's US data. I compared the two kinds of weekend with a t-value that allows for different variances and call a result too large to be chance from a t-value of 2; the t-values are in the charts' notes. The random weekends are drawn with a fixed seed from the other weekends within 28 days of each clock change.

**Limits:** the study used CRSP indices of the NYSE, AMEX and NASDAQ, with dividends, and found the effect strongest in small companies, which a large-company index like the S&P 500 does not test. Index returns are before costs and taxes. With two clock changes a year, the years after 1997 can't rule out a small effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices ([historical data docs](/projects/financetoolkit/docs/toolkit)), with Python's zoneinfo for the dates of the clock changes. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mark J. Kamstra, Lisa A. Kramer and Maurice D. Levi, [Losing Sleep at the Market: The Daylight Saving Anomaly](https://doi.org/10.1257/aer.90.4.1005){:target="_blank"} (American Economic Review, 2000), and their [reply to Pinegar](https://doi.org/10.1257/00028280260344795){:target="_blank"} (American Economic Review, 2002). Russell Gregory-Allen, Ben Jacobsen and Wessel Marquering, [The Daylight Saving Time Anomaly in Stock Returns: Fact or Fiction?](https://doi.org/10.1111/j.1475-6803.2010.01274.x){:target="_blank"} (Journal of Financial Research, 2010).

{% include ft-charts-script.html %}
