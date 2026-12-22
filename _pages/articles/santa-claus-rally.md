---
title: "The Santa Claus Rally"
seo_title: "Santa Claus Rally Statistics: Tested From 1926 to 2025"
date: 2026-12-22 15:00:00 +0100
last_modified_at: 2026-12-23
permalink: /articles/santa-claus-rally
excerpt: "For decades the S&P 500 rose about five times as much as usual in the last days of December and the first days of January. Since 1990 that Santa Claus rally has faded, in most other markets it went after 2013, and a year without it was no warning."
description: "The Santa Claus rally tested from 1926 to 2025: the seven days at the turn of the year beat ordinary days for decades, then faded in US shares after 1990 and in most other markets after 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Seven trading days at the turn of the year once earned five times an ordinary stretch, and an old Wall Street verse says a miss means trouble. Seventy-five year-ends of the S&P 500 test both claims."
key_points:
  - "From 1950 to 2025 the S&P 500 rose 1.3% on average in the last five trading days of December and the first two of January, about five times as much as any seven trading days in a row, and it ended higher in 58 of 75 year-ends."
  - "Since 1990 the lead in the S&P 500 has been small and rests on a few rebounds after a crash. In eleven other stock markets the rally lasted until 2013 and has mostly gone since."
  - "A window with a loss was no warning: in the rest of the year the S&P 500 did about as well after it as after a window with a gain."
cover:
  image: /assets/images/articles/santa-claus-rally/cover.jpg
  alt: "Hand-coloured lithograph of a crowded frozen pond in Central Park, New York: skaters in top hats, long coats and wide skirts, a woman pushed on a sled chair, a small dog barking in the foreground, and a cast-iron bridge, snowy hills and a flagged skating house behind them."
  credit: "Central-Park, Winter: The Skating Pond, Currier & Ives, lithograph by Lyman W. Atwater after Charles Parsons, 1862, public domain (Cleveland Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:James_Merritt_Ives_(American,_1824-1895),_Nathaniel_Currier_(American,_1813-1888)_-_Central_Park,_Winter,_The_Skating_Pond_-_1965.526_-_Cleveland_Museum_of_Art.jpg"
  position: "50% 55%"
  creator: "Currier & Ives (Lyman W. Atwater after Charles Parsons)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Every December, Wall Street waits for the Santa Claus rally, the idea that shares rise in the last days of the year and the first days of the next. For the S&P 500 it was real for a long time. Over the 75 year-ends from December 1950 to January 2025, the seven trading days around the turn of the year rose 1.3% on average, about five times as much as any other seven trading days in a row.

Is there still a Santa Claus rally? In American shares it has faded. Before 1990 the seven days rose in most years, and each of the seven days did well on average. Since then the lead of the S&P 500 over ordinary days has been small, and a few large rebounds after a crash carry most of it. Other stock markets kept the rally longer, until about 2013, and in most of them it has gone since. The old warning that a year without the rally ends badly didn't hold up either.

That is close to what the textbook predicts. In an efficient market, where prices already reflect what everyone knows, a pattern this well known, which falls on the same days every year, should be traded away, and the return on shares goes to those who stay invested. This article tests only those seven days, with the daily closing prices of the S&P 500 from 1950, Kenneth French's daily US market returns from 1926 and eleven other stock indices from late 1999, all to December 2025.

## Seven Days at the Turn of the Year Usually Rose

