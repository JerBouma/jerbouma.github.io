---
title: "Does Currency Hedging Pay Off for Foreign Stocks?"
seo_title: "Currency Hedging of Foreign Stocks: 9 Countries Since 1980"
date: 2030-07-23 15:00:00 +0200
last_modified_at: 2028-01-13
permalink: /articles/currency-hedging-foreign-stocks
excerpt: "For investors in nine countries from 1980 to 2025, a currency hedge made foreign shares calmer and hardly changed what they returned. Australians and Canadians were the exception, because their own currency already softened the falls."
description: "Currency hedging of foreign stocks tested for nine countries, 1980 to 2025: the hedge made foreign shares calmer, barely changed the return and nearly halved the swings of foreign bonds."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Whoever buys shares abroad also buys the currency. A famous paper called getting rid of that risk a free lunch, and whether that holds depends on where you live."
key_points:
  - "Over 46 years a currency hedge hardly changed what foreign shares returned, about 11% a year either way. In each of the nine countries the difference could simply be chance."
  - "The hedge made foreign shares calmer for most investors. In Australia and Canada it didn't help, because their own currency tends to fall when shares fall, which softens the loss."
  - "For foreign government bonds the hedge is the clearer case: it nearly halved their swings on average and lowered them in all nine countries."
cover:
  image: /assets/images/articles/currency-hedging-foreign-stocks/cover.jpg
  alt: "Painting of a wide, wet street crossing in Paris, with a man in a top hat and a woman sharing a grey umbrella in front and other people under umbrellas behind them."
  credit: "Gustave Caillebotte, Paris Street; Rainy Day, 1877, Art Institute of Chicago, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gustave_Caillebotte_-_Paris_Street;_Rainy_Day_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "Gustave Caillebotte"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

During the financial crisis, from the end of October 2007 to February 2009, a Japanese investor lost almost two thirds on a spread of foreign shares. An Australian with nearly the same shares lost about a third. The difference came from the exchange rate.

Does it pay to hedge that away? For most investors a hedge did what theory promises: foreign shares became calmer and returned about the same. The exceptions are Australians and Canadians, whose own currency tends to fall when shares fall and so already softens the loss.

Everyone with money abroad makes this choice, even by doing nothing. Spreading money over countries is a good idea either way, and the question here is only what to do with the currencies that come with it. I test it for investors in nine countries, each of whom holds the stock markets of the other eight in equal parts. The country returns come from Kenneth French's library and the interest rates from the OECD and the Bank for International Settlements (BIS), from 1980 to 2025.

## The Hedge Cost Little on Average and Much More in Japan

A currency hedge is a contract to sell the foreign currency a month later at a rate that is fixed today. Whatever the exchange rate does to the shares, the contract does the opposite.

