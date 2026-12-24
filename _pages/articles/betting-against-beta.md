---
title: "Betting Against Beta: Strong in Small Shares, Weak in Large"
seo_title: "Betting Against Beta: The Low-Beta Trade Tested Since 1963"
date: 2034-12-26 15:00:00 +0100
last_modified_at: 2034-12-26
permalink: /articles/betting-against-beta
excerpt: "Borrowing to own low-beta US shares and selling high-beta ones earned 5.4% a year from 1966 to 2025 with every share weighted equally, before and after the data of the paper that named it. Weighted by market value it earned 3.6%, which could simply be chance."
description: "Betting against beta tested on US shares from 1966 to 2025: the low-beta trade earned 5.4% a year with equal weights and 3.6% weighted by market value, and lost 62% from 2019 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Investors who can't borrow reach for high-beta shares to get more return. Andrea Frazzini and Lasse Pedersen turned that into a trade, and I tested it on six decades of US shares."
key_points:
  - "From 1963 to 2025 the highest-beta fifth of US shares earned 9.7% a year above Treasury bills and the lowest-beta fifth 6.3%: risk was paid, but the gap was a little over half of what the CAPM predicts."
  - "Levering up the low-beta shares and selling the high-beta ones earned 5.4% a year from 1966 to 2025 with every share weighted equally, and 3.6% weighted by market value, which could simply be chance."
  - "The trade has almost no market risk but lost 62% of its value from September 2019 to October 2025, and once profitability, investment and momentum are counted even the equal-weighted 5.4% shrinks to an amount that could be chance."
cover:
  image: /assets/images/articles/betting-against-beta/cover.jpg
  alt: "Ink and colour painting of a large brown hare lying at rest in the grass, looking back over its shoulder, while a small grey tortoise walks past it in the lower right corner."
  credit: "Hare and tortoise, Takeuchi Seihō, illustrated book, about 1905, CC0 (Metropolitan Museum of Art, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:MET_2013_799_06.jpg"
  position: "50% 60%"
  creator: "Takeuchi Seihō"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From 1963 to 2025, the fifth of US shares that moved most with the market earned about 3.4 percentage points a year more than the fifth that moved least. For the extra market risk they carried, the CAPM predicts a gap of about 6 points.

Can an investor collect the difference by borrowing to own the low-beta shares and selling the high-beta ones? Andrea Frazzini and Lasse Pedersen built that trade and found it paid well. In my test it earned 5.4% a year from 1966 to 2025 when every share counts the same, both before and after the end of their data. Weighted by market value, so that the largest companies decide, it earned 3.6% a year, too little to tell apart from chance. Shares as a whole were still paid for their risk, and the high-beta shares did earn more than the low-beta ones. The trade collects the part of the reward for beta that the CAPM promises and the data did not show. The usual explanation is that investors who can't borrow buy risky shares instead and push up their price. I use Kenneth French's US shares sorted on beta, July 1963 to December 2025.

## High-Beta Shares Earned More, Just Not Enough

Beta measures how much a share moves with the market: a beta of 1.5 means it rose or fell 1.5% for every 1% the market moved. The CAPM says the return above Treasury bills rises in a straight line with beta. Fischer Black, Michael Jensen and Myron Scholes already found in 1972, on shares of the New York Stock Exchange, that the line was flatter than that, and [the CAPM test on US industries](/articles/capm-beta-test) found the same over almost a century.

Every June Kenneth French sorts all US shares into five groups by their beta over the five years before. Each step up in beta added less return than the model asks for:

{% capture code_line %}
```python
# pip install financetoolkit
import statsmodels.api as sm
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# Kenneth French's US shares in five value-weighted groups by beta, formed every June on the 60 months before
names = ["Lowest beta", "Second", "Middle", "Fourth", "Highest beta"]
fifths = toolkit.performance.get_fama_and_french_portfolios("beta_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market above one-month Treasury bills and the bills themselves, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"]
bills = factors["RF"]

# beta of each fifth, its average return above bills per year and what the CAPM predicts from its beta
excess = fifths.sub(bills, axis=0)
beta = pd.Series({name: sm.OLS(excess[name], sm.add_constant(market)).fit().params["Mkt-RF"] for name in names})
actual = excess.mean() * 12
capm_prediction = beta * market.mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="bta-line" src="/assets/data/article-charts.json" label="Average return above Treasury bills per year of five groups of US shares sorted on beta, against the CAPM prediction, July 1963 to December 2025" code=code_line mcp="Using Kenneth French's five US portfolios formed on beta (value-weighted, monthly), what were the beta against the market and the average return above one-month Treasury bills per year of each fifth between July 1963 and December 2025, and what does the CAPM predict for each?" %}

**The highest-beta fifth, with a beta of 1.5, earned 9.7% a year above bills, about 1 point less than the CAPM predicts, and the lowest-beta fifth, with a beta of about two-thirds, earned 6.3%, about 1.5 points more.** The order is the one the textbook expects, so more market risk did come with more return. It came with less than the model says: the gap between the highest and the lowest fifth was a little over half of what the CAPM predicts for their difference in beta.

Black offered an explanation in [Capital Market Equilibrium with Restricted Borrowing](https://doi.org/10.1086/295472){:target="_blank"} (Journal of Business, 1972). The CAPM assumes that everyone can borrow at the bill rate. An investor who can't, and wants more than the market's return, has to buy high-beta shares instead, which pushes up their price and lowers what they earn afterwards.

## Borrowing to Own Low-Beta Shares Earned 3.6% a Year

Andrea Frazzini and Lasse Pedersen turned Black's idea into a trade in [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (Journal of Financial Economics, 2014). They start from investors such as individuals, pension funds and mutual funds, who are limited in how much they can borrow and therefore hold more risky shares instead of using leverage. Their trade buys low-beta shares with borrowed money until the position moves like the market, and sells short high-beta shares, scaled down to the same beta of one. The two sides cancel, so the trade should not depend on whether the market rises or falls. In US shares from 1926 to March 2012 it earned about twice as much per unit of risk as the value premium.

I built the same trade from French's lowest and highest beta fifths. On average the low-beta side was levered about 1.6 times and the high-beta side cut to about 0.7 times, close to the $1.40 long and $0.70 short of the paper. It went nowhere for its first 15 years, made most of its gains in the 1980s and the 2010s, and gave a lot back in a few years of strong markets:

{% capture code_growth %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# Kenneth French's US shares in five value-weighted groups by beta, formed every June on the 60 months before
fifths = toolkit.performance.get_fama_and_french_portfolios("beta_5", period="monthly").loc["1963-07":"2025-12"]

# the market above one-month Treasury bills and the bills themselves, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"]
bills = factors["RF"]

# the beta of the lowest and highest fifth over the 60 months before, known at the start of each month
excess = fifths[["Lo 20", "Hi 20"]].sub(bills, axis=0)
betas = excess.apply(lambda fifth: fifth.rolling(60, min_periods=36).cov(market) / market.rolling(60, min_periods=36).var()).shift(1)

# betting against beta: the lowest fifth levered to a beta of one minus the highest fifth cut to a beta of one
trade = (excess["Lo 20"] / betas["Lo 20"] - excess["Hi 20"] / betas["Hi 20"]).dropna()

# value of one dollar of return above bills from the end of June 1966, next to the market's
value_of_one_dollar = (1 + trade).cumprod()
market_value_of_one_dollar = (1 + market.loc[trade.index]).cumprod()
average_per_year = trade.mean() * 12
fit = sm.OLS(trade, sm.add_constant(market.loc[trade.index])).fit()
```
{% endcapture %}
{% include ft-chart.html id="bta-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the value-weighted betting against beta trade and in the US market above Treasury bills, 1966 to 2025" code=code_growth mcp="Using Kenneth French's five US portfolios formed on beta (value-weighted, monthly), what did a beta-neutral trade long the lowest fifth levered to a beta of one and short the highest fifth scaled to a beta of one return per year between July 1966 and December 2025, with each fifth's beta measured over the 60 months before?" %}

