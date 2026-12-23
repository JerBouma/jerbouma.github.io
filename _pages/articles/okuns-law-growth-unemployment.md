---
title: "Okun's Law Tested: Growth and Unemployment"
seo_title: "Okun's Law Tested: US Growth and Unemployment Since 1961"
date: 2029-10-02 15:00:00 +0200
last_modified_at: 2027-10-07
permalink: /articles/okuns-law-growth-unemployment
excerpt: "From 2011 to 2019 US unemployment fell every year on modest growth, where Arthur Okun's equation of 1962 said it should rise. His link between growth and jobs still holds, but the growth it takes to keep unemployment steady fell from about 4% a year to about 2.4%."
description: "Okun's law tested on US data since 1961 and twenty countries. The growth that keeps unemployment steady fell from about 4% to 2.4%, and 2020 broke the rule."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "A growth forecast says little about jobs without a rule that links the two. Arthur Okun wrote one down in 1962, and a large part of it still works on years he never saw."
key_points:
  - "Okun's equation of 1962 worked well for the two decades after it, on years he never saw."
  - "The growth that keeps US unemployment steady fell from about 4% a year before 1984 to about 2.4% since, mainly because the number of people looking for work grows more slowly."
  - "In 2020 job support schemes kept unemployment in Europe far below what the rule gave, while in the United States it rose by more than the rule gave."
cover:
  image: /assets/images/articles/okuns-law-growth-unemployment/cover.jpg
  alt: "Painting of a dark iron rolling mill full of workers, some pushing a glowing bar of iron through the rollers while others wash themselves or eat at the side."
  credit: "Adolph Menzel, The Iron Rolling Mill, 1872 to 1875, Alte Nationalgalerie, Berlin, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Adolph_Menzel_-_Eisenwalzwerk_-_Google_Art_Project.jpg"
  position: "50% 65%"
  creator: "Adolph Menzel"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2011 to 2019 the American economy grew by about 2.4% a year, and unemployment went down every single year, from almost 10% to under 4%. According to the equation that Arthur Okun published in 1962, it should have gone up in each of those years.

Does that mean Okun's law is wrong? No, the main idea holds: when an economy grows faster, unemployment falls, and in a recession it rises. What changed is the growth an economy needs just to keep unemployment where it is. In the United States that was about 4% a year before 1984 and about 2.4% since, leaving out the pandemic years.

Every scenario that goes from growth to jobs, and from jobs to defaults or house prices, uses this rule somewhere. I test it on American data from 1961 to 2025 and on twenty countries from 1980. It links two national figures and can't say which of the two moves the other.

## Okun's Equation Held for Two Decades After He Wrote It

