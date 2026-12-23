---
title: "How Stocks Did After the Fed's First Rate Cut"
seo_title: "Stocks After the First Fed Rate Cut: 17 Easings, 1957 to 2024"
date: 2033-02-22 15:00:00 +0100
last_modified_at: 2033-11-29
permalink: /articles/stocks-after-first-rate-cut
excerpt: "After the Fed's first rate cut, the S&P 500 was higher a year later every time no recession followed, by about 15% on average. When a recession began within the year, shares were mostly lower."
description: "How did stocks do after the Fed's first rate cut? From 1957 to 2024 the S&P 500 rose about 15% in the year after when no recession followed, and fell about 12% when one began."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "A first rate cut is often greeted as good news for shares. Seventy years of US rate cuts show that how shares did in the year after depended on whether a recession followed."
key_points:
  - "When no recession followed within a year, the S&P 500 was higher a year later after every first cut from 1957 to 2024, by about 15% on average."
  - "When a recession began within a year, shares were mostly lower a year later, by about 12% on average. Taken together, the year after a first cut was a little weaker than a typical year."
  - "At the time of a cut nobody knew which kind it was: the rise in unemployment before the cut didn't tell them apart."
cover:
  image: /assets/images/articles/stocks-after-first-rate-cut/cover.jpg
  alt: "A black and white photograph of the central control station of the New York Stock Exchange in 1922: a long wooden desk with ticker machines under glass domes, telephones and switchboards, beside a marble wall."
  credit: "Automatic ticker apparatus, New York Stock Exchange, central control station, 1922, Library of Congress, public domain (via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Automatic_ticker_apparatus,_New_York_Stock_Exchange._Central_control_station_LCCN2013647237.jpg"
  position: "50% 60%"
  creator: "Library of Congress, Prints and Photographs Division"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 18 September 2007 the Federal Reserve cut its target rate by half a point, to 4.75%, the first cut in four years. The S&P 500 rose almost 3% that day. A year later it was about a fifth lower, and the financial crisis was at its worst.

Do stocks rise after the Fed's first rate cut? It depended on what the economy did next. For the first cuts from 1957 to 2024, whenever no recession followed within a year, the S&P 500 was higher a year later, by about 15% on average. When a recession did follow, shares were mostly lower. The textbook says lower rates are good for shares, and this doesn't contradict it. The Fed starts cutting when it sees the economy weaken, so these figures mix the effect of the cut with the reason for it, and for shares the reason weighed more. I use the US policy rate from 1954, the S&P 500's daily closes and the recession dates of the National Bureau of Economic Research, all to December 2025.

## Lower Rates Should Lift Share Prices

The textbook view is that lower interest rates are good for shares. A lower rate makes future profits worth more today, and it makes borrowing cheaper for companies and households. Investors put it in four words: don't fight the Fed. Ben Bernanke and Kenneth Kuttner measured it in 2005: a surprise cut of a quarter point in the Fed's target lifted broad US stock indexes by about 1% on the day.[^bk]

That is the effect of a surprise on a single day. The first cut of an easing is a different thing, because the Fed makes it for a reason: growth is slowing, a market is in trouble, or unemployment has started to rise. Here a first cut is the first cut after the Fed had been raising rates for at least half a year. Before the mid-1980s the Fed didn't announce a target, so for those years the first cut is the month in which the market rate it steered turned down. That gives 17 first cuts from 1957 to 2024, and many of them came close to a recession:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")

rate = economics.get_central_bank_policy_rate(countries="United States")["United States"].dropna()
recession = economics.get_recession_indicator()["United States"]

rate.index = pd.to_datetime(rate.index.astype(str))
average = rate.resample("ME").mean()
average.index = average.index.to_period("M")

# until November 1985 (no announced target): peaks of the monthly average that the rate falls 0.75 points from,
# reached at least six months after the previous low; the first cut is the month after the peak
first_cuts, direction, best, best_at, low_at = [], 1, average.iloc[0], average.index[0], average.index[0]
for month, value in average.loc[:"1985-11"].items():
    if direction > 0 and value > best:
        best, best_at = value, month
    elif direction > 0 and best - value >= 0.0075 - 1e-9:
        if (best_at - low_at).n >= 6:
            first_cuts.append((best_at + 1).start_time)
        direction, best, best_at = -1, value, month
    elif direction < 0 and value < best:
        best, best_at = value, month
    elif direction < 0 and value - best >= 0.0075 - 1e-9:
        direction, best, best_at, low_at = 1, value, month, best_at

# from December 1985, the Fed's target: the first cut of a quarter point or more after hikes that began six months earlier
changes = rate.loc["1985-12-19":].diff().dropna()
changes = changes[changes.abs() >= 0.0025 - 1e-9]
last, hikes_began = -1, None
for day, change in changes.items():
    if change > 0 and last < 0:
        hikes_began = day
    if change < 0 and last > 0 and (day - hikes_began).days >= 182:
        first_cuts.append(day)
    last = 1 if change > 0 else -1

