---
title: "Does Market Breadth Narrow Before Stock Market Tops?"
seo_title: "Market Breadth Before Stock Market Tops, Tested Since 1926"
date: 2028-08-03 15:00:00 +0200
last_modified_at: 2028-08-03
permalink: /articles/market-breadth-tops
excerpt: "Only 6 of the 21 US stock market tops since 1929 came with a narrow market. Yet when the market set a record while fewer than 80% of its industries were above their 200-day average, it fell 20% or more within a year in 31% of cases, against 15% after a broad record."
description: "Market breadth before stock market tops, tested on 49 US industries from 1926 to 2025: how often a narrow record high led to a 20% fall within a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Market technicians have long held that a rally carried by a handful of large companies is a weak one. I checked that against a century of US industry returns, from the top of 1929 to the end of 2025."
key_points:
  - "Only 6 of the 21 US market tops from 1929 to 2021 came while fewer than 80% of the 49 industries were above their 200-day average. At the tops of 1987, 2007 and 2020 most industries were still rising."
  - "When the market closed at a record with fewer than 80% of the industries above their average, it fell 20% or more within a year in 31% of cases, against 15% after a record with a broad market."
  - "About two in three narrow records were not followed by such a fall, and the gap rests on a few dozen separate episodes, so narrow breadth raised the odds of a fall without timing it."
cover:
  image: /assets/images/articles/market-breadth-tops/cover.jpg
  alt: "Black and white photo of two young women in uniform at a large board of stock prices, one reading a ticker tape in her hands while the other posts a price on the board."
  credit: "Underwood & Underwood, Girls operate stock boards at Waldorf-Astoria, 1918, U.S. National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Girls_operate_stock_boards_at_Waldorf-Astoria._The_Waldorf-Astoria_Hotel_is_employing_girls_to_operate_tickers_and..._-_NARA_-_533759.tif"
  position: "50% 20%"
  creator: "Underwood & Underwood"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 24 March 2000 the US stock market closed at a record, about a third higher than a year before. Over that same year, about half of its 49 industries had lost value. Chip makers, computer makers and software firms carried the index, while food, tobacco, banks and utilities fell.

Does a market that narrows like that warn of a top? Sometimes, but most tops gave no such warning. Only 6 of the 21 US market tops since 1929 came while the rally was narrow, and at the tops of 1987, 2007 and 2020 most industries were still rising. When the market did set a record on narrow breadth, though, a fall of 20% or more within a year followed about twice as often as after a broad record. For anyone who sets risk limits, breadth therefore says something about how fragile a rally is, and little about when it ends. I use the daily returns of 49 US industries from Ken French's data library, from 1926 to 2025.

## A Rule From Market Practice

The idea comes from market practice. Bob Farrell, who spent 45 years at Merrill Lynch and was its chief stock market analyst, put it in his list of ten market rules: 'Markets are strongest when they are broad and weakest when they narrow to a handful of blue-chip names.'[^cnbc] The classic tool for it is the advance-decline line, the running total of the number of stocks that rose each day minus the number that fell. When the index reaches a new high and the line does not, technicians call it a divergence and read it as a warning.

Academics came to it late. When Arthur Zakon and James Pennypacker tested the line in 1968, they noted that its value as a leading indicator 'has not been subjected to rigorous statistical analysis'.[^zp] To follow breadth back to 1926 without losing the companies that disappeared along the way, I use the share of the 49 industries whose value is above its own average of the past 200 trading days, the [200-day moving average](/articles/200-day-moving-average) many investors use as a trend line. On the median day the market closed at a record, 93% of the industries were above it. The dot-com top of 2000 was the textbook case of a narrow market, and the top of 2007 the opposite:

{% capture code_example %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="daily")

# the value of each industry with dividends reinvested, against its own 200-day average
level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
average = level.rolling(200, min_periods=200).mean()
above = (level > average).astype(float).where(average.notna())
share = above.sum(axis=1) / above.notna().sum(axis=1)

dot_com = share.loc["1998-01-01":"2000-06-30"].resample("W-FRI").last()
housing = share.loc["2006-01-01":"2007-12-31"].resample("W-FRI").last()

