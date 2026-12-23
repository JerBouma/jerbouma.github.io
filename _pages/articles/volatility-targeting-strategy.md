---
title: "Does a Volatility Targeting Strategy Beat Holding Stocks?"
seo_title: "Volatility Targeting Strategy: Tested on US Stocks Since 1926"
date: 2030-11-05 15:00:00 +0100
last_modified_at: 2028-02-17
permalink: /articles/volatility-targeting-strategy
excerpt: "Holding fewer US shares after restless months and more after calm ones beat a fixed mix with the same risk from 1926 to 2025. Nearly all of that gain came from the most turbulent decades, and the steadier risk was the more reliable result."
description: "Volatility targeting tested on US stocks from 1926 to 2025: it beat a fixed mix with the same risk by about one and a half points a year, but added nothing from 1950 to 1999."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Take less risk when markets are restless and more when they are calm. A century of daily US returns shows what that rule does to the risk, and whether it adds to the return."
key_points:
  - "From 1926 to 2025 the rule returned about one and a half points a year more than a fixed mix of shares and bills with the same risk."
  - "Its most reliable result was a steady risk: in more than nine years out of ten its swings stayed close to what it aimed for."
  - "The extra return came from the Depression, the war years and the 2000s. From 1950 to 1999, and in the ten years after the idea was published, the rule did no better than holding shares."
cover:
  image: /assets/images/articles/volatility-targeting-strategy/cover.jpg
  alt: "Painting of a three-masted ship heeling over in a squall with most of its sails taken in, a small boat in the waves on the left and dark clouds above."
  credit: "Willem van de Velde the Younger, A Ship on the High Seas Caught by a Squall, Known as 'The Gust', c. 1680, Rijksmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Een_schip_in_volle_zee_bij_vliegende_storm,_bekend_als_%E2%80%98De_windstoot%E2%80%99_Rijksmuseum_SK-A-1848.jpeg"
  position: "50% 55%"
  creator: "Willem van de Velde the Younger"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Volatility measures how widely the returns of a market swing, here over a year. In the year to March 1933, at the bottom of the Great Depression, US shares had a volatility of 46%, and in the year to November 1964 only 5%. Someone who held the same amount of shares in both years carried about nine times as much risk in the first, without ever deciding to.

Does it pay to hold fewer shares when markets are restless and more when they are calm? Over the whole century it did. From 1926 to 2025 volatility targeting, here a portfolio that aimed for a volatility of 15%, returned 11.3% a year after costs, against 9.8% for a fixed mix of shares and Treasury bills with the same risk. That gap is too large to be chance, but nearly all of it came from the restless decades, and from 1950 to 1999 the rule added nothing.

This doesn't go against the textbook rule that more risk brings more return. Shares still beat bills, and restless months still earned somewhat more than calm ones on average. They just didn't earn enough more to pay for the extra risk, and the rule takes advantage of that shortfall. The test uses Kenneth French's daily returns of the US stock market with dividends. At the start of each month the rule sets its money in shares by how restless the month before was: after a month with a volatility of 30% it holds half its money in shares, and after a calm one it can hold up to one and a half times its money, borrowing the rest. It pays for trading and for borrowing, and Data and method has the details.

## The Target Beat a Mix With the Same Risk

