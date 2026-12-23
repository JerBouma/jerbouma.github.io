---
title: "The Pre-Holiday Effect"
seo_title: "Pre-Holiday Effect in Stocks: Tested From 1926 to 2025"
date: 2027-09-28 15:00:00 +0200
last_modified_at: 2027-02-25
permalink: /articles/pre-holiday-effect
excerpt: "From 1950 to 1989 the S&P 500 gained about eleven times as much on the day before a market holiday as on an ordinary day. After the pattern was published the gap shrank, and from 1990 to 2025 it could simply be chance."
description: "The pre-holiday effect tested from 1926 to 2025: US stocks gained far more on the day before a market holiday until 1989, and after the pattern was published it faded, in other markets from about 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "For decades the last trading day before a market holiday, about nine days a year, earned a third of the stock market's price gain. Two papers made the pattern known around 1990, and after that it mostly faded."
key_points:
  - "From 1950 to 1989 the S&P 500 gained about eleven times as much on the day before a holiday as on an ordinary day, and those few days carried about a third of its price gain."
  - "After the pattern was published the gap shrank. In the US from 1990 to 2025 it could simply be chance, and in eleven other markets it faded from about 2013."
  - "Holding shares only on the day before a holiday returned 5.9% a year from 1926 to 2025, against 10.2% for holding them every day."
cover:
  image: /assets/images/articles/pre-holiday-effect/cover.jpg
  alt: "Watercolour of a Swedish family's Christmas Eve: a girl in an apron carrying a wooden tankard in front of a row of children, a long table laid with a ham, candelabras and glasses, a fire in the hearth and an old man in an armchair at the far end."
  credit: "Christmas Eve (Julaftonen), Carl Larsson, 1904 to 1905, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Julaftonen_av_Carl_Larsson_1904.jpg"
  position: "50% 45%"
  creator: "Carl Larsson"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1950 to 1989 the S&P 500 gained 0.27% on the average trading day before a market holiday. On an ordinary day it gained 0.02%, so the last session before Christmas, Thanksgiving or Labor Day earned about eleven times as much.

Do stocks still rise before holidays? In American data they did for most of the 20th century, by a wide margin. After two papers made the pattern known around 1990, the gap between those days and ordinary ones shrank until it could simply be chance. Outside the US it lasted longer, but from about 2013 little of it was left there either.

In theory this pattern shouldn't exist. Holidays are known years in advance, so in an efficient market, where prices already reflect what is known, investors would buy a day earlier until the extra return was gone. The years up to 1989 go against that idea, and the years since fit it well. The test is about single days and says nothing against holding shares for the long run, which earned far more than the holiday rule tested further down. I use the daily closing prices of the S&P 500 from 1950, Kenneth French's daily returns of the whole US market from 1926 and eleven other stock indices from 2000, all to December 2025.

## Before 1990 the Day Before a Holiday Earned Far More Than an Ordinary Day

