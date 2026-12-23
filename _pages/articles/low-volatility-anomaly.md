---
title: "The Low-Volatility Anomaly, Tested Since 1963"
seo_title: "Low-Volatility Anomaly: Calm US Shares Against Volatile Ones"
date: 2028-08-08 15:00:00 +0200
last_modified_at: 2027-05-20
permalink: /articles/low-volatility-anomaly
excerpt: "Since 1963 the calmest fifth of US shares kept up with the market with less risk, while the most volatile fifth returned about half as much a year. Most of the gap between calm and volatile shares comes from the kind of company behind them."
description: "The low-volatility anomaly tested on US shares from 1963 to 2025: calm shares kept up with the market at less risk, volatile ones returned about half as much a year, and low-volatility funds trailed their index."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "US shares earned far more than Treasury bills over 62 years, but the calmest ones kept up with the market and the wildest fell far behind. I tested where that gap comes from."
key_points:
  - "From 1963 to 2025 the calmest fifth of US shares kept up with the market with about four-fifths of its volatility, and the most volatile fifth returned about half as much a year as the market."
  - "Most of the gap between calm and volatile shares comes from the kind of company behind them: calm shares tend to be profitable companies that invest with caution. Once that is counted, what is left could simply be chance."
  - "The calm shares lost less in every large fall since 1963, but trailed the market in the 1990s and the ten years to 2025, and the US low-volatility funds earned less than SPY."
cover:
  image: /assets/images/articles/low-volatility-anomaly/cover.jpg
  alt: "Painting of a calm grey estuary under a high clouded sky, with fishermen wading in the shallows, a wooden jetty on the left and sailing boats lying still on the water on the right."
  credit: "Fishing Boats in a Calm, Jan van de Cappelle, 1651, public domain (Art Institute of Chicago, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jan_van_de_Cappelle_-_Fishing_Boats_in_a_Calm_-_1933.1068_-_Art_Institute_of_Chicago.jpg"
  position: "50% 60%"
  creator: "Jan van de Cappelle"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1963 to 2025, one dollar in the fifth of US shares with the wildest swings grew to about $31. In the fifth with the calmest returns it grew to about $760, more than the $600 of the market as a whole.

Do volatile shares earn more than calm ones? The textbook says that investors are paid for taking risk, and for shares as a whole that holds: over these 62 years the US market returned 10.8% a year and Treasury bills 4.4%. Between the calmest and the wildest shares it went the other way. The calmest fifth kept up with the market with less risk, and the most volatile fifth returned about half as much a year.

Theory only promises a reward for the risk that can't be spread away, and much of what makes a single share swing disappears in a portfolio. But the most volatile shares also moved most with the market, and for that they should have been paid. This matters for anyone who measures a manager against the market, because a portfolio that only avoids the wildest shares looks skilled without doing anything clever. Most of the gap between calm and volatile shares comes from the kind of company behind them, and the funds that sell the idea earned less than their index. I use Kenneth French's US portfolios sorted on volatility, July 1963 to December 2025, and five low-volatility funds from 2012 to 2025.

## Calm Shares Kept Up With the Market at Less Risk

