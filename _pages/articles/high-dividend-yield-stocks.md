---
title: "High-Yield Stocks Tested: Cheap Shares by Another Name"
seo_title: "High Dividend Yield Stocks and Returns, Tested Since 1927"
date: 2036-04-29 15:00:00 +0200
last_modified_at: 2036-04-29
permalink: /articles/high-dividend-yield-stocks
excerpt: "From 1927 to 2025, the US shares with the highest dividend yields earned about 1% a year more than the lowest-yield payers, a gap that could simply be chance. It was the extra that cheap shares earned anyway."
description: "High dividend yield stocks tested on US data since 1927: the highest yields earned about 1% a year more, all of it from cheap shares, and lagged after 2007."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A high dividend yield feels like extra return paid in cash. Theory says it is part of the return you would get anyway, and a century of US shares sorted on yield can show which it was."
key_points:
  - "From 1927 to 2025 the US dividend payers with the highest yields earned about 1.2 percentage points a year more than those with the lowest, a gap that could simply be chance."
  - "Their bigger dividends came mostly out of smaller price gains, and the rest of their lead is what cheap shares earned anyway."
  - "They led until 2006 and have trailed since 2007. They fell less than low yielders in most market crashes, but not in the Great Depression, 2008 or 2020."
cover:
  image: /assets/images/articles/high-dividend-yield-stocks/cover.jpg
  alt: "Oil painting of four old men in coats and hats around a wooden table with coins, an inkwell and papers, one pointing at a document while another holds a money bag."
  credit: "Josef Wagner-Höhenberg, Die Abrechnung beim Notar (Settling Accounts at the Notary), before 1939, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Josef_Wagner-H%C3%B6henberg_Die_Abrechnung_beim_Notar.jpg"
  position: "50% 35%"
  creator: "Josef Wagner-Höhenberg"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A dollar put in the 30% of US dividend payers with the highest yield in the summer of 1927 grew to about $36,000 by the end of 2025, with the dividends reinvested. The same dollar in the 30% with the lowest yield grew to about $12,500.

Do shares with a high dividend yield earn more? Over the whole century a little, about 1 percentage point a year, but that gap could simply be chance, and it changed over time. The high yielders led until 2006 and have trailed since. Theory says a dividend comes out of the value of the share, and the data agrees. The high yielders got more of their return as cash and less as price gains, and what they earned beyond the low yielders is what cheap shares earned in general. Outside the US the high yielders did better, and cheap shares explain only part of that.

This tests the yield as a way to sort groups of shares, not whether one company's dividend is safe. I use Kenneth French's US portfolios sorted on dividend yield from 1927 to 2025, and his data for the developed markets outside the US from 1975.

## High Yields Led Until 2007, Then Fell Behind

The dividend yield is the dividend of the past year divided by the share price. At the end of every June, French splits all US shares into those that paid no dividend and three groups of payers: the 30% with the highest yield, the middle 40% and the 30% with the lowest yield. Each group is weighted by market value, so the large companies count most. Over the century the high yielders came out ahead:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's US portfolios formed on dividend yield, value-weighted, monthly
dividend_yield = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly").loc["1927-07":"2025-12"]

# the value of $1 in the highest-yield 30%, the lowest-yield 30% and the shares without a dividend
value_of_one_dollar = (1 + dividend_yield[["Hi 30", "Lo 30", "<= 0"]]).cumprod()

