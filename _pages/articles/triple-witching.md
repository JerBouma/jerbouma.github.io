---
title: "Triple Witching Tested: More Trading, No Bigger Swings"
seo_title: "Triple Witching Tested: S&P 500 Volume and Swings, 1983 to 2025"
date: 2037-03-03 15:00:00 +0100
last_modified_at: 2037-03-03
permalink: /articles/triple-witching
excerpt: "On triple witching days the S&P 500 traded about 40% more shares than on the days around them, but prices moved a little less than usual. The wild expiry days ended in 1987, when the contracts started to settle on opening prices."
description: "Triple witching tested on the S&P 500, 1983 to 2025, and four other markets: about 40% more trading on quarterly expiry days, but no larger price swings since 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Four Fridays a year, index futures, index options and stock options expire on the same day. Traders call it triple witching and expect a wild session. Since 1987 the data shows the heavy trading, and hardly any wild prices."
key_points:
  - "On triple witching days from 1990 to 2025 the S&P 500 traded about 40% more shares than on the days around them, and in 2023 and 2024 about twice as many."
  - "Prices moved a little less than usual on those days, so the extra trading did not bring larger swings."
  - "The wild expiry days belonged to the mid-1980s, when the contracts settled on the closing price. Japan is the exception: its expiry days still swung more up to 2025."
cover:
  image: /assets/images/articles/triple-witching/cover.jpg
  alt: "Dark oil painting of three old women in pale hoods, seen in profile one behind the other, all pointing their bony fingers to the left into the darkness."
  credit: "The Three Witches, Henry Fuseli, 1783, public domain (Kunsthaus Zürich, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Henry_Fuseli_-_Die_drei_Hexen_-_2540_-_Kunsthaus_Z%C3%BCrich.jpg"
  position: "50% 40%"
  creator: "Henry Fuseli"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1990 to 2025 the S&P 500 traded about 40% more shares on the quarterly expiry days of March, June, September and December than on the days around them.

Those quarterly days are known as triple witching, because index futures, index options and stock options all expire at once, and they have a name for wild trading. Do they deserve it? The heavy trading is real, but prices moved a little less than on other days. The wild expiry days belonged to the mid-1980s, when the contracts settled on the closing price, and the change to settling on the opening price in 1987 seems to have ended them.

The textbook says that heavy trading and large price swings usually come together, because both follow news. This test asks whether trading set by the calendar, with no news behind it, brings larger swings in the stock market that day. It doesn't test whether derivatives make markets riskier in general. I use the daily prices and volume of the S&P 500 from 1982 and of four other stock indices, all to December 2025.

## Trading Jumps on the Quarterly Expiry Days

The idea goes back to Hans Stoll and Robert Whaley, who studied the expiry days of the mid-1980s. They found heavy trading and larger price changes in the last hour of those Fridays, and part of the move reversed the next morning.[^sw87] The heavy trading has lasted, and it comes on the expiry day itself, while the days before and after are ordinary:

{% capture code_volume %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
volume = historical["Volume"].squeeze()
volume.index = volume.index.to_timestamp()
volume = volume.replace(0, np.nan)  # one day, 24 May 2023, has no volume in the data

# the third Friday of every month, or the trading day before it when the market was closed (Good Friday)
fridays = pd.date_range("1990-01-01", "2025-12-31", freq="WOM-3FRI")
expiries = pd.DatetimeIndex([day if day in volume.index else volume.index[volume.index < day][-1] for day in fridays])
quarterly = expiries[expiries.month.isin([3, 6, 9, 12])]
monthly = expiries[~expiries.month.isin([3, 6, 9, 12])]


def around(series, days, k=10):
    """Each day from ten before to ten after an expiry against the median of those 20 days, typical over all expiries."""
    rows = []
    for day in days:
        i = series.index.get_loc(day)
        if i + k < len(series):
            window = series.iloc[i - k : i + k + 1].to_numpy(dtype=float)
            rows.append(window / np.nanmedian(np.r_[window[:k], window[k + 1 :]]))
    return np.exp(np.nanmean(np.log(np.array(rows)), axis=0)) - 1


result = pd.DataFrame({"Quarterly expiry": around(volume, quarterly), "Other monthly expiry": around(volume, monthly)}, index=range(-10, 11))
# the five trading days on either side of the expiry day
result = result.loc[-5:5]
```
{% endcapture %}
{% include ft-chart.html id="twc-volume" src="/assets/data/article-charts.json" label="S&P 500 trading volume from five trading days before to five after quarterly and other monthly expiry days, against the median of those days, 1990 to 2025" code=code_volume mcp="Using the daily volume of the S&P 500 index ^GSPC from Yahoo Finance between 1990 and 2025, how much higher was volume on the third Friday of March, June, September and December than the median of the ten trading days before and after it, and how much on the third Friday of the other months?" %}

**On a triple witching day the S&P 500 traded about 40% more shares than on the days around it.**

Stock options expire every month, and on the other monthly expiry days there was hardly any extra trading, so they alone can't explain the jump. What makes March, June, September and December different is that the index futures expire as well, and that S&P Dow Jones Indices changes the index weights after the close of the same Friday, so index funds trade that day too.[^spdji]

## Prices Swung a Little Less Than Usual

To measure how far prices moved I use the range of the day: the gap between its high and its low, as a share of the previous close. If the extra trading brought wild prices, the range would be larger on expiry days. It was smaller:

{% capture code_range %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
prices = historical[["High", "Low", "Close"]].droplevel(1, axis=1) if historical.columns.nlevels > 1 else historical[["High", "Low", "Close"]]
prices.index = prices.index.to_timestamp()

# the day's range: high minus low against the previous close
day_range = (prices["High"] - prices["Low"]) / prices["Close"].shift()

fridays = pd.date_range("1990-01-01", "2025-12-31", freq="WOM-3FRI")
expiries = pd.DatetimeIndex([day if day in day_range.index else day_range.index[day_range.index < day][-1] for day in fridays])
quarterly = expiries[expiries.month.isin([3, 6, 9, 12])]
monthly = expiries[~expiries.month.isin([3, 6, 9, 12])]


def around(series, days, k=10):
    """Each day from ten before to ten after an expiry against the median of those 20 days, typical over all expiries."""
    rows = []
    for day in days:
        i = series.index.get_loc(day)
        if i + k < len(series):
            window = series.iloc[i - k : i + k + 1].to_numpy(dtype=float)
            rows.append(window / np.nanmedian(np.r_[window[:k], window[k + 1 :]]))
    return np.exp(np.nanmean(np.log(np.array(rows)), axis=0)) - 1


result = pd.DataFrame({"Quarterly expiry": around(day_range, quarterly), "Other monthly expiry": around(day_range, monthly)}, index=range(-10, 11))
# the five trading days on either side of the expiry day
result = result.loc[-5:5]
```
{% endcapture %}
{% include ft-chart.html id="twc-range" src="/assets/data/article-charts.json" label="S&P 500 daily high-to-low range from five trading days before to five after quarterly and other monthly expiry days, against the median of those days, 1990 to 2025" code=code_range mcp="Using the daily high, low and close of the S&P 500 index ^GSPC from Yahoo Finance between 1990 and 2025, how did the day's high-to-low range on the third Friday of March, June, September and December compare with the median range of the ten trading days before and after it?" %}

**On triple witching days the S&P 500's range was about 7% below its normal level.** The gap is small, but too large to be chance.

So the extra trading did not bring larger swings. One explanation is that most of it is planned and known in advance: index funds and traders rolling their futures into the next contract want to trade at the closing price, and matching their orders doesn't need prices to move. That is my reading, as the data shows the calm and not its cause.

## The Witching Hour Belonged to the Mid-1980s

Stoll and Whaley's wild expiry days came from a time when every contract settled on the closing price, so all the trading that closed expiring positions met in the last hour. From June 1987 the exchanges settled the S&P 500 futures and options on the opening prices of the shares instead, to calm the worries about the triple witching hour.[^sw91] Year by year, the range on expiry days changed with it:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1982-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
prices = historical[["High", "Low", "Close"]].droplevel(1, axis=1) if historical.columns.nlevels > 1 else historical[["High", "Low", "Close"]]
prices.index = prices.index.to_timestamp()
day_range = (prices["High"] - prices["Low"]) / prices["Close"].shift()

# quarterly expiry days from 1983, when index options joined the index futures
fridays = pd.date_range("1983-01-01", "2025-12-31", freq="WOM-3FRI")
fridays = fridays[fridays.month.isin([3, 6, 9, 12])]
quarterly = pd.DatetimeIndex([day if day in day_range.index else day_range.index[day_range.index < day][-1] for day in fridays])

# the range on each expiry day against the median of the ten trading days before and after it
relative = {}
for day in quarterly:
    i = day_range.index.get_loc(day)
    around = np.r_[day_range.iloc[i - 10 : i].to_numpy(), day_range.iloc[i + 1 : i + 11].to_numpy()]
    relative[day] = day_range.iloc[i] / np.median(around)
relative = pd.Series(relative)

# the typical (geometric mean) of the four expiry days of each year
by_year = np.exp(np.log(relative).groupby(relative.index.year).mean()) - 1
before = np.exp(np.log(relative[:"1987-03-31"]).mean()) - 1
print(by_year.round(3), before)
```
{% endcapture %}
{% include ft-chart.html id="twc-years" src="/assets/data/article-charts.json" label="S&P 500 high-to-low range on quarterly expiry days against the ten trading days before and after them, average per year, 1983 to 2025" code=code_years mcp="Using the daily high, low and close of the S&P 500 index ^GSPC from Yahoo Finance between 1982 and 2025, for each year from 1983 to 2025, how did the high-to-low range on the third Friday of March, June, September and December compare with the median range of the ten trading days before and after each of them?" %}

**Before the change, the range on quarterly expiry days was more than a quarter above its normal level, a gap too large to be chance.** The moves also tended to reverse the next day, as Stoll and Whaley had found.

The change did not end the extra trading. Stoll and Whaley found in a later study that it moved to the opening, where the market has the rest of the day to absorb it. From 1990 most years had calmer expiry days than normal, and the years with clearly larger swings are few, such as 2008, the year of the financial crisis, and 2020, when the pandemic hit.

## Europe Traded Even More, Japan Swung More

If heavy trading without large swings comes from how expiry works, other markets should look the same. In Europe the contracts expire on the third Friday as well. In Japan they expire on the second Friday and settle on that morning's opening prices:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

indices = {"^GDAXI": 3, "^FTSE": 3, "^STOXX50E": 3, "^N225": 2}  # the Friday of the month on which contracts expire
toolkit = Toolkit(list(indices), start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")

results = {}
for index, week in indices.items():
    data = pd.DataFrame({column: historical[column][index] for column in ["High", "Low", "Close", "Volume"]}).dropna(subset=["Close"])
    data.index = data.index.to_timestamp()
    # leave out local holidays, on which the last price is repeated, and start in the first full year with volume
    data = data[data["Close"].diff() != 0]
    data = data.loc[str(data["Volume"].replace(0, np.nan).dropna().index[0].year + 1) :]
    data["Range"] = (data["High"] - data["Low"]) / data["Close"].shift()
    data["Volume"] = data["Volume"].replace(0, np.nan)

    fridays = pd.date_range(data.index[0], "2025-12-31", freq=f"WOM-{week}FRI")
    expiries = pd.DatetimeIndex([day if day in data.index else data.index[data.index < day][-1] for day in fridays])
    for column in ["Volume", "Range"]:
        relative = {}
        for day in expiries:
            i = data.index.get_loc(day)
            around = np.r_[data[column].iloc[max(0, i - 10) : i].to_numpy(), data[column].iloc[i + 1 : i + 11].to_numpy()]
            relative[day] = data[column].iloc[i] / np.nanmedian(around)
        relative = pd.Series(relative).dropna()
        quarterly = relative.index.month.isin([3, 6, 9, 12])
        results[(index, column)] = {
            "Quarterly expiry": np.exp(np.log(relative[quarterly]).mean()) - 1,
            "Other monthly expiry": np.exp(np.log(relative[~quarterly]).mean()) - 1,
        }
results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="twc-markets" src="/assets/data/article-charts.json" label="Trading volume and high-to-low range on quarterly and other monthly expiry days in the S&P 500, DAX, FTSE 100, Euro Stoxx 50 and Nikkei 225, against the ten trading days before and after" code=code_markets mcp="Using daily prices and volume from Yahoo Finance up to December 2025 for the DAX ^GDAXI, the FTSE 100 ^FTSE and the Euro Stoxx 50 ^STOXX50E on the third Friday of March, June, September and December, and the Nikkei 225 ^N225 on the second Friday of those months, how did volume and the high-to-low range compare with the median of the ten trading days before and after?" %}

**Every market traded more on its quarterly expiry days, and in Germany more than twice as much as usual.** In the three European markets prices moved a little more than usual, by margins that could simply be chance.

Japan is the exception. On the Nikkei 225's quarterly expiry days the range was more than a quarter above normal, too large to be chance. There the expiring trades meet at the start of the session, and my reading is that the swing comes from there, but daily data can't show where in the day it happened.

## The Index Rebalance Shares the Day

A test of expiry days is also a test of everything else that happens on them, and the largest of those is the rebalancing of index funds. As those funds grew, so did the trading on expiry days:

{% capture code_volyears %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1989-11-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
volume = historical["Volume"].squeeze()
volume.index = volume.index.to_timestamp()
volume = volume.replace(0, np.nan)  # one day, 24 May 2023, has no volume in the data

fridays = pd.date_range("1990-01-01", "2025-12-31", freq="WOM-3FRI")
expiries = pd.DatetimeIndex([day if day in volume.index else volume.index[volume.index < day][-1] for day in fridays])

# volume on each expiry day against the median of the ten trading days before and after it
relative = {}
for day in expiries:
    i = volume.index.get_loc(day)
    around = np.r_[volume.iloc[i - 10 : i].to_numpy(), volume.iloc[i + 1 : i + 11].to_numpy()]
    relative[day] = volume.iloc[i] / np.nanmedian(around)
relative = pd.Series(relative)

# the typical (geometric mean) per year, quarterly expiries and the other months apart
quarterly = relative.index.month.isin([3, 6, 9, 12])
by_year = pd.DataFrame({
    "Quarterly expiry": np.exp(np.log(relative[quarterly]).groupby(relative.index[quarterly].year).mean()) - 1,
    "Other monthly expiry": np.exp(np.log(relative[~quarterly]).groupby(relative.index[~quarterly].year).mean()) - 1,
})
```
{% endcapture %}
{% include ft-chart.html id="twc-volyears" src="/assets/data/article-charts.json" label="S&P 500 trading volume on quarterly and other monthly expiry days against the ten trading days before and after them, average per year, 1990 to 2025" code=code_volyears mcp="Using the daily volume of the S&P 500 index ^GSPC from Yahoo Finance between 1990 and 2025, for each year, how much higher was volume on the third Friday of March, June, September and December than the median of the ten trading days before and after it, and how much on the third Friday of the other months?" %}

**In 2023 and 2024 the quarterly expiry days traded about twice as much as the days around them.** Index funds trade at the close on the day of the quarterly rebalance, so the money that moved into them shows up on these days. The data can't separate the funds from the expiring contracts, so the extra volume is not a measure of derivatives trading alone.

The calm is less firm than the extra trading. It was clearest from 1990 to 2007, and since 2008 the range on expiry days was only a little below normal, a gap that could simply be chance. So the safe reading is that triple witching days were no more volatile than other days.

## What This Means for Trade Execution

Triple witching is above all a day of heavy trading. The S&P 500 trades far more shares on it than on the days around it, while prices move no more than usual. The large swings that gave the day its name belonged to the years before 1987, when every contract settled at the close, and of the other markets only Japan still had them up to 2025. For a professional it is a day on which large orders meet a lot of other trading, at the close in particular. The data gives no reason to cut risk or widen a volatility assumption for it. What would change that reading is a return of larger swings on expiry days without a market-wide shock to explain them.

[^sw87]: [Hans Stoll and Robert Whaley, Program Trading and Expiration-Day Effects, Financial Analysts Journal, March 1987](https://rpc.cfainstitute.org/research/financial-analysts-journal/1987/program-trading-and-expiration-day-effects){:target="_blank"}
[^sw91]: [Hans Stoll and Robert Whaley, Expiration-Day Effects: What Has Changed?, Financial Analysts Journal, January 1991](https://rpc.cfainstitute.org/research/financial-analysts-journal/1991/expiration-day-effects-what-has-changed){:target="_blank"}
[^spdji]: [S&P Dow Jones Indices, Quarterly Changes May Not Be Constant](https://www.spglobal.com/spdji/en/blog/article/quarterly-changes-may-not-be-constant/){:target="_blank"}

### Data and method

**Source:** the daily high, low, close and volume of the S&P 500 from January 1982 to December 2025, and those of the DAX, FTSE 100, Euro Stoxx 50 and Nikkei 225 from January 1990 (Euro Stoxx 50 from 2007), via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep.

**How the series is built:** the volume is the figure Yahoo Finance reports with each index, the shares traded in its members; it is available for the S&P 500 throughout, and for the other indices from 1999 to 2013 onwards. The range is the day's high minus its low, divided by the previous close.

**What I did to it:** an expiry day is the third Friday of the month (the second Friday for the Nikkei 225), or the trading day before it when the market was closed, as on Good Friday. Quarterly expiries are those of March, June, September and December. For every day I compared the volume and the range with the median of the ten trading days before and the ten after, and summarised them over expiry days with a geometric mean, so that one extreme day weighs less. I compared quarterly expiries with Fridays that were not an expiry day, with a t-value on the logarithms that allows for different variances, and call a gap too large to be chance from a t-value of 2; the t-values are in the charts' notes. For the other markets I left out the days on which Yahoo Finance repeats the last price because the market was closed, and started in the first full year with volume data.

**Limits:** daily data can't show the last hour or the opening, where the expiry trades are made, so a large move at the close that reverses within the day is missed. The volume figure covers the index members on their main exchanges as Yahoo Finance counts them, not the futures and options themselves. The S&P 500's quarterly rebalance falls on the same day, and other index providers rebalance on some of these days too, so their trading and the expiry can't be told apart. From March 1983 to March 1987 there are only 17 quarterly expiries.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and volumes ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Hans Stoll and Robert Whaley, [Stock Market Structure and Volatility](https://doi.org/10.1093/rfs/3.1.37){:target="_blank"} (Review of Financial Studies, 1990). Xiaoyan Ni, Neil Pearson and Allen Poteshman, [Stock Price Clustering on Option Expiration Dates](https://doi.org/10.1016/j.jfineco.2004.08.005){:target="_blank"} (Journal of Financial Economics, 2005), on how option hedging pulls share prices towards strike prices on expiry days. For the calendar around the turn of the year, [the Santa Claus rally](/articles/santa-claus-rally).

{% include ft-charts-script.html %}
