---
title: "Does Diversification Work in a Crash?"
seo_title: "Diversification in a Crash: Stock Market Correlations Tested"
date: 2026-12-17 15:00:00 +0100
last_modified_at: 2026-12-17
permalink: /articles/diversification-in-a-crash
excerpt: "In the S&P 500's worst fifth of months between 1991 and 2025 it lost 5.4% on average and five other stock markets lost 5.1%. Government bonds held their value in 15 of the 24 worst years for US shares since 1872."
description: "Diversification in a crash, tested: five stock markets fell 5.1% when the S&P 500 fell 5.4%, while bonds held up in 15 of the 24 worst years for US shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Harry Markowitz showed in 1952 that spreading money over assets lowers risk without lowering the expected return. I looked at how much of that is left in the months in which markets fall."
key_points:
  - "Between 1991 and 2025 a portfolio of six stock markets had a volatility of 14.8% a year against 18.2% for the average single market, which is 19% less risk."
  - "In the fifth of months with the lowest return on the S&P 500 it lost 5.4% on average and the other five markets lost 5.1%. The correlation between the six rose from 0.39 in the five years to December 1995 to 0.82 in the five years to May 2009, and was back at 0.46 in the five years to December 2025."
  - "US government bonds had a gain after inflation in 15 of the 24 calendar years since 1872 in which US shares lost more than 10%, but across sixteen countries bonds had a gain in 41% of such years, 82% since 1990 and 31% in 1950 to 1989, against 68% for housing."
cover:
  image: /assets/images/articles/diversification-in-a-crash/cover.jpg
  alt: "Oil painting from the 1560s of a young woman in a red dress holding a large wicker basket piled high with white eggs, with a hen looking on from the right against a dark background."
  credit: "Girl with a Basket of Eggs, follower of Joachim Beuckelaer, 1560s, public domain (National Museum in Warsaw, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Joachim_Beuckelaer_-_Girl_with_a_basket_of_eggs_-_M.Ob.1707_-_National_Museum_in_Warsaw.jpg"
  position: "50% 22%"
  creator: "Follower of Joachim Beuckelaer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In October 2008 the S&P 500 lost 16.9%. The FTSE 100, the DAX, the CAC 40, the Nikkei 225 and the Hang Seng lost between 10.7% and 23.8% in the same month. Over all months from 1991 to 2025 the average correlation between the six indices was 0.61.

Does diversification work in a crash? Over all months it did what theory says: the six markets together carried 19% less risk than one. In a crash it depends on what you spread the money over. Across regions, by owning several stock markets, little of the benefit was left. In the fifth of months with the lowest return on the S&P 500, that index lost 5.4% on average and the other five lost 5.1%. Across asset classes, by owning bonds next to shares, it did better in the United States: government bonds had a gain in 15 of the 24 worst calendar years for US shares. In sixteen countries since 1870 the answer depended on the period, with bonds protecting only since 1990 and housing holding up best. Over periods of five years a spread over many countries did lower the loss as well.

This matters because risk models and strategic allocations are built on one correlation per pair of assets, measured over all months, while the losses come in a small number of them. The test is about whole stock markets in the months in which US shares fell, so it says nothing about the other well-known kind of diversification, owning many companies instead of a few. I use the month-end closes of six stock indices from 1991 to 2025, Robert Shiller's US stock market data from 1871 to 2025 and the yearly returns of sixteen countries in the Jordà-Schularick-Taylor Macrohistory Database from 1870 to 2020.

## Six Markets Together Carried 19% Less Risk Than One

The idea comes from Harry Markowitz, whose article Portfolio Selection appeared in the Journal of Finance in March 1952.[^markowitz] The risk of a portfolio, measured as the variance of its return, depends on the variance of each holding and on how the holdings move together. As long as they do not move in step, the portfolio is less risky than the average of its parts, and nothing has to be given up in expected return for it. The argument says nothing about what the holdings are, so theory expects a spread over stock markets in several regions to lower risk, just as it expects a spread over asset classes such as shares and bonds. The question here is how much of either is left in the months in which markets fall. The volatility of each of the six markets and of a portfolio with one sixth in each, and in the second tab the deepest fall from an earlier high:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

