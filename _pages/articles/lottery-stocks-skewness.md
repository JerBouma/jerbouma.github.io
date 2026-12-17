---
title: "Do Lottery Stocks Underperform? 36 Years of the S&P 500"
seo_title: "Lottery Stocks and Skewness: The MAX Effect in the S&P 500"
date: 2028-03-30 15:00:00 +0200
last_modified_at: 2028-03-30
permalink: /articles/lottery-stocks-skewness
excerpt: "From 1990 to 2025, the S&P 500 members with the biggest one-day jumps returned about the same as the calmest ones, 12.8% against 12.2% a year, with almost twice the volatility. For the market risk they carried, they fell about 5.6 points a year behind from 2010."
description: "Lottery stocks tested on S&P 500 members from 1990 to 2025: the shares with the largest daily jump of the month earned no more than the calmest, with twice the volatility."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Behavioural finance says investors overpay for shares that might double, the way people overpay for lottery tickets. I sorted the members of the S&P 500 on their largest one-day jump every month from 1990 to 2025 to see what those long shots earned."
key_points:
  - "From 1990 to 2025, the fifth of S&P 500 members with the largest one-day jump in a month returned 12.8% a year, about the same as the 12.2% of the calmest fifth, with almost twice the volatility (23% against 13%)."
  - "For the market risk they carried, the long shots fell behind: from 2010, when the data holds at least four in five members, their return beyond what their market risk explains was about 5.6 points a year below that of the calmest fifth."
  - "Sorting on skewness itself found nothing, and with profitability, investment, value, size and momentum taken into account the gap disappears: the lottery stocks are mostly the smaller, less profitable members whose shares had fallen over the past year, and those factors already price that."
cover:
  image: /assets/images/articles/lottery-stocks-skewness/cover.jpg
  alt: "Pen and wash drawing of a crowded Roman square in front of a large palace with a clock tower, where people gather below a draped balcony for a lottery draw, with a tall carved column on the right."
  credit: "The Lottery in Piazza di Montecitorio, Giovanni Paolo Panini, 1743-44, The Metropolitan Museum of Art, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_Lottery_in_Piazza_di_Montecitorio_MET_DT209219.jpg"
  position: "50% 70%"
  creator: "Giovanni Paolo Panini"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From 1990 to 2025, one dollar in the S&P 500 members with the biggest one-day jumps of the month grew to $77. The same dollar in the members with the smallest jumps grew to $63. The long shots came out ahead, but their value swung almost twice as much on the way, and at their worst they lost 70%.

Do investors overpay for shares that might shoot up? Among the 500 largest US companies they did, but less than the research suggests. The fifth with the largest daily jump earned about the same as the calmest fifth while it carried much more market risk, and from 2010 it fell about 5.6 points a year behind for that risk. It matters for anyone who screens shares or judges a manager by return, because a portfolio full of exciting names can look fine on return alone and still be a poor deal for its risk.

The textbook claim holds: shares as a whole earned more than Treasury bills, and investors were paid for taking market risk. What this test covers is something narrower, whether the shares with the most extreme upside earned more or less than the steady ones within the market. I use the members of the S&P 500 at every month-end from 1990 to 2025, including the companies that later left the index, so large companies only.

## Investors Pay Up for a Chance at a Big Win

The idea comes from how people treat small chances. Nicholas Barberis and Ming Huang showed in 2008 that investors who give too much weight to unlikely outcomes will pay too much for a share with a long right tail, so that "a positively skewed security can be 'overpriced' and can earn a negative average excess return".[^barberis] Skewness measures that tail: a share with positive skewness has rare large gains and many small losses, like a lottery ticket. Alok Kumar found in 2009 that individual investors prefer such stocks, and that those stocks underperform.[^kumar]

