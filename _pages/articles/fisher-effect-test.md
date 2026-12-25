---
title: "The Fisher Effect Tested: Rates Caught Up With Inflation Slowly"
seo_title: "The Fisher Effect Tested: Interest Rates and Inflation Since 1950"
date: 2035-06-26 15:00:00 +0200
last_modified_at: 2035-06-26
permalink: /articles/fisher-effect-test
excerpt: "Irving Fisher argued that interest rates rise one for one with inflation. From 1950 to 2025 US short-term rates followed only about a quarter of a change in inflation within a year, and close to all of it only over periods of ten to fifteen years."
description: "The Fisher effect tested on US short-term rates since 1950 and 18 countries: do interest rates move one for one with inflation, and how long does it take?"
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "If lenders want to keep their buying power, interest rates should rise point for point with inflation. Irving Fisher thought so, and then found in his own data that they did so only slowly. Seventy-five years of rates and prices in 18 countries show how slowly."
key_points:
  - "From 1950 to 2025 the US three-month rate rose about a quarter of a point in the same year for every point that inflation rose."
  - "Over longer periods it caught up: over ten years it followed about three quarters of a change in inflation, and over fifteen close to all of it. In the median of 18 rich countries the catch-up was slower."
  - "Before the First World War there was no link at all, because inflation came and went from one year to the next and lenders had no reason to price it in."
cover:
  image: /assets/images/articles/fisher-effect-test/cover.jpg
  alt: "A page from an 1895 album with six oval photographic portraits of young men in dark suits and high collars, lecturers at Yale University, arranged in two rows of three."
  credit: "Six portraits of lecturers at Yale University, among them Irving Fisher, The Photo-gravure Co., 1895, Rijksmuseum, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Zes_portretten_van_docenten_aan_Yale_University,_RP-F-2001-7-1014-3.jpg"
  position: "50% 20%"
  creator: "The Photo-gravure Co."
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1974, the year after the oil embargo quadrupled the price of oil, US consumer prices rose 11%, while a three-month Treasury bill paid about 8% over the year. Seven years later the roles had turned: inflation had come down to about 10% and the bill paid 14%.

Do interest rates move one for one with inflation, as the economist Irving Fisher argued? Over long periods they came close, but within a year they did not. From 1950 to 2025 the US three-month rate rose about a quarter of a point in the same year for every extra point of inflation, and only over periods of ten to fifteen years did it follow close to all of it. That gap matters for anyone who holds cash or lends at a floating rate, because it decides who carries the cost when inflation rises. The test uses the yearly short-term interest rates and inflation of the Global Macro Database for the United States and 17 other rich countries, 1950 to 2025, and for the United States from 1870.

## Fisher Expected Rates to Carry Inflation

Fisher set out the idea in 1896 and again in The Theory of Interest in 1930. A lender cares about what the money buys when it comes back. If prices are expected to rise 5% over the year, a lender who wants 2% in buying power has to ask about 7%. The interest rate on the loan is then the real rate plus the expected inflation, which is called the Fisher equation, and a change in expected inflation should move the rate one for one.

Fisher was the first to test it, and he did not find it. Comparing interest rates with price changes in Britain and the United States, he wrote that "the adjustment is very slow. When prices begin to rise, money interest is scarcely affected."[^fisher] He put it down to what he called the money illusion: most people think of a dollar as a dollar and do not notice when its buying power changes.

The US short-term rate and inflation since 1950 show both sides of it:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

rate = economics.get_short_term_interest_rate("United States", period="yearly")
inflation = economics.get_inflation_rate("United States", period="yearly")

