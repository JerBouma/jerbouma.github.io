---
title: "Does Diversification Work in a Crash?"
seo_title: "Diversification in a Crash: Stock Market Correlations Tested"
date: 2026-12-17 15:00:00 +0100
last_modified_at: 2026-12-23
permalink: /articles/diversification-in-a-crash
excerpt: "In the worst months for the S&P 500, five other stock markets fell almost as far. A government bond did better: in most of the years since 1872 in which US shares fell hard, it still made money."
description: "Does diversification work in a crash? Five other stock markets fell almost as far as the S&P 500 in its worst months, while government bonds and housing held up better, tested on monthly and long-run data."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Harry Markowitz showed in 1952 that spreading money over assets lowers risk without lowering the expected return. I looked at how much of that is left in the months in which markets fall."
key_points:
  - "Six stock markets together were about a fifth calmer than the average single market, but in the worst months for the S&P 500 the other five fell almost as far as it did."
  - "The six markets moved much closer together around 2009 and have drifted apart since, which brought part of the benefit back."
  - "In most of the years since 1872 in which US shares fell hard, a US government bond still made money. Across sixteen countries that held only since 1990, and housing held up best."
cover:
  image: /assets/images/articles/diversification-in-a-crash/cover.jpg
  alt: "Oil painting from the 1560s of a young woman in a red dress holding a large wicker basket piled high with white eggs, with a hen looking on from the right against a dark background."
  credit: "Girl with a Basket of Eggs, follower of Joachim Beuckelaer, 1560s, public domain (National Museum in Warsaw, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Joachim_Beuckelaer_-_Girl_with_a_basket_of_eggs_-_M.Ob.1707_-_National_Museum_in_Warsaw.jpg"
  position: "50% 22%"
  creator: "Follower of Joachim Beuckelaer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In October 2008 almost every stock market in the world fell at once. The S&P 500 lost 17% in that single month, and the five other large markets I follow here, in Britain, Germany, France, Japan and Hong Kong, lost between 11% and 24%.

Does spreading money over several markets protect you in a crash like that? It depends on what you spread it over. Several stock markets helped much less than theory promises: in the worst months for the S&P 500 the other five fell almost as far. Government bonds did better, at least in the United States and in recent decades, and housing held up best of all. Over five years or more, other research finds that a spread over many countries did help.

This matters because risk models and long-term investment plans use one number for how closely each pair of assets moves together, called the correlation. It is measured over all months, while the losses come in a small number of them. The test is about whole stock markets, so it says nothing about the other kind of diversification, owning many companies instead of a few. I use month-end prices of six stock indices from 1991 to 2025, Robert Shiller's US stock market data from 1871 and the yearly returns of sixteen countries in the Jordà-Schularick-Taylor Macrohistory Database from 1870 to 2020.

## Six Markets Together Were Calmer Than the Average One

