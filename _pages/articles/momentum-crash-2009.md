---
title: "Momentum and Its Crashes"
seo_title: "Momentum Crash of 2009: Winners Minus Losers Since 1927"
date: 2027-01-21 15:00:00 +0100
last_modified_at: 2027-01-21
permalink: /articles/momentum-crash-2009
excerpt: "One dollar in US momentum at the end of 1926 was worth $88.62 in February 2009 and $44.02 three months later, a fall of 50.3% while the market rose 26.3%. Over the 99 years to the end of 2025 past winners beat past losers by 5.6% a year."
description: "The momentum crash of 2009 in numbers: past winners beat past losers by 5.6% a year from 1927 to 2025, and lost 50.3% against them in three months of 2009."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Buying the shares that rose and selling the ones that fell is among the best-paid patterns in the data. Twice it lost more than half within three months, right after the market turned up."
key_points:
  - "Between January 1927 and December 2025 the US shares with the highest return over the past year returned 5.6% a year more than those with the lowest, a difference too large to be chance."
  - "Between the end of February and the end of May 2009 that portfolio lost 50.3% while the market rose 26.3%, because past losers returned 94.2% and past winners 15.9%. In July and August 1932 it lost 69.8% in the same way."
  - "A lot hangs on a few months, as the compound return is 6.2% a year without two months of 1932 and three of 2009 and 4.2% with them. From January 2009 to December 2025 US momentum averaged -0.9% a year, which could simply be chance."
cover:
  image: /assets/images/articles/momentum-crash-2009/cover.jpg
  alt: "Oil painting of four racehorses at full gallop on a green course under a dark, stormy sky, their jockeys in coloured silks leaning forward with raised whips."
  credit: "The Epsom Derby, Théodore Géricault, 1821, public domain (Musée du Louvre, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jean_Louis_Th%C3%A9odore_G%C3%A9ricault_001.jpg"
  position: "50% 60%"
  creator: "Théodore Géricault"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put into US momentum at the end of December 1926 was worth $88.62 at the end of February 2009. Three months later it was worth $44.02, a fall of 50.3% in months in which the US stock market rose 26.3%.

Does it pay to buy the shares that went up and sell the ones that went down? Over the 99 years to the end of 2025 it did, by 5.6% a year, which is too much to be chance. However, twice the portfolio lost more than half of its value within three months, both times right after the market turned up from a long fall. Momentum sits in factor funds and risk models with an average return and a volatility, and neither of the two shows that the losses come together and at one kind of moment.

The crashes are the risk that came with that return. The test covers a portfolio on paper that buys winners, sells losers short and pays no costs, so it doesn't show what a momentum fund earned. I use the daily returns of Kenneth French's six portfolios formed on size and past return from January 1927 to December 2025, and his momentum factors for the developed markets outside the United States from November 1990.

## Winners Beat Losers by 5.6% a Year

