---
title: "The Size Effect After Its Discovery"
seo_title: "Small Cap Effect: Did It Disappear After Banz (1981)?"
date: 2027-06-08 15:00:00 +0200
last_modified_at: 2027-01-28
permalink: /articles/small-cap-effect
excerpt: "Small US companies beat large ones by about 3.5% a year before the size effect was published in 1981, and by almost nothing in the 45 years after it. Much of the early lead came in January."
description: "The small cap effect tested from 1926 to 2025: small US shares beat large ones by about 3.5% a year before Banz published it in 1981, and hardly at all after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "In 1981 Rolf Banz showed that small companies had earned more than the capital asset pricing model allows. Size became a standard factor in finance, and in the United States it hardly paid after that."
key_points:
  - "Before the size effect was published in March 1981, small US companies beat large ones by about 3.5% a year. In the almost 45 years since, their lead was close to zero, small enough to be chance."
  - "Much of the early record came from the five years just before the article and from the month of January."
  - "Outside the United States small companies have trailed large ones since 1990 as well. The smallest tenth of US shares still earned close to 10% a year after 1981, but the largest earned more."
cover:
  image: /assets/images/articles/small-cap-effect/cover.jpg
  alt: "Black-and-white photograph of the wooden shelves of a small general store, stacked with paraffin lanterns, boxes of shotgun shells, bins of nails and bolts, folded paper bags and tin cans."
  credit: "General store interior, Moundville, Alabama, Walker Evans, July 1936, public domain (Farm Security Administration, Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:General_store_interior_Alabama_Walker_Evans.jpg"
  position: "50% 45%"
  creator: "Walker Evans"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 1926 and early 1981, a portfolio that bought small US companies and sold large ones returned about 3.5% a year. In March 1981 Rolf Banz published the pattern in the Journal of Financial Economics, and in the almost 45 years that followed the same portfolio returned close to nothing.

Did the size effect disappear after it was discovered? Small companies are riskier than large ones, so finance expects them to earn more, and over the full century they did, if only by a thin margin. Hardly any of that came after the article. Much of the early record came from the five years just before it and from the month of January, and outside the United States small companies have trailed large ones as well. Size is one of the standard factors, which are traits used to explain returns. Risk models, cost-of-equity estimates and fund benchmarks all use it, so it matters whether it still comes with a higher return.

The test covers the lead of small companies over large ones, with size measured by market value and before costs. It doesn't say that small companies were a poor investment, because even the smallest tenth of US shares returned close to 10% a year after 1981. It just earned less than the largest tenth. I use Kenneth French's portfolios of US shares sorted on size from 1926 to 2025, and his size factors for the developed markets outside the United States from 1990.

## Over a Century, Small Shares Beat Large Ones by a Thin Margin

[Rolf Banz](https://doi.org/10.1016/0304-405X(81)90018-0){:target="_blank"} looked at companies on the New York Stock Exchange and found that the smallest ones had earned more than they should have under the capital asset pricing model, the textbook model of risk and return. In that model a share is expected to earn more only if it carries more market risk, which means that it swings more with the market as a whole. [Marc Reinganum](https://doi.org/10.1016/0304-405X(81)90019-2){:target="_blank"} found the same in the same issue of the journal. It was one of the first cracks in the model, and Eugene Fama and Kenneth French later turned it into a factor called SMB, for small minus big, in [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"} (1993).

The factor is a paper portfolio. Every June all US shares are split into a small and a large half by market value, and the portfolio buys the small half and sells the large half. Followed from 1926, it made money in long stretches and gave much of it back in others:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])

# the size premium: the three small portfolios minus the three large ones, as in Fama and French's SMB
small = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)
large = six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)
premium = small - large

