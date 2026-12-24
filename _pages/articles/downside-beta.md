---
title: "Downside Beta: Do Shares Fall Harder Than They Rise?"
seo_title: "Downside Beta Tested: Beta in Falling and Rising Markets"
date: 2035-01-23 15:00:00 +0100
last_modified_at: 2035-01-23
permalink: /articles/downside-beta
excerpt: "A share's beta on the days the market falls can differ from its beta on the days it rises, but the gap measured in one year was almost gone the next. Ordinary beta forecast the next year's downside beta better than downside beta itself, in 107 S&P 500 shares and 49 US industries."
description: "Downside beta tested on 107 S&P 500 shares since 1991 and 49 US industries since 1926: the gap with upside beta faded within a year and ordinary beta forecast it better."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Investors mind losses more than they enjoy gains, so a share that falls harder with the market than it rises should be riskier than its beta says. I checked whether that difference can be measured ahead of time."
key_points:
  - "For the average share the beta on falling days and the beta on rising days were the same, about 0.87 from 1991 to 2025. A few shares, such as the oil services companies, fell clearly harder than they rose."
  - "The gap between the two hardly lasted. Shares with the largest gap in one year had almost none the next, and a year's ordinary beta forecast the next year's downside beta better than that year's downside beta did."
  - "Industries with a high downside beta earned about 7 percentage points a year more than those with a low one in the same year, but only about 2 points more when it was measured the year before, a difference that could simply be chance."
cover:
  image: /assets/images/articles/downside-beta/cover.jpg
  alt: "Black-and-white photograph of a wooden roller coaster at Coney Island around 1910, with a full train of passengers in hats and coats riding along the top of the timber frame."
  credit: "Roller Coaster, Coney Island, Bain News Service, about 1910, public domain (Library of Congress via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Roller_Coaster_-_Coney_Isl._LCCN2014692964.jpg"
  position: "50% 55%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1991 to 2025 Schlumberger's shares moved about 1.24% for every 1% the S&P 500 fell on a day, but only about 0.98% for every 1% it rose. The oilfield services company went down with the market a quarter more than it went up with it. Oracle did the opposite: it rose more with the market than it fell.

Does a share's beta in falling markets tell you something that its ordinary beta doesn't? Over long periods it can, for a handful of shares. Measured over a year, though, the gap between falling and rising days was mostly noise. It had almost disappeared by the next year, and the ordinary beta was the better guide to how a share would fall. That matters because downside beta is offered as a better risk measure for anyone who cares more about losses than about gains, which is nearly every investor. I use the daily returns of 107 companies that were in the S&P 500 from 1990 to 2025, and Kenneth French's 49 US industry portfolios from 1926 to 2025. This tests beta, how far a share moves with the market, and not correlation, which [rises in a crash](/articles/diversification-in-a-crash) for almost every share at once. Shares as a whole did earn more than Treasury bills in this data, so the question is whether falling harder than rising earns something extra.

## Most Shares Fell About as Much as They Rose

The idea goes back a long way. Harry Markowitz already suggested in 1959 to measure risk by losses only, and in 1977 Vijay Bawa and Eric Lindenberg wrote a version of the capital asset pricing model in which only returns below a target count as risk.[^bawa] In 2006 Andrew Ang, Joseph Chen and Yuhang Xing found that shares which move strongly with the market when it declines earned higher average returns, a premium of about 6% a year that ordinary beta, size, value and momentum did not explain.[^acx]

Downside beta is the ordinary beta measured only on the days the market fell: how much a share moves for each 1% the market drops. Upside beta is the same for the days it rose. If a share moves with the market by as much in both directions, the two are equal. For most shares they were close:

{% capture code_scatter %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")
members = discovery.get_index_constituents("S&P 500", date="1990-12-31")

# members added by the end of 1990 and not removed from the index before 2026
added = pd.to_datetime(members["Date Added"], errors="coerce")
removed = pd.to_datetime(members["Date Removed"], errors="coerce")
members = members[(added <= "1990-12-31") & (removed.isna() | (removed > "2025-12-31"))]

toolkit = Toolkit(list(members.index), api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC")

# keep the shares with daily prices on at least 99% of the trading days from 1991
returns = toolkit.get_historical_data(period="daily")["Return"].drop(columns="Benchmark")
covered = returns.loc["1991-01-02":].notna().mean()
tickers = list(covered[covered >= 0.99].index)

# beta on the days the S&P 500 rose (bull) and fell (bear), over 1991 to 2025
shares = Toolkit(tickers, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1991-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC")
betas = shares.performance.get_bull_bear_beta(period="all")
print(betas)

# Kenneth French's 49 industries above the Treasury bill, against the market above the bill
french = Toolkit(["SPY"], benchmark_ticker=None)
industries = french.performance.get_fama_and_french_portfolios("industries_49").loc[:"2025-12-31"]
factors = french.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
excess = industries.mask(industries <= -0.99).sub(factors["RF"], axis=0)
market = factors["Mkt-RF"]

down, up = market < 0, market > 0
industry_betas = pd.DataFrame({
    "Bull Beta": excess[up].apply(lambda s: s.cov(market[up]) / market[up].var()),
    "Bear Beta": excess[down].apply(lambda s: s.cov(market[down]) / market[down].var()),
})
print(industry_betas.round(2))
```
{% endcapture %}
{% include ft-chart.html id="dnb-scatter" src="/assets/data/article-charts.json" label="Beta on falling days against beta on rising days of 107 S&P 500 shares (1991 to 2025) and 49 US industries (1926 to 2025)" code=code_scatter mcp="What were the bull and bear market betas of Schlumberger, Halliburton, Occidental Petroleum, Oracle, Walmart and Paccar against the S&P 500 index (^GSPC), from daily returns over the whole period from 1991-01-02 to 2025-12-31?" %}

**For the average share the beta on falling days and on rising days were the same, about 0.87.** Fewer than half of the shares fell harder than they rose. Those that did so by the widest margin were oil companies and their suppliers, such as Schlumberger, Halliburton and Occidental, whose prices also depend on the price of oil. Oracle, Paccar and Walmart went the other way and rose more with the market than they fell.

The industries sit a little above the line on average, so they fell slightly harder than they rose over the century. The differences between them were small, though: for most industries the two betas were within a tenth of each other.

## The Gap Was Gone a Year Later

A gap that is real should still be there in the next year. To check, I sorted the shares every year into five groups on their downside beta minus their upside beta, and measured the same gap again a year later:

{% capture code_carry %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")
members = discovery.get_index_constituents("S&P 500", date="1990-12-31")

added = pd.to_datetime(members["Date Added"], errors="coerce")
removed = pd.to_datetime(members["Date Removed"], errors="coerce")
members = members[(added <= "1990-12-31") & (removed.isna() | (removed > "2025-12-31"))]

toolkit = Toolkit(list(members.index), api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC")

returns = toolkit.get_historical_data(period="daily")["Return"].drop(columns="Benchmark")
covered = returns.loc["1991-01-02":].notna().mean()
tickers = list(covered[covered >= 0.99].index)

# beta on rising and falling days from each calendar year's daily returns
yearly = toolkit.performance.get_bull_bear_beta(period="yearly")
yearly.index = yearly.index.year
yearly = yearly.loc[1991:2025]
gap = yearly.xs("Bear Beta", axis=1, level=1)[tickers] - yearly.xs("Bull Beta", axis=1, level=1)[tickers]

# five groups on one year's gap, and the same groups' gap in the next year
rows = []
for year, next_year in zip(gap.index[:-1], gap.index[1:]):
    pair = pd.DataFrame({"year of sorting": gap.loc[year], "next year": gap.loc[next_year]}).dropna()
    pair["group"] = pd.qcut(pair["year of sorting"].rank(method="first"), 5, labels=False)
    rows.append(pair)
print(pd.concat(rows).groupby("group").mean().round(2))
```
{% endcapture %}
{% include ft-chart.html id="dnb-carry" src="/assets/data/article-charts.json" label="Gap between beta on falling and on rising days of five groups of S&P 500 shares and US industries, in the year they were sorted on and the next year" code=code_carry mcp="What were the bull and bear market betas of Schlumberger, Oracle and Walmart against the S&P 500 index (^GSPC) in each calendar year from 1991 to 2025, from daily returns?" %}

**The shares with the largest gap in one year, about 0.46, had almost none in the next.** The group at the other end lost its gap just as fast. A year has about 125 falling days and 125 rising days, and a beta measured on half a year of returns is mostly luck in its extremes. The industries kept a little more: their highest group came down from about 0.43 to about 0.14, a third of what it was.

Schlumberger is a good example. Over the whole 35 years it fell harder than it rose, but in about one year in three it did the reverse.

## Ordinary Beta Forecast the Fall Better

If the gap is mostly noise, the ordinary beta, measured on all days, should be a better guide to how a share will fall than the downside beta itself. Schlumberger's own record shows why. Its beta on falling days jumped around from year to year, while the beta over all days moved more smoothly:

{% capture code_slb %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SLB"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC")

# beta on rising and falling days, and over all days, from each calendar year's daily returns
bull_bear = toolkit.performance.get_bull_bear_beta(period="yearly")
beta = toolkit.performance.get_beta(period="yearly")

print(bull_bear.loc["1991":"2025"].round(2))
print(beta.loc["1991":"2025"].round(2))
```
{% endcapture %}
{% include ft-chart.html id="dnb-slb" src="/assets/data/article-charts.json" label="Schlumberger's beta on falling days, on rising days and over all days against the S&P 500, each year from 1991 to 2025" code=code_slb mcp="What were Schlumberger's (SLB) bull and bear market betas and its ordinary beta against the S&P 500 index (^GSPC) in each calendar year from 1991 to 2025, from daily returns?" %}

Across all 107 shares, the ordinary beta of one year came closer to the next year's downside beta than the downside beta of that year did: off by about 0.27 on average, against 0.30. The industries showed the same, 0.21 against 0.23. **The best forecast of how far a share would fall with the market was its ordinary beta.** Yaron Levi and Ivo Welch came to the same conclusion for US shares, even for crashes.[^lw]

## Downside Beta Paid Only in Hindsight

For an investor the claim that matters most is the premium, that shares with a high downside beta earn more. For that test I use the industries only, because the 107 companies are survivors of 35 years and leave out every company that failed. Every year I sorted the industries into five groups on their downside beta, once from that same year's daily returns and once from the year before:

{% capture code_sort %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49").loc[:"2025-12-31"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
excess = industries.mask(industries <= -0.99).sub(factors["RF"], axis=0)
market = factors["Mkt-RF"]
excess.index = excess.index.to_timestamp()
market.index = excess.index
bill = factors["RF"].set_axis(excess.index)

# beta on the days the market fell, from each calendar year's daily returns
downside = {}
for year in range(1927, 2026):
    x, m = excess[excess.index.year == year], market[market.index.year == year]
    x = x.loc[:, x.notna().mean() > 0.9]
    down = m < 0
    downside[year] = x[down].apply(lambda s: s.cov(m[down]) / m[down].var())
downside = pd.DataFrame(downside).T

# yearly return above the Treasury bill
total = excess.add(bill, axis=0)
growth = (1 + total).groupby(total.index.year).prod(min_count=200)
above_bill = growth.div((1 + bill).groupby(bill.index.year).prod(), axis=0) - 1

# five groups on the downside beta of the same year (lag 0) or the year before (lag 1)
for lag in (1, 0):
    groups = {}
    for year in range(1927 + lag, 2026):
        beta = downside.loc[year - lag].dropna()
        ret = above_bill.loc[year].reindex(beta.index).dropna()
        groups[year] = ret.groupby(pd.qcut(beta[ret.index].rank(method="first"), 5, labels=False)).mean()
    groups = pd.DataFrame(groups).T
    print("lag", lag, groups.mean().round(3).tolist(), "highest minus lowest", round((groups[4] - groups[0]).mean(), 3))
```
{% endcapture %}
{% include ft-chart.html id="dnb-sort" src="/assets/data/article-charts.json" label="Average yearly return above the Treasury bill of five groups of US industries sorted on their beta on falling days, from the same year or the year before, 1927 to 2025" code=code_sort mcp="What were the daily returns of the oil (Oil), utilities (Util) and personal services (PerSv) portfolios among Kenneth French's 49 US industry portfolios, and the daily US market factor and Treasury bill rate, from 2021 to 2025?" %}

Measured in the same year, the industries with the highest downside beta earned about 14% a year above the Treasury bill and those with the lowest about 7%, a gap far too large to be chance. That is in line with the premium Ang, Chen and Xing report. **Measured a year ahead, as an investor would have to, the gap shrank to about 2 percentage points, a difference that could simply be chance.**

Over the long run shares as a whole did earn far more than Treasury bills, which is the reward for bearing market risk. But the data shows no extra reward for falling harder than rising that you could have seen coming.

## Where It Misleads

### A Same-Year Sort Knows the Answer

The 7-point gap uses the same year's returns twice: to measure the downside beta and to measure the return. An industry that moved strongly with the market in a year of rising prices will show both a high beta and a high return, without anyone having been able to buy it for that reason. Sorting on ordinary beta from the same year gives a gap of about 5 points too. A same-year result tells you how risk and return lined up afterwards, and the [CAPM test](/articles/capm-beta-test) shows how much weaker that line is when beta is measured in advance.

### The Split and the Period Changed Little

I split falling from rising days at zero. Splitting at the market's average day instead, or counting only the worst fifth of days as falling, left the same picture: a gap of 7 to 8 points measured in the same year, and 2 to 3 points measured the year before, still within what chance can produce. Before 2006, the year of the Ang, Chen and Xing paper, the gap measured a year ahead was close to zero. After it, it was larger at about 6 points, but 20 years of industry returns are too few to tell that from luck.

### Only Companies That Lasted

The 107 shares are the S&P 500 members of 1990 that stayed in the index until 2025. Companies that were taken over, failed or dropped out are missing, and those are often the ones that fell hardest. That is why the shares are used here to measure the betas and the industries, which leave nobody out, to test the returns.

## What This Means for a Risk Model

Investors do care more about losses than about gains, and a share that moves strongly with the market is riskier than one that doesn't. In this data the ordinary beta already captured most of that. Over a year, a share's beta in falling markets was mostly its ordinary beta plus noise, and the noise was gone by the next year.

**For a risk model or a hedge ratio, I would use the ordinary beta and treat a gap between downside and upside beta measured over a year or five as noise until it shows up over decades.** A lasting gap, like that of the oil services companies, usually has a business reason, and that reason, such as the price of oil, is the thing to model directly. Stress tests that need the fall in a crash are better served by the ordinary beta and a higher correlation than by a downside beta from one year of data.

[^bawa]: [Vijay S. Bawa and Eric B. Lindenberg, Capital Market Equilibrium in a Mean-Lower Partial Moment Framework, Journal of Financial Economics (1977)](https://doi.org/10.1016/0304-405X(77)90017-4){:target="_blank"}
[^acx]: [Andrew Ang, Joseph Chen and Yuhang Xing, Downside Risk, Review of Financial Studies (2006)](https://doi.org/10.1093/rfs/hhj035){:target="_blank"}
[^lw]: [Yaron Levi and Ivo Welch, Symmetric and Asymmetric Market Betas and Downside Risk, Review of Financial Studies (2020)](https://doi.org/10.1093/rfs/hhz108){:target="_blank"}

### Data and method

**Source:** daily prices of the S&P 500 members and of the S&P 500 index from FinancialModelingPrep, January 1990 to December 2025, with the members of the index on 31 December 1990 rebuilt from the dated list of index changes. Kenneth French's Data Library: the 49 value-weighted US industry portfolios, the US market factor and the one-month Treasury bill, daily from July 1926 to December 2025.

**How the series are built:** the shares are the members of 31 December 1990 that were added on or before that date and were not removed from the index before 2026, 117 companies. Ten of them (Boeing, General Dynamics, General Electric, Intel, JPMorgan Chase, Lockheed Martin, Merck, Northrop Grumman, Pfizer and Wells Fargo) have gaps in their daily prices and are left out, leaving 107. Their betas are measured against the S&P 500 price index. Upside and downside beta are the slopes of a regression of a share's daily return above the 10-year Treasury yield on the index's, over the days the index's excess return was above zero and below zero. The industries are measured above the Treasury bill against French's market factor, split on the sign of that factor, and an industry enters a year only with returns on almost every day of it.

**What I did to it:** the yearly betas use each calendar year's daily returns. Each year the shares (or industries) are sorted into five equal groups on downside minus upside beta, and the groups' average gap is measured again in the next year, 34 pairs of years for the shares and 98 for the industries. The forecast comparison is the mean absolute difference between the next year's downside beta and one year's downside beta (0.302 for the shares, 0.225 for the industries) or one year's ordinary beta (0.267 and 0.211). Across shares, one year's downside beta correlated 0.57 with the next year's, the ordinary beta 0.74 with itself and 0.62 with the next year's downside beta, and the gap only 0.07 with the next year's gap (industries: 0.64, 0.81, 0.68 and 0.17). For the returns, the industries are sorted each year into five groups on downside beta, and each group's equally weighted return above the bill is averaged over 1927 to 2025 (same year) or 1928 to 2025 (the year before). The highest minus the lowest group was 6.8 percentage points a year with a t-value of 3.1 for the same year and 1.8 points with a t-value of 0.9 for the year before. Splitting at the market's average day gave 7.3 and 2.0 points (t-values 3.3 and 1.0), the worst fifth of days 7.8 and 2.8 points (3.7 and 1.5). For the year before, 1928 to 2005 gave 0.8 points (t-value 0.4) and 2006 to 2025 gave 5.6 points (1.3). Sorting on ordinary beta from the same year gave 5.3 points.

**Limits:** the shares are survivors, large US companies only. Industries are portfolios, so their betas are steadier than those of single shares. Ang, Chen and Xing work with individual shares and their own estimation choices, so the industry test is a check on the idea and not a copy of their study. I could not open the full text of their paper or of Levi and Welch's. Both are described here as their published abstracts state them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which rebuilds the S&P 500 of a past date, has the [bull and bear beta](/projects/financetoolkit/docs/performance/bull-and-bear-beta) for any ticker, and reads Kenneth French's portfolios directly. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [how stable a stock's beta is](/articles/beta-stability), [betting against beta](/articles/betting-against-beta) and [the CAPM tested](/articles/capm-beta-test).

**Further reading:** Andrew Ang, Joseph Chen and Yuhang Xing, [Downside Risk](https://doi.org/10.1093/rfs/hhj035){:target="_blank"} (Review of Financial Studies, 2006). Yaron Levi and Ivo Welch, [Symmetric and Asymmetric Market Betas and Downside Risk](https://doi.org/10.1093/rfs/hhz108){:target="_blank"} (Review of Financial Studies, 2020).

{% include ft-charts-script.html %}
