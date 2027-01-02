---
title: "Is October the Most Volatile Month? Seasonality Tested"
seo_title: "Volatility Seasonality: S&P 500 Volatility by Month, 1928 to 2025"
date: 2038-08-17 15:00:00 +0200
last_modified_at: 2038-08-17
permalink: /articles/volatility-seasonality
excerpt: "From 1928 to 2025 October was the S&P 500's stormiest month, about 14% more volatile than the rest of its year, but without the crashes of 1929, 1987 and 2008 that lead could be chance. December was the calm month, and a calm or stormy year mattered far more than the month."
description: "Volatility seasonality tested on the S&P 500, 1928 to 2025: October ran about 14% above the rest of its year, December was calmer, and a calm or stormy year mattered far more."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Three of the four most volatile months of the S&P 500 since 1928 were Octobers. Traders speak of stormy autumns and quiet summers. I tested whether the calendar really sets how much the market swings."
key_points:
  - "From 1928 to 2025 October was about 14% more volatile than the other months of the same year, and December about 9% calmer."
  - "Without the crashes of 1929, 1987 and 2008 October's lead could simply be chance. December's calm held."
  - "Options priced a calmer July and a stormier October, but whether a year was calm or stormy mattered far more than the month, and knowing the month did not improve a forecast."
cover:
  image: /assets/images/articles/volatility-seasonality/cover.jpg
  alt: "A Japanese woodblock print of travellers on a path through fields bent over by a sudden gust of wind, which blows their hats and papers into the sky, with Mount Fuji drawn faintly behind."
  credit: "Ejiri in Suruga Province, from Thirty-six Views of Mount Fuji, Katsushika Hokusai, about 1831, public domain (San Diego Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Ejiri_in_Suruga_Province_(5758987963).jpg"
  position: "50% 45%"
  creator: "Katsushika Hokusai"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Three of the four most volatile months of the S&P 500 since 1928 were Octobers: October 1929, when Wall Street crashed, October 1987, with Black Monday, and October 2008, the month after Lehman Brothers collapsed. The fourth was March 2020, when the pandemic reached the United States. Mark Twain had a line for it in 1894: "October. This is one of the peculiarly dangerous months to speculate in stocks in. The others are July, January, September, April, November, May, March, June, December, August, and February."[^twain]

Does the market have a stormy season? From 1928 to 2025 it had a small one. October was about 14% more volatile than the rest of its year and December about 9% calmer. However, without the three crash years October's lead could simply be chance, and whether a year was calm or stormy mattered far more than the month. This matters to anyone who sets risk limits, sells options or plans a hedge by the calendar. The textbook says that volatility comes in spells set off by news, with no reason to follow the calendar. The test covers how much the market swings in each month. What it returns in each month is a different question, [the September effect](/articles/september-effect). I use the daily closes of the S&P 500 from 1928 to 2025, three other stock markets from 1990 and Cboe's VIX from 1990.

## The Average October Was the Stormiest Month

Volatility measures how much the market swings. For each month I take the daily returns of the S&P 500 in that month and work out how widely they spread, scaled to a year, so a volatility of 15% means swings of about 15% a year. On average, October stood out:

