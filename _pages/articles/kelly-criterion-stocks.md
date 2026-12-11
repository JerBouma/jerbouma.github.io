---
title: "The Kelly Criterion on US Stocks, 1928 to 2024"
seo_title: "Kelly Criterion for Stocks: Tested Since 1928"
date: 2027-04-22 15:00:00 +0200
last_modified_at: 2027-04-22
permalink: /articles/kelly-criterion-stocks
excerpt: "The Kelly criterion put about 2.5 times the capital in US stocks from 1928 to 2024, which grew 13.9% a year against 9.9% for the market. On the way it lost 99.6% by July 1932."
description: "The Kelly criterion on US stocks, 1928 to 2024: full Kelly of 2.5 times the capital grew 13.9% a year but fell 99.6% by 1932, and half Kelly kept 75% of the gain."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The Kelly criterion says how much to bet to grow wealth fastest. Over 97 years of US stocks it was right about the growth, and the path there was one almost nobody could have held."
key_points:
  - "Held at 2.5 times the capital and rebalanced daily, the US stock market grew 13.9% a year from 1928 to 2024, against 9.9% without leverage and 3.2% for Treasury bills."
  - "That full Kelly bet lost 99.6% by July 1932 and stayed below its 1929 peak until March 1953. Half Kelly kept 75% of the extra growth with a largest fall of 91.1%."
  - "The fraction depends on an average return nobody knows in advance: it ran from -0.1 in the 2000s to 14.9 in the 1950s, and a bet set on the past ten years was wiped out on 28 May 1962."
cover:
  image: /assets/images/articles/kelly-criterion-stocks/cover.jpg
  alt: "Painting of jockeys in coloured silks on horseback gathered on a green field before a race, with a town, church spires and factory chimneys under a grey sky behind them."
  credit: "The Races, Edgar Degas, 1871-1872, CC0 (National Gallery of Art, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Edgar_Degas,_The_Races,_1871-1872,_NGA_1157.jpg"
  position: "50% 60%"
  creator: "Edgar Degas"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

A portfolio that held 2.5 times its capital in the US stock market from January 1928, rebalanced every day, grew 13.9% a year to December 2024. No other fixed amount of leverage grew faster, and the market itself grew 9.9%. By July 1932 the same portfolio had lost 99.6%.

How much should you bet when the odds are in your favour? The Kelly criterion answers with the bet that makes wealth grow fastest over time, and on 97 years of US shares that answer was about 2.5 times the capital. But the answer moved from decade to decade, and a bet set with the data of the time either lost almost everything or was wiped out. Position sizing, the leverage of a fund and the risk budget of a strategy all rest on the same trade-off between growth and the size of the falls on the way, so it matters what the rule did with real returns. I use Kenneth French's daily returns of the whole US stock market from January 1928 to December 2024.

## Kelly's Bet Was 2.5 Times the Capital

John Kelly worked at Bell Labs on the theory of information. In [A New Interpretation of Information Rate](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x){:target="_blank"} (Bell System Technical Journal, 1956) he looked at a gambler who receives tips over a noisy private wire and asked how much of his money he should bet each time. Betting everything maximises the expected gain and almost surely ends in ruin. Betting the fraction that maximises the expected logarithm of wealth makes wealth grow fastest in the long run. Henry Latané brought the idea to investing in [Criteria for Choice Among Risky Ventures](https://doi.org/10.1086/258157){:target="_blank"} (Journal of Political Economy, 1959), and Edward Thorp used it at the blackjack table and then in his funds.

For returns that are close to normal, the Kelly fraction is the average return above the risk-free rate divided by its variance. For US shares from 1928 to 2024 the market returned 7.9% a year above Treasury bills with a volatility of 17.6%, which gives 2.55. The growth per year of the market held at each multiple of the capital from zero to five times:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, get_kelly_criterion, obtain_fama_and_french_dataset

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2024-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]

# the average excess return over its variance
kelly = get_kelly_criterion(excess, method="continuous")


def growth_per_year(leverage, spread=0.0, years=97):
    # a fixed multiple of the capital in the market, rebalanced daily, borrowing at the bill rate plus a spread
    returns = bills + leverage * excess - max(leverage - 1, 0) * spread / 252
    if (returns <= -1).any():
        return -1.0
    return np.exp(np.log1p(returns).sum() / years) - 1


