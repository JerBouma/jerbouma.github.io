---
title: "The Santa Claus Rally"
seo_title: "Santa Claus Rally Statistics: Tested From 1926 to 2024"
date: 2027-03-04 15:00:00 +0100
last_modified_at: 2027-03-04
permalink: /articles/santa-claus-rally
excerpt: "From December 1950 to January 2024 the S&P 500 gained 1.3% on average over the last five trading days of December and the first two of January, five times an ordinary seven days. From 1990 three year-ends carry most of that gap."
description: "The Santa Claus rally tested from 1926 to 2024: the S&P 500 gained 1.3% on average in the seven days, five times a normal stretch, but the gap faded after 1990."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Seven trading days at the turn of the year once earned five times an ordinary stretch, and an old Wall Street verse says a miss means trouble. Seventy-four year-ends of the S&P 500 test both claims."
key_points:
  - "From December 1950 to January 2024 the S&P 500 rose 1.3% on average in the last five trading days of December and the first two of January, against 0.25% for any seven trading days, and ended higher in 58 of 74 years."
  - "From 2000 to 2024 the window beat the other days in all 12 stock indices tested, by a median 0.17 percentage points a day, while the S&P 500's own gap had a t-statistic of 0.8."
  - "The limit is that from 1990 three year-ends carry the American gap: without them the average window falls from 0.8% to 0.25%, and a window with a loss was followed by a 7.7% gain in the rest of the year."
cover:
  image: /assets/images/articles/santa-claus-rally/cover.jpg
  alt: "Hand-coloured lithograph of a crowded frozen pond in Central Park, New York: skaters in top hats, long coats and wide skirts, a woman pushed on a sled chair, a small dog barking in the foreground, and a cast-iron bridge, snowy hills and a flagged skating house behind them."
  credit: "Central-Park, Winter: The Skating Pond, Currier & Ives, lithograph by Lyman W. Atwater after Charles Parsons, 1862, public domain (Cleveland Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:James_Merritt_Ives_(American,_1824-1895),_Nathaniel_Currier_(American,_1813-1888)_-_Central_Park,_Winter,_The_Skating_Pond_-_1965.526_-_Cleveland_Museum_of_Art.jpg"
  position: "50% 55%"
  creator: "Currier & Ives (Lyman W. Atwater after Charles Parsons)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From December 1950 to January 2024 the S&P 500 rose 1.3% on average over the last five trading days of December and the first two of January. Any seven trading days in a row gained 0.25% on average in those years, so the turn of the year earned about five times an ordinary stretch, and it ended higher in 58 of the 74 year-ends.

Is there a Santa Claus rally? In American data there was, and it faded: the seven days averaged 1.7% in the year-ends up to 1989 and 0.8% after, and three year-ends carry most of what remained. Outside the US the pattern held up better from 2000 to 2024. The window falls on the same days every year, which makes a return that collects there a plain test of market efficiency. I use the daily closing prices of the S&P 500 from 1950, Kenneth French's daily US market returns from 1926 and eleven other stock indices from 2000, all to December 2024.

## Seven Days Earned Five Times an Ordinary Stretch

