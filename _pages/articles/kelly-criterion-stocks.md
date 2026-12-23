---
title: "The Kelly Criterion on US Stocks, 1928 to 2025"
seo_title: "Kelly Criterion for Stocks: Tested Since 1928"
date: 2028-05-09 15:00:00 +0200
last_modified_at: 2027-04-22
permalink: /articles/kelly-criterion-stocks
excerpt: "Held at about two and a half times its capital, the US stock market grew faster from 1928 to 2025 than at any other fixed leverage. On the way that bet lost almost everything by 1932."
description: "The Kelly criterion on US stocks, 1928 to 2025: about 2.5 times the capital grew fastest in hindsight but lost almost everything by 1932. Half Kelly kept most of the growth above Treasury bills."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The Kelly criterion says how much to bet to grow wealth fastest. Over 98 years of US stocks it found the leverage that grew fastest, along a path almost nobody could have held."
key_points:
  - "In hindsight, the US stock market held at about 2.5 times the capital grew fastest from 1928 to 2025, about 14% a year against 10% without leverage. More leverage than that grew more slowly."
  - "That bet lost almost everything by 1932 and only got back above its 1929 peak in 1954. Half the bet kept most of the growth above Treasury bills, but it still fell by about nine tenths."
  - "The right bet depends on an average return nobody knows in advance, so it swung widely from decade to decade. The Kelly criterion works best as a ceiling: above it, more leverage only costs growth."
cover:
  image: /assets/images/articles/kelly-criterion-stocks/cover.jpg
  alt: "Painting of jockeys in coloured silks on horseback gathered on a green field before a race, with a town, church spires and factory chimneys under a grey sky behind them."
  credit: "The Races, Edgar Degas, 1871-1872, CC0 (National Gallery of Art, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Edgar_Degas,_The_Races,_1871-1872,_NGA_1157.jpg"
  position: "50% 60%"
  creator: "Edgar Degas"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

A portfolio that borrowed to hold 2.5 times its own money in the US stock market from January 1928, and was brought back to that level every day, grew about 14% a year to December 2025, against 10% for the market itself. No other fixed amount of leverage grew faster. By July 1932, however, the same portfolio had lost 99.6% of its value.

How much should you bet when the odds are in your favour? More risk brings a higher average return, and borrowing to buy more shares is no exception. But what an investor ends up with is the return compounded over the years, and large swings eat into that. The Kelly criterion gives the bet that makes wealth grow fastest over time.

That bet is only known in hindsight. It changed a lot from decade to decade, and a 'full Kelly' bet, the whole amount the formula asks for, set with the data of the time either lost almost everything on the way or was wiped out. Anyone who sizes a position or sets the leverage of a fund faces the same choice between growth and the size of the falls on the way. I use Kenneth French's daily returns of the whole US stock market from January 1928 to December 2025. It is a test on one market that did well, before costs, with money borrowed at the Treasury bill rate.

## Kelly's Bet Was Two and a Half Times the Capital

John Kelly worked at Bell Labs on the theory of information. In [A New Interpretation of Information Rate](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x){:target="_blank"} (Bell System Technical Journal, 1956) he looked at a gambler who receives tips over a noisy private wire and asked how much of his money he should bet each time. Betting everything maximises the expected gain and almost surely ends in ruin. Betting a fixed fraction of his money, chosen to balance the gain against the risk of a heavy loss, makes wealth grow fastest in the long run. Henry Latané brought the idea to investing in [Criteria for Choice Among Risky Ventures](https://doi.org/10.1086/258157){:target="_blank"} (Journal of Political Economy, 1959), and Edward Thorp used it at the blackjack table and then in his funds.

For shares, the formula gives the Kelly fraction: how many times your capital to hold in the market, where anything above 1 means borrowing. It comes from two numbers: how much the market earned above Treasury bills on average, and how much it swung around that average, which is its volatility. A higher return asks for a larger bet and wider swings for a smaller one. For US shares from 1928 to 2025 the formula gives about 2.5 times the capital. The data can also test that directly, by holding the market at every amount of leverage from none to five times the capital:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import get_kelly_criterion

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2025-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]

