---
title: "The Size Effect After Its Discovery"
seo_title: "Small Cap Effect: Did It Disappear After Banz (1981)?"
date: 2027-01-28 15:00:00 +0100
last_modified_at: 2027-01-28
permalink: /articles/small-cap-effect
excerpt: "Small US companies beat large ones by 3.5% a year between 1926 and the publication of the size effect in March 1981, and by 0.2% a year in the almost 45 years after it. Before 1981, 91% of the premium came in January."
description: "The small cap effect tested from 1926 to 2025: small US shares beat large ones by 3.5% a year before Banz published it in 1981 and by 0.2% a year after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "In 1981 Rolf Banz showed that small companies had earned more than the capital asset pricing model allows. Size became a standard factor in finance, and in the United States it hardly paid after that."
key_points:
  - "Between July 1926 and February 1981 small US companies returned 3.5% a year more than large ones, a difference too large to be chance. From March 1981 to December 2025 the gap was 0.2% a year, which could simply be chance."
  - "The five years before publication carried the early record: from January 1976 to February 1981 the premium was 14.4% a year, and small companies returned 31.7% a year against 15.7% for large ones."
  - "The limit is January: 91% of the premium before 1981 came in that one month, and from July 1990 to December 2025 the premium was below zero in the developed markets outside the United States."
cover:
  image: /assets/images/articles/small-cap-effect/cover.jpg
  alt: "Black-and-white photograph of the wooden shelves of a small general store, stacked with paraffin lanterns, boxes of shotgun shells, bins of nails and bolts, folded paper bags and tin cans."
  credit: "General store interior, Moundville, Alabama, Walker Evans, July 1936, public domain (Farm Security Administration, Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:General_store_interior_Alabama_Walker_Evans.jpg"
  position: "50% 45%"
  creator: "Walker Evans"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between July 1926 and February 1981, a portfolio that bought small US companies and sold large ones returned 3.5% a year. In March 1981 Rolf Banz published the pattern in the Journal of Financial Economics, and in the almost 45 years that followed the same portfolio returned 0.2% a year.

Did the size effect disappear after it was discovered? Small companies are riskier than large ones, so they are expected to earn more, and over the 99 years to the end of 2025 they did, by 2.0% a year. Hardly any of that came after the article, and the 0.2% since then could simply be chance. Most of the early record came from the five years just before the article and from the month of January. Size is one of the standard factors in risk models, cost-of-equity estimates and fund benchmarks, so it matters whether it still comes with a higher return.

The test covers the lead of small companies over large ones, with size measured by market value and before costs. It doesn't say that small companies were a poor investment, because even the smallest tenth returned 9.8% a year after March 1981. I use the daily returns of Kenneth French's portfolios of US shares sorted on size from July 1926 to December 2025, and his size factors for the developed markets outside the United States from July 1990.

## Small Shares Beat Large Ones by 2.0% a Year Over 99 Years

