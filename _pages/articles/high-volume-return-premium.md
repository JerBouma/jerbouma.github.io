---
title: "Volume Spikes Tested: A Small Premium That Faded After 2001"
seo_title: "High-Volume Return Premium: Do Volume Spikes Predict Returns?"
date: 2038-05-25 15:00:00 +0200
last_modified_at: 2038-05-25
permalink: /articles/high-volume-return-premium
excerpt: "From 1991 to the middle of 2001, S&P 500 shares that had just had one of their busiest days beat those that had one of their quietest by about 0.3% over the next month. After the idea was published that lead shrank to about 0.1%, and trading costs took more than it paid in both periods."
description: "The high-volume return premium tested on the S&P 500, 1991 to 2025: busy days came before a small lead until 2001 that faded and never covered costs."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A share that suddenly trades far more than usual gets noticed, and a 2001 study found that such shares went on to rise in the month after. I looked at whether that held for the largest US companies, and whether it lasted."
key_points:
  - "From 1991 to June 2001, S&P 500 members that had one of their busiest days of the past ten weeks beat those that had one of their quietest by about 0.3% over the next month, nearly all of it in the first week."
  - "From July 2001, after the study was published, the lead shrank to about 0.1% a month, small enough to be chance. The fall was clearest in the first week after a busy day."
  - "A portfolio that bought the busy shares and sold the quiet ones traded about 60 times its size a year, so a cost of 0.1% a trade took about 6% a year, more than it earned in either period."
cover:
  image: /assets/images/articles/high-volume-return-premium/cover.jpg
  alt: "Black-and-white photo of a dense crowd of men in shirts and ties packed around one trader on the floor of the Amsterdam stock exchange, with telephones and papers at a trading post in the top left."
  credit: "Crowd on the Amsterdam stock exchange after trading in Kluwer shares was halted, Bart Molendijk for Anefo, 30 July 1987, CC0 (Nationaal Archief, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Drukte_op_Amsterdamse_effectenbeurs_i.v.m._stop_aandeelhandel_Kluwer_(i.v.m._ove,_Bestanddeelnr_934-0421.jpg"
  position: "50% 40%"
  creator: "Bart Molendijk (Anefo)"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From 1991 to the middle of 2001, shares in the S&P 500 that had just had one of their busiest trading days of the past ten weeks went on to beat the shares that had one of their quietest by about 0.3% over the next month. That is close to 4% a year, from a signal anyone could read in the daily volume figures.

Do volume spikes predict returns? For the largest US companies they did, a little, until 2001. In June 2001 Simon Gervais, Ron Kaniel and Dan Mingelgrin published the pattern as the high-volume return premium, and from then on the lead shrank to about 0.1% a month, small enough to be chance. In neither period did it cover the cost of trading on it. That fits what the textbook expects of public information in heavily traded shares: it can carry a small edge for a while, but rarely one that is left after costs.

The test covers the members of the S&P 500 only, the companies that are easiest to trade and most closely watched, so it says little about smaller companies, where a burst of trading adds more to how visible a share is. I use the daily volume and return of the members of the index from 1991 to 2025 that are in the data, about a third of them in the early 1990s and nearly all from 2016, including companies that later left it.

## A Busy Day Came Before a Better Month, Until 2001

The idea is about attention. Gervais, Kaniel and Mingelgrin found that "stocks experiencing unusually high (low) trading volume over a day or a week tend to appreciate (depreciate) over the course of the following month", and argued that a burst of trading makes a share more visible, so that more investors consider buying it afterwards.[^gkm] A day of unusual volume says that something drew traders to the share, without saying whether the news was good or bad.

I call a day high-volume when a member's volume was among the highest tenth of the 50 trading days ending with it, about ten weeks, and low-volume when it was among the lowest tenth. Comparing a share with its own recent past means a busy day for a quiet company counts as much as one for Apple. Before 2001 the gap between the two opened within days, and after it opened far less:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
month_ends = pd.period_range("1990-12", "2025-11", freq="M")
members = {month + 1: list(discovery.get_index_constituents("S&P 500", date=month.to_timestamp(how="end").strftime("%Y-%m-%d")).index) for month in month_ends}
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

