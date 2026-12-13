---
title: "The Phillips Curve Tested: Unemployment and Inflation"
seo_title: "Phillips Curve Data: Inflation and Unemployment Since 1861"
date: 2027-09-30 15:00:00 +0200
last_modified_at: 2027-09-30
permalink: /articles/phillips-curve-unemployment-inflation
excerpt: "In 1963 and in 1974 US unemployment was 5.6%. Prices rose 1.2% in the first year and 11.0% in the second. From 1961 to 1983 inflation rose when unemployment was low, by about 0.4 points a year for every point, and its level also depended on what people expected."
description: "The Phillips curve in the data: US unemployment was 5.6% in 1963 and 1974, with inflation at 1.2% and 11.0%. Tested on Britain and twenty countries."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Central banks raise interest rates to cool the labour market, because they expect that to slow prices down. The idea goes back to a curve drawn through British wages, and the data shows how far it can be trusted."
key_points:
  - "In the 1960s a point less unemployment in the United States went together with about 1.2 points more inflation. From 1970 to 1982 there was no clear link between the two levels."
  - "The change in inflation did respond. From 1961 to 1983 core inflation rose by about 0.4 points a year for every point that unemployment was below its natural rate."
  - "That response became too small to measure reliably in the national figures after 1984. In 2019 and 2022 unemployment was about 3.7%, and core inflation was 1.6% and 5.4%."
cover:
  image: /assets/images/articles/phillips-curve-unemployment-inflation/cover.jpg
  alt: "Painting of children playing on a seesaw made of two logs, one boy high up on the right, one low on the left with his arms in the air and one crying behind him."
  credit: "Francisco de Goya, The Seesaw, 1791 to 1792, Philadelphia Museum of Art, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Francisco_de_Goya_-_El_Balanc%C3%ADn_(Philadelphia_Museum_of_Art).jpg"
  position: "50% 5%"
  creator: "Francisco de Goya"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1963 unemployment in the United States was 5.6% and consumer prices rose 1.2%. In 1974 unemployment was 5.6% again, and prices rose 11.0%.

Does low unemployment lead to higher inflation? For a while it does, and that is also what the textbook says: there is a trade-off in the short run and none in the long run. From 1961 to 1983 inflation went up when unemployment was low and came down when it was high. The level of inflation that came with a given unemployment rate kept moving.

This trade-off is the reason why a central bank expects higher interest rates to slow prices down, so a wrong idea of its strength leads to a wrong forecast. I look at British wages from 1861, American prices from 1960 and twenty countries. These are national figures, and they can't show what would have happened with a different policy.

## Phillips Drew His Curve Through British Wages

