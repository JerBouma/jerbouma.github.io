---
title: "Structural Breaks in Inflation: Seen Years Too Late"
seo_title: "Structural Breaks in Inflation: Bai-Perron Test, 1950 to 2025"
date: 2038-07-06 15:00:00 +0200
last_modified_at: 2038-07-06
permalink: /articles/structural-breaks-inflation
excerpt: "A structural break test splits US inflation since 1950 into three regimes: 2.0% to 1968, 7.6% from 1969 to 1982 and 2.9% after. Run with only the years known at the time, it found each turn years late."
description: "Bai and Perron's structural break test on inflation in 16 countries, 1950 to 2025: clear regimes with hindsight, found years late at the time, and breaks in 93% of series without any."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Looking back, inflation seems to move in long regimes that begin and end with a break. The question for anyone who forecasts it is whether those breaks can be seen while they happen."
key_points:
  - "With hindsight, US inflation averaged 2.0% from 1950 to 1968, 7.6% from 1969 to 1982 and 2.9% from 1983 to 2025, and 15 of 16 countries entered their highest regime between 1969 and 1974."
  - "With only the years known at the time, the test still saw a regime of about 8% at the end of 1983, when inflation was 3.2%, and one of 2.5% at the end of 2022, when it was 8.0%."
  - "On simulated inflation without any breaks, the same test found at least one break in 93% of the series, so a break on its own is weak evidence of a new regime."
cover:
  image: /assets/images/articles/structural-breaks-inflation/cover.jpg
  alt: "Aerial photograph of a rocky headland over a deep blue sea, where flat layers of red sandstone lie across grey rock strata that stand almost upright."
  credit: "Hutton's unconformity at Siccar Point, Scotland, PawełS, July 2016, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Hutton%27s_unconformity_at_Siccar_Point,_Scotland.jpg"
  position: "50% 50%"
  creator: "PawełS"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

US consumer prices rose 3.5% a year on average from 1950 to 2025. Inflation was hardly ever near that figure for long. It averaged 2.0% a year from 1950 to 1968, 7.6% from 1969 to 1982 and 2.9% from 1983 to 2025, according to a test that looks for the years in which the average of a series changes.

Can such breaks be seen while they happen? With hindsight the test finds them clearly, in the US and in 15 other countries at almost the same time. Run with only the years known at the time, it found each turn years late: at the end of 1983 it still saw a regime of about 8% with inflation at 3.2%. It also finds breaks in simulated inflation that has none. The regimes themselves lasted for years, so inflation stays as persistent as the textbooks describe, but a fitted break turned out to be a poor guide to whether a new regime had started. I use yearly inflation of 16 countries from 1950 to 2025, and of the US and the UK from 1870.

## Three US Regimes Since 1950

Jushan Bai and Pierre Perron published the test in 1998.[^bp98] It looks for the dates at which the average of a series shifts, without being told in advance where they are, and chooses how many shifts there are with a penalty for every extra one. Each regime has to last a minimum share of the years, by default 15%, so that a break isn't fitted to one or two odd years. Perron had shown earlier that a single shift in the average, such as the oil price shock of 1973, can make a series look as if its shocks never fade.[^perron]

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

**From 1969 to 1982, US inflation averaged 7.6% a year, almost four times the 2.0% of the years before.** The first break comes in the late 1960s, when spending on the Vietnam War and on new social programmes ran up against an economy already at full employment. The second comes after 1982, when the Federal Reserve under Paul Volcker had pushed interest rates to record highs from 1979, a story I told in [The Volcker Shock](/articles/volcker-shock-1979). The test only dates the shifts, though, and says nothing about their cause.

When each regime may be as short as five years, the test splits the 1970s at 1974, the year after the oil embargo. Those two breaks from the late 1960s and the early 1980s show up in every setting I tried from 1950.

## Sixteen Countries Shared One High-Inflation Regime

If the breaks were only noise, they would fall in different years in different countries. Run on each country on its own, the regimes line up:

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

