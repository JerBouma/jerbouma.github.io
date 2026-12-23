---
title: "How Shares React to a Dividend Cut: 30 Years of the S&P 500"
seo_title: "Dividend Cuts and Share Prices Tested on the S&P 500 Since 1996"
date: 2031-07-15 15:00:00 +0200
last_modified_at: 2028-05-11
permalink: /articles/dividend-cut-returns
excerpt: "Among S&P 500 companies that cut their dividend, the typical one had fallen about a third behind the average company in the index in the year before. The news cost about 3% more, and after that the shares did about as well as other stocks that had fallen as far."
description: "Dividend cuts tested on the S&P 500 from 1996 to 2025: most of the fall came before the cut, the news cost about 3%, and no further slide followed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Boards hate cutting the dividend, so when they do, investors read it as bad news about the business. A well-known study from the 1990s found that shares of companies that stopped paying kept falling for a year. I tested whether that holds for cuts in the S&P 500."
key_points:
  - "Members of the S&P 500 rarely cut their dividend, and more than a third of the cuts since 1996 came in the financial crisis of 2008 and 2009."
  - "By the time the board cut, the typical company had already fallen about a third behind the average member of the index. The cut itself cost about 3% more in the days around the news."
  - "In the year after the cut, the shares did about as well as other stocks that had fallen as far, so taken together there was no further slide to trade on."
cover:
  image: /assets/images/articles/dividend-cut-returns/cover.jpg
  alt: "A painting of a sandy road curving past a row of willow trees that have been cut back to thick stumps with short new shoots, green grass on the left and a brick wall on the right."
  credit: "Road with Pruned Willows (Weg mit beschnittenen Weiden), Vincent van Gogh, 1889, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Van_Gogh_-_Weg_mit_beschnittenen_Weiden.jpeg"
  position: "50% 35%"
  creator: "Vincent van Gogh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 22 February 2023 Intel cut its quarterly dividend by about two-thirds to keep cash for investment.[^intel] Its shares fell further than the rest of the S&P 500 on the news. Most of the damage had been done before that: over the year before, Intel had already fallen more than a third behind the average company in the index.

How do shares react to a dividend cut? In the S&P 500 from 1996 to 2025 the story was mostly the same as Intel's. By the time the board cut, the typical company had already fallen about a third behind the average company in the index. The news cost about 3% more, and after that the shares did about as well as other stocks that had fallen as far. For anyone who holds a stock for its income, that means the market had usually seen the cut coming.

The textbook view is that a dividend cut is bad news. Boards are slow to change the dividend and very reluctant to lower it, so a cut tells investors that management expects lower earnings for some time. The data agrees with that. The open question is whether the market takes the news in at once or keeps marking the shares down for months afterwards. I tested it on the cuts of 10% or more by members of the S&P 500, meaning companies in the index at the time, from 1996 to 2025, including the companies that later left the index.

## Boards Cut Only When They Have To

John Lintner interviewed the managers of large American companies in the 1950s about how they set their dividends. They had in mind a share of earnings that they wanted to pay out over the long run, moved towards it slowly and raised the dividend only when they were sure they would not have to lower it again. Because of that, cuts are rare and investors notice them. In 1972 Richard Pettit was one of the first to measure how share prices respond to dividend announcements.[^pettit]

The cuts came in waves, and two of them stand out:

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

# daily returns (adjusted for splits and dividends), every dividend with its declaration date and every split
returns, dividends, splits = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    dividends.append(toolkit.get_dividend_calendar())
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

dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex", "Adj Dividend", "Dividend", "Yield", "Record Date", "Payment Date", "Declaration Date"]
dividends["Ex"] = pd.PeriodIndex(dividends["Ex"]).to_timestamp() if isinstance(dividends["Ex"].dtype, pd.PeriodDtype) else pd.to_datetime(dividends["Ex"])
dividends["Declared"] = pd.to_datetime(dividends["Declaration Date"], errors="coerce")
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"].astype(str))
spin_offs = splits[~((splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]))]  # price adjustments for spin-offs

