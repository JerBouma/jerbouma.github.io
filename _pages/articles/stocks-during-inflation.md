---
title: "Stocks During Inflation: Real Returns Vanish Above 6%"
seo_title: "Stocks During Inflation: Real Returns Since 1871"
date: 2027-07-22 15:00:00 +0200
last_modified_at: 2027-07-22
permalink: /articles/stocks-during-inflation
excerpt: "US shares returned 11.2% a year after inflation on average when prices rose by less than 6%, and lost 2.0% when they rose by more. Since 1946 the loss came from lower valuations, while company earnings kept up with prices."
description: "How stocks do during inflation, 1871 to 2025: US shares returned 11.2% after inflation when it was below 6% and lost 2.0% above it. Data from 16 markets agrees."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A share is a claim on a real business, so it should be safe from inflation. Over a lifetime that mostly held. In the years when inflation was high, shareholders lost money."
key_points:
  - "Over 12-month periods from 1872 to 2025, US shares returned 11.2% on average after inflation when prices rose by less than 6%, and lost 2.0% when prices rose by 6% or more."
  - "Since 1946, earnings grew 4.7% a year faster than prices in periods with inflation above 8%, while the price-to-earnings ratio took 16.0% off the return."
  - "The 166 months with inflation above 6% since 1946 come from only seven episodes. Without 1917 to 1919 and 1973 to 1975 the average above 6% goes from -2.0% to -0.1%."
cover:
  image: /assets/images/articles/stocks-during-inflation/cover.jpg
  alt: "Painting of a three-storey wine merchant's house standing in floodwater, with two people at the door, a man punting a small boat past it and bare trees rising out of the water."
  credit: "Flood at Port-Marly, Alfred Sisley, 1872, CC0 (National Gallery of Art, Washington, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Alfred_Sisley,_Flood_at_Port-Marly,_1872,_NGA_66436.jpg"
  position: "50% 70%"
  creator: "Alfred Sisley"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1974 US consumer prices rose by 12.3% and shares lost 34.2% after inflation. The average over all periods of 12 months from 1872 to 2025 is a gain of 8.7%.

Do shares protect against inflation? Over decades they have: in every period of 20 years since 1946 US shares returned more than inflation. Over a single year they don't. When prices rose by less than 6%, US shares returned 11.2% on average after inflation, and when prices rose by more they lost 2.0%. This matters for anyone with obligations that grow with prices, because the asset that is supposed to keep up with them falls behind when the obligations grow fastest. The test is about the stock market as a whole in the year of the inflation itself, so it is no argument against owning shares for the long run. I use Robert Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 markets from 1871 to 2020, where that database ends.

## Up to 4% Inflation Made No Difference

