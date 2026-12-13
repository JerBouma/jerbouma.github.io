---
title: "Do High-Beta Stocks Earn More? The CAPM Tested"
seo_title: "CAPM Beta Test: Do High-Beta Stocks Earn Higher Returns?"
date: 2026-12-24 15:00:00 +0100
last_modified_at: 2026-12-24
permalink: /articles/capm-beta-test
excerpt: "Between 1932 and 2025 the fifth of US industries with the highest beta returned 10.8% a year above Treasury bills and the fifth with the lowest 9.8%. The CAPM put them 5.4 percentage points apart."
description: "A CAPM beta test on 94 years of US industries: high beta earned 10.8% a year above Treasury bills and low beta 9.8%, where the model puts them 5.4 points apart."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "William Sharpe's capital asset pricing model says that a share earns more only when it moves more with the market. It is used to set the cost of equity of companies and to measure the alpha of fund managers."
key_points:
  - "Between 1932 and 2025 the fifth of US industries with the highest beta returned 10.8% a year above Treasury bills and the fifth with the lowest 9.8%, a difference of 1.0 percentage point where the CAPM gives 5.4."
  - "Beta did measure risk, with an average loss of 5.2% for the highest-beta group and 2.5% for the lowest in the 441 months in which the market fell."
  - "The result depends on the period, because beta earned 6.9 percentage points a year per unit between 1932 and 1964, while between July 1963 and December 2025 the highest group returned 7.8% a year against 8.0% for the lowest."
cover:
  image: /assets/images/articles/capm-beta-test/cover.jpg
  alt: "Black-and-white photograph of the floor of the New York Stock Exchange in 1963, with a broker in a dark suit holding a slip of paper in the air in front of a trading post, surrounded by other brokers."
  credit: "Stock brokers on the floor of the New York Stock Exchange, Thomas J. O'Halloran, 26 September 1963, no known copyright restrictions (Library of Congress, U.S. News & World Report collection)"
  link: "https://commons.wikimedia.org/wiki/File:NY_stock_exchange_traders_floor_LC-U9-10548-6.jpg"
  position: "50% 35%"
  creator: "Thomas J. O'Halloran"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between January 1932 and December 2025 the fifth of US industries with the highest beta returned 10.8% a year above Treasury bills. The fifth with the lowest beta returned 9.8%, with a beta of 0.77 against 1.36 for the highest.

Do high-beta stocks earn more? In theory they do, because investors want a higher return for a higher risk, and the capital asset pricing model (CAPM) says how much more. For these two groups that is 5.4 percentage points a year. In the data it was 1.0 point, a difference that could simply be chance. Most estimates of a company's cost of equity and most measurements of a fund manager's alpha use the CAPM, and both are off in a known direction when the reward for beta is smaller than the model assumes.

The US stock market as a whole did reward risk, with a return of 9.1% a year above Treasury bills in those 94 years. What I test is whether the industries that move more with the market earn more than the industries that move less. For this I use the daily returns of Kenneth French's 49 US industry portfolios and of his market factor from July 1926 to December 2025, and his five factors from July 1963.

## The Model Put the Groups 5.4 Points Apart and the Data 1.0

The model comes from William Sharpe's [Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x){:target="_blank"}, published in the Journal of Finance in September 1964, and from an article by [John Lintner](https://doi.org/10.2307/1924119){:target="_blank"} in February 1965. Its measure of risk is beta, which is how far a share moves for every 1% the market moves. Any other risk can be diversified away, so in the model the market pays for beta only: the expected return of a share above the risk-free rate is its beta times that of the market.

To test this I sorted the industries at the end of every year on their beta over the five years before, put them into five groups and held each group through the next year. The return of each group next to what the CAPM gives for its beta, and in the second tab the beta before and after the sorting:

{% capture code_line %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's 49 industry portfolios (the value-weighted returns come first in the file) and factors, daily
industries = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "49_Industry_Portfolios_daily_CSV.zip")
industries = industries[~industries.index.duplicated(keep="first")].loc[:"2025-12-31"]
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# monthly returns above one-month Treasury bills
bills = monthly(factors["RF"])
market = monthly(factors["Mkt-RF"] + factors["RF"]) - bills
excess = monthly(industries).sub(bills, axis=0)