{% capture code_months %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

# the volatility of the daily returns within each month, scaled from a month to a year
volatility = toolkit.risk.get_volatility(period="monthly")["^GSPC"] * np.sqrt(12)
volatility = volatility.loc["1928-01":"2025-12"]

average = volatility.groupby(volatility.index.month).mean()
median = volatility.groupby(volatility.index.month).median()
stormiest = volatility.sort_values(ascending=False).head(4)
```
{% endcapture %}
{% include ft-chart.html id="vsn-months" src="/assets/data/article-charts.json" label="S&P 500 volatility per calendar month, average and median, 1928 to 2025" code=code_months mcp="Using the monthly volatility of ^GSPC from January 1966 to December 2025, scaled to a year by multiplying with the square root of 12, what was the average and the median volatility of each calendar month?" %}

**From 1928 to 2025 the average October had a volatility of 19% a year, against about 15% for the other months.**

The typical October was a different matter. The October in the middle, with half the Octobers calmer and half stormier, was an ordinary month, at about 13% like most others. A handful of very wild Octobers lifted the average, with 1929, 1987 and 2008 far ahead of the rest. Volatility is lopsided in that way. A calm month can't get much calmer, while a crash month can be six or seven times the usual level.

## Against Its Own Year, October Was Still the Stormiest

A fairer test compares each month with the other eleven months of the same year. That takes out whether a year was calm or stormy as a whole, so one wild year can't make its month look stormy. On that measure October still came first:

{% capture code_relative %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

volatility = toolkit.risk.get_volatility(period="monthly")["^GSPC"] * np.sqrt(12)
volatility = volatility.loc["1928-01":"2025-12"]

# a table of years by calendar months, in logs
logs = np.log(volatility.groupby([volatility.index.year, volatility.index.month]).first().unstack())


def against_rest_of_year(logs):
    """Each month against the average of the other eleven months of its year."""
    others = (logs.sum(axis=1).values[:, None] - logs) / 11
    return logs - others


gap = np.exp(against_rest_of_year(logs).mean()) - 1
gap_without_crashes = np.exp(against_rest_of_year(logs.drop([1929, 1987, 2008])).mean()) - 1
october_each_year = np.exp(against_rest_of_year(logs)[10]) - 1

# chance: rotate each year's months by a random number of months and take the highest month
rng = np.random.default_rng(7)
highest = []
for _ in range(5000):
    shifts = rng.integers(0, 12, len(logs))
    rotated = pd.DataFrame([np.roll(row, shift) for row, shift in zip(logs.values, shifts)], index=logs.index, columns=logs.columns)
    highest.append(against_rest_of_year(rotated).mean().max())
share_as_high = (np.array(highest) >= against_rest_of_year(logs).mean()[10]).mean()
```
{% endcapture %}
{% include ft-chart.html id="vsn-relative" src="/assets/data/article-charts.json" label="S&P 500 volatility of each month against the rest of its year, 1928 to 2025, with and without 1929, 1987 and 2008, and October each year" code=code_relative mcp="Using the monthly volatility of ^GSPC from January 1966 to December 2025, how much more or less volatile was each calendar month than the other eleven months of the same year, as the average of the log ratios turned back into a percentage, and how did October compare with the rest of its year in each year?" %}

**From 1928 to 2025 October was about 14% more volatile than the rest of its year, and December about 9% calmer.**

Both gaps are too large to be chance. Summer was hardly the quiet season, though. July and August were only a little calmer than the rest of their year, by too little to tell from chance. The quiet month was December, when the year winds down and many traders are away for Christmas.

The October result rests on its crashes. Without 1929, 1987 and 2008 its lead fell to about a tenth, which could simply be chance, and in almost half of all years October was calmer than the rest of its year. December's calm held without the crash years.

## After 1990 the Autumn Storms Could Be Chance

A pattern that is real should show up in both halves of the data and in other markets. Here I compare autumn, September to November, with the summer months of the same year. The S&P 500's autumn was stormier than its summer before 1990 and after it, though by less in recent decades:

{% capture code_seasons %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^GSPC", "^FTSE", "^GDAXI", "^N225"], api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

volatility = toolkit.risk.get_volatility(period="monthly") * np.sqrt(12)


def autumn_against_summer(series, first, last, leave_out=()):
    """September to November against June to August of the same year, as a typical percentage gap."""
    series = series.dropna()
    table = series.groupby([series.index.year, series.index.month]).first().unstack().loc[first:last].dropna()
    logs = np.log(table.drop(list(leave_out)))
    return np.exp((logs[[9, 10, 11]].mean(axis=1) - logs[[6, 7, 8]].mean(axis=1)).mean()) - 1


by_period = {
    "1928 to 1989": autumn_against_summer(volatility["^GSPC"], 1928, 1989),
    "1990 to 2025": autumn_against_summer(volatility["^GSPC"], 1990, 2025),
    "1990 to 2025 without 2008": autumn_against_summer(volatility["^GSPC"], 1990, 2025, leave_out=[2008]),
}
by_market = {ticker: autumn_against_summer(volatility[ticker], 1990, 2025) for ticker in ["^GSPC", "^FTSE", "^GDAXI", "^N225"]}
```
{% endcapture %}
{% include ft-chart.html id="vsn-seasons" src="/assets/data/article-charts.json" label="Volatility of September to November against June to August, S&P 500 by period and four stock markets from 1990 to 2025" code=code_seasons mcp="Using the monthly volatility of ^GSPC, ^FTSE, ^GDAXI and ^N225 from January 1996 to December 2025, how much more volatile were September to November than June to August of the same year, as the average of the log ratios turned back into a percentage, for each index?" %}

**From 1990 to 2025 the S&P 500's autumn was about 9% stormier than its summer, a gap that could simply be chance.**

Before 1990 the gap was too large to be chance, and after 1990 much of it came from the autumn of 2008. Other months took over some of October's role, such as March, with the pandemic crash of 2020. London, Frankfurt and Tokyo also had a slightly stormier autumn than summer after 1990, and in none of them was it more than chance. Those markets fall together in a crisis, so four markets with the same autumn storms are closer to one test than to four.

## The VIX Priced a Calm July and a Stormy October

The VIX is the volatility that options on the S&P 500 price for the next 30 days, and a VIX of 20 means the market expects swings of about 20% a year. Guy Kaplanski and Haim Levy found that the extra that options charge for risk moves with the seasons, and linked its size to how many people suffer from seasonal depression.[^kaplanski] From 1990 options priced a stormier autumn and a calmer summer:

{% capture code_vix %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="1990-01-01", end_date="2025-12-31", api_key=API_KEY)

vix = economics.get_implied_volatility(markets="US Equity")["US Equity"]["1M"].dropna()
vix.index = pd.to_datetime(vix.index.astype(str))


def against_rest_of_year(table):
    logs = np.log(table)
    others = (logs.sum(axis=1).values[:, None] - logs) / 11
    return np.exp((logs - others).mean()) - 1


# the average VIX of each month against the other eleven months of its year
vix_gap = against_rest_of_year(vix.groupby([vix.index.year, vix.index.month]).mean().unstack())

# the same for the S&P 500's own volatility, and its volatility over the 21 trading days after each day
toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1989-12-29", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

volatility = toolkit.risk.get_volatility(period="monthly")["^GSPC"].loc["1990-01":"2025-12"] * np.sqrt(12)
sp500_gap = against_rest_of_year(volatility.groupby([volatility.index.year, volatility.index.month]).first().unstack())

returns = toolkit.get_historical_data()["Close"].squeeze().pct_change()
returns.index = returns.index.to_timestamp()
returns = returns.loc["1990-01-01":"2025-12-31"]
following = returns[::-1].rolling(21).std()[::-1].shift(-1) * np.sqrt(252)

paired = pd.DataFrame({"VIX": vix, "Following": following}).dropna()
median_by_month = paired.groupby(paired.index.month).median()

# the gap between the VIX and the volatility that followed, typical (median) and average, in points
gap = (paired["VIX"] - paired["Following"]) * 100
gap_by_month = gap.groupby(gap.index.month).agg(["median", "mean"])
```
{% endcapture %}
{% include ft-chart.html id="vsn-vix" src="/assets/data/article-charts.json" label="The VIX per calendar month against the rest of its year, and the VIX against the S&P 500 volatility that followed, 1990 to 2025" code=code_vix mcp="Using Cboe's VIX from the daily implied volatility of US Equity at 1 month from January 1990 to December 2025, what was its average in each month, and how much higher or lower was each calendar month than the other eleven months of the same year, as the average of the log ratios turned back into a percentage?" %}

**From 1990 to 2025 the VIX was about 10% higher in October than in the rest of its year, and about 8% lower in July.**

Unlike the gaps in the index itself, both are too large to be chance, and July's VIX was below the rest of its year in four years out of five. The VIX prices the whole month ahead, which smooths out single wild days.

On a typical day the VIX stood about 4 to 5 points above the volatility of the month that followed, whatever the month. That gap is [the variance risk premium](/articles/variance-risk-premium), what option buyers pay to insure against a crash. It was thinner on average in July, because a calm July now and then ran into a storm, such as in 2011, when S&P downgraded the United States' credit rating in early August. That difference could simply be chance. Kaplanski and Levy measured the premium more carefully and did find a seasonal one, while this simple check shows little of it.

## Which Year It Was Mattered Far More Than the Month

The seasonal gaps are small next to the swings from one year to the next. The S&P 500's average volatility ran from about 5% in 1964, its calmest year, to about 52% in 1932, at the bottom of the Great Depression:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

volatility = toolkit.risk.get_volatility(period="monthly")["^GSPC"] * np.sqrt(12)
volatility = volatility.loc["1928-01":"2025-12"]

logs = np.log(volatility.groupby([volatility.index.year, volatility.index.month]).first().unstack())
yearly = np.exp(logs).mean(axis=1)

# how much of the differences between months the year explains, and how much the calendar month
grand = logs.values.mean()
total = ((logs - grand) ** 2).values.sum()
share_year = (12 * (logs.mean(axis=1) - grand) ** 2).sum() / total
share_month = (len(logs) * (logs.mean(axis=0) - grand) ** 2).sum() / total

# a forecast of next month's volatility from this month's, with and without the calendar month,
# fitted each month on the months before it, from 1950
series = np.log(volatility)
frame = pd.DataFrame({"y": series, "x": series.shift(1), "month": series.index.month}).dropna()
errors_plain, errors_month = [], []
for date in frame.index[frame.index.year >= 1950]:
    train = frame.loc[: date - 1]
    plain = np.linalg.lstsq(np.c_[np.ones(len(train)), train["x"]], train["y"], rcond=None)[0]
    dummies = pd.get_dummies(train["month"]).reindex(columns=range(1, 13), fill_value=0).values.astype(float)
    seasonal = np.linalg.lstsq(np.c_[dummies, train["x"]], train["y"], rcond=None)[0]
    row = frame.loc[date]
    errors_plain.append(row["y"] - (plain[0] + plain[1] * row["x"]))
    errors_month.append(row["y"] - (seasonal[int(row["month"]) - 1] + seasonal[12] * row["x"]))
improvement = 1 - np.sqrt(np.mean(np.square(errors_month))) / np.sqrt(np.mean(np.square(errors_plain)))
```
{% endcapture %}
{% include ft-chart.html id="vsn-years" src="/assets/data/article-charts.json" label="S&P 500 volatility per year, average of the twelve months, 1928 to 2025" code=code_years mcp="Using the monthly volatility of ^GSPC from January 1966 to December 2025, scaled to a year by multiplying with the square root of 12, what was the average of the twelve months in each year, and which years were the calmest and the stormiest?" %}

**Whether a year was calm or stormy mattered far more than which month it was.**

Volatility comes in spells that last months or years, such as the 1930s, the early 2000s after the dot-com bubble burst, and 2008, the year of Lehman's collapse. A month takes most of its level from the spell it falls in, so last month's volatility is a far better guide than the calendar. When I forecast each month's volatility from 1950 to 2025 from the month before, adding the calendar month did not make the forecast any better.

A risk model that adds a fixed October premium would book most of it in years without a crash, while in a crash year it would still be far too low.

## What This Means for a Risk Manager

From 1928 to 2025 the S&P 500 was a little stormier in October and calmer in December than in the rest of the year, and options priced a higher October and a lower July. However, October's lead rests largely on 1929, 1987 and 2008, after 1990 the pattern in the index could be chance, and the month added nothing to a forecast once last month's volatility was known. For a risk manager, the level of volatility is set by the spell the market is in, and a model that follows recent volatility captures far more than one that follows the calendar. For an option seller, a cheap VIX in July left the usual cushion on a typical day. The crashes that gave October its name were real, but on this data the calendar is a weak reason to hold more risk in summer or less in autumn. That is my reading, and a run of stormy Octobers without a crash behind them would change it.

[^twain]: [Mark Twain, The Tragedy of Pudd'nhead Wilson, 1894, chapter 13 (Project Gutenberg)](https://www.gutenberg.org/ebooks/102){:target="_blank"}
[^kaplanski]: [Guy Kaplanski and Haim Levy, Seasonality in Perceived Risk: A Sentiment Effect, Quarterly Journal of Finance, 2017](https://doi.org/10.1142/S2010139216500154){:target="_blank"}

### Data and method

**Source:** the daily closes of the S&P 500 (^GSPC) from January 1928, and of the FTSE 100, DAX and Nikkei 225 from January 1990, via Yahoo Finance. Cboe's VIX from January 1990 and STOXX's VSTOXX from January 1999. Data to 31 December 2025.

**How the series is built:** a month's volatility is the standard deviation of the index's daily price returns in that month, scaled to a year. The VIX is the 30-day implied volatility of S&P 500 options, in % a year, averaged over the days of each month.

**What I did to it:** each month is compared with the average of the other eleven months of its year, in logarithms, and the average of those gaps is turned back into a percentage. Autumn is September to November and summer June to August. To check for chance I rotated each year's twelve months by a random number of months 5,000 times and counted how often a month came out as high or as low as the real one. Rotating keeps calm and stormy spells together, as volatility clusters. The VIX is compared with the S&P 500's volatility over the 21 trading days after each day. The forecast test regresses the log volatility of a month on that of the month before, with and without a dummy for each calendar month, fitted on the months before each forecast, from 1950 to 2025.

**Limits:** 98 years hold only a few crashes, and three of them fell in October, so the October result depends on very few events. Index returns leave out dividends, which hardly change a monthly volatility. The four stock markets fall together, so they don't confirm one another independently. The MCP server's histories start later, the S&P 500's in 1965 and the DAX's in 1996, so its questions cover 1966 to 2025 for the S&P 500 and 1996 to 2025 for the four markets together.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the index prices and Cboe's volatility indices and calculates the [volatility](/projects/financetoolkit/docs/risk). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Harrison Hong and Jialin Yu, [Gone Fishin': Seasonality in Trading Activity and Asset Prices](https://doi.org/10.1016/j.finmar.2009.06.001){:target="_blank"} (Journal of Financial Markets, 2009), on the summer fall in trading in 51 stock markets, and [the test of volatility clustering with GARCH](/articles/volatility-clustering-garch), on why the recent past says more about the next month than the calendar.

{% include ft-charts-script.html %}