**From mid-1966 to the end of 2025 the trade returned 3.6% a year above bills on average, about half the market's 7.2%, with swings about as large as the market's.** Its link with the market was close to zero, as it was built to be. That makes the 3.6% a return the CAPM can't explain, but over 59 years it could still simply be chance.

One dollar in the trade grew to about $3.90, against $33 in the market above bills. The comparison isn't quite fair, because the trade took almost no market risk, so its return comes on top of whatever an investor holds. Next to that, the dollar was worth $9.40 at its high in the autumn of 2019 and lost more than half of it afterwards.

## With Equal Weights the Trade Held Up After the Paper's Data

French's value-weighted groups weigh every share by its market value, so a few large companies decide the result. Frazzini and Pedersen weigh shares by their rank on beta instead, which gives the many small companies far more say. Built from French's groups with equal weights, the trade earned more, and it kept doing so after the end of the paper's data:

{% capture code_halves %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# the market above one-month Treasury bills and the bills themselves, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"]
bills = factors["RF"]


def betting_against_beta(fifths):
    """The lowest beta fifth levered to a beta of one minus the highest fifth cut to a beta of one."""
    excess = fifths[["Lo 20", "Hi 20"]].sub(bills, axis=0)
    betas = excess.apply(lambda fifth: fifth.rolling(60, min_periods=36).cov(market) / market.rolling(60, min_periods=36).var()).shift(1)
    return (excess["Lo 20"] / betas["Lo 20"] - excess["Hi 20"] / betas["Hi 20"]).dropna()


# Kenneth French's US shares in five groups by beta, weighted by market value and with equal weights
trades = {
    "Value-weighted": betting_against_beta(toolkit.performance.get_fama_and_french_portfolios("beta_5", period="monthly").loc["1963-07":"2025-12"]),
    "Equal-weighted": betting_against_beta(toolkit.performance.get_fama_and_french_portfolios("beta_5", period="monthly", weighting="equal").loc["1963-07":"2025-12"]),
}

# the value-weighted trade within five size groups, from French's 25 portfolios on size and beta
by_size = toolkit.performance.get_fama_and_french_portfolios("size_beta_25", period="monthly").loc["1963-07":"2025-12"]
sizes = {
    "Smallest": ("SMALL LoBETA", "SMALL HiBETA"),
    "Second": ("ME2 BETA1", "ME2 BETA5"),
    "Middle": ("ME3 BETA1", "ME3 BETA5"),
    "Fourth": ("ME4 BETA1", "ME4 BETA5"),
    "Largest": ("BIG LoBETA", "BIG HiBETA"),
}
for name, (low, high) in sizes.items():
    trades[name] = betting_against_beta(by_size[[low, high]].set_axis(["Lo 20", "Hi 20"], axis=1))

# average return per year up to March 2012, the end of Frazzini and Pedersen's data, and after it, with its t-value
for name, trade in trades.items():
    print(name, "July 1966 to December 2025", round(trade.mean() * 12, 4))
    for label, part in {"before": trade.loc[:"2012-03"], "after": trade.loc["2012-04":]}.items():
        t_value = part.mean() / part.std() * np.sqrt(len(part))
        print(name, label, round(part.mean() * 12, 4), round(t_value, 2))
```
{% endcapture %}
{% include ft-chart.html id="bta-halves" src="/assets/data/article-charts.json" label="Average return per year of the betting against beta trade, value-weighted and equal-weighted, before and after April 2012" code=code_halves mcp="Using Kenneth French's five US portfolios formed on beta, value-weighted and equal-weighted (monthly), what did a beta-neutral trade long the lowest fifth and short the highest fifth, each scaled to a beta of one, return per year from July 1966 to March 2012 and from April 2012 to December 2025?" %}

**With equal weights the trade returned 5.7% a year up to March 2012 and 4.6% after it, and both are too large to be chance.** The value-weighted trade fell from 4.3% to 1.3% a year, and in both periods that could be chance. Neither drop is large enough to say the trade weakened after the paper's data ended.

French also sorts shares on size and beta at the same time, which lets me run the trade within each size group. It earned about 5% a year among the smallest companies, a real effect, and about 4% among the largest, which could be chance. So the clear result sits in the smaller companies. That is also where the trade is hardest to run, because small shares cost more to buy and sell, and to borrow for a short sale.

## A Trade Without Market Risk Still Lost Three-Fifths

A beta of zero says nothing about how deep the losses can go. The trade lost most in years when the high-beta shares it sold ran far ahead of the market:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1963-07-01", end_date="2025-12-31")

# Kenneth French's US shares in five value-weighted groups by beta, formed every June on the 60 months before
fifths = toolkit.performance.get_fama_and_french_portfolios("beta_5", period="monthly").loc["1963-07":"2025-12"]

# the market above one-month Treasury bills and the bills themselves, monthly
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"]
bills = factors["RF"]

# betting against beta with each fifth's beta over the 60 months before
excess = fifths[["Lo 20", "Hi 20"]].sub(bills, axis=0)
betas = excess.apply(lambda fifth: fifth.rolling(60, min_periods=36).cov(market) / market.rolling(60, min_periods=36).var()).shift(1)
trade = (excess["Lo 20"] / betas["Lo 20"] - excess["Hi 20"] / betas["Hi 20"]).dropna()

# return per calendar year next to the market above bills, and the fall from the previous high
return_per_year = (1 + trade).groupby(trade.index.year).prod() - 1
market_per_year = (1 + market.loc[trade.index]).groupby(trade.index.year).prod() - 1
value_of_one_dollar = (1 + trade).cumprod()
fall_from_high = value_of_one_dollar / value_of_one_dollar.cummax() - 1

# the same trade with the borrowed money for the low-beta side at 1 percentage point above the bill rate
borrowed = (1 / betas["Lo 20"] - 1).clip(lower=0).loc[trade.index]
trade_after_borrowing = trade - 0.01 / 12 * borrowed
```
{% endcapture %}
{% include ft-chart.html id="bta-years" src="/assets/data/article-charts.json" label="Yearly return of the betting against beta trade and the US market above Treasury bills, and the trade's fall from its previous high, 1967 to 2025" code=code_years mcp="Using Kenneth French's five US portfolios formed on beta (value-weighted, monthly), what was the return per calendar year from 1967 to 2025 and the maximum drawdown of a beta-neutral trade long the lowest fifth and short the highest fifth, each scaled to a beta of one?" %}

**From its high in September 2019 to October 2025 the trade lost 62% of its value.** It fell by more than a third in 1999, at the height of the dot-com boom, and by a third in 2009, when shares rebounded from the financial crisis. In 2023 and 2024, when a few large technology companies led the market, it lost more than 30% in each year. In all of these years the market rose. The trade did gain in 2000 and 2022, when high-beta shares fell hardest, but it lost in 2008 along with the market, and in most of the years the market fell it lost money too. A beta near zero did not make it a hedge.

Two smaller traps change the result less. The trade assumes the money for the low-beta side is borrowed at the bill rate. At 1 percentage point above it, the value-weighted return drops from 3.6% to 3.1% a year, and trading and short-selling costs come on top. And part of what the trade earns is the lean towards profitable companies that invest with caution, which also explains most of [the low-volatility anomaly](/articles/low-volatility-anomaly). Once those traits, size and momentum are counted, nothing is left of the value-weighted 3.6%, and the equal-weighted 5.4% shrinks to about 2%, which could be chance.

## What This Means for a Low-Beta Portfolio

Over 62 years of US shares, more market risk came with more return, as the textbook says. What the data did not deliver is the full reward the CAPM attaches to beta: the gap between the highest and the lowest beta fifth was a little over half of what the model predicts. Betting against beta collects that shortfall. With every share weighted equally it earned about 5% a year, before and after the end of the paper's data. Among the largest companies the result is too small to tell apart from chance, and most of what the trade earned is the same lean towards profitable, cautious companies that the standard factors already measure.

For a professional this changes how a low-beta portfolio should be judged. Owning low-beta shares unlevered gives a lower return with less risk, which the CAPM allows for. The trade claims more than that, namely that low-beta shares levered up to a beta of one beat high-beta shares cut down to the same beta. That held clearly only where the small companies count, and the levered version can lose more than half its value while the market rises. A manager who levers a low-beta portfolio needs to be measured against a benchmark with the same lean towards profitable, cautious companies, and should expect long stretches like 2019 to 2025.

The series to watch is the return gap between the lowest and the highest beta fifth, set against the gap the CAPM predicts from their betas. Over 62 years the real gap was about 2.5 points a year smaller than the model's, and the trade only pays while that shortfall lasts.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly returns of the [portfolios formed on beta](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_beta.html){:target="_blank"}, value-weighted and equal-weighted, and of the 25 portfolios formed on size and beta, July 1963 to December 2025, and the monthly Fama/French five factors, the momentum factor and the one-month Treasury bill.

**How the series is built:** at the end of each June French sorts all shares on the NYSE, AMEX and NASDAQ on their beta, estimated with the Scholes-Williams method on the 60 months before (at least 24), with NYSE breakpoints, into five groups held for the next twelve months, with dividends.

**What I did to it:** the trade holds the lowest-beta fifth levered to a beta of one and sells short the highest-beta fifth cut to a beta of one, both as returns above bills. Each fifth's beta is its regression on the market over the 60 months before (at least 36), known at the start of the month, so the trade starts in July 1966. Averages are the average month times twelve. Where the text says a result could simply be chance, its t-value is below 2; the t-values are in the chart notes. The value-weighted trade's CAPM alpha is 4.0% a year (t-value 1.9), and its alpha against the five Fama/French factors and momentum is -2.6% a year (t-value -1.5); for the equal-weighted trade the two are 5.6% (t-value 4.6) and 2.0% (t-value 1.8). Within French's 25 portfolios on size and beta, the trade from the lowest and highest beta group of each size fifth returned 5.3% a year in the smallest (t-value 3.5) and 4.2% in the largest (t-value 1.7). Sizing the trade with the average prior beta of each group that French publishes, shrunk towards one as Frazzini and Pedersen shrink the betas of single shares, leaves it with a beta of about 0.2, which adds market return after 2012; I use the groups' own betas so the trade stays close to zero.

**Limits:** this is a simple version of the trade, with two of French's five groups, not the paper's ranked weights on every share from 1926. Its return per unit of risk is 0.22 value-weighted and 0.58 equal-weighted, against 0.78 in the paper's US data. No trading costs, short-selling fees or taxes are taken off. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which downloads French's portfolios and [factors](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Fischer Black, [Capital Market Equilibrium with Restricted Borrowing](https://doi.org/10.1086/295472){:target="_blank"} (Journal of Business, 1972). Andrea Frazzini and Lasse Pedersen, [Betting Against Beta](https://doi.org/10.1016/j.jfineco.2013.10.005){:target="_blank"} (Journal of Financial Economics, 2014). Eugene Fama and Kenneth French, [The Capital Asset Pricing Model: Theory and Evidence](https://doi.org/10.1257/0895330042162430){:target="_blank"} (Journal of Economic Perspectives, 2004), for the history of the tests of the flat line.

{% include ft-charts-script.html %}
