---
title: "Bollinger Bands Tested: What Worked Before 1983 Failed After"
seo_title: "Bollinger Bands Strategy Tested on the S&P 500 Since 1928"
date: 2038-04-27 15:00:00 +0200
last_modified_at: 2038-04-27
permalink: /articles/bollinger-bands-strategy
excerpt: "Buying US shares when the S&P 500 closed below its lower Bollinger Band earned 2.3% a year from 1928 to 2025 after costs, against 10% for holding them. From 1983 it kept pace with a fixed mix of shares and bills, with more than three times the swings of the mix."
description: "Bollinger Bands tested on the S&P 500 from 1928 to 2025, after costs: buying at the lower band lost before 1983 and only kept pace with a fixed mix after it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "John Bollinger's bands say when a price is high or low against its own recent swings, and trading guides read a close below the lower band as a reason to buy. A century of the S&P 500 shows what that reading, and its opposite, were worth."
key_points:
  - "Buying US shares at a close below the lower Bollinger Band and selling at the middle band earned 2.3% a year from 1928 to 2025 after costs, against 10.0% for holding them all the time."
  - "Before 1983, when the bands were introduced, a close above the upper band came before gains; after it a close below the lower band did, and trading on the upper band fell behind."
  - "From 1983 the lower band rule earned 6.1% a year against 5.3% for a fixed mix of shares and bills, a gap that could be chance, with more than three times the mix's volatility."
cover:
  image: /assets/images/articles/bollinger-bands-strategy/cover.jpg
  alt: "Black and white photograph of a flooded riverfront in St. Louis, with men on a wooden landing, planks running into the water and a horse and cart standing in the river."
  credit: "Bain News Service, On the levee, St. Louis, during flood, about 1910, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:On_the_levee,_St._Louis,_during_flood_LCCN2014690355.jpg"
  position: "50% 45%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1928 to 2025 the S&P 500 closed outside its Bollinger Bands on about one trading day in nine. A price that moves completely at random, with each day's move independent of the last, would close outside bands built the same way just as often. So a close outside the bands is an ordinary event, and the question is whether it tells you anything about what comes next.

Does it pay to buy when the index closes below its lower band, as many trading guides suggest? Over the whole century it did not. A rule that bought at a close below the lower band and sold once the price was back above the middle band earned 2.3% a year after costs, against 10.0% for holding shares all the time and 5.0% for a fixed mix of shares and Treasury bills with the same average amount in shares. From 1983, the year John Bollinger introduced the bands, it did better and kept pace with that mix. But it needed far more risk to do so. The opposite reading, buying after a close above the upper band, worked before 1983 and fell behind after it.

Both results fit two textbook ideas. Holding shares less of the time means less risk and a lower return, and a pattern in the prices of a large, cheap-to-trade market is hard to turn into a profit once many people trade on it. I use the S&P 500's daily closes from 1928 and the return of the whole US stock market with dividends, with one-month Treasury bills as cash and a cost of 0.1% for each switch.

## A Close Outside the Bands Happens One Day in Nine

John Bollinger, an American analyst, developed the bands in the early 1980s to answer a question a fixed percentage band cannot: is a price high or low against how much it usually moves? The middle band is the average close of the last 20 days. The upper and lower bands lie two standard deviations above and below it, where the standard deviation measures how far the last 20 closes spread around their average. When the market swings more the bands widen, and when it calms down they narrow. In the pandemic crash of early 2020 the index broke through the lower band again and again:

{% capture code_bands %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500's close, its 20-day average and the bands two standard deviations around it
bands = toolkit.technicals.get_bollinger_bands(close_column="Close").droplevel(1, axis=1)
early_2020 = bands.loc["2020-01-02":"2020-06-30"]

# the share of closes outside the bands, by decade
known = bands["Lower Band"].notna()
outside = ((bands["Close"] < bands["Lower Band"]) | (bands["Close"] > bands["Upper Band"]))[known]
by_decade = outside.groupby(outside.index.year // 10 * 10).mean()

# the same share for a price that moves at random, 1% a day
rng = np.random.default_rng(1928)
walk = []
for _ in range(40):
    price = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.01, 25_000))))
    middle, spread = price.rolling(20).mean(), price.rolling(20).std(ddof=0)
    walk.append(((price < middle - 2 * spread) | (price > middle + 2 * spread))[19:].mean())
