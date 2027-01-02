---
title: "Do Defensive Sectors Protect You in a Bear Market?"
seo_title: "Defensive Sectors in Bear Markets: 27 US Falls Since 1929"
date: 2039-01-18 15:00:00 +0100
last_modified_at: 2039-01-18
permalink: /articles/defensive-sectors-bear-markets
excerpt: "Consumer staples, health care and utilities lost less than the US market in 24 of the 27 bear markets from 1929 to 2022, but made money in only two. On average they fell 24% against the market's 33%, and their lower beta predicted most of that gap."
description: "Do defensive stocks protect in a bear market? Staples, health care and utilities lost less than the US market in 24 of 27 bear markets since 1929, but rose in two."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "When shares fall, money moves to the companies that sell food, medicine and electricity. Almost a century of US bear markets shows how much shelter that bought, and when it bought the most."
key_points:
  - "An equal mix of consumer staples, health care and utilities lost less than the US market in 24 of the 27 bear markets from 1929 to 2022, but it rose in only two of them. On average it fell 24%, against 33% for the market."
  - "The shelter was largest when a recession came with the fall: the mix then lost about 12 percentage points less than the market. Without a recession it lost about 3 points less."
  - "The mix's beta of about 0.8 predicted an average fall of 26%, so most of the smaller loss is a smaller exposure to the market. A single sector was a weaker shield: utilities lost less than the market in only 17 of the 27 bear markets."
cover:
  image: /assets/images/articles/defensive-sectors-bear-markets/cover.jpg
  alt: "A watercolour of the inside of an old pharmacy, with shelves of jars and bottles behind a long wooden counter where customers in old-fashioned dress wait to be served."
  credit: "Johan F. L. Dreier, Løveapoteket in Bergen, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:L%C3%B8venbg.jpg"
  position: "50% 60%"
  creator: "Johan F. L. Dreier"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From its high in March 2000 to its low in September 2001, while the dot-com bubble burst and the economy slid into recession, the US stock market lost about two fifths of its value, dividends included. Over the same days an equal mix of consumer staples, health care and utilities shares gained almost a fifth.

Do defensive sectors protect you in a bear market? Usually they lose less, but they rarely make money. In 24 of the 27 bear markets of the S&P 500 from 1929 to 2022 the defensive mix fell less than the market, yet it rose in only two of them, and its fall averaged 24% against the market's 33%. That matters for anyone who moves into these sectors when markets turn, because what they buy is a smaller share of the market's fall, which still leaves a fall. I use Kenneth French's US industry portfolios with dividends from 1926 and the daily closes of the S&P 500 from 1928, all to December 2025.

## Defensive Shares Lost Less, but Still Lost

People keep buying food, medicine and electricity when the economy shrinks, so the profits of the companies that sell them hold up, and their shares should fall less when the market falls. Sam Stovall of Standard & Poor's put these sectors at the defensive end of his sector clock in his Guide to Sector Investing of 1995.[^stovall] On this site I tested that clock against recessions in [sector rotation over the business cycle](/articles/sector-rotation-business-cycle). Bear markets are a different test: they are falls in share prices, and not every one of them came with a recession.

A bear market here is a fall of the S&P 500 of 20% or more from a high to its lowest close, the rule of [the history of US bear markets](/articles/bear-market-history), which gives 27 of them from 1929 to 2022. For each one I measured the return of the whole US market and of an equal mix of three of French's industry portfolios: consumer staples (in this data the makers of food, drink, tobacco and clothing), health care and utilities. In almost every bear market the mix fell less, and in almost every one it still fell:

{% capture code_bears %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
industries = toolkit.performance.get_fama_and_french_portfolios("industries_12", period="daily")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="daily")