Alan Moreira and Tyler Muir put the idea on the map in [Volatility-Managed Portfolios](https://ideas.repec.org/a/bla/jfinan/v72y2017i4p1611-1644.html){:target="_blank"}, published in the Journal of Finance in 2017. They found that portfolios which take less risk when volatility is high earn clearly more for each unit of risk they carry, for the stock market and also for other strategies, such as buying cheap shares (value) or recent winners (momentum). Over a century the rule pulled well ahead of a fixed mix of shares and bills with the same volatility:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_excess, all_bills = factors["Mkt-RF"], factors["RF"]


def weights(excess, target=0.15, cap=1.5):
    """Money in shares per dollar: the target over last month's volatility, at most the cap."""
    month = excess.index.asfreq("M")
    volatility = excess.groupby(month).std() * 252**0.5
    scale = (target / volatility).clip(upper=cap).shift(1)
    return pd.Series(scale.reindex(month).to_numpy(), index=excess.index)


def follow(weight, excess, bills, cost=0.001, spread=0.005):
    """Bills plus the weight times the market above bills, minus borrowing and trading costs."""
    borrowed = (weight - 1).clip(lower=0)
    return bills + weight * excess - borrowed * spread / 252 - weight.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1926-08-01"
weight = weights(all_excess).loc[start:]
excess, bills = all_excess.loc[start:], all_bills.loc[start:]
market = excess + bills
target = follow(weight, excess, bills)

# market and bills in the fixed proportion that gives the same volatility as the target
share = target.std() / market.std()
mix = bills + share * (market - bills)

returns = pd.DataFrame({"Market": market, "Volatility target": target, "Fixed mix": mix})
value = 100 * (1 + returns).cumprod()
fall_from_peak = value / value.cummax().clip(lower=100) - 1

years = ((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25
days_per_year = len(returns) / years
summary = pd.DataFrame({
    "Return per year": returns.apply(per_year),
    "Volatility": returns.std() * days_per_year**0.5,
    "Sharpe ratio": returns.sub(bills, axis=0).mean() / returns.sub(bills, axis=0).std() * days_per_year**0.5,
    "Largest fall": fall_from_peak.min(),
})
```
{% endcapture %}
{% include ft-chart.html id="vtg-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held all the time, with a volatility target of 15 percent and in a fixed mix of shares and Treasury bills with the same volatility, and the fall of each from its previous peak, August 1926 to December 2025" code=code_value mcp="Using Kenneth French's daily US market return and Treasury bill rate from August 1926 to December 2025, what were the compound return per year, the volatility and the largest fall of the market, and of a portfolio that holds 0.15 divided by last month's annualised volatility in shares, at most 1.5 times its money, with the rest in Treasury bills?" %}

**At the same risk, the rule returned 11.3% a year and the fixed mix 9.8%.** Its worst fall from a peak was smaller too, 67% against 84% for holding shares. The mix lost almost as much as holding, so the smaller fall came from the timing of the rule and had little to do with owning fewer shares.

The mix is the fair comparison because the rule borrowed in most months. Borrowing raises the return of anything that earns more than the cost of the loan, so beating plain shares says little, and beating a mix with the same risk is what Moreira and Muir had in mind. Without borrowing, with at most its own money in shares, the rule returned slightly less than holding shares. It still beat a mix with the same risk, so the edge holds, but the higher return needs borrowing.

## Restless Months Paid Little for Their Risk

Why would it work? [Volatility comes in clusters](/articles/volatility-clustering-garch): a restless month is usually followed by another, and a calm one by a calm one. Next to that, the return doesn't rise much with the risk. That shows best in the return per unit of risk, which is the return above Treasury bills divided by the volatility. So I sorted every month since 1926 into five groups by how restless the month before was:

{% capture code_calm %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]

# the return above bills of each month, per year, and the volatility of its daily returns
month = excess.index.asfreq("M")
monthly = lambda daily: (1 + daily).groupby(daily.index.asfreq("M")).prod() - 1
above = (monthly(excess + bills) - monthly(bills)).loc["1926-08":] * 12
volatility = excess.groupby(month).std() * 252**0.5

before = volatility.shift(1).reindex(above.index)
after = volatility.reindex(above.index)
fifth = pd.qcut(before, 5, labels=["Calmest", "Second", "Third", "Fourth", "Most volatile"])

groups = pd.DataFrame({"Return above bills": above, "Volatility": after}).groupby(fifth, observed=True).mean()
groups["Return per unit of risk"] = groups["Return above bills"] / groups["Volatility"]

# how much one month's volatility says about the next
persistence = np.corrcoef(np.log(after), np.log(before))[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="vtg-calm" src="/assets/data/article-charts.json" label="Average return above Treasury bills and volatility of the US stock market in the month after, by the volatility of the month before, in five groups, August 1926 to December 2025" code=code_calm mcp="Using Kenneth French's daily US market return from July 1926 to December 2025, sort the months into five equal groups by the volatility of the daily returns in the month before. What were the average return above Treasury bills and the volatility in the month that followed, for each group?" %}

**After the calmest months shares paid about twice as much return for each unit of risk as after the most restless ones.** After a restless month the next month swung almost three times as much as after a calm one, while the return above bills was only about a third higher. Campbell Harvey of Duke University and five co-authors from Man Group [sorted US shares the same way](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf){:target="_blank"} on data to 2017 and found no clear pattern in the returns across the groups.

A rule that moves money from restless months to calm ones therefore gets more return for its risk, as long as last month's volatility says enough about the next one. Over the whole century it did. The returns themselves swing so much from month to month that the middle groups don't line up neatly, so the pattern is clear only over many decades.

## The Risk Stayed Close to Its Target

The most reliable thing the rule did was keep its risk where it was meant to be, at a volatility of about 15%, while the market's swings came and went:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_excess, all_bills = factors["Mkt-RF"], factors["RF"]


def weights(excess, target=0.15, cap=1.5):
    """Money in shares per dollar: the target over last month's volatility, at most the cap."""
    month = excess.index.asfreq("M")
    volatility = excess.groupby(month).std() * 252**0.5
    scale = (target / volatility).clip(upper=cap).shift(1)
    return pd.Series(scale.reindex(month).to_numpy(), index=excess.index)


def follow(weight, excess, bills, cost=0.001, spread=0.005):
    """Bills plus the weight times the market above bills, minus borrowing and trading costs."""
    borrowed = (weight - 1).clip(lower=0)
    return bills + weight * excess - borrowed * spread / 252 - weight.diff().abs().fillna(0) * cost


start = "1926-08-01"
weight = weights(all_excess).loc[start:]
excess, bills = all_excess.loc[start:], all_bills.loc[start:]
market = excess + bills
target = follow(weight, excess, bills)

# volatility over the past 252 trading days, at the end of each month
returns = pd.DataFrame({"Market": market, "Volatility target": target})
rolling = returns.rolling(252).std() * 252**0.5
rolling = rolling.groupby(rolling.index.asfreq("M")).last().loc["1927-08":]

# the money in shares, set at the start of each month
money_in_shares = weight.groupby(weight.index.asfreq("M")).first()

# the volatility of each calendar year
per_calendar_year = returns.groupby(returns.index.year).std() * 252**0.5
share_between_10_and_20 = ((per_calendar_year > 0.10) & (per_calendar_year < 0.20)).mean()
```
{% endcapture %}
{% include ft-chart.html id="vtg-risk" src="/assets/data/article-charts.json" label="Volatility over the past year of the US stock market held all the time and with a volatility target of 15 percent, and the money in shares per dollar with the target, 1926 to 2025" code=code_risk mcp="What was the variance of the daily returns of the S&P 500 ^GSPC in each month of 2020?" %}

**In more than nine years out of ten the rule's volatility stayed between 10% and 20%, against just over half of the years for holding shares.** The difference was largest in the worst years. In 2008, the year Lehman Brothers failed, the market's volatility was 40% and the rule's 19%.

Across more than 60 assets, Harvey and his co-authors found that volatility targeting consistently made extreme returns less likely. For anyone with a risk budget, a limit on how much risk they may take, this is the part of the rule that held in every period. The cost is that after the market's wildest months the rule held very little in shares, at its lowest about a sixth of its money in April 2020, the month after the pandemic crash.

## The Gain Came From the Restless Decades

A century of data hides that the extra return came in a few periods. Split into periods, and tested in three other markets, the result is far less even:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)


def weights(excess, target=0.15, cap=1.5):
    """Money in shares per dollar: the target over last month's volatility, at most the cap."""
    month = excess.index.asfreq("M")
    volatility = excess.groupby(month).std() * 252**0.5
    scale = (target / volatility).clip(upper=cap).shift(1)
    return pd.Series(scale.reindex(month).to_numpy(), index=excess.index)


def follow(weight, excess, bills, cost=0.001, spread=0.005):
    """Bills plus the weight times the market above bills, minus borrowing and trading costs."""
    borrowed = (weight - 1).clip(lower=0)
    return bills + weight * excess - borrowed * spread / 252 - weight.diff().abs().fillna(0) * cost


def measures(returns, bills):
    days = len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)
    above, value = returns - bills, (1 + returns).cumprod()
    return pd.Series({"Sharpe ratio": above.mean() / above.std() * days**0.5, "Largest fall": (value / np.maximum(value.cummax(), 1) - 1).min()})


# the United States by period
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
weight = weights(factors["Mkt-RF"])
target = follow(weight, factors["Mkt-RF"], factors["RF"])
market = factors["Mkt-RF"] + factors["RF"]
periods = {"1926-1949": ("1926-08", "1949"), "1950-1999": ("1950", "1999"), "2000-2015": ("2000", "2015"), "2016-2025": ("2016", "2025")}
by_period = pd.DataFrame({
    name: {
        "Market": measures(market[a:z], factors["RF"][a:z])["Sharpe ratio"],
        "Volatility target": measures(target[a:z], factors["RF"][a:z])["Sharpe ratio"],
    }
    for name, (a, z) in periods.items()
}).T

# four markets in US dollars, each with a target on its own volatility
markets = {}
for region in ("United States", "Europe", "Japan", "Asia Pacific ex Japan"):
    data = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], region=region).loc[:"2025-12-31"]
    here = weights(data["Mkt-RF"]).loc["1990-08-01":]
    excess, bills = data["Mkt-RF"].loc["1990-08-01":], data["RF"].loc["1990-08-01":]
    markets[region] = pd.concat({"Market": measures(excess + bills, bills), "Volatility target": measures(follow(here, excess, bills), bills)})