leverages = np.round(np.arange(0, 5.0001, 0.05), 2)
growth = pd.DataFrame({
    "Bill rate": [growth_per_year(leverage) for leverage in leverages],
    "Bill rate plus 1 point": [growth_per_year(leverage, spread=0.01) for leverage in leverages],
}, index=leverages)
```
{% endcapture %}
{% include ft-chart.html id="kc-growth" src="/assets/data/article-charts.json" label="Growth per year of the US stock market held at a fixed multiple of the capital from 0 to 5 times and rebalanced daily, 1928 to 2024" code=code_growth mcp="What was the continuous Kelly criterion of the S&P 500 ^GSPC from January 1928 to December 2024, with the 13-week Treasury yield as the risk-free rate?" %}

**The highest growth, 13.9% a year, came at 2.5 times the capital, against 9.9% for the market without leverage.** The curve is flat near the top: twice the capital grew 13.4% and three times 13.4% as well. Past that point more leverage only cost growth. At about 4.85 times the capital, close to twice the Kelly fraction, the portfolio grew no faster than bills, 3.2% a year, and above 5.7 times the 17.4% fall of 19 October 1987 would have wiped it out.

This shape follows from how leverage works. Volatility takes from growth roughly half the variance of the portfolio, and the variance rises with the square of the leverage. Beyond the Kelly fraction the extra return no longer pays for the extra drag.

## Full Kelly Lost 99.6% by 1932

The Kelly bet maximises growth over a very long run. Kelly's paper says nothing about the path. The value of $1 at full Kelly, at half Kelly and in the market without leverage, with the falls from each previous peak:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, get_kelly_criterion, obtain_fama_and_french_dataset

factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2024-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]

kelly = get_kelly_criterion(excess, method="continuous")

# the value of $1 at each multiple of the capital, rebalanced daily, and its fall from the previous peak
leverages = {"Market": 1, "Half Kelly": kelly / 2, "Full Kelly": kelly}
value = pd.DataFrame({name: (1 + bills + leverage * excess).cumprod() for name, leverage in leverages.items()})
fall_from_peak = value / value.cummax() - 1
deepest_fall = fall_from_peak.min()


# ten-year stretches starting every month: how often full Kelly ended behind the market
def growth(leverage, start, end, years):
    returns = (bills + leverage * excess).loc[start:end]
    return (1 + returns).prod() ** (1 / years) - 1


stretches = pd.DataFrame([
    {name: growth(leverage, start, start + pd.DateOffset(years=10) - pd.Timedelta(days=1), 10) for name, leverage in leverages.items()}
    for start in pd.date_range("1928-01-01", "2015-01-01", freq="MS")
])
full_kelly_behind = (stretches["Full Kelly"] < stretches["Market"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="kc-paths" src="/assets/data/article-charts.json" label="Value of 1 dollar invested in January 1928 and the fall from the previous peak of the US stock market at full Kelly, half Kelly and without leverage, 1928 to 2024" code=code_paths mcp="What were the yearly returns of the S&P 500 ^GSPC from 1928 to 1933, and what was its maximum drawdown over those years?" %}

**At full Kelly the portfolio fell 99.6% from September 1929 to July 1932, and it took until March 1953 to pass its 1929 peak.** The market without leverage fell 84.1% and was back above its peak in February 1945. On 19 October 1987 full Kelly lost 44.4% in a single day. A dollar at full Kelly still ended at about $305,000 in December 2024, against $9,367 in the market, but that number assumes someone held on through 23 years below the peak.

Half Kelly, 1.27 times the capital, is the usual answer to this. It grew 11.2% a year, which is 75% of the extra growth of full Kelly over bills, with a largest fall of 91.1%. Leonard MacLean, Edward Thorp and William Ziemba set out this trade in [Long-Term Capital Growth: The Good and Bad Properties of the Kelly and Fractional Kelly Capital Growth Criteria](https://doi.org/10.1080/14697688.2010.506108){:target="_blank"} (Quantitative Finance, 2010): a fraction of Kelly gives up a little growth for much smaller swings.

The long run is also longer than it sounds. Of the 1,045 ten-year stretches that start in a month from January 1928, full Kelly ended behind the unleveraged market in 23% and lost money in 15%. Over 30 years it never ended behind the market. Paul Samuelson's objection in [Why We Should Not Make Mean Log of Wealth Big Though Years to Act Are Long](https://doi.org/10.1016/0378-4266(79)90023-2){:target="_blank"} (Journal of Banking & Finance, 1979), which he wrote in words of one syllable to make the point, was exactly this: the fastest growth on average still leaves a real chance of ending far behind over the years an investor actually has.

## The Kelly Fraction Ran From -0.1 to 14.9 by Decade

Everything above uses the 2.55 that only the full 97 years reveal. The same calculation per decade, the average return above bills over its variance:

{% capture code_decades %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, get_kelly_criterion, obtain_fama_and_french_dataset

factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
excess = factors.loc["1928-01-01":"2024-12-31", "Mkt-RF"]

periods = {"1928 to 1939": ("1928", "1939")}
periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1940, 2020, 10)})
periods["2020 to 2024"] = ("2020", "2024")
kelly_per_decade = pd.Series({label: get_kelly_criterion(excess.loc[start:end], method="continuous") for label, (start, end) in periods.items()})

# how precisely 97 years and 30 years of returns pin the fraction down
volatility = excess.std() * np.sqrt(len(excess) / 97)
standard_error = {"97 years": 1 / (volatility * np.sqrt(97)), "30 years": 1 / (volatility * np.sqrt(30))}

# before and after Kelly's paper of 1956
before_and_after = {"1928 to 1956": get_kelly_criterion(excess.loc["1928":"1956"], method="continuous"), "1957 to 2024": get_kelly_criterion(excess.loc["1957":"2024"], method="continuous")}
```
{% endcapture %}
{% include ft-chart.html id="kc-decades" src="/assets/data/article-charts.json" label="Kelly fraction of the US stock market per decade, average daily return above Treasury bills over its variance, 1928 to 2024" code=code_decades mcp="What was the continuous Kelly criterion of the S&P 500 ^GSPC in each year from 1950 to 1962, with the 13-week Treasury yield as the risk-free rate?" %}

