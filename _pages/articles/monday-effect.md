---
title: "The Monday Effect"
seo_title: "Monday Effect in Stocks: Tested From 1927 to 2025"
date: 2027-08-31 15:00:00 +0200
last_modified_at: 2027-02-18
permalink: /articles/monday-effect
excerpt: "US shares lost money on the average Monday for at least half a century, from the 1920s to the 1980s. After Kenneth French published the pattern in 1980 it lasted about another decade, and since 1990 Monday has done about as well as any other day."
description: "The Monday effect tested from 1927 to 2025: US shares lost money on the average Monday until the 1980s, and since 1990 the weekend effect has been gone."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "For at least half a century American shares lost money over the average weekend. Then the pattern was published, and within two decades it was hard to find."
key_points:
  - "From the 1920s to the 1980s US shares lost money on the average Monday and gained on the other weekdays, by far too much to be chance."
  - "The pattern lasted about ten years after it was published in 1980. Since 1990 Monday has done about as well as the other days in the US market."
  - "Selling every Friday and buying back on Monday beat holding the market only before trading costs, even when the pattern was strongest."
cover:
  image: /assets/images/articles/monday-effect/cover.jpg
  alt: "Pointillist painting of Parisians spending a sunny Sunday afternoon on a riverside lawn, with parasols, top hats, a dog and a monkey on a leash, and sailing boats on the Seine."
  credit: "A Sunday on La Grande Jatte, Georges Seurat, 1884 to 1886, public domain (Art Institute of Chicago, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Georges_Seurat_-_A_Sunday_on_La_Grande_Jatte_--_1884_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "Georges Seurat"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1953 to 1979 the S&P 500 lost 0.15% on the average Monday and gained 0.07% on the average other weekday. That looks small, but over a year of Mondays the weekends cost the index roughly 7% of its price.

Do stocks fall on Mondays? They did for at least half a century, from the 1920s to the 1980s, and then the pattern faded. Since 1990 the average Monday has done about as well as the other days, and the small gap that is left could simply be chance.

In theory a Monday should earn at least as much as any other day, because whoever holds shares over the weekend carries the risk for three days instead of one. And a loss that everyone can see coming should disappear once people trade on it. The decades up to the 1980s don't fit the first of these ideas, since Monday lost money while the other days gained. From 1990 on that loss is gone, which is in line with the second. The test is about single days only. It says nothing against holding shares for the long run, since the market rose over these years with its Mondays included. I use the daily closing prices of the S&P 500 from 1953, Kenneth French's daily US market returns from 1927 and eleven other stock indices from 2000, all to December 2025.

## Mondays Lost Money Before French Published

