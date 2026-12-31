---
title: "Bonds at Low Yields: The Starting Yield Set the Decade"
seo_title: "Starting Yield and Bond Returns: 150 Years of Data"
date: 2038-01-05 15:00:00 +0100
last_modified_at: 2038-01-05
permalink: /articles/starting-yield-bond-returns
excerpt: "From 1871 to 2025, a 10-year US government bond returned on average within about half a point a year of its starting yield over the next ten years. Bought below 3%, it lost money after inflation in two of every three years of purchase."
description: "Does the starting yield predict bond returns? Since 1871 a US 10-year bond returned on average within half a point of it over ten years, but low yields often lost to inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "The yield on the day you buy a bond is the best single guess of what it will earn over the next decade. At low yields that guess left almost no room for inflation."
key_points:
  - "From 1871 to 2025 a 10-year US government bond, renewed every year, returned on average within about half a point a year of its starting yield over the next ten years."
  - "Bought at a yield below 3%, it lost money after inflation in two of every three years of purchase, against about one in six at yields of 3% or more."
  - "The yield says little about inflation: across sixteen countries from 1870 to 2010, low yields lost to inflation about as often as higher ones, and the US bond of December 2020 had lost 28% of its value after inflation five years later."
cover:
  image: /assets/images/articles/starting-yield-bond-returns/cover.jpg
  alt: "Painting of fishing boats lying on the wet sand of a wide beach at low tide, with a few more boats further out under a grey sky."
  credit: "Bateaux échoués à marée basse, Eugène Boudin, 1895, Petit Palais, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Eug%C3%A8ne_Boudin_-_Bateaux_%C3%A9chou%C3%A9s_%C3%A0_mar%C3%A9e_basse_-_PPP4821_-_Mus%C3%A9e_des_Beaux-Arts_de_la_ville_de_Paris.jpg"
  position: "50% 60%"
  creator: "Eugène Boudin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 1940 a 10-year US government bond yielded 2.0%. Over the next ten years it returned 1.9% a year, almost exactly that, while prices in the shops rose by close to 6% a year.

How much does the yield on the day of purchase say about what a bond will earn? For the next ten years, a lot. From 1871 to 2025 the return of a US government bond over the decade after purchase came on average within about half a point a year of its starting yield. What the yield doesn't tell you is what that money will buy. Bought at a yield below 3%, the bond lost to inflation in two of every three years of purchase.

This matters for every return assumption in a pension plan, a multi-asset fund or a financial plan, because the bond part of it can be read off the market on the day it's made. I test it on Robert Shiller's US data from 1871 to 2025, on the 10-year government bonds of 40 countries bought in December 2015, and on the Jordà-Schularick-Taylor Macrohistory Database for sixteen countries from 1870. The question here is what bonds earn. Whether they protect a portfolio when shares fall is a different question, with [its own answer per period](/articles/stock-bond-correlation).

## The Yield at Purchase Came Close to the Next Ten Years

