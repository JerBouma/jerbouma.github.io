---
title: "Does Sector Rotation Work Through the Business Cycle?"
seo_title: "Sector Rotation and the Business Cycle: 16 Recessions Tested"
date: 2032-10-19 15:00:00 +0200
last_modified_at: 2028-10-26
permalink: /articles/sector-rotation-business-cycle
excerpt: "Looking back, staples, health care and utilities together beat the US market in 14 of 16 recessions since 1926. Since 1980, bought and sold on the official announcements, which come months late, they trailed it."
description: "Sector rotation through the business cycle tested on US industries from 1926 to 2025: which sectors led in 16 recessions and recoveries, and what buying on the NBER's announcements would have done."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Hold staples and utilities in a recession, switch to carmakers and retailers when it ends. The sector clock is one of the best-known ideas in portfolio strategy, and a century of US recessions shows both why it is taught and why it is hard to use."
key_points:
  - "Looking back, staples, health care and utilities held together beat the US market in 14 of the 16 recessions since 1926, by about 8 points in the average one."
  - "Makers of cars and other durable goods led in the year after almost every recession, but share prices usually hit bottom months before the recession ended."
  - "Recessions are made official months late. Bought and sold on those announcements since 1980, the same defensive shares trailed the market by about 6 points in the average recession."
cover:
  image: /assets/images/articles/sector-rotation-business-cycle/cover.jpg
  alt: "A painting of a village at the end of winter under a dark, stormy sky, with bare trees, men cutting branches and a river with wrecked ships below snowy mountains."
  credit: "The Gloomy Day, Pieter Bruegel the Elder, 1565, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_Gloomy_Day_(Bruegel).jpg"
  position: "50% 55%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the 18 months of the 2008-09 recession, the one around the global financial crisis, the whole US stock market lost about a third of its value. Shares of food and drink companies, drugmakers and utilities lost about a fifth. Results like that are why many investment courses teach a sector clock: own the defensive sectors while the economy shrinks, and switch to the cyclical ones, such as carmakers and retailers, once it starts to grow again.

Does the clock hold up across a century of US recessions? Looking back, it does. In the 16 US recessions since 1926, a basket of food and drink makers, drugmakers and utilities beat the market in all but two, and makers of cars and other durable goods led in the year after almost every one. However, a recession is only made official months after it starts, and an investor who switched on those announcements since 1980 would have trailed the market with the same defensive shares. I use Kenneth French's 12 US industry portfolios from 1926 to 2025 and the NBER's recession dates. The test covers which sectors led and when, not whether defensive shares lower a portfolio's risk, which they do.

## The Sector Clock From a 1995 Guide

Sam Stovall of Standard & Poor's made the clock popular in his Guide to Sector Investing, published in 1995.[^stovall] The idea is that companies earn their money at different points of the cycle. People keep buying food, medicine and electricity in a recession, so the profits of those companies hold up. Cars, furniture and machines are purchases that can wait, so their makers' profits fall hardest when the economy shrinks and recover fastest when it grows.

The dates of the cycle come from the National Bureau of Economic Research (NBER), whose committee marks the month in which US activity peaks and the month in which it hits bottom, the trough.[^nber] A recession here runs from the month after a peak to the trough. Across the 16 recessions since 1926, the sectors the clock calls defensive came out near the top:

{% capture code_recession %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

# Kenneth French's 12 US industry portfolios and the whole market, monthly, from July 1926
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
sectors = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_12", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")
market = factors["Mkt-RF"] + factors["RF"]

# the NBER recession months: 1 from the month after a peak through the trough
economics = Economics(start_date="1926-07-01", end_date="2025-12-31")
recession = economics.get_recession_indicator()["United States"]
recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")
sectors.index = pd.PeriodIndex(sectors.index.astype(str), freq="M")
market.index = pd.PeriodIndex(market.index.astype(str), freq="M")
recession = recession.reindex(sectors.index).fillna(0)

# each recession as its first and last month
starts = recession.index[(recession == 1) & (recession.shift(1, fill_value=0) == 0)]
ends = recession.index[(recession == 1) & (recession.shift(-1, fill_value=0) == 0)]
episodes = list(zip(starts, ends))


def compound(returns):
    return (1 + returns).prod() - 1