[Rolf Banz](https://doi.org/10.1016/0304-405X(81)90018-0){:target="_blank"} looked at companies on the New York Stock Exchange and found that the smallest ones had earned more than the capital asset pricing model allows for their beta. [Marc Reinganum](https://doi.org/10.1016/0304-405X(81)90019-2){:target="_blank"} found the same in the same issue of the journal. It was one of the first cracks in the CAPM, and Eugene Fama and Kenneth French later turned it into a factor called SMB, for small minus big, in [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"} (1993).

The factor is a paper portfolio. Every June all US shares are split at the median market value of the NYSE, and the portfolio buys the small half and sells the large half, each spread over cheap, middle and expensive shares. The value of one dollar in that portfolio, how far it stood below its earlier high, and its average return per decade:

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

**Over the 1,194 months small companies returned 2.0% a year more than large ones.** Even over 99 years that could simply be chance, because the premium swings a lot from month to month. Compounded it comes to 1.4% a year, which is quite thin for a pattern that helped start factor investing.

One dollar of June 1926 was worth $6.23 in July 1983, after which the premium fell 54.8% to March 1999 (the second tab). It was back at that high in February 2021, 451 months later, and at the end of 2025 it stood 33.4% below it again. Per decade, the premium was 10.2% a year in the 1930s and close to zero or below it in four of the five decades from the 1980s.

## The Smallest Tenth Led Before 1981 and Trailed After It

The premium above splits the market in two halves. Banz's point was about the smallest companies, so a finer sort helps. The return of ten portfolios of US shares, from the smallest tenth by market value to the largest, before and after his article:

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

**Before March 1981 the smallest tenth returned 14.1% a year and the largest 8.5%, and after it the smallest returned 9.8% and the largest 11.9%.** Before publication the bars fall almost step by step from small to large, which is the pattern Banz described. After it the slope mostly turns the other way, and the smallest tenth has the lowest return of all ten.

The gap between the smallest and the largest tenth was 10.3% a year before 1981, too much to be chance, and 0.8% a year below zero after it. The swing from the one to the other is larger than the median split shows, and it is too large to be chance as well. Small companies still returned close to 10% a year after 1981, but large ones did better.

## After the Article the Premium Was 0.2% a Year

The usual explanation for a pattern that fades is that it was published and traded away. David McLean and Jeffrey Pontiff found in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016) that published anomalies earned 58% less after publication. The size premium and the gap between the smallest and largest tenth in four periods, with the five years before the article apart:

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

**From March 1981 to December 2025 the premium was 0.2% a year, against 3.5% before.** The 3.5% is too large to be chance, the 0.2% is not. However, the drop between the two could be chance as well, so these years can't prove that the article ended the premium. They only show that it has been hard to find since.

The bars show that the record before publication leaned on a short stretch. From July 1926 to December 1975 the premium was 2.3% a year, which could simply be chance. Then, from January 1976 to February 1981, small companies returned 31.7% a year and large ones 15.7%, a premium of 14.4% a year in 62 months, which doubled the dollar of 1926. Anyone who tested the idea at the end of the 1970s therefore saw it at its very best. From March 1981 to December 1999 the premium was 1.2% a year below zero.

Small companies also move more with the market, and Banz's claim was that this higher beta did not explain their extra return. Adjusted for a beta of about 0.2, the premium was 1.8% a year before 1981 and 1.1% a year below zero after it, and neither can be told apart from chance. In this version of the premium, the higher beta therefore explains a good part of the early record.

## Small Shares Trailed in Other Markets Too

If small companies earned more for a reason that holds everywhere, it should show up outside the United States as well, where French's data begins in July 1990. The value of one dollar in the size premium of the United States and of the developed markets outside it, and the average premium in five markets:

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

**From July 1990 to December 2025 the size premium was 1.0% a year below zero in the developed markets outside the United States, against 0.5% above zero in the United States.** Both are small enough to be chance. It was below zero in Europe and in Japan as well, at 1.5% and 1.3% a year, and 3.8% a year below zero in Asia Pacific outside Japan, the only one of the five that is too large to be chance. One dollar in the premium of the developed markets outside the United States was worth $0.65 at the end of 2025.

All 35 years of this data come from after Banz's article, so the result fits the US record after 1981. It also gives little support to the idea that small size by itself is a risk that pays.

## Nine Tenths of the Early Premium Came in January

