---
title: "Stocks During Inflation: Real Returns Vanish Above 6%"
seo_title: "Stocks During Inflation: Real Returns Since 1871"
date: 2029-02-13 15:00:00 +0100
last_modified_at: 2027-07-22
permalink: /articles/stocks-during-inflation
excerpt: "When prices rose slowly, US shares returned about 11% a year after inflation. When inflation passed 6%, they lost money on average, because investors paid less for company profits that did keep up with prices."
description: "How stocks do during inflation, 1871 to 2025: US shares returned about 11% after inflation when it was low and lost money when it passed 6%. Data from 16 markets agrees."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A share is a claim on a real business, so it should be safe from inflation. Over a lifetime that mostly held. In the years when inflation was high, shareholders lost money."
key_points:
  - "Over a single year, US shares returned about 11% after inflation when prices rose slowly, and lost money on average when inflation was 6% or more."
  - "Company profits kept up with prices in those years. The loss came from investors paying less for each dollar of profit."
  - "Over decades shares still beat inflation, and 16 markets show the same pattern within the year. Much of the US loss comes from two bad stretches, 1917 to 1919 and 1973 to 1975."
cover:
  image: /assets/images/articles/stocks-during-inflation/cover.jpg
  alt: "Painting of a three-storey wine merchant's house standing in floodwater, with two people at the door, a man punting a small boat past it and bare trees rising out of the water."
  credit: "Flood at Port-Marly, Alfred Sisley, 1872, CC0 (National Gallery of Art, Washington, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Alfred_Sisley,_Flood_at_Port-Marly,_1872,_NGA_66436.jpg"
  position: "50% 70%"
  creator: "Alfred Sisley"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1974 US consumer prices rose by more than 12%, and shares lost about a third of their value after inflation. In the average year since 1872 they gained close to 9%.

Do shares protect against inflation? Over decades they have: in every period of 20 years since 1946 US shares returned more than inflation. Over a single year they don't. When prices rose by less than 6% a year, shares returned about 11% on average after inflation, and when prices rose faster they lost money on average. Company profits kept up with prices in those years, and the loss came from the price investors were willing to pay for them.

This matters for anyone with obligations that grow with prices, such as a pension fund with indexed pensions, because shares fall behind just when those obligations grow fastest. The test is about the stock market as a whole in the year of the inflation itself, so it is no argument against owning shares for the long run. I use Robert Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 markets from 1871 to 2020, where that database ends.

## Shares Lost Money When Inflation Was High