# each sector minus the market, compounded over each recession
gaps = pd.DataFrame({str(start): sectors.loc[start:end].apply(compound) - compound(market.loc[start:end]) for start, end in episodes}).T
print(gaps.mean().sort_values(ascending=False).round(3), (gaps > 0).sum().sort_values(ascending=False))
```
{% endcapture %}
{% include ft-chart.html id="srb-recession" src="/assets/data/article-charts.json" label="Return of 12 US sectors minus the market in the average recession and the number of recessions each sector led, 1926 to 2020" code=code_recession mcp="Using Kenneth French's 12 US industry portfolios and the NBER recession indicator from 1926 to 2025, how much more or less than the whole US market did each industry return in each recession, and in how many recessions did each one beat the market?" %}

**Consumer staples beat the market in 14 of the 16 recessions, and health care and retail in 13.** Retail did well even though the clock counts retailers as cyclical. Manufacturing, energy and the makers of cars and other durable goods beat the market in fewer than half. Sixteen recessions are not many, but a pattern that holds this often is too regular to be chance.

## Defensive Shares Lost Less in Recessions

Held together at equal weights, staples, health care and utilities form a defensive basket. It beat the market in every recession but two, the short one of 1953-54, after the Korean War ended, and the two months of 2020, when the pandemic closed shops and offices:

{% capture code_each %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

# Kenneth French's 12 US industry portfolios and the whole market, monthly, from July 1926
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
sectors = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_12", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")
market = factors["Mkt-RF"] + factors["RF"]

# the NBER recession months: 1 from the month after a peak through the trough
economics = Economics(start_date="1926-07-01", end_date="2025-12-31")
recession = economics.get_recession_indicator()["United States"]
recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")
sectors.index = pd.PeriodIndex(sectors.index.astype(str), freq="M")
market.index = pd.PeriodIndex(market.index.astype(str), freq="M")
recession = recession.reindex(sectors.index).fillna(0)

# each recession as its first and last month
starts = recession.index[(recession == 1) & (recession.shift(1, fill_value=0) == 0)]
ends = recession.index[(recession == 1) & (recession.shift(-1, fill_value=0) == 0)]
episodes = list(zip(starts, ends))


def compound(returns):
    return (1 + returns).prod() - 1

# staples, health care and utilities at equal weights against the market, in each recession
defensive = sectors[["NoDur", "Hlth", "Utils"]].mean(axis=1)
each = pd.DataFrame(
    {
        "Defensive sectors": {str(start): compound(defensive.loc[start:end]) for start, end in episodes},
        "Whole market": {str(start): compound(market.loc[start:end]) for start, end in episodes},
    }
)
each["Gap"] = each["Defensive sectors"] - each["Whole market"]
print(each.round(3), (each["Gap"] > 0).sum())
```
{% endcapture %}
{% include ft-chart.html id="srb-each" src="/assets/data/article-charts.json" label="Return of staples, health care and utilities minus the US market in each recession, 1926 to 2020" code=code_each mcp="Using Kenneth French's 12 US industry portfolios and the NBER recession indicator, what was the return of consumer non-durables, health care and utilities at equal weights and of the whole US market in each recession from 1926 to 2020?" %}

**In the average recession the basket came out about 8 points ahead of the market.** In the worst recessions the basket still fell, only by less than the market. In the Great Depression, from 1929 to 1933, the basket lost about two thirds of its value and the market almost four fifths.

The market itself rose in half of the 16 recessions. Share prices look ahead, and Eugene Fama and Kenneth French showed that the return investors expect is highest when business conditions are poor, so prices often recover while the economy is still shrinking.[^ff89] Defensive shares usually move less than the market, but that can't explain their lead. The market was about flat in the average recession, so moving less would have made little difference. The lead is also too large to be chance.

Holding the basket all the time has a price, as it trailed the market in the years between recessions. That took back most of what it gained in the bad years, and over the whole century it ended up only about half a point a year ahead of the market.

## Durable Goods Led the Recoveries

The clock's second half says that cyclical shares lead once the economy turns. In the year after each recession ended, carmakers and other makers of durable goods led most often:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

# Kenneth French's 12 US industry portfolios and the whole market, monthly, from July 1926
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
sectors = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_12", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")
market = factors["Mkt-RF"] + factors["RF"]

# the NBER recession months: 1 from the month after a peak through the trough
economics = Economics(start_date="1926-07-01", end_date="2025-12-31")
recession = economics.get_recession_indicator()["United States"]
recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")
sectors.index = pd.PeriodIndex(sectors.index.astype(str), freq="M")
market.index = pd.PeriodIndex(market.index.astype(str), freq="M")
recession = recession.reindex(sectors.index).fillna(0)