# every regular dividend against the one before it, at the company's usual interval
announced = {("PFE", 2009): "2009-01-26", ("GE", 2009): "2009-02-27", ("KMI", 2016): "2015-12-08"}  # days the declaration date misses
rows = []
for ticker, g in dividends[dividends["Adj Dividend"] > 0].groupby("Ticker"):
    if ticker not in returns.columns:
        continue
    g = g.groupby("Ex", as_index=False).agg({"Adj Dividend": "sum", "Dividend": "sum", "Declared": "min"})
    ex, adj, raw, declared = g["Ex"].tolist(), g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Declared"].tolist()
    spins = spin_offs.loc[spin_offs["Ticker"] == ticker, "Date"]
    for k in range(3, len(g)):
        gap = np.median([(ex[m] - ex[m - 1]).days for m in range(max(1, k - 4), k)])
        if not (40 <= gap <= 200 and 0.6 * gap <= (ex[k] - ex[k - 1]).days <= 1.6 * gap):
            continue
        if adj[k - 1] > 1.5 * np.median(adj[max(0, k - 5) : k - 1]):  # the one before was a special dividend
            continue
        history = np.abs(np.diff(adj[max(0, k - 6) : k]) / adj[max(0, k - 6) : k - 1])
        if k + 1 < len(g):
            following = adj[k + 1] / adj[k - 1] - 1 if (ex[k + 1] - ex[k]).days <= 1.6 * gap + 30 else -1.0
        else:
            following = -1.0 if ex[k] < pd.Timestamp("2025-07-01") else np.nan
        date = declared[k]
        year = date.year if pd.notna(date) else ex[k].year
        change = adj[k] / adj[k - 1] - 1
        if (ticker, year) in announced and change <= -0.1:
            date = pd.Timestamp(announced[(ticker, year)])
        rows.append({
            "Ticker": ticker, "Date": date, "Change": change, "Raw change": raw[k] / raw[k - 1] - 1, "Following": following,
            "Variable": (history > 0.1).sum() >= 3,  # a dividend that moves with profits every quarter
            "Spin-off": bool(len(spins)) and (spins - ex[k - 1]).abs().min().days < 250,
        })
changes = pd.DataFrame(rows)
changes = changes[changes["Date"].notna() & changes["Date"].between("1996-01-01", "2025-12-31") & ~changes["Variable"] & ~changes["Spin-off"]]
changes = changes[[t in members.get(d.to_period("M") - 1, set()) for t, d in zip(changes["Ticker"], changes["Date"])]]
cut = (changes["Change"] <= -0.1) & (changes["Raw change"] <= -0.1) & ~(changes["Following"] > -0.05)
changes["Type"] = np.select([cut, changes["Change"] >= 0.1, changes["Change"].abs() < 0.005], ["Cut", "Raise", "Unchanged"], "Other")
cuts = changes[changes["Type"] == "Cut"].sort_values("Date")