markets = {
    "^GSPC": "United States", "^FTSE": "United Kingdom", "^GDAXI": "Germany",
    "^FCHI": "France", "^N225": "Japan", "^HSI": "Hong Kong",
}

# one index at a time, so that each keeps its own trading calendar
closes = {}
for ticker, market in markets.items():
    index_toolkit = Toolkit([ticker], start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data()["Close"].dropna().astype(float)
    close.index = close.index.astype(str).str[:7]
    closes[market] = close.groupby(level=0).last()

# monthly returns from January 1991 to December 2025, and a portfolio with one sixth in each market
returns = pd.DataFrame(closes).loc["1990-12":"2025-12"].pct_change().dropna()
together = returns.mean(axis=1)

volatility = returns.std() * np.sqrt(12)
volatility_together = together.std() * np.sqrt(12)
less_risk = 1 - volatility_together / volatility.mean()

# the deepest fall from an earlier high at a month-end
levels = (1 + returns).cumprod()
level_together = (1 + together).cumprod()
deepest_fall = (levels / levels.cummax() - 1).min()
deepest_fall_together = (level_together / level_together.cummax() - 1).min()
```
{% endcapture %}
{% include ft-chart.html id="dv-risk" src="/assets/data/article-charts.json" label="Volatility and deepest fall of six stock markets and of a portfolio with one sixth in each, 1991 to 2025" code=code_risk mcp="With Yahoo Finance as the source and monthly periods, what were the closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng indices (^GSPC, ^FTSE, ^GDAXI, ^FCHI, ^N225, ^HSI) from December 1990 to December 2025, and what was the volatility per year of the monthly returns of each?" %}

**The six markets together had a volatility of 14.8% a year, against 18.2% for the average single market, which is 19% less risk.** Only the United Kingdom, at 13.4%, and the United States, at 14.6%, were calmer alone than the six were together.

The second tab shows less of a gain. The average market stood 60.0% below an earlier high at its lowest month-end, and the portfolio 54.2%, in March 2003. Spreading the money took a fifth off the ordinary ups and downs and a tenth off the worst fall.

## The Correlation Rose From 0.39 to 0.82 and Fell Back to 0.46

How much risk disappears depends on the correlation between the holdings, which changed quite a lot over these years. The average correlation over the fifteen pairs of markets in the 60 months to each month, with the falls of October 2008 and March 2020 marked, and in the second tab the S&P 500 against Europe, Japan and Hong Kong:

{% capture code_correlation %}
```python
# pip install financetoolkit
from itertools import combinations

import numpy as np
import pandas as pd

from financetoolkit import Toolkit

markets = {
    "^GSPC": "United States", "^FTSE": "United Kingdom", "^GDAXI": "Germany",
    "^FCHI": "France", "^N225": "Japan", "^HSI": "Hong Kong",
}

closes = {}
for ticker, market in markets.items():
    index_toolkit = Toolkit([ticker], start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data()["Close"].dropna().astype(float)
    close.index = close.index.astype(str).str[:7]
    closes[market] = close.groupby(level=0).last()

returns = pd.DataFrame(closes).loc["1990-12":"2025-12"].pct_change().dropna()
pairs = list(combinations(returns.columns, 2))

# the correlation over the 60 months to each month
rolling = {}
for position in range(59, len(returns)):
    matrix = returns.iloc[position - 59 : position + 1].corr()
    rolling[returns.index[position]] = {
        "All pairs": np.mean([matrix.loc[a, b] for a, b in pairs]),
        "Europe": matrix.loc["United States", ["United Kingdom", "Germany", "France"]].mean(),
        "Japan": matrix.loc["United States", "Japan"],
        "Hong Kong": matrix.loc["United States", "Hong Kong"],
    }
rolling = pd.DataFrame(rolling).T

# what is left of the risk of one market in a portfolio of six with equal risk and one correlation
risk_left = {correlation: (1 / 6 + 5 / 6 * correlation) ** 0.5 for correlation in (0.39, 0.82, 0.46)}

# the six years from January 2020, with the fall of March 2020 in them
matrix = returns.loc["2020-01":].corr()
since_2020 = np.mean([matrix.loc[a, b] for a, b in pairs])
```
{% endcapture %}
{% include ft-chart.html id="dv-correlation" src="/assets/data/article-charts.json" label="Average correlation of the monthly returns of six stock markets over the 60 months to each month, 1995 to 2025" code=code_correlation mcp="With Yahoo Finance as the source and monthly periods, what were the closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng indices (^GSPC, ^FTSE, ^GDAXI, ^FCHI, ^N225, ^HSI) from December 1990 to December 2025, and what was the average correlation between their monthly returns from January 1991 to December 1995, from June 2004 to May 2009 and from January 2021 to December 2025?" %}

**The average correlation was 0.39 in the five years to December 1995 and 0.82 in the five years to May 2009.** For six markets with the same volatility, a correlation of 0.39 takes 30% off the risk of a single market and a correlation of 0.82 takes 8% off. By the measure Markowitz used, three quarters of the benefit was gone in the five years that included the falls of 2008.

The correlation came down after that, to 0.60 in the five years to December 2024 and 0.46 in the five years to December 2025, the lowest since September 1997. Most of the benefit was back at that level, with 26% off the risk of a single market. Part of the last drop has a simple cause, because the five years to December 2025 no longer include March 2020, when all six markets fell by about 10% or more. With 2020 included the correlation is 0.57.

The second tab shows which markets moved closer together. The S&P 500 and the three European indices went from 0.44 to 0.89, and Japan, which moved on its own in the 1990s, joined them. Hong Kong moved furthest away again, to 0.18 at the end of 2025.

## In the Worst Fifth of Months the Other Markets Fell 5.1%

A correlation over 60 months mixes the good and the bad ones, and an investor needs the spread in the bad ones. So I sorted the 420 months by the return of the S&P 500 and put them into five groups of equal size. The average return of the S&P 500 and of the other five markets in each group, and in the second tab how many of the five ended the month lower:

{% capture code_months %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

markets = {
    "^GSPC": "United States", "^FTSE": "United Kingdom", "^GDAXI": "Germany",
    "^FCHI": "France", "^N225": "Japan", "^HSI": "Hong Kong",
}

closes = {}
for ticker, market in markets.items():
    index_toolkit = Toolkit([ticker], start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data()["Close"].dropna().astype(float)
    close.index = close.index.astype(str).str[:7]
    closes[market] = close.groupby(level=0).last()

returns = pd.DataFrame(closes).loc["1990-12":"2025-12"].pct_change().dropna()
us = returns["United States"]
others = returns.drop(columns="United States")

# the months in five groups of equal size, from the lowest return of the S&P 500 to the highest
fifth = pd.qcut(us, 5, labels=False) + 1
by_fifth = pd.DataFrame({
    "S&P 500": us.groupby(fifth).mean(),
    "Other five markets": others.mean(axis=1).groupby(fifth).mean(),
    "Share that fell": (others < 0).mean(axis=1).groupby(fifth).mean(),
    "All five fell": (others < 0).all(axis=1).groupby(fifth).mean(),
})

# how far the other five moved for every 1% of the S&P 500, in its falling and in its rising months
slope_falling = np.polyfit(us[us < 0], others.mean(axis=1)[us < 0], 1)[0]
slope_rising = np.polyfit(us[us >= 0], others.mean(axis=1)[us >= 0], 1)[0]

# the worst tenth of months: the S&P 500 alone and the six together
worst_tenth = us <= us.quantile(0.1)
alone, spread = us[worst_tenth].mean(), returns[worst_tenth].mean(axis=1).mean()

# the twelve worst months of the S&P 500 between 2021 and 2025, and the other five markets in them
recent_worst = us.loc["2021-01":].nsmallest(12)
recent_others = others.mean(axis=1)[recent_worst.index].mean()
```
{% endcapture %}
{% include ft-chart.html id="dv-months" src="/assets/data/article-charts.json" label="Average monthly return of the S&P 500 and of five other stock markets, by fifth of the S&P 500's months, 1991 to 2025" code=code_months mcp="What were the month-end closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng indices (^GSPC, ^FTSE, ^GDAXI, ^FCHI, ^N225, ^HSI) in September and October 2008, and how much did each index lose in October 2008?" %}

**In the worst fifth of months the S&P 500 lost 5.4% on average and the other five markets lost 5.1%.** In the best fifth it gained 6.2% and the others 4.6%.

The other markets also followed the S&P 500 down more closely than up. In the 148 months in which it fell, the other five moved 0.95% for every 1% of the S&P 500, which is almost one for one. In the 272 months in which it rose, they moved 0.66%. That gap is too large to be chance.

The second tab shows how often the other markets fell. In the worst fifth, 86% of the monthly returns of the other five markets were negative, and in 50 of those 84 months all five fell together. For an investor in the United States the result in the worst tenth of months was a loss of 7.6% with the S&P 500 alone and 7.3% with the six markets together.

The last five years were milder. In the twelve worst months for the S&P 500 between 2021 and 2025 it lost 5.6% on average and the other five markets 2.6%, so a spread over regions did help there. Twelve months are few, however, and none of them was a fall like the one of October 2008.

## Bonds Had a Gain in 15 of the 24 Worst Years for Shares

Markowitz's argument was about holdings that do not move in step, and by 2009 another stock market hardly qualified. A different asset class is a better candidate. A government bond is the obvious one, and for the United States it can be followed for a century and a half. The return after inflation of US shares and of a ten-year government bond, in every calendar year from 1872 to 2025 in which shares lost more than 10%:

{% capture code_bonds %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["Real Total Return Price", "Long Interest Rate", "Consumer Price Index"]].astype(float)
shiller.index = shiller.index.astype(str)

# a ten-year bond bought at par a month earlier: one month of coupon and the new price at the new rate
rate, rate_before = shiller["Long Interest Rate"], shiller["Long Interest Rate"].shift(1)
bond_month = rate_before / rate + rate_before / 12 + (1 - rate_before / rate) * (1 + rate / 12) ** -119
bond_level = bond_month.fillna(1).cumprod()

# calendar years, December to December, after consumer prices
december = shiller.index.str.endswith("-12")
years = pd.DataFrame({
    "Shares": shiller["Real Total Return Price"][december].pct_change(),
    "Bonds": (bond_level / shiller["Consumer Price Index"])[december].pct_change(),
    "Bonds before inflation": bond_level[december].pct_change(),
    "Shares before inflation": (shiller["Real Total Return Price"] * shiller["Consumer Price Index"])[december].pct_change(),
    "Inflation": shiller["Consumer Price Index"][december].pct_change(),
}).dropna()
years.index = years.index.str[:4]

worst_years = years[years["Shares"] < -0.10]
bonds_with_a_gain = (worst_years["Bonds"] > 0).sum()
both_lost_a_tenth = worst_years[worst_years["Bonds"] < -0.10]

# the same count before inflation
worst_years_before_inflation = years[years["Shares before inflation"] < -0.10]
gains_before_inflation = (worst_years_before_inflation["Bonds before inflation"] > 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="dv-bonds" src="/assets/data/article-charts.json" label="Return after inflation of US shares and of a ten-year US government bond in the 24 calendar years between 1872 and 2025 in which shares lost more than a tenth" code=code_bonds mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite index, the long interest rate and the consumer price index in December 2007, December 2008, December 2021 and December 2022, and how much did shares lose after inflation in 2008 and in 2022?" %}

**Shares lost more than 10% after inflation in 24 of the 154 calendar years, and in 15 of them the bond had a gain.** On average shares lost 20.3% in those years and the bond returned 0.0%. In 2008 shares lost 39.3% and the bond gained 19.3%. That is the difference between the two kinds of diversification: another stock market is another share price that mostly fell with the others, while a bond was a different asset that, in the United States, often did not.

In five of the 24 years both lost more than 10%: 1917, 1941, 1946, 1969 and 2022, the last with a loss of 20.1% on shares and 20.2% on the bond. Consumer prices rose between 6.2% and 18.1% in each of those years. My reading is that a bond protects against a fall in shares that comes with falling interest rates, and does nothing against one that comes with inflation. The data shows the inflation in those five years, but it can't show the cause.

## Bonds Protected Against Falls in Shares Only Since 1990

The US result is one country and one bond series. The Jordà-Schularick-Taylor database has the yearly return after inflation of shares, long-term government bonds, short-term bills and housing for sixteen countries from 1870 to 2020, which allows the same question across asset classes and in several countries. The share of the years in which a country's shares lost more than 10% in which another stock market, its bonds, its bills and its housing had a gain, per period, and in the second tab the average correlation of each with the country's shares:

{% capture code_classes %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation of four asset classes in sixteen countries (CC BY-NC-SA 4.0, non-commercial use)
returns = {}
for asset in ["equity", "bonds", "bills", "housing"]:
    frame = economics.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True).astype(float)
    frame.index = frame.index.astype(str)
    returns[asset] = frame

equity = returns["equity"]
fell = equity < -0.10

eras = [("1870", "1913"), ("1914", "1949"), ("1950", "1989"), ("1990", "2020"), ("1870", "2020")]
gain, correlation = {}, {}
for start, end in eras:
    block = fell.loc[start:end]
    row, corr_row = {}, {}

    # another stock market: the share of the other markets without a loss in the years a country's shares fell
    shares = []
    for country in equity.columns:
        for year in equity.loc[start:end].index[block[country]]:
            others = equity.loc[year].drop(country).dropna()
            shares.append((others >= 0).mean())
    row["Another stock market"] = np.mean(shares)
    pairs = equity.loc[start:end].corr(min_periods=15).values[np.triu_indices(equity.shape[1], 1)]
    corr_row["Another stock market"] = np.nanmean(pairs)

    # bonds, bills and housing of the country whose shares fell
    for name, asset in [("Bonds", "bonds"), ("Bills", "bills"), ("Housing", "housing")]:
        other = returns[asset].loc[start:end]
        seen = block & other.notna()
        row[name] = ((other > 0) & seen).sum().sum() / seen.sum().sum()
        corr_row[name] = np.nanmean([equity.loc[start:end, c].corr(other[c]) for c in equity.columns])

    gain[f"{start} to {end}"], correlation[f"{start} to {end}"] = row, corr_row

gain = pd.DataFrame(gain).T
correlation = pd.DataFrame(correlation).T
```
{% endcapture %}
{% include ft-chart.html id="dv-classes" src="/assets/data/article-charts.json" label="Share of the years in which a country's shares lost more than 10% in which another stock market, bonds, bills and housing had a gain, and their correlation with shares, in sixteen countries, per period from 1870 to 2020" code=code_classes mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity, bonds, bills and housing of the United States, the United Kingdom and Germany in 1974 and 2008, and which of them had a gain in each year?" %}

**Across the sixteen countries bonds had a gain in 41% of the years in which a country's shares lost more than 10%, bills in 45% and housing in 68%.** Another stock market had a gain in 39% of them. Over the whole period a bond was therefore hardly a better partner for shares than a second stock market, and a house was a much better one.

The averages hide a change of period. Between 1914 and 1949 bonds had a gain in 24% of the falls in shares, and between 1950 and 1989 in 31%, against 82% between 1990 and 2020. Before 1914 another stock market had a gain in 67% of the falls, against 25% for bonds, and since 1990 it has had one in only 17%. The correlation of bonds with a country's shares was 0.39 between 1950 and 1989 and 0.04 since 1990, while that between stock markets rose from 0.31 to 0.71. Housing had a gain in 80% of the falls between 1950 and 1989, but its returns are built from house price indices and rents, which move more slowly than a traded price, so its falls are probably understated.

The US count in the first chart also depends on the series used. In the Shiller data bonds had a gain in 15 of the 24 years, and in the database's returns in 11 of 25. The two series do move together: the correlation of their yearly returns after inflation is 0.83, and the average return is 3.1% a year on Shiller's and 2.8% on the database's. Since 1950 they are close (a correlation of 0.94), before it they are not (0.68), and four of the six years that make the difference below fall before 1950. In the 21 years that both count it is 13 of 21 on Shiller's series and 9 of 21 on the database's, with 1907, 1920 and 1981 among the years that differ, and a bond return close to zero can flip from a gain to a loss between them. The data can't say which one is closer to what an investor earned, so the result for one country is better read as a range.

## Thirty-Five Years of Monthly Returns Overstate the Failure

The first trap is the sorting itself. A group of months picked by its outcome has a different correlation from the whole sample for purely statistical reasons, which Kristin Forbes and Roberto Rigobon worked out in No Contagion, Only Interdependence (2002).[^forbes] The six markets show it: over all 420 months the average correlation is 0.61, and within the worst tenth of months for the S&P 500 it is 0.53. A fair comparison is one tail against the other, as François Longin and Bruno Solnik did in Extreme Correlation of International Equity Markets (2001).[^longin] Within the best tenth of months the correlation is 0.29, so the markets moved together more closely in falls than in rallies, which is what their paper found as well.

The second trap is the period. The six indices start in 1991, so as a sensitivity check I ran the same question on yearly returns after inflation for sixteen countries from 1870. The share of the fifteen other markets with a loss in the years in which US shares lost more than 10%, next to all other years, and in the second tab the worst five years in a row of every market:

{% capture code_long %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly total returns on equity after inflation of sixteen countries (CC BY-NC-SA 4.0, non-commercial use)
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
equity.index = equity.index.astype(str)

us = equity["United States"]
others = equity.drop(columns="United States")
us_fell = us < -0.10

# the share of the other markets with a loss, in the years of a US fall and in all other years
eras = {}
for start, end in [("1870", "1913"), ("1914", "1949"), ("1950", "1989"), ("1990", "2020")]:
    block, fell = others.loc[start:end], us_fell.loc[start:end]
    rest = (~us_fell & us.notna()).loc[start:end]
    eras[f"{start} to {end}"] = {
        "Years of a US fall": (block[fell] < 0).sum().sum() / block[fell].notna().sum().sum(),
        "All other years": (block[rest] < 0).sum().sum() / block[rest].notna().sum().sum(),
        "Number of years": fell.sum(),
    }
eras = pd.DataFrame(eras).T

# the worst five calendar years in a row of each market and of the sixteen together
together = equity.mean(axis=1)
five_years = np.exp(np.log1p(equity).rolling(5, min_periods=5).sum()) - 1
worst_five_years = five_years.min().sort_values()
worst_five_years_together = (np.exp(np.log1p(together).rolling(5).sum()) - 1).min()
```
{% endcapture %}
{% include ft-chart.html id="dv-long" src="/assets/data/article-charts.json" label="Share of fifteen stock markets with a loss in the years of a US fall, per period, and the worst five years of sixteen markets and of the sixteen together, 1870 to 2020" code=code_long mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity of each of the sixteen countries in 2001, 2002 and 2008, and how many countries had a loss in each of those years?" %}

**Between 1870 and 1913, 23% of the other markets had a loss in a year in which US shares lost more than 10%, against 21% in any other year.** Between 1990 and 2020 it was 98% against 27%. Markets falling together is mostly something of the last decades of the data. However, the last period has only three such years (2001, 2002 and 2008), so the 98% rests on very little.

The third trap is the horizon. A month or a year measures a panic, and a pension or an endowment lives with the result after five years or more. Clifford Asness, Roni Israelov and John Liew made this point in International Diversification Works (Eventually) (2011), and the sixteen countries bear it out.[^asness] The worst five years in a row cost the average country 72.5% after inflation and the United States 48.4%. The sixteen together lost 41.8% in their worst five years, to 1921, which is less than any single one of them.

## What This Means for a Risk Model

Markowitz's result holds in this data. Six markets together carried 19% less risk than one, and over five years a spread over sixteen countries had a better worst case than any of them alone. Across asset classes the benefit was real but not constant: bonds protected against falls in shares in the years since 1990 and not in the 120 years before it, and housing did so in most periods. Using one correlation per pair of assets is harder to defend. Between stock markets that correlation more than doubled between the early 1990s and 2009 and then fell back, and the other five markets moved 0.95% for every 1% the S&P 500 fell against 0.66% for every 1% it rose.

For a risk model this means that diversification between stock markets, the regional kind, should be measured where the losses are. A value at risk or a stress test built on a full-sample correlation counts on a benefit that was largely absent in the worst months, and [the worst days were already worse than volatility implied](/articles/risk-exposure-major-indices) for each index alone. The series to watch is the correlation in falling months next to the one in rising months. For bonds it is the rate of inflation in the years in which shares fall, because that separated the 15 years in which the bond helped from the five in which it lost more than 10% as well.

The monthly test covers 35 years and six large markets in their own currencies, and the long test has one observation a year. A period in which stock markets fall separately again, as they did before 1914, would bring the benefit back in the short run too. The lower correlation of the five years to December 2025 points that way, but it has not been tested by a fall like the one of 2008.

[^markowitz]: [Harry Markowitz, Portfolio Selection, Journal of Finance (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"}
[^forbes]: [Kristin Forbes and Roberto Rigobon, No Contagion, Only Interdependence, Journal of Finance (2002)](https://doi.org/10.1111/0022-1082.00494){:target="_blank"}
[^longin]: [François Longin and Bruno Solnik, Extreme Correlation of International Equity Markets, Journal of Finance (2001)](https://doi.org/10.1111/0022-1082.00340){:target="_blank"}
[^asness]: [Clifford Asness, Roni Israelov and John Liew, International Diversification Works (Eventually), Financial Analysts Journal (2011)](https://www.aqr.com/Insights/Research/Journal-Article/International-Diversification-Works-Eventually){:target="_blank"}

### Data and method

**Source:** month-end closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng from December 1990 to December 2025, from the index providers via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity after inflation for sixteen countries, 1870 to 2020 (the last year in the database), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the indices are price indices in their own currency, except for the DAX, which reinvests dividends. Shiller's prices are the average of the daily closes in each month, and his long-term interest rate is the yield on ten-year US government bonds, a yearly series before 1953. The Macrohistory returns include dividends (shares), coupons (bonds) and rents (housing) and are deflated with each country's consumer prices.

**What I did to it:** I took the last close of each month and calculated monthly returns from January 1991, 420 in total. The portfolio of six holds one sixth in each market and is rebalanced every month. Correlations are plain correlations of monthly returns, averaged over the fifteen pairs. The fifths and tenths are groups of equal size by the return of the S&P 500. The bond return is calculated from Shiller's interest rate as a ten-year bond bought at par, held for a month and sold at the new rate, and a calendar year runs from December to December. For the sixteen countries the return of all together is the average of the countries with data in that year, and five years in a row are compounded. A fall in shares is a country-year with a return after inflation below -10%, and the asset classes are compared in the same country and year.

**Limits:** returns in a market's own currency are what a fully hedged investor would get, apart from the cost of hedging. An unhedged investor also carries the exchange rate. Dividends are missing from five of the six indices, which matters little for correlations and more for the deepest fall. The bond return is an approximation of a bond index. The average over sixteen countries assumes that exchange rates followed inflation, and six countries have no equity returns for part of the years before 1900. Housing returns are built from price indices and rents and move more slowly than traded assets, and the bond series of Shiller and of the database give a different count for the United States. No costs or taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Harry Markowitz, [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"} (Journal of Finance, 1952). François Longin and Bruno Solnik, [Extreme Correlation of International Equity Markets](https://doi.org/10.1111/0022-1082.00340){:target="_blank"} (Journal of Finance, 2001), on correlation in falling and rising markets. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), for the long-run returns used here.

{% include ft-charts-script.html %}
