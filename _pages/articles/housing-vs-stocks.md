---
title: "Did Housing Earn as Much as Stocks Over 150 Years?"
seo_title: "Housing vs Stocks: 150 Years of Returns in 16 Countries"
date: 2028-09-21 15:00:00 +0200
last_modified_at: 2028-09-21
permalink: /articles/housing-vs-stocks
excerpt: "Across 16 countries from 1870 to 2020 housing and shares both returned about 7% in the average year after inflation, and housing swung less than half as much. From 1980 to 2020, though, shares came out ahead in 13 of the 16."
description: "Housing vs stocks tested on 16 countries from 1870 to 2020: both returned about 7% a year after inflation, housing with half the swings, but shares led after 1980."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Five economists found that housing as a whole earned as much as shares over a century and a half, with far less risk. I checked how well that holds up, and what it leaves out."
key_points:
  - "In the average year from 1870 to 2020 housing and shares both returned about 7% after inflation across 16 countries, and housing swung less than half as much."
  - "It depended on the era: housing was ahead in 12 of 13 countries before 1950, while shares were ahead in 13 of 16 from 1980 to 2020."
  - "Nobody could buy the housing index, and a single house swings far more than a national one. With 1 point a year off for property taxes, housing kept a lead of under a point a year in the typical country."
cover:
  image: /assets/images/articles/housing-vs-stocks/cover.jpg
  alt: "A painting of a curving Amsterdam canal lined with tall brick and stone merchants' houses under a wide blue sky, with their fronts reflected in the water."
  credit: "The Golden Bend in the Herengracht, Amsterdam, seen from the east, Gerrit Berckheyde, 1671-1672, Rijksmuseum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:De_Gouden_Bocht_in_de_Herengracht_in_Amsterdam_vanuit_het_oosten_Rijksmuseum_SK-A-5003.jpeg"
  position: "50% 60%"
  creator: "Gerrit Adriaensz. Berckheyde"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2019 five economists, Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, published the first long record of what housing earned, rents included, in 16 rich countries since 1870.[^jst] Housing and shares both returned about 7% a year after inflation, but a typical year of housing landed about 10 points from that average, against 22 points for shares.[^wp]

Did a house really earn as much as a share with half the risk? Over the whole period, yes: in the database, which runs to 2020, both earned about 7% a year on average and shares swung more than twice as much. That goes against the textbook rule that a higher return comes with higher risk, and the authors called it a puzzle themselves. The test covers national averages of all houses and all listed shares, before taxes and the costs of buying and selling. It does not cover a single house, and that is where most of the puzzle goes away. I use the yearly returns of the Jordà-Schularick-Taylor Macrohistory Database for 16 countries, 1870 to 2020.

## Housing Kept Up With Shares Over 150 Years

The paper's housing return is the change in house prices plus the rent a house brings in, after maintenance, other running costs and depreciation.[^wp] For an owner who lives in the house, that rent is what they would otherwise pay a landlord. Shares get their dividends put back in. Averaged over every country and year, housing returned 6.9% after inflation and shares 6.7%.

An investor holds on, though, so what counts is the return compounded over the years. Country by country that tilts the result towards housing:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation on housing (rents included) and shares (dividends reinvested), 16 countries
housing = economics.get_long_run_asset_returns(asset_class="housing", real=True, accept_licence=True, rounding=None).astype(float)
shares = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float)

# only the years in which a country has both returns
both = housing.notna() & shares.notna()
housing, shares = housing.where(both), shares.where(both)