sp500 = sp500.squeeze().dropna()
sp500.index = pd.to_datetime(sp500.index.astype(str))
returns = industries[["NoDur", "Hlth", "Utils"]].astype(float)
returns["Defensive mix"] = returns.mean(axis=1)  # equal parts, rebalanced daily
returns["US market"] = (factors["Mkt-RF"] + factors["RF"]).astype(float)
returns.index = pd.to_datetime(returns.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, episodes = close.to_numpy(), close.index, []
    bear, peak, trough = False, 0, 0
    for i in range(1, len(values)):
        if not bear:
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                bear, trough = True, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            episodes.append((dates[peak], dates[trough]))
            bear, peak = False, i
    return episodes


bears = pd.DataFrame(
    {peak: (1 + returns.loc[peak + pd.Timedelta(days=1) : trough]).prod() - 1 for peak, trough in bear_markets(sp500)}
).T
bears[["US market", "Defensive mix"]]
```
{% endcapture %}
{% include ft-chart.html id="dsb-bears" src="/assets/data/article-charts.json" label="Total return of the US market and of an equal mix of consumer staples, health care and utilities in each S&P 500 bear market, 1929 to 2022" code=code_bears mcp="Using Kenneth French's 12 US industry portfolios, what was the total return of the consumer non-durables, health care and utilities portfolios from 27 March 2000 to 21 September 2001, and what was the US market return over the same days, from the growth of one dollar in his daily market excess return and in the risk-free rate?" %}

**In 24 of the 27 bear markets the defensive mix lost less than the market, but it rose in only two of them.**

The average bear market took a third off the market and about a quarter off the mix. That is a real difference and not chance, because it came back in bear market after bear market, but someone who held the mix still lost about a quarter of their money. The two bear markets in which the mix rose, in the early 1980s and from 2000, were falls led by other parts of the market: energy shares after the oil price peaked in 1980, and technology shares after the dot-com bubble.

## The Shelter Was Largest When a Recession Came

If the idea is right, the shelter should be largest when the economy shrinks, because that is when the steady demand for food and medicine makes the difference. Sixteen of the 27 bear markets included at least one month of recession by the dates of the National Bureau of Economic Research, and in those the mix did clearly better:

{% capture code_recession %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
industries = toolkit.performance.get_fama_and_french_portfolios("industries_12", period="daily")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="daily")

economics = Economics(start_date="1920-01-01", end_date="2025-12-31")
recession = economics.get_recession_indicator()["United States"]

sp500 = sp500.squeeze().dropna()
sp500.index = pd.to_datetime(sp500.index.astype(str))
recession.index = pd.to_datetime(recession.index.astype(str))
returns = industries[["NoDur", "Hlth", "Utils"]].astype(float).mean(axis=1).to_frame("Defensive mix")
returns["US market"] = (factors["Mkt-RF"] + factors["RF"]).astype(float)
returns.index = pd.to_datetime(returns.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, episodes = close.to_numpy(), close.index, []
    bear, peak, trough = False, 0, 0
    for i in range(1, len(values)):
        if not bear:
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                bear, trough = True, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            episodes.append((dates[peak], dates[trough]))
            bear, peak = False, i
    return episodes


rows = {}
for peak, trough in bear_markets(sp500):
    total = (1 + returns.loc[peak + pd.Timedelta(days=1) : trough]).prod() - 1
    months = recession.loc[peak.to_period("M").to_timestamp() : trough.to_period("M").to_timestamp()]
    rows[peak] = {"Mix minus market": total["Defensive mix"] - total["US market"], "Recession": months.sum() > 0}

gaps = pd.DataFrame(rows).T
gaps.groupby("Recession")["Mix minus market"].mean()
```
{% endcapture %}
{% include ft-chart.html id="dsb-recession" src="/assets/data/article-charts.json" label="Total return of an equal mix of consumer staples, health care and utilities minus that of the US market in each S&P 500 bear market, with and without a recession, 1929 to 2022" code=code_recession mcp="What were the total returns of Kenneth French's consumer non-durables, health care and utilities portfolios from 26 August 1987 to 4 December 1987 and from 10 October 2007 to 20 November 2008, and what was the US market return over the same days, from the growth of one dollar in his daily market excess return and in the risk-free rate?" %}

**In bear markets with a recession the mix lost about 12 percentage points less than the market. In those without one it lost about 3 points less.**

The mix lost less in all 16 bear markets with a recession, from the collapse after 1929 to the pandemic of 2020. Without a recession it lost only a little less than the market on average. In the fall that began in the spring of 1946, after the Second World War, the mix lost as much as the market, and it lost more in the Kennedy slide of 1962 and from late 1940 to the spring of 1942, the months in which the United States entered the war. The difference between the two groups is large enough that it is unlikely to be chance.

That fits the reason the idea gives. When a fall comes from shrinking profits, the companies whose sales hold up are hurt less. When it comes from a panic or from shares that had simply become too expensive, the defensive companies are priced down with the rest. That is my reading; the data shows which falls came with a recession, not why shares fell. The fall of 2022, when rising inflation and interest rates pushed shares down without a recession, was the exception: the mix lost a tenth and the market a quarter.

## Most of the Shelter Is Their Lower Beta

A share's beta measures how much it moves with the market on average: a beta of 0.8 means it tends to move 0.8% for every 1% move of the market. William Sharpe's capital asset pricing model of 1964 makes beta the one measure of risk the market pays for.[^sharpe] If defensive shares only lose less because they have a lower beta, there is nothing special about them in a bear market: they simply carry less of the market's risk at all times.

Over the five years before each bear market the mix had a beta of about 0.8, so it should have lost about four fifths of what the market lost. On average that came to a fall of 26%, close to what happened:

{% capture code_beta %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
industries = toolkit.performance.get_fama_and_french_portfolios("industries_12", period="daily")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="daily")

sp500 = sp500.squeeze().dropna()
sp500.index = pd.to_datetime(sp500.index.astype(str))
returns = industries[["NoDur", "Hlth", "Utils"]].astype(float).mean(axis=1).to_frame("Defensive mix")
returns["US market"] = (factors["Mkt-RF"] + factors["RF"]).astype(float)
returns.index = pd.to_datetime(returns.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, episodes = close.to_numpy(), close.index, []
    bear, peak, trough = False, 0, 0
    for i in range(1, len(values)):
        if not bear:
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                bear, trough = True, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            episodes.append((dates[peak], dates[trough]))
            bear, peak = False, i
    return episodes


rows = {}
for peak, trough in bear_markets(sp500):
    # beta on weekly returns over the five years before the high
    weekly = (1 + returns.loc[peak - pd.DateOffset(years=5) : peak]).resample("W").prod() - 1
    beta = np.cov(weekly["Defensive mix"], weekly["US market"])[0, 1] / weekly["US market"].var()
    total = (1 + returns.loc[peak + pd.Timedelta(days=1) : trough]).prod() - 1
    rows[peak] = {"Predicted by beta": beta * total["US market"], "Actual": total["Defensive mix"]}

pd.DataFrame(rows).T
```
{% endcapture %}
{% include ft-chart.html id="dsb-beta" src="/assets/data/article-charts.json" label="Return of an equal mix of consumer staples, health care and utilities in each S&P 500 bear market against the return its beta predicted, 1929 to 2022" code=code_beta mcp="Using weekly returns from March 1995 to March 2000, what was the beta of an equal mix of Kenneth French's consumer non-durables, health care and utilities portfolios against his US market return, the market excess return plus the risk-free rate?" %}

**On average the mix did about 2 percentage points better than its beta predicted, a difference that could simply be chance.**

So most of what defensive shares saved in a bear market, about 7 of the 9 points, was what their lower beta predicted. Single bear markets strayed far from that, and the mix came within 5 points of its prediction in fewer than half of them. The largest exceptions were 1980 to 1982 and 2000 to 2001, when the market's fall was concentrated in energy and then in technology shares, and the mix rose while its beta said it should have lost about a sixth and a quarter. Soon after, beta misled the other way. It had been measured over the bubble years, when defensive shares moved little with a market driven by technology, and in the first half of 2002 the mix lost twice what it predicted. In bear markets with a recession the mix did a little better than its beta, about 5 points on average, but even that could be chance.

## The Shelter Cost Little Over the Century

The other side of a low beta is that defensive shares rise less when the market recovers. In the year after a bear market's low the mix did better than the market only 7 times out of 27. Next to that, outside bear markets, the four fifths of the time when shares were not falling, it returned about 25% a year against the market's 29%.

The textbook trade-off says that carrying less of the market's risk should earn less over time. In this data it did not:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1928-01-01", end_date="2025-12-31", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_12", period="daily")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="daily")

returns = industries[["NoDur", "Hlth", "Utils"]].astype(float).mean(axis=1).to_frame("Defensive mix")
returns["US market"] = (factors["Mkt-RF"] + factors["RF"]).astype(float)
returns.index = pd.to_datetime(returns.index.astype(str))
returns = returns.loc["1928-01-01":"2025-12-31"]

monthly = (1 + returns).resample("ME").prod() - 1
growth = (1 + monthly).cumprod()  # value of one dollar at the end of December 1927
per_year = (1 + returns).prod() ** (252 / len(returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="dsb-growth" src="/assets/data/article-charts.json" label="Value of one dollar in an equal mix of consumer staples, health care and utilities and in the US market from 1928 to 2025, and their returns in the year after each bear market low" code=code_growth mcp="What did one dollar grow to from the start of 1928 to the end of 2025 in Kenneth French's consumer non-durables, health care and utilities portfolios, and in the US market, from the growth of one dollar in his daily market excess return and in the risk-free rate, and what is that per year?" %}

**From 1928 to 2025 the defensive mix returned about 10% a year, as much as the market, with smaller swings.**

What the mix lost in the recoveries it made up in the falls. The capital asset pricing model predicts a lower return for a lower beta: with a beta of 0.8 the mix should have earned about 2 percentage points a year less than it did, a gap at the edge of what chance can produce in one country over one century. That result is in line with a long line of research. Since the first tests of the capital asset pricing model, shares with a low beta have earned more than the model predicts and shares with a high beta less.[^ff] I tested that directly in [betting against beta](/articles/betting-against-beta) and [the low-volatility anomaly](/articles/low-volatility-anomaly). The defensive sectors are one place where those low-beta shares sit.

## One Sector Alone Was a Thinner Shield

Three things in this test make defensive shares look safer than they were for someone holding them.

The first is the mix itself. Each of the three sectors had its own bad bear markets. Consumer staples lost less than the market in 24 of the 27, health care in 21 and utilities in only 17:

{% capture code_sectors %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data(period="daily", enforce_source="YahooFinance")["Close"]
industries = toolkit.performance.get_fama_and_french_portfolios("industries_12", period="daily")
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="daily")

sp500 = sp500.squeeze().dropna()
sp500.index = pd.to_datetime(sp500.index.astype(str))
returns = industries[["NoDur", "Hlth", "Utils"]].astype(float)
returns.columns = ["Consumer staples", "Health care", "Utilities"]
returns["US market"] = (factors["Mkt-RF"] + factors["RF"]).astype(float)
returns.index = pd.to_datetime(returns.index.astype(str))


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of 20% or more from a high, to the lowest close before a rise of 20% from that low."""
    values, dates, episodes = close.to_numpy(), close.index, []
    bear, peak, trough = False, 0, 0
    for i in range(1, len(values)):
        if not bear:
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                bear, trough = True, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            episodes.append((dates[peak], dates[trough]))
            bear, peak = False, i
    return episodes


bears = pd.DataFrame(
    {peak: (1 + returns.loc[peak + pd.Timedelta(days=1) : trough]).prod() - 1 for peak, trough in bear_markets(sp500)}
).T
sector_minus_market = bears[["Consumer staples", "Health care", "Utilities"]].sub(bears["US market"], axis=0)
```
{% endcapture %}
{% include ft-chart.html id="dsb-sectors" src="/assets/data/article-charts.json" label="Total return of consumer staples, health care and utilities minus that of the US market in each S&P 500 bear market, 1929 to 2022" code=code_sectors mcp="What was the total return of Kenneth French's utilities portfolio from 7 February 1934 to 14 March 1935, and what was the US market return over the same days, from the growth of one dollar in his daily market excess return and in the risk-free rate?" %}

**Utilities, the most defensive sector by reputation, lost less than the market in fewer than two thirds of the bear markets.**

From early 1934 to the spring of 1935, the months before Congress passed a law to break up the large utility holding companies, utilities lost more than half their value and the market about a quarter.[^puhca] Utilities also lost half their value from late 1940 to 1942, and more than the market in 2002 and in the pandemic fall of 2020, and health care lost more in the first half of 2002. Utilities alone did worse than the market in 10 of the 27 bear markets, the mix of the three in only 3.

The second is hindsight. Each bear market is measured from the market's high to its low, days that are only known afterwards. Someone who moved into defensive shares once a fall was under way missed the part of the shelter that came before the move, and someone who moved back out had to guess where the low was, in a year in which the mix usually trailed the market.

The third is one bear market. The average gap is pulled up by 2000 to 2001, when the mix gained almost a fifth while the market lost two fifths. Without it the mix lost about 7 percentage points less than the market on average, instead of about 9.

## What This Means for a Portfolio Manager

Defensive sectors did what the textbook says: they lost less than the market in almost every US bear market. They still lost, 24% in the average bear market against 33% for the market, and most of that difference is what a beta of about 0.8 predicts in any market. A stress test that assumes defensive shares hold their value in a crash is wrong. One that scales the market's fall by the sectors' beta was close on average since 1929, though single bear markets strayed far from it in both directions.

The shelter was largest when the fall came with a recession, because that is when their steady sales count. Without a recession, as in 1946 and 1962, the defensive sectors fell almost as far as the market. That makes the state of the economy the thing to watch in a fall: falling earnings and rising unemployment are when the defensive sectors held up best, and without them their edge was small, with 2022 as the one clear exception. Spread over the three sectors the shelter was steadier than in any one of them. It also came at a price in most recoveries, even if, over the century from 1928, that price was earned back in the falls.

[^stovall]: [Sam Stovall, Standard & Poor's Guide to Sector Investing, McGraw-Hill, 1995](https://openlibrary.org/works/OL9305545W){:target="_blank"}
[^sharpe]: [William F. Sharpe, Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk, Journal of Finance, 1964](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, The Capital Asset Pricing Model: Theory and Evidence, Journal of Economic Perspectives (2004)](https://doi.org/10.1257/0895330042162430){:target="_blank"}
[^puhca]: [Public Utility Holding Company Act of 1935, signed on 26 August 1935 (Wikipedia)](https://en.wikipedia.org/wiki/Public_Utility_Holding_Company_Act_of_1935){:target="_blank"}

### Data and method

**Source:** the daily returns with dividends of Kenneth French's 12 US industry portfolios and his US market return (the market excess return plus the one-month Treasury bill rate) from July 1926, from the Kenneth R. French Data Library; the daily closes of the S&P 500 from 30 December 1927 via Yahoo Finance; and the NBER business cycle dates. All data runs to 31 December 2025.

**How the series is built:** French sorts every NYSE, AMEX and NASDAQ share into an industry each June by its four-digit SIC code and weights the shares in a portfolio by their market value. His consumer non-durables portfolio, called consumer staples here, holds food, tobacco, textiles, apparel, leather and toys; household products such as soap sit in his chemicals portfolio. His health care portfolio holds health services, medical equipment and drugs, and utilities the electricity, gas and water companies. The market is the value-weighted portfolio of all US listed shares.

**What I did to it:** a bear market runs from the S&P 500's high to its lowest close of a fall of 20% or more, and is over once the index has risen 20% from that low; before March 1957 the index is its smaller predecessor. That gives 27 bear markets, with highs from September 1929 to January 2022. Each return over a bear market is compounded from French's daily returns from the day after the high to the day of the low. The defensive mix holds the three portfolios in equal parts, rebalanced daily. Beta is measured on weekly returns over the five years before each high, or from July 1926 for 1929. A bear market counts as one with a recession when any month from its high to its low is an NBER recession month. On average the market lost 32.5% in a bear market, the mix 24.0% and the beta prediction 25.9%. The mix's average gap to the market, 8.5 percentage points, has a t-value of 3.6; the difference between bear markets with and without a recession has a Mann-Whitney p-value of 0.02; the 1.9 points by which the mix beat its beta have a t-value of 0.8, and the 5.2 points in bear markets with a recession a t-value of 1.6. Over 1928 to 2025 the difference in monthly returns between the mix and the market has a t-value of 0.0, and the mix's alpha in a regression of its monthly return above Treasury bills on the market's is 1.8% a year (t-value 2.0, Newey-West with 12 lags).

**Limits:** French's industries follow SIC codes, which are broader than the sector lists index providers use, so a staples or utilities index gives somewhat different numbers. The test covers US shares only, and the collapse of 1929 to 1932 counts as six separate bear markets by the rule used, so the Great Depression weighs heavily in the count.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors, the S&P 500 and the NBER dates ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns its data.

**Further reading:** the overview of the capital asset pricing model by Fama and French, linked above; Andrea Frazzini and Lasse Pedersen, [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (Journal of Financial Economics, 2014), on why low-beta shares have earned more than the model predicts; Fischer Black, [Capital Market Equilibrium with Restricted Borrowing](https://doi.org/10.1086/295472){:target="_blank"} (Journal of Business, 1972), on the explanation they build on; and, on this site, [the history of US bear markets](/articles/bear-market-history).

{% include ft-charts-script.html %}