The window and its name come from Yale Hirsch's Stock Trader's Almanac, which his son Jeffrey Hirsch calls ["Yale Hirsch's Santa Claus Rally"](https://jeffhirsch.tumblr.com/post/834187092819083264/small-cap-feast-thanksgiving-to-santa-claus-rally){:target="_blank"}: the last five trading days of the year and the first two of the next. The Almanac added a warning in verse, ["If Santa Claus should fail to call, bears may come to Broad and Wall"](https://jeffhirsch.tumblr.com/post/834922538231627776/santa-claus-rally-year-end-outlook){:target="_blank"}, so there are two claims: the seven days rise, and a year in which they don't is a bad sign. The S&P 500 has gone through 75 of these year-ends since December 1950, and most of them were good ones:

{% capture code_years %}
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

# the last five trading days of each December and the first two of the next January
dates = returns.index
windows = {}
for year in range(1950, 2025):
    days = list(dates[(dates.year == year) & (dates.month == 12)][-5:]) + list(dates[(dates.year == year + 1) & (dates.month == 1)][:2])
    windows[f"{year}/{str(year + 1)[2:]}"] = (1 + returns.loc[days]).prod() - 1
windows = pd.Series(windows)

# against any seven trading days in a row
any_seven = (1 + returns).rolling(7).apply(np.prod, raw=True) - 1
```
{% endcapture %}
{% include ft-chart.html id="scr-years" src="/assets/data/article-charts.json" label="Return of the S&P 500 over the last five trading days of December and the first two of January, December 1950 to January 2025" code=code_years mcp="What was the daily return of the S&P 500 index ^GSPC on each trading day from 20 December 2024 to 6 January 2025, and what did the last five trading days of December and the first two of January return together?" %}

**In 58 of those 75 year-ends the seven days ended higher, with an average gain of 1.3%, about five times what any seven trading days in a row earned.** The typical year-end gained about as much as the average, so a few big years don't explain it, and over the whole period the gap is too large to be chance.

The largest gains came in bad markets, such as the turn of 2008 to 2009, in the middle of the financial crisis, when the S&P 500 rose 7.4% in the seven days. The worst was the turn of the millennium, with a loss of 4%. With swings that wide a single year says little, which is why the count of good years matters more than any one of them.

## In American Shares the Lead Faded After 1990

Kenneth French's daily returns of the whole US market, with dividends, go back to July 1926, so the rally can be followed for almost a century:

{% capture code_decades %}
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
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]

# 1 on the last five trading days of December and the first two of January, 0 on the other days
dates = market.index
santa = pd.Series(0.0, index=dates)
for year in range(1926, 2025):
    santa.loc[dates[(dates.year == year) & (dates.month == 12)][-5:]] = 1
    santa.loc[dates[(dates.year == year + 1) & (dates.month == 1)][:2]] = 1
santa.loc[dates[(dates.year == 2025) & (dates.month == 12)][-5:]] = np.nan  # their January is outside the data
santa = santa.dropna()

# the average daily return per decade in the window (1) and on the other days (0)
decade = santa.index.year // 10 * 10
per_decade = market.loc[santa.index].groupby([decade, santa]).mean().unstack()

# the test with Newey-West standard errors, over the whole period and from 1990
calendar_effect = seasonality_model.get_calendar_effect(market.loc[santa.index], santa, name="Santa Claus window")
calendar_effect_after = seasonality_model.get_calendar_effect(market.loc[santa.index].loc["1990":], santa.loc["1990":], name="Santa Claus window")

# the same test on small companies minus large ones, before and after 1990
small_minus_big = factors["SMB"].loc[santa.index]
small_before = seasonality_model.get_calendar_effect(small_minus_big.loc[:"1989"], santa.loc[:"1989"], name="Santa Claus window")
small_after = seasonality_model.get_calendar_effect(small_minus_big.loc["1990":], santa.loc["1990":], name="Santa Claus window")

# in the market only during the window, in Treasury bills on all other days
rule = pd.Series(np.where(santa == 1, market.loc[santa.index], bills.loc[santa.index]), index=santa.index)


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


summary = pd.DataFrame({
    period: {"Held every day": per_year(market.loc[start:end]), "Only the window": per_year(rule.loc[start:end]), "Treasury bills": per_year(bills.loc[start:end])}
    for period, (start, end) in {"1950 to 1989": ("1950", "1989"), "1990 to 2025": ("1990", "2025")}.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="scr-decades" src="/assets/data/article-charts.json" label="Average daily return of the US stock market in the Santa Claus window and on other days per decade, 1926 to 2025" code=code_decades mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the average return on the last five trading days of December and the first two of January, and on all other days, in each decade between July 1926 and December 2025?" %}

**From the 1920s to the 2000s the seven days beat the other days in every decade, and in the 2010s the lead became small.** In the year-ends since 2020 the window did worse than other days, though five of them are very few to go on.

In the S&P 500 the break comes earlier, around 1990. In the year-ends from 1950 to 1989 the seven days rose 1.7% on average, and in those from 1990 to 2024 they rose 0.7%, a lead over ordinary days that could simply be chance. Most of that later lead comes from three year-ends that followed a hard year in the market: 1991, after a recession, 2000, when the dot-com bubble burst, and 2008, in the financial crisis. Without them the average window since 1990 falls to 0.2%, no more than any seven days.

The data dates the narrowing, but it can't say why. The usual explanations are tax-loss selling (selling shares at a loss before the year ends to pay less tax), year-end bonuses and thin holiday trading, and returns alone can't tell them apart.

## From 1990 the Last Day of December Lost Money

The seven days didn't all change in the same way:

{% capture code_days %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()

# the return on each of the seven days of every window
dates = returns.index
days = ["5th-last December day", "4th-last", "3rd-last", "2nd-last", "Last December day", "1st January day", "2nd January day"]
per_day = {}
for year in range(1950, 2025):
    window = list(dates[(dates.year == year) & (dates.month == 12)][-5:]) + list(dates[(dates.year == year + 1) & (dates.month == 1)][:2])
    per_day[year] = returns.loc[window].values
per_day = pd.DataFrame(per_day, index=days).T

average_per_day = pd.DataFrame({
    "1950 to 1989": per_day.loc[1950:1989].mean(),
    "1990 to 2024": per_day.loc[1990:2024].mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="scr-days" src="/assets/data/article-charts.json" label="Average return of the S&P 500 on each day of the Santa Claus window, December 1950 to January 2025" code=code_days mcp="What was the daily return of the S&P 500 index ^GSPC on the last trading day of December in each year from 2015 to 2024?" %}

**Before 1990 every one of the seven days rose on average, and since then the last trading day of December has fallen in about two of every three years.** Since 1990 the best day on average has been the fourth-last of December, usually the first session after Christmas. The session before Christmas still did well, in line with the habit of shares to rise just before a holiday, known as the pre-holiday effect.

Much of the old rally came from small companies. French measures this with his small-minus-big factor, the return of small companies minus that of large ones. Before 1990 it gained clearly in the window, and since then its lead could simply be chance. This is the same turn-of-the-year buying of small companies that drove the January effect, and it faded in the same years. My reading is that much of the old American rally was the end of tax-loss selling and the rebound after it. The timing fits, but the data can't prove it.

## Outside the US the Window Led Until 2013

[Srinivas Nippani, Kenneth Washer and Robert Johnson](https://financialplanningassociation.org/article/journal/MAR15-yes-virginia-there-santa-claus-rally-statistical-evidence-supports-higher-returns-globally){:target="_blank"} gave the Almanac's window its first broad academic test in the Journal of Financial Planning of March 2015, with indices from 16 countries up to January 2014, and found the rally in most of them. Twelve stock indices since 1999 show whether it lasted after their data ended:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"][indices]
close.index = close.index.to_timestamp()

table = {}
for ticker in indices:
    prices = close[ticker].dropna()
    returns = prices[prices.diff() != 0].pct_change().dropna().loc["1999-12-01":]  # leaves out the local holiday rows
    dates = returns.index
    santa = pd.Series(0.0, index=dates)
    for year in range(1999, 2025):
        santa.loc[dates[(dates.year == year) & (dates.month == 12)][-5:]] = 1
        santa.loc[dates[(dates.year == year + 1) & (dates.month == 1)][:2]] = 1
    santa.loc[dates[(dates.year == 2025) & (dates.month == 12)][-5:]] = np.nan  # their January is outside the data
    effect = seasonality_model.get_calendar_effect(returns[santa.notna()], santa.dropna(), name="Santa Claus window")
    table[ticker] = effect["Average Return"].to_dict() | {"t-value": effect.loc["Difference", "Test Statistic"]}
    # before and after the data of the 2015 study ended
    for name, start, end in [("Lead to 2013", "1999", "2013"), ("Lead from 2014", "2014", "2025")]:
        part = santa.dropna().loc[start:end]
        table[ticker][name] = seasonality_model.get_calendar_effect(returns.loc[part.index], part, name="Santa Claus window").loc["Difference", "Average Return"]
table = pd.DataFrame(table).T
```
{% endcapture %}
{% include ft-chart.html id="scr-markets" src="/assets/data/article-charts.json" label="Average daily return of twelve stock indices in the Santa Claus window and on other days, December 1999 to December 2025" code=code_markets mcp="What were the daily returns of the FTSE 100 ^FTSE, the DAX ^GDAXI and the CAC 40 ^FCHI from 20 December 2024 to 6 January 2025?" %}

**Over the whole period the seven days beat the other days in all twelve indices, but nearly all of that lead dates from before 2014.** Up to the end of 2013 the window was ahead everywhere. From 2014 it was ahead in only five of the twelve, and only in Switzerland by more than chance would give. The S&P 500 was among the weakest throughout.

These indices move together, so twelve out of twelve is weaker evidence than it sounds. Next to that, the tax year ends in April in the UK and in March in India, and the window was strong in both, so American tax-loss selling can't be the whole story.

## A Year Without the Rally Was No Warning

The second claim is the verse, that a window with a loss warns of a bad year. It is remembered for 2008, when a loss in the window came before a fall of more than a third in the rest of the year:

{% capture code_signal %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()

# each window's return, and the return from its last day to the end of that January's year
dates = returns.index
signal = {}
for year in range(1950, 2025):
    window = list(dates[(dates.year == year) & (dates.month == 12)][-5:]) + list(dates[(dates.year == year + 1) & (dates.month == 1)][:2])
    following = returns.loc[str(year + 1)]
    signal[year] = {
        "Window": (1 + returns.loc[window]).prod() - 1,
        "Rest of the year": (1 + following.loc[following.index > window[-1]]).prod() - 1,
    }
signal = pd.DataFrame(signal).T

# if Santa Claus should fail to call: the rest of the year after a window with a loss and after the others
after_loss = signal.loc[signal["Window"] < 0, "Rest of the year"]
after_gain = signal.loc[signal["Window"] >= 0, "Rest of the year"]
correlation = signal.corr().iloc[0, 1]

# the average window without its three largest, before and after 1990
without_top_three = {period: signal["Window"].loc[start:end].sort_values().iloc[:-3].mean() for period, (start, end) in {"1950 to 1989": (1950, 1989), "1990 to 2024": (1990, 2024)}.items()}
```
{% endcapture %}
{% include ft-chart.html id="scr-signal" src="/assets/data/article-charts.json" label="Return of the S&P 500 in the Santa Claus window and in the rest of the following year, December 1950 to December 2025" code=code_signal mcp="What was the yearly return of the S&P 500 index ^GSPC in each year from 2000 to 2025?" %}

**After a window with a loss the S&P 500 did about as well in the rest of the year as after a window with a gain, so the verse holds no warning.** In 17 year-ends since 1950 the window lost money, and in the rest of the following year the S&P 500 still gained 8.2% on average, close to the 9.1% after the other windows. A loss in the window also came before some of the best years, and the two most recent losses, at the start of 2024 and of 2025, came before two good years.

## What This Means for a Year-End Calendar

From the 1920s to the 1980s the turn of the year earned several times an ordinary week in American shares, with small companies doing much of the work. In the S&P 500 the lead has been small since 1990 and rests on a few rebounds after a crash, and in most other markets it has gone since 2013.

For a professional the window says nothing about the year ahead, and trading it doesn't pay either. Holding the US market only in the seven days and Treasury bills the rest of the year earned about a third as much a year as staying invested from 1990 to 2025. Where the window could still matter is a trade that has to happen at the year-end anyway, such as a rebalance or a tax-loss sale, but the later years give little reason to move it. [Ryan Sullivan, Allan Timmermann and Halbert White](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} showed that when dozens of calendar rules are tested on the same data, some will look real by chance. That is why the years after a pattern is published count for more than the ones before.

The series to watch is the window's daily return against the other days over a rolling ten years, per market. If the old effect came back, it would show up in most year-ends and in most markets at once, as it did in the S&P 500 before 1990. A gap that rests on two or three rebounds after a crisis is not one to plan around.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from January 1950 to December 2025 and the closing prices of eleven other stock indices from November 1999 to December 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill. The window is the Almanac's: the last five trading days of December and the first two of January, read from each index's own trading dates and labelled by the year of its December.

**What I did to it:** I left out the rows on which an index repeated the previous close, which Yahoo Finance adds on holidays; for the S&P 500 only those without volume. A window's return compounds its seven daily returns. The daily averages and t-statistics come from a regression on a window dummy with Newey-West standard errors, which allow for calm and volatile spells. I call a difference too large to be chance when its t-statistic is above 2; the values are in the chart notes. The last five December days of 2025 are left out of the tests because their January is outside the data, so the last complete window is December 2024 to January 2025. For the rule I held French's market in the window and his bill rate on all other days. From 1990 to 2025 it returned 3.6% a year before costs, against 10.9% for holding the market every day and 2.7% for bills.

**Limits:** index returns are before costs and taxes, and the rule is a test, not a strategy that could have been run at index level before index funds existed. There are only 75 American windows from 1950, or 26 per market from December 1999, so a few large years move its average. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the calendar regression built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Srinivas Nippani, Kenneth Washer and Robert Johnson, [Yes, Virginia, There Is a Santa Claus Rally: Statistical Evidence Supports Higher Returns Globally](https://financialplanningassociation.org/article/journal/MAR15-yes-virginia-there-santa-claus-rally-statistical-evidence-supports-higher-returns-globally){:target="_blank"} (Journal of Financial Planning, 2015). Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988). Ryan Sullivan, Allan Timmermann and Halbert White, [Dangers of Data Mining: The Case of Calendar Effects in Stock Returns](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} (Journal of Econometrics, 2001).

{% include ft-charts-script.html %}