The pattern got its name from Narasimhan Jegadeesh and Sheridan Titman. In [Returns to Buying Winners and Selling Losers](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (1993) they sorted the shares on the NYSE and AMEX on their return over the past six months, bought the best and sold the worst, and held both for six months. Between 1965 and 1989 that gave a compounded excess return of 12.01% a year. [Mark Carhart](https://doi.org/10.1111/j.1540-6261.1997.tb03808.x){:target="_blank"} used a one-year version in 1997 to explain why mutual funds with a good year tended to have another one, and since then momentum has been the usual fourth factor next to the market, size and value.

The portfolio used here is Kenneth French's version of it. Every month all US shares are sorted on their return over the eleven months that end one month before, and the portfolio buys the 30% with the highest return, the winners, and sells the 30% with the lowest, the losers. It does that for small and for large companies and takes the average. The value of one dollar in that portfolio, and in the second tab its average return per decade:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return (the value-weighted returns come first in the file)
six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the value of one dollar, the average return per year with its t-value, and the average per decade
value_of_one_dollar = (1 + momentum).cumprod()
average_per_year = momentum.mean() * 12
compound_per_year = value_of_one_dollar.iloc[-1] ** (12 / len(momentum)) - 1
t_value = momentum.mean() / (momentum.std() / np.sqrt(len(momentum)))
volatility = momentum.std() * np.sqrt(12)
per_decade = momentum.groupby(momentum.index.year // 10 * 10).mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="mom-growth" src="/assets/data/article-charts.json" label="Value of one dollar in US momentum, December 1926 to December 2025, and the average return per year of momentum per decade" code=code_growth mcp="Using Kenneth French's six US portfolios on size and prior return, what was the average return per year of past winners minus past losers in each decade from January 1927 to December 2025, and what was one dollar in it worth at the end?" %}

**Over the 1,188 months past winners returned 5.6% a year more than past losers.** That is more than the 4.2% a year of [the value premium over almost the same years](/articles/value-premium-drawdown). The compound return is lower, at 4.2% a year, because of a volatility of 16.5% and a few very large losses.

The losses weigh on some decades far more than on others, as the second tab shows. Momentum returned 31.4% a year from 1927 to 1929 and then lost 11.0% a year in the 1930s. It was back at 12.9% a year in the 1990s and stayed below 4% a year in each decade from 2000.

## In Three Months of 2009 Momentum Lost 50.3%

With a volatility of 16.5% a year, a three-month loss of half the portfolio is about six standard deviations away, and it happened twice. How far the value of that dollar stood below its earlier high in every month, and in the second tab the ten worst months with the return of the market next to them:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return (the value-weighted returns come first in the file)
six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the market and the one-month Treasury bill, from the Fama/French factors
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc["1927-01-01":"2025-12-31"]
market = monthly(factors["Mkt-RF"] + factors["RF"])
bill = monthly(factors["RF"])

# the fall below the earlier month-end high
value_of_one_dollar = (1 + momentum).cumprod()
fall_from_high = value_of_one_dollar / value_of_one_dollar.cummax() - 1

three_months_of_2009 = value_of_one_dollar["2009-05"] / value_of_one_dollar["2009-02"] - 1
low_after_2009 = fall_from_high.loc["2009-03":].min()
low_after_1932 = fall_from_high.loc["1932-06":"1969-12"].min()
fall_at_end = fall_from_high.iloc[-1]

# a loss of half in three months, in standard deviations of a three-month return
standard_deviations = three_months_of_2009 / (momentum.std() * np.sqrt(3))

# the ten worst months of momentum, with the return of the market in the same month
worst = pd.DataFrame({"Momentum": momentum, "Market": market}).sort_values("Momentum").head(10)
```
{% endcapture %}
{% include ft-chart.html id="mom-falls" src="/assets/data/article-charts.json" label="Fall of US momentum below its earlier high, December 1926 to December 2025, and the return of momentum and of the US market in the ten worst months of momentum" code=code_falls mcp="Using Kenneth French's six US portfolios on size and prior return, how far did past winners minus past losers fall from its high of February 2009 to May 2009 and to January 2010, and what were its ten worst months between January 1927 and December 2025?" %}

**Between the end of February and the end of May 2009 momentum lost 50.3%, and at its low of January 2010 it was 58.9% below its high.** At the end of December 2025, almost 17 years later, the portfolio was still 36.2% below the level of February 2009.

The fall of the 1930s was deeper. Momentum lost 69.8% in July and August 1932 alone, and from its high of May 1932 to its low of October 1942 it lost 88.5%. It took until December 1969 to reach the old high again, more than 37 years later.

The ten worst months in the second tab have a lot in common. The market rose in all of them, by between 3.9% and 37.1%, and nine of the ten came after two years in which the market had fallen. Momentum made money during the long falls that followed the [crash of 1929](/articles/stock-market-crash-1929) and that surrounded [the failure of Lehman Brothers](/articles/lehman-brothers-2008-financial-crisis), and it lost when the recovery started.

## The Losers Rose 94.2% and the Winners 15.9%

With a loss of half you would expect the winners to have collapsed, but they went up as well. The portfolio is the difference between two groups of shares, so it helps to look at both of them. The return of past winners, past losers and the market while the market fell and in the months after its low, for 2008 to 2009 and in the second tab for 1929 to 1932:

{% capture code_sides %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return (the value-weighted returns come first in the file)
six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the market and the one-month Treasury bill, from the Fama/French factors
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc["1927-01-01":"2025-12-31"]
market = monthly(factors["Mkt-RF"] + factors["RF"])
bill = monthly(factors["RF"])


def total(returns):
    return (1 + returns).prod() - 1


# what winners, losers and the market returned while the market fell and in the months after its low
portfolios = pd.DataFrame({"Winners": winners, "Losers": losers, "Market": market, "Momentum": momentum})
windows = {
    "Nov 2007 to Feb 2009": ("2007-11", "2009-02"),
    "Mar 2009 to May 2009": ("2009-03", "2009-05"),
    "Sep 1929 to Jun 1932": ("1929-09", "1932-06"),
    "Jul 1932 to Aug 1932": ("1932-07", "1932-08"),
}
sides = pd.DataFrame({label: portfolios.loc[start:end].apply(total) for label, (start, end) in windows.items()})
```
{% endcapture %}
{% include ft-chart.html id="mom-sides" src="/assets/data/article-charts.json" label="Total return of past winners, past losers and the US market from November 2007 to February 2009 and from March to May 2009, and the same from September 1929 to June 1932 and in July and August 1932" code=code_sides mcp="Using Kenneth French's six US portfolios on size and prior return, what did past winners, past losers and the US market return from November 2007 to February 2009 and from March to May 2009?" %}

**Between March and May 2009 the past losers returned 94.2% and the past winners 15.9%, with the market at 26.3%.** The whole loss came from the shares the portfolio had sold, which almost doubled in three months.

The months before explain why. Between November 2007 and February 2009 the market lost 50.2%, the winners lost about as much and the losers lost 67.1%, so momentum gained 39.6% while everything fell. The second tab has the same two steps in the 1930s. Momentum gained 34.3% between September 1929 and June 1932, and in July and August 1932 the losers returned 227.5% against 85.0% for the winners. Kent Daniel and Tobias Moskowitz, who looked at the most extreme tenth of winners and losers in [Momentum Crashes](https://doi.org/10.1016/j.jfineco.2015.12.002){:target="_blank"} (2016), found 163% against 8% for the three months of 2009.

## After a Two-Year Fall the Portfolio Is Short the Market

After a long fall the past losers are the shares that fell most with the market, and those tend to be the ones with a high beta, the sensitivity of a share to the market. The past winners are the shares that held up, so momentum ends up buying low beta and selling high beta. The return of momentum in months after a two-year fall in the market and in all other months, and in the second tab the beta of both sides:

{% capture code_states %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return (the value-weighted returns come first in the file)
six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the market and the one-month Treasury bill, from the Fama/French factors
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc["1927-01-01":"2025-12-31"]
market = monthly(factors["Mkt-RF"] + factors["RF"])
bill = monthly(factors["RF"])

# the state of the market: was its total return over the 24 months before the month below zero?
two_years = (1 + market).rolling(24).apply(np.prod, raw=True) - 1
state = pd.DataFrame({
    "momentum": momentum,
    "market": market - bill,
    "winners": winners - bill,
    "losers": losers - bill,
    "after fall": two_years.shift(1) < 0,
}).loc["1929-01":]
state["up"] = state["market"] > 0

# the average return per year of momentum in each state, and after a fall by the direction of the market
per_state = state.groupby("after fall")["momentum"].agg(["size", "mean"])
per_state["per year"] = per_state["mean"] * 12
per_direction = state[state["after fall"]].groupby("up")["momentum"].agg(["size", "mean"])
per_direction["per year"] = per_direction["mean"] * 12


def beta(returns, market_returns):
    return returns.cov(market_returns) / market_returns.var()


# the market beta of winners, losers and momentum in both states
betas = state.groupby("after fall").apply(
    lambda part: pd.Series({name: beta(part[name], part["market"]) for name in ["winners", "losers", "momentum"]})
)

# the volatility of momentum itself over the 126 trading days before each month, in five groups
daily = (six_daily["SMALL HiPRIOR"] + six_daily["BIG HiPRIOR"]) / 2 - (six_daily["SMALL LoPRIOR"] + six_daily["BIG LoPRIOR"]) / 2
realised = (daily.rolling(126).std() * np.sqrt(252)).dropna()
realised = realised.groupby(realised.index.asfreq("M")).last().shift(1)
both = pd.DataFrame({"momentum": momentum, "volatility": realised}).dropna()
per_fifth = both.groupby(pd.qcut(both["volatility"], 5, labels=False))["momentum"].mean() * 12
volatility_before_march_2009, median_volatility = realised["2009-03"], realised.median()
```
{% endcapture %}
{% include ft-chart.html id="mom-states" src="/assets/data/article-charts.json" label="Average return per year of US momentum after a two-year fall in the market and in all other months, and the market beta of past winners and past losers in both states, January 1929 to December 2025" code=code_states mcp="Using Kenneth French's six US portfolios on size and prior return, what was the average return per year of past winners minus past losers from January 1929 to December 2025 in months after a two-year fall in the US market and in all other months?" %}

**In the 191 months that came after a two-year fall in the market, momentum lost 14.8% a year, against a gain of 9.1% a year in the other 973 months.** That gap is too large to be chance, and it comes from the beta of both sides, which is in the second tab. After a fall the losers had a beta of 1.62 and the winners of 1.01, which gives the portfolio a beta of -0.61. In the other months the two sides were close, at 1.19 and 1.15.

After a long fall momentum is mostly a position against the market. In the 87 of those months in which the market fell again it gained 29.6% a year, and in the 104 in which the market rose it lost 52.0% a year. Daniel and Moskowitz describe the crashes the same way, as coming after market declines, when volatility is high, and together with market rebounds.

The state of the market is known before the month starts, and so is a second sign, the volatility of momentum itself. [Pedro Barroso and Pedro Santa-Clara](https://doi.org/10.1016/j.jfineco.2014.11.010){:target="_blank"} (2015) found that its risk varies a lot over time and can be predicted. Over the six months before March 2009 the volatility of the portfolio was 36.6% a year, against a median of 8.3%. In the fifth of months with the highest volatility beforehand momentum lost 6.3% a year, and in the fifth with the lowest it gained 14.1%.

## Momentum Paid 11.2% a Year After the First Sample, Until 2009

David McLean and Jeffrey Pontiff found in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016) that the returns of 97 published patterns were 58% lower after publication. Momentum before, during and after the sample of Jegadeesh and Titman, with the years after it split at the end of 2008, next to momentum among small and among large companies:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return (the value-weighted returns come first in the file)
six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# momentum among small and among large companies
small = six["SMALL HiPRIOR"] - six["SMALL LoPRIOR"]
large = six["BIG HiPRIOR"] - six["BIG LoPRIOR"]


def t_value(returns):
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


# before, during and after the sample of Jegadeesh and Titman (1993), with the years after it split at the end of 2008
periods = {}
for start, end in [("1927-01", "1964-12"), ("1965-01", "1989-12"), ("1990-01", "2008-12"), ("2009-01", "2025-12")]:
    periods[f"{start} to {end}"] = {
        "Momentum": momentum.loc[start:end].mean() * 12,
        "t-value": t_value(momentum.loc[start:end]),
        "Small companies": small.loc[start:end].mean() * 12,
        "Large companies": large.loc[start:end].mean() * 12,
    }
periods = pd.DataFrame(periods).T

# the whole period after the sample, with its 95% interval, and the same for large and small companies
after = momentum.loc["1990-01":]
after_per_year, after_t_value = after.mean() * 12, t_value(after)
half_width = 1.96 * after.std() / np.sqrt(len(after)) * 12
interval = (after_per_year - half_width, after_per_year + half_width)
large_after, small_after = large.loc["1990-01":].mean() * 12, small.loc["1990-01":].mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="mom-periods" src="/assets/data/article-charts.json" label="Average return per year of US momentum in four periods between January 1927 and December 2025, and the same for small and for large companies" code=code_periods mcp="Using Kenneth French's six US portfolios on size and prior return, what was the average return per year of past winners minus past losers, for small and for large companies, in 1927 to 1964, 1965 to 1989, 1990 to 2008 and 2009 to 2025?" %}

**In the 19 years after the sample of Jegadeesh and Titman ended, momentum was 11.2% a year, higher than the 8.7% in the sample.** The two authors came back to it in [2001](https://doi.org/10.1111/0022-1082.00342){:target="_blank"} and concluded that the profits had continued in the 1990s. From January 2009 to December 2025 it averaged -0.9% a year, which could simply be chance.

Taken together, the 36 years after the sample come to 5.5% a year. That is right at the edge of what could be chance, since a count that starts ten months later, in November 1990, gives 4.8% and falls short. The difference with the 8.7% of the sample is well within chance, so the data doesn't show that momentum became weaker once it was known, and it can't rule that out either. The drop after 2008 looks like a clear break, but I put the split there knowing that the crash came next, so it says little about what to expect. The 38 years before the sample, which hold the fall of 1932, come to 3.7% a year.

The other two bars split momentum by company size. Among large companies momentum was 5.7% a year in the sample and 3.0% over the 36 years after it, and large companies are where most of the money in a momentum fund is.

## Five Months Take a Third Off the Compound Return

As a sensitivity check I left out July and August 1932 and March to May 2009. The compound return over the 99 years is then 6.2% a year, while with them it is 4.2%. Five months out of 1,188 take a third off, and a backtest that holds no market turn of that size says little about them. With the series stopped at the high of February 2009 the average is 7.0% a year, against 5.6% for all 99 years.

If the crash were an accident of US shares, it should be missing in other markets. Momentum in the United States next to the developed markets outside it from November 1990, and in the second tab four markets before and after December 2008:

{% capture code_regions %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return (the value-weighted returns come first in the file)
six_daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_ME_Prior_12_2_Daily_CSV.zip")
six_daily = six_daily[~six_daily.index.duplicated(keep="first")].loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers


def compound(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# the sensitivity check: the 99 years without July and August 1932 and March to May 2009
five_months = list(momentum.loc["1932-07":"1932-08"].index) + list(momentum.loc["2009-03":"2009-05"].index)
without = momentum.drop(five_months)
compound_with, compound_without = compound(momentum), compound(without)
dollar_with, dollar_without = (1 + momentum).prod(), (1 + without).prod()

# the series stopped at the high of February 2009
to_2009 = momentum.loc[:"2009-02"]
to_2009_per_year = to_2009.mean() * 12
to_2009_t_value = to_2009.mean() / (to_2009.std() / np.sqrt(len(to_2009)))

# the second check: French's momentum factor (WML) of three regions outside the United States, in US dollars
files = {
    "Developed ex US": "Developed_ex_US_Mom_Factor_Daily_CSV.zip",
    "Europe": "Europe_Mom_Factor_Daily_CSV.zip",
    "Japan": "Japan_Mom_Factor_Daily_CSV.zip",
}
regions = pd.DataFrame({"United States": momentum.loc["1990-11":]})
for name, file in files.items():
    regions[name] = monthly(obtain_fama_and_french_dataset(KEN_FRENCH_URL + file).loc[:"2025-12-31"]["WML"])

value_of_one_dollar = (1 + regions).cumprod()

table = pd.DataFrame({
    "Nov 1990 to Dec 2008": regions.loc[:"2008-12"].mean() * 12,
    "Jan 2009 to Dec 2025": regions.loc["2009-01":].mean() * 12,
    "Nov 1990 to Dec 2025": regions.mean() * 12,
    "t-value": regions.mean() / (regions.std() / np.sqrt(len(regions))),
    "Mar 2009 to May 2009": (1 + regions.loc["2009-03":"2009-05"]).prod() - 1,
})
```
{% endcapture %}
{% include ft-chart.html id="mom-regions" src="/assets/data/article-charts.json" label="Value of one dollar in momentum in the United States and in the developed markets outside it, October 1990 to December 2025, and momentum in four markets before and after December 2008" code=code_regions mcp="What was the average return per year of Kenneth French's momentum factor in the developed markets outside the United States, in Europe and in Japan from November 1990 to December 2008 and from January 2009 to December 2025?" %}

**Between November 1990 and December 2025 momentum was 7.6% a year in the developed markets outside the United States, against 4.8% in the United States.** The average outside the United States is too large to be chance. The crash was there as well, with a loss of 33.4% between March and May 2009, and after 2008 momentum went on to pay 5.4% a year there. Japan is the exception with 0.3% a year over the whole period, which is what Eugene Fama and Kenneth French reported in [Size, Value, and Momentum in International Stock Returns](https://doi.org/10.1016/j.jfineco.2012.05.011){:target="_blank"} (2012), where they found momentum everywhere except Japan.

Next to that, nobody could hold this portfolio as it is drawn, since it is formed again every month, pays no costs and sells short the shares that fell most. A long-only momentum fund keeps the market's return and the winners' half, which in the three months of 2009 meant 15.9% against 26.3% for the market.

## What This Means for a Risk Budget

Few patterns can match the record of momentum, which paid 5.6% a year over 99 years and was there as well in the developed markets outside the United States. Its risk is harder to put in one number. A volatility of 16.5% describes the ordinary months and says nothing about a loss of 69.8% in two months or 50.3% in three, so a risk budget for momentum has to be set on those episodes.

The exposure also changes with the market. In most months the portfolio has a beta close to zero and can be treated as market neutral. After a two-year fall it has a beta of -0.61, and a book that holds momentum next to other positions is then short the recovery whether it was meant to be or not.

The two series to watch are the return of the market over the past two years and the volatility of the momentum portfolio itself, and both gave a warning before 1932 and before 2009. However, neither says when the market turns. In 87 of the 191 months after a fall the market fell again and momentum did well, so stepping aside has its own price.

The test covers one definition of momentum, French's portfolios before costs, and US data that holds two market turns of this size in 99 years. It can't say whether the 17 years after 2008 were the end of the premium or the long way back from a crash, which took 37 years the first time.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and prior (2-12) return](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_6_port_form_sz_pr_12_2.html){:target="_blank"} and of the Fama/French factors (market and one-month Treasury bill) from January 1927 to December 2025, and of the [momentum factors of Developed ex US, Europe and Japan](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_developed_mom.html){:target="_blank"} from November 1990 to December 2025.

**How the series is built:** every month French sorts all shares on the NYSE, AMEX and NASDAQ on their return from twelve months to two months before. High is the top 30% and low the bottom 30%, with the breakpoints taken from NYSE shares, and small and large are split at the median market value of the NYSE. The portfolios are value-weighted. The regional factors are built per region in US dollars, with the breakpoints taken from the large shares of the region.

**What I did to it:** I compounded the daily returns into months and started in January 1927, the first full year. Momentum is the average of the small and the large portfolio of past winners minus the average of the small and the large portfolio of past losers, which is how [French's momentum factor](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html){:target="_blank"} is defined. Returns per year are the average monthly return times twelve, and the growth of one dollar compounds the monthly return from the end of December 1926. A fall is measured from the highest earlier month-end value. A two-year fall in the market means that its total return over the 24 months before the month was below zero, the definition of Daniel and Moskowitz, and betas are estimated on monthly returns above the Treasury bill within each group of months. For the regions outside the United States I used French's factor itself.

**Limits:** momentum is a paper portfolio that sells shares short and pays no costs, taxes or borrowing fees. Compounding daily returns gives monthly figures that differ slightly from French's own monthly files. The t-values and intervals use plain standard errors of the monthly returns, which understate the uncertainty of a series with losses this large. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question about the same portfolios.

**Further reading:** Narasimhan Jegadeesh and Sheridan Titman, [Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (Journal of Finance, 1993). Kent Daniel and Tobias Moskowitz, [Momentum Crashes](https://doi.org/10.1016/j.jfineco.2015.12.002){:target="_blank"} (Journal of Financial Economics, 2016), on when the crashes come and why. Pedro Barroso and Pedro Santa-Clara, [Momentum Has Its Moments](https://doi.org/10.1016/j.jfineco.2014.11.010){:target="_blank"} (Journal of Financial Economics, 2015), on the volatility of momentum as a warning.

{% include ft-charts-script.html %}
