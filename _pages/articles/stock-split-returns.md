---
title: "Do Stock Splits Lift Returns? 35 Years of the S&P 500"
seo_title: "Stock Splits and Returns Tested on the S&P 500 Since 1991"
date: 2028-05-04 15:00:00 +0200
last_modified_at: 2028-05-04
permalink: /articles/stock-split-returns
excerpt: "From 1991 to 2025, S&P 500 companies that split their shares had beaten the average member by about 19 points in the year before. In the year after, they trailed it by about 1 point, a gap that could be chance."
description: "Stock splits tested on 626 S&P 500 splits from 1991 to 2025: the gain came in the year before the split, and in the year after splitting stocks earned what the index did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A stock split gives shareholders more shares at a lower price and leaves the company exactly as it was. Some studies still found that splitting stocks went on to beat the market for years. I tested that on 35 years of splits in the S&P 500."
key_points:
  - "Members of the S&P 500 split their shares 626 times from 1991 to 2025, 66 times in 1997 alone and fewer than ten times a year in the 2010s."
  - "In the year before its split, the typical splitting company beat the average member of the index by about 19 percentage points."
  - "In the year after, splitting companies trailed the average member by 1.4 points and companies with a similar run-up by 0.9 points, gaps that could simply be chance. Without the splits of 1999 and 2000 there was no gap at all."
cover:
  image: /assets/images/articles/stock-split-returns/cover.jpg
  alt: "A still life on a white tablecloth: a round pie with a wedge cut out and a spoon in it, a slice on a pewter plate beside a knife, a cut loaf of bread, butter, walnuts, olives and tall glasses of wine."
  credit: "A Still-life with Bread, Cheese and a cut Pie, Floris van Schooten, first half of the 17th century, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Floris_van_Schooten_-_A_Still-life_with_Bread,_Cheese_and_a_cut_Pie.jpg"
  position: "50% 55%"
  creator: "Floris van Schooten"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 2024 Nvidia split each of its shares into ten. A shareholder with one share worth about $1,200 woke up with ten shares worth about $120 each, and the company was worth exactly as much as the day before. Nothing about its business had changed. Even so, a split is followed closely, because a company tends to do it after its shares have risen a lot and when its board expects them to keep rising.

Do stock splits lift returns? In the S&P 500 from 1991 to 2025, the gain came before the split and not after it. In the year before its split, the typical splitting company beat the average member of the index by about 19 percentage points. In the year after, it trailed by about 1 point, a gap that could simply be chance. That matters for anyone who reads a split as good news, because the strong run that led to it is already in the price.

The textbook view is that a split changes the number of shares and the price of each one, not the value of the company. The data agrees with that. The academic question is a narrower one: whether a split carries information about the future that the market takes time to absorb. I tested it on the 626 splits of 5-for-4 or more by members of the S&P 500 from 1991 to 2025, with returns measured from the day the split took effect, including the companies that later left the index.

## A Split Changes the Price, Not the Company

The first study of splits is also one of the best known papers in finance. In 1969, Eugene Fama, Lawrence Fisher, Michael Jensen and Richard Roll used them to see how quickly prices take in new information. Splitting companies had beaten the market in the months before the split, and on average nothing unusual happened after it.[^ffjr] Prices had already adjusted, which became an early piece of evidence for efficient markets.

David Ikenberry, Graeme Rankine and Earl Stice came to another answer in 1996. In two-for-one splits, the shares rose about 3% when the split was announced and then earned excess returns of 7.93% in the first year, and more over three years.[^ikenberry] Their reading was that managers split when they expect good results, and that the market only slowly believes them. Jinho Byun and Michael Rozeff then tested almost 13,000 splits from 1927 to 1996 with two methods and found the returns after them too small to rule out chance.[^byun]

Splits came in waves, and they followed the market up:

