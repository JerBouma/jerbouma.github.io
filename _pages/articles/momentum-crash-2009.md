---
title: "Momentum and Its Crashes"
seo_title: "Momentum Crash of 2009: Winners Minus Losers Since 1927"
date: 2027-05-11 15:00:00 +0200
last_modified_at: 2027-01-21
permalink: /articles/momentum-crash-2009
excerpt: "Buying the US shares that rose most over the past year and selling those that fell most paid about 5.6% a year from 1927 to 2025. In three months of 2009 that portfolio lost half its value while the market rose by about a quarter."
description: "The momentum crash of 2009: past winners beat past losers by about 5.6% a year from 1927 to 2025, but the portfolio lost half its value in three months of 2009 as the market recovered."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Buying the shares that rose and selling the ones that fell is among the best-paid patterns in the data. Twice it lost more than half within three months, right after the market turned up."
key_points:
  - "From 1927 to 2025 the US shares that rose most over the past year beat those that fell most by about 5.6% a year, a gap too large to be chance."
  - "Twice that portfolio lost more than half its value within a few months, in 1932 and in 2009, both times when the market recovered from a long fall and the shares it had sold shot up."
  - "After two years of falling markets the portfolio is in effect a bet against the market. Since 2009 it has earned close to nothing in the United States, while it kept paying in the developed markets outside it."
cover:
  image: /assets/images/articles/momentum-crash-2009/cover.jpg
  alt: "Oil painting of four racehorses at full gallop on a green course under a dark, stormy sky, their jockeys in coloured silks leaning forward with raised whips."
  credit: "The Epsom Derby, Théodore Géricault, 1821, public domain (Musée du Louvre, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jean_Louis_Th%C3%A9odore_G%C3%A9ricault_001.jpg"
  position: "50% 60%"
  creator: "Théodore Géricault"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 2009, as the US stock market climbed out of the financial crisis, one of the best-paid strategies in finance collapsed. Between the end of February and the end of May the market rose by about a quarter. In the same three months a portfolio that held the shares that had done best over the past year, and sold those that had done worst, lost half its value.

That strategy is called momentum: buy what has gone up and sell what has gone down, on the idea that shares that rose tend to keep rising for a while. Does it pay? In US shares it did, by about 5.6% a year over the 99 years to the end of 2025, which is too much to be chance. The textbook says a higher return comes with more risk, and the data agrees, but the risk of momentum hardly shows in its ordinary ups and downs. It showed up as two crashes, in 1932 and in 2009, each right after the market turned up from a long fall.

What I test is a portfolio on paper that buys winners, sells losers and pays no costs, so it doesn't show what a momentum fund earned. I use the daily returns of Kenneth French's US portfolios sorted on size and past return from January 1927 to December 2025, and his momentum data for the developed markets outside the United States from November 1990.

## Past Winners Kept Beating Past Losers

