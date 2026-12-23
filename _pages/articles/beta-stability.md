---
title: "How Stable Is a Stock's Beta? Blume's Rule Tested"
seo_title: "Beta Stability: How Much a Stock's Beta Changes Over Time"
date: 2034-05-09 15:00:00 +0200
last_modified_at: 2034-05-09
permalink: /articles/beta-stability
excerpt: "A stock's beta changes, and partly in a predictable direction. From 1991 to 2025 the five-year betas of 111 large US companies lost about a quarter of their distance to the average every five years, and US industries about a third since 1931, close to Marshall Blume's rule of 1971."
description: "Beta stability tested: five-year betas of 111 S&P 500 companies (1991-2025) and 49 US industries (1931-2025) lost a quarter to a third of their gap to the average."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Beta goes into almost every cost of equity and hedge ratio, but it is measured on the past. Marshall Blume found in 1971 that betas measured in one period come out less extreme in the next. I checked how far they moved over 95 years of data."
key_points:
  - "From 1991 to 2025 the five-year beta of 111 large US companies lost about a quarter of its distance to the average in the next five years, a little less than the third that Blume's rule takes off."
  - "Kenneth French's 49 US industries lost about a third from 1931 to 2025, a little less in the decades before Blume's paper than in those after it."
  - "Measured on 60 monthly returns instead of daily returns, about half of the gap closed, largely because fewer returns measure a beta less precisely."
cover:
  image: /assets/images/articles/beta-stability/cover.jpg
  alt: "Photograph of the brass bob of a Foucault pendulum hanging just above a dark dial with gold lines and a compass rose, on the marble floor of Saint Isaac's Cathedral in Leningrad in 1984."
  credit: "Foucault pendulum in Saint Isaac's Cathedral, Leningrad, Manfred Schröter, September 1984, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Saint_Isaac%27s_Cathedral_-_Foucault_pendulum_in_1984.jpg"
  position: "50% 30%"
  creator: "Manfred Schröter"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the five years to December 1995, Walmart's shares moved about 1.4% for every 1% move in the S&P 500. In the five years to December 2025 they moved less than half a percent. That ratio is the share's beta, and it fell to a third of its earlier value while Walmart stayed one of the largest companies in the index.

How stable is a stock's beta? It changes a lot, and partly in a direction you can predict. In 1971 Marshall Blume found that betas measured in one period come out closer to the average in the next. From 1991 to 2025 the five-year betas of 111 large US companies lost about a quarter of their distance to the average every five years, and US industries about a third from 1931 onwards, close to the third that Blume's rule of thumb takes off.

That matters because beta goes into the cost of equity of nearly every valuation and into the hedge ratio of many portfolios, while it is always measured on returns that have already happened. A measured beta does say a lot: as a guide to the next five years, it was far better than assuming a beta of 1 for every share. I use the daily returns of the 111 companies that were in the S&P 500 at the end of 1990 and were not removed from it before 2026, and Kenneth French's 49 US industry portfolios from 1931 to 2025. This tests how beta changes over time, not whether a high beta earns a higher return, which is the subject of the [CAPM test](/articles/capm-beta-test).

## Extreme Betas Came Back Towards the Average

Blume, at the Wharton School, measured the betas of portfolios of US shares in one period and again in the period after, in the Journal of Finance in March 1971.[^blume] The portfolios with the highest betas came out lower the second time and those with the lowest came out higher, both closer to 1, the beta of the market itself. He used that drift to correct the measured betas and found that the corrected ones forecast the next period better, for single shares and for portfolios. The rule many data providers apply follows from it: two thirds of the measured beta plus one third of 1.

To see whether the drift held later, I sorted the companies every five years into five groups on their beta over the five years before and measured each group again over the five years after:

