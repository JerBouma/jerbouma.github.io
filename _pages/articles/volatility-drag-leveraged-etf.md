---
title: "Volatility Drag: Why a 2x Fund Isn't Twice the Index"
seo_title: "Volatility Drag in Leveraged ETFs: Tested Since 1928"
date: 2027-04-29 15:00:00 +0200
last_modified_at: 2027-04-29
permalink: /articles/volatility-drag-leveraged-etf
excerpt: "A fund that earned twice the daily change of the S&P 500 grew 8.9% a year from 1928 to 2025, not twice the index's 6.3%. Three times the daily change grew only 7.5%."
description: "Volatility drag tested on the S&P 500 since 1928: a daily 2x fund grew 8.9% a year, not twice 6.3%, and 3x grew less than 2x. The formula, the decades and real ETFs."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A leveraged fund promises a multiple of the index's return for one day. Over 98 years of the S&P 500, the return over longer periods came down to one number the promise leaves out: volatility."
key_points:
  - "Twice the daily change of the S&P 500 grew 8.9% a year from 1928 to 2025, against 6.3% for the index. Three times the daily change grew 7.5%, less than twice."
  - "Each year the 2x fund lost almost exactly the index's variance against doubling its log return, as the formula says. The variance explained 99.6% of the gap."
  - "Real 2x and 3x S&P 500 funds beat their target by up to 5.6 points a year when bill rates were near zero and lagged it by up to 8.4 points when bills yielded 5%."
cover:
  image: /assets/images/articles/volatility-drag-leveraged-etf/cover.jpg
  alt: "Painting of shipwrecked sailors clinging to a broken mast in a heavy sea at dawn, with a huge wave rising behind them under a glowing orange and green sky."
  credit: "The Ninth Wave, Hovhannes Aivazovsky, 1850, public domain (State Russian Museum, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hovhannes_Aivazovsky_-_The_Ninth_Wave_-_Google_Art_Project.jpg"
  position: "50% 75%"
  creator: "Hovhannes Aivazovsky"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A fund that earned exactly twice the daily price change of the S&P 500 from January 1928 to December 2025 grew 8.9% a year. The index itself grew 6.3% a year, so twice that would have been 12.5%. A fund at three times the daily change grew 7.5% a year, less than the fund at two.

Why doesn't a 2x fund return twice the index? Leverage does what the textbook says: twice the exposure doubles the average daily return, and the risk with it. But the compounding of those larger moves takes away a part that rises with the variance of the index: for a 2x fund almost exactly one year's variance, for a 3x fund three times as much. Leveraged index funds, leverage in a portfolio and any strategy that rebalances to a fixed exposure all run on the same arithmetic, which makes the size of that loss a risk question for anyone who holds them. I use the daily closes of the S&P 500 from 1928 to 2025, the returns of two leveraged S&P 500 funds since 2006 and 2009, and the Nasdaq-100 since 1985 as a second market. The long simulations leave out dividends, fees and the cost of borrowing, which come in with the real funds and in the last check.

## Twice the Daily Move Grew 8.9% a Year, Not 12.5%

Daily leveraged exchange-traded funds came to the US market in June 2006, when ProShares listed its first Ultra funds. They promise a multiple of the index's return for one day and reset their exposure every evening. Three years later FINRA, the US brokerage regulator, told firms in [Regulatory Notice 09-31](https://www.finra.org/rules-guidance/notices/09-31){:target="_blank"} (June 2009) that such funds "typically are unsuitable for retail investors who plan to hold them for longer than one trading session". The same year Minder Cheng and Ananth Madhavan worked out why in [The Dynamics of Leveraged and Inverse Exchange-Traded Funds](https://joim.com/year/2009/){:target="_blank"} (Journal of Investment Management, 2009). The value of $100 at one, two and three times the S&P 500's daily change, and the fall from each previous peak:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()

