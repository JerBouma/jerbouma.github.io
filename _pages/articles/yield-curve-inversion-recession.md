---
title: "The Yield Curve as a Recession Signal"
seo_title: "Yield Curve Inversion and Recession: Every US Signal Since 1962"
date: 2027-04-01 15:00:00 +0200
last_modified_at: 2027-04-01
permalink: /articles/yield-curve-inversion-recession
excerpt: "Every one of the eight US recessions from 1962 to 2025 came after the 10-year Treasury yield fell below the 3-month bill, 6 to 17 months earlier. Two of the nine inversions were false alarms, and outside the US fewer than half were followed by a recession."
description: "Yield curve inversion and recession tested from 1962 to 2025: all eight US recessions followed an inversion, but two of nine signals were false alarms."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "When short-term rates rise above long-term rates, economists start counting the months to the next recession. Sixty-four years of US Treasury yields, four other economies and the stock market show how good that habit is."
key_points:
  - "From 1962 to 2025 all eight US recessions came after the 10-year Treasury yield fell below the 3-month bill, with a median of 13 months between the first inverted month and the start of the recession."
  - "Seven of the nine inversions were followed by a recession within two years. The inversions that began in 1966 and in November 2022 were not, although the New York Fed's model put the chance at 71% in May 2023."
  - "The limit is that in Canada, the United Kingdom, Germany and France only 11 of 27 inversions were followed by two quarters of falling real GDP within two years, and US stocks rose in the twelve months after five of the nine US inversions."
cover:
  image: /assets/images/articles/yield-curve-inversion-recession/cover.jpg
  alt: "Two red flags with a black square in the middle, the warning flags for a hurricane, flying from a white pole against a blue sky with low white clouds."
  credit: "Hurricane Warning Flags for Sally, Tim Isbell, 2020, CC BY 2.5 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hurricane_Warning_Flags_for_Sally_(86546392).jpg"
  position: "50% 55%"
  creator: "Tim Isbell"
  license: "https://creativecommons.org/licenses/by/2.5/"
---

In August 2006 the 10-year US Treasury yield fell below the yield on the 3-month Treasury bill, on a monthly average. Seventeen months later, in January 2008, the United States was in a recession, which the National Bureau of Economic Research (NBER) later dated from a peak in December 2007. Every one of the eight US recessions between 1962 and 2025 came after the same inversion.

How reliable is the yield curve as a recession signal? In the United States it warned of every recession since 1962, 6 to 17 months ahead, but two of its nine signals were false alarms, it worked far less well in four other large economies, and stocks rose after it in more cases than they fell. This matters because the inversion is the recession signal that strategists, central banks and risk managers quote most, and it comes with a lead time long enough to act on. I use the monthly 10-year Treasury yield and 3-month bill rate with the NBER's recession dates from 1962, the OECD's interest rates and real GDP for Canada, the United Kingdom, Germany and France, and Robert Shiller's US stock market data, all to December 2025.

## All Eight US Recessions Came After an Inversion