Bill Phillips, an economist at the London School of Economics, published his paper in [1958](https://ideas.repec.org/a/bla/econom/v25y1958i100p283-299.html){:target="_blank"}. He compared wages with unemployment and fitted one curve to the years 1861 to 1913. When few people are looking for work, employers have to pay more to find them. His curve, with wages from a different source than the one he had:

{% capture code_uk %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="2016-12-31")

uk = economics.get_millennium_of_macroeconomic_data(
    series=["Unemployment rate", "Earnings per head"], rounding=8
).astype(float)
uk.index = uk.index.year

unemployment = uk["Unemployment rate"]
wages = uk["Earnings per head"].pct_change()

# the curve as Phillips printed it in 1958, with both variables in percent
curve = (-0.900 + 9.638 * (unemployment * 100) ** -1.394) / 100
britain = pd.DataFrame({"Unemployment": unemployment, "Wage growth": wages, "Phillips's curve": curve})

# how far the years are from the curve, before and after he published it
miss = wages - curve
distance = miss.loc[1861:1913].abs().mean()
after = {"1958 to 1969": miss.loc[1958:1969].mean(), "1970 to 1982": miss.loc[1970:1982].mean()}
```
{% endcapture %}
{% include ft-chart.html id="phc-uk" src="/assets/data/article-charts.json" label="Wage growth and unemployment in Britain, 1861 to 1982" code=code_uk mcp="What were the unemployment rate and earnings per head in the Bank of England's millennium of macroeconomic data for every year from 1860 to 1982, and how much did earnings rise each year?" %}

In his own period the years lie about 1 point from the curve on average. Phillips also drew a conclusion for policy. With productivity growing by 2% a year, he wrote, prices would be stable with unemployment at "a little under 2½ per cent", and wages at about 5½%. He called these conclusions "of course tentative".

The second tab shows the years after he published. **British wages rose 4.1 points a year faster than the curve says from 1958 to 1969, and 15.3 points faster from 1970 to 1982.** In 1975 unemployment was 4.5% and earnings went up by 29%.

## The 1960s Fitted and the 1970s Did Not

Paul Samuelson and Robert Solow brought the curve to the United States in 1960, with prices instead of wages. They called it a ["menu of choice between different degrees of unemployment and price stability"](https://journals.openedition.org/oeconomia/138?lang=en){:target="_blank"}, and warned that they were talking about the next few years and that policy itself could shift the curve. The menu was remembered better than the warning. The decade that followed looked just like it:

{% capture code_us %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
us = "United States"


def yearly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.year).mean()


unemployment = yearly(economics.get_unemployment_rate(us, period="monthly", rounding=8))
inflation = yearly(economics.get_inflation_rate(us, rounding=8))
data = pd.DataFrame({"Unemployment": unemployment, "Inflation": inflation})

# points of inflation that went together with a point more unemployment
slopes = {}
for start, end in ((1960, 1969), (1970, 1982), (1983, 2025)):
    part = data.loc[start:end]
    slopes[f"{start} to {end}"] = np.polyfit(part["Unemployment"], part["Inflation"], 1)[0]
```
{% endcapture %}
{% include ft-chart.html id="phc-us" src="/assets/data/article-charts.json" label="Inflation and unemployment in the United States, 1960 to 2025" code=code_us mcp="What were the US unemployment rate and consumer price inflation for every year from 1960 to 2025?" %}

**In the 1960s every point less unemployment went together with about 1.2 points more inflation.** Unemployment fell from 6.7% in 1961 to 3.5% in 1969, and inflation went from 1.1% to 5.5%.

After that both went up. Between 1970 and 1982 a year with low unemployment says nothing reliable about the level of inflation in that year. The Federal Reserve's own history of [the Great Inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"} says that the trade-off policymakers hoped to exploit "did not exist". I wrote about [the policy of those years](/articles/great-inflation-1970s) separately.

## Low Unemployment Went With Rising Inflation

Milton Friedman had described the problem before it happened. "There is always a temporary trade-off between inflation and unemployment; there is no permanent trade-off", he wrote in [1968](https://www.aeaweb.org/aer/top20/58.1.1-17.pdf){:target="_blank"}. People get used to inflation. When they expect 4%, they ask for 4% more pay just to keep up, and it takes even higher inflation to keep unemployment low.

So the thing to compare with unemployment is the change in inflation. There is also a level of unemployment at which inflation stays where it is, the natural rate, which the Congressional Budget Office estimates. Core inflation, which leaves out food and energy, against the distance to that rate:

{% capture code_change %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
us = "United States"


def yearly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.year).mean()


core = yearly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))
gap = yearly(economics.get_unemployment_rate(us, period="monthly", gap=True, rounding=8))
data = pd.DataFrame({"Gap": gap, "Change": core.diff()}).dropna()


def slope(part):
    # how much core inflation changed per point of unemployment above its natural rate
    return np.polyfit(part["Gap"], part["Change"], 1)[0]


before = slope(data.loc[1961:1983])
after = slope(data.loc[1984:2019])
without_oil_crisis = slope(data.loc[1961:1983].drop([1974, 1975]))
twenty_years = {year: slope(data.loc[year - 19 : year]) for year in range(1980, 2026)}

# what the old slope says about 2009 to 2014, and what happened
predicted = before * gap.loc[2009:2014].sum()
actual = core.loc[2014] - core.loc[2008]
```
{% endcapture %}
{% include ft-chart.html id="phc-change" src="/assets/data/article-charts.json" label="Change in US core inflation and the unemployment gap, 1961 to 2025" code=code_change mcp="What were the twelve-month averages of US core PCE inflation and of the unemployment gap to the CBO natural rate at the end of every year from 1961 to 2025?" %}

**From 1961 to 1983 core inflation came down by about 0.4 points in a year for every point of unemployment above the natural rate, and went up by as much for every point below it.** That is too large to be chance, and it stays the same without 1974 and 1975, the years of [the oil crisis](/articles/oil-crisis-1973).

It also shows what it costs to bring inflation down. With this slope, 1 point less core inflation takes unemployment 2.5 points above its natural rate for a year. In 1982 and 1983, after [the Volcker shock](/articles/volcker-shock-1979), it was 3.5 points above it in both years, and core inflation fell from 8.8% in 1981 to 5.1%.

## Inflation Barely Moved After 2008

The second tab shows a much flatter line after 1984. The slope is so small that it could simply be chance, and the third tab shows that it had shrunk to almost nothing by 2010.

The years after the financial crisis are the best example. Unemployment was 3.3 points above its natural rate on average from 2009 to 2014. With the slope of before 1984, core inflation would have fallen by 7.9 points and prices would have been going down. **It went from 2.0% in 2008 to 1.5% in 2014, a fall of half a point.**

What had changed is what people expected:

{% capture code_expected %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1982-01-01", end_date="2025-12-31")
us = "United States"


def yearly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.year).mean()


core = yearly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))

# the Cleveland Fed's model, the average inflation over the next ten years
model = economics.get_model_inflation_expectations([10], rounding=8).iloc[:, 0].astype(float)
expected = model.groupby(model.index.year).mean()

compared = pd.DataFrame({"Core inflation": core, "Expected over ten years": expected})
```
{% endcapture %}
{% include ft-chart.html id="phc-expected" src="/assets/data/article-charts.json" label="US core inflation and expected inflation, 1982 to 2025" code=code_expected mcp="What were the twelve-month averages of US core PCE inflation and of the ten-year inflation expectation of the Cleveland Fed's model at the end of every year from 1982 to 2025?" %}

