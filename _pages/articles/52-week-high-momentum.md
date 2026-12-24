---
title: "The 52-Week High Tested: Ordinary Momentum Did Better"
seo_title: "The 52-Week High and Momentum: George and Hwang Tested"
date: 2035-02-06 15:00:00 +0100
last_modified_at: 2035-02-06
permalink: /articles/52-week-high-momentum
excerpt: "Shares near their 52-week high beat shares far below it by about 5% a year in the years George and Hwang studied. Over a century of US data a dollar in that strategy shrank to about half a dollar, while ordinary momentum turned one into about $290."
description: "The 52-week high strategy of George and Hwang tested on US shares from 1926 to 2024 and four other markets: it worked in the paper's years, but momentum did better."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Investors look at a share's 52-week high on every quote screen. A well-known paper found that shares close to it kept beating the rest, and I checked how that held up over a century of data."
key_points:
  - "From 1963 to 2001, US shares near their 52-week high beat shares far below it by about 5% a year, almost exactly what George and Hwang found."
  - "Over the century from 1926 to 2024 a dollar in that strategy shrank to about half a dollar. Two market rebounds, in 1933 and 2009, and most Januaries took back what the other months earned."
  - "Ordinary momentum, buying the past year's best performers, turned a dollar into about $290 and explained everything the 52-week high earned. In the UK and Germany both strategies worked, in Japan neither did."
cover:
  image: /assets/images/articles/52-week-high-momentum/cover.jpg
  alt: "Black-and-white photograph of three climbers roped together on an icefall high on Chogolisa in the Karakoram in 1909, dark figures against towering blocks of ice and a grey sky."
  credit: "The Duke of the Abruzzi and guides on Chogolisa, Vittorio Sella, 1909, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Abruzzi_on_Chogolisa.jpg"
  position: "50% 55%"
  creator: "Vittorio Sella"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2004 Thomas George and Chuan-Yang Hwang published a simple rule. From 1963 to 2001, the US shares trading closest to their highest price of the past year beat the shares furthest below it by about 0.45% a month, a little over 5% a year, and that gain did not reverse in later years.[^gh]

Did the rule hold up in the longest data there is? In the paper's own years it did: the same strategy earned almost exactly what they found. Over the century from 1926 to 2024, though, a dollar in it ended at about half a dollar, because two market rebounds and most Januaries took back what the other months earned. Ordinary momentum, buying the shares that rose most over the past year, did far better and explains what the 52-week high earned. That matters because the 52-week high sits on every quote screen and is used as a momentum signal of its own. I use the factor returns of Theis Jensen, Bryan Kelly and Lasse Pedersen, built from all US shares from 1926 to 2024 and from four other markets from 1987. Momentum itself is one of the best documented patterns in share prices, and this data confirms it. The test asks whether the 52-week high adds anything to it, and it says nothing about whether a share at its high, or the [market at a record](/articles/buying-at-all-time-highs), is about to fall.

## Shares Near Their High Won in the Paper's Years

The measure is a share's price divided by its highest price of the past year. It is 1 at a new high and 0.6 for a share that trades 40% below its high. George and Hwang's explanation is anchoring: investors use the high as a reference point and hesitate to bid a share above it on good news, so the news reaches the price slowly. Every month they bought the 30% of shares closest to their high, sold the 30% furthest below it and held both for six months.

Sorted every month into thirds on the same measure, US shares gave a different result in each of three periods:

