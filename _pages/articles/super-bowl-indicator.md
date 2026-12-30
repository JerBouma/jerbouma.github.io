---
title: "The Super Bowl Indicator"
seo_title: "Super Bowl Indicator Tested: S&P 500 From 1967 to 2025"
date: 2037-04-14 15:00:00 +0200
last_modified_at: 2037-04-14
permalink: /articles/super-bowl-indicator
excerpt: "The Super Bowl indicator called 10 of the 11 years before it was noticed in 1978, then 29 of the 48 years from 1978 to 2025, while saying 'up' every year got 37 right."
description: "The Super Bowl indicator tested on the S&P 500 from 1967 to 2025: a near-perfect record before 1978, a coin flip since 1990, and what 10,000 random coins say about it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "For a decade the winner of an American football game seemed to call the stock market's year. It is the best-known example of a pattern that looks too good to be chance."
key_points:
  - "From 1967 to 1977 the Super Bowl indicator called the S&P 500's year right in 10 of 11 years, against 7 for saying 'up' every year."
  - "From 1978, when the sportswriter Leonard Koppett noticed it, to 2025 it was right in 29 of 48 years, while the index rose in 37 of them; from 1990 it was right in half."
  - "Of 10,000 random coins, 75 matched its early record. Afterwards they called about half of the years right, and none did as well as saying 'up'."
cover:
  image: /assets/images/articles/super-bowl-indicator/cover.jpg
  alt: "Black and white engraving of a college football scrimmage in 1885: players in caps and knee breeches pile onto each other in a tangle on a grass field while spectators in top hats and long coats watch from the sideline."
  credit: "A College Foot-Ball Match: A Scrimmage, Harper's Young People, 1885, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:College_football_scrimmage.jpg"
  position: "50% 45%"
  creator: "Unknown illustrator, Harper's Young People"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From the first Super Bowl in January 1967 to the eleventh in January 1977, the league of the winning team matched the direction of the S&P 500 in 10 of 11 years. When a team from the old National Football League won, the index rose that year, and when a team from the old American Football League won, it fell, with one miss in 1970, when the index rose by a tenth of a percent.

Did the game keep calling the market after people noticed? From 1978, the year the sportswriter Leonard Koppett pointed it out, to 2025 it was right in only 29 of 48 years, while a forecaster who said "up" every year was right in 37. From 1990, when a test of it appeared in the Journal of Finance, it was right in exactly half of the years.

The textbook says two things this test touches. Shares rise in most years, because investors are paid for carrying their risk, and a pattern without a reason behind it is most likely luck that someone found by looking at many patterns. This test is about the second, so it looks at how a record this good can come about by chance and at what happened once the rule met new years. I use the S&P 500 from 1966 to 2025 and Kenneth French's US market returns.

## Ten of Eleven Years Right When It Was Found

The rule comes from the merger of two football leagues. In 1970 the NFL and the AFL became one league with two conferences: the NFC, made up of the other old NFL teams and, later, some new ones, and the AFC, with the ten old AFL teams and three NFL teams that moved over, among them the Baltimore Colts and the Pittsburgh Steelers. The indicator says the market rises in a year when an NFC team or an old-NFL team from the AFC wins the Super Bowl, and falls when an old-AFL team wins. For short I call the first group old NFL. Over the years before Koppett pointed it out, it looked close to perfect:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# Yahoo Finance has the S&P 500 further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1966-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="yearly")
returns = historical["Return"].loc["1967":"2025"]

# years in which a team of the old AFL won the Super Bowl (the rest of the AFC, without the Colts and Steelers)
old_afl_won = [1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024]