# the number of cuts per year
count = cuts.groupby(cuts["Date"].dt.year).size().reindex(range(1996, 2026), fill_value=0)
```
{% endcapture %}
{% include ft-chart.html id="dvc-count" src="/assets/data/article-charts.json" label="Dividend cuts of 10 percent or more by S&P 500 companies per year, 1996 to 2025" code=code_count mcp="For the S&P 500 members at each month-end from 1996 to 2025, including companies that left the index later, take their dividends with the declaration dates and count per year the regular dividends that were at least 10 percent below the one before, paid at the usual interval and followed by another lower dividend, declared while the company was a member. Leave out variable dividends and dividends changed by a spin-off." %}

**Cuts were rare, and more than a third of them came in the financial crisis of 2008 and 2009.** Banks such as Bank of America, Citigroup and Wells Fargo cut their dividends to a few cents to keep capital, and industrial companies such as General Electric followed. The second wave came in 2020, while the pandemic closed shops and grounded planes. In most years before 2008, fewer than five members cut.

Companies that stopped paying altogether, such as Boeing, Ford and Disney in the spring of 2020, are not in these counts. When a company stops paying, the data has no new dividend and so no date for the announcement, which means those cases can't be measured the same way.

## Most of the Fall Came Before the Cut

To see what a cut did to a shareholder, I compared each cutting company with the average member of the index over the same days, from a year before the board declared the lower dividend to a week after. The decline started long before the announcement:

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

# daily returns (adjusted for splits and dividends), every dividend with its declaration date and every split
returns, dividends, splits = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    dividends.append(toolkit.get_dividend_calendar())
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

dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex", "Adj Dividend", "Dividend", "Yield", "Record Date", "Payment Date", "Declaration Date"]
dividends["Ex"] = pd.PeriodIndex(dividends["Ex"]).to_timestamp() if isinstance(dividends["Ex"].dtype, pd.PeriodDtype) else pd.to_datetime(dividends["Ex"])
dividends["Declared"] = pd.to_datetime(dividends["Declaration Date"], errors="coerce")
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"].astype(str))
spin_offs = splits[~((splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]))]  # price adjustments for spin-offs

# every regular dividend against the one before it, at the company's usual interval
announced = {("PFE", 2009): "2009-01-26", ("GE", 2009): "2009-02-27", ("KMI", 2016): "2015-12-08"}  # days the declaration date misses
rows = []
for ticker, g in dividends[dividends["Adj Dividend"] > 0].groupby("Ticker"):
    if ticker not in returns.columns:
        continue
    g = g.groupby("Ex", as_index=False).agg({"Adj Dividend": "sum", "Dividend": "sum", "Declared": "min"})
    ex, adj, raw, declared = g["Ex"].tolist(), g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Declared"].tolist()
    spins = spin_offs.loc[spin_offs["Ticker"] == ticker, "Date"]
    for k in range(3, len(g)):
        gap = np.median([(ex[m] - ex[m - 1]).days for m in range(max(1, k - 4), k)])
        if not (40 <= gap <= 200 and 0.6 * gap <= (ex[k] - ex[k - 1]).days <= 1.6 * gap):
            continue
        if adj[k - 1] > 1.5 * np.median(adj[max(0, k - 5) : k - 1]):  # the one before was a special dividend
            continue
        history = np.abs(np.diff(adj[max(0, k - 6) : k]) / adj[max(0, k - 6) : k - 1])
        if k + 1 < len(g):
            following = adj[k + 1] / adj[k - 1] - 1 if (ex[k + 1] - ex[k]).days <= 1.6 * gap + 30 else -1.0
        else:
            following = -1.0 if ex[k] < pd.Timestamp("2025-07-01") else np.nan
        date = declared[k]
        year = date.year if pd.notna(date) else ex[k].year
        change = adj[k] / adj[k - 1] - 1
        if (ticker, year) in announced and change <= -0.1:
            date = pd.Timestamp(announced[(ticker, year)])
        rows.append({
            "Ticker": ticker, "Date": date, "Change": change, "Raw change": raw[k] / raw[k - 1] - 1, "Following": following,
            "Variable": (history > 0.1).sum() >= 3,  # a dividend that moves with profits every quarter
            "Spin-off": bool(len(spins)) and (spins - ex[k - 1]).abs().min().days < 250,
        })
changes = pd.DataFrame(rows)
changes = changes[changes["Date"].notna() & changes["Date"].between("1996-01-01", "2025-12-31") & ~changes["Variable"] & ~changes["Spin-off"]]
changes = changes[[t in members.get(d.to_period("M") - 1, set()) for t, d in zip(changes["Ticker"], changes["Date"])]]
cut = (changes["Change"] <= -0.1) & (changes["Raw change"] <= -0.1) & ~(changes["Following"] > -0.05)
changes["Type"] = np.select([cut, changes["Change"] >= 0.1, changes["Change"].abs() < 0.005], ["Cut", "Raise", "Unchanged"], "Other")
cuts = changes[changes["Type"] == "Cut"].sort_values("Date")

# one cut per company in twelve months
episodes, last = [], {}
for ticker, date in zip(cuts["Ticker"], cuts["Date"]):
    if ticker in last and (date - last[ticker]).days < 365:
        continue
    last[ticker] = date
    episodes.append((ticker, date))

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)
growth = (1 + average).cumprod().to_numpy()
filled = returns.apply(lambda column: column.fillna(average))  # a day without a price earns the average member

# the company's growth of wealth over that of the average member, from 250 trading days before the declaration to 5 after
paths, reactions = [], []
for ticker, date in episodes:
    i = returns.index.searchsorted(date)
    if i < 252 or i + 6 > len(returns) or returns[ticker].iloc[i - 250 : i].notna().mean() < 0.8:
        continue
    own = (1 + filled[ticker].iloc[i - 250 : i + 6]).cumprod().to_numpy()
    paths.append(own / (growth[i - 250 : i + 6] / growth[i - 251]) - 1)
    reactions.append((1 + filled[ticker].iloc[i - 1 : i + 2]).prod() - growth[i + 1] / growth[i - 2])
paths = pd.DataFrame(paths, columns=range(-250, 6))
path = pd.DataFrame({"Average cut": paths.mean(), "Median cut": paths.median()})

# the three days around the declaration against the average member: cuts, raises of 10% or more, unchanged dividends
def reaction(ticker, date):
    i = returns.index.searchsorted(date)
    window = returns[ticker].iloc[i - 1 : i + 2]
    return np.nan if i < 2 or i + 2 >= len(returns) or window.isna().any() else (1 + window).prod() - growth[i + 1] / growth[i - 2]

three_days = pd.Series({
    "Cut": np.mean(reactions),
    "Raise": np.nanmean([reaction(t, d) for t, d in zip(changes.loc[changes["Type"] == "Raise", "Ticker"], changes.loc[changes["Type"] == "Raise", "Date"])]),
    "Unchanged": np.nanmean([reaction(t, d) for t, d in zip(changes.loc[changes["Type"] == "Unchanged", "Ticker"], changes.loc[changes["Type"] == "Unchanged", "Date"])]),
})
```
{% endcapture %}
{% include ft-chart.html id="dvc-path" src="/assets/data/article-charts.json" label="Share price of S&P 500 companies that cut their dividend against the average member, a year before to a week after the cut, 1996 to 2025" code=code_path mcp="For the S&P 500 members at each month-end from 1996 to 2025, including companies that left the index later, find the dividend cuts of 10 percent or more declared while the company was a member, one per company in twelve months. For each cut, divide the cumulative daily return with dividends of the company by that of the equally weighted average member, from 250 trading days before the declaration date to 5 days after it, and give the average and the median for every day." %}

