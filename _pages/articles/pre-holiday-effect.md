---
title: "The Pre-Holiday Effect"
seo_title: "Pre-Holiday Effect in Stocks: Tested From 1926 to 2025"
date: 2027-02-25 15:00:00 +0100
last_modified_at: 2027-02-25
permalink: /articles/pre-holiday-effect
excerpt: "From 1950 to 1989 the S&P 500 gained 0.27% on the average day before a market holiday, eleven times the 0.02% of an ordinary day. From 1990 to 2025 it was 0.09% against 0.04%, a gap that could simply be chance."
description: "The pre-holiday effect tested from 1926 to 2025: the S&P 500 gained 0.27% on the day before a holiday from 1950 to 1989, and the gap shrank after 1990."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "About nine days a year, the last session before the exchange closes for a holiday, once earned a third of the stock market's price gain. The pattern was published in 1988 and 1990, and in American data from 1990 to 2025 it was much weaker."
key_points:
  - "From 1950 to 1989 the S&P 500 gained 0.27% on the average day before a holiday and 0.02% on the other days, and without those days its price rise would have been 5.2% a year instead of 7.9%."
  - "From 1990 to 2025 the day before a holiday averaged 0.09% against 0.04%, a gap that could simply be chance, and in eleven markets outside the US the gap fell from 0.20 percentage points in 2000 to 2012 to 0.03 in 2013 to 2025."
  - "A rule which holds shares only on those days returned 5.9% a year from 1926 to 2025 against 10.2% for holding every day, since it misses what the other 240 days earned."
cover:
  image: /assets/images/articles/pre-holiday-effect/cover.jpg
  alt: "Watercolour of a Swedish family's Christmas Eve: a girl in an apron carrying a wooden tankard in front of a row of children, a long table laid with a ham, candelabras and glasses, a fire in the hearth and an old man in an armchair at the far end."
  credit: "Christmas Eve (Julaftonen), Carl Larsson, 1904 to 1905, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Julaftonen_av_Carl_Larsson_1904.jpg"
  position: "50% 45%"
  creator: "Carl Larsson"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1950 to 1989 the S&P 500 gained 0.27% on the average trading day before a market holiday. On every other day it gained 0.02%, so the last session before Christmas, Thanksgiving or Labor Day earned about eleven times an ordinary one.

Do stocks rise before holidays? In American data they did for most of the 20th century, by a wide margin, and then the gap shrank: from 1990 to 2025 the day before a holiday averaged 0.09% against 0.04% for the other days, a difference that could simply be chance. Outside the US the pattern lasted longer, but from 2013 to 2025 little of it was left there either.

In theory this pattern shouldn't exist. Holidays are known years in advance, so in an efficient market investors would buy a day earlier until the extra return is gone. The years up to 1989 go against that idea, and the years after it are in line with it. The test is about single days only and says nothing against holding shares for the long run, which earned far more than any rule around holidays. I use the daily closing prices of the S&P 500 from 1950, Kenneth French's daily US market returns from 1926 and eleven other stock indices from 2000, all to December 2025.

## Before 1990 the Day Before a Holiday Earned Eleven Times an Ordinary Day

