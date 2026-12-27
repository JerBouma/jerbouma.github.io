---
title: "The 90% Debt Threshold Tested: Growth Slowed First"
seo_title: "Reinhart-Rogoff 90% Debt Threshold Tested, 1800 to 2025"
date: 2035-10-16 15:00:00 +0200
last_modified_at: 2035-10-16
permalink: /articles/debt-growth-90-percent-threshold
excerpt: "In 20 advanced economies from 1946 to 2025, growth was about a point slower in years with government debt above 90% of GDP. Most of that gap came from when and where debt was high, and growth had often slowed before the debt got there."
description: "The Reinhart-Rogoff 90% debt threshold tested on 20 advanced economies, 1800 to 2025: slower growth with high debt, no clear line at 90%, slow growth often first."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "In 2010 two economists found that growth fell off once government debt passed 90% of GDP, and the number went straight into the debate on austerity. I tested it on two centuries of data from the same 20 countries."
key_points:
  - "From 1946 to 2025, median growth was 1.9% a year in years with government debt above 90% of GDP, against 2.8% at 60% to 90% and 4.6% below 30%."
  - "Growth dropped by about a point just below 90% of GDP, but compared with other countries in the same year that step almost disappeared, and growth was only clearly lower above about 110%."
  - "In the typical case of the 13 times since 1950 that debt rose above 90%, growth had already slowed in the years before. After 2010 the gap with other countries halved."
cover:
  image: /assets/images/articles/debt-growth-90-percent-threshold/cover.jpg
  alt: "An impressionist painting of the Houses of Parliament in London as a dark blue silhouette against a pink and yellow sunset sky, with sunlight glittering on the Thames and a small boat in the water."
  credit: "Claude Monet, The Houses of Parliament, Sunset, 1903, National Gallery of Art, Washington, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Claude_Monet,_The_Houses_of_Parliament,_Sunset,_1903,_NGA_46523.jpg"
  position: "50% 20%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From 1946 to 2025, 20 advanced economies grew by a median 1.9% a year in the years their government debt was above 90% of GDP. In the years their debt was below 30% of GDP, they grew by 4.6%.

Does high government debt slow an economy down, and is 90% of GDP the point where it starts? High debt did go with slower growth, by about a point a year. Most of that gap came from when and where debt was high, though, and growth had often slowed before the debt rose. The answer matters for every budget debate, because a hard line at 90% would argue for cutting debt quickly at almost any cost. The test shows how debt and growth moved together, not how much one caused the other. I use the Global Macro Database, with government debt and real GDP for the same 20 countries Reinhart and Rogoff studied, from 1800 to 2025.

## Above 90% of GDP, Growth Was About a Point Slower

The idea comes from Carmen Reinhart and Kenneth Rogoff. In a short paper of 2010, "Growth in a Time of Debt", they sorted the years of 44 countries by the size of government debt and compared growth. They found little difference below 90% of GDP, and above it median growth about one percent lower than at lower levels of debt.[^rr] With governments borrowing heavily after the financial crisis of 2008, the 90% figure was widely quoted in the debate on cutting deficits.

I redo their test for the 20 advanced economies, sorting every country and year into the same four groups by debt as a share of GDP and taking the median growth in each. The median is the middle year when they are put in order, so one wild year can't move it. Growth fell as debt rose:

{% capture code_buckets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

countries = [
    "Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Ireland",
    "Italy", "Japan", "Netherlands", "New Zealand", "Norway", "Portugal", "Spain", "Sweden", "United Kingdom",
    "United States",
]

economics = Economics(start_date="1800-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=countries, rounding=30)
output = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, rounding=30)
for frame in (debt, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)

# growth in each year against the debt ratio of the same year
growth = output[countries].pct_change(fill_method=None)
data = pd.DataFrame({"debt": debt[countries].stack(), "growth": growth.stack()}).dropna()

groups = [-1, 0.3, 0.6, 0.9, 100]
medians = {}
for first, last in [(1946, 2009), (1946, 2025), (1800, 2025)]:
    part = data.loc[first:last]
    medians[f"{first} to {last}"] = part.groupby(pd.cut(part["debt"], groups), observed=False)["growth"].median()
medians = pd.DataFrame(medians)
```
{% endcapture %}
{% include ft-chart.html id="dgt-buckets" src="/assets/data/article-charts.json" label="Real GDP growth by government debt to GDP in 20 advanced economies" code=code_buckets mcp="For Australia, Austria, Belgium, Canada, Denmark, Finland, France, Germany, Greece, Ireland, Italy, Japan, the Netherlands, New Zealand, Norway, Portugal, Spain, Sweden, the United Kingdom and the United States, what was government debt as a share of GDP and real GDP growth in each year from 1946 to 2025, and what was the median growth in years with debt below 30, 30 to 60, 60 to 90 and above 90 percent of GDP?" %}

**From 1946 to 2009, the post-war years up to their paper, median growth was 2.1% a year with debt above 90% of GDP, against 3.1% at 60% to 90%.** That is the gap of about a point they found. With the years up to 2025 added it is 1.9% against 2.8%, and over the whole period from 1800 it is about half a point.

Averages are where the paper ran into trouble. In 2013 Thomas Herndon, Michael Ash and Robert Pollin of the University of Massachusetts found a spreadsheet error that left five countries out of the average, next to data that had been left out and a way of weighting countries they disagreed with. Corrected, average growth above 90% was not dramatically different from growth at lower levels of debt.[^hap] Reinhart and Rogoff accepted the spreadsheet error, but not the other two points. My data is in line with both sides here: the median gap is there, and the average depends heavily on which years go in.

## The Step Below 90% Was Mostly the Era

A threshold means that something changes at a certain level: growth holds up below it and drops above it. To see whether 90% is such a point, I cut the debt groups finer, in steps of 10 points of GDP. Growth did drop by about a point, from about 3% a year at 70% to 80% of GDP to about 2% at 80% to 90%, and then hardly changed up to 130%:

{% capture code_bins %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

countries = [
    "Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Ireland",
    "Italy", "Japan", "Netherlands", "New Zealand", "Norway", "Portugal", "Spain", "Sweden", "United Kingdom",
    "United States",
]

economics = Economics(start_date="1945-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=countries, rounding=30)
output = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, rounding=30)
for frame in (debt, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)

growth = output[countries].pct_change(fill_method=None)

# growth against the same year: minus the median growth of the 20 countries in that year
relative = growth.sub(growth.median(axis=1), axis=0)
data = pd.DataFrame({"debt": debt[countries].stack(), "growth": growth.stack(), "relative": relative.stack()}).dropna()
data = data.loc[1946:2025]

steps = [-1, 0.3] + [x / 100 for x in range(40, 160, 10)] + [100]
groups = pd.cut(data["debt"], steps)
result = pd.DataFrame({
    "Country-years": data.groupby(groups, observed=False).size(),
    "Median growth": data.groupby(groups, observed=False)["growth"].median(),
    "Against the same year": data.groupby(groups, observed=False)["relative"].median(),
})
```
{% endcapture %}
{% include ft-chart.html id="dgt-bins" src="/assets/data/article-charts.json" label="Real GDP growth by government debt to GDP in steps of 10 points, 1946 to 2025" code=code_bins mcp="For the 20 advanced economies Australia, Austria, Belgium, Canada, Denmark, Finland, France, Germany, Greece, Ireland, Italy, Japan, the Netherlands, New Zealand, Norway, Portugal, Spain, Sweden, the United Kingdom and the United States, what was government debt as a share of GDP and real GDP growth in each year from 1946 to 2025, and what was the median growth for debt in steps of 10 percentage points of GDP?" %}

Much of that step has nothing to do with debt. Most of the years with low debt fell in the fast growth of the 1950s to the 1970s, when Europe and Japan were rebuilding, and most of the years with high debt came after 1990, when growth everywhere was slower. To take that out, I compare each country with the median growth of all 20 in the same year.

**Against other countries in the same year, the step just below 90% almost disappeared, and growth was only clearly lower above about 110% of GDP.** Those years are few, 149 of the 1,588 from 1946 to 2025, and 70% of them come from five countries: Japan after the late 1990s, Italy, Belgium, Greece in the euro crisis and the United Kingdom in the decade after the Second World War. In 2014 economists at the IMF came to a similar conclusion with a larger dataset: they found "no evidence of any particular debt threshold" above which growth suffers badly.[^imf]

## Growth Had Often Slowed Before Debt Rose Above 90%

The debt ratio is debt divided by GDP, so a recession raises it in two ways at once: tax revenue falls while spending rises, and the GDP it is measured against shrinks. Slow growth can push debt above 90% as much as high debt can slow growth. One way to see which comes first is to follow growth in the years around the moment debt crosses the line. Since 1950 debt rose above 90% of GDP after five years below it 13 times, from Belgium in 1982 to the United Kingdom in 2020, and growth was already slowing on the way up:

{% capture code_cross %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

countries = [
    "Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Ireland",
    "Italy", "Japan", "Netherlands", "New Zealand", "Norway", "Portugal", "Spain", "Sweden", "United Kingdom",
    "United States",
]

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=countries, rounding=30)
output = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, rounding=30)
for frame in (debt, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)
growth = output[countries].pct_change(fill_method=None)