**In 15 of the 16 countries, the regime with the highest inflation began between 1969 and 1974, and in all 16 it was over by 1993.** In the median country that regime averaged about 9% a year, against a little over 2% in the regime that followed. Switzerland is the one that stands out, with a long middle regime of 4% from 1962 to 1993.

The start fits two events that reached every one of these economies. In August 1971 the US stopped exchanging dollars for gold, which began the end of the fixed exchange rates set up at Bretton Woods, and in October 1973 the Arab oil embargo quadrupled the price of oil. The end was more spread out, from the early 1980s in the US, Germany and Japan to the early 1990s in Sweden and Switzerland. In the UK, Italy and Spain a second step down followed in the 1990s, the decade in which inflation targets spread from New Zealand to Canada, the UK and Sweden, which I wrote about in [New Zealand's Inflation Target](/articles/new-zealand-inflation-target-1990). My reading is that the breaks mark the same shocks and policy changes in each country, but the test can't tell which of them did the work.

## At the Time, the Test Found Each Turn Years Late

All of that uses the years after each break. To see what a forecaster could have known, I ran the test at the end of every year from 1966, each time on the years from 1950 up to then, and read off the average of the latest regime it found. Each regime had to last at least three years, or at least five in a second run. When inflation came down in the early 1980s, the test kept seeing the old regime:

{% capture code_realtime %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly").loc["1950":"2025"]

known_at_the_time = {}
for year in range(1966, 2026):
    known = inflation.loc[:str(year)]
    econometrics = Econometrics(data=known, changes="none")
    regimes = econometrics.get_structural_breaks(period="yearly", minimum_segment=3 / len(known), max_breaks=15)
    known_at_the_time[year] = regimes.iloc[-1][["Start", "Mean"]]

known_at_the_time = pd.DataFrame(known_at_the_time).T
```
{% endcapture %}
{% include ft-chart.html id="sbk-realtime" src="/assets/data/article-charts.json" label="US inflation, the regime the Bai-Perron test found with the years known at the time, and the regimes found with hindsight, 1966 to 2025" code=code_realtime mcp="Run the Bai-Perron structural break test on yearly US inflation from 1950 to 1983 only, with a minimum segment share of 0.09 so that each regime lasts at least three years. When did the last regime start and what was its average inflation?" %}

**At the end of 1983, with inflation at 3.2%, the test still put the US in a regime that began in 1973 and averaged about 8%.** It took one more year to find the break with the three-year minimum, and three more with the five-year one. That is as fast as the rules allow, since a new regime only counts once it has lasted the minimum number of years. A shorter minimum finds a turn sooner, but it also finds more breaks that aren't there, as the next section shows.

The inflation after the pandemic shows the same delay. At the end of 2022, with prices up 8.0% in a year, the test put the US in a regime of 2.5% that began in 1992. With the three-year minimum it found the new regime only once 2023 was in, when inflation had already fallen back to 4.1%, and with the five-year minimum it found no break up to 2025. That is a limit of the data more than of the software: a break can only be told apart from a bad year once enough years have passed on both sides of it, and by then the regime is often over.

## A Series Without Breaks Shows Them Too

The textbook view is that inflation is persistent: a year of high inflation tends to be followed by another one. Andrew Levin and Jeremy Piger argued in 2004 that much of that persistence comes from shifts in the average.[^lp] In twelve industrial countries from 1984 to 2003, they found that once a break was allowed for, inflation looked far less persistent, and they concluded that high persistence "is not an inherent characteristic of industrial economies".

I measure persistence as the correlation of each year's inflation with the year before, where 1 means a year carries over in full into the next and 0 that it says nothing about it. Around the regime averages it falls by more than half, and it also falls in simulated series that have no breaks at all:

{% capture code_persist %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="yearly").loc["1950":"2025"]["United States"]

econometrics = Econometrics(data=inflation.to_frame(), changes="none")

regimes = econometrics.get_structural_breaks(period="yearly").loc["United States"]

regime_average = pd.Series(index=inflation.index, dtype=float)
for _, regime in regimes.iterrows():
    regime_average.loc[regime["Start"]:regime["End"]] = regime["Mean"]

persistence = inflation.autocorr()
persistence_around_regimes = (inflation - regime_average).autocorr()

# the same test on a series with the same persistence and no breaks
rng = np.random.default_rng(0)
simulated = [inflation.mean()]
for _ in range(125):
    simulated.append(inflation.mean() + persistence * (simulated[-1] - inflation.mean()) + rng.normal(0, inflation.std() * np.sqrt(1 - persistence**2)))
simulated = pd.Series(simulated[50:], index=inflation.index, name="Simulated")

econometrics_simulated = Econometrics(data=simulated.to_frame(), changes="none")

regimes_simulated = econometrics_simulated.get_structural_breaks(period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="sbk-persist" src="/assets/data/article-charts.json" label="Persistence of yearly inflation on the whole period and around its regimes, 16 countries and simulated series without breaks, 1950 to 2025" code=code_persist mcp="What is the first-order autocorrelation of yearly US inflation from 1950 to 2025, and where does the Bai-Perron structural break test find breaks in its mean?" %}

**In the median country, persistence fell from 0.74 to 0.32 around its regimes, but in simulated series without any breaks it still fell from 0.70 to 0.51.** I simulated 300 series with the persistence, average and volatility of US inflation and no shift in the average at all. The test found at least one break in 93% of them. A long swing in a persistent series looks like a regime to the test, and taking it out makes the series look less persistent, whether there was a break or not.

For the US alone, the fall was about as large as the simulations often give, so it could simply be chance. The fall across the 16 countries was larger than almost any of the simulations gave, and that, together with the shared timing, is the better evidence that the regimes were real. Next to that, older data points the same way. Under the gold standard, from 1870 to 1913, prices in the US and the UK were flat or falling slightly on average, and a year of inflation said far less about the next, with a persistence of 0.39 and 0.28.

## Where It Misleads: The Number of Breaks Is a Setting

The test picks the number of breaks, but only within the rules it is given, and the rules decide a lot. With at least 11 years per regime, US inflation since 1950 has two breaks. With at least five years it has three, and with at least three years it has six, including one in 2021. Each is the same data read at a different level of detail, and none of them is the right answer on its own.

The sensitivity check that moved the result most was the frequency of the data. On the monthly rate, the change in prices over the past 12 months, the test kept adding breaks until it reached the limit I gave it:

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
{% include ft-chart.html id="sbk-settings" src="/assets/data/article-charts.json" label="US inflation and its regimes found by the Bai-Perron test on the monthly rate from 1950 and on the yearly rate from 1870" code=code_settings mcp="Run the Bai-Perron structural break test on the monthly US inflation rate from January 1950 to December 2025 with each regime at least 24 months long and up to 15 breaks, and on yearly US inflation from 1870 to 2025. How many breaks does each find, and in which years?" %}

**On the monthly rate the test found 15 breaks, as many as it was allowed.** Each month's 12-month rate shares 11 months with the one before, so the series moves in long, smooth swings, and the penalty for an extra break is too small to stop them from being read as regimes. Bai and Perron pointed out in 2003 that the information criterion tends to pick too many breaks in a series like this.[^bp03] Yearly data, where each year stands on its own, is the safer choice.

The start of the data matters too. From 1870, with the wide swings of the First World War and the Great Depression in the sample, the test puts every year from 1944 to 2025 in one regime of 3.7%. The high inflation of the 1970s then disappears into the average, because next to the earlier swings it no longer stands out. Which breaks the test finds depends on which years it is given.

## What This Means for an Inflation Forecast

With hindsight, the structural break test describes inflation well. US inflation moved between regimes of 2% to 3% and one of close to 8%, and 15 of 16 countries entered their high regime within five years of each other. The persistence that the textbooks describe is real either way: within a regime a high year still carried over in part into the next, and a regime, once it had set in, lasted for years.

As a way to spot a new regime while it starts, the test failed. At the time, it found each turn years late, often after inflation had already turned again, and it finds breaks in series that have none. I would not use a long-run average of inflation as a forecast when it spans regimes, and I would not take a fitted break as proof that a new one has begun. A break test is best used after the fact, to choose which years belong together when estimating a model, and then rerun with two or three minimum lengths to see which breaks survive.

What would change my mind is a way of dating breaks that, with only the years known then, had found the turn of the early 1980s or the one after 2021 within a year, in the US and in most of the other 15 countries.

[^bp98]: [Jushan Bai and Pierre Perron, Estimating and Testing Linear Models with Multiple Structural Changes, Econometrica 66(1), 1998](https://doi.org/10.2307/2998540){:target="_blank"}
[^perron]: [Pierre Perron, The Great Crash, the Oil Price Shock, and the Unit Root Hypothesis, Econometrica 57(6), 1989](https://doi.org/10.2307/1913712){:target="_blank"}
[^lp]: [Andrew T. Levin and Jeremy M. Piger, Is Inflation Persistence Intrinsic in Industrial Economies?, ECB Working Paper No. 334, April 2004](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp334.pdf){:target="_blank"}
[^bp03]: [Jushan Bai and Pierre Perron, Computation and Analysis of Multiple Structural Change Models, Journal of Applied Econometrics 18(1), 2003](https://doi.org/10.1002/jae.659){:target="_blank"}

### Data and method

**Source:** yearly consumer price inflation of 16 countries from the Global Macro Database (Müller, Xu, Lehbib and Chen), from 1870 to 2025, and the monthly 12-month rate of the US consumer price index for all urban consumers (CPI-U) of the Bureau of Labor Statistics from January 1950 to December 2025. All data runs to 31 December 2025.

**How the series is built:** the yearly rate is the change in the average price level from one year to the next. The monthly rate is the change in the index over the past 12 months, not seasonally adjusted. October 2025 is missing from the monthly series because the index for that month was not published.

**What I did to it:** the structural breaks are Bai and Perron's breaks in the mean: for every number of breaks the dates that fit best, and the number of breaks chosen by the Bayesian information criterion, with at most 15 breaks. Each regime covers at least 15% of the years unless I say otherwise (11 years from 1950, 23 from 1870), or the stated minimum of three or five years, or 24 months. The test at the time was run at the end of every year from 1966 on the years from 1950 up to then. Persistence is the first-order autocorrelation of yearly inflation, on the series itself and after subtracting each year's regime average. The 300 simulated series are autoregressive with the persistence (0.74), average and volatility of US inflation from 1950 to 2025, with 50 years of burn-in and a fixed seed. When I say a result could be chance, I mean that the simulations without breaks gave a fall in persistence at least as large in more than 5% of the runs (16% for the US, 4% for the median of the 16 countries).

**Limits:** the test only looks at shifts in the average. It doesn't look at shifts in how widely inflation swings or in how persistent it is, and the gold standard years differ from the later ones in both. The break dates are those of yearly averages and can be a year off from the month in which a change began. The test dates the shifts and says nothing about their cause. The 16 countries are not independent tests, because the shocks of the 1970s reached all of them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the inflation series and runs the [structural break test](/projects/financetoolkit/docs/econometrics/structural-breaks-bai-perron). The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Bai and Perron's [2003 paper](https://doi.org/10.1002/jae.659){:target="_blank"} on how to choose the number of breaks and the settings of the test. Luca Benati, [Investigating Inflation Persistence Across Monetary Regimes](https://doi.org/10.1162/qjec.2008.123.3.1005){:target="_blank"} (Quarterly Journal of Economics, 2008), on how persistence changed with the monetary regime in several countries. On this site, [Regime Switching Tested](/articles/regime-switching), on another model that is convincing with hindsight and late at the time.

{% include ft-charts-script.html %}