# high-volume and low-volume days: the top and bottom tenth of the 50 trading days ending with the day
volume = prices["Volume"].reindex_like(returns)
volume = volume.where((volume > 0) & returns.notna())
rank = volume.rolling(50, min_periods=50).rank()
full = volume.notna().rolling(50).sum() == 50
high, low = (rank > 45) & full, (rank <= 5) & full

# members at the previous month-end that trade the next day
month = returns.index.to_period("M")
member = pd.DataFrame(False, index=returns.index, columns=returns.columns)
for m in month.unique():
    member.loc[month == m, [t for t in members.get(m, []) if t in member.columns]] = True
base = member & full & returns.notna().shift(-1, fill_value=False)
high_count, low_count = (base & high).sum(axis=1), (base & low).sum(axis=1)

# days from 1991 with 50 trading days after them and at least ten names in each group
days = returns.index
keep = (days >= "1991-01-01") & (np.arange(len(days)) < len(days) - 50) & (high_count >= 10).values & (low_count >= 10).values

# the return from the close of the day, high-volume minus low-volume members; a company that leaves the data is cash from then on
value = (1 + returns.fillna(0)).cumprod()
gap = {}
for h in range(1, 51):
    ahead = value.shift(-h) / value - 1
    gap[h] = (ahead.where(base & high).mean(axis=1) - ahead.where(base & low).mean(axis=1))[keep]

