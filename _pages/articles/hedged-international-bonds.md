---
title: "Hedged International Bonds Tested: Home Yield, Smaller Swings"
seo_title: "Hedged International Bonds: Nine Countries, 1990 to 2025"
date: 2038-01-19 15:00:00 +0100
last_modified_at: 2038-01-19
permalink: /articles/hedged-international-bonds
excerpt: "For investors in nine countries from 1990 to 2025, foreign government bonds with a currency hedge returned 5.1% a year, the same as their own bonds. The higher foreign yield went into the price of the hedge, and the swings were about a fifth smaller."
description: "Hedged international bonds tested for nine countries, 1990 to 2025: the hedge turned the foreign yield into the home yield, returns matched home bonds and swings were smaller."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A foreign government bond often yields more than the one at home. Once the currency risk is hedged away, the question is what is left of that extra yield, and of the reason to own it."
key_points:
  - "From 1990 to 2025 hedged foreign government bonds returned 5.1% a year on average for investors in nine countries, the same as their own bonds. In none of the nine could the difference be told apart from chance."
  - "The hedge turned the foreign yield into roughly the home yield: for a Japanese investor an average foreign yield of 4.1% became 1.5%, close to the 1.7% of Japanese bonds."
  - "Hedged foreign bonds swung about a fifth less than own bonds from month to month, but over whole years only about a fifteenth less, and in 2022 they lost as much: 13% on average."
cover:
  image: /assets/images/articles/hedged-international-bonds/cover.jpg
  alt: "Painting of a wooden jetty with a tall beacon in a rough grey sea under dark storm clouds, with a sailing boat close to the jetty and other ships further out."
  credit: "Rough Sea at a Jetty, Jacob van Ruisdael, 1650s, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jacob_van_Ruisdael_-_Rough_Sea_at_a_Jetty_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "Jacob van Ruisdael"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 2023 a ten-year US Treasury yielded 4.0%. For a Japanese investor who hedged the dollar, the same bond yielded minus 1.2%, while a ten-year Japanese government bond yielded 0.6%.

Is a foreign bond worth more than one at home once the currency is hedged? For investors in nine countries from 1990 to 2025, hedged foreign bonds returned what their own bonds did, about 5.1% a year, and swung somewhat less. The reason is the hedge itself: it swaps the foreign interest rate for your own, so the higher yield abroad goes into its price.

This matters for every pension fund and insurer that holds bonds from more than one country, because the yield on the screen is not the yield it earns after the hedge. I test it for an investor in each of nine countries who holds the ten-year government bonds of the other eight, with yields and interest rates of the OECD and the Bank for International Settlements (BIS), and check it on the Jordà-Schularick-Taylor Macrohistory Database from 1974. What a hedge does for foreign shares is a different question, with [its own answer per country](/articles/currency-hedging-foreign-stocks).

## The Hedge Swaps the Foreign Rate for Your Own

A currency hedge is a contract to sell the foreign currency later at a rate fixed in advance. The bank that writes it can borrow in one currency and lend in the other, so its price follows from the gap between the two short-term interest rates. This is called covered interest parity. An investor with low rates at home, as in Japan, pays that gap, and one with high rates, as in Australia, receives it. What the hedged bond yields is then the foreign yield, minus the foreign short-term rate, plus the one at home.

The foreign yield looked the same from every country, about 3.9% on average. After the hedge it came close to each investor's own:

{% capture code_yield %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1990-01", "2025-12")

# ten-year government bond yields, and three-month interbank rates with the policy rate where there is none yet
yields = economics.get_long_term_interest_rate(period="monthly", rounding=6)[countries].astype(float).loc[period]
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).loc[period]

# the average yield of the eight other countries, before and after a hedge into the own currency
average = pd.DataFrame({
    country: {
        "Foreign bonds": yields.drop(columns=country).mean(axis=1).mean(),
        "After the hedge": yields.drop(columns=country).sub(rates.drop(columns=country)).add(rates[country], axis=0).mean(axis=1).mean(),
        "Own bonds": yields[country].mean(),
    }
    for country in countries
}).T