# the average excess return over its variance
kelly = get_kelly_criterion(excess, method="continuous")


def growth_per_year(leverage, spread=0.0, years=98):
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
{% include ft-chart.html id="kc-growth" src="/assets/data/article-charts.json" label="Growth per year of the US stock market held at a fixed multiple of the capital from 0 to 5 times and rebalanced daily, 1928 to 2025" code=code_growth mcp="Using Kenneth French's daily US market return above the one-month Treasury bill rate, what were the average return per year, the volatility and the continuous Kelly criterion (average over variance) of US stocks from January 1928 to December 2025?" %}

**In hindsight the highest growth, 14.1% a year, came at 2.5 times the capital, just where the formula pointed.** The top of the curve is flat, so twice or three times the capital grew almost as fast. Past that point more leverage only cost growth, and at about twice the Kelly fraction the portfolio grew no faster than Treasury bills.

This doesn't overturn the rule that more risk pays more on average. The average return did keep rising with every step of leverage. The swings grew faster than the return, though, and a portfolio that loses half has to double to get back, so large swings eat into the growth an investor actually ends up with. Beyond the Kelly fraction the extra return no longer paid for them.

## Full Kelly Lost Almost Everything by 1932

Kelly's paper is about growth over a very long run and says nothing about the path on the way. For anyone who started in 1928, that path was very hard to live through:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import get_kelly_criterion

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2025-12-31"]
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
    for start in pd.date_range("1928-01-01", "2016-01-01", freq="MS")
])
full_kelly_behind = (stretches["Full Kelly"] < stretches["Market"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="kc-paths" src="/assets/data/article-charts.json" label="Value of 1 dollar invested in January 1928 and the fall from the previous peak of the US stock market at full Kelly, half Kelly and without leverage, 1928 to 2025" code=code_paths mcp="Using Kenneth French's daily US market return (the market factor plus the Treasury bill rate), what was the maximum drawdown of US stocks from January 1928 to December 2025, and what was 1 dollar invested in January 1928 worth at the end?" %}

**At full Kelly the portfolio lost 99.6% between September 1929 and July 1932, and it took until 1954 to get back above its 1929 peak.** The market without leverage also fell hard, but it was back above its peak by 1945. A dollar at full Kelly still ended at about $400,000 in 2025, against about $11,000 in the market, but only for someone who held on through 24 years below the peak.

Half Kelly, about 1.3 times the capital, is the usual answer to this. It kept three quarters of the growth that full Kelly earned above Treasury bills, but it still fell by about nine tenths in the early 1930s. Leonard MacLean, Edward Thorp and William Ziemba set out this trade in [Long-Term Capital Growth: The Good and Bad Properties of the Kelly and Fractional Kelly Capital Growth Criteria](https://doi.org/10.1080/14697688.2010.506108){:target="_blank"} (Quantitative Finance, 2010): a fraction of Kelly gives up a little growth for much smaller swings.

The long run is also longer than it sounds. Over ten years, starting in any month since 1928, full Kelly ended behind the unleveraged market almost a quarter of the time. Over 30 years it never did. Paul Samuelson's objection in [Why We Should Not Make Mean Log of Wealth Big Though Years to Act Are Long](https://doi.org/10.1016/0378-4266(79)90023-2){:target="_blank"} (Journal of Banking & Finance, 1979), which he wrote almost entirely in words of one syllable, was exactly this: the fastest growth on average still leaves a real chance of ending far behind over the years an investor actually has.

## The Right Bet Changed a Lot From Decade to Decade

Everything so far uses a Kelly fraction that only the full 98 years reveal. An investor looking at any single decade would have seen a very different number:

{% capture code_decades %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import get_kelly_criterion

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
excess = factors.loc["1928-01-01":"2025-12-31", "Mkt-RF"]

periods = {"1928 to 1939": ("1928", "1939")}
periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1940, 2020, 10)})
periods["2020 to 2025"] = ("2020", "2025")
kelly_per_decade = pd.Series({label: get_kelly_criterion(excess.loc[start:end], method="continuous") for label, (start, end) in periods.items()})