{% capture code_sort %}
```python
# pip install financetoolkit
import numpy as np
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

# five-year betas (1,260 daily returns) at the end of 1995, 2000, ..., 2025
betas = toolkit.performance.get_beta(period="daily", rolling=1260)[tickers]
betas.index = betas.index.to_timestamp()
windows = betas.groupby(betas.index.year).tail(1)
windows.index = windows.index.year
windows = windows.loc[range(1995, 2026, 5)]

# five groups on the beta of one window, measured again in the next
rows = []
for start, end in zip(windows.index[:-1], windows.index[1:]):
    pair = pd.DataFrame({"before": windows.loc[start], "after": windows.loc[end]}).dropna()
    pair["group"] = pd.qcut(pair["before"].rank(method="first"), 5, labels=False)
    # the distance of each beta from the average of its own window
    pair["gap_before"] = pair["before"] - pair["before"].mean()
    pair["gap_after"] = pair["after"] - pair["after"].mean()
    rows.append(pair)
pairs = pd.concat(rows)
print(pairs.groupby("group")[["before", "after"]].mean())

# the share of the gap to the average closed five years later
slope = (pairs["gap_before"] * pairs["gap_after"]).sum() / (pairs["gap_before"] ** 2).sum()
print("shares", 1 - slope)

# Kenneth French's 49 industries above the Treasury bill, against the market above the bill
french = Toolkit(["SPY"], benchmark_ticker=None)
industries = french.performance.get_fama_and_french_portfolios("industries_49").loc[:"2025-12-31"]
factors = french.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
excess = industries.mask(industries <= -0.99).sub(factors["RF"], axis=0)

industry_windows = {}
for end in range(1935, 2026, 5):
    x = excess.loc[f"{end - 4}-01-01":f"{end}-12-31"]
    market = factors["Mkt-RF"].loc[x.index]
    industry_windows[end] = x.apply(lambda s: s.cov(market) / market.var() if s.notna().mean() > 0.99 else None)
industry_windows = pd.DataFrame(industry_windows).T

gaps = industry_windows.sub(industry_windows.mean(axis=1), axis=0)
before, after = gaps.iloc[:-1].to_numpy(), gaps.iloc[1:].to_numpy()
both = ~(np.isnan(before) | np.isnan(after))
print("industries", 1 - (before[both] * after[both]).sum() / (before[both] ** 2).sum())
```
{% endcapture %}
{% include ft-chart.html id="bst-sort" src="/assets/data/article-charts.json" label="Average five-year beta of five groups of S&P 500 shares and of US industries, in the five years they were sorted on and in the next five years" code=code_sort mcp="What was the beta of Walmart, Oracle and Exxon Mobil against the S&P 500 index (^GSPC) over the 1,260 trading days up to the last trading day of each year from 1995 to 2025, from daily returns?" %}

**A beta lost between a quarter and a third of its distance to the average over the next five years, about what Blume's rule takes off.** For the shares the group with the highest betas came down from 1.31 to 1.15, and for the industries the highest group came down and the lowest went up by about as much. Measured from the average of each five years, the shares lost about a quarter of their distance to it and the industries about a third.

The shares with the lowest betas hardly went up. That is because the average these companies drifted towards was itself below 1 throughout, a point I come back to below.

## Most of the Change Was Real

A drift towards the average is what you would see if betas never changed at all and were only measured with error: the highest readings are partly luck, and luck doesn't repeat. With five years of daily returns, though, measurement error alone would have moved a beta by about 0.06 from one window to the next, and the betas moved about four times as much. So most of the change came from the companies and from the market around them.

Walmart went from a share that moved more than the market to one of the calmest in the index, and Oracle came down from almost twice the market to about the market itself. Exxon Mobil's beta went up in the 2000s and fell back at the end:

{% capture code_roll %}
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

# the beta over the prior 1,260 trading days, at the end of every month
betas = toolkit.performance.get_beta(period="daily", rolling=1260)[tickers]
betas.index = betas.index.to_timestamp()
month_end = betas.groupby(betas.index.to_period("M")).tail(1).loc["1995-12":"2025-12"]

print(month_end[["WMT", "ORCL", "XOM"]])
print(month_end.mean(axis=1))
```
{% endcapture %}
{% include ft-chart.html id="bst-roll" src="/assets/data/article-charts.json" label="Five-year beta of Walmart, Oracle and Exxon Mobil and the average of 111 S&P 500 shares, 1995 to 2025" code=code_roll mcp="What was the beta of Walmart, Oracle and Exxon Mobil against the S&P 500 index (^GSPC) over the prior 1,260 trading days at the end of every month from December 1995 to December 2025, from daily returns?" %}

Whole groups moved together too. The average beta of these 111 companies fell from about 0.9 to about 0.7 around the turn of the century. Technology shares had led the S&P 500 to its dot-com peak in March 2000, and older companies moved less with an index that was more and more made up of those shares. It rose back to about 0.95 after the collapse of Lehman Brothers in September 2008, when almost everything fell together. Over the five years to December 2025, when a handful of very large technology companies made up a growing part of the index, it was about 0.7 again.

**The betas of these companies changed because the companies and the market changed, not mainly because five years of data measured them badly.** Walmart's fall from about 1.4 to below 0.5 is a different business in a different index, and no adjustment rule would have forecast it.

## Industries Drifted the Same Way Before and After 1971

A pattern that is published can disappear once people use it, so the industries make a useful check: they run from 1931, four decades before Blume's paper, and they have no survivors problem, because a company that fails simply drops out of its industry portfolio. Over that long a span the betas of whole industries moved a lot. Utilities went from moving with the market in the early 1930s, when many power companies belonged to heavily indebted holding companies, to one of the calmest parts of it, and computers went the other way:

{% capture code_ind %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49").loc[:"2025-12-31"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]

# daily returns above the one-month Treasury bill
excess = industries[["Util", "Hardw", "Food"]].sub(factors["RF"], axis=0)
market = factors["Mkt-RF"]

# beta over the prior 1,260 trading days, at the end of every year
betas = excess.rolling(1260).cov(market).div(market.rolling(1260).var(), axis=0)
betas.index = betas.index.to_timestamp()
year_end = betas.groupby(betas.index.year).tail(1).loc["1931":"2025"]
print(year_end.round(2))
```
{% endcapture %}
{% include ft-chart.html id="bst-ind" src="/assets/data/article-charts.json" label="Five-year beta of the utilities, computers and food products industries, 1931 to 2025" code=code_ind mcp="What were the daily returns of the utilities (Util), computers (Hardw) and food products (Food) portfolios among Kenneth French's 49 US industry portfolios, and the daily US market factor and Treasury bill rate, from 2021 to 2025?" %}

