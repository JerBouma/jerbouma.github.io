---
title: "The Monday Effect"
seo_title: "Monday Effect in Stocks: Tested From 1927 to 2025"
date: 2027-02-18 15:00:00 +0100
last_modified_at: 2027-02-18
permalink: /articles/monday-effect
excerpt: "From 1953 to 1979 the S&P 500 lost 0.15% on the average Monday and gained 0.07% on the other weekdays. After Kenneth French published the pattern in 1980 it lasted another decade, and from 1990 to 2025 the average US Monday gained 0.03%."
description: "The Monday effect tested from 1927 to 2025: the S&P 500 lost 0.15% on the average Monday from 1953 to 1979, and after 1980 the weekend effect faded."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "For half a century American shares fell over the weekend more often than not. Then the pattern was published, and within two decades it was hard to find."
key_points:
  - "From 1953 to 1979 the S&P 500 lost 0.15% on the average Monday and gained 0.07% on the average other weekday, and it closed lower on 57% of Mondays."
  - "From 1990 to 2025 the average Monday in the US market gained 0.03% against 0.05% on the other days, a difference that could simply be chance."
  - "The limit is cost: before 1980 a rule that left the US market every weekend broke even at a cost of 0.08% per trade, and from 1980 to 2025 at 0.01%."
cover:
  image: /assets/images/articles/monday-effect/cover.jpg
  alt: "Pointillist painting of Parisians spending a sunny Sunday afternoon on a riverside lawn, with parasols, top hats, a dog and a monkey on a leash, and sailing boats on the Seine."
  credit: "A Sunday on La Grande Jatte, Georges Seurat, 1884 to 1886, public domain (Art Institute of Chicago, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Georges_Seurat_-_A_Sunday_on_La_Grande_Jatte_--_1884_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "Georges Seurat"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1953 to 1979 the S&P 500 lost 0.15% on the average Monday. On the average Tuesday to Friday it gained 0.07%, and it closed lower on 57% of Mondays against 44% of the other days.

Do stocks fall on Mondays? They did for at least half a century, in American data from the 1920s to the 1980s, and then the pattern faded: from 1990 to 2025 the average Monday in the US market gained 0.03% against 0.05% on the other days, a gap that could simply be chance.

In theory a Monday should earn at least as much as any other day, because an investor who holds shares over the weekend carries the risk for three days instead of one. And a loss that everyone can see coming should disappear once people trade on it. The decades up to the 1980s go against the first idea, and the years from 1990 on are in line with the second. The test is about single days only. It says nothing against holding shares for the long run, since the market rose over these years with its Mondays included. I use the daily closing prices of the S&P 500 from 1953, Kenneth French's daily US market returns from 1927 and eleven other stock indices from 2000, all to December 2025.

## Mondays Lost 0.15% From 1953 to 1979

