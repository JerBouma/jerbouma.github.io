---
title: "The VVIX Tested: It Moved With Stress, Not Ahead of It"
seo_title: "VVIX Tested: Does Volatility of Volatility Warn of Stress? 2007 to 2025"
date: 2037-08-18 15:00:00 +0200
last_modified_at: 2037-08-18
permalink: /articles/vvix-volatility-of-volatility
excerpt: "From 2007 to 2025 the VVIX, the volatility of the VIX, moved on the same day as the VIX and not before it. On its own a high VVIX made a jump in the VIX no more likely; about 15% of days were followed by one whatever its level."
description: "The VVIX tested, 2007 to 2025: the volatility of the VIX rose with stress on the same day, gave no warning on its own and added only a little next to the VIX."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The VVIX measures how much options expect the VIX itself to swing, and traders often watch it as an early warning that calm markets are about to turn. I tested whether it warned of anything the VIX did not already show."
key_points:
  - "The VVIX moved with the VIX on the same day, with a correlation of 0.80, and its move on the day before said nothing about the VIX's next move."
  - "On its own a high VVIX made a jump in the VIX no more likely: about 15% of days were followed by one, whatever the VVIX's level."
  - "At the same level of the VIX, a higher VVIX came with more jumps from 2012 (19% of days against 12%), a borderline result, with no such gap before 2012."
cover:
  image: /assets/images/articles/vvix-volatility-of-volatility/cover.jpg
  alt: "A gilded brass mantel clock built as a small steam locomotive, with a clock face in the cab and a barometer dial on the boiler, on a black stone base in a museum case."
  credit: "Late Qing gilded brass barometer clock, National Museum of China, photo by Gary Todd, CC0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Late_Qing_Gilded_Brass_Barometer.jpg"
  position: "50% 45%"
  creator: "Gary Todd"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 16 March 2020, the day the S&P 500 had its worst fall since the crash of 1987 as the pandemic closed down the economy, the VVIX closed at 207.6. That was its highest close from 2007 to 2025, more than twice its average of 94. The VVIX is the volatility of the VIX: how much options on the VIX expect the VIX itself to swing over the next month.

Does the VVIX warn of stress before the VIX shows it? Over these 19 years it did not. It moved on the same day as the VIX, and on its own a high VVIX made a jump in the VIX no more likely. Only next to the VIX, and only from 2012, did a higher VVIX come with somewhat more jumps, and even that could be chance. Volatility itself can be forecast to a good degree, because it clusters, and the VIX is a good guide to whether a calm or a turbulent month comes next. The question here is narrower, whether a measure of how unsure the market is about the VIX adds a warning of its own. The test uses Cboe's VVIX and VIX, daily from January 2007 to December 2025.

## The VVIX Rose in Every Crisis, but Not by the Same Amount

