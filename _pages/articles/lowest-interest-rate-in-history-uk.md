---
title: "Bank Rate at 0.5%: The Lowest UK Interest Rate in 315 Years"
seo_title: "Lowest Interest Rate in UK History: Bank Rate 1694 to 2024"
date: 2030-11-19 15:00:00 +0100
last_modified_at: 2029-04-24
permalink: /articles/lowest-interest-rate-in-history-uk
excerpt: "In March 2009 the Bank of England cut its rate lower than at any time since its founding in 1694, and savers, borrowers and bond markets each felt it differently."
description: "The lowest interest rate in UK history: Bank Rate went to 0.5% on 5 March 2009 after 315 years at 2% or more, and to 0.1% in 2020. The full record, 1694 to 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Through wars, depressions and the gold standard, the Bank of England had kept its rate above a floor it never broke. In the financial crisis of 2008 it went through it, and stayed there for years."
cover:
  image: /assets/images/articles/lowest-interest-rate-in-history-uk/cover.jpg
  alt: "Watercolour of the Bank of England seen from above with its roofs taken away, so that the halls, courts and colonnades inside the outer wall lie open like a ruin under a stormy sky."
  credit: "Aerial cutaway view of the Bank of England, 1830, Joseph Michael Gandy, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Aerial_cutaway_view_of_Soane%27s_Bank_of_England_by_JM_Gandy_1830.jpg"
  position: "50% 50%"
  creator: "Joseph Michael Gandy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the winter of 2008 and 2009 Britain was in recession. The American investment bank Lehman Brothers had failed in September and confidence in the world economy had collapsed with it. Financial markets had stopped working properly and banks were lending far less. The Bank of England had been cutting its rate since October, meeting after meeting. On Thursday 5 March 2009 its Monetary Policy Committee voted unanimously to cut Bank Rate to 0.5%, and at the same meeting to start creating money to buy bonds.[^minutes]

The Bank was founded in 1694, and its rate had never been that low. What did such a record mean for the people who borrowed and saved at other rates, and how long would it last?

## For Three Centuries the Rate Stayed Above a Floor

For most of the Bank's history its rate hardly moved at all, and when it did, the reasons had little to do with the economy at home.[^history] Bank Rate at the end of each year since 1694:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1694-01-01", end_date="2024-12-31")

# Bank Rate at the end of each year from the Bank of England, 1694 to 2016
bank_rate = economics.get_millennium_of_macroeconomic_data(series="Bank Rate")
bank_rate = bank_rate["Bank Rate"].dropna().astype(float)
bank_rate.index = bank_rate.index.astype(str).astype(int)

# the last daily quote of each year of the BIS extends the series to 2024
daily = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
daily = daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
year_end = daily.groupby(daily.index.str[:4].astype(int)).last()

bank_rate = pd.concat([bank_rate.loc[:2016], year_end.loc[2017:2024]])

# how unusual was the 0.5% of 2009 against the 315 year-ends before it?
until_2009 = bank_rate.loc[:2009].rename("Bank Rate")
until_2009.index = pd.to_datetime(until_2009.index.astype(str) + "-12-31")

econometrics = Econometrics(data=until_2009, changes="difference")
significance = econometrics.get_level_significance(level=0.02, bins="0.01,0.02,0.03,0.04,0.05,0.06,0.08,0.10")

