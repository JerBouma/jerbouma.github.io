---
title: "Volatility Drag: Why a 2x Fund Isn't Twice the Index"
seo_title: "Volatility Drag in Leveraged ETFs: Tested Since 1928"
date: 2028-06-06 15:00:00 +0200
last_modified_at: 2027-04-29
permalink: /articles/volatility-drag-leveraged-etf
excerpt: "A fund that earned twice the daily change of the S&P 500 grew about 9% a year from 1928 to 2025, far from twice the index's 6%. A fund at three times grew even less than the one at two."
description: "Volatility drag tested on the S&P 500 since 1928: a daily 2x fund grew far less than twice as fast as the index, and 3x grew less than 2x. The formula, the decades and real ETFs."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A leveraged fund promises a multiple of the index's return for one day. Over 98 years of the S&P 500, what it earned over longer periods depended on something the promise leaves out: how much the index swings."
key_points:
  - "Twice the daily change of the S&P 500 grew about 9% a year from 1928 to 2025, against about 6% for the index. Three times the daily change grew less than twice."
  - "Every year the swings of the index took a slice off a leveraged fund, almost exactly as large as a simple formula predicts, and three times as large at 3x as at 2x."
  - "Real 2x and 3x funds also pay interest on the money they borrow: they beat their target when rates were near zero and fell behind it when rates reached 5%."
cover:
  image: /assets/images/articles/volatility-drag-leveraged-etf/cover.jpg
  alt: "Painting of shipwrecked sailors clinging to a broken mast in a heavy sea at dawn, with a huge wave rising behind them under a glowing orange and green sky."
  credit: "The Ninth Wave, Hovhannes Aivazovsky, 1850, public domain (State Russian Museum, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hovhannes_Aivazovsky_-_The_Ninth_Wave_-_Google_Art_Project.jpg"
  position: "50% 75%"
  creator: "Hovhannes Aivazovsky"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A fund that earned exactly twice the daily price change of the S&P 500 from January 1928 to December 2025 grew 8.9% a year. The index itself grew 6.3% a year, so twice that would have been 12.5%. A fund at three times the daily change did even worse than the one at two.

The textbook view holds: twice the exposure doubles the average daily return, and the risk with it. A fund that resets every day also compounds its larger moves, though, and compounding takes away part of the growth. The more the index swings, the more it takes. That is called volatility drag, and it applies to leveraged index funds, to leverage in a portfolio and to any strategy that rebalances to a fixed exposure. I use the daily closes of the S&P 500 from 1928 to 2025, two real leveraged S&P 500 funds and the Nasdaq-100 as a second market. The long simulations leave out dividends, fees and the cost of borrowing. Those come in with the real funds and in the last check.

## Twice the Daily Move Grew Far Less Than Twice as Fast

Daily leveraged exchange-traded funds came to the US market in June 2006, when ProShares listed its first Ultra funds. They promise a multiple of the index's return for one day and reset their exposure every evening. In 2009 FINRA, the US brokerage regulator, warned in [Regulatory Notice 09-31](https://www.finra.org/rules-guidance/notices/09-31){:target="_blank"} that such funds "typically are unsuitable for retail investors who plan to hold them for longer than one trading session", and Minder Cheng and Ananth Madhavan worked out why in [The Dynamics of Leveraged and Inverse Exchange-Traded Funds](https://joim.com/year/2009/){:target="_blank"} (Journal of Investment Management, 2009). Simulated back to 1928, both leveraged versions ended far ahead of the index, after a very rough road:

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

**At twice the daily change, $100 grew to about $433,000 by December 2025, against about $39,000 for the index, a lot more but far from double the yearly growth.** At three times it ended at about $123,000, behind the fund at two.

Both leveraged funds spent decades below their 1929 peak. The 3x fund was almost wiped out by 1942 and only passed that peak again in 1987, 57 years later.

## Each Year the Fund Lost What the Formula Predicts

