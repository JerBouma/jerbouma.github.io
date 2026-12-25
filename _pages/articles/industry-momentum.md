---
title: "Industry Momentum: Winning Industries Kept Winning"
seo_title: "Industry Momentum Tested: Moskowitz and Grinblatt Since 1927"
date: 2035-03-20 15:00:00 +0100
last_modified_at: 2035-03-20
permalink: /articles/industry-momentum
excerpt: "Buying the US industries that did best over the past six months and selling the ones that did worst earned about 8% a year in the sample of the 1999 paper and about 6% a year after that sample, before costs. It is largely the same trade as stock momentum."
description: "Industry momentum (Moskowitz and Grinblatt 1999) tested on 49 US industries from 1927 to 2025: about 8% a year in their sample, 6% after it, and largely the same trade as stock momentum."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shares that rose over the past months tend to keep rising for a while. In 1999 two economists argued that much of this happens at the level of whole industries, which raises the question of whether that held up outside their data."
key_points:
  - "Buying the seven US industries with the best past six months and selling the seven worst earned about 6% a year from 1995 to 2025, before costs, after about 8% a year in the original sample."
  - "Stock momentum and industry momentum are largely the same trade: since 1995 neither earned much that the other did not already explain."
  - "The strategy crashed with stock momentum, losing about half in one month of 1932 and a third in one month of 2009, and costs of a quarter of a percent per trade take about a quarter of its return."
cover:
  image: /assets/images/articles/industry-momentum/cover.jpg
  alt: "Large painting of a horse market in Paris: grooms in white shirts lead and ride a crowd of dark and dapple-grey horses that rear and push forward together along a dusty road lined with trees, under a cloudy sky."
  credit: "The Horse Fair, Rosa Bonheur, 1852-55, Metropolitan Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Rosa_Bonheur,_The_Horse_Fair,_1852%E2%80%9355.jpg"
  position: "50% 55%"
  creator: "Rosa Bonheur"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1999 Tobias Moskowitz and Mark Grinblatt sorted US shares into 20 industries every month from 1963 to 1995. Buying the three industries that had done best over the past six months and selling the three that had done worst earned 0.43% a month, as much as the better-known strategy of buying winning shares and selling losing ones. They concluded that industries account "for much of the individual stock momentum anomaly".[^mg]

Did winning industries keep winning after that? In US shares they did: on 49 industries the strategy earned about 6% a year from 1995 to 2025, before costs, after about 8% a year in the years of the paper. The momentum of industries and the momentum of single shares also turned out to be largely the same trade. Since 1995 neither has earned much that the other does not already explain.

The test compares industries with each other, so it says nothing about whether shares as a whole beat bonds or cash, and it does not show that a fund can earn this return. It sits next to the [momentum of single shares](/articles/momentum-crash-2009): a share that rose over the past year tends to keep rising for a few months. I use Kenneth French's 49 US industry portfolios from 1927 to 2025, and his momentum factor for single shares.

## Winning Industries Kept Winning After 1995

Each month the strategy ranks the 49 industries on their return over the past six months. It buys the best seven and sells the worst seven, each with the same weight, and holds them for six months. Inside each industry larger companies count for more. One explanation, which Moskowitz and Grinblatt saw as support for behavioural models, is that investors react slowly to news that hits a whole industry, such as a change in oil prices or in demand for computers, so the prices of all its companies keep adjusting for months.

The strategy earned nearly as much after the paper's sample ended in 1995 as during it:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31")

# the 49 US industry portfolios of Kenneth French, monthly, value-weighted
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")


def industry_momentum(industries, months=6, hold=6, n=7):
    # rank on the past months, buy the best n and sell the worst n, hold each portfolio for `hold` months
    past = ((1 + industries).rolling(months).apply(np.prod, raw=True) - 1).shift(1)
    rank = past.rank(axis=1, ascending=False)
    weights = (rank <= n) / n - rank.gt(past.notna().sum(axis=1) - n, axis=0) / n
    held = sum(weights.shift(k) for k in range(hold)) / hold
    returns = (held * industries.fillna(0)).sum(axis=1)
    complete = sum(weights.shift(k).abs().sum(axis=1) > 1.99 for k in range(hold)) == hold
    return returns.where(complete), (held - held.shift(1)).abs().sum(axis=1)


