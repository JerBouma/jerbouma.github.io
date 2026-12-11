---
title: "The Presidential Cycle in Stocks"
seo_title: "Presidential Cycle and Stocks: S&P 500 Tested From 1872 to 2024"
date: 2027-03-25 15:00:00 +0100
last_modified_at: 2027-03-25
permalink: /articles/presidential-election-cycle
excerpt: "From 1928 to 2024 the S&P 500 rose 14.0% on average in the year before a US presidential election and 6.1% in the other years. Before 1928 the gap was missing, and a trading rule built on it beat the market only in the years it was found in."
description: "The presidential cycle in stocks tested from 1872 to 2024: the S&P 500 rose 14.0% in pre-election years against 6.1% in others, but not before 1928."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Wall Street has long held that stocks follow the four-year rhythm of American politics, weak after an election and strong in the year before the next one. Ninety-seven years of the S&P 500 and 56 years before it test the claim, and the trading rule a 1980 paper built on it."
key_points:
  - "From 1928 to 2024 the S&P 500 rose 14.0% on average in the third year of a presidential term, the year before the election, against 6.1% in the other three years, and it rose in 19 of the 24 third years."
  - "From 1872 to 1927 the third year averaged 10.2% with dividends, about the same as the election year, and its median was the lowest of the four, so the pattern starts with the S&P 500's own history."
  - "The limit is that Allvine and O'Neill's rule, in stocks from the October of the midterm year to the October of the election year, returned 12.5% a year against 6.9% in its own sample (1960 to 1978) and 8.9% against 12.3% from 1978 to 2024."
cover:
  image: /assets/images/articles/presidential-election-cycle/cover.jpg
  alt: "Painting of a crowded election day in a small Missouri town: men in top hats and broad-brimmed hats gather on the steps of a courthouse porch where a voter takes an oath before a clerk, while others drink, argue and sit in the dusty street with a white dog among them."
  credit: "The County Election, George Caleb Bingham, 1852, public domain (Saint Louis Art Museum, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:George_Caleb_Bingham_-_The_County_Election_-_44-2001_-_Saint_Louis_Art_Museum.jpg"
  position: "50% 45%"
  creator: "George Caleb Bingham"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1928 to 2024 the S&P 500 rose 14.0% on average in the third year of an American presidential term, the year before the next election. In the other three years it rose 6.1%. The index went up in 19 of those 24 pre-election years, and since 1939 it never fell more than 0.7% in one.

Do stocks follow the four-year cycle of American politics? In the S&P 500's own history the pre-election year was the best of the four and the midterm year the weakest, but the gap is too small to rule out chance, it was missing in the 56 years before 1928, and the trading rule built on it fell behind the market once its authors had published it. This matters because the cycle is one of the most quoted calendar patterns on Wall Street, and the dates are known decades in advance. I use the S&P 500's yearly closing prices from 1928, Robert Shiller's monthly stock market data from 1871, Kenneth French's daily US market returns from 1926 and eleven other stock indices from 1993, all to December 2024.

## The Third Year Did Best