signal_up = ~returns.index.year.isin(old_afl_won)
called_right = signal_up == (returns > 0)
print(called_right.loc["1967":"1977"].sum(), called_right.loc["1978":"2025"].sum(), (returns.loc["1978":"2025"] > 0).sum())
```
{% endcapture %}
{% include ft-chart.html id="sbi-years" src="/assets/data/article-charts.json" label="Price change of the S&P 500 per calendar year by the league of the Super Bowl winner, 1967 to 2025" code=code_years mcp="Using the yearly closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1966 to 2025, what was the price change in each calendar year from 1967 to 2025, and in how many years did it rise? Count a year as called right when the index fell in one of these years and rose in any other: 1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024." %}

**Before 1978 the rule called 10 of the 11 years right, while saying "up" every year would have called 7.** The gaps were large too: the S&P 500 rose by about 17% in the average year after an old-NFL win and fell by about 14% after an old-AFL win. The Miami Dolphins, an old-AFL team, won in 1973 and 1974, the two years of the bear market around the first oil crisis, when the index lost about two fifths of its value.

In 1990 Thomas Krueger and William Kennedy tested the rule in the [Journal of Finance](https://doi.org/10.1111/j.1540-6261.1990.tb03712.x){:target="_blank"}. They looked at how unlikely its record was and concluded that an investor would clearly have beaten the market by trading on the outcome of the game. In my count, it was right in 21 of the 23 years up to 1989.

## Counted by Conference, It Only Matched Saying "Up"

The rule has an exception built in. The Colts and the Steelers play in the AFC, but they count as old-NFL teams. Those two won three of the first eleven Super Bowls, in years the market rose, and counting by conference only gives a different record:

{% capture code_rules %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="yearly")
returns = historical["Return"].loc["1967":"2025"]
rose = returns > 0
year = returns.index.year

old_afl_won = [1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024]
colts_or_steelers_won = [1971, 1975, 1976, 1979, 1980, 2006, 2007, 2009]

with_exception = ~year.isin(old_afl_won)
conference_only = with_exception & ~year.isin(colts_or_steelers_won)

for start, end in [(1967, 1977), (1978, 2025)]:
    period = (year >= start) & (year <= end)
    print(
        start, end,
        (with_exception == rose)[period].mean(),
        (conference_only == rose)[period].mean(),
        rose[period].mean(),
    )
```
{% endcapture %}
{% include ft-chart.html id="sbi-rules" src="/assets/data/article-charts.json" label="Share of years the Super Bowl rule called the S&P 500's year right, with and without the Colts and Steelers as NFL teams, against saying up every year, 1967 to 1977 and 1978 to 2025" code=code_rules mcp="Using the yearly closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1966 to 2025, in how many calendar years from 1967 to 1977 and from 1978 to 2025 did the index rise, and in which years did it fall?" %}

**Counted by conference only, the rule called 7 of the 11 early years right, the same as saying "up" every year.** The famous record depends on the three wins by the Colts and the Steelers.

The exception has its logic, since the Colts and the Steelers really were NFL teams before 1970. Still, it shows how little the record rests on, as three games decide whether the indicator looks brilliant or ordinary.

## After 1978 It Did Worse Than Saying "Up"

A pattern found in old data has to prove itself in new years. For the Super Bowl indicator those are the years after Koppett pointed it out, and the years after the academic test in 1990. In both, the market did about as well after either league won:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="yearly")
returns = historical["Return"].loc["1967":"2025"]
year = returns.index.year

old_afl_won = year.isin([1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024])

for start, end in [(1967, 1977), (1978, 2025), (1990, 2025)]:
    period = (year >= start) & (year <= end)
    print(start, end, returns[period & ~old_afl_won].mean(), returns[period & old_afl_won].mean())
```
{% endcapture %}
{% include ft-chart.html id="sbi-after" src="/assets/data/article-charts.json" label="Average calendar-year price change of the S&P 500 after a Super Bowl win by an old-NFL team and by an old-AFL team, 1967 to 1977, 1978 to 2025 and 1990 to 2025" code=code_after mcp="Using the yearly closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1966 to 2025, what was the average calendar-year price change from 1978 to 2025 in these years: 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024, and in the other years?" %}

**From 1978 to 2025 the S&P 500 rose by about 11% in the average year after an old-NFL win and by about 10% after an old-AFL win.** From 1990 the years after an old-AFL win were even a little better, a difference that could simply be chance.

As a forecast it fell behind the simplest one there is. From 1978 it was right in 29 of 48 years, while the index rose in 37. Most misses came in strong years after an AFC win: the Kansas City Chiefs won in 2023 and 2024, and the index rose by more than 20% in both. In 2008, the year of the financial crisis, the rule pointed up after the New York Giants won, and the index lost more than a third.

## Lucky Coins Matched It, Then Fell to Half

How rare is a record of 10 out of 11? To get a feel for it, I let 10,000 coins forecast the market, each tossed once a year, heads for up and tails for down. A few of them matched the indicator's early record, and then went their own way:

{% capture code_coins %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="yearly")
returns = historical["Return"].loc["1967":"2025"]
rose = (returns > 0).to_numpy()
year = returns.index.year

# 10,000 coins, each tossed once a year: True is a call for a rising market
coins = np.random.default_rng(1978).integers(0, 2, size=(10_000, len(rose))).astype(bool)
right = coins == rose

before = right[:, year <= 1977].sum(axis=1)
after = right[:, year >= 1978].sum(axis=1)
lucky = before >= 10

print(lucky.sum(), after[lucky].mean(), after[lucky].max(), rose[year >= 1978].sum())
```
{% endcapture %}
{% include ft-chart.html id="sbi-coins" src="/assets/data/article-charts.json" label="Number of simulated coins by the years they called the S&P 500's direction right, all 10,000 in 1967 to 1977 and the best 75 in 1978 to 2025" code=code_coins mcp="Using the yearly closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1966 to 2025, in how many calendar years from 1967 to 1977 and from 1978 to 2025 did the index rise?" %}

