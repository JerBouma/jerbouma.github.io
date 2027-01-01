---
title: "Golden Cross Tested: Safer in Slow Falls, Late in Fast Ones"
seo_title: "Golden Cross Strategy Tested on the S&P 500 Since 1928"
date: 2038-05-11 15:00:00 +0200
last_modified_at: 2038-05-11
permalink: /articles/golden-cross-test
excerpt: "Holding US shares only between a golden cross and the next death cross of the S&P 500 earned 9.7% a year from 1928 to 2025 after costs, against 9.8% for holding them, with a worst fall of 45% instead of 84%. From 1987 it earned less than holding, and in 2020 the death cross came a week after the low."
description: "The golden cross tested on the S&P 500 from 1928 to 2025, after costs: it matched holding with half the worst fall, but lagged after 1987 and in fast crashes."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "When the S&P 500's 50-day average rises above its 200-day average, market commentators call it a golden cross, and the reverse a death cross. A century of data shows what the two signals were worth to an investor."
key_points:
  - "Holding US shares only between a golden cross and the next death cross earned 9.7% a year from 1928 to 2025 after costs, about the same as the 9.8% for holding them, with a worst fall of 45% instead of 84%."
  - "The rule switched about once a year, against six times a year for selling whenever the index closed below its 200-day average, so trading costs hardly touched it."
  - "From 1987 it earned about 1.5 percentage points a year less than holding, and in the fast crashes of 1987 and 2020 the death cross came after most of the fall."
cover:
  image: /assets/images/articles/golden-cross-test/cover.jpg
  alt: "Painting of the harbour of Le Havre in blue morning mist, with an orange sun low in the sky, its reflection on the water and small rowing boats in the foreground."
  credit: "Claude Monet, Impression, Sunrise, 1872, Musée Marmottan Monet, Paris, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Monet_-_Impression,_Sunrise.jpg"
  position: "50% 50%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The S&P 500 reached the low of the pandemic crash on 23 March 2020, a third below the record it had set five weeks earlier. A week later, with the index already 17% above that low, its 50-day average fell below its 200-day average. Traders call that a death cross and read it as a warning of worse to come. An investor who sold on it bought back at the next golden cross in July, 20% higher.

Did the two crosses tell investors anything over a longer stretch? Over the whole century they kept the return about the same as holding shares and made the losses far smaller. Holding the US stock market from each golden cross to the next death cross, with Treasury bills in between, earned 9.7% a year from 1928 to 2025 after costs, against 9.8% for holding all the time, and its worst fall was about half as deep. From 1987, though, it earned less than holding, and in the crashes of 1987 and 2020 it came too late.

That fits the textbook. Holding shares less of the time lowers the risk and usually the return, and a signal built on past prices of a large market rarely adds return for long. The cross is also a slower version of the [200-day moving average rule](/articles/200-day-moving-average), so the question is what waiting for a second average adds. I use the daily closes of the S&P 500 from 1928 for the signal and the return of the whole US stock market with dividends, with one-month Treasury bills as cash and a cost of 0.1% for each switch.

## The Cross Switched Once a Year, the 200-Day Rule Six Times

The names are traders' jargon, and I could not find who first used them. A golden cross is the day the average of the last 50 closes rises above the average of the last 200, which cover about ten months. A death cross is the day it falls back below. Because both lines are averages, they cross far less often than the price crosses its 200-day average. In 2020 the 50-day average took weeks to come down after the crash, and months to climb back:

{% capture code_crosses %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500's close and its 50-day and 200-day simple moving averages
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
fast = toolkit.technicals.get_moving_average(window=50, close_column="Close").squeeze()
slow = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()
averages = pd.DataFrame({"S&P 500": close, "50-day average": fast, "200-day average": slow}).loc["2019-07-01":"2020-12-31"]

# golden crosses (1) and death crosses (-1) of the 50-day and 200-day averages
signals = toolkit.technicals.get_signals(close_column="Close", short_window=50, long_window=200)
crosses = signals["Moving Average Crossover"].squeeze()
crosses = crosses[crosses.fillna(0) != 0].loc["1928-11-01":]

# switches per year: the crosses against closes on the other side of the 200-day average
cross_state = (fast > slow).astype(float).where(slow.notna()).loc["1928-11-01":]
price_state = (close > slow).astype(float).where(slow.notna()).loc["1928-11-01":]
decade = cross_state.index.year // 10 * 10
years = cross_state.groupby(decade).size() / 252
switches_per_year = pd.DataFrame({
    "Golden cross rule": cross_state.diff().abs().groupby(decade).sum() / years,
    "200-day rule": price_state.diff().abs().groupby(decade).sum() / years,
}).loc[1930:]
```
{% endcapture %}
{% include ft-chart.html id="gc-crosses" src="/assets/data/article-charts.json" label="The S&P 500 with its 50-day and 200-day moving averages from July 2019 to December 2020, and the switches per year of the golden cross rule and the 200-day rule by decade, 1928 to 2025" code=code_crosses mcp="On which days from January 2018 to December 2025 did the S&P 500 ^GSPC have a golden cross or a death cross of its 50-day and 200-day moving averages, using the Close?" %}

**Since 1928 the two averages crossed about once a year, while the price crossed its 200-day average about six times a year.** That held in every decade, the 1930s and the dot-com years included, with 50 golden and 50 death crosses in 97 years. Fewer switches mean lower trading costs and fewer false alarms, and that is the main thing the second average adds.

What the second average costs is time. When the market turns, the 50-day average still holds ten weeks of older prices, so the cross comes after the turn, and sometimes long after it.

## After 1987 a Death Cross Did Not Warn of Bad Years

Can two averages of old prices say anything about what comes next? In 1992 William Brock, Josef Lakonishok and Blake LeBaron [found on the Dow from 1897 to 1986](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html){:target="_blank"} that returns after the buy signals of simple moving average rules were higher than after their sell signals. Their rules set a short average of one to five days against a long one of 50 to 200 days, so the golden cross itself was not among them, but the idea is the same. Their data ends in 1986, so I split at the start of 1987. Before that year the crosses pointed the right way:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# golden crosses (1) and death crosses (-1) of the S&P 500's 50-day and 200-day averages
signals = toolkit.technicals.get_signals(close_column="Close", short_window=50, long_window=200)
crosses = signals["Moving Average Crossover"].squeeze()
crosses = crosses[crosses.fillna(0) != 0].loc["1928-11-01":]

# Kenneth French's daily US market return with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1928-11-01":"2025-12-31"]
market = factors["Mkt-RF"] + factors["RF"]

# the compound return over the next 252 trading days, from the day after the cross
next_year = np.expm1(np.log1p(market)[::-1].rolling(252).sum()[::-1].shift(-1))
last = market.index[-253]
days = market.index


def first_day(date):
    return days[days.searchsorted(date)]


after = {}
for name, (start, end) in {"1928 to 1986": ("1928-11-01", "1986-12-31"), "1987 to 2025": ("1987-01-01", "2025-12-31")}.items():
    part = crosses.loc[start:end]
    golden = [first_day(d) for d, s in part.items() if s == 1 and first_day(d) <= last]
    death = [first_day(d) for d, s in part.items() if s == -1 and first_day(d) <= last]
    every = next_year.loc[start:end]
    after[name] = {
        "Golden cross": next_year[golden].mean(),
        "Any day": every[every.index <= last].mean(),
        "Death cross": next_year[death].mean(),
        "Higher a year after a death cross": (next_year[death] > 0).mean(),
    }
after = pd.DataFrame(after)
```
{% endcapture %}
{% include ft-chart.html id="gc-after" src="/assets/data/article-charts.json" label="Average return of the US stock market in the 12 months after a golden cross of the S&P 500, after any day and after a death cross, 1928 to 1986 and 1987 to 2025" code=code_after mcp="On which days from January 2007 to December 2012 did the S&P 500 ^GSPC have a golden cross or a death cross of its 50-day and 200-day moving averages, using the Close, and what was its Close on each of those days?" %}

**Up to 1986 the year after a death cross returned 6% on average, against 11% after any day. From 1987 it returned 15%, against 12%.** The year after a golden cross was better than an ordinary year in both periods. With about 30 crosses of each kind before 1987 and 17 after, none of these gaps is large enough to rule out chance.

From 1987 the crosses behaved like the 200-day average, which said little about returns from then on either. In those years the US market was higher a year later after 14 of the 17 death crosses. A death cross said that the past ten weeks had been bad, and little about the year ahead.

## The Rule Earned What Holding Did, With Half the Worst Fall

The golden cross rule holds the US stock market from the day after a golden cross until the day after the next death cross, and Treasury bills in between. It held shares on two days in three. Over the whole period its value grew about as fast as that of holding shares, and it fell far less at its worst:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
fast = toolkit.technicals.get_moving_average(window=50, close_column="Close").squeeze()
slow = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(state, days):
    """The state of a close, held from the next trading day."""
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def largest_fall(returns):
    value = (1 + returns).cumprod()
    return (value / np.maximum(value.cummax(), 1) - 1).min()


start = "1928-11-01"
market, bills = all_market.loc[start:], all_bills.loc[start:]
golden_cross_rule = position((fast > slow).astype(float).where(slow.notna()), all_market.index).loc[start:]
day_200_rule = position((close > slow).astype(float).where(slow.notna()), all_market.index).loc[start:]

returns = pd.DataFrame({
    "Held all the time": market,
    "Golden cross rule": follow(golden_cross_rule, market, bills),
    "200-day rule": follow(day_200_rule, market, bills),
})
value = 100 * (1 + returns).cumprod()
fall_from_peak = value / value.cummax().clip(lower=100) - 1

# a fixed mix with the rule's average share in shares, and the same from 1987
share = golden_cross_rule.mean()
mix = share * market + (1 - share) * bills
summary = {
    "From 1928": {**returns.apply(per_year).to_dict(), "Fixed mix": per_year(mix), "Largest fall, rule": largest_fall(returns["Golden cross rule"]), "Largest fall, held": largest_fall(market)},
    "From 1987": {**returns.loc["1987-01-01":].apply(per_year).to_dict(), "Largest fall, rule": largest_fall(returns["Golden cross rule"].loc["1987-01-01":]), "Largest fall, held": largest_fall(market.loc["1987-01-01":])},
}

# the market's return and volatility per year on days in and out of shares, from 1987
held, later = golden_cross_rule.loc["1987-01-01":], market.loc["1987-01-01":]
in_and_out = pd.DataFrame({
    "After a golden cross": {"Return": later[held == 1].mean() * 252, "Volatility": later[held == 1].std() * 252 ** 0.5},
    "After a death cross": {"Return": later[held == 0].mean() * 252, "Volatility": later[held == 0].std() * 252 ** 0.5},
})
```
{% endcapture %}
{% include ft-chart.html id="gc-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held all the time, with the golden cross rule and with the 200-day rule, and the fall of each from its previous peak, November 1928 to December 2025" code=code_value mcp="What were the yearly returns of Kenneth French's US market factor and the risk-free rate from 1987 to 2025?" %}

**From 1928 the rule earned 9.7% a year after costs, against 9.8% for holding, and its worst fall was 45% against 84%.** That is as deep as the worst fall of the 200-day rule, which earned a little more, a difference that could simply be chance. Holding fewer shares lowers the risk by itself, without any signal. But a fixed mix with two thirds in shares and the rest in bills still lost more than two thirds of its value in the Depression, so the smaller fall also came from the timing of the signal.

From 1987 the result is less kind. The rule earned about 1.5 percentage points a year less than holding, a gap that could simply be chance, and about the same as a fixed mix with three quarters in shares. It still lost less at its worst, about a third against more than half for holding. The 200-day rule, which sells sooner, lost only about a fifth.

Shares earned about as much after a death cross as after a golden cross in those years, but they swung far more after a death cross: about 25% a year against 16%, measured as the volatility of daily returns. So the rule kept lowering the risk after it had stopped adding return.

## The Death Cross Came Too Late for a Fast Crash

At the median death cross the S&P 500 was already about a tenth below its highest close of the year before. How much that delay cost depended on how fast the market fell. Since 1928 the US market lost more than a fifth of its value 16 times, and the rule helped far more in the slow falls than in the quick ones:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
fast = toolkit.technicals.get_moving_average(window=50, close_column="Close").squeeze()
slow = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# golden crosses (1) and death crosses (-1) of the 50-day and 200-day averages
signals = toolkit.technicals.get_signals(close_column="Close", short_window=50, long_window=200)
crosses = signals["Moving Average Crossover"].squeeze()
crosses = list(crosses[crosses.fillna(0) != 0].loc["1928-11-01":].items())

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(state, days):
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


start = "1928-11-01"
market, bills = all_market.loc[start:], all_bills.loc[start:]
golden_cross_rule = position((fast > slow).astype(float).where(slow.notna()), all_market.index).loc[start:]
day_200_rule = position((close > slow).astype(float).where(slow.notna()), all_market.index).loc[start:]
value = pd.DataFrame({
    "Market": (1 + market).cumprod(),
    "Golden cross rule": (1 + follow(golden_cross_rule, market, bills)).cumprod(),
    "200-day rule": (1 + follow(day_200_rule, market, bills)).cumprod(),
})

# every fall of more than 20% from a record to the low before the next record
depth = value["Market"] / value["Market"].cummax() - 1
falls = {}
for _, spell in depth.groupby((depth == 0).cumsum()):
    if spell.min() < -0.2:
        top, low = spell.index[0], spell.idxmin()
        name = f"{top.year}" if top.year == low.year else f"{top.year} to {low.year}"
        falls[name] = (value.loc[low] / value.loc[top] - 1).to_dict() | {"Days": (low - top).n}
falls = pd.DataFrame(falls).T

# how far the index stood below its high of the past year at each death cross,
# and how many times it was higher at the next golden cross
below_high = pd.Series({d: close[d] / close[:d].iloc[-252:].max() - 1 for d, s in crosses if s == -1})
higher_at_next_golden = sum(close[crosses[i + 1][0]] > close[d] for i, (d, s) in enumerate(crosses) if s == -1 and i + 1 < len(crosses))
```
{% endcapture %}
{% include ft-chart.html id="gc-falls" src="/assets/data/article-charts.json" label="Return of the US stock market, the golden cross rule and the 200-day rule in sixteen falls of more than a fifth, from the peak to the low, November 1928 to December 2025" code=code_falls mcp="What were the Close and the 50-day and 200-day simple moving averages of the S&P 500 ^GSPC on each trading day from 17 February to 9 April 2020, using the Close?" %}

**In the six falls that took more than a year the market lost about half its value on average, and the rule 6%.** They run from the Depression to the financial crisis of 2007 to 2009, and in each of them the rule sold well before the low and sat out most of the fall.

In the ten shorter falls it lost about 14% on average, against 25% for the market, but in two of them it came too late. In 1987 the market lost a third in just over three months, with Black Monday, the day the S&P 500 fell by a fifth, in the middle of them, and the rule lost a quarter. In 2020 it took the full fall of about a third. The 200-day rule, which reacts to the price itself, lost a tenth in 1987 and about a sixth in 2020.

The delay also has a cost in ordinary years. After 37 of the 50 death crosses the index was higher at the next golden cross than on the day the rule sold. The rule paid for its protection in the long falls by selling low and buying back higher most of the other times.

## The Tie With Holding Rests on the Depression, the Lower Risk Does Not

The first trap is the starting year. From November 1929, a month after the crash, to September 1932 the rule was out of shares while the market lost three fifths of its value. Without that one exit the rule would have been about 1.3 percentage points a year behind holding from 1928. Measured from 1940 it was about one point behind, with a worst fall of about a third against more than half for holding, so the lower risk does not depend on the Depression. The comparison with the single average does: from 1940 the worst fall of the 200-day rule was only about a fifth, so outside the Depression the cross protected less.

The second trap is the choice of 50 and 200 days, which could have been picked because they worked. No pair of averages stood out, and the cost of a switch hardly mattered for a rule that trades once a year:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(state, days):
    return state.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def largest_fall(returns):
    value = (1 + returns).cumprod()
    return (value / np.maximum(value.cummax(), 1) - 1).min()


def cross_rule(level, short, long, days):
    fast, slow = level.rolling(short).mean(), level.rolling(long).mean()
    return position((fast > slow).astype(float).where(slow.notna()), days)


# eight pairs of averages, as the lead of the rule over holding, from September 1929
parts = {"1928 to 1986": slice("1929-09-01", "1986-12-31"), "1987 to 2025": slice("1987-01-01", "2025-12-31")}
pairs = {}
for short, long in ((5, 200), (20, 100), (20, 200), (50, 150), (50, 200), (50, 250), (100, 200), (100, 300)):
    held = cross_rule(close, short, long, all_market.index)
    pairs[f"{short} and {long} days"] = {name: per_year(follow(held[part], all_market[part], all_bills[part])) - per_year(all_market[part]) for name, part in parts.items()}
pairs = pd.DataFrame(pairs).T

# the cost of a switch, for the golden cross rule and the 200-day rule
start = "1928-11-01"
market, bills = all_market.loc[start:], all_bills.loc[start:]
golden_cross_rule = cross_rule(close, 50, 200, all_market.index).loc[start:]
slow = close.rolling(200).mean()
day_200_rule = position((close > slow).astype(float).where(slow.notna()), all_market.index).loc[start:]
by_cost = pd.DataFrame({
    f"{cost:.1%}": {
        "Golden cross rule": per_year(follow(golden_cross_rule, market, bills, cost)) - per_year(market),
        "200-day rule": per_year(follow(day_200_rule, market, bills, cost)) - per_year(market),
    }
    for cost in (0, 0.001, 0.002, 0.005, 0.01)
}).T

# without the exit from November 1929 to September 1932, and from 1940
out = golden_cross_rule.loc["1929-09-01":"1932-12-31"]
out = out[out == 0].index
stayed = golden_cross_rule.copy()
stayed.loc[out[0]:out[-1]] = 1
without_exit = per_year(follow(stayed, market, bills)) - per_year(market)
from_1940 = {"Rule": per_year(follow(golden_cross_rule.loc["1940":], market.loc["1940":], bills.loc["1940":])), "Held": per_year(market.loc["1940":]),
             "Largest fall, rule": largest_fall(follow(golden_cross_rule.loc["1940":], market.loc["1940":], bills.loc["1940":])), "Largest fall, held": largest_fall(market.loc["1940":])}

# three other markets in US dollars, each with the averages of its own value, from July 1991
since = "1991-07-01"
markets = {"United States": {
    "Held all the time": per_year(market.loc[since:]), "Golden cross rule": per_year(follow(golden_cross_rule.loc[since:], market.loc[since:], bills.loc[since:])),
    "Largest fall held": largest_fall(market.loc[since:]), "Largest fall rule": largest_fall(follow(golden_cross_rule.loc[since:], market.loc[since:], bills.loc[since:])),
}}
for region in ("Europe", "Japan", "Asia Pacific ex Japan"):
    data = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], region=region).loc[:"2025-12-31"]
    total, cash = data["Mkt-RF"] + data["RF"], data["RF"]
    held = cross_rule((1 + total).cumprod(), 50, 200, total.index).loc[since:]
    rule = follow(held, total.loc[since:], cash.loc[since:])
    markets[region] = {"Held all the time": per_year(total.loc[since:]), "Golden cross rule": per_year(rule),
                       "Largest fall held": largest_fall(total.loc[since:]), "Largest fall rule": largest_fall(rule)}
