---
title: "Purchasing Power Parity Works in Decades, Not Years"
seo_title: "Purchasing Power Parity Test: 68 Currencies Since 1950"
date: 2027-08-19 15:00:00 +0200
last_modified_at: 2027-08-19
permalink: /articles/purchasing-power-parity
excerpt: "Differences in inflation explain 67% of what exchange rates did over 20 years and 10% of what they did over one. A currency that looked cheap against the dollar rose 12.2% on average in five years, but not after 2015."
description: "Purchasing power parity tested on 68 currencies from 1950 to 2024: inflation explains 67% of exchange rate changes over 20 years and 10% over one year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "One of the oldest theories of exchange rates says they follow prices. They do, but so slowly that a currency can stay cheap or expensive for most of a decade."
key_points:
  - "Since 1973, differences in inflation explain 10% of the changes in 19 exchange rates over one year, 40% over ten years and 67% over twenty."
  - "Half of a currency's distance from its average was gone after 5.7 years. In 1995 the yen was 56% above its average of 1973 to 2024, and in 2024 it was 47% below."
  - "Currencies more than 10% below their 20-year average rose 12.2% in the next five years, but the cases from 2015 to 2019 lost another 12%."
cover:
  image: /assets/images/articles/purchasing-power-parity/cover.jpg
  alt: "Painting of a man in a large orange hat who weighs coins on a small balance, next to a woman leafing through an account book, with piles of gold and silver coins on a green table."
  credit: "The Merchant and His Wife, Marinus van Reymerswaele, 1540, Statens Museum for Kunst, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Marinus_van_Reymerswale_-_The_Merchant_and_his_Wife_-_KMSsp334_-_Statens_Museum_for_Kunst.jpg"
  position: "50% 40%"
  creator: "Marinus van Reymerswaele"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1950 a pound bought $2.80, and in 2024 it bought $1.28. Over those 74 years consumer prices became 31 times as high in the United Kingdom and 13 times as high in the United States, which by itself would have taken the pound to $1.18.

So do exchange rates follow prices? Over decades they do, as differences in inflation explain 67% of the changes in the dollar rates of 19 rich countries over 20 years. Over one year they explain 10%. Anyone who values a currency, sets a long-term return assumption for foreign assets or decides on a hedge needs to know where between those two the theory starts to work. I use the yearly exchange rates and consumer prices of the Global Macro Database, for 68 currencies from 1950 to 2024 and in more detail from 1973, when the major currencies started to float.

## Over 74 Years Inflation Set the Exchange Rate