# the industries that lost value in the year to the record of 24 March 2000
year_2000 = (1 + industries.loc["1999-03-25":"2000-03-24"]).prod() - 1
fell = (year_2000 < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="brd-2000" src="/assets/data/article-charts.json" label="Share of US industries above their 200-day average, 1998 to 2000 and 2006 to 2007" code=code_example mcp="Using the daily value-weighted 49 industry portfolios of Ken French, what was the return of each industry from 25 March 1999 to 24 March 2000, and how many of them lost value?" %}

**On the day of the record in March 2000, fewer than half of the industries were above their 200-day average, against more than four in five at the record of October 2007.** From the summer of 1999 the share fell from about nine in ten to about a third while the index kept rising, which is exactly the divergence Farrell warned about. In 2007, a year before the collapse of Lehman Brothers turned the housing slump into a financial crisis, nothing in breadth looked wrong.

## Most Tops Came With a Broad Market

So the question is which of the two was the rule. I dated every top since 1929 with the usual definition of a bear market: the market's highest close before a fall of 20% or more, counted only when it was also the highest close of the year before. That gives 21 tops, and breadth on the day of each:

{% capture code_tops %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="daily")
factors = toolkit.performance.get_factor_returns(period="daily")

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
average = level.rolling(200, min_periods=200).mean()
above = (level > average).astype(float).where(average.notna())
share = above.sum(axis=1) / above.notna().sum(axis=1)

# the market's total return, and every peak before a fall of 20 percent (until a 20 percent rise from the low)
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
tops, rising, peak, peak_date, low = [], True, market.iloc[0], market.index[0], None
for date, value in market.items():
    if rising:
        if value > peak:
            peak, peak_date = value, date
        elif value <= peak * 0.8:
            tops.append(peak_date)
            rising, low = False, value
    elif value < low:
        low = value
    elif value >= low * 1.2:
        rising, peak, peak_date = True, value, date

# only peaks that were also the highest close of the year before
year_high = market.rolling(252, min_periods=200).max()
tops = [date for date in tops if market[date] >= year_high[date]]
breadth_at_tops = pd.Series({date: share[date] for date in tops})
```
{% endcapture %}
{% include ft-chart.html id="brd-tops" src="/assets/data/article-charts.json" label="Share of US industries above their 200-day average at each market top, 1929 to 2021" code=code_tops mcp="Using the daily value-weighted 49 industry portfolios of Ken French, what was the return of each industry from 26 August 1986 to 25 August 1987, and how many of them rose?" %}

**Only 6 of the 21 tops came while fewer than 80% of the industries were above their average.** They include the top of January 1973, at the end of the Nifty Fifty years when investors crowded into a small group of large growth companies, and the tops of 1998 and 2000. At the other tops the rally was broad. In August 1987, two months before the crash of Black Monday, every industry was above its average, and in February 2020, just before the pandemic spread to Europe and the United States, close to nine in ten were.

My reading is that a market only narrows before a top when the top builds slowly, as investors pile into a few winners. A shock from outside, such as a pandemic, doesn't wait for breadth to fade. Even the fall of 1929 began with more than four in five industries still above their average.

## A Narrow Record Doubled the Chance of a Fall

Counting tops only looks back. The fairer test is to start from every day the market closed at a record and ask what came next, with breadth as the only thing known on the day. From 1927 to 2024 there were about 2,500 such days, and the market fell 20% or more within the following year after about one in six of them. Split by breadth, the chance looked quite different:

{% capture code_records %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="daily")
factors = toolkit.performance.get_factor_returns(period="daily")

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
average = level.rolling(200, min_periods=200).mean()
above = (level > average).astype(float).where(average.notna())
share = above.sum(axis=1) / above.notna().sum(axis=1)

market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
values = market.to_numpy()

# the return over the next 252 trading days and the deepest fall from a peak within them
after = np.full(len(values), np.nan)
fall = np.full(len(values), np.nan)
for i in range(len(values) - 252):
    window = values[i : i + 253]
    after[i] = window[-1] / window[0] - 1
    fall[i] = (window / np.maximum.accumulate(window) - 1).min()

data = pd.DataFrame({"Share": share, "Record": market >= market.cummax(), "After": after, "Fall": fall}, index=market.index).dropna()
records = data[data["Record"]]

groups = pd.cut(records["Share"], [-0.01, 0.6, 0.8, 1.0], labels=["Under 60%", "60% to 80%", "80% or more"])
fall_chance = (records["Fall"] <= -0.2).groupby(groups).mean()
next_year = records["After"].groupby(groups).mean()
all_records = (records["Fall"] <= -0.2).mean(), records["After"].mean()
```
{% endcapture %}
{% include ft-chart.html id="brd-records" src="/assets/data/article-charts.json" label="Chance of a 20 percent fall and the return over the next year after a US stock market record, by breadth, 1927 to 2024" code=code_records mcp="Using the daily Fama-French factor returns, what were the US market excess return (Mkt-RF) and the risk-free rate from 27 March 2000 to 26 March 2001?" %}