In 1988 André Perold and Evan Schulman called this a free lunch in [the Financial Analysts Journal](https://rpc.cfainstitute.org/research/financial-analysts-journal/1988/the-free-lunch-in-currency-hedging-implications-for-investment-policy-and-peformance-standards){:target="_blank"}. Shareholders are paid for the risk of owning shares, but nobody is paid in the long run for holding a foreign currency, because what one side of an exchange rate gains the other side loses. Taking that risk away should then cost nothing apart from the transaction costs. Over 46 years that is roughly what happened:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1980-01", "2025-12")

# monthly stock market returns with dividends, and the currency move that follows from them
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
shares = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + shares) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country, assets):
    """The eight other markets in the currency of one country: the currency move, the forward points, both returns."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).loc[assets.index].drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).loc[assets.index].drop(columns=country)
    without = (1 + assets.drop(columns=country)) * (1 + change) - 1
    return change, forward, mix(without), mix(without - change + forward)


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


result = {}
for country in countries:
    change, forward, without, hedged = foreign(country, shares)
    result[country] = {
        "Without a hedge": per_year(without),
        "With a hedge": per_year(hedged),
        "Hedge with 0.2% of costs": per_year(hedged - 0.002 / 12),
        # averages per year as log changes
        "Interest gap received": 12 * np.log1p(forward).mean().mean(),
        "Currency move": 12 * np.log1p(change).mean().mean(),
    }
result = pd.DataFrame(result).T
```
{% endcapture %}
{% include ft-chart.html id="chr-returns" src="/assets/data/article-charts.json" label="Return per year of foreign shares with and without a currency hedge for investors in nine countries, and the interest gap and currency moves behind the difference, January 1980 to December 2025" code=code_returns mcp="Using the monthly country returns of Kenneth French and short-term interest rates, what did an equal mix of the other eight stock markets out of Australia, Canada, Germany, Japan, Norway, Sweden, Switzerland, the United Kingdom and the United States return per year from January 1980 to December 2025 for a Japanese and for an Australian investor, with and without a currency hedge renewed every month?" %}

**On average foreign shares returned about 11% a year, with or without a hedge.** Some investors did a little better with it and some a little worse, and in each of the nine countries the difference could simply be chance, even after 46 years.

Japanese investors paid the most for the hedge, almost 2 percentage points a year. The price of the contract follows from [the difference between the two interest rates](/articles/forward-premium-puzzle), so an investor with low rates at home, as in Japan, pays that gap, and one with high rates, as in Australia, usually receives it. For the Japanese the gap came to about 3 percentage points a year, while the foreign currencies fell against the yen by less than half of that. Nobody could have known in 1980 that Japan would end up with the largest bill.

## Most Investors Had a Calmer Ride

If holding a foreign currency earns nothing, the benefit of removing it should show up as less risk. Volatility measures that risk: it is the usual size of the swings in a year. Without a hedge, foreign shares were the bumpiest ride for a Japanese investor, who counts in yen, and the calmest for an Australian, who counts in Australian dollars:

{% capture code_risk %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1980-01", "2025-12")

# monthly stock market returns with dividends, and the currency move that follows from them
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
shares = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + shares) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country, assets):
    """The eight other markets in the currency of one country: the currency move, the forward points, both returns."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).loc[assets.index].drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).loc[assets.index].drop(columns=country)
    without = (1 + assets.drop(columns=country)) * (1 + change) - 1
    return change, forward, mix(without), mix(without - change + forward)


without = pd.DataFrame({country: foreign(country, shares)[2] for country in countries})
hedged = pd.DataFrame({country: foreign(country, shares)[3] for country in countries})


def volatility(returns):
    return returns.std() * 12**0.5


risk = pd.DataFrame({
    "Without a hedge": volatility(without), "With a hedge": volatility(hedged), "Own market": volatility(shares),
})
since_2000 = pd.DataFrame({
    "Without a hedge": volatility(without.loc["2000":]), "With a hedge": volatility(hedged.loc["2000":]),
})

# before and after the paper of 1988
to_1988 = (volatility(hedged.loc[:"1988"]) < volatility(without.loc[:"1988"])).sum()
from_1989 = (volatility(hedged.loc["1989":]) < volatility(without.loc["1989":])).sum()

# from nothing hedged (0%) to everything (100%)
by_share = pd.DataFrame({
    share: volatility(without * (1 - share / 100) + hedged * share / 100) for share in range(0, 101, 10)
}).T
by_share["Average of 9 countries"] = by_share[countries].mean(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="chr-risk" src="/assets/data/article-charts.json" label="Volatility per year of foreign shares with and without a currency hedge for investors in nine countries, January 1980 to December 2025, from 2000, and by the share that is hedged" code=code_risk mcp="Using the monthly country returns of Kenneth French and short-term interest rates, what was the volatility per year from January 1980 to December 2025 of an equal mix of foreign stock markets for investors in the United States, Japan, Switzerland and Australia, with and without a currency hedge renewed every month?" %}

**On average the hedge took about an eighth off the swings of foreign shares.** It helped the Japanese, the Swiss and the Americans most. In an earlier test these were also the three countries where [a spread over foreign markets was bumpier than staying at home](/articles/home-bias-equity-returns) as long as the currency came along. With a hedge the foreign shares were calmer than the home market in all three.

