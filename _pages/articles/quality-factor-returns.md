---
title: "Quality Factor Returns: Do Profitable Companies Earn More?"
seo_title: "Quality Factor Returns: Profitable US Shares Since 1963"
date: 2027-12-09 15:00:00 +0100
last_modified_at: 2027-12-09
permalink: /articles/quality-factor-returns
excerpt: "One dollar in the most profitable fifth of US companies grew to $1,268 between July 1963 and the end of 2025, against $602 in the market and $127 in the least profitable fifth. Most of that gap comes from the weak companies, and a large quality fund only matched the S&P 500."
description: "Quality factor returns tested on US shares from 1963 to 2025: the most profitable fifth earned 12.1% a year, the market 10.8% and the least profitable 8.1%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Everyone can look up which companies are profitable, so their shares shouldn't be a bargain. For six decades they did better than the rest anyway, mostly because the unprofitable ones did so badly."
key_points:
  - "From July 1963 to December 2025 the most profitable fifth of US companies returned 12.1% a year, the market 10.8% and the least profitable fifth 8.1%."
  - "Profitable shares can still fall hard. The most profitable fifth lost 50.0% in 1973 and 1974, more than the 46.1% of the market."
  - "The profitability factor earned 3.5% a year up to 2013 and 2.3% from 2014 to 2025, and the second number could simply be chance."
cover:
  image: /assets/images/articles/quality-factor-returns/cover.jpg
  alt: "Painting of five men in black with white collars and wide hats around a table with a red carpet and an open book, with a servant without a hat standing behind them."
  credit: "Rembrandt, The Sampling Officials of the Amsterdam Drapers' Guild, 1662, Rijksmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Rembrandt_-_De_Staalmeesters-_het_college_van_staalmeesters_(waardijns)_van_het_Amsterdamse_lakenbereidersgilde_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Rembrandt"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar in the most profitable fifth of American companies grew to $1,268 between July 1963 and the end of 2025. In the market as a whole it became $602, and in the least profitable fifth $127.

Do profitable companies earn more for their shareholders? Over these 62 years they did, with 12.1% a year against 10.8% for the market. The larger part of the difference sits at the other end, as the least profitable companies returned only 8.1%. The advantage has also been smaller and less certain since 2014.

That is an odd result at first sight. Profits are public, so a good company should simply have a higher price, and more return should come with more risk. Both ideas hold up well for shares as a whole, which returned far more than the 4.4% a year of Treasury bills. I only test whether profit separates one share from the next, and this says nothing about holding fewer shares. I use Kenneth French's portfolios of US companies from July 1963, his factors for Europe, Japan and the rest of developed Asia from July 1990 and two quality funds, all to December 2025.

## Most of the Gap Comes From the Weak Companies