years_at_5_percent = (bank_rate.loc[:2009] == 0.05).sum()
years_at_2_percent = bank_rate.loc[:2008][bank_rate.loc[:2008] == 0.02].index
```
{% endcapture %}
{% include ft-chart.html id="lir-long" src="/assets/data/article-charts.json" label="Bank Rate of the Bank of England at the end of each year, 1694 to 2024, and the number of year-ends per level, 1694 to 2009" code=code_long mcp="Using the Bank of England's millennium of macroeconomic data, what was Bank Rate at the end of each year from 1694 to 2016, what was the lowest level before 2009 and in which years was it reached?" %}

**Before 2009, no year had ended with the rate below 2%.**

For more than a century, through most of the 1700s and into the 1820s, the rate was 5%. That was the most the usury laws allowed any lender to charge, so the Bank simply stayed at the limit. After that came the gold standard, under which the rate had one job: to protect the Bank's gold. It went up when gold left the country and down when it came back. A central bank that has promised a fixed value for its currency cannot also choose its interest rate freely. Holding on to such a promise for too long can end badly, as [Mexico found out with the peso in 1994](/articles/tequila-crisis-1994).

Britain left gold in September 1931, in the middle of the Great Depression. The next year the rate went to 2%, and it stayed there for almost two decades, through the Second World War and the years of rebuilding after it. That was the era of 'cheap money'.

## Six Cuts in Five Months

The road down began in the weeks after Lehman. On 8 October 2008 the Bank of England cut its rate on the same day as the Federal Reserve, the European Central Bank and three other central banks.[^fed] Bank Rate on every working day from 2007 to 2009:

{% capture code_cuts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1946-01-01", end_date="2024-12-31")

daily = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
daily = daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)

chart = daily.loc["2007-01-02":"2009-12-31"]

# the days on which the rate changed, and the size of each step
steps = daily.diff().dropna()
steps = steps[steps != 0]
cuts_2008_2009 = steps.loc["2008-10-08":"2009-03-05"]
largest_cuts_since_1946 = steps.sort_values().head(3)

# the change over 148 calendar days, in percentage points and as a share of the rate
calendar = pd.Series(daily.to_numpy(), index=pd.to_datetime(daily.index)).resample("D").ffill()
fall_in_points = (calendar - calendar.shift(148)).agg(["min", "idxmin"])
fall_as_share = (calendar / calendar.shift(148) - 1).loc[["1977-05-16", "2009-03-05"]]
```
{% endcapture %}
{% include ft-chart.html id="lir-cuts" src="/assets/data/article-charts.json" label="Bank Rate on each working day, 2 January 2007 to 31 December 2009" code=code_cuts mcp="Using the daily central bank policy rates of the Bank for International Settlements, on which days between 1 January 2007 and 31 December 2009 did the policy rate of the United Kingdom change, and by how much each time?" %}

**In five months the rate went from 5% to 0.5%.**

The November cut was the largest single step down in almost three decades, and each meeting after it brought another. By March the committee had to decide whether to go further. Its minutes give the reason for stopping. Banks and building societies could hardly cut what they paid on savings any more, while the rate on part of their lending was tied to Bank Rate by contract. A lower Bank Rate would therefore squeeze their profits, and the committee feared that this would do the economy more harm than good.[^minutes] So the rate stayed at 0.5%, and for more than seven years it did not move.

## Lenders for Decades Did Not Believe It Would Last

Bank Rate is a rate for very short loans, and a record low there does not mean a record low for long ones. The government also borrows for decades, and for most of this history that meant consols, bonds that pay interest forever and are never repaid. Their yield, the yearly return a lender gets at the market price, shows what lenders expected over the long run. Both rates as yearly averages since the early 1700s:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="2016-12-31")

rates = economics.get_millennium_of_macroeconomic_data(
    series=["Bank Rate (%, calendar year average)", "Consols / long-term government bond yields", "Mortgage rates"]
)
rates = rates.astype(float)
rates.index = rates.index.astype(str).astype(int)
rates.columns = ["Bank Rate", "Long-term yield", "Mortgage rate"]
rates = rates.loc[1703:2016]

gap = rates["Long-term yield"] - rates["Bank Rate"]

lowest_long_yield_before_2009 = rates["Long-term yield"].loc[:2008].agg(["min", "idxmin"])
years_with_a_lower_long_yield = (rates["Long-term yield"].loc[:2008] < rates.loc[2009, "Long-term yield"]).sum()
widest_gaps = gap.sort_values().tail(5)
average_gap_before_2009 = gap.loc[:2008].mean()

