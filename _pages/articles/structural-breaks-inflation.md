---
title: "Structural Breaks in Inflation: Late or Unreliable at the Time"
seo_title: "Structural Breaks in Inflation: Bai-Perron Test, 1950 to 2025"
date: 2038-07-06 15:00:00 +0200
last_modified_at: 2038-07-06
permalink: /articles/structural-breaks-inflation
excerpt: "Looking back, a structural break test splits US inflation since 1950 into a low, a high and a low period. With only the years known at the time it was either years late or found as many breaks in made-up inflation that has none."
description: "Bai and Perron's structural break test on inflation in 16 countries, 1950 to 2025: clear regimes with hindsight, but at the time either years late or finding breaks in made-up series that have none."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Looking back, inflation seems to move in long regimes that begin and end with a break. The question for anyone who forecasts it is whether those breaks can be seen while they happen."
key_points:
  - "Looking back, US inflation averaged about 2% until 1968, close to 8% from 1969 to 1982 and about 3% since, and almost every rich country had its high-inflation period around the same years."
  - "With only the years known at the time, the slow version of the test saw the fall of inflation in the early 1980s eight years late."
  - "The fast version saw it within a year, but it found about as many breaks in made-up inflation that has none as in the real thing."
cover:
  image: /assets/images/articles/structural-breaks-inflation/cover.jpg
  alt: "Aerial photograph of a rocky headland over a deep blue sea, where flat layers of red sandstone lie across grey rock strata that stand almost upright."
  credit: "Hutton's unconformity at Siccar Point, Scotland, PawełS, July 2016, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Hutton%27s_unconformity_at_Siccar_Point,_Scotland.jpg"
  position: "50% 50%"
  creator: "PawełS"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

US consumer prices rose 3.5% a year on average from 1950 to 2025, but inflation was hardly ever near that figure for long. It was low until the late 1960s, high until the early 1980s and low again since. A test that looks for the years in which the average of a series shifts, called a structural break test, finds exactly those periods.

Can such breaks be seen while they happen? Looking back, the test finds them clearly, in the US and in 15 other countries at almost the same time. With only the years known at the time, it was either late or unreliable. A slow version of the test saw the fall of the early 1980s eight years after it happened. A fast version saw it within a year, but it also found breaks in made-up inflation that has none. The periods themselves lasted for years, so inflation is as persistent as the textbooks describe, but a fitted break turned out to be a poor guide to whether a new period had started. I use yearly inflation of 16 countries from 1950 to 2025, and of the US and the UK from 1870.

## US Inflation Was Low, Then High, Then Low Again

Jushan Bai and Pierre Perron published the test in 1998.[^bp98] It looks for the years in which the average of a series shifts, called breaks, without being told in advance where they are, and it adds a break only when it improves the fit by enough. The stretch between two breaks is called a regime. Each regime has to last a minimum number of years, so that a break isn't fitted to one or two odd years, and by default that is 15% of the years, or 11 years here. Perron had shown earlier that one such shift, such as the fall in output in the crash of 1929, can make a series look as if its shocks never fade.[^perron]

On US inflation the test finds two breaks, in 1969 and 1983:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly").loc["1950":"2025"]

econometrics = Econometrics(data=inflation, changes="none")