Doubts about whether risk is rewarded are older than the name of this anomaly. Robert Haugen and James Heins looked at a large number of shares over long periods in [Risk and the Rate of Return on Financial Assets: Some Old Wine in New Bottles](https://doi.org/10.2307/2330270){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1975) and found "little support for the notion that risk premiums have, in fact, manifested themselves in realized rates of return". David Blitz and Pim van Vliet gave the effect its modern form in [The Volatility Effect](https://doi.org/10.3905/jpm.2007.698039){:target="_blank"} (Journal of Portfolio Management, 2007), with global shares from 1986 to 2006.

Volatility measures how much a return swings up and down, here as a percentage per year. Every month French sorts all US shares into five groups by how much their price swung over the three months before, and holds each group for the next month. The calm shares did not pay for their calm with a lower return:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares in five value-weighted groups by the variance of their daily returns over the 60 days before
names = ["Lowest fifth", "Second", "Middle", "Fourth", "Highest fifth"]
fifths = toolkit.performance.get_fama_and_french_portfolios("variance_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market and one-month Treasury bills from French's daily factors, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
bills = factors["RF"]
market = factors["Mkt-RF"] + bills

# compound return per year, volatility per year and Sharpe ratio of each fifth and the market
groups = fifths.assign(Market=market)
return_per_year = (1 + groups).prod() ** (12 / len(groups)) - 1
volatility = groups.std() * np.sqrt(12)
sharpe_ratio = groups.sub(bills, axis=0).mean() * 12 / volatility

# beta and alpha per year of each fifth against the CAPM
capm = {name: sm.OLS(fifths[name] - bills, sm.add_constant(factors["Mkt-RF"])).fit().params for name in names}
beta = pd.Series({name: fit["Mkt-RF"] for name, fit in capm.items()})
alpha = pd.Series({name: fit["const"] * 12 for name, fit in capm.items()})

# the same groups with equal weights
equal = toolkit.performance.get_fama_and_french_portfolios("variance_5", period="monthly", weighting="equal").loc["1963-07":"2025-12"]
equal.columns = names
equal_return_per_year = (1 + equal).prod() ** (12 / len(equal)) - 1
```
{% endcapture %}
{% include ft-chart.html id="lv-fifths" src="/assets/data/article-charts.json" label="Compound return per year, volatility and Sharpe ratio of five groups of US shares sorted on volatility and of the market, July 1963 to December 2025" code=code_fifths mcp="Using Kenneth French's five US portfolios formed on variance (value-weighted, monthly), what were the compound return per year and the annualized volatility of each fifth, from the least to the most volatile, between July 1963 and December 2025?" %}

**The calmest fifth returned 11.2% a year, a little more than the market, with about four-fifths of its volatility.** The most volatile fifth swung almost twice as much as the market and returned 5.6% a year, about half the market's return. The drop is all at that end, as the three fifths in between did not return less than the calmest. So for each unit of risk the calm shares earned the most and the wild ones by far the least.

The CAPM, the standard model of risk and return, says a share should earn more the more it moves with the market. The most volatile fifth moved more than one and a half times as much as the market, so by that model it should have earned the most. It earned the least. [The CAPM test on industries](/articles/capm-beta-test) also found that taking more of this risk paid far less than the model says.

## In Every Large Fall the Calm Shares Lost Less

A calm share should lose less when the market falls, and the question is whether it gave up the gains when the market rose. Over six decades the calm shares grew money a little faster than the market, and the large falls show where that came from:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares in five value-weighted groups by the variance of their daily returns over the 60 days before
names = ["Lowest fifth", "Second", "Middle", "Fourth", "Highest fifth"]
fifths = toolkit.performance.get_fama_and_french_portfolios("variance_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market and one-month Treasury bills from French's daily factors, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
bills = factors["RF"]
market = factors["Mkt-RF"] + bills

# value of one dollar from the end of June 1963, with all returns reinvested
picked = pd.DataFrame({"Lowest fifth": fifths["Lowest fifth"], "Market": market, "Highest fifth": fifths["Highest fifth"]})
value_of_one_dollar = (1 + picked).cumprod()
deepest_fall = (value_of_one_dollar / value_of_one_dollar.cummax() - 1).min()

# the return of each over six falls of the market, from its month-end high to its month-end low
falls = {
    "1973-74": ("1973-01", "1974-09"),
    "1987": ("1987-09", "1987-11"),
    "2000-02": ("2000-04", "2002-09"),
    "2007-09": ("2007-11", "2009-02"),
    "2020": ("2020-02", "2020-03"),
    "2022": ("2022-01", "2022-09"),
}
returns_in_falls = pd.DataFrame({name: (1 + picked.loc[start:end]).prod() - 1 for name, (start, end) in falls.items()}).T

# the average month when the market did worse than Treasury bills, and when it did better
market_behind_bills = market < bills
months_down = picked[market_behind_bills].mean()
months_up = picked[~market_behind_bills].mean()
```
{% endcapture %}
{% include ft-chart.html id="lv-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the calmest and the most volatile fifth of US shares and in the market, 1963 to 2025, and their return over six market falls" code=code_growth mcp="Using Kenneth French's five US portfolios formed on variance (value-weighted, monthly), what was one dollar in the lowest and in the highest fifth worth at the end of December 2025 when it was put in at the end of June 1963, and what was the maximum drawdown of each?" %}

**When the dot-com bubble burst, from 2000 to 2002, the calmest fifth lost less than a tenth of its value, the market almost half and the most volatile fifth more than four-fifths.** The calm shares lost less than the market in all six falls since 1963, from the oil crisis of 1973 to the rate rises of 2022.

They did give up part of the gains. In the average month in which the market rose, the calmest fifth rose about four-fifths as much, and in a falling month it fell only about three-fifths as much. Over six decades the two roughly cancelled out, and the calm shares ended slightly ahead of the market. A low-volatility portfolio needs the falls in order to keep up, because it trails when the market rises.

## Profitable, Cautious Companies Explain Most of the Gap

Andrew Ang, Robert Hodrick, Yuhang Xing and Xiaoyan Zhang showed in [The Cross-Section of Volatility and Expected Returns](https://doi.org/10.1111/j.1540-6261.2006.00836.x){:target="_blank"} (Journal of Finance, 2006) that shares with high volatility have "abysmally low average returns", and that the size of a company, its valuation and its recent price trend could not explain this. Eugene Fama and Kenneth French later added two more traits: profitability, which favours companies with high operating profits, and investment, which favours companies that grow their assets slowly. Alpha is the part of a return that such traits do not explain. The more of these traits a model takes into account, the less of the gap between calm and volatile shares it leaves unexplained:

{% capture code_alpha %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares in five value-weighted groups by the variance of their daily returns over the 60 days before
names = ["Lowest fifth", "Second", "Middle", "Fourth", "Highest fifth"]
fifths = toolkit.performance.get_fama_and_french_portfolios("variance_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market, the other factors, momentum and one-month Treasury bills from French's daily files, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM", "RF"]).loc["1963-07-01":"2025-12-31"])
bills = factors["RF"]
market = factors["Mkt-RF"] + bills

# the calmest fifth minus the most volatile fifth, regressed on the factors of each model
spread = fifths["Lowest fifth"] - fifths["Highest fifth"]
models = {
    "CAPM": ["Mkt-RF"],
    "Three factors": ["Mkt-RF", "SMB", "HML"],
    "Three factors and momentum": ["Mkt-RF", "SMB", "HML", "MOM"],
    "Five factors": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
    "Five factors and momentum": ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"],
}
alphas = {}
for name, columns in models.items():
    fit = sm.OLS(spread, sm.add_constant(factors[columns])).fit()
    alphas[name] = {"alpha per year": fit.params["const"] * 12, "t-value": fit.tvalues["const"], "R-squared": fit.rsquared}
alphas = pd.DataFrame(alphas).T

# how much of the spread's average return each factor of the five-factor model accounts for
five = sm.OLS(spread, sm.add_constant(factors[models["Five factors"]])).fit()
parts = {column: five.params[column] * factors[column].mean() * 12 for column in models["Five factors"]}
parts["Alpha"] = five.params["const"] * 12
```
{% endcapture %}
{% include ft-chart.html id="lv-alpha" src="/assets/data/article-charts.json" label="Alpha per year of the calmest minus the most volatile fifth of US shares against five factor models, with its 95 percent interval, July 1963 to December 2025" code=code_alpha mcp="Using Kenneth French's five US portfolios formed on variance (value-weighted, monthly), what were the alpha per year and the factor loadings of the lowest minus the highest fifth against the CAPM and against the Fama and French five-factor model between July 1963 and December 2025?" %}

**Owning the calm shares and betting against the volatile ones earned about 8 percentage points a year that the CAPM can't explain. Once profitability and investment are counted, about 1 point is left, which could simply be chance.** Calm shares behave like profitable companies that invest with caution, and volatile shares like the opposite.

Fama and French wrote this up in [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016): positive exposures to the two new factors "capture the high average returns associated with ... low stock return volatility". In other words, a low-volatility portfolio is to a large extent what investors call a 'quality' portfolio, full of profitable companies that invest with caution.

## The Gap Outlived Its Publication, With Long Dry Spells

Many patterns in returns shrank once they were in print, as [the size effect did after 1981](/articles/small-cap-effect). So I checked whether the calm shares stayed ahead after the papers came out, ten years at a time:

{% capture code_rolling %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares in five value-weighted groups by the variance of their daily returns over the 60 days before
names = ["Lowest fifth", "Second", "Middle", "Fourth", "Highest fifth"]
fifths = toolkit.performance.get_fama_and_french_portfolios("variance_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market and one-month Treasury bills from French's daily factors, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
bills = factors["RF"]
market = factors["Mkt-RF"] + bills


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# compound return per year over the 120 months to each month, the calmest fifth minus the market and minus the most volatile fifth
ten_years = lambda returns: (1 + returns).rolling(120).apply(np.prod, raw=True) ** (12 / 120) - 1
gaps = pd.DataFrame({
    "Against the market": ten_years(fifths["Lowest fifth"]) - ten_years(market),
    "Against the highest fifth": ten_years(fifths["Lowest fifth"]) - ten_years(fifths["Highest fifth"]),
})
gaps = gaps[gaps.index.month == 12].dropna()

# three periods: before Haugen and Heins (1975), up to Ang et al. and Blitz and van Vliet, and after
periods = {}
for start, end in [("1963-07", "1975-12"), ("1976-01", "2006-12"), ("2007-01", "2025-12")]:
    periods[f"{start} to {end}"] = {
        "Lowest fifth": per_year(fifths["Lowest fifth"].loc[start:end]),
        "Market": per_year(market.loc[start:end]),
        "Highest fifth": per_year(fifths["Highest fifth"].loc[start:end]),
    }
periods = pd.DataFrame(periods).T

# the last calendar years
last_years = pd.DataFrame({"Lowest fifth": fifths["Lowest fifth"], "Market": market, "Highest fifth": fifths["Highest fifth"]}).loc["2023":"2025"]
last_years = (1 + last_years).groupby(last_years.index.year).prod() - 1
```
{% endcapture %}
{% include ft-chart.html id="lv-rolling" src="/assets/data/article-charts.json" label="Ten-year compound return gap of the calmest fifth of US shares against the market and against the most volatile fifth, 1973 to 2025" code=code_rolling mcp="Using Kenneth French's five US portfolios formed on variance (value-weighted, monthly), what was the compound return per year of the lowest and the highest fifth from 1976 to 2006, from 2007 to 2025 and from 2016 to 2025, next to that of the US market?" %}

**From 2007 to 2025, after the main papers had been published, the calmest fifth still returned a little more than the market and far more than the most volatile fifth.** Looking at every ten-year stretch since 1963, it was ahead of the market about three times in four.

The exceptions were long. In the ten years to 1999, the decade of the dot-com boom, it trailed the market by almost 3 percentage points a year, so an investor in calm shares ended the 1990s well behind. The ten years to 2025 were weak as well, with the calmest fifth slightly behind the market. That is because the most volatile shares jumped by almost 80% in 2023 and kept rising in 2024 and 2025. One weak decade doesn't undo the 62 years, but it shows how quickly the gap can close.

## Low-Volatility Funds Were Calmer but Earned Less

A fund is not the same as French's sorted group. From 2012 to 2025 French's calmest fifth returned just a little less than the market, and the funds that sell the idea did worse. With dividends counted and after their fees, they fell further behind the index fund of the market they pick from:

{% capture code_funds %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

funds = {"USMV": "SPY", "SPLV": "SPY", "ACWV": "ACWI", "EFAV": "EFA", "EEMV": "EEM"}

toolkit = Toolkit(list(funds) + ["SPY", "ACWI", "EFA", "EEM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-12-01", end_date="2025-12-31", benchmark_ticker=None)

# monthly returns from prices adjusted for dividends, January 2012 to December 2025
prices = toolkit.get_historical_data(period="monthly")
returns = prices["Return"].loc["2012-01":"2025-12"]

# compound return and volatility per year of each fund and its parent index fund
return_per_year = (1 + returns).prod() ** (12 / len(returns)) - 1
volatility = returns.std() * np.sqrt(12)
comparison = pd.DataFrame({
    "Fund return": [return_per_year[fund] for fund in funds],
    "Parent return": [return_per_year[parent] for parent in funds.values()],
    "Fund volatility": [volatility[fund] for fund in funds],
    "Parent volatility": [volatility[parent] for parent in funds.values()],
}, index=list(funds))

# Sharpe ratio: the average return above one-month Treasury bills per year over the volatility
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["2012-01-01":"2025-12-31"]
bills = (1 + factors["RF"]).groupby(factors.index.asfreq("M")).prod() - 1
sharpe_ratio = returns.sub(bills, axis=0).mean() * 12 / volatility
```
{% endcapture %}
{% include ft-chart.html id="lv-funds" src="/assets/data/article-charts.json" label="Compound return, volatility and Sharpe ratio of five low-volatility funds and their parent index funds, 2012 to 2025" code=code_funds mcp="What were the compound annual growth rate and the annualized volatility of the monthly returns of USMV, SPLV, ACWV, EFAV and EEMV next to SPY, ACWI, EFA and EEM from the end of December 2011 to the end of December 2025?" %}

**From 2012 to 2025 the iShares minimum volatility fund USMV returned 11.5% a year against 14.9% for the S&P 500 fund SPY.** All five funds were calmer than their index fund, and all five earned less. For the worldwide fund and the two that invest outside the US, the lower risk and the lower return roughly cancelled out. The two US funds gave up more return than the lower risk was worth.

The gap between the calmest and the most volatile fifth looks larger in money than it is, and I checked two things. First, about two-thirds of the gap in yearly return is the [volatility drag](/articles/volatility-drag-leveraged-etf), the way large swings eat into compounded returns. On the simple average of monthly returns the calm shares were only slightly ahead, a difference that could be chance. The stronger finding is that the most volatile shares earned no more than the calm ones while carrying far more market risk.

The second check is the weighting. The most volatile fifth holds many more companies, and smaller ones, but with every share given the same weight the gap was about the same, so it is not about a few large companies. Those small, volatile shares are costly to sell short, however (borrowing them to sell, in the hope of buying them back cheaper), so a portfolio betting on the gap could have collected only part of it.

## What This Means for a Low-Volatility Mandate

Over 62 years of US shares, the calmest fifth matched the market with less risk and the most volatile fifth returned about half as much a year. Shares as a whole still earned far more than Treasury bills, so risk was paid, but picking the wildest shares was a poor way to collect it. Most of the pattern comes from leaning towards profitable companies that invest with caution, and the US funds that package it earned less than SPY from 2012 to 2025.

As a risk tool, low volatility worked: the calm shares lost less in each of the six large falls since 1963. Next to that, a lower volatility at the same long-run return lets a fund hold more in shares for the same amount of risk. As a source of alpha it is weaker than the CAPM suggests. A low-volatility mandate, an instruction to a manager to buy calm shares, should be measured against a benchmark with the same market risk and the same lean towards profitable, cautious companies. An investor who already leans towards quality partly makes the same bet twice. Malcolm Baker, Brendan Bradley and Jeffrey Wurgler argue that managers measured against an index have little reason to buy calm shares, which is one reason the gap could last.

The series to watch is the ten-year return of the calmest fifth against the market. At the end of 2025 it was slightly negative, and the 1990s show that it can stay below zero for a full decade.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly returns of the [portfolios formed on variance](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_VAR.html){:target="_blank"} from July 1963 to December 2025, and the daily Fama/French five factors, the momentum factor and the one-month Treasury bill. Fund prices of USMV, SPLV, ACWV, EFAV, EEMV, SPY, ACWI, EFA and EEM from FinancialModelingPrep, December 2011 to December 2025.

**How the series is built:** French sorts all shares on the NYSE, AMEX and NASDAQ at the end of each month on the variance of their daily returns over the 60 trading days before, with at least 20 returns, using NYSE breakpoints, into five groups. Each group is value-weighted, with dividends, and held for the next month. The market is the value-weighted return of all those shares. The funds are measured by their month-end prices adjusted for dividends, after their own fees.

**What I did to it:** I compounded the daily factors into months and used the monthly returns of the five groups as published. Return per year is compounded; volatility is the standard deviation of monthly returns times the square root of twelve; the Sharpe ratio is the average return above Treasury bills per year over the volatility. Alphas are intercepts of least-squares regressions of monthly returns, times twelve. Where the text says that a result could simply be chance, its t-value is below 2; the t-values are in the chart's note. The six market falls run from the market's month-end high to its month-end low.

**Limits:** the groups are sorted on the past 60 days, not on the measures some funds use, such as a year of returns or the volatility of the whole portfolio. No costs or taxes are taken off the French portfolios, which change every month, and the most volatile group would be costly to sell short. The fund comparison covers 14 years and only one or two funds per market. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which downloads French's files and the fund prices and runs the [factor models](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the same data. The CAPM side of this anomaly is in [the test of beta on US industries](/articles/capm-beta-test), and how volatility comes in runs is in [volatility clustering and GARCH](/articles/volatility-clustering-garch).

**Further reading:** Malcolm Baker, Brendan Bradley and Jeffrey Wurgler, [Benchmarks as Limits to Arbitrage: Understanding the Low-Volatility Anomaly](https://doi.org/10.2469/faj.v67.n1.4){:target="_blank"} (Financial Analysts Journal, 2011). Andrea Frazzini and Lasse Pedersen, [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (Journal of Financial Economics, 2014). Eugene Fama and Kenneth French, [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016).

{% include ft-charts-script.html %}
