---
title: "The Turn-of-the-Month Effect"
seo_title: "Turn-of-the-Month Effect in Stocks: Tested From 1926 to 2025"
date: 2027-03-11 15:00:00 +0100
last_modified_at: 2027-03-11
permalink: /articles/turn-of-the-month-effect
excerpt: "From 1950 to 1987 the S&P 500 gained 0.14% on the average day at the turn of the month and 0.01% on the other days, so four days a month carried about 90% of its price gain. From 2013 to 2025 no clear sign of it was left in any of 12 stock markets."
description: "The turn-of-the-month effect tested from 1926 to 2025: four days a month carried 90% of the S&P 500's gain from 1950 to 1987, and from 2013 the gap was gone."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Four days around the end of the month once earned nearly all of the US stock market's price gain. The pattern was published in 1987 and 1988, faded in the US after 2000 and lasted until about 2012 elsewhere."
key_points:
  - "From 1950 to 1987 the S&P 500 gained 0.14% on the average turn-of-the-month day and 0.01% on the other days: without those four days a month its price rise would have been 0.6% a year instead of 7.3%."
  - "From 2000 to 2012 the turn of the month beat the other days in all 12 stock markets tested, by a median 0.15 percentage points a day. From 2013 to 2025 it did so in only two, by gaps that could simply be chance."
  - "A rule that holds US shares only on those days returned 10.9% a year from 1926 to 1987 against 9.4% for holding every day, and then fell behind from 1988 to 2025, at 6.9% against 11.5%, before costs."
cover:
  image: /assets/images/articles/turn-of-the-month-effect/cover.jpg
  alt: "Black-and-white photograph of coal miners in hats and work shirts sitting on the wooden edge of a company store porch, two men in the middle talking, others beside and behind them."
  credit: "Miners on the front porch of the company store on a Sunday morning payday, Clover Gap Mine, Harlan County, Kentucky, Russell Lee, 1946, public domain (U.S. National Archives, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Miners_on_the_front_porch_of_the_company_store_on_a_Sunday_morning_payday._P_V_%26_K_Coal_Company,_Clover_Gap_Mine..._-_NARA_-_541328.jpg"
  position: "50% 35%"
  creator: "Russell Lee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1950 to 1987 the S&P 500 gained 0.14% on the average trading day at the turn of the month: the last trading day of a month and the first three of the next. On all other days it gained 0.01%. Those four days a month carried about 90% of the index's price gain over 38 years.

Does the stock market earn its return around the turn of the month? In American data it did for six decades, and then the gap narrowed: in the S&P 500 from 2000 to 2025 the turn of the month averaged 0.05% against 0.03% for the other days, a difference that could simply be chance. Outside the US the pattern lasted until about 2012, and from 2013 to 2025 nothing clear was left of it there either.

In theory a pattern like this shouldn't last. The turn of the month comes twelve times a year on known dates, so in an efficient market investors would buy a few days earlier until the extra return is gone. The years before 1988 go against that idea and the later years are in line with it. The test is about when in the month the return came in, and it says nothing against holding shares for the long run. I use the daily closing prices of the S&P 500 from 1950, Kenneth French's daily US market returns from 1926 and eleven other stock indices from 2000, all to December 2025.

## Before 1988 Four Days a Month Earned Nine-Tenths of the Gain

