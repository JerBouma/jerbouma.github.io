---
title: "Earnings Season Tested: Busy Weeks, Ordinary Index Returns"
seo_title: "Earnings Season and Stock Returns: S&P 500 Tested, 2000 to 2025"
date: 2037-05-26 15:00:00 +0200
last_modified_at: 2037-05-26
permalink: /articles/earnings-season-stock-returns
excerpt: "Four times a year most large US companies report their earnings within a few weeks. A company's own shares moved about twice as much as usual around its report, but the S&P 500 earned and moved no more in those weeks than in quiet ones."
description: "Earnings season tested on the S&P 500, 2000 to 2025: the index earned and moved no more in busy reporting weeks than in quiet ones, while each company's shares moved twice as much around its own report."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Four times a year most large US companies report within a few weeks, and the market talks of little else. I tested whether the S&P 500 itself behaves differently in those weeks."
key_points:
  - "Over four fifths of S&P 500 earnings reports came out in five busy weeks of each quarter, yet from 2000 to 2025 the index earned about the same in those weeks as in quiet ones."
  - "A company's shares moved about twice as much as usual on the day of its report and the day after, but the index itself swung no more in the busy weeks."
  - "Until 2007 companies that reported did a little better than the rest of the index in the days around their report. Since 2008 that lead has been gone."
cover:
  image: /assets/images/articles/earnings-season-stock-returns/cover.jpg
  alt: "Four tall Art Nouveau panels side by side, each with a young woman standing for one season: spring in pale blossom, summer among sunflowers, autumn with fruit and grapes, and winter wrapped in a white shawl in the snow."
  credit: "The Four Seasons, Alphonse Mucha, about 1897, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Four_Seasons_by_Alfons_Mucha,_circa_1897.jpg"
  position: "50% 15%"
  creator: "Alphonse Mucha"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Four times a year, most large US companies report their earnings within a few weeks. From 2000 to 2025 over four fifths of all S&P 500 earnings reports came out in just five weeks of each quarter, the busy weeks of earnings season.

For those weeks the financial press talks of little else. Does the index behave differently while they last? From 2000 to 2025 it hardly did. The S&P 500 earned a little over 0.1% in the average week, busy or quiet, and its daily swings were the same size. A company's own shares, however, moved about twice as much as usual around its report. For a portfolio manager that is the line between the risk of one holding and the risk of the index.

The textbook explains the calm index: most of what a single report says is about that company, and across 500 companies those surprises largely cancel out, which is diversification at work. This test looks at the index as a whole and at each company around its own report. It doesn't test whether reports move the sectors or the peers of the company that reports. I use the release dates of the companies that were in the S&P 500 at the time and the daily prices of the index and its members, all to December 2025.

## Reports Come in a Few Busy Weeks

The study of earnings reports and share prices goes back to William Beaver, who found in 1968 that trading and price changes both rose in the week a company published its annual report.[^beaver] US companies report every quarter, and most of them close their books at the end of March, June, September and December. Their reports bunch up as a result:

{% capture code_calendar %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-06", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31")

# every earnings release of a company that was a member at the month-end before it
releases = toolkit.get_earnings_calendar().reset_index().iloc[:, :2]
releases.columns = ["Ticker", "Date"]
releases["Date"] = pd.to_datetime(releases["Date"].astype(str))
releases = releases.drop_duplicates(["Ticker", "Date"])
releases = releases[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(releases["Ticker"], releases["Date"])]]
releases = releases[(releases["Date"] >= "2000-01-01") & (releases["Date"] <= "2025-12-31")]

