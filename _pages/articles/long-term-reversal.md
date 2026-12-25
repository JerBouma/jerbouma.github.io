---
title: "Long-Term Reversal: The Losers' Edge Was Mostly Value"
seo_title: "Long-Term Reversal Tested: De Bondt and Thaler Since 1931"
date: 2035-03-06 15:00:00 +0100
last_modified_at: 2035-03-06
permalink: /articles/long-term-reversal
excerpt: "Buying the US shares that did worst over the past five years and selling the ones that did best earned about 5% a year from 1931 to 1982. Small and cheap shares explain almost all of it, and from 1983 to 2025 it earned about 1% a year."
description: "Long-term reversal (De Bondt and Thaler 1985) tested on US shares from 1931 to 2025 and in three other markets: about 5% a year to 1982, mostly the value effect."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shares that have done badly for years tend to do better in the years after. The question is whether that is a pattern of its own or one that investors already know under another name."
key_points:
  - "From 1931 to 1982, buying the US shares that did worst over the past five years and selling the ones that did best earned about 5% a year before costs, too much to be chance."
  - "Once the extra return of small and cheap shares is taken out, almost nothing of it is left."
  - "From 1983 to 2025 the strategy earned about 1% a year, which could simply be chance, and most of what it made came in January."
cover:
  image: /assets/images/articles/long-term-reversal/cover.jpg
  alt: "Faded wall painting of a woman turning a large spoked wheel, with a crowned emperor holding a sceptre on the left, a young man clinging to the rim and a sad bearded figure resting his head on his hand on the right."
  credit: "Wheel of Fortune, apse painting of the early 13th century in St. Cyriakus, Berghausen, photo by Helge Klaus Rieder, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Berghausen_St._Cyriakus_RadDerFortuna_mit_Kaisern.jpg"
  position: "50% 25%"
  creator: "Helge Klaus Rieder"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1985 Werner De Bondt and Richard Thaler took the 35 shares on the New York Stock Exchange that had done worst over three years and the 35 that had done best, and followed both for the next three years. The losers beat the winners by about 25% over those three years, and most of the gap came in January.[^dbt]

Did past losers keep beating past winners? From 1931 to 1982 a strategy that bought the US shares with the worst returns over the past five years and sold the ones with the best earned about 5% a year, too much to be chance. Almost all of that is what small and cheap shares earned anyway, and from 1983 to 2025 the strategy made about 1% a year, little enough to be chance.

The test compares shares with each other, so it says nothing about buying a whole market after a fall, and it does not say that value investing failed. It also sits next to [momentum](/articles/momentum-crash-2009): over one year, winners tend to keep winning, and only over several years does the pattern turn around. I use Kenneth French's long-term reversal factor for US shares from 1931 to 2025, and the factors of Theis Jensen, Bryan Kelly and Lasse Pedersen for Britain, Germany and Japan from 1991.

## Past Losers Beat Past Winners Until the Early 1980s

Each month the strategy sorts US shares on their return from five years back to one year back. It leaves out the most recent year because over that horizon momentum works the other way. It buys the worst 30% and sells the best 30%, with larger companies counting for more than small ones. De Bondt and Thaler's explanation was psychological: "most people tend to 'overreact' to unexpected and dramatic news events", so a share that disappointed for years ends up too cheap and a share that kept surprising ends up too dear.

Up to 1982, the end of their data, the strategy earned far more than it did afterwards:

{% capture code_periods %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# losers minus winners on the return from 60 to 13 months back, US shares (Kenneth French)
reversal = toolkit.performance.get_factor_returns("LT_Rev", period="monthly")
reversal = reversal.loc[:"2025-12", "LT_Rev"]

# average return per year in and after De Bondt and Thaler's sample, without the 1930s, and per decade
periods = {"1931-1982": ("1931-01", "1982-12"), "1983-2025": ("1983-01", "2025-12"), "1940-1982": ("1940-01", "1982-12")}
for name, (start, end) in periods.items():
    print(name, round(reversal.loc[start:end].mean() * 12, 4))
print((reversal.groupby(reversal.index.year // 10 * 10).mean() * 12).round(4))
```
{% endcapture %}
{% include ft-chart.html id="ltr-periods" src="/assets/data/article-charts.json" label="Average return per year of US shares that did worst over the past five years minus the ones that did best, per period and per decade, 1931 to 2025" code=code_periods mcp="What was the average monthly return of Kenneth French's long-term reversal factor (LT_Rev) for the United States from 1931-01 to 1982-12, from 1983-01 to 2025-12 and from 1940-01 to 1982-12, and per decade?" %}

**The return fell from about 5% a year to about 1%.** The later figure could simply be chance. The fall itself is large, but the decades swing so much, with a loss in the 1950s, that the data can't say for certain the pattern weakened. The best decade was the 1930s, when the Great Depression first crushed share prices and then let the hardest hit recover most. Without it the strategy still earned close to 4% a year from 1940 to 1982, which is too much to be chance.

## The Gains Lasted Until 2004

A dollar put into the strategy at the start of 1931 had grown, before costs, to about $10 by the end of 1982:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# the reversal factor and the value factor (Kenneth French)
factors = toolkit.performance.get_factor_returns(["LT_Rev", "HML"], period="monthly")
factors = factors.loc["1931-01":"2025-12"]

# value of one dollar at each month-end, from January 1931
growth = (1 + factors).cumprod()
print(growth.loc[["1982-12", "2004-01", "2025-12"]].round(2))

# change from the reversal's peak in January 2004 to December 2025
print((growth.loc["2025-12"] / growth.loc["2004-01"] - 1).round(3))
```
{% endcapture %}
{% include ft-chart.html id="ltr-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the long-term reversal strategy in US shares, 1931 to 2025" code=code_growth mcp="What was the value of one dollar invested in Kenneth French's long-term reversal factor (LT_Rev) and in the value factor (HML) for the United States at each month-end from 1931-01 to 2025-12?" %}

The paper did not stop the strategy at once. Over the next two decades the dollar doubled again, to about $21 at the start of 2004. From then to the end of 2025 it lost about two fifths of its value, in the years when cheap shares went through their own [long drought](/articles/value-premium-drawdown). The value factor, cheap shares minus expensive ones, lost about a fifth over the same months.

The split at 2004 is picked with hindsight, because it is where the line peaked. The split at the end of 1982 is the fair one, as it is where De Bondt and Thaler's data stopped, and it gives the 5% and 1% of the first section.

## Small and Cheap Shares Explain the Losers' Edge

Shares that fell for years usually end up small and cheap against the value of the company's assets on its books, and small and cheap shares earned more on average over the century. In 1996 Eugene Fama and Kenneth French found that the long-term reversal, like most other patterns of its kind, "largely disappears" once a model takes the returns of small and of cheap shares into account.[^ff]

Once the market, small shares and cheap shares are taken out, nothing is left of the strategy's return:

{% capture code_value %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# the reversal factor and the three Fama-French factors (Kenneth French)
factors = toolkit.performance.get_factor_returns(["LT_Rev", "Mkt-RF", "SMB", "HML"], period="monthly")
factors = factors.loc[:"2025-12"].dropna()

# average return per year beyond the market, and beyond the market, size and value, per period
for start, end in [("1931-01", "1982-12"), ("1983-01", "2025-12")]:
    period = factors.loc[start:end]
    market = sm.OLS(period["LT_Rev"], sm.add_constant(period["Mkt-RF"])).fit()
    three = sm.OLS(period["LT_Rev"], sm.add_constant(period[["Mkt-RF", "SMB", "HML"]])).fit()
    print(start, end, round(period["LT_Rev"].mean() * 12, 4), round(market.params["const"] * 12, 4), round(three.params["const"] * 12, 4))
    print(three.params.round(2).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="ltr-value" src="/assets/data/article-charts.json" label="Average return per year of the long-term reversal strategy in US shares, beyond the market and beyond the market, size and value, 1931 to 1982 and 1983 to 2025" code=code_value mcp="What is the alpha of Kenneth French's long-term reversal factor (LT_Rev) for the United States against the market factor (Mkt-RF) alone, and against the Fama-French three factors (Mkt-RF, SMB, HML), from 1931-01 to 1982-12 and from 1983-01 to 2025-12?" %}

Before 1983 the strategy earned close to 4% a year beyond what the stock market's own moves explain. With small and cheap shares taken out as well, that drops to about zero. After 1983 there was little to explain in the first place: less than 1% a year beyond the market, which could be chance.

**Past losers earned more mainly because they were small, cheap shares.** Whether that is overreaction, as De Bondt and Thaler thought, or a reward for holding riskier companies, as Fama and French argued, is the same open question as for the value premium, and this data can't settle it.

## Other Markets Showed Little From 1991

In Britain, Germany and Japan the strategy did about as little from 1991 to 2025 as it did in the United States:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

# losers minus winners on the return from 60 to 12 months back, value-weighted with capped weights, in US dollars
for region in ["usa", "gbr", "deu", "jpn"]:
    reversal = toolkit.performance.get_jkp_factor_returns("ret_60_12", region=region, weighting="vw_cap")
    print(region, round(reversal.loc["1991-01":"2025-12", "ret_60_12"].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="ltr-markets" src="/assets/data/article-charts.json" label="Average return per year of past losers minus past winners in the US, the UK, Germany and Japan, 1991 to 2025" code=code_markets mcp="What was the average monthly return of the Jensen, Kelly and Pedersen long-term reversal factor (ret_60_12), value-weighted with capped weights, for the United States, the United Kingdom, Germany and Japan from 1991-01 to 2025-12?" %}

Japan had the largest return, about 3% a year, and Germany lost a little. **In none of the four countries was the return from 1991 to 2025 large enough to rule out chance.** The same check with this data for the United States before 1983 gives about 4% a year, close to Ken French's factor, so the weak result after 1991 is not down to how the factor is built.

## Where It Misleads

### January Did Most of the Work

The strategy made much of its return in one month of the year:

{% capture code_months %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

reversal = toolkit.performance.get_factor_returns("LT_Rev", period="monthly")
reversal = reversal.loc[:"2025-12", "LT_Rev"]

# average return per calendar month before and after 1983
for start, end in [("1931-01", "1982-12"), ("1983-01", "2025-12")]:
    returns = reversal.loc[start:end]
    print(start, end, returns.groupby(returns.index.month).mean().round(4).tolist())

# the lowest minus the highest tenth on the return from 60 to 13 months back, every share weighted equally
deciles = toolkit.performance.get_fama_and_french_portfolios("prior_60_13_deciles", weighting="equal", period="monthly")
extremes = deciles.loc[:"2025-12", "Lo PRIOR"] - deciles.loc[:"2025-12", "Hi PRIOR"]
for start, end in [("1931-01", "1982-12"), ("1983-01", "2025-12")]:
    print(start, end, round(extremes.loc[start:end].mean() * 12, 4))
```
{% endcapture %}
{% include ft-chart.html id="ltr-months" src="/assets/data/article-charts.json" label="Average return per calendar month of the long-term reversal strategy in US shares, 1931 to 1982 and 1983 to 2025" code=code_months mcp="What was the average return in each calendar month of Kenneth French's long-term reversal factor (LT_Rev) for the United States from 1931-01 to 1982-12 and from 1983-01 to 2025-12?" %}

Before 1983 the average January brought about 3.5%, and the eleven other months together about 2%, an amount that could be chance. De Bondt and Thaler already saw this in their own portfolios. After 1983 January still brought about 1% and the rest of the year nothing. Shares that fell are often sold in December to book a tax loss and bought back in January, which is also behind the [January effect](/articles/january-effect). A long-term reversal backtest that looks good over the whole year is to a large extent a January trade.

### Equal Weights Make It Look Far Larger

De Bondt and Thaler weighted every share equally. When the tiniest companies count as much as the largest and only the worst and best tenth of shares are kept, the strategy earned about 18% a year before 1983, against about 10% with the same tenths weighted by market value. After 1983 the equal-weighted version still earned about 4% a year, but that is mostly small, thinly traded shares, and it could also be chance. Much of the classic result sat in shares that few investors could buy in size.

## What This Means for a Contrarian Signal

US shares that did worst over five years beat the ones that did best by about 5% a year from 1931 to 1982, and that was a real pattern. From 1983 to 2025 it was smaller, about 1% a year, and outside the United States it was no stronger. In both periods it stayed close to what small and cheap shares earned anyway.

**I would treat a long-term reversal signal as a value and size tilt in another form.** A portfolio that already leans towards cheap shares holds most of it, and adding the signal on top doubles that bet, including its long losing stretches. Next to that, anyone offering a contrarian strategy built on past returns would want its record measured against the market, small shares and cheap shares, with January looked at on its own and the weights the fund can really trade.

[^dbt]: [Werner F. M. De Bondt and Richard Thaler, Does the Stock Market Overreact?, Journal of Finance (1985)](https://doi.org/10.1111/j.1540-6261.1985.tb05004.x){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, Multifactor Explanations of Asset Pricing Anomalies, Journal of Finance (1996)](https://doi.org/10.1111/j.1540-6261.1996.tb05202.x){:target="_blank"}

### Data and method

**Source:** Kenneth R. French's data library, the long-term reversal factor (LT_Rev), the ten portfolios formed on the prior (13-60) return and the three Fama-French factors (Mkt-RF, SMB, HML), monthly from January 1931 to December 2025. For the United Kingdom, Germany and Japan, and as a check on the US, the Global Factor Data of Theis Jensen, Bryan Kelly and Lasse Pedersen (jkpfactors.com), the factor on the return from 60 to 12 months back (`ret_60_12`), from January 1991 for the three countries and from 1931 for the US, to December 2025.

**How the series are built:** each month Ken French splits US shares (NYSE, AMEX and NASDAQ) at the median NYSE market value into small and big, and at the 30th and 70th NYSE percentiles of the return from 60 to 13 months back into losers, middle and winners. The factor is the average of the small and big losers minus the average of the small and big winners, value-weighted and re-sorted every month. The Jensen, Kelly and Pedersen factors sort into thirds, with breakpoints from the shares above the 20th NYSE percentile, weight by market value capped at the 80th NYSE percentile and are in US dollars.

**What I did to it:** average returns per year are twelve times the average monthly return. The periods are split at the end of De Bondt and Thaler's data, December 1982. LT_Rev earned 5.38% a year from 1931 to 1982 (t-value 2.8) and 0.87% from 1983 to 2025 (t-value 0.6); the gap between them has a t-value of 1.9. From 1940 to 1982 it earned 3.69% (t-value 2.7), from 1983 to 2003 3.76% (t-value 2.1) and from 2004 to 2025 -1.88% (t-value -0.9). The return beyond the factors is the constant of a regression on Mkt-RF, and on Mkt-RF, SMB and HML: 3.6% (t-value 2.0) and 0.2% (t-value 0.2) a year from 1931 to 1982, with a value loading of 0.71 and a size loading of 0.29; 0.6% (t-value 0.4) and -0.6% (t-value -0.5) from 1983 to 2025. The equal-weighted lowest minus highest tenth earned 17.7% a year from 1931 to 1982 (t-value 4.1) and 4.2% from 1983 to 2025 (t-value 1.6); the value-weighted tenths 10.0% (t-value 2.9) and -0.9% (t-value -0.3).

**Limits:** De Bondt and Thaler ranked NYSE shares on 36 months of returns above the market, held the 35 most extreme shares on each side for three years with equal weights and formed new portfolios every three years from December 1932 to December 1977. The monthly factor here sorts on a different window, weights by value and re-sorts every month, so it is a check on their idea and not a copy of their tables. No trading costs are counted.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's factors and portfolios and the Jensen, Kelly and Pedersen factors. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [short-term reversal](/articles/short-term-reversal), [momentum and its crashes](/articles/momentum-crash-2009) and [the value premium and its drought](/articles/value-premium-drawdown).

**Further reading:** Werner F. M. De Bondt and Richard Thaler, [Does the Stock Market Overreact?](https://doi.org/10.1111/j.1540-6261.1985.tb05004.x){:target="_blank"} (Journal of Finance, 1985). Eugene F. Fama and Kenneth R. French, [Multifactor Explanations of Asset Pricing Anomalies](https://doi.org/10.1111/j.1540-6261.1996.tb05202.x){:target="_blank"} (Journal of Finance, 1996). Narasimhan Jegadeesh and Sheridan Titman, [Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"} (Journal of Finance, 1993).

{% include ft-charts-script.html %}
