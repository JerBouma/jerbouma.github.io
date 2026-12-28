---
title: "Consumer Confidence Tested: Gloom Paid Off Only in Hindsight"
seo_title: "Consumer Confidence and Stock Returns, Tested 1960 to 2025"
date: 2035-12-25 15:00:00 +0100
last_modified_at: 2035-12-25
permalink: /articles/consumer-confidence-stock-returns
excerpt: "From 1960 to 2025 the S&P 500 returned about 14% after inflation in the year after US consumer confidence was in its lowest tenth, against 8% after an average month. With a line that was known at the time, the edge was gone."
description: "Consumer confidence and stock returns, tested on US data from 1960 to 2025: gloomy months came before better years, but only with a line drawn in hindsight."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "When households are at their most worried, stocks have often been close to a bottom. Kenneth Fisher and Meir Statman tested the idea in 2003 and found that high confidence came before low returns. Could an investor have used it?"
key_points:
  - "Consumer confidence moved with the stock market: over the same 12 months, the two rose and fell together far more often than not."
  - "In the year after a month in the lowest tenth of confidence, the S&P 500 returned about 14% after inflation, against 8% after an average month, a gap that could simply be chance."
  - "With a cut-off known at the time, gloomy months were followed by about 8%, the same as any month. From the first gloomy month of a spell the next year lost about 5% on average."
cover:
  image: /assets/images/articles/consumer-confidence-stock-returns/cover.jpg
  alt: "A man in a pink shirt and a woman with long dark hair, seen from behind, look into a jeweller's shop window full of gold rings, lockets and chains."
  credit: "Window shopping on 6th Avenue at 47th Street in Manhattan, May 1973, Chester Higgins Jr. for the Environmental Protection Agency's Documerica project, US National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:WINDOW_SHOPPING_ON_6TH_AVENUE_OF_47TH_STREET_IN_MANHATTAN_-_NARA_-_548397.jpg"
  position: "50% 35%"
  creator: "Chester Higgins Jr., US National Archives and Records Administration"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In November 2025 American consumers were gloomier than in any month since 1960 by the OECD's measure of their confidence, lower than during the oil crisis of 1974, the financial crisis of 2009 or the inflation of 2022. In the same twelve months the S&P 500 had returned about 12% after inflation.

Does low consumer confidence point to good years for stocks? With hindsight, it often did. From 1960 to 2025 the S&P 500 returned about 14% after inflation in the year after a month in the lowest tenth of confidence, against 8% after an average month. The textbook view is that the market is hard to time and that surveys mostly echo what prices have already done, and the data backs that up: with a line drawn only with what was known at the time, gloomy months were followed by the same 8% as any other month. I test this on the OECD's Consumer Confidence Index for the United States, built from the University of Michigan's survey of consumers, and Robert Shiller's monthly S&P 500 data with dividends, from 1960 to 2025.

## Confidence Moved With the Market

The University of Michigan has asked American households about their finances and the economy since the late 1940s, monthly from 1978. Its questions cover whether a family is better or worse off than a year ago, whether it expects good or bad times for business, and whether it is a good time to buy large household items.[^umich] The OECD turns the answers into an index whose long-run average is 100, so a reading below 100 means households are more worried than usual.[^oecd] Economists follow it because it arrives before the data on what people actually spend.

The idea that confidence holds a message for stocks comes from behavioural finance. If households and investors share the same mood, prices run ahead when everyone is optimistic and fall too far when everyone is afraid. Kenneth Fisher and Meir Statman tested it in the Journal of Portfolio Management in 2003. They found that confidence rose after strong stock returns and that high confidence was followed by low returns, a link that was clearest for small companies.[^fs] Over the long run, households' mood and the market went up and down together:

{% capture code_mood %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

# the OECD Consumer Confidence Index, long-run average = 100, monthly
confidence = economics.get_consumer_confidence_index()["United States"]

# Shiller's S&P 500 with dividends reinvested, after inflation, and its return over the past 12 months
shiller = economics.get_shiller_stock_market_data()
past_year = shiller["Real Total Return Price"].pct_change(12)

# the NBER recession months (1 in a recession, 0 otherwise)
recession = economics.get_recession_indicator()["United States"]

# how closely the change in confidence over 12 months moved with the market's return over the same months
together = confidence.diff(12).corr(past_year.loc["1960-01":])
```
{% endcapture %}
{% include ft-chart.html id="ccr-mood" src="/assets/data/article-charts.json" label="US consumer confidence and the S&P 500's past 12 months, 1960 to 2025" code=code_mood mcp="What was the OECD Consumer Confidence Index of the United States each month from January 1960 to December 2025, and what was the real total return of the S&P 500 in Shiller's data over the previous 12 months?" %}

**Confidence was highest in February 2000, at the top of the dot-com boom, and lowest in November 2025.** A correlation measures how closely two series move together, from 1 for always in step to 0 for no relation. The change in confidence over a year and the market's return over the same year had a correlation of about 0.5, which is high for two series this noisy. Part of that runs from the market to the households, since a family with shares or a pension fund feels richer when prices rise. Part of it is that both react to the same news, from job losses to petrol prices.

The months of 2025 went the other way. Confidence fell through most of the year, as households worried about prices in the shops and the new import tariffs announced in the spring, while the market went up. So a low reading does not always mean the market has already fallen.

## Gloomy Months Came Before Better Years

To test the contrarian idea, I sort all months from 1960 to 2025 by their confidence and look at what the S&P 500 returned in the year after, with dividends and after inflation. The gloomiest tenth of months stood out:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

confidence = economics.get_consumer_confidence_index()["United States"].loc["1960-01":"2025-12"]
level = economics.get_shiller_stock_market_data()["Real Total Return Price"]

# the real total return over the next 12 months, and a year over the next five years
next_year = (level.shift(-12) / level - 1).reindex(confidence.index)
next_five = ((level.shift(-60) / level) ** (1 / 5) - 1).reindex(confidence.index)

# the lowest and highest tenth of months, set on all months from 1960 to 2025
low, high = confidence.quantile(0.1), confidence.quantile(0.9)
groups = {
    "Lowest tenth": confidence <= low,
    "Middle": (confidence > low) & (confidence < high),
    "Highest tenth": confidence >= high,
    "All months": confidence.notna(),
}
after = pd.DataFrame({name: [next_year[mask].mean(), next_five[mask].mean()] for name, mask in groups.items()}, index=["Next 12 months", "Next five years, a year"]).T
```
{% endcapture %}
{% include ft-chart.html id="ccr-after" src="/assets/data/article-charts.json" label="S&P 500 returns after low and high US consumer confidence, 1960 to 2025" code=code_after mcp="Using the OECD Consumer Confidence Index of the United States and the real total return of the S&P 500 in Shiller's data, what was the average return over the next 12 months and over the next five years after the months with confidence in its lowest tenth, in its highest tenth and in all months from 1960 to 2025?" %}

**In the year after a month in the lowest tenth of confidence, the S&P 500 returned about 14% after inflation, against 8% after an average month.** Five out of six of those gloomy months were followed by a year in which the market rose, against three out of four of all months. The highest tenth did a little worse than average over the next year, at about 7%, and far worse over the next five, when it lost about 0.5% a year.

That is what Fisher and Statman found, and it fits the old contrarian saying about being greedy when others are fearful. The gap is less firm than it looks, though. Neighbouring months share most of their next year, so the gloomy months come from only seven spells of low confidence, and with that few the gap of about six percentage points could simply be chance.

## The Best Year Began at the Bottom, Which Nobody Knew

The seven spells show where the gap comes from. Each one began with a month in the lowest tenth and ended with confidence climbing out, and the lowest month of each fell in the middle of a crisis: the oil shock and recession of 1974, the inflation and high interest rates of 1980 and 1982, the Gulf War recession of 1990, the financial crisis in early 2009, the US debt downgrade of 2011 and the inflation of 2022. What came next depended on when an investor started:

{% capture code_bottom %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

confidence = economics.get_consumer_confidence_index()["United States"].loc["1960-01":"2025-12"]
level = economics.get_shiller_stock_market_data()["Real Total Return Price"]
next_year = (level.shift(-12) / level - 1).reindex(confidence.index)

# spells: runs of months in the lowest tenth, with gaps of up to 12 months bridged
low = confidence.quantile(0.1)
spells, current = [], []
for month in confidence.index[confidence <= low]:
    if current and (month - current[-1]).n > 12:
        spells.append(current)
        current = []
    current.append(month)
spells.append(current)

rows = {}
for spell in spells:
    lowest = confidence.loc[spell[0] : spell[-1]].idxmin()
    if pd.notna(next_year[lowest]):  # the spell of 2025 has no full year after it
        rows[lowest.year] = {"From the first low month": next_year[spell[0]], "From the lowest month": next_year[lowest]}
bottom = pd.DataFrame(rows).T
```
{% endcapture %}
{% include ft-chart.html id="ccr-bottom" src="/assets/data/article-charts.json" label="S&P 500 returns after each spell of low US consumer confidence, 1974 to 2023" code=code_bottom mcp="For each spell of US consumer confidence in its lowest tenth from 1960 to 2025 in the OECD Consumer Confidence Index, what was the real total return of the S&P 500 in Shiller's data over the 12 months after the first month of the spell and after its lowest month?" %}

**From the lowest month of each spell the market gained in the next year every time, about 26% on average. From the first month of a spell it lost about 5% on average.** Three of the seven spells began well before the market's low. Confidence first dropped into its lowest tenth in January 1974, in the middle of the oil embargo, and the next year cost about 29% after inflation. In 2008 it dropped in April, five months before Lehman Brothers failed, and the next year cost about 36%. In 2022 it dropped in February, when the Russian invasion of Ukraine pushed up the price of oil, and the next year cost about 12%.

The lowest month is only clear in hindsight, once confidence has started to rise again. An investor who bought on the first gloomy reading of 2008 sat through most of the crash. My reading is that confidence and prices fall together for a while, so a low reading says more about the state of the economy than about where the market is in its fall.

## The Line Was Drawn After the Fact

The first trap is the line itself. I set the lowest tenth on all months from 1960 to 2025, including 2022 to 2025, which no investor in 1974 or 2008 could know. To test what was known at the time, I set the lowest tenth each month on the months up to then, with at least ten years of history:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

confidence = economics.get_consumer_confidence_index()["United States"].loc["1960-01":"2025-12"]
level = economics.get_shiller_stock_market_data()["Real Total Return Price"]
next_year = (level.shift(-12) / level - 1).reindex(confidence.index)

# known at the time: the lowest tenth of the months up to each month, with at least ten years of history
known_then = confidence.expanding(120).quantile(0.1)
live = pd.DataFrame({"confidence": confidence, "line": known_then, "next_year": next_year}).dropna()
real_time = live.loc[live["confidence"] <= live["line"], "next_year"].mean()

# before and after the paper of Fisher and Statman (2003), with the line set on all months
low = confidence.quantile(0.1)
periods = {
    name: (next_year.loc[a:b][confidence.loc[a:b] <= low].mean(), next_year.loc[a:b].mean())
    for name, (a, b) in {"1960 to 2003": ("1960", "2003"), "2004 to 2025": ("2004", "2025")}.items()
}

# small minus large US companies, from Kenneth French's six portfolios on size and book-to-market
toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1959-01-01", end_date="2025-12-31")

six = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6", period="monthly")
small = (1 + six[["SMALL LoBM", "ME1 BM2", "SMALL HiBM"]].mean(axis=1)).cumprod()
large = (1 + six[["BIG LoBM", "ME2 BM2", "BIG HiBM"]].mean(axis=1)).cumprod()
gap = ((small.shift(-12) / small) - (large.shift(-12) / large)).reindex(confidence.index)
sizes = {
    name: (gap.loc[a:b][confidence.loc[a:b] <= low].mean(), gap.loc[a:b].mean())
    for name, (a, b) in {"1960 to 2003": ("1960", "2003"), "2004 to 2025": ("2004", "2025")}.items()
}
```
{% endcapture %}
{% include ft-chart.html id="ccr-checks" src="/assets/data/article-charts.json" label="Checks of S&P 500 returns after low US consumer confidence, 1960 to 2025" code=code_checks mcp="From 1970 to 2025, what was the average real total return of the S&P 500 in Shiller's data over the next 12 months after months in which the OECD Consumer Confidence Index of the United States was in the lowest tenth of all its readings up to that month, and how does that compare with all months?" %}

**With a line known at the time, the year after a gloomy month returned about 8%, the same as after any month.** Most of the extra months that count as gloomy in real time came in 1973, as inflation rose and the market began its long fall of 1973 and 1974, and the year after them cost close to 30%. They cancel out the good years after the deep lows.

The second trap is the period. Fisher and Statman published their paper in 2003. Before then, gloomy months were followed by about 18% in the next year against 7% after an average month. From 2004 the gap almost closed, at about 11% against 9%.

Fisher and Statman found the link clearest for small companies, and there the change is larger: before 2004 small companies beat large ones by about 15 percentage points in the year after a gloomy month, and from 2004 they did slightly worse.

The third trap is the weak years after high confidence. They come mostly from one episode, the record readings of 1997 to 2000, which were followed by the end of the dot-com boom. Without the months of 1996 to 2001, the highest tenth of confidence earned close to 3% a year over the next five years against about 7% for all months, a smaller gap that rests mostly on 1964 and 1965, near the end of the long post-war boom.

## What This Means for Reading Consumer Confidence

Over 66 years of US data, consumer confidence did what the textbooks say a survey of moods does. It moved with the market and the economy, it was lowest in crises, and the best years for stocks often began close to its lowest point. But the edge in the returns only shows up with hindsight. With what was known at each moment, the year after a gloomy month was as good as an average year, and the gap that Fisher and Statman found before 2003 was far smaller after it.

For a professional, the index is better read as a gauge of how households feel about their finances than as a timing signal for the market. A deep low says that a lot of bad news is already in households' minds, and perhaps in prices, but not that the market's fall is over: confidence was gloomy for months before the lows of 1974, 2008 and 2022. Next to that, 2025 showed that confidence can fall while stocks rise, when the worry is about prices in the shops rather than jobs or the value of a portfolio. The indicators that track the real economy, such as [the unemployment rate in the Sahm rule](/articles/sahm-rule-recession-indicator) or [the leading indicators](/articles/leading-economic-indicators-stocks), say more about what is coming for profits, and long-run valuation measures such as [the CAPE ratio](/articles/cape-ratio-predictive-power) say more about the next ten years.

[^umich]: [University of Michigan, Surveys of Consumers](https://www.sca.isr.umich.edu/){:target="_blank"}
[^oecd]: [OECD, Consumer confidence index (CCI)](https://www.oecd.org/en/data/indicators/consumer-confidence-index-cci.html){:target="_blank"}
[^fs]: [Kenneth L. Fisher and Meir Statman, Consumer Confidence and Stock Returns, Journal of Portfolio Management 30(1), 2003, 115-127](https://doi.org/10.3905/jpm.2003.319925){:target="_blank"}

### Data and method

**Source:** the OECD's Consumer Confidence Index for the United States, monthly from January 1960, which the OECD builds from the University of Michigan's Surveys of Consumers. Robert Shiller's monthly US stock market data (the S&P 500 and its predecessors, with dividends reinvested and adjusted for US consumer prices). The NBER recession months via FRED. Kenneth French's six US portfolios formed on size and book-to-market, monthly and value-weighted. All data to 31 December 2025.

**How the series is built:** the OECD smooths the national survey and rescales it so that its long-run average is 100, and it re-estimates the rescaling as new months arrive, so earlier values move a little with each release. Before 1978 the Michigan survey was quarterly or less often, and the months in between are filled in. Shiller's prices are monthly averages of daily closes.

**What I did to it:** for each month I took the real total return of the S&P 500 over the next 12 months, and a year over the next 60, from Shiller's level of that month, so the last months with a full outcome are in 2024 and 2020. The lowest and highest tenth of months are set on all months from 1960 to 2025, at or below 98.0 and at or above 101.5. A spell is a run of months in the lowest tenth with gaps of up to 12 months bridged; the spell from February 2025 has no full year after it and is left out of the averages. In the real-time check a month counts as low when confidence is in the lowest tenth of the months from 1960 up to and including it, with at least 120 months of history, so that test starts in 1970. Small minus large is the average of French's three small portfolios minus the average of his three large ones, over the next 12 months, before inflation.

**Limits:** seven completed spells of low confidence are few, and the returns of neighbouring months overlap, so the averages of gloomy months rest on a handful of episodes. The index uses the survey as revised, while investors at the time saw the first release a few weeks into the next month; starting the returns a month later gives about 10% instead of 8% in the real-time check, still close to the average of all months. The OECD's index is a smoothed and rescaled version of the Michigan index, and its record low of November 2025 is a low on that scale.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives the consumer confidence index, Shiller's data and the recession months in its [economics module](/projects/financetoolkit/docs/economics) and French's portfolios in its [performance module](/projects/financetoolkit/docs/performance). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Kenneth Fisher and Meir Statman's [Consumer Confidence and Stock Returns](https://doi.org/10.3905/jpm.2003.319925){:target="_blank"} (Journal of Portfolio Management, 2003), the paper behind the test. Michael Lemmon and Evgenia Portniaguina's [Consumer Confidence and Asset Prices: Some Empirical Evidence](https://doi.org/10.1093/rfs/hhj038){:target="_blank"} (Review of Financial Studies, 2006), which separates the part of confidence that reflects the economy from the part that is mood. Malcolm Baker and Jeffrey Wurgler's [Investor Sentiment and the Cross-Section of Stock Returns](https://doi.org/10.1111/j.1540-6261.2006.00885.x){:target="_blank"} (Journal of Finance, 2006), on which stocks a wave of sentiment moves most.

{% include ft-charts-script.html %}