For Australians and Canadians the hedge made almost no difference, and since 2000 it made the ride clearly bumpier for Australians.

Hedging half of the currency already gave the average investor most of the gain. For an Australian, hedging about half or a little less was the calmest choice of all, because a bit of foreign currency softens the falls and a lot of it adds swings of its own.

## The Australian Dollar Falls When Shares Fall

What makes Australia different from Japan is what its currency does in bad months. I took the tenth of months in which the nine stock markets lost the most, about 7% on average, and looked at what each investor's own currency did in them:

{% capture code_bad %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1980-01", "2025-12")

# monthly stock market returns with dividends, and the currency move that follows from them
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
shares = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + shares) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country, assets):
    """The eight other markets in the currency of one country: the currency move, the forward points, both returns."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).loc[assets.index].drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).loc[assets.index].drop(columns=country)
    without = (1 + assets.drop(columns=country)) * (1 + change) - 1
    return change, forward, mix(without), mix(without - change + forward)


# the tenth of months in which the nine markets fell the most on average, each in its own currency
average = shares.mean(axis=1)
worst = average < average.quantile(0.1)
own_currency = pd.Series({
    country: (1 / (1 + foreign(country, shares)[0])).mean(axis=1)[worst].mean() - 1 for country in countries
}).sort_values()

# the financial crisis, from the end of October 2007 to the end of February 2009
crisis = slice("2007-11", "2009-02")
loss = pd.DataFrame({
    country: {
        "Without a hedge": (1 + foreign(country, shares)[2].loc[crisis]).prod() - 1,
        "With a hedge": (1 + foreign(country, shares)[3].loc[crisis]).prod() - 1,
    }
    for country in countries
}).T
```
{% endcapture %}
{% include ft-chart.html id="chr-bad" src="/assets/data/article-charts.json" label="Average change of the investor's own currency in the worst tenth of months for shares, and the return of foreign shares from November 2007 to February 2009 with and without a currency hedge" code=code_bad mcp="What were the exchange rates of Australia, Canada, Japan and Switzerland per US dollar at the end of each month from October 2007 to February 2009, and how much did each currency rise or fall against the dollar over that period?" %}

**In an average bad month the Australian dollar fell by about 2% and the yen rose by almost as much.** When your own currency falls, foreign money is worth more at home, which makes up for part of the loss on the shares. When it rises, you lose on the shares and on the currency. The US dollar and the Swiss franc behaved like the yen, and the Canadian dollar like the Australian one.

John Campbell, Karine Serfaty-de Medeiros and Luis Viceira found the same for 1975 to 2005 in [Global Currency Hedging](https://econpapers.repec.org/RePEc:nbr:nberwo:13088){:target="_blank"}. The US dollar, the euro and the Swiss franc moved against world stock markets, which in their view makes them attractive to cautious investors even at a low return.

In the crisis of 2007 to 2009 all nine investors lost about half with a hedge, because they held nearly the same shares. So the gap between the Japanese and the Australian investor at the start of this article came from the currency.

## Foreign Bonds Are the Clearer Case

Shares swing so much by themselves that the exchange rate is only part of their risk. Government bonds are far calmer, so the currency makes up most of their risk. Ten-year government bonds can be followed from 1990, and for them the choice was much easier:

{% capture code_bonds %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1980-01", "2025-12")

# monthly stock market returns with dividends, and the currency move that follows from them
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
shares = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + shares) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country, assets):
    """The eight other markets in the currency of one country: the currency move, the forward points, both returns."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).loc[assets.index].drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).loc[assets.index].drop(columns=country)
    without = (1 + assets.drop(columns=country)) * (1 + change) - 1
    return change, forward, mix(without), mix(without - change + forward)


# a ten-year government bond, bought at par every month and sold a month later at the new yield
yields = economics.get_long_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
coupon = yields.shift(1)
half_years = range(1, 21)
price = sum(coupon / 2 / (1 + yields / 2) ** (n - 1 / 6) for n in half_years) + (1 + yields / 2) ** (1 / 6 - 20)
bonds = (price - 1).loc["1990-01":"2025-12"]

