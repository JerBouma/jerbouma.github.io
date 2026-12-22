---
title: "Do Stocks Bottom Before Unemployment Peaks?"
seo_title: "The Stock Market and Unemployment: US Recessions Since 1957"
date: 2033-10-18 15:00:00 +0200
last_modified_at: 2033-10-18
permalink: /articles/stock-market-and-unemployment
excerpt: "In all ten US recessions since 1957 the S&P 500 hit its low before unemployment peaked, at the median seven months earlier, and by then it was a third above that low."
description: "Does the stock market bottom before unemployment peaks? In ten US recessions since 1957 the S&P 500 hit its low about seven months before unemployment peaked."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Share prices are said to look ahead and the jobless rate to look back. Seventy years of US recessions show how far apart the two turned, and when rising unemployment said something about the years after."
key_points:
  - "In all ten US recessions since 1957 the S&P 500 hit its low before the unemployment rate peaked, at the median seven months earlier. Payroll jobs bottomed after shares in all twelve recessions since 1948."
  - "In the month unemployment peaked, shares were at the median about a third above their low, after falls of between a seventh and more than half on the way into the recession."
  - "Before 1990 a sharp rise in unemployment came before strong years for shares; since 1990 it hasn't. And four of the eleven bear markets since 1956 came without a recession."
cover:
  image: /assets/images/articles/stock-market-and-unemployment/cover.jpg
  alt: "An etching of the New York Stock Exchange trading floor seen from above, with crowds of brokers gathered around the trading posts under the high marble walls."
  credit: "Childe Hassam, Floor of the Stock Exchange, 1927, Boston Public Library, public domain (via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Floor_of_the_Stock_Exchange_-_DPLA_-_63920b71a4803d6682d39e4acbfe5284.jpg"
  position: "50% 65%"
  creator: "Childe Hassam"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 9 March 2009, in the depths of the financial crisis, the S&P 500 closed at its lowest point in more than twelve years. The US unemployment rate went on rising for seven more months, to 10% in October. By then shares were already half as much again above their low.

Does the stock market bottom before unemployment peaks? In every US recession since 1957 it did, at the median about seven months earlier. That matters for anyone who reads the monthly jobs report as a guide to markets: the jobless rate tells you where the economy has been, and shares had turned before it did. The test is only about when the two turned around: on the way into most of these recessions, shares first fell by a fifth or more. I use the S&P 500's daily closes from 1946, the US unemployment rate from 1955 and the recession dates of the National Bureau of Economic Research, all to December 2025.

## Shares Hit Bottom First in Every Recession Since 1957

The textbook view is that share prices lead the economy and unemployment lags it. Share prices react to what investors expect profits to be, so they turn when the outlook does. Eugene Fama found in 1990 that a large part of the yearly return of US shares is explained by the growth in production that comes after it.[^fama] The Conference Board counts the S&P 500 among the ten series of its Leading Economic Index.[^cb] Unemployment is the other end: companies hire again only once their sales have recovered, so the jobless rate keeps rising after the economy has turned.

If that is right, the stock market low of a recession should come before the peak in unemployment. For each recession I take the lowest daily close of the S&P 500 from its first month to two years after it ended, and the month with the highest unemployment rate over the same stretch. In every one of the ten recessions with monthly unemployment data, shares turned first:

{% capture code_lead %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

# payrolls before the last three years need a free FRED API key, as the FRED_API_KEY environment
# variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1939-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1946-01-02", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")["United States"].astype(float)
payrolls = economics.get_nonfarm_payrolls()["United States"].astype(float)
recession = economics.get_recession_indicator()["United States"].astype(float)
close = toolkit.get_historical_data()["Close"]

unemployment.index = pd.PeriodIndex(unemployment.index.astype(str), freq="M")
payrolls.index = pd.PeriodIndex(payrolls.index.astype(str), freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# NBER recession months: the first and the last month of each recession
months = recession.loc["1947-01":"2025-12"]
firsts = [m for m in months.index[1:] if months[m] == 1 and months[m - 1] == 0]
lasts = [m for m in months.index[:-1] if months[m] == 1 and months[m + 1] == 0]

rows = {}
for i, (first, last) in enumerate(zip(firsts, lasts)):
    # from the first recession month to two years after the last, or to the next recession
    end = min(last + 24, firsts[i + 1] - 1) if i + 1 < len(firsts) else last + 24
    low = pd.Period(close.loc[first.start_time : end.end_time].idxmin(), "M")
    row = {"Stock low": str(low), "Months to payroll trough": (payrolls.loc[first:end].idxmin() - low).n}
    if first >= unemployment.index[0]:
        row["Months to unemployment peak"] = (unemployment.loc[first:end].idxmax() - low).n
    rows[f"{first - 1} to {last}"] = row

print(pd.DataFrame(rows).T)
```
{% endcapture %}
{% include ft-chart.html id="sau-lead" src="/assets/data/article-charts.json" label="Months from the S&P 500's recession low to the peak in US unemployment and the low in payroll jobs" code=code_lead mcp="For each US recession dated by the NBER since 1948, how many months passed between the lowest daily close of the S&P 500 (from the first recession month to two years after the last) and the highest US unemployment rate and lowest level of nonfarm payrolls over the same months, with data to 31 December 2025?" %}

**The S&P 500 hit its low before unemployment peaked in all ten recessions, at the median seven months earlier.** The gap was shortest in 2020, one month, when lockdowns against the pandemic threw millions out of work within weeks and the rate peaked in April, a month after shares. It was longest after the recession of 1990-91, twenty months, in what became known as the jobless recovery: the economy grew again, but unemployment kept rising into the summer of 1992.

The count of payroll jobs, which reaches back to before the 1948-49 recession, tells the same story. The number of jobs hit its low after the stock market did in all twelve recessions since 1948, at the median six months later.

## By the Time Jobs Turned, Shares Were a Third Higher

A lead of half a year is worth a lot in a market that has just fallen hard. In the financial crisis, shares turned in March 2009 while the jobless rate climbed for seven more months:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1955-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")["United States"].astype(float)
unemployment.index = pd.PeriodIndex(unemployment.index.astype(str), freq="M")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()
month_end = close.resample("ME").last()
month_end.index = month_end.index.to_period("M")

# from a year before each recession to a year after the peak in unemployment
spans = {"2007-09": ("2007-01", "2010-10"), "2020": ("2019-03", "2021-04"), "1990-91": ("1989-08", "1993-06"), "1981-82": ("1980-08", "1983-11"), "1973-75": ("1972-12", "1976-05")}
for name, (start, end) in spans.items():
    print(name)
    print(pd.DataFrame({"S&P 500": month_end.loc[start:end], "Unemployment rate": unemployment.loc[start:end]}).round(3))

# the S&P 500 against its recession low, in the month unemployment peaked and once it was half a point below the peak
for low, peak in [("2009-03-09", "2009-10"), ("2020-03-23", "2020-04"), ("1990-10-11", "1992-06"), ("1982-08-12", "1982-11"), ("1974-10-03", "1975-05")]:
    later = unemployment.loc[pd.Period(peak, "M") + 1 :]
    seen = later[later <= unemployment[peak] - 0.005].index[0]
    print(low, close.loc[: pd.Period(peak, "M").end_time].iloc[-1] / close[low] - 1, seen, close.loc[: seen.end_time].iloc[-1] / close[low] - 1)
```
{% endcapture %}
{% include ft-chart.html id="sau-paths" src="/assets/data/article-charts.json" label="The S&P 500 and the US unemployment rate month by month through the recessions of 2007-09, 2020, 1990-91, 1981-82 and 1973-75" code=code_paths mcp="Show the S&P 500 at the end of each month and the US unemployment rate from January 2007 to October 2010, with data to 31 December 2025. In which month did each reach its low and its peak?" %}

**In the month unemployment peaked, the S&P 500 was at the median about a third above its recession low.** After the financial crisis it was more than half above it, and after the 1973-75 recession, when the oil embargo had quadrupled the price of oil, almost half.

That peak is only clear in hindsight. A reader of the jobs report could see that unemployment had turned once it had come down by half a percentage point from its high, and by that month shares were at the median about two fifths above their low. The low in shares was no clearer at the time, of course: it is only the lowest point once prices have risen well above it. But the order of the two was the same in every recession, and waiting for the jobless rate to confirm a recovery meant waiting until most of the first rise in shares was over.

## Rising Unemployment Once Pointed to Better Years for Shares

A second idea goes further. Eugene Fama and Kenneth French showed in 1989 that expected returns are higher when business conditions are weak, because investors ask for more to hold shares in bad times.[^ff] John Boyd, Jian Hu and Ravi Jagannathan found in 2005 that news of rising unemployment usually lifts share prices while the economy is growing, and pushes them down in a recession.[^bhj] If bad times promise better returns, a year of rising unemployment should come before good years for shares.

To test it I sorted every month since 1956 by how much the unemployment rate had changed over the previous year, and measured the return of the S&P 500 with dividends, after inflation, over the year that followed. The return starts a month later, because each month's rate is published early in the next. Before 1990, a sharp rise in unemployment came before the best years:

{% capture code_ahead %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")["United States"].astype(float)
shiller = economics.get_shiller_stock_market_data()["Real Total Return Price"].astype(float)
unemployment.index = pd.PeriodIndex(unemployment.index.astype(str), freq="M")
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")

# the S&P 500 with dividends, after inflation, over the 12 months starting one month later
ahead = shiller.shift(-13) / shiller.shift(-1) - 1
change = (unemployment - unemployment.shift(12)).round(4)

data = pd.DataFrame({"Change": change, "Return ahead": ahead}).loc["1956-01":"2024-11"].dropna()
groups = ["Fell by half a point or more", "Moved less than half a point", "Rose by half a point or more"]
data["Group"] = pd.cut(data["Change"], [-1, -0.0051, 0.0049, 1], labels=groups)

for start, end in [("1956-01", "1989-12"), ("1990-01", "2024-11"), ("1956-01", "2024-11")]:
    print(start, end, data.loc[start:end].groupby("Group")["Return ahead"].mean().round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="sau-ahead" src="/assets/data/article-charts.json" label="Return of the S&P 500 after inflation in the year after the US unemployment rate rose or fell, 1956 to 1989 and 1990 to 2024" code=code_ahead mcp="Using Shiller's real total return price of the S&P 500 and the monthly US unemployment rate, what was the average return over the 12 months starting one month later, after the unemployment rate had risen by half a point or more over a year, moved less, or fallen by half a point or more, from 1956 to 1989 and from 1990 to 2024, with data to 31 December 2025?" %}

**From 1956 to 1989, the year after unemployment had risen by half a point or more returned about 15% after inflation, against about 2% after it had fallen.** That gap is too large to be chance. Since 1990 it is gone: after a rise in unemployment shares returned about 8%, a little less than in other years.

Over the whole period the edge could simply be chance, and it rests on few episodes: the months of rising unemployment fall into sixteen separate stretches. My reading of the change is that in the recessions of 2001 and 2008 unemployment began to climb while shares still had a long way to fall, so a rise in unemployment no longer marked the late part of a fall. The data shows when the link broke down, not why.

## Four Bear Markets Came Without Lost Jobs

The lead of shares over unemployment holds once a recession is under way. It doesn't work the other way round, because a big fall in shares doesn't mean that jobs will follow. Of the eleven times since 1956 that the S&P 500 fell by a fifth or more from a record, four came without a recession:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1955-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")["United States"].astype(float)
unemployment.index = pd.PeriodIndex(unemployment.index.astype(str), freq="M")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# falls of at least 20% from a record close, to the lowest close before the next record
record, falls, falling = close.cummax(), [], False
peak, low_value, low_day = close.index[0], close.iloc[0], close.index[0]
for day, value in close.items():
    if value == record[day]:
        if falling:
            falls.append((peak, low_day))
        falling, peak, low_value, low_day = False, day, value, day
    else:
        if value < low_value:
            low_value, low_day = value, day
        falling = falling or value / record[day] - 1 <= -0.20

# the rise in the unemployment rate from the month of the record to a year after the low, in percentage points
for peak, low in falls:
    first, bottom = pd.Period(peak, "M"), pd.Period(low, "M")
    rise = unemployment.loc[first : bottom + 12].max() - unemployment[first]
    print(peak.date(), low.date(), round(close[low] / close[peak] - 1, 3), round(rise * 100, 1))
```
{% endcapture %}
{% include ft-chart.html id="sau-falls" src="/assets/data/article-charts.json" label="The rise in the US unemployment rate in each fall of the S&P 500 of 20 percent or more since 1956" code=code_falls mcp="For each fall of the S&P 500 of 20 percent or more from a record close since 1956, how much did the US unemployment rate rise from the month of the record to twelve months after the low, with data to 31 December 2025?" %}

**In 1962, 1966, 1987 and 2022 the S&P 500 fell by a fifth to a third, and the unemployment rate hardly moved.** In 1987 the market lost a third in a few months, most of it in the crash of 19 October, and unemployment went on falling. In 2022 shares fell as the Federal Reserve raised rates at the fastest pace in four decades, and the jobless rate stayed near its low. A professional who reads every bear market as the start of a recession would have been wrong about four in eleven.

The other trap is that the order says nothing about the length of the wait. After the dot-com bubble burst in 2000, the recession of 2001 was over by November that year, but shares kept falling for almost another year, to October 2002. They still hit bottom eight months before unemployment peaked, so the order held, but anyone who bought when the recession ended faced a further fall of about a third.

## What This Means for Reading a Jobs Report

In the data the idea holds up. In every US recession since 1957, shares hit bottom before unemployment peaked, at the median seven months earlier, and the count of payroll jobs turned after shares in all twelve since 1948. Shares turned first because they price what investors expect, while companies hire only once demand has come back.

For a professional, the unemployment rate is useful to date a recession, but it came too late to time the market: by the month it was visibly coming down, shares were typically two fifths above their low. A rise in unemployment once marked the late part of a fall in shares, but since 1990 it has not reliably pointed to better years ahead, and a large fall in shares without a recession is common enough that it proves nothing about jobs. The series that turned earlier, such as [the yield curve](/articles/yield-curve-inversion-recession) before a recession and [the sectors that lead out of one](/articles/sector-rotation-business-cycle), say more about the turn than the jobless rate does.

[^fama]: [Eugene F. Fama, Stock Returns, Expected Returns, and Real Activity, Journal of Finance, 1990](https://doi.org/10.1111/j.1540-6261.1990.tb02428.x){:target="_blank"}
[^cb]: [The Conference Board, US Leading Indicators](https://www.conference-board.org/topics/us-leading-indicators){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, Business Conditions and Expected Returns on Stocks and Bonds, Journal of Financial Economics, 1989](https://doi.org/10.1016/0304-405X(89)90095-0){:target="_blank"}
[^bhj]: [John H. Boyd, Jian Hu and Ravi Jagannathan, The Stock Market's Reaction to Unemployment News: Why Bad News Is Usually Good for Stocks, Journal of Finance, 2005](https://doi.org/10.1111/j.1540-6261.2005.00742.x){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 index (^GSPC) from January 1946 via Yahoo Finance; the US unemployment rate, monthly and seasonally adjusted, from January 1955, and nonfarm payrolls from 1939, both from the Bureau of Labor Statistics; the National Bureau of Economic Research's recession months; and Robert Shiller's US stock market data for the S&P 500 with dividends after inflation; all to 31 December 2025. The October 2025 unemployment rate was never published, because the household survey wasn't carried out during the federal government shutdown.

**How the series is built:** the unemployment rate is the share of the labour force without work and looking for it. Payrolls count paid jobs outside farming, from the survey of employers. The NBER marks a recession from the month after the peak of the economy to the month of its trough. Shiller's prices are monthly averages of daily closes.

**What I did to it:** the stock market low of a recession is the lowest daily close from the first recession month to 24 months after the last, or to the month before the next recession; the unemployment peak and payroll trough are the first month at the highest rate and the lowest number of jobs over the same months (in 1970 and 1982 the rate stayed at its high for two months). For the test of returns, I sorted the months from January 1956 to November 2024 by the change in the unemployment rate over the previous twelve months into three groups at half a percentage point either way, and averaged the real return of the S&P 500 with dividends over the twelve months starting one month later. The gap between the months after a rise of half a point or more and all other months has a t-value of 2.3 from 1956 to 1989, -0.4 from 1990 to 2024 and 1.4 over the whole period, with Newey-West standard errors over 12 lags. A bear market runs from a record close to the lowest close before the next record, with a fall of at least 20%.

**Limits:** ten recessions are few, and the monthly unemployment rate before 1955 isn't in the data, so the recessions of 1948-49 and 1953-54 are only in the payroll count. The split at 1990 sits near the middle of the sample and was chosen after looking at the data. The lows and peaks are dated with hindsight; at the time, neither was known to be the turn.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the S&P 500's daily prices, the US labour market series, the NBER recession dates and Shiller's data ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** G. William Schwert, [Stock Returns and Real Activity: A Century of Evidence](https://doi.org/10.1111/j.1540-6261.1990.tb02434.x){:target="_blank"} (Journal of Finance, 1990), which finds that US share prices lead production over more than a hundred years of data. [The yield curve as a recession signal](/articles/yield-curve-inversion-recession), on a signal that turned before the economy did. [Does sector rotation work through the business cycle?](/articles/sector-rotation-business-cycle), on how far share prices ran ahead of the recovery.

{% include ft-charts-script.html %}
