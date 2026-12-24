---
title: "Stocks in High-Inflation Decades: No Gain After Inflation"
seo_title: "Stock Returns in High-Inflation Decades: 1910s, 1940s, 1970s"
date: 2034-07-11 15:00:00 +0200
last_modified_at: 2034-07-11
permalink: /articles/stocks-high-inflation-decades
excerpt: "In the three US decades with the most inflation since 1871, the 1910s, 1940s and 1970s, shares about kept pace with prices and earned nothing on top, against about 9% a year in the other decades. Each time the decade after was among the best."
description: "How US stocks did in high-inflation decades: in the 1910s, 1940s and 1970s shares returned about 0% a year after inflation, against about 9% in other decades."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "A share is a claim on a business that can raise its prices, so over a long stretch it should keep up with inflation. I compared the three US decades in which prices rose fastest, and what came after them."
key_points:
  - "In the 1910s, 1940s and 1970s, the three US decades with the most inflation since 1871, shares returned about 0% a year after inflation on average, against about 9% in the other full decades."
  - "Dividends kept coming in each time. What took 3 to 4 percentage points a year off the return was the price investors paid for those dividends, and in the decade after, that price recovered."
  - "The level of inflation alone did not decide a decade: the 1980s had almost as much inflation as the 1940s and returned about 12% a year after inflation, because inflation was falling."
cover:
  image: /assets/images/articles/stocks-high-inflation-decades/cover.jpg
  alt: "Painting of a wide river in winter, its grey water covered with drifting plates of broken ice, a line of bare poplars on an island and snow-covered hills behind it under a pale sky."
  credit: "The Break-up of the Ice, Claude Monet, 1880, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Claude_Monet_-_The_Break-up_of_the_Ice_(La_D%C3%A9b%C3%A2cle_or_Les_Gla%C3%A7ons)_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Over the ten years to December 1979, US consumer prices doubled. A dollar put into US shares at the start, with every dividend reinvested, was worth about 13% less in buying power at the end.

How did shares do in the decades of high inflation? In the United States since 1871, three decades stand out for inflation: the 1910s, the 1940s and the 1970s. In those three, shares kept up with prices on average and earned nothing on top, against about 9% a year after inflation in the other decades. Next to that, each of the three was followed by one of the best decades in the record. That matters for anyone who uses a long-run real return of shares in a plan, because it shows that the long-run figure can hide ten years without any. The test covers ten-year spans of the US market and 16 other markets, using Robert Shiller's monthly US data from 1871 to December 2025 and the Jordà-Schularick-Taylor returns of 16 countries to 2020. What a single year of high inflation does to shares is covered in [stocks during inflation](/articles/stocks-during-inflation).

## Three Decades Stand Out for Inflation

A share should be safe from inflation over the long run, because the company behind it sells at the prices of the day. US shares have done that over the whole record: from 1871 to 2025 they returned about 7% a year after inflation. The question here is what happened in the decades when prices rose fastest.

Three decades had far more inflation than any other:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

prices, total = shiller["Consumer Price Index"], shiller["Real Total Return Price"]

# a decade runs from December of the year before it to December of its last year
rows = {}
for decade in range(1880, 2020, 10):
    start, end = f"{decade - 1}-12", f"{decade + 9}-12"
    rows[f"{decade}s"] = {
        "Inflation a year": (prices[end] / prices[start]) ** 0.1 - 1,
        "Return after inflation a year": (total[end] / total[start]) ** 0.1 - 1,
    }

