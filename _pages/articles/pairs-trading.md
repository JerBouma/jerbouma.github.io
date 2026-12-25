---
title: "Pairs Trading Tested: The Profit Faded After 2002"
seo_title: "Pairs Trading Tested: The Distance Method, 1990 to 2025"
date: 2035-04-03 15:00:00 +0200
last_modified_at: 2035-04-03
permalink: /articles/pairs-trading
excerpt: "Buying the laggard of two S&P 500 shares that used to move together and selling the leader earned about 4.3% a year from 1990 to 2002, before costs. From 2003 to 2025 it earned about 0.9%, and a cost of 0.1% per trade takes all of that."
description: "Pairs trading tested with the Gatev, Goetzmann and Rouwenhorst distance method on S&P 500 members, 1990 to 2025: the profit faded after 2002, costs took the rest."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "When two shares that moved together for a year drift apart, a pairs trader bets they will meet again. A well-known study found that this paid for forty years, so the test is what it earned after the study."
key_points:
  - "Trading the 20 S&P 500 pairs whose prices had stayed closest earned about 4.3% a year from 1990 to 2002 and about 0.9% from 2003 to 2025, before costs, a later return that could simply be chance."
  - "The gap at which a pair opened narrowed from about 8% to under 6%, so a pair that came back together earned less, while one that did not still lost more than 4%."
  - "At a cost of 0.1% per trade the later return turns into a small loss, and pairs of whole US industries never earned more than chance could explain."
cover:
  image: /assets/images/articles/pairs-trading/cover.jpg
  alt: "Painting of two rowers in a long red pair-oared boat on a calm brown river, pulling their oars in the same stroke beside a large stone bridge pier, with a line of trees on the far bank."
  credit: "The Pair-Oared Shell, Thomas Eakins, 1872, Philadelphia Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_pair-oared_shell_thomas_eakins.jpeg"
  position: "45% 62%"
  creator: "Thomas Eakins"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In a paper first circulated in 1999, Evan Gatev, William Goetzmann and Geert Rouwenhorst put a trading rule from Wall Street to the test. Find two shares whose prices moved together for a year, wait until they drift apart, then buy the one that fell behind and sell the one that ran ahead. On US shares from 1962 to 2002, the 20 closest pairs earned about 0.8% a month on the money set aside for them, close to 10% a year.[^ggr]

What did the same rule earn after that? On the members of the S&P 500 it earned about 4.3% a year from 1990 to 2002, before costs, and about 0.9% from 2003 to 2025, which could simply be chance. The rule is a bet that two close substitutes can't stay apart for long, so its record says how quickly prices that drift apart for no lasting reason come back together.

The test is market-neutral, so it says nothing about whether shares beat bonds, and a market-neutral trade is not a riskless one: it loses when a pair drifts apart for good. I use the daily total returns of the companies that were in the S&P 500 at some point between 1989 and 2025 and have price data, with the members of each date, and Kenneth French's 49 US industries as a second check.

## Two Shares That Moved Together

The rule chooses its pairs over twelve months. It sets the price of every share, with dividends reinvested, to 1 at the start and picks the 20 pairs whose two prices stayed closest. Over the next six months it opens a pair when the gap between the two prices grows to more than twice its usual size of the past year. It buys one dollar of the share that fell behind, sells one dollar of the one that ran ahead, and closes the trade when the two prices cross again. A pair that has not crossed after six months is closed at whatever it is worth.

Exxon Mobil and Chevron were among the pairs the rule chose most often. In the summer of 2007 they drifted apart and came back within a month, while in 2024 they drifted apart and stayed apart:

{% capture code_pair %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["XOM", "CVX"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="2006-05-01", end_date="2024-08-31", rounding=None)

returns = toolkit.get_historical_data(period="daily")["Return"]

# twelve months to choose the pair, six months to trade it; prices with dividends, set to 1 at the start of each
for start in ["2007-05", "2024-03"]:
    start = pd.Period(start, "M")
    formation = (1 + returns.loc[str(start - 12):str(start - 1)]).cumprod()
    trading = (1 + returns.loc[str(start):str(start + 5)]).cumprod()
    band = 2 * (formation["XOM"] - formation["CVX"]).std()
    gap = trading["XOM"] - trading["CVX"]
    opened = gap[gap.abs() > band].index[0]
    side = -1 if gap[opened] > 0 else 1  # sell the share that ran ahead, buy the one that fell behind
    after = gap.loc[opened:]
    crossed = after[after * side >= 0]
    print(start, round(band, 4), opened, crossed.index[0] if len(crossed) else "not crossed")
```
{% endcapture %}
{% include ft-chart.html id="ptd-pair" src="/assets/data/article-charts.json" label="Total-return prices of Exxon Mobil and Chevron over the six months of two pairs trades, from May 2007 and from March 2024" code=code_pair mcp="What was the cumulative total return of Exxon Mobil (XOM) and Chevron (CVX) at each month-end from May to October 2007 and from March to August 2024, and what are the pairs trading statistics of the two over each of those periods (hedge ratio, half-life, z-score and signal)?" %}

The 2007 trade earned about 5% on each dollar bought and sold. The 2024 trade opened two days after Exxon started an arbitration case over the oil field off Guyana that it runs. It claimed a right to buy Hess's share of the field first, which put Chevron's purchase of Hess at risk.[^hess] Exxon kept running ahead, and when the six months were up the trade had lost about a tenth. The link is my reading of the timing, and the data doesn't show the cause. Either way, the risk of the strategy sits in pairs like this one, which drift apart because something real has changed.

## About 4.3% a Year Until 2002, Under 1% After

The test runs the rule every month on the members of the S&P 500 at that time, so that six portfolios started one month apart are traded side by side, as in the paper. The return counts every chosen pair as one dollar of capital, also when it never opens, which the paper calls the return on committed capital.

Most of the return came before 2003:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the members of the S&P 500 at the end of every June and December, including those that left it later
snapshots = {}
for year in range(1989, 2026):
    for day in ["06-30", "12-31"]:
        constituents = discovery.get_index_constituents(index="S&P 500", date=f"{year}-{day}")
        snapshots[pd.Timestamp(f"{year}-{day}")] = set(constituents.index)

toolkit = Toolkit(sorted(set().union(*snapshots.values())), api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31", rounding=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
returns.index = returns.index.to_timestamp()
# data errors treated as missing: daily moves beyond 50%, and jumps of more than 25% undone the next day
following = returns.shift(-1)
spike = (returns.abs() > 0.25) & (np.sign(returns) != np.sign(following)) & (((1 + returns) * (1 + following) - 1).abs() < 0.05)
returns = returns.mask((returns.abs() > 0.5) | spike | spike.shift(1, fill_value=False))

# second share classes, so that a company is never paired with itself
second_class = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}


def members(day):
    latest = max(date for date in snapshots if date <= day)
    return [ticker for ticker in snapshots[latest] if ticker not in second_class]

def pairs_trading(returns, members=None, pairs=20, formation=12, trading=6, trigger=2.0, wait=0, cost=0.0):
    """Gatev, Goetzmann and Rouwenhorst (2006): monthly return on committed capital and the list of trades."""
    months = returns.index.to_period("M").unique()
    payoffs, trades = {}, []
    for i in range(formation, len(months) - trading + 1):
        form = returns.loc[str(months[i - formation]):str(months[i - 1])]
        names = form.columns[form.notna().all()]
        if members is not None:  # only the index members at the end of the formation period
            names = names.intersection(members(months[i - 1].end_time))
        form = form[names]
        trade = returns.loc[str(months[i]):str(months[i + trading - 1]), names]
        # pairs with the smallest sum of squared differences between normalised prices
        price = (1 + form).cumprod().to_numpy()
        square = (price**2).sum(axis=0)
        distance = square[:, None] + square[None, :] - 2 * price.T @ price
        upper = np.triu_indices(len(names), 1)
        best = np.argsort(distance[upper])[:pairs]
        r = trade.to_numpy()
        alive = ~np.isnan(r)
        r = np.nan_to_num(r)
        level = np.cumprod(1 + r, axis=0)
        days = len(r)
        payoff = np.zeros((days, pairs))
        for j, (a, b) in enumerate(zip(upper[0][best], upper[1][best])):
            band = trigger * (price[:, a] - price[:, b]).std()
            spread = level[:, a] - level[:, b]
            side, opening, closing = 0, None, None
            for t in range(days):
                if side:
                    buy, sell = (b, a) if side < 0 else (a, b)
                    payoff[t, j] = held_long * r[t, buy] - held_short * r[t, sell]
                    gain += payoff[t, j]
                    held_long, held_short = held_long * (1 + r[t, buy]), held_short * (1 + r[t, sell])
                    stopped = not (alive[t, a] and alive[t, b]) or (t + 1 < days and not (alive[t + 1, a] and alive[t + 1, b]))
                    if closing is None and spread[t] * side >= 0:  # the prices crossed
                        closing = t + wait
                    if (closing is not None and t >= closing) or stopped or t == days - 1:
                        payoff[t, j] -= 2 * cost
                        trades.append({"start": months[i], "pair": (names[a], names[b]), "converged": closing is not None,
                                       "gain": gain - 4 * cost, "gap": abs(spread[t_open]),
                                       "opened": trade.index[t_open], "closed": trade.index[t]})
                        side, closing = 0, None
                        if stopped:
                            break
                    continue
                if opening is not None:
                    if t >= opening:
                        side, held_long, held_short, gain, t_open, opening = signal, 1.0, 1.0, 0.0, t, None
                        payoff[t, j] -= 2 * cost
                    continue
                if t < days - 1 - wait and alive[t, a] and alive[t, b] and abs(spread[t]) > band:
                    signal = -1 if spread[t] > 0 else 1  # sell the share that rose, buy the one that fell
                    if wait:
                        opening = t + wait
                    else:
                        side, held_long, held_short, gain, t_open = signal, 1.0, 1.0, 0.0, t
                        payoff[t, j] -= 2 * cost
        payoffs[months[i]] = pd.Series(payoff.mean(axis=1), index=trade.index)
    payoffs = pd.concat(payoffs, axis=1)
    # six portfolios started one month apart run side by side; each month's return is their average
    monthly = payoffs.groupby(payoffs.index.to_period("M")).sum(min_count=1).mean(axis=1)
    return monthly, pd.DataFrame(trades)

monthly, trades = pairs_trading(returns, members=members)
day_later, _ = pairs_trading(returns, members=members, wait=1)

# average return per year, and the return per calendar year
for start, end in [("1990-01", "2002-12"), ("2003-01", "2025-12")]:
    print(start, end, round(monthly.loc[start:end].mean() * 12, 4), round(day_later.loc[start:end].mean() * 12, 4))
monthly = monthly.loc["1990-01":"2025-12"]
print(monthly.groupby(monthly.index.year).apply(lambda m: (1 + m).prod() - 1).round(4))
```
{% endcapture %}
{% include ft-chart.html id="ptd-periods" src="/assets/data/article-charts.json" label="Average return per year of the 20 closest pairs of S&P 500 shares, 1990 to 2002 and 2003 to 2025, and per year from 1990 to 2025" code=code_periods mcp="Which companies were in the S&P 500 on 31 December 2002 and on 31 December 2015, and what are the pairs trading statistics (hedge ratio, half-life, cointegration p-value and z-score) of the utilities American Electric Power, Xcel Energy, WEC Energy, CMS Energy and DTE Energy from daily prices in 2024 and 2025?" %}

**From 1990 to 2002 the rule earned about 4.3% a year, and from 2003 to 2025 about 0.9%.** The first is too large to be chance, the second could simply be chance. Trading a day later, which the paper used to take out the effect of shares closing at the buying or the selling price, lowers both a little and changes nothing in that picture.

The earlier return is about half the paper's, partly because the years after 1988 were already weaker in the paper itself. Its own split of the sample shows the return falling to about a third of its level before 1989. Next to that, the S&P 500 holds only large companies, which tend to price news faster than the smaller ones in the paper's sample.

After 2002 its two best years came when the market was in trouble: 2020, when the pandemic shut down economies, and 2008, in the financial crisis. That fits the paper and a later study by Binh Do and Robert Faff, who found that the strategy "performs strongly during periods of prolonged turbulence".[^df] Apart from that it hardly moved with the market at all.

## Closer Pairs, Smaller Gains

Why did the return shrink? A pair that came back together earned money and one that did not lost money, so there are three things that can have changed: how often a pair opened, how many came back, and how much each won or lost.

The gap at which a pair opened became smaller, while the loss on a pair that did not come back stayed about the same:

{% capture code_trades %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the members of the S&P 500 at the end of every June and December, including those that left it later
snapshots = {}
for year in range(1989, 2026):
    for day in ["06-30", "12-31"]:
        constituents = discovery.get_index_constituents(index="S&P 500", date=f"{year}-{day}")
        snapshots[pd.Timestamp(f"{year}-{day}")] = set(constituents.index)

toolkit = Toolkit(sorted(set().union(*snapshots.values())), api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31", rounding=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
returns.index = returns.index.to_timestamp()
# data errors treated as missing: daily moves beyond 50%, and jumps of more than 25% undone the next day
following = returns.shift(-1)
spike = (returns.abs() > 0.25) & (np.sign(returns) != np.sign(following)) & (((1 + returns) * (1 + following) - 1).abs() < 0.05)
returns = returns.mask((returns.abs() > 0.5) | spike | spike.shift(1, fill_value=False))

# second share classes, so that a company is never paired with itself
second_class = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}


def members(day):
    latest = max(date for date in snapshots if date <= day)
    return [ticker for ticker in snapshots[latest] if ticker not in second_class]

def pairs_trading(returns, members=None, pairs=20, formation=12, trading=6, trigger=2.0, wait=0, cost=0.0):
    """Gatev, Goetzmann and Rouwenhorst (2006): monthly return on committed capital and the list of trades."""
    months = returns.index.to_period("M").unique()
    payoffs, trades = {}, []
    for i in range(formation, len(months) - trading + 1):
        form = returns.loc[str(months[i - formation]):str(months[i - 1])]
        names = form.columns[form.notna().all()]
        if members is not None:  # only the index members at the end of the formation period
            names = names.intersection(members(months[i - 1].end_time))
        form = form[names]
        trade = returns.loc[str(months[i]):str(months[i + trading - 1]), names]
        # pairs with the smallest sum of squared differences between normalised prices
        price = (1 + form).cumprod().to_numpy()
        square = (price**2).sum(axis=0)
        distance = square[:, None] + square[None, :] - 2 * price.T @ price
        upper = np.triu_indices(len(names), 1)
        best = np.argsort(distance[upper])[:pairs]
        r = trade.to_numpy()
        alive = ~np.isnan(r)
        r = np.nan_to_num(r)
        level = np.cumprod(1 + r, axis=0)
        days = len(r)
        payoff = np.zeros((days, pairs))
        for j, (a, b) in enumerate(zip(upper[0][best], upper[1][best])):
            band = trigger * (price[:, a] - price[:, b]).std()
            spread = level[:, a] - level[:, b]
            side, opening, closing = 0, None, None
            for t in range(days):
                if side:
                    buy, sell = (b, a) if side < 0 else (a, b)
                    payoff[t, j] = held_long * r[t, buy] - held_short * r[t, sell]
                    gain += payoff[t, j]
                    held_long, held_short = held_long * (1 + r[t, buy]), held_short * (1 + r[t, sell])
                    stopped = not (alive[t, a] and alive[t, b]) or (t + 1 < days and not (alive[t + 1, a] and alive[t + 1, b]))
                    if closing is None and spread[t] * side >= 0:  # the prices crossed
                        closing = t + wait
                    if (closing is not None and t >= closing) or stopped or t == days - 1:
                        payoff[t, j] -= 2 * cost
                        trades.append({"start": months[i], "pair": (names[a], names[b]), "converged": closing is not None,
                                       "gain": gain - 4 * cost, "gap": abs(spread[t_open]),
                                       "opened": trade.index[t_open], "closed": trade.index[t]})
                        side, closing = 0, None
                        if stopped:
                            break
                    continue
                if opening is not None:
                    if t >= opening:
                        side, held_long, held_short, gain, t_open, opening = signal, 1.0, 1.0, 0.0, t, None
                        payoff[t, j] -= 2 * cost
                    continue
                if t < days - 1 - wait and alive[t, a] and alive[t, b] and abs(spread[t]) > band:
                    signal = -1 if spread[t] > 0 else 1  # sell the share that rose, buy the one that fell
                    if wait:
                        opening = t + wait
                    else:
                        side, held_long, held_short, gain, t_open = signal, 1.0, 1.0, 0.0, t
                        payoff[t, j] -= 2 * cost
        payoffs[months[i]] = pd.Series(payoff.mean(axis=1), index=trade.index)
    payoffs = pd.concat(payoffs, axis=1)
    # six portfolios started one month apart run side by side; each month's return is their average
    monthly = payoffs.groupby(payoffs.index.to_period("M")).sum(min_count=1).mean(axis=1)
    return monthly, pd.DataFrame(trades)

monthly, trades = pairs_trading(returns, members=members)

# per trade: the gap when the pair opened, the result when the prices crossed and when they did not
trades = trades[trades["start"] >= pd.Period("1990-01", "M")]
trades["period"] = np.where(trades["start"] <= pd.Period("2002-12", "M"), "1990 to 2002", "2003 to 2025")
print(trades.groupby("period")["gap"].mean().round(4))
print(trades.groupby(["period", "converged"])["gain"].mean().round(4))
print(trades.groupby("period")["converged"].mean().round(3))
```
{% endcapture %}
{% include ft-chart.html id="ptd-trades" src="/assets/data/article-charts.json" label="Average gap at opening and average result of the trades of the 20 closest pairs of S&P 500 shares, 1990 to 2002 and 2003 to 2025" code=code_trades mcp="For the utilities Xcel Energy, WEC Energy, CMS Energy and DTE Energy, what are the z-score of the spread, its half-life and the Engle-Granger cointegration p-value of each pair, from daily prices from January 2024 to December 2025?" %}

The prices came back together in a little under half of the trades in both periods, and a pair opened about as often. What changed is the size of the gap: from 2003 the closest pairs were even closer, so the rule opened at a gap of under 6% where it had been 8%. A pair that came back together earned about 6.4% instead of 9%. A pair that didn't still lost about 4.4%, because a gap that keeps growing doesn't care how small it was when the trade opened.

**The losses on pairs that stayed apart did not shrink with the gains.** That leaves very little in between. Close to half of the chosen pairs were two utilities in both periods, regulated companies with steady prices that move with interest rates, which makes them each other's closest match. The paper found the same.

Gatev, Goetzmann and Rouwenhorst named two reasons the return could fall: trading became cheaper, and hedge funds that trade exactly this grew fast after the late 1980s. More traders who close a gap quickly leave smaller gaps for the next one. The data shows that the gaps became smaller, but it can't show who closed them.

## Where It Misleads

### Costs Take the Rest

A pair opens about three times a year, and each trade buys and sells two shares on the way in and two on the way out. At a cost of 0.1% per trade, the return from 2003 turns into a small loss:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the members of the S&P 500 at the end of every June and December, including those that left it later
snapshots = {}
for year in range(1989, 2026):
    for day in ["06-30", "12-31"]:
        constituents = discovery.get_index_constituents(index="S&P 500", date=f"{year}-{day}")
        snapshots[pd.Timestamp(f"{year}-{day}")] = set(constituents.index)

toolkit = Toolkit(sorted(set().union(*snapshots.values())), api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31", rounding=None)

returns = toolkit.get_historical_data(period="daily")["Return"]
returns.index = returns.index.to_timestamp()
# data errors treated as missing: daily moves beyond 50%, and jumps of more than 25% undone the next day
following = returns.shift(-1)
spike = (returns.abs() > 0.25) & (np.sign(returns) != np.sign(following)) & (((1 + returns) * (1 + following) - 1).abs() < 0.05)
returns = returns.mask((returns.abs() > 0.5) | spike | spike.shift(1, fill_value=False))

# second share classes, so that a company is never paired with itself
second_class = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}


def members(day):
    latest = max(date for date in snapshots if date <= day)
    return [ticker for ticker in snapshots[latest] if ticker not in second_class]

def pairs_trading(returns, members=None, pairs=20, formation=12, trading=6, trigger=2.0, wait=0, cost=0.0):
    """Gatev, Goetzmann and Rouwenhorst (2006): monthly return on committed capital and the list of trades."""
    months = returns.index.to_period("M").unique()
    payoffs, trades = {}, []
    for i in range(formation, len(months) - trading + 1):
        form = returns.loc[str(months[i - formation]):str(months[i - 1])]
        names = form.columns[form.notna().all()]
        if members is not None:  # only the index members at the end of the formation period
            names = names.intersection(members(months[i - 1].end_time))
        form = form[names]
        trade = returns.loc[str(months[i]):str(months[i + trading - 1]), names]
        # pairs with the smallest sum of squared differences between normalised prices
        price = (1 + form).cumprod().to_numpy()
        square = (price**2).sum(axis=0)
        distance = square[:, None] + square[None, :] - 2 * price.T @ price
        upper = np.triu_indices(len(names), 1)
        best = np.argsort(distance[upper])[:pairs]
        r = trade.to_numpy()
        alive = ~np.isnan(r)
        r = np.nan_to_num(r)
        level = np.cumprod(1 + r, axis=0)
        days = len(r)
        payoff = np.zeros((days, pairs))
        for j, (a, b) in enumerate(zip(upper[0][best], upper[1][best])):
            band = trigger * (price[:, a] - price[:, b]).std()
            spread = level[:, a] - level[:, b]
            side, opening, closing = 0, None, None
            for t in range(days):
                if side:
                    buy, sell = (b, a) if side < 0 else (a, b)
                    payoff[t, j] = held_long * r[t, buy] - held_short * r[t, sell]
                    gain += payoff[t, j]
                    held_long, held_short = held_long * (1 + r[t, buy]), held_short * (1 + r[t, sell])
                    stopped = not (alive[t, a] and alive[t, b]) or (t + 1 < days and not (alive[t + 1, a] and alive[t + 1, b]))
                    if closing is None and spread[t] * side >= 0:  # the prices crossed
                        closing = t + wait
                    if (closing is not None and t >= closing) or stopped or t == days - 1:
                        payoff[t, j] -= 2 * cost
                        trades.append({"start": months[i], "pair": (names[a], names[b]), "converged": closing is not None,
                                       "gain": gain - 4 * cost, "gap": abs(spread[t_open]),
                                       "opened": trade.index[t_open], "closed": trade.index[t]})
                        side, closing = 0, None
                        if stopped:
                            break
                    continue
                if opening is not None:
                    if t >= opening:
                        side, held_long, held_short, gain, t_open, opening = signal, 1.0, 1.0, 0.0, t, None
                        payoff[t, j] -= 2 * cost
                    continue
                if t < days - 1 - wait and alive[t, a] and alive[t, b] and abs(spread[t]) > band:
                    signal = -1 if spread[t] > 0 else 1  # sell the share that rose, buy the one that fell
                    if wait:
                        opening = t + wait
                    else:
                        side, held_long, held_short, gain, t_open = signal, 1.0, 1.0, 0.0, t
                        payoff[t, j] -= 2 * cost
        payoffs[months[i]] = pd.Series(payoff.mean(axis=1), index=trade.index)
    payoffs = pd.concat(payoffs, axis=1)
    # six portfolios started one month apart run side by side; each month's return is their average
    monthly = payoffs.groupby(payoffs.index.to_period("M")).sum(min_count=1).mean(axis=1)
    return monthly, pd.DataFrame(trades)

periods = [("1990-01", "2002-12"), ("2003-01", "2025-12")]

# after a cost per dollar bought or sold
for cost in [0, 0.0005, 0.001]:
    monthly, _ = pairs_trading(returns, members=members, cost=cost)
    print(cost, [round(monthly.loc[a:b].mean() * 12, 4) for a, b in periods])

# the same shares throughout: the members at the end of 1989 with a price on every day to 2025
fixed = [t for t in members(pd.Timestamp("1989-12-31")) if t in returns.columns and returns[t].loc["1989-01":"2025-12"].notna().mean() > 0.999]
monthly, _ = pairs_trading(returns[fixed])
print(len(fixed), [round(monthly.loc[a:b].mean() * 12, 4) for a, b in periods])

# whole industries: the 49 US industry portfolios of Kenneth French, daily
industries = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31").performance.get_fama_and_french_portfolios("industries_49", period="daily")
industries.index = industries.index.to_timestamp()
monthly, _ = pairs_trading(industries)
for a, b in [("1927-07", "1961-12"), ("1962-01", "1989-12")] + periods:
    print(a, b, round(monthly.loc[a:b].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="ptd-checks" src="/assets/data/article-charts.json" label="Average return per year of pairs trading after costs, in the same 160 S&P 500 shares throughout and in 49 US industries" code=code_checks mcp="Using Kenneth French's 49 US industry portfolios (value-weighted, daily), what was the cumulative return of the utilities (Util), telecommunications (Telcm), food products (Food) and machinery (Mach) portfolios in each year from 1962 to 2025?" %}

Before 2003 the rule kept most of its return after the same cost. After 2003 it broke even at about 0.08% per trade, a cost that leaves no room for the price impact of trading or for the fee to borrow the share that is sold.

### The Missing Companies Flatter the Early Years

Only about a third to a half of the S&P 500 members before 2003 have prices in the data, mostly the ones that survived or were bought later. Missing failures flatter a rule that buys the share that fell behind. To see whether that explains the drop, I ran the rule on the same 160 shares throughout, the members at the end of 1989 that have a price on every day to 2025. **In that fixed group the return fell from about 5.7% to 0.9% a year, so the drop is not a result of the changing data.** All 160 survived, so that group flatters both periods.

### Whole Industries Don't Pair

The same rule on Kenneth French's 49 US industries earned nothing from 1927 to 1961 and lost about 2% a year from 1962 to 1989, when it should have worked best. Industries that drift apart usually do so for a reason, a change in oil prices or in demand, and they keep drifting: the [industry momentum](/articles/industry-momentum) of the same data. The rule needs close substitutes, two companies with the same business, and two whole industries are rarely that.

## What This Means for a Relative-Value Strategy

From 1990 to 2002 the 20 closest pairs of S&P 500 shares earned about 4.3% a year before costs, and from 2003 to 2025 about 0.9%, which could simply be chance and does not survive a cost of 0.1% per trade. The rule still picked sensible pairs and they still came back together about as often. The gaps became smaller, while the pairs that stayed apart lost almost as much as before.

**I would treat the simple distance rule as a way to find pairs, not as a source of return on its own.** A relative-value book that trades it has to make money on the trades that converge after costs and borrowing fees, and its risk sits in the trades that don't: a takeover, a lawsuit or a change in the business that makes the two companies no longer the same bet. The numbers to watch are the average gap at which pairs open, next to the round-trip cost and the average loss on pairs that don't converge. As that gap narrows towards the cost, the rule stops paying.

[^ggr]: [Evan Gatev, William N. Goetzmann and K. Geert Rouwenhorst, Pairs Trading: Performance of a Relative-Value Arbitrage Rule, Review of Financial Studies (2006)](https://doi.org/10.1093/rfs/hhj020){:target="_blank"}
[^hess]: [Oil & Gas Journal, ExxonMobil files for arbitration in Chevron-Hess Guyana dispute, 6 March 2024](https://www.ogj.com/general-interest/companies/article/14310011/exxonmobil-files-for-arbitration-in-chevron-hess-guyana-dispute){:target="_blank"}
[^df]: [Binh Do and Robert Faff, Does Simple Pairs Trading Still Work?, Financial Analysts Journal (2010)](https://doi.org/10.2469/faj.v66.n4.1){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 (S&P Dow Jones Indices) at the end of every June and December from 1989 to 2025, 1,253 tickers in all, and their daily total returns from FinancialModelingPrep and, where it has none, Yahoo Finance, January 1989 to December 2025; Kenneth R. French's 49 US industry portfolios (value-weighted, daily) from July 1926 to December 2025, and his monthly market factor.

**How the series are built:** the total returns come from prices adjusted for splits and dividends. Of the members in the early 1990s only about a third have prices in the data, about half in 2001, about 80% from 2009 and nearly all from 2019; the missing ones are mostly companies that went bankrupt or were bought long ago. Ken French assigns every NYSE, AMEX and NASDAQ share to one of 49 industries by its SIC code.

**What I did to it:** at the start of every month from January 1990, the shares that were index members at the end of the last June or December, with a return on every day of the past twelve months, are set to 1 and matched into the 20 pairs with the smallest sum of squared differences between their prices. Over the next six months a pair opens when the gap is more than two standard deviations of its formation-period gap, with one dollar long and one dollar short, and closes when the prices cross, after six months or when a share stops trading. Daily payoffs are averaged over the 20 pairs (committed capital), summed per month and averaged over the six portfolios that run at once; averages per year are twelve times the monthly average. I left out second share classes (such as GOOG next to GOOGL) and treated two kinds of data errors as missing: daily moves beyond 50%, and jumps of more than 25% that are undone the next day. That also ends a trade at the last price before a real collapse of more than half in a day, which happens rarely among S&P 500 members. The rule earned 4.27% a year from 1990 to 2002 (t-value 3.6) and 0.87% from 2003 to 2025 (t-value 1.5); trading a day later, 3.22% (2.8) and 0.62% (1.1). Its beta to the market was 0.03. Costs are charged on every dollar bought or sold, four times per round trip; at 0.05% the returns are 3.69% and 0.31%, at 0.1% 3.10% and -0.25%. The utility share of the pairs comes from the sectors of the Finance Database.

**Limits:** the paper used every NYSE, AMEX and NASDAQ share that traded on every day of the formation period, not only the largest companies, and its sample ended in 2002, so the two periods here are not a copy of its tables. The early years rest on the members that have data, which flatters them; the fixed group of 160 survivors shows the same drop. No fee to borrow the shares sold and no interest on the cash are counted, and the trades are done at the closing price.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads past index members, daily prices and Kenneth French's portfolios. The Python button on each chart shows the code and the MCP button a question that returns data behind it. Related articles: [short-term reversal](/articles/short-term-reversal) and [industry momentum](/articles/industry-momentum).

**Further reading:** Evan Gatev, William N. Goetzmann and K. Geert Rouwenhorst, [Pairs Trading: Performance of a Relative-Value Arbitrage Rule](https://doi.org/10.1093/rfs/hhj020){:target="_blank"} (Review of Financial Studies, 2006). Binh Do and Robert Faff, [Does Simple Pairs Trading Still Work?](https://doi.org/10.2469/faj.v66.n4.1){:target="_blank"} (Financial Analysts Journal, 2010). Narasimhan Jegadeesh, [Evidence of Predictable Behavior of Security Returns](https://doi.org/10.1111/j.1540-6261.1990.tb05110.x){:target="_blank"} (Journal of Finance, 1990).

{% include ft-charts-script.html %}