# every year: five groups of industries by their beta over the 60 months before, held for the calendar year
names = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
groups = pd.DataFrame(index=excess.loc["1932":"2025"].index, columns=names, dtype=float)
beta_before = pd.DataFrame(index=range(1932, 2026), columns=names, dtype=float)
for year in range(1932, 2026):
    past, held = excess.loc[f"{year - 5}-01":f"{year - 1}-12"], excess.loc[str(year)]
    past_market = market.loc[f"{year - 5}-01":f"{year - 1}-12"]
    betas = past.apply(lambda column: column.cov(past_market)) / past_market.var()
    betas = betas[(past.notna().sum() == 60) & held.notna().all()]
    group = pd.qcut(betas.rank(method="first"), 5, labels=names)
    for name in names:
        members = group[group == name].index
        groups.loc[str(year), name] = held[members].mean(axis=1).to_numpy()
        beta_before.loc[year, name] = betas[members].mean()
market = market.loc["1932":"2025"]

# the return per year of each group, its beta after the sorting and what the CAPM gives for that beta
premium = market.mean() * 12
table = pd.DataFrame({
    "Return": groups.mean() * 12,
    "Beta before": beta_before.mean(),
    "Beta after": [stats.linregress(market.to_numpy(), groups[name].to_numpy()).slope for name in names],
})
table["CAPM"] = table["Beta after"] * premium

# a line through the five groups: the return for one unit of beta and the return at a beta of zero
reward_for_beta, return_at_zero = np.polyfit(table["Beta after"], table["Return"], 1)
```
{% endcapture %}
{% include ft-chart.html id="cb-line" src="/assets/data/article-charts.json" label="Return per year above Treasury bills of five groups of US industries sorted on beta, next to the return the CAPM gives, 1932 to 2025" code=code_line mcp="What was the beta against the S&P 500 fund SPY of the US sector funds XLU, XLP, XLV, XLK and XLF over 1999 to 2025 as one period, and what was the compound growth rate per year of each?" %}

**The CAPM put the highest-beta group 5.4 percentage points a year above the lowest, and in the data the difference was 1.0 point.** A straight line through the five groups rises 2.5 points for one unit of beta, where the model says 9.1, the return of the market. At a beta of zero that line stands at 7.8% a year above Treasury bills, where the model says zero.

The second tab shows that the sorting itself worked. The betas moved towards one in the year after, from a range of 0.65 to 1.47 to a range of 0.77 to 1.36, but the order of the groups stayed the same.

## The Lowest-Beta Group Beat the Model by 2.7 Points a Year

The return a portfolio earns above what the CAPM gives for its beta is its alpha, and in the model it is zero for every portfolio. Fischer Black, Michael Jensen and Myron Scholes tested that in 1972 on shares of the New York Stock Exchange and found a positive alpha for low-beta portfolios and a negative one for high-beta portfolios. Eugene Fama and Kenneth French describe those early tests in [The Capital Asset Pricing Model: Theory and Evidence](https://doi.org/10.1257/0895330042162430){:target="_blank"} (2004). The lowest-beta industries stand out when it comes to the alpha of the five groups:

{% capture code_alpha %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's 49 industry portfolios (the value-weighted returns come first in the file) and factors, daily
industries = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "49_Industry_Portfolios_daily_CSV.zip")
industries = industries[~industries.index.duplicated(keep="first")].loc[:"2025-12-31"]
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# monthly returns above one-month Treasury bills
bills = monthly(factors["RF"])
market = monthly(factors["Mkt-RF"] + factors["RF"]) - bills
excess = monthly(industries).sub(bills, axis=0)

# every year: five groups of industries by their beta over the 60 months before, held for the calendar year
names = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
groups = pd.DataFrame(index=excess.loc["1932":"2025"].index, columns=names, dtype=float)
beta_before = pd.DataFrame(index=range(1932, 2026), columns=names, dtype=float)
for year in range(1932, 2026):
    past, held = excess.loc[f"{year - 5}-01":f"{year - 1}-12"], excess.loc[str(year)]
    past_market = market.loc[f"{year - 5}-01":f"{year - 1}-12"]
    betas = past.apply(lambda column: column.cov(past_market)) / past_market.var()
    betas = betas[(past.notna().sum() == 60) & held.notna().all()]
    group = pd.qcut(betas.rank(method="first"), 5, labels=names)
    for name in names:
        members = group[group == name].index
        groups.loc[str(year), name] = held[members].mean(axis=1).to_numpy()
        beta_before.loc[year, name] = betas[members].mean()
market = market.loc["1932":"2025"]

# the alpha: the part of the monthly return that the market does not explain, per year, with its 95% interval
def capm(returns, market_returns):
    fit = stats.linregress(market_returns.to_numpy(), returns.to_numpy())
    width = stats.t.ppf(0.975, len(returns) - 2) * fit.intercept_stderr
    return {
        "Beta": fit.slope,
        "Alpha": fit.intercept * 12,
        "Low": (fit.intercept - width) * 12,
        "High": (fit.intercept + width) * 12,
        "t-value": fit.intercept / fit.intercept_stderr,
    }


alphas = pd.DataFrame({name: capm(groups[name], market) for name in names}).T
lowest_minus_highest = capm(groups["Lowest beta"] - groups["Highest beta"], market)
```
{% endcapture %}
{% include ft-chart.html id="cb-alpha" src="/assets/data/article-charts.json" label="CAPM alpha per year of five groups of US industries sorted on beta, with its 95 percent interval, 1932 to 2025" code=code_alpha mcp="What expected return does the capital asset pricing model give for the US sector funds XLU, XLP, XLV, XLK and XLF over 1999 to 2025 as one period, with SPY as the benchmark, and what was the beta of each?" %}

