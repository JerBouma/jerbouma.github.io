---
title: "The Turn-of-the-Month Effect"
seo_title: "Turn-of-the-Month Effect in Stocks: Tested From 1926 to 2025"
date: 2027-11-23 15:00:00 +0100
last_modified_at: 2027-03-11
permalink: /articles/turn-of-the-month-effect
excerpt: "From 1950 to 1987 four days around the turn of each month carried about nine-tenths of the S&P 500's price gain. Once the pattern was published it faded, and from 2013 to 2025 none of 12 stock markets showed it clearly."
description: "The turn-of-the-month effect tested from 1926 to 2025: four days a month once carried nine-tenths of the S&P 500's gain, and from 2013 the pattern was gone."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Four days around the end of the month once earned nearly all of the US stock market's price gain. After the pattern was published in 1987 and 1988 it faded, first in the US and by 2013 in other markets too."
key_points:
  - "From 1950 to 1987 the last trading day of each month and the first three of the next carried about nine-tenths of the S&P 500's price gain, on a fifth of the trading days."
  - "In the US the pattern faded after 2000. In eleven other stock markets it held until about 2012, and from 2013 to 2025 none of them showed it clearly."
  - "Holding US shares only on those four days beat holding them every day until 1987, and fell far behind after 1988, even before trading costs."
cover:
  image: /assets/images/articles/turn-of-the-month-effect/cover.jpg
  alt: "Black-and-white photograph of coal miners in hats and work shirts sitting on the wooden edge of a company store porch, two men in the middle talking, others beside and behind them."
  credit: "Miners on the front porch of the company store on a Sunday morning payday, Clover Gap Mine, Harlan County, Kentucky, Russell Lee, 1946, public domain (U.S. National Archives, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Miners_on_the_front_porch_of_the_company_store_on_a_Sunday_morning_payday._P_V_%26_K_Coal_Company,_Clover_Gap_Mine..._-_NARA_-_541328.jpg"
  position: "50% 35%"
  creator: "Russell Lee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Every month has a turn: its last trading day and the first three trading days of the next one. From 1950 to 1987 those four days, about a fifth of all trading days, carried about nine-tenths of the S&P 500's price gain. On the other days it gained almost nothing on average.

Does the stock market still earn its return around the turn of the month? In American data it did for many decades, and after that the lead of those days over the other days shrank until it could simply be chance. Outside the US the pattern lasted until about 2012, and from 2013 to 2025 nothing clear was left of it there either.

In theory a pattern like this shouldn't last. The turn of the month comes twelve times a year on known dates, so in an efficient market investors would buy a few days earlier until the extra return is gone. The years before 1988 go against that idea and the later years are in line with it. The test is only about when in the month the return came in, and it says nothing against holding shares for the long run. I use the daily closing prices of the S&P 500 from 1950, Kenneth French's daily US market returns from 1926 and eleven other stock indices from 2000, all to December 2025.

## Before 1988 Four Days a Month Earned Nine-Tenths of the Gain