{% capture code_count %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# daily returns (adjusted for splits and dividends) and every split, in groups of 40 tickers
returns, splits = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    splits.append(toolkit.get_stock_splits())
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, impossible moves
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"])

# real splits of 5-for-4 or more (spin-off adjustments have odd ratios) by members, 1991 to 2025
ratio = splits["Numerator"] / splits["Denominator"]
real = (splits["Split Type"] == "stock-split") & (splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]) & (ratio >= 1.25)
splits = splits[real & splits["Date"].between("1991-01-01", "2025-12-31") & splits["Ticker"].isin(returns.columns)]
splits = splits[[ticker in members.get(date.to_period("M") - 1, set()) for ticker, date in zip(splits["Ticker"], splits["Date"])]]
# a split the prices missed shows up as a fall to 1/ratio on the day: a data error, not a return
for ticker, date, r in zip(splits["Ticker"], splits["Date"], splits["Numerator"] / splits["Denominator"]):
    i = returns.index.searchsorted(date)
    if i < len(returns) and abs(returns[ticker].iloc[i] - (1 / r - 1)) < 0.05:
        returns.iloc[i, returns.columns.get_loc(ticker)] = np.nan

# one company under two tickers (share classes): keep one
splits = splits[~splits["Ticker"].isin(["GOOGL", "GPS"])]

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)

# the number of splits per year
count = splits.groupby(splits["Date"].dt.year).size().reindex(range(1991, 2026), fill_value=0)
```
{% endcapture %}
{% include ft-chart.html id="spl-count" src="/assets/data/article-charts.json" label="Stock splits of 5-for-4 or more by S&P 500 companies per year, 1991 to 2025" code=code_count mcp="For the S&P 500 members at each month-end from 1991 to 2025, including companies that left the index later, take their stock splits and keep those of 5-for-4 or more, with a whole number of new shares for one to four old ones, made while the company was a member, and count them per year." %}

**Members of the S&P 500 split their shares 626 times from 1991 to 2025, with 66 in 1997 alone and only one in 2009.** The late 1990s, when the dot-com boom carried share prices to records, were the high point. After the financial crisis of 2008, splits became rare, at fewer than ten a year in the 2010s. Malcolm Baker, Robin Greenwood and Jeffrey Wurgler linked such waves to what investors are willing to pay for low-priced shares: when they value them more, companies supply more of them.[^baker]

## The Gains Came Before the Split

To measure what a split did for a shareholder, I compared each splitting company with the average member of the index over the same days, from a year before the split to a year after it. The difference in their cumulative returns shows how far the company pulled ahead or fell behind. A split is usually announced some weeks before it takes effect, so the reaction to the news falls inside the year before. The run-up stopped once the new shares were trading:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# daily returns (adjusted for splits and dividends) and every split, in groups of 40 tickers
returns, splits = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    splits.append(toolkit.get_stock_splits())
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, impossible moves
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"])

# real splits of 5-for-4 or more (spin-off adjustments have odd ratios) by members, 1991 to 2025
ratio = splits["Numerator"] / splits["Denominator"]
real = (splits["Split Type"] == "stock-split") & (splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]) & (ratio >= 1.25)
splits = splits[real & splits["Date"].between("1991-01-01", "2025-12-31") & splits["Ticker"].isin(returns.columns)]
splits = splits[[ticker in members.get(date.to_period("M") - 1, set()) for ticker, date in zip(splits["Ticker"], splits["Date"])]]
# a split the prices missed shows up as a fall to 1/ratio on the day: a data error, not a return
for ticker, date, r in zip(splits["Ticker"], splits["Date"], splits["Numerator"] / splits["Denominator"]):
    i = returns.index.searchsorted(date)
    if i < len(returns) and abs(returns[ticker].iloc[i] - (1 / r - 1)) < 0.05:
        returns.iloc[i, returns.columns.get_loc(ticker)] = np.nan

# one company under two tickers (share classes): keep one
splits = splits[~splits["Ticker"].isin(["GOOGL", "GPS"])]

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)

# each company's cumulative return minus that of the average member, from 250 trading days before the split to 250 after
paths = []
for ticker, date in zip(splits["Ticker"], splits["Date"]):
    i = returns.index.searchsorted(date)
    if i < 250 or i + 250 >= len(returns) or returns[ticker].iloc[i - 250 : i].notna().mean() < 0.8:
        continue
    days = slice(i - 250, i + 251)
    own = returns[ticker].iloc[days].fillna(average.iloc[days])  # a day without a price earns the average member
    paths.append(((1 + own).cumprod() - (1 + average.iloc[days]).cumprod()).to_numpy())
paths = pd.DataFrame(paths, columns=range(-250, 251))

path = pd.DataFrame({"Average split": paths.mean(), "Median split": paths.median()})
```
{% endcapture %}
{% include ft-chart.html id="spl-path" src="/assets/data/article-charts.json" label="Cumulative return of splitting S&P 500 companies minus that of the average member, a year before to a year after the split, 1991 to 2024" code=code_path mcp="For the S&P 500 members at each month-end from 1991 to 2025, including companies that left the index later, take their stock splits and keep those of 5-for-4 or more, with a whole number of new shares for one to four old ones, made while the company was a member. For each split from 1991 to 2024, compare the cumulative daily return with dividends of the company with that of the equally weighted average member, from 250 trading days before the split to 250 after it, and give the average and the median of the difference for every day." %}