The idea comes from practitioners. Yale Hirsch made it a fixture of his Stock Trader's Almanac, and [Fred Allvine and Daniel O'Neill](https://rpc.cfainstitute.org/research/financial-analysts-journal/1980/stock-market-returns-and-the-presidential-election-cycle-implications-for-market-efficiency){:target="_blank"} brought it to the Financial Analysts Journal in September 1980. They argued that from 1960 the American economy had been managed to expand before an election and contract after it. Over 1961 to 1978 stocks returned 21.7% on average in the year starting two years before an election and 3.6% in the year right after one. The yearly price return of the S&P 500 by year of the term, average and median:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="yearly")["Close"]
returns = close.pct_change().dropna()
returns.index = returns.index.year
returns = returns.loc[1928:2024]

# year 1 follows the election (1929, 1933, ...), year 4 is the election year (1928, 1932, ...)
term = pd.Series([{1: 1, 2: 2, 3: 3, 0: 4}[year % 4] for year in returns.index], index=returns.index)
by_year = returns.groupby(term).agg(["mean", "median", "count"])

# the third year against the other three
dates = pd.PeriodIndex([str(year) for year in returns.index], freq="Y").to_timestamp()
third_year = pd.Series((term == 3).astype(float).values, index=dates)
effect = seasonality_model.get_calendar_effect(pd.Series(returns.values, index=dates), third_year, name="Year 3", lags=0)
```
{% endcapture %}
{% include ft-chart.html id="pc-years" src="/assets/data/article-charts.json" label="Average and median yearly price return of the S&P 500 by year of the US presidential term, 1928 to 2024" code=code_years mcp="What were the yearly returns of the S&P 500 index ^GSPC in every year from 1928 to 2024, and what was the average return in the years before a presidential election (1931, 1935, ... 2023) and in the other years?" %}

**From 1928 to 2024 the S&P 500 rose 14.0% on average in the third year of the term and 6.1% in the other years.** The median tells the same story at 18.1% for the third year, and the midterm year was the weakest with an average of 3.3% and a median of 0.6%. Eleven of the 24 midterm years were losses, including 1974, 2002 and 2022.

The difference between the third year and the rest has a t-statistic of 1.9, just short of the usual bar of 2. From 1981 to 2024, after Allvine and O'Neill's paper, the gap was about the same: 16.5% against 8.2%, with a t-statistic of 1.8. Calendar patterns usually shrink once they are published, so this one is an exception.

## The Pattern Was Missing Before 1928

A pattern found in one stretch of data needs a test on years its discoverers didn't look at. Shiller's data reaches back to 1871, through the Cowles Commission's index that he links to the S&P 500, and adds dividends, so it covers 14 terms before the S&P 500 starts. The average yearly total return of US stocks by year of the term, before 1928, from 1928 to 1980 and after the paper:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# nominal total return from December to December: the real total return price times the CPI
december = shiller[shiller.index.str.endswith("-12")]
total = (december["Real Total Return Price"] * december["Consumer Price Index"]).pct_change().dropna()
total.index = [int(month[:4]) for month in total.index]

term = pd.Series([{1: 1, 2: 2, 3: 3, 0: 4}[year % 4] for year in total.index], index=total.index)
periods = {"1872 to 1927": (1872, 1927), "1928 to 1980": (1928, 1980), "1981 to 2024": (1981, 2024)}
by_period = pd.DataFrame({name: total.loc[start:end].groupby(term.loc[start:end]).mean() for name, (start, end) in periods.items()})
```
{% endcapture %}
{% include ft-chart.html id="pc-periods" src="/assets/data/article-charts.json" label="Average yearly total return of US stocks by year of the presidential term, 1872 to 1927, 1928 to 1980 and 1981 to 2024" code=code_periods mcp="Using Robert Shiller's US stock market data, what were the price, the dividend and the real total return price of the S&P Composite index in December of every year from 1871 to 1927?" %}

**From 1872 to 1927 the third year averaged 10.2% with dividends, the same as the election year and only 1.3 percentage points above the other years.** Its median of 5.5% was the lowest of the four. Those are the terms of presidents from Grant to Coolidge, with the same election calendar and no sign of the cycle.

From 1928 to 1980 the third year was ahead by 8.6 points, and from 1981 to 2024 by 5.2 points, so the gap held up after the paper. What changed after 1980 is the first year of the term, which averaged 18.5% and edged out the third. My reading is that the pattern belongs to the era of active fiscal and monetary policy that Allvine and O'Neill described, which fits its absence before 1928. The data shows the timing, not the cause.

## The Trading Rule Worked in Its Own Sample

Allvine and O'Neill also tested a rule: buy stocks on the last trading day of October two years before an election, sell on the last trading day of October before it, and stay out for the other two years. From 1960 to 1978 it returned 5.4% a year in their test, against 2% for buying and holding. The value of a dollar in the US market held throughout, with their rule and in Treasury bills, with dividends and interest:

{% capture code_rule %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
factors = factors.loc["1926-11-01":"2024-12-31"]
market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(factors.index.to_period("M")).prod() - 1
bills = (1 + factors["RF"]).groupby(factors.index.to_period("M")).prod() - 1

# in stocks from November of the midterm year to October of the election year, in bills otherwise
invested = [(month.year % 4 == 2 and month.month >= 11) or month.year % 4 == 3 or (month.year % 4 == 0 and month.month <= 10) for month in market.index]
rule = pd.Series(np.where(invested, market, bills), index=market.index)


def per_year(monthly):
    return (1 + monthly).prod() ** (12 / len(monthly)) - 1


windows = {"1926 to 1960": ("1926-11", "1960-10"), "1960 to 1978": ("1960-11", "1978-10"), "1978 to 2024": ("1978-11", "2024-10")}
summary = pd.DataFrame({
    name: {"Market": per_year(market.loc[a:b]), "Rule": per_year(rule.loc[a:b]), "Bills": per_year(bills.loc[a:b])}
    for name, (a, b) in windows.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="pc-rule" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market, with Allvine and O'Neill's election-cycle rule, and in Treasury bills, 1926 to 2024" code=code_rule mcp="What was the total return of the S&P 500 index ^GSPC from the end of October 1974 to the end of October 1976, and from the end of October 2006 to the end of October 2008?" %}

**From November 1960 to October 1978 the rule returned 12.5% a year with dividends against 6.9% for the market, and from November 1978 to October 2024 it returned 8.9% against 12.3%.** In the paper's own years the two years out of the market were bad ones: stocks lost 4.0% a year in them while bills paid 5.3%. After 1978 those same years earned 10.8% a year in stocks against 4.0% in bills, so sitting them out cost more than the cycle gave back.

The years before the paper show the same. From November 1926 to October 1960 the rule returned 6.1% a year against 8.9% for the market. Over the whole 98 years it lost 1.6 points a year to buying and holding before costs, with less risk: a yearly volatility of 13.0% against 18.4%. That is roughly what holding stocks half of the time gives, without the cycle adding anything.

## Twenty-Four Terms Are a Small Sample

The S&P 500 gives 24 complete terms, so each year of the term rests on 24 observations, with yearly returns that swing by 20 points around their average. The return of every year of every term since 1929, with eleven other markets on the American calendar in the second tab:

{% capture code_terms %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

markets = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^IBEX", "^SSMI", "^N225", "^HSI", "^AXJO", "^BSESN"]
toolkit = Toolkit(markets, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-01-01", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="yearly")["Close"][markets]
close.index = close.index.year
returns = close.pct_change()

# the S&P 500 per term: one row per inauguration year, one column per year of the term
sp500 = returns["^GSPC"].loc[1929:2024]
terms = pd.DataFrame([sp500.loc[start:start + 3].values for start in range(1929, 2025, 4)], index=range(1929, 2025, 4), columns=["Year 1", "Year 2", "Year 3", "Year 4"])

# the twelve markets per year of the US term, 1993 to 2024
recent = returns.loc[1993:2024]
term = pd.Series([{1: 1, 2: 2, 3: 3, 0: 4}[year % 4] for year in recent.index], index=recent.index)
by_market = recent.groupby(term).mean().T
```
{% endcapture %}
{% include ft-chart.html id="pc-terms" src="/assets/data/article-charts.json" label="Yearly price return of the S&P 500 in every presidential term from 1929 to 2024, and twelve stock markets by year of the US term, 1993 to 2024" code=code_terms mcp="What were the yearly returns of the S&P 500 ^GSPC, the DAX ^GDAXI, the FTSE 100 ^FTSE and the Nikkei 225 ^N225 in 1994, 2002, 2010, 2018 and 2022?" %}

**A test of whether the four years of the term share one average gives a p-value of 0.27, so the full pattern could well be chance.** The third year stands out only because it is compared with the other three together, and that comparison was chosen after looking at the data. Next to that, a few years move the averages a lot. Without 1931, when the index fell 47.1%, the third year averages 16.6%. Without its three best years, 1935, 1975 and 1995, it averages 10.9%.

The other markets show a second trap. From 1993 to 2024 the first year of the US term beat the third in 11 of the 12 indices, and the midterm year averaged a loss in 10 of them. That is the American cycle showing up in London, Frankfurt and Tokyo, which suggests that a handful of world bear markets decided the ranking: 2002 and 2022 were midterm years, and 2008 an election year. With eight observations per year of the term, three global crises are enough to make a cycle.

## What This Means for a Market Outlook

From 1928 to 2024 the S&P 500 rose 14.0% on average in the year before a presidential election and 6.1% in the other years, and the midterm year was the weakest at 3.3%. The gap was not there from 1872 to 1927, it rests on 24 terms with a t-statistic of 1.9, and the rule that Allvine and O'Neill built on it beat the market only in the years they studied.

For a professional the cycle is a weak prior at best. It is no reason to change an equity allocation. Even the weak years of the term beat Treasury bills by far more than the cycle added, so being out of the market in them cost 1.6 points a year over 98 years. A forecast or a scenario that leans on the year of the term should show what it gives without the handful of crises that fell in midterm years.

The series to watch is the return of the midterm and pre-election years against the other years over a rolling set of terms, next to the same split for markets outside the US. When the American cycle shows up just as clearly in Frankfurt and Tokyo, as it did from 1993 to 2024, the pattern says more about the dates of world bear markets than about American politics.

### Data and method

**Source:** the S&P 500's yearly closing prices from 1927 to 2024 and those of eleven other stock indices from 1992 to 2024, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. Robert Shiller's [monthly US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, January 1871 to December 2024. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2024.

**How the series is built:** year 1 of a term is the year after the election (1929, 1933 and so on), year 2 the midterm year, year 3 the year before the election and year 4 the election year itself. The term counts by the calendar, so the terms that changed president along the way, such as 1945 and 1974, keep their place. The S&P 500's returns are price returns from the last close of one year to the last close of the next. Shiller's prices are monthly averages of daily closes, so his years run from December average to December average and include dividends. French's market is the value-weighted return of all US shares, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I compounded French's daily returns into months and held the market from November of each midterm year to October of the election year and bills otherwise, which is Allvine and O'Neill's rule with total returns instead of their price index. The test of the third year against the others is a regression on a dummy, without autocorrelation correction for yearly data, and the test of equal averages is a one-way analysis of variance. For the other markets I used the years from 1993, the first with a full-year return for ten of the twelve indices, and from 1994 and 1998 for the IBEX 35 and the Sensex.

**Limits:** the index returns are before costs and taxes, and the rule is a test, not a strategy that was run. Shiller's data before 1928 is a reconstruction from fewer and larger companies than the later S&P 500. Each year of the term rests on 24 observations from 1928, so one crash such as 1931 moves an average by more than two points, and the markets outside the US move together, so twelve markets are not twelve separate tests.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, Shiller's data and French's files directly and has the calendar-effect test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code, and the MCP button a question that returns the same index returns or Shiller's data.

**Further reading:** Fred C. Allvine and Daniel E. O'Neill, [Stock Market Returns and the Presidential Election Cycle: Implications for Market Efficiency](https://doi.org/10.2469/faj.v36.n5.49){:target="_blank"} (Financial Analysts Journal, 1980). James R. Booth and Lena Chua Booth, [Is Presidential Cycle in Security Returns Merely a Reflection of Business Conditions?](https://doi.org/10.1016/S1058-3300(02)00061-7){:target="_blank"} (Review of Financial Economics, 2003). Pedro Santa-Clara and Rossen Valkanov, [The Presidential Puzzle: Political Cycles and the Stock Market](https://doi.org/10.1111/1540-6261.00590){:target="_blank"} (Journal of Finance, 2003).

{% include ft-charts-script.html %}