The idea goes back to the late 1980s. [Arturo Estrella and Gikas Hardouvelis](https://doi.org/10.1111/j.1540-6261.1991.tb02674.x){:target="_blank"} showed in the Journal of Finance in 1991 that the spread between long and short Treasury yields predicted US output growth and recessions, and [Estrella and Frederic Mishkin](https://www.newyorkfed.org/research/current_issues/ci2-7.html){:target="_blank"} wrote in 1996 that the spread of the 10-year note over the 3-month bill beat other financial and macroeconomic indicators at predicting recessions two to six quarters ahead. The usual reading is that an inverted curve means monetary policy is tight against what the bond market expects for later years. The spread from 1962 to 2025, with the NBER's recessions shaded:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1962-01-01", end_date="2025-12-31")

# 10-year Treasury yield, 3-month bill (bond-equivalent) and their spread, monthly averages
probability = economics.get_yield_curve_recession_probability()
spread = probability["Term Spread"]

# 1 in the months of an NBER recession, 0 otherwise
recession = economics.get_recession_indicator()["United States"]

# inverted months less than 12 months apart form one episode, dated by its first month
inverted = spread[spread < 0].index
episodes = []
for month in inverted:
    if episodes and (month - episodes[-1][1]).n <= 12:
        episodes[-1][1] = month
    else:
        episodes.append([month, month])
```
{% endcapture %}
{% include ft-chart.html id="yci-spread" src="/assets/data/article-charts.json" label="US term spread, 10-year Treasury yield minus the 3-month bill, with NBER recessions, 1962 to 2025" code=code_spread mcp="What were the 10-year Treasury yield, the 3-month Treasury bill yield and the term spread of the US every month from January 1962 to December 2025, and in which months was the spread below zero?" %}

**The recessions of 1970, 1973, 1980, 1981, 1990, 2001, 2008 and 2020 all started within two years of the curve inverting.** In four of the eight, the earliest four, the curve was still inverted when the recession started. The spread was negative in 16% of the 768 months, so an inversion is a rare state, and its deepest point was minus 3.5 percentage points in December 1980, when the Fed under Paul Volcker held short rates far above long ones.

Counted the other way around, the record is weaker. I group inverted months that are less than a year apart into one episode, which gives nine episodes from 1962 to 2025. Seven were followed by a recession within 24 months. The two that were not are the inversion of 1966 and 1967, when growth slowed in a credit crunch but the next recession came only in January 1970, and the one that began in November 2022. That was the longest unbroken inversion of the nine, at 25 months, and the curve dipped just below zero again in March and April 2025, with no recession to December 2025.

## The Warning Came 6 to 17 Months Ahead

A recession signal is only useful if its lead is long enough to act on and short enough to plan around. The months from the first inverted month of each episode to the start of the next recession:

{% capture code_lead %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1962-01-01", end_date="2025-12-31")

probability = economics.get_yield_curve_recession_probability()
spread = probability["Term Spread"]
recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.to_timestamp().to_period("M")

# the first month of each NBER recession
starts = recession[(recession == 1) & (recession.shift(1) == 0)].index

# the first month of each inversion episode (inverted months less than 12 months apart)
inverted = spread[spread < 0].index
firsts = [month for k, month in enumerate(inverted) if k == 0 or (month - inverted[k - 1]).n > 12]

# months to the next recession, a hit when it is 24 months or less
lead = pd.Series({str(first): next(((start - first).n for start in starts if start >= first), None) for first in firsts})
```
{% endcapture %}
{% include ft-chart.html id="yci-lead" src="/assets/data/article-charts.json" label="Months from the first month with an inverted US yield curve to the start of the next recession, 1962 to 2025" code=code_lead mcp="What was the US yield curve recession probability and term spread every month from 2018 to 2020, and in which month did the spread first fall below zero before the 2020 recession?" %}

**The median lead was 13 months, and the range ran from 6 months before the 1973 recession to 17 months before the one that started in 2008.** That is long enough to change a portfolio or a budget, and too uncertain to time anything by. Someone who saw the curve invert in August 2006 and expected a recession within a year would have waited five months longer than that, while in 1973 the recession came six months after the first inverted month.

The 1991 paper makes a natural dividing line for an out-of-sample test. Before it, four of the five inversion episodes were followed by a recession within two years. After it, three of four were, and all three recessions after 1991 had an inversion ahead of them. The signal did not visibly fade once it became well known, which is rare for a pattern in market data, although four inversions are too few to be sure.

## The Model Put the Odds at 71% in 2023

The New York Fed turns the spread into a probability of a recession twelve months later with a probit model that [Estrella and Mishkin](https://www.newyorkfed.org/research/current_issues/ci2-7.html){:target="_blank"} set out, so the signal gets a size as well as a sign. A curve that is just inverted gives about 30%. The probability by the month it is calculated, with the NBER's recessions shaded:

{% capture code_prob %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1962-01-01", end_date="2025-12-31")

# N(-0.5333 - 0.6330 x spread in percentage points): the chance of a recession twelve months later
probability = economics.get_yield_curve_recession_probability()["Recession Probability"]

# the highest probability after the 1996 paper, and the months above 30% from 2022 to 2025
peak_after = probability.loc["1996-07":].agg(["max", "idxmax"])
months_above = (probability.loc["2022":"2025"] > 0.3).sum()
```
{% endcapture %}
{% include ft-chart.html id="yci-prob" src="/assets/data/article-charts.json" label="Probability of a US recession twelve months ahead implied by the yield curve, New York Fed model, with NBER recessions, 1962 to 2025" code=code_prob mcp="What was the New York Fed yield curve recession probability every month from 1962 to 2025, what was its highest value from 2022 to 2025, and when was it last that high before?" %}

**In May 2023 the model put the chance of a recession a year later at 71%, the highest since October 1979, and it was above 30% in 27 months between November 2022 and April 2025 without a recession in the data.** Before the three recessions after 1996 the highest readings in the two years ahead were 46% (2001), 42% (2008) and 38% (2020), so the false alarm that began in 2022 was stronger than any of the signals that came true in the same three decades. Only the inversion of 1978 to 1981 went higher, in years of double-digit inflation.

The probability is less of a forecast than it looks. Its coefficients are fitted on the whole history, recessions included, so before 1996 the line shows a number nobody could have calculated at the time. Next to that, a peak of 42% before the 2008 recession and 41% in 1966 and 1967, ahead of a false alarm, says that the model can rank months by risk but cannot tell a real warning from a false one when the inversion starts.

## Outside the US Fewer Than Half the Signals Came True

A pattern found in American data needs a test in other economies. Few countries have an official recession dating like the NBER's, so here a recession is two or more quarters in a row of falling real GDP, and the curve is the OECD's 10-year government yield minus the 3-month interbank rate. The slope and the recessions of Canada, the United Kingdom, Germany and France, each from the first year both series are available:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = ["Canada", "United Kingdom", "Germany", "France"]
economics = Economics(start_date="1953-01-01", end_date="2025-12-31")

# 10-year government bond yield minus the 3-month interbank rate, monthly
slope = economics.get_yield_curve_slope(countries=countries, period="monthly")

# quarter-on-quarter real GDP growth: a recession is two or more falling quarters in a row
economics_quarterly = Economics(start_date="1953-01-01", end_date="2025-12-31", quarterly=True)
growth = economics_quarterly.get_gross_domestic_product_growth(countries=countries)
falling = growth < 0
recession_quarter = falling & (falling.shift(1, fill_value=False) | falling.shift(-1, fill_value=False))
```
{% endcapture %}
{% include ft-chart.html id="yci-markets" src="/assets/data/article-charts.json" label="Yield curve slope and quarters of falling real GDP in Canada, the United Kingdom, Germany and France" code=code_markets mcp="What was the yield curve slope of Canada, the United Kingdom, Germany and France every month from July 2022 to December 2025, and in which month did each first turn negative?" %}

**Across the four economies only 11 of 27 inversions were followed by a recession within two years, against seven of nine in the United States.** Canada, with the longest history, had 13 inversions from 1961 and four hits, and its curve was inverted on and off from 1965 to 1970 without a fall in GDP within two years. France had one hit in five. The UK did better at three of five and Germany at three of four, on shorter histories that both count 2020 as a hit.

The latest inversions pulled the record down. All four curves inverted between August 2022 and April 2023, and only the UK had a recession that started afterwards, a shallow one in the second half of 2023. Germany was already in recession when its curve inverted in January 2023, so the signal came too late there.

Looking back from the recessions, 15 of 21 had an inversion in the two years before them. The misses include Canada's 2015 contraction after the oil price fell, Germany's short contractions in 2004, 2012 and 2022, and Canada's 2008 recession, which started 25 months after its curve inverted, one month outside the window. My reading is that the curve picks up recessions that follow tight money better than those that start with a shock elsewhere. The data shows the order of events, not the cause.

## Stocks Rose After Five of Nine Inversions

The first trap is to treat the inversion as a sell signal for equities. The S&P Composite's total return with dividends in the twelve months after the first inverted month of each episode, and from that month to the start of the recession:

{% capture code_stocks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1962-01-01", end_date="2025-12-31")

# total return index: Shiller's real total return price times the CPI
shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
total = shiller["Real Total Return Price"] * shiller["Consumer Price Index"]

firsts = ["1966-01", "1968-12", "1973-06", "1978-11", "1989-06", "2000-07", "2006-08", "2019-06", "2022-11"]
twelve_months = pd.Series({first: total.loc[pd.Period(first, "M") + 12] / total.loc[first] - 1 for first in firsts})

# every 12-month window from January 1962 to December 2025, for comparison
every_window = (total.shift(-12) / total - 1).loc["1962-01":"2024-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="yci-stocks" src="/assets/data/article-charts.json" label="Total return of US stocks in the twelve months after each yield curve inversion and up to the recession, 1966 to 2022" code=code_stocks mcp="Using Robert Shiller's US stock market data, what were the real total return price and the consumer price index in July 2000, July 2001, August 2006 and January 2008?" %}

**Stocks returned 2.7% on average in the twelve months after an inversion began, against 11.9% over all twelve-month windows from 1962, but the average hides a split: they rose in five of the nine cases.** The median was 9.5%, and nine cases are too few to rule out that the gap with an ordinary year is chance.

Between the first inversion and the start of the recession, stocks gained 29.9% after November 1978, 9.9% after August 2006 and 6.1% after June 1989. The twelve-month losses came after the inversions of 1966, 1968, 1973 and 2000, the worst a fall of 17.2% from July 2000.

The second trap is the 2020 recession. The curve inverted in June 2019 and the recession started in March 2020, after the pandemic shut down large parts of the economy, which no bond market could have priced nine months earlier. Count it as luck and the US record falls from seven of nine to six of nine, still a majority, and well below the clean record that the eight-for-eight count suggests.

The third is the dating itself. The NBER announces a recession long after it starts, so in real time a professional watching the curve does not know for months whether a recession has begun. An inversion such as the one that began in 2022 can only be called a false alarm once two years have passed without a recession and the NBER has had time to look back at them.

## What This Means for a Recession Call

From 1962 to 2025 all eight US recessions came after the 10-year Treasury yield fell below the 3-month bill, with a median lead of 13 months and a range of 6 to 17. Seven of the nine inversions came true within two years, the record held after the 1991 paper, and the two false alarms include the longest unbroken inversion of the period, from 2022 to 2024. In four other economies the signal came true for 11 of 27 inversions.

For a professional the inversion is a good reason to raise the recession odds in a scenario set or a credit model, and a poor timing tool. The lead varied by almost a year, stocks rose after most inversions, and the strongest reading the model gave in three decades turned out to be a false alarm. A risk team that lifts its recession weight when the curve inverts should keep it there for up to two years, and expect to be early. The record also rests on few cases: one more false alarm would take it to seven of ten.

Next to the spread itself, I would look at the same spread in Canada, the UK, Germany and France, without expecting it to settle the question. All four of those curves also inverted around two of the four US inversions since 1991. The first time, in 2006 and 2007, a recession followed, and the second time, from 2022, it did not. Before the recessions of 2001 and 2020 the French curve never inverted at all. The inversion that began in 2022 was also the deepest and the longest of those four, so a stronger signal was no guarantee of a recession either.

### Data and method

**Source:** the 10-year Treasury constant maturity yield and the 3-month Treasury bill rate from the Federal Reserve Board's H.15 release, via FRED, January 1962 to December 2025, with the New York Fed's probit coefficients for the recession probability. The [NBER business cycle dates](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"} as a monthly indicator. The OECD's long-term and short-term interest rates and quarterly real GDP growth for Canada, the United Kingdom, Germany and France. Robert Shiller's [monthly US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, to December 2025.

**How the series is built:** the spread is the monthly average 10-year yield minus the monthly average 3-month bill yield, with the bill converted from its discount basis to a bond-equivalent yield, as the New York Fed does. The recession indicator is 1 from the month after an NBER peak to the trough month. The OECD slope uses the 3-month interbank rate, which in some years sits above a Treasury bill rate because of bank credit risk. Shiller's prices are monthly averages of daily closes, with dividends reinvested in his total return series.

**What I did to it:** I counted an inversion as a month with a negative spread and grouped inverted months less than 12 months apart into one episode, dated by its first month. A hit is an episode whose first month comes no more than 24 months before a recession starts. For the other countries I dated a recession from the first month of the first of two or more quarters of falling real GDP, started each country where both series are available (Canada 1961, France 1980, the UK 1986, Germany 1991) and left out the inversions under way when the data starts. Every inversion in the count has at least 24 months of data behind it.

**Limits:** nine US episodes is a small sample, and the choice of a 12-month gap and a 24-month window moves the count by an episode either way. The GDP rule for the other countries is not an official dating and finds more short recessions than the NBER would. The stock returns are before costs and taxes and run from monthly averages.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Treasury yields, the NBER dates, the OECD rates and GDP and Shiller's data directly, and has the New York Fed's recession probability built in ([economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code, and the MCP button a question that returns the same yields, probabilities or stock data.

**Further reading:** Arturo Estrella and Gikas A. Hardouvelis, [The Term Structure as a Predictor of Real Economic Activity](https://doi.org/10.1111/j.1540-6261.1991.tb02674.x){:target="_blank"} (Journal of Finance, 1991). Arturo Estrella and Frederic S. Mishkin, [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://doi.org/10.1162/003465398557320){:target="_blank"} (Review of Economics and Statistics, 1998). Eric C. Engstrom and Steven A. Sharpe, [The Near-Term Forward Yield Spread as a Leading Indicator: A Less Distorted Mirror](https://doi.org/10.1080/0015198X.2019.1625617){:target="_blank"} (Financial Analysts Journal, 2019).

{% include ft-charts-script.html %}