# the number of releases in each week (Saturday to Friday) and the week after the quarter end it falls in
weeks = pd.date_range("2000-01-07", "2025-12-26", freq="W-FRI")
count = releases.groupby(releases["Date"].dt.to_period("W-FRI").dt.end_time.dt.normalize()).size().reindex(weeks).fillna(0)
quarter_end = weeks.to_period("Q").start_time - pd.Timedelta(days=1)
week_after = pd.Series(((weeks - quarter_end).days - 1) // 7 + 1, index=weeks)

share = count.groupby(week_after).sum() / count.sum()
share.loc[13] += share.loc[14:].sum()  # the odd day or two at the end of a quarter
share = share.loc[1:13]
```
{% endcapture %}
{% include ft-chart.html id="ers-calendar" src="/assets/data/article-charts.json" label="Share of the earnings releases of S&P 500 members in each week after the end of a calendar quarter, 2000 to 2025" code=code_calendar mcp="Using the earnings calendar of every company that was in the S&P 500 at the time (the members at each month-end, including companies that left the index later) from 2000 to 2025, what share of their earnings releases came out in each week after the end of a calendar quarter, from the first to the thirteenth week?" %}

**Over four fifths of the reports came out in the five busiest weeks of each quarter.**

The season starts in the third week after the quarter ends, and by the end of the sixth week most companies have reported. The rest of the quarter is quiet. For the tests below I call the five weeks of each quarter with the most reports the busy weeks, and the other eight the quiet weeks.

## A Company's Shares Move Twice as Much on Its Report

Beaver's finding held up in the S&P 500. Here a move is the size of a day's price change, up or down. On the day of its report and the day after, a company's shares moved about twice as much as on an ordinary day. Many companies report after the close, which is why the day after moves as much as the day itself. The index is another matter:

{% capture code_moves %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-06", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings release of a company that was a member at the month-end before it
releases = toolkit.get_earnings_calendar().reset_index().iloc[:, :2]
releases.columns = ["Ticker", "Date"]
releases["Date"] = pd.to_datetime(releases["Date"].astype(str))
releases = releases.drop_duplicates(["Ticker", "Date"])
releases = releases[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(releases["Ticker"], releases["Date"])]]
releases = releases[(releases["Date"] >= "2000-01-01") & (releases["Date"] <= "2025-12-31")]

# daily returns of the members, without price errors
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.to_timestamp()
prices = prices.drop(columns=["Benchmark", "EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns = prices.pct_change(fill_method=None)
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95)).loc["2000":"2025"]

# the size of the daily move from ten trading days before to ten after each release (day 0)
column = {ticker: i for i, ticker in enumerate(returns.columns)}
events = releases[releases["Ticker"].isin(column)]
day_zero = returns.index.searchsorted(events["Date"].to_numpy())
values = np.abs(returns.to_numpy())
paths = np.stack([values[d - 10 : d + 11, column[t]] for t, d in zip(events["Ticker"], day_zero) if 10 <= d < len(returns) - 10])
around = pd.Series(paths[~np.isnan(paths).any(axis=1)].mean(axis=0), index=range(-10, 11))

# the S&P 500's average daily move in the five weeks of each quarter with the most releases and in the others
index = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1999-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
close = index.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
moves = close.pct_change().abs().loc["2000":"2025"]
weeks = pd.DataFrame({"Move": moves.groupby(moves.index.to_period("W-FRI").end_time.normalize()).mean()})
weeks["Releases"] = releases.groupby(releases["Date"].dt.to_period("W-FRI").dt.end_time.dt.normalize()).size().reindex(weeks.index).fillna(0)
weeks["Busy"] = weeks.groupby(weeks.index.to_period("Q"))["Releases"].rank(ascending=False, method="first") <= 5
index_moves = weeks.groupby("Busy")["Move"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ers-moves" src="/assets/data/article-charts.json" label="Average daily move of S&P 500 members from ten trading days before to ten after their earnings release, and of the S&P 500 in busy and quiet reporting weeks, 2000 to 2025" code=code_moves mcp="For every earnings release of the S&P 500 members from 2000 to 2025 (the members at each month-end, including companies that left the index later), what was the average absolute daily return of the company from ten trading days before to ten after the release? And what was the average absolute daily return of the S&P 500 index ^GSPC in the five weeks of each quarter with the most releases, and in the other weeks?" %}

**A company's shares moved about twice as much around its report, while the S&P 500 moved about 0.8% on the average day in both busy and quiet weeks.**

A report is large news for one company and small news for the index, because each company has a small weight and the surprises point in both directions. If reports carried much news about the whole market, the index would swing more in the busy weeks, and it didn't. My reading is that most of what a report tells is about the company itself, and that is the part a portfolio of 500 shares spreads out.

## The Index Earned No More in the Busy Weeks

The return is the other half of the question. If a lot of good news came out at once in earnings season, or if investors wanted to be paid for the extra news, the index should have done better in the busy weeks:

{% capture code_weeks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-06", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31")

# every earnings release of a company that was a member at the month-end before it
releases = toolkit.get_earnings_calendar().reset_index().iloc[:, :2]
releases.columns = ["Ticker", "Date"]
releases["Date"] = pd.to_datetime(releases["Date"].astype(str))
releases = releases.drop_duplicates(["Ticker", "Date"])
releases = releases[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(releases["Ticker"], releases["Date"])]]
releases = releases[(releases["Date"] >= "2000-01-01") & (releases["Date"] <= "2025-12-31")]

# the S&P 500's weekly return (Friday to Friday) and the number of releases in each week
index = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1999-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
close = index.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
weeks = pd.DataFrame({"Return": close.resample("W-FRI").last().pct_change().loc["2000-01-07":]})
weeks["Releases"] = releases.groupby(releases["Date"].dt.to_period("W-FRI").dt.end_time.dt.normalize()).size().reindex(weeks.index).fillna(0)

# the five weeks of each quarter with the most releases against the other weeks
weeks["Busy"] = weeks.groupby(weeks.index.to_period("Q"))["Releases"].rank(ascending=False, method="first") <= 5
periods = {"2000 to 2025": ("2000", "2025"), "2000 to 2012": ("2000", "2012"), "2013 to 2025": ("2013", "2025")}
average = pd.DataFrame({label: weeks.loc[a:b].groupby("Busy")["Return"].mean() for label, (a, b) in periods.items()}).T
average.columns = ["Other weeks", "Five busiest weeks of each quarter"]
```
{% endcapture %}
{% include ft-chart.html id="ers-weeks" src="/assets/data/article-charts.json" label="Average weekly return of the S&P 500 in the five busiest reporting weeks of each quarter and in the other weeks, 2000 to 2025, 2000 to 2012 and 2013 to 2025" code=code_weeks mcp="Using the earnings calendar of the S&P 500 members (the members at each month-end, including companies that left the index later) and the weekly closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the average weekly return of the index in the five weeks of each quarter with the most releases, and in the other weeks, from 2000 to 2025, 2000 to 2012 and 2013 to 2025?" %}

**From 2000 to 2025 the S&P 500 earned about the same in busy and quiet weeks, a little over 0.1% a week, and the small gap between them could simply be chance.**

Both halves of the period tell the same story, the weak years to 2012 and the strong years after it. Over 26 years, earnings season was neither a good nor a bad time to hold the index.

## Reporting Companies Beat the Rest Until 2007

The research that made earnings weeks interesting to investors is about single shares. Andrea Frazzini and Owen Lamont found that shares tend to rise around their own scheduled report, also in large companies and as far back as 1927.[^fl] Pavel Savor and Mungo Wilson linked that extra return to the news a report gives about the rest of the market.[^sw] To measure it in the S&P 500, I compared each company's return from the day before to the day after its report with the average return of the members that did not report on those days:

{% capture code_premium %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-06", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings release of a company that was a member at the month-end before it
releases = toolkit.get_earnings_calendar().reset_index().iloc[:, :2]
releases.columns = ["Ticker", "Date"]
releases["Date"] = pd.to_datetime(releases["Date"].astype(str))
releases = releases.drop_duplicates(["Ticker", "Date"])
releases = releases[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(releases["Ticker"], releases["Date"])]]
releases = releases[(releases["Date"] >= "2000-01-01") & (releases["Date"] <= "2025-12-31")]

# daily returns of the members, without price errors
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.to_timestamp()
prices = prices.drop(columns=["Benchmark", "EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")
returns = prices.pct_change(fill_method=None)
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
undone = (prices.shift(-5) / prices.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95)).loc["2000":"2025"]

# which shares were members on each day (at the month-end before)
column = {ticker: i for i, ticker in enumerate(returns.columns)}
member = np.zeros(returns.shape, bool)
month_before = returns.index.to_period("M") - 1
for month in month_before.unique():
    rows = np.where(month_before == month)[0]
    member[np.ix_(rows, [column[t] for t in members.get(month, ()) if t in column])] = True

# the three trading days around each release (day 0 is the first trading day on or after it)
events = releases[releases["Ticker"].isin(column)].copy()
events["Day"] = returns.index.searchsorted(events["Date"].to_numpy())
events = events[(events["Day"] >= 10) & (events["Day"] + 10 < len(returns))]
window = np.zeros(returns.shape, bool)
for t, d in zip(events["Ticker"], events["Day"]):
    window[d - 1 : d + 2, column[t]] = True

# a company's return around its release minus the average of the members without a release on those days
values = returns.to_numpy()
others = np.nanmean(np.where(member & ~np.isnan(values) & ~window, values, np.nan), axis=1)
gap = values - others[:, None]
events["Gap"] = [gap[d - 1 : d + 2, column[t]].sum() for t, d in zip(events["Ticker"], events["Day"])]
events = events.dropna(subset=["Gap"])

# averaged per quarter, then over the quarters of each year
by_quarter = events.groupby(events["Date"].dt.to_period("Q"))["Gap"].mean()
by_year = by_quarter.groupby(by_quarter.index.year).mean()
before, after = by_quarter[by_quarter.index.year <= 2007].mean(), by_quarter[by_quarter.index.year >= 2008].mean()
```
{% endcapture %}
{% include ft-chart.html id="ers-premium" src="/assets/data/article-charts.json" label="Average return of S&P 500 members from the day before to the day after their earnings release, minus the other members, per year, 2000 to 2025" code=code_premium mcp="For every earnings release of the S&P 500 members from 2000 to 2025 (the members at each month-end, including companies that left the index later), what was the company's return from the day before to the day after the release minus the average return of the members without a release on those days, averaged per year, and how large was it from 2000 to 2007 and from 2008 to 2025?" %}

**From 2000 to 2007 a reporting company beat the other members by about 0.4% over the three days around its report. From 2008 to 2025 that lead was gone.**

The early lead was steady, and too steady to be chance. After 2007 it came and went from year to year, and on average nothing was left. Frazzini and Lamont's paper came out in 2007, and David McLean and Jeffrey Pontiff found that many patterns in share prices shrank after they were published.[^mp] This may be one more, but that is my reading: the data shows when the lead faded, not why.

Part of the early lead comes from the data. The release dates before 2008 miss many companies that later left the index, so the early years lean towards the survivors, which may also have had better news. That explains a part of the lead, not all of it: among only the companies that reported both before and after 2008, it still went from about 0.4% to nothing. The test also counts only the three days around each report, while Frazzini and Lamont found the premium is not confined to them, and in the same shares the [post-earnings announcement drift](/articles/post-earnings-announcement-drift) faded too.

## No Way of Counting the Season Finds a Clear Gap

A few weeks decide an average of 26 years, so it matters where the worst ones fall. The week of October 2008 in which the index lost almost a fifth came just before the season, and most of the fall of March 2020 came in the quiet weeks at the end of the quarter. The release dates also start in 2000, so to look further back, and as a second way of counting, I took the third to the seventh week after each quarter end, the weeks in which most reports came:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# the S&P 500's weekly return (Friday to Friday) from 1950
index = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1950-01-03", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
close = index.get_historical_data(period="daily")["Close"].squeeze()
close.index = close.index.to_timestamp()
weeks = pd.DataFrame({"Return": close.resample("W-FRI").last().pct_change().loc["1950-01-13":"2025-12-31"]})

# earnings season: the third to the seventh week after each quarter end
quarter_end = weeks.index.to_period("Q").start_time - pd.Timedelta(days=1)
weeks["Season"] = (((weeks.index - quarter_end).days - 1) // 7 + 1).isin([3, 4, 5, 6, 7])
recent = weeks.loc["2000":]
calm = recent[~recent.index.year.isin([2008, 2009, 2020])]

checks = pd.DataFrame({
    "1950 to 1974": weeks.loc["1950":"1974"].groupby("Season")["Return"].mean(),
    "1975 to 1999": weeks.loc["1975":"1999"].groupby("Season")["Return"].mean(),
    "2000 to 2025": recent.groupby("Season")["Return"].mean(),
    "Without crisis years": calm.groupby("Season")["Return"].mean(),  # 2000 to 2025 without 2008, 2009 and 2020
}).T
checks.columns = ["Other weeks", "Earnings season"]
```
{% endcapture %}
{% include ft-chart.html id="ers-checks" src="/assets/data/article-charts.json" label="Average weekly return of the S&P 500 in and outside earnings season, 1950 to 1974, 1975 to 1999, 2000 to 2025 and 2000 to 2025 without 2008, 2009 and 2020" code=code_checks mcp="Using the weekly closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1950 to 2025, what was the average weekly return in the third to seventh week after the end of each calendar quarter, and in the other weeks, for 1950 to 1974, 1975 to 1999, 2000 to 2025 and 2000 to 2025 without 2008, 2009 and 2020?" %}

**Counted this way, the season's weeks did a little better than the other weeks from 2000 to 2025, but the gap could simply be chance.**

Without 2008, 2009 and 2020 most of that gap disappears, so most of it comes from where the crisis weeks happened to fall. The half-century before 2000 shows no pattern either, with the season a little worse from 1950 to 1974 and a little better from 1975 to 1999. Whichever way the season is counted, the gap stays small and changes sign, which is what a gap that is mostly chance looks like.

## What This Means for a Portfolio Manager

Earnings season is a time of news for single companies and an ordinary time for the index. From 2000 to 2025 a company's shares moved about twice as much as usual around its report, while the S&P 500 moved and earned about the same in busy and quiet weeks. So the report date is a risk of each single holding, and it weighs more in a portfolio with a few large positions than in one that holds the whole index. For the index itself the calendar gives no reason to change an allocation. The lead that reporting companies had over the other shares belonged to the years before 2008, and part of it to the data. What would change this reading is that lead coming back after 2025, or busy weeks in which the index starts to swing clearly more than in quiet ones.

[^beaver]: [William Beaver, The Information Content of Annual Earnings Announcements, Journal of Accounting Research, 1968](https://doi.org/10.2307/2490070){:target="_blank"}
[^sw]: [Pavel Savor and Mungo Wilson, Earnings Announcements and Systematic Risk, Journal of Finance, 2016](https://doi.org/10.1111/jofi.12361){:target="_blank"}
[^fl]: [Andrea Frazzini and Owen Lamont, The Earnings Announcement Premium and Trading Volume, working paper, December 2006 (NBER Working Paper 13090, 2007)](https://pages.stern.nyu.edu/~afrazzin/pdf/The%20earnings%20announcement%20premium%20and%20trading%20volume%20-%20Frazzini%20and%20Lamont.pdf){:target="_blank"}
[^mp]: [R. David McLean and Jeffrey Pontiff, Does Academic Research Destroy Stock Return Predictability?, Journal of Finance, 2016](https://doi.org/10.1111/jofi.12365){:target="_blank"}

### Data and method

**Source:** the S&P 500 members at every month-end from June 1999 to November 2025 and their earnings release dates and daily share prices from 1998 to December 2025, via FinancialModelingPrep, and the daily closing prices of the S&P 500 index (^GSPC) from January 1950 to December 2025, via Yahoo Finance.

**How the series is built:** a release counts when the company was in the S&P 500 at the month-end before it, so companies that left the index later count while they were members, where the calendar holds their dates; there are 42,768 such releases from 2000 to 2025. A week runs from Saturday to Friday and its return is the index's change from Friday's close to the next Friday's close. The busy weeks are the five weeks of each calendar quarter with the most releases, which held 84% of them; the other eight weeks are quiet. The daily move is the absolute daily change, up or down.

**What I did to it:** for the shares I used adjusted closing prices and removed price errors (stale prices that jump, jumps that are undone within a week, and moves above 100% or below -95%), and left out six tickers whose price history belongs to a later company with the same symbol. Day 0 is the first trading day on or after the release date, as the data doesn't say whether a company reported before the open or after the close. The gap around a release is the company's return over days -1 to +1 minus the equally weighted return of the members without a release on those days, averaged per quarter and then over the quarters, so that the busier recent quarters don't weigh more. Before 2000 earnings season is the third to the seventh week after each quarter end, the five weeks that held 82% of the releases from 2000 to 2025. Gaps are compared with a t-value (Welch for the weekly returns, over quarters for the gap around releases), and I call a gap too large to be chance from a t-value of 2; the values are in the charts' notes.

**Limits:** the calendar holds about 280 releases a quarter in 2000 and about 500 in 2025, as it misses many companies that later left the index; the 351 companies with releases both before and after 2008 show the same fade, and a placebo on 2008 to 2015 suggests the survivor lean adds about a tenth of a percentage point to the gap. The index return is a price return without dividends, which adds about the same small amount to every week. The test covers large US companies and the index as a whole; it says nothing about small companies, sectors or the peers of a reporting company, and daily prices can't show what happened within the day.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members, the earnings calendar and the prices ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Brad Barber, Emmanuel De George, Reuven Lehavy and Brett Trueman, [The Earnings Announcement Premium Around the Globe](https://doi.org/10.1016/j.jfineco.2012.10.006){:target="_blank"} (Journal of Financial Economics, 2013), on the premium in other countries. For another pattern tied to the calendar of company news, [the dividend signalling test](/articles/dividend-signaling-earnings).

{% include ft-charts-script.html %}