**The drift was there in the four decades before Blume described it and in the five decades after.** In the five-year windows up to 1970, industry betas lost about a quarter of their distance to the average over the next five years, and from then on about a third. Investors could not trade it away, because it comes from how betas change and how they are measured.

A single industry can move a long way. Computers had a beta of about 0.9 in the five years to 1935 and of more than 1.7 in the five years to 2005, after the bubble in technology shares had burst. A beta that was right for a whole industry in one decade could be far off two decades later.

## Where It Misleads

### Monthly Returns Made the Drift Look Larger

Many analysts measure beta on the 60 monthly returns of five years instead of on daily returns. That gives the same kind of number from 21 times fewer returns, so more of an extreme reading is luck, and more of it disappears in the next window:

{% capture code_freq %}
```python
# pip install financetoolkit
import numpy as np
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

daily = toolkit.performance.get_beta(period="daily", rolling=1260)[tickers]
monthly = toolkit.performance.get_beta(period="monthly", rolling=60)[tickers]


def windows(betas):
    betas.index = betas.index.to_timestamp()
    last = betas.groupby(betas.index.year).tail(1)
    last.index = last.index.year
    return last.loc[range(1995, 2026, 5)]


# the share of the gap to the average closed five years later: 1 minus the slope of the next beta on the last
for name, betas in {"Daily returns": windows(daily), "Monthly returns": windows(monthly)}.items():
    closed = []
    for start, end in zip(betas.index[:-1], betas.index[1:]):
        pair = pd.DataFrame({"before": betas.loc[start], "after": betas.loc[end]}).dropna()
        closed.append(1 - np.polyfit(pair["before"], pair["after"], 1)[0])
    print(name, np.round(closed, 2))
```
{% endcapture %}
{% include ft-chart.html id="bst-freq" src="/assets/data/article-charts.json" label="Share of the gap to the average beta closed five years later, five-year betas of 111 S&P 500 shares from daily and from monthly returns, 1991 to 2025" code=code_freq mcp="What was the beta of Walmart, Oracle and Exxon Mobil against the S&P 500 index (^GSPC) over the prior 60 monthly returns at the end of 1995, 2000, 2005, 2010, 2015, 2020 and 2025?" %}

**With monthly returns about half of the gap closed, against about a quarter with daily returns.** The same companies over the same years drift more, largely because their betas are measured with more error. So the pull that forecast the next beta best depends on the data it was measured on: about a quarter of the way back for five years of daily returns and about a third for 60 monthly ones, with half doing almost as well. The [how-to on beta and the cost of equity](/articles/calculate-beta-and-cost-of-equity) shows how much that choice moves a cost of equity.

### Pulling Towards 1 Worked About as Well as Towards the Group

Blume's rule pulls every beta towards 1, the beta of the market. These 111 companies averaged below that throughout the 35 years, close to 0.7 around the dot-com peak and in the five years to 2025, so pulling towards their own average looks more sensible. It made almost no difference: as a forecast of the next five-year beta, a pull towards 1 and the same pull towards the average of the group came out within about 1% of each other. What mattered was pulling at all, which cut the error of the last measured beta by about 4% for daily betas and by about 10% for monthly ones. **Assuming a beta of 1 for every share was the worst forecast of all, with an error about 45% larger than that of the last measured beta.**

### Only Companies That Lasted

The 111 companies are the members of 1990 that stayed in the index for 35 years. Those that were taken over, failed or dropped out are missing, and their betas probably changed more than those of the survivors. The industries have no such gap and lost about a third of the distance, so if anything the survivors make the drift look smaller.