The idea comes from Harry Markowitz, who showed in 1952 that holdings which do not move in step make a portfolio less risky than its parts.[^markowitz] Nothing has to be given up in expected return for it. The argument says nothing about what the holdings are, so it should work for stock markets in different regions as well as for shares and bonds. First, I looked at how much calmer a portfolio of all six markets was than each market on its own:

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
# the average of the six single markets, shown next to the portfolio
average_volatility, average_fall = volatility.mean(), deepest_fall.mean()
```
{% endcapture %}
{% include ft-chart.html id="dv-risk" src="/assets/data/article-charts.json" label="Volatility and deepest fall of six stock markets, their average and a portfolio with one sixth in each, 1991 to 2025" code=code_risk mcp="With Yahoo Finance as the source and monthly periods, what were the closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng indices (^GSPC, ^FTSE, ^GDAXI, ^FCHI, ^N225, ^HSI) from December 1990 to December 2025, and what was the volatility per year of the monthly returns of each?" %}

**Spreading the money over all six took about a fifth off the ordinary ups and downs.** Only Britain and the United States were calmer on their own. The portfolio's worst fall from an earlier high was only a tenth smaller than that of the average market, so the benefit shrank where it mattered most.

## The Markets Moved Together Most Around 2009

How much risk disappears depends on how closely the markets move together, which is measured by their correlation. A correlation of 1 means they move in step and 0 means they move independently of each other. It changed a lot over these years:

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
        "Average of the fifteen pairs": np.mean([matrix.loc[a, b] for a, b in pairs]),
    }
rolling = pd.DataFrame(rolling).T

# what is left of the risk of one market in a portfolio of six with equal risk and one correlation
risk_left = {correlation: (1 / 6 + 5 / 6 * correlation) ** 0.5 for correlation in (0.39, 0.82, 0.46)}

# the six years from January 2020, with the fall of March 2020 in them
matrix = returns.loc["2020-01":].corr()
since_2020 = np.mean([matrix.loc[a, b] for a, b in pairs])
```
{% endcapture %}
{% include ft-chart.html id="dv-correlation" src="/assets/data/article-charts.json" label="Average correlation of the monthly returns of the fifteen pairs of six stock markets over the 60 months to each month, 1995 to 2025" code=code_correlation mcp="With Yahoo Finance as the source and monthly periods, what were the closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng indices (^GSPC, ^FTSE, ^GDAXI, ^FCHI, ^N225, ^HSI) from December 1990 to December 2025, and what was the average correlation between their monthly returns from January 1991 to December 1995, from June 2004 to May 2009 and from January 2021 to December 2025?" %}

**The six markets moved much closer together around 2009 and have drifted apart since.** Measured over the five years before each date, the average correlation was about 0.4 in 1995, 0.8 in 2009 and 0.5 at the end of 2025. At 0.8 nearly all of the benefit of spreading was gone, and at 0.5 most of it was back.

Part of the recent fall has a simple cause: the five years before December 2025 no longer include March 2020, when all six markets fell sharply together.

## In the Worst Months the Other Markets Fell Almost as Far

A correlation over five years mixes good and bad months, and an investor needs to know what happens in the bad ones. So I ranked the 420 months by how the S&P 500 did, put them into five groups of equal size and looked at what the other five markets did in each group:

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

**In the worst fifth of months the S&P 500 lost 5.4% on average and the other five markets lost 5.1%.** In the best fifth it gained 6.2% and the others 4.6%, so the other markets followed it down more closely than up. When the S&P 500 fell they moved almost one for one with it, and when it rose they moved only about two thirds as much. That difference is real and not chance.

In the worst fifth of months the other markets fell more than eight times in ten, and in 50 of the 84 months in that group all five fell together. The last five years were milder: in the twelve worst months for the S&P 500 since 2021 it lost 5.6% on average and the other five markets 2.6%, so a spread over regions did help there. Twelve months are few, though, and none of them was as bad as October 2008.

## In Most Bad Years for Shares, a Bond Still Made Money

Markowitz's argument was about holdings that do not move in step, and by 2009 another stock market hardly qualified. A different kind of asset is a better candidate. A government bond is the obvious one, and for the United States it can be followed for a century and a half. So I picked every year since 1872 in which US shares lost more than a tenth of their value after inflation, 24 in all, and looked at what a ten-year government bond did in the same year:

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

**In 15 of those 24 years the bond still made money after inflation.** In 2008, when shares lost close to 40%, it gained almost 20%. That is the difference between spreading over stock markets and spreading over kinds of assets. Another stock market is just more shares, which mostly fell along with the rest, while a bond is a different kind of asset that, in the United States, often did not fall.

In the other nine years the bond lost money, and in five of them it lost more than 10%, as shares did: 1917, 1941, 1946, 1969 and 2022. Prices rose fast in each of those five years. My reading is that a bond protects against a fall in shares that comes with falling interest rates, and does nothing against one that comes with inflation. The data shows the inflation, but it cannot show the cause.

## Bonds Protected Against Falls in Shares Only Since 1990

