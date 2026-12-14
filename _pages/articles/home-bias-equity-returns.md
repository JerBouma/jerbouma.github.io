---
title: "Home Bias: What Keeping Your Shares at Home Cost"
seo_title: "Home Bias in Investing: 15 Stock Markets Tested Since 1975"
date: 2027-12-30 15:00:00 +0100
last_modified_at: 2027-12-30
permalink: /articles/home-bias-equity-returns
excerpt: "Eleven of fifteen stock markets returned less than an equal mix of all of them between 1975 and 2025. The surer gain was in risk: with 30% of the money abroad, the swings were smaller in every one of the fifteen countries."
description: "Home bias tested on 15 stock markets from 1975 to 2025: 11 returned less than an equal mix of all, and 30% abroad lowered volatility in every country."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Most people own far more shares of their own country than its size in the world explains. Theory says they carry risk they aren't paid for, and fifty years of returns show how much."
key_points:
  - "An equal mix of fifteen stock markets returned 12.1% a year in dollars from 1975 to 2025. Eleven of the fifteen returned less on their own, and the average one returned 10.9%."
  - "From 1975 to 2025 the volatility was lower for investors in all fifteen countries with 30% of the money abroad. With everything in the mix it was lower in twelve of them, and higher in the US, Japan and Switzerland."
  - "Against a mix in which large markets weigh more, the own market was ahead in 61% of all periods of twenty years ending between 1994 and 2025, so a higher return from going abroad is not something to count on."
cover:
  image: /assets/images/articles/home-bias-equity-returns/cover.jpg
  alt: "Painting of the front of an old brick house in Delft with green and red shutters, a woman sewing in the doorway, two children kneeling on the pavement and a maid in the alley next to it."
  credit: "Johannes Vermeer, The Little Street, about 1658, Rijksmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Johannes_Vermeer_-_Gezicht_op_huizen_in_Delft,_bekend_als_%27Het_straatje%27_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "Johannes Vermeer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 1989 Japanese investors held 98% of their shares in Japan. In the same month the Nikkei 225 reached a peak that it wouldn't pass for 34 years.

What does it cost to keep your shares at home? Between 1975 and 2025 eleven of fifteen stock markets returned less than an equal mix of all fifteen. That sounds like a clear win for going abroad, but the return is the less certain half of the answer, because the four others did better and nobody knew beforehand which four. What did hold up almost everywhere is the lower risk. With 30% of the money abroad the swings were smaller for investors in every one of the fifteen countries.

This preference for shares from your own country is known as home bias. It matters because it is a choice most people never really make. I use monthly returns with dividends of fifteen markets, from Kenneth French's library, from January 1975 to December 2025. A second test covers 1900 to 2015.

## In 1989 American, Japanese and British Investors Mostly Stayed Home

