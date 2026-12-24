---
title: "The Idiosyncratic Volatility Puzzle: The Wildest Shares Earned Least"
seo_title: "Idiosyncratic Volatility Puzzle: US Shares Tested Since 1963"
date: 2035-01-09 15:00:00 +0100
last_modified_at: 2035-01-09
permalink: /articles/idiosyncratic-volatility-puzzle
excerpt: "From 1963 to 2025 the most volatile tenth of US shares earned almost nothing above Treasury bills, far less than their market risk called for. The shortfall sat in small companies, and most of it comes from weak companies whose shares were already falling."
description: "The idiosyncratic volatility puzzle tested on US shares from 1963 to 2025: the most volatile tenth earned almost nothing above bills, the shortfall sat in small companies and it outlived the 2006 paper."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Theory says a share's own risk can be spread away, so it should earn nothing extra. Andrew Ang and his co-authors found that the most volatile shares earned far less than their risk called for, and I tested that on six decades of US shares."
key_points:
  - "From 1963 to 2025 the tenth of US shares that swung most on their own earned almost nothing above Treasury bills, although they carried more market risk than any other group."
  - "The shortfall sat in small companies. Among the largest companies the calm and the volatile shares earned about the same."
  - "It lasted after the paper was published in 2006, but most of it comes from weak, unprofitable companies whose shares had been falling. Once that is counted, what is left could simply be chance."
cover:
  image: /assets/images/articles/idiosyncratic-volatility-puzzle/cover.jpg
  alt: "Painting of a wide coastal landscape where a farmer ploughs a field and a shepherd looks up at the sky, while a large sailing ship passes and, in the lower right corner, two small legs disappear into the sea."
  credit: "Landscape with the Fall of Icarus, after Pieter Bruegel the Elder, between 1582 and 1625, public domain (Royal Museums of Fine Arts of Belgium, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_de_Oude_-_De_val_van_Icarus.jpg"
  position: "50% 70%"
  creator: "After Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From mid-1963 to the end of 2025, one dollar in the fifth of US shares with the most volatility of their own grew to about $27. In the calmest fifth it grew to about $890, more than in the US market as a whole.

Should shares with a lot of their own risk earn more? The textbook answer is no: most of what makes a single share swing disappears in a portfolio of many shares, so investors are only paid for the risk that is left, the risk of the market. That part held, as the market as a whole paid about 7% a year above Treasury bills. The puzzle, found by Andrew Ang, Robert Hodrick, Yuhang Xing and Xiaoyan Zhang in 2006, is that the most volatile shares earned far less than their market risk called for. It sits in small companies, and most of it comes from the kind of company behind those shares. I use Kenneth French's US shares sorted on their own volatility, July 1963 to December 2025.

## A Share's Own Risk Should Earn Nothing

A share's own volatility, or idiosyncratic volatility, is the part of its ups and downs that has nothing to do with the market or other broad forces: a drug trial that fails, a contract that is won, a chief executive who leaves. The CAPM, the textbook model of risk and return, says it should earn nothing extra, because an investor who holds many shares barely notices it. Robert Merton argued in [A Simple Model of Capital Market Equilibrium with Incomplete Information](https://doi.org/10.1111/j.1540-6261.1987.tb04565.x){:target="_blank"} (Journal of Finance, 1987) that investors who hold only a few shares should ask for a reward for it. So theory expects either no premium or a positive one.

