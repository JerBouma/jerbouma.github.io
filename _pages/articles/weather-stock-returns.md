---
title: "Do Stocks Rise on Sunny Days? The Weather Effect Tested"
seo_title: "Weather and Stock Returns: The Sunshine Effect Tested, 1940 to 2025"
date: 2038-08-31 15:00:00 +0200
last_modified_at: 2038-08-31
permalink: /articles/weather-stock-returns
excerpt: "From 1940 to 1997 the S&P 500 rose about 0.08% a day more on New York's sunniest days than on its cloudiest. After 1997 the gap in New York was about a fifth as large, and across nine markets it was too small to trade on."
description: "The sunshine effect tested on the S&P 500 and New York weather from 1940 to 2025 and on nine markets after 1997: a real effect, too small to trade on."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A well-known study from 2003 found that stock markets did better on sunny mornings in the city of the exchange. I tested it on 86 years of New York weather and on nine markets in the years after the study."
key_points:
  - "From 1940 to 1997 the S&P 500 rose about 0.08% more on the sunniest fifth of days in New York than on the cloudiest, a gap too large to be chance."
  - "From 1998 to 2025 none of nine stock markets showed a clear gap on its own. Compared on the same day, markets under sunnier skies still did slightly better, at less than half the study's size."
  - "A rule that traded on the morning sky needed more than 100 trades a year, and even in the years it worked a cost of about 0.02% per trade used up its gain."
cover:
  image: /assets/images/articles/weather-stock-returns/cover.jpg
  alt: "An oil sketch of a pale blue sky with white and grey cumulus clouds drifting across it, the lower clouds heavier and darker than the wisps above."
  credit: "Cloud Study, John Constable, 1822, Yale Center for British Art, Paul Mellon Collection, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:John_Constable_-_Cloud_Study_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "John Constable"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2003 two finance professors, David Hirshleifer and Tyler Shumway, reported in the Journal of Finance that stock markets did better on sunny days. At 26 stock exchanges from 1982 to 1997, the market index rose more often on days when the morning in the exchange's city was clear than on days when it was overcast. An early version of the paper opened with the lyrics of the Beatles' Good Day Sunshine.[^hswp]

Do stocks really do better when the sun shines? In New York they did for a long time. From 1940 to 1997 the S&P 500 rose about 0.08% more on the average day among the sunniest fifth of days than among the cloudiest fifth, a gap too large to be chance. After 1997 the gap in New York was about a fifth as large. Across nine stock markets a faint effect remained, too small to earn anything after trading costs. The textbook says that the weather, which everyone can see, should not give anyone a way to beat the market, and on that point the data agrees. This test looks only at index returns. Psychologists find that sunshine lifts people's mood, and nothing here says it doesn't. I use the cloud cover at each stock exchange from the European Centre for Medium-Range Weather Forecasts' ERA5 dataset, the S&P 500 from 1940 and eight other stock markets from 1998, all to December 2025.

## Sunny Days Did Better in the Years of the Study

The idea comes from psychology. People in a good mood judge their prospects more optimistically, and they often credit the mood to the wrong cause. If sunshine puts traders in a good mood, Hirshleifer and Shumway argued, they may see their investments more favourably on sunny days, and prices would rise. They wrote that their findings were "difficult to reconcile with fully rational price setting".[^hs] They measured the weather as the share of the sky covered by cloud between 6 a.m. and 4 p.m., minus the usual cover for that week of the year, because winters are cloudier and stock returns have seasons of their own.

I did the same for Lower Manhattan, where the New York Stock Exchange stands, and split the trading days of 1982 to 1997 into five equal groups, from the sunniest for the time of year to the cloudiest:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1981-12-01", end_date="1997-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()
returns = close.pct_change().loc["1982":"1997"]

# ERA5 cloud cover at the New York Stock Exchange, averaged from 6 a.m. to 4 p.m. New York time
economics = Economics(start_date="1982-01-01", end_date="1997-12-31")

cloud = economics.get_weather(locations={"New York": (40.706, -74.009)}, variable="cloud_cover", hours="06:00-16:00")["New York"]
cloud.index = cloud.index.to_timestamp()

# minus the usual cover for that week of the year
week = cloud.index.isocalendar().week.clip(upper=52)
cloud = cloud - cloud.groupby(week).transform("mean")

