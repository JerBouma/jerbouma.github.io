---
title: "The Low-Volatility Anomaly, Tested Since 1963"
seo_title: "Low-Volatility Anomaly: Calm US Shares Against Volatile Ones"
date: 2027-05-20 15:00:00 +0200
last_modified_at: 2027-05-20
permalink: /articles/low-volatility-anomaly
excerpt: "From July 1963 to December 2025 the calmest fifth of US shares turned one dollar into $761 and the most volatile fifth into $30.65. The market made $602, with more volatility than the calm fifth."
description: "The low-volatility anomaly tested on US shares from 1963 to 2025: the calmest fifth returned 11.2% a year, the most volatile 5.6%, and the market 10.8%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shares have paid far more than Treasury bills for their risk. Between shares it worked differently: over 62 years the calmest ones kept up with the US market and the wildest fell far behind. I tested where that gap comes from."
key_points:
  - "From July 1963 to December 2025 the fifth of US shares with the lowest volatility returned 11.2% a year with a volatility of 12.1%. The market returned 10.8% with 15.3%, and the most volatile fifth 5.6% with 28.0%."
  - "Against the CAPM the calmest fifth minus the most volatile one earned 8.3 percentage points a year. With Fama and French's profitability and investment factors added that falls to 1.0 point, which could simply be chance."
  - "The recent years were weaker: over the ten years to 2025 the calmest fifth was 0.3 points a year behind the market, and the low-volatility fund USMV returned 11.5% a year against 14.9% for SPY from 2012 to 2025, after fees."
cover:
  image: /assets/images/articles/low-volatility-anomaly/cover.jpg
  alt: "Painting of a calm grey estuary under a high clouded sky, with fishermen wading in the shallows, a wooden jetty on the left and sailing boats lying still on the water on the right."
  credit: "Fishing Boats in a Calm, Jan van de Cappelle, 1651, public domain (Art Institute of Chicago, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jan_van_de_Cappelle_-_Fishing_Boats_in_a_Calm_-_1933.1068_-_Art_Institute_of_Chicago.jpg"
  position: "50% 60%"
  creator: "Jan van de Cappelle"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From July 1963 to December 2025, one dollar in the fifth of US shares with the most volatile returns grew to $30.65. In the fifth with the calmest returns it grew to $761, more than the $602 of the market as a whole.

Do volatile shares earn more than calm ones? The textbook says that investors are paid for the risk they can't spread away, and for shares as a whole that holds: the US market returned 10.8% a year over these 62 years and Treasury bills 4.4%. Between shares, the most volatile ones earned the least. The calmest fifth returned 11.2% a year with about four-fifths of the market's volatility, and the most volatile fifth 5.6%.

Much of what makes a single share volatile disappears in a spread portfolio, so theory doesn't promise a reward for it. But the most volatile fifth also had the highest market risk, and for that it should have been paid. This matters for anyone who sets a return assumption by risk or measures a manager against the market, because a portfolio that only avoids the wildest shares looks skilled without doing anything clever. Most of the gap comes from the kind of company a calm share belongs to. I use Kenneth French's US portfolios sorted on volatility, July 1963 to December 2025, and five low-volatility funds from 2012 to 2025.

## The Calmest Fifth Kept Up With the Market at Four-Fifths of Its Volatility

The doubt is older than the anomaly's name. Robert Haugen and James Heins looked at a large number of shares over long periods in [Risk and the Rate of Return on Financial Assets: Some Old Wine in New Bottles](https://doi.org/10.2307/2330270){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1975) and found "little support for the notion that risk premiums have, in fact, manifested themselves in realized rates of return". David Blitz and Pim van Vliet gave the effect its modern form in [The Volatility Effect](https://doi.org/10.3905/jpm.2007.698039){:target="_blank"} (Journal of Portfolio Management, 2007): the least volatile tenth of global shares had an alpha 12 percentage points a year above the most volatile tenth from 1986 to 2006.