Okun worked for the Council of Economic Advisers and wanted to know how much the economy could produce with [unemployment at 4%](https://web.archive.org/web/20090816053208/http://cowles.econ.yale.edu/P/cp/p01b/p0190.pdf){:target="_blank"}. He compared growth and unemployment from 1947 to 1960 and found that without growth, unemployment rises, because more people come looking for work and each worker produces more every year. Every point of growth took 0.3 points off that rise, so at 4% growth a year unemployment stayed where it was. His line held up for two decades on years he had not seen:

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

**From 1961 to 1983 his equation missed the yearly change in unemployment by only about a third of a point on average, which is as close as a line fitted to those years afterwards.** After 1984 faster growth still came with falling unemployment, but most years lie below his line: unemployment did better than his equation gave for the same growth, and the typical miss doubled.

## Unemployment Holds Steady at Much Lower Growth

The rule has two parts: how strongly unemployment reacts to growth, and how much growth it takes before unemployment starts to fall. The second part is the one that moved, seen over the twenty years up to each year:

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

**The growth that keeps unemployment steady has fallen step by step since Okun's time, to about half of the 4% a year he found.** The fall is too large to be chance.

Growth comes from more jobs and from more output per job. In the twenty years to 1980 the number of jobs grew by 2.6% a year, and in the twenty years to 2025 by less than 1%, while output per job grew at roughly the same pace in both. With fewer new people looking for work, the economy needs to add fewer jobs, and so to grow less, to keep unemployment where it is.

The data also seems to say that unemployment now reacts about twice as strongly to growth as it used to. I wouldn't build on that, as it comes almost entirely from 2009 and the pandemic years.

## An Updated Rule Misses by Less

Someone who used the rule all this time would have updated it along the way, each year using the twenty years before it. Given the growth that actually happened, here is how both versions did:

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

**Since 1981 the updated rule has missed by about half a point of unemployment a year on average, a quarter less than Okun's own equation.** Simply assuming that unemployment won't change at all would have missed by about 0.8 points, so the rule adds something, but less than the neat line in a textbook suggests.

Neither version saw the 2010s coming, when unemployment fell by almost 6 points while Okun's equation had it rising. Output per job grew at about half its usual pace in those years, so modest growth still created many jobs. That is my reading, and the rule can't see it, as it knows growth and nothing else.

## Spain's Unemployment Reacts Most and Japan's Least

In every country faster growth comes with falling unemployment, but by very different amounts. Here is how much unemployment falls for one point of extra growth in twenty countries:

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

**A point of extra growth took almost a full point off unemployment in Spain and hardly anything in Japan.** In the typical country it was a little over a quarter of a point. Laurence Ball, Daniel Leigh and Prakash Loungani did this before me and called the law ["a strong and stable relationship in most countries"](https://ideas.repec.org/p/nbr/nberwo/18668.html){:target="_blank"}. For Spain they point to its many [temporary contracts](https://www.imf.org/en/publications/wp/issues/2016/12/31/okun-s-law-fit-at-50-40236){:target="_blank"}, and for Japan to the tradition of lifetime employment.

Using one number for several countries therefore doesn't work. A recession that puts many Americans out of work can leave unemployment in Japan nearly unchanged, even though Japan loses output too.

## The Pandemic Broke the Rule in Both Directions

In 2020 output fell sharply almost everywhere. Each country's own rule, based on 1980 to 2019, said how much unemployment should change after such a fall, and the outcomes were often far off:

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

**In Spain the rule gave a rise in unemployment of almost 12 points, and the actual rise was just over 1.** Governments paid firms to keep their staff at home, and by May 2020 such schemes supported [about 50 million jobs](https://blogs.lse.ac.uk/covid19/2020/08/05/its-time-to-target-job-retention-schemes-to-save-jobs-that-will-still-be-viable){:target="_blank"} in the OECD countries. The United States went the other way: unemployment rose by more than twice what its own rule gave.

A rule that includes that year in its data learns the wrong lesson. Adding the years from 2020 roughly halves how strongly Spain's unemployment reacts to growth, which says something about the job support schemes and little about the next ordinary recession. I would leave 2020 and 2021 out.

Many people also remember the rule the other way round, as Okun put it, with a point of unemployment costing about 3% of output. Measured directly, as the output that goes with a point of unemployment, the data gives closer to 2%. A loose link between two figures can't simply be turned around. Next to that, GDP is revised for years. American output per person in the year to the end of 2008 was first reported as down by less than 2%, and later by [almost 4%](https://www.frbsf.org/research-and-insights/publications/economic-letter/2014/04/okun-law-deviation-unemployment-recession/){:target="_blank"}, so part of the 'broken' law of those years was a first estimate that looked too good.

## What This Means for a Recession Scenario

For a scenario I would fit the rule per country, on years up to 2019, and then check how much growth it needs to keep unemployment flat, because that number does most of the work. With American data since 1984 a year without growth adds about a point of unemployment, while Okun's own equation would still have unemployment rising at 2% growth.

I would also put a margin around it. A typical miss is half a point a year, and in a recession it can be far more: in 2009 unemployment rose by 3.5 points, where the updated rule gave 2. Whether unemployment then feeds through to prices is a separate question, for which [the Phillips curve](/articles/phillips-curve-unemployment-inflation) is the usual tool.

In 2025 the American economy grew by about 2% and unemployment went up by a quarter of a point, in line with a rule that needs 2.4% to keep it flat. What I would watch is the number of people who want to work. The more slowly that number grows, the less growth it takes to keep unemployment low, and the less a low unemployment rate says about how the economy is doing.

### Data and method

**Source:** real GDP and unemployment per year from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, up to 2025. The number of American jobs outside farming comes from the Bureau of Labor Statistics via FRED.

**How the series is built:** the change in unemployment is the difference between two yearly averages, in percentage points. Growth is the change in yearly real GDP.

**What I did to it:** a straight line through the yearly changes in unemployment and growth, for each period and country. The growth that keeps unemployment steady is where this line crosses zero. Okun's equation is for a quarter, and I added it up over four quarters. The standard errors, which allow for years that resemble each other, are in the notes of the charts.

**Limits:** the test uses the growth that actually happened, so a forecast has the error of the growth figure on top. Figures are the revised ones, and those of 2025 can still change. Unemployment leaves out people who stopped looking for work. Okun worked with gross national product, which for the United States is close to GDP.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has [Okun's law](/projects/financetoolkit/docs/economics/okun-s-law) and [the unemployment rate](/projects/financetoolkit/docs/economics/unemployment-rates) for many countries. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Arthur Okun, [Potential GNP: Its Measurement and Significance](https://web.archive.org/web/20090816053208/http://cowles.econ.yale.edu/P/cp/p01b/p0190.pdf){:target="_blank"} (American Statistical Association, 1962). Laurence Ball, Daniel Leigh and Prakash Loungani, [Okun's Law: Fit at 50?](https://ideas.repec.org/a/wly/jmoncb/v49y2017i7p1413-1441.html){:target="_blank"} (Journal of Money, Credit and Banking, 2017). Mary Daly, John Fernald, Òscar Jordà and Fernanda Nechio, [Interpreting Deviations from Okun's Law](https://www.frbsf.org/research-and-insights/publications/economic-letter/2014/04/okun-law-deviation-unemployment-recession/){:target="_blank"} (Federal Reserve Bank of San Francisco, 2014).

{% include ft-charts-script.html %}