# each recession as its first and last month
starts = recession.index[(recession == 1) & (recession.shift(1, fill_value=0) == 0)]
ends = recession.index[(recession == 1) & (recession.shift(-1, fill_value=0) == 0)]
episodes = list(zip(starts, ends))


def compound(returns):
    return (1 + returns).prod() - 1

# each sector minus the market in the 12 months after each trough
after = pd.DataFrame({str(end): sectors.loc[end + 1 : end + 12].apply(compound) - compound(market.loc[end + 1 : end + 12]) for start, end in episodes}).T
print(after.median().sort_values(ascending=False).round(3), (after > 0).sum())

# the market around each trough, trough month = 100
level = (1 + market).cumprod()
around = pd.DataFrame({str(end): (level.loc[end - 12 : end + 12] / level[end] * 100).values for start, end in episodes}, index=range(-12, 13))

# the median path over the recessions in which the market fell at least a tenth from its high
falls = {str(end): level.loc[level.loc[start - 12 : end].idxmax() : end + 12].min() / level.loc[start - 12 : end].max() - 1 for start, end in episodes}
print(around[[k for k, v in falls.items() if v <= -0.10]].median(axis=1).round(1))
```
{% endcapture %}
{% include ft-chart.html id="srb-recovery" src="/assets/data/article-charts.json" label="Return of 12 US sectors minus the market in the year after a recession ended, and the US market around the end of recessions, 1926 to 2021" code=code_recovery mcp="Using Kenneth French's 12 US industry portfolios and the NBER recession indicator, how much more or less than the whole US market did each industry return in the 12 months after each recession ended, from 1927 to 2021?" %}

**Consumer durables beat the market in the year after 14 of the 16 recessions, by about 11 points in the typical one.** Utilities and telecom lagged most, and staples and health care were about level with the market, as the clock predicts.

Share prices turned before the economy did. In the recessions in which the market fell by at least a tenth, it typically hit its low about four months before the recession ended. The exception was 2001, when the fall in technology shares that began in 2000 went on for almost a year after the economy turned. An investor who waited for the recovery to show in the economic data would have missed the first and largest part of the rise in share prices.

## Where It Misleads: The Dates Come Months Late

Every result above uses dates that nobody knew at the time. The NBER's committee announces a peak or a trough only once the data leaves no doubt, months and sometimes more than a year later. Twice, in 1991 (after the short recession around the Gulf War) and in 2020, the recession had already ended by the day its start was announced. For the six recessions since 1980, holding the defensive sectors from the announcement of each peak to the announcement of its trough gives a different picture:

{% capture code_timing %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

# Kenneth French's 12 US industry portfolios and the whole market, monthly, from July 1926
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
sectors = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_12", period="monthly")
factors = toolkit.performance.get_factor_returns(period="monthly")
market = factors["Mkt-RF"] + factors["RF"]

# the NBER recession months: 1 from the month after a peak through the trough
economics = Economics(start_date="1926-07-01", end_date="2025-12-31")
recession = economics.get_recession_indicator()["United States"]
recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")
sectors.index = pd.PeriodIndex(sectors.index.astype(str), freq="M")
market.index = pd.PeriodIndex(market.index.astype(str), freq="M")
recession = recession.reindex(sectors.index).fillna(0)

# each recession as its first and last month
starts = recession.index[(recession == 1) & (recession.shift(1, fill_value=0) == 0)]
ends = recession.index[(recession == 1) & (recession.shift(-1, fill_value=0) == 0)]
episodes = list(zip(starts, ends))


def compound(returns):
    return (1 + returns).prod() - 1

defensive = sectors[["NoDur", "Hlth", "Utils"]].mean(axis=1)

# months of the NBER announcements of each peak and trough since 1980
announced = [("1980-06", "1981-07"), ("1982-01", "1983-07"), ("1991-05", "1992-12"), ("2001-12", "2003-07"), ("2008-12", "2010-09"), ("2020-06", "2021-07")]
timing = pd.DataFrame(
    {
        "Hindsight dates": [compound(defensive.loc[s:e]) - compound(market.loc[s:e]) for s, e in episodes[-6:]],
        "Announcement dates": [compound(defensive.loc[a:b]) - compound(market.loc[a:b]) for a, b in announced],
    },
    index=[str(s) for s, e in episodes[-6:]],
)
print(timing.round(3), timing.mean().round(3))
```
{% endcapture %}
{% include ft-chart.html id="srb-timing" src="/assets/data/article-charts.json" label="Return of staples, health care and utilities minus the US market during recessions and between the NBER announcements, recessions from 1980" code=code_timing mcp="Using Kenneth French's 12 US industry portfolios, how did consumer non-durables, health care and utilities at equal weights do against the whole US market from June 1980 to July 1981, January 1982 to July 1983, May 1991 to December 1992, December 2001 to July 2003, December 2008 to September 2010 and June 2020 to July 2021?" %}

