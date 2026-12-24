---
title: "Short-Term Reversal: Most of the Gain Came Before 1988"
seo_title: "Short-Term Reversal Tested: Jegadeesh's Effect Since 1926"
date: 2035-02-20 15:00:00 +0100
last_modified_at: 2035-02-20
permalink: /articles/short-term-reversal
excerpt: "Weighted by market value, buying last month's losing US shares and selling last month's winners earned about 12% a year from 1934 to 1987. From 1988 to 2025 it earned about 2%, which could simply be chance."
description: "Short-term reversal (Jegadeesh 1990) tested on US shares from 1926 to 2025, in small and large firms, four countries and after costs: strong to 1987, weak after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A share that fell hard last month tended to win some of it back the month after. That pattern made a large paper return for decades, and most of it was made before anyone wrote about it."
key_points:
  - "From 1934 to 1987, the years Jegadeesh studied, buying last month's losing US shares and selling last month's winners earned about 12% a year before costs."
  - "Weighted by market value, the same strategy earned about 2% a year from 1988 to 2025, which could simply be chance, and its slight link to the stock market explains all of it."
  - "What was left came in January and in small shares, and trading every month at a cost of more than 0.04% per trade was enough to wipe out the return after 1988."
cover:
  image: /assets/images/articles/short-term-reversal/cover.jpg
  alt: "Black-and-white wood engraving of children on the shore at Gloucester, with boys on a long seesaw plank, one end high on a rock and the other low near the water, and three girls in front."
  credit: "Seesaw, Gloucester, Massachusetts, Winslow Homer, Harper's Weekly, 12 September 1874, Cooper Hewitt, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Print,_Seesaw_-_Gloucester,_Massachusetts,_from_Harper%27s_Weekly,_September_12,_1874,_p._757.,_September_12,_1874_(CH_18389819).jpg"
  position: "50% 35%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1990 Narasimhan Jegadeesh showed that a US share's return in one month tends to point the other way in the next. In his sample from 1934 to 1987 that link was far too strong to be chance, so shares that fell most in one month tended to beat the shares that rose most in the month after.[^jeg]

Did that reversal last? In his own years it was very strong: a strategy that bought last month's losers and sold last month's winners, weighted by market value, earned about 12% a year. From 1988 to 2025 it earned about 2% a year, a return that could simply be chance, and what was left came in January and in small shares that cost a lot to trade.

This compares shares with each other over a single month, so it says nothing about buying a whole market after a fall. It also fits with [momentum](/articles/momentum-crash-2009), the finding that the past year's winners keep winning, because momentum leaves out the latest month for exactly this reason. I use Kenneth French's reversal factor for US shares from 1926 to 2025, and the factors of Theis Jensen, Bryan Kelly and Lasse Pedersen for Britain, Germany and Japan from 1987.

## Last Month's Losers Won for Half a Century

The strategy sorts US shares each month on their return over that month. It buys the worst 30% and sells the best 30%, and holds both for one month before sorting again. The usual explanation is liquidity: a share that many investors sell at once is pushed below its value, and it recovers once the selling stops. In the same year Bruce Lehmann found reversals in weekly returns too.[^leh]

In every decade Jegadeesh studied the strategy made money, and in the decades after him far less:

{% capture code_periods %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# last month's losers minus last month's winners, US shares (Kenneth French)
reversal = toolkit.performance.get_factor_returns("ST_Rev", period="monthly")
reversal = reversal.loc[:"2025-12", "ST_Rev"]

# average return per year before, during and after Jegadeesh's sample, and per decade
periods = {"1926-1933": ("1926-02", "1933-12"), "1934-1987": ("1934-01", "1987-12"), "1988-2025": ("1988-01", "2025-12")}
for name, (start, end) in periods.items():
    print(name, round(reversal.loc[start:end].mean() * 12, 4))
print((reversal.groupby(reversal.index.year // 10 * 10).mean() * 12).round(4))
```
{% endcapture %}
{% include ft-chart.html id="str-periods" src="/assets/data/article-charts.json" label="Average return per year of last month's losing US shares minus last month's winners, per period and per decade, 1926 to 2025" code=code_periods mcp="What was the average monthly return of Kenneth French's short-term reversal factor (ST_Rev) for the United States from 1926-02 to 1933-12, from 1934-01 to 1987-12 and from 1988-01 to 2025-12, and per decade?" %}

From 1934 to 1987 the strategy earned about 12% a year. From 1988 to 2025 it earned about 2%, and the gap between the two periods is far too large to be chance. **The return shrank by five sixths after the years in which it was found.** The decline had started before the paper: the 1980s were already the weakest decade since the late 1920s, and the 1990s were weaker still. The data shows the timing, not whether investors who read the paper caused it.

## A Dollar Grew to About $600 by 1987, Then Hardly Grew

A dollar put into the strategy in early 1926 would have grown, before costs, to about $600 by the end of 1987:

{% capture code_growth %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# the reversal factor and the market's return above Treasury bills (Kenneth French)
factors = toolkit.performance.get_factor_returns(["ST_Rev", "Mkt-RF"], period="monthly")
factors = factors.loc[:"2025-12"]

# value of one dollar at each month-end, from February 1926
growth = (1 + factors["ST_Rev"].dropna()).cumprod()
print(growth.loc[["1987-12", "2020-01", "2025-12"]].round(0))

# average return per year beyond what the market's moves explain, per period
for start, end in [("1926-02", "1933-12"), ("1934-01", "1987-12"), ("1988-01", "2025-12")]:
    period = factors.loc[start:end].dropna()
    model = sm.OLS(period["ST_Rev"], sm.add_constant(period["Mkt-RF"])).fit()
    print(start, end, round(model.params["const"] * 12, 4), round(model.params["Mkt-RF"], 2))
```
{% endcapture %}
{% include ft-chart.html id="str-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the short-term reversal strategy in US shares, 1926 to 2025, and its return beyond the market per period" code=code_growth mcp="What was the value of one dollar invested in Kenneth French's short-term reversal factor (ST_Rev) for the United States at each month-end from 1926-02 to 2025-12, and what is its alpha and beta against the market factor (Mkt-RF) from 1934-01 to 1987-12 and from 1988-01 to 2025-12?" %}

Over the next 38 years it reached a peak of about $1,450 in January 2020 and then lost about a third, with the worst stretch in 2024 and 2025. In all, the dollar of 1987 grew by about 60% in 38 years.

What remained after 1988 came from the market. Last month's losers tend to be a little more sensitive to the market than last month's winners, so the strategy rises a little when the market rises, about a quarter of the market's move. **With the market's moves taken out, the strategy earned nothing from 1988 to 2025.** Before 1988 the same correction left about 10% a year, which is why Jegadeesh's result stood out.

## Small Shares Carried the Effect

The reversal was always much stronger in small companies than in large ones:

{% capture code_size %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# six US portfolios on size and last month's return, value-weighted (Kenneth French)
portfolios = toolkit.performance.get_fama_and_french_portfolios("size_short_term_reversal", weighting="value", period="monthly")
portfolios = portfolios.loc[:"2025-12"]

# last month's losers minus winners among small and among large companies
small = portfolios["SMALL LoPRIOR"] - portfolios["SMALL HiPRIOR"]
large = portfolios["BIG LoPRIOR"] - portfolios["BIG HiPRIOR"]
for start, end in [("1934-01", "1987-12"), ("1988-01", "2025-12")]:
    print(start, end, round(small.loc[start:end].mean() * 12, 4), round(large.loc[start:end].mean() * 12, 4))

# the lowest minus the highest tenth on last month's return, every share weighted equally
deciles = toolkit.performance.get_fama_and_french_portfolios("prior_1_0_deciles", weighting="equal", period="monthly")
extremes = deciles.loc[:"2025-12", "Lo PRIOR"] - deciles.loc[:"2025-12", "Hi PRIOR"]
for start, end in [("1934-01", "1987-12"), ("1988-01", "2025-12")]:
    print(start, end, round(extremes.loc[start:end].mean(), 4))
```
{% endcapture %}
{% include ft-chart.html id="str-size" src="/assets/data/article-charts.json" label="Average return per year of last month's losers minus winners among small and among large US companies, 1934 to 1987 and 1988 to 2025" code=code_size mcp="What was the average monthly return of last month's losers minus last month's winners among small and among big US companies, from Kenneth French's six portfolios formed on size and short-term reversal (value-weighted), and of the equal-weighted lowest minus highest decile of the 10 portfolios formed on the prior month's return, from 1934-01 to 1987-12 and from 1988-01 to 2025-12?" %}

Among small companies, those below the median size on the New York Stock Exchange, the strategy earned about 16% a year in Jegadeesh's years. Among large companies it earned about 7%. After 1988 they fell to about 3% and 1% a year, close enough to zero to be chance.

**The reversal was strongest in the shares whose prices were easiest to push around**, which fits the liquidity explanation. When every share counts equally, so that the tiniest companies weigh as much as the largest, and only the worst and best tenth of shares are kept, the reversal is much larger and did not go away: about 32% a year in Jegadeesh's years and still about 13% a year from 1988 to 2025, far too much to be chance. But that is a portfolio of very small shares bought and sold every month, and Doron Avramov, Tarun Chordia and Amit Goyal found that the largest reversals sit in exactly the shares that are most expensive to trade.[^acg]

## Japan Kept Some of It, Britain and Germany Did Not

In other markets the strategy, weighted by market value, gave a mixed picture from 1987 to 2025:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# last month's losers minus winners in four countries, value-weighted with capped weights, in US dollars
for region in ["usa", "gbr", "deu", "jpn"]:
    reversal = toolkit.performance.get_jkp_factor_returns("ret_1_0", region=region, weighting="vw_cap")
    for start, end in [("1987-01", "2025-12"), ("2010-01", "2025-12")]:
        print(region, start, end, round(reversal.loc[start:end, "ret_1_0"].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="str-markets" src="/assets/data/article-charts.json" label="Average return per year of last month's losers minus last month's winners in the US, the UK, Germany and Japan, 1987 to 2025 and 2010 to 2025" code=code_markets mcp="What was the average monthly return of the Jensen, Kelly and Pedersen short-term reversal factor (ret_1_0), value-weighted with capped weights, for the United States, the United Kingdom, Germany and Japan from 1987-01 to 2025-12 and from 2010-01 to 2025-12?" %}

Japan is the one market where the strategy earned a clear return over the whole period, about 6% a year. In Britain and Germany there was little or no reversal, and in the United States about 2%. From 2010 to 2025 even Japan was down to about 2% a year, which could be chance.

**Weighted by market value, none of the four markets outside Japan showed a reversal worth the name.** In none of the four did the strategy keep the size it had in the United States before 1988.

## Where It Misleads

### January Did All the Work After 1988

In the decades after Jegadeesh's paper the strategy made its whole return in one month of the year:

{% capture code_months %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

reversal = toolkit.performance.get_factor_returns("ST_Rev", period="monthly")
reversal = reversal.loc[:"2025-12", "ST_Rev"]

# average return per calendar month before and after 1988
for start, end in [("1927-01", "1987-12"), ("1988-01", "2025-12")]:
    returns = reversal.loc[start:end]
    print(start, end, returns.groupby(returns.index.month).mean().round(4).tolist())

# cost per trade at which the strategy breaks even, if both sides are replaced in full every month
for start, end in [("1934-01", "1987-12"), ("1988-01", "2025-12")]:
    print(start, end, round(reversal.loc[start:end].mean() / 4, 5))
```
{% endcapture %}
{% include ft-chart.html id="str-months" src="/assets/data/article-charts.json" label="Average return per calendar month of last month's losing US shares minus last month's winners, 1927 to 1987 and 1988 to 2025" code=code_months mcp="What was the average return in each calendar month of Kenneth French's short-term reversal factor (ST_Rev) for the United States from 1927-01 to 1987-12 and from 1988-01 to 2025-12?" %}

From 1988 to 2025 the strategy earned about 2.3% in the average January and nothing in the other eleven months. Before 1988 it also did best in January, but it earned money in the rest of the year as well. Shares that fell in December are often sold to book a tax loss and bought back in January, the mechanism behind the [January effect](/articles/january-effect). My reading is that the return after 1988 is mostly that, and a backtest that looks good over the full year may in fact be a January trade.

### Trading Costs Take What Is Left

The strategy replaces most of its holdings every month, because last month's return says little about which shares will be among the losers or winners next month. If both sides are replaced in full, each dollar of the strategy trades four times a month: selling the old losers, buying the new ones, and the same on the side of the winners. From 1934 to 1987 the strategy broke even at a cost of about 0.24% per trade. From 1988 to 2025 a cost of 0.04% per trade, a few basis points, was enough to wipe out the return.

That is my estimate with a simple assumption, and the real turnover is somewhat lower. Even with half the trading the margin is only about 0.08% per trade, and the shares where the reversal was largest are the ones with the highest trading and market impact costs. Lehmann thought his weekly reversal survived plausible costs, while Avramov, Chordia and Goyal concluded that the profits were smaller than the likely costs. The data after 1988 leaves little room for the first view.

## What This Means for a Trading Signal

Shares that have been sold hard often win some of it back, and over a century of US data that pattern is too strong to be chance. Until the late 1980s it made a very large paper return. From 1988 to 2025 it earned about 2% a year before costs, no more than its slight link to the market explains, and all of it in January.

**I would expect little from the reversal in shares weighted by market value, and treat the larger reversal of the smallest shares as a return that trading costs mostly take.** Next to that, the reversal is the reason momentum strategies skip the latest month: without the skip they would buy last month's winners just before those tend to give some of it back. A professional using reversal itself would want the return net of realistic costs, outside January and in the shares the portfolio can trade, and would watch the strategy's return beyond the market, which was zero over the 38 years from 1988.

[^jeg]: [Narasimhan Jegadeesh, Evidence of Predictable Behavior of Security Returns, Journal of Finance (1990)](https://doi.org/10.1111/j.1540-6261.1990.tb05110.x){:target="_blank"}
[^leh]: [Bruce N. Lehmann, Fads, Martingales, and Market Efficiency, Quarterly Journal of Economics (1990)](https://doi.org/10.2307/2937816){:target="_blank"}
[^acg]: [Doron Avramov, Tarun Chordia and Amit Goyal, Liquidity and Autocorrelations in Individual Stock Returns (SSRN working paper; Journal of Finance, 2006)](https://doi.org/10.2139/ssrn.555968){:target="_blank"}

### Data and method

**Source:** Kenneth R. French's data library, the short-term reversal factor (ST_Rev), the six portfolios formed on size and the prior month's return and the ten portfolios formed on the prior month's return, monthly from February 1926 to December 2025, and the market factor (Mkt-RF) from July 1926. For the United Kingdom, Germany and Japan, and as a check on the US, the Global Factor Data of Theis Jensen, Bryan Kelly and Lasse Pedersen (jkpfactors.com), the factor on the past month's return (`ret_1_0`), from February 1986 to December 2025.

**How the series are built:** each month Ken French splits US shares (NYSE, AMEX and NASDAQ) at the median NYSE market value into small and big, and at the 30th and 70th NYSE percentiles of the past month's return into losers, middle and winners. The factor is the average of the small and big losers minus the average of the small and big winners, value-weighted and held for one month. The Jensen, Kelly and Pedersen factors sort into thirds, with breakpoints from the shares above the 20th NYSE percentile, weight by market value capped at the 80th NYSE percentile and are in US dollars.

**What I did to it:** average returns per year are twelve times the average monthly return. The periods are split at Jegadeesh's sample, January 1934 to December 1987. The ST_Rev factor earned 0.96% a month from 1934 to 1987 (t-value 8.4) and 0.16% from 1988 to 2025 (t-value 1.0), and the gap between them has a t-value of 4.0. The return beyond the market is the constant of a regression of the factor on Mkt-RF: 10.0% a year before 1988 (t-value 7.6) and -0.4% after (t-value -0.2), with a beta of 0.26 after 1988. The break-even cost is the average monthly return divided by four, which assumes that both sides of the portfolio are replaced in full every month.

**Limits:** Jegadeesh sorted shares on a forecast from several past months and measured abnormal returns between the extreme tenths, so the factor here is a check on his idea and not a copy of his tables. Equal-weighted with all shares, the lowest minus highest tenth on last month's return alone earned 2.71% a month from 1934 to 1987 (his forecast-based figure was 2.49%) and 1.10% a month from 1988 to 2025 (t-value 3.9). No trading costs are counted in any chart, and the turnover behind the break-even cost is an assumption, not a measurement.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's factors and portfolios and the Jensen, Kelly and Pedersen factors. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [momentum and its crashes](/articles/momentum-crash-2009), [the January effect](/articles/january-effect) and [the 52-week high](/articles/52-week-high-momentum).

**Further reading:** Narasimhan Jegadeesh, [Evidence of Predictable Behavior of Security Returns](https://doi.org/10.1111/j.1540-6261.1990.tb05110.x){:target="_blank"} (Journal of Finance, 1990). Bruce N. Lehmann, [Fads, Martingales, and Market Efficiency](https://doi.org/10.2307/2937816){:target="_blank"} (Quarterly Journal of Economics, 1990). Doron Avramov, Tarun Chordia and Amit Goyal, [Liquidity and Autocorrelations in Individual Stock Returns](https://doi.org/10.2139/ssrn.555968){:target="_blank"} (Journal of Finance, 2006).

{% include ft-charts-script.html %}