## What This Means for a Beta Estimate

A measured beta is a fair guide to how a share will move with the market, and it was a far better one than assuming every share moves like the market. But it is a number that changes. A quarter to a third of an extreme reading faded over five years, in the 1930s as well as after 2000, and the beta of a company could change completely when its business or the index around it did.

**For a cost of equity or a hedge ratio, I would pull a five-year beta part of the way back, by about a quarter when it is measured on daily returns and by about a third on 60 monthly returns, and measure it again every few years.** Whether it goes towards 1 or towards the average of comparable companies mattered little in this data. A change in the business, such as a retailer that became a defensive share or a technology company that matured, is a reason to look again sooner.

[^blume]: [Marshall E. Blume, On the Assessment of Risk, Journal of Finance (1971)](https://doi.org/10.1111/j.1540-6261.1971.tb00584.x){:target="_blank"}

### Data and method

**Source:** daily prices of the S&P 500 members and of the S&P 500 index from FinancialModelingPrep, January 1990 to December 2025, with the members of the index on 31 December 1990 rebuilt from the dated list of index changes. Kenneth French's Data Library: the 49 value-weighted US industry portfolios, the US market factor and the one-month Treasury bill, daily from July 1926 to December 2025.

**How the series are built:** the shares are the members of 31 December 1990 that were added on or before that date and were not removed from the index before 2026, 117 companies. Companies that left the index and came back later are not counted. Six of them (General Electric, Intel, JPMorgan Chase, Merck, Pfizer and Wells Fargo) have gaps in their daily prices before the 2010s and are left out, leaving 111. Their betas are measured against the S&P 500 price index, which leaves out dividends. For a beta on daily returns that makes almost no difference. The industries are measured above the Treasury bill against the market above the bill, and an industry enters a window only with returns on almost every day of it.

**What I did to it:** a five-year beta is the covariance of a share's returns with those of the index over 1,260 trading days, divided by the variance of the index's returns (the monthly version uses 60 monthly returns). For each pair of consecutive windows, 1991-1995 against 1996-2000 up to 2016-2020 against 2021-2025 for the shares and from 1931-1935 for the industries, I regressed the later betas on the earlier ones, as Blume did, with each beta measured from the average of its own window so that a shift of the average itself doesn't count. The slopes were 0.77 for the daily share betas (666 pairs), 0.53 for the monthly ones and 0.68 for the industries (836 pairs), and the share of the gap closed is one minus the slope. For the industries it was 27% in the windows up to 1966-1970 and 35% from then on. Measurement error is the standard error of each beta from its regression, and the spread of the change it would give between two windows is 0.06, against a measured spread of 0.26. The forecasts compared are the last beta, the last beta pulled a quarter, a third or half of the way towards 1 or towards the average of its window, and 1 for every share, by their mean absolute error against the next window's beta. For the daily share betas that was 0.206 for the last beta, 0.198 for a quarter of the way (either target), 0.200 to 0.201 for a third, 0.210 to 0.215 for half and 0.298 for 1. For the monthly ones it was 0.358, 0.322 at best (a third towards 1) and 0.404, and for the industries 0.182, 0.168 at best and 0.231.

**Limits:** the shares are survivors, large US companies only. The windows are fixed calendar blocks of five years, and single pairs of windows give quite different slopes, as the chart of the six pairs shows. A beta on daily returns can be too low for a share that trades thinly or reacts to the market a day late, which matters little for these large companies. I could not open Blume's 1971 paper itself. His method and findings are described here as later studies report them, and his coefficients are not quoted.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which rebuilds the S&P 500 of a past date, has the [beta](/projects/financetoolkit/docs/performance/beta) with Blume's and Vasicek's adjustments for any ticker, and reads Kenneth French's portfolios directly. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [the CAPM tested](/articles/capm-beta-test) and [how to calculate beta and the cost of equity](/articles/calculate-beta-and-cost-of-equity).

**Further reading:** Andrea Frazzini and Lasse Heje Pedersen, [Betting Against Beta](https://www.nber.org/papers/w16601){:target="_blank"} (NBER Working Paper 16601, 2010), whose betas are pulled part of the way towards 1 before they are used. Keshav Sahadev, Mike Ward and Chris Muller, [A Volume-Weighted-Average-Price (VWAP) Method for Estimating Beta in the Context of Reference-Day Risk](https://repository.up.ac.za/server/api/core/bitstreams/814baf74-a45b-4e44-b11b-71e766188ad4/content){:target="_blank"} (Gordon Institute of Business Science, University of Pretoria, 2018), with a review of the Blume, Vasicek and Dimson adjustments.

{% include ft-charts-script.html %}
