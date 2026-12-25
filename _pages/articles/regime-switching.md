---
title: "Regime Switching Tested: The Signal Came After the Fall"
seo_title: "Regime Switching Model for Stocks: Tested Since 1926"
date: 2035-05-01 15:00:00 +0200
last_modified_at: 2035-05-01
permalink: /articles/regime-switching
excerpt: "Refitted month by month on US shares from 1926 to 2025, a regime switching model had flagged a storm before only one of the 15 worst months. Moving to Treasury bills in its storms returned 8.9% a year, against 10.8% for holding shares."
description: "Hamilton's regime switching model tested on US stocks, 1926 to 2025: known at the time it flagged a storm before 1 of the 15 worst months, and switching to bills cost return."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A Markov switching model splits the stock market into calm spells and storms, and with hindsight it does so convincingly. The test is what it told an investor who only had the months up to then."
key_points:
  - "Known at the time, the model had flagged a storm before only one of the 15 worst months from 1937 to 2025. It mostly recognised a storm after the fall."
  - "What it did see was risk: after a storm signal the next month swung about 1.7 times as widely as after a calm one, while its average return was not lower."
  - "Switching to Treasury bills in storms returned 8.9% a year against 10.8% for holding shares. With hindsight the same rule would have earned 14.3%."
cover:
  image: /assets/images/articles/regime-switching/cover.jpg
  alt: "Painting of a man in a straw hat and a dog sitting on a plank at the edge of a dark, still bay, with a white sail on the water and black thunderclouds above."
  credit: "Approaching Thunder Storm, Martin Johnson Heade, 1859, The Metropolitan Museum of Art, CC0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Approaching_Thunder_Storm_MET_DT79.jpg"
  position: "50% 72%"
  creator: "Martin Johnson Heade"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

US shares lost 23% in October 1987, the month of Black Monday, their worst month since the 1930s. A regime switching model fitted on all US stock returns from 1926 to 2025 places that month in a storm with near certainty. The same model fitted at the end of September 1987, on the months up to then, gave a storm a chance of less than 1%.

Could the model have warned an investor in time? In this data it couldn't. Refitted at the end of every month on the returns known then, it had flagged a storm before only one of the 15 worst months from 1937 to 2025, which is about what a signal switched on at random 8% of the time would manage. What it did pick up was risk: after a storm signal, shares swung far more widely the next month, and on average they did not do worse. That fits what the textbooks say, that volatility comes in runs and that markets are hard to time. The test uses Kenneth French's monthly returns of the whole US stock market with dividends, from July 1926 to December 2025.

## Two Regimes Fit a Century of US Returns

James Hamilton introduced the model in 1989 to date recessions.[^hamilton] Growth of the US economy, he argued, switches between a normal state and a recession, which nobody observes directly, so the model works out from the data how likely each quarter is to belong to each state. Mary Hardy applied the same idea to monthly stock returns in 2001, to value the long-term equity guarantees of insurers.[^hardy] Each regime has its own average return and its own volatility, which measures how widely returns swing, and the market moves from one regime to the other with fixed odds each month.

Fitted on all months, the model splits US shares into a calm regime and a storm. Calm months swung with a volatility of about 13% a year, storm months about 35%. With hindsight most of the storms line up with the crashes everyone remembers:

{% capture code_states %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (factors["Mkt-RF"] + factors["RF"]).loc[:"2025-12"].rename("Market")

# two regimes, each with its own mean and volatility, fitted on all months
econometrics = Econometrics(data=market.to_frame(), changes="none")
np.random.seed(0)
summary = econometrics.get_markov_regime_switching()
np.random.seed(0)
probabilities = econometrics.get_markov_regime_switching(probabilities=True)

# the same model on the months from 1946, and with three regimes
econometrics_postwar = Econometrics(data=market.loc["1946-01":].to_frame(), changes="none")
np.random.seed(0)
summary_postwar = econometrics_postwar.get_markov_regime_switching()
np.random.seed(0)
summary_three = econometrics.get_markov_regime_switching(regimes=3)
```
{% endcapture %}
{% include ft-chart.html id="rgs-states" src="/assets/data/article-charts.json" label="Probability of the storm regime with hindsight and the monthly return of the US stock market, July 1926 to December 2025" code=code_states mcp="Fit a two-regime Markov switching model to the monthly Fama-French US market factor (Mkt-RF) from July 1926 to December 2025. What are the mean, volatility and expected duration of each regime, and what is the probability of the high-volatility regime in each month?" %}

**More than half of all storm months fell between 1929 and 1939, the years of the Great Depression.** After that the storms came in short bursts: the oil crisis and bear market of 1974, Black Monday, the end of the dotcom boom, the financial crisis of 2008, the pandemic of 2020 and the rate rises of 2022. A storm lasted about nine months on average and a calm spell more than four years, so as a description of the past the two regimes work well.

## Known at the Time, the Storm Showed Up After the Fall

A description made with hindsight judges each month with the returns before and after it. To see what an investor could have known, I refitted the model at the end of every month from December 1936 to November 2025, each time on the returns up to that month only, and read off the chance that the market was in a storm at that point. In the autumn of 2008, when Lehman Brothers collapsed, that chance stood at about a fifth at the end of September and jumped to near certainty only after October's fall:

{% capture code_realtime %}
```python
# pip install financetoolkit
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (factors["Mkt-RF"] + factors["RF"]).loc[:"2025-12"].rename("Market")


def storm_probability(returns, end):
    """Fit the model on the returns up to end and give the chance of the storm regime in that last period."""
    np.random.seed(0)
    econometrics = Econometrics(data=returns.loc[:end].to_frame(), changes="none")
    summary = econometrics.get_markov_regime_switching()["Market"]
    # Regime 1 is the calm one, Regime 2 the storm with the higher volatility
    storm = summary["Current Regime Probability"] if summary["Current Regime"] == 2 else 1 - summary["Current Regime Probability"]
    return storm, summary["Regime 2 Volatility"] * 12**0.5


# refit at the end of every month on the months up to then (about an hour, saved for the next charts)
cache = Path("regime_known_at_the_time.csv")
if cache.exists():
    known = pd.read_csv(cache, index_col=0)
else:
    ends = [str(month) for month in market.loc["1936-12":"2025-11"].index]
    known = pd.DataFrame([storm_probability(market, end) for end in ends], index=ends, columns=["Storm", "Storm volatility"])
    known.to_csv(cache)

econometrics = Econometrics(data=market.to_frame(), changes="none")
np.random.seed(0)
hindsight = econometrics.get_markov_regime_switching(probabilities=True)

# the 15 worst months: was a storm flagged at the end of the month before, on monthly and on weekly returns?
weekly = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="weekly")
weekly = (weekly["Mkt-RF"] + weekly["RF"]).rename("Market")
weekly.index = weekly.index.end_time.normalize()

worst = market.loc["1937-01":].nsmallest(15).index
flagged_monthly = {str(month): known.loc[str(month - 1), "Storm"] for month in worst}
flagged_weekly = {str(month): storm_probability(weekly, (month - 1).end_time.normalize())[0] for month in worst}
```
{% endcapture %}
{% include ft-chart.html id="rgs-realtime" src="/assets/data/article-charts.json" label="Probability of the storm regime known at the end of each month and with hindsight, and the volatility of the storm regime as fitted at the time, December 1936 to November 2025" code=code_realtime mcp="Fit a two-regime Markov switching model to the monthly Fama-French US market factor (Mkt-RF) from July 1926 to September 2008 only. Which regime is the last month in, with what probability, and what are the mean and volatility of each regime?" %}

**Of the 15 worst months from 1937 to 2025, the model known at the time had flagged a storm the month before only once, in the slump of 1938.** It flagged a storm in 8% of all months, so one hit in 15 is what chance alone would give. Black Monday, the 2008 crash and the pandemic fall of March 2020 all began in what the model called calm. The signal switched on after the first heavy loss and stayed on for a few months.

Part of the reason lies in what the model had learned. Fitted on the years to 1936, the storm it knew was the Depression: a volatility of about 45% a year that lasted three years on average. Against that, a fall of a few percent looked like an ordinary calm month, and it took a loss as large as October 1987's to change the model's mind. As the decades added shorter storms, the model's idea of a storm became milder and briefer, but it still needed a fall before it switched.

## After a Storm Signal, Shares Swung More Both Ways

Volatility comes in runs: a wild month tends to be followed by another one, which is the pattern I tested with [GARCH models since 1928](/articles/volatility-clustering-garch). The storm signal picked that up well. In the month after a storm signal, shares swung with a volatility of about 25% a year, against 15% after a calm signal, which is too large a difference to be chance.

The months after a storm signal held more large falls, but also far more large gains:

{% capture code_next %}
```python
# pip install financetoolkit
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (factors["Mkt-RF"] + factors["RF"]).loc[:"2025-12"].rename("Market")


