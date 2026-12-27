---
title: "The Quantity Theory of Money Tested: Right Over Decades"
seo_title: "Quantity Theory of Money Tested in 110 Countries, 1960 to 2025"
date: 2035-09-18 15:00:00 +0200
last_modified_at: 2035-09-18
permalink: /articles/quantity-theory-of-money-test
excerpt: "In 110 countries from 1960 to 2025, money growth beyond real growth and inflation moved almost one for one over decades. Where money grew less than 10% a year faster than the economy, an extra point of money went with only about two-thirds of a point of inflation, and in a single year with far less."
description: "The quantity theory of money tested in 110 countries, 1960 to 2025: money growth and inflation one for one over decades, looser at low inflation and in a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "If a country creates money faster than its economy grows, prices should rise by the difference. It is one of the oldest ideas in economics. I checked it against 110 countries and more than six decades of data."
key_points:
  - "Over long periods money and prices moved together. In the typical one of the 19 countries where money grew more than 20% a year faster than the economy, inflation was about 30% a year, almost exactly that gap."
  - "Where money grew less than 10% a year faster than the economy, the link was looser: an extra point of money growth went with about two-thirds of a point more inflation."
  - "Over a single year money growth said little about inflation in those countries. In the US, money ran ahead of prices in the 2010s, but from 2020 to 2024 prices rose by about as much as money grew beyond the economy."
cover:
  image: /assets/images/articles/quantity-theory-of-money-test/cover.jpg
  alt: "Black-and-white photograph of a long factory hall with rows of printing presses, where women and men sit at the machines next to stacks of paper and a man in an apron stands in the aisle on the left."
  credit: "Bureau of Engraving and Printing, printing money, 26 June 1929, National Photo Company Collection, public domain (Library of Congress, Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bureau_of_Eng._%26_Ptg.,_printing_money,_6-26-29_LCCN2016844032.jpg"
  position: "50% 45%"
  creator: "National Photo Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1960 to 2023 the amount of money in Argentina grew by about 70% a year on average, while its economy grew by about 2% a year. Consumer prices rose by about 70% a year as well.

Does inflation follow money growth? Over long periods it did, almost one for one, wherever money grew much faster than the economy. In countries where money grew more slowly the link was looser, and over a single year it was weak. That matters, because the idea that printing money causes inflation comes up in almost every debate about central banks. The test covers what happened on average across countries and decades. It does not show what causes what. I use the Global Macro Database, with money, consumer prices and real GDP for 110 countries from 1960 to 2025.

## An Old Idea in One Equation

The idea goes back at least to David Hume in the 18th century. Irving Fisher wrote it as an equation in 1911: the money in an economy, times the number of times each unit of it is spent in a year, equals the price level times everything bought. If the speed at which money is spent stays the same, prices have to rise as fast as money grows beyond what the economy produces. Milton Friedman put it most bluntly, in his lecture of 1970: inflation is always and everywhere a monetary phenomenon.

The best-known test is by George McCandless and Warren Weber of the Federal Reserve Bank of Minneapolis. With data for 110 countries over the 30 years to 1990 they found that money growth and inflation were "highly correlated" for every measure of money they tried.[^mw] I redo it with M2, a broad measure of money that includes cash and most bank deposits, and with each country's money growth beyond its real GDP growth, which is what the theory says inflation should be.

Countries where money grew faster had higher inflation, close to one for one:

{% capture code_countries %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# M2, consumer prices and real GDP for every country of the Global Macro Database
money = economics.get_money_supply(measure="M2", rounding=30)
prices = economics.get_consumer_price_index(period="yearly", rounding=30)
output = economics.get_gross_domestic_product(inflation_adjusted=True, rounding=30)
for frame in (money, prices, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)

# the database dates the US M2 of each December to the year after
money["United States"] = money["United States"].shift(-1)

averages = {}
for country in money.columns.intersection(prices.columns).intersection(output.columns):
    data = pd.concat([money[country], prices[country], output[country]], axis=1, keys=["m", "p", "y"]).loc[1960:2025]
    data = data[(data > 0).all(axis=1)]
    growth = np.log(data).diff()

    # a break: money and prices part by more than a factor of two outside an inflation (a currency reform or a new definition)
    gap = growth["m"] - growth["p"] - growth["y"]
    breaks = set(data.index[(gap.abs() > np.log(2)) & (growth["p"].abs() < 1)])

    # the longest stretch of years without a gap or a break, at least 30 years
    best, current = [], []
    for year in data.index:
        if current and (year != current[-1] + 1 or year in breaks):
            best, current = max(best, current, key=len), []
        current.append(year)
    best = max(best, current, key=len)
    if not best or best[-1] - best[0] < 30:
        continue

    years = best[-1] - best[0]
    rate = {k: (data[k][best[-1]] / data[k][best[0]]) ** (1 / years) - 1 for k in "mpy"}
    averages[country] = {
        "Money growth beyond real GDP growth": (1 + rate["m"]) / (1 + rate["y"]) - 1,
        "Inflation": rate["p"],
    }
averages = pd.DataFrame(averages).T
```
{% endcapture %}
{% include ft-chart.html id="qtm-countries" src="/assets/data/article-charts.json" label="Money growth and inflation in 110 countries, 1960 to 2025" code=code_countries mcp="What was the average yearly growth of the M2 money supply, of real GDP and of the consumer price index of Argentina, Peru, Chile, Germany, Switzerland and the United States from 1960 to the last year each has data, from the Global Macro Database?" %}

**In the typical one of the 19 countries where money grew more than 20% a year faster than the economy, inflation was about 30% a year, almost exactly that gap.** Argentina, Brazil, Peru and Turkey sit on the line. So does the Democratic Republic of the Congo, where prices more than doubled in the average year from 1963 to 1995. No country had money growth like that without high inflation, and no country had inflation above 15% a year without money growth of about the same size.

The line is not met exactly. In the typical country inflation ran about 2 points a year below the growth of money beyond real GDP. People and firms held more money relative to their spending over time, as banking spread and incomes rose, so not every new unit of money went into prices.

## Where Money Grew Slowly, the Link Was Looser

Most rich economies are among the 57 countries where money grew less than 10% a year faster than the economy. There inflation often stayed well below what the theory predicts:

{% capture code_low %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

money = economics.get_money_supply(measure="M2", rounding=30)
prices = economics.get_consumer_price_index(period="yearly", rounding=30)
output = economics.get_gross_domestic_product(inflation_adjusted=True, rounding=30)
for frame in (money, prices, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)
money["United States"] = money["United States"].shift(-1)

averages = {}
for country in money.columns.intersection(prices.columns).intersection(output.columns):
    data = pd.concat([money[country], prices[country], output[country]], axis=1, keys=["m", "p", "y"]).loc[1960:2025]
    data = data[(data > 0).all(axis=1)]
    growth = np.log(data).diff()
    gap = growth["m"] - growth["p"] - growth["y"]
    breaks = set(data.index[(gap.abs() > np.log(2)) & (growth["p"].abs() < 1)])
    best, current = [], []
    for year in data.index:
        if current and (year != current[-1] + 1 or year in breaks):
            best, current = max(best, current, key=len), []
        current.append(year)
    best = max(best, current, key=len)
    if not best or best[-1] - best[0] < 30:
        continue
    years = best[-1] - best[0]
    rate = {k: (data[k][best[-1]] / data[k][best[0]]) ** (1 / years) - 1 for k in "mpy"}
    averages[country] = {"Money": rate["m"], "Excess": (1 + rate["m"]) / (1 + rate["y"]) - 1, "Inflation": rate["p"]}
averages = pd.DataFrame(averages).T

# the countries where money grew less than 10% a year faster than real GDP
slower = averages[averages["Excess"] < 0.10]
slope, intercept = np.polyfit(slower["Excess"], slower["Inflation"], 1)
correlation = slower["Excess"].corr(slower["Inflation"])

# the same on money growth alone
correlation_money = slower["Money"].corr(slower["Inflation"])
```
{% endcapture %}
{% include ft-chart.html id="qtm-low" src="/assets/data/article-charts.json" label="Money growth and inflation in 57 countries with slower money growth, 1960 to 2025" code=code_low mcp="What was the average yearly growth of the M2 money supply, of real GDP and of the consumer price index of Japan, Germany, the United Kingdom, France, China and the United States from 1960 to 2025, from the Global Macro Database?" %}

**In these countries an extra point of money growth went with only about two-thirds of a point more inflation.** In Germany, from 1960 to 2020, money grew almost 5% a year faster than the economy, and inflation was below 3%. In the United Kingdom money ran about 7% a year ahead of the economy, with inflation of 5%. The US was one of the few close to the line, at just under 4% for both.

Paul De Grauwe and Magdalena Polan found a similar divide in about 160 countries, although they split them on inflation and found the link less than one for one even across all countries. In their words, the link "for low-inflation countries (on average less than 10% per annum over the last 30 years) is weak".[^dgp] In my data the link in this group is looser, but it is there. Countries with faster money growth still had higher inflation on average, although money explained much less of the differences between them.

## Over a Single Year, Money Said Little

How long the averages run matters as much as which countries are in them. A correlation measures how closely two series move together: 1 means they line up exactly, 0 that they are unrelated. Cut each country's data into one-year, five-year and longer periods, and the link grows with the length:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

money = economics.get_money_supply(measure="M2", rounding=30)
prices = economics.get_consumer_price_index(period="yearly", rounding=30)
output = economics.get_gross_domestic_product(inflation_adjusted=True, rounding=30)
for frame in (money, prices, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)
money["United States"] = money["United States"].shift(-1)

# each country's longest stretch without a gap or a break, at least 30 years
stretches = {}
for country in money.columns.intersection(prices.columns).intersection(output.columns):
    data = pd.concat([money[country], prices[country], output[country]], axis=1, keys=["m", "p", "y"]).loc[1960:2025]
    data = data[(data > 0).all(axis=1)]
    growth = np.log(data).diff()
    gap = growth["m"] - growth["p"] - growth["y"]
    breaks = set(data.index[(gap.abs() > np.log(2)) & (growth["p"].abs() < 1)])
    best, current = [], []
    for year in data.index:
        if current and (year != current[-1] + 1 or year in breaks):
            best, current = max(best, current, key=len), []
        current.append(year)
    best = max(best, current, key=len)
    if best and best[-1] - best[0] >= 30:
        stretches[country] = data.loc[best[0]:best[-1]]


def average(data, start, stop):
    rate = {k: (data[k][stop] / data[k][start]) ** (1 / (stop - start)) - 1 for k in "mpy"}
    return (1 + rate["m"]) / (1 + rate["y"]) - 1, rate["p"]


# the countries where money grew less than 10% a year faster than real GDP over their whole stretch
slower = [c for c, d in stretches.items() if average(d, d.index[0], d.index[-1])[0] < 0.10]

correlations = {}
for length in [1, 5, 10, 20, 30]:
    periods = []
    for country, data in stretches.items():
        for start in range(data.index[0], data.index[-1] - length + 1, length):
            periods.append((country, *average(data, start, start + length)))
    periods = pd.DataFrame(periods, columns=["Country", "Excess", "Inflation"])
    part = periods[periods["Country"].isin(slower)]
    correlations[f"{length} years"] = {
        "All 110 countries": periods["Excess"].corr(periods["Inflation"]),
        "The 57 with slower money growth": part["Excess"].corr(part["Inflation"]),
    }
correlations = pd.DataFrame(correlations).T
```
{% endcapture %}
{% include ft-chart.html id="qtm-horizon" src="/assets/data/article-charts.json" label="Correlation of money growth and inflation by length of period, 1960 to 2025" code=code_horizon mcp="What was the yearly growth of the M2 money supply and of the consumer price index of Japan, Germany, the United Kingdom and the United States in each year from 1960 to 2025, and how closely did the two move together?" %}

**In the countries with slower money growth the correlation was about 0.4 over one year and about 0.7 over ten years or more.** Over all 110 countries it was high even for single years, because a hyperinflation shows up in every year it lasts. For a country with ordinary inflation, though, one year of fast money growth told you little about that year's prices.

Prices take time to respond to money. The speed at which money is spent can change a lot from one year to the next, when interest rates move or when people get nervous and hold on to cash. And most central banks set an interest rate and supply whatever money banks ask for at that rate. Then money follows the economy in the short run, as much as the other way around.

## In the US, Prices Kept Pace With the Money of 2020

The United States has an unbroken series from 1960 to 2024. Over the decades the link came and went:

{% capture code_us %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

money = economics.get_money_supply(countries="United States", measure="M2", rounding=30)
prices = economics.get_consumer_price_index(countries="United States", period="yearly", rounding=30)
output = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True, rounding=30)
for frame in (money, prices, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)

# the database dates the M2 of each December to the year after: move it back a year
money = money.shift(-1)

data = pd.concat([money["United States"], prices["United States"], output["United States"]], axis=1, keys=["Money", "Prices", "Real GDP"]).loc[1960:2024]
growth = data.pct_change().loc[1961:]
growth["Excess"] = (1 + growth["Money"]) / (1 + growth["Real GDP"]) - 1

# average a year over the ten years to each year
ten_years = ((1 + growth).rolling(10).apply(np.prod, raw=True) ** 0.1 - 1).dropna()
```
{% endcapture %}
{% include ft-chart.html id="qtm-us" src="/assets/data/article-charts.json" label="US money growth and inflation, 1970 to 2024" code=code_us mcp="What was the yearly growth of the US M2 money supply, of real GDP and of the consumer price index from 1960 to 2025, from the Global Macro Database, given that the database dates each December level of M2 to the year after?" %}

**From 2020 to 2024 money grew about a quarter more than the economy, and consumer prices rose by about a quarter too.** Before that the link was looser. In the 1970s, when inflation rose to double digits, money and prices did move together: money grew about 6% a year faster than output and prices rose about 8% a year. In October 1979 the Fed under Paul Volcker began to target the growth of money, and inflation came down in the 1980s with it. In the 1990s money barely grew faster than the economy, while prices still rose almost 3% a year. In the ten years to 2019 it was the other way around, with money almost 4% a year ahead of the economy and inflation below 2%. After the financial crisis of 2008 interest rates were near zero and the Fed bought bonds on a large scale, and banks, firms and households held on to the extra money instead of spending it.

In 2020, to get through the pandemic, the government sent out payments and the Fed bought bonds on an even larger scale, and in that year alone M2 grew by about a quarter. Inflation was 4.7% in 2021 and 8.0% in 2022, the highest in four decades. In 2022 and 2023 M2 shrank, for the only times since 1960, and inflation came back down to 2.9% in 2024. Prices matched the money created from 2020 on, not the gap that had built up in the decade before. That fits the quantity theory, but it is my reading. Energy prices also rose sharply after Russia invaded Ukraine in 2022, and supply chains were tangled, so the data shows the timing, not the share of each cause.

## Where the Quantity Theory Misleads

The first trap is that a few countries carry the fit. In the 30 years to 1990 that McCandless and Weber studied, 17 countries had money growing more than 20% a year faster than their economy. From 1995 to 2025 there were only 3, and without them the fit was looser:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

money = economics.get_money_supply(measure="M2", rounding=30)
prices = economics.get_consumer_price_index(period="yearly", rounding=30)
output = economics.get_gross_domestic_product(inflation_adjusted=True, rounding=30)
for frame in (money, prices, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)
money["United States"] = money["United States"].shift(-1)


def averages(first, last, minimum=25):
    """Each country's averages over its longest stretch of at least 25 years without a gap or a break."""
    rows = {}
    for country in money.columns.intersection(prices.columns).intersection(output.columns):
        data = pd.concat([money[country], prices[country], output[country]], axis=1, keys=["m", "p", "y"]).loc[first:last]
        data = data[(data > 0).all(axis=1)]
        growth = np.log(data).diff()
        gap = growth["m"] - growth["p"] - growth["y"]
        breaks = set(data.index[(gap.abs() > np.log(2)) & (growth["p"].abs() < 1)])
        best, current = [], []
        for year in data.index:
            if current and (year != current[-1] + 1 or year in breaks):
                best, current = max(best, current, key=len), []
            current.append(year)
        best = max(best, current, key=len)
        if not best or best[-1] - best[0] < minimum:
            continue
        years = best[-1] - best[0]
        rate = {k: (data[k][best[-1]] / data[k][best[0]]) ** (1 / years) - 1 for k in "mpy"}
        rows[country] = {"Excess": (1 + rate["m"]) / (1 + rate["y"]) - 1, "Inflation": rate["p"]}
    return pd.DataFrame(rows).T


results = {}
for first, last in [(1960, 1990), (1995, 2025)]:
    table = averages(first, last)
    slope = np.polyfit(table["Excess"], table["Inflation"], 1)[0]
    results[f"{first} to {last}"] = {
        "Countries": len(table),
        "Above 20%": int((table["Excess"] > 0.20).sum()),
        "Slope": slope,
        "Correlation": table["Excess"].corr(table["Inflation"]),
    }
results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="qtm-periods" src="/assets/data/article-charts.json" label="Money growth and inflation, 1960 to 1990 and 1995 to 2025" code=code_periods mcp="What was the average yearly growth of the M2 money supply, of real GDP and of the consumer price index of Brazil, Turkey, Chile, Mexico, Japan and the United States from 1995 to 2025, from the Global Macro Database?" %}