periods = {"1991 to June 2001": ("1991-01-01", "2001-06-30"), "July 2001 to 2025": ("2001-07-01", "2025-12-31")}
path = pd.DataFrame({name: {h: g.loc[start:end].mean() for h, g in gap.items()} for name, (start, end) in periods.items()})
```
{% endcapture %}
{% include ft-chart.html id="hvp-path" src="/assets/data/article-charts.json" label="Average return of high-volume minus low-volume S&P 500 members in the 50 trading days after the day, 1991 to June 2001 and July 2001 to 2025" code=code_path mcp="What was the percentile of the daily volume of Apple AAPL, Microsoft MSFT and JPMorgan JPM within the last 50 trading days on each trading day of December 2025, using the transform percentile:50, and on which days was it in the top tenth?" %}

**Before July 2001, a high-volume day came before a lead of about 0.3% over the next 20 trading days against a low-volume day.** About two thirds of it came from the busy shares beating the others and a third from the quiet shares falling behind, much as the study described. With about ten years of daily data, that is too large to be chance.

But nearly all of it came in the first week. After five trading days the gap was about as large as it would be a month later, and it did not grow after that.

From July 2001 the lead over the next month was about 0.1%, less than a third of what it had been and small enough to be chance. The fall in the first week is far too large to be chance, while over the whole month it is less certain, because a month of returns is much noisier than a week. The split at the paper is also close to the switch of the US exchanges to prices in cents, completed in April 2001, which made trading cheaper, so the data shows when the lead faded but not why.

## Trading Costs Took More Than the Lead Paid

A lead that comes within a week has to be traded often to be collected. I built a portfolio that each day buys the members that just had a high-volume day and sells those that had a low-volume day, with equal amounts in each, and holds every pick for 20 trading days. Before costs a dollar in it grew to about $1.55 by the middle of 2001, and after that it gained mostly in one jump during the financial crisis:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
month_ends = pd.period_range("1990-12", "2025-11", freq="M")
members = {month + 1: list(discovery.get_index_constituents("S&P 500", date=month.to_timestamp(how="end").strftime("%Y-%m-%d")).index) for month in month_ends}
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

# high-volume and low-volume days: the top and bottom tenth of the 50 trading days ending with the day
volume = prices["Volume"].reindex_like(returns)
volume = volume.where((volume > 0) & returns.notna())
rank = volume.rolling(50, min_periods=50).rank()
full = volume.notna().rolling(50).sum() == 50
high, low = (rank > 45) & full, (rank <= 5) & full

month = returns.index.to_period("M")
member = pd.DataFrame(False, index=returns.index, columns=returns.columns)
for m in month.unique():
    member.loc[month == m, [t for t in members.get(m, []) if t in member.columns]] = True
base = member & full & returns.notna().shift(-1, fill_value=False)
high_count, low_count = (base & high).sum(axis=1), (base & low).sum(axis=1)
days = returns.index
valid = pd.Series((days >= "1991-01-01") & (np.arange(len(days)) < len(days) - 50) & (high_count >= 10).values & (low_count >= 10).values, index=days)

# each day buy the high-volume members and sell the low-volume ones, each pick held for 20 trading days
weights = {}
for side, flag, count in (("long", high, high_count), ("short", low, low_count)):
    pick = (base & flag).astype(float).div(count.where(count > 0), axis=0).fillna(0)
    pick[~valid] = 0.0
    held = pick.rolling(20, min_periods=1).sum().shift(1)
    live = valid.astype(float).rolling(20, min_periods=1).sum().shift(1)
    weights[side] = held.div(live.where(live > 0), axis=0).fillna(0)
daily = returns.fillna(0)
long_short = (weights["long"] * daily).sum(axis=1) - (weights["short"] * daily).sum(axis=1)
turnover = weights["long"].diff().abs().sum(axis=1) + weights["short"].diff().abs().sum(axis=1)

start = valid[valid].index[0] + pd.Timedelta(days=45)
long_short, turnover = long_short.loc[start:], turnover.loc[start:]
after_costs = long_short - 0.001 * turnover  # 0.1% of every amount bought or sold
value = pd.DataFrame({"Before costs": (1 + long_short).cumprod(), "After costs": (1 + after_costs).cumprod()})
value = value.groupby(value.index.to_period("M")).last()


def per_year(x):
    return (1 + x).prod() ** (252 / len(x)) - 1


return_a_year = pd.DataFrame({
    "1991 to June 2001": {"Before costs": per_year(long_short.loc[:"2001-06-30"]), "After costs": per_year(after_costs.loc[:"2001-06-30"])},
    "July 2001 to 2025": {"Before costs": per_year(long_short.loc["2001-07-01":]), "After costs": per_year(after_costs.loc["2001-07-01":])},
})
times_traded_a_year = turnover.mean() * 252
```
{% endcapture %}
{% include ft-chart.html id="hvp-value" src="/assets/data/article-charts.json" label="Value of one dollar in a portfolio that buys S&P 500 members after a high-volume day and sells them after a low-volume day, before and after costs, and its return a year before and after July 2001, 1991 to 2025" code=code_value mcp="What were the daily close and volume of Microsoft MSFT, Exxon Mobil XOM and Procter and Gamble PG from October to December 2025, and on which days was the volume of each in the top tenth of its last 50 trading days, using the transform percentile:50?" %}

**Before costs the portfolio earned about 4% a year until June 2001 and about 2% a year after it.** The second figure rests on the financial crisis. It gained about 28% in 2008, the year Lehman Brothers failed, and 15% in 2009, and without those two years it earned less than half a percent a year. In those years most shares were busy at once, so the portfolio held few names, and a handful of banks and insurers whose shares swung hard, such as CIT and AIG, made most of the gain.

Because every pick is replaced within a month, the portfolio traded about 60 times its own size a year on its long and short side together. At 0.1% of every amount bought or sold, a modest cost for shares as liquid as these, that took about 6% a year. After those costs the portfolio lost money in both periods, about 2% a year before July 2001 and 4% after, so even in the years when the premium was real, trading on it cost more than it paid.

## A Week Instead of a Day Gave a Smaller Lead

