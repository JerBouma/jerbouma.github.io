---
title: "VIX Term Structure Tested: The Upward Slope Was a Premium"
seo_title: "VIX Term Structure Tested: Implied Volatility Curve, 2006 to 2025"
date: 2037-07-07 15:00:00 +0200
last_modified_at: 2037-07-07
permalink: /articles/volatility-term-structure
excerpt: "From 2006 to 2025 the S&P 500's implied volatility rose with time to expiry on about nine days in ten. On those days the curve priced about 21 for the months ahead, and the VIX came in near 19."
description: "The VIX term structure tested, 2006 to 2025: an upward curve priced more volatility than came, and an inverted one got the direction right, though not the pace after Lehman."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Options on the S&P 500 price volatility for every horizon, from a week to a year. If the market expects volatility to return to normal, that curve is a forecast. I tested how good a forecast it was."
key_points:
  - "From July 2006 to December 2025 three-month implied volatility stood above the VIX on about nine days in ten, and the curve turned upside down mainly when the S&P 500 was 10% or more below its high."
  - "On days with an upward curve it priced a VIX of about 21 for the second and third month, and the VIX came in near 19, lower than priced on eight days in ten."
  - "When the curve was inverted the VIX came in below what it priced in 50 of 60 spells. After Lehman's collapse it priced about 44 for the months ahead, and the VIX came in near 49."
cover:
  image: /assets/images/articles/volatility-term-structure/cover.jpg
  alt: "A painting of a straight country road lined with tall, thin trees that runs into the distance towards a village church under a wide cloudy sky."
  credit: "The Avenue at Middelharnis, Meindert Hobbema, 1689, public domain (National Gallery, London, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Meindert_Hobbema_001.jpg"
  position: "50% 60%"
  creator: "Meindert Hobbema"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 16 March 2020, in the week the pandemic closed offices and borders across the United States, the VIX closed at 82.7, its highest close in data back to 1990. On the same day Cboe's three-month index of S&P 500 implied volatility closed at 67.7. The options market was pricing a calmer spring than the week it was in.

That gap between short and long implied volatility is the volatility term structure, and it has a textbook reading: volatility returns to its average, so the longer-dated price should sit between the current level and that average. If that is all it holds, the curve is a forecast of where the VIX goes next. Was it? It got the direction right, but on the nine days in ten when the curve sloped upward it priced about two points more volatility than came. That extra is what option sellers charge for insurance. This matters to anyone who calibrates a risk model to implied volatility or reads an upward curve as a sign that risk is building. The test covers Cboe's S&P 500 volatility indices from July 2006 to December 2025, and the VIX alone back to 1990.

## The VIX Went Back to Its Average After Every Spike

The VIX is the volatility a year that S&P 500 options price for the next 30 days, worked out by Cboe from the prices of those options. A VIX of 20 means the market prices swings of about 20% a year. Its spikes came with the crises everyone remembers, and each one faded:

{% capture code_vix %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="1990-01-01", end_date="2025-12-31", api_key=API_KEY)

implied_volatility = economics.get_implied_volatility(markets="US Equity")
vix = implied_volatility["US Equity"]["1M"].dropna() * 100
vix.index = pd.to_datetime(vix.index.astype(str))

weekly = vix.resample("W-FRI").last().dropna()
average = vix.mean()

# after each first close above 30, the trading days until the VIX was halfway back to its average
above = vix > 30
crossings = vix.index[above & ~above.shift(1, fill_value=False)]
halfway, back_by = {}, None
for day in crossings:
    if back_by is not None and day < back_by:
        continue
    target = average + (vix.loc[day] - average) / 2
    later = vix.loc[day:][vix.loc[day:] <= target]
    if len(later):
        halfway[day] = vix.index.get_loc(later.index[0]) - vix.index.get_loc(day)
        back_by = later.index[0]