# a fund that earns 1, 2 or 3 times the daily price change, no costs
value = pd.DataFrame({f"{leverage}x": 100 * (1 + leverage * sp500).cumprod() for leverage in (1, 2, 3)})
fall_from_peak = value / value.cummax() - 1
growth_per_year = (value.iloc[-1] / 100) ** (1 / 98) - 1
```
{% endcapture %}
{% include ft-chart.html id="vd-paths" src="/assets/data/article-charts.json" label="Value of 100 dollars invested in January 1928 and fall from the previous peak of the S&P 500 and of funds earning 2 or 3 times its daily change, 1928 to 2025" code=code_paths mcp="What were the cumulative return and the maximum drawdown of the S&P 500 ^GSPC from January 1928 to December 2025?" %}

**At twice the daily change, $100 grew to about $433,000 by December 2025, 8.9% a year, against $38,800 for the index and 6.3% a year.** That is a lot more than the index, but far from the 12.5% a year that doubling its return would suggest. At three times, $100 ended at $123,400.

The way there was rough. The 3x fund lost 99.98% from September 1929 to April 1942 and only passed its 1929 peak in January 1987, 57 years later. The 2x fund fell 98.8% to July 1932 and was back above its peak in January 1964, nine years after the index.

The reason the 3x fund ended behind the 2x fund is in the averages. The index's daily returns added up to 7.9% a year with a volatility of 18.9%. Doubling the exposure doubles the first number and quadruples the variance, tripling it multiplies the variance by nine, and past some point the second effect wins.

## In Log Terms the 2x Fund Lost Exactly the Year's Variance

The formula comes from Marco Avellaneda and Stanley Zhang's [Path-Dependence of Leveraged ETF Returns](https://doi.org/10.1137/090760805){:target="_blank"} (SIAM Journal on Financial Mathematics, 2010). In log returns, which add up over time, a fund at leverage L earns L times the index's log return less (L² − L)/2 times the index's variance over the period. For a 2x fund that is the variance itself, for a 3x fund three times the variance. Each calendar year from 1928 to 2025, the fund's log return less two or three times that of the index, against the index's volatility that year, with the formula's line:

{% capture code_drag %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()

# log return per calendar year at 1, 2 and 3 times the daily change, and the index's variance that year
log_returns = pd.DataFrame({leverage: np.log1p(leverage * sp500).groupby(sp500.index.year).sum() for leverage in (1, 2, 3)})
variance = sp500.groupby(sp500.index.year).var() * sp500.groupby(sp500.index.year).count()
volatility = np.sqrt(variance)

# the formula says the 2x gap is -1 times the variance and the 3x gap -3 times
for leverage in (2, 3):
    gap = log_returns[leverage] - leverage * log_returns[1]
    slope, intercept = np.polyfit(variance, gap, 1)
    r_squared = np.corrcoef(variance, gap)[0, 1] ** 2
```
{% endcapture %}
{% include ft-chart.html id="vd-drag" src="/assets/data/article-charts.json" label="Log return of funds earning 2 or 3 times the daily change of the S&P 500 less 2 or 3 times the log return of the index, against the index's volatility, per year from 1928 to 2025" code=code_drag mcp="What were the yearly return and the annualised variance of the S&P 500 ^GSPC in 2011, 1987 and 1954?" %}

**Over 98 years the 2x fund's yearly gap was almost exactly the index's variance, as the formula says, and the variance explained 99.6% of it.** For the 3x fund the gap was three times the variance, again as predicted, with 98.9% explained. Few relations in finance fit this well, because this one follows from compounding alone, whatever investors do.

In everyday returns the effect looks less tidy. In 2011 the S&P 500 ended the year where it started, with a volatility of 23.3%, and the 2x fund lost 5.3% and the 3x fund 15.3%. In 1987 the index gained 2.0% and the 3x fund lost 32.3%. In a calm, rising year the same compounding works the other way: in 1954 the index gained 45.0% with a volatility of 9.4%, and the 2x fund returned 108.4%, more than twice. Over the 98 years the 2x fund returned less than twice the index in 47 years and more in 51, so 'a 2x fund always lags' is as wrong as 'a 2x fund doubles the return'. It lags when volatility is high compared with the trend.

## Volatility Decided Which Multiple Won, Decade by Decade

The formula gives a simple test. The growth of a fund at leverage L is about L times the average return less L² times half the variance, so 2x grows faster than the index when the average return is above 1.5 times the variance, and 3x faster than 2x when it is above 2.5 times. With the S&P 500's average of 7.9% a year and its variance of 3.6%, 2x passed the first test and 3x failed the second. The growth per year at each multiple, decade by decade:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].squeeze()
close.index = close.index.to_timestamp()
sp500 = close.pct_change().loc["1928-01-01":].dropna()

