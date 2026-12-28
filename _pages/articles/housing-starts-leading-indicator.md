---
title: "Housing Starts Tested: A Warning Before Most US Recessions"
seo_title: "Housing Starts as a Leading Indicator, Tested 1959 to 2025"
date: 2035-12-11 15:00:00 +0100
last_modified_at: 2035-12-11
permalink: /articles/housing-starts-leading-indicator
excerpt: "In six of the eight US recessions from 1969 to 2020, housing starts were at least a fifth below their high of the previous three years when the recession began. Starts fell as far in 1966 and 2022 without a recession, and gave no warning in 2001 or 2020."
description: "Housing starts as a leading indicator, tested on US data from 1959 to 2025: a fall of a fifth came before six of eight recessions, with two false alarms."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Housing is the part of the economy that reacts first to higher interest rates, and builders stop digging before others stop spending. Edward Leamer argued that this makes housing the best early warning of a recession. How well did it work?"
key_points:
  - "In six of the eight US recessions from 1969 to 2020, housing starts were at least a fifth below their high of the previous three years in the month before the recession began."
  - "How far ahead the warning came varied from one month to more than two and a half years, and starts fell as far without a recession in 1966 and from late 2022."
  - "The recessions of 2001 and 2020 had other causes, the end of the dot-com boom and the pandemic. Starts were only about 8% below their high before 2001, and at their high before 2020."
cover:
  image: /assets/images/articles/housing-starts-leading-indicator/cover.jpg
  alt: "The bare timber frame of a house under construction in a forest of tall, thin trees, with the roof rafters up and part of the roof boarded."
  credit: "A house being built for a private owner three miles east of Matlock, Washington, April 1973, US National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:A_HOUSE_BEING_BUILT_FOR_A_PRIVATE_OWNER_THREE_MILES_EAST_OF_MATLOCK,_WASHINGTON._FIFTY_MILES_WEST_OF_SEATTLE_-_NARA_-_555232.jpg"
  position: "50% 45%"
  creator: "US National Archives and Records Administration"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 2006 US builders started new homes at a pace of 2.27 million a year. In December 2007, the last month before the recession that followed the housing bust, the pace was just over a million. The recession had not yet begun, and housing had been falling for two years.

Do housing starts warn of a recession? Mostly, yes. In six of the eight US recessions from 1969 to 2020, starts were at least a fifth below their high of the previous three years when the recession began. That fits the textbook view that housing is the part of the economy most sensitive to interest rates, and the one that turns first. But the warning came anywhere from a month to more than two and a half years ahead, starts fell as far twice without a recession, and the two recessions with causes outside housing came without a warning at all. I test this on the Census Bureau's monthly housing starts from 1959 to 2025, against the recession dates of the National Bureau of Economic Research (NBER).

## Housing Turned Down Before Most Recessions

The idea has an old history, but its best-known version comes from Edward Leamer. At the Federal Reserve's Jackson Hole conference in the late summer of 2007, as the first cracks of the subprime crisis showed, he presented a paper called "Housing IS the Business Cycle". Of all the parts of GDP, he wrote, residential investment "offers by far the best early warning sign of an oncoming recession", and eight of the post-war recessions had been "preceded by substantial problems in housing and consumer durables".[^leamer] The exceptions he named were the defence cuts after the Korean War in 1953 and the end of the internet boom in 2001. He went as far as proposing a version of the Taylor rule for the Federal Reserve built on housing starts.

Housing starts count the new homes whose foundations were dug in a month. The Census Bureau estimates them from a sample of building permits and of areas that issue none, and reports them at an annual rate, so a reading of 1,500 means 1.5 million homes a year at that month's pace.[^census] Homes are bought with long loans, so when mortgage rates rise, buyers drop out and builders start fewer homes, long before firms in the rest of the economy cut back. Starts swung far more than the economy did, and most of their deep falls ran into a recession:

{% capture code_starts %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

# new privately owned housing units started, thousands at a seasonally adjusted annual rate
starts = economics.get_housing_starts()["United States"]

# the NBER recession months (1 in a recession, 0 otherwise)
recession = economics.get_recession_indicator()["United States"]
```
{% endcapture %}
{% include ft-chart.html id="hsl-starts" src="/assets/data/article-charts.json" label="US housing starts with recessions, 1959 to 2025" code=code_starts mcp="What were US housing starts each month from January 1959 to December 2025, and which months were NBER recessions?" %}

**Starts fell hard before the recessions of the 1970s, of 1990 and of 2008, and began to recover around the time each recession ended.** The highest month in the data was January 1972, at almost 2.5 million homes a year, and the lowest was April 2009, at under half a million. The falls in between are also why housing gets so much attention from central banks: a sector that moves this much can pull the rest of the economy down with it, through jobs in construction and the furniture, appliances and loans that come with a new home.

## Six of Eight Recessions Began With Starts a Fifth Down

To compare the recessions, I take the three-month average of starts, which smooths out the noise of a single month, and measure how far it stood below its highest level of the previous three years in the month before each recession began. In most recessions starts were far down by then:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

starts = economics.get_housing_starts()["United States"]
recession = economics.get_recession_indicator()["United States"]
starts.index = pd.PeriodIndex(starts.index.astype(str).str[:7], freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")

# the three-month average against its highest three-month average of the previous three years
average = starts.rolling(3).mean()
first_months = recession.index[(recession == 1) & (recession.shift(1) == 0)]

falls = {}
for month in first_months:
    before = average.loc[month - 36 : month - 1].dropna()
    if len(before) == 36:
        # each recession named after the year of its peak, the month before its first month
        falls[str(month - 1)[:4]] = average[month - 1] / before.max() - 1
falls = pd.Series(falls)
```
{% endcapture %}
{% include ft-chart.html id="hsl-fall" src="/assets/data/article-charts.json" label="US housing starts before each recession against their three-year high, 1969 to 2020" code=code_fall mcp="For each NBER recession from 1969 to 2020, how far was the three-month average of US housing starts in the month before the recession began below its highest three-month average of the previous three years?" %}

**Before six of the eight recessions from 1969 to 2020, starts were at least a fifth below their three-year high, and before the recession of 2008 almost half.** The two exceptions are recessions that did not begin in housing, and 2001 is one Leamer pointed to himself. In 2001 starts were only about 8% down: that recession came from the end of the dot-com boom, when firms cut their spending on technology, while housing held up. In 2020 starts were at their high when the pandemic closed the economy in March.

Building permits, which a builder needs before digging, tell the same story. Their three-month average was from about a fifth to almost half below its three-year high before the same six recessions, and only a few percent down before 2001 and 2020.

## Two Falls as Large Came Without a Recession

The test up to here only looks at the months before recessions. A professional reading the data at the time sees every fall, including the ones after which nothing happened. So the next test runs the other way: every spell from 1962 to 2025 in which starts stood a fifth or more below their three-year high for at least three months, and whether a recession followed. Five of the seven ran into one, and two did not:

{% capture code_spells %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the building permits come from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

starts = economics.get_housing_starts()["United States"]
permits = economics.get_building_permits()["United States"]
mortgage = economics.get_mortgage_rate_30_year()["United States"]
recession = economics.get_recession_indicator()["United States"]

for series in (starts, permits, mortgage, recession):
    series.index = pd.PeriodIndex(pd.to_datetime(series.index.astype(str)), freq="M")
mortgage = mortgage.groupby(level=0).mean()
recession = recession.groupby(level=0).max()


def below_high(series):
    """The three-month average against its highest three-month average of the previous three years."""
    average = series.rolling(3).mean()
    return (average / average.rolling(36).max() - 1).dropna()


def spells(distance, threshold=0.20, gap=6, shortest=3):
    """Runs of at least three months at least 20% below the high, with the recession that began during or within 18 months of each."""
    starts_of_recessions = list(recession.index[(recession == 1) & (recession.shift(1) == 0)])
    ends_of_recessions = list(recession.index[(recession == 0) & (recession.shift(1) == 1)] - 1)
    runs, current = [], None
    for month in distance.index[distance <= -threshold]:
        if current and (month - current[1]).n <= gap + 1:
            current[1] = month
        else:
            if current:
                runs.append(tuple(current))
            current = [month, month]
    if current:
        runs.append(tuple(current))
    result = []
    for first, last in runs:
        if (last - first).n + 1 < shortest or any(s < first <= e for s, e in zip(starts_of_recessions, ends_of_recessions)):
            continue
        followed = [s for s in starts_of_recessions if first <= s <= max(last + 1, first + 18)]
        result.append({"from": str(first), "to": str(last), "recession": str(followed[0]) if followed else None})
    return pd.DataFrame(result)


starts_spells = spells(below_high(starts))
permits_spells = spells(below_high(permits))

# how much the 30-year mortgage rate had moved in the two years before each spell began
moves = {s: mortgage[pd.Period(s, "M")] - mortgage[pd.Period(s, "M") - 24] for s in starts_spells["from"] if s >= "1973-04"}
```
{% endcapture %}
{% include ft-chart.html id="hsl-spells" src="/assets/data/article-charts.json" label="US housing starts and permits against their three-year high, and the 30-year mortgage rate, 1962 to 2025" code=code_spells mcp="From January 1962 to December 2025, in which months was the three-month average of US housing starts at least 20 percent below its highest three-month average of the previous three years, which NBER recessions began during or soon after those months, and how did the 30-year mortgage rate move from 1971?" %}

**Starts fell a fifth below their high twice without a recession: in 1966 and from late 2022.** In 1966 rates rose above the legal ceiling on what banks and savings institutions could pay their savers, deposits left and mortgage money ran out, the episode known as the [credit crunch of 1966](/articles/credit-crunch-1966). Starts fell by about two-fifths in a year, and the economy kept growing. From 2022 the Federal Reserve raised its rates at the fastest pace in decades to fight inflation, and the 30-year mortgage rate went from under 3% in 2021 to close to 8% in the autumn of 2023. Starts fell by about a quarter, but by December 2025 no recession had followed.

How far ahead the warning came also varied a lot. Before the recessions of 1969, of 1973, the year of the Arab oil embargo, and of 1980, starts crossed the line one to three months before the recession began, which is hardly early once you allow for the month it takes to publish the data. Before the recession of 2008 they crossed it 16 months ahead. And the spell that began late in 1987, during the savings and loan crisis, ran for 32 months before the recession of 1990 arrived.

Higher mortgage rates do not tell the two kinds of spell apart either. In late 1979 the Federal Reserve under Paul Volcker pushed rates up to break inflation. The mortgage rate had risen by about 4 percentage points in the two years before the spell that began then, which ran into two recessions, and by about the same before the spell of late 2022, which ran into none. Before the spells of 1987 and 2006 it had hardly moved. So why housing falls says little about whether the rest of the economy follows. My reading is that this depends on whether firms outside housing keep hiring, which starts cannot show.

## The Line Was Drawn After the Fact

The first trap is the line itself. I chose a fall of a fifth because it is a round number, but it was chosen with the history in view, and the count of false alarms depends on it. All three levels I tried catch the same five spells before recessions, while the number of spells without a recession falls as the line is set deeper:

{% capture code_levels %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

starts = economics.get_housing_starts()["United States"]
recession = economics.get_recession_indicator()["United States"]
starts.index = pd.PeriodIndex(starts.index.astype(str).str[:7], freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str).str[:7], freq="M")

average = starts.rolling(3).mean()
distance = (average / average.rolling(36).max() - 1).dropna()
first_months = list(recession.index[(recession == 1) & (recession.shift(1) == 0)])
last_months = list(recession.index[(recession == 0) & (recession.shift(1) == 1)] - 1)


def count_spells(threshold, gap=6, shortest=3):
    """Spells of at least three months at least `threshold` below the three-year high, with and without a recession."""
    runs, current = [], None
    for month in distance.index[distance <= -threshold]:
        if current and (month - current[1]).n <= gap + 1:
            current[1] = month
        else:
            if current:
                runs.append(tuple(current))
            current = [month, month]
    if current:
        runs.append(tuple(current))
    with_recession = without = 0
    for first, last in runs:
        if (last - first).n + 1 < shortest or any(s < first <= e for s, e in zip(first_months, last_months)):
            continue
        if any(first <= s <= max(last + 1, first + 18) for s in first_months):
            with_recession += 1
        else:
            without += 1
    return with_recession, without


levels = pd.DataFrame({f"{t:.0%}": count_spells(t) for t in (0.15, 0.20, 0.25)}, index=["Recession followed", "No recession"]).T
```
{% endcapture %}
{% include ft-chart.html id="hsl-levels" src="/assets/data/article-charts.json" label="Spells of falling US housing starts with and without a recession, at three levels, 1962 to 2025" code=code_levels mcp="From January 1962 to December 2025, how many spells of three months or more did the three-month average of US housing starts spend at least 15, 20 and 25 percent below its highest three-month average of the previous three years, and how many of them were followed by an NBER recession?" %}

**At a fall of 15% four of the nine spells came without a recession, and at 25% only one of six.** A deeper line gives fewer false alarms, at the cost of a later warning: at 25% the signals before the recessions of 1969, 1973 and 1980 came at most two months before the recession began. No level gave a warning of 2001 or 2020.

The second trap is how little has happened since Leamer's paper. When he spoke in 2007, starts had been a fifth below their high for almost a year, and the recession began a few months later, in January 2008. That was a hit after the paper was published. Since then the indicator missed the recession of 2020, which had nothing to do with housing, and gave the false alarm of 2022. One hit, one miss and one false alarm are too few to judge it on.

The third is the data. The monthly estimate rests on a sample, and the Census Bureau's margin of error is often larger than the move from one month to the next, which is why I use a three-month average. The figures are also revised in the months after they are first published, and the dates of a recession are only set by the NBER months or years later, so the record above is cleaner than what anyone saw at the time.

## What This Means for a Recession Call

Over 67 years of US data, housing starts did what the textbook says: housing turned down before most recessions, and a fall of a fifth or more from the high of the previous three years came before six of the eight from 1969 to 2020. A professional who saw starts fall that far had good reason to take the risk of a recession more seriously. In December 2025 the three-month average was about 12% below its high of the previous three years.

A fall in starts raises the risk, but it says little about when a recession comes. How far ahead it came varied from one month to more than two and a half years, twice the economy carried a fall as large without a recession, and a recession that starts outside housing gives no warning in housing at all. So starts and permits are best read next to the indicators that show whether the rest of the economy is following: [the unemployment rate in the Sahm rule](/articles/sahm-rule-recession-indicator), [credit spreads](/articles/credit-spreads-recession-signal) and [the yield curve](/articles/yield-curve-inversion-recession). As I read the record, in 1973, 1980 and 2008 the fall in housing spread to jobs and credit, while in 1966 and from 2022 it stayed in housing and the economy kept growing.

[^leamer]: [Edward E. Leamer, Housing IS the Business Cycle, NBER Working Paper 13428, 2007](https://www.nber.org/papers/w13428){:target="_blank"}
[^census]: [US Census Bureau, Survey of Construction, Methodology](https://www.census.gov/construction/soc/methodology.html){:target="_blank"}

### Data and method

**Source:** US housing starts (new privately owned housing units started, seasonally adjusted annual rate) from the Census Bureau's New Residential Construction survey, monthly from January 1959. Building permits from the same survey via FRED (series PERMIT), monthly from January 1960. The 30-year fixed mortgage rate of Freddie Mac's Primary Mortgage Market Survey via FRED, weekly from April 1971. The NBER recession months via FRED. All data to 31 December 2025.

**How the series is built:** a home counts as started when digging for its foundation begins, and every home in an apartment building counts as started when the building does. The Census Bureau estimates starts from a sample of permits and of areas that issue none. The NBER recession months run from the month after a business cycle peak to the trough.

**What I did to it:** I took the three-month average of starts and of permits and compared it each month with its highest three-month average of the 36 months up to that month. For each recession I read that distance in the month before its first month. The recession of 1960 is left out because starts begin too late for a three-year high before it. A spell is a run of three months or more at least 20% below the high, with gaps of up to six months bridged. It is followed by a recession when an NBER recession begins during the spell or within 18 months of its first month. A spell that begins inside a recession (2020 at the 15% level) is left out. The mortgage rate is averaged per month, and its move is the change over the 24 months before each spell began.

**Limits:** nine recessions since 1960 are few for a firm hit rate, and the 20% level was chosen with the history in view. The monthly estimates are revised and carry a wide margin of error, and the record uses the revised data, not the figures as first published. Leamer's own measure is residential investment from the national accounts, which includes renovation and the value of what is built, while starts count homes, not their size or cost.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives the housing starts, the 30-year mortgage rate and the recession months in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Edward Leamer's [Housing IS the Business Cycle](https://www.nber.org/papers/w13428){:target="_blank"} (NBER, 2007), the paper behind the idea, and his follow-up [Housing Really Is the Business Cycle: What Survives the Lessons of 2008-09?](https://doi.org/10.1111/jmcb.12189){:target="_blank"} (Journal of Money, Credit and Banking, 2015). For the other side of the economy, see [the leading indicators tested against the stock market](/articles/leading-economic-indicators-stocks).

{% include ft-charts-script.html %}