risk = pd.DataFrame({
    country: {
        "Without a hedge": foreign(country, bonds)[2].std() * 12**0.5,
        "With a hedge": foreign(country, bonds)[3].std() * 12**0.5,
        "Own bonds": bonds[country].std() * 12**0.5,
    }
    for country in countries
}).T
average = risk.mean()
```
{% endcapture %}
{% include ft-chart.html id="chr-bonds" src="/assets/data/article-charts.json" label="Volatility per year of foreign government bonds with and without a currency hedge and of the own bonds for investors in nine countries, January 1990 to December 2025" code=code_bonds mcp="What were the long-term interest rates of Australia, Canada, Germany, Japan, Norway, Sweden, Switzerland, the United Kingdom and the United States at the end of each year from 1989 to 2025, and the exchange rates per US dollar at the same dates?" %}

**A hedge nearly halved the swings of foreign government bonds, and it lowered them in all nine countries.** Without it, foreign bonds swung more than the investor's own bonds. With it they swung less on average, which is the gain you would expect from spreading over eight countries.

Campbell and his co-authors also arrive at an almost full hedge for bonds. Someone who buys foreign bonds for safety and leaves the currency open mostly holds a currency position.

## A Hedge Can Look Like a Mistake for Ten Years

The averages since 1980 hide long stretches in which the hedge was painful:

{% capture code_ten %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1980-01", "2025-12")

# monthly stock market returns with dividends, and the currency move that follows from them
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
shares = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + shares) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country, assets):
    """The eight other markets in the currency of one country: the currency move, the forward points, both returns."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).loc[assets.index].drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).loc[assets.index].drop(columns=country)
    without = (1 + assets.drop(columns=country)) * (1 + change) - 1
    return change, forward, mix(without), mix(without - change + forward)


def ten_years(returns):
    return np.expm1(np.log1p(returns).rolling(120).sum().dropna() / 10)


# what the hedge added per year over the past ten years
added = pd.DataFrame({
    country: ten_years(foreign(country, shares)[3]) - ten_years(foreign(country, shares)[2]) for country in countries
})

# the gains and losses on the forward contracts alone, over twelve months
contracts = pd.DataFrame({
    country: (foreign(country, shares)[1] - foreign(country, shares)[0]).mean(axis=1) for country in countries
})
cash = contracts.rolling(12).sum().dropna()

# in how many countries the hedged mix was calmer over ten years
spread = pd.DataFrame({
    country: [np.log1p(foreign(country, shares)[k]).rolling(120).sum().std() for k in (2, 3)] for country in countries
})
calmer_over_ten_years = (spread.loc[1] < spread.loc[0]).sum()
```
{% endcapture %}
{% include ft-chart.html id="chr-ten" src="/assets/data/article-charts.json" label="What a currency hedge added per year over the past ten years for a US and a Japanese investor, and the gains and losses on the forward contracts over twelve months, to December 2025" code=code_ten mcp="What were the exchange rate of the Swedish krona per US dollar at the end of each month from August 1992 to August 1993, and the short-term interest rates of Sweden and the United States in the same months?" %}

**An American who looked back in early 1995 had lost about 8 percentage points a year to the hedge over the previous ten years.** Those ten years began at the peak of the dollar, shortly before [the Plaza Accord of 1985](/articles/plaza-accord-1985), in which five governments agreed to bring it down. Over the ten years to late 2022, after a long rise of the dollar, the hedge added about 5 points a year. The long-run result for an American comes down to a few swings like these, so 46 years hold less evidence than it seems.

A hedge also needs cash. The contracts are settled in money, while the gain on the shares is only on paper. After Sweden [let the krona go in November 1992](/articles/nordic-banking-crisis-1990s), a Swedish investor had to pay out on the contracts, within a year, about a third of what the foreign shares were worth. The shares were worth more in kronor by then, but a fund without enough cash had to sell some of them to pay the bank.