**In the year before the split, the typical company beat the average member by about 19 percentage points, and almost four in five beat it.** The average was larger, more than a third, lifted by a few companies whose shares had doubled or tripled, such as Nvidia before its split of 2024. Around the day the split took effect, the shares gained about half a percent more than the index over three days, too large to be chance but small.

That run-up is what a split usually responds to. A company splits after its share price has climbed well above where it started, so the companies that split are mostly last year's winners. Half of them came from the fifth of the index with the highest return over the year before.

## After the Split, Nothing Extra

The question for an investor is what came next. Over the year after the split, splitting companies trailed the average member by about 1 point, and a little over two in five of them beat it. Because they were mostly last year's winners, I also compared each one with the members that had a similar return over the year before. That comparison removes momentum, the tendency of recent winners to keep winning for a while:

{% capture code_peers %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# daily returns (adjusted for splits and dividends) and every split, in groups of 40 tickers
returns, splits = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    splits.append(toolkit.get_stock_splits())
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, impossible moves
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"])

# real splits of 5-for-4 or more (spin-off adjustments have odd ratios) by members, 1991 to 2025
ratio = splits["Numerator"] / splits["Denominator"]
real = (splits["Split Type"] == "stock-split") & (splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]) & (ratio >= 1.25)
splits = splits[real & splits["Date"].between("1991-01-01", "2025-12-31") & splits["Ticker"].isin(returns.columns)]
splits = splits[[ticker in members.get(date.to_period("M") - 1, set()) for ticker, date in zip(splits["Ticker"], splits["Date"])]]
# a split the prices missed shows up as a fall to 1/ratio on the day: a data error, not a return
for ticker, date, r in zip(splits["Ticker"], splits["Date"], splits["Numerator"] / splits["Denominator"]):
    i = returns.index.searchsorted(date)
    if i < len(returns) and abs(returns[ticker].iloc[i] - (1 / r - 1)) < 0.05:
        returns.iloc[i, returns.columns.get_loc(ticker)] = np.nan

# one company under two tickers (share classes): keep one
splits = splits[~splits["Ticker"].isin(["GOOGL", "GPS"])]

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)

# after the split: against the members with a similar return over the year before (same fifth)
filled = returns.fillna(pd.DataFrame(np.repeat(average.to_numpy()[:, None], returns.shape[1], axis=1), index=returns.index, columns=returns.columns))
against_peers, against_average = [], []
for ticker, date in zip(splits["Ticker"], splits["Date"]):
    i = returns.index.searchsorted(date)
    if i < 250 or i + 250 >= len(returns) or returns[ticker].iloc[i - 250 : i].notna().mean() < 0.8:
        continue
    others = [t for t in members[date.to_period("M") - 1] if t in returns.columns and t != ticker and returns[t].iloc[i - 250 : i].notna().sum() >= 200]
    past = (1 + filled[others].iloc[i - 250 : i]).prod() - 1
    own_past = (1 + filled[ticker].iloc[i - 250 : i]).prod() - 1
    cut = np.percentile(past, [20, 40, 60, 80])
    peers = past.index[np.searchsorted(cut, past) == np.searchsorted(cut, own_past)]
    after = filled.iloc[i + 1 : i + 251]
    own = (1 + after[ticker]).cumprod()
    against_peers.append((own - (1 + after[peers]).cumprod().mean(axis=1)).to_numpy())
    against_average.append((own - (1 + average.iloc[i + 1 : i + 251]).cumprod()).to_numpy())

