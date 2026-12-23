---
title: "The Taylor Rule Tested: When the Fed Departed From It"
seo_title: "Taylor Rule and the Fed: Rate vs Rule From 1960 to 2025"
date: 2029-08-21 15:00:00 +0200
last_modified_at: 2027-09-23
permalink: /articles/taylor-rule-fed
excerpt: "The Fed's interest rate stayed close to the Taylor rule for a few years around 1990 and was far from it in the 1970s, under Paul Volcker and in 2022. In early 2022 the rule asked for almost 10% while the Fed's rate was close to zero."
description: "How closely did the Fed follow the Taylor rule? Close around 1990, below it in the 1970s, above it under Volcker and almost 10 points below it in early 2022, tested on quarterly data from 1960 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "One line of arithmetic with inflation and unemployment came close to what the Federal Reserve did for six years. The years in which the two were far apart include the worst inflation since 1960 and the recession that ended it."
key_points:
  - "For a few years around 1990, the years John Taylor based his rule on, the Fed's rate stayed close to it. In most of the other years since 1960 it was more than a point away."
  - "After October 1979 the Fed raised its rate by more than inflation went up, as the rule asks. In the 1970s it had raised it by less."
  - "In early 2022 the Fed's rate was almost 10 points below the rule, the widest gap since 1960, and other central banks were far below it too. The rule's answer depends on its inputs, so only large gaps say much."
cover:
  image: /assets/images/articles/taylor-rule-fed/cover.jpg
  alt: "Painting of two sailors in oilskins at the rail of a ship, both holding instruments to measure the height of the sun, with a rough sea and a clearing sky behind them."
  credit: "Winslow Homer, Eight Bells, 1886, Addison Gallery of American Art, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:WinslowHomer-Eight_Bells_1886.jpg"
  position: "50% 45%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the first quarter of 2022 the Federal Reserve kept its interest rate close to zero, while prices without food and energy had gone up 5.5% in a year. The best-known rule for setting that rate, the Taylor rule, asked for almost 10%.

How closely did the Fed follow the Taylor rule? It came close for a few years around 1990, and in most other years it was more than a percentage point away. The rate was below the rule during the inflation of the 1970s, above it while that inflation was brought down, and far below it again in 2021 and 2022.

That matters to anyone who forecasts interest rates or judges whether money is cheap. The rule is a yardstick. A gap shows that the Fed did something else, and whether that was a mistake is a separate question. I compare the Fed's rate with the rule quarter by quarter from 1960 to 2025, and year by year for eleven countries from 1985.

## The Rule Came Close for Six Years

John Taylor, an economist at Stanford, published the rule in 1993. It starts from a neutral rate, the interest rate that neither speeds up nor slows down the economy. Taylor put it at 2% on top of inflation, so with inflation at 2% the rule gives a rate of 4%. Every point of inflation above 2% adds one and a half points to it, and a weak economy takes some off. Taylor wrote that it fitted what the Fed had done ["remarkably well"](https://web.stanford.edu/~johntayl/Papers/Discretion.PDF){:target="_blank"}.

The Fed printed the rule in its [Monetary Policy Report of June 2025](https://www.federalreserve.gov/monetarypolicy/2025-06-mpr-part2.htm){:target="_blank"} with unemployment as the measure of a weak economy, and that is the version I use. For inflation I take core inflation, the rise in prices without food and energy. Every point of unemployment above its natural rate, the level that fits a healthy economy, takes a point off the rate. In the years Taylor looked at, the Fed's rate and the rule went up and came down together:

{% capture code_fit %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1987-01-01", end_date="1992-12-31")
us = "United States"


def quarterly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.asfreq("Q")).mean()


# core PCE inflation, unemployment above its natural rate, and the federal funds rate
inflation = quarterly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))
slack = quarterly(economics.get_unemployment_rate(us, period="monthly", gap=True, rounding=8))
rate = quarterly(economics.get_central_bank_policy_rate(us, period="daily", rounding=8))