random_walk = np.mean(walk)
```
{% endcapture %}
{% include ft-chart.html id="bbt-bands" src="/assets/data/article-charts.json" label="The S&P 500 and its Bollinger Bands from January to June 2020, and the share of closes outside the bands by decade against a random walk, 1928 to 2025" code=code_bands mcp="What were the Bollinger Bands of the S&P 500 ^GSPC on each trading day from 9 March to 16 March 2020, using the Close, and on which days did it close below the lower band?" %}

**About 11% of closes since 1928 fell outside the bands, against almost 12% for a random walk.** That may seem a lot, as two standard deviations sounds like a rare event. The reason is that the newest close is always the last point of the 20-day window, so after a run of rises or falls it is often the one furthest from the average. The share was much the same in every decade, a little lower from 2000.

That means a close outside the bands is not a sign in itself that the market has gone too far. Bollinger says as much in his own [rules for the bands](https://www.bollingerbands.com/bollinger-band-rules){:target="_blank"}: a touch of the lower band is not in itself a buy signal, and a close outside the bands is at first a sign that the move will continue, not that it will reverse. The popular trading reading is the opposite, so it is worth testing both.

## What Followed a Close Outside the Bands Changed After 1983

Bollinger first showed his bands on the Financial News Network, an American business television channel, in 1983, so I split the data at the start of that year. Before that year a close above the upper band was on average followed by four good weeks and a close below the lower band by four flat ones, as Bollinger's own rule would have it. From 1983 the pattern ran the other way:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

bands = toolkit.technicals.get_bollinger_bands(close_column="Close").droplevel(1, axis=1)

# Kenneth French's daily US market return with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market = factors["Mkt-RF"] + factors["RF"]

# the compound return over the next 20 trading days, from the day after the close
log = np.log1p(market)
next_20 = np.expm1(log[::-1].rolling(20).sum()[::-1].shift(-1))

below = (bands["Close"] < bands["Lower Band"]).reindex(market.index).fillna(False)
above = (bands["Close"] > bands["Upper Band"]).reindex(market.index).fillna(False)

after = pd.DataFrame({
    name: {
        "Below the lower band": next_20[a:z][below[a:z]].mean(),
        "Any day": next_20[a:z].mean(),
        "Above the upper band": next_20[a:z][above[a:z]].mean(),
    }
    for name, (a, z) in {"1928 to 1982": ("1928-03-01", "1982-12-31"), "1983 to 2025": ("1983-01-01", "2025-11-28")}.items()
})
```
{% endcapture %}
{% include ft-chart.html id="bbt-after" src="/assets/data/article-charts.json" label="Average return of the US stock market in the 20 trading days after a close of the S&P 500 below its lower band, after any day and after a close above its upper band, 1928 to 1982 and 1983 to 2025" code=code_after mcp="What was the yearly return of Kenneth French's US market factor plus the risk-free rate, and the risk-free rate itself, from 1983 to 2025?" %}

**From 1983 the four weeks after a close below the lower band returned 1.9% on average, almost twice the 1.0% after any day.** Before 1983 they returned nothing, while four weeks after a close above the upper band returned 1.6%, twice the average. Each of these gaps on its own is borderline, because closes outside the bands come in clusters during a few turbulent months. But the direction stays the same without 1987, 2008 and 2020, the years of Black Monday, the financial crisis and the pandemic crash, and on the S&P 500's own price.