after = pd.DataFrame({"Against similar run-up": np.mean(against_peers, axis=0), "Against the average member": np.mean(against_average, axis=0)}, index=range(1, 251))
```
{% endcapture %}
{% include ft-chart.html id="spl-peers" src="/assets/data/article-charts.json" label="Cumulative return of splitting S&P 500 companies in the year after the split minus that of companies with a similar run-up and of the average member, 1991 to 2024" code=code_peers mcp="For the S&P 500 members at each month-end from 1991 to 2025, including companies that left the index later, take their stock splits and keep those of 5-for-4 or more, with a whole number of new shares for one to four old ones, made while the company was a member. For each split from 1991 to 2024, give the cumulative return with dividends over the 250 trading days after the split minus that of the members in the same fifth of returns over the 250 trading days before it, and minus that of the equally weighted average member, averaged over the splits for every day." %}

**In the year after the split, splitting companies trailed the average member by 1.4 points and the companies with a similar run-up by 0.9 points, and both gaps could simply be chance.** The 7.93% of Ikenberry, Rankine and Stice does not show up in large US companies after 1991. Holding every member that had split in the past year, rebuilt each month, gives the same verdict. From 1991 to 2025 such a portfolio returned 12.2% a year against 13.0% for the average member, and after adjusting for market risk and the common factors of size, value, profitability and momentum, what was left could also be chance.

## Where It Misleads: One Year of Splits Carries the Losses

Averages over many splits hide how much depends on when they happened. Splits bunch up after markets have risen for years, so a single bad year can decide the result:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# daily returns (adjusted for splits and dividends) and every split, in groups of 40 tickers
returns, splits = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    splits.append(toolkit.get_stock_splits())
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, impossible moves
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"])

# real splits of 5-for-4 or more (spin-off adjustments have odd ratios) by members, 1991 to 2025
ratio = splits["Numerator"] / splits["Denominator"]
real = (splits["Split Type"] == "stock-split") & (splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]) & (ratio >= 1.25)
splits = splits[real & splits["Date"].between("1991-01-01", "2025-12-31") & splits["Ticker"].isin(returns.columns)]
splits = splits[[ticker in members.get(date.to_period("M") - 1, set()) for ticker, date in zip(splits["Ticker"], splits["Date"])]]
# a split the prices missed shows up as a fall to 1/ratio on the day: a data error, not a return
for ticker, date, r in zip(splits["Ticker"], splits["Date"], splits["Numerator"] / splits["Denominator"]):
    i = returns.index.searchsorted(date)
    if i < len(returns) and abs(returns[ticker].iloc[i] - (1 / r - 1)) < 0.05:
        returns.iloc[i, returns.columns.get_loc(ticker)] = np.nan

# one company under two tickers (share classes): keep one
splits = splits[~splits["Ticker"].isin(["GOOGL", "GPS"])]

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)

# the return over the average member in the 250 trading days after each split, averaged by year of the split
rows = []
for ticker, date in zip(splits["Ticker"], splits["Date"]):
    i = returns.index.searchsorted(date)
    if i < 250 or i + 250 >= len(returns) or returns[ticker].iloc[i - 250 : i].notna().mean() < 0.8:
        continue
    days = slice(i + 1, i + 251)
    own = returns[ticker].iloc[days].fillna(average.iloc[days])
    rows.append({"Year": date.year, "After": (1 + own).prod() - (1 + average.iloc[days]).prod()})
by_year = pd.DataFrame(rows).groupby("Year")["After"].mean()
```
{% endcapture %}
{% include ft-chart.html id="spl-years" src="/assets/data/article-charts.json" label="Return of splitting S&P 500 companies in the year after the split minus that of the average member, by year of the split, 1991 to 2024" code=code_years mcp="For the S&P 500 members at each month-end from 1991 to 2025, including companies that left the index later, take their stock splits and keep those of 5-for-4 or more, with a whole number of new shares for one to four old ones, made while the company was a member. For each split from 1991 to 2024, take the return with dividends over the 250 trading days after the split minus that of the equally weighted average member, and average it by year of the split." %}

**The companies that split in 2000, at the top of the dot-com boom, trailed the average member by about 39 points in the year after, and without the splits of 1999 and 2000 the year after shows no gap at all.** Cisco, Apple and NetApp split in the spring and summer of 2000 and lost most of their value when the technology bubble burst. Those are the cases that make splits look like a warning. The 1990s before them leaned slightly the other way, at about 2 points ahead, a gap that could be chance.

The sensitivity check splits the sample at the publication of Ikenberry, Rankine and Stice in 1996. Splits from 1991 to 1996 trailed the average member by about 1 point in the year after, and splits from 1997 to 2024 by about 2 points. Neither period shows the drift they found, so this is not a pattern that faded once it was published.