In 1982 the Cleveland Fed's model put inflation at 5.6% a year for the next ten years. From 1998 it stayed at about 3% or lower, whatever inflation did in a single year. When people count on 2%, a bad year for jobs doesn't turn into lower and lower inflation.

A study of American states came to a similar reading. Jonathon Hazell and his co-authors found that the slope ["is small and was small even during the early 1980s"](https://ideas.repec.org/p/nbr/nberwo/28005.html){:target="_blank"}, and that the fall in inflation in those years came mostly from changing expectations. In that case my 0.4 points is partly the effect of expectations moving at the same time.

## The Same Unemployment, Three Times the Inflation

In 2019 unemployment was about 3.7% and core inflation 1.6%. In 2022 unemployment was practically the same, and core inflation was 5.4%. The unemployment rate missed that the labour market was much tighter the second time:

{% capture code_tight %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="2001-01-01", end_date="2025-12-31")
us = "United States"


def yearly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.year).mean()


data = pd.DataFrame({
    "Core inflation": yearly(economics.get_inflation_rate(us, measure="core_pce", rounding=8)),
    "Unemployment": yearly(economics.get_unemployment_rate(us, period="monthly", rounding=8)),
    "Vacancies per unemployed person": yearly(economics.get_labour_market_tightness(us, period="monthly", rounding=8)),
})

compared = data.loc[[2019, 2022]]
```
{% endcapture %}
{% include ft-chart.html id="phc-tight" src="/assets/data/article-charts.json" label="US core inflation, vacancies and unemployment, 2001 to 2025" code=code_tight mcp="What were the twelve-month averages of US core PCE inflation, the number of job vacancies per unemployed person and the unemployment rate at the end of every year from 2001 to 2025?" %}

**There were 1.9 vacancies for every unemployed person in 2022, against 1.2 in 2019.** Pierpaolo Benigno and Gauti Eggertsson argue that the curve is [not a straight line](https://ideas.repec.org/p/nbr/nberwo/31197.html){:target="_blank"}: inflation reacts weakly until there is a shortage of workers, and strongly after that. Phillips drew his with a bend as well.

I would be careful with this, as it rests on two or three years. In 2021 there were 1.3 vacancies per unemployed person, almost as many as in 2019, and core inflation was already 3.5%. Supply problems and energy prices pushed prices up at the same time, and the chart can't separate them from the labour market.

## A Good Central Bank Hides the Curve

A flat line is easily read as proof that unemployment no longer matters for inflation. That is the first trap. A central bank that sees inflation coming raises its rate, unemployment goes up, and the inflation never shows. If it does this well, the figures show no link at all, even though the link is the reason why the policy works. Michael McLeay and Silvana Tenreyro made [this point](https://ideas.repec.org/h/nbr/nberch/14245.html){:target="_blank"} and found a clear Phillips curve in American data once they allowed for it.

The second trap is the choice of period and country:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

countries = [
    "United States", "Canada", "United Kingdom", "Germany", "France", "Italy", "Spain",
    "Netherlands", "Belgium", "Sweden", "Norway", "Denmark", "Finland", "Switzerland",
    "Austria", "Ireland", "Portugal", "Japan", "Australia", "New Zealand",
]

unemployment = economics.get_unemployment_rate(countries, period="yearly", rounding=8)[countries].astype(float)
inflation = economics.get_inflation_rate(countries, period="yearly", rounding=8)[countries].astype(float)


def correlation(other, start, end):
    return unemployment.loc[start:end].corrwith(other.loc[start:end]).sort_values()


sixties = correlation(inflation, "1960", "1969")
seventies = correlation(inflation, "1970", "1982")
later = correlation(inflation, "1990", "2019")

# the same with the change in inflation from one year to the next
change = correlation(inflation.diff(), "1961", "1983")
below_zero = {"1960s": (sixties < 0).sum(), "1970 to 1982": (seventies < 0).sum(), "1990 to 2019": (later < 0).sum(), "Change": (change < 0).sum()}
```
{% endcapture %}
{% include ft-chart.html id="phc-countries" src="/assets/data/article-charts.json" label="Correlation of unemployment and inflation in twenty countries" code=code_countries mcp="What were yearly unemployment and consumer price inflation from 1960 to 2019 in the United States, Canada, the United Kingdom, Germany, France, Italy, Spain, the Netherlands, Belgium, Sweden, Norway, Denmark, Finland, Switzerland, Austria, Ireland, Portugal, Japan, Australia and New Zealand?" %}