Ang and his co-authors found the opposite in [The Cross-Section of Volatility and Expected Returns](https://doi.org/10.1111/j.1540-6261.2006.00836.x){:target="_blank"} (Journal of Finance, 2006): shares with high idiosyncratic volatility "have abysmally low average returns". Every month French puts all US shares into ten groups by how much they swung on their own over the 60 trading days before, and holds each group for the next month. Nine of the ten groups earned about what their market risk called for, and the last one earned almost nothing:

{% capture code_tenths %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# Kenneth French's US shares in ten value-weighted groups by their residual variance over the 60 days before
tenths = toolkit.performance.get_fama_and_french_portfolios("residual_variance_10", period="monthly").loc["1963-07":"2025-12"]

# the market above one-month Treasury bills and the bills themselves, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"]
bills = factors["RF"]

# beta of each tenth, its average return above bills per year and what the CAPM predicts from its beta
excess = tenths.sub(bills, axis=0)
beta = pd.Series({name: sm.OLS(excess[name], sm.add_constant(market)).fit().params["Mkt-RF"] for name in excess})
actual = excess.mean() * 12
capm_prediction = beta * market.mean() * 12

# the same with every share weighted equally
tenths_equal = toolkit.performance.get_fama_and_french_portfolios("residual_variance_10", period="monthly", weighting="equal").loc["1963-07":"2025-12"]
actual_equal = tenths_equal.sub(bills, axis=0).mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="ivol-tenths" src="/assets/data/article-charts.json" label="Average return above Treasury bills per year of ten groups of US shares sorted on their own volatility, against the CAPM prediction, July 1963 to December 2025" code=code_tenths mcp="Using Kenneth French's ten US portfolios formed on residual variance (value-weighted, monthly), what were the beta against the market and the average return above one-month Treasury bills per year of each tenth between July 1963 and December 2025, and what does the CAPM predict for each?" %}

**The most volatile tenth earned less than 1% a year above Treasury bills, where its market risk called for about 11%.** Market risk is measured by beta, how strongly a share moves with the market, and these shares moved with it more than any other group. The other nine groups earned between about 7% and 10% a year, close to what the CAPM predicts.

Earning nothing for own risk would fit the textbook. These shares also earned nothing for their market risk, and that is why it is called a puzzle.

## The Shortfall Sits in Small Companies

The most volatile shares are mostly small: the most volatile fifth held almost half of all US companies, but only about 7% of the market's value. French also sorts shares on size and own volatility at the same time, so the two can be pulled apart:

{% capture code_size %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# Kenneth French's 25 value-weighted US portfolios formed on size and residual variance (NYSE fifths)
by_size = toolkit.performance.get_fama_and_french_portfolios("size_residual_variance_25", period="monthly").loc["1963-07":"2025-12"]
bills = toolkit.performance.get_factor_returns(["RF"], period="monthly").loc["1963-07":"2025-12"]["RF"]

# the calmest and the most volatile group within each size fifth, average return above bills per year
groups = {
    "Smallest": ("SMALL LoVAR", "SMALL HiVAR"),
    "Second": ("ME2 VAR1", "ME2 VAR5"),
    "Middle": ("ME3 VAR1", "ME3 VAR5"),
    "Fourth": ("ME4 VAR1", "ME4 VAR5"),
    "Largest": ("BIG LoVAR", "BIG HiVAR"),
}
calmest = {name: (by_size[low] - bills).mean() * 12 for name, (low, high) in groups.items()}
most_volatile = {name: (by_size[high] - bills).mean() * 12 for name, (low, high) in groups.items()}

# each fifth's share of all companies and of the market's value, averaged over the month-ends
market_values = toolkit.performance.get_fama_and_french_portfolio_market_values("residual_variance_5", period="monthly").loc["1963-07":"2025-12"]
companies = toolkit.performance.get_fama_and_french_portfolio_firm_counts("residual_variance_5", period="monthly").loc["1963-07":"2025-12"]
share_of_value = market_values.div(market_values.sum(axis=1), axis=0).mean()
share_of_companies = companies.div(companies.sum(axis=1), axis=0).mean()
```
{% endcapture %}
{% include ft-chart.html id="ivol-size" src="/assets/data/article-charts.json" label="Average return above Treasury bills per year of the calmest and most volatile US shares within five size groups, and each volatility fifth's share of companies and market value, July 1963 to December 2025" code=code_size mcp="Using Kenneth French's 25 US portfolios formed on size and residual variance (value-weighted, monthly), what was the average return above one-month Treasury bills per year of the lowest and the highest residual variance group within each size fifth between July 1963 and December 2025?" %}

**Among the smallest companies, the most volatile shares lost money against Treasury bills, while the calm ones earned almost 12% a year above them.** The gap shrinks with every step up in size, and among the largest companies the calm and the volatile shares earned about the same, close to 7% a year above bills.

For anyone who works with large companies, that changes the reading. The puzzle is real, but it sits in the part of the market that holds little of its value. Turan Bali and Nusret Cakici showed in [Idiosyncratic Volatility and the Cross Section of Expected Returns](https://doi.org/10.1017/S002210900000274X){:target="_blank"} (Journal of Financial and Quantitative Analysis, 2008) that the result depends on choices such as how shares are weighted and which small shares are screened out, and that "no robustly significant relation" is left across those choices.

## It Lasted After the Paper Was Published

Many patterns in share returns shrink once they are published, as investors trade them away. This one is hard to trade, because it means selling short small, volatile shares that are costly to borrow. The calmest shares pulled far ahead over the six decades, before and after the paper appeared in 2006:

{% capture code_growth %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# Kenneth French's US shares in five value-weighted groups by their residual variance over the 60 days before
fifths = toolkit.performance.get_fama_and_french_portfolios("residual_variance_5", period="monthly").loc["1963-07":"2025-12"]

# the market above one-month Treasury bills and the bills themselves, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"]
bills = factors["RF"]

# value of one dollar from the end of June 1963 in the calmest and the most volatile fifth and in the market
value_of_one_dollar = (1 + fifths[["Lo 20", "Hi 20"]]).cumprod()
market_value_of_one_dollar = (1 + market + bills).cumprod()

# CAPM alpha per year of the most volatile fifth before and after the paper of January 2006
excess = fifths["Hi 20"] - bills
for start, end in [("1963-07", "2005-12"), ("2006-01", "2025-12")]:
    fit = sm.OLS(excess.loc[start:end], sm.add_constant(market.loc[start:end])).fit()
    print(start, end, fit.params["const"] * 12)
```
{% endcapture %}
{% include ft-chart.html id="ivol-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the calmest and the most volatile fifth of US shares by their own volatility and in the US market, 1963 to 2025" code=code_growth mcp="Using Kenneth French's five US portfolios formed on residual variance (value-weighted, monthly), what did one dollar invested at the end of June 1963 grow to in the lowest and the highest fifth by December 2025, and what was the CAPM alpha per year of the highest fifth from July 1963 to December 2005 and from January 2006 to December 2025?" %}

**After 2006 the most volatile fifth fell short of what its market risk called for by about as much as before, more than 6 points a year.** Twenty years of data are not much for shares this volatile, though, and on that span alone the shortfall is hard to tell from chance.

The years after 2006 were not one-way. The most volatile shares rose most in rebounds, such as 2009 after the financial crisis and 2020 after the first wave of the pandemic, and betting against them lost money in those years. Over the whole period those gains did not make up for the long stretches in between.

## Weak, Falling Companies Explain Most of the Gap

The most volatile shares are not a random draw. They tend to belong to companies with low profits that invest heavily, and whose shares have been falling. Eugene Fama and Kenneth French count profitability and investment among the traits that explain returns, and momentum, the tendency of falling shares to keep falling, is another. Alpha is the part of a return that is left once such traits are taken into account, and it shrinks as each one is added:

{% capture code_alpha %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# the Fama/French five factors, momentum and one-month Treasury bills, monthly
factors = toolkit.performance.get_factor_returns(period="monthly").loc["1963-07":"2025-12"]

models = {
    "Market": ["Mkt-RF"],
    "Plus size and value": ["Mkt-RF", "SMB", "HML"],
    "Plus momentum": ["Mkt-RF", "SMB", "HML", "MOM"],
    "Plus profitability and investment": ["Mkt-RF", "SMB", "HML", "RMW", "CMA"],
    "All six": ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"],
}

# alpha per year of the most volatile fifth, value-weighted and equal-weighted
alphas = {}
for weighting in ["value", "equal"]:
    fifths = toolkit.performance.get_fama_and_french_portfolios("residual_variance_5", period="monthly", weighting=weighting).loc["1963-07":"2025-12"]
    excess = fifths["Hi 20"] - factors["RF"]
    alphas[weighting] = {name: sm.OLS(excess, sm.add_constant(factors[columns])).fit().params["const"] * 12 for name, columns in models.items()}
```
{% endcapture %}
{% include ft-chart.html id="ivol-alpha" src="/assets/data/article-charts.json" label="Alpha per year of the most volatile fifth of US shares against five factor models, value- and equal-weighted, 1963 to 2025" code=code_alpha mcp="Using Kenneth French's five US portfolios formed on residual variance (monthly), what was the alpha per year of the highest fifth, value-weighted and equal-weighted, against the CAPM, the Fama-French three-factor model, three factors plus momentum, the five-factor model and five factors plus momentum, between July 1963 and December 2025?" %}

**Against the market alone the most volatile fifth fell short by about 6 points a year, and once profitability, investment and momentum are counted only about 1 point is left, which could simply be chance.** This is the main trap of the puzzle. A screen that drops the most volatile shares mostly drops weak companies in a downtrend, and a factor model with those traits already captures it.

How the shares are weighted matters as well. So far each share counts by its market value. With every share weighted equally, so that the many tiny companies count most, the shortfall of the most volatile fifth against its market risk becomes small enough to be chance. That is close to what Bali and Cakici found. The smallest shares trade at wide gaps between the buying and the selling price, which can flatter their measured returns, but that is my reading and the data doesn't show it.

The opening numbers need care too. Part of the gap between $27 and $890 is [volatility drag](/articles/volatility-drag-leveraged-etf): large swings eat into a compounded return even when the average month is the same. The firm result is that the volatile shares earned no more than the calm ones while carrying far more market risk.

## What This Means for Stock Selection

The textbook holds where it matters most. A share's own risk was not paid, and investors who held the market were paid about 7% a year above bills for the risk they could not spread away. The puzzle is that the most volatile tenth of US shares was paid almost nothing for a large dose of market risk. That shortfall sat in small companies, outlived its publication and comes mostly from weak, unprofitable companies whose shares were already falling.

For a professional this matters in a few places. In a small-cap screen, leaving out the most volatile shares removed a group that lost money against bills over six decades. Next to that, a fund that holds few of those shares will look skilled against the CAPM, so it is better measured against a model that counts profitability, investment and momentum. Trading the gap is another matter: the shortfall sits in shares that are small and costly to sell short, and they rose the most in rebounds such as 2009. The same pattern seen through total volatility is in [the low-volatility anomaly](/articles/low-volatility-anomaly), and seen through the largest one-day jumps in [the test of lottery stocks](/articles/lottery-stocks-skewness).

The series to watch is how the most volatile shares do against what their market risk calls for, and whether a gap ever shows up among the largest companies.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly returns of the portfolios formed on residual variance (five and ten groups, value- and equal-weighted) and of the 25 portfolios formed on size and residual variance, July 1963 to December 2025, with the number of companies and their average size, and the Fama/French five factors, the momentum factor and the one-month Treasury bill.

**How the series is built:** at the end of every month French sorts all shares on the NYSE, AMEX and NASDAQ on the variance of the residuals of a regression of their daily returns on the Fama/French three factors over the 60 trading days before, with at least 20 returns. The breakpoints come from NYSE shares, so the most volatile groups hold many more companies than the calm ones. Each group is held for the next month, with dividends. For the size sort, shares are split into five size groups and five residual variance groups at the same time, each with NYSE breakpoints.

**What I did to it:** I used the monthly returns as published and took the bill return off each month. Averages per year are the average month times twelve; the values of one dollar are compounded. Beta and alpha come from least-squares regressions of monthly returns above bills on the factors over the period shown, and the CAPM prediction is a group's beta times the market's average return above bills. Where the text says that a result could simply be chance, the t-value is below 2 in absolute terms; the t-values are in each chart's note. The split at January 2006 is the month the paper was published.

**Limits:** no trading costs, taxes or costs of short selling are taken off, and the groups change every month. The most volatile groups are full of small companies whose measured returns are sensitive to how they are weighted. French's 60-day window and NYSE breakpoints are one set of choices; Bali and Cakici show that other windows, weights and breakpoints give other answers. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which downloads French's files and runs the [factor models](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the same data. The CAPM line itself is tested in [the test of beta on US industries](/articles/capm-beta-test), and the trade built from it in [betting against beta](/articles/betting-against-beta).

**Further reading:** Andrew Ang, Robert Hodrick, Yuhang Xing and Xiaoyan Zhang, [High Idiosyncratic Volatility and Low Returns: International and Further U.S. Evidence](https://doi.org/10.1016/j.jfineco.2007.12.005){:target="_blank"} (Journal of Financial Economics, 2009). Turan Bali, Nusret Cakici and Robert Whitelaw, [Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns](https://doi.org/10.1016/j.jfineco.2010.08.014){:target="_blank"} (Journal of Financial Economics, 2011). Eugene Fama and Kenneth French, [Dissecting Anomalies with a Five-Factor Model](https://doi.org/10.1093/rfs/hhv043){:target="_blank"} (Review of Financial Studies, 2016).

{% include ft-charts-script.html %}