**The lowest-beta group earned 2.7 percentage points a year more than the CAPM gives for its beta, and the highest-beta group 1.7 points less.** The first of those is too large to be chance, while the second could simply be chance. A portfolio that holds the lowest group and sells the highest had an alpha of 4.4 points a year, which is too large to be chance as well.

In terms of measuring performance, this means that a manager who only held the low-beta industries would have shown an alpha of 2.7 points a year against the CAPM for 94 years, without picking a single share.

## In Falling Months the Highest-Beta Group Lost Twice as Much

A flat line could mean that beta is a poor measure of risk, so that the groups did not differ much in the first place. The average month of each group when the market fell and when it rose, and in the second tab the tenth of months with the lowest return for the market:

{% capture code_months %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's 49 industry portfolios (the value-weighted returns come first in the file) and factors, daily
industries = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "49_Industry_Portfolios_daily_CSV.zip")
industries = industries[~industries.index.duplicated(keep="first")].loc[:"2025-12-31"]
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# monthly returns above one-month Treasury bills
bills = monthly(factors["RF"])
market = monthly(factors["Mkt-RF"] + factors["RF"]) - bills
excess = monthly(industries).sub(bills, axis=0)

# every year: five groups of industries by their beta over the 60 months before, held for the calendar year
names = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
groups = pd.DataFrame(index=excess.loc["1932":"2025"].index, columns=names, dtype=float)
beta_before = pd.DataFrame(index=range(1932, 2026), columns=names, dtype=float)
for year in range(1932, 2026):
    past, held = excess.loc[f"{year - 5}-01":f"{year - 1}-12"], excess.loc[str(year)]
    past_market = market.loc[f"{year - 5}-01":f"{year - 1}-12"]
    betas = past.apply(lambda column: column.cov(past_market)) / past_market.var()
    betas = betas[(past.notna().sum() == 60) & held.notna().all()]
    group = pd.qcut(betas.rank(method="first"), 5, labels=names)
    for name in names:
        members = group[group == name].index
        groups.loc[str(year), name] = held[members].mean(axis=1).to_numpy()
        beta_before.loc[year, name] = betas[members].mean()
market = market.loc["1932":"2025"]

