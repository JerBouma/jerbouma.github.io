---
title: "Post-Earnings Drift Tested: 26 Years of the S&P 500"
seo_title: "Post-Earnings Announcement Drift Tested on the S&P 500"
date: 2028-04-06 15:00:00 +0200
last_modified_at: 2028-04-06
permalink: /articles/post-earnings-announcement-drift
excerpt: "From 2000 to 2025, the S&P 500 members with the best earnings surprises beat the worst by about 4.7 points in the three days around the report, and the gap was still about 4.7 points three months later: the drift was gone."
description: "Post-earnings announcement drift tested on 36,700 S&P 500 earnings reports from 2000 to 2025: prices moved within three days, with no reliable drift afterwards."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "For decades the research said share prices take months to absorb an earnings surprise. I followed 36,700 earnings reports of S&P 500 companies from 2000 to 2025 to see how long the move took."
key_points:
  - "From 2000 to 2025, S&P 500 members with the best earnings surprises gained about 2.3% on the market in the three days around the report, and those with the worst lost about 2.4%."
  - "In the three months after that, the gap between the two hardly moved: about 4.7 points after three days and about 4.7 points 60 trading days later."
  - "Before 2013 the best surprises kept a lead of about half a point for two weeks, and it was gone by three months. The test covers large companies only, while the research found most of the drift in small shares that are costly to trade."
cover:
  image: /assets/images/articles/post-earnings-announcement-drift/cover.jpg
  alt: "Painting of a man lying on the deck of a small dismasted boat that drifts in a rough blue sea, with sharks circling in the water and a ship far away on the horizon."
  credit: "The Gulf Stream, Winslow Homer, 1899, The Metropolitan Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_Gulf_Stream_-_Metropolitan_Museum_of_Art.jpg"
  position: "50% 55%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the three trading days around their earnings reports, the S&P 500 companies with the best surprises beat the market by about 2.3% on average from 2000 to 2025. The ones with the worst surprises trailed it by about 2.4%. That is a gap of almost 5 points in three days, from a single number that companies publish four times a year.

The classic research says the move doesn't stop there: prices keep drifting in the direction of the surprise for weeks. Among the largest US companies from 2000 to 2025, they didn't. The gap between the best and worst surprises was about 4.7 points three days after the report and still about 4.7 points three months later. It matters for anyone who trades on earnings or reads a move after the results, because a drift that is gone can't pay for the trading it takes.

The textbook claim holds, and strongly: prices react to earnings news, and the bigger the surprise, the bigger the move. What this test covers is narrower, whether the price finishes that move within days or keeps going for months. I use 36,700 earnings reports of the companies that were in the S&P 500 at the time, including those that left the index later, so large companies only.

## The Drift Was the Best-Known Exception to Efficient Prices

The idea goes back to 1968, when Ray Ball and Philip Brown showed that share prices move in the direction of a company's earnings news, and that much of the move comes before the report and some of it after.[^ball] Victor Bernard and Jacob Thomas made the after part famous in 1989. They sorted companies on how much their earnings beat a simple forecast, and found that the best surprises kept beating the worst for about 60 trading days after the report.[^bernard] They asked whether that was a delayed reaction or a reward for risk, and found no risk that explained it.

Joshua Livnat and Richard Mendenhall measured the surprise against what analysts expected instead, and found the drift "significantly larger" that way.[^livnat] That is the measure I use: the standardized unexpected earnings, or SUE. It takes reported earnings per share minus the analyst consensus, and divides that by how much the difference varied over the company's previous two years of reports. A beat of 5 cents is large for a company that always lands within a cent of the consensus, and small for one that misses by a dollar.

If the idea holds, the companies in the highest fifth of SUE keep pulling away from those in the lowest fifth after the report. The S&P 500 members did most of their moving in three days and very little after:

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

**From 2000 to 2025, the highest and lowest fifths stood about 4.7 points apart three days after the report, and still about 4.7 points apart 60 trading days later.** The middle fifth sat close to zero, as it should.

All three lines rise a little after the report. That is not drift. The average member did better than SPY over these years, because each report counts equally and SPY gives more weight to the largest companies. The comparison that tests the idea is the gap between the highest and lowest fifth, and it stayed where the first three days left it.

## Half a Point for Two Weeks Before 2013, Then Little

The gap didn't stand perfectly still. In the years to 2012, the best surprises kept gaining on the worst for about two weeks after the report, by about half a point. That is too large to be chance, and it is the drift the research describes, only much smaller and shorter. From 2013 the two weeks after the report added little:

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

The early lead didn't last. By three months after the report, the gap from before 2013 had turned into a loss of about half a point, and the one from 2013 into a gain of about half a point. Neither of those could be told apart from chance.

Charles Martineau found the same across US stocks, and wrote in 2022 that "for large stocks, PEAD have been non-existent since 2006".[^martineau] My reading is that the short lead before 2013 is what was left of the drift in large companies, and that it faded as trading became faster and cheaper and more investors read the reports the moment they came out. The data shows when it faded, not why.

## No Year Paid Reliably

A strategy that bought the best surprises and sold the worst after the report, and held for three months, made money in 14 of the 26 years. That is close to a coin flip. Its worst years were turning points of the market:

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

The two deepest losses came in 2000, when the dot-com bubble burst, and in 2009, when the market rebounded from its low of March 2009 and the shares that had been hit hardest rose most. Companies with the worst earnings were exactly those shares. In 2009 the worst surprises beat the best by about 9 points in the three months after their reports.

Without those two years the strategy did a little better, about 0.4 points over three months, but that could still be chance.

## Other Surprise Measures, and Who Is Left Out

The result doesn't depend on how the surprise is measured. Sorting on the plain earnings surprise in percent, on the revenue surprise, or on the share's own three-day reaction gave the same answer: a gap after the report of half a point or less, none of it too large to be chance:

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

The best of them picked the reports where the earnings surprise and the price reaction agreed, a strong beat that the market also cheered. Even that added under one point over three months, before costs, and could still be chance.

Two things limit what the test can say. It covers large companies only. Tarun Chordia and his co-authors found that the drift "occurs mainly in highly illiquid stocks", and that trading costs "account for 70–100 percent of the paper profits" of a strategy that tries to capture it.[^chordia] The S&P 500 holds none of those shares, so a drift among small companies is a separate question.

The early years are also thin. An SUE needs an analyst consensus and two years of earlier reports. In 2000 the data holds one for about 28% of the reports of the S&P 500 members, by 2010 about 70%, and by 2024 nearly all. The years before 2010 lean on the companies that analysts had followed longest, which leaves out many of the ones that failed or were taken over.

## What This Means for an Earnings Strategy

The basic rule stands, and the data backs it strongly: earnings surprises move prices, and the best beat the worst by almost 5 points in three days. Among the S&P 500 members from 2000 to 2025, though, the price finished its move in about three days, and the next three months added nothing reliable. Before 2013 there was a lead of about half a point for two weeks, and from 2013 not even that.

For a professional, I would read a large move after a report as the market's verdict on the news. In large companies from 2000 to 2025 it was rarely the start of a trend. A strategy built on drift in large US shares has to show that it beats costs in the years after 2013, because the classic papers tested an earlier market. A drift among small and illiquid companies is a different case, where the cost of trading decides most of the result. The series to watch is the gap between the best and worst surprises over the 60 days after the report, averaged over a year of reports. If it stays above about one point for several years, the drift has come back to large companies.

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
