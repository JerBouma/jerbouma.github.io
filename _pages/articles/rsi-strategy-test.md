---
title: "The RSI Rule Tested: Overbought Markets Kept Rising"
seo_title: "RSI Strategy Tested on the S&P 500 Since 1928"
date: 2038-03-30 15:00:00 +0200
last_modified_at: 2038-03-30
permalink: /articles/rsi-strategy-test
excerpt: "Buying US shares when the RSI fell below 30 and selling when it rose above 70 earned less than half as much as holding them from 1928 to 2025. After a reading above 70 shares usually kept rising."
description: "The RSI rule tested on the S&P 500 from 1928 to 2025, after costs: buying oversold and selling overbought earned about 4% a year, against 10% for holding."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Welles Wilder's Relative Strength Index says when a market has risen or fallen too far, too fast. Almost a century of the S&P 500 shows what his most quoted reading was worth to someone who traded on it."
key_points:
  - "Buying US shares below an RSI of 30 and selling above 70 earned about 4% a year from 1928 to 2025 after costs, against 10% for simply holding them."
  - "After a reading above 70 the market usually kept rising, and calmly, so selling there mostly meant missing good months."
  - "Since 1979 the rule did about as well as a fixed mix of shares and bills that needed no signal, but at its worst it lost about half its value, against a fifth for the mix."
cover:
  image: /assets/images/articles/rsi-strategy-test/cover.jpg
  alt: "Painting of two boxers locked together in a dark ring, one bleeding, with a crowd of shouting men pressed against the ropes below them."
  credit: "George Bellows, Both Members of This Club, 1909, National Gallery of Art, Washington, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:George_Bellows,_Both_Members_of_This_Club,_1909,_NGA_30667.jpg"
  position: "50% 35%"
  creator: "George Bellows"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1995 the Relative Strength Index of the S&P 500 was above 70, the level its inventor called overbought, on more than one trading day in three. Someone who sold each time it rose above 70 and bought back only once it fell below 30 had sold in August 1994 and sat in Treasury bills, short loans to the US government, until July 1996, missing a 37% rise in US shares.

Has it paid to buy when the RSI says oversold and sell when it says overbought? On the US stock market it has not. From 1928 to 2025 the rule earned less than half as much a year as simply holding shares, and less than a fixed mix of shares and bills that needed no signal at all. That fits the textbook view that past prices say little about the next month, and the well-known finding that markets which have risen tend to keep rising for a while.

The RSI is on almost every trading screen, so it matters whether its most quoted reading carries information. I use the S&P 500's daily closes from 1928 and the return of the US stock market with dividends, with one-month Treasury bills as cash and a small cost for each switch.

## Wilder's Rule Earned Less Than Half of Holding Shares

