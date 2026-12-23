---
title: "Post-Earnings Drift Tested: 26 Years of the S&P 500"
seo_title: "Post-Earnings Announcement Drift Tested on the S&P 500"
date: 2031-04-01 15:00:00 +0200
last_modified_at: 2028-04-06
permalink: /articles/post-earnings-announcement-drift
excerpt: "S&P 500 companies with the best earnings surprises beat those with the worst by almost 5 percentage points in the three days around the report. Over the three months after it, the gap hardly moved, so the drift the research describes was gone."
description: "Post-earnings announcement drift tested on 36,700 S&P 500 earnings reports from 2000 to 2025: prices moved within three days of the report and did not keep drifting afterwards."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "For decades the research said share prices take months to absorb an earnings surprise. I followed 36,700 earnings reports of S&P 500 companies from 2000 to 2025 to see how long the move took."
key_points:
  - "Earnings surprises move prices fast: from 2000 to 2025, the S&P 500 companies with the best surprises beat those with the worst by almost 5 percentage points in the three days around the report."
  - "Over the next three months that gap hardly changed, so the drift the classic research found was not there in large companies."
  - "Before 2013 a small lead lasted about two weeks and then faded. The test covers large companies only, and the research found most of the drift in small shares that are costly to trade."
cover:
  image: /assets/images/articles/post-earnings-announcement-drift/cover.jpg
  alt: "Painting of a man lying on the deck of a small dismasted boat that drifts in a rough blue sea, with sharks circling in the water and a ship far away on the horizon."
  credit: "The Gulf Stream, Winslow Homer, 1899, The Metropolitan Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_Gulf_Stream_-_Metropolitan_Museum_of_Art.jpg"
  position: "50% 55%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

When a company's earnings beat what analysts expected, its share price usually jumps, and when they fall short, it drops. From 2000 to 2025, the S&P 500 companies with the best surprises beat the market by a little over 2% in the three trading days around their report, and those with the worst trailed it by about as much. That is a gap of almost 5 percentage points.

The classic research says the move doesn't stop there: prices keep drifting in the direction of the surprise for weeks. Among the largest US companies from 2000 to 2025, prices did not keep drifting. The gap that opened in those three days was about the same size three months later. That matters for anyone who trades on earnings, because a drift that is gone can't pay for the trading it takes.

The textbook claim holds: prices react to earnings news, and the bigger the surprise, the bigger the move. This test asks something narrower: whether the price finishes that move within days or keeps going for months. I use 36,700 earnings reports of the companies that were in the S&P 500 at the time, including those that left the index later. That means the test covers large companies only.

## The Drift Was the Best-Known Exception to Efficient Prices

The idea goes back to 1968, when Ray Ball and Philip Brown showed that share prices move in the direction of a company's earnings news, and that part of the move comes only after the report.[^ball] Victor Bernard and Jacob Thomas made that late part famous in 1989. For about three months after the report, the shares of companies that beat a simple forecast by the most kept doing better than the shares of those that missed it by the most, and no measure of risk explained it.[^bernard] Prices that take months to absorb public news are hard to square with an efficient market, which is why the drift became so well known.

Joshua Livnat and Richard Mendenhall found the drift "significantly larger" when the surprise is measured against what analysts expected.[^livnat] That is the measure I use. It compares the reported earnings per share with the analysts' consensus, and scales the difference by how far the company usually lands from it: a beat of 5 cents is large for a company that always lands within a cent of the consensus, and small for one that often misses by a dollar. Researchers call this the standardized unexpected earnings, or SUE.

