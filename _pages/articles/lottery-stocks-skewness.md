---
title: "Do Lottery Stocks Underperform? 36 Years of the S&P 500"
seo_title: "Lottery Stocks and Skewness: The MAX Effect in the S&P 500"
date: 2031-03-11 15:00:00 +0100
last_modified_at: 2028-03-30
permalink: /articles/lottery-stocks-skewness
excerpt: "From 1990 to 2025, the S&P 500 members with the biggest one-day jumps earned about the same as the calmest ones, while their value swung almost twice as much. For the market risk they carried, they fell behind."
description: "Lottery stocks tested on S&P 500 members from 1990 to 2025: the shares with the largest daily jump of the month earned about the same as the calmest, with almost twice the swings."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Behavioural finance says investors overpay for shares that might double, the way people overpay for lottery tickets. I sorted the members of the S&P 500 on their largest one-day jump every month from 1990 to 2025 to see what those long shots earned."
key_points:
  - "From 1990 to 2025, the S&P 500 members with the biggest one-day jumps earned about the same as the calmest members, close to 13% against 12% a year, while their value swung almost twice as much."
  - "The jumpy shares also moved more with the market, so they should have earned more. From 2010, once that market risk is taken into account, they fell about five and a half points a year behind the calmest members."
  - "The jumpy shares were mostly smaller, less profitable members whose shares had fallen over the past year. Once those traits are taken into account, the gap is gone."
cover:
  image: /assets/images/articles/lottery-stocks-skewness/cover.jpg
  alt: "Pen and wash drawing of a crowded Roman square in front of a large palace with a clock tower, where people gather below a draped balcony for a lottery draw, with a tall carved column on the right."
  credit: "The Lottery in Piazza di Montecitorio, Giovanni Paolo Panini, 1743-44, The Metropolitan Museum of Art, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_Lottery_in_Piazza_di_Montecitorio_MET_DT209219.jpg"
  position: "50% 70%"
  creator: "Giovanni Paolo Panini"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From 1990 to 2025, one dollar in the S&P 500 members with the biggest one-day jumps of the month grew to $77. The same dollar in the members with the smallest jumps grew to $63. The long shots came out ahead, because a small difference in yearly return adds up over 36 years, but their value swung almost twice as much on the way, and at their worst they lost 70%.

Do investors overpay for shares that might shoot up? Among the 500 largest US companies they did, but by less than the research suggests. The jumpiest shares earned about what the calmest did, while they carried far more risk. That matters for anyone who screens shares or judges a manager by return alone, because a portfolio full of exciting names can look fine on return and still be a poor deal for its risk.

The textbook claim that risk is rewarded holds here: shares as a whole earned more than Treasury bills. This test asks something narrower, whether within the market the shares with the most extreme upside earned more or less than the steady ones. I use the members of the S&P 500 at every month-end from 1990 to 2025, including the companies that later left the index, so large companies only.

## The Jumpiest Shares Earned No More Than the Calmest

Nicholas Barberis and Ming Huang showed in 2008 that investors who give too much weight to unlikely outcomes will pay too much for a share with a small chance of a very large gain, so that "a positively skewed security can be 'overpriced' and can earn a negative average excess return".[^barberis] Skewness measures that chance: a share with positive skewness has rare large gains and many small losses, like a lottery ticket. Alok Kumar found in 2009 that individual investors prefer such stocks, and that those stocks underperform.[^kumar]

Turan Bali, Nusret Cakici and Robert Whitelaw turned this into a simple test in 2011. Every month they sorted US stocks on MAX, their largest daily return of the month, and found that the tenth with the smallest jumps beat the tenth with the largest by more than 1% on average in the month after.[^bali] I did the same with the S&P 500 members, in fifths. In the months after the sort, the jumpiest and the calmest group earned about the same:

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

**Over 36 years the fifth with the largest daily jumps earned about the same as the calmest fifth, close to 13% against 12% a year.** Volatility, which measures how much a group's value swings from month to month, was almost twice as high for the jumpy shares. In the financial crisis of 2007 to 2009 they lost 70% of their value, the calmest fifth 44%.

So on return alone the S&P 500 shows no sign of the gap that Bali and his co-authors found. Theory doesn't promise a reward for every swing, though, because much of the swing of a single share disappears when you hold many shares together. What counts is the market risk each group carried.