[Frank Cross](https://doi.org/10.2469/faj.v29.n6.67){:target="_blank"} described the pattern in 1973, and [Kenneth French](https://doi.org/10.1016/0304-405X(80)90021-5){:target="_blank"} turned it into a test in 1980. A Monday's return runs from Friday's close, so it covers three days. If shares earn their return with the calendar, a Monday should earn about three times an ordinary day, and if they earn it with trading time, the same as any other day. French found that in US stocks from 1953 to 1977 Mondays earned less than either, and in fact lost money on average. The S&P 500 shows the same in the years up to his article, but not over the years since taken together:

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

**In the years up to French's article, the S&P 500 lost money on the average Monday and made money on the other days, by far too much to be chance.** There were more than 1,300 Mondays in those years, and the loss didn't come from a few bad weekends either: the typical Monday, the one in the middle, also lost money.

Over 1980 to 2025 as a whole the picture is different. The average Monday made a small gain, and the differences between the five weekdays became so small that they could simply be chance.

## The Loss Ran From the 1920s to the 1980s

French's data started in 1953, the year after the New York Stock Exchange stopped trading on Saturdays. The daily returns of the whole US market that he publishes go back to 1927, which adds a quarter of a century he didn't test. Decade by decade, Mondays lagged long before his sample began and for some time after it:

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

**In every decade from the 1920s to the 1980s the average Monday lost money, while the other days gained.** Before 1953 only a Sunday separated a Monday from the previous trading day, since the market was open on Saturdays, and Monday still lost money. So the loss came with the first day after a break in trading, however long that break was.

The pattern also didn't stop when French published it. Mondays still lost money in the 1980s, and only in the 1990s did the loss turn into a gain. Since then Monday has sometimes been the better and sometimes the worse day, and from 1990 to 2025 as a whole its gap to the other days could simply be chance. The data shows when the loss went away, but it can't tell whether investors traded it away or something else changed in how markets open after a weekend.

## Other Markets Show at Most a Small Monday Gap

A pattern that is real should also show up in other markets. I looked at twelve stock indices in North America, Europe and Asia from 2000 to 2025, which starts two decades after French's article:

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

**Since 2000 Monday was the weaker day in 11 of the 12 markets, but in each of them by so little that it could be chance.** Eleven out of twelve sounds convincing, but these markets move together on most days, so they are far from twelve separate tests. Taken together as one market, the Monday gap could simply be chance as well. My reading is that if a Monday shortfall is left, it is about a sixth of the old US gap, and 26 years of data are not enough to confirm it.

## Skipping Mondays Only Paid Before Costs

With a pattern this regular, a simple rule would be to sell at Friday's close, hold Treasury bills over the weekend and buy back at Monday's close. Before 1980 that rule ran far ahead of simply holding the market, as long as trading was free:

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

**From 1953 to 1979 the rule earned almost twice as much a year as holding the market, but only before costs.** It trades about a hundred times a year, so small costs add up fast, and at more than 0.08% per trade the lead was gone. Until May 1975 commissions on the New York Stock Exchange were fixed, and for most investors a trade cost far more than that.

After 1980 the rule stayed only a little ahead before costs, and for a different reason. Most of its lead came from the interest on the bills it held on Mondays and from missing one day, [Black Monday](/articles/black-monday-1987) in October 1987, when the US market fell 17%. After costs it fell well behind holding: it broke even only at 0.01% per trade, which leaves no room even for the gap between the price to buy and the price to sell.

## What This Means for Trade Timing

From the 1920s to the 1980s the US stock market lost money on the average Monday. The loss lasted about a decade after French published it, and since 1990 it has been gone from the US data. In twelve markets since 2000 Monday was at most a little weaker, by too little to tell from chance.

For a professional this is a question of execution. Trading in and out every weekend never paid at the costs most investors faced, even when the pattern was strongest. It can matter a little for the timing of a trade that has to happen anyway, such as a rebalance or a cash flow that can go on Friday or on Monday, but the gap left is far smaller than what a market moves on an ordinary day.

The series to watch is the average Monday against the other weekdays over a rolling ten years. The old effect would be back if Monday fell behind again by as much as before 1980, about 0.2 percentage points a day, and did so in several markets at once. The gaps since 1990 are nowhere near that.

### Data and method

**Source:** the S&P 500's daily closing prices from January 1953 to December 2025 and those of eleven other stock indices from January 2000 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. A Monday's return runs from the close of the previous trading day, usually the Friday, and from the Saturday before 1953 in French's data. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I left out days on which an index didn't move from the previous close, which are mostly holidays in the Yahoo Finance histories, so a Monday holiday counts as no Monday at all. The weekday averages of the S&P 500 come from a regression on a dummy per weekday with Newey-West standard errors. The comparison of Monday with the other four days uses a t-value that allows for different variances, and I call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. For the twelve markets together I tested their average return per day as one series. For the rule I held French's market on Tuesday to Friday and his bill rate on Mondays. The 0.05% per trade is an assumption, not a measured cost.

**Limits:** index returns are before costs and taxes. The rule is only a test, since nobody could have run it at index level before index funds and futures existed. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the day-of-week test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kenneth French, [Stock Returns and the Weekend Effect](https://doi.org/10.1016/0304-405X(80)90021-5){:target="_blank"} (Journal of Financial Economics, 1980). Michael Gibbons and Patrick Hess, [Day of the Week Effects and Asset Returns](https://doi.org/10.1086/296147){:target="_blank"} (Journal of Business, 1981). Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988).

{% include ft-charts-script.html %}