periods = {"1928 to 1939": ("1928", "1939")}
periods.update({f"{decade}s": (str(decade), str(decade + 9)) for decade in range(1940, 2020, 10)})
periods["2020 to 2025"] = ("2020", "2025")

# growth per year at 1, 2 and 3 times the daily change, and the volatility, per decade
growth = pd.DataFrame({
    label: {f"{leverage}x": (1 + leverage * sp500.loc[start:end]).prod() ** (1 / (int(end) - int(start) + 1)) - 1 for leverage in (1, 2, 3)}
    for label, (start, end) in periods.items()
}).T
volatility = pd.Series({label: sp500.loc[start:end].std() * (len(sp500.loc[start:end]) / (int(end) - int(start) + 1)) ** 0.5 for label, (start, end) in periods.items()})
```
{% endcapture %}
{% include ft-chart.html id="vd-decades" src="/assets/data/article-charts.json" label="Growth per year of the S&P 500 and of funds earning 2 or 3 times its daily change, per decade from 1928 to 2025" code=code_decades mcp="What were the yearly returns of the S&P 500 ^GSPC from 1950 to 1959 and from 2000 to 2009?" %}

**In the 1950s, with a volatility of 11.4%, the 3x fund grew 40.7% a year against 13.6% for the index, and from 1928 to 1939, with a volatility of 33.9%, it shrank 35.2% a year.** The 3x fund grew fastest in six of the ten periods, the six in which the index itself grew more than 4% a year. The index without leverage did best in the three periods of high volatility or weak returns: 1928 to 1939, the 1970s and the 2000s, when the 3x fund shrank 20.7% a year against 2.7% for the index.

This is the same trade-off that sets the Kelly criterion, the leverage with the highest growth, which I tested on the same market in [the Kelly criterion on US stocks](/articles/kelly-criterion-stocks). For the S&P 500 price index over the whole period it sits at the average return over the variance, about 2.2 times, which is why 2x came out ahead of both 1x and 3x. A daily leveraged fund holds one fixed multiple through every decade, so it sits above or below that best leverage as the average return and the variance move.

## Real Funds Paid for the Borrowed Part at the Bill Rate

A real fund differs from the simulation in three ways. It earns the dividends on its whole exposure, pays financing on the borrowed part at a rate that moves with Treasury bills, and charges a fee of about 0.9% a year. The yearly return of ProShares Ultra S&P500 (SSO, 2x) and UltraPro S&P500 (UPRO, 3x), dividends reinvested, against their target of two or three times the index's daily price change, next to the bill yield:

{% capture code_funds %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "SSO", "UPRO", "^IRX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close, adjusted = prices["Close"].copy(), prices["Adj Close"].copy()
close.index = close.index.to_timestamp()
adjusted.index = adjusted.index.to_timestamp()

# each fund's return per calendar year relative to its daily target compounded, and the average bill yield
gaps = {}
for fund, leverage, first_year in (("SSO", 2, 2007), ("UPRO", 3, 2010)):
    fund_returns = adjusted[fund].dropna().pct_change().dropna()
    target = leverage * close["^GSPC"].pct_change().loc[fund_returns.index]
    fund_year = (1 + fund_returns).groupby(fund_returns.index.year).prod()
    target_year = (1 + target).groupby(target.index.year).prod()
    gaps[fund] = (fund_year / target_year - 1).loc[first_year:]

bill_yield = close["^IRX"].dropna() / 100
gaps["Treasury bill yield"] = bill_yield.groupby(bill_yield.index.year).mean().loc[2007:]
gaps = pd.DataFrame(gaps)
```
{% endcapture %}
{% include ft-chart.html id="vd-funds" src="/assets/data/article-charts.json" label="Return per year of the SSO and UPRO leveraged S&P 500 funds relative to their daily target, and the Treasury bill yield, 2007 to 2025" code=code_funds mcp="What were the calendar-year returns of SSO, UPRO and SPY from 2010 to 2025?" %}

**From 2010 to 2016, with bill yields near zero, UPRO beat its target by 3.8 to 5.6 points a year, and in 2024, with bills at about 5%, it fell short by 8.4 points.** In 2025 the average bill yield came down to about 4%, and the shortfall to 7.3 points. The gap followed the bill rate closely for both funds. At low rates the dividends on three times the capital more than paid for borrowing twice the capital and the fee, and at 5% they no longer did.