From 1960 to 1990 one point more money growth went with one point more inflation. From 1995 to 2025, after their paper appeared and as most countries brought inflation down, it went with about two-thirds of a point. That says more about the sample than about the theory: after the mid-1990s there were far fewer countries with the very fast money growth where it fits best.

The second is growth. Money only means something next to what the economy produces. China's money grew by about 15% a year from 1963 to 2024, with inflation of only 3.5%, because its economy grew by almost 9% a year. On money growth alone, without taking off real growth, the link among the countries with slower money growth is only about half as close.

The third is the speed at which money is spent, which the theory assumes stays the same. It did not. In the typical country inflation stayed about 2 points a year below the growth of money beyond real GDP, and in the US the gap moved from one decade to the next. A change in that speed can absorb years of money growth without any inflation, as it did after 2008.

## What This Means for an Inflation Forecast

The textbook claim holds. Over six decades and 110 countries, sustained money growth far beyond what the economy produced came with inflation of about the same size, and no country had high inflation for long without it. Where money grows by tens of percent a year, its growth is a reliable guide to where prices are going.

Where money grows less than 10% a year faster than the economy, it is a weaker guide. An extra point of money growth went with about two-thirds of a point more inflation over decades, and with far less within a single year. For a forecast in a low-inflation economy that makes money one input next to the others. It is best measured over several years, always net of real growth, and read together with how fast money is spent. When money suddenly grows far faster than the economy, as in the US in 2020, it is a warning worth taking seriously, even if the timing and size of the inflation that follows are hard to read from money alone.

