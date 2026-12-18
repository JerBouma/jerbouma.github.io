---
title: "Does Short Interest Predict Returns? 8 Years of the S&P 500"
seo_title: "Short Interest and Stock Returns Tested on the S&P 500 Since 2018"
date: 2028-04-27 15:00:00 +0200
last_modified_at: 2028-04-27
permalink: /articles/short-interest-returns
excerpt: "From 2018 to 2025, the most shorted fifth of the S&P 500 returned 9.1% a year and the least shorted 12.0%, a gap that could be chance. Sorted on days to cover, the fewest days earned 14.0% a year and the most 7.3%."
description: "Short interest tested on S&P 500 companies from 2018 to 2025: the share of shares sold short barely separated returns, days to cover did, 14% against 7% a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Short sellers borrow shares, sell them and hope to buy them back cheaper, so a stock many of them bet against is read as a warning. Studies of the whole US market found it worked best in small stocks that are hard to borrow. I tested it on the S&P 500 over the eight years of short interest that FINRA's records cover."
key_points:
  - "In a typical month from 2018 to 2025, about 2% of the shares of a typical S&P 500 company were sold short, and about 6% in the most shorted fifth of the index."
  - "Sorted each month on the share of their shares sold short, the most shorted fifth returned 9.1% a year and the least shorted 12.0%, a gap that could simply be chance. Against its market risk it trailed by about 5 points a year, and after size, profitability and momentum by about 1 point."
  - "Sorted on days to cover, the short interest divided by the daily trading volume, the companies the short sellers would need the most days to buy back returned 7.3% a year against 14.0%, mostly from 2022 on."
cover:
  image: /assets/images/articles/short-interest-returns/cover.jpg
  alt: "Two brown bears fight off a pack of hunting dogs in an open landscape under a cloudy sky, with dogs leaping at them, biting and lying wounded on the ground."
  credit: "Bear Hunt, Paul de Vos and Jan Wildens, 1630s, Hermitage Museum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Paul_de_Vos_-_Bear_Hunt_-_WGA25325.jpg"
  position: "50% 40%"
  creator: "Paul de Vos"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In a typical month from 2018 to 2025, about 2% of the shares of a typical S&P 500 company were sold short: borrowed, sold, and waiting to be bought back. In the most shorted fifth of the index it was about 6%. Those positions are reported to FINRA twice a month, and a heavily shorted stock is read as a sign that informed investors expect it to fall.

Does short interest predict returns? In the S&P 500 it depends on how you measure it. Sorted on the share of their shares sold short, the most shorted fifth returned 9.1% a year from early 2018 to the end of 2025 and the least shorted fifth 12.0%, a gap that could simply be chance. Sorted on days to cover, the number of days of normal trading it would take the short sellers to buy their shares back, the gap was 7.3% against 14.0%, too large to be chance. That matters for anyone who screens large companies on short interest, because the usual measure says less than the one next to it.

The textbook claim is that heavily shorted stocks go on to earn less, because short sellers tend to be well informed and shorting is costly, so a lot of it signals a stock that is too expensive. Nothing here goes against that. The test is limited to the largest US companies, which the earlier studies found the hardest place for the effect, and to the eight years FINRA's records reach. It uses what an outside investor sees in the middle of each month, for the members of the S&P 500 at the time, including the companies that left the index later.

## Short Sellers Bet on a Fall, and Pay to Do It

A short seller borrows shares from an owner, sells them, and later buys them back to return them, gaining when the price has fallen. The idea that this tells you something goes back to Edward Miller. In 1977 he argued that when investors disagree and the pessimists can't easily sell short, the price reflects the optimists, so the stock is overpriced and earns less later.[^miller] Short selling costs a borrowing fee and carries the risk of a sharp rise, so the people who do it a lot usually have a reason.

Patricia Dechow, Amy Hutton, Lisa Meulbroek and Richard Sloan found what that reason often is: short sellers take positions in companies whose earnings and book values are low compared with their price, and close them as those ratios return to normal.[^dechow] Paul Asquith, Parag Pathak and Jay Ritter then tested returns from 1988 to 2002. Stocks with high short interest and few institutional owners to lend shares underperformed by about 2% a month with equal weights, but with weights by company size the gap was too small to tell from chance. For the overwhelming majority of stocks, they concluded, short selling constraints are unlikely.[^asquith]

In large companies, short positions are a small part of the shares:

{% capture code_level %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2018-01", "2025-12", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-01-01", end_date="2025-12-31", quarterly=True)

