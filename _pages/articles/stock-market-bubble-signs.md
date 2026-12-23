---
title: "Can You Spot a Stock Market Bubble Before It Bursts?"
seo_title: "Stock Market Bubble Signs Tested on 100 Years of Data"
date: 2032-03-02 15:00:00 +0100
last_modified_at: 2028-07-27
permalink: /articles/stock-market-bubble-signs
excerpt: "When a US industry doubled in two years and also beat the market by more than 100 percentage points, a fall of 40% or more followed within two years in close to half of the cases, about three times the normal chance. On average it still earned about what the market earned."
description: "Stock market bubble signs tested on US industries from 1926 to 2025: how often a doubling ended in a 40% fall, and whether speed, volatility or CAPE helped."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Eugene Fama said in 2016 that nobody had found a way to identify a bubble before it bursts. Robin Greenwood, Andrei Shleifer and Yang You put that to the test on a century of industry returns, and I ran it again up to 2025."
key_points:
  - "After a US industry had doubled in two years, even after taking off the market's rise, a fall of 40% or more followed within two years in close to half of the cases, about three times as often as for any industry in any month."
  - "On average those industries still earned about what the market earned over the same two years, because about half of them kept rising."
  - "A rise that sped up at the end and an expensive market made a crash somewhat more likely, but both gaps could be chance. For the whole US market, a high CAPE made a large fall more likely without saying when it would come."
cover:
  image: /assets/images/articles/stock-market-bubble-signs/cover.jpg
  alt: "Painting of a young man leaning over a stone ledge and blowing a large soap bubble through a straw, while a small child watches from behind the ledge."
  credit: "Jean-Baptiste-Siméon Chardin, Soap Bubbles, 1733 to 1734, Metropolitan Museum of Art, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Soap_Bubbles_MET_DP356133.jpg"
  position: "50% 60%"
  creator: "Jean-Baptiste-Siméon Chardin"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the two years to December 1999, the shares of American chip and electronics makers almost tripled. Within two years they had lost almost three quarters of the peak they reached in the spring of 2000. Healthcare shares had more than doubled in the two years to the spring of 1978, and over the next two years they more than doubled again.

Can you tell a bubble before it bursts? Not from the rise alone. When a US industry doubled in two years and also beat the market by more than 100 percentage points, a fall of 40% or more followed within two years in close to half of the cases. For any industry in any month that chance was about one in seven. Yet on average the industries that doubled still earned about what the market earned, because the other half kept rising. That matters for anyone who sets limits on positions or builds stress scenarios: after a big rise, what changes is how badly it can go, while the return you can expect stays about the same. I use the returns of 49 US industries from 1926 to 2025, and Robert Shiller's data for the whole US market from 1881.

## Fama Said Nobody Can Spot a Bubble

Eugene Fama, who shared the 2013 Nobel prize for his empirical work on asset prices, rejected the word 'bubble' as it is often used. In his Nobel lecture he described a bubble as an irrational rise in price that implies a predictable strong decline, and argued that the data don't show such declines.[^fama] In a 2016 conversation with Richard Thaler he put it plainly: 'statistically, people have not come up with a way of identifying bubbles.'[^booth]

Robin Greenwood, Andrei Shleifer and Yang You took him at his word.[^gsy] They looked for every US industry whose shares more than doubled in two years, even after taking off the market's return, and asked what came next. In their data about half of those sharp rises, or run-ups, were followed by a fall of 40% or more within two years. I rebuilt the test on the 49 US industries in Ken French's data library, and the two examples from the start show why the question is hard:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly")

# the value of each industry with dividends reinvested
level = (1 + industries.fillna(0)).cumprod().where(industries.notna())

paths = {}
for name, month in [("Hlth", "1978-04"), ("Chips", "1999-12")]:
    position = level.index.get_loc(pd.Period(month, "M"))
    window = level[name].iloc[position - 24 : position + 25]
    paths[name] = (window / window.iloc[24] * 100).round(1).to_numpy()