# how precisely 98 years and 30 years of returns pin the fraction down
volatility = excess.std() * np.sqrt(len(excess) / 98)
standard_error = {"98 years": 1 / (volatility * np.sqrt(98)), "30 years": 1 / (volatility * np.sqrt(30))}

# before and after Kelly's paper of 1956
before_and_after = {"1928 to 1956": get_kelly_criterion(excess.loc["1928":"1956"], method="continuous"), "1957 to 2025": get_kelly_criterion(excess.loc["1957":"2025"], method="continuous")}
```
{% endcapture %}
{% include ft-chart.html id="kc-decades" src="/assets/data/article-charts.json" label="Kelly fraction of the US stock market per decade, average daily return above Treasury bills over its variance, 1928 to 2025" code=code_decades mcp="Using Kenneth French's daily US market return above the one-month Treasury bill rate, what was the continuous Kelly criterion (average over variance) of US stocks from 1928 to 1939, in each decade from the 1940s to the 2010s, and from 2020 to 2025?" %}

**Decade by decade the Kelly fraction swung from a small short position in the 2000s to almost 15 times the capital in the 1950s.** A short position is a bet that prices fall. Most decades were far from the long-run 2.5.

The reason is the average return. It is the hardest input to measure, and the Kelly fraction moves in proportion to it. Even 98 years of daily data only narrow the right bet down to somewhere between about one and a half and almost four times the capital, and a shorter track record leaves a far wider range.

## With the Data of the Time, Full Kelly Nearly Lost Everything

An investor at the time could only use the data up to that point. So from 1937 the portfolio sets a new bet each year, using only what was known at the end of the year before: either all daily returns since 1926 or those of the past ten years. It is brought back to that bet every day:

{% capture code_time %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import get_kelly_criterion

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
factors = factors.loc[:"2025-12-31"]

# the Kelly fraction at the end of each year, from all data since July 1926 and from the past ten years
estimates = pd.DataFrame({
    year: {
        "All data since 1926": get_kelly_criterion(factors.loc[: str(year - 1), "Mkt-RF"], method="continuous"),
        "Past ten years": get_kelly_criterion(factors.loc[str(year - 10) : str(year - 1), "Mkt-RF"], method="continuous"),
    }
    for year in range(1937, 2026)
}).T

# each year held at the fraction known at its start, rebalanced daily
later = factors.loc["1937-01-01":]
returns = pd.DataFrame({"Market": later["RF"] + later["Mkt-RF"]})
for column in estimates.columns:
    leverage = later.index.year.map(estimates[column]).to_numpy()
    returns[f"Full Kelly, {column.lower()}"] = later["RF"] + leverage * later["Mkt-RF"]
    returns[f"Half Kelly, {column.lower()}"] = later["RF"] + leverage / 2 * later["Mkt-RF"]

value = (1 + returns.clip(lower=-1)).cumprod()
growth_per_year = value.iloc[-1] ** (1 / 89) - 1
deepest_fall = (value / value.cummax() - 1).min()
wiped_out = (returns <= -1).idxmax().where((returns <= -1).any())
```
{% endcapture %}
{% include ft-chart.html id="kc-time" src="/assets/data/article-charts.json" label="Kelly fraction of the US stock market estimated each year from all past data and from the past ten years, and the value of 1 dollar invested in January 1937 at that fraction, 1937 to 2025" code=code_time mcp="Using Kenneth French's daily US market return above the one-month Treasury bill rate, what was the continuous Kelly criterion (average over variance) of US stocks over the past ten years and over all years since July 1926, at the end of 1961, 1999, 2007 and 2025?" %}