rate_minus_inflation = rate - inflation
```
{% endcapture %}
{% include ft-chart.html id="fet-us" src="/assets/data/article-charts.json" label="US yearly three-month interest rate and consumer price inflation, and the rate minus inflation, 1950 to 2025" code=code_us mcp="Give the yearly short-term interest rate and the yearly inflation rate of the United States from 1950 to 2025, and the short-term rate minus inflation in each year." %}

Over the whole period the two kept close company, with the rate at about 4.1% a year on average and inflation at about 3.5%. Year by year they did not. Every time inflation jumped, in the oil shocks of the 1970s and again in 2022 after the pandemic, the rate stayed behind and a bill paid less than the inflation that came. Then rates went up and stayed up after inflation fell, as in the early 1980s, when the Federal Reserve under Paul Volcker raised rates to bring inflation down. **The rate followed inflation over decades, but it was late every time inflation turned.**

## Within a Year, Rates Moved a Quarter Point

To measure how far the rate followed, I compared the change in the average rate with the change in the average inflation rate over periods of a given length, from one year to fifteen. A value of 1 means the rate moved one for one with inflation, as Fisher's idea says, and 0 that it did not move at all. The longer the period, the closer it came to one for one:

{% capture code_horizon %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Ireland", "Italy",
    "Japan", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
rates = economics.get_short_term_interest_rate(countries, period="yearly")
inflation = economics.get_inflation_rate(countries, period="yearly")


def pass_through(rate, prices, years):
    averages = pd.DataFrame({"rate": rate, "inflation": prices}).dropna().rolling(years).mean()
    changes = (averages - averages.shift(years)).dropna()
    return sm.OLS(changes["rate"], sm.add_constant(changes["inflation"])).fit().params["inflation"]


horizons = [1, 2, 3, 5, 10, 15]
table = pd.DataFrame(
    {country: {years: pass_through(rates[country], inflation[country], years) for years in horizons} for country in countries}
).T

summary = pd.DataFrame({"United States": table.loc["United States"], "Median of 18 countries": table.median()})
```
{% endcapture %}
{% include ft-chart.html id="fet-horizon" src="/assets/data/article-charts.json" label="Change in the average short-term rate per point of change in average inflation over periods of 1 to 15 years, the United States and the median of 18 countries, 1950 to 2025" code=code_horizon mcp="Give the yearly short-term interest rate and the yearly inflation rate of Australia, Belgium, Canada, Denmark, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Norway, Portugal, Spain, Sweden, Switzerland, the United Kingdom and the United States from 1950 to 2025." %}

**In the United States the rate followed about a quarter of a change in inflation within the same year, three quarters over ten years and about nine tenths over fifteen.** In the median of the 18 countries the catch-up was slower still: about a seventh within a year and close to two thirds over ten years.

One reason is that the inflation of a single year is mostly a surprise. Fisher's idea is about expected inflation, and an oil shock or a reopening after a pandemic is not expected when a three-month bill is bought. Frederic Mishkin found the same split in US data in 1992: no sign of a Fisher effect in the short run, but rates and inflation that trended together over the long run.[^mishkin] The other reason is that central banks set the short-term rate. They raise it when they think inflation will last and look through a jump they expect to pass, so the rate follows the inflation that stays, not every move.

## Most Countries Stayed Short of One for One

Other markets show the same picture. Over ten years the short-term rate of only one of the 18 countries, Norway, followed the whole change in inflation, and in most it followed between half and three quarters:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

countries = [
    "Australia", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Ireland", "Italy",
    "Japan", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States",
]
rates = economics.get_short_term_interest_rate(countries, period="yearly")
inflation = economics.get_inflation_rate(countries, period="yearly")


def pass_through(rate, prices, years=10, end="1998"):
    data = pd.DataFrame({"rate": rate, "inflation": prices}).dropna()
    data.index = data.index.astype(str)
    averages = data.loc[:end].rolling(years).mean()
    changes = (averages - averages.shift(years)).dropna()
    return sm.OLS(changes["rate"], sm.add_constant(changes["inflation"])).fit().params["inflation"]