The idea that shares are safe from inflation goes back to Irving Fisher. In [The Theory of Interest](https://www.econlib.org/library/YPDBooks/Fisher/fshToI.html){:target="_blank"} (1930) he separated the rate of interest in money from the rate in goods, and argued that lenders who see inflation coming add it to the rate they ask. The same reasoning was later applied to shares. A company owns factories and sells at the prices of the day, so its value in money should rise with the price level and the return after inflation shouldn't depend on inflation at all.

Eugene Fama and William Schwert put that to the test in [Asset Returns and Inflation](https://ideas.repec.org/a/eee/jfinec/v5y1977i2p115-146.html){:target="_blank"} (1977), one of several papers of those years that found the opposite for shares. With nearly half a century of extra data, the returns by rate of inflation look like this:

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

**Below 6% inflation the average return after inflation was 11.2%, and from 6% up it was -2.0%.** That gap is too large to be chance. Up to 4% the level hardly mattered, with averages of 11% to 12%, and between 4% and 6% the return was lower.

Above 8% shares lost 4.2% on average. In that group 59% of the periods ended with a loss, against about a quarter of those with inflation below 4%.

The returns before inflation show where this comes from. With inflation of 2% to 4% shares returned 14.2% in money, and with inflation above 8% they returned 7.7%. If Fisher's reasoning worked for shares, the second number would be at least 4 points higher than the first. So shareholders weren't compensated for the higher inflation, and they even got less money than in calmer years.

Shares were still the better of two bad options. A ten-year government bond lost 9.6% after inflation in the periods above 8%, because its coupons are fixed and its yield was rising.

## Rising Inflation Did Most of the Damage

Inflation of 5% on its way up is a different situation from 5% on its way down. The same periods, split by the level of inflation and by whether it was higher than a year earlier:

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

**In the 16 markets shares lost 1.8% after inflation when it was above 4% and rising, against a return of 6.4% when it was above 4% and falling.** That difference is too large to be chance. The United States points the same way, with 0.3% against 4.6%, but on its own that difference could simply be chance, because it comes from a small number of episodes.

Below 4% the direction made little difference in the United States over the whole period, though since 1946 shares did better there too when inflation was falling.

This fits with how markets set prices. A level of inflation that everybody expects is in the share price and in interest rates already, and an increase is news. Five authors from Man Group and Duke University come to a similar conclusion for the United States, the United Kingdom and Japan in [The Best Strategies for Inflationary Times](https://doi.org/10.3905/jpm.2021.1.274){:target="_blank"} (2021), where unexpected inflation is bad news for both shares and bonds. But high inflation that was falling wasn't good for shares either. The American return of 4.6% is less than half of what shares made when inflation was low.

## Earnings Kept Up, Valuations Did Not

Was Fisher's reasoning wrong about companies, or about their shareholders? The return after inflation can be split into three parts: the dividends, the growth of earnings after inflation and the change in the price paid for those earnings. Since 1946 they add up as follows:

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

**With inflation above 8%, earnings grew 4.7% faster than prices and the fall of the price-to-earnings ratio took off 16.0%.** So companies did what the theory says, and reported profits more than kept up. Investors paid less for each dollar of them. The second tab uses average earnings over ten years and goes back to 1882, and it gives the same answer.

The long version of this is the stretch from January 1966 to July 1982. Consumer prices went up 3.1 times and earnings per share 2.7 times, but the index itself rose by only 17%. Its price-to-earnings ratio went from 17.8 to 7.8. A shareholder who reinvested every dividend for those 16 years had lost 26% of their purchasing power at the end. [The crash of 1973 and 1974](/articles/stock-market-crash-1973-1974) was the steepest part of it.

Why would investors pay less for earnings that keep up with prices? Franco Modigliani and Richard Cohn thought in 1979 that it was a mistake, with investors discounting real profits at interest rates that include inflation. John Campbell and Tuomo Vuolteenaho found support for that in [Inflation Illusion and Stock Prices](https://ideas.repec.org/p/nbr/nberwo/10263.html){:target="_blank"} (2004), where the level of inflation explains almost 80% of the variation in their measure of mispricing. Another explanation is that the profits weren't as good as reported, because depreciation and inventories were booked at old prices. High inflation also tends to bring interest rates that are raised until the economy slows down. The split shows that the loss was in the valuation, and it can't tell these three apart.

## It Took 30 Years to Look Like a Hedge

A valuation can't fall forever, and earnings and dividends do grow with prices. That should make shares a better hedge over longer periods. Jacob Boudoukh and Matthew Richardson looked into this in [Stock Returns and Inflation: A Long-Horizon Perspective](https://ideas.repec.org/a/aea/aecrev/v83y1993i5p1346-55.html){:target="_blank"} (1993), because nearly all of the studies before them stopped at one year. A simple measure is how much the return before inflation changes when inflation is one percentage point higher. At 1 it is a full hedge, and at 0 the return ignores inflation:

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

**Over the whole record a point of extra inflation came with 0.39 points of extra return over one year, 0.37 over ten years and 0.80 over 30 years.** The data since 1946 looks worse, with a slope of -0.98 over one year and still only 0.25 over 30. It has fewer than three separate periods of 30 years in it though, so those long slopes say little on their own.

Keeping up with inflation and being a hedge against it are two different things. In every period of 20 years since 1946 US shares returned more than inflation, which is what [the record of long holding periods](/articles/time-diversification) also shows. They managed that because their average return was high, so there was room to lose some of it. The periods with more inflation still ended with less real wealth than the ones with little.

## Sixteen Markets Show the Same Slope

The United States never had a year of inflation above 25% in this data, and other countries did. Pooled over the 16 markets, the median return by rate of inflation, with the averages per country in the second tab:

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

**The median return on shares after inflation fell from 9.0% in years with inflation of up to 2% to -4.1% in years with inflation of 10% to 20%.** It goes down at every step, and it doesn't depend on the American data: without the United States the first number is 8.9% and the second is the same. In 1974 British shares lost 57.0% after inflation, with prices up by 15.7%. The bonds of these governments did worse than shares in every group, and above 20% inflation the two were nearly equally bad.

Between countries the relation is weaker. From 1950 to 2020 the markets with more inflation had lower returns on average (a correlation of -0.61), but a good part of that is Portugal, with 6.7% inflation and a return of -0.5% a year. Without it the correlation is -0.41. Sweden and Finland had more inflation than the United States and higher returns on shares. A country can do well with a bit more inflation than its neighbours, as long as it doesn't come in bursts.

## 166 Months of High Inflation Are Seven Episodes

The first trap is the number of observations. Since 1946 there are 166 months in which inflation over the past year was 6% or more, and they come from seven episodes: 1946 to 1948, 1951, 1969 to 1970, 1973 to 1976, 1977 to 1982, 1990, and 2021 to 2023. In 1951 shares did well. So I repeated the calculation without the two worst stretches, 1917 to 1919 and 1973 to 1975. The average return above 6% inflation then goes from -2.0% to -0.1%. That is about 11 points below the return with low inflation, which is still too large a gap to be chance. So low inflation was clearly better for shares, but the size of the loss above 6% depends on those six years.

The second trap is timing. All these returns are over the same 12 months as the inflation, which nobody knows in advance. In the next 12 months the return was 3.9% after a period with inflation above 8%, and the inflation of the past year explains only 2.5% of the differences in the return of the following one. Over the next ten years that same group had the best return of all, at 10.1% a year after inflation. By the time high inflation is in the statistics, part of it is in the price, and later the low valuations start to help. Selling shares because inflation was high would have missed that.

The third is the group with falling prices. Its average return of 12.2% suggests that deflation is good for shareholders, but it contains both the worst and the best 12 months of the record: a loss of 58.1% after inflation to June 1932 and a gain of 151.3% to June 1933. An average over months like these says little about the next case of falling prices.

## What This Means for an Inflation Hedge

The pattern held after the papers came out. From 1977 to 2025 US shares returned 10.9% after inflation in the periods below 6% and lost 2.3% in those above it. For a pension fund with indexed pensions or an insurer with claims that grow with prices, shares are a source of return that can pay for inflation over decades. They are no match for those obligations in the year itself, and a risk model that gives shares a positive sensitivity to inflation over one year has the sign wrong for the period since 1946.

For a stress test I would use the parts of the return. Let the price-to-earnings ratio fall and leave the earnings alone, because that is how the losses of the 1970s came about. And let the bonds lose too, since [the correlation between shares and bonds](/articles/stock-bond-correlation) was positive in the periods with high inflation.

The series to watch is inflation over 12 months, with 4% as the point from which returns were lower and 6% as the point from which they were gone. Next to the level, it matters whether it is rising. The exception to look for is a period in which inflation goes above 6% and valuations stay where they are. In 2021 that happened, with inflation of 7.0% and a return of 19.8% after inflation, and in 2022 shares lost 20.1% on the same measure.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds for 16 countries, 1871 to 2020, where the database ends, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** Shiller's index is the S&P 500 from 1957, with the S&P 90 and the index of the Cowles Commission before it, and dividends reinvested. Share prices are averages of a month. Inflation is the change in the consumer price index, which before 1913 is spliced to an older index of wholesale prices that moves around more.

**What I did to it:** I took the return and the inflation over every period of 12 months, starting each month, and averaged the returns per group of inflation. The split into dividends, earnings and valuation is in logs, so that the parts add up. The bond is a ten-year bond bought at par and rolled every month, calculated from Shiller's long interest rate. For the 16 markets inflation follows from the return before and after inflation, and I show medians because of the hyperinflations in the data. Whether a difference could be chance is tested with errors that allow for the overlap between periods, and for the 16 markets with errors clustered by year.

**Limits:** periods that start every month overlap, so 1,848 of them hold far less information than the number suggests. The index of wholesale prices makes inflation before 1913 look more volatile than it was for consumers. No costs or taxes, and taxes on gains that are only inflation would make the results worse.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama and William Schwert, [Asset Returns and Inflation](https://ideas.repec.org/a/eee/jfinec/v5y1977i2p115-146.html){:target="_blank"} (Journal of Financial Economics, 1977). John Campbell and Tuomo Vuolteenaho, [Inflation Illusion and Stock Prices](https://ideas.repec.org/p/nbr/nberwo/10263.html){:target="_blank"} (American Economic Review, 2004). Henry Neville, Teun Draaisma, Ben Funnell, Campbell Harvey and Otto Van Hemert, [The Best Strategies for Inflationary Times](https://doi.org/10.3905/jpm.2021.1.274){:target="_blank"} (Journal of Portfolio Management, 2021).

{% include ft-charts-script.html %}