## The Long Shots Won in Bubbles and Rebounds

Similar averages hide large differences along the way. Year by year, the jumpiest fifth was often far ahead of the calmest one or far behind it:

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

**In 1999, at the height of the dot-com bubble, the jumpiest fifth beat the calmest by about 40 percentage points, and in 2000, when the bubble burst, it fell more than 35 points behind.** It led by a wide margin again in the rebounds of 2003 and 2009, after the two worst bear markets, and fell behind in 2022, when rising interest rates hit the most richly valued shares.

Holding the jumpiest shares was a bet on a few years of speculation and sharp recoveries, and over 36 years those good years just about made up for the bad ones.

## For Their Market Risk, Long Shots Fell Behind

The capital asset pricing model (CAPM) says a share should earn more the more it moves with the market, and beta measures how much it does: a share with a beta of 1.3 rises or falls about 1.3% when the market moves 1%. What a group earns beyond what its beta explains is called its alpha. I start this test in 2010, the first year in which the data has prices for at least four in five members, and from then on the alpha was lower for the jumpier groups:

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

**From 2010 to 2025 the jumpiest fifth fell about five and a half points a year behind the calmest fifth, once their market risk is taken into account.** The jumpy shares moved almost twice as much with the market as the calm ones, so they should have earned clearly more, and they didn't. A gap of this size is unlikely to be chance, though only just.

The textbook still holds. Across the whole market, risk was paid, but from one share to another the reward for a higher beta has been smaller than the CAPM predicts, ever since its first tests, as the [test of the CAPM](/articles/capm-beta-test) and the [low-volatility anomaly](/articles/low-volatility-anomaly) show. The lottery idea is one explanation for why.

## The Ticket Paid Off One Month in Twenty

A lottery ticket loses money on average, but it sometimes pays. I counted every member in every month and looked at how often a share rose or fell more than a fifth in the month after the sort:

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

**In the jumpiest fifth, about one share in twenty rose more than 20% in the month after, roughly seven times as often as in the calmest fifth.** Big losses were more common as well, as the jumpy shares fell more than 20% about five times as often as the calm ones.

That is what a lottery looks like. The chance of a big win is real, which is what draws the buyer in, and it comes with more big losses.

## Missing Companies Flatter the Early Years

The members of each month come from the index's dated changes, but prices are missing for many companies that left the index long ago, through failure or takeover. At the end of 1989 only about a third of the members have prices in the data, and it took until the end of 2009 to reach four in five:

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

**Before 2010 the companies that survived in the data beat the market by 3 to 5 points a year in every fifth, which is why the test against market risk starts in 2010.** The missing companies include those that failed, and I would expect more of them among the jumpiest shares, so the numbers for the full period may flatter the long shots. That is my reading, and the data can't prove it.

## Profitability and Momentum Explain the Gap

The gap can also come from other traits that the jumpiest shares have in common. Eugene Fama and Kenneth French measure the best known of these as factors, each the extra return of one kind of share over another, such as small companies over large ones or profitable over unprofitable ones. Next to that comes momentum, the extra return of last year's winners over last year's losers. With all of them in the test, the gap of 2010 to 2025 falls to under 1 point a year, a difference that could simply be chance:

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

**The factors also show that the jumpiest shares were the smaller and less profitable members of the index, and those whose shares had fallen over the past year.** Profitability and momentum explain most of the gap. Sorting on skewness itself, the measure the theory is about, gave almost nothing, probably because one month of daily returns is a noisy guess of the skewness to come, while the largest day is what a buyer actually sees.

## What This Means for a Stock Screen

The basic rule stands, as investors were paid for market risk overall. Among the largest US companies, the shares with the biggest one-day jumps earned about the same as the steadiest ones and fell behind for the market risk they carried. Bali, Cakici and Whitelaw found a far larger gap among all US stocks, including the many small companies the S&P 500 leaves out.

For a screen, I would read a high MAX as a warning about risk. It points to shares whose returns did not make up for their market risk, and to a portfolio that will rise and fall with speculative years such as 1999. MAX adds little once profitability and momentum are in the model. Such a portfolio is also costly to hold, because most of the jumpiest names change every month. A manager who holds them should be judged on the return earned for the market risk taken, and not on return alone.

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