[Robert Ariel](https://doi.org/10.1016/0304-405X(87)90066-3){:target="_blank"} described the pattern in the Journal of Financial Economics in March 1987 as a monthly effect: US stocks rose in the first half of the month, counted from its last trading day, and barely at all in the second half. In October 1988 [Josef Lakonishok and Seymour Smidt](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} narrowed it in 90 years of the Dow Jones Industrial Average to the last trading day and the first three of the next month, the window I use here. The average return of the S&P 500 on those four days and on all others, before and after the papers:

{% capture code_periods %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="1987-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the average return on the last trading day and the first three of the next month and on the other days, with Newey-West standard errors
calendar_effects = toolkit.technicals.get_calendar_effects(effect="turn_of_month", close_column="Close")

# the same for 1988 to 2025
toolkit_after = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
calendar_effects_after = toolkit_after.technicals.get_calendar_effects(effect="turn_of_month", close_column="Close")

# Ariel's own years, 1963 to 1981
toolkit_ariel = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1963-01-01", end_date="1981-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
calendar_effects_ariel = toolkit_ariel.technicals.get_calendar_effects(effect="turn_of_month", close_column="Close")

# how often each kind of day closed higher, and the price return per year with and without the turn of the month
toolkit_full = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
historical = toolkit_full.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()
returns.index = returns.index.to_timestamp()
turn_of_month = seasonality_model.get_turn_of_month_days(returns.index).dropna()  # leaves out a first month that isn't complete
returns = returns.loc[turn_of_month.index]


def with_and_without(start, end):
    part, marked = returns.loc[start:end], turn_of_month.loc[start:end]
    years = (part.index[-1] - part.index[0]).days / 365.25
    return {
        "Turn of the month up": (part[marked == 1] > 0).mean(),
        "Other days up": (part[marked == 0] > 0).mean(),
        "Per year": (1 + part).prod() ** (1 / years) - 1,
        "Per year without the turn of the month": (1 + part[marked != 1]).prod() ** (1 / years) - 1,
    }


summary = with_and_without("1950", "1987"), with_and_without("1988", "2025")
```
{% endcapture %}
{% include ft-chart.html id="tom-periods" src="/assets/data/article-charts.json" label="Average daily return of the S&P 500 at the turn of the month and on other days, 1950 to 1987 and 1988 to 2025" code=code_periods mcp="Is there a turn-of-the-month effect in the S&P 500 index ^GSPC between January 1950 and December 1987, and how did the average return on the turn-of-the-month days compare with the other days?" %}

**From 1950 to 1987 the S&P 500 gained 0.14% on the average turn-of-the-month day and 0.01% on the other days.** That gap is far too large to be chance, and the index closed higher on 59% of those days against 51% of the rest. The four days are about a fifth of the sessions, yet without them the index would have risen 0.6% a year instead of 7.3%. In Ariel's own years, 1963 to 1981, the other days averaged slightly below zero, so the turn of the month carried the whole gain.

From 1988 to 2025 the turn of the month still did better, at 0.08% against 0.03%, but a gap of that size could simply be chance. The other days had started to pay: without the turn of the month the index would still have risen 5.3% a year, against 9.1% with it.

## The Gain Moved From the Last Day to the First

A window of four days is a choice, and the average per trading day shows whether it still fits. The average return of the S&P 500 on each of the last five and first five trading days of a month:

{% capture code_days %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()

# the trading day of the month: 1 to 5 from the start, -1 to -5 from the end
months = returns.index.to_period("M")
grouped = pd.Series(months, index=returns.index).groupby(months)
from_start = grouped.cumcount().to_numpy() + 1
from_end = -(grouped.cumcount(ascending=False).to_numpy() + 1)
day_of_month = pd.Series(np.where(from_start <= 5, from_start, np.where(from_end >= -5, from_end, 0)), index=returns.index)

per_day = pd.DataFrame({
    "1950 to 1987": returns.loc[:"1987"].groupby(day_of_month.loc[:"1987"]).mean(),
    "1988 to 2025": returns.loc["1988":].groupby(day_of_month.loc["1988":]).mean(),
}).drop(index=0)
```
{% endcapture %}
{% include ft-chart.html id="tom-days" src="/assets/data/article-charts.json" label="Average return of the S&P 500 on the last five and first five trading days of a month, 1950 to 1987 and 1988 to 2025" code=code_days mcp="What was the average return of the S&P 500 index ^GSPC on the last trading day of the month, and on the first trading day of the month, between January 1988 and December 2025, each against all other days?" %}

**From 1950 to 1987 the last trading day and the second and third of the next month each averaged 0.14% to 0.18%. From 1988 to 2025 the last day averaged 0.02%, and the first day of the month 0.19%.** The window kept its first day and lost its last. In the later period the fourth and second last days averaged 0.14% and 0.12%, so part of the gain moved a few days earlier, out of the window the papers had drawn.

A note of caution is due here. With about 450 days per bar, one large day moves an average by a few hundredths of a point: the 5th last day of 1950 to 1987 includes 26 October 1987, when the index fell 8.3%, though even without it that day averaged -0.12%. What holds up is that the gain stayed near the turn of the month after 1988 but spread over more days.

## In the US the Gap Faded After 2000

[John McConnell and Wei Xu](https://doi.org/10.2469/faj.v64.n2.11){:target="_blank"} took the test back to 1926 in the Financial Analysts Journal in 2008. In daily US market returns from 1926 to 2005 they found an average of 0.15% at the turn of the month and -0.001% on the other days, so "investors received no reward for bearing market risk except at turns of the month". French's daily market returns cover the same span. The average return of the US market at the turn of the month and on other days, per decade:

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

# the last trading day of a month and the first three of the next
turn_of_month = seasonality_model.get_turn_of_month_days(market.index, days_before=1, days_after=3)

# the average return per decade at the turn of the month (1) and on the other days (0)
decade = market.index.year // 10 * 10
per_decade = market.groupby([decade, turn_of_month]).mean().unstack()

# the test over McConnell and Xu's years
calendar_effect = seasonality_model.get_calendar_effect(market.loc[:"2005"], turn_of_month.loc[:"2005"], name="Turn of Month")
```
{% endcapture %}
{% include ft-chart.html id="tom-decades" src="/assets/data/article-charts.json" label="Average daily return of the US stock market at the turn of the month and on other days per decade, 1926 to 2025" code=code_decades mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the average return on the last trading day of a month and the first three of the next, and on all other days, in each decade between July 1926 and December 2025?" %}

**From the 1920s to the 1990s the turn of the month averaged between 0.12% and 0.23% a day in every decade. From the 2000s it averaged 0.05% to 0.07%, and from 2010 the other days earned about as much.** French's data comes close to McConnell and Xu: from 1926 to 2005, 0.16% at the turn of the month against 0.01% on the rest. In the S&P 500 from 2000 to 2025 the gap was 0.05% against 0.03%, which could simply be chance.

Two things changed: the turn of the month earned less, and from 2010 the other days earned more, 0.05% to 0.07% a day against less than 0.04% in most decades before. The fade came about a decade after publication, since the 1990s still averaged 0.15%. My reading is that the pattern was traded away once it was known and cheap to trade, but the data only dates the change and can't name its cause. [Joseph Ogden](https://doi.org/10.1111/j.1540-6261.1990.tb02435.x){:target="_blank"} tied the effect to the way payments in the US are standardised at the turn of each calendar month, which leaves investors with cash to put into shares. McConnell and Xu found that month-end trading volume and fund flows didn't explain it.

## Outside the US the Pattern Held Until 2012

McConnell and Xu found the effect in 31 of 35 countries, so it was never only American. Over the full period from 2000 to 2025 the turn of the month still beat the other days in 11 of 12 stock indices, but the two halves of that period look nothing alike. The lead of the average turn-of-the-month day over the average other day, before and after the end of 2012:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN"]

# each index at the turn of the month and on its other days, over the two halves and the full period
calendar_effects = {}
for start, end in [("2000", "2012"), ("2013", "2025"), ("2000", "2025")]:
    toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{start}-01-01", end_date=f"{end}-12-31", enforce_source="YahooFinance", benchmark_ticker=None, rounding=6)
    calendar_effects[f"{start} to {end}"] = toolkit.technicals.get_calendar_effects(effect="turn_of_month", close_column="Close")

gaps = pd.DataFrame({period: table.loc["Difference", "Average Return"] for period, table in calendar_effects.items()})

# the daily returns behind it, without the local holiday rows
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
historical = toolkit.get_historical_data(period="daily")
samples = {}
for ticker in indices:
    close, volume = historical["Close"][ticker].dropna(), historical["Volume"][ticker]
    close = close[~((close.diff() == 0) & (volume.reindex(close.index) == 0))]
    returns = close.pct_change().dropna()
    returns.index = returns.index.to_timestamp()
    samples[ticker] = pd.DataFrame({"return": returns, "turn": seasonality_model.get_turn_of_month_days(returns.index)}).dropna()


def average_gap(start, end):
    """The average gap of the eleven indices outside the US, with a t-value that clusters by date."""
    gaps, errors = [], []
    for ticker in indices[1:]:
        sample = samples[ticker].loc[start:end]
        turn, other = sample["return"][sample["turn"] == 1], sample["return"][sample["turn"] == 0]
        gaps.append(turn.mean() - other.mean())
        errors.append(pd.concat([(turn - turn.mean()) / len(turn), -(other - other.mean()) / len(other)]))
    error = pd.concat(errors).groupby(level=0).sum() / len(gaps)
    return np.mean(gaps), np.mean(gaps) / np.sqrt((error**2).sum())


outside_us = {f"{start} to {end}": average_gap(start, end) for start, end in [("2000", "2012"), ("2013", "2025"), ("2000", "2025")]}
```
{% endcapture %}
{% include ft-chart.html id="tom-markets" src="/assets/data/article-charts.json" label="Lead of the turn of the month over the other days in twelve stock indices, 2000 to 2012 and 2013 to 2025" code=code_markets mcp="Is there a turn-of-the-month effect in the DAX ^GDAXI, the CAC 40 ^FCHI and the IBEX 35 ^IBEX between January 2000 and December 2012, and between January 2013 and December 2025, and how did the average return on the turn-of-the-month days compare with the other days?" %}

**From 2000 to 2012 the turn of the month beat the other days in all 12 indices, by a median 0.15 percentage points a day. From 2013 to 2025 it did so in only two, the Hang Seng and the Sensex.** In the early half the KOSPI and the Sensex led by about 0.3 points and the European indices by 0.11 to 0.19. Markets move together, so twelve indices are not twelve separate tests, but even with that taken into account the early lead outside the US is too large to be chance.

In the later half the lead could be chance in every one of them. The other days did the earning: in all 12 indices they averaged above zero from 2013 to 2025, while from 2000 to 2012, with two large bear markets, they had averaged zero or less. I split the period in two equal halves, so 2012 is where I cut the data and the fade itself may have started somewhat earlier or later.

## Four Days Matched the Market Until 1987, Then Fell Behind

With a pattern this large, a simple rule would be to buy at the close two days before the end of the month, sell at the close of the third trading day of the next, and hold Treasury bills in between. The value of a dollar in the US market held every day, with that rule and in bills, before costs:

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

# in the market only at the turn of the month, in Treasury bills on all other days
turn_of_month = seasonality_model.get_turn_of_month_days(market.index).fillna(0)
rule = pd.Series(np.where(turn_of_month == 1, market, bills), index=market.index)


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


summary = pd.DataFrame({
    period: {
        "Held every day": per_year(market.loc[start:end]),
        "Only at the turn of the month": per_year(rule.loc[start:end]),
        "Treasury bills": per_year(bills.loc[start:end]),
    }
    for period, (start, end) in {"1926 to 2025": ("1926", "2025"), "1926 to 1987": ("1926", "1987"), "1988 to 2025": ("1988", "2025")}.items()
}).T

# the cost per trade at which the rule matches bills, with one purchase and one sale a month
break_even = ((1 + summary["Only at the turn of the month"]) / (1 + summary["Treasury bills"])) ** (1 / 24) - 1
```
{% endcapture %}
{% include ft-chart.html id="tom-rule" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market held every day, only at the turn of the month, and in Treasury bills, 1926 to 2025" code=code_rule mcp="Using Kenneth French's daily US market return and one-month Treasury bill rate, what was the compound return per year from July 1926 to December 2025 of holding the market every day, of holding it only on the last trading day of a month and the first three of the next with Treasury bills on the other days, and of holding Treasury bills?" %}

**From 1926 to 1987 the rule returned 10.9% a year before costs, against 9.4% for holding the market, and from 1988 to 2025 it returned 6.9% against 11.5%.** After 1988 the other days earned too much to leave out.

In the early years the rule held shares on fewer than one day in five, so its largest fall was also much smaller, at 23% against 84%. Over the whole period it returned 9.3% a year against 10.2%, which looks close only because the early years carry it.

Costs take a further part, since the rule trades 24 times a year. Against bills it broke even at 0.29% per trade from 1926 to 1987 and at 0.16% from 1988 to 2025. At best the pattern was a reason to place a planned purchase a few days before the end of the month instead of after it.

The window itself is the second trap. From 1988 to 2025 the standard four days give a gap that could be chance, while a window from the fourth last day to the third looks like a real effect. But picking that window after seeing which days did well is fitting the noise, and with dozens of calendar rules tested on the same data, [Ryan Sullivan, Allan Timmermann and Halbert White](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} showed that a few will look significant by chance. Ariel's own wider window, from the last day to the ninth, gave nothing at all after 1988: 0.04% against 0.04%.

The early result passes a check of its own. Without the December and January turns, 1950 to 1987 still gives 0.14% against 0.01%, so the pattern is more than the [January effect](/articles/january-effect) under another name.

## What This Means for Rebalancing Dates

For six decades the US stock market earned most of its price gain around the turn of the month, and from 1950 to 1987 about 90% of the S&P 500's rise came on a fifth of the sessions. The gap held through the 1990s in the US and until about 2012 elsewhere. From 2013 to 2025 none of the twelve markets showed a lead that stands apart from chance.

For a professional this is a question for the calendar of trades that have to happen anyway. A monthly rebalance, a pension contribution or a fund subscription at the end of the month used to buy just before the best days. In the later data that advantage is gone, so the date can be chosen on trading costs and liquidity. As a strategy the pattern lost against holding the US market by 4.6 percentage points a year from 1988 to 2025, in line with the textbook: most of the return on shares goes to those who stay invested. A backtest that times the turn of the month should show its result per decade as well as over the whole period.

The series to watch is the return at the turn of the month against the other days over a rolling ten years, per market, with the window fixed in advance. A lead of about 0.15 percentage points a day in most markets at once, as from 2000 to 2012, would mean the old effect is back. A few hundredths of a point, as in the S&P 500 from 2000 to 2025, is too small to trade on after costs.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from January 1950 to December 2025 and those of eleven other stock indices from November 1999 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill. The turn of the month is the last trading day of a month and the first three of the next, counted on each index's own trading dates.

**What I did to it:** I left out the rows on which an index repeated the previous close without volume, which Yahoo Finance adds on holidays. An unchanged close with volume is an ordinary trading day. A first or last month that the data doesn't cover in full is left out of the tests. The averages come from a regression on a turn-of-the-month dummy with Newey-West standard errors, and I call a gap too large to be chance from a t-statistic of 2. For the eleven markets outside the US I averaged the gaps per index, with errors that cluster by date, over two equal halves of the period. The t-statistics are in the charts' notes. For the rule I held French's market at the turn of the month and his bill rate on all other days.

**Limits:** index returns are before costs and taxes. The rule is only a test, since nobody could have run it at index level before index funds and futures existed. Until 1952 the New York Stock Exchange also traded on most Saturdays, which count as trading days in French's data. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the turn-of-the-month test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988). Joseph Ogden, [Turn-of-Month Evaluations of Liquid Profits and Stock Returns: A Common Explanation for the Monthly and January Effects](https://doi.org/10.1111/j.1540-6261.1990.tb02435.x){:target="_blank"} (Journal of Finance, 1990). John McConnell and Wei Xu, [Equity Returns at the Turn of the Month](https://doi.org/10.2469/faj.v64.n2.11){:target="_blank"} (Financial Analysts Journal, 2008).

{% include ft-charts-script.html %}