[Frank Cross](https://doi.org/10.2469/faj.v29.n6.67){:target="_blank"} described the pattern in the Financial Analysts Journal of November 1973, and [Kenneth French](https://doi.org/10.1016/0304-405X(80)90021-5){:target="_blank"} turned it into a test in the Journal of Financial Economics of March 1980. If returns build up with calendar time, a Monday, which spans three days, should earn three times an ordinary day. If they build up with trading time, it should earn the same as the others. French found that in US stocks from 1953 to 1977 it earned less than either, and that Mondays even lost money on average. The average return of the S&P 500 per weekday, before and after French's article:

{% capture code_weekdays %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1953-01-01", end_date="1979-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the average return per weekday, with Newey-West standard errors and the test that all weekdays share one average
calendar_effects = toolkit.technicals.get_calendar_effects(effect="day_of_week")

# Mondays against Tuesday to Friday, and how often each closed higher
historical = toolkit.get_historical_data(period="daily")
close = historical["Close"].dropna()  # one ticker without a benchmark gives plain columns
returns = close[close.diff() != 0].pct_change().dropna()  # leaves out the holiday rows
monday = returns[returns.index.dayofweek == 0]
other = returns[returns.index.dayofweek != 0]
t_value = (monday.mean() - other.mean()) / np.sqrt(monday.var() / len(monday) + other.var() / len(other))
share_up = (monday > 0).mean(), (other > 0).mean()

# the same for 1980 to 2025
toolkit_after = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
calendar_effects_after = toolkit_after.technicals.get_calendar_effects(effect="day_of_week")
```
{% endcapture %}
{% include ft-chart.html id="mon-weekdays" src="/assets/data/article-charts.json" label="Average daily return of the S&P 500 per day of the week, 1953 to 1979 and 1980 to 2025" code=code_weekdays mcp="Is there a day-of-week effect in the S&P 500 index ^GSPC between January 1953 and December 1979, and what was the average return on each weekday?" %}

**From 1953 to 1979 the S&P 500 lost 0.15% on the average Monday, while Tuesday to Friday gained 0.07%.** With more than 1,300 Mondays in those years, that difference is far too large to be chance. Fridays were the best day, at 0.11%. Over a year of about 49 Mondays, the weekends cost the index roughly 7% in price.

The second tab is the same calculation for 1980 to 2025. Monday moves up to 0.01%, and Tuesday and Wednesday become the best days at 0.07%. The differences between the five weekdays are now so small that they could simply be chance.

## The Loss Ran From the 1920s to the 1980s

French's data started in 1953, the year after the New York Stock Exchange stopped trading on Saturdays. Kenneth French's daily returns of the whole US market go back to 1927, Saturdays included, which adds 26 years that were not in his sample. The average daily return of the US market on Mondays and on Tuesday to Friday, per decade:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
market = (factors["Mkt-RF"] + factors["RF"]).loc["1927-01-01":"2025-12-31"]
market.index = market.index.to_timestamp()

# Mondays against Tuesday to Friday, per decade
weekday = market.index.dayofweek
monday = market[weekday == 0]
other = market[(weekday >= 1) & (weekday <= 4)]
monday_per_decade = monday.groupby(monday.index.year // 10 * 10).mean()
other_per_decade = other.groupby(other.index.year // 10 * 10).mean()

# the Saturdays until the exchange stopped trading on them in 1952
saturdays = market.loc[:"1952"][market.loc[:"1952"].index.dayofweek == 5]
before_1953 = monday.loc[:"1952"].mean(), other.loc[:"1952"].mean(), saturdays.mean()
```
{% endcapture %}
{% include ft-chart.html id="mon-decades" src="/assets/data/article-charts.json" label="Average daily return of the US stock market on Mondays and on Tuesday to Friday per decade, 1927 to 2025" code=code_decades mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the average return on Mondays and on Tuesday to Friday in each decade between January 1927 and December 2025?" %}

**In every decade from the 1920s to the 1980s the average Monday lost money, and from 1990 to 2025 it gained 0.03%.** From 1927 to 1952 Mondays lost 0.20% on average, more than in French's own sample, even though a Monday then only covered the Sunday. The Saturdays before it gained 0.14%. So the loss came with the first day after a break in trading, however long that break was.

The pattern didn't stop right after French's article. The 1980s still had an average Monday loss of 0.11%, and that decade alone is enough to keep Mondays clearly behind the other days in this market when you look at 1980 to 2025 as a whole. The 1990s turned the loss into a gain of 0.10%, the 2000s and 2010s came close to zero, and from 2020 to 2025 Monday was the better day again, at 0.11%.

From 1990 to 2025 the other days averaged 0.05%, and the distance to Monday's 0.03% could simply be chance. The data shows when the loss went away, but it can't tell whether investors traded the pattern away or something else changed in how markets open after a weekend.

## Monday Was Weaker in 11 of 12 Markets, but Too Little to Stand Out

A pattern that is real should also show up in other markets. The years from 2000 to 2025 start two decades after French's article. The average Monday and the average Tuesday to Friday of twelve stock indices:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"][indices]

table, all_returns = {}, {}
for ticker in indices:
    prices = close[ticker].dropna()
    returns = prices[prices.diff() != 0].pct_change().dropna().loc["2000":"2025"]  # leaves out local holidays
    monday = returns[returns.index.dayofweek == 0]
    other = returns[returns.index.dayofweek != 0]
    t_value = (monday.mean() - other.mean()) / np.sqrt(monday.var() / len(monday) + other.var() / len(other))
    table[ticker] = {"Monday": monday.mean(), "Tuesday to Friday": other.mean(), "t-value": t_value}
    all_returns[ticker] = returns
table = pd.DataFrame(table).T

# the twelve together, as the average return per day
together = pd.DataFrame(all_returns).mean(axis=1)
monday, other = together[together.index.dayofweek == 0], together[together.index.dayofweek != 0]
t_value_together = (monday.mean() - other.mean()) / np.sqrt(monday.var() / len(monday) + other.var() / len(other))
```
{% endcapture %}
{% include ft-chart.html id="mon-markets" src="/assets/data/article-charts.json" label="Average daily return of twelve stock indices on Mondays and on Tuesday to Friday, 2000 to 2025" code=code_markets mcp="Is there a day-of-week effect in the CAC 40 ^FCHI, the IBEX 35 ^IBEX and the KOSPI ^KS11 between January 2000 and December 2025, and how did the average Monday return compare with the other weekdays?" %}

**From 2000 to 2025 Monday was the weaker day in 11 of the 12 indices, by a median 0.04 percentage points.** In six of them the average Monday was below zero, with the IBEX 35 lowest at -0.05%. The DAX is the exception, with Monday and the other days both at 0.03%. The gap is widest in the KOSPI, at 0.10 percentage points, and even there it could be chance.

Eleven out of twelve sounds convincing, but these indices move together on most days, so they are far from twelve separate tests. Taken together as one average market, the Monday gap could simply be chance as well. My reading is that if a Monday shortfall is left, it is about a sixth of the US gap before 1980, and 26 years of data are not enough to confirm it.

## Skipping Mondays Only Paid Before Costs

With a pattern this regular, a simple rule would be to sell at Friday's close, hold Treasury bills over the weekend and buy back at Monday's close. The value of a dollar in the US market held every day, and with that rule, before costs and with 0.05% per trade:

{% capture code_skip %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors = factors.loc["1953-01-01":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

# out of the market on Mondays (sold at Friday's close, bought back at Monday's close), in Treasury bills instead
is_monday = market.index.dayofweek == 0
skip_mondays = pd.Series(np.where(is_monday, bills, market), index=market.index)
skip_mondays_after_costs = skip_mondays - np.where(is_monday, 2 * 0.0005, 0)  # 0.05% on the sale and on the purchase


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


summary = pd.DataFrame({
    period: {
        "Held every day": per_year(market.loc[start:end]),
        "Out on Mondays": per_year(skip_mondays.loc[start:end]),
        "Out on Mondays after costs": per_year(skip_mondays_after_costs.loc[start:end]),
    }
    for period, (start, end) in {"1953 to 1979": ("1953", "1979"), "1980 to 2025": ("1980", "2025")}.items()
}).T

# the cost per trade at which the rule breaks even, with about 49 Mondays a year
mondays_per_year = is_monday[: (market.index.year <= 1979).sum()].sum() / 27
break_even = ((1 + summary.loc["1953 to 1979", "Out on Mondays"]) / (1 + summary.loc["1953 to 1979", "Held every day"])) ** (1 / (2 * mondays_per_year)) - 1

# 1980 to 2025 without 19 October 1987
without_crash = market.loc["1980":"2025"].drop(pd.Timestamp("1987-10-19"))
skip_without_crash = skip_mondays.loc["1980":"2025"].drop(pd.Timestamp("1987-10-19"))
gap_without_crash = per_year(skip_without_crash) - per_year(without_crash)

# the S&P 500's average Monday from 1980 to 2025, with and without 19 October 1987
sp500_toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
close = sp500_toolkit.get_historical_data(period="daily")["Close"].dropna()
sp500 = close[close.diff() != 0].pct_change().dropna()
sp500.index = sp500.index.to_timestamp()
sp500_mondays = sp500[sp500.index.dayofweek == 0]
with_and_without = sp500_mondays.mean(), sp500_mondays.drop(pd.Timestamp("1987-10-19")).mean()
```
{% endcapture %}
{% include ft-chart.html id="mon-skip" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market held every day or out of the market on Mondays, before and after costs, 1953 to 2025" code=code_skip mcp="Using Kenneth French's daily US market return and one-month Treasury bill rate, what was the compound return per year from January 1953 to December 1979 and from January 1980 to December 2025 of holding the market every day, and of holding Treasury bills on Mondays and the market on the other days?" %}

**From 1953 to 1979 the rule returned 18.5% a year before costs against 9.6% for holding, and it broke even at a cost of 0.08% per trade.** It trades about 98 times a year, so small costs add up fast. Until May 1975 commissions on the New York Stock Exchange were fixed, and for most investors a round trip cost far more than 0.16%.

From 1980 to 2025 the rule still came out ahead before costs, at 13.4% a year against 12.2%, but the reason had changed. About 0.7 percentage points a year came from the bill interest earned on Mondays, and missing one day, 19 October 1987, when the market fell 17.4%, added most of the rest. Without that day the lead shrinks from 1.2 to 0.8 points. At 0.05% per trade the rule returned 8.1% a year, well behind holding. It broke even at 0.01% per trade, which leaves no room for a bid-ask spread.

That same Monday also moves the averages. The S&P 500 fell 20.5% on [Black Monday](/articles/black-monday-1987), and without it the average Monday from 1980 to 2025 rises from 0.01% to 0.02%. Before 1980 the loss didn't depend on a few bad days, since the median Monday from 1953 to 1979 also lost 0.11% while the median other day gained 0.08%.

## What This Means for Trade Timing

From the 1920s to the 1980s the US stock market lost money on the average Monday, in the S&P 500 0.15% from 1953 to 1979. After French's article the loss lasted another decade, and from 1990 to 2025 it was gone from the US data. In the twelve markets from 2000 to 2025 a shortfall of about 0.04 percentage points was left, which could simply be chance.

For a professional the pattern is a question of execution, since it never paid for trading in and out every weekend at the costs most investors faced, even in the decades when it was strongest. It can matter for the timing of a trade that has to happen anyway, such as a rebalance or a cash flow that can go on Monday or on Friday. Even there the median gap from 2000 to 2025 was only 4 basis points, far less than what a market moves on an ordinary day.

The series to watch is the average Monday against the other weekdays over a rolling ten years. The old effect would be back if Monday fell behind again by as much as before 1980, about 0.2 percentage points a day, and did so in several markets at once. The gaps from 1990 to 2025 are nowhere near that.

### Data and method

**Source:** the S&P 500's daily closing prices from January 1953 to December 2025 and those of eleven other stock indices from January 2000 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. A Monday's return runs from the close of the previous trading day, usually the Friday, and from the Saturday before 1953 in French's data. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I left out days on which an index didn't move from the previous close, which are mostly holidays in the Yahoo Finance histories, so a Monday holiday counts as no Monday at all. The weekday averages of the S&P 500 come from a regression on a dummy per weekday with Newey-West standard errors. The comparison of Monday with the other four days uses a t-value that allows for different variances, and I call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. For the twelve markets together I tested their average return per day as one series. For the rule I held French's market on Tuesday to Friday and his bill rate on Mondays. The 0.05% per trade is an assumption, not a measured cost.

**Limits:** index returns are before costs and taxes. The rule is only a test, since nobody could have run it at index level before index funds and futures existed. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the day-of-week test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kenneth French, [Stock Returns and the Weekend Effect](https://doi.org/10.1016/0304-405X(80)90021-5){:target="_blank"} (Journal of Financial Economics, 1980). Michael Gibbons and Patrick Hess, [Day of the Week Effects and Asset Returns](https://doi.org/10.1086/296147){:target="_blank"} (Journal of Business, 1981). Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988).

{% include ft-charts-script.html %}