markets = pd.DataFrame(markets).T
```
{% endcapture %}
{% include ft-chart.html id="vtg-periods" src="/assets/data/article-charts.json" label="Sharpe ratio of the US stock market held all the time and with a volatility target by period from 1926 to 2025, and the Sharpe ratio and largest fall in the United States, Europe, Japan and Asia Pacific ex Japan from 1990 to 2025" code=code_periods mcp="Using Kenneth French's daily market returns for the United States, Europe, Japan and Asia Pacific ex Japan from August 1990 to December 2025, what were the Sharpe ratio and the largest fall of each market?" %}

**From 1950 to 1999 the rule earned no more for its risk than holding shares.** In those calm decades there were few restless months to step out of, and the rule spent most of the time borrowing to reach its target. The gain sat in the Depression and the war years, and in the 2000s, with the dot-com crash and the financial crisis. In the ten years from 2016, when Moreira and Muir's paper first came out as a working paper, the two were level, and the small difference could simply be chance.

Since 1990, other markets have given the same mixed answer. The rule did slightly better in Europe and in Asia and the Pacific outside Japan, and worse in Japan. Scott Cederburg and three co-authors reached a similar verdict in [the Journal of Financial Economics](https://ideas.repec.org/a/eee/jfinec/v138y2020i1p95-117.html){:target="_blank"} in 2020: across more than a hundred strategies, versions that an investor could have run in real time generally did not beat the portfolios they started from.

In all four markets the largest fall was smaller with the rule, by a wide margin in three of them and hardly at all in Japan.

## Sudden Shocks Get Through at Full Size

The rule looks back one month, so it can only cut risk after the market has become restless. When a shock comes out of a calm month, it takes the full hit. Six episodes between the Depression and 2020 show when that hurt and when it didn't:

{% capture code_shocks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_excess, all_bills = factors["Mkt-RF"], factors["RF"]


def weights(excess, target=0.15, cap=1.5):
    """Money in shares per dollar: the target over last month's volatility, at most the cap."""
    month = excess.index.asfreq("M")
    volatility = excess.groupby(month).std() * 252**0.5
    scale = (target / volatility).clip(upper=cap).shift(1)
    return pd.Series(scale.reindex(month).to_numpy(), index=excess.index)


def follow(weight, excess, bills, cost=0.001, spread=0.005):
    """Bills plus the weight times the market above bills, minus borrowing and trading costs."""
    borrowed = (weight - 1).clip(lower=0)
    return bills + weight * excess - borrowed * spread / 252 - weight.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1926-08-01"
weight = weights(all_excess).loc[start:]
excess, bills = all_excess.loc[start:], all_bills.loc[start:]
market = excess + bills
target = follow(weight, excess, bills)

episodes = {
    "1929": ("1929-09-04", "1932-06-01"),
    "1940": ("1940-05-01", "1940-05-31"),
    "1987": ("1987-10-01", "1987-10-31"),
    "2008": ("2007-10-10", "2009-03-09"),
    "2020": ("2020-02-20", "2020-03-23"),
    "Rebound": ("2020-03-24", "2020-08-31"),
}
shocks = pd.DataFrame({
    name: {"Market": (1 + market[a:z]).prod() - 1, "Volatility target": (1 + target[a:z]).prod() - 1}
    for name, (a, z) in episodes.items()
}).T

# the same rule without borrowing, and with the money in shares set every day
no_borrowing = follow(weights(all_excess, cap=1.0).loc[start:], excess, bills)
daily_weight = (0.15 / (all_excess.rolling(21).std() * 252**0.5)).clip(upper=1.5).shift(1).loc[start:]
variants = {
    "Market": per_year(market),
    "Volatility target": per_year(target),
    "Without borrowing": per_year(no_borrowing),
    "Set every day": per_year(follow(daily_weight, excess, bills)),
}
```
{% endcapture %}
{% include ft-chart.html id="vtg-shocks" src="/assets/data/article-charts.json" label="Return of the US stock market held all the time and with a volatility target of 15 percent in six episodes, from the fall of 1929 to 1932 to the rebound of 2020" code=code_shocks mcp="Using Kenneth French's daily US market return, what was the return of the US stock market in May 1940, in October 1987 and from 24 March to 31 August 2020?" %}