The pattern got its name from Narasimhan Jegadeesh and Sheridan Titman. In [Returns to Buying Winners and Selling Losers](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (1993) they showed that the US shares that had done best over the past six months kept beating those that had done worst between 1965 and 1989. [Mark Carhart](https://doi.org/10.1111/j.1540-6261.1997.tb03808.x){:target="_blank"} used a one-year version in 1997 to explain why mutual funds with a good year tended to have another one, and since then momentum has usually been the fourth factor used to explain returns, next to the market, company size and value (cheap against expensive shares).

I use Kenneth French's version of it. Every month he sorts all US shares on their return over the past year, leaving out the last month, and the portfolio buys the 30% that did best, the winners, and sells the 30% that did worst, the losers. It sells those short, which means borrowing the shares, selling them and buying them back later, so it gains when they fall and loses when they rise. One dollar put into it at the end of 1926 had grown to almost 89 dollars by early 2009:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return
six_daily = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6").loc[:"2025-12-31"]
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

**Over the 99 years past winners returned about 5.6% a year more than past losers.** The years were very uneven, though. It paid most in the late 1920s and in the 1990s, lost money over the 1930s as a whole and has paid much less since 2000.

## Twice It Lost More Than Half in a Few Months

Volatility measures the usual size of a portfolio's swings, and for momentum it was about 16.5% a year. A loss of half in a few months lies far outside swings of that size, and it happened twice:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return
six_daily = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6").loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the market and the one-month Treasury bill, from the Fama/French factors
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc["1927-01-01":"2025-12-31"]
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

**In the spring of 2009 momentum lost half its value in three months, and at the end of 2025 it was still more than a third below its high of February 2009.**

The fall of the 1930s was deeper. In July and August 1932, as the market bounced off its low of the Great Depression, momentum lost more than two thirds of its value, and it took until 1969 to get back to its old high.

In each of its ten worst months the market rose, and nine of them came after two years in which the market had fallen. Momentum made money during the long falls that followed the [crash of 1929](/articles/stock-market-crash-1929) and that surrounded [the failure of Lehman Brothers](/articles/lehman-brothers-2008-financial-crisis), and it lost when the recovery started.

## The Shares It Had Sold Nearly Doubled

With a loss of half you might expect the winners to have collapsed, but they went up. The portfolio is the difference between two groups of shares, and around the market's low the two moved very differently:

{% capture code_sides %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return
six_daily = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6").loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the market and the one-month Treasury bill, from the Fama/French factors
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc["1927-01-01":"2025-12-31"]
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

**Between March and May 2009 the shares the portfolio had sold almost doubled, while the winners it held rose by about a sixth.**

In the year and a half before, while the market lost half its value, the losers fell further than the winners, so momentum made money as everything fell. The losers were the shares hit hardest, and they bounced back hardest when the market turned. The same two steps happened in the 1930s, when the losers more than tripled in July and August 1932.

## After a Long Fall the Portfolio Bets Against the Market

Beta measures how much a share moves with the market: at a beta of 1 it moves in step, and above 1 it moves more. After a long fall the past losers are the shares that fell most with the market, which tend to have a high beta, and the past winners are the ones that held up. Momentum then owns shares that move much less with the market than the ones it sells, which makes it a bet against the market. That bet cost money whenever the market turned up:

{% capture code_states %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return
six_daily = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6").loc[:"2025-12-31"]
six = monthly(six_daily.loc["1927-01-01":])

# momentum: the two portfolios of past winners minus the two of past losers, as in French's momentum factor
winners = (six["SMALL HiPRIOR"] + six["BIG HiPRIOR"]) / 2
losers = (six["SMALL LoPRIOR"] + six["BIG LoPRIOR"]) / 2
momentum = winners - losers

# the market and the one-month Treasury bill, from the Fama/French factors
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc["1927-01-01":"2025-12-31"]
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
volatility_before_july_1932 = realised["1932-07"]
```
{% endcapture %}
{% include ft-chart.html id="mom-states" src="/assets/data/article-charts.json" label="Average return per year of US momentum after a two-year fall in the market and in all other months, and the market beta of past winners and past losers in both states, January 1929 to December 2025" code=code_states mcp="Using Kenneth French's six US portfolios on size and prior return, what was the average return per year of past winners minus past losers from January 1929 to December 2025 in months after a two-year fall in the US market and in all other months?" %}

**In the months after a two-year fall in the market, momentum lost about 15% a year, against a gain of about 9% a year in all other months.** That gap is too large to be chance. After such a fall the losers moved more than one and a half times as much as the market and the winners about as much as the market, while in the other months the two sides were close.

When the market kept falling, momentum did well, and when it rose, momentum lost heavily. Kent Daniel and Tobias Moskowitz describe the crashes the same way in [Momentum Crashes](https://doi.org/10.1016/j.jfineco.2015.12.002){:target="_blank"} (2016): they come after market falls, when volatility is high, and together with a rebound.

A second warning comes from the portfolio itself. [Pedro Barroso and Pedro Santa-Clara](https://doi.org/10.1016/j.jfineco.2014.11.010){:target="_blank"} (2015) found that the risk of momentum changes a lot over time and can be predicted. In the six months before March 2009 its swings were more than four times as large as in a typical half year, and over the whole period momentum lost money after its wildest spells and did well after its calmest ones.

## Momentum Kept Paying After It Was Published, Until 2009

Many patterns fade once academics publish them. David McLean and Jeffrey Pontiff found in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016) that the returns of 97 published patterns were 58% lower afterwards. Momentum held up for longer than that:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return
six_daily = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6").loc[:"2025-12-31"]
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

**In the 19 years after the sample of Jegadeesh and Titman, momentum paid about 11% a year, more than in the sample itself.** The two authors came back to it in [2001](https://doi.org/10.1111/0022-1082.00342){:target="_blank"} and found that the profits had continued in the 1990s. From 2009 to 2025 momentum earned close to nothing, and the small loss in those years could simply be chance.

Taken together, momentum paid less in the 36 years since the sample than in the sample itself, but the gap could simply be chance, so the data can't say whether momentum weakened once it was known. The break at the end of 2008 looks clear, but I put the split there knowing that the crash came next, so it says little about what to expect. Among large companies, where most of the money in a momentum fund goes, it also paid less after the sample than during it.

## Five Months Take a Third Off the Long-Run Return

Large losses weigh more on what an investor ends up with than on the average return. The compound return, the rate at which a dollar actually grew, was 4.2% a year over the 99 years. **Leaving out just five months, July and August 1932 and March to May 2009, raises it to 6.2% a year, so five months out of almost 1,200 take a third off.** A backtest, a test on past data, that contains no market turn of that size says little about this risk.

If the crashes were an accident of US shares, momentum in other markets should have escaped them, and it did not:

{% capture code_regions %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and prior return
six_daily = toolkit.performance.get_fama_and_french_portfolios("size_momentum_6").loc[:"2025-12-31"]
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

# the second check: French's momentum factor of three regions outside the United States, in US dollars
regions = pd.DataFrame({"United States": momentum.loc["1990-11":]})
for name in ["Developed ex US", "Europe", "Japan"]:
    regions[name] = toolkit.performance.get_factor_returns("MOM", region=name, period="monthly")["MOM"].loc["1990-11":"2025-12"]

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
{% include ft-chart.html id="mom-regions" src="/assets/data/article-charts.json" label="Value of one dollar in momentum in the United States and in the developed markets outside it, October 1990 to December 2025, and momentum in four markets before and after December 2008" code=code_regions mcp="Using Kenneth French's monthly momentum factor of the developed markets outside the United States, Europe and Japan, what was the average return per year (the monthly mean times 12) from November 1990 to December 2008 and from January 2009 to December 2025?" %}

In the developed markets outside the United States momentum paid about 8% a year from 1990, against about 5% in the United States, and there too it lost more than a third in the spring of 2009. Unlike in the United States, it went on to pay after 2008. Japan is the exception, with almost nothing over the whole period, which is what Eugene Fama and Kenneth French found in [Size, Value, and Momentum in International Stock Returns](https://doi.org/10.1016/j.jfineco.2012.05.011){:target="_blank"} (2012): momentum everywhere except Japan.

Next to that, nobody could earn exactly these returns, since the portfolio is formed again every month, pays no costs and sells short the shares that fell most. A fund that only buys the winners avoids the short side, and in the spring of 2009 it would have gained about a sixth while the market gained about a quarter.

## What This Means for a Risk Budget

Few patterns can match the record of momentum, which paid about 5.6% a year over 99 years in the United States and paid outside it as well. Its risk is harder to put in one number. Volatility describes the ordinary months and says nothing about losing two thirds in two months, so anyone deciding how much loss to allow for when holding momentum has to start from those episodes.

How closely momentum follows the market also changes. In most months the portfolio hardly moves with the market. After a two-year fall it becomes a bet against it, and an investor who holds momentum next to other investments is then betting against the recovery, whether they meant to or not.

Two signs gave a warning before 1932 and before 2009: a market that had fallen for two years, and swings of momentum itself that had grown very large. Neither says when the market turns, though. In almost half of the months after a two-year fall the market fell again and momentum did well, so stepping aside has its own price.

The test covers one definition of momentum, French's portfolios before costs, and US data that holds two market turns of this size in 99 years. It can't say whether the 17 years after 2008 were the end of momentum's extra return or the long way back from a crash, which took 37 years the first time.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and prior (2-12) return](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_6_port_form_sz_pr_12_2.html){:target="_blank"} and of the Fama/French factors (market and one-month Treasury bill) from January 1927 to December 2025, and of the [momentum factors of Developed ex US, Europe and Japan](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_developed_mom.html){:target="_blank"} from November 1990 to December 2025.

**How the series is built:** every month French sorts all shares on the NYSE, AMEX and NASDAQ on their return from twelve months to two months before. High is the top 30% and low the bottom 30%, with the breakpoints taken from NYSE shares, and small and large are split at the median market value of the NYSE. The portfolios are value-weighted. The regional factors are built per region in US dollars, with the breakpoints taken from the large shares of the region.

**What I did to it:** I compounded the daily returns into months and started in January 1927, the first full year. Momentum is the average of the small and the large portfolio of past winners minus the average of the small and the large portfolio of past losers, which is how [French's momentum factor](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html){:target="_blank"} is defined. Returns per year are the average monthly return times twelve, and the growth of one dollar compounds the monthly return from the end of December 1926. A fall is measured from the highest earlier month-end value. A two-year fall in the market means that its total return over the 24 months before the month was below zero, the definition of Daniel and Moskowitz, and betas are estimated on monthly returns above the Treasury bill within each group of months. For the regions outside the United States I used French's factor itself, from his monthly files.

**Limits:** momentum is a paper portfolio that sells shares short and pays no costs, taxes or borrowing fees. Compounding daily returns gives monthly figures that differ slightly from French's own monthly files. The t-values and intervals use plain standard errors of the monthly returns, which understate the uncertainty of a series with losses this large. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question about the same portfolios.

**Further reading:** Narasimhan Jegadeesh and Sheridan Titman, [Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (Journal of Finance, 1993). Kent Daniel and Tobias Moskowitz, [Momentum Crashes](https://doi.org/10.1016/j.jfineco.2015.12.002){:target="_blank"} (Journal of Financial Economics, 2016), on when the crashes come and why. Pedro Barroso and Pedro Santa-Clara, [Momentum Has Its Moments](https://doi.org/10.1016/j.jfineco.2014.11.010){:target="_blank"} (Journal of Financial Economics, 2015), on the volatility of momentum as a warning.

{% include ft-charts-script.html %}