Turan Bali, Nusret Cakici and Robert Whitelaw turned this into a simple test in 2011. They sorted US stocks every month on MAX, their largest daily return of the month, and found that the return difference between the lowest and the highest tenth "exceed[s] 1% per month" in the month after.[^bali] I did the same with the S&P 500 members, in five groups instead of ten. The highest fifth's largest day averaged 7.5%, the lowest fifth's 1.9%, and in the month after the sort the returns hardly differed:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: list(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted({ticker for names in members.values() for ticker in names})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
if hasattr(returns.index, "to_timestamp"):
    returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# keep each company's returns while it was a member and in the month after
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
for key, names in members.items():
    member.loc[key, [name for name in names if name in returns.columns]] = True
returns = returns.where((member | member.shift(1, fill_value=False)).loc[month].set_axis(returns.index))

# price errors: stale prices that jump, jumps undone within a week, data splices, illiquid months, reused tickers
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# MAX: the largest daily return of each month, and the return of the month after
days = returns.notna().groupby(month).sum()
largest_day = returns.groupby(month).max()
monthly_return = ((1 + returns).groupby(month).prod() - 1).where(days > 0)


def sort_into_fifths(signal):
    """Each month-end, five equal groups of members on the signal, held with equal weights for a month."""
    fifths = {}
    for m in months:
        names = [name for name in members[m] if name in signal.columns]
        value = signal.loc[m, names][days.loc[m, names] >= 15].dropna()
        following = monthly_return.loc[m + 1, value.index]
        value, following = value[following.notna()], following[following.notna()]
        group = pd.qcut(value.rank(method="first"), 5, labels=False)
        fifths[m + 1] = following.groupby(group).mean()
    return pd.DataFrame(fifths).T

fifths = sort_into_fifths(largest_day)

yearly_return = (1 + fifths).prod() ** (12 / len(fifths)) - 1
volatility = fifths.std() * np.sqrt(12)
wealth = (1 + fifths).cumprod()
worst_fall = (wealth / wealth.cummax() - 1).min()
```
{% endcapture %}
{% include ft-chart.html id="lsk-fifths" src="/assets/data/article-charts.json" label="Return a year, volatility and worst fall of S&P 500 members sorted into five groups on their largest daily return of the month, 1990 to 2025" code=code_fifths mcp="Take the members of the S&P 500 at each month-end from December 1989 to November 2025, sort them into five groups on their largest daily return of the month (MAX), and give the return a year, the volatility and the largest fall of each group, held with equal weights for the month after each sort, to December 2025." %}

**From 1990 to 2025, the fifth with the largest daily jumps returned 12.8% a year and the calmest fifth 12.2%, with a volatility of 23% against 13%.** The middle groups sit in between on risk and close together on return. On return alone, the S&P 500 shows no sign of the gap the paper found.

So the lottery buyers got about the same return as the holders of the calmest shares, and took almost twice the swings to get it. Much of the swing of a single share disappears in a spread portfolio, and theory doesn't promise a reward for that part. The test that counts is the market risk each group carried. In the financial crisis of 2007 to 2009 the highest fifth lost 70% of its value, the calmest fifth 44%.

## The Long Shots Won in Bubbles and Rebounds

A flat average hides a series of large swings. Year by year, the highest fifth was either far ahead or far behind the calmest one:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: list(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted({ticker for names in members.values() for ticker in names})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
if hasattr(returns.index, "to_timestamp"):
    returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# keep each company's returns while it was a member and in the month after
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
for key, names in members.items():
    member.loc[key, [name for name in names if name in returns.columns]] = True
returns = returns.where((member | member.shift(1, fill_value=False)).loc[month].set_axis(returns.index))

# price errors: stale prices that jump, jumps undone within a week, data splices, illiquid months, reused tickers
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# MAX: the largest daily return of each month, and the return of the month after
days = returns.notna().groupby(month).sum()
largest_day = returns.groupby(month).max()
monthly_return = ((1 + returns).groupby(month).prod() - 1).where(days > 0)


def sort_into_fifths(signal):
    """Each month-end, five equal groups of members on the signal, held with equal weights for a month."""
    fifths = {}
    for m in months:
        names = [name for name in members[m] if name in signal.columns]
        value = signal.loc[m, names][days.loc[m, names] >= 15].dropna()
        following = monthly_return.loc[m + 1, value.index]
        value, following = value[following.notna()], following[following.notna()]
        group = pd.qcut(value.rank(method="first"), 5, labels=False)
        fifths[m + 1] = following.groupby(group).mean()
    return pd.DataFrame(fifths).T

fifths = sort_into_fifths(largest_day)

value_of_a_dollar = (1 + fifths[[0, 4]]).cumprod()
calendar_year = (1 + fifths).groupby(fifths.index.year).prod() - 1
highest_minus_lowest = calendar_year[4] - calendar_year[0]
```
{% endcapture %}
{% include ft-chart.html id="lsk-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the fifths of S&P 500 members with the smallest and the largest daily jumps, and the gap between them by year, 1990 to 2025" code=code_growth mcp="Sort the members of the S&P 500 at each month-end from December 1989 to November 2025 into five groups on their largest daily return of the month (MAX). What is the value of one dollar in the lowest and the highest group, each held with equal weights for the month after the sort, to December 2025, and the gap between them in each calendar year?" %}

**In 1999, at the height of the dot-com bubble, the highest fifth beat the calmest by 42 percentage points, and in 2000, when the bubble burst, it fell 36 points behind.** The same pattern came back after the two worst bear markets. In 2003 and 2009, as shares rebounded from their lows, the long shots led by 47 and 49 points. In 2022, when rising interest rates hit the most richly valued shares, they fell 19 points behind.

For an investor this is the lottery in action. Holding the jumpiest shares was a bet on a few years of speculation and sharp recoveries. Over 36 years those good years made up for the bad ones, but after the financial crisis the long shots needed until early 2013 to get back to their old peak, about two years longer than the calmest shares.

## For Their Market Risk, Long Shots Fell Behind

Return alone isn't the full test. The capital asset pricing model says a share should earn more the more it moves with the market, measured by its beta: a beta of 1.3 means it rises or falls about 1.3% when the market moves 1%. The alpha is what a group earned beyond what its beta explains. From 2010, when the data holds at least four in five members, the alphas fell from the calmest group towards the jumpiest:

{% capture code_alpha %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: list(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted({ticker for names in members.values() for ticker in names})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
if hasattr(returns.index, "to_timestamp"):
    returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# keep each company's returns while it was a member and in the month after
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
for key, names in members.items():
    member.loc[key, [name for name in names if name in returns.columns]] = True
returns = returns.where((member | member.shift(1, fill_value=False)).loc[month].set_axis(returns.index))

# price errors: stale prices that jump, jumps undone within a week, data splices, illiquid months, reused tickers
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# MAX: the largest daily return of each month, and the return of the month after
days = returns.notna().groupby(month).sum()
largest_day = returns.groupby(month).max()
monthly_return = ((1 + returns).groupby(month).prod() - 1).where(days > 0)


def sort_into_fifths(signal):
    """Each month-end, five equal groups of members on the signal, held with equal weights for a month."""
    fifths = {}
    for m in months:
        names = [name for name in members[m] if name in signal.columns]
        value = signal.loc[m, names][days.loc[m, names] >= 15].dropna()
        following = monthly_return.loc[m + 1, value.index]
        value, following = value[following.notna()], following[following.notna()]
        group = pd.qcut(value.rank(method="first"), 5, labels=False)
        fifths[m + 1] = following.groupby(group).mean()
    return pd.DataFrame(fifths).T

fifths = sort_into_fifths(largest_day)

# Kenneth French's US market and Treasury bill returns
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
factors.index = pd.PeriodIndex(factors.index, freq="M")

capm = {}
for start in ["1990", "2010"]:
    excess = fifths.loc[start:"2025"].sub(factors.loc[start:"2025", "RF"], axis=0)
    market = factors.loc[excess.index, "Mkt-RF"]
    for fifth in excess.columns:
        beta, alpha = np.polyfit(market, excess[fifth], 1)
        capm[(start, fifth)] = {"Alpha a year": alpha * 12, "Beta": beta}
capm = pd.DataFrame(capm).T
```
{% endcapture %}
{% include ft-chart.html id="lsk-alpha" src="/assets/data/article-charts.json" label="CAPM alpha a year of five groups of S&P 500 members sorted on their largest daily return of the month, 2010 to 2025 and 1990 to 2025" code=code_alpha mcp="Sort the members of the S&P 500 at each month-end from December 2009 to November 2025 into five groups on their largest daily return of the month (MAX), hold each with equal weights for a month, and give the CAPM alpha and beta of each group against Kenneth French's US market factor from January 2010 to December 2025." %}

**From 2010 to 2025 the calmest fifth earned 2.1% a year more than its market risk explains and the jumpiest fifth 3.5% less, a gap of about 5.6 points a year.** The highest fifth had a beta of 1.31, the lowest 0.72. With almost twice the market risk, the long shots should have earned clearly more, and they didn't. A gap of this size is unlikely to be chance, though only just.

The textbook holds here. Across the whole market, risk was paid: shares beat bills. Between shares, the line from beta to return has been flatter than the CAPM predicts since its first tests, as the [test of the CAPM](/articles/capm-beta-test) and the [low-volatility anomaly](/articles/low-volatility-anomaly) show. The jumpiest shares sit at the flat end of that line, and the lottery idea is one explanation for why.

## The Ticket Paid Off One Month in Twenty

A lottery ticket loses money on average, but it sometimes pays. That held here as well. I counted every member in every month, about 150,000 cases in all, and looked at how many rose or fell more than a fifth in the month after the sort:

{% capture code_tails %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: list(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted({ticker for names in members.values() for ticker in names})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
if hasattr(returns.index, "to_timestamp"):
    returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# keep each company's returns while it was a member and in the month after
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
for key, names in members.items():
    member.loc[key, [name for name in names if name in returns.columns]] = True
returns = returns.where((member | member.shift(1, fill_value=False)).loc[month].set_axis(returns.index))

# price errors: stale prices that jump, jumps undone within a week, data splices, illiquid months, reused tickers
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# MAX: the largest daily return of each month, and the return of the month after
days = returns.notna().groupby(month).sum()
largest_day = returns.groupby(month).max()
monthly_return = ((1 + returns).groupby(month).prod() - 1).where(days > 0)


def sort_into_fifths(signal):
    """Each month-end, five equal groups of members on the signal, held with equal weights for a month."""
    fifths = {}
    for m in months:
        names = [name for name in members[m] if name in signal.columns]
        value = signal.loc[m, names][days.loc[m, names] >= 15].dropna()
        following = monthly_return.loc[m + 1, value.index]
        value, following = value[following.notna()], following[following.notna()]
        group = pd.qcut(value.rank(method="first"), 5, labels=False)
        fifths[m + 1] = following.groupby(group).mean()
    return pd.DataFrame(fifths).T

outcomes = []
for m in months:
    names = [name for name in members[m] if name in largest_day.columns]
    value = largest_day.loc[m, names][days.loc[m, names] >= 15].dropna()
    following = monthly_return.loc[m + 1, value.index]
    value, following = value[following.notna()], following[following.notna()]
    group = pd.qcut(value.rank(method="first"), 5, labels=False)
    outcomes.append(pd.DataFrame({"fifth": group, "next month": following}))
outcomes = pd.concat(outcomes)

rose_a_fifth = outcomes.groupby("fifth")["next month"].apply(lambda x: (x > 0.2).mean())
fell_a_fifth = outcomes.groupby("fifth")["next month"].apply(lambda x: (x < -0.2).mean())
rose_at_all = outcomes.groupby("fifth")["next month"].apply(lambda x: (x > 0).mean())
```
{% endcapture %}
{% include ft-chart.html id="lsk-tails" src="/assets/data/article-charts.json" label="Share of S&P 500 members that rose or fell more than 20 percent in the month after the sort, by fifth of their largest daily return, 1990 to 2025" code=code_tails mcp="For the members of the S&P 500 at each month-end from December 1989 to November 2025, sorted into five groups on their largest daily return of the month (MAX), how often did a member rise more than 20 percent, or fall more than 20 percent, in the month after the sort?" %}

**In the jumpiest fifth, 4.9% of members rose more than 20% in the month after, about seven times as often as in the calmest fifth.** They also fell more than 20% more than five times as often, 3.5% against 0.6%. Fewer of them rose at all: 55% against 58%.

That is the shape of a lottery. The chance of a big win is real and much higher than for a steady share, which is what draws the buyer in. It comes with more big losses and slightly fewer ordinary good months, and in the S&P 500 the average came out about even.

## Missing Companies Flatter the Early Years

The members of each month come from the index's dated changes, but prices are missing for many companies that left the index long ago, through failure or takeover. In December 1989 only about a third of the members have prices in the data, and the share only passed four in five at the end of 2009:

{% capture code_coverage %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: list(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted({ticker for names in members.values() for ticker in names})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
if hasattr(returns.index, "to_timestamp"):
    returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# keep each company's returns while it was a member and in the month after
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
for key, names in members.items():
    member.loc[key, [name for name in names if name in returns.columns]] = True
returns = returns.where((member | member.shift(1, fill_value=False)).loc[month].set_axis(returns.index))

# price errors: stale prices that jump, jumps undone within a week, data splices, illiquid months, reused tickers
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# MAX: the largest daily return of each month, and the return of the month after
days = returns.notna().groupby(month).sum()
largest_day = returns.groupby(month).max()
monthly_return = ((1 + returns).groupby(month).prod() - 1).where(days > 0)


def sort_into_fifths(signal):
    """Each month-end, five equal groups of members on the signal, held with equal weights for a month."""
    fifths = {}
    for m in months:
        names = [name for name in members[m] if name in signal.columns]
        value = signal.loc[m, names][days.loc[m, names] >= 15].dropna()
        following = monthly_return.loc[m + 1, value.index]
        value, following = value[following.notna()], following[following.notna()]
        group = pd.qcut(value.rank(method="first"), 5, labels=False)
        fifths[m + 1] = following.groupby(group).mean()
    return pd.DataFrame(fifths).T

# share of the members at each month-end with prices in the data
members_with_prices = pd.Series({m: (days.loc[m, [n for n in members[m] if n in days.columns]] >= 15).sum() / len(members[m]) for m in months})
```
{% endcapture %}
{% include ft-chart.html id="lsk-coverage" src="/assets/data/article-charts.json" label="Share of S&P 500 members at each month-end with daily prices in the data, 1989 to 2025" code=code_coverage mcp="Which companies were members of the S&P 500 on 31 December 1989, and which of them were no longer members by 31 December 2025?" %}

**Before 2010 the companies that survived in the data beat the market by 3 to 5 points a year in every fifth, which is why the test against market risk starts in 2010.** The missing companies include those that failed, and I would expect more of them among the jumpiest shares, so the full-period numbers may flatter the long shots. That is my reading; the data can't show it.

The thin early data also limits a check on publication. The lottery gap was smaller before the paper appeared in 2011 than after it, but the years before 2011 are also the years with thin data, so the two effects can't be told apart.

## Profitability and Momentum Explain the Gap

A gap against the market alone can come from other traits the jumpiest shares share. Eugene Fama and Kenneth French measure the best known of those as factors: size, value, profitability and investment, and next to them momentum. With all of them in the test, the gap of 2010 to 2025 falls to under 1 point a year, a difference that could simply be chance:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: list(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted({ticker for names in members.values() for ticker in names})

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
if hasattr(returns.index, "to_timestamp"):
    returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# keep each company's returns while it was a member and in the month after
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=pd.period_range("1989-12", "2025-12", freq="M"), columns=returns.columns)
for key, names in members.items():
    member.loc[key, [name for name in names if name in returns.columns]] = True
returns = returns.where((member | member.shift(1, fill_value=False)).loc[month].set_axis(returns.index))

# price errors: stale prices that jump, jumps undone within a week, data splices, illiquid months, reused tickers
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# MAX: the largest daily return of each month, and the return of the month after
days = returns.notna().groupby(month).sum()
largest_day = returns.groupby(month).max()
monthly_return = ((1 + returns).groupby(month).prod() - 1).where(days > 0)


def sort_into_fifths(signal):
    """Each month-end, five equal groups of members on the signal, held with equal weights for a month."""
    fifths = {}
    for m in months:
        names = [name for name in members[m] if name in signal.columns]
        value = signal.loc[m, names][days.loc[m, names] >= 15].dropna()
        following = monthly_return.loc[m + 1, value.index]
        value, following = value[following.notna()], following[following.notna()]
        group = pd.qcut(value.rank(method="first"), 5, labels=False)
        fifths[m + 1] = following.groupby(group).mean()
    return pd.DataFrame(fifths).T

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM", "RF"], period="monthly")
factors.index = pd.PeriodIndex(factors.index, freq="M")

# the alpha a year of the jumpiest fifth minus the calmest fifth
def gap_alpha(fifths, start, end, columns=("Mkt-RF",)):
    gap = (fifths[4] - fifths[0]).loc[start:end]
    x = np.column_stack([np.ones(len(gap)), factors.loc[gap.index, list(columns)]])
    return np.linalg.lstsq(x, gap, rcond=None)[0][0] * 12

five_largest_days = returns.groupby(month).apply(lambda x: x.apply(lambda r: r.nlargest(5).mean())).where(days >= 5)
skewness = returns.groupby(month).skew()

by_max, by_max5, by_skewness = sort_into_fifths(largest_day), sort_into_fifths(five_largest_days), sort_into_fifths(skewness)
checks = {
    "Largest day": gap_alpha(by_max, "2010", "2025"),
    "Five largest days": gap_alpha(by_max5, "2010", "2025"),
    "Skewness": gap_alpha(by_skewness, "2010", "2025"),
    "Largest day, six factors": gap_alpha(by_max, "2010", "2025", ("Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM")),
    "Before the paper, 1990 to 2010": gap_alpha(by_max, "1990", "2010"),
    "After the paper, 2011 to 2025": gap_alpha(by_max, "2011", "2025"),
}
```
{% endcapture %}
{% include ft-chart.html id="lsk-checks" src="/assets/data/article-charts.json" label="Alpha a year of the jumpiest minus the calmest fifth of S&P 500 members in four tests, 2010 to 2025" code=code_checks mcp="Get Kenneth French's monthly US market, size, value, profitability, investment and momentum factor returns and the risk-free rate from January 2010 to December 2025." %}

**Measured against those factors, the jumpiest shares were the smaller and less profitable members of the index, and those whose shares had fallen over the past year.** Profitability and momentum explain most of the gap, so MAX describes shares that a factor model already prices. Sorting on the average of the five largest days gave about the same result as the single largest day. Sorting on the skewness of daily returns, the measure the theory is about, gave almost nothing: one month of returns is a noisy guess of the skewness to come, while the largest day is what a buyer sees.

A group of jumpy shares is also costly to hold. About 61% of the highest fifth changes every month, and the returns here are before costs.

## What This Means for a Stock Screen

The basic rule stands. Shares paid more than bills, and investors were paid for market risk overall. Among the largest US companies from 1990 to 2025, the shares with the biggest one-day jumps earned about the same as the steadiest ones, 12.8% against 12.2% a year, with almost twice the volatility. For the market risk they carried, they fell about 5.6 points a year behind from 2010. Bali, Cakici and Whitelaw found more than 1% a month between tenths of US stocks, over 12 points a year, and the S&P 500 holds none of the small companies that make up most US listed shares by number.

For a screen, I would read a high MAX as a warning about risk. It points to shares that cost more in volatility and market risk than they paid back, and to a portfolio that will swing with speculative years such as 1999 and 2009. It adds little once profitability and momentum are in the model. When judging a manager, a portfolio that holds the jumpiest names should be judged on its return per unit of market risk as well as on its return.

[^barberis]: [Nicholas Barberis and Ming Huang, Stocks as Lotteries: The Implications of Probability Weighting for Security Prices, American Economic Review, 2008](https://doi.org/10.1257/aer.98.5.2066){:target="_blank"}
[^kumar]: [Alok Kumar, Who Gambles in the Stock Market?, Journal of Finance, 2009](https://doi.org/10.1111/j.1540-6261.2009.01483.x){:target="_blank"}
[^bali]: [Turan Bali, Nusret Cakici and Robert Whitelaw, Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns, Journal of Financial Economics, 2011](https://doi.org/10.1016/j.jfineco.2010.08.014){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end from December 1989 to November 2025, rebuilt from the dated index changes of FinancialModelingPrep, and the daily prices of the about 1,240 companies that were members in that time, from FinancialModelingPrep, to 31 December 2025. Kenneth French's monthly US factor returns and one-month Treasury bill rate from his data library.

**How the series is built:** each month-end the members with at least 15 daily returns that month are sorted into five equal groups on MAX, their largest daily return of the month. Each group is held with equal weights through the next month. Returns run from January 1990 to December 2025, before costs, with dividends where the price data adjusts for them.

**What I did to it:** I kept each company's returns only while it was a member and in the month after. I dropped price errors: a jump of more than 25% after three unchanged days, a jump of more than 25% undone within a week, moves above 100% or below -95%, days on which five or more members jumped by a quarter while the median member was flat (a data splice), and months with more than 30% unchanged days. Six tickers whose price history belongs to a later company with the same symbol (EP, GR, MCIC, SOV, KMG and SNT) and two single price errors are left out. The alpha is the intercept of a regression of a group's monthly return over the Treasury bill on the US market's (Mkt-RF), times 12. The gap of 2010 to 2025 has a t-value of 2.0, that of 1990 to 2025 of 1.8.

**Limits:** prices are missing for many former members before about 2010, about two-thirds of them in 1990, which lifts the returns of every group in the early years. The S&P 500 holds large companies only, and the groups are equally weighted, so smaller members count as much as the largest. The paper used all US stocks and tenths, where the gap is larger. Turnover is high, and costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: its Discovery module gives the index members on a past date and its performance module Kenneth French's factors. For a list of tickers its [maximum daily return](/projects/financetoolkit/docs/performance/maximum-daily-return) function gives MAX directly; here I take it from the cleaned daily returns. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Brian Boyer, Todd Mitton and Keith Vorkink, [Expected Idiosyncratic Skewness](https://doi.org/10.1093/rfs/hhp041){:target="_blank"} (Review of Financial Studies, 2010), which estimates the skewness to come instead of the past one. Turan Bali, Stephen Brown, Scott Murray and Yi Tang, [A Lottery-Demand-Based Explanation of the Beta Anomaly](https://doi.org/10.1017/S0022109017000928){:target="_blank"} (Journal of Financial and Quantitative Analysis, 2017), on the overlap between MAX and the low-beta anomaly.

{% include ft-charts-script.html %}