The first trap is the choice of rule. The study tested a busy day and a busy week, and I picked a window of 50 days. Measured on weeks instead, against the 50 or the 10 weeks before, the lead before 2001 over the next four weeks was about half as large, and small enough to be chance. After 2001 it was close to zero in both versions:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
month_ends = pd.period_range("1990-12", "2025-11", freq="M")
members = {month + 1: list(discovery.get_index_constituents("S&P 500", date=month.to_timestamp(how="end").strftime("%Y-%m-%d")).index) for month in month_ends}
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
volume = prices["Volume"].reindex_like(returns)
volume = volume.where((volume > 0) & returns.notna())

month = returns.index.to_period("M")
member = pd.DataFrame(False, index=returns.index, columns=returns.columns)
for m in month.unique():
    member.loc[month == m, [t for t in members.get(m, []) if t in member.columns]] = True
periods = {"1991 to June 2001": ("1991-01-01", "2001-06-30"), "July 2001 to 2025": ("2001-07-01", "2025-12-31")}

# the same test on weeks: the average daily volume of a week against the 50 or 10 weeks ending with it
week = returns.index.to_period("W-FRI")
trading_days = returns.notna().groupby(week).sum()
weekly_return = ((1 + returns.fillna(0)).groupby(week).prod() - 1).where(trading_days > 0)
weekly_volume = (volume.groupby(week).sum(min_count=1) / trading_days.where(trading_days > 0)).where(volume.notna().groupby(week).sum() == trading_days)
weekly_member = member.groupby(week).first()
value = (1 + weekly_return.fillna(0)).cumprod()
next_four_weeks = value.shift(-4) / value - 1

gap = {}
for window in (50, 10):
    top = round(window / 10)
    rank = weekly_volume.rolling(window, min_periods=window).rank()
    full = weekly_volume.notna().rolling(window).sum() == window
    base = weekly_member & full & weekly_return.notna().shift(-1, fill_value=False)
    high, low = base & (rank > window - top), base & (rank <= top)
    spread = (next_four_weeks.where(high).mean(axis=1) - next_four_weeks.where(low).mean(axis=1)).iloc[:-5]
    spread = spread[(high.sum(axis=1) >= 10) & (low.sum(axis=1) >= 10)]
    spread.index = spread.index.start_time
    gap[f"A week, {window}-week window"] = {name: spread.loc[start:end].mean() for name, (start, end) in periods.items()}
gap = pd.DataFrame(gap).T