# the average month of each group when the market fell, when it rose and in the worst tenth of its months
fell, rose = market < 0, market >= 0
worst_tenth = market <= market.quantile(0.1)
months = pd.DataFrame({
    "Market fell": groups[fell].mean(),
    "Market rose": groups[rose].mean(),
    "Worst tenth of months": groups[worst_tenth].mean(),
})
months.loc["Market"] = [market[fell].mean(), market[rose].mean(), market[worst_tenth].mean()]
```
{% endcapture %}
{% include ft-chart.html id="cb-months" src="/assets/data/article-charts.json" label="Average monthly return of five groups of US industries sorted on beta in the months in which the market fell and rose, 1932 to 2025" code=code_months mcp="What were the bull and bear betas of the US sector funds XLU, XLP, XLV, XLK and XLF against SPY over 1999 to 2025 as one period?" %}

**In the 441 months in which the market fell, the highest-beta group lost 5.2% on average and the lowest 2.5%.** In the 687 months in which it rose they gained 4.8% and 3.0%. A beta from the five years before told quite well how a group would move with the market in the year after.

The second tab shows the same for the worst tenth of months, with a loss of 11.7% for the highest group against 6.2% for the lowest. Beta therefore measured the risk quite well, but within the stock market investors received only a small part of the reward that the model promises for carrying it.

## One Dollar Became $61,433 in the Lowest Group and $22,800 in the Highest

An average return also flatters a volatile portfolio, because a loss of 50% needs a gain of 100% to make up for it. The value of one dollar from the end of 1931 with all returns reinvested, and in the second tab the volatility of each group:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's 49 industry portfolios (the value-weighted returns come first in the file) and factors, daily
industries = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "49_Industry_Portfolios_daily_CSV.zip")
industries = industries[~industries.index.duplicated(keep="first")].loc[:"2025-12-31"]
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# monthly returns above one-month Treasury bills
bills = monthly(factors["RF"])
market = monthly(factors["Mkt-RF"] + factors["RF"]) - bills
excess = monthly(industries).sub(bills, axis=0)

# every year: five groups of industries by their beta over the 60 months before, held for the calendar year
names = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
groups = pd.DataFrame(index=excess.loc["1932":"2025"].index, columns=names, dtype=float)
beta_before = pd.DataFrame(index=range(1932, 2026), columns=names, dtype=float)
for year in range(1932, 2026):
    past, held = excess.loc[f"{year - 5}-01":f"{year - 1}-12"], excess.loc[str(year)]
    past_market = market.loc[f"{year - 5}-01":f"{year - 1}-12"]
    betas = past.apply(lambda column: column.cov(past_market)) / past_market.var()
    betas = betas[(past.notna().sum() == 60) & held.notna().all()]
    group = pd.qcut(betas.rank(method="first"), 5, labels=names)
    for name in names:
        members = group[group == name].index
        groups.loc[str(year), name] = held[members].mean(axis=1).to_numpy()
        beta_before.loc[year, name] = betas[members].mean()
market = market.loc["1932":"2025"]

# the full return, with Treasury bills added back, compounded from the end of 1931
total = groups.add(bills.loc["1932":"2025"], axis=0)
value_of_one_dollar = (1 + total).cumprod()

growth_per_year = value_of_one_dollar.iloc[-1] ** (12 / len(total)) - 1
volatility = total.std() * np.sqrt(12)
deepest_fall = (value_of_one_dollar / value_of_one_dollar.cummax() - 1).min()
sharpe_ratio = groups.mean() * 12 / (groups.std() * np.sqrt(12))
```
{% endcapture %}
{% include ft-chart.html id="cb-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the fifth of US industries with the lowest beta and in the fifth with the highest, 1931 to 2025, and the volatility of the five groups" code=code_growth mcp="What were the volatility per year and the maximum drawdown of the US sector funds XLU and XLK over 1999 to 2025 as one period, and what was the compound growth rate per year of each?" %}

**One dollar grew to $61,433 in the lowest-beta group and to $22,800 in the highest.** Compounded, that is 12.4% a year against 11.3%, so the group with the higher average return ended with less money. Its volatility was 25.7% a year against 15.5%, and its deepest fall from an earlier high was 76.9% against 43.2%. Both groups hold only shares, so this compares riskier with less risky shares and says nothing about shares against a savings account.