**The rule's worst month, May 1940, was worse than the market's worst month in the whole century.** Germany invaded France and the Low Countries that month. April had been calm, so the rule held one and a half times its money in shares and lost 32%, against 22% for the market in that same month. In October 1987 it held exactly its own money in shares and took the full loss of Black Monday, 19 October, when [the market fell by a fifth in a day](/articles/black-monday-1987).

The other side shows in 2020. The rule went into the pandemic crash with more than its money in shares after a calm January, and lost only a little less than the market. After the crash it had cut its shares so far that it caught less than half of the rebound up to August. The slow falls of 1929 to 1932 and 2007 to 2009 gave the rule time to step aside, and there it lost far less.

## What This Means for a Risk Budget

I would use volatility targeting to keep the risk of a portfolio within its budget, and count on very little extra return from it. The steady risk held up through the whole century. The extra return came mostly from the Depression and the 2000s. It was missing from 1950 to 1999, and in the ten years after the idea was published the small difference could be chance.

In a stress test it is the speed of the fall that matters. The rule protects against falls that take months, as in 1929 to 1932 and 2008, and does little against a shock out of a calm month, when it may even hold the most shares it is allowed. A stress test of a volatility-targeted portfolio should therefore assume a sudden fall while it holds that largest position, and allow for the rebound it is likely to miss.