# the value of one dollar, its fall below the earlier high, the average per year with its t-value, and per decade
value_of_one_dollar = (1 + premium).cumprod()
fall_from_high = value_of_one_dollar / value_of_one_dollar.cummax() - 1
average_per_year = premium.mean() * 12
t_value = premium.mean() / (premium.std() / np.sqrt(len(premium)))
per_decade = premium.groupby(premium.index.year // 10 * 10).mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="sz-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the US size premium, June 1926 to December 2025, its fall below the earlier high and its average return per year per decade" code=code_growth mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, daily), what was the average return per year of the three small portfolios minus the three large ones in each decade from July 1926 to December 2025, and what was one dollar in it worth at the end?" %}

**Over the whole century small companies returned about 2% a year more than large ones.** That sounds like a reward for their risk, but the premium swings so much from month to month that even 99 years of data can't tell it apart from chance. It also came in bursts. One dollar put into it in 1926 had grown about sixfold by 1983, then lost more than half its value by 1999, and only got back to its 1983 level in 2021. In most decades since the 1980s it earned close to nothing or lost money.

## The Smallest Companies Led Before 1981 and Trailed After It

The premium above comes from splitting the market into two halves. Banz's point was about the smallest companies, so it helps to sort the market into ten groups by size, from the smallest tenth to the largest, and compare them before and after his article:

{% capture code_deciles %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def compound(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# Kenneth French's ten portfolios formed on size, from the smallest tenth (Lo 10) to the largest (Hi 10)
deciles = monthly(toolkit.performance.get_fama_and_french_portfolios("size_10").loc[:"2025-12-31"])
deciles = deciles[["Lo 10", "Dec 2", "Dec 3", "Dec 4", "Dec 5", "Dec 6", "Dec 7", "Dec 8", "Dec 9", "Hi 10"]]

# the compound return per year of each tenth before and after Banz's article of March 1981
by_decile = pd.DataFrame({
    "Jul 1926 to Feb 1981": deciles.loc["1926-07":"1981-02"].apply(compound),
    "Mar 1981 to Dec 2025": deciles.loc["1981-03":"2025-12"].apply(compound),
})
```
{% endcapture %}
{% include ft-chart.html id="sz-deciles" src="/assets/data/article-charts.json" label="Compound return per year of ten portfolios of US shares sorted on market value, July 1926 to February 1981 and March 1981 to December 2025" code=code_deciles mcp="Using Kenneth French's ten US portfolios formed on size (value-weighted, daily), what was the compound return per year of each tenth, from the smallest to the largest, between July 1926 and February 1981 and between March 1981 and December 2025?" %}

**Before 1981 smaller companies broadly earned more, and after it the smallest tenth earned the least of all ten.** Before the article the smallest tenth returned about 14% a year against about 8.5% for the largest, which is the pattern Banz described. After it the order mostly reversed, and that change is too large to be chance. Small companies still did well after 1981, but large ones did better.

## After the Article the Premium Almost Vanished

The usual explanation for a pattern that fades is that it was published and traded away. David McLean and Jeffrey Pontiff found in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016) that published anomalies, patterns in returns that the models don't explain, earned 58% less after publication. For size, the record splits at March 1981, and the five years just before it stand out:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def t_value(returns):
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


# the size premium from the six portfolios on size and book-to-market, as in Fama and French's SMB
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])
premium = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1) - six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

# the smallest tenth minus the largest, from the ten portfolios formed on size
deciles = monthly(toolkit.performance.get_fama_and_french_portfolios("size_10").loc[:"2025-12-31"])
spread = deciles["Lo 10"] - deciles["Hi 10"]

# the market's return above the one-month Treasury bill, for the CAPM adjustment
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"]
market_excess = monthly(factors["Mkt-RF"] + factors["RF"]) - monthly(factors["RF"])

periods = {}
for start, end in [("1926-07", "1975-12"), ("1976-01", "1981-02"), ("1981-03", "1999-12"), ("2000-01", "2025-12")]:
    periods[f"{start} to {end}"] = {
        "Size premium": premium.loc[start:end].mean() * 12,
        "t-value": t_value(premium.loc[start:end]),
        "Smallest minus largest tenth": spread.loc[start:end].mean() * 12,
    }
periods = pd.DataFrame(periods).T

# before and after March 1981, and the premium after adjusting for its beta with the CAPM
for start, end in [("1926-07", "1981-02"), ("1981-03", "2025-12")]:
    returns, market = premium.loc[start:end], market_excess.loc[start:end]
    beta = returns.cov(market) / market.var()
    alpha_per_year = (returns - beta * market).mean() * 12
    print(start, end, returns.mean() * 12, t_value(returns), beta, alpha_per_year)

# is the drop after March 1981 too large to be chance? The t-value of the difference
for returns in [premium, spread]:
    before, after = returns.loc[:"1981-02"], returns.loc["1981-03":]
    print((before.mean() - after.mean()) / np.sqrt(before.var() / len(before) + after.var() / len(after)))
```
{% endcapture %}
{% include ft-chart.html id="sz-periods" src="/assets/data/article-charts.json" label="Average return per year of the US size premium and of the smallest minus the largest tenth of US shares in four periods between July 1926 and December 2025" code=code_periods mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, daily), what was the average return per year of the three small portfolios minus the three large ones from July 1926 to December 1975, January 1976 to February 1981, March 1981 to December 1999 and January 2000 to December 2025?" %}

**After March 1981 the size premium was about 0.2% a year, against 3.5% before.** The early figure is too large to be chance and the later one isn't. The drop between the two could still be chance, however, so these years can't prove that the article ended the premium. They only show that it has been hard to find since.

The record before publication leaned on a short stretch. From 1926 to 1975 the premium was about 2% a year, which could simply be chance. Then, in the five years to February 1981, it was about 14% a year, enough to double the dollar of 1926 in that time alone. Anyone who tested the idea at the end of the 1970s therefore saw it at its very best.

Small companies also move more with the market as a whole, and Banz's claim was that this extra market risk, which finance calls beta, did not explain their higher return. In French's version of the premium, beta does explain a good part of it. Once the extra market risk is taken into account, the premium before 1981 is too small to tell apart from chance.

## Small Shares Trailed in Other Markets Too

If small companies earned more for a reason that holds everywhere, it should show up outside the United States as well, where French's data begins in 1990:

{% capture code_regions %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# the US size premium from the six portfolios on size and book-to-market, as in Fama and French's SMB
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])
premium = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1) - six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

# French's SMB factor of four regions outside the United States, in US dollars
regions = pd.DataFrame({"United States": premium.loc["1990-07":]})
for name in ["Developed ex US", "Europe", "Japan", "Asia Pacific ex Japan"]:
    regions[name] = monthly(toolkit.performance.get_factor_returns("SMB", region=name).loc[:"2025-12-31"]["SMB"])

value_of_one_dollar = (1 + regions).cumprod()
table = pd.DataFrame({
    "Average per year": regions.mean() * 12,
    "t-value": regions.mean() / (regions.std() / np.sqrt(len(regions))),
})
```
{% endcapture %}
{% include ft-chart.html id="sz-regions" src="/assets/data/article-charts.json" label="Value of one dollar in the size premium of the United States and of the developed markets outside it, June 1990 to December 2025, and the average premium in five markets" code=code_regions mcp="Using Kenneth French's factor returns by region, what was the average return per year of the size factor SMB of the Developed ex US region, Europe, Japan and Asia Pacific ex Japan between July 1990 and December 2025?" %}

**Since 1990 small companies trailed large ones in the developed markets outside the United States, by about 1% a year.** Over the same years they were slightly ahead in the United States, and both differences are small enough to be chance. Small companies trailed in Europe and in Japan as well, and by the most in Asia Pacific outside Japan, the only market where the gap is too large to be chance.

All of these years come after Banz's article, so the result fits the US record after 1981. It gives little support to the idea that being small is by itself a risk that pays.

## Most of the Early Premium Came in January

There are two traps in the early record. The first is the calendar, because [Donald Keim](https://doi.org/10.1016/0304-405X(83)90025-9){:target="_blank"} showed in 1983 that much of the size effect came in January. French's data shows how much of the early record rests on that one month:

{% capture code_january %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def compound(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# the size premium from the six portfolios on size and book-to-market, as in Fama and French's SMB
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])
premium = six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1) - six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)

january = {}
for start, end in [("1926-07", "1981-02"), ("1981-03", "2025-12")]:
    returns = premium.loc[start:end]
    january[f"{start} to {end}"] = {
        "January": returns[returns.index.month == 1].mean(),
        "Other eleven months": returns[returns.index.month != 1].mean() * 11,
    }
january = pd.DataFrame(january)

before = premium.loc[:"1981-02"]
share_in_january = before[before.index.month == 1].sum() / before.sum()

# the second trap: the smallest tenth with value weights and with equal weights, compounded from daily returns
value_weighted = monthly(toolkit.performance.get_fama_and_french_portfolios("size_10").loc[:"1981-02-28"])["Lo 10"]
equal_weighted = monthly(toolkit.performance.get_fama_and_french_portfolios("size_10", weighting="equal").loc[:"1981-02-28"])["Lo 10"]
smallest_tenth = {"Value-weighted": compound(value_weighted), "Equal-weighted": compound(equal_weighted)}
```
{% endcapture %}
{% include ft-chart.html id="sz-january" src="/assets/data/article-charts.json" label="Average return of the US size premium in January and in the other eleven months, July 1926 to February 1981 and March 1981 to December 2025" code=code_january mcp="Using Kenneth French's six US portfolios on size and book-to-market (value-weighted, daily), what was the average January return of the three small portfolios minus the three large ones, and the sum of the averages of the other eleven months, from July 1926 to February 1981 and from March 1981 to December 2025?" %}

**Before March 1981, about nine tenths of the size premium came in January.** In the average January small companies beat large ones by about 3%, far too much to be chance, and over the other eleven months together they hardly did. After 1981 most of the January lead was gone as well.

The second trap is how the return is measured. If every company in the smallest tenth gets the same weight, instead of a weight by its market value, and the return is compounded from daily prices, that tenth shows more than five times the return before 1981. [Marshall Blume and Robert Stambaugh](https://doi.org/10.1016/0304-405X(83)90056-9){:target="_blank"} showed in 1983 why. The price of a tiny share bounces between what buyers bid and the higher price sellers ask, and that bouncing inflates returns computed this way. Any backtest of small caps built on daily equal-weighted returns carries this bias.

Next to that, nobody can hold the portfolio the way it is drawn up on paper. It sells large companies short (it sells borrowed shares, to buy them back later), trades once a year and pays no costs, and costs are highest in the smallest shares, where the effect was strongest. A small-cap fund holds only the small companies, so it moves with the market and gets the lead of small companies over large ones on top, and after 1981 that lead was close to zero before costs.

## What This Means for a Size Allocation

Small companies are expected to earn more than large ones because they are riskier, and over the full century US small companies did, by a thin margin. Almost all of that came before March 1981, much of it in January and in the five years just before the article. Since then their lead has been close to zero in the United States and below zero outside it.

When estimating a company's cost of equity, the return its shareholders expect, that argues against adding a size premium by default. A premium taken from the full US history mostly reflects the 1930s and the late 1970s, and the data after 1981 can't tell it apart from zero. That is not proof that the premium is gone, because it would take many more years to rule out a small one. In a factor model SMB is still useful for measuring how much a portfolio moves with small companies, because they move together, but it doesn't come with a reliable return.

What I would watch next is the size premium among profitable companies only. [Clifford Asness and co-authors](https://doi.org/10.1016/j.jfineco.2018.05.006){:target="_blank"} (2018) found that size pays again once the weakest, least profitable small companies are taken out, which is a different claim from the one tested here. The test covers one way of measuring size, market value, and Kenneth French's portfolios before costs. It can't say whether size works inside other factors, or whether a premium that is hard to see in the data will come back.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and book-to-market](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios.html){:target="_blank"}, of the portfolios formed on size and of the Fama/French factors from July 1926 to December 2025, and of the Fama/French 3 factors of Developed ex US, Europe, Japan and Asia Pacific ex Japan from July 1990 to December 2025.

**How the series is built:** at the end of each June French sorts all shares on the NYSE, AMEX and NASDAQ on market value. For the six portfolios, small and large are split at the median market value of the NYSE, and each half is split again into cheap, middle and expensive shares on book value for the price. For the ten size portfolios the breakpoints are the tenths of NYSE market values. The portfolios are value-weighted unless the text says otherwise and include shares that were later delisted. The regional factors are built the same way per region, in US dollars.

**What I did to it:** I compounded the daily returns into months. The size premium is the average of the three small portfolios minus the average of the three large ones, which is how SMB is defined. Returns per year are the average monthly return times twelve, and the growth of one dollar compounds the monthly premium from the end of June 1926. I split the data at March 1981, the month Banz's article appeared. The CAPM adjustment uses the market's return above the one-month Treasury bill. For the regions outside the United States I used French's SMB factor itself.

**Limits:** the premium is a paper portfolio that sells shares short and pays no costs, taxes or borrowing fees. Banz used his own sample and method, so the figures before 1981 are French's data for those years and not a copy of his test. Where the text says that a result could simply be chance, its t-value is below 2. The t-values are in the notes of the charts and use plain standard errors of the monthly returns. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Rolf Banz, [The Relationship Between Return and Market Value of Common Stocks](https://doi.org/10.1016/0304-405X(81)90018-0){:target="_blank"} (Journal of Financial Economics, 1981). Donald Keim, [Size-Related Anomalies and Stock Return Seasonality: Further Empirical Evidence](https://doi.org/10.1016/0304-405X(83)90025-9){:target="_blank"} (Journal of Financial Economics, 1983). Clifford Asness, Andrea Frazzini, Ronen Israel, Tobias Moskowitz and Lasse Pedersen, [Size Matters, If You Control Your Junk](https://doi.org/10.1016/j.jfineco.2018.05.006){:target="_blank"} (Journal of Financial Economics, 2018).

{% include ft-charts-script.html %}