In the simplest theory everyone holds the same portfolio of shares, the whole world, with each country at its size. Kenneth French and James Poterba estimated what investors really held in [Investor Diversification and International Equity Markets](https://economics.mit.edu/sites/default/files/publications/2006858.pdf){:target="_blank"} (1991). Americans had 94% of their shares at home at the end of 1989 and the British 82%.

They then turned the question around. What would these investors have to believe for such a portfolio to make sense? Americans would have to expect 2.5 percentage points a year more from US shares than from Japanese ones. The Japanese would have to expect 3.5 points more from Japanese shares than from American ones. They can't both be right. The authors concluded that staying home was "the result of investor choices, rather than institutional constraints".

The habit weakened after that. Pension funds held 67% of their shares in domestic companies on average in 2000 and 38.5% in 2020, according to figures of the Thinking Ahead Institute [quoted by MSCI](https://www.msci.com/research-and-insights/quick-take/did-home-bias-help){:target="_blank"}.

## Eleven of Fifteen Markets Trailed the Mix

The mix puts one fifteenth of the money in each market and returns to those weights every January. A market can then only beat the mix by beating the average of the others:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

countries = [
    "Australia", "Belgium", "France", "Germany", "Hong Kong", "Italy", "Japan", "Netherlands", "Norway",
    "Singapore", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1975-01", "2025-12")
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]


def blend(returns, weights):
    """Monthly return of a portfolio that goes back to its weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = ((1 + year).cumprod() * weights).sum(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


mix = blend(dollars, [1 / 15] * 15)
in_dollars = dollars.apply(per_year).sort_values(ascending=False)
mix_in_dollars = per_year(mix)

# the same in the currency of each investor, without a hedge
currency = (1 + dollars) / (1 + local) - 1
mix_at_home = pd.DataFrame({country: (1 + mix) / (1 + currency[country]) - 1 for country in countries})
in_own_currency = pd.DataFrame({"Own market": local.apply(per_year), "Equal mix": mix_at_home.apply(per_year)})

# the plain average of the monthly returns, times twelve
average_month = dollars.mean().mean() * 12, mix.mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="hmb-returns" src="/assets/data/article-charts.json" label="Return per year of fifteen stock markets and of an equal mix of them, in US dollars and in the investor's own currency, January 1975 to December 2025" code=code_returns mcp="Using the monthly country returns of Kenneth French in US dollars, what did the stock markets of Australia, Belgium, France, Germany, Hong Kong, Italy, Japan, the Netherlands, Norway, Singapore, Spain, Sweden, Switzerland, the United Kingdom and the United States return per year from January 1975 to December 2025, and what did an equal mix of the fifteen return?" %}

**The mix returned 12.1% a year in dollars and the average market 10.9%.** Only the Netherlands, Sweden, Hong Kong and the United States did better than the mix.

How can a mix earn more than the average of its parts? In the average month it doesn't, because there both returned about the same. The difference comes from the swings. A market that loses half its value has to double to get back, so the same average month leaves less behind when the road is bumpier. The mix had a smoother road, and that is worth about one percentage point a year here.

The gap between any single country and the mix could simply be chance, even after 51 years. So I wouldn't read the list as a ranking of good and bad countries. Ahead of time, an investor in Amsterdam had no more reason to expect first place than one in Tokyo.

## A Little Abroad Lowered the Risk in Every Country

Risk is where theory makes its real promise. Markets don't rise and fall in step, so part of the swings cancels out when you hold several of them. Measured by volatility, the usual size of the swings over a year, and in the currency each investor lives in:

{% capture code_risk %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

countries = [
    "Australia", "Belgium", "France", "Germany", "Hong Kong", "Italy", "Japan", "Netherlands", "Norway",
    "Singapore", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1975-01", "2025-12")
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + local) - 1


def blend(returns, weights):
    """Monthly return of a portfolio that goes back to its weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = ((1 + year).cumprod() * weights).sum(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


mix = blend(dollars, [1 / 15] * 15)
volatility = pd.DataFrame({
    country: {
        "Own market": local[country].std() * 12**0.5,
        "Equal mix": ((1 + mix) / (1 + currency[country]) - 1).std() * 12**0.5,
    }
    for country in countries
}).T

# from everything at home (0%) to everything in the fourteen other markets (100%)
by_share = {}
for country in countries:
    others = blend(dollars.drop(columns=country), [1 / 14] * 14)
    both = pd.DataFrame({"home": dollars[country], "abroad": others})
    by_share[country] = {
        share: ((1 + blend(both, [1 - share / 100, share / 100])) / (1 + currency[country]) - 1).std() * 12**0.5
        for share in range(0, 101, 10)
    }
by_share = pd.DataFrame(by_share)
average = by_share.mean(axis=1)
lower_at_30 = (by_share.loc[30] < by_share.loc[0]).sum()

# what the other currencies did in the worst tenth of months for shares, seen from each country
shares = local.mean(axis=1)
worst = shares < shares.quantile(0.1)
foreign_currency = pd.DataFrame({c: (1 + currency.mean(axis=1)) / (1 + currency[c]) - 1 for c in countries})[worst].mean()
```
{% endcapture %}
{% include ft-chart.html id="hmb-risk" src="/assets/data/article-charts.json" label="Volatility per year of the own stock market and of an equal mix for investors in fifteen countries, and volatility by the share of the portfolio held abroad, January 1975 to December 2025" code=code_risk mcp="Using the monthly country returns of Kenneth French in local currency and in US dollars, what was the volatility per year of the stock markets of the United States, Japan, Switzerland, Germany and Sweden from January 1975 to December 2025, and what was that of an equal mix of fifteen developed markets seen in the currency of each of these countries?" %}

**On average the volatility fell from 19.1% at home to 15.5% with the mix.** Twelve of the fifteen countries gained. In the United States, Japan and Switzerland the mix was the bumpier choice, so for them the whole step abroad was too much.

The second tab shows that this is a matter of how much. With 30% abroad the volatility was lower in all fifteen countries, also in those three. And the first steps do most of the work. Going to half abroad already gives most of what there is to gain, and for the average country the line hardly moves beyond 70%.

Why those three? Their own markets were among the calmer ones to begin with. Next to that, the Swiss franc and the yen tend to rise in months in which shares fall. An investor in Zurich then loses on foreign shares and again on the foreign currency. An Australian had the opposite, because the Australian dollar tends to fall with the stock market and that softens the blow.

## Two Countries Had Twenty Years Without a Gain at Home

Volatility is an abstract number for someone saving for a pension. The lowest return over any twenty years says more, at home and in the mix:

{% capture code_twenty %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

countries = [
    "Australia", "Belgium", "France", "Germany", "Hong Kong", "Italy", "Japan", "Netherlands", "Norway",
    "Singapore", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1975-01", "2025-12")
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + local) - 1

# an equal mix that goes back to one fifteenth each every January
parts = []
for _, year in dollars.groupby(dollars.index.year):
    value = (1 + year).cumprod().mean(axis=1)
    parts.append(value / value.shift(1).fillna(1) - 1)
mix = pd.concat(parts)
mix_at_home = pd.DataFrame({country: (1 + mix) / (1 + currency[country]) - 1 for country in countries})


def twenty_years(returns):
    return np.expm1(np.log1p(returns).rolling(240).sum().dropna() / 20)


worst = pd.DataFrame({"Own market": twenty_years(local).min(), "Equal mix": twenty_years(mix_at_home).min()})

# 100 yen at the end of December 1989
japan = pd.DataFrame({"Japanese shares": local["Japan"], "Equal mix": mix_at_home["Japan"]}).loc["1990-01":]
value_in_yen = (1 + japan).cumprod() * 100
```
{% endcapture %}
{% include ft-chart.html id="hmb-twenty" src="/assets/data/article-charts.json" label="Lowest return per year over any twenty years in the own stock market and in an equal mix for fifteen countries, and the value in yen of Japanese shares and of the mix from December 1989 to December 2025" code=code_twenty mcp="Using the monthly country returns of Kenneth French, what were 100 yen in Japanese shares at the end of December 1989 worth at the end of December 2025 with dividends, and what were 100 yen in an equal mix of fifteen developed markets worth, seen in yen?" %}

**The worst twenty years cost a Japanese investor 4.2% a year at home.** Italian shares also ended slightly lower than they started, in the twenty years to March 2020, when the pandemic reached Europe. With the mix no investor in any of the fifteen countries lost money over twenty years, although the Swiss earned only 1.7% a year in their worst stretch.

The second tab follows the Japanese investor of 1989. Every 100 yen at home became 249 yen in 36 years, dividends included, and most of that came at the very end. In the mix it became 2,275 yen. No other country in the test had a gap this large from that month on, and it starts at the top of a bubble. But that was also the moment at which the Japanese were most at home. Their market had just had fifteen very good years, and I can imagine that nobody in Tokyo felt a need to look elsewhere.

The mix didn't help everyone. In five of the fifteen countries, with the US and Switzerland among them, the worst twenty years in the mix were worse than the worst twenty at home. But none of those five came close to a loss, and the two countries that did have one were spared it by the mix.

## Most of the American Lead Came After 2009

The strongest case for staying home is an American one. One dollar in US shares grew faster than one dollar in the rest of the developed world, at 12.7% a year against 10.2%. The lead didn't build up evenly:

{% capture code_us %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the rest is an index of all developed markets outside the US in which large markets weigh more
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc["1975-01":"2025-12"]
us, rest = dollars["United States"], dollars["World ex US"]


def ten_years(returns):
    return np.expm1(np.log1p(returns).rolling(120).sum().dropna() / 10)


lead = ten_years(us) - ten_years(rest)

# the whole period, and until the end of 2009
whole = [(1 + r).prod() ** (12 / len(r)) - 1 for r in (us, rest)]
until_2009 = [(1 + r.loc[:"2009"]).prod() ** (12 / len(r.loc[:"2009"])) - 1 for r in (us, rest)]
```
{% endcapture %}
{% include ft-chart.html id="hmb-us" src="/assets/data/article-charts.json" label="Return per year of US shares minus that of the rest of the developed world over the past ten years, December 1984 to December 2025" code=code_us mcp="Using the monthly returns of Kenneth French in US dollars, what did the US stock market and the index of developed markets outside the US return per year from January 1975 to December 2009, and from January 2010 to December 2025?" %}

From 1975 to 2009 the two were close, at 12.0% for the US and 11.5% for the rest. **Nearly the whole American lead dates from 2010 to 2025, when US shares returned 14.1% a year and the others 7.3%.** Those years started after the financial crisis and ended with the rise of the large technology companies.

An American who looked back over ten years in late 1987 had been 7 percentage points a year worse off at home. One who looked back at the end of 1998, during the dot-com boom, was 12 points better off. Both would have been tempted to expect more of the same, and for both it turned around within about ten years. Over the full 51 years the difference between the two could still be chance.

## Which Mix You Compare With Changes the Answer

The first trap is the mix itself. An equal share for Norway and the United States isn't how the world looks, and few investors could hold it on a large scale. So I ran the test again with half in the US and half in the other markets by size, and then once more over a much longer period:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

countries = [
    "Australia", "Belgium", "France", "Germany", "Hong Kong", "Italy", "Japan", "Netherlands", "Norway",
    "Singapore", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1975-01", "2025-12")
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars[countries]) / (1 + local) - 1

# half in the US and half in an index of the other developed markets, back to half every January
parts = []
for _, year in dollars[["United States", "World ex US"]].groupby(dollars.index.year):
    value = (1 + year).cumprod().mean(axis=1)
    parts.append(value / value.shift(1).fillna(1) - 1)
half = pd.concat(parts)
half_at_home = pd.DataFrame({country: (1 + half) / (1 + currency[country]) - 1 for country in countries})


def per_year(returns, periods=12):
    return (1 + returns).prod() ** (periods / len(returns)) - 1


by_size = pd.DataFrame({"Own market": local.apply(per_year), "Half US, half other": half_at_home.apply(per_year)})

# how often the own market was ahead over twenty years
home, abroad = (np.log1p(r).rolling(240).sum().dropna() for r in (local, half_at_home))
home_ahead = (home > abroad).values.mean()

# 1900 to 2015 after inflation, the countries with a return for every year
economics = Economics(start_date="1900-01-01", end_date="2015-12-31")
century = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=8)
century = century.dropna(axis=1)
mix = century.mean(axis=1)
since_1900 = century.apply(per_year, periods=1).sort_values(ascending=False)
mix_since_1900 = per_year(mix, periods=1)

# the share of all periods of twenty years that ended with a loss
loss_at_home = (np.log1p(century).rolling(20).sum().dropna() < 0).values.mean()
loss_in_mix = (np.log1p(mix).rolling(20).sum().dropna() < 0).mean()

# the same without France and Portugal, whose returns are the least certain
rest = century.drop(columns=["France", "Portugal"])
ahead_without = (rest.apply(per_year, periods=1) > per_year(rest.mean(axis=1), periods=1)).sum()
loss_at_home_without = (np.log1p(rest).rolling(20).sum().dropna() < 0).values.mean()
loss_in_mix_without = (np.log1p(rest.mean(axis=1)).rolling(20).sum().dropna() < 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="hmb-checks" src="/assets/data/article-charts.json" label="Return per year of fifteen stock markets against a mix of half US and half other developed markets, 1975 to 2025, and return after inflation of fifteen markets and their equal mix, 1900 to 2015" code=code_checks mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity per year from 1900 to 2015 of the United States, Australia, the United Kingdom, Germany, Italy and France?" %}

**Against this mix the own market was ahead in 61% of all periods of twenty years.** With the equal mix that was 37%. Ten of the fifteen countries still trailed over the full 51 years. My reading is that Japan explains much of this, because a mix by size holds most of a market when it is most expensive. Either way, nobody should expect a higher return just from going abroad.

The lower risk survived this check, with an average volatility of 14.9% and a gain in fourteen of the fifteen countries. Only Switzerland was still better off at home.

The second trap is the period. Nothing after 1975 compares to the two world wars, which closed or ruined several of these markets. The second tab therefore goes back to 1900. Four of fifteen markets beat the mix, close to the result since 1975. One in five periods of twenty years ended with a loss after inflation at home, against one in fifty for the mix. The figures for France and Portugal are far lower here than in another long dataset, but the mix also wins clearly without those two countries.

Even that is too kind to staying at home, because both tests only cover markets that survived to the end of their data. Shareholders in Russia in 1917 and in China in 1949 lost everything after the revolutions there, as the [Credit Suisse Global Investment Returns Yearbook](https://assets.london.edu/hxo16fanegqh/17qoDLtNQRLq7vMWg7fvqb/aeb1575bd2edd4b963c65277c5bfbd7a/global-investment-returns-yearbook-2015.pdf){:target="_blank"} (2015) records.

The third is what isn't measured. Costs and taxes on foreign shares are left out, and in the 1970s some countries didn't let money out freely at all. A spread over countries also does [much less in the month of a crash](/articles/diversification-in-a-crash) than over twenty years.

## What This Means for an Equity Allocation

I would treat the weight of the own market as a risk decision. A higher expected return for your own country needs a reason, and "it did better over the last ten years" was a poor one in 1989 and in 1998. Without such a reason, the case for going abroad rests on avoiding the outcome of a single country, and fifty years of data support that well.

In a risk model the size of the step matters as much as the direction. The first part of the money abroad took away most of the volatility and the last part hardly any, and for a Swiss or American investor the last part added some. Exchange rates are the reason to look at this per currency, above all for a pension fund that pays out in its own.

For a review of an allocation I would put three numbers next to each other: the share held at home, the share of that country in the world market, and the extra return the home market has to earn to justify the gap. The last one is the question French and Poterba asked, and writing it down usually makes clear whether someone really believes it.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: monthly market returns per country and for all developed markets outside the US, in dollars and in local currency, and the US market return, January 1975 to December 2025. For 1900 to 2015 the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6).

**How the series is built:** the country returns are built from company data of MSCI up to 2006 and of Bloomberg from 2007. They weigh companies by market value and include dividends. The index of markets outside the US weighs countries by their place in MSCI's EAFE index and adds Canada. The fifteen countries are those with a return in every month since January 1975. Canada starts in 1977 and is left out, as are the countries that were added later.

**What I did to it:** the exchange rate of each month follows from the return in dollars and the one in local currency. The mix starts every year with equal weights and is converted to the currency of each investor without a hedge. Returns per year are compound. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before costs, taxes and, for the years since 1975, inflation. The periods of twenty years overlap, so they contain little independent evidence. The mix since 1900 averages returns after inflation in each country, which ignores changes in real exchange rates. The long database is thin around the two world wars, and the note of the last chart compares two of its countries with another source.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also has the [long-run asset returns](/projects/financetoolkit/docs/economics/long-run-asset-returns) of eighteen countries. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Kenneth French and James Poterba, [Investor Diversification and International Equity Markets](https://economics.mit.edu/sites/default/files/publications/2006858.pdf){:target="_blank"} (American Economic Review, 1991), five pages that set the question. Claudia Lambert, Luis Molestina Vivar and Michael Wedow, [Is Home Bias Biased?](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2924~b1233846e9.en.pdf){:target="_blank"} (ECB Working Paper 2924), who find a much smaller home bias in euro area funds once they look at where the investors live. Ana Harris and Anil Rao, [Did Home Bias Help?](https://www.msci.com/research-and-insights/quick-take/did-home-bias-help){:target="_blank"} (MSCI, 2021), on the same turns in the American lead.

{% include ft-charts-script.html %}