regimes = econometrics.get_structural_breaks(period="yearly")
regimes_five_years = econometrics.get_structural_breaks(period="yearly", minimum_segment=5 / len(inflation))
```
{% endcapture %}
{% include ft-chart.html id="sbk-us" src="/assets/data/article-charts.json" label="US inflation and the average of each regime found by the Bai-Perron test, 1950 to 2025" code=code_us mcp="Using yearly US inflation from 1950 to 2025, where does the Bai-Perron structural break test find breaks in the mean, with each regime at least 11 years long, and what was the average inflation in each regime?" %}

**From 1969 to 1982, US inflation averaged 7.6% a year, almost four times the 2.0% of the years before.** After 1982 it came back down to an average of 2.9%. The first break comes in the late 1960s, when spending on the Vietnam War and on new social programmes ran up against an economy already at full employment. The second comes after the Federal Reserve under Paul Volcker had pushed interest rates to record highs from 1979, a story I told in [The Volcker Shock](/articles/volcker-shock-1979). The test only dates the shifts, though, and says nothing about their cause. These two breaks show up in every setting I tried on the data from 1950.

## Almost Every Country Had Its High-Inflation Years at the Same Time

If the breaks were only noise, they would fall in different years in different countries. Run on each of 16 rich countries on its own, the test finds regimes that line up:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "Germany", "Japan", "Canada", "France", "Italy", "Switzerland", "Australia", "Sweden", "Netherlands", "New Zealand", "Spain", "Norway", "Belgium", "Denmark"]
inflation = economics.get_inflation_rate(countries=countries, period="yearly").loc["1950":"2025"]

econometrics = Econometrics(data=inflation, changes="none")

regimes = econometrics.get_structural_breaks(period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="sbk-countries" src="/assets/data/article-charts.json" label="Average inflation in each regime found by the Bai-Perron test in 16 countries, 1950 to 2025" code=code_countries mcp="Run the Bai-Perron structural break test on yearly inflation from 1950 to 2025 for the United States, United Kingdom, Japan, Germany and France. When did the regime with the highest average inflation begin and end in each country, and what was its average?" %}

**In every country but Switzerland, the period of highest inflation began between 1969 and 1974, and in all of them it was over by 1993.** In a typical country that period averaged about 9% a year, against a little over 2% in the one that followed.

Two events around its start reached every one of these economies. In August 1971 the US stopped exchanging dollars for gold, which began the end of the fixed exchange rates set up at Bretton Woods, and in October 1973 the Arab oil embargo quadrupled the price of oil. The end was more spread out, from the early 1980s in the US, Germany and Japan to the early 1990s in Sweden and Switzerland, the decade in which inflation targets spread from New Zealand to other countries, which I wrote about in [New Zealand's Inflation Target](/articles/new-zealand-inflation-target-1990). My reading is that the breaks mark the same shocks and policy changes in each country, but the test can't tell which of them did the work.

## At the Time, the Test Was Either Late or Jumpy

All of that uses the years after each break. To see what a forecaster could have known, I ran the test at the end of every year from 1966, each time on the years from 1950 up to then only, and read off the average of the latest regime it found. I did that with a slow version, in which each regime lasts at least 11 years, and with a fast version, in which two years are enough. The slow version kept seeing the old high-inflation regime long after inflation came down in the early 1980s:

{% capture code_realtime %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly").loc["1950":"2025"]

# the latest regime found at the end of each year, with regimes of at least 11 or at least two years
known_at_the_time = {}
for minimum in (11, 2):
    for year in range(1966, 2026):
        known = inflation.loc[:str(year)]
        econometrics = Econometrics(data=known, changes="none")
        regimes = econometrics.get_structural_breaks(period="yearly", minimum_segment=minimum / len(known), max_breaks=15)
        known_at_the_time[(minimum, year)] = regimes.iloc[-1][["Start", "Mean"]]

known_at_the_time = pd.DataFrame(known_at_the_time).T

# the same test on all years to 2025
econometrics = Econometrics(data=inflation, changes="none")

with_hindsight = {minimum: econometrics.get_structural_breaks(period="yearly", minimum_segment=minimum / len(inflation), max_breaks=15) for minimum in (11, 2)}
```
{% endcapture %}
{% include ft-chart.html id="sbk-realtime" src="/assets/data/article-charts.json" label="US inflation, the regime the Bai-Perron test found with the years known at the time, and the regimes found with hindsight, 1966 to 2025" code=code_realtime mcp="Run the Bai-Perron structural break test on yearly US inflation from 1950 to 1983 only, once with a minimum segment share of 0.33 so that each regime lasts at least 11 years, and once with 0.06 and up to 10 breaks so that a regime can be two years. When did the last regime start and what was its average inflation each time?" %}

**At the end of 1983, with inflation at 3.2%, the slow version still put the US in a regime of about 8%, and it only saw the fall eight years later.** It also missed the inflation after the pandemic: at the end of 2022, with prices up 8% in a year, it still put the US in the low regime that began in 1983.

The fast version saw both turns within a year. To check how many of its breaks could be real, I made up inflation series that swing like US inflation but whose average never shifts, and ran the same test on them. In US inflation since 1950 it found eight breaks, and in the made-up series, which have none, it found seven in a typical run. A test that reacts within a year also reacts to swings that are no break at all, and a test that ignores those swings is years late. I found no setting that was both quick and reliable.

## Taking Out the Regimes Makes Inflation Less Persistent

The textbook view is that inflation is persistent: a year of high inflation tends to be followed by another one. Andrew Levin and Jeremy Piger argued in 2004 that much of that persistence comes from shifts in the average.[^lp] In twelve industrial countries, they found that once a break was allowed for, inflation looked far less persistent.

I measure persistence as the correlation of each year's inflation with the year before: 1 means a year carries over in full into the next, and 0 that it says nothing about it. It drops a lot once each year is measured against its own regime's average, but it also drops in made-up countries that have no breaks at all:

{% capture code_persist %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "Germany", "Japan", "Canada", "France", "Italy", "Switzerland", "Australia", "Sweden", "Netherlands", "New Zealand", "Spain", "Norway", "Belgium", "Denmark"]
inflation = economics.get_inflation_rate(countries=countries, period="yearly").loc["1950":"2025"]


def persistence_with_and_without_regimes(data):
    econometrics = Econometrics(data=data, changes="none")
    regimes = econometrics.get_structural_breaks(period="yearly", max_breaks=15)
    result = {}
    for country in data.columns:
        regime_average = pd.Series(index=data.index, dtype=float)
        for _, regime in regimes.loc[country].iterrows():
            regime_average.loc[regime["Start"]:regime["End"]] = regime["Mean"]
        result[country] = {"Whole period": data[country].autocorr(), "Around its regimes": (data[country] - regime_average).autocorr()}
    return pd.DataFrame(result).T


persistence = persistence_with_and_without_regimes(inflation)

# 300 simulations of 16 countries without breaks: each country's persistence and average, and shocks that are
# as volatile and as correlated across countries as those of 1950 to 2025
phi, mean = persistence["Whole period"].values, inflation.mean().values
shocks = (inflation - mean).iloc[1:].values - phi * (inflation - mean).iloc[:-1].values
rng = np.random.default_rng(0)
simulated_medians = []
for _ in range(300):
    draws = rng.multivariate_normal(np.zeros(len(countries)), np.cov(shocks.T), size=126)
    path = [mean]
    for t in range(1, 126):
        path.append(mean + phi * (path[-1] - mean) + draws[t])
    simulated = pd.DataFrame(path[50:], index=inflation.index, columns=countries)
    simulated_medians.append(persistence_with_and_without_regimes(simulated).median())