The US result rests on one country and one bond series. The Jordà-Schularick-Taylor database has the yearly returns after inflation of shares, bonds, short-term bills and housing for sixteen countries from 1870 to 2020, so I could check how often other assets made money across sixteen countries, in every year in which a country's shares lost more than 10%:

{% capture code_classes %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation of four asset classes in sixteen countries (CC BY-NC-SA 4.0, non-commercial use)
returns = {}
for asset in ["equity", "bonds", "housing"]:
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

    # bonds and housing of the country whose shares fell
    for name, asset in [("Bonds", "bonds"), ("Housing", "housing")]:
        other = returns[asset].loc[start:end]
        seen = block & other.notna()
        row[name] = ((other > 0) & seen).sum().sum() / seen.sum().sum()
        corr_row[name] = np.nanmean([equity.loc[start:end, c].corr(other[c]) for c in equity.columns])

    gain[f"{start} to {end}"], correlation[f"{start} to {end}"] = row, corr_row

gain = pd.DataFrame(gain).T
correlation = pd.DataFrame(correlation).T
```
{% endcapture %}
{% include ft-chart.html id="dv-classes" src="/assets/data/article-charts.json" label="Share of the years in which a country's shares lost more than 10% in which another stock market, bonds or housing had a gain, and their correlation with shares, in sixteen countries, per period from 1870 to 2020" code=code_classes mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity, bonds and housing of the United States, the United Kingdom and Germany in 1974 and 2008, and which of them had a gain in each year?" %}

**Over the whole period a bond was hardly a better partner for shares than a second stock market, and a house was a much better one.** In the years in which a country's shares fell hard, bonds made money in about four of ten cases, another stock market in about the same share, and housing in about two of three.

The averages hide a big change over time. Before 1990 bonds made money in only a quarter to a third of such years, and since 1990 in more than eight of ten. Another stock market protected about two thirds of the time before 1914 and only one year in six since 1990, because stock markets have moved closer together. Housing held up best, but its returns are built from house price indices and rents, which move more slowly than a traded price, so its falls are probably understated.

The US count also depends on the series used. With Shiller's data a bond made money in 15 of the 24 bad years and with the database's own returns in 11 of its 25, slightly fewer than half. The two series move together, but a bond return close to zero can be a gain in one and a loss in the other. So the US result is less certain than 15 of 24 suggests.

## Thirty-Five Years of Monthly Returns Overstate the Failure

The first trap in reading these numbers is the sorting itself. A group of months picked for how bad they were shows a different correlation from all months together, for purely statistical reasons, as Kristin Forbes and Roberto Rigobon worked out in 2002.[^forbes] A fair comparison is between the worst months and the best months, as François Longin and Bruno Solnik did in 2001.[^longin] The correlation between the six markets was 0.53 in the worst tenth of months and 0.29 in the best tenth, so they moved together more closely on the way down. Longin and Solnik found the same.

The second trap is the period. The six indices start in 1991, so as a check I asked the same question of the yearly returns of sixteen countries from 1870:

{% capture code_long %}
```python
# pip install financetoolkit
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

```
{% endcapture %}
{% include ft-chart.html id="dv-long" src="/assets/data/article-charts.json" label="Share of fifteen other stock markets with a loss in years when US shares fell more than 10% and in other years, per period, 1870 to 2020" code=code_long mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity of each of the sixteen countries in 2001, 2002 and 2008, and how many countries had a loss in each of those years?" %}

**Before 1914 the other markets lost money in a bad year for US shares about as often as in any other year, and since 1990 they almost always did.** Between 1870 and 1913, 23% of the other markets had a loss in a year in which US shares lost more than 10%, against 21% in any other year. Between 1990 and 2020 it was 98% against 27%. That last figure rests on only three years, 2001, 2002 and 2008, so markets falling together has been strongest in the recent decades, and the evidence for that is thin.

The third trap is the horizon. A month or a year mostly measures a panic, while a pension fund or an endowment lives with the result over five years or more. Clifford Asness, Roni Israelov and John Liew showed in 2011 that over such longer periods a spread over many countries did help.[^asness]

## What This Means for a Risk Model

Markowitz's result holds in this data. Six markets together were calmer than the average single market. Across asset classes the benefit was real but not constant: bonds mostly protected since 1990 and mostly did not in the century before, and housing protected in most periods.

Using one correlation per pair of assets is harder to defend. Between stock markets the correlation doubled between the early 1990s and 2009 and then fell back, and in falling months the other markets followed the S&P 500 almost one for one. Risk estimates such as value at risk (how much a portfolio can lose in a bad period) and stress tests that use one correlation from all months count on a benefit that was largely absent in the worst months. Next to that, [the worst days were already worse than volatility implied](/articles/risk-exposure-major-indices) for each index alone. The series to watch is the correlation in falling months next to the one in rising months. For bonds the series to watch is the rate of inflation in the years in which shares fall, because that separated the years in which the bond helped from the five in which it lost heavily as well.

The monthly test covers 35 years and six large markets in their own currencies, and the long test has one observation a year. A period in which stock markets fall separately again, as they did before 1914, would bring the benefit back in the short run too. The lower correlation of the last five years points that way, but it has not been tested by a fall like the one of 2008.

[^markowitz]: [Harry Markowitz, Portfolio Selection, Journal of Finance (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"}
[^forbes]: [Kristin Forbes and Roberto Rigobon, No Contagion, Only Interdependence, Journal of Finance (2002)](https://doi.org/10.1111/0022-1082.00494){:target="_blank"}
[^longin]: [François Longin and Bruno Solnik, Extreme Correlation of International Equity Markets, Journal of Finance (2001)](https://doi.org/10.1111/0022-1082.00340){:target="_blank"}
[^asness]: [Clifford Asness, Roni Israelov and John Liew, International Diversification Works (Eventually), Financial Analysts Journal (2011)](https://www.aqr.com/Insights/Research/Journal-Article/International-Diversification-Works-Eventually){:target="_blank"}

### Data and method

**Source:** month-end closes of the S&P 500, FTSE 100, DAX, CAC 40, Nikkei 225 and Hang Seng from December 1990 to December 2025, from the index providers via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity after inflation for sixteen countries, 1870 to 2020 (the last year in the database), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the indices are price indices in their own currency, except for the DAX, which reinvests dividends. Shiller's prices are the average of the daily closes in each month, and his long-term interest rate is the yield on ten-year US government bonds, a yearly series before 1953. The Macrohistory returns include dividends (shares), coupons (bonds) and rents (housing) and are deflated with each country's consumer prices.

**What I did to it:** I took the last close of each month and calculated monthly returns from January 1991, 420 in total. The portfolio of six holds one sixth in each market and is rebalanced every month. Correlations are plain correlations of monthly returns, averaged over the fifteen pairs. The fifths and tenths are groups of equal size by the return of the S&P 500. The bond return is calculated from Shiller's interest rate as a ten-year bond bought at par, held for a month and sold at the new rate, and a calendar year runs from December to December. A fall in shares is a country-year with a return after inflation below -10%, and the asset classes are compared in the same country and year.

**Limits:** returns in a market's own currency are what a fully hedged investor would get, apart from the cost of hedging. An unhedged investor also carries the exchange rate. Dividends are missing from five of the six indices, which matters little for correlations and more for the deepest fall. The bond return is an approximation of a bond index. Six countries have no equity returns for part of the years before 1900. Housing returns are built from price indices and rents and move more slowly than traded assets, and the bond series of Shiller and of the database give a different count for the United States. No costs or taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Harry Markowitz, [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"} (Journal of Finance, 1952). François Longin and Bruno Solnik, [Extreme Correlation of International Equity Markets](https://doi.org/10.1111/0022-1082.00340){:target="_blank"} (Journal of Finance, 2001), on correlation in falling and rising markets. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), for the long-run returns used here.

{% include ft-charts-script.html %}