**Over the year before the cut, the typical company fell about a third behind the average member.** Almost two in three cutting companies were among the worst fifth of the index over that year. Whatever was going wrong in the business, investors had seen much of it well before the board acted.

The announcement still moved the price. In the three days around it, cutting companies did about 3% worse than the average member, which is too large to be chance. A raise of the dividend moved the price far less. That fits Lintner's managers, who raised the dividend when they were confident and cut it only when there was no other way.

## After the Cut, No Further Slide

Roni Michaely, Richard Thaler and Kent Womack found in 1995 that the shares of companies that stopped their dividend kept falling for a year after the announcement, a slow slide larger than [the one that follows earnings surprises](/articles/post-earnings-announcement-drift).[^mtw] If that held for cuts in large companies, a cut would be a reason to sell even after the first fall.

Cutting companies were mostly the losers of the year before, and such stocks behave differently from the average stock for a while. So I compared each one with the members that had fallen about as far over the year before, starting two days after the cut was declared:

{% capture code_after %}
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

# daily returns (adjusted for splits and dividends), every dividend with its declaration date and every split
returns, dividends, splits = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    dividends.append(toolkit.get_dividend_calendar())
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

dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex", "Adj Dividend", "Dividend", "Yield", "Record Date", "Payment Date", "Declaration Date"]
dividends["Ex"] = pd.PeriodIndex(dividends["Ex"]).to_timestamp() if isinstance(dividends["Ex"].dtype, pd.PeriodDtype) else pd.to_datetime(dividends["Ex"])
dividends["Declared"] = pd.to_datetime(dividends["Declaration Date"], errors="coerce")
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"].astype(str))
spin_offs = splits[~((splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]))]  # price adjustments for spin-offs