**Bought and sold on the announcement dates, the defensive sectors trailed the market by about 6 points in the average recession since 1980.** They fell behind in four of the six, and the two-month recession of 2020 accounts for much of the average. By the time a recession was official, the market was usually recovering already, and most of the defensive lead had been earned. With hindsight dates, the same basket led by about 7 points in these six recessions. Six periods are too few to rule out chance, although the late dates are an obvious reason for the gap.

Since 1980, a rotation that knew every date in advance would have beaten the market by about a point a year, and the same rotation on the announcement dates fell behind it. The pattern in the sectors held both before and after 1990. With about one switch every three years, trading costs matter little. The gap between the paper result and the real one comes from knowing when the cycle has turned.

## What This Means for a Sector Allocation

The textbook is right about what the sectors do. Taken together, companies that sell food, medicine and power held up better than the market in almost every US recession since 1926, and makers of cars and other durable goods led in almost every recovery. Those are reliable features of the sectors, and they are why defensive shares lower the risk of a portfolio in a downturn.

The data does not support timing the switch on the official cycle. Share prices turned months before the economy, and the NBER dates came months after it, so a rotation on those dates would have bought defensive shares as the market recovered. For a professional, the sector clock is best used to describe how a portfolio is exposed to the cycle, through its weights in staples, utilities and durables, and not as a timing rule. Any backtest of a rotation should use only the information that was public on each date, because hindsight dates can make a rotation look like it beat the market when it did not.

[^stovall]: [Sam Stovall, Standard & Poor's Guide to Sector Investing, McGraw-Hill, 1995](https://openlibrary.org/works/OL9305545W){:target="_blank"}
[^nber]: [National Bureau of Economic Research, Business Cycle Dating Committee announcements](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-committee-announcements){:target="_blank"}
[^ff89]: [Eugene F. Fama and Kenneth R. French, Business Conditions and Expected Returns on Stocks and Bonds, Journal of Financial Economics, 1989](https://doi.org/10.1016/0304-405X(89)90095-0){:target="_blank"}

### Data and method

**Source:** the value-weighted monthly returns of Kenneth French's 12 US industry portfolios and his market return (Mkt-RF plus the one-month Treasury bill rate), July 1926 to December 2025, from the Kenneth R. French Data Library. The NBER's US recession months, 1926 to 2025, and the dates of the NBER's announcements of each peak and trough since 1980, from the Business Cycle Dating Committee's announcements page.

**How the series is built:** French assigns every NYSE, AMEX and NASDAQ stock to an industry by its SIC code and weights it by its market value. Consumer staples is his consumer non-durables group (food, drink, tobacco, clothing, household goods), retail includes wholesale and some services, and technology is his business equipment group (computers, software, electronics). A recession runs from the month after the NBER peak to the trough month.

**What I did to it:** each sector's return is compounded over each recession, and the market's is subtracted. The defensive basket holds staples, health care and utilities at equal weights, rebalanced every month. The year after the trough is the 12 months that follow it. A monthly regression of the basket's excess return on the market's, with a recession dummy, gives a market beta of 0.78 and a recession effect of 6.2 points a year (t-value 3.2). The basket's beta predicts a gap of 0.5 points in the average recession, against the 8.1 it gained. The announcement dates run from the month the peak was announced to the month the trough was announced.

**Limits:** sixteen recessions, of which six have announcement dates, are few. The industry groups change their makeup over a century: technology in the 1930s was office machines and radios. The returns are before costs and taxes. The NBER dates are revised at times, and its announcement dates do not exist before 1979, so the real-time test covers only the recessions since 1980.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and the NBER recession months ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene F. Fama and Kenneth R. French, [Industry Costs of Equity](https://doi.org/10.1016/S0304-405X(96)00896-3){:target="_blank"} (Journal of Financial Economics, 1997), on how much the risk and expected return of industries change over time. Eugene F. Fama and Kenneth R. French, [Business Conditions and Expected Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(89)90095-0){:target="_blank"} (Journal of Financial Economics, 1989). [Does the yield curve predict recessions?](/articles/yield-curve-inversion-recession), on a signal that comes before the turn.

{% include ft-charts-script.html %}