To see where the growth went, two measures help. Volatility says how far the index swings around its average in a year. Variance is that number squared, so a year with twice the swings counts four times as much. Marco Avellaneda and Stanley Zhang showed in [Path-Dependence of Leveraged ETF Returns](https://doi.org/10.1137/090760805){:target="_blank"} (SIAM Journal on Financial Mathematics, 2010) that a 2x fund falls short of twice the index by about the index's variance over the period, and a 3x fund by about three times the variance. The formula measures this with log returns, which add up over time, so in ordinary percentages a fund can still beat twice the index in a strong year. The calmer the year, the smaller the gap, and the data follows that line closely:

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

**Year after year for 98 years, the 2x fund fell short of twice the index's log return by almost exactly that year's variance, as the formula says, and the 3x fund by three times it.** Few relations in finance fit this well, because this one follows from compounding alone, whatever investors do.

Single years show this too. In 2011 the S&P 500 ended where it started but swung a lot on the way, and the 2x fund lost about 5% and the 3x fund about 15%. In a calm, rising year it works the other way: in 1954 the index gained 45% with little turbulence, and the 2x fund more than doubled that. In about half of the 98 years the 2x fund did better than twice the index, so 'a 2x fund always lags' is as wrong as 'a 2x fund doubles the return'. It lags when the index swings a lot compared with how much it rises.

## Calm Decades Favoured 3x, Turbulent Ones Ruined It

More leverage multiplies the trend, but it multiplies the drag faster, so which multiple won depended on the decade:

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

**In the calm 1950s the 3x fund grew about 40% a year against about 14% for the index, and in the turbulent years from 1928 to 1939 it lost about a third of its value each year.** It came out on top in the six periods in which the index itself grew more than 4% a year. In the three periods of high volatility or weak returns, 1928 to 1939, the 1970s and the 2000s, the index without leverage did best.

This is the same trade-off behind the Kelly criterion, a rule for finding the leverage with the highest growth, which I tested on the same market in [the Kelly criterion on US stocks](/articles/kelly-criterion-stocks). For the S&P 500 over the whole period that leverage is a little above two, which is why 2x came out ahead of both 1x and 3x. A daily leveraged fund holds one fixed multiple through every decade, so it sits above or below that best leverage as the market changes.

## Real Funds Also Paid Interest on the Borrowed Part

A real fund differs from the simulation in three ways. It earns the dividends on its whole exposure, it pays interest on the borrowed part at a rate that moves with Treasury bills, and it charges a fee of about 0.9% a year. How much that mattered depended on the interest rate:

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

**From 2010 to 2016, with bill rates near zero, ProShares' 3x fund UPRO beat its target by about 4 to 6 points a year, and in 2024, with bills at about 5%, it fell short by about 8 points.** At low rates the dividends on three times the capital more than paid for the borrowing and the fee, and at 5% they no longer did. The 2x fund SSO followed the same pattern on a smaller scale.

Over their whole histories to December 2025 both funds did a little better than their targets, helped by a long stretch of near-zero rates. On top of the interest they carry the same volatility drag as the simulations, and both came through falls of more than three quarters.

## Starting in 2009 Makes 3x Look Easy

The first trap is the starting date. Begin a backtest of a 3x fund in July 2009, close to the bottom of a bear market and at the start of a long calm period, and it grew about 31% a year to 2025. Begin in 2000, just before the dot-com crash, and it grew barely more than the index and less than the 2x fund. The answer moves a lot with the period, the market and the costs:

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

**From 1928 to 1949 the same 3x fund lost about a fifth of its value a year.** Leave out those first 22 years, with the crash of 1929 and the 1930s, and 3x came out on top from 1950 to 2025. The answer to "is 3x too much?" depends mostly on whether a turbulent period falls in the window.

The second trap is the market. On the Nasdaq-100 from 1985, 3x looks fine as a long average. On the way, however, it lost almost everything between 2000 and 2009, and by December 2025 it was still below its peak of March 2000. Very few investors would have held on through that.

The third is dividends. The S&P 500 price index leaves them out, while a real fund earns them on its whole exposure. On Kenneth French's US market returns with dividends, and borrowing at the bill rate, 2x and 3x both grew about 14% a year from 1928 to 2025, against 10% for the market. Even then, 3x added nothing over 2x.

## What This Means for a Leveraged Position

Over 98 years of the S&P 500 the volatility drag behaved as the formula says: every year the swings of the index took a predictable slice off a leveraged fund, three times as large at 3x as at 2x. That is why twice the daily change grew far less than twice as fast, and three times it grew less than two. In calm, rising years the funds returned more than their multiple of the index, and in choppy years less, even when the index ended flat.

For a professional the useful reading is that a daily leveraged fund is a bet on low volatility as much as on rising prices. For the S&P 500, history kept 2x on the right side of that bet and 3x on the wrong one, although whole decades went very differently. Real funds add the cost of borrowing on top, which turned from a gain into a clear loss once short rates reached 5%.

The things to watch are how much the index swings compared with how much it is expected to rise, and the short rate. Everything here uses daily closes, so moves within the day and trading and tax costs are not in it, and the real funds' own record covers mostly a period of very low rates.

### Data and method

**Source:** daily closing prices of the S&P 500 (S&P Dow Jones Indices) from December 1927 and the Nasdaq-100 (Nasdaq) from October 1985 to December 2025, the adjusted daily closes of ProShares Ultra S&P500 (SSO) and UltraPro S&P500 (UPRO) and the 13-week Treasury bill yield, all via Yahoo Finance. For the check with dividends, Kenneth French's [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, Fama/French 3 Factors (daily), January 1928 to December 2025. All of it runs to 31 December 2025.

**How the series is built:** the S&P 500 and Nasdaq-100 are price indices without dividends. The fund closes are adjusted for distributions and splits, so their returns include the dividends the funds paid. The French market return is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ, dividends included, and the bill rate the one-month Treasury bill return.

**What I did to it:** a fund at 2 or 3 times earns 2 or 3 times the daily price change of the index each day, with no fees or financing, which is what a daily leveraged fund aims for. Growth per year is the compounded growth over the period. The yearly drag is the fund's log return less 2 or 3 times the index's log return, set against the index's variance that year (the variance of its daily returns times the number of days), and fitted with a straight line. The real funds are compared year by year with their target compounded, from their first full year (2007 for SSO, 2010 for UPRO), and the bill yield is the average of the year. In the check with dividends a fund earns the bill rate plus 2 or 3 times the market's daily return above bills, less the fee on the leveraged funds. The S&P 500 data has 24,616 trading days. Over the whole period the index's daily returns added up to 7.9% a year with a volatility of 18.9%. From the formula, 2x grows faster than the index when the average return is above 1.5 times the variance, and 3x faster than 2x when it is above 2.5 times. The leverage with the highest growth is the average return over the variance, about 2.2 for the price index and about 2.5 with dividends.

**Limits:** no fund at 2 or 3 times existed before 2006, and the simulations don't include financing, fees or trading costs. The French bill return comes rounded to 0.01% a day, so in years of very low rates it counts as zero. Daily closes leave out moves within the day, and a fund that resets once a day carries the risk of a single day's fall: at 3x a fall in the index of a third would wipe it out. SSO and UPRO also hold swaps and futures, so their returns differ a little from any simple formula.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index and fund prices and Kenneth French's factors ([Performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same kind of data. The worst stretches in the paths above are those of [the 1929 crash](/articles/stock-market-crash-1929), [Black Monday in 1987](/articles/black-monday-1987) and [the dot-com bubble](/articles/dot-com-bubble-2000).

**Further reading:** Marco Avellaneda and Stanley Zhang, [Path-Dependence of Leveraged ETF Returns](https://doi.org/10.1137/090760805){:target="_blank"} (SIAM Journal on Financial Mathematics, 2010). Minder Cheng and Ananth Madhavan, [The Dynamics of Leveraged and Inverse Exchange-Traded Funds](https://joim.com/year/2009/){:target="_blank"} (Journal of Investment Management, 2009). David Booth and Eugene Fama, [Diversification Returns and Asset Contributions](https://doi.org/10.2469/faj.v48.n3.26){:target="_blank"} (Financial Analysts Journal, 1992).

{% include ft-charts-script.html %}