**In the 1960s inflation was higher in years of low unemployment in 13 of the 20 countries, from 1970 to 1982 in 7 and from 1990 to 2019 in 16.** With the change in inflation, as Friedman suggested, all twenty have the expected sign from 1961 to 1983. Most of these links are weak for a single country, and the agreement between the twenty says more than any one of them.

The third is the natural rate, which nobody can observe. The estimate I use was made with the knowledge of later years. With plain unemployment instead, the slope until 1983 is 0.35 instead of 0.40, so this result doesn't depend on it. A forecast that counts on a gap of half a point does.

## What This Means for an Inflation Forecast

For a scenario I would keep the direction and be modest about the size. Higher unemployment lowers inflation, but a model fitted to the 1970s would have predicted falling prices after 2008, and one fitted to 1990 to 2019 would have missed 2022. I would run both slopes, because the gap between them is the uncertainty.

It also matters that expected inflation and unemployment are set together. A scenario with 3% more inflation and unchanged expectations assumes that the central bank is trusted. If it isn't, inflation stays high after unemployment is back to normal, and getting it down costs jobs. How the central bank reacts is then the next input, for which [the Taylor rule](/articles/taylor-rule-fed) is a useful check.

At the end of the data the pieces were close to balance. In 2025 American unemployment was about at its natural rate, there was one vacancy per unemployed person and the ten-year expectation was 2.3%. Core inflation was 2.8%. What I would watch is the ten-year expectation: a lasting rise there would mean that inflation costs more to bring down, as it did before 1984.

### Data and method

**Source:** British unemployment and earnings per head from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1), which ends in 2016. American unemployment and consumer prices from the Bureau of Labor Statistics, core prices (personal consumption expenditures without food and energy) from the Bureau of Economic Analysis, the natural rate from the Congressional Budget Office and expected inflation from the Federal Reserve Bank of Cleveland, up to December 2025. The twenty countries come from the Global Macro Database.

**How the series is built:** inflation is the change over twelve months. Vacancies per unemployed person combines the job openings survey, which starts in December 2000, with the unemployment rate.

**What I did to it:** months are averaged per calendar year. The slopes are straight lines through the years of a period. The standard errors, which allow for years that resemble each other, are in the notes of the charts. The fall after 2008 is the slope of 1961 to 1983 times the sum of the yearly unemployment gaps from 2009 to 2014.

**Limits:** the slopes describe what went together and don't prove a cause. Prices of oil and imports also move inflation and are not in the calculation. All figures are the revised ones. October 2025 has no unemployment rate, so that year is the average of eleven months.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has [the unemployment rate](/projects/financetoolkit/docs/economics/unemployment-rates) with its natural rate and [the inflation rate](/projects/financetoolkit/docs/economics/inflation-rate) for many countries. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Milton Friedman, [The Role of Monetary Policy](https://www.aeaweb.org/aer/top20/58.1.1-17.pdf){:target="_blank"} (American Economic Review, 1968). Jonathon Hazell, Juan Herreño, Emi Nakamura and Jón Steinsson, [The Slope of the Phillips Curve: Evidence from U.S. States](https://ideas.repec.org/p/nbr/nberwo/28005.html){:target="_blank"} (2020). Olivier Coibion and Yuriy Gorodnichenko, [Is the Phillips Curve Alive and Well after All?](https://ideas.repec.org/a/aea/aejmac/v7y2015i1p197-232.html){:target="_blank"} (American Economic Journal: Macroeconomics, 2015).

{% include ft-charts-script.html %}