**Set with all the data up to each year, full Kelly grew faster than the market from 1937 to 2025, but it lost 95.6% of its value by March 2009.** The estimate moved slowly, because each year adds little to a long history. It was highest after the strong 1990s, so the portfolio went into the falls of 2000 and 2008 with between two and a half and three times its capital. Half Kelly on the same estimate grew no faster than the market and fell further than the market did.

An estimate from only the past ten years swung far more. In 1962 it said to hold about 14 times the capital, and on 28 May 1962 the market fell 7%, which wiped the portfolio out. A portfolio that bet half as much survived, but only after losing more than nine tenths of its value that year.

## Without Dividends the Bet Halves

Three traps can move the answer. The first is the return series. Many backtests, which try out a strategy on past data, use a price index because it is the easiest to get. Such an index leaves out the dividends, and since the Kelly fraction moves with the average return, that matters a great deal. Each of the traps moved the best leverage:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2025-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]
leverages = np.round(np.arange(0, 5.0001, 0.05), 2)


def best_leverage(excess, bills, years, spread=0.0, per_year=252):
    # the fixed multiple of the capital with the highest growth, borrowing at the bill rate plus a spread
    def growth(leverage):
        returns = bills + leverage * excess - max(leverage - 1, 0) * spread / per_year
        return -1.0 if (returns <= -1).any() else np.log1p(returns).sum() / years
    return leverages[int(np.argmax([growth(leverage) for leverage in leverages]))]


checks = {
    "Daily, bill rate, 1928 to 2025": best_leverage(excess, bills, 98),
    "Borrowing at bills plus 1 point": best_leverage(excess, bills, 98, spread=0.01),
    "Borrowing at bills plus 2 points": best_leverage(excess, bills, 98, spread=0.02),
}

# monthly rebalancing
monthly_total = (1 + excess + bills).groupby(excess.index.to_period("M")).prod() - 1
monthly_bills = (1 + bills).groupby(bills.index.to_period("M")).prod() - 1
checks["Rebalanced monthly"] = best_leverage(monthly_total - monthly_bills, monthly_bills, 98, per_year=12)

for label, (start, end) in {"1928 to 1956": ("1928", "1956"), "1957 to 2025": ("1957", "2025"), "1933 to 2025": ("1933", "2025")}.items():
    checks[label] = best_leverage(excess.loc[start:end], bills.loc[start:end], int(end) - int(start) + 1)

