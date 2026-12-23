---
title: "How Long Is a Business Cycle? US Recessions Since 1854"
seo_title: "Business Cycle Length: US Expansions and Recessions, 1854 to 2025"
date: 2033-12-06 15:00:00 +0100
last_modified_at: 2033-12-06
permalink: /articles/business-cycle-length
excerpt: "The 34 US business cycles since 1854 lasted about five years on average, and anywhere from two to eleven. After 1945 expansions ran more than twice as long, and once one had run for three years its age said little about when it would end."
description: "How long is a business cycle? The 34 US cycles since 1854 lasted about five years on average, from two to eleven, and expansions doubled in length after 1945."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Economists have dated American booms and busts back to the 1850s. The record shows how much a business cycle can vary in length, and whether an expansion that has run for years is living on borrowed time."
key_points:
  - "The 34 US business cycles from 1854 to 2020 lasted about five years on average, but some took two years and others almost eleven."
  - "After 1945 expansions lasted more than twice as long as before. Once one had run for three years, about one in four ended within the next year, however old it was."
  - "The early dates make the change look larger than it was. Measured the same way throughout, recessions did not get shorter after the war, but expansions did get longer."
cover:
  image: /assets/images/articles/business-cycle-length/cover.jpg
  alt: "Black and white photograph of a steel works along a river in Pittsburgh, with rows of tall chimneys, long sheds, rail tracks full of freight wagons and a steamboat on the water."
  credit: "Jones and Laughlin steel mills, Pittsburgh, Detroit Publishing Co., between 1900 and 1915, public domain (Library of Congress, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jones_and_Laughlin_steel_mills,_Pittsburgh,_Pa._(det.4a10414).tif"
  position: "50% 45%"
  creator: "Detroit Publishing Co."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The US expansion that began in June 2009, at the end of the financial crisis, lasted until February 2020, when the pandemic reached America. At almost eleven years it is the longest in the record of the National Bureau of Economic Research, which starts in 1854. The shortest, after the First World War, lasted ten months.

How long is a business cycle? There is no standard length. From one low point of the economy to the next, the 34 US cycles since 1854 lasted about five years on average, but some took two years and others almost eleven. After the Second World War the expansions grew much longer, and once one had run for three years its age said little about when it would end. That matters for anyone who builds a recession into a forecast or a stress test, because it says how often to expect one. The early dates were drawn in a different way from the later ones, which makes part of the change look larger than it was. I use the NBER's recession dates from 1854 to 2025 and the real GDP (output adjusted for inflation) of nine economies from 1871 to 2025.

## Cycles Never Had a Fixed Length

The definition behind the NBER's dates comes from Arthur Burns and Wesley Mitchell, who set it out in *Measuring Business Cycles* in 1946.[^burns] In their definition a business cycle is a period of growth in many parts of the economy at about the same time, the expansion, followed by an equally broad fall, the recession, and a recovery that turns into the next expansion. The pattern repeats, but not at regular intervals, and a full cycle lasts from more than one year to ten or twelve years. The NBER's dating committee describes a recession as "a significant decline in economic activity that is spread across the economy and that lasts more than a few months".[^nber] It does not use the rule of thumb of two quarters of falling GDP.

Every US cycle on record fell within the range Burns and Mitchell gave:

{% capture code_cycles %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

recession = economics.get_recession_indicator()["United States"].astype(int)
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")

# a peak is the month before the first recession month, a trough the last recession month
months = recession.index
peaks = [m - 1 for m in months[1:] if recession[m] == 1 and recession[m - 1] == 0]
troughs = [months[0]] + [m for m in months[:-1] if recession[m] == 1 and recession[m + 1] == 0]

cycles = []
for peak in peaks:
    before = [t for t in troughs if t < peak][-1]
    after = [t for t in troughs if t > peak][0]
    cycles.append({"Peak": str(peak), "Expansion": (peak - before).n, "Recession": (after - peak).n})

cycles = pd.DataFrame(cycles)
cycles["Cycle"] = cycles["Expansion"] + cycles["Recession"]
print(cycles)
print(cycles["Cycle"].describe())
```
{% endcapture %}
{% include ft-chart.html id="bcl-cycles" src="/assets/data/article-charts.json" label="Length of each US business cycle in months, expansion and recession, 1854 to 2020" code=code_cycles mcp="Using the NBER recession indicator, in which months did each US recession start and end from 1854 to 2025, and how many months did each expansion and recession last?" %}

**The 34 full cycles lasted about five years on average, and anywhere from two to eleven years.** With that much spread, the average says how often recessions came and very little about when the next one would.

There was no rhythm in the order either. A long expansion was often followed by a short one, and the longest recession on record, from 1873 to 1879 after a wave of railroad and bank failures, came between two expansions of about three years each.

## Expansions Got Longer After 1945

Before the Second World War an expansion lasted about two and a half years on average. After the war ended in 1945 it lasted more than five years, and in the NBER's dates recessions became shorter as well. So the economy spent far less of its time shrinking, and it stayed that way for the eight decades that followed:

{% capture code_share %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

recession = economics.get_recession_indicator()["United States"].astype(int)
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")

# share of the 120 months up to each December spent in recession
share = recession.rolling(120).mean()
share = share[share.index.month == 12].dropna()

print(share)
print(recession.loc["1854-12":"1945-12"].mean(), recession.loc["1946-01":"2025-12"].mean())
```
{% endcapture %}
{% include ft-chart.html id="bcl-share" src="/assets/data/article-charts.json" label="Share of the previous ten years the US spent in recession, 1864 to 2025" code=code_share mcp="Using the NBER recession indicator, what share of months was the United States in recession from December 1854 to December 1945, and from January 1946 to December 2025?" %}

**Up to the end of 1945 the US was in recession about four months in ten, and after it about one month in eight.** The worst ten years ended in the early 1880s and took in most of the long slump of the 1870s. The calmest ten years ran to 2019 and had no recession at all. The years after the mid-1980s, known as the [Great Moderation](/articles/great-moderation), were calm as well: the expansions of the 1980s and 1990s ran for about eight and ten years.

Why the change came is less clear than the change itself. Glenn Rudebusch of the San Francisco Fed points to policy after the war, starting with the Employment Act of 1946, which made the government responsible for keeping employment high.[^rudebusch] Others point to an economy that moved from farms and factories to services, or to deposit insurance, which ended the bank runs that turned many early slowdowns into recessions. The dates show when the change came, but not which of these caused it.

## After the War, Expansions Did Not Die of Old Age

A common view in markets is that an expansion gets "late-cycle" as it ages: debts pile up, wages press on profits, and the longer it runs, the closer its end. If that were right, the chance that an expansion ends within the next year would keep rising as it gets older. So for every age I took the expansions that had lasted that long and counted how many of them ended within the following year. Before the war that chance did rise with age. After it, the chance stopped rising once an expansion had passed three years:

{% capture code_age %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

recession = economics.get_recession_indicator()["United States"].astype(int)
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")

months = recession.index
peaks = [m - 1 for m in months[1:] if recession[m] == 1 and recession[m - 1] == 0]
troughs = [months[0]] + [m for m in months[:-1] if recession[m] == 1 and recession[m + 1] == 0]
starts = [[t for t in troughs if t < p][-1] for p in peaks]
lengths = pd.Series([(p - t).n for p, t in zip(peaks, starts)], index=starts)

# the expansion from April 2020 had not ended by December 2025
ongoing = (pd.Period("2025-12", "M") - troughs[-1]).n

bands = {"Under 1 year": (0, 1), "1 to 2 years": (1, 2), "2 to 3 years": (2, 3), "3 years or more": (3, 99)}
for name, group, extra in [("Before 1945", lengths[lengths.index < pd.Period("1945-10", "M")], []),
                           ("After 1945", lengths[lengths.index >= pd.Period("1945-10", "M")], [ongoing])]:
    chance = {}
    for band, (low, high) in bands.items():
        alive = ended = 0
        for k in range(low, high):
            alive += (group >= 12 * k).sum() + sum(n >= 12 * (k + 1) for n in extra)
            ended += ((group >= 12 * k) & (group < 12 * (k + 1))).sum()
        chance[band] = ended / alive
    print(name, chance)
```
{% endcapture %}
{% include ft-chart.html id="bcl-age" src="/assets/data/article-charts.json" label="Chance that a US expansion ended within the next year, by its age, before and after 1945" code=code_age mcp="Using the NBER recession indicator, how many months did each US expansion last from 1854 to 2025, counted from the month after a trough to the next peak?" %}

**After 1945, an expansion of three years or more ended within the next year about one time in four, however old it was.** Before the war, an expansion that had passed its first year ended within the next one about half the time, so once past their first year, post-war expansions were far less likely to end at every age.

Rudebusch put it this way: "Like Peter Pan, recoveries appear to never grow old." His test found that before the war the chance of ending rose with age, and that after it there was no clear evidence that it did.[^rudebusch] With only twelve post-war expansions, that is as much as the record can say. The expansion that began in April 2020 had lasted almost six years by December 2025, a little longer than the post-war average.

## Where It Misleads

### The Early Dates Count Slowdowns as Recessions

The NBER published its first dates in 1929, so the early ones were drawn long after the events, from whatever data had survived.[^nber] Christina Romer showed in 1994 that the data behind those early turning points had the long-run growth taken out of it, so a mere slowdown in a fast-growing economy could count as a recession. The later dates were not drawn that way.[^romer] Measuring both periods the same way, she found that recessions "have not become shorter, less severe, or less persistent" between the years before the First World War and those after the Second. "Expansions, however, have become longer."

GDP figures point the same way. In most of the years before 1914 that the NBER dates put largely in recession, US real GDP still grew. And across nine large economies, output fell about half as often after 1950 as before 1914:

{% capture code_gdp %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

countries = ["United States", "United Kingdom", "Germany", "France", "Japan", "Italy", "Canada", "Sweden", "Australia"]
economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True)
gdp_per_person = economics.get_real_gross_domestic_product_per_capita(countries=countries)
recession = economics.get_recession_indicator()["United States"].astype(int)

for name, data in [("Real GDP", gdp), ("Real GDP per person", gdp_per_person)]:
    growth = data.astype(float).pct_change()
    growth.index = growth.index.astype(str).astype(int)
    falls = pd.DataFrame({"1871 to 1913": (growth.loc[1871:1913] < 0).mean(), "1950 to 2025": (growth.loc[1950:2025] < 0).mean()})
    print(name, falls, falls.mean())

# years with six or more NBER recession months, and how many of them saw US real GDP fall
growth = gdp["United States"].astype(float).pct_change()
growth.index = growth.index.astype(str).astype(int)
recession.index = pd.to_datetime(recession.index.astype(str))
months = recession.groupby(recession.index.year).sum()
for start, end in [(1855, 1913), (1950, 2025)]:
    heavy = months.loc[start:end][months.loc[start:end] >= 6].index
    print(start, end, len(heavy), (growth.reindex(heavy) < 0).sum())
```
{% endcapture %}
{% include ft-chart.html id="bcl-gdp" src="/assets/data/article-charts.json" label="Share of years in which real GDP fell in nine economies, 1871 to 1913 and 1950 to 2025" code=code_gdp mcp="Using the Global Macro Database, what was the yearly real GDP of the United States, the United Kingdom, Germany, France and Japan from 1870 to 2025?" %}

For the US alone the change is small, from about one year in six to one in eight. Romer's result and the nine countries agree that the longer expansions are real. The much shorter recessions in the US dates hold up less well, and the four months in ten spent in recession before 1946 are probably too high.

### Twelve Cycles Are Few, and the Dates Come Late

The post-war averages rest on twelve cycles, and one short or long expansion moves them by months. The dates also count every recession the same, so the two months of the pandemic in 2020 weigh as much as the year and a half of the financial crisis.

Next to that, the dates are known only long after the fact. The NBER announced its turning points from four months to almost two years after they happened.[^nber] A backtest that uses the dates as if they were known at the time relies on information nobody had yet, and an expansion's age is only known for certain once the committee has said it ended.

## What This Means for a Recession Assumption

Recessions are a normal part of the economy, and nothing in the record says the cycle has gone away. Since 1945 the US has had one about every six years on average, and an expansion did not become more likely to end once it was older than three years.

For a scenario set, a stress test or an asset-liability model, that argues for a recession probability per year that stays about the same as an expansion ages. **After the war, the age of an expansion said little about when it would end, so a warning has to come from the data itself.** The indicators that did give warnings, such as an [inverted yield curve](/articles/yield-curve-inversion-recession), came with false alarms of their own, and the dates used to judge them come months late.

What would change the finding is a run of expansions that end at about the same age, or the short expansions of before the war coming back. The series to watch is the NBER's own record of expansion lengths, keeping in mind how late it is published.

[^burns]: [Arthur Burns and Wesley Mitchell, Measuring Business Cycles, chapter 1, NBER, 1946](https://www.nber.org/books-and-chapters/measuring-business-cycles/working-plans){:target="_blank"}
[^nber]: [National Bureau of Economic Research, Business Cycle Dating Procedure: Frequently Asked Questions](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions){:target="_blank"}
[^rudebusch]: [Glenn Rudebusch, Will the Economic Recovery Die of Old Age?, FRBSF Economic Letter 2016-03, 2016](https://www.frbsf.org/research-and-insights/publications/economic-letter/2016/02/will-economic-recovery-die-of-old-age/){:target="_blank"}
[^romer]: [Christina Romer, Remeasuring Business Cycles, NBER Working Paper 4150, 1992 (Journal of Economic History, 1994)](https://www.nber.org/papers/w4150){:target="_blank"}

### Data and method

**Source:** the US business cycle dates of the National Bureau of Economic Research, as a monthly recession indicator from December 1854 to December 2025, and the real GDP and population of nine economies from the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"}, yearly from 1850 to 2025.

**How the series are built:** the indicator is 1 from the month after a peak through the trough month, the NBER's own convention, and 0 otherwise. An expansion runs from the month after a trough to the next peak, and a cycle from one trough to the next. Real GDP before about 1914 is a reconstruction from farm output, industry and trade.

**What I did to it:** I counted the length of each expansion and recession in months and split them at the trough of October 1945: 22 expansions before and 12 after. The chance of ending within a year is the share of expansions of each age, in whole years, that ended within the next twelve months, with the expansion from April 2020 counted as not ended for the five full years it had lasted. For the nine economies I counted the years with lower real GDP, and lower real GDP per person, than the year before, from 1871 to 1913 and from 1950 to 2025. The Netherlands is left out because its series in the database falls by a third from 1871 to 1913.

**Limits:** twelve post-war cycles are a small sample. The pre-1927 dates were drawn from detrended data and are not comparable with the later ones (Romer, 1994). Yearly GDP hides short recessions and can show a fall from a bad harvest alone. The NBER dates cover only the United States.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the NBER dates and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Christina Romer, [Remeasuring Business Cycles](https://www.nber.org/papers/w4150){:target="_blank"} (Journal of Economic History, 1994). Glenn Rudebusch, [Will the Economic Recovery Die of Old Age?](https://www.frbsf.org/research-and-insights/publications/economic-letter/2016/02/will-economic-recovery-die-of-old-age/){:target="_blank"} (FRBSF Economic Letter, 2016). Arthur Burns and Wesley Mitchell, [Measuring Business Cycles](https://www.nber.org/books-and-chapters/measuring-business-cycles){:target="_blank"} (NBER, 1946).

{% include ft-charts-script.html %}