Fischer Black gave an explanation in [Capital Market Equilibrium with Restricted Borrowing](https://doi.org/10.1086/295472){:target="_blank"} (1972). The model assumes that everyone can borrow at the risk-free rate, and an investor who cannot do that and wants more than the market's return has to buy high-beta shares, which pushes up their price and lowers their return. Andrea Frazzini and Lasse Pedersen built on that idea in [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (2014). This explanation comes from the literature, because the data here shows that the line is flat but can't show why.

## Before 1965 Beta Was Rewarded, and for 28 Years After It Was Not

The result depends on the period, so as a sensitivity check I split the 94 years into the years before Sharpe's and Lintner's articles were out, the 28 years after and the rest. The return for one unit of beta in each period next to the return of the market, and in the second tab the alpha of four other portfolios:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy import stats

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

# Kenneth French's 49 industry portfolios (the value-weighted returns come first in the file) and factors, daily
industries = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "49_Industry_Portfolios_daily_CSV.zip")
industries = industries[~industries.index.duplicated(keep="first")].loc[:"2025-12-31"]
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# monthly returns above one-month Treasury bills
bills = monthly(factors["RF"])
market = monthly(factors["Mkt-RF"] + factors["RF"]) - bills
excess = monthly(industries).sub(bills, axis=0)

# every year: five groups of industries by their beta over the 60 months before, held for the calendar year
names = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
groups = pd.DataFrame(index=excess.loc["1932":"2025"].index, columns=names, dtype=float)
beta_before = pd.DataFrame(index=range(1932, 2026), columns=names, dtype=float)
for year in range(1932, 2026):
    past, held = excess.loc[f"{year - 5}-01":f"{year - 1}-12"], excess.loc[str(year)]
    past_market = market.loc[f"{year - 5}-01":f"{year - 1}-12"]
    betas = past.apply(lambda column: column.cov(past_market)) / past_market.var()
    betas = betas[(past.notna().sum() == 60) & held.notna().all()]
    group = pd.qcut(betas.rank(method="first"), 5, labels=names)
    for name in names:
        members = group[group == name].index
        groups.loc[str(year), name] = held[members].mean(axis=1).to_numpy()
        beta_before.loc[year, name] = betas[members].mean()
market = market.loc["1932":"2025"]

# the sensitivity check: the return for one unit of beta in three periods, next to the market's return
periods = {}
for start, end in [("1932", "1964"), ("1965", "1992"), ("1993", "2025")]:
    part, part_market = groups.loc[start:end], market.loc[start:end]
    part_betas = [stats.linregress(part_market.to_numpy(), part[name].to_numpy()).slope for name in names]
    periods[f"{start} to {end}"] = {
        "Reward for beta": np.polyfit(part_betas, part.mean() * 12, 1)[0],
        "Market above Treasury bills": part_market.mean() * 12,
    }
periods = pd.DataFrame(periods).T
since_july_1963 = groups.loc["1963-07":].mean() * 12

# four other portfolios: the Fama/French factors next to the market, July 1963 to December 2025
five_factors = obtain_fama_and_french_dataset().loc["1963-07-01":"2025-12-31"]
five_factors = pd.DataFrame({column: monthly(five_factors[column]) for column in five_factors.columns})

other_portfolios = {}
for column in ["SMB", "HML", "RMW", "CMA"]:
    fit = stats.linregress(five_factors["Mkt-RF"].to_numpy(), five_factors[column].to_numpy())
    width = stats.t.ppf(0.975, len(five_factors) - 2) * fit.intercept_stderr
    other_portfolios[column] = {
        "Return": five_factors[column].mean() * 12,
        "Beta": fit.slope,
        "Alpha": fit.intercept * 12,
        "Low": (fit.intercept - width) * 12,
        "High": (fit.intercept + width) * 12,
    }
