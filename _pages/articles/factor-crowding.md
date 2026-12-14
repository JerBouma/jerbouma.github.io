---
title: "Factor Crowding: Do Popular Factors Earn Less?"
seo_title: "Factor Crowding: US Factor Returns Before and After Publication"
date: 2027-12-23 15:00:00 +0100
last_modified_at: 2027-12-23
permalink: /articles/factor-crowding
excerpt: "Five well-known US factors earned 5.7% a year on average before the papers about them appeared and 1.8% after, up to the end of 2025. How crowded they were at any moment turned out to be much harder to use."
description: "Factor crowding tested on US data from 1963 to 2025: five factors earned 5.7% a year before publication and 1.8% after, and momentum did worst when crowded."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A good idea in investing is published, copied and sold as a fund. Then everyone owns the same shares, and it matters what the others do when they need their money back."
key_points:
  - "Size, value, momentum, investment and profitability earned 5.7% a year on average from 1963 until the paper about each of them appeared, and 1.8% after it up to 2025."
  - "Momentum in the US, Europe, Japan and the rest of developed Asia had an average correlation of 0.40 from 1990 to 2008 and 0.61 from 2008 to 2025, so spreading it over markets lowered risk less. About half of the rise comes from 2009 alone."
  - "Momentum lost 1.9% a year after the months in which its shares moved together most, against a gain of 12.3% after the months in which they did so least. With only the data of that moment the signal was much weaker."
cover:
  image: /assets/images/articles/factor-crowding/cover.jpg
  alt: "Painting of a frozen river in a Dutch village with dozens of people skating, walking and playing on the same stretch of ice, between bare trees, houses and a church."
  credit: "Hendrick Avercamp, Winter Landscape with Skaters, around 1608, Rijksmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Hendrick_Avercamp_-_Winterlandschap_met_ijsvermaak.jpg"
  position: "50% 65%"
  creator: "Hendrick Avercamp"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Wednesday, August 8, 2007, the US stock market rose 1.5%. On the same day four of the best-known ways to pick shares lost 0.8% on average, about seven times as much as they moved on a usual day.

Do factors earn less once everyone knows them? Over the long run they did. Five of them returned 5.7% a year on average before the papers about them appeared and 1.8% after. When it comes to timing, the answer is much less clear. Momentum did poorly after the months in which its shares moved together most, but with the data an investor had at that moment this was only a weak signal.

None of this argues against spreading your money. Holding several different factors took more of the risk away after 2008 than in the years before it. What crowding can spoil is holding the same factor in several places. I use Kenneth French's factors and portfolios of US shares from July 1963, and his factors for Europe, Japan and the rest of developed Asia from November 1990, all to December 2025.

## In August 2007 Four Factors Fell Together

A factor buys one group of shares and sells the opposite group for the same amount, for example cheap shares against expensive ones. The market as a whole then hardly matters. That is why the second week of August 2007 was so odd for the funds that worked this way:

{% capture code_august %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# daily returns of the market and of four factors: value, momentum, profitability and investment
names = ["HML", "MOM", "RMW", "CMA"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", *names, "RF"])
average = factors[names].mean(axis=1)
market = factors["Mkt-RF"] + factors["RF"]

# cumulative return from the close of 3 August 2007
august = slice("2007-08-06", "2007-08-31")
average_in_august = (1 + average.loc[august]).cumprod() - 1
market_in_august = (1 + market.loc[august]).cumprod() - 1

# each factor over the three days of losses and on the day after, and the usual daily move
three_days = (1 + factors.loc["2007-08-07":"2007-08-09", names]).prod() - 1
day_after = factors.loc["2007-08-10", names]
usual_move = average.loc["2006-08-07":"2007-08-06"].std()
```
{% endcapture %}
{% include ft-chart.html id="crw-august" src="/assets/data/article-charts.json" label="Cumulative return of the average of four US factors and of the US stock market in August 2007, and the return of each factor from 7 to 9 August and on 10 August" code=code_august mcp="Using the daily US factor returns of Kenneth French, what did value (HML), momentum, profitability (RMW) and investment (CMA) return from 7 to 9 August 2007 and on 10 August 2007, and what did the market return?" %}

**Between Tuesday and Thursday the four factors lost 1.9% on average, and on Friday they won back 1.0% in one day.** That looks small, but these funds borrow a lot to make small gains worthwhile. Amir Khandani and Andrew Lo mention losses of 5% to 30% for some of the most consistent quant funds in [What Happened to the Quants in August 2007?](https://web.mit.edu/Alo/www/Papers/august07.pdf){:target="_blank"} (2007).

Their explanation is that one or more large funds had to sell in a hurry, possibly after losses on credit while the US subprime mortgage market was falling apart. Those sales pushed down the shares that other funds owned as well, and they then cut their positions too. The authors call this a hypothesis, as they couldn't see anyone's trades. The quick rebound does fit it, because bad news about the companies themselves wouldn't have been gone by Friday.

## Factors Earned Less After They Were Published

A crowd that has to leave at once does its damage in days. A crowd that stays also costs something, only more slowly: when more money follows the same idea, the shares it buys become more expensive and there is less left to earn. David McLean and Jeffrey Pontiff tested it on 97 patterns in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016). Returns were 26% lower in the years after the researchers' own data and 58% lower after publication.

The five factors that most models use show the same direction:

{% capture code_published %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# size and value from the three-factor model, the others from the five-factor model and the momentum factor
old = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
new = toolkit.performance.get_factor_returns(["MOM", "CMA", "RMW"])
factors = monthly(old[["SMB", "HML"]].join(new).loc["1963-07-01":"2025-12-31"])

# the month of the paper that made each factor known
published = {"SMB": "1981-03", "HML": "1992-06", "MOM": "1993-03", "CMA": "2008-08", "RMW": "2013-04"}
before_and_after = pd.DataFrame({
    name: {
        "Before": factors[name].loc[:month].mean() * 12,
        "After": factors[name].loc[pd.Period(month, "M") + 1:].mean() * 12,
    }
    for name, month in published.items()
}).T
average = before_and_after.mean()
```
{% endcapture %}
{% include ft-chart.html id="crw-published" src="/assets/data/article-charts.json" label="Average return per year of the size, value, momentum, investment and profitability factors in the US before and after publication, July 1963 to December 2025" code=code_published mcp="Using the US factor returns of Kenneth French, what was the average return per year of SMB, HML, momentum, CMA and RMW from July 1963 until their publication in March 1981, June 1992, March 1993, August 2008 and April 2013, and after it until December 2025?" %}

**On average the five earned 5.7% a year before publication and 1.8% after.** Momentum still earned the most, at 5.1% a year. [Size](/articles/small-cap-effect) and [investment](/articles/investment-factor-cma) kept nothing.

For most of them, taken one at a time, the drop could simply be chance. It is harder to call it bad luck that all five went the same way. However, part of it has nothing to do with crowding. Researchers write about the patterns that looked good in their data, and some of that was luck to begin with. The 26% of McLean and Pontiff is their upper limit for this part.

## Factors in Four Markets Moved Together More After 2008

It always helps to hold things that don't move together, and you could do that by buying the same factor in different parts of the world. If the same large investors are behind it everywhere, you would expect that protection to become smaller:

{% capture code_regions %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


names = ["HML", "MOM", "RMW", "CMA"]
markets = {
    region: monthly(toolkit.performance.get_factor_returns(names, region=region).loc["1990-11-01":"2025-12-31"])
    for region in ("United States", "Europe", "Japan", "Asia Pacific ex Japan")
}
pairs = np.triu_indices(4, 1)
halves = {"1990 to 2008": slice("1990-11", "2008-05"), "2008 to 2025": slice("2008-06", "2025-12")}

correlation, risk_removed, past_60_months = {}, {}, {}
for name in names:
    factor = pd.DataFrame({region: returns[name] for region, returns in markets.items()})
    # the average of the six correlations between the four markets
    correlation[name] = {half: factor.loc[months].corr().values[pairs].mean() for half, months in halves.items()}
    # how much lower the volatility of an equal mix is than the average volatility of the four
    risk_removed[name] = {
        half: 1 - factor.loc[months].mean(axis=1).std() / factor.loc[months].std().mean() for half, months in halves.items()
    }
    past_60_months[name] = pd.Series({
        factor.index[i]: factor.iloc[i - 59:i + 1].corr().values[pairs].mean() for i in range(59, len(factor))
    })

# momentum in the second half without 2009
momentum = pd.DataFrame({region: returns["MOM"] for region, returns in markets.items()})
second_half = momentum.loc["2008-06":"2025-12"]
without_2009 = second_half[second_half.index.year != 2009].corr().values[pairs].mean()

# the same for an equal mix of the four different factors in the US
us = markets["United States"]
risk_removed["Four US factors"] = {
    half: 1 - us.loc[months].mean(axis=1).std() / us.loc[months].std().mean() for half, months in halves.items()
}
```
{% endcapture %}
{% include ft-chart.html id="crw-regions" src="/assets/data/article-charts.json" label="Average correlation of the value, momentum, profitability and investment factors between the US, Europe, Japan and the rest of developed Asia, November 1990 to May 2008 and June 2008 to December 2025, and over time for momentum and value" code=code_regions mcp="Using the monthly factor returns of Kenneth French for the United States, Europe, Japan and Asia Pacific ex Japan, what was the average correlation between the four markets for HML, momentum, RMW and CMA from November 1990 to May 2008 and from June 2008 to December 2025?" %}

**The correlation of momentum between the four markets rose from 0.40 to 0.61.** Spreading momentum over them still lowered the volatility, by 15% compared to holding one market, but in the first half that was 26%. Value and investment went the same way. Profitability hardly changed and stayed low.

About half of the rise for momentum comes from one year. In 2009 share prices recovered from the financial crisis and momentum lost money in all four markets at once. Without that year the correlation in the second half is 0.51.

Crowding is one explanation. Another is that the markets themselves went through the same shocks, such as the financial crisis of 2008 and the rise in interest rates in 2022. The data shows that the factors moved together more, and it can't show who owned them.

Mixing different factors worked better. An equal mix of the four US factors was 47% less volatile than the average single factor in the second half, up from 33% in the first. So I would look for the spread between ideas first and between markets second.

## Momentum Did Worst After Its Shares Moved Together Most

How would you see a crowd at all? Holdings of hedge funds are only partly public. Dong Lou and Christopher Polk found a way around this in [Comomentum: Inferring Arbitrage Activity from Return Correlations](https://doi.org/10.1093/rfs/hhab117){:target="_blank"} (2022). If many funds trade the same list of shares, those shares should move together, also after you remove what the market and the usual factors explain.

A simple version of that idea for past winners and past losers shows long swings:

{% capture code_measure %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def weekly(daily):
    return (1 + daily).groupby(daily.index.to_timestamp().to_period("W-FRI")).prod() - 1


def co_movement(portfolios, factors):
    """Average correlation over 52 weeks among the five size groups of the lowest and of the highest fifth."""
    portfolios, result = weekly(portfolios), {}
    factors = factors.loc[portfolios.index]
    for end in range(52, len(portfolios) + 1):
        # what the factors don't explain of each portfolio
        x = np.column_stack([np.ones(52), factors.values[end - 52:end]])
        sides = []
        for column in (0, 4):
            y = portfolios.iloc[end - 52:end, [size * 5 + column for size in range(5)]].fillna(0).values
            rest = y - x @ np.linalg.lstsq(x, y, rcond=None)[0]
            sides.append(np.corrcoef(rest.T)[np.triu_indices(5, 1)].mean())
        # the last full week of every month stays
        result[portfolios.index[end - 1].end_time.to_period("M")] = np.mean(sides)
    return pd.Series(result).loc[:pd.Period("2025-12", "M")]


factors = weekly(toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"])
momentum_shares = toolkit.performance.get_fama_and_french_portfolios("size_momentum_25").loc[:"2025-12-31"]
measure = co_movement(momentum_shares, factors[["Mkt-RF", "SMB", "HML"]])

since_1963 = measure.loc[pd.Period("1963-07", "M"):]
july_2007 = since_1963[pd.Period("2007-07", "M")]
```
{% endcapture %}
{% include ft-chart.html id="crw-measure" src="/assets/data/article-charts.json" label="Average correlation of weekly returns among US past winners and among US past losers over the past year, after the market, size and value factors, July 1963 to December 2025" code=code_measure mcp="Using the 25 US portfolios of Kenneth French formed on size and prior return, what was the average correlation of weekly returns over 52 weeks among the five winner portfolios and among the five loser portfolios, after regressing them on Mkt-RF, SMB and HML, at the end of July 2007 and of March 2010?" %}

The highest readings are from 1983, when the US economy was recovering from a deep recession, from the spring of 2010, a year after the stock market reached its low in the financial crisis, and from late 2022, when central banks were raising interest rates quickly. The average was 0.28 in the 1990s and 0.48 from 2000.

Lou and Polk reason that crowding hurts some strategies more than others. Momentum has no anchor. A share that rises because people buy it looks even better to the next buyer, so the price can go too far. Value corrects itself, because a cheap share that gets bought isn't cheap for long. Nick Baltas makes the same split in [The Impact of Crowding in Alternative Risk Premia Investing](https://doi.org/10.1080/0015198X.2019.1600955){:target="_blank"} (2019). The returns that followed, for both:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def weekly(daily):
    return (1 + daily).groupby(daily.index.to_timestamp().to_period("W-FRI")).prod() - 1


def co_movement(portfolios, factors):
    """Average correlation over 52 weeks among the five size groups of the lowest and of the highest fifth."""
    portfolios, result = weekly(portfolios), {}
    factors = factors.loc[portfolios.index]
    for end in range(52, len(portfolios) + 1):
        x = np.column_stack([np.ones(52), factors.values[end - 52:end]])
        sides = []
        for column in (0, 4):
            y = portfolios.iloc[end - 52:end, [size * 5 + column for size in range(5)]].fillna(0).values
            rest = y - x @ np.linalg.lstsq(x, y, rcond=None)[0]
            sides.append(np.corrcoef(rest.T)[np.triu_indices(5, 1)].mean())
        result[portfolios.index[end - 1].end_time.to_period("M")] = np.mean(sides)
    return pd.Series(result).loc[:pd.Period("2025-12", "M")]


daily = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"]
momentum = toolkit.performance.get_factor_returns("MOM")["MOM"].loc[:"2025-12-31"]
factors = weekly(daily)
shares = {
    name: toolkit.performance.get_fama_and_french_portfolios(name).loc[:"2025-12-31"]
    for name in ("size_momentum_25", "size_book_to_market_25")
}
tests = {
    "Momentum": (co_movement(shares["size_momentum_25"], factors[["Mkt-RF", "SMB", "HML"]]), monthly(momentum)),
    "Value": (co_movement(shares["size_book_to_market_25"], factors[["Mkt-RF", "SMB"]]), monthly(daily["HML"])),
}

start = pd.Period("1963-07", "M")
with_hindsight, at_the_time = {}, {}
for name, (measure, factor) in tests.items():
    # the next twelve months after five groups of readings
    later = (factor.rolling(12).mean() * 12).shift(-12)
    data = pd.DataFrame({"measure": measure, "later": later}).sort_index().loc[start:].dropna()
    groups = pd.qcut(data["measure"], 5, labels=["Lowest", "Second", "Middle", "Fourth", "Highest"])
    with_hindsight[name] = data["later"].groupby(groups, observed=True).mean()
    # the next month after a reading above 80% of all earlier readings
    rank = measure.expanding(240).apply(lambda v: (v[:-1] < v[-1]).mean(), raw=True)
    data = pd.DataFrame({"rank": rank, "next": factor.shift(-1)}).sort_index().loc[start:].dropna()
    high = data["rank"] >= 0.8
    at_the_time[name] = {"high": data["next"][high].mean() * 12, "other": data["next"][~high].mean() * 12}
```
{% endcapture %}
{% include ft-chart.html id="crw-after" src="/assets/data/article-charts.json" label="Average return of US momentum and US value over the twelve months after five groups of readings of co-movement, from the lowest to the highest, and in the month after a high reading judged on earlier data only" code=code_after mcp="What was the average return per year of the US momentum factor of Kenneth French over the next twelve months when the 52-week co-movement of the 25 size and prior return portfolios was in its highest fifth since July 1963, and when it was in its lowest fifth?" %}

**After the highest fifth of readings momentum lost 1.9% a year, and after the lowest fifth it gained 12.3%.** This difference is too large to be chance, and Lou and Polk found one of a similar size with their own measure. For value I see no pattern in either direction. My measure is rougher than theirs, which did find higher returns after crowded months, so I wouldn't read much into that.

## Much of the Warning Is Just a Nervous Market

The first trap is hindsight. To know that a reading belongs to the highest fifth since 1963 you need all the readings that came later. If you compare each one only with the past, as in the second tab, momentum earned 3.4% a year after high readings and 10.8% after the others, and this gap is on the edge of what chance can give. Compared with only the twenty years before, the two were 6.2% and 7.9%, a difference that could simply be chance.

The second is that the measure is high when markets are nervous. The market was about twice as volatile in the highest fifth as in the lowest. Momentum is known to [crash when the market turns up after a long fall](/articles/momentum-crash-2009), whether it is crowded or not. With the volatility and the past return of the market next to it, what the measure adds could simply be chance. If I leave out 1999 to 2002, around the dot-com crash, and 2008 and 2009, momentum still earned only 1.5% after the highest fifth, against 12.7% after the lowest.

The third trap is August 2007 itself. At the end of July the measure stood at 0.37, just below its average of 0.41 since 1963. The best-known case of crowding wouldn't have raised an alarm. Pedro Barroso, Roger Edelen and Paul Karehnke looked at the holdings of institutions in [Crowding and Tail Risk in Momentum Returns](https://doi.org/10.1017/S0022109021000624){:target="_blank"} (2022), and their results cast doubt on crowding "as a stand-alone source of tail risk".

## What This Means for a Factor Allocation

For a return assumption I would start from the numbers after publication. The 5.7% belongs to a time in which few people knew about these factors, and the 1.8% is still before the costs of trading and of selling shares short. Any factor in a new paper deserves the same cut before it goes into a model.

For risk, August 2007 is the useful part. Usual daily moves say very little about a week in which others have to sell, so a factor portfolio with borrowed money needs a stress test for that, and enough cash to sit it out until the Friday. The funds that cut their positions on the way down missed part of the rebound.

The co-movement of momentum shares is a weak reason to change a weight, given how little of it was left with the data of the moment. I find it more useful in a risk model, next to the volatility of the market. In the same model I would treat momentum in four markets as closer to one position than to four, at least in the stress scenarios. In 2009 all four of them lost money, between 33% and 51%.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily factors for the US, Europe, Japan and Asia Pacific ex Japan, and the 25 US portfolios formed on size with prior return and on size with book-to-market. All series end on 31 December 2025.

**How the series is built:** the factors buy and sell the same amount, half in small and half in large companies, and include dividends. Momentum sorts shares on their return over the past year without the last month. The measure of co-movement takes the five size groups of past winners and the five of past losers, removes what the market, size and value explain over 52 weeks, and averages the correlations that are left within each side.

**What I did to it:** daily returns are compounded into weeks and months. Returns per year are the average month times twelve. Publication is the month of the paper that made a factor known, and these papers are listed in the note of the second chart. When I say that something could be chance, the t-value is below 2, and the t-values are in the notes of the charts. The t-values of the twelve-month returns are corrected for overlapping periods.

**Limits:** returns are before costs, taxes and fees. Groups of shares move together more than single shares do, so the level of my measure can't be compared with that of Lou and Polk. Nothing here observes who holds the shares. The profitability factor has fewer than 13 years of data after publication.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also measures [how factors move with each other](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jeremy Stein, [Sophisticated Investors and Market Efficiency](https://doi.org/10.1111/j.1540-6261.2009.01472.x){:target="_blank"} (Journal of Finance, 2009), on why an investor can't know how many others are in the same trade. Dong Lou and Christopher Polk, [Comomentum](https://researchonline.lse.ac.uk/id/eprint/109318/1/Comomentum.pdf){:target="_blank"} (Review of Financial Studies, 2022), the full paper. Amir Khandani and Andrew Lo, [What Happened to the Quants in August 2007?](https://web.mit.edu/Alo/www/Papers/august07.pdf){:target="_blank"} (2007), which also compares that week with August 1998.

{% include ft-charts-script.html %}