{% capture code_periods %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# US shares near their 52-week high minus shares far below it (Jensen, Kelly and Pedersen)
value = toolkit.performance.get_jkp_factor_returns("prc_highprc_252d", region="usa", weighting="vw_cap")
equal = toolkit.performance.get_jkp_factor_returns("prc_highprc_252d", region="usa", weighting="ew")

# average return per year before, during and after George and Hwang's sample
periods = {"1926-1963": ("1926-07", "1963-06"), "1963-2001": ("1963-07", "2001-12"), "2002-2024": ("2002-01", "2024-12")}
for name, (start, end) in periods.items():
    print(name, round(value.loc[start:end, "prc_highprc_252d"].mean() * 12, 4), round(equal.loc[start:end, "prc_highprc_252d"].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="wkh-periods" src="/assets/data/article-charts.json" label="Average return per year of US shares near their 52-week high minus shares far below it, before, during and after the sample of George and Hwang" code=code_periods mcp="What was the average monthly return of the Jensen, Kelly and Pedersen 52-week high factor (prc_highprc_252d) for the United States, equal-weighted and value-weighted with capped weights, from 1926-07 to 1963-06, from 1963-07 to 2001-12 and from 2002-01 to 2024-12?" %}

With every share weighted equally, as in the paper, the strategy earned about 5% a year from 1963 to 2001, a near copy of George and Hwang's result. **Before those years the strategy lost money, and after them it earned somewhat less, a gain that could simply be chance.** With equal weights, the paper's years were the best stretch for the idea in the whole history.

## Two Rebounds Took Back Decades of Gains

A dollar put into the strategy in the summer of 1926 was worth almost four by the spring of 1932, and most of it went in the year after:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

value = toolkit.performance.get_jkp_factor_returns("prc_highprc_252d", region="usa", weighting="vw_cap")
equal = toolkit.performance.get_jkp_factor_returns("prc_highprc_252d", region="usa", weighting="ew")

# value of one dollar at each month-end, and the losses in the two rebounds
growth = (1 + value["prc_highprc_252d"]).cumprod()
print(growth.loc[["1932-05", "1933-07", "2009-02", "2009-05", "2024-12"]].round(2))
print((1 + equal["prc_highprc_252d"]).cumprod().iloc[-1].round(2))
print((1 + value.loc["1933-04":"1933-07", "prc_highprc_252d"]).prod() - 1, (1 + value.loc["2009-03":"2009-05", "prc_highprc_252d"]).prod() - 1)
```
{% endcapture %}
{% include ft-chart.html id="wkh-growth" src="/assets/data/article-charts.json" label="Value of one dollar in US shares near their 52-week high minus shares far below it, 1926 to 2024" code=code_growth mcp="What was the value of one dollar invested in the Jensen, Kelly and Pedersen 52-week high factor (prc_highprc_252d) for the United States, value-weighted with capped weights, at each month-end from 1926 to 2024, and how much did it lose from April to July 1933 and from March to May 2009?" %}

In March 1933 Franklin Roosevelt took office in the middle of a banking crisis, and shares rose sharply in the months that followed. The shares furthest below their highs were the ones that had fallen most in the Depression, and they rose most. From April to July 1933 the strategy lost more than half its value. The same happened in the spring of 2009, when shares rebounded from their low after the financial crisis, and the strategy lost about 40% in three months.

**The strategy sells the shares that have fallen most, and those are the shares that jump hardest when the market turns.** That is the same weakness that [crashed momentum in 2009](/articles/momentum-crash-2009). By the end of 2024 the dollar of 1926 was worth about half a dollar. Leaving out 1932, 1933 and 2009 lifts the average to about 3% a year, still close to the line between a real effect and chance.

## Ordinary Momentum Did Better

Momentum, as Narasimhan Jegadeesh and Sheridan Titman defined it in 1993, buys the shares with the highest return over the past months and sells those with the lowest.[^jt] Here it is the return over the twelve months up to one month before, sorted into thirds just like the 52-week high. George and Hwang found that their measure did the work of momentum: in their tests, once shares were sorted on nearness to the high, the past return added little.

Built the same way from the same shares, the two strategies ended the century far apart:

{% capture code_race %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# the 52-week high and ordinary momentum (past twelve months, skipping the last), built the same way
factors = toolkit.performance.get_jkp_factor_returns(["prc_highprc_252d", "ret_12_1"], region="usa", weighting="vw_cap")
factors = factors.dropna()

# value of one dollar in each
print((1 + factors).prod().round(2))

# average return per year of each beyond what the other explains
high = sm.OLS(factors["prc_highprc_252d"], sm.add_constant(factors["ret_12_1"])).fit()
momentum = sm.OLS(factors["ret_12_1"], sm.add_constant(factors["prc_highprc_252d"])).fit()
print(round(high.params["const"] * 12, 4), round(momentum.params["const"] * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="wkh-race" src="/assets/data/article-charts.json" label="Value of one dollar in the 52-week high strategy and in ordinary momentum, US shares, 1926 to 2024, and the return of each beyond the other" code=code_race mcp="Compare the monthly returns of the Jensen, Kelly and Pedersen 52-week high factor (prc_highprc_252d) and momentum factor (ret_12_1) for the United States, value-weighted with capped weights, from 1926-12 to 2024-12: what was one dollar in each worth at the end, and what is the alpha of each in a regression on the other?" %}

A dollar in momentum from the end of 1926 grew to about $290 by 2024, while the 52-week high ended at about half a dollar. Once momentum is taken into account, the 52-week high lost about 5% a year, and momentum still earned about 6.6% a year beyond what the 52-week high explains.

**In this data momentum explained what the 52-week high earned, the reverse of what George and Hwang found.** That held in the paper's own years too. Their tests used a different design, six-month returns held for six months, so their result for their own sample stands. Over the longer history, however, the 52-week high did not hold up as the better momentum signal. From 2002 neither strategy added anything beyond the other.

## Abroad It Worked, Except in Japan

Outside the United States the 52-week high earned more, and so did momentum:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# the 52-week high and momentum in five markets, January 1987 to December 2024, in US dollars
for region in ["usa", "gbr", "deu", "jpn", "world_ex_us"]:
    for weighting in ["ew", "vw_cap"]:
        factors = toolkit.performance.get_jkp_factor_returns(["prc_highprc_252d", "ret_12_1"], region=region, weighting=weighting)
        print(region, weighting, (factors.loc["1987-01":"2024-12"].mean() * 12).round(4).tolist())
```
{% endcapture %}
{% include ft-chart.html id="wkh-markets" src="/assets/data/article-charts.json" label="Average return per year of the 52-week high strategy and of momentum in the US, the UK, Germany, Japan and the world outside the US, 1987 to 2024" code=code_markets mcp="What was the average monthly return of the Jensen, Kelly and Pedersen 52-week high factor (prc_highprc_252d) and momentum factor (ret_12_1), equal-weighted, for the United States, the United Kingdom, Germany, Japan and the world outside the US from 1987-01 to 2024-12?" %}

With equal weights the strategy earned about 12% a year in the United Kingdom from 1987 to 2024 and about 11% in Germany, far too much to be chance. Across all markets outside the United States it was about 6% a year. Japan is the exception: there it lost money, and momentum earned nothing either.

**Where momentum worked, the 52-week high worked too, and where momentum failed, so did the 52-week high.** With equal weights the two signals did about equally well or badly in every market, so the market made a far bigger difference than the choice between them.

## Where It Misleads

### January Takes Back the Gains

In most years the strategy turned around in January:

{% capture code_months %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

value = toolkit.performance.get_jkp_factor_returns("prc_highprc_252d", region="usa", weighting="vw_cap")
equal = toolkit.performance.get_jkp_factor_returns("prc_highprc_252d", region="usa", weighting="ew")

# average return per calendar month, January 1927 to December 2024
for factors in (value, equal):
    returns = factors.loc["1927-01":"2024-12", "prc_highprc_252d"]
    print(returns.groupby(returns.index.month).mean().round(4).tolist())
```
{% endcapture %}
{% include ft-chart.html id="wkh-months" src="/assets/data/article-charts.json" label="Average return per calendar month of US shares near their 52-week high minus shares far below it, 1927 to 2024" code=code_months mcp="What was the average return in each calendar month of the Jensen, Kelly and Pedersen 52-week high factor (prc_highprc_252d) for the United States, value-weighted with capped weights and equal-weighted, from 1927-01 to 2024-12?" %}

Weighted by market value, the strategy lost about 2.8% in the average January and lost money in 70 of the 98 Januaries. In the other months it earned about 0.36% a month, a gain too large to be chance. George and Hwang saw the same January loss. Shares far below their high are often sold in December to book a tax loss and bounce back in January, the pattern behind the [January effect](/articles/january-effect). Skipping January looks easy in hindsight, so the full-year result is the fairer test of the idea.

### Small Shares Carry the Paper's Number

The return of about 5% a year in the paper's years comes from giving every share the same weight, so a small company counts as much as a large one. Weighted by market value, as an investor with a large portfolio would hold it, the same strategy earned about half as much, a gain that could simply be chance. Small shares also cost more to trade, and none of the returns here count costs.

### After the Paper Came Out

From 2002, the year after the paper's data ends, to 2024 the strategy earned about 3% a year by market value and about 4.5% equally weighted. Both could simply be chance, so the years after the paper neither confirm the idea nor rule it out.

## What This Means for a Momentum Signal

Momentum is one of the best documented patterns in share prices, and this data agrees: over a century of US shares, and in most other markets, buying the past year's winners and selling its losers earned several percent a year. Nearness to the 52-week high picks out many of the same shares and earned a premium in the same markets. In US data it added nothing beyond momentum, though, and it carried the same crash risk in sharp rebounds, with a January loss on top.

**I would treat nearness to the 52-week high as part of momentum and add it to a model only where it improves on the past year's return.** A share at or near its high is, by that fact alone, no reason to expect it to keep rising or to fall. Next to it I would watch two things: the state of the market, since both strategies lost most when shares rebounded after a deep fall, and the January months.

[^gh]: [Thomas J. George and Chuan-Yang Hwang, The 52-Week High and Momentum Investing, Journal of Finance (2004)](https://doi.org/10.1111/j.1540-6261.2004.00695.x){:target="_blank"}
[^jt]: [Narasimhan Jegadeesh and Sheridan Titman, Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency, Journal of Finance (1993)](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"}

### Data and method

**Source:** the Global Factor Data of Theis Jensen, Bryan Kelly and Lasse Pedersen (jkpfactors.com), monthly factor returns for the 52-week high (`prc_highprc_252d`, from June 1926) and momentum (`ret_12_1`, from January 1927) in the United States, and both from August 1986 and January 1987 for the United Kingdom, Germany, Japan and the world outside the US, all to December 2024, the last month in the files. Their method is described in Jensen, Kelly and Pedersen (2023).

**How the series are built:** each month all shares of a country are sorted into thirds on the signal, with breakpoints from the largest shares (NYSE shares in the United States), and the factor is the return of the top third minus the bottom third over the next month. The 52-week high signal is the price at the end of the month divided by the highest price of the last 252 trading days. Value-weighted factors cap each share's weight at the market value of the 80th percentile of NYSE shares; equal-weighted factors give every share the same weight. Returns outside the United States are in US dollars.

**What I did to it:** average returns per year are twelve times the average monthly return. The value of one dollar compounds the monthly returns. The periods are split at George and Hwang's sample, July 1963 to December 2001. The return of one strategy beyond the other is the constant of a regression of its monthly returns on the other's, times twelve: value-weighted, -0.40% a month for the 52-week high beyond momentum (t-value -3.8) and 0.55% a month for momentum beyond the 52-week high (t-value 5.8), with a correlation of 0.73 between the two. Over the full period the value-weighted 52-week high factor averaged 0.10% a month (t-value 0.6), and 0.25% (t-value 1.9) without 1932, 1933 and 2009. In the paper's years it was 0.44% a month equally weighted (t-value 1.9) and 0.21% by market value (t-value 1.0).

**Limits:** George and Hwang sort into the top and bottom 30% and hold each portfolio for six months, where these factors use thirds and one month, so the numbers are a check on the idea and not a copy of their tables. Their comparison with momentum sorts on both signals at once, which I did not repeat. No trading costs are counted, and they matter most for the equal-weighted portfolios of small shares. The data ends in December 2024.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Jensen, Kelly and Pedersen factors and calculates the [52-week high ratio](/projects/financetoolkit/docs/performance/52-week-high-ratio) for any share. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [momentum and its crashes](/articles/momentum-crash-2009), [the January effect](/articles/january-effect) and [buying at an all-time high](/articles/buying-at-all-time-highs).

**Further reading:** Thomas J. George and Chuan-Yang Hwang, [The 52-Week High and Momentum Investing](https://doi.org/10.1111/j.1540-6261.2004.00695.x){:target="_blank"} (Journal of Finance, 2004). Theis Ingerslev Jensen, Bryan Kelly and Lasse Heje Pedersen, [Is There a Replication Crisis in Finance?](https://doi.org/10.1111/jofi.13249){:target="_blank"} (Journal of Finance, 2023). Narasimhan Jegadeesh and Sheridan Titman, [Returns to Buying Winners and Selling Losers](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (Journal of Finance, 1993).

{% include ft-charts-script.html %}