**By decade the Kelly fraction ran from -0.1 in the 2000s to 14.9 in the 1950s.** Seven of the ten periods were below 1 or above 5. The 1950s, with strong returns and low volatility, would have asked for nearly 15 times the capital, and the 2000s for a small short position.

The reason is the average return, which is the hardest input to measure, and the fraction moves in proportion to it. With 17.6% volatility, 97 years of daily data still leave a 95% interval for the fraction from 1.4 to 3.7. Thirty years, a long track record by any standard, leave about 2.0 either side of the estimate. Split at Kelly's paper, the fraction was 2.08 from 1928 to 1956 and 2.91 from 1957 to 2024, so the rule worked out after it was published, but on a different number than the one that could be seen in 1956.

## With the Data of the Time, Full Kelly Fell 95.6%

The sensitivity check gives each year only what was known at its start. From 1937 the portfolio holds the fraction estimated at the end of the year before, either from all daily returns since July 1926 or from the past ten years, and brings itself back to it every day. The estimates and what $1 did at them:

{% capture code_time %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, get_kelly_criterion, obtain_fama_and_french_dataset

factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
factors = factors.loc[:"2024-12-31"]

# the Kelly fraction at the end of each year, from all data since July 1926 and from the past ten years
estimates = pd.DataFrame({
    year: {
        "All data since 1926": get_kelly_criterion(factors.loc[: str(year - 1), "Mkt-RF"], method="continuous"),
        "Past ten years": get_kelly_criterion(factors.loc[str(year - 10) : str(year - 1), "Mkt-RF"], method="continuous"),
    }
    for year in range(1937, 2025)
}).T

# each year held at the fraction known at its start, rebalanced daily
later = factors.loc["1937-01-01":]
returns = pd.DataFrame({"Market": later["RF"] + later["Mkt-RF"]})
for column in estimates.columns:
    leverage = later.index.year.map(estimates[column]).to_numpy()
    returns[f"Full Kelly, {column.lower()}"] = later["RF"] + leverage * later["Mkt-RF"]
    returns[f"Half Kelly, {column.lower()}"] = later["RF"] + leverage / 2 * later["Mkt-RF"]

value = (1 + returns.clip(lower=-1)).cumprod()
growth_per_year = value.iloc[-1] ** (1 / 88) - 1
deepest_fall = (value / value.cummax() - 1).min()
wiped_out = (returns <= -1).idxmax().where((returns <= -1).any())
```
{% endcapture %}
{% include ft-chart.html id="kc-time" src="/assets/data/article-charts.json" label="Kelly fraction of the US stock market estimated each year from all past data and from the past ten years, and the value of 1 dollar invested in January 1937 at that fraction, 1937 to 2024" code=code_time mcp="What were the rolling ten-year continuous Kelly criterion values of the S&P 500 ^GSPC at the end of each year from 1955 to 1965, from yearly returns?" %}

**At the fraction estimated from all past data, full Kelly grew 14.3% a year from 1937 to 2024, against 10.6% for the market, and fell 95.6% to March 2009.** The estimate itself was stable, between 0.56 in 1938 and 2.95 in 2000, because each year adds little to a long history. It was also highest after the 1990s, so the portfolio went into the falls of 2000 and 2008 with 2.9 and 2.6 times its capital. Half Kelly on the same estimate grew 10.6% a year, the same as the market, with a deeper fall of 64.8%.

The ten-year estimate swung from -2.4 in 1975 to 15.5 in 1959. In 1962 it said 14.3 times the capital, and on 28 May 1962 the market fell 7.0%, which took the portfolio below zero. Half of that bet survived, with a fall of 94.3% from its peak by October 1962, and still grew 14.4% a year over the whole period. Few investors would have held it through that year to see the average.

## Without Dividends the Bet Halves

The first trap is the return series. Many backtests use a price index because it is the easiest to get, and for the Kelly fraction that matters more than for most measures, since it scales with the average return. The leverage with the highest growth under other assumptions:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2024-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]
leverages = np.round(np.arange(0, 5.0001, 0.05), 2)


def best_leverage(excess, bills, years, spread=0.0, per_year=252):
    # the fixed multiple of the capital with the highest growth, borrowing at the bill rate plus a spread
    def growth(leverage):
        returns = bills + leverage * excess - max(leverage - 1, 0) * spread / per_year
        return -1.0 if (returns <= -1).any() else np.log1p(returns).sum() / years
    return leverages[int(np.argmax([growth(leverage) for leverage in leverages]))]


checks = {
    "Daily, bill rate, 1928 to 2024": best_leverage(excess, bills, 97),
    "Borrowing at bills plus 1 point": best_leverage(excess, bills, 97, spread=0.01),
    "Borrowing at bills plus 2 points": best_leverage(excess, bills, 97, spread=0.02),
}

# monthly rebalancing
monthly_total = (1 + excess + bills).groupby(excess.index.to_period("M")).prod() - 1
monthly_bills = (1 + bills).groupby(bills.index.to_period("M")).prod() - 1
checks["Rebalanced monthly"] = best_leverage(monthly_total - monthly_bills, monthly_bills, 97, per_year=12)

for label, (start, end) in {"1928 to 1956": ("1928", "1956"), "1957 to 2024": ("1957", "2024"), "1933 to 2024": ("1933", "2024")}.items():
    checks[label] = best_leverage(excess.loc[start:end], bills.loc[start:end], int(end) - int(start) + 1)

# the S&P 500 price index, without dividends
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = pd.concat([close.pct_change(), bills], axis=1, join="inner").loc["1928-01-01":].dropna()
checks["S&P 500 price index, no dividends"] = best_leverage(sp500.iloc[:, 0] - sp500.iloc[:, 1], sp500.iloc[:, 1], 97)
```
{% endcapture %}
{% include ft-chart.html id="kc-check" src="/assets/data/article-charts.json" label="Fixed multiple of the capital in the US stock market with the highest growth in hindsight under other assumptions, 1928 to 2024" code=code_check mcp="What was the continuous Kelly criterion of the S&P 500 ^GSPC from January 1933 to December 2024, and from January 1928 to December 1956, with the 13-week Treasury yield as the risk-free rate?" %}

**On the S&P 500 price index, without dividends, the leverage with the highest growth was 1.3 times the capital, about half of the 2.5 on the total return of the market.** The price index returned 4.7% a year above bills, against 7.9% for the market with dividends, and was a little more volatile, 18.9% against 17.6%. Most of that gap is the dividend, and the rest is the difference between the largest companies and the whole market. The fraction from a price index therefore measures a different asset, one without its income.

The second trap is the cost of the leverage. A broker or a futures position doesn't lend at the Treasury bill rate. With a spread of 1 percentage point on the borrowed part, the best leverage fell to 2.2 times and its growth to 12.3% a year, and with 2 points to 1.85 times and 11.1%. Rebalancing once a month instead of every day gave 2.15 times, and the 29.1% fall of September 1931 would have wiped out anything above 3.4 times the capital held for that month. Daily rebalancing at 2.5 times also means trading every day, and none of these numbers takes off a cent of trading cost.

The third is the sample. Leave out 1928 to 1932 and the best leverage from 1933 to 2024 was 3.3 times, with growth of 20.0% a year. The answer depends heavily on whether the worst years are in the window, and a risk budget has to be set before anyone knows which years those will be.

## What This Means for a Position Size

Over 97 years of US shares the Kelly criterion did what it promises. Leverage of about 2.5 times the capital gave the highest growth, 13.9% a year, and growth fell away on both sides of it, back to the bill rate at about twice the fraction. Every variant I tried showed the same shape, a peak and then lower growth for more leverage, even where the peak moved.

As a target it is far too much. The full Kelly bet lost 99.6% and spent 23 years below its peak, ended behind the unleveraged market in nearly a quarter of ten-year stretches, and with the data of the time either fell 95.6% or was wiped out in a day. Half Kelly kept three quarters of the extra growth. In practice the fraction is also uncertain by a factor of two or more, since 97 years leave an interval from 1.4 to 3.7, and costs and a missing dividend shift it further.

For a professional the useful reading is as a ceiling. A position or a strategy run above its Kelly fraction gives up growth for risk, so an estimate of that fraction, made with the average return and volatility of the asset, tells you where leverage stops paying. The series to watch are the volatility, which moves the fraction quickly and can be measured well, and the estimated average return next to its standard error, which says how much of the fraction is noise. Everything here is one market, before costs and taxes, and with leverage on terms that few investors could get.

### Data and method

**Source:** Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, Fama/French 3 Factors (daily), January 1928 to December 2024: the return of the US stock market above the one-month Treasury bill rate, and the bill rate. For the check without dividends, the daily closes of the S&P 500 from S&P Dow Jones Indices via Yahoo Finance.

**How the series is built:** the market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ in the CRSP database, dividends included. The bill rate is the one-month Treasury bill return. The data has 25,450 trading days, including Saturday sessions before 1953.

**What I did to it:** the Kelly fraction is the average daily excess return divided by its variance, as Thorp defines it for returns close to normal. A leveraged portfolio earns the bill rate plus the leverage times the excess return each day, so it borrows at the bill rate, or that rate plus a spread on the borrowed part in the check. Growth per year is the compounded growth over the period, and a day with a loss of 100% or more ends the portfolio. Half Kelly is 1.27 times the capital, full Kelly 2.55. The fractions with the data of the time are estimated at the end of each year from 1936 and held through the next year. Ten-year stretches start in every month from January 1928 to January 2015. The S&P 500 check uses the price change of the index less the same bill rate, on the 24,366 days both series have.

**Limits:** borrowing at the bill rate and trading every day without costs are not available to any investor, and the 1920s and 1930s had no instruments to do it. The Kelly formula assumes returns close to normal, and daily share returns have fatter tails, which the simulations include but the formula does not. The result is for one market, before taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's factors and calculates the Kelly criterion ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data for the S&P 500. The same data looked at [the equity risk premium since 1871](/articles/equity-risk-premium-history), and the worst days in the paths above are those of [the 1929 crash](/articles/stock-market-crash-1929) and [Black Monday in 1987](/articles/black-monday-1987).

**Further reading:** Edward Thorp, [The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market](https://doi.org/10.1016/S1872-0978(06)01009-X){:target="_blank"} (Handbook of Asset and Liability Management, 2006). Robert Merton, [Lifetime Portfolio Selection under Uncertainty: The Continuous-Time Case](https://doi.org/10.2307/1926560){:target="_blank"} (Review of Economics and Statistics, 1969). Leonard MacLean, Edward Thorp and William Ziemba, [Long-Term Capital Growth: The Good and Bad Properties of the Kelly and Fractional Kelly Capital Growth Criteria](https://doi.org/10.1080/14697688.2010.506108){:target="_blank"} (Quantitative Finance, 2010).

{% include ft-charts-script.html %}