ten_years = pd.DataFrame(
    {
        "1950 to 2025": {country: pass_through(rates[country], inflation[country], end="2025") for country in countries},
        "1950 to 1998": {country: pass_through(rates[country], inflation[country], end="1998") for country in countries},
    }
)
```
{% endcapture %}
{% include ft-chart.html id="fet-countries" src="/assets/data/article-charts.json" label="Change in the ten-year average short-term rate per point of change in ten-year average inflation in 18 countries, 1950 to 2025 and 1950 to 1998" code=code_countries mcp="Give the yearly short-term interest rate and the yearly inflation rate of Australia, Belgium, Canada, Denmark, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Norway, Portugal, Spain, Sweden, Switzerland, the United Kingdom and the United States from 1950 to 2025." %}

Japan stands out at the bottom. Its rate hardly moved when inflation passed 20% in 1974, after the oil embargo, and from the mid-1990s it sat close to zero for three decades. The United Kingdom and the Netherlands also stayed far below one for one.

These are not 18 independent tests, though. The inflation of the 1970s and its end in the 1980s hit all of them at the same time, and the countries of the euro have shared one short-term rate since 1999. Ending the test in 1998, before the euro, gives a median of about one half rather than two thirds, so the shared rate does not explain the shortfall.

## Before 1914 Rates Ignored Inflation Altogether

The link between rates and inflation since 1950 is far stronger than it was before the First World War. From 1870 to 1913, when the dollar was tied to gold for most of the time, the US short-term rate did not follow inflation at all:

{% capture code_gold %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1913-12-31")

rate = economics.get_short_term_interest_rate("United States", period="yearly")
inflation = economics.get_inflation_rate("United States", period="yearly")

correlation = rate["United States"].corr(inflation["United States"])
```
{% endcapture %}
{% include ft-chart.html id="fet-gold" src="/assets/data/article-charts.json" label="US yearly short-term interest rate and consumer price inflation, 1870 to 1913" code=code_gold mcp="Give the yearly short-term interest rate and the yearly inflation rate of the United States from 1870 to 1913, and the correlation between the two." %}

Prices rose and fell by several percent a year, while the rate moved on its own, with no relation to inflation in either direction. On average prices even fell a little over those 44 years. **Under the gold standard a lender had no reason to price inflation in, because a rise in prices one year was as likely to be followed by a fall the next.**

That was Robert Barsky's explanation in 1987: inflation was close to unpredictable before the First World War and became persistent only after the 1960s, so a Fisher effect could only show up once inflation lasted.[^barsky] So the missing link says little about the lenders of the time: with inflation that did not last, there was nothing to price in, and a Fisher effect only shows in a period where inflation persists.

## Actual Inflation Is Not the Inflation Lenders Expected

Three things make this test look worse or better for Fisher than it is.

The first is that it uses the inflation that came, not the inflation lenders expected, because surveys of what people expected don't reach back far enough for most of these countries. A rate that missed a surprise was not wrong by Fisher's logic, which makes the short-run numbers look worse for him than they really are.

Next to that, a central bank sets the short-term rate. Since the 1980s central banks have raised it to bring inflation down, as the Federal Reserve did under Volcker. Part of the link since then comes from that reaction. Higher rates are used against inflation, and nothing here says that raising rates causes it.

The last is that long periods rest on few observations. Over 1950 to 2025 there are only five separate fifteen-year periods, and the 1970s and 1980s carry most of the movement. On averages per decade the US rate even moved slightly more than one for one, but the gap between the rate and inflation still swung from about minus 1% a year in the 1970s to more than 3% in the 1980s. So even over decades the rate did not keep a fixed distance from inflation.

## What This Means for a Rate Assumption

The textbook view holds over the long run: when inflation goes up and stays up, interest rates follow, and over fifteen years the US short-term rate followed close to all of it. That is why cash and floating-rate loans have tracked inflation over decades, and why a long-run return assumption for cash is best set as inflation plus a modest real rate.