**Of 10,000 coins, 75 called 10 or 11 of the 11 years from 1967 to 1977 right, and from 1978 they called about half of the years right, like any other coin.** Not one of them did as well as saying "up" every year.

Anyone who compares the market with enough things, from sports results to the length of skirts, will find a few that fit the past almost perfectly. A record of 10 out of 11 sounds impossible for a coin, but among thousands of candidates it is bound to turn up. The football result was noticed because it had worked in the past, with no reason for it to work at all, so the only fair test is on the years that came after. In those years it did no better than chance.

## Trading on the Game Paid Until 1990

Krueger and Kennedy's claim was about money, so I tested it the same way: hold the US stock market, and after a win by an old-AFL team move to Treasury bills, short-term loans to the US government that pay about the interest rate of the day, until the end of the year. The rule stays invested in January and February, because the game is played in late January or early February:

{% capture code_cash %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-01-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's daily US market return and one-month Treasury bill rate, compounded to months
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1967-01-01":"2025-12-31"]
month = factors.index.asfreq("M")
market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
bills = (1 + factors["RF"]).groupby(month).prod() - 1

old_afl_won = [1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024]

rows = []
for year in range(1967, 2026):
    m, b = market.loc[str(year)].to_numpy(), bills.loc[str(year)].to_numpy()
    held = np.prod(1 + m) - 1
    if year in old_afl_won:
        # shares in January and February, bills from March to December
        switched = np.prod(1 + m[:2]) * np.prod(1 + b[2:]) - 1
        # an assumed cost of 0.25% per switch, out at the end of February and back in at the end of December
        after_costs = (1 + switched) * (1 - 0.005) - 1
    else:
        switched = after_costs = held
    rows.append((year, held, switched, after_costs))
years = pd.DataFrame(rows, columns=["Year", "Held", "Switched", "After costs"]).set_index("Year")

for start, end in [(1967, 1989), (1990, 2025), (1967, 2025)]:
    x = years.loc[start:end]
    print(start, end, ((1 + x).prod() ** (1 / len(x)) - 1).round(4).to_dict())
growth = (1 + years[["Held", "Switched"]]).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="sbi-cash" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the US stock market held all year and with Treasury bills from March to December after an old-AFL Super Bowl win, end of 1966 to end of 2025" code=code_cash mcp="Using Kenneth French's monthly US market excess return and one-month Treasury bill rate from 1967 to 2025, what was the yearly return of holding the market every year, against holding bills from March to December in these years: 1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024?" %}

**From 1967 to 1989 the rule earned about 15% a year against 11% for staying invested, and from 1990 to 2025 about 7% against 11%.** Krueger and Kennedy were right about the years they could see, and those were the only years in which it paid.

Over the whole period from 1967 the rule earned 10.1% a year against 11.0% for holding shares, and a little less after costs. The gap after 1990 came mostly from strong years it sat out, such as 1998 and 1999 during the dot-com boom, and the AFC wins of 2019, 2020, 2023 and 2024, all years of large gains.

## Three Choices Behind the Record

A record like this depends on how it is counted. The first choice is the calendar year: the S&P 500's year starts weeks before the game, so part of every call covers a stretch before anyone knew who won. Measured from the end of February, after the game, the early record stays at 10 of 11 years and the later one drops by a year.

Dividends are the second. With them included, the market rose in even more years after 1978, so the rule falls further behind saying "up" every year.

The third is which teams count, and published counts can differ with it and with the index used. The Baltimore Ravens, for example, took over the Cleveland Browns' players in 1996. Counting them as an old-NFL team changes nothing here, since they won once in a falling year and once in a rising one.

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1966-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

monthly = toolkit.get_historical_data(period="monthly")["Close"]

# Kenneth French's daily US market return with dividends, compounded to calendar years
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1967-01-01":"2025-12-31"]
with_dividends = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(factors.index.year).prod() - 1

years = range(1967, 2026)
outcomes = pd.DataFrame(
    {
        # calendar-year price change, from the end of December to the end of December
        "Calendar year, price": [monthly.loc[f"{y}-12"] / monthly.loc[f"{y - 1}-12"] - 1 for y in years],
        # from the end of February, after the game, to the end of December
        "After the game, price": [monthly.loc[f"{y}-12"] / monthly.loc[f"{y}-02"] - 1 for y in years],
        "Calendar year, with dividends": [with_dividends.loc[y] for y in years],
    },
    index=years,
)

old_afl_won = [1969, 1970, 1973, 1974, 1977, 1981, 1984, 1998, 1999, 2001, 2002, 2004, 2005, 2013, 2015, 2016, 2017, 2019, 2020, 2023, 2024]
signal = pd.Series([y not in old_afl_won for y in years], index=years)
# the Ravens (2001, 2013) counted on the NFL side
ravens_as_nfl = signal | pd.Series([y in (2001, 2013) for y in years], index=years)

for start, end in [(1967, 1977), (1978, 2025)]:
    x = outcomes.loc[start:end] > 0
    for name in outcomes:
        print(start, end, name, (signal.loc[start:end] == x[name]).sum(), x[name].sum(), len(x))
    rose = x["Calendar year, price"]
    print(start, end, "Ravens counted as NFL", (ravens_as_nfl.loc[start:end] == rose).sum(), rose.sum(), len(x))
```
{% endcapture %}

However the year and the teams are counted, the later record stays below saying "up":

{% include ft-chart.html id="sbi-checks" src="/assets/data/article-charts.json" label="Share of years the Super Bowl rule called right by how the market's year is measured and how the Ravens are counted, against saying up every year, 1967 to 1977 and 1978 to 2025" code=code_checks mcp="Using the monthly closing prices of the S&P 500 index ^GSPC from Yahoo Finance from 1966 to 2025, what was the price change from the end of February to the end of December in each year from 1967 to 2025, and in how many years was it positive?" %}

**Whichever way it is counted, the rule did worse than saying "up" every year from 1978.** Over all 59 years together, the market did rise by more after an old-NFL win than after an old-AFL win, but that whole gap comes from the years before 1978, and the difference could simply be chance.

## What This Means for a Backtest

The early record of the Super Bowl indicator was real and far better than a coin, and it still had no value as a forecast. It was found because it fit the years people had looked at, three games carried it, and in the 48 years after it was noticed it was right less often than the plain fact that shares rise in most years. For a professional the test applies to any signal, from a valuation ratio to a pattern in a backtest. Ask how many other signals were looked at before this one was picked, whether there is a reason for it to work, and how it did in the years after it was found. The Super Bowl indicator fails all three: it was one of countless things people compared with the market, a football game has nothing to do with company profits, and from 1978 it did worse than saying "up" every year.

### Data and method

**Source:** the S&P 500's year-end and month-end prices from December 1966 to December 2025 via Yahoo Finance, which goes back further for this index than FinancialModelingPrep. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1967 to December 2025. The Super Bowl winners from Super Bowl I (January 1967) to LIX (February 2025); the game of February 2026 falls outside the data.

**How the series is built:** the index returns are calendar-year price changes, without dividends. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill. A win counts as old NFL for a team of the NFC and for the Baltimore and Indianapolis Colts and the Pittsburgh Steelers, which joined the AFC in 1970; every other AFC team counts as old AFL. Every NFC winner counts on the NFL side, including the Tampa Bay Buccaneers and the Seattle Seahawks, which joined the league in 1976, after the merger.

**What I did to it:** a call is right when the market moved the way the winner's league says. I split the years at 1978, the year Leonard Koppett pointed out the pattern, counting that year as one he could not have seen yet, and at 1990, when Krueger and Kennedy published their test. For the average year after each league won I compared the two groups with a t-value that allows for different variances, and call a gap too large to be chance from a t-value of 2; the t-values are in the chart notes. The coins are 10,000 simulated series of one toss a year with a fixed seed. For the trading rule I compounded French's daily returns into months, held bills from March to December after an old-AFL win, and assumed a cost of 0.25% per switch, which is not a measured cost.

**Limits:** 59 years are few, and 11 years before 1978 are very few, so one game more or less moves every share by several points. Published counts can differ from mine, depending on the index and on how teams are classified. Index returns are before costs and taxes. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thomas Krueger and William Kennedy, [An Examination of the Super Bowl Stock Market Predictor](https://doi.org/10.1111/j.1540-6261.1990.tb03712.x){:target="_blank"} (Journal of Finance, 1990). Campbell Harvey, Yan Liu and Heqing Zhu, [... and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059){:target="_blank"} (Review of Financial Studies, 2016), on how many tried signals raise the bar for a new one. For another calendar signal tested the same way, [the January barometer](/articles/january-barometer).

{% include ft-charts-script.html %}