I sorted the reports of each quarter into five groups of equal size by their surprise, and followed each group's return minus that of the market, measured by SPY, a fund that tracks the S&P 500. If the drift exists, the fifth with the best surprises keeps pulling away from the fifth with the worst after the report. In the S&P 500 nearly all of the move came in three days:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings announcement with its standardized unexpected earnings (SUE)
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# daily returns minus those of SPY (the benchmark), without price errors
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices.pct_change(fill_method=None)
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
stocks = returns.drop(columns=["Benchmark", "EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
abnormal = stocks.sub(returns["Benchmark"], axis=0)

# announcements of members (at the month-end before) from 2000, with returns from day -1 to day +61
events = surprises[(surprises["Date"] >= "2000-01-01") & surprises["SUE"].notna() & surprises["Ticker"].isin(abnormal.columns)]
events = events[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(events["Ticker"], events["Date"])]]
events = events.assign(Day=abnormal.index.searchsorted(events["Date"]))
events = events[(events["Day"] >= 1) & (events["Day"] + 61 < len(abnormal))].reset_index(drop=True)
column = {ticker: i for i, ticker in enumerate(abnormal.columns)}
values = abnormal.to_numpy()
paths = np.stack([values[d - 1 : d + 62, column[t]] for t, d in zip(events["Ticker"], events["Day"])])
complete = ~np.isnan(paths).any(axis=1)
events, paths = events[complete].reset_index(drop=True), paths[complete]
events["Quarter"] = events["Date"].dt.to_period("Q")
events["Drift"] = paths[:, 3:].sum(axis=1)  # days +2 to +61


def fifths(signal):
    """Fifths of each quarter's announcements on a signal, with the limits of the quarter before."""
    out = pd.Series(np.nan, index=events.index)
    for quarter, group in events.groupby("Quarter"):
        earlier = events.loc[events["Quarter"] == quarter - 1, signal].dropna()
        value = group[signal].dropna()
        if len(earlier) >= 100 and len(value):
            out[value.index] = np.searchsorted(earlier.quantile([0.2, 0.4, 0.6, 0.8]), value, side="right")
    return out


events["Fifth"] = fifths("SUE")
keep = events["Fifth"].notna().to_numpy()
events, paths = events[keep].reset_index(drop=True), paths[keep]
year = events["Date"].dt.year
periods = {"2000 to 2025": year >= 2000, "2000 to 2012": year <= 2012, "2013 to 2025": year >= 2013}


def average_path(rows):
    """Daily returns minus SPY's added up from day -1, averaged per quarter and then over the quarters."""
    cumulative = pd.DataFrame(np.cumsum(paths[rows], axis=1), columns=range(-1, 62))
    return cumulative.groupby(events.loc[rows, "Quarter"].to_numpy()).mean().mean()


groups = [(4, "Highest fifth"), (2, "Middle fifth"), (0, "Lowest fifth")]
lines = {name: pd.DataFrame({label: average_path((mask & (events["Fifth"] == f)).to_numpy()) for f, label in groups}) for name, mask in periods.items()}
```
{% endcapture %}
{% include ft-chart.html id="pead-path" src="/assets/data/article-charts.json" label="Cumulative return minus SPY of S&P 500 members by fifth of earnings surprise, from the day before the announcement to 61 trading days after, 2000 to 2025" code=code_path mcp="For every earnings announcement of the S&P 500 members from 2000 to 2025 (the members at each month-end, including companies that left the index later), sort the announcements into five groups on their standardized unexpected earnings, with the limits of the quarter before, and give the average daily return minus that of SPY, added up from the day before the announcement to 61 trading days after, for the highest, middle and lowest group." %}

**The best and worst surprises stood almost 5 points apart at the end of the three days around the report, and about the same three months later.**

All the groups rise a little after the report, and that part is not drift. The average member simply did better than SPY over these years, because each report counts equally here while SPY gives more weight to the largest companies. What tests the idea is the gap between the best and worst groups, and it stayed where the first three days left it.

## Before 2013 a Small Lead Lasted Two Weeks

There was one trace of the old drift. In the years to 2012, the best surprises kept gaining on the worst for about two weeks after the report, by about half a percentage point. That lead was too large to be chance, so it is the drift the research describes, only much smaller and shorter. From 2013 there was hardly any lead in those first two weeks:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings announcement with its standardized unexpected earnings (SUE)
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# daily returns minus those of SPY (the benchmark), without price errors
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices.pct_change(fill_method=None)
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
stocks = returns.drop(columns=["Benchmark", "EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
abnormal = stocks.sub(returns["Benchmark"], axis=0)

# announcements of members (at the month-end before) from 2000, with returns from day -1 to day +61
events = surprises[(surprises["Date"] >= "2000-01-01") & surprises["SUE"].notna() & surprises["Ticker"].isin(abnormal.columns)]
events = events[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(events["Ticker"], events["Date"])]]
events = events.assign(Day=abnormal.index.searchsorted(events["Date"]))
events = events[(events["Day"] >= 1) & (events["Day"] + 61 < len(abnormal))].reset_index(drop=True)
column = {ticker: i for i, ticker in enumerate(abnormal.columns)}
values = abnormal.to_numpy()
paths = np.stack([values[d - 1 : d + 62, column[t]] for t, d in zip(events["Ticker"], events["Day"])])
complete = ~np.isnan(paths).any(axis=1)
events, paths = events[complete].reset_index(drop=True), paths[complete]
events["Quarter"] = events["Date"].dt.to_period("Q")
events["Drift"] = paths[:, 3:].sum(axis=1)  # days +2 to +61


def fifths(signal):
    """Fifths of each quarter's announcements on a signal, with the limits of the quarter before."""
    out = pd.Series(np.nan, index=events.index)
    for quarter, group in events.groupby("Quarter"):
        earlier = events.loc[events["Quarter"] == quarter - 1, signal].dropna()
        value = group[signal].dropna()
        if len(earlier) >= 100 and len(value):
            out[value.index] = np.searchsorted(earlier.quantile([0.2, 0.4, 0.6, 0.8]), value, side="right")
    return out


events["Fifth"] = fifths("SUE")
keep = events["Fifth"].notna().to_numpy()
events, paths = events[keep].reset_index(drop=True), paths[keep]
year = events["Date"].dt.year
periods = {"2000 to 2025": year >= 2000, "2000 to 2012": year <= 2012, "2013 to 2025": year >= 2013}

# highest minus lowest fifth, added up from day +2
post = pd.DataFrame(np.cumsum(paths[:, 3:], axis=1), columns=range(2, 62))
gap = {}
for name in ["2000 to 2012", "2013 to 2025"]:
    mask = periods[name]
    top = post[mask & (events["Fifth"] == 4)].groupby(events["Quarter"]).mean()
    bottom = post[mask & (events["Fifth"] == 0)].groupby(events["Quarter"]).mean()
    gap[name] = (top - bottom).dropna().mean()
gap = pd.DataFrame(gap)
```
{% endcapture %}
{% include ft-chart.html id="pead-gap" src="/assets/data/article-charts.json" label="Gap between the highest and lowest fifth of earnings surprise from day 2 to day 61 after the announcement, S&P 500 members, 2000 to 2012 and 2013 to 2025" code=code_gap mcp="Sort the earnings announcements of the S&P 500 members (the members at each month-end) into five groups on standardized unexpected earnings, with the limits of the quarter before, and give the gap between the highest and lowest group in daily return minus SPY, added up from day 2 to day 61 after the announcement, averaged per quarter, for 2000 to 2012 and for 2013 to 2025." %}

**The early lead didn't last: three months after the report, whatever gap there was could simply be chance, both before 2013 and from 2013 on.**

Charles Martineau found the same across US stocks, and wrote in 2022 that "for large stocks, PEAD have been non-existent since 2006", PEAD being the post-earnings announcement drift.[^martineau] My reading is that the short lead before 2013 is what was left of the drift in large companies, and that it faded as trading became faster and cheaper and more investors read the reports the moment they came out. The data shows when it faded, not why.

## Trading the Drift Was a Coin Flip

Take a strategy that buys the best surprises and sells the worst once the three days around the report are over, and holds both positions for three months. In the 26 years from 2000 it made money in 14, about as often as a coin lands heads. Its worst years came when the market turned:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings announcement with its standardized unexpected earnings (SUE)
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# daily returns minus those of SPY (the benchmark), without price errors
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices.pct_change(fill_method=None)
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
stocks = returns.drop(columns=["Benchmark", "EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
abnormal = stocks.sub(returns["Benchmark"], axis=0)

# announcements of members (at the month-end before) from 2000, with returns from day -1 to day +61
events = surprises[(surprises["Date"] >= "2000-01-01") & surprises["SUE"].notna() & surprises["Ticker"].isin(abnormal.columns)]
events = events[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(events["Ticker"], events["Date"])]]
events = events.assign(Day=abnormal.index.searchsorted(events["Date"]))
events = events[(events["Day"] >= 1) & (events["Day"] + 61 < len(abnormal))].reset_index(drop=True)
column = {ticker: i for i, ticker in enumerate(abnormal.columns)}
values = abnormal.to_numpy()
paths = np.stack([values[d - 1 : d + 62, column[t]] for t, d in zip(events["Ticker"], events["Day"])])
complete = ~np.isnan(paths).any(axis=1)
events, paths = events[complete].reset_index(drop=True), paths[complete]
events["Quarter"] = events["Date"].dt.to_period("Q")
events["Drift"] = paths[:, 3:].sum(axis=1)  # days +2 to +61


def fifths(signal):
    """Fifths of each quarter's announcements on a signal, with the limits of the quarter before."""
    out = pd.Series(np.nan, index=events.index)
    for quarter, group in events.groupby("Quarter"):
        earlier = events.loc[events["Quarter"] == quarter - 1, signal].dropna()
        value = group[signal].dropna()
        if len(earlier) >= 100 and len(value):
            out[value.index] = np.searchsorted(earlier.quantile([0.2, 0.4, 0.6, 0.8]), value, side="right")
    return out


events["Fifth"] = fifths("SUE")
keep = events["Fifth"].notna().to_numpy()
events, paths = events[keep].reset_index(drop=True), paths[keep]
year = events["Date"].dt.year
periods = {"2000 to 2025": year >= 2000, "2000 to 2012": year <= 2012, "2013 to 2025": year >= 2013}

# days +2 to +61, highest minus lowest fifth, per year of the announcement
by_year = events.groupby([year, "Fifth"])["Drift"].mean().unstack()
yearly = by_year[4.0] - by_year[0.0]
```
{% endcapture %}
{% include ft-chart.html id="pead-years" src="/assets/data/article-charts.json" label="Drift of the highest minus the lowest fifth of earnings surprise by year, S&P 500 members, 2000 to 2025" code=code_years mcp="For each year from 2000 to 2025, sort the earnings announcements of the S&P 500 members (the members at each month-end) into five groups on standardized unexpected earnings and give the return minus SPY from day 2 to day 61 after the announcement of the highest group minus the lowest." %}

**The two deepest losses came in 2000, when the dot-com bubble burst, and in 2009, when the market rebounded from its low of March 2009 and the shares that had been hit hardest rose most.** Many of the companies with the worst earnings were among those shares, so in 2009 the worst surprises beat the best by a wide margin.

Without those two years the strategy did a little better, but that could still be chance.

## Other Measures Agree, but Small Companies Are Left Out

The result doesn't depend on how the surprise is measured. Sorting on the earnings surprise in percent, on the revenue surprise or on the share's own move in the three days around the report gave the same answer:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings announcement with its standardized unexpected earnings (SUE)
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# daily returns minus those of SPY (the benchmark), without price errors
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
returns = prices.pct_change(fill_method=None)
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
stocks = returns.drop(columns=["Benchmark", "EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
abnormal = stocks.sub(returns["Benchmark"], axis=0)

# announcements of members (at the month-end before) from 2000, with returns from day -1 to day +61
events = surprises[(surprises["Date"] >= "2000-01-01") & surprises["SUE"].notna() & surprises["Ticker"].isin(abnormal.columns)]
events = events[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(events["Ticker"], events["Date"])]]
events = events.assign(Day=abnormal.index.searchsorted(events["Date"]))
events = events[(events["Day"] >= 1) & (events["Day"] + 61 < len(abnormal))].reset_index(drop=True)
column = {ticker: i for i, ticker in enumerate(abnormal.columns)}
values = abnormal.to_numpy()
paths = np.stack([values[d - 1 : d + 62, column[t]] for t, d in zip(events["Ticker"], events["Day"])])
complete = ~np.isnan(paths).any(axis=1)
events, paths = events[complete].reset_index(drop=True), paths[complete]
events["Quarter"] = events["Date"].dt.to_period("Q")
events["Drift"] = paths[:, 3:].sum(axis=1)  # days +2 to +61


def fifths(signal):
    """Fifths of each quarter's announcements on a signal, with the limits of the quarter before."""
    out = pd.Series(np.nan, index=events.index)
    for quarter, group in events.groupby("Quarter"):
        earlier = events.loc[events["Quarter"] == quarter - 1, signal].dropna()
        value = group[signal].dropna()
        if len(earlier) >= 100 and len(value):
            out[value.index] = np.searchsorted(earlier.quantile([0.2, 0.4, 0.6, 0.8]), value, side="right")
    return out


events["Fifth"] = fifths("SUE")
keep = events["Fifth"].notna().to_numpy()
events, paths = events[keep].reset_index(drop=True), paths[keep]
year = events["Date"].dt.year
periods = {"2000 to 2025": year >= 2000, "2000 to 2012": year <= 2012, "2013 to 2025": year >= 2013}


def spread(fifth, mask=None):
    """Days +2 to +61, highest minus lowest fifth, averaged per quarter and then over the quarters."""
    mask = events.index >= 0 if mask is None else mask
    by_quarter = events[mask].groupby(["Quarter", fifth[mask]])["Drift"].mean().unstack()
    return (by_quarter[4] - by_quarter[0]).dropna().mean()


reaction = fifths("Abnormal Reaction")
both = pd.Series(np.where((events["Fifth"] == 4) & (reaction == 4), 4, np.where((events["Fifth"] == 0) & (reaction == 0), 0, np.nan)))
checks = pd.Series({
    "SUE": spread(events["Fifth"]),
    "EPS surprise in %": spread(fifths("EPS Surprise")),
    "Revenue surprise": spread(fifths("Revenue Surprise")),
    "Three-day reaction": spread(reaction),
    "SUE and reaction agree": spread(both),
    "SUE without 2000 and 2009": spread(events["Fifth"], ~year.isin([2000, 2009])),
})
```
{% endcapture %}
{% include ft-chart.html id="pead-checks" src="/assets/data/article-charts.json" label="Drift after the reaction by measure of the earnings surprise, S&P 500 members, 2000 to 2025" code=code_checks mcp="For the earnings announcements of the S&P 500 members from 2000 to 2025 (the members at each month-end), compare the gap in return minus SPY from day 2 to day 61 between the highest and lowest fifth when the announcements are sorted on standardized unexpected earnings, on the EPS surprise in percent, on the revenue surprise and on the three-day reaction against SPY." %}

**Whatever the measure, the gap after the first three days was small enough to be chance.** The best of these measures picked the reports where a strong beat was also cheered by the market, and even that added under one percentage point over three months before costs.

Two things limit what the test can say. It covers large companies only. Tarun Chordia and his co-authors, however, found that the drift "occurs mainly in highly illiquid stocks", where trading costs "account for 70–100 percent of the paper profits".[^chordia] The S&P 500 holds none of those shares, so a drift among small companies is a separate question.

The early years are also thin. The surprise needs an analyst consensus and two years of earlier reports, so before about 2010 the data covers only part of the index, mostly the companies analysts had followed longest. That leaves out many of the companies that later failed or were taken over.

## What This Means for an Earnings Strategy

Earnings surprises move prices, and fast. Among the S&P 500 members from 2000 to 2025, the price finished its move in about three days, and the next three months added nothing reliable. Before 2013 a small lead lasted about two weeks, and from 2013 not even that.

I would read a large move after a report as the market's verdict on the news. In a large company I would rarely read it as the start of a trend. A strategy built on drift in large US shares has to show that it beats costs after 2013, because the classic papers tested an earlier market. The number to watch is the gap between the best and worst surprises over the three months after the report, averaged over a year of reports. If it stays above about one point for several years, the drift has come back to large companies.

[^ball]: [Ray Ball and Philip Brown, An Empirical Evaluation of Accounting Income Numbers, Journal of Accounting Research, 1968](https://doi.org/10.2307/2490232){:target="_blank"}
[^bernard]: [Victor Bernard and Jacob Thomas, Post-Earnings-Announcement Drift: Delayed Price Response or Risk Premium?, Journal of Accounting Research, 1989](https://doi.org/10.2307/2491062){:target="_blank"}
[^livnat]: [Joshua Livnat and Richard Mendenhall, Comparing the Post-Earnings Announcement Drift for Surprises Calculated from Analyst and Time Series Forecasts, Journal of Accounting Research, 2006](https://doi.org/10.1111/j.1475-679X.2006.00196.x){:target="_blank"}
[^martineau]: [Charles Martineau, Rest in Peace Post-Earnings Announcement Drift, Critical Finance Review, 2022](https://doi.org/10.1561/104.00000122){:target="_blank"}
[^chordia]: [Tarun Chordia, Amit Goyal, Gil Sadka, Ronnie Sadka and Lakshmanan Shivakumar, Liquidity and the Post-Earnings-Announcement Drift, Financial Analysts Journal, 2009](https://doi.org/10.2469/faj.v65.n4.3){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end from December 1999 to November 2025, rebuilt from the dated index changes of FinancialModelingPrep, and for the about 1,070 companies that were members in that time their earnings announcements, the analyst consensus for earnings per share and revenue, and daily prices, all from FinancialModelingPrep, to 31 December 2025. SPY's daily prices as the market.

**How the series is built:** every announcement from January 2000 by a company that was a member at the month-end before it, with an SUE and 63 trading days of prices, counts: 36,717 in all. The SUE is reported earnings per share minus the consensus, divided by the standard deviation of that difference over the company's eight announcements before. Day 0 is the first trading day on or after the announcement. The reaction is the return minus that of SPY over days -1 to +1, which covers reports before the open and after the close. The drift is the same over days +2 to +61, 60 trading days, as in Bernard and Thomas. The last announcements fall in early October 2025.

**What I did to it:** each quarter's announcements are put in fifths on SUE with the limits of all announcements of the quarter before, so nothing from the future goes in. Daily returns minus SPY's are added up, not compounded. Averages are taken per calendar quarter and then over the 102 quarters, as a portfolio that holds every report of a quarter equally would earn them. The yearly chart averages per year. I dropped price errors (a jump of more than 25% after three unchanged days or undone within a week, moves above 100% or below -95%) and six tickers whose price history belongs to a later company with the same symbol (EP, GR, MCIC, SOV, KMG and SNT). With the quarters as observations, the gap at day 10 has a t-value of 2.9 for 2000 to 2012 and 1.2 for 2013 to 2025. The gap at day 61 has -0.9 and 1.7, and -0.04 over 2000 to 2025.

**Limits:** large companies only, equally weighted, before costs. Before about 2010 many members lack an SUE or prices, most of all companies that later failed or were taken over. The source doesn't say whether a report came before the open or after the close, so the reaction covers three days. Returns are price returns with dividends where the price data adjusts for them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: its Discovery module gives the index members on a past date, and its earnings surprise function gives the SUE and the reaction per announcement for any list of tickers. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Victor Bernard and Jacob Thomas, [Evidence That Stock Prices Do Not Fully Reflect the Implications of Current Earnings for Future Earnings](https://doi.org/10.1016/0165-4101(90)90008-R){:target="_blank"} (Journal of Accounting and Economics, 1990), on why investors underreact to the next quarter. Louis Chan, Narasimhan Jegadeesh and Josef Lakonishok, [Momentum Strategies](https://doi.org/10.1111/j.1540-6261.1996.tb05222.x){:target="_blank"} (Journal of Finance, 1996), on earnings surprises next to price momentum.

{% include ft-charts-script.html %}