# FINRA's short interest, twice a month, with the average daily volume and the days to cover
short = toolkit.get_short_interest()
settlements = short.index.to_timestamp()

# the statements restate the shares for every later split, so the short interest goes on that basis too
split_toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-12-01")
splits = split_toolkit.get_stock_splits()
factor = pd.DataFrame(1.0, index=settlements, columns=short["Short Interest"].columns)
for (ticker, date), split in splits[splits["Split Type"] == "stock-split"].iterrows():
    if ticker in factor.columns:
        factor.loc[factor.index < pd.Timestamp(date), ticker] *= split["Numerator"] / split["Denominator"]
shorted = short["Short Interest"].set_axis(settlements) * factor
finra_volume = short["Average Daily Volume"].set_axis(settlements) * factor

# FINRA reports by the symbol of the day: keep a date only when its volume matches the price data
volume = toolkit.get_historical_data(period="daily")["Volume"]
volume.index = volume.index.to_timestamp()
own = pd.DataFrame({end: volume[(volume.index > start) & (volume.index <= end)].mean() for start, end in zip(settlements[:-1], settlements[1:])}).T
check = finra_volume / own.reindex(settlements)
match = (check >= 0.5) & (check <= 2)

# the settlement date in the middle of each month, published before the month ends
middle = settlements.day <= 20
shorted = shorted.where(match)[middle].set_axis(settlements[middle].to_period("M"))
days = short["Days to Cover"].set_axis(settlements).where(match)[middle].set_axis(settlements[middle].to_period("M"))

# the shares of the quarter before last, filed before the month-end
income = toolkit.get_income_statement()
shares = income.xs("Weighted Average Shares", level=1).T
shares.index = pd.PeriodIndex(shares.index.astype(str), freq="Q")
shares = shares.reindex([month.asfreq("Q") - 2 for month in shorted.index]).set_axis(shorted.index)
ratio = (shorted / shares.reindex(columns=shorted.columns)).astype(float)