**When fewer than 80% of the industries were above their average on the day of a record, the market fell 20% or more within a year in 31% of cases, against 15% when breadth was broad.** The return over the next year was lower too, about 7% on average against 13%. The narrowest records of all, with fewer than 60% of the industries above their average, came only in 1972 and from 1998 to 2000, and about half of them were followed by such a fall.

Whether the gap is real is harder to say. Records come in clusters, so the 324 narrow record days are closer to a few dozen separate episodes. Counted that way, the gap is right at the edge of what could simply be chance. It points the same way in every check I ran, which makes me trust its direction more than its exact size.

## Most Narrow Records Did Not End in a Fall

The first trap is to read the doubled odds as a signal to sell. About two in three narrow records were not followed by a fall of 20% within a year, and the market still returned about 7% on average over the year after them. In the late 1990s the market set narrow records for more than two years before the top came, and selling at the first one meant missing a rise of about two thirds.

The second is the measure. The classic advance-decline line counts every stock, while I count industries, and each industry is weighted by the market value of its companies. A rally carried by a few giants inside one industry, or by the largest firms of every industry, doesn't show up as narrow here. I can't use individual stocks over this long a period, because a list of an index's members taken at the end leaves out every company that dropped out along the way, which makes past breadth look better than it was.

The third is the choice of cut-off. To check that 80% isn't a lucky choice, I ran the test again on two periods, with a stricter cut-off of 70% and with a 100-day instead of a 200-day average:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios(portfolios="industries_49", period="daily")
factors = toolkit.performance.get_factor_returns(period="daily")

level = (1 + industries.fillna(0)).cumprod().where(industries.notna())
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
values = market.to_numpy()

fall = np.full(len(values), np.nan)
for i in range(len(values) - 252):
    window = values[i : i + 253]
    fall[i] = (window / np.maximum.accumulate(window) - 1).min()
fall = pd.Series(fall, index=market.index)
records = (market >= market.cummax()) & fall.notna()


def chance_of_fall(window, cutoff, start, end):
    average = level.rolling(window, min_periods=window).mean()
    above = (level > average).astype(float).where(average.notna())
    share = (above.sum(axis=1) / above.notna().sum(axis=1)).loc[start:end]
    days = records.loc[start:end] & share.notna()
    narrow = days & (share < cutoff)
    broad = days & (share >= cutoff)
    period = fall.loc[start:end]
    return (period[narrow] <= -0.2).mean(), (period[broad] <= -0.2).mean()


