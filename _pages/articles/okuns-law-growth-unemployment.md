---
title: "Okun's Law Tested: Growth and Unemployment"
seo_title: "Okun's Law Tested: US Growth and Unemployment Since 1961"
date: 2027-10-07 15:00:00 +0200
last_modified_at: 2027-10-07
permalink: /articles/okuns-law-growth-unemployment
excerpt: "From 2011 to 2019 the US economy grew by 2.4% a year and unemployment fell from 9.6% to 3.7%. With the equation Arthur Okun published in 1962 it would have gone up every year. His link between growth and jobs held, and the growth it takes to keep unemployment steady fell from 4.0% to 2.4%."
description: "Okun's law tested on US data since 1961 and twenty countries. The growth that keeps unemployment steady fell from 4.0% to 2.4%, and 2020 broke the rule."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "A growth forecast says little about jobs without a rule that links the two. Arthur Okun wrote one down in 1962, and a large part of it still works on years he never saw."
key_points:
  - "From 1961 to 1983 Okun's equation missed the yearly change in US unemployment by 0.35 points on average, without using any of those years."
  - "The growth at which US unemployment stays the same went from 4.0% a year in 1961 to 1983 to 2.4% from 1984, with 2020 and 2021 left out."
  - "In 2020 the rule gave 11.6 points more unemployment in Spain and 4.3 in the United Kingdom. The actual rises were 1.4 and 0.8 points."
cover:
  image: /assets/images/articles/okuns-law-growth-unemployment/cover.jpg
  alt: "Painting of a dark iron rolling mill full of workers, some pushing a glowing bar of iron through the rollers while others wash themselves or eat at the side."
  credit: "Adolph Menzel, The Iron Rolling Mill, 1872 to 1875, Alte Nationalgalerie, Berlin, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Adolph_Menzel_-_Eisenwalzwerk_-_Google_Art_Project.jpg"
  position: "50% 65%"
  creator: "Adolph Menzel"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2011 to 2019 the American economy grew by 2.4% a year on average, and unemployment went down every single year, from 9.6% in 2010 to 3.7% in 2019. With the equation that Arthur Okun published in 1962 it should have gone up in each of those nine years.

Does that mean Okun's law is wrong? No, the main idea holds: when an economy grows faster, unemployment falls, and in a recession it rises. What changed is the growth an economy needs just to keep unemployment where it is. In the United States that was 4.0% a year from 1961 to 1983 and 2.4% from 1984 to 2025, leaving out the pandemic years 2020 and 2021.

Every scenario that goes from growth to jobs, and from jobs to defaults or house prices, uses this rule somewhere. I test it on American data from 1961 to 2025 and on twenty countries from 1980. It is a link between two national figures, and it can't say which of the two moves the other.

## Okun's Equation Held for the Next 23 Years