The idea that shares are safe from inflation goes back to Irving Fisher. In [The Theory of Interest](https://www.econlib.org/library/YPDBooks/Fisher/fshToI.html){:target="_blank"} (1930) he argued that lenders who see inflation coming add it to the rate they ask. The same reasoning was later applied to shares. A company owns factories and sells at the prices of the day, so its value in money should rise with prices, and the return after inflation shouldn't depend on inflation at all.

Eugene Fama and William Schwert put that to the test in [Asset Returns and Inflation](https://ideas.repec.org/a/eee/jfinec/v5y1977i2p115-146.html){:target="_blank"} (1977), one of several papers of those years that found the opposite for shares. Nearly half a century of extra data tells the same story:

{% capture code_groups %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
prices, real_index = shiller["Consumer Price Index"], shiller["Real Total Return Price"]

# every window of 12 months in a group by the inflation in it
windows = pd.DataFrame({
    "inflation": prices.pct_change(12),
    "Before inflation": (real_index * prices).pct_change(12),
    "After inflation": real_index.pct_change(12),
}).dropna()
edges = [-1, 0, 0.02, 0.04, 0.06, 0.08, np.inf]
labels = ["Below 0%", "0-2%", "2-4%", "4-6%", "6-8%", "Above 8%"]
windows["group"] = pd.cut(windows["inflation"], edges, right=False, labels=labels)

columns = ["Before inflation", "After inflation"]
since_1872 = windows.groupby("group", observed=False)[columns].mean()
since_1946 = windows.loc["1946-01":].groupby("group", observed=False)[columns].mean()
share_with_a_loss = (windows["After inflation"] < 0).groupby(windows["group"], observed=False).mean()

# the same windows split at 6%
above = windows["inflation"] >= 0.06
below_and_above = windows.groupby(above)["After inflation"].mean()

# the return of a ten-year bond bought at par and rolled every month, after inflation
rate = shiller["Long Interest Rate"]
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod() / prices
bond_by_group = bond.pct_change(12).groupby(windows["group"], observed=False).mean()

# what followed: the next 12 months, and the next ten years per year
next_year = real_index.pct_change(12).shift(-12).groupby(windows["group"], observed=False).mean()
next_ten = ((real_index.shift(-120) / real_index) ** 0.1 - 1).groupby(windows["group"], observed=False).mean()
explained = windows["inflation"].corr(windows["After inflation"]) ** 2
explained_next = windows["inflation"].corr(real_index.pct_change(12).shift(-12)) ** 2

# the check without 1917 to 1919 and 1973 to 1975, and the years after 1976
years = windows.index.str[:4].astype(int)
without = windows[~(years.isin(range(1917, 1920)) | years.isin(range(1973, 1976)))]
check = without.loc[without["inflation"] >= 0.06, "After inflation"].mean()
since_1977 = windows.loc["1977-01":].groupby(above)["After inflation"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ifs-groups" src="/assets/data/article-charts.json" label="Average return on US shares before and after inflation over 12 months, by rate of inflation, 1872 to 2025" code=code_groups mcp="Using Robert Shiller's US stock market data, what were the consumer price index and the real total return price in December 1973, December 1974, December 2020 and December 2021?" %}

**When inflation stayed below 6%, shares returned about 11% a year after inflation on average, and above 6% they lost money.** That gap is too large to be chance. Up to about 4%, the level of inflation hardly mattered.

Fisher's reasoning says that shares should at least make more in money when prices rise faster. In fact they made less: with inflation above 8% shares returned about 8% in money, against about 14% when inflation was 2% to 4%. Shareholders weren't compensated for the higher inflation at all.

Shares were still the better of two bad options, because a ten-year government bond, with its fixed coupons, lost even more in those years.

## Rising Inflation Did Most of the Damage

Inflation of 5% on its way up is a different situation from 5% on its way down, and for shareholders the difference was large:

{% capture code_direction %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
prices, real_index = shiller["Consumer Price Index"], shiller["Real Total Return Price"]

def by_direction(returns, inflation, change):
    """Average return by level of inflation and by whether it was higher than a year earlier."""
    high, rising = inflation >= 0.04, change > 0
    return pd.Series({
        "Below 4%, falling": returns[~high & ~rising].mean(),
        "Below 4%, rising": returns[~high & rising].mean(),
        "Above 4%, falling": returns[high & ~rising].mean(),
        "Above 4%, rising": returns[high & rising].mean(),
    })

# United States, windows of 12 months
inflation = prices.pct_change(12)
us = pd.DataFrame({"returns": real_index.pct_change(12), "inflation": inflation, "change": inflation.diff(12)}).dropna()
united_states = by_direction(us["returns"], us["inflation"], us["change"])

# yearly returns in 16 countries since 1871, used under the database's non-commercial licence
history = Economics(start_date="1870-01-01", end_date="2020-12-31")
nominal = history.get_long_run_asset_returns(asset_class="equity", real=False, accept_licence=True).astype(float)
real = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
bonds = history.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True).astype(float)
yearly = (1 + nominal) / (1 + real) - 1

pooled = pd.DataFrame({
    "returns": real.stack(), "inflation": yearly.stack(), "change": (yearly - yearly.shift(1)).stack(), "bonds": bonds.stack(),
}).dropna()
sixteen_markets = by_direction(pooled["returns"], pooled["inflation"], pooled["change"])
```
{% endcapture %}
{% include ft-chart.html id="ifs-direction" src="/assets/data/article-charts.json" label="Average return on shares after inflation by level and direction of inflation, in the United States and in 16 markets" code=code_direction mcp="Using Robert Shiller's US stock market data, how did the consumer price index and the real total return price change in each calendar year from 1973 to 1982?" %}

**In the 16 markets, shares lost money on average when inflation was above 4% and still rising, and returned about 6% a year when it was above 4% and falling.** That difference is too large to be chance. The United States points the same way, but on its own it rests on too few episodes to rule chance out.

Inflation that everybody expects is already reflected in share prices and interest rates, while a rise in inflation comes as news. Five authors from Man Group and Duke University reach a similar conclusion in [The Best Strategies for Inflationary Times](https://doi.org/10.3905/jpm.2021.1.274){:target="_blank"} (2021). High inflation that was falling wasn't good for shares either, though: in the United States they returned less than half of what they made when inflation was low.

## Earnings Kept Up, Valuations Did Not

Was Fisher's reasoning wrong about companies, or about their shareholders? The return after inflation can be split into three parts: the dividends, the growth of profits after inflation, and the change in the price-to-earnings ratio, which is what investors pay for each dollar of yearly profit. In the years of high inflation since 1946, the last of the three did all the damage:

{% capture code_parts %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
prices, real_index = shiller["Consumer Price Index"], shiller["Real Total Return Price"]

# the return after inflation in logs, so that the parts add up
def change(series):
    return np.log(series).diff(12)

dividends = change(real_index) - change(shiller["Real Price"])
trailing = pd.DataFrame({
    "Dividends": dividends,
    "Earnings growth": change(shiller["Real Earnings"]),
    "Change in P/E": change(shiller["P/E"]),
    "Real return": change(real_index),
})
ten_year = pd.DataFrame({
    "Dividends": dividends,
    "Growth of ten-year earnings": change(shiller["Real Price"]) - change(shiller["CAPE"]),
    "Change in CAPE": change(shiller["CAPE"]),
    "Real return": change(real_index),
})

edges = [-1, 0, 0.02, 0.04, 0.06, 0.08, np.inf]
labels = ["Below 0%", "0-2%", "2-4%", "4-6%", "6-8%", "Above 8%"]
groups = pd.cut(prices.pct_change(12), edges, right=False, labels=labels)

since_1946 = trailing.loc["1946-01":].groupby(groups, observed=False).mean().drop("Below 0%")
since_1882 = ten_year.loc["1882-01":].groupby(groups, observed=False).mean()

# January 1966 to July 1982
multiples = shiller.loc["1982-07"] / shiller.loc["1966-01"]
```
{% endcapture %}
{% include ft-chart.html id="ifs-parts" src="/assets/data/article-charts.json" label="Dividends, earnings growth and the change in valuation as parts of the return on US shares after inflation, by rate of inflation" code=code_parts mcp="Using Robert Shiller's US stock market data, what were the P/E ratio, the real earnings and the consumer price index in January 1966 and in July 1982?" %}

**With inflation above 8%, profits grew almost 5% a year faster than prices, but investors paid so much less for them that it took about 16% a year off the return.** Companies did what Fisher's reasoning expects of them, and their shareholders lost money anyway.

The longest stretch of this ran from January 1966 to July 1982. Consumer prices roughly tripled and profits per share rose nearly as much, but the index itself rose by less than a fifth. A shareholder who reinvested every dividend ended those 16 years about a quarter poorer after inflation. [The crash of 1973 and 1974](/articles/stock-market-crash-1973-1974) was the steepest part of it.

Why would investors pay less for profits that keep up with prices? Franco Modigliani and Richard Cohn argued in 1979 that it was a mistake: investors judged profits that rise with prices against interest rates that were high because of inflation. John Campbell and Tuomo Vuolteenaho found support for that in [Inflation Illusion and Stock Prices](https://ideas.repec.org/p/nbr/nberwo/10263.html){:target="_blank"} (2004). It may also be that the profits looked better than they were, because the wear on machines and buildings was still booked at old prices, or that investors expected the central bank to raise rates until the economy slowed. The data shows that the loss was in the valuation, and it can't tell these explanations apart.

## Over Decades Shares Came Closer to a Hedge

A valuation can't fall forever, so shares should do better against inflation over longer periods. Jacob Boudoukh and Matthew Richardson looked into this in [Stock Returns and Inflation: A Long-Horizon Perspective](https://ideas.repec.org/a/aea/aecrev/v83y1993i5p1346-55.html){:target="_blank"} (1993), because nearly all of the studies before them stopped at one year. A simple way to measure this is to ask how much of each extra point of inflation shows up in the return in money. If all of it does, shares have kept pace in full. The longer the period, the more of it came through:

{% capture code_horizon %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
prices, real_index = shiller["Consumer Price Index"], shiller["Real Total Return Price"]

wealth, level = np.log(real_index * prices), np.log(prices)

# slope of the return before inflation on inflation, over periods of 1 to 30 years
slopes, beat_prices = {}, {}
for name, first in {"1871 to 2025": "1871-01", "1946 to 2025": "1946-01"}.items():
    slopes[name], beat_prices[name] = {}, {}
    for years in range(1, 31):
        pair = pd.DataFrame({
            "return": wealth.loc[first:].diff(12 * years) / years,
            "inflation": level.loc[first:].diff(12 * years) / years,
        }).dropna()
        slopes[name][years] = np.polyfit(pair["inflation"], pair["return"], 1)[0]
        beat_prices[name][years] = (pair["return"] > pair["inflation"]).mean()

slopes, beat_prices = pd.DataFrame(slopes), pd.DataFrame(beat_prices)
```
{% endcapture %}
{% include ft-chart.html id="ifs-horizon" src="/assets/data/article-charts.json" label="Slope of the return on US shares before inflation on inflation, for periods of 1 to 30 years" code=code_horizon mcp="Using Robert Shiller's US stock market data, what were the consumer price index and the real total return price in January 1946, January 1966, January 1986 and January 2006?" %}

**Over one year a little more than a third of any extra inflation showed up in the return, and over 30 years about four fifths.** The data since 1946 looks worse, with higher inflation even coming with lower returns over a single year, but it holds fewer than three separate periods of 30 years, so its long-run answer says little.

Beating inflation over time and being a hedge against it are two different things, since a hedge is something whose return rises when inflation does. In every period of 20 years since 1946 US shares returned more than inflation, which is what [the record of long holding periods](/articles/time-diversification) also shows. They managed that because their average return was high, which left room to lose some of it to inflation.

## Other Markets Show the Same Pattern

The United States never had a year of inflation above 25% in this data, and other countries did. Across 16 markets since 1871, the typical year for shares got worse with every step up in inflation:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# yearly returns in 16 countries since 1871, used under the database's non-commercial licence
economics = Economics(start_date="1870-01-01", end_date="2020-12-31")
nominal = economics.get_long_run_asset_returns(asset_class="equity", real=False, accept_licence=True).astype(float)
real = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True).astype(float)
inflation = (1 + nominal) / (1 + real) - 1

# all years of all countries in a group by the inflation in the year
pooled = pd.DataFrame({"Shares": real.stack(), "Government bonds": bonds.stack(), "inflation": inflation.stack()}).dropna()
edges = [-1, 0, 0.02, 0.04, 0.06, 0.10, 0.20, np.inf]
labels = ["Below 0%", "0-2%", "2-4%", "4-6%", "6-10%", "10-20%", "Above 20%"]
groups = pd.cut(pooled["inflation"], edges, right=False, labels=labels)
medians = pooled.groupby(groups, observed=False)[["Shares", "Government bonds"]].median()

# average per year for each country, 1950 to 2020
by_country = pd.DataFrame({
    "inflation": np.expm1(np.log1p(inflation.loc["1950":"2020"]).mean()),
    "shares": np.expm1(np.log1p(real.loc["1950":"2020"]).mean()),
})
correlation = by_country.corr().iloc[0, 1]
without_portugal = by_country.drop("Portugal").corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="ifs-markets" src="/assets/data/article-charts.json" label="Median return on shares and government bonds after inflation by rate of inflation in 16 markets, and the average per country since 1950" code=code_markets mcp="Using the Jordà-Schularick-Taylor long-run asset returns, what was the return on equity after inflation in the United Kingdom, France and Italy in 1973, 1974 and 1975?" %}

**In a typical year with inflation below 2%, shares returned about 9% after inflation, and with inflation of 10% to 20% they lost about 4%.** The typical year is the middle one of each group, so that a few hyperinflations don't distort it. The result doesn't depend on the American data, and government bonds did worse than shares at every level of inflation.

Between countries the link is weaker. Since 1950 the markets with more inflation earned somewhat less on their shares, but Portugal, with the most inflation and a loss on its shares, accounts for much of that. Sweden and Finland had more inflation than the United States and still earned more.

## High Inflation Came in a Few Episodes

The first trap is the number of cases. Inflation above 6% came in only a handful of episodes, such as the end of the First World War, the 1970s and 2021 to 2023, so many of the months in the data belong to the same few stretches. **Leave out the two worst, 1917 to 1919 and 1973 to 1975, and shares roughly broke even above 6% inflation instead of losing money.** That is still far below what they made when inflation was low, and the gap is still too large to be chance. So low inflation was clearly better for shares, but the size of the loss above 6% depends on those six years.

The second trap is timing. All these returns are over the same 12 months as the inflation, which nobody knows in advance. Over the next ten years, shares bought after a year of inflation above 8% did better than after any other year, at about 10% a year after inflation. Selling shares because inflation was high would have missed that.

The third trap is the group with falling prices. Its average return looks high, but it holds both the worst and the best 12 months of the record: a loss of more than half to June 1932 and a gain of about 150% to June 1933. An average over months like these says little about the next time prices fall.

## What This Means for an Inflation Hedge

The pattern held after Fama and Schwert published their paper, with the same result for 1977 to 2025. For a pension fund with indexed pensions or an insurer with claims that grow with prices, shares can pay for inflation over decades, but they are no match for those obligations in the year itself.

For a stress test, a calculation of how badly things could go, I would let the price-to-earnings ratio fall and leave profits alone, because that is how the losses of the 1970s came about. I would let bonds lose value as well, since [the correlation between shares and bonds](/articles/stock-bond-correlation) was positive in periods of high inflation, which means they tended to move in the same direction.

The series to watch is inflation over 12 months, and whether it is rising. The exception to look for is inflation above 6% while valuations hold. That happened in 2021, when shares gained about a fifth after inflation. In 2022 they lost about a fifth, also after inflation.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds for 16 countries, 1871 to 2020, where the database ends, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** Shiller's index is the S&P 500 from 1957, with the S&P 90 and the index of the Cowles Commission before it, and dividends reinvested. Share prices are averages of a month. Inflation is the change in the consumer price index, which before 1913 is spliced to an older index of wholesale prices that moves around more.

**What I did to it:** I took the return and the inflation over every period of 12 months, starting each month, and averaged the returns per group of inflation. The split into dividends, earnings and valuation is in logs, so that the parts add up. The bond is a ten-year bond bought at par and rolled every month, calculated from Shiller's long interest rate. For the 16 markets inflation follows from the return before and after inflation, and I show medians because of the hyperinflations in the data. Whether a difference could be chance is tested with errors that allow for the overlap between periods, and for the 16 markets with errors clustered by year.

**Limits:** periods that start every month overlap, so 1,848 of them hold far less information than the number suggests. The index of wholesale prices makes inflation before 1913 look more volatile than it was for consumers. No costs or taxes, and taxes on gains that are only inflation would make the results worse.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama and William Schwert, [Asset Returns and Inflation](https://ideas.repec.org/a/eee/jfinec/v5y1977i2p115-146.html){:target="_blank"} (Journal of Financial Economics, 1977). John Campbell and Tuomo Vuolteenaho, [Inflation Illusion and Stock Prices](https://ideas.repec.org/p/nbr/nberwo/10263.html){:target="_blank"} (American Economic Review, 2004). Henry Neville, Teun Draaisma, Ben Funnell, Campbell Harvey and Otto Van Hemert, [The Best Strategies for Inflationary Times](https://doi.org/10.3905/jpm.2021.1.274){:target="_blank"} (Journal of Portfolio Management, 2021).

{% include ft-charts-script.html %}