Kenneth Froot argued in [Currency Hedging over Long Horizons](https://ideas.repec.org/p/nbr/nberwo/4355.html){:target="_blank"} (1993) that a hedge lowers risk over months but not over many years. Here the calming effect also gets smaller over longer periods, but with fewer than five separate decades in the data I wouldn't put much weight on that.

## What This Means for a Hedge Ratio

I would start with the home currency and the liabilities (what has to be paid out), and only then look at the foreign markets. A pension fund that pays out in yen or Swiss francs has a currency that tends to rise in the worst months, so leaving the currency open adds to its losses when it can least afford them. A fund in Australian dollars is in the opposite position: its currency tends to fall in those months, so a full hedge takes away something useful.

For the expected return of a hedge I would assume zero, before costs. The interest gap is known in advance and can be large, but the past doesn't show reliably how much of it the exchange rate gives back. A policy that only works if the hedge earns something is a currency bet and should be treated as one.

In a risk model I would let each currency move with shares the way it did in bad months, instead of using one average figure for all months. Next to that I would stress-test the cash, because Swedish investors in 1993 faced a bill on the contracts of about a third of the value of their foreign shares within a year. How often the hedge is settled, and what can be sold to pay for it, then matter as much as the hedge ratio, the share of the currency risk that is hedged.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"} for monthly stock market returns per country, in dollars and in local currency. Three-month interbank rates and ten-year government bond yields come from the OECD, and policy rates from the BIS. All data runs to December 2025. The shares start in January 1980 and the bonds in January 1990.

**How the series is built:** the country returns weigh companies by market value and include dividends. They are built from company data of MSCI up to 2006 and of Bloomberg from 2007. The nine countries are those with returns, interest rates and bond yields over the whole period.

**What I did to it:** the exchange rate of each month follows from the return in dollars and the one in local currency. The hedge sells the value at the start of each month forward, at a price calculated from the two interest rates. The policy rate is used where a country has no interbank rate yet, and the last known one for Japan between March 1999 and July 2001, when the Bank of Japan kept its rate at practically zero. Mixes go back to equal weights every January. When I say that a difference could be chance, its t-value is below 2, and the range is in the notes of the first chart.

**Limits:** returns are before taxes and inflation, and before costs unless stated. Actual forward rates can differ from interest rates. After 2007 investors paid extra to borrow dollars through the currency market, notably from euros and yen, as [the BIS describes](https://www.bis.org/publ/qtrpdf/r_qt1609e.htm){:target="_blank"}, so hedging dollars cost them somewhat more than it does here. In the early 1980s not every currency could be hedged freely. The periods of ten years overlap. Over ten-year periods the hedged shares were still calmer in six of the nine countries. Before 1989 the hedge lowered the volatility in all nine countries, and from 1989 in seven. With half of the foreign money in American shares, closer to the weights of the world market, Australia and Canada were again the only two where it didn't lower it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also has the [exchange rates](/projects/financetoolkit/docs/economics/exchange-rates) and [short-term interest rates](/projects/financetoolkit/docs/economics/short-term-interest-rate) used for a hedge. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** André Perold and Evan Schulman, [The Free Lunch in Currency Hedging](https://rpc.cfainstitute.org/research/financial-analysts-journal/1988/the-free-lunch-in-currency-hedging-implications-for-investment-policy-and-peformance-standards){:target="_blank"} (Financial Analysts Journal, 1988), the paper that set the question. John Campbell, Karine Serfaty-de Medeiros and Luis Viceira, [Global Currency Hedging](https://econpapers.repec.org/RePEc:nbr:nberwo:13088){:target="_blank"} (Journal of Finance, 2010), on which currencies protect against falling shares. Momtchil Pojarliev, [Some Like It Hedged](https://rpc.cfainstitute.org/-/media/documents/article/rf-brief/some-like-it-hedged.pdf){:target="_blank"} (CFA Institute Research Foundation, 2018), on how institutions deal with the choice.

{% include ft-charts-script.html %}