What would change my mind is a clear gain per unit of risk in the years after the paper, in more markets than the United States. Without that, I would pay for the steadier volatility and leave the extra return out of the plan.

### Data and method

**Source:** daily returns of the US stock market and one-month Treasury bills from July 1926, and of the European, Japanese and Asia Pacific ex Japan markets from July 1990, from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are in US dollars, with US Treasury bills as cash.

**What I did to it:** at the start of each month the rule holds 15% divided by the volatility of last month's daily returns above bills, at most 1.5 times its money. Above 1 it borrows at the bill rate plus 0.5% a year, below 1 the rest is in bills, and every dollar traded costs 0.1%. Without trading costs and the borrowing spread the rule returned 11.7% a year. Setting the money in shares every day, on the past 21 days, changed little: the rule returned 11.0% a year and traded more than twice as much. The test starts in August 1926, after the first month of data. Moreira and Muir mostly scaled by last month's variance rather than its volatility, and Harvey and his co-authors note that both work about equally well. A fixed target of 15% needs no hindsight about the volatility over the whole sample. The fixed mix holds 93% in the market and 7% in bills, which gives it the same volatility as the target. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes and inflation. Costs and the borrowing spread are the same in every year, and for much of the period most investors could not have borrowed that cheaply.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Alan Moreira and Tyler Muir, [Volatility-Managed Portfolios](https://ideas.repec.org/a/bla/jfinan/v72y2017i4p1611-1644.html){:target="_blank"} (Journal of Finance, 2017), the paper that made the idea popular. Campbell Harvey, Edward Hoyle, Russell Korgaonkar, Sandy Rattray, Matthew Sargaison and Otto Van Hemert, [The Impact of Volatility Targeting](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf){:target="_blank"} (Journal of Portfolio Management, 2018), on more than 60 assets and the tails. Scott Cederburg, Michael O'Doherty, Feifei Wang and Xuemin Yan, [On the Performance of Volatility-Managed Portfolios](https://ideas.repec.org/a/eee/jfinec/v138y2020i1p95-117.html){:target="_blank"} (Journal of Financial Economics, 2020), on what is left in real time.

{% include ft-charts-script.html %}