J. Welles Wilder, a mechanical engineer who became a real estate developer and trader, introduced the RSI in 1978 in his book [New Concepts in Technical Trading Systems](https://openlibrary.org/works/OL5039607W){:target="_blank"}. It compares the average gain on up days over the last 14 days with the average loss on down days and puts the result on a scale from 0 to 100. Wilder read a value above 70 as overbought, a market that has risen so one-sidedly that a fall may follow, and below 30 as oversold. The rule I test buys shares the day after a close below 30 and sells them the day after a close above 70. Over almost a century it fell far behind simply holding shares:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500 and its 14-day Relative Strength Index
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
rsi = toolkit.technicals.get_relative_strength_index(window=14, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(rsi, days, low=30, high=70):
    """1 from the day after a close below low until the day after a close above high."""
    state = pd.Series(np.where(rsi < low, 1.0, np.where(rsi > high, 0.0, np.nan)), rsi.index).ffill().fillna(0)
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-03-01"
held = position(rsi, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

# a fixed mix with the same average share in the stock market
mix = held.mean() * market + (1 - held.mean()) * bills

returns = pd.DataFrame({"Held all the time": market, "RSI rule": rule, "Fixed mix": mix})
value = 100 * (1 + returns).cumprod()
fall_from_peak = value / value.cummax().clip(lower=100) - 1

summary = pd.DataFrame({
    "Return per year": returns.apply(per_year),
    "Volatility": returns.std() * (len(returns) / 97.84) ** 0.5,
    "Largest fall": fall_from_peak.min(),
})
```
{% endcapture %}
{% include ft-chart.html id="rsr-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held all the time, with the RSI rule and in a fixed mix of shares and Treasury bills, and the fall of each from its previous peak, March 1928 to December 2025" code=code_value mcp="Using Kenneth French's daily US market return and Treasury bill rate, what were the compound return per year and the largest fall of the US stock market from March 1928 to December 2025, and of holding it only from the day after the 14-day RSI of the S&P 500 closed below 30 until the day after it closed above 70, with Treasury bills in between?" %}

**The rule earned just under 4% a year and holding shares 10%.** Part of that gap is simply time out of the market, because the rule held shares only two days in five. A fairer yardstick is a fixed mix that always keeps two fifths in shares and the rest in bills, with no signal at all. The rule trailed that mix too, by more than chance can explain.

Nor did the rule buy much safety. At its worst it had lost four fifths of its value, about as much as holding shares through the Depression. A rule that buys after a sharp fall and waits for a strong rise before it sells can hold shares through an entire bear market, which is what it did in 2008, the year Lehman Brothers failed.

## After a Reading Above 70 Shares Kept Rising

Most of the rule's cost came from its sales. After selling above 70 it waited for a reading below 30 before buying back, typically about half a year, and more often than not the market rose in the meantime:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the 14-day Relative Strength Index of the S&P 500
rsi = toolkit.technicals.get_relative_strength_index(window=14, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market = factors["Mkt-RF"] + factors["RF"]

# the compound return over the next 20 trading days, and the return of the next day
next_month = np.expm1(np.log1p(market).rolling(20).sum().shift(-20))
next_day = market.shift(-1)
signal = rsi.reindex(market.index)

zones = {
    "Any day": signal.notna(),
    "Below 30": signal < 30,
    "30 to 70": (signal >= 30) & (signal <= 70),
    "Above 70": signal > 70,
}
parts = {"1928 to 1978": slice("1928-03-01", "1978-12-31"), "1979 to 2025": slice("1979-01-01", "2025-11-28")}

month_after = pd.DataFrame({
    name: {zone: next_month.loc[part][mask.loc[part]].mean() for zone, mask in zones.items()}
    for name, part in parts.items()
})


def days_per_year(returns):
    return len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)


volatility = pd.DataFrame({
    name: {zone: next_day.loc[part][mask.loc[part]].std() * days_per_year(next_day.loc[part]) ** 0.5 for zone, mask in zones.items()}
    for name, part in parts.items()
})
```
{% endcapture %}
{% include ft-chart.html id="rsr-after" src="/assets/data/article-charts.json" label="Average return of the US stock market over the 20 trading days after the RSI of the S&P 500 was below 30, between 30 and 70 or above 70, and the volatility of the next day, 1928 to 1978 and 1979 to 2025" code=code_after mcp="On how many trading days of each year from 1990 to 2025 was the 14-day RSI of the S&P 500 ^GSPC above 70, and what was the index's return in each of those years?" %}

**Up to 1978, when Wilder's book came out, the month after a reading above 70 earned almost twice as much as an ordinary month, and since then about the same.** In neither period did an overbought market tend to fall. It was also the calmest the market got. Volatility, how much the market swings from one day to the next, was at least a third lower than usual after a close above 70. A high RSI mostly picked out steady rises, and selling into them gave up the part of the market with the best return for its risk.

That is what the research on momentum would lead you to expect. Markets that have gone up over the past weeks and months have tended to keep going up for a while, as the [history of trend following](/articles/trend-following-history) shows, and a reading above 70 is simply a strong recent rise. My [guide to the RSI](/articles/find-overbought-and-oversold-stocks-with-rsi) found a slightly weaker month after 70 for most of ten large US companies, but that covered single shares over ten years. For the index over almost a century, the month after was not weaker.

## The First Oversold Signal Came Too Early

Wilder's other half says to buy when the RSI falls below 30. A fall that pushes it below 30 often keeps it there for weeks, so counting every one of those days makes the signal look better than it was. A trader can only act on the first close below 30, so what matters is how those first signals did:

{% capture code_oversold %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the 14-day Relative Strength Index of the S&P 500
rsi = toolkit.technicals.get_relative_strength_index(window=14, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market = factors["Mkt-RF"] + factors["RF"]

next_month = np.expm1(np.log1p(market).rolling(20).sum().shift(-20))
signal = rsi.reindex(market.index)

# the first close below 30 after at least 20 closes at or above 30
below = rsi < 30
first = (below & (~below).shift(1).rolling(20).sum().eq(20)).reindex(market.index, fill_value=False)

parts = {"1928 to 1978": slice("1928-03-01", "1978-12-31"), "1979 to 2025": slice("1979-01-01", "2025-11-28")}
per_signal = pd.DataFrame({
    name: {
        "Any day": next_month.loc[part][signal.loc[part].notna()].mean(),
        "Every day below 30": next_month.loc[part][signal.loc[part] < 30].mean(),
        "First close below 30": next_month.loc[part][first.loc[part]].mean(),
    }
    for name, part in parts.items()
})
```
{% endcapture %}
{% include ft-chart.html id="rsr-oversold" src="/assets/data/article-charts.json" label="Average return of the US stock market over the 20 trading days after any day, every day with the RSI of the S&P 500 below 30 and the first close below 30, 1928 to 1978 and 1979 to 2025" code=code_oversold mcp="On which days from January 1979 to December 2025 did the 14-day RSI of the S&P 500 ^GSPC first close below 30 after at least 20 days above it, and what was the index's return over the 20 trading days after each of those days?" %}

**Since 1979 the month after a first oversold signal earned slightly less than an ordinary month, so the signal carried no edge.** Before 1979 it was worse, as the month after a first close below 30 lost money on average. In the Depression and in the spring of 1940, when German troops overran France, the first oversold reading came near the start of the fall.

Since 1979 the month after any day below 30 did earn more than usual, but that bounce came later in a fall, after the RSI had been low for weeks and often only after the worst days. In February 2020, as the pandemic reached Europe and the United States, the first close below 30 came with a fifth still to lose. Days below 30 were also the wildest ones, with the next day swinging about twice as much as usual, so the higher return came with a much higher risk, as the textbook trade-off between risk and return predicts.

## The Two-Day Version Lost Its Edge to Costs

Traders who use the RSI as a buy signal often use a much shorter one. Larry Connors and Cesar Alvarez made a two-day RSI popular in 2008 with their book *Short Term Trading Strategies That Work*, buying below 10 and selling above 90. That rule reacts to moves of a few days and trades about 17 times a year, so what it pays to trade decides the result:

{% capture code_costs %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the 2-day Relative Strength Index of the S&P 500
rsi = toolkit.technicals.get_relative_strength_index(window=2, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(rsi, days, low=10, high=90):
    """1 from the day after a close below low until the day after a close above high."""
    state = pd.Series(np.where(rsi < low, 1.0, np.where(rsi > high, 0.0, np.nan)), rsi.index).ffill().fillna(0)
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1979-01-01"
held = position(rsi, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
mix = held.mean() * market + (1 - held.mean()) * bills

by_cost = pd.DataFrame({
    cost: {"Two-day RSI rule": per_year(follow(held, market, bills, cost)), "Fixed mix": per_year(mix)}
    for cost in [step / 4000 for step in range(9)]
}).T
```
{% endcapture %}
{% include ft-chart.html id="rsr-costs" src="/assets/data/article-charts.json" label="Return per year of the two-day RSI rule by the cost of a switch, against a fixed mix of shares and Treasury bills, January 1979 to December 2025" code=code_costs mcp="What was the 2-day RSI of the S&P 500 ^GSPC on every trading day of March 2020, and on which days was it below 10 or above 90?" %}

**Without costs the two-day rule beat the fixed mix by about two percentage points a year from 1979, and at a cost of 0.1% per switch almost all of that lead was gone.** Since their book came out in 2008 it only matched the mix, and before 1979 it lost money even without costs.

Day-to-day moves of the market as a whole were never a perfect [random walk](/articles/random-walk-stock-prices). Before 1979 a day's move tended to carry on a little the next day, which is the worst case for a rule that buys after a fall. From about 2000 daily moves tended to partly reverse, much like the [short-term reversal](/articles/short-term-reversal) in single shares. That would explain why a rule that bets on a quick bounce did well before costs only after 1979. That is my reading. The data shows when the change happened, not why.

## Other Settings and Markets Gave the Same Answer

The first trap is the yardstick. Against holding shares every version of the rule looks poor, because it sits in bills more than half the time and bills earn less than shares. Against the fixed mix the rule did about as well since 1979, a difference that could simply be chance, but the mix got there with far less risk. At its worst it had lost about a fifth of its value, against about half for the rule.

The second trap is the choice of 14 days and of 30 and 70, which could have been picked to make the rule look good or bad. Other windows and levels give much the same result:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(rsi, days, low=30, high=70):
    """1 from the day after a close below low until the day after a close above high."""
    state = pd.Series(np.where(rsi < low, 1.0, np.where(rsi > high, 0.0, np.nan)), rsi.index).ffill().fillna(0)
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


# the rule minus a fixed mix with the same share in shares, for other windows and levels
parts = {"1928 to 1978": slice("1928-03-01", "1978-12-31"), "1979 to 2025": slice("1979-01-01", "2025-12-31")}
settings = {}
for window in (9, 14, 25):
    rsi = toolkit.technicals.get_relative_strength_index(window=window, close_column="Close").squeeze()
    for low, high in ((20, 80), (25, 75), (30, 70), (35, 65)):
        held = position(rsi, all_market.index, low, high)
        settings[f"{window} days, {low}/{high}"] = {
            name: per_year(follow(held.loc[part], all_market.loc[part], all_bills.loc[part]))
            - per_year(held.loc[part].mean() * all_market.loc[part] + (1 - held.loc[part].mean()) * all_bills.loc[part])
            for name, part in parts.items()
        }
settings = pd.DataFrame(settings).T

# four other markets: the month after a reading above 70 and after a first close below 30
markets = {}
for ticker in ("^N225", "^FTSE", "^GDAXI", "^HSI", "^GSPC"):
    index = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-06-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    price = index.get_historical_data(period="daily")["Close"].squeeze().dropna()
    level = index.technicals.get_relative_strength_index(window=14, close_column="Close").squeeze().reindex(price.index)
    ahead = np.expm1(np.log1p(price.pct_change()).rolling(20).sum().shift(-20)).loc["1990-01-01":"2025-11-28"]
    below = level < 30
    first = (below & (~below).shift(1).rolling(20).sum().eq(20)).loc[ahead.index]
    markets[ticker] = {
        "Any day": ahead.mean(),
        "Above 70": ahead[level.loc[ahead.index] > 70].mean(),
        "First close below 30": ahead[first].mean(),
    }
markets = pd.DataFrame(markets).T
```
{% endcapture %}
{% include ft-chart.html id="rsr-checks" src="/assets/data/article-charts.json" label="Return of the RSI rule minus a fixed mix for windows of 9, 14 and 25 days and four pairs of levels, and the average return over the 20 trading days after a reading above 70 or a first close below 30 in five stock markets, to December 2025" code=code_checks mcp="What was the 14-day RSI of the Nikkei 225 ^N225 at the end of each month of 2025, and on how many trading days of that year was it above 70?" %}

**Before 1979 almost every version trailed the fixed mix, and from 1979 most of them were within about a percentage point of it.** The two exceptions are 25-day versions that traded only a handful of times over half a century, so a single lucky sale carries them.

Outside the United States the overbought reading pointed the same way. From 1990 the month after a reading above 70 was better than an ordinary month in Japan, Germany and Hong Kong and only slightly weaker in Britain and the United States. The oversold reading did better abroad. In Britain, Germany and Hong Kong the month after a first close below 30 beat an ordinary month, so that half of the US result does not carry over everywhere.

## What This Means for a Timing Signal

I would read the RSI as a description of the recent move and would not use 70 and 30 as a reason to trade the US index. Over almost a century, selling above 70 gave up calm, rising markets, and buying at the first reading below 30 was usually too early.

This test covers the common reading of the RSI on a whole market, not everything Wilder wrote. He also looked for divergences, when the price makes a new high and the RSI doesn't, and for what he called failure swings, and neither is tested here. Single shares may behave differently, and the oversold signal did better in some other markets. [Park and Irwin](https://ideas.repec.org/a/bla/jecsur/v21y2007i4p786-826.html){:target="_blank"}, who reviewed almost a hundred studies, found that technical rules showed a profit more often in currency and futures markets than in stocks, and that many of those results depend on which rules were tried.

The RSI does say something about risk. A reading below 30 came with daily swings about twice the usual size, and a reading above 70 with the calmest markets, which makes it a quick gauge of how stressed a market is. What would change my mind is a period in which the first close below 30, counted once per fall, clearly beats an ordinary month after costs.

### Data and method

**Source:** daily closes of the S&P 500 and the index it grew out of, from December 1927, and of the Nikkei 225, FTSE 100, DAX and Hang Seng from June 1989, via Yahoo Finance. The returns of the US stock market and of one-month Treasury bills come from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** the RSI uses Wilder's own smoothing of the average gain and loss over 14 days, on the price of the index. French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are price indices without dividends, in their own currency.

**What I did to it:** a close below 30 means shares from the next trading day and a close above 70 means Treasury bills from the next trading day. In between the rule keeps what it has. The test starts in March 1928, once the RSI has settled. Each switch costs 0.1%, and the fixed mix holds the rule's average share in shares every day without costs. The month after a signal is the compound return over the next 20 trading days. A first close below 30 is one after at least 20 closes at or above 30. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes and inflation, and costs are the same in every year, although trading was far more expensive before index funds and futures. Returns after readings on days next to each other overlap, which makes the day-by-day averages look more certain than they are. Wilder's divergences and failure swings are not tested.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Relative Strength Index](/projects/financetoolkit/docs/technicals/relative-strength-index-rsi) in several variants, including the two-day one. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** J. Welles Wilder, [New Concepts in Technical Trading Systems](https://openlibrary.org/works/OL5039607W){:target="_blank"} (Trend Research, 1978), where the RSI was introduced. Kok-Fai Wong, Meher Manzur and Boon-Kee Chew, [How Rewarding Is Technical Analysis? Evidence from Singapore Stock Market](https://econpapers.repec.org/RePEc:taf:apfiec:v:13:y:2003:i:7:p:543-551){:target="_blank"} (Applied Financial Economics, 2003), one of the few academic tests of RSI signals on a stock index. Cheol-Ho Park and Scott Irwin, [What Do We Know About the Profitability of Technical Analysis?](https://ideas.repec.org/a/bla/jecsur/v21y2007i4p786-826.html){:target="_blank"} (Journal of Economic Surveys, 2007), a review of almost a hundred studies and their pitfalls.

{% include ft-charts-script.html %}