decades = pd.DataFrame(rows).T
high = decades.loc[["1910s", "1940s", "1970s"]]
print(decades.round(3))
print("High-inflation decades:", round(high.iloc[:, 1].mean(), 3), "Other decades:", round(decades.drop(high.index).iloc[:, 1].mean(), 3))
```
{% endcapture %}
{% include ft-chart.html id="hid-decades" src="/assets/data/article-charts.json" label="US inflation and the return of US shares after inflation per decade, 1880s to 2010s" code=code_decades mcp="Using Robert Shiller's monthly US stock market data from 1871 to December 2025, what was the yearly rise in the consumer price index and the yearly real total return of US shares in every decade from the 1880s to the 2010s, measured from December to December?" %}

**In the 1910s, 1940s and 1970s US consumer prices rose by 5% to 7% a year, against 3% or less in every other full decade but one.** Each was a decade of war or of an oil shock. Prices nearly doubled in the 1910s, most of it after the United States entered the First World War in 1917. In the 1940s the rise came in two bursts: at the start of the Second World War, and again in 1946, when the wartime price controls were lifted. In the 1970s it came with the [Great Inflation](/articles/great-inflation-1970s), when the oil embargo of 1973 quadrupled the price of oil.

That one is the 1980s, at about 5% a year, and I come back to it later. The 2020s are not counted, because the data ends in December 2025, six years into that decade.

## Shares Kept Up With Prices and Earned Nothing More

The textbook expectation is that shares beat inflation in any long stretch, high inflation or not, since profits rise with prices. Over these three decades, that held only just:

{% capture code_path %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

total = shiller["Real Total Return Price"]

# the real total return through each decade, end of the year before it = 100
paths = {}
for decade in [1910, 1940, 1970]:
    start = pd.Period(f"{decade - 1}-12", "M")
    paths[f"{decade}s"] = [100 * total[start + 12 * year] / total[start] for year in range(11)]

print(pd.DataFrame(paths).round(1))

# a ten-year Treasury bought at par at Shiller's yield, sold a month later, after inflation
rate = shiller["Long Interest Rate"]
half = rate / 2
bond = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12
bond = (1 + ((1 + bond) / (1 + shiller["Consumer Price Index"].pct_change()) - 1).fillna(0)).cumprod()
for decade in [1910, 1940, 1970]:
    print(f"{decade}s bond a year:", round((bond[f"{decade + 9}-12"] / bond[f"{decade - 1}-12"]) ** 0.1 - 1, 3))
```
{% endcapture %}
{% include ft-chart.html id="hid-path" src="/assets/data/article-charts.json" label="Real total return of US shares through the 1910s, 1940s and 1970s, start of each decade = 100" code=code_path mcp="Using Robert Shiller's monthly US stock market data, show the real total return index of US shares at the end of every year from December 1909 to December 1919, December 1939 to December 1949 and December 1969 to December 1979, each set to 100 at its start." %}

**On average the three decades returned about 0% a year after inflation, against about 9% in the other full decades since the 1880s.** The 1910s and 1970s each ended in a loss of more than a tenth, and the 1940s with a gain of about 40%, much less than an ordinary decade would have brought. Only 8 of the 364 ways to pick three of the 14 decades give an average this low, so it is unlikely to be chance.

The worst moments came with the inflation itself. Shares lost about a third after inflation in 1917, the year prices rose by almost a fifth, and lost about half in the [crash of 1973 and 1974](/articles/stock-market-crash-1973-1974). In the 1940s they fell in the first years of the war and again in 1946, but rose strongly in between, while prices were held down by controls.

Government bonds offered no shelter either: a ten-year Treasury, rolled every month, lost between 1.5% and 3% a year after inflation in each of these decades, so the usual ordering of shares above bonds still held.

## Investors Paid Less for Every Dollar of Dividends