# the gap per year over the past ten years, and over three periods
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
ten_year_gap = pd.Series({year: per_year(dividend_yield.loc[f"{year - 9}-01":f"{year}-12", "Hi 30"]) - per_year(dividend_yield.loc[f"{year - 9}-01":f"{year}-12", "Lo 30"]) for year in range(1937, 2026)})
gap = {period: per_year(dividend_yield.loc[a:b, "Hi 30"]) - per_year(dividend_yield.loc[a:b, "Lo 30"]) for period, (a, b) in
       {"1927 to 2025": ("1927-07", "2025-12"), "1927 to 2006": ("1927-07", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}.items()}
```
{% endcapture %}
{% include ft-chart.html id="hdy-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the highest-yield and lowest-yield 30 percent of US dividend payers and in shares without a dividend from 1927 to 2025, and the gap per year over ten-year windows" code=code_growth mcp="Using Kenneth French's US portfolios formed on dividend yield, value-weighted, what was the compound return per year of the Hi 30, the Lo 30 and the zero-dividend portfolio from July 1927 to December 2025, from July 1927 to December 2006 and from January 2007 to December 2025?" %}

**From 1927 to 2025 the highest-yield 30% earned about 1.2 percentage points a year more than the lowest-yield 30%, a gap that could simply be chance.** Compounded over almost a century, that small gap is the difference between $36,000 and $12,500.

The early research was split on this. Fischer Black and Myron Scholes found in 1974 that high-yield and low-yield shares earned about the same.[^bs] Robert Litzenberger and Krishna Ramaswamy found in 1979 that higher yields did come with higher returns, and explained it with taxes: American investors paid more tax on dividends than on price gains, so they wanted a higher return before tax to hold them.[^lr] The lead held for almost three decades after their paper, and then turned in 2007, the year the financial crisis began. Over the ten years to 2025 the high yielders trailed by almost 6% a year, as far as in the ten years that took in the crash of 1929 and the Great Depression.

## The Dividend Took the Place of Price Gains

Merton Miller and Franco Modigliani showed in 1961 that, without taxes and costs, how much a company pays out does not change what its shares are worth. A dollar paid as a dividend is a dollar less in the company, so the share price is a dollar lower.[^mm] French publishes the same portfolios once with dividends and once without, which splits each group's return into the cash it paid and the rise of its price:

{% capture code_income %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the same portfolios with and without dividends, value-weighted, monthly
total = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly").loc["1927-07":"2025-12"]
price = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly", statistic="returns_without_dividends").loc["1927-07":"2025-12"]

# the price gain per year and the part that came from dividends
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
groups = ["Hi 30", "Lo 30", "<= 0"]
split = pd.DataFrame({"Price gain": [per_year(price[g]) for g in groups],
                      "Dividends": [per_year(total[g]) - per_year(price[g]) for g in groups]}, index=groups)
```
{% endcapture %}
{% include ft-chart.html id="hdy-income" src="/assets/data/article-charts.json" label="Return per year of US shares sorted on dividend yield split into price gain and dividends, 1927 to 2025" code=code_income mcp="Using Kenneth French's US portfolios formed on dividend yield, value-weighted, with and without dividends, what was the compound return per year of the Hi 30, the Lo 30 and the zero-dividend portfolio from July 1927 to December 2025, and how much of it came from the price?" %}

**The high yielders got almost 4 percentage points a year more in dividends than the low yielders, and about 2.5 points less in price gains.** So most of the extra cash came out of the share price, which is what the theory expects. Only the rest, the 1.2 points of their lead, needs an explanation.

## The Lead Was a Bet on Cheap Shares

A high yield means a low price for each dollar of dividend, so high yielders are often the same companies that look cheap on other measures. The standard measure is book value, the equity in a company's own accounts. Shares that are cheap against their book value have earned more than expensive ones over the long run, and that extra is called the value effect. Ten years at a time, the lead of high yields and the lead of cheap shares moved together:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# the highest minus the lowest 30% on dividend yield and on book-to-market, value-weighted, monthly
dividend_yield = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly").loc["1927-07":"2025-12"]
book = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", period="monthly").loc["1927-07":"2025-12"]
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
ten_years = pd.DataFrame({name: {year: per_year(table.loc[f"{year - 9}-01":f"{year}-12", "Hi 30"]) - per_year(table.loc[f"{year - 9}-01":f"{year}-12", "Lo 30"]) for year in range(1937, 2026)}
                          for name, table in {"Dividend yield": dividend_yield, "Book value": book}.items()})

# the monthly yield gap explained by the market and by Fama and French's value factor HML
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "HML"], period="monthly").loc["1927-07":"2025-12"]
gap = dividend_yield["Hi 30"] - dividend_yield["Lo 30"]
design = np.column_stack([np.ones(len(gap)), factors[["Mkt-RF", "HML"]]])
alpha, market_beta, value_beta = np.linalg.lstsq(design, gap, rcond=None)[0]
alpha_per_year = alpha * 12
```
{% endcapture %}
{% include ft-chart.html id="hdy-value" src="/assets/data/article-charts.json" label="Return per year of the highest minus the lowest 30 percent of US shares on dividend yield and on book-to-market over ten-year windows, 1937 to 2025" code=code_value mcp="Using Kenneth French's US portfolios formed on dividend yield and on book-to-market, value-weighted, what was the compound return per year of the Hi 30 minus the Lo 30 portfolio of each sort over the ten years to December 1946, 1980, 1999, 2010 and 2025, and what was the correlation of the two monthly gaps from July 1927 to December 2025?" %}

**Once the value effect is taken out, the high yielders earned nothing extra.** What is left after the market and the value effect is close to zero and could simply be chance. Both gaps were far behind at the height of the dot-com bubble in 1999, both did well in the decade after it, and both lagged after 2007. The yield gap swung less than the value gap, which is one reason why its century-long lead is smaller than that of cheap shares on [price to book](/articles/price-to-book-returns).

So the dividend itself added nothing that a value investor did not already get. Litzenberger and Ramaswamy's tax story may still play a part, but these returns can't separate it from the value effect, because the high yielders were cheap shares to begin with.

## Smaller Falls in Most Crashes, Not in All

The usual case for high yielders is that they hold up better when the market falls. I took every fall of the US market of 20% or more from a month-end high to its lowest month-end, ten of them since 1927, and compared the two groups over the same months:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# the US market with dividends, and the portfolios formed on dividend yield, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1927-07":"2025-12"]
dividend_yield = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly").loc["1927-07":"2025-12"]
market = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()

# every fall of 20% or more from a month-end high to the lowest month-end before the next high
falls, peak, trough = [], None, None
for month, value in market.items():
    if peak is None and value < market.loc[:month].max():
        peak, trough = market.loc[:month].idxmax(), month
    if peak is not None:
        trough = month if value < market[trough] else trough
        if value >= market[peak] or month == market.index[-1]:
            if market[trough] / market[peak] - 1 <= -0.2:
                window = dividend_yield.loc[peak + 1 : trough]
                falls.append({"peak": peak, "trough": trough, "Market": market[trough] / market[peak] - 1,
                              "Hi 30": (1 + window["Hi 30"]).prod() - 1, "Lo 30": (1 + window["Lo 30"]).prod() - 1})
            peak = None
falls = pd.DataFrame(falls)
```
{% endcapture %}
{% include ft-chart.html id="hdy-falls" src="/assets/data/article-charts.json" label="Return of the highest-yield and lowest-yield 30 percent of US dividend payers in the ten falls of the US stock market of 20 percent or more since 1927" code=code_falls mcp="Using Kenneth French's US portfolios formed on dividend yield, value-weighted, what was the compound return of the Hi 30 and the Lo 30 portfolio from August 1929 to June 1932, from December 1972 to September 1974, from August 2000 to September 2002, from October 2007 to February 2009, from January to March 2020 and from December 2021 to September 2022?" %}