halfway = pd.Series(halfway)
median_days = halfway.median()
```
{% endcapture %}
{% include ft-chart.html id="vts-vix" src="/assets/data/article-charts.json" label="The VIX, weekly closes, 1990 to 2025, with its average" code=code_vix mcp="Using Cboe's VIX from the implied volatility of US Equity, what were its weekly closes from January 1990 to December 2025, its average over the whole period and its highest close?" %}

**From 1990 to 2025 the VIX averaged about 19, and after it first closed above 30 it was usually halfway back within two weeks. After Lehman it took about nine months.**

In the autumn of 1998, when the hedge fund Long-Term Capital Management had to be rescued, after Lehman Brothers collapsed in September 2008 and in the pandemic of 2020, the VIX went far above its average and came back down, in weeks after most spikes and in months after the worst. Jeremy Stein built a theory of the curve on that habit in 1989.[^stein] If volatility returns to its average, an option that runs for a year should price less of a spike than an option that runs for a month, because most of the spike is expected to be gone by then. In calm times it works the other way: a short option prices the low volatility of the moment and a long one prices some return to the average. The curve should slope down in a storm and up in calm weather. Stein also tested it on S&P 100 options and found that long-dated options moved more with the short end than mean reversion justified, which he called an overreaction.

## The Curve Sloped Up in Calm Markets and Flattened in a Sell-Off

Cboe publishes the same index for several horizons: 9 days, 30 days (the VIX), three months, six months and a year. Read together they form a curve, much like the yield curve for interest rates. Most of the time it rose with the horizon, and when the S&P 500 had fallen at least 10% from its high, the market's usual line for a correction, it flattened out:

{% capture code_curve %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="2006-07-17", end_date="2025-12-31", api_key=API_KEY)
implied_volatility = economics.get_implied_volatility(markets="US Equity")["US Equity"] * 100
implied_volatility.index = pd.to_datetime(implied_volatility.index.astype(str))

# the 3-month index (VIX3M) and the S&P 500
toolkit = Toolkit(["^VIX3M", "^GSPC"], api_key=API_KEY, start_date="1990-01-02", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

curve = pd.DataFrame({
    "9 days": implied_volatility["9D"],
    "1 month": implied_volatility["1M"],
    "3 months": prices["^VIX3M"],
    "6 months": implied_volatility["6M"],
    "1 year": implied_volatility["1Y"],
}).dropna().loc["2011-01-01":]

# stress: the S&P 500 at least 10% below its highest close so far
drawdown = prices["^GSPC"] / prices["^GSPC"].cummax() - 1
stress = drawdown.reindex(curve.index).ffill() <= -0.10
average_curve = curve.groupby(stress).mean()

# the 3-month index minus the VIX, weekly, from July 2006
gap = (prices["^VIX3M"] - implied_volatility["1M"]).dropna().loc["2006-07-17":]
gap_weekly = gap.resample("W-FRI").last()
```
{% endcapture %}
{% include ft-chart.html id="vts-curve" src="/assets/data/article-charts.json" label="Average S&P 500 implied volatility by time to expiry in calm and stress, 2011 to 2025, and the 3-month index minus the VIX, 2006 to 2025" code=code_curve mcp="Using Cboe's S&P 500 implied volatility for US Equity at 9 days, 1 month, 6 months and 1 year, the 3-month index ^VIX3M and the S&P 500 ^GSPC, what was the average implied volatility at each horizon from January 2011 to December 2025 on days with the S&P 500 less than 10 percent below its highest close and on the other days, and how did ^VIX3M minus the VIX move each week from July 2006 to December 2025?" %}

**From July 2006 to December 2025 the three-month index stood above the VIX on about nine days in ten.**

In calm markets the curve rose from about 16 for one month to 21 for a year. With the S&P 500 in a correction it started near 25 and rose far less.

It turned fully upside down, with the VIX above the three-month index, on about a fifth of the stress days and on one day in fifteen otherwise. The deepest inversions came in the weeks after Lehman's collapse, in August 2011 when S&P downgraded the United States' credit rating, in the pandemic and in April 2025, when new US tariffs set off a sell-off. That fits the textbook: a sell-off lifts the near end, and the far end prices a return to normal. The question is whether the curve's shape also told you how far the VIX would move.

## An Upward Curve Priced More Volatility Than Came

The curve can be turned into a forecast. The three-month index prices the volatility of the next three months, and the VIX that of the first. What is left is the volatility the market prices for the second and third month. If the curve is only a forecast, the VIX should on average come in at that level when those months arrive. It came in lower on upward curves, and about where priced on inverted ones:

{% capture code_test %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="2006-07-17", end_date="2025-12-31", api_key=API_KEY)
implied_volatility = economics.get_implied_volatility(markets="US Equity")["US Equity"] * 100
implied_volatility.index = pd.to_datetime(implied_volatility.index.astype(str))