# every regular dividend against the one before it, at the company's usual interval
announced = {("PFE", 2009): "2009-01-26", ("GE", 2009): "2009-02-27", ("KMI", 2016): "2015-12-08"}  # days the declaration date misses
rows = []
for ticker, g in dividends[dividends["Adj Dividend"] > 0].groupby("Ticker"):
    if ticker not in returns.columns:
        continue
    g = g.groupby("Ex", as_index=False).agg({"Adj Dividend": "sum", "Dividend": "sum", "Declared": "min"})
    ex, adj, raw, declared = g["Ex"].tolist(), g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Declared"].tolist()
    spins = spin_offs.loc[spin_offs["Ticker"] == ticker, "Date"]
    for k in range(3, len(g)):
        gap = np.median([(ex[m] - ex[m - 1]).days for m in range(max(1, k - 4), k)])
        if not (40 <= gap <= 200 and 0.6 * gap <= (ex[k] - ex[k - 1]).days <= 1.6 * gap):
            continue
        if adj[k - 1] > 1.5 * np.median(adj[max(0, k - 5) : k - 1]):  # the one before was a special dividend
            continue
        history = np.abs(np.diff(adj[max(0, k - 6) : k]) / adj[max(0, k - 6) : k - 1])
        if k + 1 < len(g):
            following = adj[k + 1] / adj[k - 1] - 1 if (ex[k + 1] - ex[k]).days <= 1.6 * gap + 30 else -1.0
        else:
            following = -1.0 if ex[k] < pd.Timestamp("2025-07-01") else np.nan
        date = declared[k]
        year = date.year if pd.notna(date) else ex[k].year
        change = adj[k] / adj[k - 1] - 1
        if (ticker, year) in announced and change <= -0.1:
            date = pd.Timestamp(announced[(ticker, year)])
        rows.append({
            "Ticker": ticker, "Date": date, "Change": change, "Raw change": raw[k] / raw[k - 1] - 1, "Following": following,
            "Variable": (history > 0.1).sum() >= 3,  # a dividend that moves with profits every quarter
            "Spin-off": bool(len(spins)) and (spins - ex[k - 1]).abs().min().days < 250,
        })
changes = pd.DataFrame(rows)
changes = changes[changes["Date"].notna() & changes["Date"].between("1996-01-01", "2025-12-31") & ~changes["Variable"] & ~changes["Spin-off"]]
changes = changes[[t in members.get(d.to_period("M") - 1, set()) for t, d in zip(changes["Ticker"], changes["Date"])]]
cut = (changes["Change"] <= -0.1) & (changes["Raw change"] <= -0.1) & ~(changes["Following"] > -0.05)
changes["Type"] = np.select([cut, changes["Change"] >= 0.1, changes["Change"].abs() < 0.005], ["Cut", "Raise", "Unchanged"], "Other")
cuts = changes[changes["Type"] == "Cut"].sort_values("Date")

# one cut per company in twelve months
episodes, last = [], {}
for ticker, date in zip(cuts["Ticker"], cuts["Date"]):
    if ticker in last and (date - last[ticker]).days < 365:
        continue
    last[ticker] = date
    episodes.append((ticker, date))

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)
growth = (1 + average).cumprod().to_numpy()
filled = returns.apply(lambda column: column.fillna(average))  # a day without a price earns the average member

# after the cut, from the second trading day after the declaration: against the members with a similar return over the year before
against_peers = []
for ticker, date in episodes:
    i = returns.index.searchsorted(date)
    if i < 252 or i + 251 >= len(returns) or returns[ticker].iloc[i - 250 : i].notna().mean() < 0.8:
        continue
    others = [t for t in members[returns.index[i].to_period("M") - 1] if t in returns.columns and t != ticker and returns[t].iloc[i - 250 : i].notna().sum() >= 200]
    past = (1 + filled[others].iloc[i - 251 : i - 1]).prod() - 1
    own_past = (1 + filled[ticker].iloc[i - 251 : i - 1]).prod() - 1
    edges = np.percentile(past, [20, 40, 60, 80])
    peers = past.index[np.searchsorted(edges, past) == np.searchsorted(edges, own_past)]
    after = filled.iloc[i + 2 : i + 252]
    against_peers.append(((1 + after[ticker]).cumprod() - (1 + after[peers]).cumprod().mean(axis=1)).to_numpy())