[Robert Ariel](https://doi.org/10.1016/0304-405X(87)90066-3){:target="_blank"} described the pattern in the Journal of Financial Economics in March 1987: US stocks rose in the first half of the month, counted from the last trading day of the month before, and barely at all in the second half. In October 1988 [Josef Lakonishok and Seymour Smidt](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} used 90 years of the Dow Jones Industrial Average to narrow it to the last trading day and the first three of the next month, the window I use here. The papers came out at the end of a long stretch in which those days did almost all the work:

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

**From 1950 to 1987 the S&P 500 gained 0.14% on the average turn-of-the-month day and close to nothing on the other days.** That gap is far too large to be chance. Without those four days a month the index would hardly have risen at all over 38 years.

From 1988 to 2025 the turn of the month still did a little better than the other days, but by a gap that could simply be chance. The other days had started to pay as well, so leaving out the turn of the month no longer meant leaving out the gain.

## The Gain Moved From the Last Day to the First

A window of four days is a choice, and it is worth checking day by day whether it still fits. In the later years the gain moved:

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

**Up to 1987 the last trading day of the month was one of the best days of all. From 1988 it earned almost nothing, while the first day of the new month became the best day.** Part of the gain also moved a few days earlier, to the days before the window the papers had drawn.

A note of caution is due here. Each of these averages rests on about 450 days, so a single day with a large move, such as the sharp fall of 26 October 1987, a week after Black Monday, can change it noticeably. What holds up is that from 1988 the gain still came near the turn of the month, but spread over more days.

## In the US the Gap Faded After 2000

[John McConnell and Wei Xu](https://doi.org/10.2469/faj.v64.n2.11){:target="_blank"} took the test back to 1926 in the Financial Analysts Journal in 2008. In US market returns up to 2005 they concluded that "investors received no reward for bearing market risk except at turns of the month". Kenneth French's daily returns for the whole US market cover the same years and give nearly the same result. Decade by decade, the lead held for a long time and then shrank:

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

**From the late 1920s to the 1990s the turn of the month earned far more than the other days in every decade. From 2000 that lead shrank to a fraction of what it had been, and from 2010 the other days earned about as much.** The fade came about a decade after the papers, since the 1990s still showed a clear lead.

My reading is that investors traded the pattern away once it was known and cheap to trade, but the data only dates the change and can't name its cause. [Joseph Ogden](https://doi.org/10.1111/j.1540-6261.1990.tb02435.x){:target="_blank"} tied the effect to the way payments in the US are made at the turn of each calendar month, which leaves investors with cash to put into shares. McConnell and Xu, however, found that month-end trading volume and fund flows didn't explain it.

## Outside the US the Pattern Held Until 2012

McConnell and Xu found the effect in most of the countries they tested, so it was never only American. In twelve stock markets, the years from 2000 to 2012 look nothing like the years after:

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

**From 2000 to 2012 the turn of the month beat the other days in all 12 markets. From 2013 to 2025 it did so in only two, Hong Kong and India, and there by gaps that could simply be chance.** Stock markets move together, so twelve markets are not twelve separate tests, but even with that taken into account the early lead is too large to be chance.

The change came mostly from the other days. From 2000 to 2012, a period with two large bear markets, the other days earned nothing or lost a little on average, and from 2013 to 2025 they earned money in every one of the twelve markets. I split the period into two equal halves, so 2012 is where I cut the data, and the fade itself may have started somewhat earlier or later.

## Trading the Four Days Paid Until 1987, Then Fell Behind

With a pattern this large, a simple rule would be to own US shares only at the turn of the month and keep the money in Treasury bills on all other days. That rule did very differently before and after the papers:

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

**From 1926 to 1987 the rule returned about 11% a year before costs, against about 9% for holding the market every day. From 1988 to 2025 it returned about 7% a year, against more than 11% for holding.** After 1988 the other days earned too much to leave out.

Costs make it worse, because the rule buys and sells every month, which adds up to 24 trades a year. At best the pattern was a reason to place a planned purchase a few days before the end of the month instead of after it.

The choice of days is another trap. After 1988 a slightly wider window, picked after seeing which days did well, still makes the effect look real. But that is fitting the rule to chance moves in the data. [Ryan Sullivan, Allan Timmermann and Halbert White](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} showed that when dozens of calendar rules are tested on the same data, a few will look significant by chance. The early result does pass one check. Without the December and January turns the years 1950 to 1987 give the same result, so the pattern is more than the [January effect](/articles/january-effect) under another name.

## What This Means for Rebalancing Dates

For decades the US stock market earned far more on four days around the turn of each month than on the other days. The pattern held through the 1990s in the US and until about 2012 elsewhere. From 2013 to 2025 none of the twelve markets showed a lead that stands apart from chance.

For a professional this is a question for the calendar of trades that have to happen anyway. Money from a monthly rebalance, a pension contribution or a fund subscription that went in at the end of the month used to arrive just before the best days. In the later data that advantage is gone, so the date can be chosen on trading costs and liquidity. As a strategy the pattern lost against simply holding the US market after 1988, which is in line with the textbook: most of the return on shares goes to those who stay invested. A backtest (a test of a rule on past data) of a turn-of-the-month strategy should show its result per decade, next to the result over the whole period.

The series to watch is the return at the turn of the month against the other days over rolling ten-year periods, per market, with the four days fixed in advance. A clear lead in most markets at once, as from 2000 to 2012, would mean the old effect is back.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from January 1950 to December 2025 and those of eleven other stock indices from November 1999 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill. The turn of the month is the last trading day of a month and the first three of the next, counted on each index's own trading dates.

**What I did to it:** I left out the rows on which an index repeated the previous close without volume, which Yahoo Finance adds on holidays. An unchanged close with volume is an ordinary trading day. A first or last month that the data doesn't cover in full is left out of the tests. The averages come from a regression on a turn-of-the-month dummy with Newey-West standard errors, and I call a gap too large to be chance from a t-statistic of 2. For the eleven markets outside the US I averaged the gaps per index, with errors that cluster by date, over two equal halves of the period. The t-statistics are in the charts' notes. For the rule I held French's market at the turn of the month and his bill rate on all other days.

**Limits:** index returns are before costs and taxes. The rule is only a test, since nobody could have run it at index level before index funds and futures existed. Until 1952 the New York Stock Exchange also traded on most Saturdays, which count as trading days in French's data. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the turn-of-the-month test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988). Joseph Ogden, [Turn-of-Month Evaluations of Liquid Profits and Stock Returns: A Common Explanation for the Monthly and January Effects](https://doi.org/10.1111/j.1540-6261.1990.tb02435.x){:target="_blank"} (Journal of Finance, 1990). John McConnell and Wei Xu, [Equity Returns at the Turn of the Month](https://doi.org/10.2469/faj.v64.n2.11){:target="_blank"} (Financial Analysts Journal, 2008).

{% include ft-charts-script.html %}