print(pd.Series(first_cuts, name="First cut"))
print(average.loc["1954-07":].round(4))
print(recession.loc["1954-07":])
```
{% endcapture %}
{% include ft-chart.html id="frc-rate" src="/assets/data/article-charts.json" label="The US policy rate from 1954 to 2025 with the recessions dated by the NBER" code=code_rate mcp="Take the daily US central bank policy rate from July 1954 to December 2025, average it per month and show it next to the NBER recession indicator for the United States, with data to 31 December 2025. In which months did the rate start to fall after a rise that lasted at least six months?" %}

About half of the first cuts came within a year of a recession: seven just before it began and two while it was under way. The other eight weren't followed by one. In 1995 the Fed cut after a year of hikes and the economy kept growing. That was the 'soft landing' it had aimed for, slower inflation without a recession. In 2007 a recession began four months after the first cut.

## With No Recession Within a Year, Shares Rose

What happened in the year after depended on the economy:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1957-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1957-01-02", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

recession = economics.get_recession_indicator()["United States"]
close = toolkit.get_historical_data()["Close"]

recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# the day the lower rate took effect, from the first chart
first_cuts = ["1957-11-01", "1959-12-01", "1966-12-01", "1969-10-01", "1971-09-01", "1973-10-01", "1980-05-01", "1981-02-02", "1984-09-04",
              "1987-11-04", "1989-06-06", "1995-07-06", "1998-09-29", "2001-01-03", "2007-09-18", "2019-08-01", "2024-09-19"]

rows = {}
for day in pd.to_datetime(first_cuts):
    month = pd.Period(day, "M")
    if recession[month] == 1:
        group = "Cut in a recession"
    elif recession.loc[month : month + 12].max() == 1:
        group = "Recession in a year"
    else:
        group = "No recession in a year"
    returns = {}
    for months in [12, 24]:
        end = day + pd.DateOffset(months=months)
        returns[f"{months} months"] = close.loc[:end].iloc[-1] / close[day] - 1 if end <= close.index[-1] else None
    rows[day.date()] = {"Group": group, **returns}

table = pd.DataFrame(rows).T
print(table)
print(table.groupby("Group")["12 months"].agg(["mean", "count"]))
```
{% endcapture %}
{% include ft-chart.html id="frc-returns" src="/assets/data/article-charts.json" label="Return of the S&P 500 in the 12 and 24 months after each first cut of the Fed from 1957 to 2024, by whether a recession followed" code=code_returns mcp="For each of these days on which a first cut of the US policy rate took effect (1957-11-01, 1959-12-01, 1966-12-01, 1969-10-01, 1971-09-01, 1973-10-01, 1980-05-01, 1981-02-02, 1984-09-04, 1987-11-04, 1989-06-06, 1995-07-06, 1998-09-29, 2001-01-03, 2007-09-18, 2019-08-01, 2024-09-19), what was the price return of the S&P 500 from that day's close over the next 12 and 24 months, and did the NBER recession indicator show a recession in that month or the 12 months after, with data to 31 December 2025?" %}

**After the eight first cuts with no recession in the year after, the S&P 500 was higher a year later every time, by about 15% on average.** In a typical year from 1957 to 2024 it gained about 9%. Several of these cuts came in a scare that passed. In September 1998 the Fed cut after Russia's default and the near-collapse of the hedge fund Long-Term Capital Management, and a year later shares were a fifth higher.

The two cuts made during a recession, in 1957 and 1980, were followed by gains as well, of about a quarter, because by then shares had already fallen.

## Cuts Made Before a Recession Led Into the Falls

Before a recession it went differently, and shares fell after the cut:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1957-01-02", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# the first cuts by what followed, from the second chart
groups = {
    "No recession in a year": ["1966-12-01", "1971-09-01", "1984-09-04", "1987-11-04", "1989-06-06", "1995-07-06", "1998-09-29", "2024-09-19"],
    "Recession in a year": ["1959-12-01", "1969-10-01", "1973-10-01", "1981-02-02", "2001-01-03", "2007-09-18", "2019-08-01"],
    "Cut in a recession": ["1957-11-01", "1980-05-01"],
}

paths = {}
for group, days in groups.items():
    path = {}
    for months in range(25):
        values = []
        for day in pd.to_datetime(days):
            end = day + pd.DateOffset(months=months)
            if end <= close.index[-1]:
                values.append(close.loc[:end].iloc[-1] / close[day])
        path[months] = 100 * sum(values) / len(values)
    paths[group] = path