def storm_probability(returns, end):
    np.random.seed(0)
    econometrics = Econometrics(data=returns.loc[:end].to_frame(), changes="none")
    summary = econometrics.get_markov_regime_switching()["Market"]
    storm = summary["Current Regime Probability"] if summary["Current Regime"] == 2 else 1 - summary["Current Regime Probability"]
    return storm, summary["Regime 2 Volatility"] * 12**0.5


cache = Path("regime_known_at_the_time.csv")
if cache.exists():
    known = pd.read_csv(cache, index_col=0)
else:
    ends = [str(month) for month in market.loc["1936-12":"2025-11"].index]
    known = pd.DataFrame([storm_probability(market, end) for end in ends], index=ends, columns=["Storm", "Storm volatility"])
    known.to_csv(cache)

# the return of the next month, after a calm or a storm signal at the end of the month before
signal = (known["Storm"] > 0.5).rename("Storm signal")
signal.index = pd.PeriodIndex(signal.index, freq="M") + 1
next_month = market.loc[signal.index]

ranges = pd.cut(next_month, [-np.inf, -0.10, -0.05, 0.0, 0.05, 0.10, np.inf])
shares = pd.crosstab(ranges, signal, normalize="columns")
volatility = next_month.groupby(signal).std() * 12**0.5
average = next_month.groupby(signal).mean()
```
{% endcapture %}
{% include ft-chart.html id="rgs-next" src="/assets/data/article-charts.json" label="Return of the US stock market in the month after a calm or a storm signal, share of months in each range, January 1937 to December 2025" code=code_next mcp="Fit a two-regime Markov switching model to the monthly Fama-French US market factor (Mkt-RF) from July 1926 to February 2009 only. Which regime is the last month in, and what were the monthly returns of Mkt-RF from March to June 2009?" %}

After a storm signal, about two months in five rose more than 5%, against one in seven after a calm signal. Next to that, falls of more than 5% were twice as common. **On average the month after a storm signal earned about 2.2%, against 0.9% after a calm one, a difference that could simply be chance.** The storm regime's negative average needs care here. With hindsight storm months lost money on average, but that is partly circular: a big fall is what puts a month in the storm. Known at the time, a storm meant more risk, and the higher risk came with returns that were, if anything, a little higher.

## Switching to Bills Cost About Two Points a Year

The obvious use of a storm signal is to step out of shares until it clears. The rule I tested holds the US stock market after a calm signal and one-month Treasury bills after a storm signal. It was out of shares in 86 of the 1,068 months from 1937 to 2025, and over those 89 years it fell well behind simply holding shares:

{% capture code_rule %}
```python
# pip install financetoolkit
from pathlib import Path

import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (factors["Mkt-RF"] + factors["RF"]).loc[:"2025-12"].rename("Market")
bills = factors["RF"].loc[:"2025-12"]


def storm_probability(returns, end):
    np.random.seed(0)
    econometrics = Econometrics(data=returns.loc[:end].to_frame(), changes="none")
    summary = econometrics.get_markov_regime_switching()["Market"]
    storm = summary["Current Regime Probability"] if summary["Current Regime"] == 2 else 1 - summary["Current Regime Probability"]
    return storm, summary["Regime 2 Volatility"] * 12**0.5


cache = Path("regime_known_at_the_time.csv")
if cache.exists():
    known = pd.read_csv(cache, index_col=0)