John Bogle, the founder of Vanguard, put the rule plainly in [a speech in Chicago in 2003](https://boglecenter.net/wp-content/uploads/JCB_IASC0603.pdf){:target="_blank"}. The ten-year return on a bond "is determined primarily by the interest rate, i.e., the yield-to-maturity on the date of purchase". In 1991 he had used it to forecast the 1990s: "a bond return of 9% (the bond yield at the outset), plus or minus 1.7 percentage points". The bond portfolio returned 7.7% a year.

To test this over a longer period, I buy a 10-year bond every December, sell it a year later and buy a new 10-year bond with the money, as a bond fund that keeps its maturity at ten years would do. Its return over the next ten years followed the yield it started from:

{% capture code_us %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4].astype(int)
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


# a new 10-year bond every December, the return per year over the next ten years
returns = pd.Series({year: one_year(level[year - 1], level[year]) for year in level.index[1:]})
decades = pd.DataFrame({
    start: {"Yield at purchase": level[start],
            "Return, next ten years": (1 + returns.loc[start + 1:start + 10]).prod() ** 0.1 - 1}
    for start in level.index if start + 10 <= level.index[-1]
}).T

miss = (decades["Return, next ten years"] - decades["Yield at purchase"]).abs()
average_miss, within_one_point = miss.mean(), (miss < 0.01).mean()
```
{% endcapture %}
{% include ft-chart.html id="syb-us" src="/assets/data/article-charts.json" label="Yield of a 10-year US government bond at purchase and its return over the next ten years, 1871 to 2025" code=code_us mcp="What were Robert Shiller's long interest rate and consumer price index in December of every year from 1871 to 2025?" %}

**On average the return over the next ten years missed the starting yield by about half a point a year, and in six of every seven years of purchase by less than one point.** The two lines rose together into the early 1980s, when the yield reached almost 14%, and fell together for the four decades after it.

The match comes from how a bond works. When yields rise, the price of the bond falls, but the coupons and the money from each sale go into new bonds at the higher yield. Over a long enough holding period the two effects roughly cancel out. Martin Leibowitz, Anthony Bova and Stanley Kogelman [showed in 2014](https://rpc.cfainstitute.org/research/financial-analysts-journal/2014/long-term-bond-returns-under-duration-targeting){:target="_blank"} that for a bond fund that keeps its duration steady, "over multi-year horizons, annualized [duration-targeted] returns converge back to the starting yield, regardless of the rate path". Duration measures, in years, how much a bond's price moves when yields change. For this bond it is [about eight years](/articles/bond-duration-losses-2022) at a yield of 4% to 5%, and shorter when yields are high, which makes ten years about the right horizon.

## The Misses Came When Yields Moved Most

The rule was least exact in the decades of high inflation. For bonds bought between 1965 and 1985 the miss was about 1.1 points a year on average, against 0.4 points for all the other years:

{% capture code_miss %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4].astype(int)
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


returns = pd.Series({year: one_year(level[year - 1], level[year]) for year in level.index[1:]})
decades = pd.DataFrame({
    start: {"Yield": level[start], "Return": (1 + returns.loc[start + 1:start + 10]).prod() ** 0.1 - 1}
    for start in level.index if start + 10 <= level.index[-1]
}).T

# return over the next ten years minus the yield at purchase
decades["Miss"] = decades["Return"] - decades["Yield"]
middle = decades.loc[1965:1985, "Miss"].abs().mean()
rest = decades.drop(range(1965, 1986))["Miss"].abs().mean()
without_middle = decades.drop(range(1965, 1986))[["Yield", "Return"]].corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="syb-miss" src="/assets/data/article-charts.json" label="Return of a 10-year US government bond over the next ten years minus its yield at purchase, 1871 to 2025" code=code_miss mcp="What was Robert Shiller's long interest rate in December of every year from 1960 to 1990, and by how much did it change over each ten-year period?" %}

The bond of 1971, bought as inflation was starting to take hold, missed by about two points a year to the downside. Its yield of 5.9% was followed by a decade in which yields more than doubled, and the price losses came faster than the higher coupons could make up for them. The bond of 1976 missed by about three points to the upside: it went through the same rise, but its coupons and its yearly renewals went into new bonds at yields of almost 14% that came with the inflation of 1979 and 1980, and it was sold after yields had started to fall.

So the big misses came in the years when yields moved most. Leaving out the purchases of 1965 to 1985 hardly changes how closely the two lines follow each other, which means the rule doesn't depend on those decades.

## After Inflation, Low Yields Often Lost

The yield is a promise in dollars. What those dollars buy depends on inflation, and the yield said little about that. For the bond of December 1940, the difference was large:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4].astype(int)
level, prices = december["Long Interest Rate"], december["Consumer Price Index"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


returns = pd.Series({year: one_year(level[year - 1], level[year]) for year in level.index[1:]})
rows = {}
for start in level.index:
    if start + 10 > level.index[-1]:
        break
    nominal = (1 + returns.loc[start + 1:start + 10]).prod() ** 0.1 - 1
    inflation = (prices[start + 10] / prices[start]) ** 0.1 - 1
    rows[start] = {"Yield at purchase": level[start], "Return after inflation": (1 + nominal) / (1 + inflation) - 1}
decades = pd.DataFrame(rows).T

# how often the bond lost money after inflation, by yield at purchase
low = decades[decades["Yield at purchase"] < 0.03]
middle = decades[(decades["Yield at purchase"] >= 0.03) & (decades["Yield at purchase"] < 0.05)]
lost_low = (low["Return after inflation"] < 0).mean()
lost_middle = (middle["Return after inflation"] < 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="syb-real" src="/assets/data/article-charts.json" label="Yield of a 10-year US government bond at purchase and its return after inflation over the next ten years, 1871 to 2025" code=code_real mcp="What were Robert Shiller's long interest rate and consumer price index in December of every year from 1871 to 2025, and what was the inflation rate over each ten-year period?" %}

**A buyer of December 1940 earned what the yield promised and still lost about a third of what the money could buy in ten years.** In the years of the Second World War and after it, the Federal Reserve kept government bond yields low on purpose, until the [accord of 1951](/articles/fed-treasury-accord-1951) gave it back control of interest rates. Carmen Reinhart and Belen Sbrancia [call this financial repression](https://www.bis.org/publications/working-paper-363-liquidation-government-debt){:target="_blank"}, and find that real interest rates in the advanced economies "were negative roughly ½ of the time during 1945-1980".

Over the whole US history the pattern holds beyond the 1940s. The bond was bought at a yield below 3% in 28 years, all of them between 1934 and 1955 or between 2008 and 2015. In 19 of them, about two in three, it lost money after inflation over the next ten years. At yields of 3% or more, it was about one in six. With a low yield, even modest inflation is enough to take more than the coupon pays.

## Other Countries Show the Same Link

One country could be a coincidence. The OECD has the 10-year government bond yields of 40 countries for December 2015, when yields in Europe and Japan were close to zero, and for every December up to 2025. The same bond, renewed every year, gives each country's return over that decade:

{% capture code_countries %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="2015-01-01", end_date="2025-12-31")

# 10-year government bond yields of the OECD, every December
yields = fixedincome.get_government_bond_yield(period="monthly", rounding=8).astype(float)
yields.index = yields.index.astype(str)
yields = yields[yields.index.str.endswith("-12")].drop(columns=["Euro Area", "EA20"], errors="ignore")
yields.index = yields.index.str[:4].astype(int)

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

# consumer prices of the same countries, every December
prices = economics.get_consumer_price_index(period="monthly", rounding=8).astype(float)
prices.index = prices.index.astype(str)
prices = prices[prices.index.str.endswith("-12")]
prices.index = prices.index.str[:4].astype(int)


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


rows = {}
for country in yields.columns:
    path = yields[country].loc[2015:2025]
    if path.isna().any() or len(path) < 11 or country not in prices or prices[country][[2015, 2025]].isna().any():
        continue
    nominal = np.prod([1 + one_year(path[year - 1], path[year]) for year in range(2016, 2026)]) ** 0.1 - 1
    inflation = (prices[country][2025] / prices[country][2015]) ** 0.1 - 1
    rows[country] = {"Yield in December 2015": path[2015], "Return per year": nominal,
                     "Return per year after inflation": (1 + nominal) / (1 + inflation) - 1}
countries = pd.DataFrame(rows).T.sort_values("Yield in December 2015")

# the long history: Macrohistory Database bond returns, for non-commercial use, and yields from 1870
history = Economics(start_date="1860-01-01", end_date="2025-12-31")
bonds = history.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=8).astype(float)
long_rate = history.get_long_term_interest_rate(period="yearly", gmdb_source=True, rounding=8).astype(float)
bonds.index, long_rate.index = bonds.index.astype(str).astype(int), long_rate.index.astype(str).astype(int)
purchases = pd.DataFrame([
    {"Country": country, "Start": start, "Yield": long_rate[country][start],
     "Real return": (1 + bonds[country].loc[start + 1:start + 10]).prod() ** 0.1 - 1}
    for country in bonds.columns for start in range(1870, 2011)
    if bonds[country].loc[start + 1:start + 10].count() == 10 and pd.notna(long_rate[country].get(start))
])
low = purchases[purchases["Yield"] < 0.03]
lost_low, lost_other = (low["Real return"] < 0).mean(), (purchases[purchases["Yield"] >= 0.03]["Real return"] < 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="syb-countries" src="/assets/data/article-charts.json" label="Yield of 10-year government bonds of 40 countries in December 2015 and their return over the next ten years" code=code_countries mcp="What were the OECD 10-year government bond yields of the United States, Germany, Japan, Italy and South Africa in December of every year from 2015 to 2025, and their consumer price indices in December 2015 and December 2025?" %}

**The higher a country's yield in 2015, the higher its return over the next ten years, and all 22 countries that started below 2% lost money after inflation.** Most of them lost money even before inflation, because yields rose sharply from close to zero in 2022. South Africa and India, which started at yields of about 9% and 8%, ended the decade with a gain after inflation.

These 40 countries went through one and the same decade, so they count as one test of the rule and not as 40. The Macrohistory Database gives a longer view, with bond returns for sixteen countries from 1870 to 2020. There, bonds bought at a yield below 3% lost to inflation in about a third of the cases, close to how often bonds at higher yields did. Bonds bought at low yields in Japan and Switzerland up to 2010 gained after inflation, because prices there hardly rose and yields kept falling.

## A Low Yield Leaves the Loss Open

The first trap is to read the match as a promise for every year along the way. It holds for the whole decade, and it says nothing about the path. In December 2020, nine months after the Federal Reserve cut its rate to zero as the pandemic spread, the US 10-year yield was 0.9%. A buyer who put $100 in the bond and renewed it every year saw this happen:

{% capture code_2020 %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="2020-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4].astype(int)
level, prices = december["Long Interest Rate"], december["Consumer Price Index"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


# $100 in December 2020, a new 10-year bond every December
value = pd.Series({2020: 100.0})
for year in range(2021, 2026):
    value[year] = value[year - 1] * (1 + one_year(level[year - 1], level[year]))
after_inflation = value / (prices.loc[2020:2025] / prices[2020])
at_the_yield = 100 * (1 + level[2020]) ** (value.index - 2020)
```
{% endcapture %}
{% include ft-chart.html id="syb-2020" src="/assets/data/article-charts.json" label="Value of $100 put in a 10-year US government bond in December 2020, before and after inflation" code=code_2020 mcp="What was Robert Shiller's long interest rate and consumer price index in December of every year from 2020 to 2025?" %}

By the end of 2022, after the Federal Reserve had raised rates faster than in four decades, the $100 was worth $82. Higher coupons brought it back to $89 by the end of 2025, five years in, but after inflation it was worth $72. Had yields stayed where they were, the bond would have earned about $5 in those five years. With so little income, there was almost nothing to absorb a rise in yields.

The second trap is to treat the yield as a real return. The bond of 2020 is the same story as the bond of 1940: a low yield that was followed by inflation. Inflation-linked bonds fix the return after inflation instead, and they are the instrument for a liability that rises with prices.

The third is to apply the rule to a single bond held to maturity or to a fund with a very different duration. A bond held to maturity earns its yield only if the coupons are reinvested at that same yield, and a fund with a short duration gets close to its yield much sooner. For bonds bought below 5%, the miss over ten years was about 0.4 points a year, close to the half point of all years together, so the rule holds at low yields as well.

## What This Means for a Return Assumption

For the bond part of a return assumption, the yield on the day it is made is the place to start. Over 150 years of US data the return of the next ten years came on average within about half a point a year of it, and the same link held across 40 countries in the decade after 2015. A forecast of bond returns that is far away from the starting yield needs a reason, such as a view that yields will move a lot.

The same history says where the rule stops. The yield fixes the return in money and says little about what that money buys. In the US, two of every three purchases at yields below 3% lost money after inflation over the next ten years, although across sixteen countries low yields lost about as often as higher ones. The 1940s showed that a government that wants low yields can keep them there while prices rise.

For a professional, that leaves two numbers to watch next to each other: the yield, which sets the nominal return, and expected inflation, which decides whether it is enough. When the first is not well above the second, a bond allocation protects against falling yields, but not against inflation, and the assumption should say so.


### Data and method

**Source:** [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"}, with the long interest rate and consumer prices per month from January 1871 to December 2025. Ten-year government bond yields of the OECD for December 2015 to December 2025 and consumer prices of the Bank for International Settlements for the same countries. Bond returns after inflation of the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6, 1870 to 2020, for non-commercial use) with long-term interest rates of the Global Macro Database.

**How the series is built:** Shiller's long interest rate is the 10-year Treasury yield from 1953, as a monthly average, and a yearly yield on long government bonds before that, filled in between Januaries. The OECD yields are monthly averages of 10-year government bond yields.

**What I did to it:** every December a 10-year bond is bought at par at that month's yield and sold a year later at the next December's yield with nine years left, with two coupons a year, and the money goes into a new 10-year bond. The return over the next ten years is the yearly average of ten such years, for 145 years of purchase from 1871 to 2015. Returns after inflation use the December-to-December change in consumer prices. For the 40 countries the same bond runs from December 2015 to December 2025; countries with a missing December yield or price are left out, as is the euro area as a whole. For the sixteen countries of the Macrohistory Database, the yield is the yearly long-term rate and the return the database's own bond return after inflation, for purchases from 1870 to 2010; Germany's purchases of 1922, 1923 and 1934 to 1947 drop out because a yield or a return is missing.

**Limits:** the US returns are calculated from the same yields as the starting yield, so part of the match is bond arithmetic; the Macrohistory returns, which are measured separately, are the independent check, and there the correlation between yield and return over ten years is 0.84. The ten-year periods overlap, so the 145 US purchases hold about 14 separate decades. The bond has no costs or taxes. Before 1953 the filled-in yields make the misses look smaller than they were.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data, the OECD yields, consumer prices and the Macrohistory Database and prices the bonds. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Lawrence Fisher and Roman Weil, [Coping with the Risk of Interest-Rate Fluctuations](https://ideas.repec.org/a/ucp/jnlbus/v44y1971i4p408-31.html){:target="_blank"} (Journal of Business, 1971), on why a bond held for its duration earns about its yield. Martin Leibowitz, Anthony Bova and Stanley Kogelman, [Long-Term Bond Returns under Duration Targeting](https://rpc.cfainstitute.org/research/financial-analysts-journal/2014/long-term-bond-returns-under-duration-targeting){:target="_blank"} (Financial Analysts Journal, 2014). Carmen Reinhart and Belen Sbrancia, [The Liquidation of Government Debt](https://www.bis.org/publications/working-paper-363-liquidation-government-debt){:target="_blank"} (BIS Working Paper 363, 2011).

{% include ft-charts-script.html %}
