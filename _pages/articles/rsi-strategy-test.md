---
title: "The RSI Rule Tested: Overbought Markets Kept Rising"
seo_title: "RSI Strategy Tested on the S&P 500 Since 1928"
date: 2038-03-30 15:00:00 +0200
last_modified_at: 2038-03-30
permalink: /articles/rsi-strategy-test
excerpt: "Buying US shares when the RSI fell below 30 and selling when it rose above 70 earned 3.8% a year from 1928 to 2025, against 10.0% for holding them. Readings above 70 were followed by ordinary or better months, not by falls."
description: "The RSI rule tested on the S&P 500 from 1928 to 2025, after costs: buying oversold and selling overbought earned 3.8% a year, against 10.0% for holding."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Welles Wilder's Relative Strength Index says when a market has risen or fallen too far, too fast. Almost a century of the S&P 500 shows what his most quoted reading was worth to someone who traded on it."
key_points:
  - "Buying US shares below an RSI of 30 and selling above 70 earned 3.8% a year from 1928 to 2025 after costs, against 10.0% for holding and 6.3% for a fixed mix with as much in shares."
  - "A reading above 70 was followed by a month at least as good as usual, so selling there mostly meant missing a calm, rising market."
  - "Since 1979 the rule did about as well as the fixed mix, a difference that could simply be chance, but with a worst fall of about half its value against a fifth for the mix."
cover:
  image: /assets/images/articles/rsi-strategy-test/cover.jpg
  alt: "Painting of two boxers locked together in a dark ring, one bleeding, with a crowd of shouting men pressed against the ropes below them."
  credit: "George Bellows, Both Members of This Club, 1909, National Gallery of Art, Washington, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:George_Bellows,_Both_Members_of_This_Club,_1909,_NGA_30667.jpg"
  position: "50% 35%"
  creator: "George Bellows"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1995 the Relative Strength Index of the S&P 500 was above 70, the level its inventor called overbought, on 90 trading days, more than one in three. An investor who sold at that signal had left the market in August 1994 and stayed in Treasury bills, short loans to the US government, until July 1996, while US shares gained 37%. In 2008, the year Lehman Brothers failed, the same rule held shares almost all year and lost 30%.

Has it paid to buy when the RSI says oversold and sell when it says overbought? On the US stock market it has not. From 1928 to 2025 the rule earned 3.8% a year after costs, against 10.0% for simply holding shares, and less than a fixed mix of shares and bills that needed no signal at all. That fits the textbook view that past prices say little about the next month, and the well-known finding that markets which have risen tend to keep rising for a while.

The RSI is on almost every trading screen, so it matters whether its most quoted reading carries information. The test uses the S&P 500's daily closes from 1928 and the return of the US stock market with dividends, with one-month Treasury bills as cash and a cost of 0.1% for each switch.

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

**The rule earned 3.8% a year and holding shares 10.0%.** Part of that gap is simply time out of the market: the rule held shares only two days in five. A fairer yardstick is a fixed mix that always keeps two fifths in shares and the rest in bills. That mix earned 6.3% a year, so the signal itself cost about two and a half percentage points a year, a shortfall too large to be chance.

Nor did the rule buy much safety. Its worst fall was 80%, close to the 84% of holding shares through the Depression, while the fixed mix lost about half. A rule that buys after a sharp fall and waits for a strong rise before it sells can end up holding shares through an entire bear market, which is what it did in 2008.

## After a Reading Above 70 Shares Kept Rising

The rule's biggest cost came from its sales. Once it had sold above 70, it waited for a reading below 30 before buying back, and that took about half a year in the typical case. In six of ten of those stays in bills the market rose, and in the longest ones, such as the two years from August 1994, it rose by a third or more. After a reading above 70 the market usually went on rising:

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

**Up to 1978 the month after a reading above 70 earned almost twice as much as an ordinary month, and from 1979 just as much.** In neither period did an overbought market tend to fall. It was also the calmest state the market was in: after a close above 70 the next day swung at least a third less than usual. A high RSI mostly picked out steady rises, and selling into them meant giving up the part of the market with the best return for its risk.

That is what the research on momentum would lead you to expect. Markets that have gone up over the past weeks and months have tended to keep going up for a while, as the [history of trend following](/articles/trend-following-history) shows, and a reading above 70 is simply a strong recent rise. My [guide to the RSI](/articles/find-overbought-and-oversold-stocks-with-rsi) found a slightly weaker month after a crossing above 70 for most of ten large US companies from 2015 to 2025. That was a short period and mostly single shares. For the index over almost a century, the month after was not weaker.

## The First Oversold Signal Came Too Early

Wilder's other half says to buy when the RSI falls below 30. Counted day by day, that looks like it worked after his book came out: from 1979 the month after a day below 30 earned more than twice as much as an ordinary month. But a fall that pushes the RSI below 30 often keeps it there for weeks, and every one of those days counts. A trader can only act on the first close below 30, so it matters how those first signals did:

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

**Since 1979 the month after a first oversold signal earned 0.8%, slightly less than the 1.0% of an ordinary month.** That difference could simply be chance, so the first signal carried no edge. Before 1979 it was worse: the month after a first close below 30 lost money on average, and the gap with an ordinary month was too large to be chance. In the Depression and in the spring of 1940, when German troops overran France, the first oversold reading came near the start of the fall.