markets = pd.DataFrame(markets).T
```
{% endcapture %}
{% include ft-chart.html id="gc-checks" src="/assets/data/article-charts.json" label="Lead of the moving average crossover rule over holding the US stock market for eight pairs of averages and by the cost of a switch, and the return and largest fall of the golden cross rule in the United States, Europe, Japan and Asia Pacific ex Japan, to December 2025" code=code_checks mcp="On which days from January 2019 to December 2025 did the Nikkei 225 ^N225 have a golden cross or a death cross of its 50-day and 200-day moving averages, using the Close?" %}

**From 1987 every one of the eight pairs of averages earned less than holding, by about one to four percentage points a year.** Before 1987 they were spread around zero, and 50 and 200 days was among the better pairs. So the usual setting was one of the luckier choices before 1987, and no setting helped after it.

The cost of trading is the trap that matters least here. At 1% a switch, which is far above what trading a whole market costs with index funds or futures, the golden cross rule would have been about one point a year behind holding. The 200-day rule's lead over holding was gone at 0.2% a switch, and at 1% it was five points behind.

The third check is the market. From the middle of 1991 the rule lost about 35% at its worst in the United States, Europe, Japan and Asia Pacific outside Japan, against 55% to 62% for holding. It earned a little less than holding in three of them and a little more in Japan, where shares went nowhere for decades after [the bubble of the 1980s](/articles/japan-bubble-economy-1989).

## What This Means for a Trend Signal

I would read the golden and death cross as a slow switch for risk. Over 97 years it lowered the worst fall with a sixth of the trades of the 200-day rule, although from 1940 it protected less than that rule did. From 1987 it earned about 1.5 percentage points a year less than holding, a gap too small to be sure of, and about what a fixed mix with the same amount in shares earned. That is the trade-off the textbook describes: less time in shares means less risk, and less return once the signal stopped adding any of its own.

Next to that, the rule is slow by design, which makes it useful against a bear market that takes a year or more and of little use when a market falls by a third within weeks, as it did in 2020. In a stress test I would not count on it in a fall like those of 1987 or 2020, when the death cross came after most of the loss.

What would change my mind is a long stretch of new data in which the year after a death cross is clearly worse than the year after a golden cross. Before 1987 it was worse, but with too few crosses to rule out chance. Until then, the part of the signal I would build on is the difference in how much the market swings on either side of the cross.

### Data and method

**Source:** daily closes of the S&P 500 and the index it grew out of, from December 1927, via Yahoo Finance. The returns of the US stock market, of one-month Treasury bills and of the three other markets come from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** the 50-day and 200-day averages are simple moving averages of the index's close. A golden cross is the day the 50-day average closes above the 200-day one after being below it, a death cross the reverse. French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are in US dollars with dividends and use the averages of their own value.

**What I did to it:** the golden cross rule holds the US stock market from the day after a golden cross until the day after the next death cross, and Treasury bills otherwise, with a cost of 0.1% for each switch. The 200-day rule holds shares the day after a close above the 200-day average. The test starts in November 1928, once the 200-day average has a value. Until 1952 the exchange also traded on Saturdays, which the index data leaves out, so the last signal is kept on those days. The returns after a cross are for the next 252 trading days, and a cross only counts if a full year follows it before the end of 2025. When I say that a difference could be chance, its t-value is below 2; the values, with Newey-West standard errors for the overlapping windows, are in the notes of the charts.

**Limits:** returns are before taxes, which would hurt the 200-day rule more than the golden cross rule because it sells far more often, and before inflation. Costs are the same in every year, although trading was far more expensive for most of the century. There are only 50 crosses of each kind, so the returns after a cross rest on few cases. The signal comes from the S&P 500 and is applied to the whole US market.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [moving average](/projects/financetoolkit/docs/technicals/moving-average) in many variants and the golden and death crosses among its trading signals. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** William Brock, Josef Lakonishok and Blake LeBaron, [Simple Technical Trading Rules and the Stochastic Properties of Stock Returns](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html){:target="_blank"} (Journal of Finance, 1992), the first large test of moving average rules on the Dow from 1897 to 1986. Ryan Sullivan, Allan Timmermann and Halbert White, [Data-Snooping, Technical Trading Rule Performance, and the Bootstrap](https://econpapers.repec.org/RePEc:bla:jfinan:v:54:y:1999:i:5:p:1647-1691){:target="_blank"} (Journal of Finance, 1999), on how much of that result survives when thousands of rules are tried and on the years after 1986. The [200-day moving average test](/articles/200-day-moving-average) on this site, which uses the same data and costs for the single average.

{% include ft-charts-script.html %}
