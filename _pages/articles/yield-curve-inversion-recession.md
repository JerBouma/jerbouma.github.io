---
title: "The Yield Curve as a Recession Signal"
seo_title: "Yield Curve Inversion and Recession: Every US Signal Since 1962"
date: 2028-02-15 15:00:00 +0100
last_modified_at: 2027-04-01
permalink: /articles/yield-curve-inversion-recession
excerpt: "Every US recession since 1962 came after long-term Treasury yields fell below short-term ones, usually about a year earlier. But two of the nine warnings were false alarms, and in four other large economies, taken together, fewer than half came true."
description: "Yield curve inversion and recession tested from 1962 to 2025: every US recession followed an inversion, but two of nine warnings were false alarms."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "When short-term interest rates rise above long-term ones, economists start counting the months to the next recession. I checked how good that habit is with US Treasury yields since 1962, four other economies and the stock market."
key_points:
  - "All eight US recessions from 1962 to 2025 came after the 10-year Treasury yield fell below the 3-month bill, usually about a year earlier."
  - "Seven of the nine US inversions were followed by a recession within two years. One of the two false alarms began in 2022, and during it the New York Fed's model gave the highest recession odds in more than 40 years."
  - "In Canada, the United Kingdom, Germany and France, taken together, fewer than half of the inversions were followed by a recession, and US stocks rose in the year after most US inversions."
cover:
  image: /assets/images/articles/yield-curve-inversion-recession/cover.jpg
  alt: "Two red flags with a black square in the middle, the warning flags for a hurricane, flying from a white pole against a blue sky with low white clouds."
  credit: "Hurricane Warning Flags for Sally, Tim Isbell, 2020, CC BY 2.5 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hurricane_Warning_Flags_for_Sally_(86546392).jpg"
  position: "50% 55%"
  creator: "Tim Isbell"
  license: "https://creativecommons.org/licenses/by/2.5/"
---

In August 2006 the 10-year US Treasury yield fell below the yield on the 3-month Treasury bill, on a monthly average. Seventeen months later, in January 2008, the United States was in a recession, which the National Bureau of Economic Research (NBER) later dated from a peak in December 2007. Every one of the eight US recessions between 1962 and 2025 came after an inversion like this one.

How reliable is the yield curve as a recession signal? In the United States it warned before every recession since 1962, usually about a year ahead. However, not every warning came true, it worked far less well in four other large economies, and it was a poor signal to sell stocks. This matters because the inversion is the recession signal that strategists, central banks and risk managers quote most. I use the monthly 10-year Treasury yield and 3-month bill rate with the NBER's recession dates from 1962. Next to those I use the OECD's interest rates and real GDP for Canada, the United Kingdom, Germany and France, and Robert Shiller's US stock market data. All series run to December 2025.

## All Eight US Recessions Came After an Inversion