# a ten-year US Treasury for a Japanese investor
japan = pd.DataFrame({
    "US Treasury": yields["United States"],
    "Hedged into yen": yields["United States"] - rates["United States"] + rates["Japan"],
    "Japanese bond": yields["Japan"],
})
```
{% endcapture %}
{% include ft-chart.html id="hib-yield" src="/assets/data/article-charts.json" label="Average yield of foreign government bonds before and after a currency hedge and of the own bonds for investors in nine countries, and the US Treasury yield for a Japanese investor, January 1990 to December 2025" code=code_yield mcp="What were the long-term and short-term interest rates of the United States and Japan in December of every year from 1990 to 2025?" %}

**For a Japanese investor an average foreign yield of 4.1% became 1.5% after the hedge, close to the 1.7% that Japanese bonds yielded.** An Australian had it the other way round: the 3.7% abroad became 5.5%, next to 5.4% at home. For all nine investors the hedged yield ended up within about half a percentage point of the home yield.

For a Japanese buyer of US Treasuries the hedge turned against them. From the spring of 2022, when the Federal Reserve [started raising its rate](/articles/fed-hiking-cycle-2022) to fight inflation while the Bank of Japan kept its own near zero, the gap between the two short-term rates grew larger than the yield on the Treasury itself. The hedged Treasury then yielded less than nothing, for two years from late 2022. Higher Treasury yields didn't help that investor, because the dollar rates behind the hedge rose with them.

## With a Hedge, Foreign Bonds Returned What Home Bonds Did

If the hedge leaves roughly the home yield, it should also leave roughly the home return. Each comparison here puts all of the money in foreign bonds against all of it in home bonds, and over 36 years the returns matched:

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
period = slice("1990-01", "2025-12")

# the change of each currency against the dollar at month ends, from the market return in dollars and in local currency
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + local) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]

# a ten-year government bond, bought at par every month and sold a month later at the new yield
yields = economics.get_long_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
coupon = yields.shift(1)
half_years = range(1, 21)
price = sum(coupon / 2 / (1 + yields / 2) ** (n - 1 / 6) for n in half_years) + (1 + yields / 2) ** (1 / 6 - 20)
bonds = (price - 1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country):
    """The bonds of the eight other countries in the currency of one country, without and with a hedge."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).drop(columns=country)
    without = (1 + bonds.drop(columns=country)) * (1 + change) - 1
    return mix(without), mix(without - change + forward)


def worst_fall(returns):
    wealth = (1 + returns).cumprod()
    return (wealth / wealth.cummax() - 1).min()


without = pd.DataFrame({country: foreign(country)[0] for country in countries})
hedged = pd.DataFrame({country: foreign(country)[1] for country in countries})
groups = {"Without a hedge": without, "With a hedge": hedged, "Own bonds": bonds}

per_year = pd.DataFrame({name: (1 + r).prod() ** (12 / len(r)) - 1 for name, r in groups.items()})
volatility = pd.DataFrame({name: r.std() * np.sqrt(12) for name, r in groups.items()})
falls = pd.DataFrame({name: r.apply(worst_fall) for name, r in groups.items()})
```
{% endcapture %}
{% include ft-chart.html id="hib-returns" src="/assets/data/article-charts.json" label="Return, volatility and worst fall of foreign government bonds with and without a currency hedge and of the own bonds for investors in nine countries, January 1990 to December 2025" code=code_returns mcp="What were the long-term and short-term interest rates of Australia, Canada, Germany, Japan, Norway, Sweden, Switzerland, the United Kingdom and the United States in December of every year from 1989 to 2025?" %}

**On average hedged foreign bonds returned 5.1% a year, exactly what the investors' own bonds returned.** The gap was never larger than about 1 percentage point a year, up for the British and down for the Swedes, and in none of the nine countries could it be told apart from chance. Without a hedge foreign bonds returned a little more, 5.3% on average, but the currency decided who gained: the Japanese got 5.6% that way, more than twice their hedged return. The foreign currencies ended the 36 years at about the same level against the yen, so the Japanese kept the higher foreign interest that the hedge would have handed back.

Where they differed was the risk. Volatility measures it: the usual size of the swings over a year. A hedge nearly halved the swings of foreign bonds, as an earlier [test of currency hedging](/articles/currency-hedging-foreign-stocks) also found for bonds, and with it the eight foreign markets together swung less than the investor's own bonds, at 4.5% against 5.7% a year. That held for eight of the nine investors. The worst fall from a high was smaller too, 21% against 23% on average.

