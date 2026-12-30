---
title: "The Fed's 2022 Rate Hikes: The Fastest Since 1981"
seo_title: "Fed Rate Hikes of 2022 Compared With Every Cycle Since 1954"
date: 2036-12-16 15:00:00 +0100
last_modified_at: 2036-12-16
permalink: /articles/fed-hiking-cycle-2022
excerpt: "In the 12 months to April 2023 the Federal Reserve's rate rose by about 4.5 percentage points, more than in any 12 months since 1981. It started from the furthest below inflation since at least 1954, and only rose above inflation in May 2023."
description: "The Fed's rate hikes of 2022 and 2023 compared with every US hiking cycle since 1954: the fastest rise since 1981, from the lowest rate after inflation on record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a year the Federal Reserve kept its rate close to zero while prices climbed. Then it raised it faster than any Fed had done in four decades, and was still catching up."
cover:
  image: /assets/images/articles/fed-hiking-cycle-2022/cover.jpg
  alt: "Federal Reserve Chair Jerome Powell, in a dark suit and purple tie, speaks from a lectern in front of an American flag and the flag of the Federal Reserve Board, against a dark blue curtain."
  credit: "Chair Powell at the FOMC press conference of 27 July 2022, Federal Reserve, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:NZ70333_(52245571118).jpg"
  position: "50% 15%"
  creator: "Federal Reserve"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 16 March 2022 the Federal Reserve raised its interest rate for the first time in more than three years, by a quarter of a percentage point. Prices in the United States were rising by almost 8% a year. In the projections the Fed published that afternoon, its officials expected the rate to end the year at about 2%.[^march] It ended the year above 4%.

How fast was this compared with every hiking cycle since the 1950s? In the 12 months to April 2023 the Fed's rate rose by about four and a half percentage points, more than in any 12 months since 1981, when Paul Volcker pushed rates to record highs to break double-digit inflation. It also started from further behind inflation than at any time since at least 1954. That matters because the speed of a hiking cycle decides how quickly borrowing costs change for households, companies and banks, and how much the Fed has to catch up. I use the US policy rate of the Bank for International Settlements from 1954 and the OECD's US consumer price inflation, both to December 2025.

## The Fed Started a Year Behind Inflation

Prices began to rise fast in the spring of 2021, when the economy reopened after the pandemic lockdowns. Households had savings and government support cheques to spend, factories and ports could not keep up, and used cars, furniture and energy became far more expensive. Through most of 2021 the Fed called the rise in inflation largely transitory: the result of bottlenecks that would clear up by themselves. It kept its rate between zero and a quarter of a percent and kept buying bonds every month. Only in late 2021 did Powell drop that word, and by then the Fed was already planning to stop buying bonds. Russia's invasion of Ukraine in February 2022 pushed up the price of oil, gas and grain on top of that.

Inflation passed 5% in the summer of 2021, while the rate stayed close to zero for most of a year more:

{% capture code_start %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

rate = economics.get_central_bank_policy_rate(countries="United States")
inflation = economics.get_inflation_rate(countries="United States", period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="fhc-start" src="/assets/data/article-charts.json" label="US consumer price inflation and the Federal Reserve's policy rate, monthly from 2021 to 2023 and from 2021 to 2025" code=code_start mcp="What were the daily US central bank policy rate according to the BIS and the monthly US consumer price inflation over 12 months from January 2021 to December 2025?" %}

When the Fed made its first rise in March 2022, inflation was 8.5%, and it peaked at 9.1% in June, the highest since 1981. One member of the committee, James Bullard of the St. Louis Fed, had voted for a rise twice as large in March.[^first] The other members wanted to go more slowly.

**In March 2022 the Fed's officials expected a rate of about 2% at the end of the year, and it ended the year at 4.25% to 4.5%.**

Three months before, in December 2021, they had expected less than 1%. Each inflation figure above expectations pushed the plan up again. From September 2024, with inflation well down, it began to cut again. In December 2025 the rate stood at 3.5% to 3.75%[^dec25] and inflation was 2.7%.

## The Steepest Climb Since Volcker

In June 2022 a figure showed inflation still rising, and the Fed raised its rate by three quarters of a point instead of the half point it had signalled. Powell told reporters that "today's 75 basis point increase is an unusually large one".[^june] It was the first rise of that size since 1994, and three more followed by November. After that the steps became smaller, and the last rise came in July 2023, to between 5.25% and 5.5%.[^last] In all, the rate went up by 5.25 percentage points in 16 months.

Each of the Fed's 16 hiking cycles since 1954, counted from the month before its first rise, shows how unusual that was:

{% capture code_cycles %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")

rate = economics.get_central_bank_policy_rate(countries="United States")["United States"].dropna()
rate.index = pd.to_datetime(rate.index.astype(str))
average = rate.resample("ME").mean()
average.index = average.index.to_period("M")

# first and last hike of each Fed hiking cycle, as in /articles/stocks-during-rate-hikes
cycles = [("1954-08-02", "1957-10-01"), ("1958-06-02", "1959-11-02"), ("1961-08-01", "1966-11-01"), ("1967-08-01", "1969-09-02"),
          ("1971-03-01", "1971-08-02"), ("1972-03-01", "1973-09-04"), ("1977-02-01", "1980-04-01"), ("1980-08-01", "1981-01-02"),
          ("1983-03-01", "1984-08-01"), ("1987-04-30", "1987-09-04"), ("1988-03-30", "1989-02-24"), ("1994-02-04", "1995-02-01"),
          ("1999-06-30", "2000-05-16"), ("2004-06-30", "2006-06-29"), ("2015-12-17", "2018-12-20"), ("2022-03-17", "2023-07-27")]

# rise above the month before the first hike, up to the month of the last hike, at most 40 months
rises = {}
for first, last in cycles:
    window = average.loc[pd.Period(first, "M") - 1:pd.Period(last, "M")]
    rises[f"{first[:4]} to {last[:4]}"] = (window - window.iloc[0]).reset_index(drop=True).iloc[:41]
rises = pd.DataFrame(rises)

# the largest rise over any 12 months
twelve_months = average - average.shift(12)
```
{% endcapture %}
{% include ft-chart.html id="fhc-cycles" src="/assets/data/article-charts.json" label="Rise of the US policy rate in each of the 16 Federal Reserve hiking cycles from 1954 to 2023, by months from the start of the cycle" code=code_cycles mcp="Take the daily US central bank policy rate from the BIS from January 1954 to December 2025 and average it per month. By how many percentage points did it rise in the 12 months to April 2023, and when before that was the rise over 12 months at least as large?" %}

**In the 12 months to April 2023 the rate rose by about 4.5 percentage points, more than in any 12 months since 1981.**

The cycles that come closest were all slower. In 1994 the Fed doubled its rate from 3% to 6% in a year, which caught bond investors off guard (see [the bond market crash of 1994](/articles/bond-market-crash-1994)). From 2004 to 2006 it raised by a quarter of a point at 17 meetings in a row, slowly and announced well in advance, and took two years to add four points. Only Volcker's Fed moved faster: in the second half of 1980 it lifted the rate by about ten points in six months, though from a starting level of around 9% (see [the Volcker shock](/articles/volcker-shock-1979)). The 2022 cycle started from close to zero, so in proportion to where it began nothing comes near it. What it did to shares over the whole cycle is covered in [stocks during rate hikes](/articles/stocks-during-rate-hikes).

## It Started From the Lowest Real Rate Since 1954

For borrowers the rate after inflation matters as much as the speed: the policy rate minus the rise in prices over the past year. When it is negative, money borrowed at that rate is repaid in dollars that buy less, so borrowing is cheap in real terms and the policy still pushes spending up.

Set against inflation, the Fed's rate had never been as low as in the month it began to raise it:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")

rate = economics.get_central_bank_policy_rate(countries="United States")["United States"].dropna()
inflation = economics.get_inflation_rate(countries="United States", period="monthly")["United States"]

# monthly average of the policy rate minus inflation over 12 months
rate.index = pd.to_datetime(rate.index.astype(str))
average = rate.resample("ME").mean()
average.index = average.index.to_period("M")
inflation.index = pd.PeriodIndex(inflation.index.astype(str), freq="M")
real_rate = (average - inflation).loc["1954-07":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="fhc-real" src="/assets/data/article-charts.json" label="US policy rate minus consumer price inflation, monthly from July 1954 to December 2025" code=code_real mcp="What was the monthly average of the daily US central bank policy rate according to the BIS minus US consumer price inflation over 12 months, from July 1954 to December 2025?" %}

In March 2022 the rate was about eight percentage points below inflation. That was lower than in the mid-1970s, when the first oil shock pushed inflation above 10% and the Fed let its rate fall well behind. The Fed's rate rose fast, but inflation was so far ahead that the rate stayed below it until the cycle was almost done.

**The rate only rose above inflation in May 2023, more than a year after the first rise.**

After inflation, the fastest cycle in four decades was a fairly mild one. At its peak in the summer of 2023 the rate was about two points above inflation, where in 1981 Volcker held it almost ten points above. My reading is that a good part of the speed was catching up, and that this is one reason why the recession most forecasters expected did not come, together with the long fixed-rate mortgages and loans that kept higher rates from reaching most borrowers (see [the longest yield curve inversion](/articles/longest-yield-curve-inversion)). The data shows the timing, not the cause. Next to that, this measure uses inflation over the past year, while borrowers care about the inflation they expect, which was lower than 9% in 2022.

## Then and Now: Brazil Raised Rates as Fast in 2024

While the Fed was cutting its rate in the autumn of 2024, Brazil's central bank went the other way. Inflation in Brazil was climbing towards the upper limit of its target band, the real had weakened from under five to more than six per dollar during 2024, and investors worried about the government's spending plans. In September 2024 the central bank raised its rate, the Selic, by a quarter of a point to 10.75%, and then by a half and three full points in a row. Brazil had been through this before: in 2021 it had started raising its rate a year before the Fed, from 2% to 13.75%.

Lined up from their first rises, Brazil climbed as fast as the Fed for most of a year:

{% capture code_brazil %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2022-01-01", end_date="2025-12-31")

rates = economics.get_central_bank_policy_rate(countries="United States,Brazil")
inflation = economics.get_inflation_rate(countries="United States,Brazil", period="monthly")

# rise above the monthly average before the first hike: February 2022 for the Fed, August 2024 for Brazil
rates.index = pd.to_datetime(rates.index.astype(str))
average = rates.resample("ME").mean()
average.index = average.index.to_period("M")
fed = average.loc["2022-02":"2023-08", "United States"]
brazil = average.loc["2024-08":"2025-12", "Brazil"]
rises = pd.DataFrame({
    "United States from 2022": (fed - fed.iloc[0]).reset_index(drop=True),
    "Brazil from 2024": (brazil - brazil.iloc[0]).reset_index(drop=True),
})
```
{% endcapture %}
{% include ft-chart.html id="fhc-brazil" src="/assets/data/article-charts.json" label="Rise of the policy rate in Brazil from August 2024 and in the United States from February 2022, by months from the start of the cycle" code=code_brazil mcp="What were the daily central bank policy rates of Brazil and the United States according to the BIS from January 2022 to December 2025, and the monthly consumer price inflation of both countries over 12 months?" %}

**Brazil's rate rose by 4.5 percentage points in nine months, to 15%, the highest since 2006.**

The difference is where each started. Brazil's rate was already about six points above inflation, so the rises of 2024 and 2025 pushed an already tight policy further. The Fed of 2022 started eight points below inflation. Brazil then held its rate at 15% for the rest of 2025, and by December 2025 inflation had come down to 4.3%, back inside the band.

For the next hiking cycle I would watch the policy rate and inflation together, more than the size of each step. A cycle starts to bite once the rate passes inflation, and in 2022 the Fed needed more than a year of its fastest rises since 1981 to get there.

[^march]: [Federal Reserve, Summary of Economic Projections, 16 March 2022](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20220316.pdf){:target="_blank"}
[^first]: [Federal Reserve, FOMC statement of 16 March 2022](https://www.federalreserve.gov/newsevents/pressreleases/monetary20220316a.htm){:target="_blank"}
[^june]: [Federal Reserve, transcript of Chair Powell's press conference, 15 June 2022](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20220615.pdf){:target="_blank"}
[^last]: [Federal Reserve, FOMC statement of 26 July 2023](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230726a.htm){:target="_blank"}
[^dec25]: [Federal Reserve, FOMC statement of 10 December 2025](https://www.federalreserve.gov/newsevents/pressreleases/monetary20251210a.htm){:target="_blank"}

### Data and method

**Source:** the daily central bank policy rates of the Bank for International Settlements, for the United States from July 1954 and for Brazil, both to December 2025, and the monthly consumer price indices of the OECD for both countries. The hiking cycles are the 16 of [stocks during rate hikes](/articles/stocks-during-rate-hikes), from August 1954 to July 2023.

**How the series is built:** for the United States the BIS uses the effective federal funds rate until the Fed announced a target in the mid-1980s, then the target, and from December 2008 the middle of the target range. Each change is dated on the day it took effect, the day after the decision. For Brazil it is the Selic target. Inflation is the change in the consumer price index over 12 months.

**What I did to it:** I averaged the daily rate per month. For each cycle I took the rise above the average of the month before the first hike, up to the month of the last hike, and cut the 1961 to 1966 cycle at 40 months. For the fastest rise I took the change in the monthly average over every window of 12 months from 1954 to 2025. The rate after inflation is the monthly average rate minus inflation over the past 12 months. October 2025 has no US inflation figure, because the Bureau of Labor Statistics did not publish one during the government shutdown.

**Limits:** monthly averages smooth the steps of a cycle, so the 2022 rise of 5.25 percentage points shows as about 5.0, and the rise in 1994 as 3.0 only after 13 months. Before the mid-1980s the rate is a market rate that moved every day, so the start and end of those cycles are less exact. The rate after inflation uses past inflation; with expected inflation it would have been less negative in 2022. Why no recession followed is my reading of the timing, which the data cannot prove.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS policy rates and the OECD consumer prices directly, without a key ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Board of Governors of the Federal Reserve System, "[Summary of Economic Projections, 16 March 2022](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20220316.pdf){:target="_blank"}", with the officials' rate projections at the first rise. John Taylor, "[Discretion versus policy rules in practice](https://web.stanford.edu/~johntayl/Papers/Discretion.PDF){:target="_blank"}" (Carnegie-Rochester Conference Series on Public Policy, 1993), the rule that sets the policy rate from inflation and output (see [the Taylor rule](/articles/taylor-rule-fed)).

{% include ft-charts-script.html %}