Okun worked for the Council of Economic Advisers and wanted to know how much the economy could produce with [unemployment at 4%](https://web.archive.org/web/20090816053208/http://cowles.econ.yale.edu/P/cp/p01b/p0190.pdf){:target="_blank"}. One of his three methods compared the two quarter by quarter, from 1947 to 1960. Without growth, unemployment rose by 0.3 points in a quarter, because the number of people looking for work and the output per worker both keep growing. Every percent of growth took 0.3 points off.

Over a full year this means that unemployment stays the same at 4% growth. His line, drawn through years he had not seen:

{% capture code_us %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
us = "United States"

growth = economics.get_gross_domestic_product(us, inflation_adjusted=True, growth=True, rounding=8)[us]
unemployment = economics.get_unemployment_rate(us, period="yearly", rounding=8)[us]

data = pd.DataFrame({"Growth": growth, "Change": unemployment.diff()}).astype(float).loc["1961":]

# Okun's equation for a quarter, 0.30 - 0.30 times growth, over four quarters
data["Okun"] = 4 * 0.0030 - 0.30 * data["Growth"]

miss = (data["Change"] - data["Okun"]).abs()
average_miss = {"1961 to 1983": miss.loc["1961":"1983"].mean(), "1984 to 2025": miss.loc["1984":].mean()}

# the best line through the years themselves, and what a point of unemployment says about growth
early = data.loc["1961":"1983"]
slope, constant = np.polyfit(early["Growth"], early["Change"], 1)
turned_around = np.polyfit(early["Change"], early["Growth"], 1)[0]
```
{% endcapture %}
{% include ft-chart.html id="okl-us" src="/assets/data/article-charts.json" label="Growth and the change in unemployment in the United States, 1961 to 2025" code=code_us mcp="What were the yearly growth of real GDP and the yearly unemployment rate in the United States from 1960 to 2025?" %}

**From 1961 to 1983 his equation was off by 0.35 points a year on average.** That is about as good as a line fitted to those years afterwards.

The second tab shows what went wrong later. The dots still slope down, but most of them lie below the line. Unemployment did better than the growth of those years would have given in Okun's time, and the average miss doubled to 0.74 points.

## Unemployment Holds Steady at Much Lower Growth

The rule has two parts: how strongly unemployment reacts, and how much growth it takes before it starts to fall. The second one moved. Over the twenty years up to each year:

{% capture code_steady %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
us = "United States"

# Okun's law over every window of twenty years
economics = Economics(start_date="1961-01-01", end_date="2025-12-31")
rule = economics.get_okuns_law(us, period="yearly", window=20, rounding=8)[us].dropna()

needed = rule["Potential Growth"]
slope = rule["Okun Coefficient"]

# the growth of jobs and of output per job, averaged over the same windows
longer = Economics(start_date="1959-01-01", end_date="2025-12-31")
payrolls = longer.get_nonfarm_payrolls()[us].astype(float)
jobs = payrolls.groupby(payrolls.index.year).mean().pct_change()

growth = longer.get_gross_domestic_product(us, inflation_adjusted=True, growth=True, rounding=8)[us].astype(float)
growth.index = growth.index.year

parts = pd.DataFrame({"Jobs": jobs, "Output per job": growth - jobs}).loc[1961:]
averages = parts.rolling(20).mean().dropna()

# the years in which output per job grew slowly
nine_years = parts.loc[2011:2019].mean()
```
{% endcapture %}
{% include ft-chart.html id="okl-steady" src="/assets/data/article-charts.json" label="Growth that keeps US unemployment unchanged, 1980 to 2025" code=code_steady mcp="What does Okun's law give for the United States on yearly data from 1961 to 2025 with a rolling window of 20 years, with the coefficient and the potential growth for every year?" %}

**Unemployment stayed the same at 4.0% growth in the twenty years to 1980, at 3.0% in those to 2000 and at 2.0% in those to 2025.** This fall is too large to be chance.

The second tab shows where it comes from. Growth consists of more jobs and more output per job. The number of jobs grew by 2.6% a year in the twenty years to 1980 and by 0.9% in those to 2025, while output per job grew by just over 1% a year in both. With fewer new people looking for work, the economy needs fewer new jobs to give them one.

In the third tab the slope goes from -0.4 to -0.8, so it looks as if unemployment reacts twice as strongly as it did. I wouldn't build on that. The jump comes from 2009 and the pandemic, and without 2009, 2020 and 2021 the slope of the last twenty years is 0.4 again.

## An Updated Rule Misses by Less

Someone who used the rule all this time would have refitted it along the way. The next chart compares Okun's equation with a version that is fitted every year to the twenty years before it. Both get the growth that actually happened:

{% capture code_forecast %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1961-01-01", end_date="2025-12-31")
us = "United States"

growth = economics.get_gross_domestic_product(us, inflation_adjusted=True, growth=True, rounding=8)[us].astype(float)
change = economics.get_unemployment_rate(us, period="yearly", rounding=8)[us].astype(float).diff()

# the rule of the twenty years before, so without the year it has to explain
rule = economics.get_okuns_law(us, period="yearly", window=20, rounding=8)[us].shift(1)

compared = pd.DataFrame({
    "Actual": change,
    "Okun in 1962": 0.012 - 0.30 * growth,
    "Updated": rule["Intercept"] + rule["Okun Coefficient"] * growth,
}).loc["1981":]

misses = compared.sub(compared["Actual"], axis=0).abs().mean()
no_change = compared["Actual"].abs().mean()
```
{% endcapture %}
{% include ft-chart.html id="okl-forecast" src="/assets/data/article-charts.json" label="Change in US unemployment and two versions of Okun's rule, 1981 to 2025" code=code_forecast mcp="What were the yearly growth of real GDP and the yearly unemployment rate in the United States from 1980 to 2025, and what does Okun's law with a rolling window of 20 years give for each year?" %}

**From 1981 to 2025 the updated rule missed by 0.5 points a year on average and the old one by 0.7.** Assuming that unemployment doesn't change at all misses by 0.8, so the rule does add something, but less than the neat line in a textbook suggests.

Neither version saw the 2010s coming. From 2011 to 2019 unemployment fell by 5.9 points in total, where Okun's equation gives a rise of 4.4. Output per job grew by only 0.7% a year in that period, about half its usual pace, so modest growth still created many jobs. That is my reading of it, and the rule can't see it, as it knows growth and nothing else.

## Spain's Unemployment Reacts Most and Japan's Least

The law has the same sign everywhere and a very different size. How many points unemployment falls for one point of extra growth, in twenty countries:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = [
    "United States", "Canada", "United Kingdom", "Germany", "France", "Italy", "Spain",
    "Netherlands", "Belgium", "Sweden", "Norway", "Denmark", "Finland", "Switzerland",
    "Austria", "Ireland", "Portugal", "Japan", "Australia", "New Zealand",
]

before_pandemic = Economics(start_date="1980-01-01", end_date="2019-12-31")
until_2019 = before_pandemic.get_okuns_law(countries, period="yearly")

with_pandemic = Economics(start_date="1980-01-01", end_date="2025-12-31")
until_2025 = with_pandemic.get_okuns_law(countries, period="yearly")

reaction = -until_2019["Okun Coefficient"].sort_values()
median = reaction.median()
```
{% endcapture %}
{% include ft-chart.html id="okl-countries" src="/assets/data/article-charts.json" label="Fall in unemployment per point of growth in twenty countries" code=code_countries mcp="What does Okun's law give on yearly data from 1980 to 2019 for the United States, Canada, the United Kingdom, Germany, France, Italy, Spain, the Netherlands, Belgium, Sweden, Norway, Denmark, Finland, Switzerland, Austria, Ireland, Portugal, Japan, Australia and New Zealand?" %}

**A point of growth took 0.86 points off unemployment in Spain and 0.07 in Japan, with 0.28 as the middle of the twenty countries.** Laurence Ball, Daniel Leigh and Prakash Loungani did this before me and called the law ["a strong and stable relationship in most countries"](https://ideas.repec.org/p/nbr/nberwo/18668.html){:target="_blank"}. They find no link with how strict the rules on dismissal are. For Spain they point at [temporary contracts](https://www.imf.org/en/publications/wp/issues/2016/12/31/okun-s-law-fit-at-50-40236){:target="_blank"}, about a third of all jobs, and for Japan at the tradition of lifetime employment.

This matters for anyone who uses one number for several countries. A recession that costs many Americans their job can leave unemployment in Japan nearly unchanged. Output is lost there as well, so a low unemployment rate in a Japanese scenario doesn't mean that the recession was mild.

## One Year Can Halve the Number

In 2020 the rule failed in both directions. Each country's own line from 1980 to 2019, given the growth of that year, against what happened:

{% capture code_2020 %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

countries = ["United States", "Canada", "Spain", "United Kingdom", "Portugal", "France", "Italy", "Germany"]

history = Economics(start_date="1980-01-01", end_date="2019-12-31")
rule = history.get_okuns_law(countries, period="yearly", rounding=8)

pandemic = Economics(start_date="2019-01-01", end_date="2020-12-31")
growth = pandemic.get_gross_domestic_product(countries, inflation_adjusted=True, growth=True, rounding=8)
unemployment = pandemic.get_unemployment_rate(countries, period="yearly", rounding=8)

compared = pd.DataFrame({
    "Rule": rule["Intercept"] + rule["Okun Coefficient"] * growth.loc["2020"].squeeze(),
    "Actual": unemployment.diff().loc["2020"].squeeze(),
})
```
{% endcapture %}
{% include ft-chart.html id="okl-2020" src="/assets/data/article-charts.json" label="Change in unemployment in 2020 against Okun's rule in eight countries" code=code_2020 mcp="What were real GDP growth in 2020 and the unemployment rates of 2019 and 2020 in the United States, Canada, Spain, the United Kingdom, Portugal, France, Italy and Germany?" %}

**The rule gave 11.6 points more unemployment in Spain and the actual rise was 1.4.** Governments paid firms to keep their staff at home, and by May 2020 such schemes supported [about 50 million jobs](https://blogs.lse.ac.uk/covid19/2020/08/05/its-time-to-target-job-retention-schemes-to-save-jobs-that-will-still-be-viable){:target="_blank"} in the OECD countries. The United States went the other way. Output fell by 2.1% and unemployment rose by 4.4 points, more than twice what its own line gave.

A line fitted through that year learns the wrong lesson, and that is the first trap. Spain's number drops from 0.86 to 0.47 when 2020 to 2025 are added, which says something about the furlough schemes and little about the next ordinary recession. I would leave 2020 and 2021 out.

The second trap is turning the rule around. Okun concluded that a point of unemployment costs about 3% of output, and many people remember it that way. Dividing 1 by the slope of 1961 to 1983 gives 2.7%. But if you ask the same years directly how much lower output growth was with a point more unemployment, the answer is 2.1%. Growth and unemployment don't move together perfectly, so the rule for one can't simply be flipped to get the other.

The third is GDP itself. It is revised for years. American output per person over the year to the end of 2008 was first reported as down by less than 2%, and later by [almost 4%](https://www.frbsf.org/research-and-insights/publications/economic-letter/2014/04/okun-law-deviation-unemployment-recession/){:target="_blank"}, so part of the 'broken' law of those years was a first estimate that looked too good. Irish GDP even grew by 25% in 2015, while unemployment fell by 2 points, about as much as in the year before.

## What This Means for a Recession Scenario

For a scenario I would fit the rule per country, on years up to 2019, and then check the growth at which it keeps unemployment flat. That second number does most of the work. With American data from 1984, without the pandemic, a year of zero growth adds about 1 point of unemployment. With Okun's own equation it is 1.2, and a scenario with 2% growth then already has rising unemployment in it.

I would also put a margin around it. A typical miss is half a point a year, and in the years that matter most it was more: in 2009 unemployment rose by 3.5 points, where the updated rule gave 2.0. A loan portfolio that can only stand the number on the line has no room for that. Whether unemployment then feeds through to prices is a separate question, for which [the Phillips curve](/articles/phillips-curve-unemployment-inflation) is the usual tool.

In 2025 the American economy grew by 2.1% and unemployment went up by a quarter of a point to 4.3%, in line with a rule that needs 2.4%. What I would watch is the growth in the number of people who want to work. The slower it is, the less growth it takes to keep unemployment low, and the less a low unemployment rate says about how the economy is doing.

### Data and method

**Source:** real GDP and unemployment per year from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, up to 2025. The number of American jobs outside farming comes from the Bureau of Labor Statistics via FRED.

**How the series is built:** the change in unemployment is the difference between two yearly averages, in percentage points. Growth is the change in yearly real GDP.

**What I did to it:** a straight line through the yearly changes in unemployment and growth, for each period and country. The growth that keeps unemployment steady is where this line crosses zero. Okun's equation is for a quarter, and I added it up over four quarters. The standard errors, which allow for years that resemble each other, are in the notes of the charts.

**Limits:** the test uses the growth that actually happened, so a forecast has the error of the growth figure on top. Figures are the revised ones, and those of 2025 can still change. Unemployment leaves out people who stopped looking for work. Okun worked with gross national product, which for the United States is close to GDP.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has [Okun's law](/projects/financetoolkit/docs/economics/okun-s-law) and [the unemployment rate](/projects/financetoolkit/docs/economics/unemployment-rates) for many countries. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Arthur Okun, [Potential GNP: Its Measurement and Significance](https://web.archive.org/web/20090816053208/http://cowles.econ.yale.edu/P/cp/p01b/p0190.pdf){:target="_blank"} (American Statistical Association, 1962). Laurence Ball, Daniel Leigh and Prakash Loungani, [Okun's Law: Fit at 50?](https://ideas.repec.org/a/wly/jmoncb/v49y2017i7p1413-1441.html){:target="_blank"} (Journal of Money, Credit and Banking, 2017). Mary Daly, John Fernald, Òscar Jordà and Fernanda Nechio, [Interpreting Deviations from Okun's Law](https://www.frbsf.org/research-and-insights/publications/economic-letter/2014/04/okun-law-deviation-unemployment-recession/){:target="_blank"} (Federal Reserve Bank of San Francisco, 2014).

{% include ft-charts-script.html %}