checks = {
    "1927 to 1989": chance_of_fall(200, 0.8, "1927-01-01", "1989-12-31"),
    "1990 to 2024": chance_of_fall(200, 0.8, "1990-01-01", "2024-12-31"),
    "Cut-off of 70%": chance_of_fall(200, 0.7, "1927-01-01", "2024-12-31"),
    "100-day average": chance_of_fall(100, 0.8, "1927-01-01", "2024-12-31"),
}
```
{% endcapture %}
{% include ft-chart.html id="brd-periods" src="/assets/data/article-charts.json" label="Chance of a 20 percent fall within a year after a narrow and a broad US stock market record, 1927 to 1989 and 1990 to 2024" code=code_periods mcp="Using the daily value-weighted 49 industry portfolios of Ken French, what was the return of each industry from 12 January 1972 to 11 January 1973, and how many of them lost value?" %}

**The gap held in both periods, but it was smaller from 1990: 29% against 18%, where before 1990 it was 34% against 13%.** A stricter cut-off made the warning stronger, with a fall after 42% of the records where fewer than 70% of the industries were above their average. A 100-day average gave almost the same result as the 200-day one, 30% against 14%.

## What This Means for a Risk Model

The textbook view holds: a market that narrows is a weaker one, and at a record carried by a few industries a large fall was about twice as likely within a year as at a broad record. What the data doesn't support is breadth as a timing tool. Most of the 21 tops came while breadth was still broad, and most narrow records were not followed by a large fall. Fang, Qin and Jacobsen came to a similar view of technical indicators in general: they tested 93 of them, the advance-decline line among them, and found little evidence that they predict stock market returns.[^fqj]

For a risk model that means using breadth to scale a scenario rather than to call a top. A record on narrow breadth is a reason to give a 20% fall more weight in a stress test and to look at how much of a portfolio sits in the few industries that carry the index. A record on broad breadth is no all-clear either, as 1987, 2007 and 2020 all started from one. Over the full history, the share of industries above their 200-day average said something about how fragile a rally was, while most broad rallies ended in a shock that breadth had no way of seeing.

[^cnbc]: [CNBC, This Wall Street legend's 10 rules for investing are very applicable to today's bull market, 11 February 2020](https://www.cnbc.com/2020/02/11/this-wall-street-legends-10-rules-for-investing-are-very-applicable-to-this-bull-market.html){:target="_blank"}
[^zp]: [Zakon, A. J., and Pennypacker, J. C. (1968). An Analysis of the Advance-Decline Line as a Stock Market Indicator. Journal of Financial and Quantitative Analysis, 3(3), 299-314](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/an-analysis-of-the-advancedecline-line-as-a-stock-market-indicator/0381B292609316D5EC5D11D2C87EA746){:target="_blank"}
[^fqj]: [Fang, J., Qin, Y., and Jacobsen, B. (2014). Technical market indicators: An overview. Journal of Behavioral and Experimental Finance, 4, 25-56](https://ideas.repec.org/a/eee/beexfi/v4y2014icp25-56.html){:target="_blank"}

### Data and method

**Source.** The daily value-weighted returns of the 49 industry portfolios and the daily Fama-French market factor and risk-free rate come from Kenneth R. French's data library, 1 July 1926 to 31 December 2025. Data to 31 December 2025.

**How the series is built.** Fama and French assign every NYSE, AMEX and NASDAQ stock to one of 49 industries by its SIC code each June and weigh the stocks in an industry by their market value. Some industries start later (software in 1965, healthcare in 1969) and count from their first day. The market's total return is the market factor plus the one-month Treasury bill rate.

**What I did to it.** I turned each industry's daily returns into a value with dividends reinvested and counted, each day, the share of the industries above their own 200-day average. A top is the market's highest close before a fall of 20% or more, ending when the market rises 20% from its low, and only when it was also the highest close of the 252 trading days before. That gives 21 tops from 1929 to 2021 and leaves out rallies inside a falling market. A record is a day the market's total return closed above every earlier close. For each I took the return over the next 252 trading days and whether it fell 20% or more from a peak within them, so the last record counted is in December 2024. Of the 2,498 records, 324 had fewer than 80% of the industries above their average. Grouped by calendar year, the gap in the chance of a fall has a t-value of 2.0 and the gap in the next year's return one of -2.0. I also checked the classic signal itself, an advance-decline line of the 49 industries: it peaked a month or more before the market at 9 of the 21 tops and on the same day at 10.

**Limits.** Industries are a coarse and value-weighted measure of breadth, so a market carried by a few of the largest companies inside each industry doesn't show as narrow. Breadth of individual stocks would need the members of an index on every past date. A list of members taken at the end leaves out every company removed along the way, so for a test going back a century I used industries. The 80% cut-off, the 200-day average and the one-year window are choices. The checks above show that the direction of the result doesn't depend on them, while its size does.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the Fama-French industry portfolios and factor returns of its [performance module](/projects/financetoolkit/docs/performance), and for individual stocks its [breadth indicators](/projects/financetoolkit/docs/technicals). Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Zakon, A. J., and Pennypacker, J. C. (1968). [An Analysis of the Advance-Decline Line as a Stock Market Indicator](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/an-analysis-of-the-advancedecline-line-as-a-stock-market-indicator/0381B292609316D5EC5D11D2C87EA746){:target="_blank"}. Journal of Financial and Quantitative Analysis.
- Fang, J., Qin, Y., and Jacobsen, B. (2014). [Technical market indicators: An overview](https://doi.org/10.1016/j.jbef.2014.09.001){:target="_blank"}. Journal of Behavioral and Experimental Finance.

{% include ft-charts-script.html %}
