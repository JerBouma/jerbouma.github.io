---
title: "Purchasing Power Parity Works in Decades, Not Years"
seo_title: "Purchasing Power Parity Test: 68 Currencies Since 1950"
date: 2029-05-08 15:00:00 +0200
last_modified_at: 2027-08-19
permalink: /articles/purchasing-power-parity
excerpt: "Differences in inflation explain about two thirds of what exchange rates did over 20 years, and only a tenth of what they did over one. A currency that looked cheap against the dollar tended to rise over five years, but not after 2015."
description: "Purchasing power parity tested on 68 currencies from 1950 to 2025: inflation explains about two thirds of exchange rate changes over 20 years and a tenth over one year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "One of the oldest theories of exchange rates says they follow prices. They do, but so slowly that a currency can stay cheap or expensive for most of a decade."
key_points:
  - "Over a single year, differences in inflation explain a tenth of how exchange rates move. Over twenty years they explain about two thirds."
  - "A currency can stay far from where prices would put it for years: for the major currencies it took about six years for half of such a gap to close."
  - "Currencies that looked cheap tended to rise over the next five years, but most of that came from three periods of an expensive dollar, and the last one, after 2015, did not work."
cover:
  image: /assets/images/articles/purchasing-power-parity/cover.jpg
  alt: "Painting of a man in a large orange hat who weighs coins on a small balance, next to a woman leafing through an account book, with piles of gold and silver coins on a green table."
  credit: "The Merchant and His Wife, Marinus van Reymerswaele, 1540, Statens Museum for Kunst, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Marinus_van_Reymerswale_-_The_Merchant_and_his_Wife_-_KMSsp334_-_Statens_Museum_for_Kunst.jpg"
  position: "50% 40%"
  creator: "Marinus van Reymerswaele"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1950 a pound bought $2.80, and in 2025 it bought $1.32. Over those 75 years prices rose much faster in the United Kingdom than in the United States. That difference alone would have taken the pound to $1.17.

So do exchange rates follow prices? Over decades they do. For 19 rich countries, differences in inflation explain about two thirds of how their exchange rates against the dollar changed over 20 years, and only a tenth of how they changed over one year. Anyone who values a currency, estimates what foreign investments will return over the long run, or decides whether to hedge (protect against) currency moves needs to know how long it takes before the theory starts to work. I use the yearly exchange rates and consumer prices of the Global Macro Database, for 68 currencies from 1950 to 2025 and in more detail from 1973, when the major currencies started to float.

## Over 75 Years Inflation Set the Exchange Rate