Over one or two years it does not hold. In the first years of an inflation shock rates stayed well behind, and the median rich country followed only a seventh of a change in inflation within the same year. For a scenario of rising inflation I would therefore not assume that the short-term rate keeps pace: cash loses buying power at first, and borrowers at floating rates gain, until the central bank decides the inflation will last. The [real return on cash](/articles/real-return-on-cash) shows what those years did to savers, and the [Taylor rule](/articles/taylor-rule-fed) how far central banks went in raising rates when inflation rose.

[^fisher]: [Irving Fisher, The Theory of Interest, chapter XIX (1930), Library of Economics and Liberty](https://www.econlib.org/library/YPDBooks/Fisher/fshToI.html?chapter_num=23#book-reader){:target="_blank"}
[^mishkin]: [Frederic S. Mishkin, Is the Fisher Effect for Real? A Reexamination of the Relationship between Inflation and Interest Rates, Journal of Monetary Economics (1992)](https://doi.org/10.1016/0304-3932%2892%2990060-F){:target="_blank"}
[^barsky]: [Robert B. Barsky, The Fisher Hypothesis and the Forecastability and Persistence of Inflation, Journal of Monetary Economics (1987)](https://doi.org/10.1016/0304-3932%2887%2990026-2){:target="_blank"}

### Data and method

**Source:** the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly short-term interest rates and consumer price inflation of 18 advanced economies, 1950 to 2025 (Japan from 1953), and of the United States from 1870. The 18 countries are the advanced economies with yearly data from the early 1950s.

**How the series are built:** the short-term rate is the yearly average three-month rate, for the United States the Treasury bill rate from 1950. Treasury bills were first issued in 1929, so the US rate before that is a money market rate from historical sources. Inflation is the change in the consumer price index over the calendar year. The US consumer price index before 1914 is a historical reconstruction that repeats the value of the year before in 11 years between 1872 and 1911, which makes inflation zero in those years.

**What I did to it:** for each period length of k years (1, 2, 3, 5, 10 and 15), the average rate and the average inflation rate are taken over every window of k years, and the change from one window to the window k years later is regressed on the change in inflation. The slope is the share of a change in inflation the rate followed. With Newey-West standard errors, the US slope is 0.26 within a year (t 2.7) and 0.92 over fifteen years (t 8.6), and the gap between the one-year slope and 1 is far too large to be chance. The windows overlap, so the long periods rest on few independent observations. The correlation of the US rate with inflation is -0.17 from 1870 to 1913 and 0.80 from 1950 to 1979. On averages per decade, the US slope is between 0.93 and 1.2 for every choice of where the decades start.

**Limits:** actual inflation stands in for the expected inflation of Fisher's idea, so the short-run slopes understate how well rates followed expected inflation. The short-term rate is set by central banks, so the link since the 1980s partly reflects how they reacted to inflation. The countries share the inflation of the 1970s and, in the euro area, one rate from 1999, so they are not independent tests. Taxes on interest are left out: a lender who pays tax on the whole interest needs more than one for one to keep the real return after tax.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which retrieves the [short-term interest rate](/projects/financetoolkit/docs/economics/short-term-interest-rate) and the [inflation rate](/projects/financetoolkit/docs/economics/inflation-rate) of each country. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Irving Fisher, [The Theory of Interest](https://www.econlib.org/library/YPDBooks/Fisher/fshToI.html){:target="_blank"} (1930). Frederic S. Mishkin, [Is the Fisher Effect for Real?](https://doi.org/10.1016/0304-3932%2892%2990060-F){:target="_blank"} (Journal of Monetary Economics, 1992). Robert W. Dimand and Rebeca Gomez Betancourt, [Retrospectives: Irving Fisher's Appreciation and Interest (1896) and the Fisher Relation](https://doi.org/10.1257/jep.26.4.185){:target="_blank"} (Journal of Economic Perspectives, 2012).

{% include ft-charts-script.html %}