days = pd.concat([returns.rename("change"), cloud.rename("cloud")], axis=1, join="inner").dropna()
days["fifth"] = pd.qcut(days["cloud"].rank(method="first"), 5, labels=["Sunniest fifth", "Second", "Middle", "Fourth", "Cloudiest fifth"])
by_fifth = days.groupby("fifth")["change"].agg(average="mean", share_up=lambda change: (change > 0).mean())
```
{% endcapture %}
{% include ft-chart.html id="sun-fifths" src="/assets/data/article-charts.json" label="Average daily change of the S&P 500 and share of days up, by fifth of days from sunniest to cloudiest in New York, 1982 to 1997" code=code_fifths mcp="Using ERA5 cloud cover at the New York Stock Exchange (latitude 40.706, longitude -74.009) averaged from 6 a.m. to 4 p.m. New York time and minus its average for the same week of the year, and the daily closing prices of the S&P 500 ^GSPC from Yahoo Finance, what were the average daily price change and the share of days up for the sunniest and the cloudiest fifth of the trading days from 1982 to 1997?" %}

**From 1982 to 1997 the S&P 500 rose about 0.08% on the average day in the sunniest fifth, and was flat on the average day in the cloudiest fifth.**

The difference sat in the two cloudiest fifths: the three sunnier groups did about equally well. The difference sat in the two cloudiest fifths: the three sunnier groups did about equally well. The index rose on 57% of the sunniest days and on 51% of the cloudiest, a difference too large to be chance, and the paper found the same for New York. The gap in the average daily change is noisier: on its own, 16 years of one market could not rule out chance there. The paper's strength came from the 26 cities together: in 25 of them the index rose less often on cloudier days.[^hswp]

## New York Went Back to 1940, and the Gap Shrank After 1997

Hirshleifer and Shumway were not the first. Ten years earlier Edward Saunders had found that New York Stock Exchange indices tended to fall on cloudy days in New York, in decades of data that ended in 1989.[^saunders] The cloud data I use starts in 1940, so I can follow the pattern from then to 2025. A simple way to see it is to hold the S&P 500 only on the days that were sunnier than usual, and compare that with holding it only on the cloudier days:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1939-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()
returns = close.pct_change().loc["1940":"2025"]

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

cloud = economics.get_weather(locations={"New York": (40.706, -74.009)}, variable="cloud_cover", hours="06:00-16:00")["New York"]
cloud.index = cloud.index.to_timestamp()

# minus the usual cover for that week of the year, within 1940 to 1997 and within 1998 to 2025
parts = []
for first, last in [("1940", "1997"), ("1998", "2025")]:
    period = cloud.loc[first:last]
    week = period.index.isocalendar().week.clip(upper=52)
    parts.append(period - period.groupby(week).transform("mean"))
cloud = pd.concat(parts)

days = pd.concat([returns.rename("change"), cloud.rename("cloud")], axis=1, join="inner").dropna()
sunnier = days["cloud"] < 0
growth = pd.DataFrame({
    "Sunnier days": (1 + days["change"].where(sunnier, 0)).cumprod(),
    "Cloudier days": (1 + days["change"].where(~sunnier, 0)).cumprod(),
}).groupby(days.index.year).last()
```
{% endcapture %}
{% include ft-chart.html id="sun-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the S&P 500 held only on days sunnier or cloudier than usual in New York, 1940 to 2025" code=code_growth mcp="Using ERA5 cloud cover at the New York Stock Exchange (latitude 40.706, longitude -74.009) averaged from 6 a.m. to 4 p.m. New York time and minus its average for the same week of the year, and the daily closing prices of the S&P 500 ^GSPC from Yahoo Finance, how much did 1 dollar grow from 1966 to 1997 and from 1998 to 2025 when held only on the days sunnier than usual, against only on the days cloudier than usual?" %}

**By 1997 a dollar held only on the sunnier days had grown to about $42, against less than $2 for a dollar held only on the cloudier days.**

Both dollars sat in the index about half the time, so the difference comes from the sorting by weather alone: almost all of the index's rise from 1940 to 1997 came on the sunnier days. After 1997 the two grew at a similar pace, about 4% a year on the sunnier days and 3% on the cloudier ones, a lead small enough to be chance. New York alone can't prove that the effect ended, though. One market's daily returns are so noisy that 28 years could still hide an effect of the size the study found. Neither dollar was ever a strategy either: whether a day was sunnier than usual was only known during that day, and the price change is counted from the close the evening before.

## Nine Markets Kept Only a Faint Sunshine Effect

The years after the study are the fresh test, because nobody had looked at them when the idea was found. I took nine markets with daily prices from 1998: New York, London, Paris, Frankfurt, Zurich, Madrid, Tokyo, Hong Kong and Sydney. Tokyo, Hong Kong and Frankfurt were left out of the study, because their weather records from those years were too incomplete. One market at a time, the sunniest days mostly still did a little better:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