against_peers = pd.DataFrame(against_peers, columns=range(1, 251))
after = pd.DataFrame({"Average cut": against_peers.mean(), "Median cut": against_peers.median()})
```
{% endcapture %}
{% include ft-chart.html id="dvc-after" src="/assets/data/article-charts.json" label="Cumulative return of S&P 500 companies in the year after a dividend cut minus that of companies with a similar fall, 1996 to 2024" code=code_after mcp="For the S&P 500 members at each month-end from 1996 to 2025, including companies that left the index later, find the dividend cuts of 10 percent or more declared while the company was a member, one per company in twelve months. For each cut from 1996 to 2024, give the cumulative return with dividends over the 250 trading days starting two days after the declaration minus that of the members in the same fifth of returns over the year before, and the average and the median of that difference for every day." %}

**In the year after the cut, cutting companies did about as well as other stocks that had fallen as far.** On average they trailed them by about 3 points, a gap that could simply be chance. There was none of the steady year-long decline that Michaely, Thaler and Womack found after dividends were stopped. On average, companies that cut by less than half trailed similar stocks by about 9 points, while those that cut by half or more kept pace. The middle company did about the same in both groups, though, so I see this as weak evidence that the size of the cut matters.

A portfolio that held every member that had cut in the past year, rebuilt each month, gives the same answer once the usual differences between stocks, such as their size, are allowed for.

## Where It Misleads: Crash Years Make Cuts Look Like Bargains

Measured against the average member instead of similar stocks, the result looks very different. In the year after the cut, cutting companies beat the average member by about 11 points, which looks like a reason to buy them. That gain depends almost entirely on when the cuts happened:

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

# daily returns (adjusted for splits and dividends), every dividend with its declaration date and every split
returns, dividends, splits = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1989-11-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
    dividends.append(toolkit.get_dividend_calendar())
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

dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex", "Adj Dividend", "Dividend", "Yield", "Record Date", "Payment Date", "Declaration Date"]
dividends["Ex"] = pd.PeriodIndex(dividends["Ex"]).to_timestamp() if isinstance(dividends["Ex"].dtype, pd.PeriodDtype) else pd.to_datetime(dividends["Ex"])
dividends["Declared"] = pd.to_datetime(dividends["Declaration Date"], errors="coerce")
splits = pd.concat(splits).reset_index()
splits.columns = ["Ticker", "Date", "Numerator", "Denominator", "Split Type"]
splits["Date"] = pd.to_datetime(splits["Date"].astype(str))
spin_offs = splits[~((splits["Numerator"] % 1 == 0) & splits["Denominator"].isin([1, 2, 3, 4]))]  # price adjustments for spin-offs

# every regular dividend against the one before it, at the company's usual interval
announced = {("PFE", 2009): "2009-01-26", ("GE", 2009): "2009-02-27", ("KMI", 2016): "2015-12-08"}  # days the declaration date misses
rows = []
for ticker, g in dividends[dividends["Adj Dividend"] > 0].groupby("Ticker"):
    if ticker not in returns.columns:
        continue
    g = g.groupby("Ex", as_index=False).agg({"Adj Dividend": "sum", "Dividend": "sum", "Declared": "min"})
    ex, adj, raw, declared = g["Ex"].tolist(), g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Declared"].tolist()
    spins = spin_offs.loc[spin_offs["Ticker"] == ticker, "Date"]
    for k in range(3, len(g)):
        gap = np.median([(ex[m] - ex[m - 1]).days for m in range(max(1, k - 4), k)])
        if not (40 <= gap <= 200 and 0.6 * gap <= (ex[k] - ex[k - 1]).days <= 1.6 * gap):
            continue
        if adj[k - 1] > 1.5 * np.median(adj[max(0, k - 5) : k - 1]):  # the one before was a special dividend
            continue
        history = np.abs(np.diff(adj[max(0, k - 6) : k]) / adj[max(0, k - 6) : k - 1])
        if k + 1 < len(g):
            following = adj[k + 1] / adj[k - 1] - 1 if (ex[k + 1] - ex[k]).days <= 1.6 * gap + 30 else -1.0
        else:
            following = -1.0 if ex[k] < pd.Timestamp("2025-07-01") else np.nan
        date = declared[k]
        year = date.year if pd.notna(date) else ex[k].year
        change = adj[k] / adj[k - 1] - 1
        if (ticker, year) in announced and change <= -0.1:
            date = pd.Timestamp(announced[(ticker, year)])
        rows.append({
            "Ticker": ticker, "Date": date, "Change": change, "Raw change": raw[k] / raw[k - 1] - 1, "Following": following,
            "Variable": (history > 0.1).sum() >= 3,  # a dividend that moves with profits every quarter
            "Spin-off": bool(len(spins)) and (spins - ex[k - 1]).abs().min().days < 250,
        })
changes = pd.DataFrame(rows)
changes = changes[changes["Date"].notna() & changes["Date"].between("1996-01-01", "2025-12-31") & ~changes["Variable"] & ~changes["Spin-off"]]
changes = changes[[t in members.get(d.to_period("M") - 1, set()) for t, d in zip(changes["Ticker"], changes["Date"])]]
cut = (changes["Change"] <= -0.1) & (changes["Raw change"] <= -0.1) & ~(changes["Following"] > -0.05)
changes["Type"] = np.select([cut, changes["Change"] >= 0.1, changes["Change"].abs() < 0.005], ["Cut", "Raise", "Unchanged"], "Other")
cuts = changes[changes["Type"] == "Cut"].sort_values("Date")

# one cut per company in twelve months
episodes, last = [], {}
for ticker, date in zip(cuts["Ticker"], cuts["Date"]):
    if ticker in last and (date - last[ticker]).days < 365:
        continue
    last[ticker] = date
    episodes.append((ticker, date))

# the average member each day: the members at the end of the month before, equally weighted
month = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(m, set()))) for m in month.unique()}, index=returns.columns).T
average = returns.where(member.loc[month].to_numpy()).mean(axis=1).fillna(0)
growth = (1 + average).cumprod().to_numpy()
filled = returns.apply(lambda column: column.fillna(average))  # a day without a price earns the average member

# the return over the average member in the 250 trading days after each cut, averaged by year of the cut
rows = []
for ticker, date in episodes:
    i = returns.index.searchsorted(date)
    if i < 252 or i + 251 >= len(returns) or returns[ticker].iloc[i - 250 : i].notna().mean() < 0.8:
        continue
    own = (1 + filled[ticker].iloc[i + 2 : i + 252]).prod()
    rows.append({"Year": returns.index[i].year, "After": own - growth[i + 251] / growth[i + 1]})
by_year = pd.DataFrame(rows).groupby("Year")["After"].mean()
without_crises = pd.DataFrame(rows).query("Year not in [2008, 2009, 2020]")["After"].mean()
```
{% endcapture %}
{% include ft-chart.html id="dvc-years" src="/assets/data/article-charts.json" label="Return of S&P 500 companies in the year after a dividend cut minus that of the average member, by year of the cut, 1996 to 2024" code=code_years mcp="For the S&P 500 members at each month-end from 1996 to 2025, including companies that left the index later, find the dividend cuts of 10 percent or more declared while the company was a member, one per company in twelve months. For each cut from 1996 to 2024, take the return with dividends over the 250 trading days starting two days after the declaration minus that of the equally weighted average member, and average it by year of the cut." %}