momentum, turnover = industry_momentum(industries)

# average return per year before, in and after Moskowitz and Grinblatt's sample, and per decade
periods = {"1927-1963": ("1927-07", "1963-06"), "1963-1995": ("1963-07", "1995-07"), "1995-2025": ("1995-08", "2025-12")}
for name, (start, end) in periods.items():
    print(name, round(momentum.loc[start:end].mean() * 12, 4))
momentum = momentum.loc["1927-07":"2025-12"]
print((momentum.groupby(momentum.index.year // 10 * 10).mean() * 12).round(4))
```
{% endcapture %}
{% include ft-chart.html id="inm-periods" src="/assets/data/article-charts.json" label="Average return per year of the seven best US industries of the past six months minus the seven worst, per period and per decade, 1927 to 2025" code=code_periods mcp="Using Kenneth French's 49 US industry portfolios (value-weighted, monthly), what was the average annual return of buying the seven industries with the highest return over the past six months and selling the seven with the lowest, each held for six months, from 1927-07 to 1963-06, from 1963-07 to 1995-07 and from 1995-08 to 2025-12?" %}

**The strategy earned about 6% a year after 1995, against about 8% in the years of the paper.** Over the three decades after the sample that is large enough to be a real effect. Counted from the publication of the paper in 1999 the return was also close to 6% a year, but over those 26 years the swings were so large that it could simply be chance. In the decades before 1963, which the paper did not look at, it earned about 5% a year, again a result that could be chance, mostly because the 1930s were so poor.

Every decade but the 1930s ended with a gain, though the 2000s brought only about 3% a year.

## Stock and Industry Momentum Are Largely One Trade

The momentum of single shares buys the shares with the highest return over the past year and sells those with the lowest. Shares in the same industry tend to move together, so the winning shares of a year are often the shares of a winning industry. Moskowitz and Grinblatt found that stock momentum is "significantly less profitable" once industry momentum is taken into account, while industry momentum stayed profitable after taking stock momentum into account.

The check is to take out of each strategy the part of its return that the stock market and the other strategy already explain, and see what is left:

{% capture code_stocks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31")

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")

# stock momentum (MOM) and the market (Mkt-RF) of Kenneth French
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "MOM"], period="monthly")


def industry_momentum(industries, months=6, hold=6, n=7):
    past = ((1 + industries).rolling(months).apply(np.prod, raw=True) - 1).shift(1)
    rank = past.rank(axis=1, ascending=False)
    weights = (rank <= n) / n - rank.gt(past.notna().sum(axis=1) - n, axis=0) / n
    held = sum(weights.shift(k) for k in range(hold)) / hold
    returns = (held * industries.fillna(0)).sum(axis=1)
    complete = sum(weights.shift(k).abs().sum(axis=1) > 1.99 for k in range(hold)) == hold
    return returns.where(complete)


data = pd.concat([industry_momentum(industries).rename("IND"), factors], axis=1).dropna()

# return per year beyond the market, and beyond the market and the other strategy
for start, end in [("1963-07", "1995-07"), ("1995-08", "2025-12")]:
    period = data.loc[start:end]
    for y, x in [("MOM", ["Mkt-RF"]), ("MOM", ["Mkt-RF", "IND"]), ("IND", ["Mkt-RF"]), ("IND", ["Mkt-RF", "MOM"])]:
        fit = sm.OLS(period[y], sm.add_constant(period[x])).fit()
        print(start, end, y, x, round(fit.params["const"] * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="inm-stocks" src="/assets/data/article-charts.json" label="Return per year of stock momentum and industry momentum in US shares beyond the market, and beyond the market and the other strategy, 1963 to 1995 and 1995 to 2025" code=code_stocks mcp="Using Kenneth French's 49 US industry portfolios and his monthly factors (Mkt-RF, MOM), what is the alpha of the momentum factor MOM against Mkt-RF alone and against Mkt-RF plus an industry momentum strategy (the seven industries with the best six-month return minus the seven worst, held six months), and the other way round, from 1963-07 to 1995-07 and from 1995-08 to 2025-12?" %}

In the years of the paper, stock momentum earned about 10% a year beyond what the market explains, and about half of that was left once industry momentum was counted as well. Industry momentum kept nothing once stock momentum was counted. So in this test, stock momentum explained industry momentum in those years more than the other way round. Moskowitz and Grinblatt built their test differently, so this is a check on their claim and not a copy of it.

**Since 1995 neither strategy earned much beyond the market and the other one.** Stock momentum kept less than 1% a year and industry momentum about 2%, both small enough to be chance. The two have moved so closely together that a portfolio holding one already holds most of the other. Which of the two drives the other is something this test can't settle.

## Last Month's Winners Faded

Moskowitz and Grinblatt also found that industry momentum was strongest over the shortest horizon. Ranking on the past month alone worked better than ranking on six months, while for single shares last month's winners tend to fall back the next month, the [short-term reversal](/articles/short-term-reversal).

That one-month version was the part that did not last:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31")

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")


def industry_momentum(industries, months=6, hold=6, n=7):
    past = ((1 + industries).rolling(months).apply(np.prod, raw=True) - 1).shift(1)
    rank = past.rank(axis=1, ascending=False)
    weights = (rank <= n) / n - rank.gt(past.notna().sum(axis=1) - n, axis=0) / n
    held = sum(weights.shift(k) for k in range(hold)) / hold
    returns = (held * industries.fillna(0)).sum(axis=1)
    complete = sum(weights.shift(k).abs().sum(axis=1) > 1.99 for k in range(hold)) == hold
    return returns.where(complete)


# ranked on last month and held one month, against ranked on six months and held six
one_month = industry_momentum(industries, months=1, hold=1)
six_months = industry_momentum(industries, months=6, hold=6)
for start, end in [("1927-07", "1963-06"), ("1963-07", "1995-07"), ("1995-08", "2025-12")]:
    print(start, end, round(one_month.loc[start:end].mean() * 12, 4), round(six_months.loc[start:end].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="inm-horizon" src="/assets/data/article-charts.json" label="Average return per year of US industry momentum ranked on last month and on the past six months, 1927 to 1963, 1963 to 1995 and 1995 to 2025" code=code_horizon mcp="Using Kenneth French's 49 US industry portfolios (value-weighted, monthly), what was the average annual return of buying the seven industries with the highest return in the previous month and selling the seven with the lowest, rebalanced monthly, from 1927-07 to 1963-06, from 1963-07 to 1995-07 and from 1995-08 to 2025-12?" %}

In the paper's years the one-month strategy earned about 14% a year, almost twice the six-month one. After 1995 it earned about 5% a year, which could simply be chance, and before 1963 it earned nothing.

**The strongest result of the paper is the one that faded most.** A backtest that looks best over a single sample often does so partly because of that sample, and the one-month signal may be a case of it.

## Industry Momentum Crashed Like Stock Momentum

A dollar put into the strategy in the middle of 1927 had grown, before costs, to about $30 by 1995 and to about $140 by the end of 2025. On the way it went through two crashes that each took a large part of its value:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31")

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")


def industry_momentum(industries, months=6, hold=6, n=7):
    past = ((1 + industries).rolling(months).apply(np.prod, raw=True) - 1).shift(1)
    rank = past.rank(axis=1, ascending=False)
    weights = (rank <= n) / n - rank.gt(past.notna().sum(axis=1) - n, axis=0) / n
    held = sum(weights.shift(k) for k in range(hold)) / hold
    returns = (held * industries.fillna(0)).sum(axis=1)
    complete = sum(weights.shift(k).abs().sum(axis=1) > 1.99 for k in range(hold)) == hold
    return returns.where(complete)


momentum = industry_momentum(industries).loc["1927-07":"2025-12"]

# value of one dollar at each month-end and its fall from the highest value before
growth = (1 + momentum).cumprod()
falls = growth / growth.cummax() - 1
print(growth.loc[["1995-07", "2025-12"]].round(1))
print(momentum.nsmallest(3).round(3), falls.min().round(3), falls.idxmin())
```
{% endcapture %}
{% include ft-chart.html id="inm-growth" src="/assets/data/article-charts.json" label="Value of one dollar in US industry momentum and its fall from the high, 1927 to 2025" code=code_growth mcp="Using Kenneth French's 49 US industry portfolios (value-weighted, monthly), what was the value of one dollar invested in buying the seven industries with the best six-month return and selling the seven worst, held six months, at each month-end from 1927-07 to 2025-12, and its largest fall from a high?" %}

In August 1932, when the US market rose by more than a third from its Depression low, the strategy lost about half its value in a single month. The industries that had fallen hardest bounced back hardest, and the strategy was short exactly those. Its value did not climb back above the high of the middle of 1932 until 1961.

The same happened in April 2009, a month after the low of the financial crisis, when the strategy lost about a third. Stock momentum lost the same third that month, and it took until 2020 for the strategy to pass its high from before the fall. **Industry momentum carries the same crash risk as stock momentum**, because it holds the same bet: long what went up, short what was beaten down, which hurts most when a fallen market turns.

## Where It Misleads

### Costs Take About a Quarter

The strategy trades a lot. Every month it buys and sells shares worth about half of the money behind each side, about six times that money in a year. At a cost of 0.25% each time a dollar's worth is bought or sold, the return after 1995 falls from about 6.4% to about 4.9% a year:

{% capture code_costs %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None, start_date="1926-01-01", end_date="2025-12-31")


def industry_momentum(industries, months=6, hold=6, n=7):
    past = ((1 + industries).rolling(months).apply(np.prod, raw=True) - 1).shift(1)
    rank = past.rank(axis=1, ascending=False)
    weights = (rank <= n) / n - rank.gt(past.notna().sum(axis=1) - n, axis=0) / n
    held = sum(weights.shift(k) for k in range(hold)) / hold
    returns = (held * industries.fillna(0)).sum(axis=1)
    complete = sum(weights.shift(k).abs().sum(axis=1) > 1.99 for k in range(hold)) == hold
    return returns.where(complete), (held - held.shift(1)).abs().sum(axis=1)


# the return after a cost per trade, 1995 to 2025
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly")
momentum, turnover = industry_momentum(industries)
for cost in [0, 0.001, 0.0025, 0.005]:
    print(cost, round((momentum - turnover * cost).loc["1995-08":"2025-12"].mean() * 12, 4))

# the same strategy with every share in an industry weighted equally
equal = toolkit.performance.get_fama_and_french_portfolios("industries_49", weighting="equal", period="monthly")
equal_momentum, equal_turnover = industry_momentum(equal)
for cost in [0, 0.001, 0.0025, 0.005]:
    print(cost, round((equal_momentum - equal_turnover * cost).loc["1995-08":"2025-12"].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="inm-costs" src="/assets/data/article-charts.json" label="Average return per year of US industry momentum by cost per trade, with shares weighted by value or equally, 1995 to 2025" code=code_costs mcp="Using Kenneth French's 49 US industry portfolios, both value-weighted and equal-weighted (monthly), what was the average annual return from 1995-08 to 2025-12 of buying the seven industries with the best six-month return and selling the seven worst, held six months, before costs and after a cost of 0.1, 0.25 and 0.5 percent per trade?" %}

After that cost, what is left could simply be chance. Sector funds and futures are cheaper to trade than single shares, but shorting seven industries for months has its own costs, and none of that is in a paper portfolio.

### Equal Weights Make It Look Far Larger

Weighting every share in an industry the same, so that the smallest companies count as much as the largest, raises the return after 1995 by about two thirds, to about 11% a year. Small companies tend to follow the news of their industry with a delay, after the large ones have moved. Moskowitz and Grinblatt weighted shares by value inside each industry, which they noted keeps most of that delay out. A fund that trades the industry through its large companies or a sector fund gets the smaller number, and small shares cost far more to trade than the quarter of a percent used above.

## What This Means for a Sector Rotation

US industries that did best over six months beat the ones that did worst by about 8% a year from 1963 to 1995 and about 6% a year from 1995 to 2025, before costs. That was a real pattern, and it kept most of its return after the sample ended, although from the paper's publication in 1999 the data can't rule out chance. Since 1995 it and stock momentum have been largely one trade.

**I would treat a sector rotation on past returns and a stock momentum strategy as largely the same bet.** A portfolio that already leans towards winning shares holds most of the industry tilt, and adding a sector rotation on top doubles it, including the crashes when a fallen market turns. For a [rotation by the business cycle](/articles/sector-rotation-business-cycle) or by momentum alike, I would judge the record against the market and stock momentum, after trading costs, and with value weights that a fund can really trade.

[^mg]: [Tobias J. Moskowitz and Mark Grinblatt, Do Industries Explain Momentum?, Journal of Finance (1999)](https://doi.org/10.1111/0022-1082.00146){:target="_blank"}

### Data and method

**Source:** Kenneth R. French's data library, the 49 industry portfolios (value-weighted and equal-weighted, daily returns compounded to months) from July 1926, and the monthly market factor (Mkt-RF) and momentum factor (MOM) from January 1927, all to December 2025.

**How the series are built:** Ken French assigns every NYSE, AMEX and NASDAQ share to one of 49 industries by its four-digit SIC code at the end of June of each year. Some industries start later (Candy and Soda, Defense, Precious Metals and Fabricated Products in 1963, Software in 1965, Healthcare in 1969), so the early ranking uses fewer industries. The momentum factor is the average of the small and big winners minus the average of the small and big losers on the return from twelve months to one month back.

**What I did to it:** each month the industries are ranked on their compounded return over the past six months (or the past month), the best seven are bought and the worst seven sold with equal weights, and each portfolio is held for six months (or one), so that six overlapping portfolios are held at once, as in Jegadeesh and Titman. Averages per year are twelve times the average monthly return. The periods are split at the end of Moskowitz and Grinblatt's sample, July 1995, and at the start of it, July 1963. The six-month strategy earned 4.95% a year from July 1927 to June 1963 (t-value 1.9), 7.73% from July 1963 to July 1995 (t-value 3.2) and 6.41% from August 1995 to December 2025 (t-value 2.1); from the publication of the paper, September 1999 to December 2025, 5.73% (t-value 1.7). The one-month strategy earned -1.16% (t-value -0.4), 14.02% (5.8) and 4.57% (1.5). Beyond the market, MOM earned 9.9% a year (t-value 4.8) and 7.1% (2.4) in the last two periods, and beyond the market and industry momentum 4.6% (3.5) and 0.8% (0.4); industry momentum beyond the market and MOM -1.0% (-0.7) and 2.2% (1.2). MOM ranks shares on the return from twelve months to one month back, while the industry strategy ranks on the past six months without skipping a month. Costs are charged on the monthly change in weights; after 1995 the strategy breaks even at 1.0% per trade, and at 0.25% it earns 4.86% a year (t-value 1.6).

**Limits:** the monthly returns are compounded from Ken French's daily files. For the value-weighted industries that matches his monthly file within a few tenths of a percent a year; for the equal-weighted ones, which are rebalanced every day, it does so after 1995 (11.3% a year from the monthly file) but gives far more before 1963 (20.1% against 6.1%), so only the period after 1995 is shown. Moskowitz and Grinblatt used 20 industries on two-digit SIC codes and bought and sold three of them, which earned 0.43% a month. With 49 industries and seven on each side the strategy reaches further into the extremes, so its return is a little higher and its figures are not a copy of the paper's tables. The weights drift between rebalancing, which the turnover here ignores, and no costs of shorting are counted.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's industry portfolios and factors. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [momentum and its crashes](/articles/momentum-crash-2009), [the 52-week high](/articles/52-week-high-momentum) and [short-term reversal](/articles/short-term-reversal).

**Further reading:** Tobias J. Moskowitz and Mark Grinblatt, [Do Industries Explain Momentum?](https://doi.org/10.1111/0022-1082.00146){:target="_blank"} (Journal of Finance, 1999). Narasimhan Jegadeesh and Sheridan Titman, [Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (Journal of Finance, 1993). Kent Daniel and Tobias J. Moskowitz, [Momentum Crashes](https://doi.org/10.1016/j.jfineco.2015.12.002){:target="_blank"} (Journal of Financial Economics, 2016).

{% include ft-charts-script.html %}