[Josef Lakonishok and Seymour Smidt](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} found the pattern in 90 years of the Dow Jones Industrial Average in the Review of Financial Studies of October 1988. Two years later [Robert Ariel](https://doi.org/10.1111/j.1540-6261.1990.tb03731.x){:target="_blank"} wrote in the Journal of Finance that from 1963 to 1982 pre-holiday returns averaged nine to fourteen times those of the other days, and that "over one third of the total return" of the market was earned on the eight trading days a year that came before a holiday closing. A pre-holiday day here is the last trading day before a weekday on which the exchange is shut. The average return of the S&P 500 on those days and on all others, before and after the two papers:

{% capture code_periods %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="1989-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the average return on the day before a holiday and on the other days, with Newey-West standard errors
calendar_effects = toolkit.technicals.get_calendar_effects(effect="pre_holiday", close_column="Close")

# the same for 1990 to 2025
toolkit_after = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
calendar_effects_after = toolkit_after.technicals.get_calendar_effects(effect="pre_holiday", close_column="Close")

# Ariel's own sample, 1963 to 1982
toolkit_ariel = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-01-01", end_date="1982-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
calendar_effects_ariel = toolkit_ariel.technicals.get_calendar_effects(effect="pre_holiday", close_column="Close")


# how often each kind of day closed higher, and the price return per year with and without the pre-holiday days
toolkit_full = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
historical = toolkit_full.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()
returns.index = returns.index.to_timestamp()
pre_holiday = seasonality_model.get_pre_holiday_days(returns.index)


def with_and_without(start, end):
    part, marked = returns.loc[start:end], pre_holiday.loc[start:end]
    years = (part.index[-1] - part.index[0]).days / 365.25
    return {
        "Pre-holiday days up": (part[marked == 1] > 0).mean(),
        "Other days up": (part[marked == 0] > 0).mean(),
        "Per year": (1 + part).prod() ** (1 / years) - 1,
        "Per year without pre-holiday days": (1 + part[marked != 1]).prod() ** (1 / years) - 1,
    }


summary = with_and_without("1950", "1989"), with_and_without("1990", "2025")
```
{% endcapture %}
{% include ft-chart.html id="ph-periods" src="/assets/data/article-charts.json" label="Average daily return of the S&P 500 on the day before a holiday and on other days, 1950 to 1989 and 1990 to 2025" code=code_periods mcp="Is there a pre-holiday effect in the S&P 500 index ^GSPC between January 1950 and December 1989, and how did the average return on the day before a holiday compare with the other days?" %}

**From 1950 to 1989 the S&P 500 gained 0.27% on the average day before a holiday and 0.02% on the other days.** That gap is far too large to be chance, and the index closed higher on 70% of pre-holiday days against 52% of the rest. Those 376 days, under 4% of the sessions, carried about a third of the index's price gain: without them the S&P 500 would have risen 5.2% a year instead of 7.9%. In Ariel's own years, 1963 to 1982, the same data gives 0.22% against 0.01%, so his result replicates.

From 1990 to 2025 the day before a holiday still did better, at 0.09% against 0.04%, but with only 320 of those days the difference could simply be chance. The index rose on 57% of them and on 54% of the others. Taking out the pre-holiday days lowered the yearly price return from 8.6% to 7.8% in those years.

## The Gap Shrank Decade by Decade

The S&P 500 series above starts in 1950, because only from then on does its volume data show which rows are holidays. Kenneth French's daily returns of the whole US market don't have that problem and go back to July 1926. The average daily return of the US market on the day before a holiday and on other days, per decade:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
market = (factors["Mkt-RF"] + factors["RF"]).loc["1926-07-01":"2025-12-31"]
market.index = market.index.to_timestamp()

# the trading days followed by a weekday without trading
pre_holiday = seasonality_model.get_pre_holiday_days(market.index)

# the average return per decade on the day before a holiday (1) and on the other days (0)
decade = market.index.year // 10 * 10
per_decade = market.groupby([decade, pre_holiday]).mean().unstack()

# the test over the whole period
calendar_effect = seasonality_model.get_calendar_effect(market[pre_holiday.notna()], pre_holiday.dropna(), name="Pre-Holiday")
```
{% endcapture %}
{% include ft-chart.html id="ph-decades" src="/assets/data/article-charts.json" label="Average daily return of the US stock market on the day before a holiday and on other days per decade, 1926 to 2025" code=code_decades mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the average return on the last trading day before an exchange holiday and on all other days in each decade between July 1926 and December 2025?" %}

**From the 1920s to the 1980s the day before a holiday averaged between 0.20% and 0.61% in every decade, and in the 2010s it fell to 0.06%, level with the other days.** Over the full period from 1926 to 2025 the 1,011 pre-holiday days averaged 0.28% against 0.03%. The gap was largest before 1950, so the pattern is older than the post-war years.

The decline wasn't a clean break at publication. The 1980s, when the first papers were written, still had 0.26% on the day before a holiday, and the 1990s and 2000s a little over 0.11%. From 2020 to 2025 it was back at 0.24%, but that rests on only 57 days. The data shows when the gap narrowed, but it can't tell whether traders arbitraged it away or whether the reasons behind it faded, such as short sellers closing their positions before a break.

## Labor Day Lost Its Lead While Good Friday Kept It

Ariel found that the effect wasn't driven by one holiday. There are only about 30 to 40 observations per holiday per period, so a single bar is noisy, and it is better to look at all of them together. The average S&P 500 return on the day before each US exchange holiday:

{% capture code_holidays %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()
pre_holiday = seasonality_model.get_pre_holiday_days(returns.index)

# the holiday is the first weekday without trading after each pre-holiday day
dates = returns.index[(pre_holiday == 1).values]
holidays = pd.Series([day + pd.offsets.BDay(1) for day in dates], index=dates)


def holiday_name(day):
    if (day.month == 1 and day.day <= 2) or (day.month == 12 and day.day == 31):
        return "New Year"
    if day.month == 1 and day.year >= 1998 and day.weekday() == 0 and 15 <= day.day <= 21:
        return "Martin Luther King Jr. Day"
    if day.month == 2 and day.day >= 12 and not (day.day == 12 and day.year < 1954):
        return "Washington's Birthday"
    if day.month in (3, 4) and day.weekday() == 4:
        return "Good Friday"
    if day.month == 5:
        return "Memorial Day"
    if day.month == 7 and day.day <= 5:
        return "Independence Day"
    if day.month == 9 and day.day <= 7 and day.weekday() == 0:
        return "Labor Day"
    if day.month == 11 and day.weekday() == 3 and day.day >= 22:
        return "Thanksgiving"
    if day.month == 12 and 24 <= day.day <= 26:
        return "Christmas"
    return "Other closures"


names = holidays.map(holiday_name)
per_holiday = pd.DataFrame({
    "1950 to 1989": returns.loc[dates].loc[:"1989"].groupby(names.loc[:"1989"]).mean(),
    "1990 to 2025": returns.loc[dates].loc["1990":].groupby(names.loc["1990":]).mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="ph-holidays" src="/assets/data/article-charts.json" label="Average return of the S&P 500 on the day before each US exchange holiday, 1950 to 1989 and 1990 to 2025" code=code_holidays mcp="What was the daily return of the S&P 500 index ^GSPC on the last trading day before Good Friday and before Labor Day in each year from 2015 to 2025?" %}

**From 1950 to 1989 the day before every holiday but Washington's Birthday averaged about 0.25% or more. From 1990 to 2025 only Good Friday did.** The long weekends led in the early period: the Friday before Labor Day gained 0.52% on average and closed higher in 35 of 40 years, and the Friday before Memorial Day gained 0.50%. From 1990 to 2025 the day before Labor Day averaged 0.01%. The Thursday before Good Friday went the other way, from 0.25% to 0.42%.

The last day of the year, the session before New Year, averaged 0.29% before 1990 and -0.18% after, which overlaps with year-end selling and the [January effect](/articles/january-effect). The day before Washington's Birthday was never strong. With this few days per bar, a single crash or rally moves an average by a tenth of a percentage point, so the differences between holidays are mostly noise. The broad decline from one period to the next is the part that holds up.

## Outside the US the Pattern Faded Later

If the pattern is real, it should also show up in other markets, which have their own holidays. [Chan-Wung Kim and Jin-Woo Park](https://doi.org/10.2307/2331196){:target="_blank"} found it in the UK and Japan in 1994, independent of the US holidays. From 2000 to 2025, the average day before a local exchange holiday and the average other day in twelve stock indices:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# each index on the day before its own holidays and on its other days
calendar_effects = toolkit.technicals.get_calendar_effects(effect="pre_holiday", close_column="Close")

# the daily returns behind it, without the local holiday rows
historical = toolkit.get_historical_data(period="daily")
samples = {}
for ticker in indices:
    close, volume = historical["Close"][ticker].dropna(), historical["Volume"][ticker]
    close = close[~((close.diff() == 0) & (volume.reindex(close.index) == 0))]
    returns = close.pct_change().dropna()
    samples[ticker] = pd.DataFrame({"return": returns, "pre": seasonality_model.get_pre_holiday_days(returns.index)}).dropna()


def average_gap(start, end):
    """The average gap of the eleven indices outside the US, with a t-value that clusters by date."""
    gaps, errors = [], []
    for ticker in indices[1:]:
        sample = samples[ticker].loc[start:end]
        pre, other = sample["return"][sample["pre"] == 1], sample["return"][sample["pre"] == 0]
        gaps.append(pre.mean() - other.mean())
        errors.append(pd.concat([(pre - pre.mean()) / len(pre), -(other - other.mean()) / len(other)]))
    error = pd.concat(errors).groupby(level=0).sum() / len(gaps)
    return np.mean(gaps), np.mean(gaps) / np.sqrt((error**2).sum())


outside_us = {f"{start} to {end}": average_gap(start, end) for start, end in [("2000", "2025"), ("2000", "2012"), ("2013", "2025")]}
```
{% endcapture %}
{% include ft-chart.html id="ph-markets" src="/assets/data/article-charts.json" label="Average daily return of twelve stock indices on the day before a local holiday and on other days, 2000 to 2025" code=code_markets mcp="Is there a pre-holiday effect in the DAX ^GDAXI, the CAC 40 ^FCHI and the IBEX 35 ^IBEX between January 2000 and December 2025, and how did the average return on the day before a holiday compare with the other days?" %}

**From 2000 to 2025 the day before a holiday beat the other days in 11 of 12 indices, by a median 0.13 percentage points.** The DAX gained 0.24% on the average pre-holiday day and the FTSE 100 and the Hang Seng 0.18% each, and in those three the gap is too large to be chance. In the others it could be, each on its own. The Nikkei 225 is the exception, at -0.05% against 0.03%.

These indices move together, so eleven out of twelve is weaker evidence than it sounds, and the full period hides a change halfway. In the eleven markets outside the US the gap averaged 0.20 percentage points from 2000 to 2012, not far below the old American one. From 2013 to 2025 it was 0.03 points, which could simply be chance.

So the pattern faded there too, only later than in the US. A note of caution is due, since I split the period in two equal halves and the first one includes the large swings of 2008 and 2009. How strong the evidence for the early years is also depends on the counting. Per index it is too large to be chance, but Christmas and Easter close many exchanges at once, and when each calendar day counts only once, it no longer is.

## Ten Days a Year Can't Replace the Other 240

With a gap this large, a simple rule would be to buy at the close two days before a holiday, sell at the close the day before and hold Treasury bills on all other days. The value of a dollar in the US market held every day, with that rule and in bills, before costs:

{% capture code_rule %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors = factors.loc["1926-07-01":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

# in the market only on the day before a holiday, in Treasury bills on all other days
pre_holiday = seasonality_model.get_pre_holiday_days(market.index).fillna(0)
rule = pd.Series(np.where(pre_holiday == 1, market, bills), index=market.index)


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


summary = pd.DataFrame({
    period: {
        "Held every day": per_year(market.loc[start:end]),
        "Only the day before a holiday": per_year(rule.loc[start:end]),
        "Treasury bills": per_year(bills.loc[start:end]),
    }
    for period, (start, end) in {"1926 to 2025": ("1926", "2025"), "1926 to 1949": ("1926", "1949"), "1950 to 1989": ("1950", "1989"), "1990 to 2025": ("1990", "2025")}.items()
}).T


# the cost per trade at which the rule matches bills, with two trades per holiday
def break_even(start, end):
    trades_per_year = 2 * pre_holiday.loc[start:end].sum() / (int(end) - int(start) + 1)
    row = summary.loc[f"{start} to {end}"]
    return ((1 + row["Only the day before a holiday"]) / (1 + row["Treasury bills"])) ** (1 / trades_per_year) - 1


costs = break_even("1950", "1989"), break_even("1990", "2025")


# the S&P 500's average pre-holiday day with and without its five largest gains
def without_largest(start, end):
    sp500 = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{start}-01-01", end_date=f"{end}-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    historical = sp500.get_historical_data(period="daily")
    close = historical["Close"][~((historical["Close"].diff() == 0) & (historical["Volume"] == 0))]
    returns = close.pct_change().dropna()
    days = returns[seasonality_model.get_pre_holiday_days(returns.index) == 1].sort_values()
    return days.mean(), days.iloc[:-5].mean()


sensitivity = without_largest("1950", "1989"), without_largest("1990", "2025")
```
{% endcapture %}
{% include ft-chart.html id="ph-rule" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market held every day, only on the day before a holiday, and in Treasury bills, 1926 to 2025" code=code_rule mcp="Using Kenneth French's daily US market return and one-month Treasury bill rate, what was the compound return per year from July 1926 to December 2025 of holding the market every day, of holding it only on the last trading day before an exchange holiday with Treasury bills on the other days, and of holding Treasury bills?" %}

**From 1926 to 2025 the rule returned 5.9% a year before costs, against 10.2% for holding the market and 3.2% for bills.** The ten or so pre-holiday days a year left out the other 240, and over a century those earned most of what shares paid above bills. The rule only came close to holding from 1926 to 1949, when the market returned 6.0% a year and the rule 5.9%, while it was in shares on about 13 days a year.

The rule also trades about 20 times a year. Against bills it broke even at a cost of 0.14% per trade from 1950 to 1989 and of 0.05% from 1990 to 2025, so at best the pattern was a reason to place a planned purchase a day earlier, or a sale a day later.

The later gap also depends on a few large days. From 1990 to 2025, without the five largest pre-holiday gains, among them 9 April 2009 (3.8%) and 26 November 2008 (3.5%), the average day before a holiday drops from 0.09% to 0.04%, the same as an ordinary day. Before 1990 the same check only lowers it from 0.27% to 0.24%, so the early effect was broad and the later one rests on a handful of days.

With dozens of calendar rules tested on the same data, a few will look significant by chance, as [Ryan Sullivan, Allan Timmermann and Halbert White](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} showed. That is why the years after publication and the other markets count for more than the original test.

## What This Means for Execution Calendars

For most of the 20th century the US stock market earned a large share of its price gain on the day before a holiday: a third of the S&P 500's rise from 1950 to 1989 came on under 4% of the sessions. After Lakonishok and Smidt and Ariel published it, the American gap shrank to 0.05 percentage points a day from 1990 to 2025, which could simply be chance. In the other markets it was still there from 2000 to 2012 and close to zero after that.

Holding shares only on those days gave up more than four percentage points a year against holding the market, so for a professional the pattern is a question for the execution calendar. It can matter for a trade that has to happen anyway around a holiday, such as a rebalance or a cash flow that can go in before or after the closing. Even there the gap from 1990 to 2025 was about 5 basis points in the US, far less than what the market moves on an ordinary day.

The series to watch is the pre-holiday return against the other days over a rolling ten years, per market. The old effect would be back if the gap returned to about 0.25 percentage points a day, as in the US before 1990, in several markets at once and without leaning on a few large days. Ten years hold only about 90 pre-holiday days per market, so a smaller gap than that says very little.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from January 1950 to December 2025 and those of eleven other stock indices from January 2000 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill. A pre-holiday day is a trading day followed by a regular trading weekday on which the market didn't trade, read from the dates themselves.

**What I did to it:** I left out the rows on which an index repeated the previous close without volume, which Yahoo Finance adds on holidays. An unchanged close with volume is an ordinary trading day. I named each US holiday by the date of the first missing weekday and left out the closures the exchange no longer keeps and the one-off ones, such as the Wednesdays of 1968 and 9 January 2025, from the chart per holiday, though they stay in the other figures. The averages come from a regression on a pre-holiday dummy with Newey-West standard errors, and I call a gap too large to be chance from a t-statistic of 2. For the eleven markets outside the US I averaged the gaps per index, with errors that cluster by date, and repeated it with each calendar day counted once. The t-statistics are in the charts' notes. For the rule I held French's market on pre-holiday days and his bill rate on all other days.

**Limits:** index returns are before costs and taxes. The rule is only a test, since nobody could have run it at index level before index funds existed. A day missing from a data source counts as a holiday too. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the pre-holiday test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Ariel, [High Stock Returns before Holidays: Existence and Evidence on Possible Causes](https://doi.org/10.1111/j.1540-6261.1990.tb03731.x){:target="_blank"} (Journal of Finance, 1990). Chan-Wung Kim and Jin-Woo Park, [Holiday Effects and Stock Returns: Further Evidence](https://doi.org/10.2307/2331196){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1994). Ryan Sullivan, Allan Timmermann and Halbert White, [Dangers of Data Mining: The Case of Calendar Effects in Stock Returns](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} (Journal of Econometrics, 2001).

{% include ft-charts-script.html %}