[Josef Lakonishok and Seymour Smidt](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} found the pattern in 1988, in 90 years of the Dow Jones Industrial Average. Two years later [Robert Ariel](https://doi.org/10.1111/j.1540-6261.1990.tb03731.x){:target="_blank"} wrote that "over one third of the total return" of the market was earned on the eight or so trading days a year that came before a holiday closing. A pre-holiday day here is the last trading day before a weekday on which the exchange is shut. The S&P 500 on those days and on all others, before and after the two papers:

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

**From 1950 to 1989 the S&P 500 gained 0.27% on the average day before a holiday and 0.02% on the other days, a gap far too large to be chance.** Those days were fewer than one session in 25, yet they carried about a third of the index's price gain. The same data for Ariel's own years gives much the same result, so his finding holds up.

From 1990 to 2025 the day before a holiday still did a little better, at 0.09% against 0.04%. With only about nine such days a year, that difference could simply be chance.

## The Gap Narrowed After the 1980s

The S&P 500 series starts in 1950, because only from then on does its volume data show which dates in the file are holidays. Kenneth French's daily returns of the whole US market go back to 1926, which shows how old the pattern is and when it faded:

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

**In every decade from the 1920s to the 1980s the day before a holiday earned far more than an ordinary day, and by the 2010s the gap was gone.** The largest gaps came in the 1920s and 1930s, so the pattern was much older than the papers that described it.

It didn't stop the moment it was published. The 1980s, when the papers were written, were still strong, and the 1990s and 2000s much weaker. The years from 2020 were strong again, but on too few days to say much. The data shows when the gap narrowed, but not why. Traders may have bought a day earlier until it was gone, or the reasons behind it faded, such as short sellers closing their positions before a long weekend.

## Labor Day Lost Its Lead While Good Friday Kept It

Ariel found that the effect wasn't driven by one holiday. The S&P 500 on the day before each US exchange holiday:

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

**Before 1990 the day before almost every holiday did well, and after 1990 only Good Friday still stood out.** The long weekends led in the early years. The Friday before Labor Day gained about half a percent on average before 1990 and almost nothing after it. The Thursday before Good Friday went the other way and did even better after 1990. The day before New Year turned from a gain into a loss. That day is also caught up in year-end selling and the [January effect](/articles/january-effect).

Each bar averages one day a year, about 30 to 40 days in all, so a single crash or rally can move it a lot. The differences between holidays are mostly noise. The broad decline from one period to the next is the part that holds up.

## Outside the US the Pattern Faded Later

If the pattern is real, it should also show up in other markets, which have their own holidays. [Chan-Wung Kim and Jin-Woo Park](https://doi.org/10.2307/2331196){:target="_blank"} also found it in Britain and Japan, in a study from 1994, on their own holidays and not only the American ones. Twelve stock indices from 2000 to 2025, each on the day before a local exchange holiday and on other days:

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

**From 2000 to 2025 the day before a holiday did better than an ordinary day in 11 of the 12 markets, with Japan the exception.** In Germany, Britain and Hong Kong the gap was too large to be chance. In each of the others it could be chance.

These markets move together, so eleven out of twelve is weaker evidence than it sounds, and the full period hides a change halfway. From 2000 to 2012 the day before a holiday earned about 0.2% more than an ordinary day in the eleven markets outside the US. From 2013 to 2025 the difference was close to zero.

So the pattern faded there too, only later than in the US. A note of caution is due, though. The first half includes the large swings of 2008 and 2009, and Christmas and Easter close many exchanges at once. When each date counts only once, however many exchanges were closed on it, the gap over the whole period could be chance.

## A Few Days a Year Can't Replace the Rest

With a gap as large as the one before 1990, a simple rule would be to buy at the close two days before a holiday, sell at the close the day before and hold Treasury bills on all other days. What became of one dollar held in the US market every day, of one that followed this rule and of one left in bills, all before costs:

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

**From 1926 to 2025 the rule returned 5.9% a year before costs, against 10.2% for simply holding the market.** The rule was in shares on only a handful of days and missed the other 240 or so trading days a year, and over a century those days earned most of what shares paid above bills.

The later American gap also rests on a few days. Without its five largest pre-holiday gains, two of them in the crisis of 2008 and 2009, the day before a holiday after 1990 did no better than an ordinary day. Before 1990 the same check hardly changes the result, so the early effect was broad.

With dozens of calendar rules tested on the same data, a few will seem to work by chance, as [Ryan Sullivan, Allan Timmermann and Halbert White](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} showed. That is why the years after publication and the other markets count for more than the original test.

## What This Means for Execution Calendars

For most of the 20th century the US stock market earned a large share of its price gain on the day before a holiday. After Lakonishok, Smidt and Ariel published it, the American gap shrank until it could simply be chance. In the other markets it lasted until about 2012 and faded after that.

Holding shares only on those days gave up more than four percentage points a year against holding the market, so for a professional the pattern is at most a question of when to place a trade. It can matter for a trade that has to happen anyway around a holiday, such as rebalancing a portfolio or investing new money, which can be done before or after the holiday. Even there the American gap after 1990 was about 0.05% a day, far less than the market moves on an ordinary day.

The figure to watch is the gap between the day before a holiday and other days over a rolling ten years, per market. I would call the old effect back if the gap returned to about a quarter of a percent a day, as in the US before 1990, in several markets at once and without leaning on a few large days. Ten years hold only about 90 pre-holiday days per market, so a smaller gap says very little.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from January 1950 to December 2025 and those of eleven other stock indices from January 2000 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill. A pre-holiday day is a trading day followed by a regular trading weekday on which the market didn't trade, read from the dates themselves.

**What I did to it:** I left out the rows on which an index repeated the previous close without volume, which Yahoo Finance adds on holidays. An unchanged close with volume is an ordinary trading day. I named each US holiday by the date of the first missing weekday and left out the closures the exchange no longer keeps and the one-off ones, such as the Wednesdays of 1968 and 9 January 2025, from the chart per holiday, though they stay in the other figures. The averages come from a regression on a pre-holiday dummy with Newey-West standard errors, and I call a gap too large to be chance from a t-statistic of 2. For the eleven markets outside the US I averaged the gaps per index, with errors that cluster by date, and repeated it with each calendar day counted once. The t-statistics are in the charts' notes. For the rule I held French's market on pre-holiday days and his bill rate on all other days.

**Limits:** index returns are before costs and taxes. The rule is only a test, since nobody could have run it at index level before index funds existed. A day missing from a data source counts as a holiday too. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the pre-holiday test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Ariel, [High Stock Returns before Holidays: Existence and Evidence on Possible Causes](https://doi.org/10.1111/j.1540-6261.1990.tb03731.x){:target="_blank"} (Journal of Finance, 1990). Chan-Wung Kim and Jin-Woo Park, [Holiday Effects and Stock Returns: Further Evidence](https://doi.org/10.2307/2331196){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1994). Ryan Sullivan, Allan Timmermann and Halbert White, [Dangers of Data Mining: The Case of Calendar Effects in Stock Returns](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} (Journal of Econometrics, 2001).

{% include ft-charts-script.html %}