The idea goes back to the late 1980s. [Arturo Estrella and Gikas Hardouvelis](https://doi.org/10.1111/j.1540-6261.1991.tb02674.x){:target="_blank"} showed in the Journal of Finance in 1991 that the spread between long and short Treasury yields predicted US output growth and recessions, and [Estrella and Frederic Mishkin](https://www.newyorkfed.org/research/current_issues/ci2-7.html){:target="_blank"} wrote in 1996 that the spread of the 10-year note over the 3-month bill beat other financial and macroeconomic indicators at predicting recessions two to six quarters ahead. The spread is simply the 10-year yield minus the 3-month yield, and it is normally positive because lenders want more for tying up money longer. When it turns negative, the curve is called inverted. The usual reading is that monetary policy is then tight compared with what the bond market expects for later years. How the spread has moved since 1962, around each recession:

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

**Every one of the eight US recessions since 1962 started within two years of the curve inverting.** An inversion is also rare: the spread was below zero in only about one month in six.

Counted from the other side, the record is weaker. Treating inverted months less than a year apart as one warning, the curve gave nine warnings, and seven of them were followed by a recession within two years. Seven warnings cover all eight recessions because the inversion that began in 1978 came before both the recession of 1980 and that of 1981. The two false alarms were the inversion of 1966 and 1967, when growth slowed in a credit crunch but the next recession came only in 1970, and the one that began in November 2022. That last one was the longest of all, at about two years, and there was still no recession by December 2025.

## The Warning Came About a Year Ahead, but Never at the Same Time

A recession signal is only useful if it comes early enough to act on and at a time you can plan around. How long each recession took to arrive after the curve first inverted:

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

**The recession typically came about a year after the curve inverted, but the wait was anything from six months to almost a year and a half.** That leaves enough time to change a portfolio or a budget, but the wait is too uncertain to time anything by. Someone who saw the curve invert in August 2006 and expected a recession within a year would have waited until early 2008.

The signal also kept working after the 1991 paper made it famous. Patterns in market data often fade once everybody knows them, and this one has not visibly done so, although the few inversions since then are not enough to be sure.

## The Model's Strongest Warning in Decades Was a False Alarm

The New York Fed turns the spread into a chance of a recession twelve months later, with a model that [Estrella and Mishkin](https://www.newyorkfed.org/research/current_issues/ci2-7.html){:target="_blank"} set out. The deeper the inversion, the higher the chance it gives, and a curve that is just inverted comes out at about 30%. The chance it gave each month since 1962:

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

**In May 2023 the model put the chance of a recession a year later at 71%, the highest in more than 40 years, and no recession followed.** That reading was higher than any the model gave before the recessions of 2001, 2008 and 2020, which all did happen.

So the size of the number says little about whether a warning is real. The peak before the 2008 recession was about the same as the one in 1966 and 1967, which turned out to be a false alarm. My reading is that it can tell a risky period from a calm one, but not a real warning from a false one.

## Outside the US Fewer Than Half the Signals Came True

A pattern found in American data needs a test in other economies. Few countries date their recessions the way the NBER does, so here a recession is two or more quarters in a row of falling real GDP. How the curve moved around each recession in Canada, the United Kingdom, Germany and France:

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

**In the four economies together, only about four in ten inversions were followed by a recession within two years.** Canada, with the longest history, had the most false alarms: its curve was inverted on and off for most of the late 1960s without a fall in GDP. The UK and Germany did better, though their histories are shorter.

All four curves inverted again between the summer of 2022 and the spring of 2023, and only the UK had a recession that started after that, a shallow one in the second half of 2023.

The recessions the curve missed were mostly ones that started with a shock elsewhere, such as Canada's contraction in 2015 after the oil price fell. My reading is that the curve picks up recessions that follow tight money better than those that start with a shock. The data shows the order of events, not the cause.

## Stocks Rose After Most Inversions

There are three traps in reading this signal. The first is to treat the inversion as a signal to sell shares. What US stocks did in the year after each inversion began, and until the recession arrived:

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

**US stocks rose in the year after five of the nine inversions.** On average they still did worse than in a normal year, but with only nine cases that gap could simply be chance. In three cases shares kept climbing right up to the recession, by almost 30% after the curve inverted in late 1978.

The second trap is to count the 2020 recession as a success. The curve inverted in June 2019, and the recession came after the pandemic shut down large parts of the economy, which no bond market could have seen coming nine months earlier. If you count it as luck, six of the nine warnings came true, still a majority, but well short of the perfect record that "every recession" suggests.

The third trap is timing. The NBER announces a recession long after it starts, so someone watching the curve does not know for months whether one has begun. A false alarm such as the one from 2022 can only be called that after two years without a recession.

## What This Means for a Recession Call

From 1962 to 2025 every US recession came after the 10-year Treasury yield fell below the 3-month bill, usually about a year earlier. Seven of the nine warnings came true, and one of the two false alarms is the longest inversion of all, which began in 2022. In four other large economies, taken together, fewer than half of the warnings came true.

For a professional the inversion is a good reason to raise the recession odds in a scenario set or a credit model, and a poor tool for timing. The wait varied by about a year, stocks rose after most inversions, and the model's strongest warning in decades turned out to be a false alarm. A risk team that lifts its recession weight when the curve inverts should keep it there for up to two years and expect to be early. The record also rests on few cases, so one more false alarm would weaken it quite a lot.

Next to that, I would look at the same spread in Canada, the UK, Germany and France, without expecting it to settle the question. All four inverted along with the US curve in 2006 and 2007, and a recession followed. They did so again from 2022, and this time only the UK had a recession that started afterwards.

### Data and method

**Source:** the 10-year Treasury constant maturity yield and the 3-month Treasury bill rate from the Federal Reserve Board's H.15 release, via FRED, January 1962 to December 2025, with the New York Fed's probit coefficients for the recession probability. The [NBER business cycle dates](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"} as a monthly indicator. The OECD's long-term and short-term interest rates and quarterly real GDP growth for Canada, the United Kingdom, Germany and France. Robert Shiller's [monthly US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, to December 2025.

**How the series is built:** the spread is the monthly average 10-year yield minus the monthly average 3-month bill yield, with the bill converted from its discount basis to a bond-equivalent yield, as the New York Fed does. The recession indicator is 1 from the month after an NBER peak to the trough month. The OECD slope uses the 3-month interbank rate, which in some years sits above a Treasury bill rate because of bank credit risk. Shiller's prices are monthly averages of daily closes, with dividends reinvested in his total return series.

**What I did to it:** I counted an inversion as a month with a negative spread and grouped inverted months less than 12 months apart into one episode, dated by its first month. A hit is an episode whose first month comes no more than 24 months before a recession starts. For the other countries I dated a recession from the first month of the first of two or more quarters of falling real GDP, started each country where both series are available (Canada 1961, France 1980, the UK 1986, Germany 1991) and left out the inversions under way when the data starts. Every inversion in the count has at least 24 months of data behind it.

**Limits:** nine US episodes is a small sample, and the choice of a 12-month gap and a 24-month window moves the count by an episode either way. The GDP rule for the other countries is not an official dating and finds more short recessions than the NBER would. The stock returns are before costs and taxes and run from monthly averages.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Treasury yields, the NBER dates, the OECD rates and GDP and Shiller's data directly, and has the New York Fed's recession probability built in ([economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code, and the MCP button a question that returns the same yields, probabilities or stock data.

**Further reading:** Arturo Estrella and Gikas A. Hardouvelis, [The Term Structure as a Predictor of Real Economic Activity](https://doi.org/10.1111/j.1540-6261.1991.tb02674.x){:target="_blank"} (Journal of Finance, 1991). Arturo Estrella and Frederic S. Mishkin, [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://doi.org/10.1162/003465398557320){:target="_blank"} (Review of Economics and Statistics, 1998). Eric C. Engstrom and Steven A. Sharpe, [The Near-Term Forward Yield Spread as a Leading Indicator: A Less Distorted Mirror](https://doi.org/10.1080/0015198X.2019.1625617){:target="_blank"} (Financial Analysts Journal, 2019).

{% include ft-charts-script.html %}