print(pd.DataFrame(paths).round(1))
```
{% endcapture %}
{% include ft-chart.html id="frc-paths" src="/assets/data/article-charts.json" label="Average path of the S&P 500 in the 24 months after the Fed's first cut, by whether a recession followed" code=code_paths mcp="Take the S&P 500's close on each of these days as 100 and give its average level 0 to 24 months later for three groups, with data to 31 December 2025: no recession within a year (1966-12-01, 1971-09-01, 1984-09-04, 1987-11-04, 1989-06-06, 1995-07-06, 1998-09-29, 2024-09-19), recession began after the cut (1959-12-01, 1969-10-01, 1973-10-01, 1981-02-02, 2001-01-03, 2007-09-18, 2019-08-01) and cut during a recession (1957-11-01, 1980-05-01)." %}

**In the seven first cuts that came before a recession, the S&P 500 was lower a year later in six, by about 12% on average.** The worst was October 1973, the month the Arab oil embargo began, after which shares lost about two fifths in a year. In 2001, as the dot-com bubble deflated, and in 2007, at the start of the financial crisis, the falls also came after the first cut. Two years on, this group was only back where it started.

This fits what is known about shares and the economy: prices move ahead of the business cycle, so they fall on the way into a recession and recover before it ends ([shares bottomed before unemployment peaked in every US recession from 1957 to 2020](/articles/stock-market-and-unemployment)). A cut made before a recession comes early in that fall, and a cut made during one comes late. Taken together, shares did a little worse in the year after a first cut than in a typical year, so the cut on its own said little about the year ahead.

## You Only Knew Which Kind of Cut It Was Afterwards

The split rests on hindsight. The NBER dates a recession months after it has started, so at the time of a cut nobody knew which group it belonged to. The most obvious sign to watch at the time is unemployment, and in the year before the cut it hadn't moved in a way that told the two kinds apart:

{% capture code_unemployment %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1957-01-02", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")["United States"]
shiller = economics.get_shiller_stock_market_data()["Real Total Return Price"]
close = toolkit.get_historical_data()["Close"]

unemployment.index = pd.PeriodIndex(unemployment.index.astype(str), freq="M")
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

first_cuts = ["1957-11-01", "1959-12-01", "1966-12-01", "1969-10-01", "1971-09-01", "1973-10-01", "1980-05-01", "1981-02-02", "1984-09-04",
              "1987-11-04", "1989-06-06", "1995-07-06", "1998-09-29", "2001-01-03", "2007-09-18", "2019-08-01", "2024-09-19"]

rows = {}
for day in pd.to_datetime(first_cuts):
    month = pd.Period(day, "M")
    # the rise in unemployment at the cut: the three-month average to two months before (the last month published
    # at the start of the cut's month) against its low of the year before
    known = unemployment.loc[: month - 2].rolling(3).mean()
    end = day + pd.DateOffset(months=12)
    rows[day.date()] = {
        "Rise in unemployment": known.iloc[-1] - known.iloc[-13:].min(),
        "S&P 500 next 12 months": close.loc[:end].iloc[-1] / close[day] - 1,
        "With dividends, after inflation": shiller[month + 12] / shiller[month] - 1,
    }

print(pd.DataFrame(rows).T.round(3))
```
{% endcapture %}
{% include ft-chart.html id="frc-unemployment" src="/assets/data/article-charts.json" label="The rise in US unemployment known at each first cut of the Fed and the S&P 500's return in the year after" code=code_unemployment mcp="For each of these first cuts of the US policy rate (1957-11-01, 1959-12-01, 1966-12-01, 1969-10-01, 1971-09-01, 1973-10-01, 1980-05-01, 1981-02-02, 1984-09-04, 1987-11-04, 1989-06-06, 1995-07-06, 1998-09-29, 2001-01-03, 2007-09-18, 2019-08-01, 2024-09-19), how far was the three-month average of the US unemployment rate up to two months before the cut above its lowest three-month average of the year before, and what did the S&P 500 return over the next 12 months, with data to 31 December 2025?" %}

**Before the cuts of 2001 and 2007 unemployment had hardly risen, while the cuts of 1971 and 2024 came after a clear rise and no recession followed.** Claudia Sahm proposed reading a rise in unemployment of half a point from its low of the year before as a sign of recession. Only one of the seven cuts that led into a recession, in February 1981, came after a rise that large.[^sahm]

Two cases sit on the border between the groups. The cut of June 1989 counts as one without a recession, but a recession began 14 months later, when Iraq invaded Kuwait and the price of oil jumped. The cut that took effect in August 2019, made amid worries about the trade war with China, counts as one before a recession only because the pandemic shut the economy down in the spring of 2020, which nobody could have seen coming.

Moving June 1989 to the other group or leaving out August 2019 gives the same split, and so does leaving out the oil shock of 1973, so no single case carries the result. Counting only the cuts from 1986, or adding dividends and taking off inflation, doesn't change it either.