# the years since 1950 in which debt rose above 90% of GDP after five years at or below it
events = []
for country in countries:
    for year in range(1950, 2021):
        if debt[country].get(year, np.nan) > 0.9 and all(debt[country].get(year - k, np.nan) <= 0.9 for k in range(1, 6)):
            events.append((country, year))

# growth from five years before to five years after each crossing
window = range(-5, 6)
paths = pd.DataFrame({f"{c} {y}": [growth[c].get(y + k, np.nan) for k in window] for c, y in events}, index=window)
median_path = paths.median(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="dgt-cross" src="/assets/data/article-charts.json" label="Real GDP growth around the year government debt rose above 90 percent of GDP" code=code_cross mcp="What was government debt as a share of GDP and real GDP growth in each year from 1977 to 2025 for Belgium, Canada, France, Greece, Ireland, Italy, Japan, Portugal, Spain, the United Kingdom and the United States, and in which years did debt rise above 90 percent of GDP?" %}

**In the typical episode growth slowed in the years before debt rose above 90%, from almost 3% a year to under 1% in the year of the crossing.** That fits debt pushed up by a slowdown, as in the United States in 2010 after the financial crisis, or the United Kingdom in 2020, when the pandemic closed much of the economy. What came after was mixed. Growth was faster in the five years after the crossing than in the five years before in 7 of the 13 episodes, while Italy after 1990, Japan after 1997 and Portugal after 2010 grew more slowly than before.

That does not make debt harmless. The crossing year is by its nature often a recession year, and a country can recover from that and still grow more slowly than it would have with less debt. But it does show that the slow growth Reinhart and Rogoff found above 90% was partly there before the debt. Ugo Panizza and Andrea Presbitero came to a similar view for OECD countries, with a statistical method built to separate the two directions: once they allowed for growth driving debt, they found no evidence that public debt had a causal effect on growth.[^pp]

## After 2010 the Gap Halved

A good test of an idea is what happens after it is published. The paper appeared in 2010, just as Greece's debt crisis began and the euro crisis spread to Ireland, Portugal, Spain and Italy. In the 16 years that followed, more of the 20 countries had debt above 90% than ever before. Comparing those countries with the others in the same year, year by year, the gap shrank:

{% capture code_gap %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

countries = [
    "Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Ireland",
    "Italy", "Japan", "Netherlands", "New Zealand", "Norway", "Portugal", "Spain", "Sweden", "United Kingdom",
    "United States",
]

economics = Economics(start_date="1945-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=countries, rounding=30)
output = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True, rounding=30)
for frame in (debt, output):
    frame.index = frame.index.astype(str).str[:4].astype(int)

growth = output[countries].pct_change(fill_method=None)
data = pd.DataFrame({"debt": debt[countries].stack(), "growth": growth.stack()}).dropna()

# each year: median growth of the countries above 90% of GDP minus that of the others
gap = {}
for year in range(1946, 2026):
    rows = data.loc[year]
    high, low = rows[rows["debt"] > 0.9]["growth"], rows[rows["debt"] <= 0.9]["growth"]
    if len(high) and len(low):
        gap[year] = high.median() - low.median()
gap = pd.Series(gap)

before, after = gap.loc[:2009].median(), gap.loc[2010:].median()
```
{% endcapture %}
{% include ft-chart.html id="dgt-gap" src="/assets/data/article-charts.json" label="Growth gap between advanced economies with debt above and below 90 percent of GDP, 1946 to 2025" code=code_gap mcp="What was government debt as a share of GDP and real GDP growth from 2010 to 2025 for Belgium, Canada, France, Greece, Italy, Japan, Portugal, Spain, the United Kingdom, the United States, Germany, the Netherlands, Sweden and Denmark, and how did the growth of the countries with debt above 90 percent of GDP compare with the others in each year?" %}

**From 1946 to 2009 countries with debt above 90% grew about a point a year slower than the others in the median year, and from 2010 to 2025 only about half a point.** Over those 16 years the median growth of years with debt above 90% was 1.6%, close to the 1.7% of years at 60% to 90%. The gap swung widely from year to year, with Greece and Italy far behind in the euro crisis and the United States and Canada growing faster than most countries with less debt.

## Where the 90% Line Misleads

The first trap is the average. A handful of rebound years after the Second World War sit among the years above 90%: the Netherlands grew by 70% in 1946 and Belgium by 58%, as factories reopened. They lift the average growth above 90% from 1946 to 2009 to 3.2%, above the 2.1% median, while without those two years it is 2.3%. A test of debt and growth that uses averages ends up measuring how war damage was repaired.

The second is that a few countries carry the high-debt years. Of the 281 country-years above 90% from 1946 to 2025, five countries account for 169:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = [
    "Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Ireland",
    "Italy", "Japan", "Netherlands", "New Zealand", "Norway", "Portugal", "Spain", "Sweden", "United Kingdom",
    "United States",
]

economics = Economics(start_date="1946-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=countries, rounding=30)
debt.index = debt.index.astype(str).str[:4].astype(int)

# the number of years from 1946 to 2025 with debt above 90% of GDP, per country
years_above = (debt.loc[1946:2025, countries] > 0.9).sum().sort_values(ascending=False)
years_above = years_above[years_above > 0]
```
{% endcapture %}
{% include ft-chart.html id="dgt-countries" src="/assets/data/article-charts.json" label="Years with government debt above 90 percent of GDP by country, 1946 to 2025" code=code_countries mcp="In how many years from 1946 to 2025 was government debt above 90 percent of GDP in each of Australia, Austria, Belgium, Canada, Denmark, Finland, France, Germany, Greece, Ireland, Italy, Japan, the Netherlands, New Zealand, Norway, Portugal, Spain, Sweden, the United Kingdom and the United States?" %}

Belgium, Italy, Greece, Japan and the United Kingdom make up 60% of the years above 90%, each with its own reasons for growing slowly, from an ageing population in Japan to the euro crisis in Greece. Without them, years with debt above 90% grew by a median 2.5%, about the same as the 2.6% of years at 60% to 90%.

The third is population. Next to having more debt, the countries and decades in the high-debt group had slower population growth, which lowers GDP growth without making anyone poorer. Measured as real GDP per person, the gap between debt above 90% and debt of 60% to 90% shrinks from almost a point to about half a point from 1946 to 2025.

## What This Means for a Debt Forecast

The textbook view holds up in the data. High government debt went with slower growth, a large debt costs interest that has to be paid from taxes, and it leaves less room to respond to the next recession. Over two centuries in 20 advanced economies, growth was lowest in the years with the most debt.

What the data does not support is a line at 90% of GDP. Growth did drop just below 90%, but most of that step came from when countries had high debt, and growth had often slowed before debt got there. Measured against other countries in the same year, only debt well above 90%, from about 110% of GDP, came with clearly slower growth, and most of those years come from five countries. For a forecast of growth or of a country's debt, the level of 90% is not a tipping point to plan around. Whether debt is still rising or already falling, the interest rate on it against the growth of the economy, and why it rose in the first place say more.

[^rr]: [Carmen M. Reinhart and Kenneth S. Rogoff, Growth in a Time of Debt, American Economic Review 100(2), 2010](https://www.aeaweb.org/articles?id=10.1257/aer.100.2.573){:target="_blank"}
[^hap]: [Thomas Herndon, Michael Ash and Robert Pollin, Does High Public Debt Consistently Stifle Economic Growth? A Critique of Reinhart and Rogoff, PERI Working Paper 322, 2013](https://peri.umass.edu/publication/does-high-public-debt-consistently-stifle-economic-growth-a-critique-of-reinhart-and-rogoff/){:target="_blank"}
[^imf]: [Andrea Pescatori, Damiano Sandri and John Simon, Debt and Growth: Is There a Magic Threshold?, IMF Working Paper 14/34, 2014](https://www.imf.org/external/pubs/ft/wp/2014/wp1434.pdf){:target="_blank"}
[^pp]: [Ugo Panizza and Andrea F. Presbitero, Public debt and economic growth: Is there a causal effect?, Journal of Macroeconomics 41, 2014](https://econpapers.repec.org/RePEc:eee:jmacro:v:41:y:2014:i:c:p:21-41){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen) for gross government debt as a share of GDP, real GDP and real GDP per person of the 20 advanced economies in Reinhart and Rogoff (2010), from 1800 to 2025. Coverage grows over time: 3 countries in 1801, 18 from 1880, 19 from 1914 and all 20 from 1922. Debt for 2025 is missing for Australia, Canada, Japan and Norway, so their last year is 2024.

**How the series is built:** debt is gross government debt at the end of each year, in the database's consolidated series that combines general and central government figures, as a share of that year's GDP, which the database combines from historical and official sources. Growth is the change in real GDP from the year before.

**What I did to it:** each country-year is sorted by its debt ratio in the same year, as Reinhart and Rogoff did, into groups below 30%, 30% to 60%, 60% to 90% and above 90% of GDP, and in steps of 10 points of GDP. Medians are taken over all country-years in a group, so each year counts once and a country with more years counts more. Growth against the same year is a country's growth minus the median growth of the countries with data in that year. A crossing is a year from 1950 to 2020 with debt above 90% after five years at or below it. The growth before and after is the average of the five years on each side, and the 13 episodes are named in the chart note. The yearly gap compares the median growth of countries above and below 90% in each year that has both.

**Limits:** debt and growth move together for many reasons, and nothing here measures the effect of debt on growth. Before 1946 the data covers fewer countries and is less precise, and many of the years with high debt are years of war. The groups with the highest debt hold few country-years from few countries. My debt series are not exactly the ones Reinhart and Rogoff used.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives government debt and real GDP for each country in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Carmen Reinhart, Vincent Reinhart and Kenneth Rogoff, [Public Debt Overhangs: Advanced-Economy Episodes since 1800](https://www.aeaweb.org/articles?id=10.1257/jep.26.3.69){:target="_blank"} (2012), on the 26 episodes in which debt stayed above 90% for at least five years. Andrea Pescatori, Damiano Sandri and John Simon, [Debt and Growth: Is There a Magic Threshold?](https://www.imf.org/external/pubs/ft/wp/2014/wp1434.pdf){:target="_blank"} (2014), on why the direction of debt matters as much as its level. For how wars built up the debt of Britain and the United States and how they paid it down, see [the history of government debt](/articles/history-of-government-debt).

{% include ft-charts-script.html %}
