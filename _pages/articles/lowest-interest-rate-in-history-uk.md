---
title: "Bank Rate at 0.5%: The Lowest UK Interest Rate in 315 Years"
seo_title: "Lowest Interest Rate in UK History: Bank Rate 1694 to 2024"
date: 2028-02-22 15:00:00 +0100
last_modified_at: 2028-02-20
permalink: /articles/lowest-interest-rate-in-history-uk
excerpt: "On 5 March 2009 the Bank of England cut Bank Rate to 0.5%. In the 315 years before 2009 the rate had never been below 2%, and it took 148 days to get from 5% to 0.5%."
description: "The lowest interest rate in UK history: Bank Rate went to 0.5% on 5 March 2009 after 315 years at 2% or more, and to 0.1% in 2020. The full record, 1694 to 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The Bank of England had kept its rate at 2% or more through wars, depressions and the gold standard. In 2009 it went to a quarter of that level, and stayed below 2% for more than 13 years."
key_points:
  - "Bank Rate was cut to 0.5% on 5 March 2009, after 315 year-ends from 1694 to 2008 without one below 2%."
  - "Six cuts in 148 days, from 8 October 2008, took the rate down by 4.5 percentage points, which is 88.9% of its level."
  - "After inflation the record is an ordinary number: Bank Rate minus inflation was -1.5 percentage points in 2009, and 19 years between 1900 and 2008 had been lower."
cover:
  image: /assets/images/articles/lowest-interest-rate-in-history-uk/cover.jpg
  alt: "Watercolour of the Bank of England seen from above with its roofs taken away, so that the halls, courts and colonnades inside the outer wall lie open like a ruin under a stormy sky."
  credit: "Aerial cutaway view of the Bank of England, 1830, Joseph Michael Gandy, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Aerial_cutaway_view_of_Soane%27s_Bank_of_England_by_JM_Gandy_1830.jpg"
  position: "50% 50%"
  creator: "Joseph Michael Gandy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 5 March 2009 the Bank of England cut its official interest rate, Bank Rate, to 0.5% from 1%. The Bank was founded in 1694, and in the 315 years before 2009 its rate had never been below 2%.

How unusual was a rate of 0.5%, and what did it do? As a number on its own it was without precedent, a quarter of the lowest level in three centuries, and it was reached in six cuts within 148 days. The rates around it were less unusual. The yield on long government bonds in 2009 was twice its own historical low, mortgage rates fell by less than half as much as Bank Rate, and after inflation the rate had been far lower in both world wars and in the 1970s. A policy rate is the price of money for one night between banks, and what a saver or a borrower gets depends on what happens between that rate and theirs. I follow Bank Rate from 1694 to 2024 in the Bank of England's millennium of macroeconomic data and in the daily policy rates of the Bank for International Settlements, which start in 1946.

## In 315 Years Bank Rate Had Never Been Below 2%

Half of the story is how little the rate used to move. Bank Rate at the end of each year, with the number of years at each level in the second tab:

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

**Of the 315 year-ends from 1694 to 2008, none had a rate below 2%, and 25 had a rate of exactly 2%.** The end of 2009 is the lowest of the 316 values up to that year, at a quarter of the old floor.

For more than a century the rate did not move at all. It stood at 5% at every year-end from 1719 to 1821, which was the highest rate the usury laws allowed a lender to charge. Of the 316 year-ends to 2009, 159 fall between 4% and 5%, and 133 of those are at exactly 5%.

After that came the gold standard, under which the rate was the tool to protect the Bank's gold reserve. It went up when gold left the country and down when it came back, and 2% was reached for the first time in 1852. A central bank that has promised an exchange rate cannot also choose its interest rate, and holding on too long ends the way it did for [the Mexican peso, which lost half its value in 80 days after its band broke in December 1994](/articles/tequila-crisis-1994).

Britain left gold in September 1931, and in 1932 the rate went to 2% and stayed there until November 1951, apart from a few weeks at the outbreak of war in 1939. That is 19 of the 25 year-ends at 2%. The highest year-end is the 17% of 1979.

## Six Cuts in 148 Days Took Away 4.5 Percentage Points

The fall to 0.5% was fast. Bank Rate stood at 5% on 7 October 2008, three weeks after the bankruptcy of Lehman Brothers. The rate on every working day from 2007 to 2009:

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

**Between 8 October 2008 and 5 March 2009 the rate went from 5% to 0.5% in six cuts, a fall of 4.5 percentage points in 148 days.** The cut of 6 November 2008 was 1.5 percentage points on its own, the largest single step down since the 2 points of March 1981.