[^mw]: [George T. McCandless and Warren E. Weber, Some Monetary Facts, Federal Reserve Bank of Minneapolis Quarterly Review 19(3), 1995](https://www.minneapolisfed.org/research/quarterly-review/some-monetary-facts){:target="_blank"}
[^dgp]: [Paul De Grauwe and Magdalena Polan, Is Inflation Always and Everywhere a Monetary Phenomenon?, Scandinavian Journal of Economics 107(2), 2005](https://ideas.repec.org/a/bla/scandj/v107y2005i2p239-259.html){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen) for the yearly M2 money supply, the consumer price index and real GDP of every country it covers, from 1960 to the last year each series reaches, 2025 at the latest. The US M2 ends in December 2024.

**How the series is built:** M2 is each country's own definition of broad money, in national currency, which includes cash and most bank deposits; definitions differ from country to country, so only growth rates are compared. The database dates the US M2 of each December to the year after: its value for 2021 is the level of December 2020 in the Federal Reserve's H.6 release, and from 1960 the two are about half a percent apart on average. Inflation is the change in the yearly average consumer price index.

**What I did to it:** I moved the US M2 back one year to the December it belongs to. For each country I took the longest stretch of years from 1960 with all three series and no break in money, and kept the 110 countries with at least 30 years; 66 of them start in 1960 and most end between 2010 and 2025. A break is a year in which money growth and inflation plus real growth part by more than a factor of two while inflation stays below 172% (a log change of 1): a currency reform or a new definition, such as Brazil in 1986 or Turkey in 1985 and 1986, and not an inflation. The country's stretch then ends or starts there. Averages are compounded yearly rates over the stretch, and money growth beyond real growth is (1 + money growth) / (1 + real GDP growth) - 1. The group with slower money growth is split on that measure, under 10% a year, and not on inflation, so the split does not flatten the relation by itself. The correlations by length of period cut each stretch into back-to-back periods from its first year. The check by period takes each country's longest stretch of at least 25 years inside 1960 to 1990 and inside 1995 to 2025.

**Limits:** correlations across countries show that money and prices moved together, not which drove which. A handful of high-inflation countries decide most of the overall fit. 52 countries in the database have no 30-year stretch of M2 without a gap or a break, and several of the 110 end in 2010 or earlier. Smaller changes of definition stay in, such as Japan's M2 in 2003, which adds about half a point a year to Japan's average money growth. Yearly averages blur the timing within a year, which matters in a hyperinflation.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives the money supply, consumer prices and real GDP of each country in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** George McCandless and Warren Weber, [Some Monetary Facts](https://www.minneapolisfed.org/research/quarterly-review/some-monetary-facts){:target="_blank"} (1995), the test of 110 countries this article repeats. Paul De Grauwe and Magdalena Polan, [Is Inflation Always and Everywhere a Monetary Phenomenon?](https://ideas.repec.org/a/bla/scandj/v107y2005i2p239-259.html){:target="_blank"} (2005), on why the link is weak at low inflation. For what bond buying did to money and prices in Japan, see [Abenomics explained](/articles/abenomics), and for the other side of inflation and interest rates, [the Fisher effect tested](/articles/fisher-effect-test).

{% include ft-charts-script.html %}