**The gain comes from the crash years: without the cuts of 2008, 2009 and 2020 it disappears.** Most of the 2009 cuts came in the first three months of the year, close to the low of March 2009, after which the stocks that had fallen hardest rose the most. The cuts of 2020 came mostly in April and May, weeks after the low of the pandemic sell-off. In 2009 and 2020 the rebound lifted every stock that had fallen hard, whether it cut its dividend or not, which is why the comparison with similar stocks shows nothing extra.

Without those three years, cutting companies trailed the average member a little in the year after, a gap that could be chance, and the reaction to the news stays at about 3%.

The date can mislead as well. The test measures from the day the board declared the lower dividend, and sometimes the news came earlier. Pfizer said in January 2009, when it announced its takeover of Wyeth, that it would halve its dividend, weeks before the board declared the lower amount.[^pfizer] I set that date and two others by hand. Where the data still gives a later date than the real announcement, part of the reaction falls before the days I measure, so the 3% is if anything too small.

## What This Means for a Dividend Cut

For large US companies from 1996 to 2025, a dividend cut was bad news that arrived late. The shares had already fallen about a third behind the average member, lost about 3% more on the announcement and then did about as well as other stocks that had fallen as far. That fits the textbook view: the cut confirmed that earnings were under pressure, and the market priced it within days. The long slide found after dividends were stopped in earlier decades did not show up among cuts in the S&P 500.