In percentage points this was not the fastest fall in the daily series. In 1977 the rate came down by 6.75 points over the same number of days, but from a level of 14.75%. The difference is in what was left afterwards. The cuts of 1977 took away 45.8% of the rate, the most of any such period before 2008, and those of 2008 and 2009 took away 88.9%.

Why did it stop at 0.5%? The minutes of the March 2009 meeting say that a further cut could squeeze the profits of banks and building societies, because the rates they paid on deposits could not go much lower while part of their lending followed Bank Rate down by contract. So the committee held the rate there, and at the same meeting it decided to buy £75 billion of assets with newly created central bank money. The rate then stayed at 0.5% for 2,709 days, until 4 August 2016.

## The Long Yield Stayed at Twice Its Own Low

A record in the overnight rate does not make a record further out. The government's long-term borrowing cost, which for most of this history is the yield on consols, bonds that pay interest forever and are never redeemed, tells what lenders expect over decades. Both rates as yearly averages, with the gap between them in the second tab:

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

**The long-term yield averaged 4.54% in 2009, twice its low of 2.26% in 1897, and in 210 of the 306 years before 2009 it had been lower.** Lenders to the government for decades did not price in that 0.5% would last.

That made the gap between the two rates the unusual number. The long yield was 4.14 percentage points above Bank Rate in 2010, the widest gap since 1712. In an average year from 1703 to 2008 the long yield was 0.37 points below Bank Rate.

Borrowers saw something similar. The yearly average of Bank Rate fell by 4.87 percentage points between 2007 and 2009, and mortgage rates in the same dataset fell by 2.08 points, to 3.71% from 5.79%. That was a record low for mortgages as well, below the 4.18% of 1950, but less than half of the cut reached a borrower with a mortgage.

## After Inflation, 19 Years Since 1900 Had Been Lower

A rate of 0.5% means little without the rise in prices over the same year. The rate after inflation, also called the real rate, is Bank Rate minus consumer price inflation. Per year from 1900 to 2016:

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

**Bank Rate after inflation was -1.5 percentage points in 2009, and in 19 of the 109 years from 1900 to 2008 it had been lower.** In 1917 the rate averaged 5.15% while prices rose 25.2%, which is 20.1 points below zero, and in 1975 a rate of 10.8% stood against inflation of 22.7%.

So the record of 2009 is a record of the rate before inflation only. A Bank Rate of 2% from 1940 to 1951 was 4.4 points below inflation on average, far cheaper money than anything after 2009. It was no record because the rate itself was four times as high.

What stands out after 2009 is how long it lasted in peacetime. The rate after inflation averaged -1.7 points from 2009 to 2016, with a low of -4.0 in 2011, against +4.4 from 1981 to 2008. A saver who had got used to those earlier decades lost about six points of yearly return after inflation.

## The Balance Sheet Went to 24.1% of GDP

With the rate at its floor, the Bank's other tool was the amount of money it created. Its purchases of government bonds, known as quantitative easing, show in the size of its balance sheet. The balance sheet as a share of GDP from 1701 to 2016:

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

**The balance sheet went to 24.1% of GDP in 2013 from 6.4% in 2008, which is 3.8 times as much and the highest of the series.** The earlier high was in 1732, at about 21%.

The purchases were aimed at the long yield of the previous section. The Bank's own study of the first £200 billion, bought between March 2009 and January 2010, puts the fall in gilt yields around the announcements at just under 100 basis points, or one percentage point. That estimate comes from the days around each announcement, and what the yield would have done without the purchases cannot be read from a chart. My reading is that the two tools were one policy, because the short rate could not go lower and the Bank went after the long one instead.

## Then and Now: In 2020 the Rate Went to 0.1%, and by 2023 It Was 5.25%

The record of 2009 was broken twice. The rate went to 0.25% on 4 August 2016, after the referendum on leaving the European Union, and to 0.1% on 19 March 2020, in the first weeks of the pandemic. Bank Rate and the 10-year gilt yield per month from 2009 to 2024:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1946-01-01", end_date="2024-12-31")

daily = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
daily = daily["United Kingdom"].dropna().astype(float)
daily.index = daily.index.astype(str)
month_end = daily.groupby(daily.index.str[:7]).last()

ten_year = economics.get_long_term_interest_rate(countries="United Kingdom", period="monthly")
ten_year = ten_year["United Kingdom"].dropna().astype(float)
ten_year.index = ten_year.index.astype(str)

chart = pd.DataFrame({"Bank Rate": month_end, "10-year gilt yield": ten_year}).loc["2009-01":"2024-12"]

# the rises from 16 December 2021 to 3 August 2023
steps = daily.diff().dropna()
steps = steps[steps != 0]
rises = steps.loc["2021-12-16":"2023-08-03"]
number_of_rises, total_rise = len(rises), rises.sum()