toolkit = Toolkit(["^VIX3M"], api_key=API_KEY, start_date="2006-07-17", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
vix3m = toolkit.get_historical_data()["Close"].squeeze()
vix3m.index = pd.to_datetime(vix3m.index.astype(str))


def priced_and_came(short, long, months):
    both = pd.concat([short, long], axis=1, keys=["short", "long"]).dropna()
    variance_short, variance_long = both["short"] ** 2, both["long"] ** 2
    # the volatility priced for months 2 to `months`, and the VIX when those months came
    priced = np.sqrt(((months * variance_long - variance_short) / (months - 1)).clip(lower=0))
    came = np.sqrt(sum(variance_short.shift(-21 * k) for k in range(1, months)) / (months - 1))
    test = pd.DataFrame({"VIX on the day": both["short"], "Priced": priced, "Came": came, "Inverted": both["short"] > both["long"]})
    return test.dropna().groupby("Inverted").mean()


three_months = priced_and_came(implied_volatility["1M"], vix3m, 3)
six_months = priced_and_came(implied_volatility["1M"].loc["2008-01-01":], implied_volatility["6M"], 6)
```
{% endcapture %}
{% include ft-chart.html id="vts-test" src="/assets/data/article-charts.json" label="Implied volatility priced for the months ahead against the VIX that followed, by the shape of the curve, 2006 to 2025" code=code_test mcp="Using the VIX from Cboe's US Equity implied volatility and the 3-month index ^VIX3M from July 2006 to December 2025, what volatility did the two imply each day for the second and third month, the square root of 3 times VIX3M squared minus VIX squared over 2, and what was the VIX when those months came, averaged separately over days with the VIX below and above VIX3M?" %}

**On days with an upward curve it priced a VIX of about 21 for the second and third month, and the VIX came in near 19.**

The VIX came in below the price on eight days in ten, and the gap is too large to be chance. The six-month curve, from 2008, shows the same thing: it priced about 23 and the VIX came in near 19. Most of the gap comes from 2010 onwards. Up to 2009 the upward curve priced only about half a point more than came, a gap that could simply be chance. So most of an upward slope was a premium, and only a small part an expected rise in volatility. Whoever sells a longer option takes on the risk that a crisis arrives before it runs out, and asks to be paid for that. It is the same premium [the VIX itself carries over the volatility that follows](/articles/variance-risk-premium), and it grows with the horizon. Travis Johnson found this in 2017 with a different method: the slope of the VIX curve says more about the price of volatility risk than about expected changes in the VIX.[^johnson]

On inverted days the curve did better. The VIX stood at about 33, the curve priced about 29 for the months ahead and the VIX came in at about 28. The direction was right, and the small miss could simply be chance. Stein's mean reversion is the part of the theory that held.

## In 2008 the Fall Came Months Later

The inverted days are fewer than they look. There were 541 of them, but they fell in 60 separate spells, and the five longest hold over two-fifths of the days. In 50 of the spells the VIX came in below what the curve priced. The longest spell was the exception. After Lehman Brothers collapsed, the curve kept pricing a calmer few months ahead, and the VIX did fall, but far less than priced. Split the inverted days in two and the result turns around:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="2006-07-17", end_date="2025-12-31", api_key=API_KEY)
vix = economics.get_implied_volatility(markets="US Equity")["US Equity"]["1M"] * 100
vix.index = pd.to_datetime(vix.index.astype(str))

toolkit = Toolkit(["^VIX3M"], api_key=API_KEY, start_date="2006-07-17", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
vix3m = toolkit.get_historical_data()["Close"].squeeze()
vix3m.index = pd.to_datetime(vix3m.index.astype(str))

both = pd.concat([vix, vix3m], axis=1, keys=["VIX", "VIX3M"]).dropna()
priced = np.sqrt((3 * both["VIX3M"] ** 2 - both["VIX"] ** 2) / 2)
came = np.sqrt((both["VIX"].shift(-21) ** 2 + both["VIX"].shift(-42) ** 2) / 2)

test = pd.DataFrame({"VIX on the day": both["VIX"], "Priced": priced, "Came": came}).dropna()
inverted = test[both["VIX"] > both["VIX3M"]]
by_period = pd.DataFrame({
    "July 2006 to 2009": inverted.loc[:"2009-12-31"].mean(),
    "2010 to 2025": inverted.loc["2010-01-01":].mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="vts-periods" src="/assets/data/article-charts.json" label="Implied volatility priced by an inverted curve against the VIX that followed, July 2006 to 2009 and 2010 to 2025" code=code_periods mcp="Using the VIX from Cboe's US Equity implied volatility and the 3-month index ^VIX3M, on the days with the VIX above VIX3M, what was the average VIX, the volatility priced for the second and third month and the VIX when those months came, for July 2006 to December 2009 and for 2010 to December 2025 separately?" %}

**From 2010 to 2025 an inverted curve priced a VIX of about 28 for the months ahead and the VIX came in near 24. From 2006 to 2009 it priced about 32, and the VIX came in near 34.**

From 2010 the spikes were short: the eurozone crisis and the US downgrade in 2011, [the sell-off of February 2018](/articles/volmageddon-2018), when funds that bet on calm markets lost most of their value in two days, and the pandemic. The VIX fell faster than even the inverted curve expected, and that gap is too large to be chance. It fits Stein's overreaction: the far end rose more with the spike than the speed of the return justified. In the financial crisis it was the other way round. From Lehman's collapse to the following summer the curve priced about 44 for the months ahead, and the VIX came in near 49. That miss could still be chance, as it rests on one long spell, but it is the one a risk manager would remember. A model that took the inverted curve as its path for volatility would have been several points too high in most sell-offs after 2010 and too low in the worst one.

Two more things to keep in mind. These are index levels, which nobody can buy. A fund that holds VIX futures pays its own price for the curve every month, which is a different question from whether the curve forecast the VIX. And because the three-month index only starts in July 2006, the test holds one long crisis. One spell can't show whether the curve is usually too early in a long crisis or only was in 2008.

## What This Means for a Volatility Assumption

From 2006 to 2025 the S&P 500's implied volatility curve did what the theory of mean reversion says it should: it sloped up in calm markets, flattened or turned over in a sell-off, and an inverted curve pointed the right way. What it did not do was forecast the level. On upward curves the far end priced about two points more volatility than came, on eight days in ten, and that gap is the price of insurance against a crisis arriving before the option runs out. For a risk manager who calibrates a model to implied volatility, that means the far end of an upward curve holds a premium on top of the volatility the market expects, and taking it as the expectation overstates risk in calm years. For a portfolio manager, an upward curve is the normal state and no sign of risk building. An inverted curve came mostly with a sell-off already under way, and in 50 of 60 spells volatility fell back faster than priced. The exception was the longest crisis. What would change this reading is a long stretch in which the VIX rises to meet the upward curve, or a second 2008, with the VIX staying above an inverted curve for months.

[^stein]: [Jeremy Stein, Overreactions in the Options Market, Journal of Finance, 1989](https://doi.org/10.1111/j.1540-6261.1989.tb02635.x){:target="_blank"}
[^johnson]: [Travis L. Johnson, Risk Premia and the VIX Term Structure, Journal of Financial and Quantitative Analysis, 2017](https://doi.org/10.1017/S0022109017000825){:target="_blank"}

### Data and method

**Source:** Cboe's S&P 500 volatility indices: the VIX (30 days) from January 1990, the 9-day index from January 2011, the 6-month index from January 2008 and the 1-year index from January 2007, and the 3-month index (VIX3M) from 17 July 2006 via Yahoo Finance, whose values match Cboe's own series on every day both have from September 2009. The S&P 500 (^GSPC) via Yahoo Finance. Data to 31 December 2025.

**How the series is built:** each index is Cboe's implied volatility of S&P 500 options for a fixed horizon, in % a year, calculated from the prices of out-of-the-money calls and puts. A stress day is a day with the S&P 500 at least 10% below its highest close so far.

**What I did to it:** the volatility priced for the second and third month is the square root of (3 × VIX3M² − VIX²) / 2, worked in variances because volatilities don't add up over time. The VIX when those months came is the square root of the average of the squared VIX 21 and 42 trading days later. The six-month check does the same for months two to six with the VIX 21 to 105 trading days later, from January 2008. Days run from 17 July 2006 to the last day with two months of data after it. Because the days overlap, the averages are compared with standard errors that allow for that (Newey-West, 63 trading days, 126 for six months), and I call a gap too large to be chance from a t-value of about 2; the values are in the charts' notes. How fast the VIX went back: after each of the 50 times from 1990 to 2025 that it first closed above 30, the trading days until it was halfway back to its average over the whole period. Inverted days fall in spells, and a gap of more than ten trading days starts a new one.

**Limits:** the term structure starts in July 2006, so the test holds one long crisis and several short ones. The indices can't be bought: VIX futures and options have their own prices and costs. A single day's curve holds the forecast and the premium together; only the average over many days separates them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches Cboe's volatility indices and the S&P 500. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Travis L. Johnson, [Risk Premia and the VIX Term Structure](https://doi.org/10.1017/S0022109017000825){:target="_blank"} (Journal of Financial and Quantitative Analysis, 2017), on how the slope of the curve predicted the returns of variance swaps, VIX futures and S&P 500 straddles, and [the test of stock returns after VIX spikes](/articles/vix-spikes-stock-returns), on what the high end of the VIX meant for the S&P 500.

{% include ft-charts-script.html %}