**The high yielders fell less than the low yielders in seven of the ten falls.** They held up best when a fall hit expensive growth shares. When the dot-com bubble burst from 2000 to 2002 they even ended a little higher, while the low yielders lost about two fifths.

The three exceptions are the falls a defensive strategy is meant for. In the Great Depression, in the financial crisis of 2007 to 2009 and in the pandemic crash of early 2020 the high yielders fell at least as far as the low yielders. These falls hit banks, indebted companies and businesses that close in a lockdown, which is where many high yields are found. That is my reading, as French's groups don't show what they hold. Over the whole century both groups also swung about as much from month to month, so the high yielders did not earn their lead by being the safer shares.

## Most Companies Pay No Dividend, and Weighting Changes the Answer

Three things decide what a test of the yield finds. The first is that a yield screen only ranks the companies that pay. In 1978 about a third of US listed companies paid no dividend, and by 2000 seven in ten paid none, the change Eugene Fama and Kenneth French called disappearing dividends:[^ff]

{% capture code_payers %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the number of companies and their average size per portfolio, every month
firms = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", statistic="number_of_firms").loc["1974-01":"2025-12"]
size = toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", statistic="average_firm_size").loc["1974-01":"2025-12"]
groups = ["<= 0", "Lo 30", "Med 40", "Hi 30"]
december = firms[firms.index.month == 12][groups]
value = (firms * size)[groups]
value = value[value.index.month == 12]
no_dividend = pd.DataFrame({"Share of companies": december["<= 0"] / december.sum(axis=1),
                            "Share of market value": value["<= 0"] / value.sum(axis=1)})

# the highest minus the lowest 30%, weighted by market value and equally
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
periods = {"1927 to 2006": ("1927-07", "2006-12"), "2007 to 2025": ("2007-01", "2025-12"), "1927 to 2025": ("1927-07", "2025-12")}
by_weighting = pd.DataFrame({name: [per_year(table.loc[a:b, "Hi 30"]) - per_year(table.loc[a:b, "Lo 30"]) for a, b in periods.values()]
                             for name, table in {"By market value": toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly"),
                                                 "Every company the same": toolkit.performance.get_fama_and_french_portfolios("dividend_yield_10", period="monthly", weighting="equal")}.items()},
                            index=list(periods))

# the highest minus the lowest 30% on dividend yield in the developed markets outside the US, in dollars
world = toolkit.performance.get_fama_and_french_country_returns(currency="USD", sort="dividend_yield")["World ex US"].loc["1975-01":"2025-12"]
world_gap = per_year(world["High"]) - per_year(world["Low"])
```
{% endcapture %}
{% include ft-chart.html id="hdy-payers" src="/assets/data/article-charts.json" label="Share of US listed companies and of their market value without a dividend from 1974 to 2025, and the gap between high and low yields weighted by market value and equally" code=code_payers mcp="Using Kenneth French's US portfolios formed on dividend yield, how many companies were in the zero-dividend, Lo 30, Med 40 and Hi 30 portfolios in December 1978, 2000 and 2025, and what was the compound return per year of the Hi 30 minus the Lo 30 portfolio, value-weighted and equal-weighted, from January 2007 to December 2025?" %}

**At the end of 2025 six in ten US listed companies paid no dividend, and together they were worth about a fifth of the market.** The group also holds large companies that return cash through buybacks or keep it, and a yield screen can't rank any of them.

The second is how the companies are weighted. With every company counted the same, the many small ones carry the result, and the high yielders' loss after 2007 shrinks to about zero.

The third is taxes and costs. All returns here are before both, and for most of the century a US investor paid a higher tax rate on dividends than on price gains, until the tax cuts of 2003 brought the two closer together. For a taxable investor the small lead of the high yielders was smaller still.

Next to that, the result was stronger outside the US. In French's index of the developed markets outside the US, the high yielders earned about 5% a year more than the low yielders from 1975 to 2025, a gap too large to be chance. Cheap shares on book value explain about two thirds of it, and the rest is probably more than chance, but only just.

## What This Means for an Income Strategy

In the US a high dividend yield did not add return of its own. Over a century of data the high yielders earned a little more than the low yielders, and the value effect explains all of it: high yields were a way of buying cheap shares, with the same good decades and the same long droughts. Most of the extra dividend came out of price gains, which is what Miller and Modigliani's argument suggests.

For a professional that means judging an income strategy on its total return, against a value benchmark, rather than on the cash it pays. The yield shows how far a portfolio leans towards cheap shares, and on its own it says little about how much more the portfolio will earn. The protection it offers also depends on the kind of fall: it held up when expensive growth shares fell, and it did not when banks and indebted companies were at the centre of the trouble. The gap between cheap and expensive shares is the series to watch to judge whether high yields are set up to lead or to lag.

[^bs]: [Fischer Black and Myron Scholes, The Effects of Dividend Yield and Dividend Policy on Common Stock Prices and Returns, Journal of Financial Economics 1(1), 1974](https://doi.org/10.1016/0304-405X%2874%2990006-3){:target="_blank"}
[^lr]: [Robert H. Litzenberger and Krishna Ramaswamy, The Effect of Personal Taxes and Dividends on Capital Asset Prices: Theory and Empirical Evidence, Journal of Financial Economics 7(2), 1979](https://doi.org/10.1016/0304-405X%2879%2990012-6){:target="_blank"}
[^mm]: [Merton H. Miller and Franco Modigliani, Dividend Policy, Growth, and the Valuation of Shares, Journal of Business 34(4), 1961](https://doi.org/10.1086/294442){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, Disappearing Dividends: Changing Firm Characteristics or Lower Propensity to Pay?, Journal of Financial Economics 60(1), 2001](https://doi.org/10.1016/S0304-405X%2801%2900038-1){:target="_blank"}

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly US portfolios formed on dividend yield, with and without dividends, value- and equally weighted, with the number of companies and their average size per portfolio, from July 1927; the portfolios formed on book-to-market from July 1926; the Fama/French market, value (HML) and Treasury bill returns from July 1926; and the international index of all developed markets outside the US, sorted on yield and on book-to-market, in dollars from January 1975. All to December 2025.

**How the series is built:** at the end of every June French sorts all US shares on the NYSE, AMEX and NASDAQ with a market value for that June and at least seven monthly returns in the year before on their dividend yield: the dividends paid from July of the year before to June, per dollar of market value in June. Shares without a dividend go in a group of their own. The payers are split into the lowest 30%, the middle 40% and the highest 30%, with breakpoints from NYSE shares, utilities and financials included. The international portfolios are formed at the end of every December in each country, with the highest and lowest 30% on dividend yield, and the index of all markets outside the US averages the countries by their weights in the MSCI EAFE and Canada indices.

**What I did to it:** I compounded the monthly returns into returns per year and took the highest minus the lowest 30%. The dividend part of a group's return is its total return per year minus its return per year without dividends. The value effect is a regression of the monthly gap on the market's excess return and HML from July 1927 to December 2025. A market fall runs from a month-end high of French's value-weighted market, with dividends, to its lowest month-end before the next high, and counts when it lost 20% or more. The share of companies without a dividend is counted in December; their share of market value multiplies each group's number of companies by their average size.

**Limits:** all returns are before costs and taxes, and the gap between two groups is a paper portfolio that is rebalanced every June. The test sorts groups of shares and says nothing about whether a single company's dividend will hold. The t-values the text describes in words are plain ones on the monthly gaps: 0.8 for 1927 to 2025, 1.3 to 2006 and -0.9 from 2007; -0.4 for the alpha after the market and HML (which loads 0.69); 3.8 for the gap outside the US from 1975, and 2.2 for what is left of it after the market and the cheapest minus the most expensive 30% on book-to-market there (which loads 0.67). French revises the library with new versions of the underlying database, which can move earlier figures slightly. Outside the US the high yielders' lead from 1975 to 2025 compares with about 1% a year in the US over the same years, what is left after the value effect is close to 2% a year, and from 2007 to 2025 they were still about 2% a year ahead there, in the years in which they trailed in the US.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene Fama and Kenneth French, [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X%2893%2990023-5){:target="_blank"} (Journal of Financial Economics, 1993), where the value factor HML was defined. Malcolm Baker and Jeffrey Wurgler, [A Catering Theory of Dividends](https://doi.org/10.1111/j.1540-6261.2004.00658.x){:target="_blank"} (Journal of Finance, 2004), on companies paying dividends when investors pay up for them.

{% include ft-charts-script.html %}
