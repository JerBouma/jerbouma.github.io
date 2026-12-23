---
title: "The Presidential Cycle in Stocks"
seo_title: "Presidential Cycle and Stocks: S&P 500 Tested From 1872 to 2025"
date: 2028-01-18 15:00:00 +0100
last_modified_at: 2027-03-25
permalink: /articles/presidential-election-cycle
excerpt: "Since 1928 the S&P 500 has done best in the year before a US presidential election. Before 1928 that was not so, the gap could still be chance, and a trading rule built on it beat the market only in the years it was found in."
description: "The presidential cycle in stocks tested from 1872 to 2025: the S&P 500 rose about 14% in pre-election years against 6% in others since 1928, but not before."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Wall Street has long held that stocks follow the four-year rhythm of American politics, weak after an election and strong in the year before the next one. I tested the claim on a century and a half of US stock prices, and with the trading rule a 1980 paper built on it."
key_points:
  - "Since 1928 the S&P 500 rose about 14% a year on average in the year before a presidential election, more than twice as much as in the other years, but with only 24 such years the gap could still be chance."
  - "In the 56 years before 1928 the year before an election was hardly better than the others, so the cycle belongs to the S&P 500's own history."
  - "A 1980 trading rule that holds stocks only in the two strongest years of the term beat the market in the years it was found in, and fell behind it afterwards."
cover:
  image: /assets/images/articles/presidential-election-cycle/cover.jpg
  alt: "Painting of a crowded election day in a small Missouri town: men in top hats and broad-brimmed hats gather on the steps of a courthouse porch where a voter takes an oath before a clerk, while others drink, argue and sit in the dusty street with a white dog among them."
  credit: "The County Election, George Caleb Bingham, 1852, public domain (Saint Louis Art Museum, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:George_Caleb_Bingham_-_The_County_Election_-_44-2001_-_Saint_Louis_Art_Museum.jpg"
  position: "50% 45%"
  creator: "George Caleb Bingham"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1928 to 2025 the S&P 500 did best in the third year of an American presidential term, the year before the next election. It rose about 14% on average in those years, more than twice the 6% of the other three years.

Do stocks follow the four-year cycle of American politics? In the S&P 500's own history they seem to, but returns swing so much from year to year that the gap could simply be chance. In the 56 years before 1928 there was no such gap, and a trading rule built on the cycle stopped beating the market once it was published.

That is close to what the textbook predicts. Election dates are known decades in advance, so in an efficient market, where prices already reflect what everyone knows, investors trading on a pattern this well known should make it disappear, and the return on shares goes to those who stay invested. This article tests only the calendar of the four-year term, not which party governs or what it does. I use the S&P 500's yearly closing prices from 1928, Robert Shiller's monthly stock market data from 1871, Kenneth French's daily US market returns from 1926 and eleven other stock indices from 1993, all to December 2025.

## The Year Before an Election Did Best

The idea comes from practitioners. Yale Hirsch made it a fixture of his Stock Trader's Almanac, and [Fred Allvine and Daniel O'Neill](https://rpc.cfainstitute.org/research/financial-analysts-journal/1980/stock-market-returns-and-the-presidential-election-cycle-implications-for-market-efficiency){:target="_blank"} brought it to the Financial Analysts Journal in September 1980. They argued that from 1960 the American economy had been managed to grow before an election and slow down after it, with stocks following. The S&P 500 went along with that story:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.technicals.seasonality import seasonality_model

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="yearly")["Close"]
returns = close.pct_change().dropna()
returns.index = returns.index.year
returns = returns.loc[1928:2025]

# year 1 follows the election (1929, 1933, ...), year 4 is the election year (1928, 1932, ...)
term = pd.Series([{1: 1, 2: 2, 3: 3, 0: 4}[year % 4] for year in returns.index], index=returns.index)
by_year = returns.groupby(term).agg(["mean", "median", "count"])