rule = 0.02 + inflation + 0.5 * (inflation - 0.02) - slack
compared = pd.DataFrame({"Federal funds rate": rate, "Taylor rule": rule})

within_one_point = ((rate - rule).abs() < 0.01).sum()
```
{% endcapture %}
{% include ft-chart.html id="tay-fit" src="/assets/data/article-charts.json" label="Federal funds rate and the Taylor rule, 1987 to 1992" code=code_fit mcp="What were US core PCE inflation, the unemployment gap to the CBO natural rate and the central bank policy rate at the end of every quarter from 1987 to 1992?" %}

**From 1987 to 1992 the Fed's rate was within a percentage point of the rule in three quarters out of four.**

A good fit in these years says less than it seems to. Taylor knew them when he wrote the rule down, and he picked it as an example that described them well. The years before and after are a better test.

## Below the Rule in the 1970s, Above It After 1979

Outside those years the rate often stayed on the same side of the rule for a decade:

{% capture code_history %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
us = "United States"


def quarterly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.asfreq("Q")).mean()


inflation = quarterly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))
slack = quarterly(economics.get_unemployment_rate(us, period="monthly", gap=True, rounding=8))
rate = quarterly(economics.get_central_bank_policy_rate(us, period="daily", rounding=8))
rule = 0.02 + inflation + 0.5 * (inflation - 0.02) - slack
gap = rate - rule

# the average difference per period
periods = {
    "1960 to 1969": ("1960Q1", "1969Q4"),
    "1970 to September 1979": ("1970Q1", "1979Q3"),
    "October 1979 to 1986": ("1979Q4", "1986Q4"),
    "1987 to 1992": ("1987Q1", "1992Q4"),
    "1993 to 2002": ("1993Q1", "2002Q4"),
    "2003 to 2005": ("2003Q1", "2005Q4"),
    "2021 to 2022": ("2021Q1", "2022Q4"),
}
average = {name: gap.loc[start:end].mean() for name, (start, end) in periods.items()}

# core inflation three years later, after a rate far below the rule and after one above it,
# for quarters up to 2016 so that the three years end before the pandemic
later = (inflation.shift(-12) - inflation).loc[:"2016Q4"]
after_low = later[gap.loc[:"2016Q4"] < -0.02].mean()
after_high = later[gap.loc[:"2016Q4"] > 0].mean()
```
{% endcapture %}
{% include ft-chart.html id="tay-history" src="/assets/data/article-charts.json" label="Federal funds rate, the Taylor rule and the difference, 1960 to 2025" code=code_history mcp="What were US core PCE inflation, the unemployment gap to the CBO natural rate and the central bank policy rate at the end of every year from 1960 to 2025?" %}

**In the 1970s the Fed's rate was almost 3 points below the rule on average, and from October 1979 to 1986 it was about as far above it.**

The widest gap of the 1970s came in early 1975. The economy was in a deep recession and the Fed had cut its rate to about 6%, while the rule asked for 14%. Paul Volcker became chairman in August 1979 and went the other way. In the spring of 1982 the Fed held its rate at almost twice what the rule gave, although unemployment was far above its natural rate. Inflation came down over the following years, at the cost of a deep recession.

The textbook says that cheap money leads to higher inflation later, and the data points the same way. When the Fed's rate was far below the rule, core inflation was higher three years later on average, and after a rate above the rule it was lower. Many other things moved inflation in those years, such as [the oil price](/articles/oil-crisis-1979), so the figures show a pattern and can't prove the cause.

## After 1979 the Rate Moved More Than Inflation

The most useful part of the rule is how strongly it reacts. When inflation goes up by a point, the rate goes up by one and a half. The reason is that the real cost of borrowing is the rate after inflation: the interest rate minus the rise in prices. If the rate goes up by less than inflation, borrowing becomes cheaper exactly when prices rise faster. Raising the rate by more than inflation is known as the Taylor principle, and the rate after inflation shows when the Fed kept to it:

{% capture code_real %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
us = "United States"


def quarterly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.asfreq("Q")).mean()


inflation = quarterly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))
slack = quarterly(economics.get_unemployment_rate(us, period="monthly", gap=True, rounding=8))
rate = quarterly(economics.get_central_bank_policy_rate(us, period="daily", rounding=8))

# the rate after inflation, up to 2007
real_rate = (rate - inflation).loc[:"2007Q4"]
average = {"1970s": real_rate.loc["1970Q1":"1979Q3"].mean(), "1979 to 1986": real_rate.loc["1979Q4":"1986Q4"].mean()}


def response(start, end):
    # how many points the rate moved with a point of inflation and a point of unemployment
    x = pd.DataFrame({"Constant": 1.0, "Inflation": inflation, "Unemployment": slack}).loc[start:end]
    return dict(zip(x.columns, np.linalg.lstsq(x, rate.loc[start:end], rcond=None)[0]))


before = response("1960Q1", "1979Q3")
after = response("1979Q4", "2007Q4")
```
{% endcapture %}
{% include ft-chart.html id="tay-real" src="/assets/data/article-charts.json" label="Core inflation and the federal funds rate after inflation, 1960 to 2007" code=code_real mcp="What were US core PCE inflation and the central bank policy rate at the end of every year from 1960 to 2007, and what was the policy rate minus inflation?" %}

**Before October 1979 the Fed's rate moved by about 0.9 points with every point of inflation, and from then until 2007 by about 1.7 points.** That difference is too large to be chance. In the 1970s borrowing stayed cheap after inflation, and after 1979 it became far more expensive.

Richard Clarida, Jordi Galí and Mark Gertler found the same break in 2000. They wrote that policy under Volcker and his successor Alan Greenspan was ["much more sensitive"](https://ideas.repec.org/a/oup/qjecon/v115y2000i1p147-180..html){:target="_blank"} to expected inflation than before.

## The Widest Gap Came in 2022

When the pandemic hit in 2020, unemployment shot up and the rule asked for a rate far below zero. The Fed stopped just above zero, as it had done in 2009. Less than two years later inflation had pushed the rule far above the Fed's rate:

{% capture code_parts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="2007-01-01", end_date="2025-12-31")
us = "United States"


def quarterly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.asfreq("Q")).mean()


inflation = quarterly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))
slack = quarterly(economics.get_unemployment_rate(us, period="monthly", gap=True, rounding=8))
rate = quarterly(economics.get_central_bank_policy_rate(us, period="daily", rounding=8))

# what inflation and unemployment add to the 4% of the rule in a balanced economy
parts = pd.DataFrame({"Inflation": 1.5 * (inflation - 0.02), "Unemployment": -slack})
rule = 0.04 + parts.sum(axis=1)
gap = rate - rule
```
{% endcapture %}
{% include ft-chart.html id="tay-parts" src="/assets/data/article-charts.json" label="Federal funds rate, the Taylor rule and its parts, 2007 to 2025" code=code_parts mcp="What were US core PCE inflation, the unemployment gap to the CBO natural rate and the central bank policy rate at the end of every quarter from 2007 to 2025?" %}

**In the first quarter of 2022 the Fed's rate was almost 10 points below the rule, the widest gap since 1960.** Nearly all of that came from inflation, and only a small part from the tight labour market.

The Fed began to raise its rate in March 2022, by more than 5 points in a year and a half. By then inflation had come down and so had the rule, and at the end of 2024 the two were less than a point apart. So the gap closed from both sides, and the rate never went near 10%. While the Fed raised its rate a lot, prices that had gone up because of supply problems and the war in Ukraine also stopped rising as fast. The data can't tell how much each of the two did to bring inflation down.

## Other Central Banks Did the Same in 2022

Was this only the Fed? The same rule can be calculated for other countries, with yearly consumer prices and the OECD's estimate of how far each economy's output was from what it can sustain:

{% capture code_banks %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

countries = [
    "United States", "Canada", "United Kingdom", "Germany", "Japan", "Sweden",
    "Norway", "Switzerland", "Australia", "Denmark", "New Zealand",
]

# the inflation rate, output gap, policy rate and Taylor rule per country and year
taylor = economics.get_taylor_rule(countries=countries, rounding=8)
gap = taylor.xs("Policy Rate Gap", axis=1, level=1)[countries].astype(float)

in_2022 = gap.loc["2022"].squeeze().sort_values()
median = gap.median(axis=1)
below_the_rule = (gap < 0).sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="tay-banks" src="/assets/data/article-charts.json" label="Policy rate minus the Taylor rule in eleven countries" code=code_banks mcp="What were the Taylor rule rate and the policy rate gap in 2021, 2022 and 2023 for the United States, Canada, United Kingdom, Germany, Japan, Sweden, Norway, Switzerland, Australia, Denmark and New Zealand?" %}

**In 2022 all eleven countries had a policy rate below the rule, from about 5 points in Japan to 14 in Germany, which has the rate of the European Central Bank.**

The years before the pandemic show the same pattern. From 2016 to 2019 every one of the eleven was below the rule in every year. When so many central banks are on the same side for so long, the 2% that Taylor took for the neutral rate after inflation may have become too high.

## One Rule Gives Several Answers

The neutral rate is the first place where the rule can mislead. It can't be observed, so it has to be estimated, and economists of the New York Fed and the Federal Reserve Board put it well below Taylor's 2% after 2008. The measure of inflation is a second choice, and both move the outcome:

{% capture code_inputs %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
us = "United States"


def quarterly(frame):
    series = frame[us].astype(float)
    return series.groupby(series.index.asfreq("Q")).mean()


core = quarterly(economics.get_inflation_rate(us, measure="core_pce", rounding=8))
cpi = quarterly(economics.get_inflation_rate(us, rounding=8))
slack = quarterly(economics.get_unemployment_rate(us, period="monthly", gap=True, rounding=8))
rate = quarterly(economics.get_central_bank_policy_rate(us, period="daily", rounding=8))
neutral = economics.get_natural_rate_of_interest(us, rounding=8)[us]["Natural Rate"]

rules = pd.DataFrame({
    "Core PCE inflation": 0.02 + core + 0.5 * (core - 0.02) - slack,
    "CPI inflation": 0.02 + cpi + 0.5 * (cpi - 0.02) - slack,
    "Estimated neutral rate": neutral + core + 0.5 * (core - 0.02) - slack,
})

# how far the three are apart, and the gap of the Fed's rate to each
apart = (rules.max(axis=1) - rules.min(axis=1)).loc["2000Q1":].mean()
gaps = rules.rsub(rate, axis=0)
housing_boom = gaps.loc["2003Q1":"2005Q4"].mean()
seventies = gaps.loc["1970Q1":"1979Q3"].mean()
pandemic = gaps.loc["2021Q1":"2022Q4"].mean()
```
{% endcapture %}
{% include ft-chart.html id="tay-inputs" src="/assets/data/article-charts.json" label="The Taylor rule with three sets of inputs, 2000 to 2025" code=code_inputs mcp="What was the Holston-Laubach-Williams natural rate of interest for the United States at the end of every year from 2000 to 2025?" %}

**Depending on the measure of inflation and the neutral rate, the rule's answers have been almost 2 points apart on average since 2000.** The years 2003 to 2005 show what that does to a debate. Taylor [argued in 2007](https://ideas.repec.org/p/nbr/nberwo/13682.html){:target="_blank"} that the low rate of 2002 to 2005 may have helped to cause the housing boom. Ben Bernanke, then chairman of the Fed, [answered in 2010](https://www.federalreserve.gov/newsevents/speech/bernanke20100103a.htm){:target="_blank"} that the Fed should look at expected inflation, which left a much smaller gap. In my figures the gap in those years was about half as large with core inflation as with all consumer prices.

The large departures don't depend on that choice. The 1970s and the years 2021 and 2022 come out far below the rule in all three versions. A gap of one point says very little, as its sign often depends on the input.

The second trap is hindsight. I use figures after years of revisions, and the Fed had to decide with the first estimates. Athanasios Orphanides showed in 2001 that the rule gives [considerably different advice](https://ideas.repec.org/a/aea/aecrev/v91y2001i4p964-985.html){:target="_blank"} with the data of the time, so part of the gap of the 1970s may come from a wrong idea of how weak the economy was.

The third is that interest rates can hardly go below zero. Several times after 2008 the rule asked for a rate below zero. The Fed bought bonds instead, which its interest rate doesn't show, so those years are harder to judge than the gap suggests.

## What This Means for a Rate Forecast

Taylor himself wrote that following such a rule mechanically "is not practical", and in its report of June 2025 the Fed said it looks at several rules without following any one of them. As a forecast of what the Fed will do at its next meeting, the rule is therefore weak. It does better as a check on a scenario. If inflation goes up by 3 points in a scenario and the policy rate by only 2, the central bank in it reacts more weakly than the Fed of the 1970s did. That can be a fair assumption for a supply shock, as long as it was made on purpose.

I would calculate the rule with at least two measures of inflation and two neutral rates, and only talk about a departure when all of them agree. At the end of 2025 the Fed's rate of 3.9% was more than a point below the rule with Taylor's fixed neutral rate, and almost exactly on it with the estimated one, from the same inflation and the same unemployment.

What I would watch is the rate after inflation when inflation rises. In the 1970s and in 2021 it fell, and both times the Fed had to raise its rate by a lot in the years after.

### Data and method

**Source:** the price index of personal consumption expenditures without food and energy (core PCE) from the Bureau of Economic Analysis, the unemployment rate from the Bureau of Labor Statistics, its natural rate from the [Congressional Budget Office](https://fred.stlouisfed.org/series/NROU){:target="_blank"} via FRED, and the policy rate from the [Bank for International Settlements](https://data.bis.org/topics/CBPOL){:target="_blank"}, all from 1960 to 2025. The neutral rate is the estimate of [Holston, Laubach and Williams](https://www.newyorkfed.org/research/policy/rstar){:target="_blank"}, from 1961. The yearly comparison uses inflation from the Global Macro Database and the output gap from the OECD Economic Outlook, from 1985.

**How the series is built:** the rule is 2% plus inflation, plus half of inflation above 2%, minus unemployment above its natural rate. Inflation is the change over twelve months. The last term replaces half of the output gap, because a point of unemployment usually goes together with about two points of output.

**What I did to it:** months and days are averaged per quarter. The response to inflation comes from a regression of the rate on inflation and the unemployment gap, before and after October 1979. October 2025 has no unemployment rate, so the last quarter has two months of it.

**Limits:** every figure is the revised one, and the natural rate of unemployment is an estimate that has been changed for past years as well. Taylor used the GDP deflator and a straight trend for output, so his own chart differs in the details. In the regression the rate and the economy influence each other, and it describes what went together.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which also has [the Taylor rule](/projects/financetoolkit/docs/economics/taylor-rule) as a function for many countries. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** John Taylor, [Discretion versus Policy Rules in Practice](https://web.stanford.edu/~johntayl/Papers/Discretion.PDF){:target="_blank"} (Carnegie-Rochester Conference Series on Public Policy, 1993). Athanasios Orphanides, [Monetary Policy Rules Based on Real-Time Data](https://ideas.repec.org/a/aea/aecrev/v91y2001i4p964-985.html){:target="_blank"} (American Economic Review, 2001). The Federal Reserve Board on [policy rules and how policymakers use them](https://www.federalreserve.gov/monetarypolicy/policy-rules-and-how-policymakers-use-them.htm){:target="_blank"}.

{% include ft-charts-script.html %}