# the share of members with 50 trading days of volume in the data, by year
full_days = volume.notna().rolling(50).sum() == 50
covered = (member & full_days).groupby(month).any().sum(axis=1) / member.groupby(month).any().sum(axis=1)
coverage = covered.groupby(covered.index.year).mean().loc[1991:2025]
```
{% endcapture %}
{% include ft-chart.html id="hvp-checks" src="/assets/data/article-charts.json" label="Return of high-volume minus low-volume S&P 500 members over about a month, for a day against 50 days and a week against 50 or 10 weeks, before and after July 2001, and the share of members covered by the data, 1991 to 2025" code=code_checks mcp="What was the percentile of the weekly volume of Apple AAPL within its last 50 weeks for each week of 2025, using period weekly and the transform percentile:50?" %}

**Every version gave a smaller lead after 2001 than before, and none gave a lead after 2001 that is more than chance.** The daily rule gave the largest lead before 2001, which is what one would expect from a signal that works within a week: a busy week mixes the busy day with quieter days around it.

The second trap is the early data. In the early 1990s only about a third of the members had prices and volumes in the data, rising to half by 2001 and above 90% from 2016. The missing companies are mostly those that left the index long ago, through a takeover, a failure or a change of name, and they may have behaved differently. So the lead before 2001 rests on the companies that survived long enough to be in the data, and I would treat its size with some caution.

The third trap is the market. The S&P 500 holds the largest and most closely followed US companies, where a burst of trading adds the least to how visible a share already is. Kaniel, Ozoguz and Starks examined 41 countries and found the premium in both developed and emerging markets, with its size tied to the company and country traits that decide how much a burst of attention matters.[^kos] The visibility argument expects a larger lead in smaller companies and in markets with fewer analysts, which this test does not cover.

## What This Means for a Trading Signal

I would read a volume spike in a large US share as a sign that traders paid attention, and little more. Its lead over the next month shrank from about 0.3% before July 2001 to 0.1% after, and in both periods trading on it cost more than it paid. That is what the textbook expects in the most heavily traded shares: a pattern in public data may carry a small edge until it is published and traded, and little after that.

Next to that, volume belongs in a risk or liquidity model as a measure of how much attention and trading a share gets. In the largest US companies it said little about the return that followed.

What would change my mind is a lead of this size that survives costs in smaller companies, where the visibility argument expects it to be larger but trading is also more expensive. A third of a percent in a month matters only if it can be collected for less than it costs to trade.

[^gkm]: [Simon Gervais, Ron Kaniel and Dan H. Mingelgrin, The High-Volume Return Premium, Journal of Finance 56(3), 2001](https://ideas.repec.org/a/bla/jfinan/v56y2001i3p877-919.html){:target="_blank"}
[^kos]: [Ron Kaniel, Arzu Ozoguz and Laura Starks, The High Volume Return Premium: Cross-Country Evidence, Journal of Financial Economics 103(2), 2012](https://ideas.repec.org/a/eee/jfinec/v103y2012i2p255-279.html){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end from December 1990 to November 2025, from the dated index changes of FinancialModelingPrep, and the daily returns and volumes of the companies that were members, where FinancialModelingPrep has them. All data runs to 31 December 2025.

**How the series is built:** a member has a high-volume day when its volume that day is among the 5 highest of the 50 trading days ending with it, and a low-volume day when it is among the 5 lowest. Only members of the index at the previous month-end count, and only days on which at least ten members are in each group. Returns are equal-weighted averages with dividends, from the close of the day, before costs.

**What I did to it:** I removed market holidays, stale prices that jump, price jumps undone within a week and six tickers whose history belongs to a later company with the same symbol, the same cleaning as in [the liquidity premium test](/articles/liquidity-premium-stocks). A company that leaves the data during the holding period counts as cash for the rest of it, so companies that are taken over or fail are not dropped. The split at July 2001 follows the publication of the study in the June 2001 issue of the Journal of Finance. The portfolio holds the picks of the last 20 trading days at once, rebalanced daily, and pays 0.1% of every amount bought or sold. When I say a gap could be chance, its t-value is below 2. The values, with Newey-West standard errors for the overlapping windows, are in the notes of the charts.

**Limits:** coverage of the members is about a third in the early 1990s and rises to above 90% from 2016, so the early years rest on the companies that stayed in the data. The test covers large US companies only. Costs are the same in every year, although trading was far more expensive in the 1990s than after 2001, which makes the result before 2001 look better than it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also has the [relative volume](/projects/financetoolkit/docs/technicals/relative-volume-rvol) of a share against its own average. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Simon Gervais, Ron Kaniel and Dan H. Mingelgrin, [The High-Volume Return Premium](https://ideas.repec.org/a/bla/jfinan/v56y2001i3p877-919.html){:target="_blank"} (Journal of Finance, 2001), the study that named the effect. Ron Kaniel, Arzu Ozoguz and Laura Starks, [The High Volume Return Premium: Cross-Country Evidence](https://ideas.repec.org/a/eee/jfinec/v103y2012i2p255-279.html){:target="_blank"} (Journal of Financial Economics, 2012), the test across 41 countries. R. David McLean and Jeffrey Pontiff, [Does Academic Research Destroy Stock Return Predictability?](https://ideas.repec.org/a/bla/jfinan/v71y2016i1p5-32.html){:target="_blank"} (Journal of Finance, 2016), on what happens to return patterns after they are published.

{% include ft-charts-script.html %}