The theory is called purchasing power parity. The Swedish economist Gustav Cassel [developed it after the First World War](https://www.econlib.org/library/Enc/bios/Cassel.html){:target="_blank"}, when governments had to decide at which rates their currencies should return after years of very different inflation. Money is worth what it buys, he argued, so if prices double in one country and stay the same in another, the first currency should lose half its value. Over 75 years the currencies with the most inflation did lose the most against the dollar:

{% capture code_long %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

# yearly averages: the price of a US dollar, and consumer prices
fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)

# in logs: the price of a dollar, prices against the United States, and the value of the currency after prices
rate = np.log(fx.where(fx > 0))
prices = np.log(cpi.where(cpi > 0))
prices = prices.sub(prices["United States"], axis=0)
real = prices - rate

# currencies with complete data, without Panama, which uses the dollar, and fourfold jumps in a single year
real = real.dropna(axis=1).drop(columns=["United States", "Panama"])
currencies = real.columns[real.diff().abs().max() < np.log(4)]

inflation = (prices.loc[2025] - prices.loc[1950])[currencies]
change = (rate.loc[2025] - rate.loc[1950])[currencies]
per_year = pd.DataFrame({"Inflation gap": np.exp(inflation / 75) - 1, "Price of a dollar": np.exp(change / 75) - 1})

# R² of all currencies, and of those within 3 points of US inflation
close = per_year["Inflation gap"].abs() < 0.03
r_squared = {"All": inflation.corr(change) ** 2, "Close to US inflation": inflation[close].corr(change[close]) ** 2}
```
{% endcapture %}
{% include ft-chart.html id="ppp-long" src="/assets/data/article-charts.json" label="Inflation above US inflation and rise in the price of a dollar per year, 68 currencies, 1950 to 2025" code=code_long mcp="What were the consumer price index and the exchange rate against the US dollar of the United Kingdom, Mexico, South Africa and Switzerland in 1950 and in 2025, with US consumer prices next to them?" %}

**Almost every currency ended close to where its inflation would have put it.** Inflation explains nearly all of the differences between them, which means that knowing a country's inflation since 1950 tells you almost exactly what happened to its currency. Argentina and Brazil had inflation of more than 55% a year above that of the United States, and the dollar rose against their currencies by about as much.

Countries with very high inflation make the fit look better than it is, though. For the currencies whose inflation stayed close to the American rate, inflation still explains about four fifths of the differences, and some went their own way. The Swiss franc gained more against the dollar than prices account for, and after 75 years it bought about twice as much in the United States as it would have at parity.

## Over One Year Inflation Explained Little

Few investors have 75 years. So for the 19 rich countries I compared inflation and the exchange rate over every period from one year to 30 since 1973. Over longer periods the exchange rate followed prices much more closely:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

# yearly averages: the price of a US dollar, and consumer prices
fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)

# in logs: the price of a dollar, prices against the United States, and the value of the currency after prices
rate = np.log(fx.where(fx > 0))
prices = np.log(cpi.where(cpi > 0))
prices = prices.sub(prices["United States"], axis=0)
real = prices - rate

major = ["United Kingdom", "Germany", "Japan", "Switzerland", "Sweden", "Norway", "Canada", "Australia", "New Zealand"]
rich = major + [
    "France", "Italy", "Spain", "Portugal", "Netherlands", "Belgium", "Austria", "Ireland", "Finland", "Denmark",
]


def by_horizon(currencies, start=1973, horizons=(1, 2, 3, 5, 10, 15, 20, 25, 30)):
    """R² and median gaps over all periods of each length since the start year."""
    rows = {}
    for years in horizons:
        inflation = prices[currencies].diff(years).loc[start + years:2025].stack()
        change = rate[currencies].diff(years).loc[start + years:2025].stack()
        rows[years] = {
            "R²": inflation.corr(change) ** 2,
            "Inflation gap": (np.exp(inflation.abs()) - 1).median(),
            "Gap to parity": (np.exp((change - inflation).abs()) - 1).median(),
            "Error without change": (change**2).mean() ** 0.5,
            "Error with actual inflation": ((change - inflation) ** 2).mean() ** 0.5,
        }
    return pd.DataFrame(rows).T


result = by_horizon(rich)

# the sensitivity check: the nine major currencies since the start of the euro
since_1999 = by_horizon(major, start=1999, horizons=(1, 5, 10))
```
{% endcapture %}
{% include ft-chart.html id="ppp-horizon" src="/assets/data/article-charts.json" label="Share of exchange rate changes explained by inflation differences, and the gap to parity, by length of the period, 1973 to 2025" code=code_horizon mcp="How did the yearly consumer price index and the exchange rate against the US dollar of Italy, Spain, Germany and Japan change over the 20 years from 1973 to 1993?" %}

**Inflation explained a tenth of exchange rate changes over one year and about two thirds over twenty.** Over one year, inflation in one of these countries typically differed from American inflation by about 1%, while the exchange rate easily ended 5% away from where that difference would have put it. The difference in prices keeps building up year after year, but the distance between the exchange rate and prices stays within limits. So over longer periods prices matter more.

It also makes the theory a weak forecast. Richard Meese and Kenneth Rogoff showed in 1983 that [none of the models they tested beat a guess of no change](https://users.ssc.wisc.edu/~behansen/390/MeeseRogoff.pdf){:target="_blank"} for periods up to a year. In my data, even a forecast that knew the next year's inflation in advance was hardly better than assuming the exchange rate stays where it is.

## Currencies Stayed Far From Parity for Years

How far can an exchange rate drift from prices? Take a currency's value in dollars and correct it for price rises in both countries. If the theory held every year, the result would be a flat line. For the yen it was far from flat:

{% capture code_real %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

# yearly averages: the price of a US dollar, and consumer prices
fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)

# in logs: the price of a dollar, prices against the United States, and the value of the currency after prices
rate = np.log(fx.where(fx > 0))
prices = np.log(cpi.where(cpi > 0))
prices = prices.sub(prices["United States"], axis=0)
real = prices - rate

# value in dollars after prices, with the average of 1973 to 2025 at 100
level = np.exp(real.loc[1973:2025, ["United Kingdom", "Japan", "Switzerland"]])
level = level / level.mean() * 100


def half_life(currencies):
    """Years until half of the distance from the average is gone."""
    distance = real.loc[1973:2025, currencies] - real.loc[1973:2025, currencies].mean()
    before, after = distance.iloc[:-1].to_numpy(), distance.iloc[1:].to_numpy()
    return np.log(0.5) / np.log((before * after).sum() / (before**2).sum())


major = ["United Kingdom", "Germany", "Japan", "Switzerland", "Sweden", "Norway", "Canada", "Australia", "New Zealand"]
half_lives = {"Nine": half_life(major)} | {name: half_life([name]) for name in level}

# where prices alone would have put the yen per dollar in 2025, by starting year
yen = np.exp(rate["Japan"] + prices.loc[2025, "Japan"] - prices["Japan"])[[1950, 1973, 1995]]
```
{% endcapture %}
{% include ft-chart.html id="ppp-real" src="/assets/data/article-charts.json" label="Value of the pound, the yen and the Swiss franc in dollars after prices, 1973 to 2025, average at 100" code=code_real mcp="What were the yearly exchange rates against the US dollar and the consumer price indices of the United Kingdom, Japan, Switzerland and the United States from 1973 to 2025?" %}

In 1995 the yen was more than half above its average of these 53 years, and in 2025 it was almost half below it, close to its low of the year before.

**For nine major currencies, the yen among them, it took about six years for half of such a gap to disappear.** For all 19 countries it's four to five years, within the [range of three to five years](https://users.ssc.wisc.edu/~mchinn/taylor&taylor_PPP_JEP.pdf){:target="_blank"} that Rogoff reported in 1996 after reviewing earlier studies. He called it a puzzle, because wages and prices adjust much faster than that. The yen came back so slowly that it is hard to say whether it came back at all. Over two centuries the pound shows [the same picture](/articles/pound-to-dollar-exchange-rate-history), with long stretches on either side of parity.

## Cheap Currencies Rose, but Not in the First Year

The average in that chart includes years that nobody knew at the time. A fair test compares each currency with its own average over the 20 years before, which an investor could have known, and then looks at what followed. A currency counts as cheap here when it is below that average, and expensive when it is above it. Cheap currencies did tend to rise and expensive ones to fall, but slowly:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

# yearly averages: the price of a US dollar, and consumer prices
fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)

# in logs: the price of a dollar, prices against the United States, and the value of the currency after prices
rate = np.log(fx.where(fx > 0))
prices = np.log(cpi.where(cpi > 0))
prices = prices.sub(prices["United States"], axis=0)
real = prices - rate

major = ["United Kingdom", "Germany", "Japan", "Switzerland", "Sweden", "Norway", "Canada", "Australia", "New Zealand"]


def follow(years):
    """Distance from the average of 20 years, and the change after inflation over the next years."""
    gap = (real[major] - real[major].rolling(20).mean()).loc[1973:2025 - years]
    later = (real[major].shift(-years) - real[major]).loc[gap.index]
    return pd.DataFrame({"Gap": gap.stack(), "Later": later.stack()})


# share of cases that moved toward the average
toward = {years: (follow(years)["Gap"] * follow(years)["Later"] < 0).mean() for years in (1, 5, 10)}

# the five years after a currency was more than 10% below its average, for three periods with a strong dollar
cheap = follow(5)
cheap = cheap[cheap["Gap"] < np.log(0.9)]
started = cheap.index.get_level_values(0)
strong_dollar = {}
for first, last in [(1982, 1987), (1998, 2002), (2015, 2020)]:
    later = cheap["Later"][(started >= first) & (started <= last)]
    strong_dollar[f"{first}-{last}"] = {"Cases": len(later), "Average": np.exp(later.mean()) - 1, "Share that rose": (later > 0).mean()}

# the ten years after 2015, for the currencies that were more than 10% below their average in that year
ten_years = follow(10).loc[2015]
after_2015 = np.exp(ten_years["Later"][ten_years["Gap"] < np.log(0.9)].mean()) - 1

# five-year forecast error without any change, and with half of the distance made up
gap = (real[major] - real[major].rolling(20).mean()).loc[1973:2020]
change = (rate[major] - rate[major].shift(-5)).loc[1973:2020]
errors = {"No change": (change.stack() ** 2).mean() ** 0.5, "Halfway": ((change + gap / 2).stack() ** 2).mean() ** 0.5}

# by distance from the average, against the dollar
edges = [-9, np.log(0.9), 0, np.log(1.1), np.log(1.2), 9]
groups = ["Over 10% below", "0 to 10% below", "0 to 10% above", "10 to 20% above", "Over 20% above"]
against_dollar = pd.DataFrame({
    years: np.exp(data.groupby(pd.cut(data["Gap"], edges, labels=groups), observed=False)["Later"].mean()) - 1
    for years, data in ((years, follow(years)) for years in (1, 5))
})

# by rank among the nine and the US dollar, against the average of the ten
ten = real[[*major, "United States"]]
gap = ten - ten.rolling(20).mean()
pairs = ["Cheapest two", "3rd and 4th", "5th and 6th", "7th and 8th", "Most expensive two"]
among_ten = {}
for years in (1, 5):
    place = (gap.rank(axis=1).loc[1973:2025 - years] - 1) // 2
    later = ten.shift(-years) - ten
    later = later.sub(later.mean(axis=1), axis=0).loc[place.index]
    among_ten[years] = {name: np.exp(later.where(place == i).stack().mean()) - 1 for i, name in enumerate(pairs)}
among_ten = pd.DataFrame(among_ten)
```
{% endcapture %}
{% include ft-chart.html id="ppp-after" src="/assets/data/article-charts.json" label="Change of cheap and expensive currencies over the next year and the next five years, 1973 to 2025" code=code_after mcp="What were the yearly exchange rates against the US dollar and the consumer price indices of Germany, Sweden, Australia and the United States from 1980 to 1990?" %}

**Currencies more than a tenth below their average gained about 10% after inflation over the next five years, but almost nothing in the first year.** After one year a currency had moved back toward its average only about half the time, close to a coin toss.

Most of that move back came from the exchange rate itself rather than from prices, so knowing that a currency is cheap also says something about what an investor will earn. It says little about a single currency, though: a forecast that each currency makes up half of its gap within five years was hardly better than a forecast of no change.

## Most of the Signal Came From the Dollar

Most of the times a currency was more than a tenth below its average fall in three periods: the mid-1980s, around 2000 and 2015 to 2020. In those years it was the dollar that was expensive, against nearly everything at once. With hundreds of observations this looks like a large test, but it is closer to a test with three.

**In two of the three periods the cheap currencies recovered, but in the last one they did not.** Over the following five years the cheap currencies of the 1980s gained about a third, and those around 2000 about a quarter. The ones that were cheap between 2015 and 2020 instead lost another 12%, and those already cheap in 2015 were still lower ten years later.

Without the dollar there was little left of the signal. I also compared ten currencies, the nine and the dollar, with each other instead of with the dollar. The cheapest then did only slightly better than the rest, and the most expensive ones gained too. So being cheap or expensive said something about the dollar, and very little about, say, the Swedish krona against the Australian dollar.

The long-run result also depends on countries having different inflation, as Italy, Spain and Portugal did in the 1970s and 1980s. Since 1999, with inflation close to the American rate nearly everywhere, inflation explains less than a tenth of how the nine major currencies moved, even over ten years.

The starting year matters as well, because to use the theory you have to assume that in some year the exchange rate was right. In 2025 a dollar cost 150 yen. Starting from 1950, prices alone would have put it at 255 yen, which makes the yen look expensive. Starting from 1995 they would have put it at 52, which makes the yen look very cheap.

Next to that, some currencies have a trend. Since 1950 the currency of the typical rich country gained about 40% against the dollar after prices. The economists Bela Balassa and Paul Samuelson explained why. In countries that get richer quickly, wages also rise in services such as haircuts, and the prices of those services rise with them. A comparison with a long-run average then calls such a currency expensive when it is only following its trend.

## What This Means for a Currency Assumption

If you look 15 years or more ahead, the difference in expected inflation is a reasonable starting point for forecasting an exchange rate. A high interest rate in a country with high inflation is then mostly compensation for a currency that falls. Over five years I would count on only a small part of the gap between a currency's value and its average closing, and over one year on none of it.

A model of currency risk needs the other half of the result. Being 20% away from parity is normal, and half of that distance can still be there five or six years later. Someone who hedges while waiting for a currency to return to fair value has to sit out that wait and pay the interest on the hedge in the meantime. That interest is the subject of [the carry trade](/articles/currency-carry-trade-returns), and over a few years it can be larger than the correction.

I would watch the dollar against the other major currencies before any single pair of currencies, as that is where the signal came from. I would also watch the difference in inflation with the United States. If that difference grows to several percentage points a year, as it did for several of these countries in the 1970s, prices take over sooner. And if the currencies that were cheap from 2016 to 2020 don't recover within ten years, as those of 2015 did not, I would leave the valuation out altogether, as there are only three such periods to learn from.

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/documentation.html){:target="_blank"}, yearly exchange rates against the US dollar and consumer price indices, 1950 to 2025. It combines national and international sources into one series per country.

**How the series is built:** exchange rates are averages over the year in units per US dollar. The price index is chained across currency reforms. The value of a currency after prices is its value in dollars times the price index of the country, divided by that of the United States.

**What I did to it:** all changes are in logarithms, so a doubling and a halving count the same. I left out Panama, which uses the dollar, and 10 countries where the rate after prices changes more than fourfold in a single year. The 19 rich countries are the nine major currencies plus France, Italy, Spain, Portugal, the Netherlands, Belgium, Austria, Ireland, Finland and Denmark. The time in which half of a distance disappears comes from a regression of each year's distance on that of the year before, with one coefficient for all currencies and an average per currency.

**Limits:** the periods overlap, so the number of independent observations is small: two and a half periods of 20 years since 1973. Simple regressions also tend to make the return to the average look faster than it is. Consumer price indices measure changes and not levels, so this tests whether exchange rates follow inflation and doesn't show in which country a basket of goods is cheaper. Interest is left out of all returns. The forecast errors are root mean squared errors in logarithms.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Alan Taylor and Mark Taylor, [The Purchasing Power Parity Debate](https://users.ssc.wisc.edu/~mchinn/taylor&taylor_PPP_JEP.pdf){:target="_blank"} (Journal of Economic Perspectives, 2004), on a century of arguments about the theory. Richard Meese and Kenneth Rogoff, [Empirical Exchange Rate Models of the Seventies: Do They Fit Out of Sample?](https://users.ssc.wisc.edu/~behansen/390/MeeseRogoff.pdf){:target="_blank"} (Journal of International Economics, 1983).

{% include ft-charts-script.html %}

