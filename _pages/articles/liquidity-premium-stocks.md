---
title: "Do Illiquid Stocks Earn More? Amihud's Premium Tested"
seo_title: "Liquidity Premium in Stocks: Amihud's Illiquidity Tested"
date: 2034-02-21 15:00:00 +0100
last_modified_at: 2034-02-21
permalink: /articles/liquidity-premium-stocks
excerpt: "Among the S&P 500 from 1990 to 2025, the shares that were hardest to trade earned about one point a year more than the easiest, about what their extra market risk explains. The reward for liquidity risk paid well until the 2008 crisis and lost ground after it."
description: "The liquidity premium tested on the S&P 500 from 1990 to 2025: the hardest-to-trade shares earned little extra beyond their market risk, and the reward for liquidity risk faded after 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Finance theory says investors want a higher return for shares that are hard to sell. I looked at whether the largest US companies paid that reward, and whether it lasted."
key_points:
  - "From 1990 to 2025, the fifth of the S&P 500 that was hardest to trade earned about one point a year more than the easiest fifth. Those shares also moved more with the market, which explains most of that gap."
  - "Shares that do worst when market liquidity falls earned about 4% a year more than the least exposed shares from 1968 to 2002, and about 0.5% a year more from 2003. A portfolio that bought the most exposed and sold the least exposed kept rising until 2007 and lost ground from the 2008 crisis on."
  - "The risk did show up: in the autumn of 2008 the hardest-to-trade fifth lost about 43% and the easiest about 32%. The test covers large US companies only, which are all easy to trade by the standards of the wider market."
cover:
  image: /assets/images/articles/liquidity-premium-stocks/cover.jpg
  alt: "Black-and-white panorama of a crowd of men in straw boater hats trading shares in the open street on Broad Street, New York, between stone office buildings, with a horse-drawn cab on the right and a building under construction behind."
  credit: "The Curb Market, Broad Street, New York, Falk, 1902, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Curb_market_at_Broad_Street_1902.jpg"
  position: "50% 55%"
  creator: "Falk"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1990 to 2025, a dollar spread over the S&P 500 members that were hardest to trade grew to about $71. The same dollar in the members that were easiest to trade grew to about $52. Hard to trade here means that a small amount of trading moved the price a lot, a measure Yakov Amihud proposed in 2002.

Do illiquid stocks earn more? Theory says they should, because an investor who may have to sell at a poor price wants to be paid for it, and the first studies found that they did. Among the large companies of the S&P 500 the extra return was small and could simply be chance. It was also about what the extra market risk of those shares explains. A second kind of reward, for shares that do worst when trading dries up across the whole market, paid well for decades and lost ground after the 2008 financial crisis. That matters for anyone who counts on being paid for holding what is harder to sell.

The test covers large US companies only, where even the least liquid shares trade every day in large amounts, so it says nothing directly about small stocks, corporate bonds or private assets. I use the members of the S&P 500 of every December from 1989 to 2024, including the companies that later left the index, and, for the second reward, the 'liquidity factor' of Lubos Pastor and Robert Stambaugh from 1968, all to December 2025.

## The Hardest-to-Trade Shares Earned a Little More

The idea that a share which costs more to trade should earn more comes from Yakov Amihud and Haim Mendelson in 1986.[^am] In 2002 Amihud made it easy to measure: take how much a share's price moved on a day and divide it by the dollars traded that day, then average over a year. A high value means a little trading moves the price a lot, so the share is illiquid. On the New York Stock Exchange from 1964 to 1997 he found that "expected stock returns are an increasing function of expected illiquidity".[^amihud]

I followed his steps on the S&P 500. Each December the members are sorted into five equal groups on this measure, and each group is held through the next year. The least liquid fifth came out ahead, but not by much:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members of each December, with the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2025)}
# tickers whose price history belongs to a later company with the same symbol
tickers = sorted({ticker for names in members.values() for ticker in names} - {"EP", "GR", "MCIC", "SOV", "KMG", "SNT"})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1988-12-01", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices["Return"]
returns = returns[(returns == 0).sum(axis=1) <= 0.9 * returns.notna().sum(axis=1)]  # market holidays