The VIX measures how much S&P 500 options expect the index to swing over the next 30 days, as a rate a year: a VIX of 20 means swings of about 20% a year. The VVIX applies the same calculation to options on the VIX. Cboe introduced it in 2012, in a paper called [Double the Fun with CBOE's VVIX Index](https://cdn.cboe.com/resources/indices/documents/vvix-termstructure.pdf){:target="_blank"}, and calculated its values back to 2006. A VVIX of 100 means the options expect the VIX to swing by about 100% a year, or about 29% in a month. The two moved together, but the size of their peaks did not match:

{% capture code_levels %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^VVIX", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = prices[["^VVIX", "^VIX"]].dropna()

# the last trading day of each week
last_days = data.index.to_series().groupby(pd.Grouper(freq="W-FRI")).max().dropna()
weekly = data.loc[last_days.values]
yearly_average = data.resample("YE").mean()
highest = data.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="vvx-levels" src="/assets/data/article-charts.json" label="The VVIX and the VIX, weekly, 2007 to 2025" code=code_levels mcp="Using Cboe's VVIX ^VVIX and the VIX ^VIX from Yahoo Finance, from January 2007 to 31 December 2025, what were the yearly averages of both, and on which days did each reach its highest close in 2008 and over the whole period?" %}

**In 2008 and 2009 the VVIX averaged about 80, lower than in the calm year of 2017, while the VIX averaged about three times its 2017 level.**

In the autumn of 2008, after Lehman Brothers collapsed, the VIX reached 81 and the VVIX only 135. In March 2020 the VIX reached about the same height, and the VVIX went past 200. My reading is that the VVIX measures how unsure the market is about where the VIX goes next, and that is not the same as how high the VIX is. During the long financial crisis the VIX stayed high for months and became, in a way, expected. In a sudden shock that comes out of a calm market, the next move of the VIX is far harder to guess. The data shows the difference in size, not the reason for it.

## It Moved on the Same Day as the VIX, Not Before

The idea behind the VVIX as an early warning is that options traders start to pay for protection against a jump in the VIX before the jump comes. If that were so, the VVIX would rise a day or a few days before the VIX. A correlation measures how closely two series move together, from 1 when they always move in step to 0 when they are unrelated. For the daily changes of the two indices, the timing is clear:

{% capture code_lags %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^VVIX", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = prices[["^VVIX", "^VIX"]].dropna()
changes = np.log(data).diff()

# lag below zero: the VVIX's change that many days before the VIX's
correlations = pd.Series({lag: changes["^VVIX"].shift(-lag).corr(changes["^VIX"]) for lag in range(-5, 6)})
```
{% endcapture %}
{% include ft-chart.html id="vvx-lags" src="/assets/data/article-charts.json" label="Correlation of daily changes in the VVIX with daily changes in the VIX, from five days before to five days after" code=code_lags mcp="Using Cboe's VVIX ^VVIX and the VIX ^VIX from Yahoo Finance, from January 2007 to 31 December 2025, what is the correlation of the daily log changes of the two on the same day, and of the VVIX's change one to five days before the VIX's change?" %}

**On the same day the correlation was 0.80. On the day before, and on each of the five days before, it was about zero.**

So a rise in the VVIX came together with the rise in the VIX, and a rise in the VVIX on one day said nothing about the VIX on the next. The same held from one week to the next. Cboe wrote the same when it introduced the index: the prices behind the VVIX tended to surge at the same time as the VIX.

## On Its Own, a High VVIX Did Not Make a Jump More Likely

The daily changes could hide a slower warning, a VVIX that sits high for weeks before a jump. To test that, I call it a jump in the VIX when, on some close in the next 21 trading days, about a month, the VIX stands at least 50% above where it was. About 15% of all days were followed by one. Grouped by the level of the VVIX, the share hardly changed:

{% capture code_alone %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^VVIX", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = prices[["^VVIX", "^VIX"]].dropna()
vix = data["^VIX"]

# a jump: the highest close of the next 21 trading days at least 50% above the day's close
highest_ahead = vix[::-1].rolling(21).max()[::-1].shift(-1)
data["rise"] = highest_ahead / vix - 1
data["jump"] = data["rise"] >= 0.5
sample = data.iloc[:-21]

fifths = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
by_vvix = sample.groupby(pd.qcut(sample["^VVIX"], 5, labels=fifths), observed=True)["jump"].mean()

# the same without the financial crisis and the spring of 2020
calm = sample.drop(sample.loc["2008-09":"2009-06"].index).drop(sample.loc["2020-02":"2020-06"].index)
by_vvix_without_crises = calm.groupby(pd.qcut(calm["^VVIX"], 5, labels=fifths), observed=True)["jump"].mean()

# the ten largest jumps, at least 60 days apart, and the VVIX's average over the month before each
pick, largest = sample.copy(), {}
for _ in range(10):
    day = pick["rise"].idxmax()
    position = data.index.get_loc(day)
    largest[day] = data["^VVIX"].iloc[position - 21:position].mean()
    pick = pick.drop(pick.loc[day - pd.Timedelta(days=60):day + pd.Timedelta(days=60)].index)
```
{% endcapture %}
{% include ft-chart.html id="vvx-alone" src="/assets/data/article-charts.json" label="Share of days followed by a jump in the VIX, by the level of the VVIX, and the VVIX before the ten largest jumps" code=code_alone mcp="Using Cboe's VVIX ^VVIX and the VIX ^VIX from Yahoo Finance, January 2007 to 31 December 2025, group the days in fifths by the VVIX close. In each fifth, what share of days was followed within 21 trading days by a VIX close at least 50 percent above that day's close?" %}

**Whatever the level of the VVIX, between 13% and 17% of days were followed by a jump in the VIX.**

The largest jumps tell the same story. Before the ten largest, among them the start of the pandemic in February 2020, the rush out of yen-funded trades after the Bank of Japan raised rates in the summer of 2024 and the tariff shock of April 2025, when the United States announced broad new import tariffs, the VVIX's average over the month before was above its median six times and in its top fifth only once, ahead of the tariff shock. That is about what chance alone would give: five and two. The jump of August 2024 began with the VIX at 12 and the VVIX well below its median, in a market that looked calm by both measures. Leaving out the financial crisis and the spring of 2020 changes nothing: the share stays between 13% and 16% in every fifth.

## Next to the VIX, a Higher VVIX Helped a Little, and Only From 2012

The VVIX and the VIX move together, so the fairer question is whether the VVIX adds something at the same level of the VIX. That matters, because a jump of 50% is far more common from a low VIX than from a high one. Within each fifth of days by the VIX, the days with the higher half of the VVIX can be set against those with the lower half:

{% capture code_paired %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^VVIX", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = prices[["^VVIX", "^VIX"]].dropna()
vix = data["^VIX"]
highest_ahead = vix[::-1].rolling(21).max()[::-1].shift(-1)
data["jump"] = highest_ahead / vix - 1 >= 0.5
# the VVIX against its own average of the year before
data["relative"] = data["^VVIX"] / data["^VVIX"].rolling(252).mean()
sample = data.iloc[:-21]
relative = sample.loc["2012":].assign(**{"^VVIX": sample.loc["2012":, "relative"]})

fifths = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
results = {}
for period, part in {"2007 to 2025": sample, "From 2012": sample.loc["2012":], "2007 to 2011": sample.loc[:"2011"], "From 2012, against its year": relative}.items():
    part = part.copy()
    part["vix_fifth"] = pd.qcut(part["^VIX"], 5, labels=fifths)
    # within each fifth by the VIX: the VVIX above or below that group's median
    part["higher_vvix"] = part.groupby("vix_fifth", observed=True)["^VVIX"].transform(lambda s: s > s.median())
    results[period] = part.groupby(["vix_fifth", "higher_vvix"], observed=True)["jump"].mean().unstack()
```
{% endcapture %}
{% include ft-chart.html id="vvx-paired" src="/assets/data/article-charts.json" label="Share of days followed by a jump in the VIX after a higher or lower VVIX, at the same level of the VIX" code=code_paired mcp="Using Cboe's VVIX ^VVIX and the VIX ^VIX from Yahoo Finance, January 2012 to 31 December 2025, group the days in fifths by the VIX close and split each fifth at its median VVIX. What share of days in each half was followed within 21 trading days by a VIX close at least 50 percent above that day's close?" %}

**From 2012 a jump followed 19% of the days with the higher VVIX and 12% of those with the lower, at the same level of the VIX.**

It is the one place in this test where the VVIX added something, and it is borderline: on daily data it is just large enough not to be chance, on month-end readings alone just short of it. In the five years before, when the VVIX was calculated back and nobody could watch it, there was no such gap. Over the whole period, 18% against 13%, it could simply be chance. From 2012 the gap also disappears when the VVIX is measured against its own average of the year before, which allows for its level drifting from about 80 in the financial crisis to well over 100 in 2020 and 2021: then the days with the higher VVIX were followed by a jump slightly less often, 14% against 17%. So the edge is small and uncertain. It also showed up only after the index was published, where most market patterns go the other way and weaken once they are known.

## The VVIX-to-VIX Ratio Mostly Measures a Calm VIX

A popular way to read the two together is the ratio of the VVIX to the VIX: a nervous VVIX next to a sleepy VIX would mean that options traders see trouble that the VIX doesn't show yet. The ratio's highest close came on 3 January 2018, with the VIX at 9, a month before the VIX [more than doubled in a day in February 2018](/articles/volmageddon-2018). Grouped by the ratio, the share of days followed by a jump looks very much like the same grouping by the VIX alone, with the order turned around:

{% capture code_ratio %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^VVIX", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = prices[["^VVIX", "^VIX"]].dropna()
vix = data["^VIX"]
highest_ahead = vix[::-1].rolling(21).max()[::-1].shift(-1)
data["jump"] = highest_ahead / vix - 1 >= 0.5
data["ratio"] = data["^VVIX"] / vix
sample = data.iloc[:-21]

fifths = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
by_ratio = sample.groupby(pd.qcut(sample["ratio"], 5, labels=fifths), observed=True)["jump"].mean()
by_vix = sample.groupby(pd.qcut(sample["^VIX"], 5, labels=fifths), observed=True)["jump"].mean()
ratio_against_vix = np.log(sample["ratio"]).corr(-np.log(sample["^VIX"]))

# the trader's rule: the VIX below 20 with the VVIX in its top fifth
calm = sample[sample["^VIX"] < 20]
nervous = calm["^VVIX"] >= sample["^VVIX"].quantile(0.8)
rule = {"Nervous VVIX": calm[nervous]["jump"].mean(), "Other calm days": calm[~nervous]["jump"].mean()}
```
{% endcapture %}
{% include ft-chart.html id="vvx-ratio" src="/assets/data/article-charts.json" label="Share of days followed by a jump in the VIX, by the VVIX-to-VIX ratio and by the VIX" code=code_ratio mcp="Using Cboe's VVIX ^VVIX and the VIX ^VIX from Yahoo Finance, January 2007 to 31 December 2025, group the days in fifths by the ratio of the VVIX to the VIX and, separately, in fifths by the VIX. In each fifth, what share of days was followed within 21 trading days by a VIX close at least 50 percent above that day's close?" %}

**The days with the highest ratio were followed by a jump 23% of the time, and the days with the lowest VIX 22% of the time.**

The ratio is high mostly because the VIX is low, and a low VIX has more room to jump by half. Next to that, the trader's version of the rule, a VIX below 20 with the VVIX in its top fifth, was followed by a jump on 23% of such days against 18% on the other calm days. That gap could simply be chance. Anyone who backtests the ratio should check it against the VIX alone first, because most of what it finds is already in the VIX.

## What This Means for a Risk Manager

From 2007 to 2025 the VVIX was a good record of how unsure the market was about the VIX, and a poor early warning. It rose on the same day as the VIX, before the largest jumps it was about as often high as chance would give, and at the same level of the VIX it added a little, and only from 2012. None of that goes against the textbook: volatility clusters, and the VIX itself said a lot about how turbulent the next month would be, as [the test of the variance risk premium](/articles/variance-risk-premium) showed. The VVIX did show that a crisis like 2008, when the VIX stays high for months, is a different kind of stress from a sudden jump out of calm, as in 2018 or 2020. For a risk manager that makes the VVIX useful to price and hedge positions in VIX options and futures, where it sets the cost, more than as a signal to cut risk in a portfolio of shares. That reading would change if, over more years, a high VVIX at a given VIX kept being followed by more jumps, and the paired comparison above is the test to repeat.

### Data and method

**Source:** Cboe's VVIX and VIX indices, daily closes, via Yahoo Finance. Yahoo Finance has the VVIX from 3 January 2007; Cboe introduced it in 2012 and calculated it back to 2006. Data to 31 December 2025.

**How the series is built:** the VVIX is calculated with the VIX method from the prices of a range of VIX options and gives the volatility those options expect for the VIX's 30-day forward value over the next 30 days, as a rate a year. The VIX does the same with S&P 500 options for the index.

**What I did to it:** a jump in the VIX is a close within the next 21 trading days at least 50% above the day's close; the last 21 days of 2025 are left out, because their month is not complete. Fifths are taken over all days from 2007 to 2025, or over the period of the tab. The ten largest jumps are the largest rises within 21 days, at least 60 days apart, and the VVIX before them is its average over the 21 trading days before the jump began. The statistics behind "could simply be chance" are in the chart notes: regressions with errors that allow for the overlapping months, and a check with month-end days only.

**Limits:** daily windows overlap, so the 4,759 days hold only about 100 separate stretches followed by a jump and a few crises weigh heavily. A jump of 50% is a relative measure, and a different threshold or window would shift the shares a little. The years before 2012 are calculated back, which helps the test of what the VVIX would have told before anyone watched it, but leaves only five years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches Cboe's indices. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Cboe, [Double the Fun with CBOE's VVIX Index](https://cdn.cboe.com/resources/indices/documents/vvix-termstructure.pdf){:target="_blank"} (2012), the paper that introduced the index; Darien Huang, Christian Schlag, Ivan Shaliastovich and Julian Thimme, [Volatility-of-Volatility Risk](https://doi.org/10.1017/S0022109018001436){:target="_blank"} (Journal of Financial and Quantitative Analysis, 2019), on the VVIX as a priced risk in index and VIX options; and [the test of VIX futures](/articles/vix-futures-contango), on what holding the VIX through its futures cost.

{% include ft-charts-script.html %}