else:
    ends = [str(month) for month in market.loc["1936-12":"2025-11"].index]
    known = pd.DataFrame([storm_probability(market, end) for end in ends], index=ends, columns=["Storm", "Storm volatility"])
    known.to_csv(cache)

# shares after a calm signal, Treasury bills after a storm signal, decided at the end of the month before
in_shares = (known["Storm"] <= 0.5).astype(int)
in_shares.index = pd.PeriodIndex(in_shares.index, freq="M") + 1

rule = in_shares * market.loc[in_shares.index] + (1 - in_shares) * bills.loc[in_shares.index]
switches = in_shares.diff().abs().fillna(0)
rule_after_costs = rule - switches * 0.005

value = pd.DataFrame({"Holding shares": (1 + market.loc[rule.index]).cumprod(), "Switching rule": (1 + rule).cumprod()})
per_year = value.iloc[-1] ** (12 / len(value)) - 1
from_1990 = (1 + pd.DataFrame({"Holding shares": market.loc["1990-01":], "Switching rule": rule.loc["1990-01":]})).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="rgs-rule" src="/assets/data/article-charts.json" label="Value of $1 held in US shares or switched to Treasury bills in the storm regime known at the time, 1937 to 2025 and 1990 to 2025" code=code_rule mcp="What were the monthly returns of the Fama-French US market factor (Mkt-RF) and the risk-free rate (RF) from January 2020 to June 2020, and which regime does a two-regime Markov switching model fitted on Mkt-RF from July 1926 to March 2020 put March 2020 in?" %}

**The switching rule returned 8.9% a year, against 10.8% for holding shares.** Its volatility was lower, about 14% a year against 16%, but not by enough to make up for the lost return, so it also earned less for each unit of risk. Its worst fall was about as deep as that of the market, about half its value.

The cost came from the rebounds. The signal was on in April 2020, when US shares rose 14%, and in the spring of 2009, when they rose by about a quarter in four months. Two checks don't change the result: the years after Hamilton's paper, from 1990 to 2025, show the same gap, and a cost for each switch makes it slightly wider.

## Where It Misleads

### Hindsight Makes the Rule Look Brilliant

Run on the probabilities of the model fitted on all months, the same rule looks far better. Each month's probability then depends on that month's own return and on the months after it, which no investor had:

{% capture code_hindsight %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (factors["Mkt-RF"] + factors["RF"]).loc[:"2025-12"].rename("Market")
bills = factors["RF"].loc[:"2025-12"]

# the smoothed probabilities of the model fitted on all months: each one uses the months after it too
econometrics = Econometrics(data=market.to_frame(), changes="none")
np.random.seed(0)
probabilities = econometrics.get_markov_regime_switching(probabilities=True)
storm = probabilities[("Market", "Regime 2")]
storm.index = storm.index.asfreq("M")

# shares in the months the model calls calm, Treasury bills in the months it calls a storm
in_shares = (storm.loc["1937-01":] <= 0.5).astype(int)
rule_hindsight = in_shares * market.loc[in_shares.index] + (1 - in_shares) * bills.loc[in_shares.index]

value = pd.DataFrame({"Holding shares": (1 + market.loc["1937-01":]).cumprod(), "With hindsight": (1 + rule_hindsight).cumprod()})
fall_from_peak = value / value.cummax() - 1
```
{% endcapture %}
{% include ft-chart.html id="rgs-hindsight" src="/assets/data/article-charts.json" label="Value of $1 held in US shares or switched to Treasury bills with the storm regime known with hindsight, January 1937 to December 2025" code=code_hindsight mcp="Fit a two-regime Markov switching model to the monthly Fama-French US market factor (Mkt-RF) from July 1926 to December 2025 and give the probability of the high-volatility regime in each month from June 2008 to June 2009." %}

**With hindsight the rule returned 14.3% a year and never lost more than about a quarter of its value, against half for holding shares.** A backtest that uses the smoothed probabilities of a model fitted on the whole sample shows this kind of result, and it says nothing about what the model could have done. The test that counts refits the model on the data known at each date, as I did above.

### Without the 1930s the Storm Is a Third of All Months

What counts as a storm depends on the years the model is fitted on. On the months from 1946, without the Depression, the storm regime is much milder: a volatility of about 20% a year against 11% for calm months, and it covers a third of all months instead of one in seven. With three regimes on the whole sample, the wildest one holds only 40 months, all between 1931 and 1938. The model always finds regimes, but their meaning moves with the sample.

### Weekly Returns Gave No Earlier Warning

A monthly model only takes in a month once it has ended, so I ran the same check on weekly returns, again fitted on the data up to the end of the month before each of the 15 worst months. At that point it flagged a storm before two of them, in the bear market of 1974 and in the fall that followed the dotcom boom in 2002, while flagging a storm about one time in ten on ordinary dates. That is no better than the monthly model, and no better than chance.

## What This Means for a Risk Model

**I would use a regime switching model to describe risk, not to time the market.** It separates calm spells from storms convincingly, and once a storm has started it rightly says that the months ahead will swing widely. That is what Hardy used it for: insurers that guarantee a minimum return over many years need a model with the occasional long storm, which a single normal distribution misses.

For a forecast of direction, the data from 1937 to 2025 gives it no edge, because the signal came after the fall and the months after it earned no less than the others. Holding less in shares after wild months is the risk use of the same pattern, which I tested as a [volatility target on US shares since 1926](/articles/volatility-targeting-strategy). When a regime backtest looks too good, the first question is whether its probabilities were known at the time or smoothed with hindsight.

[^hamilton]: [James D. Hamilton, A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle, Econometrica (1989)](https://doi.org/10.2307/1912559){:target="_blank"}
[^hardy]: [Mary R. Hardy, A Regime-Switching Model of Long-Term Stock Returns, North American Actuarial Journal (2001)](https://doi.org/10.1080/10920277.2001.10595984){:target="_blank"}

### Data and method

**Source:** Kenneth French's Data Library, the monthly and weekly returns of the US stock market (Mkt-RF plus RF, all NYSE, AMEX and NASDAQ shares, value-weighted, with dividends) and the one-month Treasury bill (RF), July 1926 to December 2025.

**How the series are built:** the market return is the excess return of the market plus the bill rate. Weekly returns are French's weekly series, with each week dated at its end.

**What I did to it:** every model is a two-regime Markov switching model with a switching mean and volatility, fitted by maximum likelihood, with NumPy's random state set to 0 before each fit. The storm regime is the one with the higher volatility, and a month counts as a storm when its probability is above one half. Known at the time: the model is refitted at the end of every month from December 1936 to November 2025 on the returns from July 1926 to that month, and the probability of its last month is the signal for the next month. With hindsight: the smoothed probabilities of the model fitted on all months. After a storm signal the next month's average return was 2.2% against 0.9% (Welch's t-value 1.8, p-value 0.08) and its standard deviation 1.7 times as high (Levene's test, p-value below 0.001). The switching rule moves at the end of the month and earns the bill rate when out of shares; it switched 40 times from 1937 to 2025. The weekly check refits on weekly returns up to the end of the month before each of the 15 worst months, and on every end of June and December from 1936 to 2025 for how often it flags a storm.

**Limits:** monthly returns hide how a fall unfolds within a month. The fitted regimes depend on the starting values of the likelihood, which is why the seed is fixed. The rule is one simple use of the signal; scaling the amount of shares to the storm probability would be smoother, but it rests on the same signal that arrives late. The test covers the US stock market only.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's factor returns and fits the [Markov regime switching model](/projects/financetoolkit/docs/econometrics/markov-regime-switching). The Python button on each chart shows the code and the MCP button a question that returns data behind it.

**Further reading:** James D. Hamilton, [A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle](https://doi.org/10.2307/1912559){:target="_blank"} (Econometrica, 1989). Mary R. Hardy, [A Regime-Switching Model of Long-Term Stock Returns](https://doi.org/10.1080/10920277.2001.10595984){:target="_blank"} (North American Actuarial Journal, 2001). Andrew Ang and Geert Bekaert, [International Asset Allocation With Regime Shifts](https://doi.org/10.1093/rfs/15.4.1137){:target="_blank"} (Review of Financial Studies, 2002).

{% include ft-charts-script.html %}