# 100 in the month the run-up was first seen, 24 months before and after it
paths = pd.DataFrame(paths, index=range(-24, 25))
```
{% endcapture %}
{% include ft-chart.html id="bub-paths" src="/assets/data/article-charts.json" label="Healthcare and computer chip shares in the two years before and after their run-ups" code=code_paths mcp="Using the monthly value-weighted 49 industry portfolios of Ken French, what was the cumulative return of the Hlth industry from April 1976 to April 1980 and of the Chips industry from December 1997 to December 2001, at the end of April and December of each year?" %}

**Both industries had more than doubled by the month their run-up was first seen, and from there one lost about half its value in two years while the other more than doubled again.** Nothing in the price told them apart at that moment. Chip makers even rose by about another third into the spring of 2000 before the fall began, so anyone who saw the danger early first had to sit through more gains.

## After a Doubling, Returns Matched the Market

Fama's claim is about average returns. If bubbles could be spotted, buying an industry after a big rise should pay badly on average. From 1928 to 2023 I found 104 run-ups in the 49 industries, and some did far better than others in the two years after:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()

two_years = level / level.shift(24) - 1
five_years = level / level.shift(60) - 1
net = two_years.sub(market / market.shift(24) - 1, axis=0)

# a run-up: up 100 percent in two years, also after taking off the market, and 50 percent in five years where known
signal = (two_years > 1) & (net > 1) & ((five_years > 0.5) | five_years.isna())

runups = []
for name in industries.columns:
    last = None
    for month in signal.index[signal[name]]:
        position = level.index.get_loc(month)
        if last is not None and position - last < 24:
            continue
        last = position
        if position + 24 >= len(level):
            continue
        runups.append({
            "Industry": name,
            "Month": month,
            "Next two years": level[name].iloc[position + 24] / level[name].iloc[position] - 1,
            "Market": market.iloc[position + 24] / market.iloc[position] - 1,
        })
runups = pd.DataFrame(runups)

averages = runups[["Next two years", "Market"]].mean()
spread = pd.cut(runups["Next two years"], [-1, -0.5, -0.25, 0, 0.25, 0.5, 1, 99]).value_counts().sort_index()
```
{% endcapture %}
{% include ft-chart.html id="bub-after" src="/assets/data/article-charts.json" label="Number of US industry run-ups by their return over the next two years, 1928 to 2023" code=code_after mcp="Using the monthly value-weighted 49 industry portfolios of Ken French and the Fama-French market factor, what were the two-year returns of the Chips industry and of the market from December 1999 to December 2001, of the Hlth industry from April 1978 to April 1980, and of the Coal industry from December 2010 to December 2012?" %}

**On average an industry that had just doubled did about as well as the market over the next two years.** It returned about 9% in those two years, the market about 8%, a gap that could simply be chance. On this point Fama is right, and Greenwood, Shleifer and You found the same.

The average hides a very wide spread. A dozen of the run-ups lost more than half their value in the next two years, and eight more than doubled again. Selling every industry after it doubled would have avoided the first group but missed the second, and on average the two cancelled out.

## A Crash Became Three Times as Likely

The chance of a large fall tells a different story. I call it a crash when an industry fell 40% or more from its highest point at some moment in the next two years. Across all industries and months since 1928, that happened in about one case in seven, and far more often after a large rise above the market:

{% capture code_crash %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
net = (level / level.shift(24) - 1).sub(market / market.shift(24) - 1, axis=0)


def deepest_fall(values):
    # the largest fall from a peak within the 24 months after each month
    result = np.full(len(values), np.nan)
    for i in range(len(values) - 24):
        window = values[i : i + 25]
        if not np.isnan(window).any():
            result[i] = (window / np.maximum.accumulate(window) - 1).min()
    return result


months = pd.concat(
    [pd.DataFrame({"Net": net[name], "Fall": deepest_fall(level[name].to_numpy())}) for name in industries.columns]
).dropna()
months["Crash"] = months["Fall"] <= -0.4

baseline = months["Crash"].mean()
chance = months.groupby(pd.cut(months["Net"], [-99, 0, 0.5, 1, 1.5, 99]))["Crash"].mean()
```
{% endcapture %}
{% include ft-chart.html id="bub-crash" src="/assets/data/article-charts.json" label="Chance of a 40 percent fall within two years by an industry's rise above the market, 1928 to 2023" code=code_crash mcp="Using the monthly value-weighted 49 industry portfolios of Ken French with cumulative returns, what was the largest drawdown of the Chips, Hardw, Softw and Coal industries between January 2000 and December 2002, and between January 2011 and December 2012?" %}

**When an industry had beaten the market by more than 100 percentage points in two years, a crash followed in about half of the cases, three times the normal chance.** Once the lead passed about 50 points, the bigger it was, the higher the chance. That difference is far too large to be chance.

So both sides have a point. A sharp rise did not predict a poor average return, which is what Fama tested. It did predict a much higher chance of a crash, which is what most people mean when they call something a bubble.

## Other Signs Added Little

If the rise alone can't tell which run-ups will crash, perhaps something else can. Greenwood, Shleifer and You found that crashes were more likely when the rise sped up towards the end, when the shares swung up and down a lot, when companies issued many new shares and when the whole market was expensive. With industry returns I can test three of them: the speed of the rise, how much the industry swung, and how expensive the whole market was. I measure that with CAPE, the price of shares divided by their average earnings over ten years:

{% capture code_signs %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
two_years = level / level.shift(24) - 1
five_years = level / level.shift(60) - 1
net = two_years.sub(market / market.shift(24) - 1, axis=0)
speed = two_years - (level.shift(12) / level.shift(24) - 1)
volatility = industries.rolling(24).std().rank(axis=1, pct=True)
signal = (two_years > 1) & (net > 1) & ((five_years > 0.5) | five_years.isna())


def deepest_fall(values):
    window = values / np.maximum.accumulate(values) - 1
    return window.min()


runups = []
for name in industries.columns:
    last = None
    for month in signal.index[signal[name]]:
        position = level.index.get_loc(month)
        if last is not None and position - last < 24:
            continue
        last = position
        if position + 24 >= len(level):
            continue
        runups.append({
            "Crash": deepest_fall(level[name].iloc[position : position + 25].to_numpy()) <= -0.4,
            "Speed": speed[name].iloc[position],
            "Volatility": volatility[name].iloc[position],
            "CAPE": float(shiller["CAPE"].get(month, np.nan)),
        })
runups = pd.DataFrame(runups)

# the chance of a crash below and above the median of each sign
by_sign = {sign: runups.groupby(runups[sign] > runups[sign].median())["Crash"].mean() for sign in ["Speed", "Volatility", "CAPE"]}

# the whole US market: the chance of a 40 percent fall in the real total return within 24 months, per fifth of CAPE
real = shiller["Real Total Return Price"].astype(float)
falls = pd.Series([deepest_fall(real.iloc[i : i + 25].to_numpy()) for i in range(len(real) - 24)], index=real.index[:-24])
whole = pd.DataFrame({"CAPE": shiller["CAPE"].astype(float), "Fall": falls}).dropna()
by_fifth = (whole["Fall"] <= -0.4).groupby(pd.qcut(whole["CAPE"], 5)).mean()
```
{% endcapture %}
{% include ft-chart.html id="bub-signs" src="/assets/data/article-charts.json" label="Chance of a 40 percent fall after a run-up by speed, volatility and market valuation, and for the whole US market by CAPE" code=code_signs mcp="What was the CAPE in Robert Shiller's US stock market data in March 1929, December 1972, December 1999 and December 2021, and how far did the real total return price fall from its peak in the two years after each?" %}

**A rise that sped up at the end and an expensive market both made a crash somewhat more likely, as in the paper, but too few run-ups lie behind either result to rule out chance.** Of the half of the run-ups that sped up most in their second year, about half crashed, against close to two in five of the other half. How much the industry swung made no difference at all, which may be because I can only measure it for the industry as a whole, where the paper used the daily swings of each stock.

For the whole US market since 1881, valuation did matter. In the most expensive fifth of months, with a CAPE above about 22, a fall of 40% or more after inflation followed within two years about one time in nine. In the cheapest months it almost never did. Still, most expensive months were not followed by such a fall, so a high CAPE made a large fall more likely without saying when it would come. [The test of CAPE as a forecast](/articles/cape-ratio-predictive-power) looks at what it says about the ten years after.

## A Crash Is Not the Same as a Loss

The first trap in reading these numbers is the definition of a crash. A crash here is a fall from the highest point after the run-up, so an industry that first rose much further and then fell 40% still counts. Seven of the run-ups that crashed were worth more two years later than when the run-up was first seen, and on those, someone who sold at the first sign did worse than someone who simply held on.

The second trap is that there are fewer separate cases than the count suggests. Run-ups bunch together in a handful of moments: the recovery of the mid-1930s, the oil and gold boom around 1980, the technology boom of 1999 and the rise of energy and metals shares in 2022. So the 104 run-ups are closer to a few dozen separate episodes, and how often they crashed changed over time:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
two_years = level / level.shift(24) - 1
five_years = level / level.shift(60) - 1
net = two_years.sub(market / market.shift(24) - 1, axis=0)


def find_runups(signal):
    runups = []
    for name in industries.columns:
        last = None
        for month in signal.index[signal[name]]:
            position = level.index.get_loc(month)
            if last is not None and position - last < 24:
                continue
            last = position
            if position + 24 >= len(level):
                continue
            path = level[name].iloc[position : position + 25].to_numpy()
            runups.append({
                "Year": month.year,
                "Crash": (path / np.maximum.accumulate(path) - 1).min() <= -0.4,
                "Higher after two years": path[-1] > path[0],
            })
    return pd.DataFrame(runups)


runups = find_runups((two_years > 1) & (net > 1) & ((five_years > 0.5) | five_years.isna()))

by_period = runups.groupby(pd.cut(runups["Year"], [1927, 1969, 2014, 2023]))["Crash"].agg(["mean", "count"])
crashed_but_higher = runups.loc[runups["Crash"], "Higher after two years"].sum()

# sensitivity: without the condition of a 50 percent rise over five years
without_five_years = find_runups((two_years > 1) & (net > 1))["Crash"].mean()
```
{% endcapture %}
{% include ft-chart.html id="bub-periods" src="/assets/data/article-charts.json" label="Chance of a 40 percent fall after a US industry run-up, 1928 to 1969, 1970 to 2014 and 2015 to 2023" code=code_periods mcp="Using the monthly value-weighted 49 industry portfolios of Ken French, what were the two-year returns of the Toys industry to December 2020, the Coal industry to April 2022 and the Steel industry to February 2022, and the largest drawdown of each in the two years after?" %}

**Before 1970 more than half of the run-ups crashed, and from 1970 to 2014 about two in five, both far above the normal chance.** After 2014, where the paper's data ended, there were only eight run-ups with two full years behind them, far too few to say whether crashes became rarer once the paper was known.

The third trap is a condition the paper adds: the industry must also have risen 50% over five years, so that a recovery from a deep fall doesn't count as a run-up. Without it a slightly smaller share of the run-ups crashed, about two in five, which is still close to three times the normal chance.

## What This Means for a Risk Model

The textbook view holds on average: buying an industry after it doubled earned about the market's return over the next two years, so a sharp rise is no reason to expect a poor return. What changes is how badly it can go. After a run-up, a fall of 40% or more within two years was about three times as likely as normal, while a few industries doubled again.

For a risk model, a run-up is therefore a warning about the size of the possible loss, while the expected return stays close to the market's. An industry or theme that has beaten the market by 100 percentage points in two years deserves a crash scenario with close to even odds of a 40% fall within two years. It also deserves a limit on how much of the portfolio it may take up, one that holds while it keeps rising. Greenwood, Shleifer and You found that this crash risk is higher than the industry's past swings would explain. The data doesn't give the timing, though. Neither a rise that sped up nor an expensive market told you reliably which run-ups would crash.

[^fama]: [Fama, E. F. (2014). Two Pillars of Asset Pricing. American Economic Review, 104(6), 1467-1485](https://www.aeaweb.org/articles?id=10.1257/aer.104.6.1467){:target="_blank"}
[^booth]: [Chicago Booth Review, Are markets efficient? Eugene Fama and Richard Thaler in conversation, June 2016](https://www.chicagobooth.edu/review/are-markets-efficient){:target="_blank"}
[^gsy]: [Greenwood, R., Shleifer, A., and You, Y. (2019). Bubbles for Fama. Journal of Financial Economics, 131(1), 20-43](https://econpapers.repec.org/RePEc:eee:jfinec:v:131:y:2019:i:1:p:20-43){:target="_blank"}

### Data and method

**Source.** The monthly value-weighted returns of the 49 industry portfolios and the Fama-French market factor come from Kenneth R. French's data library, July 1926 to December 2025. CAPE and the real total return of the S&P Composite come from Robert Shiller's US stock market data, January 1871 to December 2025. Data to 31 December 2025.

**How the series is built.** Fama and French assign every NYSE, AMEX and NASDAQ stock to one of 49 industries by its SIC code each June and weigh the stocks in an industry by their market value. The market return is the market factor plus the one-month Treasury bill rate. CAPE is the S&P Composite price over the average of ten years of earnings, both after inflation.

**What I did to it.** I followed Greenwood, Shleifer and You: a run-up is an industry whose return over the past 24 months is above 100%, both on its own and minus the market's return, and above 50% over 60 months where five years of data exist. A run-up is dated at the first month that holds, and the same industry can start a new one 24 months later at the earliest. A crash is a fall of 40% or more from a peak at any point in the next 24 months. That gives 106 run-ups, of which 104 had two full years after them by December 2025. The average return over those two years was 9.1%, against 8.0% for the market (t-value of the gap 0.3). Speed is the two-year return minus the return of the first year; volatility is the standard deviation of the monthly returns over the two years, ranked against the other industries. Run-ups and months that overlap are counted as they come, so the tests are less independent than the counts suggest.

**Limits.** The paper builds its own industries, with newly listed firms included. Its working paper version counts 41 run-ups from 1928 to 2012, of which 22 crashed; Ken French's 49 industries give 94 for the same years, of which 49% crashed. I could not trace the difference in the count. Turnover, share issuance and the age of the firms, which the paper also tested, aren't in industry returns, so I left them out. The crash threshold and the two-year window are choices: a longer window would count more crashes. Robert Shiller's warning about the market in December 1996 shows why: prices kept rising for three more years.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the Fama-French portfolios and factor returns of its [performance module](/projects/financetoolkit/docs/performance) and [Shiller's data](/projects/financetoolkit/docs/economics/shiller-stock-market-data). Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Greenwood, R., Shleifer, A., and You, Y. (2019). [Bubbles for Fama](https://doi.org/10.1016/j.jfineco.2018.09.002){:target="_blank"}. Journal of Financial Economics.
- Fama, E. F. (2014). [Two Pillars of Asset Pricing](https://www.aeaweb.org/articles?id=10.1257/aer.104.6.1467){:target="_blank"}. American Economic Review.
- Goetzmann, W. N. (2015). [Bubble Investing: Learning from History](https://www.nber.org/papers/w21693){:target="_blank"}. NBER Working Paper 21693.

{% include ft-charts-script.html %}