The bounce that the day-by-day count shows came later in a fall, after the RSI had been low for weeks, and often only after the worst days. In February 2020, as the pandemic reached Europe and the United States, the first close below 30 came with a fifth still to lose. From 1979, days below 30 were also the wildest ones, with the next day swinging more than twice as much as usual. The higher average return after them came with a much higher risk, which is what the textbook trade-off between risk and return predicts.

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

**Without costs the two-day rule beat the fixed mix by about two percentage points a year from 1979, and at 0.1% per switch the lead was almost gone.** It breaks even with the mix at a cost of about 0.12% per switch, and in the years after the book came out it only matched it. Before 1979 the same rule lost money even without costs. In those decades a day's move in the market tended to carry on a little the next day, which is the worst case for a rule that buys after a fall.

The [random walk](/articles/random-walk-stock-prices) of stock prices was never perfect: in the market as a whole, daily moves tended to carry on a little before 1979 and tended to partly reverse from about 2000 to 2025, much like the [short-term reversal](/articles/short-term-reversal) in single shares. A rule that bets on a quick bounce did well before costs only after 1979. That is my reading. The data shows when the change happened, not why.

## Holding Fewer Shares Explains Most of the Gap

The first trap is the yardstick. Against holding shares every version of the rule looks poor, because it sits in bills more than half the time and bills earn less than shares. Against the fixed mix the picture since 1979 is much closer: 7.9% a year for the rule and 7.5% for the mix, a difference that could simply be chance. The mix got there with far less risk, though. Its worst fall was about a fifth, against about half for the rule. The Depression doesn't explain the result either: measured from 1940 the rule earned 5.3% a year, against 6.8% for the mix.

The second trap is the choice of 14 days and of 30 and 70, which could have been picked to make the rule look good or bad:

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

**Before 1979 eleven of the twelve versions trailed the fixed mix, and from 1979 most of them were within about a percentage point of it.** The two exceptions are 25-day versions that traded only a handful of times, four and twenty switches over half a century, so a single lucky sale carries them.

Outside the United States the pattern is much the same. From 1990 to 2025 the month after a reading above 70 was better than an ordinary month in Japan, Germany and Hong Kong, and slightly lower in the United Kingdom and the United States. The first close below 30 did better than an ordinary month in the United Kingdom, Germany and Hong Kong, and about the same in Japan and the United States. In no market did an overbought reading come before a fall.

## What This Means for a Timing Signal

I would read the RSI as a description of the recent move and would not use 70 and 30 as a reason to trade the index. Over almost a century, selling above 70 gave up calm, rising markets, and buying at the first reading below 30 was usually too early. Since 1979 the rule did no better than a fixed mix of shares and bills that needed no signal, with much deeper falls.

This test covers the common reading of the RSI on a whole market, not everything Wilder wrote. He also looked for divergences, when the price makes a new high and the RSI doesn't, and for what he called failure swings, and neither is tested here. Single shares and other markets may behave differently. [Park and Irwin](https://ideas.repec.org/a/bla/jecsur/v21y2007i4p786-826.html){:target="_blank"}, who reviewed almost a hundred studies, found that technical rules more often showed a profit in currency and futures markets than in stocks, and that many of those results depend on which rules were tried.

The RSI does say something about risk. A reading below 30 came with daily swings about twice the usual size, and a reading above 70 with the calmest markets. For a risk manager that makes it a quick gauge of how stressed a market is. What would change my mind is a period in which the first close below 30, counted once per fall, clearly beats an ordinary month after costs.

### Data and method

**Source:** daily closes of the S&P 500 and the index it grew out of, from December 1927, and of the Nikkei 225, FTSE 100, DAX and Hang Seng from June 1989, via Yahoo Finance. The returns of the US stock market and of one-month Treasury bills come from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** the RSI uses Wilder's own smoothing of the average gain and loss over 14 days, on the price of the index. French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are price indices without dividends, in their own currency.

**What I did to it:** a close below 30 means shares from the next trading day and a close above 70 means Treasury bills from the next trading day. In between the rule keeps what it has. The test starts in March 1928, once the RSI has settled. Each switch costs 0.1%, and the fixed mix holds the rule's average share in shares every day without costs. The month after a signal is the compound return over the next 20 trading days. A first close below 30 is one after at least 20 closes at or above 30. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes and inflation, and costs are the same in every year, although trading was far more expensive before index funds and futures. Returns after readings on days next to each other overlap, which makes the day-by-day averages look more certain than they are. Wilder's divergences and failure swings are not tested.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Relative Strength Index](/projects/financetoolkit/docs/technicals/relative-strength-index) in several variants, including the two-day one. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** J. Welles Wilder, [New Concepts in Technical Trading Systems](https://openlibrary.org/works/OL5039607W){:target="_blank"} (Trend Research, 1978), where the RSI was introduced. Kok-Fai Wong, Meher Manzur and Boon-Kee Chew, [How Rewarding Is Technical Analysis? Evidence from Singapore Stock Market](https://econpapers.repec.org/RePEc:taf:apfiec:v:13:y:2003:i:7:p:543-551){:target="_blank"} (Applied Financial Economics, 2003), one of the few academic tests of RSI signals on a stock index. Cheol-Ho Park and Scott Irwin, [What Do We Know About the Profitability of Technical Analysis?](https://ideas.repec.org/a/bla/jecsur/v21y2007i4p786-826.html){:target="_blank"} (Journal of Economic Surveys, 2007), a review of almost a hundred studies and their pitfalls.

{% include ft-charts-script.html %}