Over their whole histories to December 2025 both funds did a little better than their targets: SSO grew 15.2% a year from June 2006 against 14.5% for its target, and UPRO 32.3% from June 2009 against 31.4%. Both histories include a long stretch of rates close to zero. Next to the financing, the funds carry the same volatility drag as the simulations, and they came through deep falls: 84.7% for SSO to March 2009 and 76.8% for UPRO to March 2020.

## Starting in 2009 Makes 3x Look Easy

The first trap is the sample. A backtest of a 3x fund that starts in July 2009, close to the bottom of a bear market and at the start of a long period of low volatility, shows growth of 31.4% a year to 2025. Start in 2000 and the same fund grew 6.6% a year, hardly more than the index's 6.1% and less than the 8.4% of the 2x fund. The growth per year at one, two and three times the daily change in other periods, in another market and with dividends and the cost of borrowing:

{% capture code_check %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^NDX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].copy()
close.index = close.index.to_timestamp()
sp500 = close["^GSPC"].dropna().pct_change().loc["1928-01-01":].dropna()
nasdaq = close["^NDX"].dropna().pct_change().dropna()


def growth(returns, years):
    return (1 + returns).prod() ** (1 / years) - 1


def years_between(returns):
    return (returns.index[-1] - returns.index[0]).days / 365.25


checks = {}
for label, (start, end) in {"1928 to 1949": ("1928", "1949"), "1950 to 2025": ("1950", "2025"), "2000 to 2025": ("2000", "2025")}.items():
    checks[f"S&P 500, {label}"] = {leverage: growth(leverage * sp500.loc[start:end], int(end) - int(start) + 1) for leverage in (1, 2, 3)}
july_2009 = sp500.loc["2009-07-01":]
checks["S&P 500, July 2009 to 2025"] = {leverage: growth(leverage * july_2009, years_between(july_2009)) for leverage in (1, 2, 3)}
checks["Nasdaq-100, October 1985 to 2025"] = {leverage: growth(leverage * nasdaq, years_between(nasdaq)) for leverage in (1, 2, 3)}
nasdaq_3x = (1 + 3 * nasdaq).cumprod()
nasdaq_3x_fall = (nasdaq_3x / nasdaq_3x.cummax() - 1).min()