For an income investor, the warning came from the business and the share price, long before the board met. My reading is that the earnings and cash flow behind the dividend are the place to look first. Once the cut was announced, neither selling on the news nor buying the cutting companies as a group had an edge. What decided the returns after a cut was the market around it, as the rebounds of 2009 and 2020 showed.

[^intel]: [CNBC, Intel slashes its dividend, 22 February 2023](https://www.cnbc.com/amp/2023/02/22/intel-slashes-dividend-after-2022-earnings.html){:target="_blank"}
[^pettit]: [Pettit, R. R. (1972). Dividend Announcements, Security Performance, and Capital Market Efficiency. Journal of Finance, 27(5), 993-1007](https://doi.org/10.1111/j.1540-6261.1972.tb03018.x){:target="_blank"}
[^mtw]: [Michaely, R., Thaler, R. H., and Womack, K. L. (1995). Price Reactions to Dividend Initiations and Omissions: Overreaction or Drift? Journal of Finance, 50(2), 573-608](https://doi.org/10.1111/j.1540-6261.1995.tb04796.x){:target="_blank"}
[^pfizer]: [Pfizer and Wyeth, press release on their merger agreement, 26 January 2009 (SEC filing)](https://www.sec.gov/Archives/edgar/data/5187/000119312509011186/dex991.htm){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do their dividends with the declaration dates, their splits and their daily prices, adjusted for splits and dividends. Kenneth French's Data Library gives the factor returns. Data to 31 December 2025.

**How the series is built.** A cut is a regular dividend at least 10% below the one before, both in the split-adjusted and in the declared amount, paid at the company's usual interval and followed by a next dividend that is also lower. It counts when the company was a member at the end of the month before the declaration: 195 cuts from 1996 to 2025. Left out are dividends that stopped altogether, companies with a variable dividend (three or more changes of over 10% in five payments), dividends within 250 days of a spin-off, and a special dividend as the starting point. Declaration dates are missing for about two-thirds of the dividends from 1991 to 1994, so the test starts in 1996.

**What I did to it.** The event day is the declaration date, or the first trading day after it. For Pfizer and General Electric in 2009 and Kinder Morgan in 2015 it is the day of the company's announcement, which the data gets wrong or lacks. A company counts once in twelve months, which leaves 167 cuts, of which 163 have a year of prices before them and 156 a year after. Each company's daily returns are compounded and set against the equally weighted average member over the same days. A day without a price, such as after a takeover, earns the average member. The peers are the members in the same fifth of returns over the year before. Price errors are removed as in the [stock split article](/articles/stock-split-returns). The monthly portfolio holds, with equal weights, every member that cut in the twelve months before.

**Limits.** The test covers large US companies only, and the numbers are before costs. The declaration date is not always the day the news came out, which makes the reaction look smaller. With fewer than ten cuts in most years, the results by year rest on few companies, and a handful of large recoveries move the averages.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the dividends, the splits, the daily prices and the factor returns. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Michaely, R., Thaler, R. H., and Womack, K. L. (1995). [Price Reactions to Dividend Initiations and Omissions: Overreaction or Drift?](https://doi.org/10.1111/j.1540-6261.1995.tb04796.x){:target="_blank"} Journal of Finance, 50(2), 573-608.
- Benartzi, S., Michaely, R., and Thaler, R. H. (1997). [Do Changes in Dividends Signal the Future or the Past?](https://doi.org/10.1111/j.1540-6261.1997.tb02723.x){:target="_blank"} Journal of Finance, 52(3), 1007-1034.
- Pettit, R. R. (1972). [Dividend Announcements, Security Performance, and Capital Market Efficiency](https://doi.org/10.1111/j.1540-6261.1972.tb03018.x){:target="_blank"}. Journal of Finance, 27(5), 993-1007.

{% include ft-charts-script.html %}