# the S&P 500 price index, without dividends
prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = pd.concat([close.pct_change(), bills], axis=1, join="inner").loc["1928-01-01":].dropna()
checks["S&P 500 price index, no dividends"] = best_leverage(sp500.iloc[:, 0] - sp500.iloc[:, 1], sp500.iloc[:, 1], 98)
```
{% endcapture %}
{% include ft-chart.html id="kc-check" src="/assets/data/article-charts.json" label="Fixed multiple of the capital in the US stock market with the highest growth in hindsight under other assumptions, 1928 to 2025" code=code_check mcp="Using Kenneth French's daily US market return above the one-month Treasury bill rate, what was the continuous Kelly criterion (average over variance) of US stocks from 1928 to 1956, from 1957 to 2025 and from 1933 to 2025?" %}

**On the S&P 500 price index, without dividends, the leverage with the highest growth was 1.3 times the capital, about half of the 2.5 on the whole market with dividends.** The price index earned about three percentage points a year less above bills, and most of that gap is the dividend. A fraction from a price index therefore measures a different asset, one without its income.

The second trap is the cost of borrowing. Neither a broker nor a futures position lends at the Treasury bill rate, and every extra point of interest on the borrowed money brought the best leverage down, to about 1.85 times the capital at two points above bills.

Daily rebalancing also means trading every day, and none of these numbers takes off a cent of trading cost. Rebalancing once a month instead brought the best leverage down a little, to about 2.15 times.

The third trap is the sample. Leave out 1928 to 1932, the years of the crash and the slump that followed, and the best leverage rose to 3.3 times the capital. The answer depends heavily on whether the worst years are in the window, and a risk budget has to be set before anyone knows which years those will be.

## What This Means for a Position Size

In hindsight the Kelly formula pointed to the right leverage for US shares: about 2.5 times the capital grew fastest, and more than that grew more slowly. Every variant I tried had that same shape, a peak and then lower growth for more leverage, even where the peak moved.

As a target, that is far too much. Full Kelly lost almost everything in the early 1930s and spent 24 years below its peak, and set with the data of the time it either fell more than 95% or was wiped out in a single day. Half Kelly kept most of the growth above Treasury bills, but it fell by about nine tenths as well. Next to that, the right bet itself is uncertain, and borrowing costs and a missing dividend shift it further.

For a professional the useful reading is as a ceiling. A position or a strategy run above its Kelly fraction gives up growth for risk, so an estimate of that fraction tells you where leverage stops paying. Volatility can be measured well, and a change in it moves the fraction quickly. The average return can't be measured well, so a fraction from a short track record says little. Everything here is one market, before costs and taxes, and with leverage on terms that few investors could get.

### Data and method

**Source:** Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, Fama/French 3 Factors (daily), January 1928 to December 2025: the return of the US stock market above the one-month Treasury bill rate, and the bill rate. For the check without dividends, the daily closes of the S&P 500 from S&P Dow Jones Indices via Yahoo Finance.

**How the series is built:** the market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ in the CRSP database, dividends included. The bill rate is the one-month Treasury bill return. The data has 25,700 trading days, including Saturday sessions before 1953.

**What I did to it:** the Kelly fraction is the average daily excess return divided by its variance, as Thorp defines it for returns close to normal. A leveraged portfolio earns the bill rate plus the leverage times the excess return each day, so it borrows at the bill rate, or that rate plus a spread on the borrowed part in the check. Growth per year is the compounded growth over the period, and a day with a loss of 100% or more ends the portfolio. Half Kelly is 1.28 times the capital, full Kelly 2.56. The range from 1.4 to 3.7 is the 95% confidence interval of the fraction over the 98 years, from the volatility of 17.6% a year; over 30 years it is about 2.0 either side of the estimate. The fractions with the data of the time are estimated at the end of each year from 1936 and held through the next year. Ten-year stretches start in every month from January 1928 to January 2016. The S&P 500 check uses the price change of the index less the same bill rate, on the 24,616 days both series have.

**Limits:** borrowing at the bill rate and trading every day without costs are not available to any investor, and the 1920s and 1930s had no instruments to do it. The Kelly formula assumes returns close to normal, and daily share returns have fatter tails, which the simulations include but the formula does not. The result is for one market, before taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's factors and calculates the Kelly criterion ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same data looked at [the equity risk premium since 1871](/articles/equity-risk-premium-history), and the worst days in the paths above are those of [the 1929 crash](/articles/stock-market-crash-1929) and [Black Monday in 1987](/articles/black-monday-1987).

**Further reading:** Edward Thorp, [The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market](https://doi.org/10.1016/S1872-0978(06)01009-X){:target="_blank"} (Handbook of Asset and Liability Management, 2006). Robert Merton, [Lifetime Portfolio Selection under Uncertainty: The Continuous-Time Case](https://doi.org/10.2307/1926560){:target="_blank"} (Review of Economics and Statistics, 1969). Leonard MacLean, Edward Thorp and William Ziemba, [Long-Term Capital Growth: The Good and Bad Properties of the Kelly and Fractional Kelly Capital Growth Criteria](https://doi.org/10.1080/14697688.2010.506108){:target="_blank"} (Quantitative Finance, 2010).

{% include ft-charts-script.html %}