The window and its name come from Yale Hirsch's Stock Trader's Almanac, which his son Jeffrey Hirsch calls ["Yale Hirsch's Santa Claus Rally"](https://jeffhirsch.tumblr.com/post/834187092819083264/small-cap-feast-thanksgiving-to-santa-claus-rally){:target="_blank"}: the last five trading days of the year and the first two of the next. The Almanac added a warning in verse, ["If Santa Claus should fail to call, bears may come to Broad and Wall"](https://jeffhirsch.tumblr.com/post/834922538231627776/santa-claus-rally-year-end-outlook){:target="_blank"}, so it makes two claims: the seven days rise, and a year in which they don't is a bad sign. The price return of the S&P 500 over every year-end window:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()

# the last five trading days of each December and the first two of the next January
dates = returns.index
windows = {}
for year in range(1950, 2024):
    days = list(dates[(dates.year == year) & (dates.month == 12)][-5:]) + list(dates[(dates.year == year + 1) & (dates.month == 1)][:2])
    windows[f"{year}/{str(year + 1)[2:]}"] = (1 + returns.loc[days]).prod() - 1
windows = pd.Series(windows)

# against any seven trading days in a row
any_seven = (1 + returns).rolling(7).apply(np.prod, raw=True) - 1
```
{% endcapture %}
{% include ft-chart.html id="scr-years" src="/assets/data/article-charts.json" label="Return of the S&P 500 over the last five trading days of December and the first two of January, December 1950 to January 2024" code=code_years mcp="What was the daily return of the S&P 500 index ^GSPC on each trading day from 20 December 2023 to 5 January 2024, and what did the last five trading days of December and the first two of January return together?" %}

**From December 1950 to January 2024 the seven days averaged 1.3% and ended higher in 58 of 74 year-ends, against 0.25% and 58% of the time for any seven trading days.** The median window is also 1.3%, so a few large years don't make the average. Per day the window gained 0.18% against 0.03% on the other days, a difference with a t-statistic of 4.0 with standard errors that allow for volatility clustering.

The largest windows came in bad markets: 7.5% in the year-end of 2008 and 2009, 7.2% in 1974 and 1975. The worst was the turn of the millennium, -4.0%. That spread is wide next to an average of 1.3%, which is why a single year says little and the count of years says more.

## The Lead Narrowed Decade by Decade

The S&P 500 data starts in 1950, while Kenneth French's daily returns of the whole US market go back to July 1926 and include dividends. The average daily return of the US market in the window and on all other days, per decade:

{% capture code_decades %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset
from financetoolkit.technicals.seasonality import seasonality_model

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors = factors.loc["1926-07-01":"2024-12-31"]
factors.index = factors.index.to_timestamp()
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]

# 1 on the last five trading days of December and the first two of January, 0 on the other days
dates = market.index
santa = pd.Series(0.0, index=dates)
for year in range(1926, 2024):
    santa.loc[dates[(dates.year == year) & (dates.month == 12)][-5:]] = 1
    santa.loc[dates[(dates.year == year + 1) & (dates.month == 1)][:2]] = 1
santa.loc[dates[(dates.year == 2024) & (dates.month == 12)][-5:]] = np.nan  # their January is outside the data
santa = santa.dropna()

# the average daily return per decade in the window (1) and on the other days (0)
decade = santa.index.year // 10 * 10
per_decade = market.loc[santa.index].groupby([decade, santa]).mean().unstack()

# the test with Newey-West standard errors, over the whole period and from 1990
calendar_effect = seasonality_model.get_calendar_effect(market.loc[santa.index], santa, name="Santa Claus window")
calendar_effect_after = seasonality_model.get_calendar_effect(market.loc[santa.index].loc["1990":], santa.loc["1990":], name="Santa Claus window")

# in the market only during the window, in Treasury bills on all other days
rule = pd.Series(np.where(santa == 1, market.loc[santa.index], bills.loc[santa.index]), index=santa.index)


def per_year(returns):
    years = (returns.index[-1] - returns.index[0]).days / 365.25
    return (1 + returns).prod() ** (1 / years) - 1


summary = pd.DataFrame({
    period: {"Held every day": per_year(market.loc[start:end]), "Only the window": per_year(rule.loc[start:end]), "Treasury bills": per_year(bills.loc[start:end])}
    for period, (start, end) in {"1950 to 1989": ("1950", "1989"), "1990 to 2024": ("1990", "2024")}.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="scr-decades" src="/assets/data/article-charts.json" label="Average daily return of the US stock market in the Santa Claus window and on other days per decade, 1926 to 2024" code=code_decades mcp="What were the daily returns of the S&P 500 index ^GSPC from 20 December 2019 to 6 January 2020, and what did the last five trading days of December 2019 and the first two of January 2020 return together?" %}

**From the 1920s to the 2000s the window beat the other days in every decade, and in the 2010s it averaged 0.08% a day against 0.05%.** From 2020 to 2024 the window was lower than the other days, at 0.05% against 0.07%, though on only four year-ends. Over the whole period from 1926 to 2024 the 98 windows averaged 1.6%, and the daily difference had a t-statistic of 5.1.

The S&P 500 shows the same break. From 1950 to 1989 the window averaged 0.24% a day against 0.03%, with a t-statistic of 4.6, and 33 of 40 year-ends ended higher. From 1990 to 2024 it was 0.12% against 0.04%, with a t-statistic of 1.3, and 25 of 34. The data dates the narrowing, but it can't say why. The usual explanations, such as the end of tax-loss selling, year-end bonuses and thin holiday trading, all fit the timing, and that is as far as these returns go.

## From 1990 the Last Day of December Lost Money

The window is seven separate days, and they didn't all behave the same way. The average S&P 500 return on each day of the window, before and after 1990:

{% capture code_days %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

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
for year in range(1950, 2024):
    window = list(dates[(dates.year == year) & (dates.month == 12)][-5:]) + list(dates[(dates.year == year + 1) & (dates.month == 1)][:2])
    per_day[year] = returns.loc[window].values
per_day = pd.DataFrame(per_day, index=days).T

average_per_day = pd.DataFrame({
    "1950 to 1989": per_day.loc[1950:1989].mean(),
    "1990 to 2023": per_day.loc[1990:2023].mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="scr-days" src="/assets/data/article-charts.json" label="Average return of the S&P 500 on each day of the Santa Claus window, December 1950 to January 2024" code=code_days mcp="What was the daily return of the S&P 500 index ^GSPC on the last trading day of December in each year from 2015 to 2023?" %}

**In the year-ends from 1950 to 1989 every one of the seven days gained on average, and from 1990 to 2023 the last day of December averaged -0.17% and rose in only 35% of years.** Before 1990 that last day was among the strongest, at 0.30% and up in 80% of years, and the second day of January was the best of all at 0.51%. After 1990 the strongest day was the first session after Christmas, the fourth-last of December, at 0.36%. The fifth-last, in most years the session before Christmas and part of the [pre-holiday effect](/articles/pre-holiday-effect), averaged 0.12%.

The shift fits a change in who trades at the turn of the year. Small companies did much of the early work: French's small-minus-big factor, which buys small companies and sells large ones, gained 0.13% a day in the window from 1926 to 1989 (t-statistic 5.0) and 0.06% from 1990 (t-statistic 1.5). That is the same turn-of-the-year buying of small companies that drove the [January effect](/articles/january-effect), and it faded in the same years. My reading is that a large part of the old American rally was the end of tax-loss selling and the rebound after it, which the data shows in its timing but can't prove.

## Outside the US the Window Still Led From 2000 to 2024

[Srinivas Nippani, Kenneth Washer and Robert Johnson](https://financialplanningassociation.org/article/journal/MAR15-yes-virginia-there-santa-claus-rally-statistical-evidence-supports-higher-returns-globally){:target="_blank"} gave the Almanac's window its first broad academic test in the Journal of Financial Planning of March 2015, with 18 indices from 16 countries up to January 2014, and found it significant in 14 of them. For the year-ends from 2000 to 2024, the average day in the window and the average other day in twelve stock indices:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-11-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"][indices]
close.index = close.index.to_timestamp()

table = {}
for ticker in indices:
    prices = close[ticker].dropna()
    returns = prices[prices.diff() != 0].pct_change().dropna().loc["1999-12-01":]  # leaves out the local holiday rows
    dates = returns.index
    santa = pd.Series(0.0, index=dates)
    for year in range(1999, 2024):
        santa.loc[dates[(dates.year == year) & (dates.month == 12)][-5:]] = 1
        santa.loc[dates[(dates.year == year + 1) & (dates.month == 1)][:2]] = 1
    santa.loc[dates[(dates.year == 2024) & (dates.month == 12)][-5:]] = np.nan  # their January is outside the data
    effect = seasonality_model.get_calendar_effect(returns[santa.notna()], santa.dropna(), name="Santa Claus window")
    table[ticker] = effect["Average Return"].to_dict() | {"t-value": effect.loc["Difference", "Test Statistic"]}
table = pd.DataFrame(table).T
```
{% endcapture %}
{% include ft-chart.html id="scr-markets" src="/assets/data/article-charts.json" label="Average daily return of twelve stock indices in the Santa Claus window and on other days, December 1999 to December 2024" code=code_markets mcp="What were the daily returns of the FTSE 100 ^FTSE, the DAX ^GDAXI and the Hang Seng ^HSI from 20 December 2023 to 5 January 2024?" %}

**From 2000 to 2024 the window beat the other days in all 12 indices, by a median 0.17 percentage points a day, and the difference had a t-statistic above 2 in eight of them.** The Sensex gained 0.39% on the average window day, the FTSE 100 0.24% against almost nothing on other days, and the Hang Seng 0.26%. The S&P 500 was among the weakest, at 0.09% against 0.03% and a t-statistic of 0.8, next to the IBEX 35 and the KOSPI, where the window was close to an ordinary day.

These indices move together, so twelve out of twelve is weaker evidence than it sounds, and each has only 25 windows. Next to that, the tax year ends in April in the UK and in March in India, and the window was strong in both, so American tax-loss selling can't be the whole story.

## The Warning Failed and Three Year-Ends Carry the Gap

The second claim is the verse: a window that loses warns of a bad year. The return of each window against the return of the S&P 500 in the rest of the following year:

{% capture code_signal %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1950-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close, volume = historical["Close"], historical["Volume"]
close.index = close.index.to_timestamp()
volume.index = close.index
close = close[~((close.diff() == 0) & (volume == 0))]  # the holiday rows repeat the previous close without volume
returns = close.pct_change().dropna()

# each window's return, and the return from its last day to the end of that January's year
dates = returns.index
signal = {}
for year in range(1950, 2024):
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
without_top_three = {period: signal["Window"].loc[start:end].sort_values().iloc[:-3].mean() for period, (start, end) in {"1950 to 1989": (1950, 1989), "1990 to 2023": (1990, 2023)}.items()}
```
{% endcapture %}
{% include ft-chart.html id="scr-signal" src="/assets/data/article-charts.json" label="Return of the S&P 500 in the Santa Claus window and in the rest of the following year, December 1950 to December 2024" code=code_signal mcp="What was the yearly return of the S&P 500 index ^GSPC in each year from 2000 to 2024?" %}

**After the 16 windows that lost money the S&P 500 gained 7.7% on average in the rest of the year and fell in four of them, against 9.1% and 17 falls out of 58 after the other windows.** The correlation between the two is -0.03. The verse is remembered for 2008, when a window of -2.5% came before a fall of 37.6%, and for 2000. But a loss in the window was also followed by gains of 29.0% in 1980 and 29.6% in 1991.

The American average after 1990 rests on a few year-ends. Without the three largest windows, those of 2008 and 2009, 2000 and 2001, and 1991 and 1992, the average from 1990 to 2023 drops from 0.8% to 0.25%, the same as any seven days. Before 1990 the same check lowers it from 1.7% to 1.4%. The early rally was broad, while the later one is a handful of large rebounds. And in the ten year-ends after the data of Nippani, Washer and Johnson ended, from December 2014 to January 2024, the S&P 500 window averaged 0.02%.

Costs close what is left. Holding the US market only during the window, with Treasury bills on all other days, returned 3.5% a year from 1990 to 2024 against 10.7% for holding the market and 2.6% for bills, before costs. With two trades a year it broke even with bills at 0.43% per trade, which is a real margin, but the price of that margin was missing almost the whole equity premium. With dozens of calendar rules tested on the same data, [Ryan Sullivan, Allan Timmermann and Halbert White](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} showed that some will look significant by chance, which is why the years after publication count more than the ones before.

## What This Means for a Year-End Calendar

From 1926 to the 1980s the turn of the year earned several times an ordinary week in American shares: 1.7% for the S&P 500 in the year-ends from 1950 to 1989, against 0.25% for any seven days, with small companies doing much of the work. From 1990 the window averaged 0.8%, and without three large rebounds it is an ordinary week. In other markets from 2000 to 2024 a gap of about 0.17 percentage points a day remained.

For a professional the window says little about the year ahead: a loss in it was followed by much the same returns as a gain, 7.7% against 9.1%. Where it can matter is a trade that has to happen at the year-end anyway, such as a rebalance, a tax-loss sale or a year-end cash flow. Before 1990 a purchase placed a week before the year-end caught most of the window. From 1990 the last day of December averaged a loss, the one day of the window where the timing pointed the other way. Outside the US the window kept more of its old size, so a rebalance across markets is where the timing matters most, and even there the gain is a fraction of a percent.

The series to watch is the window's daily return against the other days over a rolling ten years, per market, with the t-statistic of the difference next to it. A gap above about 0.15 percentage points a day with a t-statistic above 3 is the old effect, as the S&P 500 showed before 1990 and the FTSE 100 and the SMI from 2000 to 2024. A gap that rests on two or three crisis rebounds, as in the S&P 500 from 1990 to 2024, is not one to plan around.

### Data and method

**Source:** the S&P 500's daily closing prices and volumes from January 1950 to December 2024 and the closing prices of eleven other stock indices from November 1999 to December 2024, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2024.

**How the series is built:** the index returns are daily changes in the closing price, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, with dividends, and his bill rate is the one-month Treasury bill. The window is the Almanac's: the last five trading days of December and the first two of January, read from each index's own trading dates and labelled by the year of its December.

**What I did to it:** I left out the rows on which an index repeated the previous close, which Yahoo Finance adds on holidays; for the S&P 500 only those without volume. A window's return compounds its seven daily returns. The daily averages and t-statistics come from a regression on a window dummy with Newey-West standard errors. The last five December days of 2024 are left out of the tests because their January is outside the data, so the last complete window is December 2023 to January 2024. For the rule I held French's market in the window and his bill rate on all other days.

**Limits:** index returns are before costs and taxes, and the rule is a test, not a strategy that could have been run at index level before index funds existed. A window has only 74 American observations from 1950, or 25 per market from 2000, so a few large years move its average. The twelve markets move together, so they are not twelve separate tests, and French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files directly and has the calendar regression built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data, or for French's market, which isn't available through the MCP server, the same window in the S&P 500.

**Further reading:** Srinivas Nippani, Kenneth Washer and Robert Johnson, [Yes, Virginia, There Is a Santa Claus Rally: Statistical Evidence Supports Higher Returns Globally](https://financialplanningassociation.org/article/journal/MAR15-yes-virginia-there-santa-claus-rally-statistical-evidence-supports-higher-returns-globally){:target="_blank"} (Journal of Financial Planning, 2015). Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988). Ryan Sullivan, Allan Timmermann and Halbert White, [Dangers of Data Mining: The Case of Calendar Effects in Stock Returns](https://doi.org/10.1016/S0304-4076(01)00077-X){:target="_blank"} (Journal of Econometrics, 2001).

{% include ft-charts-script.html %}