## What This Means for Reading a First Cut

The textbook view holds where it was measured: a lower rate supports share prices, and a surprise cut lifts them on the day. But the Fed rarely starts to ease when all is well. From 1957 to 2024, the year after a first cut depended on whether a recession followed within a year. Without one, the S&P 500 rose every time. When the cut came before one, it mostly fell, and the fall came after the cut.

So the question after a first cut is whether a recession is coming, and the rise in unemployment before the cut didn't answer it. That is a question for the signals that try to call a recession, such as [the yield curve](/articles/yield-curve-inversion-recession), which this test doesn't cover. Seventeen cuts are few, and what would break the pattern is an easing in which shares fell for a long time without a recession. There wasn't one among these 17.

[^bk]: [Ben S. Bernanke and Kenneth N. Kuttner, What Explains the Stock Market's Reaction to Federal Reserve Policy?, Journal of Finance, 2005](https://doi.org/10.1111/j.1540-6261.2005.00760.x){:target="_blank"}
[^sahm]: [Claudia Sahm, Direct Stimulus Payments to Individuals, The Hamilton Project, 2019](https://www.hamiltonproject.org/papers/direct_stimulus_payments_to_individuals){:target="_blank"}

### Data and method

**Source:** the US central bank policy rate of the Bank for International Settlements, daily from July 1954; the National Bureau of Economic Research's recession months; the US unemployment rate of the Bureau of Labor Statistics, monthly and seasonally adjusted, from January 1955; daily closes of the S&P 500 index (^GSPC) via Yahoo Finance; and Robert Shiller's US stock market data for the S&P 500 with dividends after inflation; all to 31 December 2025.

**How the series is built:** until the Fed's target begins in the data in December 1985, the policy rate is the effective federal funds rate, the rate banks paid each other overnight; from then on it is the Fed's target, and from December 2008 the midpoint of the target range. The NBER marks a recession from the month after the peak of the economy to the month of its trough.

**What I did to it:** a first cut ends a rise in the policy rate that lasted at least six months. Before December 1985 I used the monthly average of the effective rate, because the daily rate moves a lot and the Fed didn't announce a target: a peak is the highest month before the rate falls by at least 0.75 percentage points, reached at least six months after the previous low, and the first cut is the first trading day of the month after. From December 1985 it is the first cut of a quarter point or more after hikes that began at least six months earlier, on the day the lower rate took effect. That gives 17 first cuts, from November 1957 to September 2024. Returns run from the close on that day, so the move on the day of an announcement is left out, and are price returns before inflation. A cut counts as during a recession when its month is a recession month, and as before one when a recession begins in the 12 months after. The rise in unemployment is the three-month average of the rate up to two months before the cut, the last month published when the cut was made, against its lowest three-month average of the 12 months before, Claudia Sahm's measure. It uses the revised figures, not those first published. The typical year is the average 12-month return of the S&P 500 from every trading day from 1957 to 2024, about 9%; over all 17 first cuts the S&P 500 gained about 5% in the year after. The gap between the cuts with and without a recession after them is too large to be chance (a t-value of 4.5 in a test that allows the two groups different variances), but it rests on 15 cases.

**Limits:** seventeen first cuts are few, and the groups are smaller still. Before the mid-1980s the dates are turns in a market rate, not announced decisions, and a different threshold would move some of them by a month or two or add and drop a few short cycles. With every turn of 0.75 points and every cut after a hike from 1986, there are 21 first cuts and the split is about the same. Moving the June 1989 cut, whose recession began 14 months later, to the group before a recession makes seven of seven cuts without a recession higher a year later and six of eight before a recession lower, by about 9% on average. Without August 2019 the average fall of the cuts before a recession is about 16% instead of 12%, and without October 1973 as well about 11%. From 1986, when the series follows the Fed's announced target, shares rose about 16% after the cuts without a recession and fell about 8% after those before one. With dividends and after inflation the gap is about the same. After the turns of October 1973 and February 1981 the market rate went on to a higher peak, 12.9% in July 1974 and 19.1% in July 1981, so those two count as first cuts by the rule but were followed by more tightening. The recession dates are known only in hindsight.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the policy rates of the BIS, the NBER recession dates, the US unemployment rate, Shiller's data and the S&P 500's daily prices ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Willem Thorbecke, [On Stock Market Returns and Monetary Policy](https://doi.org/10.1111/j.1540-6261.1997.tb04816.x){:target="_blank"} (Journal of Finance, 1997), which finds with several measures of Fed policy that easier policy raised stock returns. [Do stocks bottom before unemployment peaks?](/articles/stock-market-and-unemployment), on how far shares ran ahead of the jobless rate. [The yield curve as a recession signal](/articles/yield-curve-inversion-recession), on a series that turned before the economy did.


{% include ft-charts-script.html %}