'Quality' is a loose word. Robert Novy-Marx made it measurable in [The Other Side of Value](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"} (2013) with gross profit divided by assets, and found that it said about as much about later returns as the valuation of a company does. Eugene Fama and Kenneth French added a similar measure to their model in [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (2015). They take the operating profit after interest and divide it by book equity.

Every June all US companies are sorted on that number. The least profitable fifth is clearly different from the other four:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's US shares in five value-weighted groups by operating profitability
names = ["Least profitable", "Second", "Middle", "Fourth", "Most profitable"]
fifths = toolkit.performance.get_fama_and_french_portfolios("operating_profitability_5", period="monthly").loc["1963-07":"2025-12"]
fifths.columns = names

# the market and one-month Treasury bills from the daily factors, compounded into months
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
groups = fifths.assign(Market=factors["Mkt-RF"] + factors["RF"])

# compound return and volatility per year, and the value of one dollar
return_per_year = (1 + groups).prod() ** (12 / len(groups)) - 1
volatility = groups.std() * 12**0.5
value_of_one_dollar = (1 + groups).cumprod()

# the return per year that market risk doesn't explain
alpha = {
    name: sm.OLS(fifths[name] - factors["RF"], sm.add_constant(factors["Mkt-RF"])).fit().params["const"] * 12
    for name in names
}

# the same groups with the same weight for every company
equal = toolkit.performance.get_fama_and_french_portfolios("operating_profitability_5", period="monthly", weighting="equal").loc["1963-07":"2025-12"]
equal.columns = names
equal_return_per_year = (1 + equal).prod() ** (12 / len(equal)) - 1
```
{% endcapture %}
{% include ft-chart.html id="qf-fifths" src="/assets/data/article-charts.json" label="Compound return and volatility per year of five groups of US shares sorted on operating profitability and of the market, July 1963 to December 2025, and the value of one dollar" code=code_fifths mcp="Using Kenneth French's five US portfolios formed on operating profitability (value-weighted, monthly), what were the compound return and the annualized volatility per year of each fifth, from the least to the most profitable, between July 1963 and December 2025?" %}

**The most profitable fifth was 1.3 points a year ahead of the market and the least profitable fifth 2.7 points behind it.** The weak companies also had the roughest ride, with a volatility of 19.6% against 15.4% for the most profitable ones, which was about the same as the market.

Shares as a group did reward their owners for the risk, but the extra risk of these weak companies wasn't paid for. It is the same picture as with [the calmest and the wildest shares](/articles/low-volatility-anomaly), and the two overlap a lot, because wild shares often belong to companies that earn little.

## A High Price Needs a Profit Behind It

The theory for this is older than the factor. A share is worth the dividends it will pay. If two companies have the same price and the same book value, and one of them is expected to earn more, its buyers get more for their money. Fama and French write that "higher expected earnings imply a higher expected return" when everything else stays the same.

This only works at the same price. A profitable company that costs twice as much isn't necessarily a better deal, which is the sum that [the Gordon growth model](/articles/gordon-growth-model-test) makes. To get closer to this, the next chart first sorts all shares on their book value for the price and then compares the most and the least profitable ones within each group:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# 25 value-weighted portfolios: five groups by book-to-market, each with five groups by operating profitability
both = toolkit.performance.get_fama_and_french_portfolios(
    "book_to_market_operating_profitability_25", period="monthly"
).loc["1963-07":"2025-12"]


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


valuations = ["Most expensive", "Second", "Middle", "Fourth", "Cheapest"]
same_price = pd.DataFrame({
    "Least profitable": {name: per_year(both.iloc[:, i * 5]) for i, name in enumerate(valuations)},
    "Most profitable": {name: per_year(both.iloc[:, i * 5 + 4]) for i, name in enumerate(valuations)},
})
```
{% endcapture %}
{% include ft-chart.html id="qf-price" src="/assets/data/article-charts.json" label="Compound return per year of the least and the most profitable US companies within five valuation groups, July 1963 to December 2025" code=code_price mcp="Using Kenneth French's 25 US portfolios formed on book-to-market and operating profitability (value-weighted, monthly), what was the compound return per year of the lowest and the highest profitability portfolio within each book-to-market fifth between July 1963 and December 2025?" %}

**Expensive companies with the lowest profits returned 3.4% a year, which is less than Treasury bills, and expensive companies with the highest profits 11.6%.** Investors paid a high price for both. In one case the profits were there already, and in the other they still had to come.

Among the cheapest shares profit made no difference, with about 12% a year for both groups. I wouldn't lean on that one too much, since only 28 companies on average were very cheap and very profitable at the same time. In the three groups in between, the profitable companies were ahead by 4 to 7 points a year.

## Profitable Shares Still Lost Half in 1973 and 1974

Quality is often sold as a safe place for when markets fall. In some falls that worked very well, and in others it didn't work at all:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


fifths = toolkit.performance.get_fama_and_french_portfolios("operating_profitability_5", period="monthly").loc["1963-07":"2025-12"]
factors = monthly(toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"])
shares = pd.DataFrame({
    "Most profitable": fifths["Hi 20"],
    "Market": factors["Mkt-RF"] + factors["RF"],
    "Least profitable": fifths["Lo 20"],
})

# six falls, from the month-end high of the market to its month-end low
falls = {
    "1973-74": ("1973-01", "1974-09"),
    "1987": ("1987-09", "1987-11"),
    "2000-02": ("2000-04", "2002-09"),
    "2007-09": ("2007-11", "2009-02"),
    "2020": ("2020-02", "2020-03"),
    "2022": ("2022-01", "2022-09"),
}
returns_in_falls = pd.DataFrame({name: (1 + shares.loc[start:end]).prod() - 1 for name, (start, end) in falls.items()}).T

# the value of 100 dollars from the end of 1997
around_the_bubble = 100 * (1 + shares.loc["1998-01":"2003-12"]).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="qf-falls" src="/assets/data/article-charts.json" label="Return of the most and the least profitable fifth of US companies and the market over six market falls, and the value of 100 dollars from 1997 to 2003" code=code_falls mcp="Using Kenneth French's five US portfolios formed on operating profitability (value-weighted, monthly), what did the least and the most profitable fifth return from April 2000 to September 2002, from November 2007 to February 2009 and from January 1973 to September 1974?" %}

**In 1973 and 1974 the most profitable fifth lost 50.0%, more than the market and much more than the least profitable fifth.** It also fell more than the market in 1987. In the four falls from 2000 onwards it held up better, and the largest difference was after [the dot-com bubble](/articles/dot-com-bubble-2000), when it lost 36.4% and the unprofitable companies 72.9%.

That last one has a story before it, which is in the second tab. From 1998 to February 2000 the least profitable fifth doubled, while the most profitable one gained 41.5%. Anyone with a portfolio of solid companies looked rather foolish for two years. By the end of 2003 they had $130 left of every $100, and the buyer of the unprofitable ones $91.

I would therefore not call quality a hedge. It protects when the fall starts with companies that make little money, and much less when the expensive and profitable ones are part of the problem.

## The Premium Was Smaller After 2013

Fama and French turned the pattern into a factor that they call RMW, for robust minus weak. It buys the 30% most profitable companies and sells the 30% least profitable, half in small and half in large companies. Their sample ends in December 2013, which leaves twelve years that they hadn't seen when they wrote the article:

{% capture code_factor %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# the profitability factor of Fama and French
factor = monthly(toolkit.performance.get_factor_returns("RMW")["RMW"].loc["1963-07-01":"2025-12-31"])
value_of_one_dollar = (1 + factor).cumprod()
per_decade = factor.groupby(factor.index.year // 10 * 10).mean() * 12
before_and_after = {"to 2013": factor.loc[:"2013-12"].mean() * 12, "from 2014": factor.loc["2014-01":].mean() * 12}

# without the fall of April 2000 to September 2002
without_the_fall = factor.drop(factor.loc["2000-04":"2002-09"].index).mean() * 12

# the same factor in other markets, from July 1990
markets = {"United States": factor.loc["1990-07":]}
for region in ("Europe", "Asia Pacific ex Japan", "Japan"):
    daily = toolkit.performance.get_factor_returns("RMW", region=region)["RMW"]
    markets[region] = monthly(daily.loc["1990-07-01":"2025-12-31"])
by_market = pd.DataFrame({
    name: {"Jul 1990 to 2013": returns.loc[:"2013-12"].mean() * 12, "2014 to 2025": returns.loc["2014-01":].mean() * 12}
    for name, returns in markets.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="qf-factor" src="/assets/data/article-charts.json" label="Value of one dollar in the US profitability factor from 1963 to 2025, its average return by decade, and in four markets before and after 2013" code=code_factor mcp="What was the average return per year of Fama and French's profitability factor RMW from July 1963 to December 2013 and from January 2014 to December 2025 in the United States, and from July 1990 in Europe, Japan and Asia Pacific ex Japan?" %}

**The factor earned 3.5% a year up to 2013 and 2.3% in the twelve years after.** The first number is too large to be chance. The second one isn't, and the difference between the two could be chance as well, so the data doesn't show that the premium has gone. The plain gap between the most and the least profitable fifth even got wider after 2013, at 4.9 points a year against 2.5, as the factor also counts small companies for half and those did worse.

The other markets are similar. The premium in Europe went to 1.7% a year from 5.0%, while the rest of developed Asia hardly changed at a bit over 4%. Japan is the exception, because profitable companies never had a clear lead there, not even before 2014.

The decades in the second tab show how uneven this is. The factor returned 9.3% a year in the 2000s and slightly less than nothing in the 1970s. Its worst fall was 39.0%, from August 1998 to February 2000.

## A Quality Fund Only Matched the Index

French's portfolios exist on paper. The iShares MSCI USA Quality Factor ETF (QUAL) is a real fund from July 2013, and it picks companies with a [high return on equity, stable earnings and low debt](https://www.ishares.com/us/products/256101/ishares-msci-usa-quality-factor-etf){:target="_blank"}. Next to a fund on the S&P 500 and French's most profitable fifth:

{% capture code_funds %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(
    ["QUAL", "SPY", "IWQU.L", "IWDA.L"], api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2013-07-01", end_date="2025-12-31", benchmark_ticker=None,
)

# monthly returns of the funds with dividends
funds = toolkit.get_historical_data(period="monthly")["Return"]
fifths = toolkit.performance.get_fama_and_french_portfolios("operating_profitability_5", period="monthly")


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


america = funds[["QUAL", "SPY"]].assign(French=fifths["Hi 20"]).loc["2013-08":"2025-12"]
world = funds[["IWQU.L", "IWDA.L"]].loc["2014-11":"2025-12"]
value_of_100 = {"United States": 100 * (1 + america).cumprod(), "World": 100 * (1 + world).cumprod()}
return_per_year = {"United States": per_year(america), "World": per_year(world)}
```
{% endcapture %}
{% include ft-chart.html id="qf-funds" src="/assets/data/article-charts.json" label="Value of 100 dollars in quality funds and index funds for the United States from July 2013 and the world from October 2014 to December 2025" code=code_funds mcp="What was the compound annual growth rate with dividends of QUAL and SPY from the end of July 2013 to the end of December 2025, and of IWQU.L and IWDA.L from the end of October 2014 to the end of December 2025?" %}

**QUAL returned 14.0% a year and the S&P 500 fund 13.9%, while French's most profitable fifth made 15.6% on paper.** The world version of the fund ended slightly behind its index fund, with 10.7% against 10.9%. In the first nine months of 2022 QUAL lost 27.8% and the S&P 500 fund 23.9%.

The first trap is therefore the name. This fund uses a different measure than French, only buys large and mid-sized companies and doesn't sell the weak ones, which is where most of the gap came from. It only moved by about 0.2% for every 1% that the profitability factor made. Two funds with 'quality' in their name can hold quite different companies.

The second trap is one period. Leaving out the 30 months of the dot-com fall, out of 750, brings the factor down to 2.0% a year from 3.3%. That is still more than chance usually gives, but a large part of 62 years was earned in those months.

The third is company size. French gives large companies more weight, as an index does. With the same weight for every company, the gap between the most and the least profitable fifth shrinks to 2.1 points a year from 4.0, and then it could simply be chance. The least profitable group had 1,353 companies at the end of 2025 and the most profitable one 365, so there are many small firms in it, and a few of those do very well.

## What This Means for a Quality Allocation

Most of what profitability earned in this data came from staying away from the weakest companies, and the expensive ones without profits in particular. The most profitable fifth was 1.3 points a year ahead of the market, before costs, and a fund that tried to collect something similar ended level with its index. In a return assumption I would give such a fund the return of the index, and treat anything above it as a bonus.

Nobody has a settled explanation for the premium either. Cliff Asness, Andrea Frazzini and Lasse Pedersen looked at a wider definition of quality in 25 countries, and they write that they [can't tie its returns to risk](https://www.aqr.com/Insights/Research/Working-Paper/Quality-Minus-Junk){:target="_blank"}. If investors simply underestimate how long good companies stay good, the premium could get smaller once enough of them know about it. [Profit margins do fall back](/articles/profit-margins-mean-reversion) over time, but that takes many years.

When it comes to risk, a quality portfolio should get the same equity shock as the market. It had about the same volatility, lost half of its value in 1973 and 1974 and more than 40% between 2007 and 2009. The best use of profitability that I see here is as a check on price. If a share is expensive, I want to know whether the profits are there already, and within the expensive fifth that question was worth 8 points a year.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly portfolios formed on operating profitability and on book-to-market with operating profitability, and the daily five factors for the US, Europe, Japan and Asia Pacific ex Japan. Prices of QUAL, SPY, IWQU and IWDA are from FinancialModelingPrep. Everything ends on 31 December 2025.

**How the series is built:** companies are sorted every June on the accounts of the fiscal year that ended in the calendar year before, so the numbers were public by then. Operating profitability is sales minus the cost of goods sold, overhead and interest, divided by book equity. Groups are weighted by market value and returns include dividends.

**What I did to it:** daily factors are compounded into months. Returns of portfolios and funds are compounded per year. Returns of the factor are the average month times twelve, because it buys and sells the same amount. When I say that something could be chance, the t-value is below 2, and the t-values are in the notes of the charts.

**Limits:** the portfolios have no costs, taxes or fees. Book equity is a weak base for companies that buy back many shares or spend a lot on research and brands. The factor also sells small unprofitable companies short, which is expensive in practice. The funds cover little more than twelve years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also calculates [gross and operating profitability](/projects/financetoolkit/docs/ratios) for a single company. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert Novy-Marx, [The Other Side of Value: The Gross Profitability Premium](https://mysimon.rochester.edu/novy-marx/research/OSoV.pdf){:target="_blank"} (Journal of Financial Economics, 2013). Eugene Fama and Kenneth French, [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (Journal of Financial Economics, 2015). Cliff Asness, Andrea Frazzini and Lasse Pedersen, [Quality Minus Junk](https://doi.org/10.1007/s11142-018-9470-2){:target="_blank"} (Review of Accounting Studies, 2019).

{% include ft-charts-script.html %}