# how much of the fall in Bank Rate reached mortgage rates
fall_2007_to_2009 = rates.loc[2009] - rates.loc[2007]
```
{% endcapture %}
{% include ft-chart.html id="lir-yields" src="/assets/data/article-charts.json" label="Yearly average of Bank Rate and the long-term government bond yield in the United Kingdom, 1703 to 2016, and the gap between them" code=code_yields mcp="Using the Bank of England's millennium of macroeconomic data, what were the calendar year average of Bank Rate and the consols or long-term government bond yield in each year from 1703 to 2016, and in which years was the long-term yield furthest above Bank Rate?" %}

**The long-term yield in 2009 was about 4.5%, twice its low in the late Victorian era.**

That made the gap between the two rates the unusual thing. Before 2009 the long yield had usually sat a little below Bank Rate. Now it was far above it, further than at any time since the early 1700s. Those lending to the government for twenty or thirty years did not expect the rate to stay at 0.5% for long.

Borrowers saw something similar. Mortgage rates also fell to a record low, but they came down by less than half as much as Bank Rate did, so most of the cut never reached people with a mortgage.

## After Inflation, Money Had Been Cheaper Before

What a saver earns or a borrower pays also depends on how fast prices rise. The rate after inflation, also called the real rate, is Bank Rate minus that year's rise in prices. Per year from 1900 to 2016:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Bank Rate (%, calendar year average)", "Consumer price inflation"]
)
data = data.astype(float)
data.index = data.index.astype(str).astype(int)
data.columns = ["Bank Rate", "Inflation"]
data = data.loc[1900:2016]

# the rate after inflation: the yearly average of Bank Rate minus the inflation of that year
after_inflation = data["Bank Rate"] - data["Inflation"]

lowest_years = after_inflation.sort_values().head(5)
years_below_2009 = (after_inflation.loc[:2008] < after_inflation.loc[2009]).sum()
average_2009_to_2016 = after_inflation.loc[2009:2016].mean()
average_1981_to_2008 = after_inflation.loc[1981:2008].mean()
```
{% endcapture %}
{% include ft-chart.html id="lir-real" src="/assets/data/article-charts.json" label="Yearly average of Bank Rate minus consumer price inflation in the United Kingdom, 1900 to 2016" code=code_real mcp="Using the Bank of England's millennium of macroeconomic data, what were the calendar year average of Bank Rate and consumer price inflation in each year from 1900 to 2016, and in which years was Bank Rate furthest below inflation?" %}

**In 2009 the rate was about one and a half points below inflation, and that was no record.**

Both world wars and the inflation of the 1970s, when oil prices shot up and wages chased prices, were far worse for savers. In the First World War prices rose so fast that the rate was left twenty points behind them. And from 1940 to 1951, during the war and the rebuilding after it, the 2% of the 'cheap money' years was on average more than four points below inflation. That was much cheaper money than in the years after 2009. It just did not look like a record, because the rate itself was four times as high.

What stood out after 2009 was how long it lasted in peacetime. In the decades before the crisis, a saver had earned around four points a year above inflation on the Bank's rate. From 2009 to 2016 it turned into an average loss of more than a point and a half a year.

## Out of Room on the Rate, the Bank Created Money

With the rate at its floor, the Bank turned to its other tool, creating money. In March 2009 it agreed to spend £75 billion of new money on buying assets, mostly government bonds. That was the start of what became known as quantitative easing. It shows in the size of the Bank's balance sheet, everything the Bank owns, here as a share of the economy from 1701 to 2016:

{% capture code_balance %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data()
balance = data["Bank of England Balance sheet (% of nominal GDP)"].dropna().astype(float)
balance.index = balance.index.astype(str).astype(int)

highest_before_2009 = balance.loc[:2008].agg(["max", "idxmax"])
highest = balance.agg(["max", "idxmax"])
multiple_2013_against_2008 = balance.loc[2013] / balance.loc[2008]
```
{% endcapture %}
{% include ft-chart.html id="lir-balance" src="/assets/data/article-charts.json" label="Balance sheet of the Bank of England as a share of nominal GDP, 1701 to 2016" code=code_balance mcp="Using the Bank of England's millennium of macroeconomic data, how large was the Bank of England's balance sheet as a percentage of nominal GDP in each year from 1701 to 2016, and in which year was it largest?" %}

**By 2013 the balance sheet was almost a quarter of the size of the British economy, the most since the records begin in 1701.**

The previous high dated from the 1730s. The purchases were aimed at long-term yields. The Bank's own study of the first round puts the fall in gilt yields, the yields on government bonds, around the announcements at just under one percentage point, with the largest reaction in March 2009, when the programme was first announced.[^qe] That estimate comes from the days around each announcement, and what yields would have done without the purchases cannot be read from a chart. My reading is that the two tools were one policy: the short rate could not go lower, so the Bank went after the long one instead.

## Then and Now: Lower Still, Then Back Up

The record of 2009 was broken twice. The Bank cut again in August 2016, after the vote to leave the European Union, and went down to 0.1% in March 2020, in the first weeks of the pandemic.[^pandemic] Bank Rate and the 10-year gilt yield per month since 2009:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1946-01-01", end_date="2025-12-31")

daily = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
daily = daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
month_end = daily.groupby(daily.index.str[:7]).last()

ten_year = economics.get_long_term_interest_rate(countries="United Kingdom", period="monthly")
ten_year = ten_year["United Kingdom"].dropna().astype(float)
ten_year.index = ten_year.index.astype(str)

to_2025 = pd.DataFrame({"Bank Rate": month_end, "10-year gilt yield": ten_year}).loc["2009-01":"2025-12"]

# the first tab runs to December 2024, the second to December 2025
to_2024 = to_2025.loc["2009-01":"2024-12"]

# the rises from 16 December 2021 to 3 August 2023
steps = daily.diff().dropna()
steps = steps[steps != 0]
rises = steps.loc["2021-12-16":"2023-08-03"]
number_of_rises, total_rise = len(rises), rises.sum()

# the cuts of 2025 and where both rates stood in December 2025
cuts_2025 = steps.loc["2025-01-01":"2025-12-31"]
december_2025 = to_2025.loc["2025-12"]

# the days with a rate below the old floor of 2%
calendar = pd.Series(daily.to_numpy(), index=pd.to_datetime(daily.index)).resample("D").ffill()
below_2_percent = calendar[calendar < 0.02]
first_day, last_day, days = below_2_percent.index[0], below_2_percent.index[-1], len(below_2_percent)
```
{% endcapture %}
{% include ft-chart.html id="lir-then-now" src="/assets/data/article-charts.json" label="Bank Rate at the end of each month and the monthly average 10-year gilt yield, January 2009 to December 2024 and to December 2025" code=code_then_now mcp="Using the daily central bank policy rates of the Bank for International Settlements, on which days between 1 January 2016 and 31 December 2025 did the policy rate of the United Kingdom change, what was the lowest level and how long did it last?" %}

**After more than thirteen years below the old floor of 2%, the rate went back above it in the autumn of 2022.**

In 2009 the committee had treated 0.5% as the lowest it could go. Eleven years on, a differently composed committee went well below it, so the 2009 floor had been a judgement about the state of the banks at that moment.

The way back up followed prices. After the pandemic and the war in Ukraine, inflation in Britain rose to its highest since the early 1980s, and from the end of 2021 the Bank raised its rate fourteen times in a row, until the summer of 2023. Bond prices fall when yields rise, so anyone who had bought long-term government bonds when yields were near their low, on the idea that a rate near zero was the new normal, was sitting on a large loss by then. As inflation came down, the Bank cut four times in 2025, and in December 2025 Bank Rate stood at 3.75%, with the 10-year gilt yield above it, at about 4.5%.

So when the rate a central bank sets sits at a record, I would look at what is around it: the long yield against the policy rate, the rate after inflation, and the size of the central bank's balance sheet. The three centuries before 2009 say that a rate well below 2% is rare. They cannot say it will stay rare, because for most of that time the rate served the usury laws, the gold reserve or a fixed exchange rate, and an inflation target is a different job.

[^minutes]: [Bank of England, minutes of the Monetary Policy Committee meeting of 4 and 5 March 2009](https://www.bankofengland.co.uk/minutes/2009/monetary-policy-committee-march-2009){:target="_blank"}
[^history]: [Bank of England, official Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp){:target="_blank"}
[^fed]: [Federal Reserve, joint statement on the coordinated rate cuts of 8 October 2008](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081008a.htm){:target="_blank"}
[^qe]: [Joyce, Tong and Woods, The United Kingdom's quantitative easing policy, Bank of England Quarterly Bulletin 2011 Q3](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2011/the-uks-quantitative-easing-policy-design-operation-and-impact.pdf){:target="_blank"}
[^pandemic]: [Bank of England, Monetary Policy Summary of March 2020](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2020/march-2020){:target="_blank"}


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): Bank Rate at the end of the year and as a calendar year average, the consols or long-term government bond yield, mortgage rates, consumer price inflation and the Bank's balance sheet as a share of nominal GDP, 1694 to 2016. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1 January 1946 to 31 December 2025. The monthly long-term interest rate of the OECD, the 10-year government bond yield, January 2009 to December 2025. The dates of the changes can be checked against the Bank's own [official Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp){:target="_blank"}.

**How the series is built:** the yearly Bank Rate is the rate on the last day of the year. The dataset joins the Bank's discount rate, Minimum Lending Rate, the later dealing and repo rates and Bank Rate into one series. The daily series has one value per working day.

**What I did to it:** I extended the year-end series from 2017 to 2024 with the last daily quote of each year. Over the years the two sources share, 1946 to 2016, they give the same year-end rate in every year. The count per level uses the 316 year-ends from 1694 to 2009, with the upper edge of each band included. The gap is the long-term yield minus the calendar year average of Bank Rate, and the rate after inflation is that average minus the consumer price inflation of the same year. Falls over 148 days are measured on calendar days, with the rate of the last working day carried over weekends.

**Limits:** a year-end rate misses a level that was reached and left within a year, so the statement that the rate was never below 2% before 2009 rests on the Bank's official history as well. The rate after inflation uses the inflation that happened, not the inflation that was expected. Before 1914 consumer prices are reconstructions, which is why that chart starts in 1900. The usury laws, the gold standard dates and the decisions of March 2009 come from the historical record and the committee's minutes, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[Minutes of the Monetary Policy Committee Meeting held on 4 and 5 March 2009](https://www.bankofengland.co.uk/minutes/2009/monetary-policy-committee-march-2009){:target="_blank"}" (18 March 2009), with the reasons for stopping at 0.5%. Michael Joyce, Matthew Tong and Robert Woods, "[The United Kingdom's quantitative easing policy: design, operation and impact](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2011/the-uks-quantitative-easing-policy-design-operation-and-impact.pdf){:target="_blank"}" (Bank of England Quarterly Bulletin, 2011 Q3), on the first £200 billion of purchases. Paul Schmelzing, "[Eight centuries of global real interest rates, R-G, and the 'suprasecular' decline, 1311-2018](https://www.bankofengland.co.uk/working-paper/2020/eight-centuries-of-global-real-interest-rates-r-g-and-the-suprasecular-decline-1311-2018){:target="_blank"}" (Bank of England Staff Working Paper 845, 2020), on real rates over a much longer period.

{% include ft-charts-script.html %}