# each index with the location of its exchange
markets = {"^GSPC": ("New York", 40.706, -74.009), "^FTSE": ("London", 51.515, -0.099), "^FCHI": ("Paris", 48.869, 2.341),
           "^GDAXI": ("Frankfurt", 50.115, 8.679), "^SSMI": ("Zurich", 47.372, 8.535), "^IBEX": ("Madrid", 40.418, -3.699),
           "^N225": ("Tokyo", 35.682, 139.777), "^HSI": ("Hong Kong", 22.283, 114.158), "^AXJO": ("Sydney", -33.865, 151.209)}

economics = Economics(start_date="1998-01-01", end_date="2025-12-31")

cloud = economics.get_weather(locations={city: (lat, lon) for city, lat, lon in markets.values()}, variable="cloud_cover", hours="06:00-16:00")
cloud.index = cloud.index.to_timestamp()
week = cloud.index.isocalendar().week.clip(upper=52)
cloud = cloud - cloud.groupby(week).transform("mean")

returns, gaps = {}, {}
for index, (city, lat, lon) in markets.items():
    # one index at a time, so no market's holidays are filled with another's trading days
    index_toolkit = Toolkit([index], start_date="1997-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    returns[city] = close.pct_change().loc["1998":"2025"]

    days = pd.concat([returns[city].rename("change"), cloud[city].rename("cloud")], axis=1, join="inner").dropna()
    fifth = pd.qcut(days["cloud"].rank(method="first"), 5, labels=False)
    gaps[city] = days["change"][fifth == 0].mean() - days["change"][fifth == 4].mean()

# each day: long the markets sunnier than usual, short the cloudier ones, equal weights,
# by the weather during the day and by the sky from 5 to 8 a.m.
morning = economics.get_weather(locations={city: (lat, lon) for city, lat, lon in markets.values()}, variable="cloud_cover", hours="05:00-08:00")
morning.index = morning.index.to_timestamp()
morning = morning - morning.groupby(morning.index.isocalendar().week.clip(upper=52)).transform("mean")

returns = pd.DataFrame(returns)
growth = {}
for label, weather in {"By the weather during the day": cloud, "By the morning sky": morning}.items():
    sky = weather.reindex(returns.index)
    sunnier, cloudier = (sky < 0) & returns.notna(), (sky > 0) & returns.notna()
    weights = sunnier.div(sunnier.sum(axis=1), axis=0) - cloudier.div(cloudier.sum(axis=1), axis=0)
    spread = (weights.fillna(0) * returns.fillna(0)).sum(axis=1)[(sunnier.sum(axis=1) > 0) & (cloudier.sum(axis=1) > 0)]
    growth[label] = (1 + spread).cumprod().groupby(spread.index.year).last()
growth = pd.DataFrame(growth)
```
{% endcapture %}
{% include ft-chart.html id="sun-markets" src="/assets/data/article-charts.json" label="Sunniest minus cloudiest fifth of days in nine stock indices, and a daily position in the sunnier markets against the cloudier ones, 1998 to 2025" code=code_markets mcp="Using ERA5 cloud cover from 6 a.m. to 4 p.m. local time at the stock exchanges of New York, London, Paris, Frankfurt, Zurich, Madrid, Tokyo, Hong Kong and Sydney, minus its average for the same week of the year, and the daily closing prices of the S&P 500 ^GSPC, FTSE 100 ^FTSE, CAC 40 ^FCHI, DAX ^GDAXI, SMI ^SSMI, IBEX 35 ^IBEX, Nikkei 225 ^N225, Hang Seng ^HSI and S&P/ASX 200 ^AXJO from Yahoo Finance, what was the gap in average daily price change between the sunniest and the cloudiest fifth of days in each market from 1998 to 2025, and how did 1 dollar grow when held each day in the markets sunnier than usual against those cloudier than usual?" %}

**After the study, no single market showed a gap too large to be chance, but on the same day the markets under sunnier skies still did slightly better than those under cloudier ones.**

Seven of the nine leaned the way the study found, Frankfurt and London the most, but none by enough to rule out chance. That count also says less than it seems, because the European cities often share the same weather and the same news. The stronger test, which Hirshleifer and Shumway used as well, compares markets on the same day. Holding the markets whose sky was sunnier than usual and selling those where it was cloudier gained about 0.03% a day before costs from 1998 to 2025, too steady to be chance. Measured as the study did, by how far the daily change moved with the cloud cover, that is less than half the size it found, and most of it came before 2012. It also uses the weather during the day, which nobody knows before the day has started.

## One Decade Carried the Study's New York Result

The years of the study were not all alike. From 1982 to 1989 there was no gap in New York at all, which Saunders had already noticed for the 1980s. From 1990 to 1997, the long bull market of the 1990s, it was about 0.2% a day, more than twice the gap from 1940 to 1997. With half of its 16 years showing nothing, the study's New York result rests on eight good years, so I checked how easily chance makes such a gap. I gave every trading day the weather of the same date in a randomly chosen other year, measured the gap between the sunniest and cloudiest fifth of the days, and repeated that 2,000 times. I call each repeat a draw:

{% capture code_placebo %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1939-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
close.index = close.index.to_timestamp()
returns = close.pct_change()

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

weather = economics.get_weather(locations={"New York": (40.706, -74.009)}, variable="cloud_cover", hours="06:00-16:00")["New York"]
weather.index = weather.index.to_timestamp()

def gap(change, sky):
    fifth = pd.qcut(sky.rank(method="first"), 5, labels=False)
    return change[fifth == 0].mean() - change[fifth == 4].mean()

results = {}
for first, last in [("1940", "1997"), ("1998", "2025")]:
    rng = np.random.default_rng(1940)
    # minus the usual cover for that week of the year in the period
    cloud = weather.loc[first:last]
    week = cloud.index.isocalendar().week.clip(upper=52)
    cloud = cloud - cloud.groupby(week).transform("mean")

    days = pd.concat([returns.loc[first:last].rename("change"), cloud.rename("cloud")], axis=1, join="inner").dropna()
    actual = gap(days["change"], days["cloud"])

    # give each trading day the weather of the same date in a random other year of the period, 2,000 times
    table = pd.DataFrame({"day": cloud.index.strftime("%m-%d"), "year": cloud.index.year, "cloud": cloud.values}).pivot_table(index="day", columns="year", values="cloud")
    grid, years = table.reindex(days.index.strftime("%m-%d")).values, table.columns.values
    draws = []
    for _ in range(2000):
        pick = rng.choice(len(years), len(days))
        while (same := years[pick] == days.index.year.values).any():
            pick[same] = rng.choice(len(years), same.sum())
        sky = pd.Series(grid[np.arange(len(days)), pick])
        draws.append(gap(pd.Series(days["change"].values)[sky.notna()], sky.dropna()))
    draws = np.array(draws)
    results[f"{first} to {last}"] = {"real gap": actual, "share of draws as large": (draws >= actual).mean()}
results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="sun-placebo" src="/assets/data/article-charts.json" label="Gap between the sunniest and cloudiest fifth of days in the S&P 500 with the real weather and with another year's weather, 1940 to 1997 and 1998 to 2025" code=code_placebo mcp="Using ERA5 cloud cover at the New York Stock Exchange (latitude 40.706, longitude -74.009) averaged from 6 a.m. to 4 p.m. New York time and minus its average for the same week of the year, and the daily closing prices of the S&P 500 ^GSPC from Yahoo Finance, how large was the gap in average daily price change between the sunniest and the cloudiest fifth of the days from 1966 to 1997 and from 1998 to 2025, and how large is it when each day gets the cloud cover of the same date in a different year?" %}

**From 1940 to 1997 none of the 2,000 draws came close to the gap with the real weather. From 1998 to 2025 about a third of them were as large.**

So over the long run in New York the gap was real, and it did not rest on the 1990s alone: it was about as large from 1940 to 1981, before the study's years. It also did not rest on a few wild days. Without the 1% of days with the largest rises and falls, the gap from 1940 to 1997 was a little smaller and still far from chance.

The trade is where the result misleads most. Hirshleifer and Shumway found that trading on the weather paid only for someone with very low costs: "fairly modest costs eliminate the gains", they wrote. A real rule has to decide before the market opens, so I used the sky from 5 to 8 a.m., as they did, and held the S&P 500 on mornings sunnier than usual and sold it short on cloudier ones. Even that flatters the rule, because it is paid the change from the previous evening's close. From 1940 to 1997 it earned about 4% a year before costs, but it switched more than 100 times a year, and a cost of about 0.02% per trade used up the whole gain. Across the nine markets after 1997 the morning sky did even less: the gain before costs was about half that of the weather during the day, a cost of less than 0.01% per trade was enough to erase it, and from 2012 it lost money.

## What This Means for Reading Behavioural Anomalies

The sunshine effect was real for a long time. In New York the S&P 500 did better on sunnier days than on cloudier ones from 1940 to 1997, by enough that chance can't explain it, and the study found the same in 26 cities from 1982 to 1997. After the study it became much smaller. No single market showed it clearly, and what remained across markets on the same day was less than half the original size, weaker after 2011 and gone after trading costs.

For a professional, the sunshine effect shows how a pattern driven by mood can be real, as psychology suggests, and still give no reason to trade or to change an allocation. The gap is a few hundredths of a percent a day and takes more than 100 trades a year to collect, while the morning sky, the only one known in time, says less than the sky during the day. Next to that, Goetzmann and Zhu found that individual investors did not trade differently on cloudy days, while the spreads quoted at the New York Stock Exchange widened, which points to the market makers on the floor.[^gz] My reading is that fewer of the trades are made by people under the New York sky than in the 1990s, which would explain why the effect shrank. The data shows the timing, not the cause. The [daylight saving time effect](/articles/daylight-saving-time-stocks) and the [full moon effect](/articles/full-moon-effect) are two more mood patterns tested the same way.

[^hs]: [David Hirshleifer and Tyler Shumway, Good Day Sunshine: Stock Returns and the Weather, Journal of Finance, 2003](https://doi.org/10.1111/1540-6261.00556){:target="_blank"}
[^hswp]: [David Hirshleifer and Tyler Shumway, Good Day Sunshine: Stock Returns and the Weather, working paper, March 2001 (EconWPA)](https://econwpa.ub.uni-muenchen.de/econ-wp/fin/papers/0412/0412004.pdf){:target="_blank"}
[^saunders]: [Edward M. Saunders Jr., Stock Prices and Wall Street Weather, American Economic Review, 1993](https://ideas.repec.org/a/aea/aecrev/v83y1993i5p1337-45.html){:target="_blank"}
[^gz]: [William N. Goetzmann and Ning Zhu, Rain or Shine: Where is the Weather Effect?, NBER working paper 9465, 2003 (published in European Financial Management, 2005)](https://www.nber.org/papers/w9465){:target="_blank"}

### Data and method

**Source:** the daily closing prices of the S&P 500 from December 1939 and of the FTSE 100, CAC 40, DAX, SMI, IBEX 35, Nikkei 225, Hang Seng and S&P/ASX 200 from November 1997, via Yahoo Finance, to 31 December 2025. Hourly total cloud cover from ECMWF's ERA5 reanalysis (0.25 degree grid), read through Open-Meteo's historical weather API (CC BY 4.0), at the grid point of each stock exchange from 1940 for New York and from 1998 for the others. As a check, I compared ERA5 in New York with the sky cover observed at LaGuardia Airport (NOAA Integrated Surface Database): after removing the seasons the two moved together closely (a correlation of about 0.87 from 1982 to 2009), and the observed sky gave the same result.

**How the series is built:** a day's cloud cover is the average share of the sky covered from 6 a.m. to 4 p.m. local time, with summer time, and the morning sky that from 5 to 8 a.m. Index returns are daily price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. Each index is read on its own, so its holidays stay holidays.

**What I did to it:** following Hirshleifer and Shumway, I subtracted from each day's cloud cover the average for the same week of the year in the period tested (1940 to 1997, 1982 to 1997 or 1998 to 2025), and split the trading days into five equal groups by the result. The regressions of the daily change on cloud cover use robust standard errors; the nine markets together use a constant per market and standard errors clustered by date, because markets fall and rise together, and the daily position in sunnier against cloudier markets uses Newey-West standard errors. I call a result too large to be chance from a t-value of about 2; the t-values are in the charts' notes. The random draws use a fixed seed.

**Limits:** ERA5 is a weather model fitted to observations, not the sky seen from the exchange; the check against LaGuardia suggests that changes little. The study used the Datastream indices of 26 markets, several of which Yahoo Finance does not have from 1982, so the years of the study are tested in New York only. Index returns are before costs and taxes. One market's daily returns are noisy, so each market alone can't rule out a small effect. The MCP server's S&P 500 history starts in 1965, so its questions about New York start in 1966; the Python code covers 1940 onwards.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices ([historical data docs](/projects/financetoolkit/docs/toolkit)) and the cloud cover. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** William N. Goetzmann and Ning Zhu, [Rain or Shine: Where is the Weather Effect?](https://www.nber.org/papers/w9465){:target="_blank"} (NBER working paper, 2003; European Financial Management, 2005), on who traded on cloudy days, and the [working paper version of Hirshleifer and Shumway](https://econwpa.ub.uni-muenchen.de/econ-wp/fin/papers/0412/0412004.pdf){:target="_blank"} (2001), with the results for each of the 26 cities.

{% include ft-charts-script.html %}