# the days with a rate below the old floor of 2%
calendar = pd.Series(daily.to_numpy(), index=pd.to_datetime(daily.index)).resample("D").ffill()
below_2_percent = calendar[calendar < 0.02]
first_day, last_day, days = below_2_percent.index[0], below_2_percent.index[-1], len(below_2_percent)
```
{% endcapture %}
{% include ft-chart.html id="lir-then-now" src="/assets/data/article-charts.json" label="Bank Rate at the end of each month and the monthly average 10-year gilt yield, January 2009 to December 2024" code=code_then_now mcp="Using the daily central bank policy rates of the Bank for International Settlements, on which days between 1 January 2016 and 31 December 2024 did the policy rate of the United Kingdom change, what was the lowest level and how long did it last?" %}

**Bank Rate stood at 0.1% for 637 days from 19 March 2020, and 14 rises from 16 December 2021 then took it to 5.25% on 3 August 2023.** That is 5.15 percentage points in 595 days, against the 4.5 points that came off in 148 days in 2008 and 2009.

In 2009 the committee had treated 0.5% as the floor. Eleven years later the rate went to a fifth of that, so the floor of 2009 was a judgement about banks at that moment, and a later committee judged differently.

The way back up followed the rise in consumer prices of 2021 and 2022, with a delay. From 8 January 2009 to 21 September 2022 the rate was below the old floor of 2% on every day, which is 5,005 days or 13.7 years. At the end of 2024 it stood at 4.75%, close to the 4.98% that the year-ends from 1694 to 2008 average.

The 10-year yield made the same round trip. Its monthly average went as low as 0.21% in July 2020 and was 4.43% in December 2024. Anyone who had bought long gilts at the low, on the idea that a rate near zero was the new normal, held a large loss by then.

For a rate at a record, the series to watch are therefore the ones around it: the long yield against the policy rate, the rate after inflation, and the size of the central bank's balance sheet. The 315 years before 2009 say that a policy rate well below 2% is rare. They cannot say that it will stay rare, because for most of that time the rate served the gold reserve or the exchange rate, and an inflation target is a different job.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1): Bank Rate at the end of the year and as a calendar year average, the consols or long-term government bond yield, mortgage rates, consumer price inflation and the Bank's balance sheet as a share of nominal GDP, 1694 to 2016. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1 January 1946 to 31 December 2024. The monthly long-term interest rate of the OECD, the 10-year government bond yield, January 2009 to December 2024. The dates of the changes can be checked against the Bank's own [official Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp){:target="_blank"}.

**How the series is built:** the yearly Bank Rate is the rate on the last day of the year. The dataset joins the Bank's discount rate, Minimum Lending Rate, the later dealing and repo rates and Bank Rate into one series. The daily series has one value per working day.

**What I did to it:** I extended the year-end series from 2017 to 2024 with the last daily quote of each year. Over the years the two sources share, 1946 to 2016, they give the same year-end rate in every year. The count per level uses the 316 year-ends from 1694 to 2009, with the upper edge of each band included. The gap is the long-term yield minus the calendar year average of Bank Rate, and the rate after inflation is that average minus the consumer price inflation of the same year. Falls over 148 days are measured on calendar days, with the rate of the last working day carried over weekends.

**Limits:** a year-end rate misses a level that was reached and left within a year, so the statement that the rate was never below 2% before 2009 rests on the Bank's official history as well. The rate after inflation uses the inflation that happened, not the inflation that was expected. Before 1914 consumer prices are reconstructions, which is why that chart starts in 1900. The usury laws, the gold standard dates and the decisions of March 2009 come from the historical record and the committee's minutes, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[Minutes of the Monetary Policy Committee Meeting held on 4 and 5 March 2009](https://www.bankofengland.co.uk/minutes/2009/monetary-policy-committee-march-2009){:target="_blank"}" (18 March 2009), with the reasons for stopping at 0.5%. Michael Joyce, Matthew Tong and Robert Woods, "[The United Kingdom's quantitative easing policy: design, operation and impact](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2011/the-uks-quantitative-easing-policy-design-operation-and-impact.pdf){:target="_blank"}" (Bank of England Quarterly Bulletin, 2011 Q3), on the first £200 billion of purchases. Paul Schmelzing, "[Eight centuries of global real interest rates, R-G, and the 'suprasecular' decline, 1311-2018](https://www.bankofengland.co.uk/working-paper/2020/eight-centuries-of-global-real-interest-rates-r-g-and-the-suprasecular-decline-1311-2018){:target="_blank"}" (Bank of England Staff Working Paper 845, 2020), on real rates over a much longer period.

{% include ft-charts-script.html %}