Why would shares earn nothing when companies can raise their prices? Franco Modigliani and Richard Cohn gave an answer in 1979, at the end of the third of these decades. In [Inflation, Rational Valuation and the Market](https://rpc.cfainstitute.org/research/financial-analysts-journal/1979/inflation-rational-valuation-and-the-market){:target="_blank"} they argued that investors made a mistake: they valued company profits against interest rates that were high only because of inflation, and they forgot that inflation shrinks the real value of what companies owe. "Rationally valued, the level of the S&P 500 at the end of 1977 should have been 200," they wrote. It stood at about 100.

If they were right, the damage in these decades should show up in the price investors paid, while the companies themselves kept up with prices. The return can be split into three parts: the dividends paid out, the growth of those dividends after inflation, and the change in what investors paid for each dollar of dividends:

{% capture code_split %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

price_to_dividend = shiller["Price"] / shiller["Dividend"]

# in logs, so that the three parts add up to the return after inflation
rows = {}
for decade in [1910, 1920, 1940, 1950, 1970, 1980]:
    start, end = f"{decade - 1}-12", f"{decade + 9}-12"
    total = np.log(shiller["Real Total Return Price"][end] / shiller["Real Total Return Price"][start]) / 10
    price = np.log(shiller["Real Price"][end] / shiller["Real Price"][start]) / 10
    rows[f"{decade}s"] = {
        "Dividends": total - price,
        "Dividend growth": np.log(shiller["Real Dividend"][end] / shiller["Real Dividend"][start]) / 10,
        "Valuation": np.log(price_to_dividend[end] / price_to_dividend[start]) / 10,
    }

print(pd.DataFrame(rows).T.round(4))
```
{% endcapture %}
{% include ft-chart.html id="hid-split" src="/assets/data/article-charts.json" label="US share returns after inflation split into dividends, real dividend growth and the change in valuation, 1910s to 1980s" code=code_split mcp="Using Robert Shiller's monthly US stock market data, split the real total return of US shares in the 1910s, 1920s, 1940s, 1950s, 1970s and 1980s into dividend income, growth of real dividends and the change in the price-to-dividend ratio, each a year, from December to December." %}

**In each of the three decades, the falling price of dividends took 3 to 4 percentage points a year off the return.** The dividends themselves brought in 4% to 6% a year, enough to offset most of that. In the 1940s and 1970s profits per share grew faster than prices, while the price-to-earnings ratio, what investors paid for a dollar of yearly profit, fell by about half. That is the pattern Modigliani and Cohn described.

In the 1910s dividends fell behind prices as well, by about 4% a year, so in that decade the companies paid their shareholders less in real terms, next to the lower valuation.

## The Decade After Was Among the Best

If the lower price was a mistake, it should have been corrected once inflation came down. It was, each time:

{% capture code_cape %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

cape = shiller["CAPE"].loc["1881-01":"2025-12"]
december = cape[cape.index.month == 12]

print(december.loc[["1909-12", "1919-12", "1929-12", "1939-12", "1949-12", "1959-12", "1969-12", "1979-12", "1989-12"]].round(1))
```
{% endcapture %}
{% include ft-chart.html id="hid-cape" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio of US shares, December of each year, 1881 to 2025" code=code_cape mcp="Using Robert Shiller's monthly US stock market data, show the cyclically adjusted price-to-earnings ratio (CAPE) of US shares in December of every year from 1881 to 2025. What was it in December 1909, 1919, 1929, 1939, 1949, 1959, 1969, 1979 and 1989?" %}

**The 1920s, 1950s and 1980s returned 12% to 17% a year after inflation, and the cyclically adjusted price-to-earnings ratio, price over ten years of average profits after inflation, rose by at least three quarters in each.** These are three of the four best decades in the record. The 1920s followed the sharp [depression of 1920 and 1921](/articles/depression-of-1920-1921), when prices fell back. The 1950s followed the end of the [post-war inflation](/articles/inflation-after-ww2), and the 1980s the [Volcker shock](/articles/volcker-shock-1979), when the Federal Reserve raised rates to break inflation.

Modigliani and Cohn's own claim got its test in the years after their paper. The S&P 500 first averaged more than 200 in a month in December 1985, eight years after the date they named, but by then consumer prices were about three quarters higher. In the prices of 1977, the index reached their 200 only in early 1994. They were right about the direction, and it took far longer than a correction of a mistake would suggest.

## Sixteen Countries Show the Same Shape

The United States is one market with three such decades. The Jordà-Schularick-Taylor database has the yearly returns of shares in 16 countries, and many of them went through worse inflation. Grouping every decade of every country by its inflation gives the same shape:

{% capture code_world %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

nominal = economics.get_long_run_asset_returns(asset_class="equity", real=False, accept_licence=True).astype(float)
real = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
inflation = (1 + nominal) / (1 + real) - 1

rows = []
for country in real.columns:
    for decade in range(1870, 2020, 10):
        returns = real[country].loc[str(decade) : str(decade + 9)]
        prices = inflation[country].loc[str(decade) : str(decade + 9)]
        if returns.notna().sum() < 10 or prices.notna().sum() < 10:
            continue
        later = real[country].loc[str(decade + 10) : str(decade + 19)]
        rows.append({
            "Inflation": (1 + prices).prod() ** 0.1 - 1,
            "In the decade": (1 + returns).prod() ** 0.1 - 1,
            "The next decade": (1 + later).prod() ** 0.1 - 1 if later.notna().sum() == 10 else None,
        })

decades = pd.DataFrame(rows)
decades = decades[decades["Inflation"] < 0.20]
groups = pd.cut(decades["Inflation"], [-1, 0, 0.03, 0.06, 1], labels=["Below 0%", "0% to 3%", "3% to 6%", "6% to 20%"], right=False)
print(decades.groupby(groups, observed=False)[["In the decade", "The next decade"]].median().round(3))
```
{% endcapture %}
{% include ft-chart.html id="hid-world" src="/assets/data/article-charts.json" label="Median real return of shares in a decade and in the next decade, decades of 16 countries grouped by inflation, 1870s to 2010s" code=code_world mcp="Using the Jorda-Schularick-Taylor long-run equity returns, nominal and real, for all 16 countries from 1870 to 2020, take inflation from the two and group every complete decade of every country by its yearly inflation: below 0, 0 to 3, 3 to 6 and 6 to 20 percent. What was the median real return of shares a year in those decades and in the decade after?" %}

**In a typical decade with inflation of 6% to 20% a year, shares in the 16 countries returned about 0% after inflation, against 5% to 6% in decades with less inflation.** Half of those decades ended with a loss. In the next decade, the typical return was about 10% a year, more than after any other group.

That looks like strong evidence, but the 49 decades are far from separate tests. Most of the high-inflation decades are the 1910s and the 1970s, when the same war and the same oil shocks hit every country at once. So the US pattern was no American quirk in those episodes, but the data says less about how a new episode would go.

## The 1980s Show Where the Rule Breaks

The first trap is to read the level of inflation as the whole story. Every full US decade, with its inflation and its return after inflation:

{% capture code_scatter %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

prices, total = shiller["Consumer Price Index"], shiller["Real Total Return Price"]

rows = {}
for decade in range(1880, 2020, 10):
    start, end = f"{decade - 1}-12", f"{decade + 9}-12"
    rows[f"{decade}s"] = {"Inflation": (prices[end] / prices[start]) ** 0.1 - 1, "Return after inflation": (total[end] / total[start]) ** 0.1 - 1}

decades = pd.DataFrame(rows).T
print(decades.round(3))
print("Average with the 1980s added:", round(decades.loc[["1910s", "1940s", "1970s", "1980s"], "Return after inflation"].mean(), 3))

# every ten-year window that starts in a month, by its inflation
windows = pd.DataFrame({"Inflation": (prices / prices.shift(120)) ** 0.1 - 1, "Return": (total / total.shift(120)) ** 0.1 - 1}).dropna()
windows = windows.loc["1881-01":]
high = windows[windows["Inflation"] >= 0.06]
print("Windows with inflation of 6% or more:", len(high), round(high["Return"].mean(), 3), "with a loss:", round((high["Return"] < 0).mean(), 2))
```
{% endcapture %}
{% include ft-chart.html id="hid-scatter" src="/assets/data/article-charts.json" label="Inflation and the return of US shares after inflation in every full decade, 1880s to 2010s" code=code_scatter mcp="Using Robert Shiller's monthly US stock market data, give the yearly rise in consumer prices and the yearly real total return of US shares for every decade from the 1880s to the 2010s. Which decades had inflation of 5 percent a year or more, and what did shares return after inflation in each?" %}

**The 1980s had about as much inflation as the 1940s, about 5% a year, and returned about 12% a year after inflation.** What set it apart was the direction of inflation, which started that decade at more than 12% and ended it below 5%, so investors paid more for profits year after year. Count the 1980s as a fourth high-inflation decade, and the average for the four rises from about 0% to about 3% a year, still far below an ordinary decade. In the 16 countries, about half of the decades with high but falling inflation were the 1980s as well, and without the 1980s the typical high-inflation decade lost money.

The second trap runs the other way. The worst decade of all, the 2000s, had ordinary inflation of about 2.5% a year and still lost about 3% a year after inflation, because it started from the highest valuations in the record during the dot-com boom.

The third trap is the calendar. Decades that start in a year ending in 0 are an arbitrary cut. As a sensitivity check, I took every ten-year window that starts in any month since 1881. In the windows with inflation of 6% a year or more, shares returned about 1% a year after inflation, and more than half of them ended with a loss. The result doesn't depend on where the decades start.

## What This Means for a Long-Run Return Assumption

The textbook claim holds: over the long run, US shares beat inflation by a wide margin, and over the 20 years that include each of these decades and the one after it, they still returned between 5% and 10% a year after inflation. What the three decades add is that the long-run figure can come with ten years of nothing, and that those ten years were the decades of high inflation. A bond did no better in any of them.

For a plan built on a real return of shares, such as a pension fund or an endowment that spends a fixed share of its assets, I would include a scenario in which inflation stays high for a decade and the valuation of shares falls by about half while profits keep up. That is how all three decades went, and dividends were what kept the return near zero. The series to watch is the direction of inflation more than its level, together with the price investors pay for profits: in this data, a decade that began with high inflation that then fell went better than one that began with low inflation and high valuations.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the consumer price index, prices, dividends, earnings, the real total return index and the cyclically adjusted price-to-earnings ratio. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly nominal and real total returns on shares of 16 countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** Shiller's index is the S&P 500 from 1957, with the S&P 90 and the index of the Cowles Commission before it. Prices are monthly averages of daily closes, dividends and earnings are per share and summed over twelve months. Before 1913 the price index is spliced to older series. The Jordà-Schularick-Taylor returns include dividends and are in local currency, deflated by each country's consumer prices.

**What I did to it:** a decade runs from December of the year before it to December of its last year, and returns and inflation are given a year. The split of the return into dividends, dividend growth and valuation is in logs, so that its parts add up, and the chart's note gives the totals in ordinary returns. The chance check compares the average of the three decades with every possible choice of three of the 14 full decades from the 1880s to the 2010s. The bond is a ten-year Treasury bought at par at Shiller's long interest rate and sold a month later. For the 16 countries, inflation follows from the nominal and real returns, a decade counts only when all ten years have data, and decades with inflation of 20% a year or more are left out as hyperinflations. I show medians.

**Limits:** three US decades are few, and the 1910s and 1970s are shared by most of the 16 countries, so the cases are not independent. A decade drops out of the 16 countries when a year is missing, often a war year in which a market was closed, so the worst decades of some countries are not in it. No costs or taxes, and taxes on gains that were only inflation would have made these decades worse. The 2020s are not included, because the data ends in December 2025.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data and the Jordà-Schularick-Taylor returns ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Franco Modigliani and Richard Cohn, [Inflation, Rational Valuation and the Market](https://rpc.cfainstitute.org/research/financial-analysts-journal/1979/inflation-rational-valuation-and-the-market){:target="_blank"} (Financial Analysts Journal, 1979). Eugene Fama and William Schwert, [Asset Returns and Inflation](https://ideas.repec.org/a/eee/jfinec/v5y1977i2p115-146.html){:target="_blank"} (Journal of Financial Economics, 1977). Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan M. Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019).

{% include ft-charts-script.html %}