The first trap is the calendar, because [Donald Keim](https://doi.org/10.1016/0304-405X(83)90025-9){:target="_blank"} showed in 1983 that much of the size effect came in January. The average premium in January, and the sum of the average returns of the other eleven months, before and after March 1981:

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

**Before March 1981, 91% of the size premium came in January.** Small companies returned 3.1% more than large ones in the average January, far too much to be chance, and 0.3% more over the other eleven months together. After 1981 the January gap shrank to 0.4%, which could simply be chance, and the rest of the year came out just below zero.

The second trap is how the return is measured. The smallest tenth returned 14.1% a year before 1981 with value weights, while with equal weights, compounded from daily returns, the same tenth shows 76.1% a year. The difference comes from tiny shares that trade between the bid and the ask price, which [Marshall Blume and Robert Stambaugh](https://doi.org/10.1016/0304-405X(83)90056-9){:target="_blank"} showed in 1983 inflates computed returns of small companies, and any backtest of small caps built on daily equal-weighted returns carries this bias.

Next to that, the portfolio can't be held as drawn. It sells large companies short, trades once a year and pays no costs, and costs are highest in the smallest shares where the effect was strongest. A small-cap fund holds only the long side, so it takes the market's swings and adds what small companies earn over large ones, which after 1981 was 0.2% a year before costs.

## What This Means for a Size Allocation

Small companies are expected to earn more than large ones because they are riskier, and over 99 years US companies did so by 2.0% a year. Almost all of that came before March 1981, much of it in January and in the five years before the article. In the almost 45 years after it the premium was 0.2% a year in the United States, and in 35 years outside it the premium was below zero.

For a cost-of-equity estimate, that argues against adding a size premium by default. A premium for small companies taken from the full US history is mostly the 1930s and the late 1970s, and the data after 1981 can't tell it apart from zero. That is not proof that the premium is gone, because it would take many more years to rule out a small one. In a factor model SMB is still useful as a measure of exposure, because small companies move together, but it comes without a reliable return.

The series to watch is the premium among profitable small companies against the rest. [Clifford Asness and co-authors](https://doi.org/10.1016/j.jfineco.2018.05.006){:target="_blank"} (2018) found that size pays again once the weakest, least profitable small companies are taken out, which is a different claim from the one tested here. The test covers one way of measuring size, market value, and Kenneth French's portfolios before costs. It can't say whether size works inside other factors, or whether a premium that is hard to see in the data will come back.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and book-to-market](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios.html){:target="_blank"}, of the portfolios formed on size and of the Fama/French factors from July 1926 to December 2025, and of the Fama/French 3 factors of Developed ex US, Europe, Japan and Asia Pacific ex Japan from July 1990 to December 2025.

**How the series is built:** at the end of each June French sorts all shares on the NYSE, AMEX and NASDAQ on market value. For the six portfolios, small and large are split at the median market value of the NYSE, and each half is split again into cheap, middle and expensive shares on book value for the price. For the ten size portfolios the breakpoints are the tenths of NYSE market values. The portfolios are value-weighted unless the text says otherwise and include shares that were later delisted. The regional factors are built the same way per region, in US dollars.

**What I did to it:** I compounded the daily returns into months. The size premium is the average of the three small portfolios minus the average of the three large ones, which is how SMB is defined. Returns per year are the average monthly return times twelve, and the growth of one dollar compounds the monthly premium from the end of June 1926. I split the data at March 1981, the month Banz's article appeared. The CAPM adjustment uses the market's return above the one-month Treasury bill. For the regions outside the United States I used French's SMB factor itself.

**Limits:** the premium is a paper portfolio that sells shares short and pays no costs, taxes or borrowing fees. Banz used his own sample and method, so the figures before 1981 are French's data for those years and not a copy of his test. Where the text says that a result could simply be chance, its t-value is below 2. The t-values are in the notes of the charts and use plain standard errors of the monthly returns. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Rolf Banz, [The Relationship Between Return and Market Value of Common Stocks](https://doi.org/10.1016/0304-405X(81)90018-0){:target="_blank"} (Journal of Financial Economics, 1981). Donald Keim, [Size-Related Anomalies and Stock Return Seasonality: Further Empirical Evidence](https://doi.org/10.1016/0304-405X(83)90025-9){:target="_blank"} (Journal of Financial Economics, 1983). Clifford Asness, Andrea Frazzini, Ronen Israel, Tobias Moskowitz and Lasse Pedersen, [Size Matters, If You Control Your Junk](https://doi.org/10.1016/j.jfineco.2018.05.006){:target="_blank"} (Journal of Financial Economics, 2018).

{% include ft-charts-script.html %}
