---
title: "The Full Moon Effect"
seo_title: "The Full Moon Effect in Stocks Tested, 1928 to 2025"
date: 2037-04-28 15:00:00 +0200
last_modified_at: 2037-04-28
permalink: /articles/full-moon-effect
excerpt: "From 1973 to 2001 the S&P 500 rose about 6% a year on the days around the new moon and 3% around the full moon. After the papers on it came out, the gap was gone."
description: "The full moon effect tested on the S&P 500 from 1928 to 2025 and twelve other markets: a gap in the years it was found, none after, and no gain from trading it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Two studies from 2001 found that stocks earned less around the full moon than around the new moon. I tested it on almost a century of S&P 500 prices and on twelve other markets."
key_points:
  - "From 1973 to July 2001 the S&P 500 rose about 6% a year on the days around the new moon and 3% on the days around the full moon."
  - "From August 2001 to 2025 the full moon days did slightly better, in the S&P 500 and in nine of twelve other stock markets."
  - "Even in the years the gap was found, about three in ten made-up cycles of 20 to 40 days split the market's returns as unevenly as the moon did."
cover:
  image: /assets/images/articles/full-moon-effect/cover.jpg
  alt: "Painting of the Thames at night: a full moon behind thin clouds lights the river, with London Bridge across it, moored boats and masts on the left and the lit buildings of the City on the far bank."
  credit: "London Bridge, John Atkinson Grimshaw, 1883, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:John_atkinson_grimshaw_london_bridge_d6462312112406).jpg"
  position: "50% 30%"
  creator: "John Atkinson Grimshaw"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2001 two US professors, Ilia Dichev and Troy Janes, reported that US stock returns in the 15 days around a full moon were about half those in the 15 days around a new moon. A team at the University of Michigan, Kathy Yuan, Lu Zheng and Qiaoqiao Zhu, found the same in 48 countries and put the gap at 3% to 5% a year.

Do stocks earn less around the full moon? In the years those studies covered, the S&P 500 did: from 1973 to July 2001 its price rose about 6% a year on the days around the new moon and about 3% on the days around the full moon. Before 1973 the gap was close to zero, and after the studies it turned slightly the other way, in the S&P 500 and in most of twelve other stock markets. Trading on it would have earned less than simply holding shares.

The textbook expects this. Prices should follow something close to a random walk, so a pattern that anyone with a calendar can see should not last, and shares pay a reward for their risk over cash in the long run. This test is about the timing within a month. It says nothing against holding shares: the market rose over these years on full moon days too. I use the daily closing prices of the S&P 500 from 1928, Kenneth French's daily US market returns and twelve other stock indices from 2001, all to December 2025.

## The Gap Showed Up in the Years It Was Found

The idea comes from psychology. Some studies link the full moon to a darker mood, and Yuan, Zheng and Zhu wrote that "psychological studies associate full moon phases with depressed mood", so they expected stocks to be valued less around it.[^yzz] Dichev was careful about what it meant for investors: "I don't think you can make riches trading on this."[^cfo]

I follow the definition of Yuan, Zheng and Zhu. The full moon days are the trading days within a week of a full moon, and all the other days, which lie around the new moon, are the new moon days. Each half holds about 125 trading days a year. To compare them, I add up the price changes of each half over an average year. In the S&P 500 the outcome depends on the years you look at:

{% capture code_periods %}
```python
# pip install financetoolkit ephem
import ephem
import pandas as pd
from financetoolkit import Toolkit

# Yahoo Finance has the index further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
returns = close.pct_change().dropna().loc["1928":"2025"]

# the date of every full moon, in universal time
full_moons, d = [], ephem.Date("1927/12/01")
while d < ephem.Date("2026/01/31"):
    d = ephem.next_full_moon(d)
    full_moons.append(pd.Timestamp(d.datetime()).normalize())
    d = ephem.Date(d + 1)
full_moons = pd.Series(full_moons)

# full moon days: within 7 calendar days of a full moon; new moon days: all others
days_to_full = returns.index.to_series().apply(lambda day: (full_moons - day).abs().min().days)
around_full = days_to_full <= 7

periods = {"1928 to 1972": ("1928-01-01", "1972-12-31"), "1973 to July 2001": ("1973-01-01", "2001-07-31"),
           "August 2001 to 2025": ("2001-08-01", "2025-12-31"), "1928 to 2025": ("1928-01-01", "2025-12-31")}
per_year = {}
for name, (first, last) in periods.items():
    x, full = returns.loc[first:last], around_full.loc[first:last]
    years = (x.index[-1] - x.index[0]).days / 365.25
    per_year[name] = {"New moon days": x[~full].sum() / years, "Full moon days": x[full].sum() / years}
per_year = pd.DataFrame(per_year).T
```
{% endcapture %}
{% include ft-chart.html id="lnr-periods" src="/assets/data/article-charts.json" label="S&P 500 price changes on the days around the new moon and around the full moon, added up over an average year, 1928 to 2025" code=code_periods mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the average daily price change on the trading days within seven calendar days of a full moon and on all other days, from 1928 to 1972, from January 1973 to July 2001 and from August 2001 to December 2025?" %}

**From 1973 to July 2001, the years Yuan, Zheng and Zhu studied, the S&P 500 rose about 6% a year on the new moon days and 3% on the full moon days.**

That is the size of gap they found worldwide. In one index on its own, though, it could simply be chance: daily prices swing too much for 29 years to tell a gap of that size apart from luck. Before 1973 the two halves earned about the same. After the studies came out, the full moon days did slightly better. The narrower periods of the paper, the moon's date and three days on either side, tell the same story: a clear gap in the paper's years and almost none after.

## The Full Moon Itself Was an Ordinary Day

If the full moon dampens the mood, the weakest days should sit at the full moon, with returns rising toward the new moon and falling again. Day by day through the lunar month, the S&P 500 shows no such wave:

{% capture code_cycle %}
```python
# pip install financetoolkit ephem
import ephem
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
returns = close.pct_change().dropna().loc["1928":"2025"]

# the date of every new moon, in universal time
new_moons, d = [], ephem.Date("1927/11/01")
while d < ephem.Date("2026/01/31"):
    d = ephem.next_new_moon(d)
    new_moons.append(pd.Timestamp(d.datetime()).normalize())
    d = ephem.Date(d + 1)
new_moons = pd.DatetimeIndex(new_moons)

# calendar days since the last new moon; the full moon falls on day 14 or 15
last_new = new_moons[new_moons.searchsorted(returns.index, side="right") - 1]
day_of_month = pd.Series((returns.index - last_new).days, index=returns.index)
by_day = returns.groupby(day_of_month).mean()
```
{% endcapture %}
{% include ft-chart.html id="lnr-cycle" src="/assets/data/article-charts.json" label="Average daily S&P 500 price change by the number of days since the new moon, 1928 to 2025" code=code_cycle mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1928 to December 2025, what was the average daily price change by the number of calendar days since the last new moon?" %}

**The few days right after the new moon were strong, but the days at the full moon were no weaker than an average day.**

The new moon and the two days after it rose about three times as much as an average day, and they carry much of the gap. The rest of the month goes up and down from one day to the next with no shape to it. A gap that comes from three days just after the new moon fits a mood story less well than a dip at the full moon would. With about 800 days behind each bar, a run of three good days can also come from a handful of very large moves.

## Other Stock Markets Turned It Around

Yuan, Zheng and Zhu's data ended in July 2001, so the years after it are a fresh test. In twelve other stock indices and the S&P 500, the full moon days mostly did better from then on:

{% capture code_markets %}
```python
# pip install financetoolkit ephem
import ephem
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN", "^AXJO"]
toolkit = Toolkit(indices, start_date="2001-07-02", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")

# the date of every full moon, in universal time
full_moons, d = [], ephem.Date("2001/06/01")
while d < ephem.Date("2026/01/31"):
    d = ephem.next_full_moon(d)
    full_moons.append(pd.Timestamp(d.datetime()).normalize())
    d = ephem.Date(d + 1)
full_moons = pd.Series(full_moons)

gaps = {}
for index in indices:
    close = historical["Close"][index].dropna()
    close.index = close.index.to_timestamp()
    # leave out local holidays, on which the last price is repeated
    close = close[close.diff() != 0]
    returns = close.pct_change().dropna().loc["2001-08-01":"2025-12-31"]
    around_full = returns.index.to_series().apply(lambda day: (full_moons - day).abs().min().days) <= 7
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    gaps[index] = (returns[~around_full].sum() - returns[around_full].sum()) / years
gaps = pd.Series(gaps).sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="lnr-markets" src="/assets/data/article-charts.json" label="Price changes on the days around the new moon minus around the full moon, added up over an average year, thirteen stock indices, August 2001 to 2025" code=code_markets mcp="Using the daily closing prices from Yahoo Finance of the S&P 500 ^GSPC, the FTSE 100 ^FTSE, the DAX ^GDAXI, the Nikkei 225 ^N225, the KOSPI ^KS11 and the Sensex ^BSESN from August 2001 to December 2025, what was the average daily price change on the trading days within seven calendar days of a full moon and on all other days?" %}

**From August 2001 to 2025 the full moon days did better than the new moon days in ten of the thirteen markets.**

India's Sensex was the clear exception, with a gap of about 3% a year in the direction the theory predicts, and none of the gaps either way was too large to be chance. These are mostly large, developed markets, and Yuan, Zheng and Zhu found the effect larger in emerging ones, so this does not retest all 48 of their countries. But in the markets where most professionals invest, the pattern did not carry on after it was published.

## Trading the Moon Earned Less Than Holding Shares

The way to use the pattern is to hold shares around the new moon and Treasury bills, short-term loans to the US government, around the full moon. That means switching about twelve times a year. Over the whole period the rule beat bills and fell far behind the market:

{% capture code_trade %}
```python
# pip install financetoolkit ephem
import ephem
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return, with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1928":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

# the date of every full moon, in universal time
full_moons, d = [], ephem.Date("1927/12/01")
while d < ephem.Date("2026/01/31"):
    d = ephem.next_full_moon(d)
    full_moons.append(pd.Timestamp(d.datetime()).normalize())
    d = ephem.Date(d + 1)
full_moons = pd.Series(full_moons)

# in the market on the new moon days, in bills on the full moon days, and the reverse
around_full = market.index.to_series().apply(lambda day: (full_moons - day).abs().min().days) <= 7
entry = ~around_full & around_full.shift(1, fill_value=True)
strategies = pd.DataFrame({
    "Market all the time": market,
    "Market around the new moon": np.where(around_full, bills, market),
    "The same after costs": np.where(around_full, bills, market) - np.where(entry, 0.001, 0),
    "Market around the full moon": np.where(around_full, market, bills),
    "Treasury bills": bills,
}, index=market.index)
years = (market.index[-1] - market.index[0]).days / 365.25
per_year = (1 + strategies).prod() ** (1 / years) - 1
growth = (1 + strategies).groupby(strategies.index.year).prod().cumprod()
```
{% endcapture %}
{% include ft-chart.html id="lnr-trade" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the US stock market, in the market only around the new moon or only around the full moon, and in Treasury bills, 1928 to 2025" code=code_trade mcp="Using Kenneth French's daily US market return and Treasury bill rate from 1928 to December 2025, what was the yearly return of holding the market only on the days more than seven calendar days from a full moon and bills on the other days, against holding the market all the time?" %}

**From 1928 to 2025 being in the market only around the new moon earned 7.5% a year, against 10.0% for holding the market all the time.**

Any rule that is out of shares half the time trails the market, so the fairer comparison is with the other half. The full moon days alone, with bills the rest of the time, earned 5.6% a year. In the years Yuan, Zheng and Zhu studied, the new moon half did clearly better than the full moon half, but after them it did slightly worse. With an assumed cost of 0.1% for every switch into shares and back, the new moon rule earned about 6% a year over the whole period, little more than the full moon half without costs.

For a long-term investor the comparison that counts is with holding the market, which collected the return of both halves.

## Made-Up Cycles Did as Well as the Moon

A month can be split into two halves in many ways, and some of them will look special by chance. To see how unusual the moon's split is, I made up 1,000 cycles with random lengths between 20 and 40 days and random start dates, split each the way the lunar month is split, and measured the same gap in the S&P 500:

{% capture code_placebo %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
returns = close.pct_change().dropna().loc["1973-01-01":"2001-07-31"]
years = (returns.index[-1] - returns.index[0]).days / 365.25

# 1,000 cycles of 20 to 40 days with a random start: the middle half plays the full moon, the outer half the new moon
rng = np.random.default_rng(2037)
gaps = []
for _ in range(1000):
    length = rng.uniform(20, 40)
    start = pd.Timestamp("1900-01-01") + pd.Timedelta(days=int(rng.integers(0, 400)))
    place = ((returns.index - start).days.values % length) / length
    middle = np.abs(place - 0.5) <= 0.25
    gaps.append((returns[~middle].sum() - returns[middle].sum()) / years)
gaps = pd.Series(gaps)

# the share of made-up cycles with a gap at least as large as the moon's 3.05% a year, either way
share = (gaps.abs() >= 0.0305).mean()
```
{% endcapture %}
{% include ft-chart.html id="lnr-placebo" src="/assets/data/article-charts.json" label="Number of made-up cycles by the gap between the S&P 500's price changes in the two halves of each cycle, 1973 to July 2001 and 1928 to 2025" code=code_placebo mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between January 1973 and July 2001, what was the average daily price change on the trading days within seven calendar days of a full moon and on all other days, and was the difference statistically significant?" %}

**Even in the years the gap was found, about three in ten made-up cycles split the S&P 500's returns as unevenly as the moon did.**

Over the whole period from 1928 it was six in ten. The moon's gap sits well inside the spread that chance produces, which is what a pattern found by looking through many calendars would look like.

The other trap is a few very large days. Ten of the twenty largest daily moves since 1928 fell around a full moon and ten around a new moon. Without those twenty days the gap over the whole period grew from about 1% to 1.5% a year, still a difference that could simply be chance. So the result does not rest on one crash.

## What This Means for Reading a Calendar Pattern

The full moon effect did not pass the test. In the S&P 500 the days around the new moon did better than those around the full moon from 1973 to 2001, the years in which it was found, by about the size the studies reported. Before then the gap was small, and after them it turned slightly the other way, in the S&P 500 and in most large stock markets. Made-up cycles produced gaps as large as the moon's, and trading on it earned less than holding shares. It is no reason to change an allocation or the timing of a trade. For the next calendar pattern I would ask how many other ways of splitting the calendar could have been tried, whether there is a reason for it that the data can check, and how it did in the years after it was published. The [Monday effect](/articles/monday-effect) and the [September effect](/articles/september-effect) are two more patterns tested that way.

[^yzz]: [Kathy Yuan, Lu Zheng and Qiaoqiao Zhu, Are Investors Moonstruck? Lunar Phases and Stock Returns, Journal of Empirical Finance, 2006 (author's copy)](https://personal.lse.ac.uk/yuan/papers/lunar.pdf){:target="_blank"}
[^cfo]: [Theresa Sullivan Barger, Bad Moon Rising?, CFO, 27 December 2006](https://www.cfo.com/news/bad-moon-rising/675658/){:target="_blank"}

### Data and method

**Source:** the daily closing prices of the S&P 500 from December 1927 to December 2025 and those of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35, Nikkei 225, Hang Seng, KOSPI, Sensex and S&P/ASX 200 from July 2001 to December 2025, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, to December 2025. The dates of the new and full moons are calculated with the astronomy library ephem, in universal time.

**How the series is built:** the index returns are price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** following Yuan, Zheng and Zhu, a trading day is a full moon day when it falls within 7 calendar days of a full moon, and a new moon day otherwise; the narrower check uses the moon's date and 3 days on either side. The gap a year adds up the daily price changes of each half and divides by the number of years. I compared the daily returns of the two halves with a t-value that allows for different variances and call a result too large to be chance from a t-value of 2; the t-values are in the charts' notes. The split of the data at July 2001 is the end of Yuan, Zheng and Zhu's sample. For the other indices I left out the days on which Yahoo Finance repeats the last price because the market was closed. The trading rule uses French's returns and switches at the close; the cost of 0.1% per round trip is assumed, not measured. The made-up cycles have random lengths between 20 and 40 days and random start dates, drawn with a fixed seed.

**Limits:** Dichev and Janes used about a century of US index prices and Yuan, Zheng and Zhu 48 countries, many of them emerging markets, so this test covers a smaller part of the world than theirs. The moon's date is taken in universal time, which can put a day on the other side of the line for markets in Asia. Index returns are before costs and taxes, and an index can't be bought at its exact closing level. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files ([performance docs](/projects/financetoolkit/docs/performance)), with ephem for the moon's dates. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kathy Yuan, Lu Zheng and Qiaoqiao Zhu, [Are Investors Moonstruck? Lunar Phases and Stock Returns](https://econpapers.repec.org/RePEc:eee:empfin:v:13:y:2006:i:1:p:1-23){:target="_blank"} (Journal of Empirical Finance, 2006). For another calendar pattern tested before and after it was published, [Turnaround Tuesday](/articles/turnaround-tuesday).

{% include ft-charts-script.html %}