The typical split also did worse than the average one. In the year after, the median splitting company trailed the average member by about 4 points, while a few large winners lifted the mean. A professional who follows split stocks should expect most of them to do a little worse than the index and a few to do much better.

## What This Means for a Split Announcement

For large US companies from 1991 to 2025, a stock split came at the end of a strong run, and the run did not carry on after it. Splitting companies had beaten the index by about 19 points in the year before, gained half a percent around the split, and then earned about what the index and comparable winners earned. That fits the textbook view. A split changes the price per share, and the market had already priced the company's good news by the time it happened.

The earlier evidence of returns after splits came from earlier decades and from the whole US market, and Byun and Rozeff found that it depends on the method used to measure it. In the S&P 500 it did not hold up, in the years before it was published or after.

For a professional, a split announcement is information about the past year, a board confident enough to cut the price per share after a strong run. On its own it is no reason to expect more. What to watch is the run-up behind it: a company that split after doubling carries the same risk as any stock that doubled, as the splits of 2000 showed.

[^ffjr]: [Fama, E. F., Fisher, L., Jensen, M. C., and Roll, R. (1969). The Adjustment of Stock Prices to New Information. International Economic Review, 10(1), 1-21](https://doi.org/10.2307/2525569){:target="_blank"}
[^ikenberry]: [Ikenberry, D. L., Rankine, G., and Stice, E. K. (1996). What Do Stock Splits Really Signal? Journal of Financial and Quantitative Analysis, 31(3), 357-375](https://doi.org/10.2307/2331396){:target="_blank"}
[^byun]: [Byun, J., and Rozeff, M. S. (2003). Long-run Performance after Stock Splits: 1927 to 1996. Journal of Finance, 58(3), 1063-1085](https://doi.org/10.1111/1540-6261.00558){:target="_blank"}
[^baker]: [Baker, M., Greenwood, R., and Wurgler, J. (2009). Catering through Nominal Share Prices. Journal of Finance, 64(6), 2559-2590](https://doi.org/10.1111/j.1540-6261.2009.01511.x){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do their splits and their daily prices, adjusted for splits and dividends. Kenneth French's Data Library gives the factor returns. Data to 31 December 2025.

**How the series is built.** A split counts when the company was a member at the end of the month before, the ratio is a whole number of new shares for one to four old ones, and it is at least 5-for-4: 626 splits from 1991 to 2025. The data also lists price adjustments for spin-offs as splits, with ratios such as 1.289, and those are left out. The event day is the first trading day on the new share basis; the announcement dates are not in the data, so the reaction to the news sits in the year before. The return windows are 250 trading days on each side, which leaves 567 splits from 1991 to 2024 with a full year after.

**What I did to it.** Each company's daily returns are compounded and the compounded return of the equally weighted average member over the same days is subtracted. A day without a price, such as after a takeover, earns the average member. The peers are the members in the same fifth of returns over the 250 days before the split. Price errors are removed: jumps of more than 25% after a week of unchanged prices or undone within a week, four split days the price history had not adjusted, and six tickers whose history belongs to a later company with the same symbol. Alphabet's two share classes and the two symbols of the Gap count once. The monthly portfolio holds, with equal weights, every member that split in the twelve months before.

**Limits.** The test covers large US companies only and measures from the split date rather than the announcement. Returns are before costs. The index membership is FinancialModelingPrep's record of the changes, which may miss some early splits: the count for the 1990s is lower than in some published tallies.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the splits, the daily prices and the factor returns. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Ikenberry, D. L., Rankine, G., and Stice, E. K. (1996). [What Do Stock Splits Really Signal?](https://doi.org/10.2307/2331396){:target="_blank"} Journal of Financial and Quantitative Analysis, 31(3), 357-375.
- Byun, J., and Rozeff, M. S. (2003). [Long-run Performance after Stock Splits: 1927 to 1996](https://doi.org/10.1111/1540-6261.00558){:target="_blank"}. Journal of Finance, 58(3), 1063-1085.
- Boehme, R. D., and Danielsen, B. R. (2007). [Stock-Split Post-Announcement Returns: Underreaction or Market Friction?](https://doi.org/10.1111/j.1540-6288.2007.00180.x){:target="_blank"} The Financial Review, 42(4), 485-506.

{% include ft-charts-script.html %}
