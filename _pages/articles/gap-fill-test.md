---
title: "Gap Fills Tested: Two in Three Closed, Mostly by Chance"
seo_title: "Do Opening Gaps Fill? SPY Gap Fill Statistics, 1993 to 2025"
date: 2038-06-08 15:00:00 +0200
last_modified_at: 2038-06-08
permalink: /articles/gap-fill-test
excerpt: "From 1993 to 2025, SPY got back to its previous close the same day after about two in three opening gaps. A level just as far away on the other side was reached on three days in five, and fading every gap of a fund that holds the same shares turned $100 into about $89 before costs."
description: "Gap fill statistics for SPY, 1993 to 2025: two in three opening gaps closed the same day, mostly from the size of a day's range, and fading them did not pay."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Traders say that a gap in the price has to be filled: when the market opens above or below its last close, it will come back to it. Three decades of the oldest US exchange-traded fund show how often that happened, and why."
key_points:
  - "From 1993 to 2025, SPY got back to its previous close on the same day after about two in three opening gaps, and after more than nine in ten gaps smaller than 0.1%."
  - "A level just as far from the open on the other side was reached on about three days in five, so most fills came from the size of a day's range. The small extra pull back was too large to be chance."
  - "Fading every gap of IVV, a fund with the same shares, won on 63% of the days from 2000 to 2025 and still turned $100 into about $89 before costs. A gain in SPY itself came from its price record."
cover:
  image: /assets/images/articles/gap-fill-test/cover.jpg
  alt: "Coloured photograph of Tower Bridge in London around 1895, with both halves of the road deck raised and a crowded paddle steamer passing beneath on the Thames."
  credit: "Tower Bridge, II. (open), London, England, Photochrom Print Collection, between 1890 and 1900, public domain (Library of Congress, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Tower_Bridge,_II._(open),_London,_England-LCCN2002696928.jpg"
  position: "50% 45%"
  creator: "Photochrom Print Collection"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From February 1993 to December 2025, SPY, the oldest US exchange-traded fund on the S&P 500, opened above or below its previous close on 8,128 trading days. On about two in three of them the price got back to that close before the end of the same day. To a trader that looks like proof of an old rule: a gap has to be filled.

Do opening gaps fill? Most of them do, but mostly because a day's prices move around a lot. A level just as far from the open on the other side, one the rule says nothing about, was reached on about three days in five. The pull back to the previous close was a little stronger than that, too strong to be chance, and still too weak to trade. Fading every gap in a fund that holds the same shares as SPY earned nothing from 2000 to 2025, because the losing days cost more than the winning days brought in.

That fits the textbook. A price in a heavily traded market already carries what is known, and a rule that is right most of the time is not the same as a rule that makes money. I use the daily open, high, low and close of SPY from 1993 to 2025, and of six other US index funds from their first years of trading.

## The Smaller the Gap, the More Often It Closed

The rule is older than the fund. In their 1948 book on chart reading, Robert Edwards and John Magee called it "the most common superstition": the belief that "a gap must be closed", and that a trend is not to be trusted until it is.[^em] Their gaps were ranges on a chart where no trade took place. Day traders use the word for any open above or below the previous close, and that is the gap I test.

A gap up is filled when the day's low reaches the previous close, and a gap down when the day's high does. The typical gap of SPY was about a quarter of a percent. Small gaps were nearly always filled, and the larger a gap was, the less often the price got back the same day:

{% capture code_size %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
prices.index = prices.index.to_timestamp()

# the previous close, lowered by the dividend on ex-dividend days, and the gap to the open
previous = prices["Close"].shift(1) - prices["Dividends"].fillna(0)
gap = (prices["Open"] / previous - 1).dropna()
gap = gap[gap.abs() > 1e-9]
day, reference = prices.loc[gap.index], previous.loc[gap.index]
tolerance = 1e-6 * day["Open"]

# filled the same day: the low (gap up) or the high (gap down) reached the previous close
filled = pd.Series(np.where(gap > 0, day["Low"] <= reference + tolerance, day["High"] >= reference - tolerance), index=gap.index).astype(float)

labels = ["Under 0.1%", "0.1% to 0.25%", "0.25% to 0.5%", "0.5% to 1%", "1% or more"]
size = pd.cut(gap.abs(), [0, 0.001, 0.0025, 0.005, 0.01, 1], right=False, labels=labels)
filled_by_size = filled.groupby(size, observed=True).mean()
```
{% endcapture %}
{% include ft-chart.html id="gfl-size" src="/assets/data/article-charts.json" label="Share of SPY's opening gaps filled the same day, by size of the gap, February 1993 to December 2025" code=code_size mcp="What were the daily Open, High, Low and Close of SPY from 2 March to 31 March 2020?" %}

**Gaps smaller than 0.1% were filled the same day more than nine times in ten, and gaps of 1% or more only about a third of the time.** Over all days it was 68%, and gaps down were filled a little more often than gaps up.

That pattern already says where most of the rule comes from. A small gap sits close to the open, and on most days the price travels further than that in the course of the day. Whether it travels back toward the previous close for a reason is the next question.

## A Level Just as Far the Other Way Was Reached Almost as Often

To test that, I need a level the rule says nothing about. I call it the mirror level: as far from the open as the previous close, but on the other side. After a gap up of 0.5%, it lies 0.5% above the open. If prices only wandered, the day's range would reach the previous close and the mirror level about equally often. If gaps really pull prices back, the previous close should be reached clearly more often:

{% capture code_mirror %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
prices.index = prices.index.to_timestamp()

previous = prices["Close"].shift(1) - prices["Dividends"].fillna(0)
gap = (prices["Open"] / previous - 1).dropna()
gap = gap[gap.abs() > 1e-9]
day, reference = prices.loc[gap.index], previous.loc[gap.index]
distance = (day["Open"] - reference).abs()
tolerance = 1e-6 * day["Open"]
up = gap > 0

# the previous close and the mirror level, as far from the open on the other side
reached = pd.DataFrame({
    "Previous close reached": np.where(up, day["Low"] <= reference + tolerance, day["High"] >= reference - tolerance),
    "Mirror level reached": np.where(up, day["High"] >= day["Open"] + distance - tolerance, day["Low"] <= day["Open"] - distance + tolerance),
}, index=gap.index).astype(float)

labels = ["Under 0.1%", "0.1% to 0.25%", "0.25% to 0.5%", "0.5% to 1%", "1% or more"]
size = pd.cut(gap.abs(), [0, 0.001, 0.0025, 0.005, 0.01, 1], right=False, labels=labels)
by_size = reached.groupby(size, observed=True).mean()
by_year = reached.groupby(reached.index.year).mean()
```
{% endcapture %}
{% include ft-chart.html id="gfl-mirror" src="/assets/data/article-charts.json" label="Share of SPY's opening gaps whose previous close and whose mirror level were reached the same day, by size of the gap and by year, 1993 to 2025" code=code_mirror mcp="What were the daily Open, High, Low and Close of SPY from 1 to 31 October 2008?" %}

**SPY got back to its previous close on 68% of the days with a gap, and reached the mirror level on 61%.** So about nine tenths of the rule's success would have come anyway, from the simple fact that a day's range is wider than a typical gap.

The difference of about seven percentage points that remains is real. It showed up in 31 of the 33 years and in every gap size, and it is far too large to be chance. The six other funds showed the same, with a smaller difference of about three points, and five in QQQ. My reading is that the opening price is a noisy one: the first trades of the day overshoot a little and then settle back. The data shows the pull, not its cause.

## Eventually, the Price Went Everywhere Nearby

Edwards and Magee also gave the longer version of the rule a fair hearing. Will a gap be closed eventually? "Probably yes," they wrote, though "that may be years later".[^em] The mirror level shows what that is worth. I took every gap with at least a year of trading after it and counted how long it took until the price got back to the previous close, and until it reached the mirror level:

{% capture code_later %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
prices.index = prices.index.to_timestamp()

previous = (prices["Close"].shift(1) - prices["Dividends"].fillna(0)).values
low, high, open_ = prices["Low"].values, prices["High"].values, prices["Open"].values

# trading days until the previous close and the mirror level were first reached (0 is the day of the gap)
rows = []
for i in range(1, len(prices) - 252):
    gap = open_[i] / previous[i] - 1
    if abs(gap) <= 1e-9:
        continue
    distance, tolerance = abs(open_[i] - previous[i]), 1e-6 * open_[i]
    if gap > 0:
        filled = np.nonzero(low[i:] <= previous[i] + tolerance)[0]
        mirror = np.nonzero(high[i:] >= open_[i] + distance - tolerance)[0]
    else:
        filled = np.nonzero(high[i:] >= previous[i] - tolerance)[0]
        mirror = np.nonzero(low[i:] <= open_[i] - distance + tolerance)[0]
    rows.append((prices.index[i], gap, filled[0] if len(filled) else np.inf, mirror[0] if len(mirror) else np.inf))
later = pd.DataFrame(rows, columns=["Date", "Gap", "Previous close", "Mirror level"]).set_index("Date")

days = range(252)
gaps_up = pd.DataFrame({name: [(later.loc[later["Gap"] > 0, name] <= n).mean() for n in days] for name in ("Previous close", "Mirror level")})
gaps_down = pd.DataFrame({name: [(later.loc[later["Gap"] < 0, name] <= n).mean() for n in days] for name in ("Previous close", "Mirror level")})
```
{% endcapture %}
{% include ft-chart.html id="gfl-later" src="/assets/data/article-charts.json" label="Share of SPY's opening gaps up and down whose previous close and whose mirror level were reached within a number of trading days, gaps from 1993 to 2024" code=code_later mcp="What were the daily Low, High and Close of SPY from 1 January to 30 June 2022?" %}

**Within a month, the price got back to the previous close after 93% of all gaps, and it reached the mirror level after 93% as well.** The pull of the first day was gone after about a week. What remained is that prices wander, and a level close by is reached in either direction sooner or later.

The two kinds of gap show how the trend of the market decides the rest. Shares rose over these decades, so the mirror level above a gap up was reached more often than the previous close below it, and after a gap down it was the other way round. Of the gaps up, 98 were never filled by the end of 2025, because the fund never traded that low again. So whether a gap closes in the long run depends on where the market goes next, and the gap itself tells little about that.

## Two Wins in Three Did Not Make a Profit

The natural trade is to fade the gap: sell at the open after a gap up, buy after a gap down, and take the profit at the previous close. If the price does not get there, the trade is closed at the end of the day. I tested it on IVV, a fund that holds the same S&P 500 shares as SPY. Winning most days was not enough:

{% capture code_trade %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["IVV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-05-15", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
prices.index = prices.index.to_timestamp()

previous = prices["Close"].shift(1) - prices["Dividends"].fillna(0)
gap = (prices["Open"] / previous - 1).dropna()
gap = gap[gap.abs() > 1e-9]
day, reference = prices.loc[gap.index], previous.loc[gap.index]
distance = (day["Open"] - reference).abs()
tolerance = 1e-6 * day["Open"]
filled = np.where(gap > 0, day["Low"] <= reference + tolerance, day["High"] >= reference - tolerance)

# fade the gap at the open: out at the previous close when it is reached, otherwise at the close
trade = pd.Series(np.where(filled, distance / day["Open"], -np.sign(gap) * (day["Close"] / day["Open"] - 1)), index=gap.index)
daily = pd.Series(0.0, index=prices.index[1:])
daily.loc[trade.index] = trade

value = pd.DataFrame({
    "Before costs": 100 * (1 + daily).cumprod(),
    "After 0.01% a round trip": 100 * (1 + daily - (daily.index.isin(trade.index) * 0.0001)).cumprod(),
}).resample("ME").last()
win_rate, average_win, average_loss = filled.mean(), trade[filled].mean(), trade[~filled].mean()
```
{% endcapture %}
{% include ft-chart.html id="gfl-trade" src="/assets/data/article-charts.json" label="Value of 100 dollars that faded every opening gap of IVV, before costs and after a cost of a hundredth of a percent a round trip, May 2000 to December 2025" code=code_trade mcp="What were the daily Open, High, Low and Close of IVV from 3 to 31 August 2015?" %}

**The trade won on 63% of the days, and $100 put into it in May 2000 was worth about $89 at the end of 2025 before any costs.** A win was capped at the size of the gap, about 0.3% on average. A loss had no such cap and averaged about 0.5%, because the days on which the price did not come back were often days on which it kept moving away.

With a cost of just 0.01% for each round trip, about the bid-ask spread of the fund, the $100 shrank to about $47. Its worst month was March 2020, while the pandemic spread and the fund opened more than 2% away from its previous close on more than half the trading days. The trade lost a tenth of its value that month.

This is the textbook point about hit rates. How often a trade wins says little until it is set against how much it wins and loses, and here the extra pull back was too small to pay for the days that ran the other way.

## The Busiest Funds' Price Records Flattered the Trade

The first trap is the fund. Run on SPY itself, the same trade earned about 14% a year from 2008, the year the financial crisis broke, to 2025 before costs, a result that would make anyone look twice. IVV and VOO hold the same shares and earned about nothing. The same happened with the Russell 2000: IWM, the busier fund, earned about 10% a year, and VTWO, the quieter one with the same index, lost money:

{% capture code_funds %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

funds = ["IVV", "VOO", "DIA", "QQQ", "VTWO", "SPY", "IWM"]
toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

historical = toolkit.get_historical_data(period="daily")
historical.index = historical.index.to_timestamp()


def per_year(returns):
    days = (returns.index[-1] - returns.index[0]).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


result = {}
for fund in funds:
    prices = historical.xs(fund, axis=1, level=1).dropna(subset=["Open", "Close"])
    prices = prices[(prices["Open"] > 0) & (prices["High"] >= prices["Low"])]
    previous = prices["Close"].shift(1) - prices["Dividends"].fillna(0)
    gap = (prices["Open"] / previous - 1).dropna()
    gap = gap[gap.abs() > 1e-9]
    day, reference = prices.loc[gap.index], previous.loc[gap.index]
    distance = (day["Open"] - reference).abs()
    tolerance = 1e-6 * day["Open"]
    filled = np.where(gap > 0, day["Low"] <= reference + tolerance, day["High"] >= reference - tolerance)
    daily = pd.Series(0.0, index=prices.index[1:])
    daily.loc[gap.index] = np.where(filled, distance / day["Open"], -np.sign(gap) * (day["Close"] / day["Open"] - 1))
    early, late = daily.loc[:"2007-12-31"], daily.loc["2008-01-01":]
    result[fund] = {"To 2007": per_year(early) if len(early) > 500 else np.nan, "2008 to 2025": per_year(late)}
result = pd.DataFrame(result).T
```
{% endcapture %}
{% include ft-chart.html id="gfl-funds" src="/assets/data/article-charts.json" label="Return a year of fading every opening gap, before costs, in seven US index funds, to 2007 and from 2008 to 2025" code=code_funds mcp="What were the daily Open, High, Low and Close of SPY and IVV from 15 to 19 September 2008?" %}

**Only the two busiest funds made the trade look profitable, and their quieter twins with the same shares did not.** Funds that hold the same shares cannot really move apart by that much within a day. What differs is the record: on 348 days from 2000 the recorded low or high of SPY touched its previous close while that of IVV did not, against 69 days the other way round. On 15 September 2008, the day Lehman Brothers filed for bankruptcy, SPY's recorded high came back to within 0.4% of its previous close, and IVV's only to within 1.2%. My reading is that the busiest funds collect stray trades at odd prices, which a backtest counts as fills and a trader could hardly have had.

The second trap is the period. Before 2008 the funds disagreed widely: DIA and QQQ earned 12% and 22% a year on paper, while IVV lost 3%. Those were years of wide spreads, and until 2001 prices moved in eighths and sixteenths of a dollar, so a round trip cost far more than 0.01%. A result that swings that much from one fund to the next is not one to build on.

The third trap is the definition. Edwards and Magee meant a true gap, with the open beyond the whole range of the day before. Counted that way, SPY got back to its previous close the same day on 53% of such days, against 44% for the mirror level. The pull is a little larger, but the picture is the same. Tests on index levels need the most care of all: in the S&P 500 index data the opening value equalled the previous close on nearly every day from 1996 to 2005, so a gap there is often an artefact of how the open was recorded. A study of the Dow, the S&P 500 and the Nasdaq from 1928 found that index prices on a gap day tended to move further in the direction of the gap, and that gaps did not tend to get filled.[^psgw]

## What This Means for a Trader

I would read a gap fill as mostly the size of a day's range. From 1993 to 2025, SPY got back to its previous close after about two in three gaps, and a level just as far away on the other side was reached after three in five. The difference, a small pull back on the day of the gap, showed up in every fund I tested. It did not make money once the days on which the price kept going were counted, and in a fund with a clean price record the trade lost money even before costs.

For execution that is still useful to know. A limit order at the previous close will be filled on most gap days, about as often as the day's volatility says it should, and a little more. Next to that, anyone testing an intraday rule on the busiest funds should run it on a twin that holds the same shares as well. If the result only shows up in one of them, it is in the data, not in the market.

What would change my mind is a fund with a clean record in which the trade keeps earning more than its costs for a decade. In the funds I tested, the pull back was too small for that, and it was gone within a week.

[^em]: [Robert D. Edwards, John Magee and W. H. C. Bassetti, Technical Analysis of Stock Trends, ninth edition (first edition 1948), chapter on gaps](https://archive.org/details/technical-analysis-of-stock-trends-9th){:target="_blank"}
[^psgw]: [Alex Plastun, Xolani Sibande, Rangan Gupta and Mark E. Wohar, Price Gap Anomaly in the US Stock Market: The Whole Story, North American Journal of Economics and Finance 52, 2020](https://doi.org/10.1016/j.najef.2020.101177){:target="_blank"}

### Data and method

**Source:** daily open, high, low and close of SPY from February 1993, IVV and IWM from May 2000, DIA from January 1998, QQQ from March 1999, and VOO and VTWO from September 2010, via Yahoo Finance. All data runs to 31 December 2025.

**How the series is built:** a gap is the move from the previous close to the open. On days when a fund goes ex-dividend, the previous close is lowered by the dividend, so the drop in price that the dividend causes does not count as a gap down. A gap up is filled when the day's low reaches the previous close, a gap down when the day's high does. The mirror level is as far from the open as the previous close, on the other side. Prices are compared with a tolerance of a millionth of the open, so rounding in the data does not decide a touch. Days without a gap are left out.

**What I did to it:** the later fills count only gaps with at least 252 trading days after them, up to the end of 2024. The trade sells a gap up or buys a gap down at the open and closes at the previous close if it is reached, otherwise at the close. It holds cash at no interest on other days, and the cost in the trade chart is 0.01% for each round trip. I did not use the S&P 500 index itself, because its recorded open equals the previous close on most days from 1996 to 2005. When I say a difference could be chance or is too large to be chance, I mean a t-value below or well above 2. The values are in the notes of the charts.

**Limits:** daily data shows whether a price was reached, not when in the day or in which order. A limit order at the previous close is assumed to be filled when the price touches it, which flatters the trade. Requiring SPY to trade one tick through the close lowers its gain from 2008 from about 5.7 to 4.4 basis points a day. The results are for large US index funds only, where the trading is heaviest, and say little about single shares, futures or currencies.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the daily prices of each fund. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Robert Edwards and John Magee, [Technical Analysis of Stock Trends](https://archive.org/details/technical-analysis-of-stock-trends-9th){:target="_blank"}, whose chapter on gaps sets out the different kinds of gap and what the chartists of their day believed about them. Guglielmo Maria Caporale and Alex Plastun, [Price Gaps: Another Market Anomaly?](https://doi.org/10.1080/10293523.2017.1333563){:target="_blank"} (Investment Analysts Journal, 2017), a test of gaps in shares, currencies and commodities from 2000 to 2015 that found most of them consistent with an efficient market, except in currencies. On this site, [Do Stocks Earn Their Returns Overnight?](/articles/overnight-vs-intraday-returns), on the same split of SPY's day into the night and the trading hours.

{% include ft-charts-script.html %}
