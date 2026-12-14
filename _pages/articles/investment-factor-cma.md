---
title: "The Investment Factor: Do Fast Growers Return Less?"
seo_title: "Investment Factor (CMA): Asset Growth and US Shares Since 1963"
date: 2027-12-16 15:00:00 +0100
last_modified_at: 2027-12-16
permalink: /articles/investment-factor-cma
excerpt: "One dollar in the fifth of US companies that expanded the least grew to $2,328 between July 1963 and the end of 2025, against $329 in the fifth that expanded the fastest. From 2014 the order turned around, led by the largest companies."
description: "The investment factor (CMA) tested on US shares from 1963 to 2025: slow-growing companies returned 13.2% a year and fast-growing ones 9.7%, but not after 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A company that builds, buys and hires looks like a good one to own. For half a century the companies that held back did better for their shareholders, until a few very large ones kept expanding and did well anyway."
key_points:
  - "From July 1963 to December 2025 the fifth of US companies with the slowest asset growth returned 13.2% a year, the market 10.8% and the fifth with the fastest growth 9.7%."
  - "The gap is widest among small companies, where fast growers returned 6.3% a year and slow growers 13.5%. Among the largest companies it could simply be chance."
  - "The investment factor earned 4.1% a year up to 2013 and lost 1.6% a year from 2014 to 2025, a loss that could simply be chance."
cover:
  image: /assets/images/articles/investment-factor-cma/cover.jpg
  alt: "Painting of a half-finished railway bridge on iron pillars with three workers on top of it, above a fenced yard with sheds, loose beams and trees."
  credit: "Paul Désiré Trouillebert, Construction of an Elevated Railway: Bridge over the Cours de Vincennes, 1888, Cleveland Museum of Art, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Paul_D%C3%A9sir%C3%A9_Trouillebert_-_Construction_of_an_Elevated_Railway-_Bridge_over_the_Cours_de_Vincennes_-_1980.289_-_Cleveland_Museum_of_Art.tif"
  position: "50% 50%"
  creator: "Paul Désiré Trouillebert"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

One dollar in the fifth of American companies that expanded the least grew to $2,328 between July 1963 and the end of 2025. In the market as a whole it became $602, and in the fifth that expanded the fastest $329.

Do companies that grow quickly return less to their shareholders? Over these 62 years they did, with 9.7% a year against 13.2% for the slowest growers. Nearly all of that was earned before 2014. In the twelve years after, the fast growers were ahead, and the largest companies made the difference.

A company needs to invest to have a future, and nothing here says that it shouldn't. Shares as a whole also paid for their risk, as the market returned far more than the 4.4% a year of Treasury bills. I only test whether the growth of a company's balance sheet separates one share from the next. The data comes from Kenneth French's portfolios of US companies from July 1963 and his factors for Europe, Japan and the rest of developed Asia from July 1990, all to December 2025.

## The Slowest Growers Returned 3.5 Points a Year More

'Investment' means something specific here: how much the total assets of a company grew in its last fiscal year. A new factory counts, and so does a takeover, a larger stock of unsold goods or cash raised by issuing shares. Every June all US companies are sorted on that number, and the fastest fifth stands out:

{% capture code_fifths %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares in five value-weighted groups by the growth of total assets
names = ["Slowest", "Second", "Middle", "Fourth", "Fastest"]
fifths = toolkit.performance.get_fama_and_french_portfolios("investment_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market and one-month Treasury bills from the daily factors, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
groups = fifths.assign(Market=factors["Mkt-RF"] + factors["RF"])

# compound return and volatility per year, and the value of one dollar
return_per_year = (1 + groups).prod() ** (12 / len(groups)) - 1
volatility = groups.std() * 12**0.5
value_of_one_dollar = (1 + groups).cumprod()

# the beta of each group and the return per year that market risk doesn't explain
fits = {name: sm.OLS(fifths[name] - factors["RF"], sm.add_constant(factors["Mkt-RF"])).fit() for name in names}
beta = {name: fit.params["Mkt-RF"] for name, fit in fits.items()}
alpha = {name: fit.params["const"] * 12 for name, fit in fits.items()}
```
{% endcapture %}
{% include ft-chart.html id="inv-fifths" src="/assets/data/article-charts.json" label="Compound return and volatility per year of five groups of US shares sorted on asset growth and of the market, July 1963 to December 2025, and the value of one dollar" code=code_fifths mcp="Using Kenneth French's five US portfolios formed on investment (asset growth, value-weighted, monthly), what were the compound return and the annualized volatility per year of each fifth, from the slowest to the fastest growth, between July 1963 and December 2025?" %}

**The slowest fifth returned 3.5 points a year more than the fastest, 2.4 of them ahead of the market and 1.1 behind it.** The fast growers also had the roughest ride, with a volatility of 19.5% against 15.3% for the market. The three groups in between are close together, so this is mostly a story about the two ends.

You would expect the riskier group to earn more, and for shares against Treasury bills that holds. It doesn't hold between these groups, just as it didn't between [shares with a high and a low beta](/articles/capm-beta-test).

## Two Explanations That Agree on the Numbers

Sheridan Titman, John Wei and Feixue Xie noticed in [Capital Investments and Stock Returns](https://www.nber.org/papers/w9951){:target="_blank"} (2004) that companies lagged their benchmark after a large increase in capital spending. They connect it to 'empire building', managers who like a larger company more than a profitable one, which investors are slow to see through. It was stronger for companies with high cash flows and little debt, and it only showed up in years when hostile takeovers were less common. Michael Cooper, Huseyin Gulen and Michael Schill then used the growth of all assets in [Asset Growth and the Cross-Section of Stock Returns](https://doi.org/10.1111/j.1540-6261.2008.01370.x){:target="_blank"} (2008), and found that it predicts returns as well.

The other explanation needs no mistakes by anyone. A company builds what earns more than its cost of capital. When investors ask for a low return, more plans pass that test, so a lot of investment and a low expected return belong together. Eugene Fama and Kenneth French get there from the price of a share in [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (2015). For the same price, book value and expected earnings, they write, higher expected growth in book equity "implies a lower expected return". Money that goes into growth can't be paid out to shareholders.

If managers waste money or investors overlook something, I would expect it to be worst where fewer people are watching. That is where the gap is largest:

{% capture code_size %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# 25 value-weighted portfolios: five groups by market value, each with five groups by asset growth
both = toolkit.performance.get_fama_and_french_portfolios("size_investment_25", period="monthly").loc["1963-07":"2025-12"]


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


sizes = ["Smallest", "Second", "Middle", "Fourth", "Largest"]
periods = {"1963 to 2025": both, "1963 to 2013": both.loc[:"2013-12"], "2014 to 2025": both.loc["2014-01":]}
by_size = {
    period: pd.DataFrame({
        "Slowest": {size: per_year(sample.iloc[:, i * 5]) for i, size in enumerate(sizes)},
        "Fastest": {size: per_year(sample.iloc[:, i * 5 + 4]) for i, size in enumerate(sizes)},
    })
    for period, sample in periods.items()
}
```
{% endcapture %}
{% include ft-chart.html id="inv-size" src="/assets/data/article-charts.json" label="Compound return per year of US companies with the slowest and the fastest asset growth within five size groups, July 1963 to December 2025 and before and after the end of 2013" code=code_size mcp="Using Kenneth French's 25 US portfolios formed on size and investment (value-weighted, monthly), what was the compound return per year of the lowest and the highest investment portfolio within each size fifth between July 1963 and December 2025, and from January 2014?" %}

**Among the smallest companies the fast growers returned 6.3% a year and the slow ones 13.5%.** Among the largest it was 10.0% against 12.8%, and that difference could simply be chance. This fits the story of overlooked mistakes better, but small companies also tend to pay more for their capital, so it doesn't settle the matter.

The practical side is less open. The smallest fifth held about 600 fast-growing companies on average, with little trading in many of them. A large investor can avoid those, but can't do much more with them.

## The Factor Lost Money After 2013

Fama and French call their version CMA, for conservative minus aggressive. It buys the 30% of companies with the slowest growth and sells the 30% with the fastest, half in small and half in large companies. Their sample ends in December 2013, so the twelve years after it are a fair test:

{% capture code_factor %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# the investment factor of Fama and French
factor = monthly(toolkit.performance.get_factor_returns("CMA")["CMA"].loc["1963-07-01":"2025-12-31"])
value_of_one_dollar = (1 + factor).cumprod()
per_decade = factor.groupby(factor.index.year // 10 * 10).mean() * 12
before_and_after = {"to 2013": factor.loc[:"2013-12"].mean() * 12, "from 2014": factor.loc["2014-01":].mean() * 12}

# without the fall of the market from April 2000 to September 2002
without_the_fall = factor.drop(factor.loc["2000-04":"2002-09"].index).mean() * 12

# the same factor in other markets, from July 1990
markets = {"United States": factor.loc["1990-07":]}
for region in ("Europe", "Asia Pacific ex Japan", "Japan"):
    daily = toolkit.performance.get_factor_returns("CMA", region=region)["CMA"]
    markets[region] = monthly(daily.loc["1990-07-01":"2025-12-31"])
by_market = pd.DataFrame({
    name: {"Jul 1990 to 2013": returns.loc[:"2013-12"].mean() * 12, "2014 to 2025": returns.loc["2014-01":].mean() * 12}
    for name, returns in markets.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="inv-factor" src="/assets/data/article-charts.json" label="Value of one dollar in the US investment factor from 1963 to 2025, its average return by decade, and in four markets before and after 2013" code=code_factor mcp="What was the average return per year of Fama and French's investment factor CMA from July 1963 to December 2013 and from January 2014 to December 2025 in the United States, and from July 1990 in Europe, Japan and Asia Pacific ex Japan?" %}

**The factor earned 4.1% a year up to 2013 and lost 1.6% a year from 2014 to 2025.** The first number is too large to be chance. The loss after it isn't, but the drop from one to the other is larger than chance usually gives. So I can't say that slow growers will keep losing, and I also can't treat the old 4.1% as the number to expect.

Its best year in those twelve was 2022, when inflation was high and the Federal Reserve raised its interest rate quickly. The factor gained 27.7% that year, and all of that was gone again by the end of 2025.

Europe looks much the same, with 3.0% a year before 2014 and slightly less than nothing after. The rest of developed Asia kept about 1%, down from 4.7%. Japan never had a premium that was clearly more than chance. The decades in the second tab show that a long wait is normal for this factor, as the 1990s had also brought close to nothing.

## Amazon Was in the 'Wrong' Group for Eleven of Twelve Years

In the last tab of the chart on company size you can see where the turn came from. After 2013 the fast growers among the largest companies returned 16.9% a year and the slow ones 12.0%. Among the smallest companies the slow growers stayed ahead.

A few very large companies weigh heavily in that group, and Amazon is the clearest example. Next to it is Apple, and the limit above which a company joins the fastest fifth:

{% capture code_companies %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AMZN", "AAPL", "META", "GOOGL", "MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2012-01-01", end_date="2025-12-31", benchmark_ticker=None,
)

# growth of total assets per fiscal year
assets = toolkit.get_balance_sheet_statement().xs("Total Assets", level=1).T.astype(float)
assets.index = [int(str(year)) for year in assets.index]
asset_growth = assets.pct_change().loc[2013:2024]

# the growth that 80% of NYSE companies stay below; the sort of June uses the fiscal year before
limits = toolkit.performance.get_fama_and_french_breakpoints("investment")[80]
limits.index = [int(str(year)) - 1 for year in limits.index]
asset_growth["Limit of the fastest fifth"] = limits

# how often each company was above it, and what its shares returned per year from July 2014
years_above = asset_growth.drop(columns="Limit of the fastest fifth").gt(limits.loc[2013:2024], axis=0).sum()
returns = toolkit.get_historical_data(period="monthly")["Return"].loc["2014-07":"2025-12"]
return_per_year = (1 + returns).prod() ** (12 / len(returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="inv-companies" src="/assets/data/article-charts.json" label="Growth of total assets of Amazon and Apple per fiscal year from 2013 to 2024, with the limit of the fastest fifth of US companies" code=code_companies mcp="What were the total assets of Amazon and Apple per fiscal year from 2012 to 2024, and by how much did they grow each year?" %}

**Amazon grew its assets fast enough for the fastest fifth in eleven of these twelve years, and its shares returned 26.0% a year from July 2014.** The market returned 13.3% a year over the same period. A rule that sells fast growers was selling Amazon nearly all the way, and Meta in eight of the twelve years.

Apple shows that fast growth wasn't needed either. It passed the limit only once, and in 2024 its balance sheet was about the same size as six years earlier, partly because it [bought back so many of its own shares](/articles/buyback-yield-history). Its shares returned 25.3% a year. I picked these two knowing how it ended, so they explain the result without proving anything about the next twelve years.

## Much of It Is Value Under Another Name

A company with a low price for its book value often isn't expanding, because investors don't expect much from it. The investment factor and [the value factor](/articles/value-premium-drawdown) therefore hold many of the same shares:

{% capture code_value %}
```python
# pip install financetoolkit
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the investment factor (CMA), the value factor (HML) and the market, compounded into months
daily = toolkit.performance.get_factor_returns(["Mkt-RF", "HML", "CMA"]).loc["1963-07-01":"2025-12-31"]
factors = (1 + daily).groupby(daily.index.asfreq("M")).prod() - 1

value_of_one_dollar = (1 + factors[["CMA", "HML"]]).cumprod()
correlation = factors["CMA"].corr(factors["HML"])

# what each one earns per year on top of the market and the other
investment_after_value = sm.OLS(factors["CMA"], sm.add_constant(factors[["Mkt-RF", "HML"]])).fit().params["const"] * 12
value_after_investment = sm.OLS(factors["HML"], sm.add_constant(factors[["Mkt-RF", "CMA"]])).fit().params["const"] * 12
```
{% endcapture %}
{% include ft-chart.html id="inv-value" src="/assets/data/article-charts.json" label="Value of one dollar in the US investment factor and the US value factor from 1963 to 2025" code=code_value mcp="What was the correlation between the monthly returns of Fama and French's US factors CMA and HML from July 1963 to December 2025, and what would one dollar in each have become?" %}

The first trap is to count these two as separate ideas. **The correlation between them is 0.69, and the market and value together explain about half of the movements of the investment factor.** Fama and French went further and called value "redundant" once investment and profitability are in the model, at least in US data for 1963 to 2013. A portfolio with both factors is therefore less spread out than two names suggest. After 2013 both of them lost money, at about the same pace.

The second trap is the word 'investment'. Cooper, Gulen and Mihai Ion show that the factor [explains much less](https://ideas.repec.org/a/eee/jfinec/v151y2024ics0304405x23001861.html){:target="_blank"} when it is built on traditional measures of investment, or on measures that include intangibles. Most of the information sits in the growth of inventories and unpaid customer bills. Those can pile up when sales disappoint, which is a different thing than a new factory.

The third is one period. When [the dot-com bubble](/articles/dot-com-bubble-2000) burst, the fastest fifth lost 67.8% between April 2000 and September 2002 and the slowest 23.0%. Without those 30 months, out of 750, the factor earned 2.2% a year over the whole period and not 3.0%. That is still more than chance usually gives, but more than a quarter of it came from one fall.

## What This Means for a Factor Allocation

I would not put 4.1% a year in a return assumption for this factor. The average over all 62 years is 3.0%, before the costs of trading and of selling many small companies short, and the twelve years that Fama and French hadn't seen were negative. For a portfolio that also holds value, only the part that value doesn't explain is new. That was 2.1% a year over the whole period and close to nothing after 2013.

For risk the data is more useful. The fastest fifth moved by about 1.2% for every 1% of the market, so a portfolio with many fast growers needs a larger equity shock than the index. It also lost a third in the first nine months of 2022, when the market lost a quarter.

As a check on a single company I find asset growth more helpful than as a factor. When the balance sheet grows by 20% or 30% in a year, I want to know what was bought, how it was paid for and whether inventories grew faster than sales. Among small companies the average answer to those questions was poor. Among the largest the answer depended on the company, and the size of the gap between fast and slow growers in that group is what I would watch to see whether the old pattern returns.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly portfolios formed on investment and on size with investment, the yearly investment breakpoints, and the daily five factors for the US, Europe, Japan and Asia Pacific ex Japan. Balance sheets and share prices are from FinancialModelingPrep. Returns end on 31 December 2025, and the balance sheets with fiscal year 2024, the last one used in a sort before that date.

**How the series is built:** companies are sorted every June on the growth of total assets in the fiscal year that ended in the calendar year before, so the numbers were public by then. The limits between the groups come from companies on the New York Stock Exchange. Groups are weighted by market value and returns include dividends.

**What I did to it:** daily factors are compounded into months. Returns of portfolios and shares are compounded per year. Returns of the factors are the average month times twelve, because they buy and sell the same amount. When I say that something could be chance, the t-value is below 2, and the t-values are in the notes of the charts. The 2.1% that value doesn't explain is the constant of a regression on the market and the value factor.

**Limits:** the portfolios have no costs, taxes or fees. Total assets leave out most of what a company spends on research and brands, and they jump after a takeover. The limit of the fastest fifth depends on the year, from 11% growth in 2023 to 27% in 2021.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also measures [the exposure of a share to these factors](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama and Kenneth French, [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (Journal of Financial Economics, 2015). Kewei Hou, Chen Xue and Lu Zhang, [Digesting Anomalies: An Investment Approach](https://www.nber.org/papers/w18435){:target="_blank"} (Review of Financial Studies, 2015), a model built on the second explanation. Michael Cooper, Huseyin Gulen and Mihai Ion, [The Use of Asset Growth in Empirical Asset Pricing Models](https://ideas.repec.org/a/eee/jfinec/v151y2024ics0304405x23001861.html){:target="_blank"} (Journal of Financial Economics, 2024).

{% include ft-charts-script.html %}
