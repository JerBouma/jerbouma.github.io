---
title: "The Sahm Rule Tested: Every US Recession, Two False Alarms"
seo_title: "Sahm Rule Recession Indicator Tested, 1950 to 2025"
date: 2035-08-21 15:00:00 +0200
last_modified_at: 2035-08-21
permalink: /articles/sahm-rule-recession-indicator
excerpt: "From 1953 to 2025 the Sahm rule signalled all 11 US recessions, usually about two months after they had begun, and gave two false alarms, in 2003 and 2024. In other rich countries the same half-point rule was far less reliable."
description: "The Sahm rule tested on US unemployment from 1950 to 2025: all 11 recessions signalled, about two months in, two false alarms, and weaker results in nine other countries."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Claudia Sahm wanted a trigger that would send out stimulus payments as soon as a recession began, without waiting for anyone to declare it. Her rule uses nothing but the unemployment rate. How well has it worked?"
key_points:
  - "From 1953 to 2020 the three-month average US unemployment rate rose half a point above its low of the previous year in all 11 recessions, in the median case two months after the recession had begun."
  - "Apart from an early signal in 1959, the rule went off without a recession in the year that followed twice in 76 years, in 2003 and 2024. A year after those two signals unemployment had moved by less than a point, against 2 points higher on average after the signals in the recessions from 1953 to 2008."
  - "The half-point level was set on US data. In France 7 of 9 signals came without a fall in GDP, and in Germany and Italy about half the falls in GDP came without a signal."
cover:
  image: /assets/images/articles/sahm-rule-recession-indicator/cover.jpg
  alt: "People with umbrellas stand in a line along the stone front of an employment office on a rainy street, while a man walks past and a red car drives by in the foreground."
  credit: "Seattle Municipal Archives, People outside Seattle Department of Employment, circa 1978, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:People_outside_Seattle_Department_of_Employment,_circa_1970s_(46863030474).jpg"
  position: "50% 45%"
  creator: "Seattle Municipal Archives"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In July 2024 the average US unemployment rate of the past three months reached 4.1%, half a percentage point above its low of the year before. By the rule Claudia Sahm proposed in 2019, a rise of that size had come with every US recession since 1970. In the data to December 2025 no recession followed.

Does a half-point rise in unemployment mark every recession? In the United States it did, from 1953 to 2020, in all 11 of them. It gave two false alarms, signals with no recession during them or in the year after, in 2003 and 2024, and one early signal in 1959. The rule is meant to confirm early that a recession has begun, rather than to forecast one, and in the median case it did so two months in, long before the official dating. I test it on the US unemployment rate from 1950 to 2025, against the recession dates of the National Bureau of Economic Research (NBER), with the rates as they were first published as a check, and on nine other rich countries.

## A Rule Built to Pay Out Stimulus Early

Sahm proposed the rule in 2019, in a chapter of a book on how to fight the next recession.[^sahm] Her idea was to pay households automatic stimulus as soon as the economy turned, and the trigger had to be simple and public. She chose the three-month average of the unemployment rate, and the payments would start once it rose 0.5 percentage points above its lowest level of the previous 12 months. Such a rise, she wrote, "has occurred only during or closely following recessions". The average smooths out the noise of a single month, and comparing with the recent low, rather than with a fixed level, lets the rule work whether unemployment normally sits at 4% or at 6%.

The rule went off in every recession since 1953, and twice with no recession in the year that followed:

{% capture code_rule %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# the household survey and the recession dates come from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

# the three-month average unemployment rate minus its low of the previous 12 months, from 1956
sahm = economics.get_sahm_rule(countries="United States")["United States"]["Sahm Rule"]
sahm.index = sahm.index.astype(str)

# before 1956 the same rule on the unemployment rate of the household survey
survey = economics.get_household_survey()
survey.index = survey.index.astype(str).str[:7]
rate = (survey["Unemployed"] / survey["Labour Force"]).round(3)
average = rate.rolling(3).mean()
early = average - average.shift(1).rolling(12).min()
sahm = sahm.combine_first(early.round(4)).loc["1950-01":]

# the NBER recession months (1 in a recession, 0 otherwise)
recession = economics.get_recession_indicator()["United States"]

# the months the indicator reached 0.5 percentage points
crossings = sahm[(sahm >= 0.005) & (sahm.shift(1) < 0.005)]
```
{% endcapture %}
{% include ft-chart.html id="sah-rule" src="/assets/data/article-charts.json" label="Sahm rule indicator of the United States with recessions, 1950 to 2025" code=code_rule mcp="What was the Sahm rule indicator of the United States each month from January 1956 to December 2025, in which months did it reach 0.5 percentage points, and which months were NBER recessions?" %}

**From 1953 to 2020 the indicator reached half a point in all 11 US recessions.** In the deep ones it went far beyond that, to about 4 points in 2009 and to 9.4 points in June 2020, when the pandemic closed much of the economy within weeks. The early signal came in November 1959, at the end of the long national steel strike of that year, and the recession of 1960 began half a year later. Sahm counted it as a false positive, the only one before 1970. I count it with the recession of 1960, because that recession followed within the year, but it is a judgement call.

The false alarms came in two very different years. In 2003 the recession of 2001 had been over for more than a year, but firms were still not hiring, the jobless recovery as it became known, and the indicator touched exactly 0.5 in the summer. In 2024 there was no recession to recover from. The economy kept growing, while unemployment crept up from one of its lowest levels in decades.

## The Signal Came About Two Months Into Each Recession

Timing is what the rule was built for. Counted from the first month of each recession as the NBER dates it, the signal came:

{% capture code_timing %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the household survey and the recession dates come from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

sahm = economics.get_sahm_rule(countries="United States")["United States"]["Sahm Rule"]
sahm.index = sahm.index.astype(str)
survey = economics.get_household_survey()
survey.index = survey.index.astype(str).str[:7]
rate = (survey["Unemployed"] / survey["Labour Force"]).round(3)
average = rate.rolling(3).mean()
sahm = sahm.combine_first((average - average.shift(1).rolling(12).min()).round(4)).loc["1950-01":]

# the indicator from the unemployment rates as they were first published, from December 1959
real_time = economics.get_sahm_rule(countries="United States", real_time=True)["United States"]["Sahm Rule"]
real_time.index = real_time.index.astype(str)

recession = economics.get_recession_indicator()["United States"]
recession.index = recession.index.astype(str).str[:7]
recession = recession.reindex(sahm.index).fillna(0)
months = list(recession.index)
starts = [months[i] for i in range(1, len(months)) if recession.iloc[i] == 1 and recession.iloc[i - 1] == 0]
ends = [months[i - 1] for i in range(1, len(months)) if recession.iloc[i] == 0 and recession.iloc[i - 1] == 1]


def signals(indicator, threshold=0.005, quiet=6):
    """The first month at or above the threshold after at least six months below it."""
    indicator = indicator.dropna()
    indicator = indicator.loc[indicator[indicator < threshold - 1e-9].index[0]:]
    found, last_above = [], None
    for month, value in indicator.items():
        if value >= threshold - 1e-9:
            if last_above is None or (pd.Period(month, "M") - pd.Period(last_above, "M")).n > quiet:
                found.append(month)
            last_above = month
    return found


def timing(found, start, end):
    """Months from the first recession month to the first signal from 12 months before it to its end."""
    inside = [m for m in found if pd.Period(start, "M") - 12 <= pd.Period(m, "M") <= pd.Period(end, "M")]
    return (pd.Period(inside[0], "M") - pd.Period(start, "M")).n if inside else None


rows = {}
for start, end in zip(starts, ends):
    rows[str(pd.Period(start, "M") - 1)[:4]] = {
        "Revised data": timing(signals(sahm), start, end),
        "Data known at the time": timing(signals(real_time), start, end) if start >= real_time.index[0] else None,
    }
lags = pd.DataFrame(rows).T

# the same rule at other signal levels: false alarms and the median number of months after the start
for threshold in [0.003, 0.004, 0.005, 0.006, 0.007, 0.01]:
    found = signals(sahm, threshold)
    inside = lambda m: any(pd.Period(s, "M") - 12 <= pd.Period(m, "M") <= pd.Period(e, "M") for s, e in zip(starts, ends))
    false_alarms = sum(not inside(m) for m in found)
    median = pd.Series([timing(found, s, e) for s, e in zip(starts, ends)]).median()
```
{% endcapture %}
{% include ft-chart.html id="sah-timing" src="/assets/data/article-charts.json" label="Months from the start of each US recession to the Sahm rule signal, 1953 to 2020" code=code_timing mcp="For each NBER recession from 1957 to 2020, how many months after the first recession month did the US Sahm rule indicator first reach 0.5 percentage points?" %}

**In the median recession the signal came two months after the start in the revised data, and three months after it in the data known at the time.** The longest wait was the recession that began at the end of 1973, when the OPEC oil embargo quadrupled the price of oil: seven months in the revised data, although the figures known at the time touched the line after three. Pascal Michaillat and Emmanuel Saez found almost the same average delay, 2.1 months.[^ms]

Two or three months may sound late for a recession signal, but it is early compared with the official dating. The NBER declares a recession only once the data leave little doubt: it announced that the recession had begun in December 2007 on 1 December 2008, almost a year later.[^nber] By then the rule had been signalling since the spring. Sahm made the same point, that her trigger "signals a recession well before the official dating of a recession".

## A Real Signal Was Followed by More Unemployment

The difference between the real signals and the false alarms only showed afterwards. In the year before the signals of 2001, 2008 and 2024 the number of people at work had barely changed, so in the month itself 2024 looked like the start of a recession. What came next did not:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the household survey comes from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

sahm = economics.get_sahm_rule(countries="United States")["United States"]
sahm.index = sahm.index.astype(str)

# the three-month average unemployment rate, before 1956 from the household survey
survey = economics.get_household_survey()
survey.index = survey.index.astype(str).str[:7]
rate = (survey["Unemployed"] / survey["Labour Force"]).round(3)
average = sahm["Three-Month Average"].combine_first(rate.rolling(3).mean().round(4))

# how far it moved in the 18 months after each signal
signals = ["1953-11", "1957-10", "1960-10", "1970-03", "1974-07", "1980-02", "1981-11", "1990-10", "2001-06", "2003-07", "2008-02", "2024-07"]
paths = {}
for month in signals:
    window = average.loc[month:].iloc[:19]
    paths[month[:4]] = (window - window.iloc[0]).reset_index(drop=True)
paths = pd.DataFrame(paths)
recessions = paths.drop(columns=["2003", "2024"]).mean(axis=1)

# how the number of people at work changed in the 12 months before each signal
employed = survey["Employed"].pct_change(12, fill_method=None).loc[signals]
```
{% endcapture %}
{% include ft-chart.html id="sah-after" src="/assets/data/article-charts.json" label="US unemployment in the 18 months after each Sahm rule signal, 1953 to 2025" code=code_after mcp="How much did the three-month average US unemployment rate change in the 12 and 18 months after July 2003, July 2024 and February 2008, and how did the number of employed people in the household survey change in the 12 months before each of those months?" %}

**A year after the signals in the ten recessions from 1953 to 2008, unemployment was on average 2 points higher, and never less than about 0.9 points. A year after the false alarms of 2003 and 2024 it had moved by less than a point.** In 2003 unemployment was already falling again. In 2024 it rose another 0.2 points in the following year, and about 0.4 points by the end of 2025, while the indicator itself stood at 0.35 points in December 2025. The pandemic recession of 2020 is the exception the other way: the signal came at the peak, and a year later unemployment was more than a point lower again. The early signal of 1959 was also followed by little more unemployment, much like 2024, so for the recession of 1960 the chart starts from its signal in October 1960.

A recession feeds on itself: people who lose their jobs spend less, which costs other people their jobs. The rule picks up the first round of that. When the rise stops after a few months, as in 2003 and 2024, the signal was most likely a pause in hiring and not the start of a downturn. A professional only knows that some months later, so on its own a signal is a reason to look harder at the other data.

## Outside the United States the Half-Point Rule Worked Less Well

Sahm calibrated the rule on the US labour market, where firms hire and fire quickly. In other rich economies the same half-point rule went off at the wrong times, or not at all. There is no official recession dating like the NBER's for most of them, so I use the rough test of two or more quarters of falling GDP:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "Canada", "France", "Germany", "Italy", "Spain", "Netherlands", "Japan", "Australia"]
sahm = economics.get_sahm_rule(countries=countries)
sahm.index = sahm.index.astype(str)

# the quarterly growth of real GDP, quarter on quarter
growth = economics.get_gross_domestic_product_growth(countries=countries)
growth.index = growth.index.astype(str)


def signals(indicator, threshold=0.005, quiet=6):
    """The first month at or above the threshold after at least six months below it."""
    indicator = indicator.loc[indicator[indicator < threshold - 1e-9].index[0]:]
    found, last_above = [], None
    for month, value in indicator.items():
        if value >= threshold - 1e-9:
            if last_above is None or (pd.Period(month, "M") - pd.Period(last_above, "M")).n > quiet:
                found.append(month)
            last_above = month
    return found


def falls_in_gdp(quarterly):
    """Two or more quarters in a row of falling real GDP, as first and last month."""
    negative, index, falls, i = list(quarterly < 0), list(quarterly.index), [], 0
    while i < len(negative) - 1:
        if negative[i] and negative[i + 1]:
            j = i
            while j < len(negative) and negative[j]:
                j += 1
            falls.append((pd.Period(index[i], "Q").asfreq("M", "start"), pd.Period(index[j - 1], "Q").asfreq("M", "end")))
            i = j
        else:
            i += 1
    return falls


scores = {}
for country in countries:
    indicator = sahm[country]["Sahm Rule"].dropna()
    quarterly = growth[country].dropna()
    indicator = indicator[[pd.Period(m, "M") >= pd.Period(quarterly.index[0], "Q").asfreq("M", "start") for m in indicator.index]]
    indicator = indicator.loc[indicator[indicator < 0.005].index[0]:]
    start = pd.Period(indicator.index[0], "M")
    falls = [(a, b) for a, b in falls_in_gdp(quarterly) if a - 12 >= start]
    found = signals(indicator)
    near = lambda m: any(a - 12 <= pd.Period(m, "M") <= b + 6 for a, b in falls)
    scores[country] = {
        "Signals": len(found),
        "With a fall in GDP": sum(near(m) for m in found),
        "Falls in GDP": len(falls),
        "Falls with a signal": sum(any(a - 12 <= pd.Period(m, "M") <= b + 6 for m in found) for a, b in falls),
    }
scores = pd.DataFrame(scores).T
```
{% endcapture %}
{% include ft-chart.html id="sah-countries" src="/assets/data/article-charts.json" label="Sahm rule signals and falls in GDP in ten countries, 1956 to 2025" code=code_countries mcp="For the United Kingdom, Canada, France, Germany, Italy, Spain, the Netherlands, Japan and Australia, in which months from 1960 to December 2025 did the Sahm rule indicator reach 0.5 percentage points after at least six months below it, and in which quarters did real GDP fall?" %}

**In France 7 of the 9 signals came without a fall in GDP, and in Australia 5 of 8.** In Canada it was about half. The rule misses the other way in Germany and Italy, where about half the falls in GDP came without a signal. Firms there tend to keep their staff through a downturn, helped by public schemes that pay part of the wages of workers on short hours, so unemployment rises slowly or not at all. That is my reading. The data shows that it happened, and not why.

The US is not perfect on this rough test either. It caught all eight falls in GDP, but five of its 13 signals came without one, among them 2001, a recession in which GDP never fell for two quarters in a row. The test is cruder than the NBER's dates, so the exact counts matter less than the pattern, which is that a level that fits the US labour market does not fit every country.

## Where the Rule Misleads

The first trap is the data. Unemployment rates are revised after they are published, and the rule's record above uses the revised figures. Those are not the figures a professional had at the time. On the real-time figures of the Federal Reserve Bank of St. Louis, which run from the end of 1959, the jobless recovery of 2003 stayed just under the line, at 0.47 points, but November 1976, when the recovery from the oil-crisis recession paused, touched exactly 0.5. The count of false alarms stays at two either way. The timing is a month worse, and the rate for a month is published early in the month after, so a professional saw each signal about a month later again.

The second is the level itself, which was chosen with the history in view. At 0.6 points the rule would have given no false alarm at all from 1950 to 2025, at the cost of signalling about a month later. At 0.4 it would have been a little earlier with the same two false alarms, and at 0.3 it would have had four. The rule had seven recessions behind it when Sahm proposed it, and a level that fits the past that well says little about the next recession.

The third is the period. Sahm's sample starts in 1970, and before it the rule caught the recessions of 1953, 1957 and 1960, the last one with the early signal of the steel strike. After she published it, it caught the recession of 2020, which nobody needed an indicator to see, and gave a false alarm in 2024. One false alarm in the only real test since then is too little to judge the rule on. It does show that the rule depends on how quickly US firms hire and fire, and that can change.

## What This Means for a Recession Call

Over 76 years of US data the Sahm rule did what it was built for. It confirmed all 11 recessions from 1953 to 2020, in the median case two months after they began, with two false alarms. A professional who saw it go off had good reason to think a recession had started, months before the NBER said so. It does not warn ahead, though, and for that the indicators that lead are needed, such as [the yield curve, which inverted before every US recession since 1962](/articles/yield-curve-inversion-recession).

What separated the signals in recessions from the two false alarms was what came next: in the ten recessions from 1953 to 2008 unemployment kept rising, by 2 points on average within the year. So after a signal, the series to watch are the three-month average unemployment rate each month, how far it is above its low of the past year, and whether the number of people at work starts to fall. Outside the United States the half-point level needs testing per country before anyone relies on it, as the rule gave far more false alarms in France, Canada and Australia, and missed half the falls in GDP in Germany and Italy.

[^sahm]: [Claudia Sahm, Direct Stimulus Payments to Individuals, in Recession Ready: Fiscal Policies to Stabilize the American Economy, The Hamilton Project, 2019](https://www.hamiltonproject.org/papers/direct_stimulus_payments_to_individuals){:target="_blank"}
[^ms]: [Pascal Michaillat and Emmanuel Saez, Has the Recession Started?, 2024](https://arxiv.org/abs/2408.05856){:target="_blank"}
[^nber]: [NBER Business Cycle Dating Committee, announcement of 1 December 2008](https://www.nber.org/news/business-cycle-dating-committee-announcement-december-1-2008){:target="_blank"}

### Data and method

**Source:** the monthly US unemployment rate of the Bureau of Labor Statistics via the OECD from 1955, and the household survey counts of the labour force, the employed and the unemployed via FRED from 1948. The NBER recession months via FRED. The real-time Sahm rule indicator of the Federal Reserve Bank of St. Louis (FRED series SAHMREALTIME), from December 1959. Monthly unemployment rates of the OECD, Eurostat and the ONS and quarterly real GDP of the OECD, Eurostat and the ONS for the United Kingdom, Canada, France, Germany, Italy, Spain, the Netherlands, Japan and Australia. All data to 31 December 2025.

**How the series is built:** the indicator is the three-month average of the unemployment rate minus the lowest three-month average of the previous 12 months, as Sahm defined it. With revised rates it equals the St. Louis Fed's SAHMCURRENT series; the real-time version uses each month's rates as first published. The NBER recession months run from the month after a business cycle peak to the trough. The October 2025 US rate was not published, after the government shutdown of that autumn.

**What I did to it:** before 1956 I computed the unemployment rate as the unemployed over the labour force in the household survey, rounded to one decimal of a percent, which gives the official rate in every month where both exist, and applied the same formula. The recession that began at the end of 1948 is left out, because the indicator needs a year of data first. A signal is the first month at or above 0.5 points after at least six months below it. For the US it belongs to a recession when it comes between 12 months before the first recession month and the last one, so the signal of November 1959 counts for the recession of 1960; a false alarm is any other signal. The timing counts months from the first recession month to the first signal, each recession named after the year of its peak. For the other countries a fall in GDP is two or more quarters in a row of falling real GDP, and a signal comes with one between 12 months before its first month and six months after its last; each country starts when both its series are available and the indicator is below 0.5.

**Limits:** 11 recessions are few for a firm hit rate, and the rule's record since 1970 was known when the 0.5 level was chosen. The revised and real-time data give different months and, in 2003 and 1976, different answers. Two quarters of falling GDP is a rough stand-in for a recession and differs from official datings, which is why the US looks worse on that test than on the NBER's dates.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives the Sahm rule indicator per country, the household survey and the recession months in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Claudia Sahm's [chapter](https://www.hamiltonproject.org/papers/direct_stimulus_payments_to_individuals){:target="_blank"} (The Hamilton Project, 2019), for how the rule was meant to trigger stimulus payments. Pascal Michaillat and Emmanuel Saez, [Has the Recession Started?](https://arxiv.org/abs/2408.05856){:target="_blank"} (2024), which adds job vacancies to the rule and tests it back to 1929. For a related signal from the bond market, see [how often credit spreads warned of US recessions](/articles/credit-spreads-recession-signal), and for the link between unemployment and output, [Okun's law tested](/articles/okuns-law-growth-unemployment).

{% include ft-charts-script.html %}