Jiali Fang, Ben Jacobsen and Yafeng Qin [tested the bands in 14 stock markets](https://www.tias.edu/en/item/popularity-versus-profitability){:target="_blank"}. A rule that bought on a close above the upper band was profitable everywhere before 1983, and its profits shrank after 1983 and again after 2001, as the bands became better known.

## Buying at the Lower Band Only Kept Pace With a Fixed Mix

The rule that follows the popular reading buys the US stock market at the close of a day on which the S&P 500 closed below its lower band, and sells at the first close back above the middle band. In between it holds Treasury bills. It switches about nine times a year and from 1983 held shares on only a fifth of the days, so the fair yardstick is a fixed mix with a fifth in shares and the rest in bills. Against holding shares all the time it fell far behind:

{% capture code_rules %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

bands = toolkit.technicals.get_bollinger_bands(close_column="Close").droplevel(1, axis=1)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def state(entry, exit_):
    """1 from a close that gives an entry until a close that gives an exit, else 0."""
    held = pd.Series(np.nan, index=entry.index)
    held[entry] = 1
    held[exit_ & ~entry] = 0
    return held.ffill().fillna(0)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def lead(held, market, bills, cost=0.001):
    """The rule's return per year minus a fixed mix with the same average share in shares."""
    mix = held.mean() * market + (1 - held.mean()) * bills
    return per_year(follow(held, market, bills, cost)) - per_year(mix)


close = bands["Close"]
lower_band_rule = state(close < bands["Lower Band"], close > bands["Middle Band"]).reindex(all_market.index).ffill().shift(1)
breakout_rule = state(close > bands["Upper Band"], close < bands["Middle Band"]).reindex(all_market.index).ffill().shift(1)

# the whole period: each rule against holding shares and its own fixed mix
start = "1928-03-01"
whole = {
    "Held all the time": per_year(all_market.loc[start:]),
    "Lower band rule": per_year(follow(lower_band_rule.loc[start:], all_market.loc[start:], all_bills.loc[start:])),
    "Its fixed mix": per_year(lower_band_rule.loc[start:].mean() * all_market.loc[start:] + (1 - lower_band_rule.loc[start:].mean()) * all_bills.loc[start:]),
}
breakout_lead = {name: lead(breakout_rule[a:z], all_market[a:z], all_bills[a:z]) for name, (a, z) in {"1928 to 1982": (start, "1982-12-31"), "1983 to 2025": ("1983-01-01", "2025-12-31")}.items()}

# the same rules on the S&P 500's own price, without dividends, up to 1982
index_return = close.pct_change().reindex(all_market.index).fillna(0)
on_the_index = {"Lower band rule": lead(lower_band_rule[start:"1982-12-31"], index_return[start:"1982-12-31"], all_bills[start:"1982-12-31"]),
                "Breakout rule": lead(breakout_rule[start:"1982-12-31"], index_return[start:"1982-12-31"], all_bills[start:"1982-12-31"])}

# from 1983: the lower band rule against holding shares and a fixed mix
held, market, bills = lower_band_rule.loc["1983-01-01":], all_market.loc["1983-01-01":], all_bills.loc["1983-01-01":]
rule = follow(held, market, bills)
mix = held.mean() * market + (1 - held.mean()) * bills
value = 100 * (1 + pd.DataFrame({"Held all the time": market, "Lower band rule": rule, "Fixed mix": mix})).cumprod()
fall_from_peak = value / value.cummax().clip(lower=100) - 1
volatility = {"Lower band rule": rule.std() * 252 ** 0.5, "Fixed mix": mix.std() * 252 ** 0.5}

# a mix that swings as much as the rule
same_risk = rule.std() / market.std()
same_risk_mix = per_year(same_risk * market + (1 - same_risk) * bills)

# both rules against their own fixed mix, by decade
decades = {"1928 to 1939": ("1928-03-01", "1939-12-31"), **{f"{d}s": (f"{d}-01-01", f"{d + 9}-12-31") for d in range(1940, 2020, 10)}, "2020 to 2025": ("2020-01-01", "2025-12-31")}
by_decade = pd.DataFrame({
    name: {"Lower band rule": lead(lower_band_rule[a:z], all_market[a:z], all_bills[a:z]), "Breakout rule": lead(breakout_rule[a:z], all_market[a:z], all_bills[a:z])}
    for name, (a, z) in decades.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="bbt-rules" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held all the time, with the lower band rule and in a fixed mix from 1983, the fall of each from its previous peak, and the lead of the lower band and breakout rules over their fixed mix by decade from 1928" code=code_rules mcp="What were the Bollinger Bands of the S&P 500 ^GSPC at the end of each month of 2008, using the Close?" %}

**From 1983 the lower band rule earned 6.1% a year after costs, against 5.3% for the fixed mix and 11.9% for holding shares.** The gap with the mix could simply be chance.

And the rule was far from a calm fifth in shares. It bought when the market was falling hard and held on through the most turbulent weeks, so its value swung more than three times as much as the mix's, and at its worst it lost a third, against a tenth for the mix. A mix that swung as much as the rule, with far more in shares, earned 9.4% a year.

Before 1983 the rule lost money after costs, in a market that tended to carry a day's move on into the next. It bought into falls that kept going. The breakout rule, its mirror image, was ahead of its own mix by about three percentage points a year up to 1982 and behind it by about four from 1983, both far too large to be chance. Part of that early lead came from the way the broad market's prices caught up a day late, as in the [MACD test](/articles/macd-strategy-test): traded on the S&P 500's own price, the breakout rule's early lead shrinks to about one point a year. The turn was also not sudden. From 1983 to the end of the 1980s neither rule was clearly ahead of its mix or behind it, while the broad market still carried a day's move on into the next, and the breakout rule only fell clearly behind from the 1990s.

## A Squeeze Was Followed by Calm, Not a Big Move

The second use of the bands is what Bollinger calls the squeeze: bands that narrow sharply, which traders commonly read as the calm before a larger move, in either direction. Their width, the distance between the upper and the lower band as a share of the middle band, follows the market's volatility: the typical size of its daily moves, scaled to a year. What came after narrow bands was mostly more of the same:

{% capture code_squeeze %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# BandWidth: the distance between the bands as a share of the middle band
width = toolkit.technicals.get_bollinger_percent_b_and_bandwidth(close_column="Close").droplevel(1, axis=1)["BandWidth"]

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
daily = close.pct_change()
last_20 = daily.rolling(20).std() * 252 ** 0.5
next_20 = daily[::-1].rolling(20).std()[::-1].shift(-1) * 252 ** 0.5

# the volatility before and after, by tenth of BandWidth
known = width.notna() & next_20.notna() & width.rolling(125).min().notna() & (width.index <= pd.Period("2025-11-28", freq="D"))
tenth = pd.qcut(width[known], 10, labels=range(1, 11))
by_width = pd.DataFrame({"Last 20 days": last_20[known], "Next 20 days": next_20[known], "tenth": tenth}).groupby("tenth", observed=True).mean()

# a squeeze: BandWidth at its lowest of the last 125 trading days, once per episode
squeeze = (width <= width.rolling(125).min()) & known
first = squeeze & ~squeeze.shift(1).rolling(20, min_periods=1).max().fillna(0).astype(bool)
after_squeeze = {"Volatility next 20 days": next_20[first].mean(), "After any day": next_20[known].mean()}
```
{% endcapture %}
{% include ft-chart.html id="bbt-squeeze" src="/assets/data/article-charts.json" label="Annualised volatility of the S&P 500 in the 20 trading days before and after, by tenth of the width of its Bollinger Bands, 1928 to 2025" code=code_squeeze mcp="What were the percent B and BandWidth of the S&P 500 ^GSPC at the end of each month of 2025, using the Close?" %}

**In the narrowest tenth of days, the next four weeks had a volatility of about 9% a year, against about a third in the widest tenth.** Narrow bands were followed by slightly wider ones, since calm spells end sooner or later, but the market stayed calmer than usual. After the 172 squeezes since 1928, with the bands at their narrowest in six months, volatility rose a little, yet stayed below its level after an average day. A move of more than 5% within four weeks came just as often after a squeeze as after any other day.

That is the [clustering of volatility](/articles/volatility-clustering-garch) that GARCH models describe: calm weeks tend to follow calm weeks. A squeeze tells you the market has been quiet, and on the S&P 500 it did not tell you a large move was coming.

## The Result Depends on the Setting, the Cost and the Market

The first trap is the setting. Bollinger's 20 days and two standard deviations are a default, and he suggests 1.9 standard deviations for 10 days and 2.1 for 50. From 1983 the lower band rule ended up anywhere between about half a point a year behind its mix and almost one point ahead, depending on the setting. A result that changes sign with the setting is not a steady edge. The breakout rule was behind in all five versions:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate, from 1983
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1983-01-01":"2025-12-31"]
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def state(entry, exit_):
    held = pd.Series(np.nan, index=entry.index)
    held[entry] = 1
    held[exit_ & ~entry] = 0
    return held.ffill().fillna(0)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def lead(held, market, bills, cost=0.001):
    mix = held.mean() * market + (1 - held.mean()) * bills
    return per_year(follow(held, market, bills, cost)) - per_year(mix)


def rules(bands):
    close = bands["Close"]
    return state(close < bands["Lower Band"], close > bands["Middle Band"]), state(close > bands["Upper Band"], close < bands["Middle Band"])


# five settings of the bands, from 1983
settings = {}
for window, num_std_dev in ((20, 2), (10, 1.9), (50, 2.1), (20, 1.5), (20, 2.5)):
    bands = toolkit.technicals.get_bollinger_bands(close_column="Close", window=window, num_std_dev=num_std_dev).droplevel(1, axis=1)
    lower_band_rule, breakout_rule = (rule.reindex(market.index).ffill().shift(1) for rule in rules(bands))
    settings[f"{window} days, {num_std_dev} sd"] = {"Lower band rule": lead(lower_band_rule, market, bills), "Breakout rule": lead(breakout_rule, market, bills)}
settings = pd.DataFrame(settings).T

# the cost of a switch
bands = toolkit.technicals.get_bollinger_bands(close_column="Close").droplevel(1, axis=1)
held = rules(bands)[0].reindex(market.index).ffill().shift(1)
by_cost = {f"{cost:.2%}": lead(held, market, bills, cost) for cost in [step / 2000 for step in range(7)]}

# five markets from 1990, price returns in their own currency, cash without interest
markets = {}
for ticker in ("^GSPC", "^FTSE", "^N225", "^GDAXI", "^HSI"):
    index = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    price = index.get_historical_data(period="daily")["Close"].squeeze().dropna()
    held = rules(index.technicals.get_bollinger_bands(close_column="Close").droplevel(1, axis=1).reindex(price.index))[0].shift(1)
    returns = price.pct_change().loc["1990-01-01":]
    markets[ticker] = {"Before costs": lead(held.loc[returns.index], returns, returns * 0, 0), "After 0.1% a switch": lead(held.loc[returns.index], returns, returns * 0)}

    # the next 20 trading days after a close below the lower band, and after any day
    next_20 = np.expm1(np.log1p(price.pct_change())[::-1].rolling(20).sum()[::-1].shift(-1)).loc["1990-01-01":"2025-11-28"]
    below = (price < index.technicals.get_bollinger_bands(close_column="Close").droplevel(1, axis=1)["Lower Band"].reindex(price.index)).loc[next_20.index]
    markets[ticker].update({"Next 20 days after a close below": next_20[below].mean(), "Next 20 days after any day": next_20.mean()})
markets = pd.DataFrame(markets).T
```
{% endcapture %}
{% include ft-chart.html id="bbt-checks" src="/assets/data/article-charts.json" label="Return of the lower band and breakout rules minus a fixed mix for five settings, by the cost of a switch, and in five stock markets from 1990, to December 2025" code=code_checks mcp="What were the Bollinger Bands of the Hang Seng ^HSI at the end of each month of 2025, using the Close?" %}

**The lower band rule's lead over its mix from 1983 was gone at a cost of about 0.2% a switch.** The backtest charges 0.1%, which is cheap for the 1980s, when buying a whole market's worth of shares in one go was far more expensive than it became with index funds and futures.

The second trap is the market. From 1990, and without interest on cash, the rule was ahead of its mix after costs in the United States and, barely, in Britain, and behind it in Japan, Germany and Hong Kong. In all five markets the four weeks after a close below the lower band were on average better than an ordinary four weeks. Turning that into a trading rule still did not beat a mix with the same amount in shares in most of them, as the rule holds shares in exactly the weeks when prices swing the most.

## What This Means for a Mean-Reversion Signal

I would not use a close outside the Bollinger Bands on its own as a reason to buy or sell a stock index. On the US market, buying at the lower band lost money before 1983 and from then on only kept pace with a fixed mix of shares and bills, while carrying far more risk than that mix. That fits the textbook view: the higher return of holding shares is the reward for bearing their risk all the time, and a rule that holds them a fifth of the time earns far less.

The change after 1983 interests me most. The US market went from carrying its daily moves forward to partly reversing them, as in the [short-term reversal](/articles/short-term-reversal) of single shares, and the [RSI](/articles/rsi-strategy-test) and the MACD show a similar change. In the trading rules it came in full only in the 1990s. My reading is that the bands becoming well known played a part, as Fang, Jacobsen and Qin argue, next to index funds, index futures and personal computers spreading in the same decades. The data shows when the pattern changed, not why.

For a risk model, the width of the bands is the more useful half: it is a plain measure of recent volatility, and narrow bands on the S&P 500 came before calm weeks more often than before a large move. What would change my mind on the trading rule is a setting and a market in which buying at the lower band beats a mix with the same risk after realistic costs, for more than one decade.

### Data and method

**Source:** daily closes of the S&P 500 and the index it grew out of, from December 1927, and of the FTSE 100, Nikkei 225, DAX and Hang Seng from January 1989, via Yahoo Finance. The returns of the US stock market and of one-month Treasury bills come from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** the middle band is the 20-day simple moving average of the index's close, and the upper and lower bands lie two standard deviations of the last 20 closes above and below it, with the standard deviation divided by 20, as Bollinger defines it. BandWidth is the distance between the bands divided by the middle band. French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are price indices without dividends, in their own currency.

**What I did to it:** the lower band rule is in the US stock market from the close of a day on which the S&P 500 closed below its lower band until the first close above the middle band, and the breakout rule from a close above the upper band until the first close below the middle band. Both hold Treasury bills otherwise, earn from the day after the signal and pay 0.1% a switch. The fixed mix holds the rule's average share in shares every day without costs. The test starts in March 1928 and is split at the start of 1983. The returns after a signal are for the next 20 trading days, with the last signal counted on 28 November 2025 so every window ends within 2025. A squeeze is a BandWidth at its lowest of the last 125 trading days, counted once per episode. In the other markets the rule holds cash without interest when it is out. When I say that a difference could be chance, its t-value is below 2; the values, with Newey-West standard errors for the overlapping windows, are in the notes of the charts.

**Limits:** returns are before taxes and inflation, and costs are the same in every year, although trading was far more expensive before index funds and futures. The signal is taken from the S&P 500 and applied to the whole US market, which before 1983 carried its daily moves over to the next day far more than the S&P 500 did. Only the two simple readings of the bands are tested, not Bollinger's full method, in which a touch of a band is not in itself a signal.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Bollinger Bands](/projects/financetoolkit/docs/technicals/bollinger-bands) with other averages and settings and their %B and BandWidth. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** John Bollinger, [Bollinger Bands Rules](https://www.bollingerbands.com/bollinger-band-rules){:target="_blank"}, his own summary of how the bands are meant to be read, which his book Bollinger on Bollinger Bands (McGraw-Hill, 2001) sets out in full. Jiali Fang, Ben Jacobsen and Yafeng Qin, Popularity versus Profitability: Evidence from Bollinger Bands (Journal of Portfolio Management, 2017), on 14 stock markets before and after the bands became known, [summarised by Tilburg University's TIAS business school](https://www.tias.edu/en/item/popularity-versus-profitability){:target="_blank"}. Camillo Lento, Nikola Gradojevic and C. S. Wright, [Investment Information Content in Bollinger Bands?](https://ideas.repec.org/a/taf/raflxx/v3y2007i4p263-267.html){:target="_blank"} (Applied Financial Economics Letters, 2007), which found that the bands did not beat buying and holding after trading costs.

{% include ft-charts-script.html %}