# the US market with dividends, borrowing at the one-month bill rate, with and without a 0.9% fee
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"])
factors.index = factors.index.to_timestamp()
factors = factors.loc["1928-01-01":"2025-12-31"]
excess, bills = factors["Mkt-RF"], factors["RF"]
days_per_year = len(factors) / 98
checks["US market with dividends, borrowing at bills"] = {leverage: growth(bills + leverage * excess, 98) for leverage in (1, 2, 3)}
checks["Same, less 0.9% a year in fees"] = {leverage: growth(bills + leverage * excess - (0.009 / days_per_year if leverage > 1 else 0), 98) for leverage in (1, 2, 3)}
checks = pd.DataFrame(checks).T
```
{% endcapture %}
{% include ft-chart.html id="vd-check" src="/assets/data/article-charts.json" label="Growth per year of the index and of funds earning 2 or 3 times its daily change in other periods, in the Nasdaq-100 and with dividends, borrowing costs and fees" code=code_check mcp="What was the maximum drawdown of the Nasdaq-100 ^NDX from January 2000 to December 2002, and what were its yearly returns from 1986 to 2025?" %}

**From July 2009 to December 2025 the 3x fund grew 31.4% a year, against 6.6% from 2000 and -20.5% a year from 1928 to 1949.** Without the first 22 years, which include the crash of 1929 and the 1930s, 3x came out on top over 1950 to 2025 with 17.4% a year against 14.2% for 2x. The answer to "is 3x too much?" depends mostly on whether a period of high volatility falls in the window.

The second trap is the market. The Nasdaq-100 grew 14.4% a year from 1985 to 2025, faster than the S&P 500, and 3x of it grew 22.1% a year, which looks fine as an average. On the way it lost 99.96% from March 2000 to March 2009, and by December 2025 it had not passed its peak of March 2000. A 2x fund on the same index grew slightly faster than the 3x fund, but it fell 98.6% and needed until July 2020 to recover, so the long average hides a path that very few investors would have held.

The third is the return series. The S&P 500 price index leaves out dividends, and a real fund earns them on its whole exposure while it pays for the borrowed part. On Kenneth French's US market returns with dividends, borrowing at the bill rate, 2x and 3x both grew 13.6% a year from 1928 to 2025, against 10.0% for the market, and a fee of 0.9% took both to 12.6%. Dividends raise the average return, which moves the leverage with the highest growth up from about 2.2 to about 2.5, but the 3x fund still added nothing over 2x, with a deeper fall on the way (99.9% against 98.4%).

## What This Means for a Leveraged Position

Over 98 years of the S&P 500 the volatility drag behaved as the formula says. In log returns a 2x fund fell short of twice the index by the year's variance, and a 3x fund fell short of three times the index by three times the variance. That made twice the daily change grow 8.9% a year, not 12.5%, and three times it 7.5%, less than two. The sign of the effect on a year's return depended on the trend next to the volatility: calm, rising years gave more than the multiple, and choppy ones less, even when the index ended flat.

For a professional the useful reading is that a daily leveraged fund is a bet on low volatility as much as on rising prices. The test is simple: 2x grows faster than the index when the average return is above 1.5 times the variance, and 3x faster than 2x when it is above 2.5 times. For the S&P 500 the history kept 2x on the right side of that line and 3x on the wrong one, with decades in which either view was badly wrong. The real funds added a financing term on top, which moved with the bill rate from a gain of about 5 points a year to a loss of about 8 for the 3x fund.

The series to watch are the realised variance of the index next to its expected return, which set the drag and the break-even, and the short rate, which sets the cost of the borrowed part. Everything here uses daily closes, so the drag within the day, and trading and tax costs, are not in it, and the funds' own record covers only one long period of low rates and three years with bills at 4% to 5%.

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from December 1927 and the Nasdaq-100 (Nasdaq) from October 1985 to December 2025, the adjusted daily closes of ProShares Ultra S&P500 (SSO) and UltraPro S&P500 (UPRO) and the 13-week Treasury bill yield, all via Yahoo Finance. For the check with dividends, Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, Fama/French 3 Factors (daily), January 1928 to December 2025. All of it runs to 31 December 2025.

**How the series is built:** the S&P 500 and Nasdaq-100 are price indices without dividends. The fund closes are adjusted for distributions and splits, so their returns include the dividends the funds paid. The French market return is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, dividends included, and the bill rate the one-month Treasury bill return.

**What I did to it:** a fund at 2 or 3 times earns 2 or 3 times the daily price change of the index each day, with no fees or financing, which is what a daily leveraged fund aims for. Growth per year is the compounded growth over the period. The yearly drag is the fund's log return less 2 or 3 times the index's log return, set against the index's variance that year (the variance of its daily returns times the number of days), and fitted with a straight line. The real funds are compared year by year with their target compounded, from their first full year (2007 for SSO, 2010 for UPRO), and the bill yield is the average of the year. In the check with dividends a fund earns the bill rate plus 2 or 3 times the market's daily return above bills, less the fee on the leveraged funds. The S&P 500 data has 24,616 trading days.

**Limits:** no fund at 2 or 3 times existed before 2006, and the simulations don't include financing, fees or trading costs. The French bill return comes rounded to 0.01% a day, so in years of very low rates it counts as zero. Daily closes leave out moves within the day, and a fund that resets once a day carries the risk of a single day's fall: at 3x a fall in the index of a third would wipe it out. SSO and UPRO also hold swaps and futures, so their returns differ a little from any simple formula.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index and fund prices and Kenneth French's factors ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. The worst stretches in the paths above are those of [the 1929 crash](/articles/stock-market-crash-1929), [Black Monday in 1987](/articles/black-monday-1987) and [the dot-com bubble](/articles/dot-com-bubble-2000).

**Further reading:** Marco Avellaneda and Stanley Zhang, [Path-Dependence of Leveraged ETF Returns](https://doi.org/10.1137/090760805){:target="_blank"} (SIAM Journal on Financial Mathematics, 2010). Minder Cheng and Ananth Madhavan, [The Dynamics of Leveraged and Inverse Exchange-Traded Funds](https://joim.com/year/2009/){:target="_blank"} (Journal of Investment Management, 2009). David Booth and Eugene Fama, [Diversification Returns and Asset Contributions](https://doi.org/10.2469/faj.v48.n3.26){:target="_blank"} (Financial Analysts Journal, 1992).

{% include ft-charts-script.html %}