def compounded(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1


average_year = pd.Series({"Housing": housing.stack().mean(), "Shares": shares.stack().mean()})
return_per_year = pd.DataFrame({"Housing": housing.apply(compounded), "Shares": shares.apply(compounded)})
return_per_year["Housing minus shares"] = return_per_year["Housing"] - return_per_year["Shares"]
return_per_year = return_per_year.sort_values("Housing minus shares", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="hvs-returns" src="/assets/data/article-charts.json" label="Compounded real total return per year on housing and shares in 16 countries, 1871 to 2020" code=code_returns mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real returns on housing and on equity of all sixteen countries from 1870 to 2020, and what compounded return per year does each give per country?" %}

**In the typical country housing compounded at about 6% a year after inflation and shares at about 5%.** Housing came out ahead in 14 of the 16 countries. The two exceptions were the United States and Australia, where shares did better by less than a point a year.

The gap in compounded returns comes from the swings. A year of minus 30% followed by one of plus 30% leaves you 9% poorer, so the asset that swings more keeps less of its average, as with [the volatility drag of a leveraged fund](/articles/volatility-drag-leveraged-etf). Shares and housing had about the same average year, and shares paid far more of it away in swings.

## Shares Swung More Than Twice as Much

Volatility, the standard deviation of the yearly returns, measures how far a typical year lands from the average. In the typical country it was about 20% for shares and 9% for housing, and housing swung less in every one of the 16 countries:

{% capture code_swings %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

housing = economics.get_long_run_asset_returns(asset_class="housing", real=True, accept_licence=True, rounding=None).astype(float)
shares = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float)
housing.index = [int(str(year)[:4]) for year in housing.index]
shares.index = housing.index

both = housing.notna() & shares.notna()
housing, shares = housing.where(both), shares.where(both)

volatility = pd.DataFrame({"Housing": housing.std(), "Shares": shares.std()})
years_with_a_loss = pd.DataFrame({"Housing": (housing < 0).sum() / housing.notna().sum(), "Shares": (shares < 0).sum() / shares.notna().sum()})

# how far the two moved together, over all years, before 1950 and from 1950
correlation = pd.DataFrame({
    "All years": {country: housing[country].corr(shares[country]) for country in housing},
    "Before 1950": {country: housing.loc[:1949, country].corr(shares.loc[:1949, country]) for country in housing if housing.loc[:1949, country].count() >= 20},
    "From 1950": {country: housing.loc[1950:, country].corr(shares.loc[1950:, country]) for country in housing},
})
typical = pd.concat([volatility.median(), years_with_a_loss.median()], keys=["Volatility", "Years with a loss"])
```
{% endcapture %}
{% include ft-chart.html id="hvs-swings" src="/assets/data/article-charts.json" label="Volatility of yearly real returns and share of years with a loss for housing and shares in 16 countries, 1871 to 2020" code=code_swings mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the standard deviation of the yearly real returns on housing and on equity of each of the sixteen countries from 1870 to 2020, and in what share of years was each return below zero?" %}

**Shares lost money after inflation in about one year in three, housing in about one year in six.** The falls were of a different size too. In all those country-years shares lost more than a fifth 180 times, housing 18 times.

The two also moved largely apart. Their correlation, a measure from minus 1 to 1 of how far two returns move together, was about 0.3 in the typical country before 1950 and close to zero after it. That fits the textbook idea of diversification: two assets that don't fall in the same years make a mix that swings less than the average of the two. For a country as a whole, the paper calls this a diversification gain that economists had not been able to measure before.

## After 1980 Shares Pulled Ahead

The 150-year average hides two different eras. Shares had a bad first half of the twentieth century, with two world wars and the Great Depression, while rents kept coming in. After 1980, when inflation peaked and interest rates began four decades of decline, the order turned:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

housing = economics.get_long_run_asset_returns(asset_class="housing", real=True, accept_licence=True, rounding=None).astype(float)
shares = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float)
housing.index = [int(str(year)[:4]) for year in housing.index]
shares.index = housing.index

both = housing.notna() & shares.notna()
housing, shares = housing.where(both), shares.where(both)


def compounded(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1


# the typical country per decade, counting countries with at least 8 of the 10 years
decades = {}
for start in range(1870, 2020, 10):
    h, s = housing.loc[start : start + 9], shares.loc[start : start + 9]
    keep = h.notna().sum() >= 8
    if keep.sum() >= 8:
        decades[f"{start}s"] = {"Housing": h.loc[:, keep].apply(compounded).median(), "Shares": s.loc[:, keep].apply(compounded).median(), "Countries": keep.sum()}
decades = pd.DataFrame(decades).T

# countries where housing returned more, counting those with at least 20 years in the period
periods = {}
for name, (start, end) in {"1870 to 1949": (1870, 1949), "1950 to 2020": (1950, 2020), "1980 to 2020": (1980, 2020)}.items():
    h, s = housing.loc[start:end], shares.loc[start:end]
    keep = h.notna().sum() >= 20
    gap = h.loc[:, keep].apply(compounded) - s.loc[:, keep].apply(compounded)
    periods[name] = {"Housing ahead": (gap > 0).sum(), "Countries": keep.sum()}
periods = pd.DataFrame(periods).T
```
{% endcapture %}
{% include ft-chart.html id="hvs-decades" src="/assets/data/article-charts.json" label="Compounded real total return per year on housing and shares by decade in the typical country, 1900s to 2010s" code=code_decades mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real returns on housing and on equity of all sixteen countries from 1980 to 2020, and what compounded return per year does each give per country?" %}

**From 1980 to 2020 shares returned more than housing in 13 of the 16 countries.** Before 1950, a period that held both world wars, it was the other way around: housing was ahead in 12 of the 13 countries with enough years of data.

Housing's return was far steadier from one decade to the next, between about 4% and 9% a year after the 1910s, while shares ran from a loss in the 1910s, 1970s and 2000s to double digits in the 1950s, 1980s and 1990s. Over the whole period the steady asset and the swinging one ended up close together, and which one led depended on the decades you happened to hold them.

## A House Price Index Is Smoother Than a House

The first trap is in how the returns are measured. A house price index averages the sales or valuations of a whole year, so one year's return partly repeats the year before. A common correction, David Geltner's, takes that repeated part out. It raises the volatility of housing in the typical country from about 9% to 12%, still well below the 20% of shares.

The second is that nobody owns the index. It is spread over millions of homes in every region, while a household owns one. The paper's authors found that in the United States the price of housing in a single postcode swung about twice as much as the national index, "which would about equalize risk-adjusted returns to equity and housing if investors owned one undiversified house".[^wp]

The third is costs, which also serves as the sensitivity check. The rents are already after running costs. The authors estimate that buying and selling a house cost under a point a year, about what trading shares cost, and that property taxes take under a point a year more:[^wp]

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

housing = economics.get_long_run_asset_returns(asset_class="housing", real=True, accept_licence=True, rounding=None).astype(float)
shares = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float)

both = housing.notna() & shares.notna()
housing, shares = housing.where(both), shares.where(both)


def compounded(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def unsmooth(returns):
    # Geltner (1993): take out the part of each year's return that repeats the last one (no change when nothing repeats)
    returns = returns.dropna()
    smoothing = max(returns.autocorr(), 0)
    return ((returns - smoothing * returns.shift(1)) / (1 - smoothing)).dropna()


volatility = pd.DataFrame({
    "Housing as measured": housing.std(),
    "Housing unsmoothed": {country: unsmooth(housing[country]).std() for country in housing},
    "Shares": shares.std(),
})

# compounded housing return minus that of shares, with a yearly cost taken off housing
after_costs = pd.DataFrame({f"Cost of {cost:.0%} a year": (housing - cost).apply(compounded) - shares.apply(compounded) for cost in [0.0, 0.01, 0.02]})
housing_ahead = (after_costs > 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="hvs-checks" src="/assets/data/article-charts.json" label="Volatility of housing as measured and unsmoothed against shares, and the gap in compounded return before and after 1 and 2 points of costs a year, 16 countries, 1871 to 2020" code=code_checks mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real returns on housing and on equity of all sixteen countries from 1870 to 2020, and what compounded return per year does each give per country once 1 percentage point a year is taken off the housing return?" %}

**With 1 point a year taken off housing for property taxes, it was still ahead in 10 of the 16 countries, by under a point a year in the typical one.** Only in a harsh case, with 2 points off housing for all its costs and nothing off shares, were the two about level, housing ahead in 6. So the claim that housing earned as much as shares survives the costs, and a smaller lead survives with it.

## What This Means for an Asset Allocation

The textbook rule holds up better than the headline suggests. Housing as a national asset did earn about what shares earned over 150 years, and it did swing less, even after correcting for smoothing. But the low risk belongs to an index of a whole country's homes, which no investor could hold, and for a single house the authors' own estimate brings the return per unit of risk down to about that of shares. Once the costs of owning a house are counted, its lead in compounded return shrinks to under a point a year in the typical country.

For a long-run assumption I would put housing, after costs, at about the same real return as shares, and use the unsmoothed volatility rather than the measured one. I would not take the near-zero correlation after 1950 for granted either: it was 0.3 before 1950, and the benefit of holding housing next to shares depends on it. The period also matters. An allocation built on the decades after 1980 would rank shares well ahead, one built on the first half of the twentieth century would rank housing ahead, and the full history says the two were close. As in the [Sharpe ratio comparison of shares, bonds and houses](/articles/sharpe-ratio-history), the thing to check before comparing housing with listed assets is how much of its low volatility is measurement.

[^jst]: [Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan M. Taylor, The Rate of Return on Everything, 1870–2015, Quarterly Journal of Economics 134(3), 2019](https://doi.org/10.1093/qje/qjz012){:target="_blank"}
[^wp]: [Jordà, Knoll, Kuvshinov, Schularick and Taylor, The Rate of Return on Everything, 1870–2015, Federal Reserve Bank of San Francisco Working Paper 2017-25, pages 14 and 37 to 39](https://doi.org/10.24148/wp2017-25){:target="_blank"}

### Data and method

**Source:** the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns after inflation on housing and on equity for 16 countries, 1870 to 2020, the last year it covers, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the housing return is the yearly change in a national house price index plus the rental yield, with rents after maintenance, other running costs and depreciation. Share returns are national stock market indices with dividends reinvested. Both are after each country's own consumer price inflation, in its own currency, and the database leaves out years of hyperinflation and of closed markets.

**What I did to it:** I kept only the years in which a country has both a housing and a share return, so that the two are always compared over the same years: from 73 years in Portugal (from 1948) to 150 in France, 2,400 country-years in all. Returns per year are compounded over those years, and the typical country is the median of the 16. A decade counts the countries with at least 8 of its 10 years (11 to 16 countries, from the 1900s), and a longer period those with at least 20 years. Housing is unsmoothed with David Geltner's method: each year's return minus its correlation with the year before times last year's return, divided by one minus that correlation. For Australia, Italy and the United States that correlation is below zero and the returns are left as measured. The costs are taken off every year's housing return.

**Limits:** these are national averages before taxes and before the costs of buying and selling, which no investor could have earned. Rental yields are estimates: a yield measured in a benchmark year, carried back and forward with house price and rent indices, checked against historical sources. The data ends in 2020 and doesn't cover the rise in interest rates after it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Macrohistory Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), the paper behind the data. David Geltner, [Estimating Market Values from Appraised Values without Assuming an Efficient Market](https://doi.org/10.1080/10835547.1993.12090713){:target="_blank"} (Journal of Real Estate Research, 1993), on unsmoothing property returns.

{% include ft-charts-script.html %}