The theory is called purchasing power parity. The Swedish economist Gustav Cassel [developed it after the First World War](https://www.econlib.org/library/Enc/bios/Cassel.html){:target="_blank"}, when governments had to decide at which rates their currencies should return after years of very different inflation. Money is worth what it buys, he argued, so if prices double in one country and stay the same in another, the first currency should lose half its value. For 68 currencies, each one's inflation above that of the United States next to what happened to the price of a dollar:

{% capture code_long %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2024-12-31")

# yearly averages: the price of a US dollar, and consumer prices
fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)

# in logs: the price of a dollar, prices against the United States, and the value of the currency after prices
rate = np.log(fx.where(fx > 0))
prices = np.log(cpi.where(cpi > 0))
prices = prices.sub(prices["United States"], axis=0)
real = prices - rate

# currencies with complete data, without dollar users and fourfold jumps in a single year
real = real.dropna(axis=1).drop(columns=["United States", "Panama", "Puerto Rico"])
currencies = real.columns[real.diff().abs().max() < np.log(4)]

inflation = (prices.loc[2024] - prices.loc[1950])[currencies]
change = (rate.loc[2024] - rate.loc[1950])[currencies]
per_year = pd.DataFrame({"Inflation gap": np.exp(inflation / 74) - 1, "Price of a dollar": np.exp(change / 74) - 1})

# R² of all currencies, and of those within 3 points of US inflation
close = per_year["Inflation gap"].abs() < 0.03
r_squared = {"All": inflation.corr(change) ** 2, "Close to US inflation": inflation[close].corr(change[close]) ** 2}
```
{% endcapture %}
{% include ft-chart.html id="ppp-long" src="/assets/data/article-charts.json" label="Inflation above US inflation and rise in the price of a dollar per year, 68 currencies, 1950 to 2024" code=code_long mcp="What were the consumer price index and the exchange rate against the US dollar of the United Kingdom, Mexico, South Africa and Switzerland in 1950 and in 2024, with US consumer prices next to them?" %}

**Almost every currency ended close to the line, with an R² of 99%.** Argentina and Brazil had inflation of more than 55% a year above that of the United States for 74 years, and the dollar rose against their currencies by almost the same percentage.

The countries with very high inflation make it look better than it is, though. Among the 35 currencies that stayed within 3 percentage points of US inflation, in the second tab, the R² is 78%. The Swiss franc gained 2.2% a year against the dollar where prices account for 1.3%, and after 74 years that adds up to a franc that buys 93% more in the United States than it would have at parity.

## After One Year Inflation Explained a Tenth

Few investors have 74 years. Since 1973 I compare the same two things over every period of one year, two years, and so on up to 30 years, for 19 rich countries against the dollar. How much of the change in exchange rates goes with the difference in inflation:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2024-12-31")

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
        inflation = prices[currencies].diff(years).loc[start + years:2024].stack()
        change = rate[currencies].diff(years).loc[start + years:2024].stack()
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
{% include ft-chart.html id="ppp-horizon" src="/assets/data/article-charts.json" label="Share of exchange rate changes explained by inflation differences, and the gap to parity, by length of the period, 1973 to 2024" code=code_horizon mcp="How did the yearly consumer price index and the exchange rate against the US dollar of Italy, Spain, Germany and Japan change over the 20 years from 1973 to 1993?" %}

**Inflation explained 10% of exchange rate changes over one year, 40% over ten and 67% over twenty.** The second tab shows why. Over one year the typical difference in inflation was 1.2%, while the typical exchange rate ended 5.4% away from where that inflation would have put it. The gap in inflation grew with every extra year, to 14% after twenty. The distance from parity reached 23% after ten years and was smaller again, at 16%, after twenty. The distance from parity stayed within limits and the difference in prices kept building up, which is why prices weigh more as the period gets longer.

This also limits what the theory can do as a forecast. Richard Meese and Kenneth Rogoff showed in 1983 that [none of the models they tested beat a guess of no change](https://users.ssc.wisc.edu/~behansen/390/MeeseRogoff.pdf){:target="_blank"} for periods up to a year, even when the models were given the later values of their own inputs. In my data a forecast with the actual inflation of the next year has an average error of 9.0%, and one without any change 9.5%. At ten years it's 26.0% against 33.6%, so even then a large part is missed.

## The Yen Went From 56% Above Average to 47% Below

How far can an exchange rate drift from prices? The value of three currencies in dollars after correcting for prices in both countries, which would be a flat line if the theory held every year:

{% capture code_real %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2024-12-31")

# yearly averages: the price of a US dollar, and consumer prices
fx = economics.get_exchange_rates(period="yearly", rounding=20).astype(float)
cpi = economics.get_consumer_price_index(period="yearly", rounding=20).astype(float)
fx.index, cpi.index = fx.index.astype(str).astype(int), cpi.index.astype(str).astype(int)

# in logs: the price of a dollar, prices against the United States, and the value of the currency after prices
rate = np.log(fx.where(fx > 0))
prices = np.log(cpi.where(cpi > 0))
prices = prices.sub(prices["United States"], axis=0)
real = prices - rate

# value in dollars after prices, with the average of 1973 to 2024 at 100
level = np.exp(real.loc[1973:2024, ["United Kingdom", "Japan", "Switzerland"]])
level = level / level.mean() * 100


def half_life(currencies):
    """Years until half of the distance from the average is gone."""
    distance = real.loc[1973:2024, currencies] - real.loc[1973:2024, currencies].mean()
    before, after = distance.iloc[:-1].to_numpy(), distance.iloc[1:].to_numpy()
    return np.log(0.5) / np.log((before * after).sum() / (before**2).sum())


major = ["United Kingdom", "Germany", "Japan", "Switzerland", "Sweden", "Norway", "Canada", "Australia", "New Zealand"]
half_lives = {"Nine": half_life(major)} | {name: half_life([name]) for name in level}

# where prices alone would have put the yen per dollar in 2024, by starting year
yen = np.exp(rate["Japan"] + prices.loc[2024, "Japan"] - prices["Japan"])[[1950, 1973, 1995]]
```
{% endcapture %}
{% include ft-chart.html id="ppp-real" src="/assets/data/article-charts.json" label="Value of the pound, the yen and the Swiss franc in dollars after prices, 1973 to 2024, average at 100" code=code_real mcp="What were the yearly exchange rates against the US dollar and the consumer price indices of the United Kingdom, Japan, Switzerland and the United States from 1973 to 2024?" %}

The yen of 1995 was 56% above its average over these 52 years and that of 2024 47% below it. The pound ranged from 36% above in 1980 to 23% below in 2022. Across the nine major currencies, one in five yearly values was more than 20% away from the average.

**It took 5.7 years for half of such a distance to disappear.** For all 19 countries it's 4.4 years, within the [range of three to five years](https://users.ssc.wisc.edu/~mchinn/taylor&taylor_PPP_JEP.pdf){:target="_blank"} that Rogoff found in the literature in 1996. He called it a puzzle, because wages and prices adjust faster than that. The differences are large as well: 2.6 years for the Swiss franc, 3.8 for the pound and 11.9 for the yen, which is so slow that it is hard to tell from no return at all. Over two centuries the pound shows [the same picture](/articles/pound-to-dollar-exchange-rate-history), with long stretches on either side of parity.

## Cheap Currencies Rose, but Not in the First Year

The average in that chart includes years that nobody knew at the time. A fair test compares each currency with its own average over the 20 years before, and then looks at what followed. The average change after inflation, by how cheap or expensive the currency was:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2024-12-31")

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
    gap = (real[major] - real[major].rolling(20).mean()).loc[1973:2024 - years]
    later = (real[major].shift(-years) - real[major]).loc[gap.index]
    return pd.DataFrame({"Gap": gap.stack(), "Later": later.stack()})


# share of cases that moved toward the average
toward = {years: (follow(years)["Gap"] * follow(years)["Later"] < 0).mean() for years in (1, 5, 10)}

# the five years after a currency was more than 10% below its average, for three periods with a strong dollar
cheap = follow(5)
cheap = cheap[cheap["Gap"] < np.log(0.9)]
started = cheap.index.get_level_values(0)
strong_dollar = {}
for first, last in [(1982, 1987), (1998, 2002), (2015, 2019)]:
    later = cheap["Later"][(started >= first) & (started <= last)]
    strong_dollar[f"{first}-{last}"] = {"Cases": len(later), "Average": np.exp(later.mean()) - 1, "Share that rose": (later > 0).mean()}

# five-year forecast error without any change, and with half of the distance made up
gap = (real[major] - real[major].rolling(20).mean()).loc[1973:2019]
change = (rate[major] - rate[major].shift(-5)).loc[1973:2019]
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
    place = (gap.rank(axis=1).loc[1973:2024 - years] - 1) // 2
    later = ten.shift(-years) - ten
    later = later.sub(later.mean(axis=1), axis=0).loc[place.index]
    among_ten[years] = {name: np.exp(later.where(place == i).stack().mean()) - 1 for i, name in enumerate(pairs)}
among_ten = pd.DataFrame(among_ten)
```
{% endcapture %}
{% include ft-chart.html id="ppp-after" src="/assets/data/article-charts.json" label="Change of cheap and expensive currencies over the next year and the next five years, 1973 to 2024" code=code_after mcp="What were the yearly exchange rates against the US dollar and the consumer price indices of Germany, Sweden, Australia and the United States from 1980 to 1990?" %}

**Currencies more than 10% below their average gained 0.8% in the next year and 12.2% in the next five.** Those more than 20% above it lost 1.4% and 11.6%. The direction was right in 53% of the cases after one year, close to a coin toss, and in 63% after five and 71% after ten.

The correction came mostly from the exchange rate. About three quarters of the move back over five years was a change in the currency itself, and the rest came from prices that rose faster or slower than in the United States. That is useful for an investor, as it means the valuation says something about the return and not only about future inflation.

But it says little about a single case. If I forecast each currency to make up half of its distance within five years, the average error is 22.5%, against 23.2% for a forecast of no change.

## Most of the Signal Was the Dollar

Of the 84 cases in which a currency was more than 10% below its average, 70 fall in three periods: 1982 to 1987, 1998 to 2002 and 2015 to 2019. In those years it was the dollar that was expensive, against nearly everything at once. So this looks like a test with hundreds of observations, and it is closer to a test with three.

Two of the three worked. The cheap currencies of the 1980s gained 37% in the next five years and those around 2000 gained 26%. The ones that were cheap between 2015 and 2019 lost another 12%, and only 17% of them rose at all. The average of 12.2% hides that the last test failed.

The second tab of the chart takes the dollar out. It ranks the ten currencies, the dollar included, from cheap to expensive and compares each with the average of the ten. The two cheapest did better, with 3.8% over five years, but the two most expensive also gained, by 1.5%. The R² falls from 13% to 3%. Purchasing power parity had something to say about the dollar, and very little about the krona against the Australian dollar.

The second limit is that the long-run result needs countries with different inflation. In the 1970s and 1980s Italy, Spain and Portugal provided that. For the nine major currencies since 1999, with inflation close to the American rate nearly everywhere, the theory explains 3% of the changes over one year and 8% over ten. The 67% is a statement about a world with large gaps in inflation.

The third one is the starting year. Parity needs a year in which the exchange rate is assumed to have been right. The yen traded at 151 per dollar in 2024. Counted from 1950, prices put it at 254, so the yen was expensive. Counted from 1973 the answer is 108, and from 1995 it's 52, both of which make it very cheap. The average of 1973 to 2024 gives 81.

Next to that, some currencies have a trend. Since 1950 the typical rich country saw its currency gain 37% against the dollar after prices, and the typical other country lost 42%. The usual explanation for the first group is that of Bela Balassa and Paul Samuelson: in countries that get richer quickly, wages rise in services such as haircuts too, and prices with them. An average over a long period then calls a currency expensive when it is following its trend.

## What This Means for a Currency Assumption

For a horizon of 15 years or more, the difference in expected inflation is a reasonable starting point for an exchange rate. A high yield in a country with high inflation is then mostly compensation for a currency that falls. For a horizon of five years I would count on a small part of the valuation gap, and for one year on nothing.

A risk model needs the other half of the result. Being 20% away from parity is normal, and half of that distance can remain for five or six years. A hedging policy that waits for a currency to return to fair value should be able to survive that wait, with the interest on the hedge paid in the meantime. That interest is the subject of [the carry trade](/articles/currency-carry-trade-returns), and over a few years it can be larger than the correction.

I would watch the dollar against the average of the other nine before any single pair, as that is where the signal came from, and the difference in inflation with the United States. If that difference grows to several percentage points a year, as it did for several of these countries in the 1970s, prices take over sooner. The years after 2015 already weaken the case for a return to the average. A second strong dollar without a fall within ten years would be enough for me to leave the valuation out altogether, as there are only three such periods to learn from.

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/documentation.html){:target="_blank"}, yearly exchange rates against the US dollar and consumer price indices, 1950 to 2024. It combines national and international sources into one series per country.

**How the series is built:** exchange rates are averages over the year in units per US dollar. The price index is chained across currency reforms. The value of a currency after prices is its value in dollars times the price index of the country, divided by that of the United States.

**What I did to it:** all changes are in logarithms, so a doubling and a halving count the same. I left out Panama and Puerto Rico, which use the dollar, and 12 countries where the rate after prices changes more than fourfold in a single year. The 19 rich countries are the nine major currencies plus France, Italy, Spain, Portugal, the Netherlands, Belgium, Austria, Ireland, Finland and Denmark. The time in which half of a distance disappears comes from a regression of each year's distance on that of the year before, with one coefficient for all currencies and an average per currency.

**Limits:** the periods overlap, so the number of independent observations is small: two and a half periods of 20 years since 1973. Simple regressions also tend to make the return to the average look faster than it is. Consumer price indices measure changes and not levels, so this tests whether exchange rates follow inflation and doesn't show in which country a basket of goods is cheaper. Interest is left out of all returns. The forecast errors are root mean squared errors in logarithms.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Alan Taylor and Mark Taylor, [The Purchasing Power Parity Debate](https://users.ssc.wisc.edu/~mchinn/taylor&taylor_PPP_JEP.pdf){:target="_blank"} (Journal of Economic Perspectives, 2004), on a century of arguments about the theory. Richard Meese and Kenneth Rogoff, [Empirical Exchange Rate Models of the Seventies: Do They Fit Out of Sample?](https://users.ssc.wisc.edu/~behansen/390/MeeseRogoff.pdf){:target="_blank"} (Journal of International Economics, 1983).

{% include ft-charts-script.html %}