other_portfolios = pd.DataFrame(other_portfolios).T
```
{% endcapture %}
{% include ft-chart.html id="cb-periods" src="/assets/data/article-charts.json" label="Return per year for one unit of beta across five groups of US industries in three periods, and the CAPM alpha of four Fama/French factor portfolios, 1963 to 2025" code=code_periods mcp="How did the five Fama and French factors of the United States (market, size, value, profitability and investment) correlate with each other between September 1981 and December 2025, taken as one period?" %}

**Between 1932 and 1964 one unit of beta earned 6.9 percentage points a year, about half of the market's 13.1.** Between 1965 and 1992 it cost 7.1 points a year, in a period in which the market returned 4.6. Fama and French looked at roughly those years in [The Cross-Section of Expected Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"} (1992) and found no relation between beta and return. Between 1993 and 2025 beta earned 4.0 points against 9.1 for the market.

The full-period difference of 1.0 point therefore leans on the years before 1965. From July 1963, where French's five factors start, the highest-beta group returned 7.8% a year above Treasury bills and the lowest 8.0%. In none of the three periods was the line as steep as the model says. The returns of shares vary so much that the reward in any single period, including the negative one, could simply be chance.

Next to that, I use industries instead of single shares. An industry is already a diversified portfolio, so the betas run from 0.77 to 1.36, which is a narrower range than single shares would give. Fama and French showed in [Industry Costs of Equity](https://doi.org/10.1016/S0304-405X(96)00896-3){:target="_blank"} (1997) that industry betas are estimated with a wide margin and move over time. A wider range of betas would test the model harder, and for that the returns of every listed and delisted share are needed.

Beta is also one of several places where the CAPM misses. The second tab has four portfolios that buy one kind of share and sell the opposite kind. Between July 1963 and December 2025 cheap shares, profitable companies and companies that invest little each had a beta below zero and an alpha of 4.0 to 4.7 points a year, all three too large to be chance. In the model a portfolio with a negative beta earns less than Treasury bills. Small companies had an alpha of 0.2 points, which could simply be chance.

## What This Means for a Cost of Equity

A cost of equity from the CAPM asks 5.4 percentage points a year more from a business with a beta of 1.36 than from one with a beta of 0.77. Over 94 years investors received 1.0 point more. On this evidence, a hurdle rate or a valuation that takes the model at its word sets the bar too high for high-beta businesses and too low for low-beta ones, and [the long-run return of US shares](/articles/us-stock-market-returns-since-1871) is a better anchor for the level than for the differences between them.

When it comes to performance measurement, an alpha against the CAPM rewards a low beta, by 2.7 points a year in this data, so a low-beta mandate should be compared with a low-beta benchmark before any of it is called skill. Beta is still useful as a measure of risk, because the highest-beta group lost twice as much in falling months and had a deepest fall of 76.9%.

The series to watch is the return for one unit of beta next to the return of the market, per period. It was about half of the market's return between 1932 and 1964 and below zero in the 28 years after. A period in which it comes close to the market's return would be the first one in this data in which the model fits. The test covers one country, 49 industries and 94 years, and it can't say whether the line stays flat.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [49 industry portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_49_ind_port.html){:target="_blank"} and of the Fama/French factors (market and one-month Treasury bill) from July 1926 to December 2025, and of the five factors from July 1963 to December 2025.

**How the series is built:** French assigns every share on the NYSE, AMEX and NASDAQ to an industry at the end of each June by its SIC code, and the return of an industry is the value-weighted return of its shares, with dividends. Shares that were later delisted are included. The market is the value-weighted return of all those shares. The factor portfolios buy one group of shares and sell the opposite group.

**What I did to it:** I compounded the daily returns into months and took off the return of Treasury bills. At the end of every year from 1931 to 2024 I estimated the beta of each industry from the 60 months before, left out industries without all 60 months (between 40 and 49 remain), sorted the rest into five groups of equal size and held each group, with equal parts in its industries, through the next calendar year. Returns per year are the average monthly return times twelve. Alpha and beta come from a least-squares regression of the 1,128 monthly returns of a group on the market's. The return for one unit of beta is the slope of a line through the five groups.

**Limits:** the groups hold between eight and ten industries each, and an industry's beta is itself an estimate. "Too large to be chance" in the text means a t-value above 2, with plain least-squares standard errors. The 1.0-point difference between the highest and the lowest group has a t-value of 0.6. No costs or taxes are taken off, although a portfolio of industries that changes once a year trades little. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that applies the same measures to US sector funds, or to the five factors, because the industry portfolios are not available through the MCP server.

**Further reading:** William Sharpe, [Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x){:target="_blank"} (Journal of Finance, 1964). Eugene Fama and Kenneth French, [The Capital Asset Pricing Model: Theory and Evidence](https://doi.org/10.1257/0895330042162430){:target="_blank"} (Journal of Economic Perspectives, 2004), for the history of the tests. Andrea Frazzini and Lasse Pedersen, [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (Journal of Financial Economics, 2014), on why the line is flat.

{% include ft-charts-script.html %}