French sorts all US shares at the end of every month on the variance of their daily returns over the 60 trading days before, and holds five value-weighted groups through the next month. The return of each group, its volatility and its Sharpe ratio, the return above Treasury bills for each unit of volatility:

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
equal_return_per_year = (1 + equal).prod() ** (12 / len(equal)) - 1
```
{% endcapture %}
{% include ft-chart.html id="lv-fifths" src="/assets/data/article-charts.json" label="Compound return per year, volatility and Sharpe ratio of five groups of US shares sorted on volatility and of the market, July 1963 to December 2025" code=code_fifths mcp="Using Kenneth French's five US portfolios formed on variance (value-weighted, monthly), what were the compound return per year and the annualized volatility of each fifth, from the least to the most volatile, between July 1963 and December 2025?" %}

**The calmest fifth returned 11.2% a year against the market's 10.8%, with a volatility of 12.1% against 15.3%.** Its Sharpe ratio was 0.58 against 0.46 for the market and 0.18 for the most volatile fifth. So its advantage is mainly the lower risk, because the return was close to that of the market.

From the calmest group to the fourth the return did go up a little with the volatility, to 12.5% a year, and then it dropped by more than half in the last one. The CAPM would have expected the opposite of that last step. Against it the calmest fifth had a beta of 0.70 and an alpha of about 2 percentage points a year, and the most volatile fifth a beta of 1.60 and an alpha of -6.3 points. [The CAPM test on industries](/articles/capm-beta-test) found a line for beta that is also far flatter than the model says.

## In Six Market Falls the Calm Fifth Lost Less Every Time

A calm share should lose less when the market falls, and the question is whether it also gave up the gains when the market rose. The value of one dollar in the calmest fifth, the market and the most volatile fifth, and in the second tab the return of each over six large falls of the US market:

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

**From April 2000 to September 2002 the calmest fifth lost 7.7%, the market 44.5% and the most volatile fifth 82.3%.** It lost less than the market in all six falls, from 42.3% against 46.1% in 1973 and 1974 to 12.7% against 24.9% in 2022. Its deepest fall from an earlier high over the whole period was 42.3%, against 50.1% for the market and 88.0% for the most volatile fifth.

It did give up part of the gains. In the 450 months in which the market beat Treasury bills, the calmest fifth rose 2.9% on average and the market 3.7%. In the 300 other months it fell 2.0% against 3.2%. Losing about 60% of the market's fall and gaining about 80% of its rise is what kept it level over six decades. A low-volatility portfolio needs those falls to keep up, because it gives up part of the rise.

## Profitable, Cautious Companies Explain Most of the Gap

Andrew Ang, Robert Hodrick, Yuhang Xing and Xiaoyan Zhang showed in [The Cross-Section of Volatility and Expected Returns](https://doi.org/10.1111/j.1540-6261.2006.00836.x){:target="_blank"} (Journal of Finance, 2006) that shares with high volatility have "abysmally low average returns", which size, value and momentum could not explain. Eugene Fama and Kenneth French came back to it with two more factors: profitability, which buys companies with high operating profits and sells those with low, and investment, which buys companies that grow their assets slowly and sells those that grow them fast. The alpha of a portfolio that holds the calmest fifth and sells the most volatile one, the return that its exposures don't explain, against five factor models:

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

**Against the CAPM the calmest minus the most volatile fifth earned 8.3 percentage points a year, and against the five-factor model 1.0 point.** The first is too large to be chance and the second could simply be chance. Size and value bring it to 5.8 points. With momentum added it is 3.3, and from there on chance can't be ruled out. Profitability and investment do most of the rest: calm shares behave like profitable companies that invest with caution, and volatile shares like the opposite.

Fama and French wrote this up in [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016): positive exposures to the two new factors "capture the high average returns associated with ... low stock return volatility". In this data the spread's loadings on profitability and investment account for 2.9 and 1.9 percentage points a year. In other words, a low-volatility portfolio is to a large extent a quality portfolio.

## The Gap Outlived Its Publication, Until the Decade to 2025

Many patterns in returns shrank once they were in print, as [the size effect did after 1981](/articles/small-cap-effect). This is the sensitivity check: the same comparison over the ten years to each year-end, the calmest fifth against the market and against the most volatile fifth:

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

**From 2007 to 2025, after Ang and his co-authors and Blitz and van Vliet had published, the calmest fifth returned 11.4% a year, the market 10.9% and the most volatile fifth 6.9%.** Its Sharpe ratio was 0.81 against 0.64 for the market. From 1976 to 2006 the returns were 13.5%, 13.0% and 7.5%. Before Haugen and Heins, from July 1963 to 1975, the calmest fifth only matched the market (5.4% against 5.2%), and the most volatile fifth lost 0.7% a year.

Over ten years at a time, the calmest fifth was ahead of the market in 40 of the 53 windows and ahead of the most volatile fifth in 49. The ten years to 1999 were the worst, when it trailed the market by 2.9 points a year and the most volatile fifth by 3.6. An investor in the calmest fifth would have ended the 1990s well behind the market.

The ten years to 2025 were weak as well. The calmest fifth trailed the market by 0.3 points a year and was only 0.1 point ahead of the most volatile fifth, down from 11.3 points in the ten years to 2022. Three years did that: the most volatile fifth returned 79% in 2023 and 36% in both 2024 and 2025, while the calmest fifth stayed behind the market in each of them. One decade doesn't undo the 62 years, but it does show how quickly the gap can close.

## All Five Low-Volatility Funds Trailed Their Index

The first trap is to assume a fund delivers the sorted portfolio. From 2012 to 2025 French's calmest fifth returned 14.4% a year, just behind the market's 14.9%. The funds that sell the idea fell further behind. Five low-volatility funds next to the index fund of the market they pick from, with dividends and after their fees:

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

**From 2012 to 2025 the iShares minimum volatility fund USMV returned 11.5% a year against 14.9% for the S&P 500 fund SPY, and Invesco's SPLV 10.0%.** All five funds had a lower volatility than their parent, by 2.2 to 4.3 percentage points, and all five had a lower return. Outside the US the two roughly cancelled out: the Sharpe ratios of the world, developed ex US and emerging funds were within about 0.02 of their parent's. In the US the funds gave up more return than the lower risk was worth, and both had a lower Sharpe ratio than SPY.

The second trap is the average. The calmest fifth's average monthly return times twelve was 11.4% and the most volatile fifth's 9.5%, a gap of 1.9 points that could simply be chance. Compounded, the gap is 5.6 points, and the difference is the [volatility drag](/articles/volatility-drag-leveraged-etf) of a portfolio that swings 28% a year. So about two-thirds of the gap in the growth of money is what volatility does to compounding. The stronger finding is that the most volatile shares earned no more than the calm ones while they carried more than twice the market risk.

The third trap is the weighting. French's groups use breakpoints from NYSE shares, so the most volatile fifth held 1,523 companies at the end of 2025 against 381 in the calmest, many of them small. With equal weights the gap is about the same, 13.3% a year against 7.7%, so it is not a matter of a few large companies. It does mean that the losing side is hard to sell short in practice, which limits how much of the 5.6 points a long-short portfolio could have collected.

## What This Means for a Low-Volatility Mandate

Over 62 years of US shares, the calmest fifth matched the market with about four-fifths of its volatility, and the most volatile fifth trailed the calmest by 5.6 percentage points a year. This doesn't mean that risk goes unpaid, because shares as a whole earned far more than Treasury bills. It means that picking the wildest shares was a poor way to earn more. The five-factor model leaves 1.0 point of alpha, so most of the pattern is a tilt towards profitable companies that invest with caution, and the US funds that package it returned 3.4 and 4.9 points a year less than SPY from 2012 to 2025.

As a risk tool, low volatility worked: it lost less in each of the six large falls since 1963. Next to that, a lower volatility at the same long-run return lets a fund hold more equities for the same risk budget. As a source of alpha it is weaker than a CAPM regression says. A low-volatility mandate should be measured against a benchmark with the same beta and the same exposure to profitability and investment, and a portfolio that already holds a quality tilt partly holds this one twice. Malcolm Baker, Brendan Bradley and Jeffrey Wurgler argue that benchmarked managers have little reason to buy calm shares, which is one reason the gap could last.

The series to watch are the ten-year return of the calmest fifth against the market, the alpha of the low-minus-high spread against the five-factor model, and the gap between a fund and the sorted portfolio it follows. The first stood at -0.3 points a year at the end of 2025. The ten years to 1999 show how much further it can go: the calmest fifth then trailed by 2.9 points a year for a full decade.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly returns of the [portfolios formed on variance](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_VAR.html){:target="_blank"} from July 1963 to December 2025, and the daily Fama/French five factors, the momentum factor and the one-month Treasury bill. Fund prices of USMV, SPLV, ACWV, EFAV, EEMV, SPY, ACWI, EFA and EEM from FinancialModelingPrep, December 2011 to December 2025.

**How the series is built:** French sorts all shares on the NYSE, AMEX and NASDAQ at the end of each month on the variance of their daily returns over the 60 trading days before, with at least 20 returns, using NYSE breakpoints, into five groups. Each group is value-weighted, with dividends, and held for the next month. The market is the value-weighted return of all those shares. The funds are measured by their month-end prices adjusted for dividends, after their own fees.

**What I did to it:** I compounded the daily factors into months and used the monthly returns of the five groups as published. Return per year is compounded; volatility is the standard deviation of monthly returns times the square root of twelve; the Sharpe ratio is the average return above Treasury bills per year over the volatility. Alphas are intercepts of least-squares regressions of monthly returns, times twelve. Where the text says that a result could simply be chance, its t-value is below 2; the t-values are in the chart's note. The six market falls run from the market's month-end high to its month-end low.

**Limits:** the groups are sorted on the past 60 days, not on the measures some funds use, such as a year of returns or the volatility of the whole portfolio. No costs or taxes are taken off the French portfolios, which change every month, and the most volatile group would be costly to sell short. The fund comparison covers 14 years and only one or two funds per market. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which downloads French's files and the fund prices and runs the [factor models](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the same data. The CAPM side of this anomaly is in [the test of beta on US industries](/articles/capm-beta-test), and how volatility comes in runs is in [volatility clustering and GARCH](/articles/volatility-clustering-garch).

**Further reading:** Malcolm Baker, Brendan Bradley and Jeffrey Wurgler, [Benchmarks as Limits to Arbitrage: Understanding the Low-Volatility Anomaly](https://doi.org/10.2469/faj.v67.n1.4){:target="_blank"} (Financial Analysts Journal, 2011). Andrea Frazzini and Lasse Pedersen, [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (Journal of Financial Economics, 2014). Eugene Fama and Kenneth French, [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016).

{% include ft-charts-script.html %}