levels = ratio.stack().rename("Ratio").to_frame()
levels.index.names = ["Month", "Ticker"]
levels = levels[[ticker in members[month] for month, ticker in levels.index]]
levels["Fifth"] = levels.groupby(level="Month")["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))

typical = levels.groupby(level="Month")["Ratio"].median()
most_shorted = levels[levels["Fifth"] == 4].groupby(level="Month")["Ratio"].mean()
```
{% endcapture %}
{% include ft-chart.html id="shi-level" src="/assets/data/article-charts.json" label="Short interest as a share of the shares of S&P 500 companies, typical member and most shorted fifth, 2018 to 2025" code=code_level mcp="For the S&P 500 members at each month-end from January 2018 to December 2025, including companies that left the index later, take the short interest from FINRA at the settlement date in the middle of each month, divide it by the weighted average shares of the quarter before last, and give per month the median across the members and the average of the most shorted fifth." %}

**In a typical month the short sellers held about 2% of a typical member's shares, and about 6% in the most shorted fifth.** The typical share fell from 2.3% at the start of 2018 to its lowest, 1.5%, at the end of 2021, after two years of rising prices, and rose again to 2.7% by December 2025.

## The Most Shorted Fifth Earned Less, but Not Clearly

The simplest test sorts the members each month on the share of their shares sold short, using the figure from the middle of the month, which FINRA publishes before the month ends. Each fifth is held with equal weights over the next month and then rebuilt. The least shorted pulled ahead slowly, with a large swing for the most shorted around 2020:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2018-01", "2025-12", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-01-01", end_date="2025-12-31", quarterly=True)

# FINRA's short interest, twice a month, with the average daily volume and the days to cover
short = toolkit.get_short_interest()
settlements = short.index.to_timestamp()

# the statements restate the shares for every later split, so the short interest goes on that basis too
split_toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-12-01")
splits = split_toolkit.get_stock_splits()
factor = pd.DataFrame(1.0, index=settlements, columns=short["Short Interest"].columns)
for (ticker, date), split in splits[splits["Split Type"] == "stock-split"].iterrows():
    if ticker in factor.columns:
        factor.loc[factor.index < pd.Timestamp(date), ticker] *= split["Numerator"] / split["Denominator"]
shorted = short["Short Interest"].set_axis(settlements) * factor
finra_volume = short["Average Daily Volume"].set_axis(settlements) * factor

# FINRA reports by the symbol of the day: keep a date only when its volume matches the price data
volume = toolkit.get_historical_data(period="daily")["Volume"]
volume.index = volume.index.to_timestamp()
own = pd.DataFrame({end: volume[(volume.index > start) & (volume.index <= end)].mean() for start, end in zip(settlements[:-1], settlements[1:])}).T
check = finra_volume / own.reindex(settlements)
match = (check >= 0.5) & (check <= 2)

# the settlement date in the middle of each month, published before the month ends
middle = settlements.day <= 20
shorted = shorted.where(match)[middle].set_axis(settlements[middle].to_period("M"))
days = short["Days to Cover"].set_axis(settlements).where(match)[middle].set_axis(settlements[middle].to_period("M"))

# the shares of the quarter before last, filed before the month-end
income = toolkit.get_income_statement()
shares = income.xs("Weighted Average Shares", level=1).T
shares.index = pd.PeriodIndex(shares.index.astype(str), freq="Q")
shares = shares.reindex([month.asfreq("Q") - 2 for month in shorted.index]).set_axis(shorted.index)
ratio = (shorted / shares.reindex(columns=shorted.columns)).astype(float)

# the return of each company over the next month, dividends included
prices = toolkit.get_historical_data(period="monthly")["Adj Close"]
following = prices.pct_change(fill_method=None).shift(-1)
following.index = following.index.asfreq("M")

panel = pd.concat({"Ratio": ratio.stack(), "Days": days.stack(), "Next": following.reindex(ratio.index).stack()}, axis=1)
panel.index.names = ["Month", "Ticker"]
panel = panel.dropna(subset=["Ratio", "Next"])
panel = panel[[ticker in members[month] for month, ticker in panel.index]]
panel["Fifth"] = panel.groupby(level="Month")["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
returns = panel.groupby(["Month", "Fifth"])["Next"].mean().unstack()

# fifths on the share of the shares sold short, equal-weighted, rebuilt every month
everyone = panel.groupby(level="Month")["Next"].mean()
growth = (1 + returns).cumprod()
per_year = growth.iloc[-1] ** (12 / len(returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="shi-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the most and least shorted fifths of the S&P 500, rebuilt every month, 2018 to 2025" code=code_growth mcp="For the S&P 500 members at each month-end from January 2018 to December 2025, including companies that left the index later, sort the companies each month into fifths on mid-month short interest as a share of their shares, hold each fifth with equal weights over the next month with dividends, and give the growth of 1 dollar and the return per year of every fifth and of all members." %}

**From early 2018 to the end of 2025, the most shorted fifth returned 9.1% a year and the least shorted fifth 12.0%, a gap that could simply be chance.** The most shorted fifth also swung far more. Its volatility, which measures how much the return moves around its average, was about 23% a year, against 16% for the least shorted.

The 25 most shorted members of each month did worse still, with 4.1% a year, but they swung so much that this too could be chance. Next to that, the least shorted fifth earned about 2 points a year more than the average member.

## Days to Cover Separated the Returns

A short position of 5% of the shares means something else in a stock that trades heavily than in one that hardly trades. Harrison Hong, Frank Li, Sophie Ni, José Scheinkman and Philip Yan argued that the better measure is days to cover: the short interest divided by the average daily volume. Shorting costs less in a heavily traded stock, so a large position there can stand for a small doubt. Dividing by the trading volume adjusts for that, and in their tests it predicted poor returns better than the share sold short.[^hong] FINRA reports it together with the short interest.

Sorted on days to cover, the returns lined up from the fewest days to the most:

{% capture code_cover %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2018-01", "2025-12", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-01-01", end_date="2025-12-31", quarterly=True)

# FINRA's short interest, twice a month, with the average daily volume and the days to cover
short = toolkit.get_short_interest()
settlements = short.index.to_timestamp()

# the statements restate the shares for every later split, so the short interest goes on that basis too
split_toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-12-01")
splits = split_toolkit.get_stock_splits()
factor = pd.DataFrame(1.0, index=settlements, columns=short["Short Interest"].columns)
for (ticker, date), split in splits[splits["Split Type"] == "stock-split"].iterrows():
    if ticker in factor.columns:
        factor.loc[factor.index < pd.Timestamp(date), ticker] *= split["Numerator"] / split["Denominator"]
shorted = short["Short Interest"].set_axis(settlements) * factor
finra_volume = short["Average Daily Volume"].set_axis(settlements) * factor

# FINRA reports by the symbol of the day: keep a date only when its volume matches the price data
volume = toolkit.get_historical_data(period="daily")["Volume"]
volume.index = volume.index.to_timestamp()
own = pd.DataFrame({end: volume[(volume.index > start) & (volume.index <= end)].mean() for start, end in zip(settlements[:-1], settlements[1:])}).T
check = finra_volume / own.reindex(settlements)
match = (check >= 0.5) & (check <= 2)

# the settlement date in the middle of each month, published before the month ends
middle = settlements.day <= 20
shorted = shorted.where(match)[middle].set_axis(settlements[middle].to_period("M"))
days = short["Days to Cover"].set_axis(settlements).where(match)[middle].set_axis(settlements[middle].to_period("M"))

# the shares of the quarter before last, filed before the month-end
income = toolkit.get_income_statement()
shares = income.xs("Weighted Average Shares", level=1).T
shares.index = pd.PeriodIndex(shares.index.astype(str), freq="Q")
shares = shares.reindex([month.asfreq("Q") - 2 for month in shorted.index]).set_axis(shorted.index)
ratio = (shorted / shares.reindex(columns=shorted.columns)).astype(float)

# the return of each company over the next month, dividends included
prices = toolkit.get_historical_data(period="monthly")["Adj Close"]
following = prices.pct_change(fill_method=None).shift(-1)
following.index = following.index.asfreq("M")

panel = pd.concat({"Ratio": ratio.stack(), "Days": days.stack(), "Next": following.reindex(ratio.index).stack()}, axis=1)
panel.index.names = ["Month", "Ticker"]
panel = panel.dropna(subset=["Ratio", "Next"])
panel = panel[[ticker in members[month] for month, ticker in panel.index]]
panel["Fifth"] = panel.groupby(level="Month")["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
returns = panel.groupby(["Month", "Fifth"])["Next"].mean().unstack()

# fifths on days to cover, equal-weighted, rebuilt every month
cover = panel.dropna(subset=["Days"]).copy()
cover["Days fifth"] = cover.groupby(level="Month")["Days"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
by_days = cover.groupby(["Month", "Days fifth"])["Next"].mean().unstack()

per_year_days = (1 + by_days).prod() ** (12 / len(by_days)) - 1
per_year_share = (1 + returns).prod() ** (12 / len(returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="shi-cover" src="/assets/data/article-charts.json" label="Return per year of S&P 500 companies in fifths by days to cover and by share of shares sold short, 2018 to 2025" code=code_cover mcp="For the S&P 500 members at each month-end from January 2018 to December 2025, including companies that left the index later, sort the companies each month into fifths on the days to cover of the short interest in the middle of the month, and separately on short interest as a share of their shares, and give the equal-weighted return per year of each fifth over the following months." %}

**The fifth with the fewest days to cover, about one and a half days of trading, returned 14.0% a year, and the fifth with the most, about six days, 7.3%, a gap too large to be chance.** The fifth with the fewest days has little short interest against a lot of trading, close to what Ekkehart Boehmer, Zsuzsa Huszár and Bradford Jordan called the good news in short interest: in 1988 to 2005, heavily traded stocks with little short interest earned clearly more afterwards, often more than the heavily shorted ones lost.[^boehmer]

Among companies with the same share of their shares sold short, the ones with more days to cover still earned about 6 points a year less, though with fewer companies in each group that gap could be chance. The other way round, among companies with the same days to cover, the share sold short added nothing.

The gap is also not a matter of market risk. The fifth with the most days to cover moved about one for one with the market, and after adjusting for the market and the common factors of size, value, profitability, investment and momentum, about 5 points a year were left.

## Where It Misleads: The Most Shorted Fell and Rose With the Market

The usual measure has a trap of its own. The most shorted fifth carried more market risk than the rest of the index, moving about 1.2 times as much as the market. It fell further when the pandemic hit in early 2020, and in the rebound that followed it almost doubled within a year. Years like 2020 made the short sellers look wrong, and 2022, when the index fell, made them look right:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2018-01", "2025-12", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-01-01", end_date="2025-12-31", quarterly=True)

# FINRA's short interest, twice a month, with the average daily volume and the days to cover
short = toolkit.get_short_interest()
settlements = short.index.to_timestamp()

# the statements restate the shares for every later split, so the short interest goes on that basis too
split_toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2017-12-01")
splits = split_toolkit.get_stock_splits()
factor = pd.DataFrame(1.0, index=settlements, columns=short["Short Interest"].columns)
for (ticker, date), split in splits[splits["Split Type"] == "stock-split"].iterrows():
    if ticker in factor.columns:
        factor.loc[factor.index < pd.Timestamp(date), ticker] *= split["Numerator"] / split["Denominator"]
shorted = short["Short Interest"].set_axis(settlements) * factor
finra_volume = short["Average Daily Volume"].set_axis(settlements) * factor

# FINRA reports by the symbol of the day: keep a date only when its volume matches the price data
volume = toolkit.get_historical_data(period="daily")["Volume"]
volume.index = volume.index.to_timestamp()
own = pd.DataFrame({end: volume[(volume.index > start) & (volume.index <= end)].mean() for start, end in zip(settlements[:-1], settlements[1:])}).T
check = finra_volume / own.reindex(settlements)
match = (check >= 0.5) & (check <= 2)

# the settlement date in the middle of each month, published before the month ends
middle = settlements.day <= 20
shorted = shorted.where(match)[middle].set_axis(settlements[middle].to_period("M"))
days = short["Days to Cover"].set_axis(settlements).where(match)[middle].set_axis(settlements[middle].to_period("M"))

# the shares of the quarter before last, filed before the month-end
income = toolkit.get_income_statement()
shares = income.xs("Weighted Average Shares", level=1).T
shares.index = pd.PeriodIndex(shares.index.astype(str), freq="Q")
shares = shares.reindex([month.asfreq("Q") - 2 for month in shorted.index]).set_axis(shorted.index)
ratio = (shorted / shares.reindex(columns=shorted.columns)).astype(float)

# the return of each company over the next month, dividends included
prices = toolkit.get_historical_data(period="monthly")["Adj Close"]
following = prices.pct_change(fill_method=None).shift(-1)
following.index = following.index.asfreq("M")

panel = pd.concat({"Ratio": ratio.stack(), "Days": days.stack(), "Next": following.reindex(ratio.index).stack()}, axis=1)
panel.index.names = ["Month", "Ticker"]
panel = panel.dropna(subset=["Ratio", "Next"])
panel = panel[[ticker in members[month] for month, ticker in panel.index]]
panel["Fifth"] = panel.groupby(level="Month")["Ratio"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
returns = panel.groupby(["Month", "Fifth"])["Next"].mean().unstack()

# calendar years of the month in which each return was earned
earned = returns.set_axis(returns.index + 1)
yearly = (1 + earned).groupby(earned.index.year).prod() - 1
everyone = panel.groupby(level="Month")["Next"].mean()
everyone = everyone.set_axis(everyone.index + 1)
yearly["All members"] = (1 + everyone).groupby(everyone.index.year).prod() - 1

# what is left of the gap after the market and after the common factors
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM", "RF"], period="monthly")
factors = factors.reindex(earned.index)
gap = earned[4] - earned[0]
for columns in (["Mkt-RF"], ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]):
    X = np.column_stack([np.ones(len(gap)), factors[columns]])
    left_per_year = np.linalg.lstsq(X, gap, rcond=None)[0][0] * 12
```
{% endcapture %}
{% include ft-chart.html id="shi-years" src="/assets/data/article-charts.json" label="Return of the most and least shorted fifths and all members of the S&P 500 by calendar year, 2018 to 2025" code=code_years mcp="For the S&P 500 members at each month-end from January 2018 to December 2025, including companies that left the index later, sort the companies each month into fifths on mid-month short interest as a share of their shares, give the equal-weighted return of the most and least shorted fifth in each calendar year, and how much of the gap is left after the market factor and after the Fama-French five factors and momentum." %}

**Measured against its market risk, the most shorted fifth fell further behind, by about 5 points a year, but after the common factors of size, profitability and momentum about 1 point was left.** The most shorted members were the smaller, less profitable companies of the index whose shares had already been falling, and those traits explain most of the gap. At first sight, a group with more market risk that earned less looks like the opposite of the rule that more risk is paid with more return. It doesn't overturn it. That rule is about long periods, eight years are far too short to test it, and the shortfall came from the kind of company being shorted rather than from its market risk.

The sensitivity check splits the eight years in two. From 2018 to 2021, the companies with the most days to cover trailed those with the fewest by about 3 points a year, a gap that could be chance. From 2022 to 2025 they trailed by almost 10 points. The result rests heavily on the second half, the years in which interest rates rose sharply and the index fell before recovering.

Next to that, the returns are before costs. A long-only investor can only avoid the stocks with the most days to cover. Selling them short means paying the borrowing fee, which is highest for the stocks that are hardest to borrow, and the fifth changed by about a quarter of its members each month.

## What This Means for a Short Interest Screen

In large US companies, the share of the shares sold short did not clearly separate returns from 2018 to 2025. The most shorted fifth earned less, but the gap could be chance, and after adjusting for size, profitability and momentum little of it was left: it came from the kind of company that gets shorted, smaller, less profitable and already falling. Days to cover did separate returns: the companies the short sellers would need the most days to buy back earned about 7 points a year less than those they could leave in a day or two, also after market risk and the common factors.

For a professional, that means looking at days to cover next to the share sold short. A company with many days to cover is one where informed investors hold a large position for what trades in it, and in the S&P 500 that was a better warning than a large position alone. A high share sold short in a heavily traded stock says more about the kind of company it is: smaller and less profitable within the index, with shares that had been falling.

Eight years is a short test, and most of the gap came in the four years from 2022. The number to watch is days to cover in the highest fifth of the index, about six days for the typical company in it, read as a reason to look closer at a company. On its own it says nothing about what the shares are worth.

[^miller]: [Miller (1977), Risk, Uncertainty, and Divergence of Opinion, Journal of Finance 32(4)](https://doi.org/10.1111/j.1540-6261.1977.tb03317.x){:target="_blank"}
[^dechow]: [Dechow, Hutton, Meulbroek and Sloan (2001), Short-Sellers, Fundamental Analysis, and Stock Returns, Journal of Financial Economics 61(1)](https://doi.org/10.1016/S0304-405X(01)00056-3){:target="_blank"}
[^asquith]: [Asquith, Pathak and Ritter (2005), Short Interest, Institutional Ownership, and Stock Returns, Journal of Financial Economics 78(2)](https://doi.org/10.1016/j.jfineco.2005.01.001){:target="_blank"}
[^boehmer]: [Boehmer, Huszár and Jordan (2010), The Good News in Short Interest, Journal of Financial Economics 96(1)](https://doi.org/10.1016/j.jfineco.2009.12.002){:target="_blank"}
[^hong]: [Hong, Li, Ni, Scheinkman and Yan (2015), Days to Cover and Stock Returns, NBER Working Paper 21166](https://doi.org/10.3386/w21166){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from January 2018 to December 2025 come from the dated index changes published by FinancialModelingPrep, as do their quarterly income statements, splits and daily prices and volumes, adjusted for splits and dividends. The short interest, the average daily volume and the days to cover come from FINRA, which collects them from its member firms under Rule 4560 for the settlement dates in the middle and at the end of each month. Its records in the data start at the end of 2017. Data to 31 December 2025.

**How the series is built.** A company counts in a month when it was a member at the month-end and the data holds its short interest and shares: from 449 to 497 companies a month. The share sold short is the short interest at the settlement date in the middle of the month divided by the weighted average number of shares in the income statement of the quarter before last, so both are public at the month-end. Days to cover is FINRA's own figure.

**What I did to it.** The statements restate the number of shares for every later split, so the short interest is put on the same basis with the split history. FINRA reports by the symbol in use on the settlement date, and the members carry the symbol they have at the end of the data, so a renamed company can pick up another security's figures. A settlement date therefore counts only when FINRA's average daily volume is within a factor of two of the volume in the price data over the same days, which removes about 1% of them. The fifths are equal-weighted, held over the month after the sort and rebuilt each month, and a company that leaves the data while held keeps its last price. I removed daily price errors the same way as in [the post-earnings drift test](/articles/post-earnings-announcement-drift). The adjustment for market risk and the common factors is a regression of the monthly gap on the Fama-French five factors and momentum. Whether a gap could be chance is judged with its t-value over the 95 months, given in the chart notes.

**Limits.** Eight years is a short sample: a gap of a few points a year needs far longer to be told apart from chance. The test covers large US companies before costs, without the borrowing fees a short seller pays or the institutional ownership that Asquith, Pathak and Ritter used to find the stocks where shorting is constrained.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the short interest from FINRA, the statements, splits and prices, and the factor returns. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Asquith, P., Pathak, P. A., and Ritter, J. R. (2005). [Short Interest, Institutional Ownership, and Stock Returns](https://doi.org/10.1016/j.jfineco.2005.01.001){:target="_blank"}. Journal of Financial Economics, 78(2), 243-276.
- Hong, H., Li, W., Ni, S. X., Scheinkman, J. A., and Yan, P. (2015). [Days to Cover and Stock Returns](https://doi.org/10.3386/w21166){:target="_blank"}. NBER Working Paper 21166.

{% include ft-charts-script.html %}