# price errors: stale prices that jump, jumps undone within a week, data splices
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
level = (1 + returns.fillna(0)).cumprod()
undone = (level.shift(-5) / level.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# Amihud's illiquidity per year: the average daily price move per billion dollars traded, the same
# formula as toolkit.risk.get_amihud_illiquidity(period="yearly", within_period=True), on the cleaned returns
dollar_volume = (prices["Close"] * prices["Volume"]).reindex_like(returns)
dollar_volume = dollar_volume.where(dollar_volume > 0)
ratio = returns.abs() / dollar_volume
illiquidity = ratio.groupby(ratio.index.year).mean() * 1e9
days = ratio.notna().groupby(ratio.index.year).sum()

month = returns.index.to_period("M")
monthly = ((1 + returns).groupby(month).prod() - 1).where(returns.notna().groupby(month).sum() > 0)

# each December five equal groups on illiquidity, held with equal weights through the next year
names_of_fifths = ["Most liquid", "2", "3", "4", "Least liquid"]
fifths, sorted_groups = {}, {}
for year in range(1990, 2026):
    names = [name for name in members[year - 1] if name in illiquidity.columns]
    value = illiquidity.loc[year - 1, names][days.loc[year - 1, names] > 200].dropna()
    value = value[(value >= value.quantile(0.01)) & (value <= value.quantile(0.99))]  # Amihud's 1% trim
    group = pd.qcut(value.rank(method="first"), 5, labels=names_of_fifths)
    sorted_groups[year] = group
    for m in pd.period_range(f"{year}-01", f"{year}-12", freq="M"):
        fifths[m] = monthly.loc[m, value.index].groupby(group, observed=True).mean()
fifths = pd.DataFrame(fifths).T[names_of_fifths]
return_a_year = (1 + fifths).prod() ** (12 / len(fifths)) - 1
volatility = fifths.std() * np.sqrt(12)

# median daily dollar volume in 2024 of the members in each fifth of the last sort
volume = dollar_volume.loc["2024", sorted_groups[2025].index].median()
volume_by_fifth = volume.groupby(sorted_groups[2025], observed=True).median() / 1e6
print(pd.DataFrame({"Return a year": return_a_year, "Volatility": volatility, "Dollar volume (millions)": volume_by_fifth}))
```
{% endcapture %}
{% include ft-chart.html id="liq-fifths" src="/assets/data/article-charts.json" label="Return a year, volatility and dollar volume of S&P 500 members sorted into fifths on Amihud's illiquidity, 1990 to 2025" code=code_fifths mcp="Take the members of the S&P 500 each December from 1989 to 2024 and sort them into five groups on their Amihud illiquidity over that year. Held with equal weights through the next year, what was the return a year and the volatility of each group from January 1990 to December 2025?" %}

**From 1990 to 2025 the least liquid fifth returned about 12.6% a year and the most liquid fifth about 11.6%.** That gap of one point could simply be chance, and the return did not rise step by step from the easiest to the hardest fifth to trade.

Illiquid is a relative word here. In 2024 a typical (median) member of the least liquid fifth still traded about $95 million of shares a day. For shares that trade that much, buying or selling costs little, so theory would only expect a small reward for it.

## The Gap Matched the Extra Market Risk

The least liquid fifth also moved more with the market. Its beta, how much a portfolio moves on average when the market moves by 1%, was about 1.10, against 0.96 for the most liquid fifth, and the textbook says that more market risk should earn more. Once that is taken into account, most of the gap goes:

{% capture code_size %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members of each December, with the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2025)}
# tickers whose price history belongs to a later company with the same symbol
tickers = sorted({ticker for names in members.values() for ticker in names} - {"EP", "GR", "MCIC", "SOV", "KMG", "SNT"})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1988-12-01", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices["Return"]
returns = returns[(returns == 0).sum(axis=1) <= 0.9 * returns.notna().sum(axis=1)]  # market holidays

# price errors: stale prices that jump, jumps undone within a week, data splices
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
level = (1 + returns.fillna(0)).cumprod()
undone = (level.shift(-5) / level.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# Amihud's illiquidity per year: the average daily price move per billion dollars traded, the same
# formula as toolkit.risk.get_amihud_illiquidity(period="yearly", within_period=True), on the cleaned returns
dollar_volume = (prices["Close"] * prices["Volume"]).reindex_like(returns)
dollar_volume = dollar_volume.where(dollar_volume > 0)
ratio = returns.abs() / dollar_volume
illiquidity = ratio.groupby(ratio.index.year).mean() * 1e9
days = ratio.notna().groupby(ratio.index.year).sum()

month = returns.index.to_period("M")
monthly = ((1 + returns).groupby(month).prod() - 1).where(returns.notna().groupby(month).sum() > 0)

# each December five equal groups on illiquidity, held with equal weights through the next year
names_of_fifths = ["Most liquid", "2", "3", "4", "Least liquid"]
fifths, sorted_groups = {}, {}
for year in range(1990, 2026):
    names = [name for name in members[year - 1] if name in illiquidity.columns]
    value = illiquidity.loc[year - 1, names][days.loc[year - 1, names] > 200].dropna()
    value = value[(value >= value.quantile(0.01)) & (value <= value.quantile(0.99))]  # Amihud's 1% trim
    group = pd.qcut(value.rank(method="first"), 5, labels=names_of_fifths)
    sorted_groups[year] = group
    for m in pd.period_range(f"{year}-01", f"{year}-12", freq="M"):
        fifths[m] = monthly.loc[m, value.index].groupby(group, observed=True).mean()
fifths = pd.DataFrame(fifths).T[names_of_fifths]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "MOM"], period="monthly")
factors.index = pd.PeriodIndex(factors.index, freq="M")

gap = fifths["Least liquid"] - fifths["Most liquid"]
for start in ["1990", "2010"]:
    y = gap.loc[start:"2025"]
    result = {"Return gap": y.mean() * 12}
    for name, columns in {"After market risk": ["Mkt-RF"], "After four factors": ["Mkt-RF", "SMB", "HML", "MOM"]}.items():
        x = np.c_[np.ones(len(y)), factors.loc[y.index, columns].values]
        result[name] = np.linalg.lstsq(x, y.values, rcond=None)[0][0] * 12
    print(start, result)
```
{% endcapture %}
{% include ft-chart.html id="liq-size" src="/assets/data/article-charts.json" label="Return of the least minus the most liquid fifth of the S&P 500, before and after market risk and the size, value and momentum factors, 1990 to 2025 and 2010 to 2025" code=code_size mcp="Sort the S&P 500 members each December from 1989 to 2024 into five groups on Amihud illiquidity and hold them with equal weights for a year. Regress the monthly return of the least minus the most liquid group on the Fama-French market, size, value and momentum factors. What is the alpha a year from 1990 to 2025, and from 2010 to 2025?" %}

**After market risk, only about 0.4 points a year are left from 1990 to 2025, and from 2010 the least liquid fifth earned less than its market risk would explain.** The least liquid fifth also behaved like a portfolio of smaller and cheaper companies. Taking the size, value and momentum factors of Kenneth French into account as well leaves the same small amount from 1990 to 2025. That fits the record of smaller US companies in general, which earned little extra after the finding that small companies earn more, the size effect, was published in 1981, as the [test of small companies before and after Banz](/articles/small-cap-effect) shows.

So within large companies the extra return was the pay for extra market risk, and being hard to trade did not earn a reward of its own. This is in line with what Azi Ben-Rephael, Ohad Kadan and Avi Wohl found across all US stocks: this premium shrank over four decades and was left only among the smallest stocks.[^brkw]

## Liquidity Risk Paid Until the 2008 Crisis

Pastor and Stambaugh asked a different question. They looked at how badly a share does when trading dries up across the whole market. Such a share hurts exactly when everyone wants to sell, so investors should want a reward for holding it. Over 34 years, they wrote, the most exposed stocks beat the least exposed "by 7.5% annually", after adjusting for other known drivers of returns.[^ps] Their factor buys the tenth of US stocks that are most exposed and sells the tenth that are least exposed. Most of its return came before the paper and in the few years just after it:

{% capture code_ps %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1968-01-01", end_date="2025-12-31", benchmark_ticker=None)

# Pastor and Stambaugh's liquidity level, its innovations and the traded factor, monthly from 1962
liquidity = toolkit.performance.get_liquidity_factors()
traded = liquidity["Traded"].loc["1968":"2025"].dropna()

growth = (1 + traded).cumprod()
before, after = traded.loc[:"2002"], traded.loc["2003":]
print("1968 to 2002", (1 + before).prod() ** (12 / len(before)) - 1)
print("2003 to 2025", (1 + after).prod() ** (12 / len(after)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="liq-ps" src="/assets/data/article-charts.json" label="Value of one dollar in Pastor and Stambaugh's traded liquidity factor, 1968 to 2025, and its return a year before and after 2003" code=code_ps mcp="What did the traded liquidity factor of Pastor and Stambaugh return a year from January 1968 to December 2002, and from January 2003 to December 2025?" %}

**From 1968 to 2002 the factor earned about 4.3% a year, and from 2003 to 2025 about 0.5%.** The first is too large to be chance. The second could simply be chance, and so could the difference between the two. The turn did not come with the paper, though. A dollar put in in 1968 had grown to about $10 by 2007, gave back half from the 2008 financial crisis on and ended 2025 at about $5.

The data can't say why it faded. Trading became much cheaper and faster over these years, which could have lowered what investors charge for liquidity risk, and the factor was widely known after 2003. That is my reading. The data shows the timing, not the cause.

## The Least Liquid Fifth Fell Further When Trading Dried Up

The risk itself did not go away. Market-wide liquidity, how easily shares can be traded without moving the price, fell sharply in a handful of months: the crash of October 1987, the late summer of 1998 when Russia defaulted and the hedge fund Long-Term Capital Management nearly failed, the autumn of 2008 after Lehman Brothers collapsed, and March 2020, when the pandemic closed much of the world. In the three since 1990, the least liquid fifth of the S&P 500 lost more:

{% capture code_stress %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members of each December, with the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2025)}
# tickers whose price history belongs to a later company with the same symbol
tickers = sorted({ticker for names in members.values() for ticker in names} - {"EP", "GR", "MCIC", "SOV", "KMG", "SNT"})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1988-12-01", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices["Return"]
returns = returns[(returns == 0).sum(axis=1) <= 0.9 * returns.notna().sum(axis=1)]  # market holidays

# price errors: stale prices that jump, jumps undone within a week, data splices
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
level = (1 + returns.fillna(0)).cumprod()
undone = (level.shift(-5) / level.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# Amihud's illiquidity per year: the average daily price move per billion dollars traded, the same
# formula as toolkit.risk.get_amihud_illiquidity(period="yearly", within_period=True), on the cleaned returns
dollar_volume = (prices["Close"] * prices["Volume"]).reindex_like(returns)
dollar_volume = dollar_volume.where(dollar_volume > 0)
ratio = returns.abs() / dollar_volume
illiquidity = ratio.groupby(ratio.index.year).mean() * 1e9
days = ratio.notna().groupby(ratio.index.year).sum()

month = returns.index.to_period("M")
monthly = ((1 + returns).groupby(month).prod() - 1).where(returns.notna().groupby(month).sum() > 0)

# each December five equal groups on illiquidity, held with equal weights through the next year
names_of_fifths = ["Most liquid", "2", "3", "4", "Least liquid"]
fifths, sorted_groups = {}, {}
for year in range(1990, 2026):
    names = [name for name in members[year - 1] if name in illiquidity.columns]
    value = illiquidity.loc[year - 1, names][days.loc[year - 1, names] > 200].dropna()
    value = value[(value >= value.quantile(0.01)) & (value <= value.quantile(0.99))]  # Amihud's 1% trim
    group = pd.qcut(value.rank(method="first"), 5, labels=names_of_fifths)
    sorted_groups[year] = group
    for m in pd.period_range(f"{year}-01", f"{year}-12", freq="M"):
        fifths[m] = monthly.loc[m, value.index].groupby(group, observed=True).mean()
fifths = pd.DataFrame(fifths).T[names_of_fifths]
episodes = {"Aug-Sep 1998": ("1998-08", "1998-09"), "Sep-Nov 2008": ("2008-09", "2008-11"), "Feb-Mar 2020": ("2020-02", "2020-03")}
falls = pd.DataFrame({name: (1 + fifths.loc[start:end]).prod() - 1 for name, (start, end) in episodes.items()}).T
print(falls[["Most liquid", "Least liquid"]])

# Pastor and Stambaugh's market-wide liquidity, lower is less liquid
liquidity = toolkit.performance.get_liquidity_factors()
level = liquidity["Level"].loc["1968":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="liq-stress" src="/assets/data/article-charts.json" label="Return of the most and least liquid fifths of the S&P 500 in 1998, 2008 and 2020, and market-wide liquidity of US stocks from 1968 to 2025" code=code_stress mcp="Sort the S&P 500 members each December into five groups on Amihud illiquidity, held with equal weights for a year. What did the most and the least liquid group return from August to September 1998, from September to November 2008 and from February to March 2020?" %}

**In the autumn of 2008 the least liquid fifth lost about 43% and the most liquid about 32%.** In early 2020 the gap was wider still, with the least liquid fifth losing almost twice as much.

So the shares that are harder to trade lost more at the very moment an investor may have to sell, which is the risk a liquidity premium is meant to pay for. That extra loss came in the big crashes. In the tenth of months with the largest unexpected drops in liquidity, the two fifths fell by about the same on average.

## Missing Companies and One Year Shape the Early Record

The first trap is the data. Prices are missing for many companies that left the index before about 2010, through failure, takeover or a change of ticker. At the end of 1989 only about a third of the members could be sorted, and by 2017 more than nine in ten:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members of each December, with the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2025)}
# tickers whose price history belongs to a later company with the same symbol
tickers = sorted({ticker for names in members.values() for ticker in names} - {"EP", "GR", "MCIC", "SOV", "KMG", "SNT"})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1988-12-01", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices["Return"]
returns = returns[(returns == 0).sum(axis=1) <= 0.9 * returns.notna().sum(axis=1)]  # market holidays

# price errors: stale prices that jump, jumps undone within a week, data splices
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
level = (1 + returns.fillna(0)).cumprod()
undone = (level.shift(-5) / level.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# Amihud's illiquidity per year: the average daily price move per billion dollars traded, the same
# formula as toolkit.risk.get_amihud_illiquidity(period="yearly", within_period=True), on the cleaned returns
dollar_volume = (prices["Close"] * prices["Volume"]).reindex_like(returns)
dollar_volume = dollar_volume.where(dollar_volume > 0)
ratio = returns.abs() / dollar_volume
illiquidity = ratio.groupby(ratio.index.year).mean() * 1e9
days = ratio.notna().groupby(ratio.index.year).sum()

month = returns.index.to_period("M")
monthly = ((1 + returns).groupby(month).prod() - 1).where(returns.notna().groupby(month).sum() > 0)

# each December five equal groups on illiquidity, held with equal weights through the next year
names_of_fifths = ["Most liquid", "2", "3", "4", "Least liquid"]
fifths, sorted_groups = {}, {}
for year in range(1990, 2026):
    names = [name for name in members[year - 1] if name in illiquidity.columns]
    value = illiquidity.loc[year - 1, names][days.loc[year - 1, names] > 200].dropna()
    value = value[(value >= value.quantile(0.01)) & (value <= value.quantile(0.99))]  # Amihud's 1% trim
    group = pd.qcut(value.rank(method="first"), 5, labels=names_of_fifths)
    sorted_groups[year] = group
    for m in pd.period_range(f"{year}-01", f"{year}-12", freq="M"):
        fifths[m] = monthly.loc[m, value.index].groupby(group, observed=True).mean()
fifths = pd.DataFrame(fifths).T[names_of_fifths]
gap = fifths["Least liquid"] - fifths["Most liquid"]
by_year = (1 + fifths).groupby(fifths.index.year).prod() - 1
best = (by_year["Least liquid"] - by_year["Most liquid"]).idxmax()

checks = {
    "1990 to 2025": gap.mean() * 12,
    f"Without {best}": gap[gap.index.year != best].mean() * 12,
    "1990 to 2002": gap.loc[:"2002"].mean() * 12,
    "2003 to 2025": gap.loc["2003":].mean() * 12,
    "2010 to 2025": gap.loc["2010":].mean() * 12,
}
print(checks)

# share of the December members with enough data to be sorted
coverage = {year - 1: len(sorted_groups[year]) / len(members[year - 1]) for year in sorted_groups}
print(coverage)
```
{% endcapture %}
{% include ft-chart.html id="liq-checks" src="/assets/data/article-charts.json" label="Return gap of the least minus the most liquid fifth of the S&P 500 by period and without its best year, and the share of members with enough data to be sorted, 1989 to 2024" code=code_checks mcp="Sort the S&P 500 members each December from 1989 to 2024 into five groups on Amihud illiquidity and hold them for a year with equal weights. What was the average return a year of the least minus the most liquid group from 1990 to 2025, from 1990 to 2002, from 2003 to 2025 and from 2010 to 2025?" %}

**From 2010 on, when most members are in the data, the least liquid fifth earned slightly less than the most liquid.** Leaving out companies that failed makes the early returns look better, and leaving out takeovers makes them look worse, so which way the early numbers lean is unclear. Either way, the numbers from the early years are less reliable than those from 2010 on.

The second trap is a single year. In 2001, the year after the dot-com bubble burst, when large and heavily traded technology shares kept falling, the least liquid fifth was about 35 percentage points ahead. Without that one year the gap over the whole period roughly halves.

The third trap is timing. Amihud's paper came out in 2002, and the gap was larger after it than before, but neither period's gap can be told apart from chance.

## What This Means for Portfolio Construction

Theory is right that investors want a higher return for assets that are costly to trade or that lose most when trading dries up, and the early research on US stocks found that reward. Within the S&P 500 from 1990 to 2025, the hardest-to-trade fifth earned about one point a year more, which could have been chance and was about what its extra market risk explains. The reward for liquidity risk paid well until the 2008 crisis and lost ground after it.

For a professional, that means a liquidity premium is no reason to expect a higher return from the less traded part of a large-company portfolio, while the cost of holding it was real in 1998, 2008 and 2020. Next to that, a premium for small stocks, corporate bonds or private assets needs its own evidence, measured after costs and after the extra market risk that comes with it. The stress test for those assets should include a liquidity crunch. A factor whose record comes mostly from its first decades, as Pastor and Stambaugh's does, deserves a lower expected return than its paper shows.

[^am]: [Yakov Amihud and Haim Mendelson, Asset pricing and the bid-ask spread, Journal of Financial Economics, 1986](https://doi.org/10.1016/0304-405X(86)90065-6){:target="_blank"}
[^amihud]: [Yakov Amihud, Illiquidity and stock returns: cross-section and time-series effects, Journal of Financial Markets, 2002](https://doi.org/10.1016/S1386-4181(01)00024-6){:target="_blank"}
[^brkw]: [Azi Ben-Rephael, Ohad Kadan and Avi Wohl, The Diminishing Liquidity Premium, Journal of Financial and Quantitative Analysis, 2015](https://doi.org/10.1017/S0022109015000071){:target="_blank"}
[^ps]: [Lubos Pastor and Robert F. Stambaugh, Liquidity Risk and Expected Stock Returns, NBER Working Paper 8462, 2001](https://www.nber.org/papers/w8462){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 of every December from 1989 to 2024, rebuilt from the dated index changes of FinancialModelingPrep, and the daily returns, closes and volumes of the about 1,240 companies that were members in that time, from FinancialModelingPrep, to 31 December 2025. Kenneth French's monthly US factors from his data library. The liquidity level, innovations and traded factor of Pastor and Stambaugh from [Lubos Pastor's data page](https://faculty.chicagobooth.edu/lubos-pastor/data){:target="_blank"}, monthly from 1962 (the traded factor from 1968) to December 2025.

**How the series is built:** Amihud's illiquidity is the average over a year of the daily absolute return divided by that day's dollar volume (close times volume), per billion dollars. Each December the members with more than 200 days of returns and volume that year are sorted into five equal groups on it, after leaving out the top and bottom 1%, as Amihud did. Each group is held with equal weights through the next year, rebalanced monthly, and a company stays in its group until the next sort or its last price. Returns include dividends and are before costs. Pastor and Stambaugh's traded factor is the value-weighted return of the tenth of US stocks with the highest liquidity betas minus the tenth with the lowest.

**What I did to it:** I dropped price errors with the same rules as the [lottery stocks test](/articles/lottery-stocks-skewness): a jump of more than 25% after three unchanged days, a jump of more than 25% undone within a week, moves above 100% or below -95%, days on which five or more members jumped by a quarter while the median member was flat, and six tickers whose price history belongs to a later company with the same symbol (EP, GR, MCIC, SOV, KMG and SNT). Amihud's filter of a price above $5 is left out, because the price data is adjusted for later splits. The alphas are the intercepts of regressions of the monthly gap on the factors named, times 12; market beta is 1.10 for the least liquid fifth and 0.96 for the most liquid. The gap of 1990 to 2025 has a t-value of 1.0, that of 2010 to 2025 of -0.2. The traded factor has t-values of 2.5 from 1968 to 2002 and 0.5 from 2003 to 2025, on its average monthly return.

**Limits:** prices are missing for about two thirds of the members of December 1989, and for fewer over time; whether that lifts or lowers the early returns depends on how many of the missing companies failed and how many were bought. The S&P 500 holds large companies only, where the differences in liquidity and trading costs are far smaller than across all US stocks; Amihud used all NYSE stocks. Equal weights give the smallest members as much weight as the largest. Delisting returns are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: its Discovery module gives the index members on a past date, its [Amihud illiquidity](/projects/financetoolkit/docs/risk/amihud-illiquidity) function the measure, and its performance module Kenneth French's factors and the liquidity factors of Pastor and Stambaugh. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Viral Acharya and Lasse Heje Pedersen, [Asset pricing with liquidity risk](https://doi.org/10.1016/j.jfineco.2004.06.007){:target="_blank"} (Journal of Financial Economics, 2005), which joins the level of illiquidity and liquidity risk in one model. Lubos Pastor and Robert Stambaugh, [Liquidity Risk and Expected Stock Returns](https://doi.org/10.1086/374184){:target="_blank"} (Journal of Political Economy, 2003), the published version of the paper.

{% include ft-charts-script.html %}