simulated_medians = pd.DataFrame(simulated_medians)
```
{% endcapture %}
{% include ft-chart.html id="sbk-persist" src="/assets/data/article-charts.json" label="Persistence of yearly inflation on the whole period and around its regimes, 16 countries and simulated series without breaks, 1950 to 2025" code=code_persist mcp="Where does the Bai-Perron structural break test find breaks in yearly inflation from 1950 to 2025 in Italy, Japan and Australia, and what were the average and standard deviation of inflation in each regime?" %}

**In the real countries, taking out the regimes lowered persistence about twice as much as in made-up ones without any breaks.** The made-up countries swing like the real ones, but the test still finds breaks in most of them. A long swing in a persistent series looks like a regime to the test, and taking it out makes the series look less persistent, whether there was a break or not.

So the drop in one country proves little. For the US alone it could simply be chance. Across the 16 countries together it is too large to be chance, and with the shared timing it is the better evidence that the regimes were real. Next to that, older data points the same way. Under the gold standard, from 1870 to 1913, prices in the US and the UK were flat or falling slightly on average, and a year of inflation said far less about the next.

## The Number of Breaks Depends on the Settings

The test picks the number of breaks, but only within the rules it is given, and the rules decide a lot. The shorter the regimes it may find, the more breaks it finds in US inflation, and at every setting I tried it found about as many in the made-up series without breaks. So the number of breaks in one country's inflation says little on its own. Only the breaks that come back at every setting, and in other countries, are worth building on.

The data matters too. On the monthly rate, the change in prices over the past 12 months, the test kept adding breaks until it reached the limit I gave it:

{% capture code_settings %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

monthly = economics.get_inflation_rate(countries="United States", period="monthly").loc["1950-01":"2025-12"].dropna()
yearly = economics.get_inflation_rate(countries="United States", period="yearly").loc["1870":"2025"]

econometrics_monthly = Econometrics(data=monthly, changes="none")

regimes_monthly = econometrics_monthly.get_structural_breaks(period="monthly", minimum_segment=24 / len(monthly), max_breaks=15)

econometrics_yearly = Econometrics(data=yearly, changes="none")

regimes_since_1870 = econometrics_yearly.get_structural_breaks(period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="sbk-settings" src="/assets/data/article-charts.json" label="US inflation and its regimes found by the Bai-Perron test on the monthly rate from 1950 and on the yearly rate from 1870" code=code_settings mcp="Run the Bai-Perron structural break test on the monthly US inflation rate from January 1950 to December 2025 with a minimum segment share of 0.0264 (about 24 months) and up to 10 breaks, and on yearly US inflation from 1870 to 2025. How many breaks does each find, and does the monthly test use every break it is allowed?" %}

**On the monthly rate the test found as many breaks as it was allowed.** Each month's 12-month rate shares 11 months with the one before, so the series moves in long, smooth swings, and the test reads them as regimes. Yearly data, where each year stands on its own, is the safer choice.

The start of the data changes the result as well. From 1870, with the wide swings of the First World War and the Great Depression in the sample, the test puts every year from 1944 to 2025 in one regime. The high inflation of the 1970s then disappears into the average, because next to the earlier swings it no longer stands out.

## What This Means for an Inflation Forecast

Looking back, the structural break test describes inflation well. US inflation moved from a low regime to one of close to 8% and back, and almost every rich country had its high regime in the same years. The persistence that the textbooks describe is real either way: within a regime a high year still carried over in part into the next, and a regime, once it had set in, lasted for years.

As a way to spot a new regime while it starts, the test failed. The slow version saw the fall of the early 1980s eight years late and missed the rise after 2021. The fast version reacted within a year, but it found about as many breaks in made-up inflation as in the real thing. I would not use a long-run average of inflation as a forecast when it spans regimes, and I would not take a fitted break as proof that a new one has begun. A break test is best used after the fact, to choose which years belong together when estimating a model, and then rerun with two or three minimum lengths to see which breaks survive.

What would change my mind is a way of dating breaks that, with only the years known then, had found the turn of the early 1980s or the one after 2021 within a year, while finding clearly fewer breaks in made-up series than in real inflation.

[^bp98]: [Jushan Bai and Pierre Perron, Estimating and Testing Linear Models with Multiple Structural Changes, Econometrica 66(1), 1998](https://doi.org/10.2307/2998540){:target="_blank"}
[^perron]: [Pierre Perron, The Great Crash, the Oil Price Shock, and the Unit Root Hypothesis, Econometrica 57(6), 1989](https://doi.org/10.2307/1913712){:target="_blank"}
[^lp]: [Andrew T. Levin and Jeremy M. Piger, Is Inflation Persistence Intrinsic in Industrial Economies?, ECB Working Paper No. 334, April 2004](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp334.pdf){:target="_blank"}

### Data and method

**Source:** yearly consumer price inflation of 16 countries from the Global Macro Database (Müller, Xu, Lehbib and Chen), from 1870 to 2025, and the monthly 12-month rate of the US consumer price index for all urban consumers (CPI-U) of the Bureau of Labor Statistics from January 1950 to December 2025. All data runs to 31 December 2025.

**How the series is built:** the yearly rate is the change in the average price level from one year to the next. The monthly rate is the change in the index over the past 12 months, not seasonally adjusted. October 2025 is missing from the monthly series because the index for that month was not published.

**What I did to it:** the structural breaks are Bai and Perron's breaks in the mean: for every number of breaks the dates that fit best, and the number of breaks chosen by the Bayesian information criterion, with at most 15 breaks. Each regime covers at least 15% of the years unless I say otherwise (11 years from 1950, 23 from 1870), or the stated minimum of two, three or five years, or 24 months. The test at the time was run at the end of every year from 1966 on the years from 1950 up to then, with a fixed minimum of 11 or two years. Persistence is the first-order autocorrelation of yearly inflation, on the series itself and after subtracting each year's regime average. The simulations are autoregressive series without breaks, with 50 years of burn-in and a fixed seed: 300 single series with the persistence (0.74), average and volatility of US inflation, for the number of breaks at each minimum and the US fall in persistence, and 300 sets of 16 series with each country's persistence and average and the covariance of the countries' shocks, for the median fall. When I say a result could be chance, I mean that the simulations gave a fall in persistence at least as large in more than 5% of the runs (16% for the US, 1 in 300 for the median of the 16 countries).

**Limits:** the test only looks at shifts in the average. It doesn't look at shifts in how widely inflation swings or in how persistent it is, and the gold standard years differ from the later ones in both. The break dates are those of yearly averages and can be a year off from the month in which a change began. The test dates the shifts and says nothing about their cause. The 16 countries are not independent tests, because the shocks of the 1970s reached all of them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the inflation series and runs the [structural break test](/projects/financetoolkit/docs/econometrics/structural-breaks-bai-perron). The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Bai and Perron's [2003 paper](https://doi.org/10.1002/jae.659){:target="_blank"} on how to choose the number of breaks and the settings of the test. Luca Benati, [Investigating Inflation Persistence Across Monetary Regimes](https://doi.org/10.1162/qjec.2008.123.3.1005){:target="_blank"} (Quarterly Journal of Economics, 2008), on how persistence changed with the monetary regime in several countries. On this site, [Regime Switching Tested](/articles/regime-switching), on another model that is convincing with hindsight and late at the time.

{% include ft-charts-script.html %}