Lee Thomas found this in 1989 in [The Performance of Currency-Hedged Foreign Bonds](https://rpc.cfainstitute.org/research/financial-analysts-journal/1989/the-performance-of-currency-hedged-foreign-bonds){:target="_blank"}, for a US investor: hedging can "substantially reduce the volatility of foreign bonds and foreign bond portfolios, while having little effect on their returns". Here the hedge lowered the swings of foreign bonds for all nine investors and left the average return almost unchanged, although for a single country, such as Japan, the currency moved the return a lot.

## Bonds Moved More Alike, and Fell Together in 2022

Hedged foreign bonds lower risk only when they move differently from the bonds at home. Correlation measures that: at one two series always move together, at zero they move independently. For most investors the correlation with their own bonds was high and rose over time:

{% capture code_together %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1990-01", "2025-12")

# the change of each currency against the dollar at month ends, from the market return in dollars and in local currency
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + local) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]

# a ten-year government bond, bought at par every month and sold a month later at the new yield
yields = economics.get_long_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
coupon = yields.shift(1)
half_years = range(1, 21)
price = sum(coupon / 2 / (1 + yields / 2) ** (n - 1 / 6) for n in half_years) + (1 + yields / 2) ** (1 / 6 - 20)
bonds = (price - 1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def hedged(country):
    """The bonds of the eight other countries in the currency of one country, with a hedge renewed every month."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).drop(columns=country)
    without = (1 + bonds.drop(columns=country)) * (1 + change) - 1
    return mix(without - change + forward)


foreign = pd.DataFrame({country: hedged(country) for country in countries})

# correlation with the own bonds over the past five years
five_years = pd.DataFrame({country: foreign[country].rolling(60).corr(bonds[country]) for country in countries}).dropna()
together = pd.DataFrame({"Average of 9 investors": five_years.mean(axis=1), "Japan": five_years["Japan"]})

# half in own bonds and half in hedged foreign bonds, volatility per year before and after 2008
half = 0.5 * bonds + 0.5 * foreign
half_risk = pd.DataFrame({
    "Half own, half hedged foreign": [half.loc[a:z].std() * 12**0.5 for a, z in (("1990", "2007"), ("2008", "2025"))],
    "Own bonds": [bonds.loc[a:z].std() * 12**0.5 for a, z in (("1990", "2007"), ("2008", "2025"))],
}, index=["1990 to 2007", "2008 to 2025"])

# the calendar year 2022
year_2022 = pd.DataFrame({
    "Hedged foreign bonds": (1 + foreign.loc["2022"]).prod() - 1,
    "Own bonds": (1 + bonds.loc["2022"]).prod() - 1,
})
```
{% endcapture %}
{% include ft-chart.html id="hib-together" src="/assets/data/article-charts.json" label="Five-year correlation of hedged foreign government bonds with the own bonds for investors in nine countries and for Japan, December 1994 to December 2025, and their returns in 2022" code=code_together mcp="What were the long-term interest rates of Australia, Canada, Germany, Japan, Norway, Sweden, Switzerland, the United Kingdom and the United States in December of every year from 2019 to 2025?" %}

**For a Japanese investor the correlation was only about 0.4, yet swapping Japanese bonds for hedged foreign ones didn't lower the risk.** Japanese yields fell for most of the period, and from 2016 the Bank of Japan held its ten-year yield near zero under [yield curve control](/articles/yield-curve-control-japan), so after 2008 Japanese bonds swung far less than the hedged foreign ones. Putting half in each still lowered the monthly swings before 2008, as you would expect from a low correlation, but not after it and not over whole years. For the other eight investors the correlation rose from about 0.7 in the late 1990s to about 0.8 from the mid-2000s, and stayed close to that, so their bonds and the foreign ones moved largely alike.

In 2022 inflation rose in nearly every rich country and central banks raised rates faster than in decades. Hedged foreign bonds lost 13% on average that year, as much as the investors' own bonds. Japanese bonds lost only 3%, because the Bank of Japan kept its cap on the yield, while a Japanese investor's hedged foreign bonds lost 16%. With yields rising everywhere at once, spreading over countries didn't cushion the fall.

## The Gain Was Smaller Over Whole Years

Monthly figures make the spreading look larger than it was. The OECD yields are averages over each month, which smooths the returns, and month-to-month noise between countries cancels out in a way that the longer moves of interest rates don't. Over calendar years the picture is plainer:

{% capture code_check %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)
economics = Economics(start_date="1979-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Canada", "Germany", "Japan", "Norway", "Sweden", "Switzerland", "United Kingdom", "United States",
]
period = slice("1990-01", "2025-12")

# the change of each currency against the dollar at month ends, from the market return in dollars and in local currency
dollars = toolkit.performance.get_fama_and_french_country_returns(currency="USD").loc[period, countries]
local = toolkit.performance.get_fama_and_french_country_returns(currency="local").loc[period, countries]
currency = (1 + dollars) / (1 + local) - 1

# three-month interbank rates at the end of the month before, and the policy rate where there is none yet
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
policy = economics.get_central_bank_policy_rate(period="monthly", rounding=6)[countries].astype(float)
rates = interbank.fillna(policy.ffill()).shift(1).loc[period]

# a ten-year government bond, bought at par every month and sold a month later at the new yield
yields = economics.get_long_term_interest_rate(period="monthly", rounding=6)[countries].astype(float)
coupon = yields.shift(1)
half_years = range(1, 21)
price = sum(coupon / 2 / (1 + yields / 2) ** (n - 1 / 6) for n in half_years) + (1 + yields / 2) ** (1 / 6 - 20)
bonds = (price - 1).loc[period]


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def foreign(country):
    """The bonds of the eight other countries in the currency of one country, without and with a hedge."""
    change = ((1 + currency).div(1 + currency[country], axis=0) - 1).drop(columns=country)
    forward = ((1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1).drop(columns=country)
    without = (1 + bonds.drop(columns=country)) * (1 + change) - 1
    return mix(without), mix(without - change + forward)


def calendar_years(returns):
    return (1 + returns).groupby(returns.index.year).prod() - 1


years = pd.DataFrame({
    "Without a hedge": {country: calendar_years(foreign(country)[0]).std() for country in countries},
    "With a hedge": {country: calendar_years(foreign(country)[1]).std() for country in countries},
    "Own bonds": calendar_years(bonds).std(),
})

# the long-run check: yearly bond and bill returns from 1974, the hedge earning the gap between the bill rates
long_run = Economics(start_date="1974-01-01", end_date="2020-12-31")
long_bonds = long_run.get_long_run_asset_returns(asset_class="bonds", countries=countries, accept_licence=True)
long_bills = long_run.get_long_run_asset_returns(asset_class="bills", countries=countries, accept_licence=True)
long_hedged = pd.DataFrame({
    country: (((1 + long_bonds.drop(columns=country)) / (1 + long_bills.drop(columns=country))).mul(1 + long_bills[country], axis=0) - 1).mean(axis=1)
    for country in long_bonds.columns
})
long_years = pd.DataFrame({"Hedged foreign bonds": long_hedged.std(), "Own bonds": long_bonds.std()})
```
{% endcapture %}
{% include ft-chart.html id="hib-check" src="/assets/data/article-charts.json" label="Volatility of yearly returns of hedged and unhedged foreign government bonds and of the own bonds for investors in nine countries, 1990 to 2025, and of hedged foreign and own bonds from 1974 to 2020" code=code_check mcp="Using the Jordà-Schularick-Taylor long-run asset returns, what were the yearly returns of government bonds and bills of Australia, Germany, Japan, Norway, Sweden, Switzerland, the United Kingdom and the United States from 1974 to 2020?" %}

**Over whole years hedged foreign bonds swung 7.8% against 8.4% for own bonds, a gap of about a fifteenth instead of a fifth.** They were calmer in six of the nine countries, and their yearly returns moved almost in step with those at home, at a correlation of about 0.9. The hedge itself still mattered just as much: without it the yearly swings were 11%.

The long-run data says the same. In the Macrohistory Database, which has eight of the nine countries, hedged foreign bonds returned 7.5% a year from 1974 to 2020, against 7.4% for own bonds, and swung less in five of the eight. There the correlation rose from about 0.5 before 1990 to about 0.85 after it. So world bond markets have come to move more alike, and the spreading gain of the 1970s and 1980s is not the one to plan on.

The price of the hedge can mislead too. It is calculated here from interbank rates, as covered interest parity says. Since the financial crisis of 2008, investors who hedged dollars from yen or euros paid more than that, as [the BIS describes](https://www.bis.org/publ/qtrpdf/r_qt1609e.htm){:target="_blank"}. The extra cost doesn't have to be large to matter, because hedged foreign and own bonds were never more than about 1 percentage point a year apart in return.

## What This Means for a Bond Allocation

I would read a foreign bond's yield only after the hedge. The extra yield abroad mostly reflects higher short-term rates there, and the hedge hands those back. What is left is the foreign term premium, the extra yield for lending long in that country, and in these data it kept the hedged yield within about half a percentage point of the one at home. Hansson, Liljeblom and Löflund came to a similar view in [International Bond Diversification Strategies](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2008-Athens/papers/Liljeblom.pdf){:target="_blank"} (2008): on data from 1997 to 2006, neither hedged nor unhedged foreign government bonds gave investors from different countries a diversification benefit that was clearly more than chance.

Spreading over countries lowers risk, as the textbook says, and a hedged foreign bond is close to a home bond with its risk spread over more governments and more interest-rate cycles. The gain was clear from month to month and modest over whole years. In a year in which yields rise everywhere, as in 2022, it disappears. Where the home bond market is unusually calm, as Japan's was under its central bank's cap, replacing home bonds with hedged foreign ones can add risk instead of spreading it.

Next to that, unhedged foreign bonds are a different holding. With swings of about 11% a year, they are mostly a currency position with some bonds attached, and should be judged as one. For a fund with liabilities in its own currency, I would hedge foreign bonds close to fully and then check, every year, how the hedged yield compares with the yield at home.

### Data and method

**Source:** ten-year government bond yields and three-month interbank rates of the OECD, and policy rates of the BIS, monthly from January 1990 to December 2025. The month-end exchange rates follow from the stock market returns per country in dollars and in local currency of the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. Yearly returns of government bonds and bills of the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6, for non-commercial use) from 1974 to 2020, where that database ends.

**How the series is built:** the OECD yields and interest rates are averages of daily rates over the month. Each investor holds an equal mix of the ten-year bonds of the eight other countries, back to equal weights every January. The nine countries are those with yields, interest rates and exchange rates over the whole period. Canada is not in the Macrohistory Database, so the long-run check has eight.

**What I did to it:** a ten-year bond is bought at par every month at last month's yield and sold a month later at the new one, with two coupons a year. The hedge sells the value at the start of each month forward, at a price calculated from the two interest rates at the end of the month before. The policy rate is used where a country has no interbank rate yet (Japan to 2002, Switzerland to 1999), and the last known one for Japan between March 1999 and July 2001. In the long-run check the hedge earns the gap between the two bill returns each year. When I say that a difference could be chance, its t-value is below 2; the values are in the notes of the second chart.

**Limits:** returns are before costs, taxes and inflation. The monthly averages smooth the bond returns, which is why the calendar-year check matters. Real forward rates can differ from what interest rates imply, which made hedging dollars dearer for yen and euro investors after 2008. A constant ten-year bond is simpler than a bond index, which holds a range of maturities and, in some countries, a different share of long bonds.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also has the [long-term interest rates](/projects/financetoolkit/docs/economics/long-term-interest-rate) and [short-term interest rates](/projects/financetoolkit/docs/economics/short-term-interest-rate) used for the hedge. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Lee Thomas, [The Performance of Currency-Hedged Foreign Bonds](https://rpc.cfainstitute.org/research/financial-analysts-journal/1989/the-performance-of-currency-hedged-foreign-bonds){:target="_blank"} (Financial Analysts Journal, 1989). Haim Levy and Zvi Lerman, [The Benefits of International Diversification in Bonds](https://rpc.cfainstitute.org/research/financial-analysts-journal/1988/the-benefits-of-international-diversification-in-bonds){:target="_blank"} (Financial Analysts Journal, 1988). Mats Hansson, Eva Liljeblom and Anders Löflund, [International Bond Diversification Strategies: The Impact of Currency, Country, and Credit Risk](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2008-Athens/papers/Liljeblom.pdf){:target="_blank"} (working paper, 2008).

{% include ft-charts-script.html %}