# the third year against the other three
dates = pd.PeriodIndex([str(year) for year in returns.index], freq="Y").to_timestamp()
third_year = pd.Series((term == 3).astype(float).values, index=dates)
effect = seasonality_model.get_calendar_effect(pd.Series(returns.values, index=dates), third_year, name="Year 3", lags=0)
```
{% endcapture %}
{% include ft-chart.html id="pc-years" src="/assets/data/article-charts.json" label="Average and median yearly price return of the S&P 500 by year of the US presidential term, 1928 to 2025" code=code_years mcp="What were the yearly returns of the S&P 500 index ^GSPC in every year from 1928 to 2025, and what was the average return in the years before a presidential election (1931, 1935, ... 2023) and in the other years?" %}

**From 1928 to 2025 the S&P 500 rose about 14% a year on average in the year before an election, and about 6% in the other years.** The midterm year, halfway through the term, was the weakest. Almost half of the midterm years were losses, among them 1974, the year of the oil crisis and Watergate, 2002, at the end of the dot-com crash, and 2022, when inflation and rising interest rates hit stocks and bonds together.

The gap looks wide, but there are only 24 pre-election years in this history, and a single year can swing by twenty points either way. A statistical test puts the gap just below the usual bar for a real effect, so it could still be chance. After Allvine and O'Neill's paper the pre-election year stayed ahead of the other years by about as much, though 11 terms are too few to say the pattern survived its publication.

## Before 1928 the Cycle Was Missing

A pattern found in one stretch of data needs a test on years its discoverers didn't look at. Shiller's data reaches back to 1871, through an older index that he links to the S&P 500, and includes dividends. That adds 14 terms, from Ulysses Grant to Calvin Coolidge, with the same election calendar:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# nominal total return from December to December: the real total return price times the CPI
december = shiller[shiller.index.str.endswith("-12")]
total = (december["Real Total Return Price"] * december["Consumer Price Index"]).pct_change().dropna()
total.index = [int(month[:4]) for month in total.index]

term = pd.Series([{1: 1, 2: 2, 3: 3, 0: 4}[year % 4] for year in total.index], index=total.index)
periods = {"1872 to 1927": (1872, 1927), "1928 to 1980": (1928, 1980), "1981 to 2025": (1981, 2025)}
by_period = pd.DataFrame({name: total.loc[start:end].groupby(term.loc[start:end]).mean() for name, (start, end) in periods.items()})
```
{% endcapture %}
{% include ft-chart.html id="pc-periods" src="/assets/data/article-charts.json" label="Average yearly total return of US stocks by year of the presidential term, 1872 to 1927, 1928 to 1980 and 1981 to 2025" code=code_periods mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite index and the consumer price index in December of every year from 1871 to 2025?" %}

**From 1872 to 1927 the year before an election was hardly better than the others.** It averaged about 10% with dividends, the same as the election year itself. The cycle appears only in the S&P 500's own history, from 1928 on.

The pattern fits the era of active government spending and central bank policy that Allvine and O'Neill described, which would also explain why it is missing before 1928. That is my reading; the data shows the timing, not the cause.

## The Trading Rule Worked Only in Its Own Years

Allvine and O'Neill also tested a rule: buy stocks at the end of October two years before an election, sell them at the end of October just before it, and keep the money in Treasury bills for the two years in between. In their own test it beat buying and holding. Tested with dividends and interest from 1926, it did well only for a while:

{% capture code_rule %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors = factors.loc["1926-11-01":"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(factors.index.to_period("M")).prod() - 1
bills = (1 + factors["RF"]).groupby(factors.index.to_period("M")).prod() - 1

# in stocks from November of the midterm year to October of the election year, in bills otherwise
invested = [(month.year % 4 == 2 and month.month >= 11) or month.year % 4 == 3 or (month.year % 4 == 0 and month.month <= 10) for month in market.index]
rule = pd.Series(np.where(invested, market, bills), index=market.index)


# the value of one dollar, to December 2025
value = pd.DataFrame({"Market": (1 + market).cumprod(), "Rule": (1 + rule).cumprod(), "Bills": (1 + bills).cumprod()})


def per_year(monthly):
    return (1 + monthly).prod() ** (12 / len(monthly)) - 1


# complete cycles only, so the last window ends in October 2024
windows = {"1926 to 2024": ("1926-11", "2024-10"), "1926 to 1960": ("1926-11", "1960-10"), "1960 to 1978": ("1960-11", "1978-10"), "1978 to 2024": ("1978-11", "2024-10")}
summary = pd.DataFrame({
    name: {"Market": per_year(market.loc[a:b]), "Rule": per_year(rule.loc[a:b]), "Bills": per_year(bills.loc[a:b])}
    for name, (a, b) in windows.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="pc-rule" src="/assets/data/article-charts.json" label="Value of one dollar in the US stock market, with Allvine and O'Neill's election-cycle rule, and in Treasury bills, 1926 to 2025" code=code_rule mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the yearly return from November 1978 to October 2024 of holding US stocks throughout, and of holding them only from November of each midterm year to October of the election year with Treasury bills otherwise?" %}

**The rule beat the market in the years the paper studied and fell behind it in the years after.** From 1960 to 1978 it returned more than five percentage points a year more than holding the market. From 1978 to 2024 it returned more than three points a year less.

The difference lies in the two years the rule sits out. In the paper's own years they were bad for stocks, so bills did better, and after 1978 they were good ones. Over the whole 98 years to October 2024 the rule fell behind buying and holding by about one and a half points a year before costs. It also held stocks only half of the time so it took less risk, and a textbook would expect a lower return for that.

## A Few Crises Decide the Ranking

The S&P 500 has only 24 complete terms, and in a record that short a handful of years can move the averages a lot:

{% capture code_terms %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

markets = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^IBEX", "^SSMI", "^N225", "^HSI", "^AXJO", "^BSESN"]
toolkit = Toolkit(markets, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="yearly")["Close"][markets]
close.index = close.index.year
returns = close.pct_change()

# the S&P 500 per term: one row per inauguration year, one column per year of the term
# (the term that started in 2025 has only its first year)
sp500 = returns["^GSPC"].loc[1929:2025]
starts = range(1929, 2026, 4)
terms = pd.DataFrame([sp500.reindex(range(start, start + 4)).values for start in starts], index=starts, columns=["Year 1", "Year 2", "Year 3", "Year 4"])

# the twelve markets per year of the US term, 1993 to 2025
recent = returns.loc[1993:2025]
term = pd.Series([{1: 1, 2: 2, 3: 3, 0: 4}[year % 4] for year in recent.index], index=recent.index)
by_market = recent.groupby(term).mean().T
```
{% endcapture %}
{% include ft-chart.html id="pc-terms" src="/assets/data/article-charts.json" label="Yearly price return of the S&P 500 in every presidential term from 1929 to 2025, and twelve stock markets by year of the US term, 1993 to 2025" code=code_terms mcp="What were the yearly returns of the S&P 500 ^GSPC, the DAX ^GDAXI, the FTSE 100 ^FTSE and the Nikkei 225 ^N225 from 1993 to 2025, and what was their average in the first (1993, 1997, ...), second, third and fourth year of the US presidential term?" %}

**The ranking of the four years rests on a few crashes and booms.** Take away the three best pre-election years, the recoveries of 1935 and 1975 and the start of the late-1990s boom in 1995, and their average falls from about 14% to about 11%. A statistical test that asks whether the four years of the term differ at all finds nothing that chance could not explain.

Markets outside the US show where those years come from. From 1993 to 2025 the midterm year averaged a loss in ten of twelve stock markets, from London and Frankfurt to Tokyo. American politics hardly sets the course of the German market, so this looks like a few world bear markets that happened to fall in the same years of the US term. Two of them, in 2002 and 2022, came in midterm years, and 2008, the year of the financial crisis, was an election year. With eight or nine of each year of the term, three world crises are enough to make a cycle.

## What This Means for a Market Outlook

Since 1928 the year before an election has been the best one for the S&P 500, but the gap was missing before 1928, could still be chance, and the trading rule built on it beat the market only in the years its authors studied.

For a professional the cycle is a weak starting point for a forecast at best and no reason to change an equity allocation, because staying invested paid better than following the calendar. A forecast that leans on the year of the term should show what is left of it without the few crises that happened to fall in midterm years. Next to that, it is worth watching whether the cycle keeps showing up outside the US: as long as Frankfurt and Tokyo follow it as closely as New York, it says more about the dates of world bear markets than about American politics.

### Data and method

**Source:** the S&P 500's yearly closing prices from 1927 to 2025 and those of eleven other stock indices from 1992 to 2025, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. Robert Shiller's [monthly US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, January 1871 to December 2025. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** year 1 of a term is the year after the election (1929, 1933 and so on), year 2 the midterm year, year 3 the year before the election and year 4 the election year itself. The term counts by the calendar, so the terms that changed president along the way, such as 1945 and 1974, keep their place. The S&P 500's returns are price returns from the last close of one year to the last close of the next. Shiller's prices are monthly averages of daily closes, so his years run from December average to December average and include dividends. French's market is the value-weighted return of all US shares, with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I compounded French's daily returns into months and held the market from November of each midterm year to October of the election year and bills otherwise, which is Allvine and O'Neill's rule with total returns instead of their price index. The chart runs to December 2025, but the rule's yearly returns stop in October 2024, at the end of its last complete cycle. The test of the third year against the others is a regression on a dummy, without autocorrelation correction for yearly data, and the test of equal averages is a one-way analysis of variance. I call a difference a real effect when its t-statistic is above 2; the values are in the chart notes. For the other markets I used the years from 1993, the first with a full-year return for ten of the twelve indices, and from 1994 and 1998 for the IBEX 35 and the Sensex.

**Limits:** the index returns are before costs and taxes, and the rule is a test, not a strategy that was run. Shiller's data before 1928 is a reconstruction from fewer and larger companies than the later S&P 500. Each year of the term rests on 24 or 25 observations from 1928, so one crash such as 1931 moves an average by more than two points, and the markets outside the US move together, so twelve markets are not twelve separate tests.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, Shiller's data and French's files directly and has the calendar-effect test built in ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code, and the MCP button a question that returns the same index returns or Shiller's data.

**Further reading:** Fred C. Allvine and Daniel E. O'Neill, [Stock Market Returns and the Presidential Election Cycle: Implications for Market Efficiency](https://doi.org/10.2469/faj.v36.n5.49){:target="_blank"} (Financial Analysts Journal, 1980). James R. Booth and Lena Chua Booth, [Is Presidential Cycle in Security Returns Merely a Reflection of Business Conditions?](https://doi.org/10.1016/S1058-3300(02)00061-7){:target="_blank"} (Review of Financial Economics, 2003). Pedro Santa-Clara and Rossen Valkanov, [The Presidential Puzzle: Political Cycles and the Stock Market](https://doi.org/10.1111/1540-6261.00590){:target="_blank"} (Journal of Finance, 2003).

{% include ft-charts-script.html %}
