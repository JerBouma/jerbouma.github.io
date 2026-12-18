---
title: "The Volcker Shock: 20% Interest Rates to Stop Inflation"
seo_title: "Volcker Shock: Interest Rates Above 20% in 1980 and 1981"
date: 2028-07-18 15:00:00 +0200
last_modified_at: 2028-07-18
permalink: /articles/volcker-shock-1979
excerpt: "In October 1979 the Federal Reserve let interest rates go wherever the market took them, and they went above 20% before the inflation of the 1970s was beaten."
description: "The Volcker shock in data: US inflation of 14.8% in March 1980, a federal funds rate of 22.36% in July 1981, real rates of 9.5% and unemployment of 10.7% in 1982."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1979 prices in the United States had been rising faster for over a decade, and a new chairman of the Federal Reserve set out to stop them. This is how he went about it, and who paid for it."
cover:
  image: /assets/images/articles/volcker-shock-1979/cover.jpg
  alt: "Ronald Reagan and Paul Volcker sitting in armchairs on either side of the lit fireplace of the Oval Office, with advisers on the sofas in the foreground."
  credit: "President Ronald Reagan and Paul Volcker discussing monetary policy in the Oval Office, 14 December 1981, White House Photographic Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:President_Ronald_Reagan_Paul_Volcker_Meeting_to_Discuss_Monetary_Policy_with_Paul_Volker_in_Oval_Office_-_DPLA_-_e04117f4897610a724c267cdf855ce73.jpg"
  position: "50% 35%"
  creator: "White House Photographic Office"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1979 Americans queued for gasoline again. The revolution in Iran had taken a large part of the world's oil off the market, and prices in the shops had been rising faster almost every year for over a decade. In August President Jimmy Carter appointed Paul Volcker, the president of the Federal Reserve Bank of New York, to lead the central bank, in large part because of his views on inflation.[^recession]

How do you stop an inflation that everybody has come to expect? A central bank can always do it if it is prepared to make money expensive enough, so the real question is how expensive and for how long, and who pays for it. This is the story of the years in which the United States found out. I follow it from 1975 to 1986 with the daily policy rates of the Bank for International Settlements, the OECD's consumer prices, unemployment and output, and the Global Macro Database.

## Inflation Had Become a Habit

Prices had started to rise faster in the late 1960s, and since then the Federal Reserve had switched back and forth between fighting inflation and fighting unemployment, letting go each time jobs were lost. Then oil came back. The revolution in Iran tripled the price of a barrel, a few years after the first oil crisis of 1973 had quadrupled it.[^greatinf] By the time Volcker took office, prices were already rising at more than a tenth a year, and they kept speeding up:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1995-12-31")

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
monthly = index["United States"].pct_change(12).loc["1975-01":"1986-12"]

highest = monthly.idxmax(), monthly.max()

# the yearly rate next to that of Germany and Japan
yearly = economics.get_inflation_rate(countries=["United States", "Germany", "Japan"], period="yearly")
yearly.index = yearly.index.astype(str)
yearly = yearly.loc["1970":"1986"]
```
{% endcapture %}
{% include ft-chart.html id="vk-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, monthly from 1975 to 1986, and the yearly rate of the United States, Germany and Japan from 1970 to 1986" code=code_inflation mcp="What was the change on a year earlier of the OECD monthly consumer price index of the United States in each month from January 1975 to December 1986, in which month was it highest, and what was the yearly inflation rate of the United States, Germany and Japan from 1970 to 1986?" %}

**In the spring of 1980 consumer prices were almost 15% higher than a year before.**

Oil alone doesn't explain it. Germany and Japan paid the same price for a barrel, and their prices rose far less. Japan had been the worst of the three after the first oil shock, but this time it kept the oil bill from running on into wages and other prices, and the United States did not. That is the usual account, and the price series can only show the result and not the reason. In America, after more than ten years of it, people had come to expect inflation and planned around it, in their wages, their prices and their loans.

## A Saturday Evening Changed the Rules

On a Saturday evening in October 1979, the weekend before Columbus Day, Volcker called a rare press conference. The Federal Reserve had held an unscheduled meeting that day and would no longer set the federal funds rate, the rate at which banks lend each other money overnight. It would aim at the amount of reserves in the banking system instead, and with that at the growth of money, and let the rate go wherever the market took it.[^fedhist] The rate on each day of the next three years:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1995-12-31")

# the effective federal funds rate on each day
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
funds = policy_rates["United States"].dropna()

days_above_20 = funds[funds > 0.20]
highest = funds.idxmax(), funds.max()

# how much the rate moved from one day to the next, per year
daily_moves = funds.diff().groupby(funds.index.str[:4]).std().loc["1978":"1983"]

# the monthly average next to the twelve-month change of consumer prices
index = economics.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United States"].pct_change(12)
funds_monthly = funds.groupby(funds.index.str[:7]).mean()
against_inflation = pd.DataFrame({"Federal funds rate": funds_monthly, "Inflation": inflation}).loc["1975-01":"1986-12"]

funds = funds.loc["1979-01-02":"1982-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="vk-rate" src="/assets/data/article-charts.json" label="Effective federal funds rate, daily from 1979 to 1982, and its monthly average next to consumer price inflation from 1975 to 1986" code=code_rate mcp="What was the central bank policy rate of the United States in the daily BIS data from 2 January 1979 to 31 December 1982, on which day was it highest and on how many days was it above 20 percent, and what was its monthly average next to the change on a year earlier of the OECD monthly consumer price index of the United States from January 1975 to December 1986?" %}

**The policy started twice, and only the second attempt held.**

The first attempt ran into politics. In March 1980 the Carter administration added controls on consumer credit, which made banks lend less and pushed the economy into a short, sharp recession.[^controls] The rate fell back by more than half that summer, while prices were still rising almost as fast as before. Later that year the Federal Reserve tightened again, and from the end of 1980 to the summer of 1981 the rate went above 20%, with its highest day in July 1981 at just over 22%. It also jumped around from one day to the next far more than it used to, so anybody who borrowed short in those years did not know what money would cost the next week.

## Lenders Did Not Believe It Yet

A rate of 20% says little without the inflation next to it. What a lender keeps after inflation is called the real rate, and here it is the funds rate of a month minus the rise in prices over the twelve months before. In the years before Volcker that real rate had mostly been below zero, so borrowing money was in effect cheaper than free. Within two years that had turned around completely:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1995-12-31")

policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
funds = policy_rates["United States"].dropna()
funds_monthly = funds.groupby(funds.index.str[:7]).mean()

index = economics.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United States"].pct_change(12)

# the monthly average funds rate minus the rise in prices over the twelve months before
real_rate = (funds_monthly - inflation).loc["1975-01":"1986-12"]

average_1975_1978 = real_rate.loc["1975-01":"1978-12"].mean()
average_1981_1982 = real_rate.loc["1981-01":"1982-12"].mean()
average_1983_1986 = real_rate.loc["1983-01":"1986-12"].mean()

# the yield on 10-year government bonds and the weekly rate on new 30-year mortgages
bond_yield = economics.get_long_term_interest_rate(countries="United States", period="monthly")
bond_yield.index = bond_yield.index.astype(str)
bond_yield = bond_yield.loc["1975-01":"1986-12"]

mortgage_rate = economics.get_mortgage_rate_30_year()
mortgage_rate.index = mortgage_rate.index.astype(str)
mortgage_monthly = mortgage_rate.groupby(mortgage_rate.index.str[:7]).mean().loc["1975-01":"1986-12"]
```
{% endcapture %}
{% include ft-chart.html id="vk-real" src="/assets/data/article-charts.json" label="Federal funds rate minus consumer price inflation, monthly from 1975 to 1986, and the 10-year government bond yield and 30-year mortgage rate" code=code_real mcp="What was the monthly average of the daily BIS central bank policy rate of the United States minus the change on a year earlier of the OECD monthly consumer price index in each month from January 1975 to December 1986, in which month was that real rate highest, and what were the monthly long-term interest rate and the 30-year mortgage rate of the United States over the same period?" %}

**By the summer of 1981 money cost more than 9 points above the rise in prices.**

Households felt it in the rates they paid. In the autumn of 1981, a year and a half after inflation had peaked, a new 30-year mortgage cost more than 18% and the government paid about 15% to borrow for ten years. Many people wrote to Volcker that they had saved for years to buy a home and now could not.[^fedhist] Lenders still asked that much because they did not yet believe that this time the Federal Reserve would hold on. The data shows how high the long rates stayed, and that explanation is mine.

## Factories, Farms and Car Dealers Paid the Bill

What that did to the economy is the other half of the story. The National Bureau of Economic Research dates two recessions in these years, a short one in 1980 and a long one from the summer of 1981 to late 1982, and output stood still for three years. Unemployment per quarter:

{% capture code_cost %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1995-12-31")

# the quarterly average of the unemployment rate
unemployment = economics.get_unemployment_rate(countries="United States", period="quarterly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1978Q1":"1986Q4"]

# real GDP: the change on the previous quarter, and its level with 1979Q4 at 100
growth = economics.get_gross_domestic_product_growth(countries="United States")
growth.index = growth.index.astype(str)
growth = growth.loc["1978Q1":"1986Q4"]
level = (1 + growth).cumprod()
level = level / level.loc["1979Q4"] * 100

# 1 in the months the NBER dates as a recession
recession = economics.get_recession_indicator()
recession.index = recession.index.astype(str).str[:7]
recession_months = recession.loc["1980-01":"1982-12"].sum()

# years of extra unemployment per point of inflation that went away
yearly_unemployment = economics.get_unemployment_rate(countries="United States", period="yearly")
yearly_unemployment.index = yearly_unemployment.index.astype(str)
yearly_inflation = economics.get_inflation_rate(countries="United States", period="yearly")
yearly_inflation.index = yearly_inflation.index.astype(str)

extra_unemployment = (yearly_unemployment.loc["1980":"1985"] - yearly_unemployment.loc["1979"]).sum()
fall_in_inflation = yearly_inflation.loc["1980"] - yearly_inflation.loc["1983"]
sacrifice_ratio = extra_unemployment / fall_in_inflation
```
{% endcapture %}
{% include ft-chart.html id="vk-cost" src="/assets/data/article-charts.json" label="Unemployment rate of the United States per quarter from 1978 to 1986, and the quarterly growth and level of real GDP" code=code_cost mcp="What was the quarterly unemployment rate of the United States from the first quarter of 1978 to the fourth quarter of 1986 and in which quarter was it highest, what was the quarterly growth of real GDP of the United States over the same period, and which months between January 1980 and December 1982 does the NBER recession indicator mark as a recession?" %}

**At the end of 1982 more than one in ten Americans who wanted a job did not have one.**

The pain fell hardest on everyone who borrowed to work: builders, car makers, farmers and the dealers who sold on credit. Car dealers sent the Federal Reserve coffins with the keys of cars they could not sell, farmers protested at its headquarters in Washington, and in Congress one member threatened to start impeachment proceedings against Volcker.[^fedhist] Economists put the two sides of the trade in one number, the sacrifice ratio: how much extra unemployment it took to bring inflation down by a point. In my version it is about a year and a third of one point of extra unemployment for every point of inflation that went away, and that leaves out what was lost abroad. Mexico had borrowed heavily in dollars, and in August 1982 it told its lenders that it could no longer keep up the payments on its debt.[^mexico] Dollar debt and rising American rates met again in [Mexico's peso crisis of 1994](/articles/tequila-crisis-1994).

## The Fed Let Go in the Summer of 1982

In July 1982 the figures showed that the recession had reached its low, and Volcker told Congress that the Federal Reserve was backing off its targets.[^fedhist] Within weeks the funds rate was below 9%, and inflation was on its way to about 4% by the end of the year. Whether the trade had been worth it can be read from the misery index, which simply adds the unemployment rate of a year to its inflation rate:

{% capture code_misery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1995-12-31")

unemployment = economics.get_unemployment_rate(countries="United States", period="yearly")
unemployment.index = unemployment.index.astype(str)

inflation = economics.get_inflation_rate(countries="United States", period="yearly")
inflation.index = inflation.index.astype(str)

# the unemployment rate plus the inflation rate
misery_index = economics.get_misery_index(countries="United States")
misery_index.index = misery_index.index.astype(str)

parts = pd.DataFrame(
    {
        "Unemployment rate": unemployment["United States"],
        "Inflation": inflation["United States"],
        "Misery index": misery_index["United States"],
    }
).loc["1970":"1990"]
```
{% endcapture %}
{% include ft-chart.html id="vk-misery" src="/assets/data/article-charts.json" label="Misery index of the United States from 1970 to 1990 and its two parts, the unemployment rate and consumer price inflation" code=code_misery mcp="What were the misery index, the yearly unemployment rate and the yearly inflation rate of the United States in each year from 1970 to 1990, and in which year was the misery index highest?" %}

**The trade only paid off once unemployment came down and inflation stayed low.**

Between 1980 and 1983 inflation fell a long way, but part of that gain went to the people who lost their jobs. The reward came in the years that followed, when unemployment fell and inflation did not come back. By 1986 the index was less than half what it had been in 1980. It did not come back with easy money either: after 1983 the funds rate stayed well above inflation for years. So the shock lasted longer than the months above 20% suggest, because money stayed expensive long after inflation was gone.

## Then and Now: In 2022 Inflation Fell Without a Recession

Four decades later the United States had its highest inflation since Volcker's time. The economy had reopened after the pandemic, supply chains were tangled and the war in Ukraine drove up the price of energy. This time it went away at a fraction of the cost:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics


def monthly_series(start_date, end_date):
    economics = Economics(start_date=start_date, end_date=end_date)

    index = economics.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True)
    index.index = index.index.astype(str)
    inflation = index["United States"].pct_change(12)

    policy_rates = economics.get_central_bank_policy_rate(period="daily")
    policy_rates.index = policy_rates.index.astype(str)
    policy_rate = policy_rates["United States"].dropna()
    policy_rate = policy_rate.groupby(policy_rate.index.str[:7]).mean()

    return economics, pd.DataFrame({"Inflation": inflation, "Policy rate": policy_rate, "Real policy rate": policy_rate - inflation})


earlier, series_1980 = monthly_series("1965-01-01", "1995-12-31")
later, series_2022 = monthly_series("2015-01-01", "2024-12-31")
longest, series_long = monthly_series("1965-01-01", "2025-12-31")

unemployment = later.get_unemployment_rate(countries="United States", period="monthly")
unemployment.index = unemployment.index.astype(str)
series_2022["Unemployment rate"] = unemployment["United States"]
window = series_2022.loc["2021-01":"2024-12"]

# 1 in the months the NBER dates as a recession
recession = later.get_recession_indicator()
recession.index = recession.index.astype(str).str[:7]
recession_months = recession.loc["2021-01":"2024-12"].sum()


def around(series, peak, before=12, after=30):
    months = list(series.index)
    position = months.index(peak)
    path = series.iloc[position - before : position + after + 1]
    return pd.Series(path.to_numpy(), index=range(-before, after + 1))


# inflation and the real policy rate from 12 months before the peak of inflation to 30 months after
inflation_paths = pd.DataFrame({"1980": around(series_1980["Inflation"], "1980-03"), "2022": around(series_2022["Inflation"], "2022-06")})
real_rate_paths = pd.DataFrame({"1980": around(series_1980["Real policy rate"], "1980-03"), "2022": around(series_2022["Real policy rate"], "2022-06")})

# inflation and the policy rate from 1979 to December 2025
since_1979 = series_long[["Inflation", "Policy rate"]].loc["1979-01":"2025-12"]
december_2025 = since_1979.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="vk-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation, the Federal Reserve's policy rate and the unemployment rate of the United States from 2021 to 2024, inflation and the real policy rate around the peaks of March 1980 and June 2022, and inflation and the policy rate from 1979 to 2025" code=code_then_now mcp="What were the change on a year earlier of the OECD monthly consumer price index of the United States, the monthly average of its daily BIS central bank policy rate and its monthly unemployment rate in each month from January 2021 to December 2024, in which month was inflation highest, does the NBER recession indicator mark any of those months as a recession, and what were that inflation rate and the monthly average policy rate in each month from January 1979 to December 2025?" %}

**Prices rose about 9% in the year to June 2022, and unemployment never went much above 4%.**

The National Bureau of Economic Research dates no recession in those years, and money never got as expensive as it did under Volcker. After inflation the policy rate only turned positive in the spring of 2023, when most of the rise in prices had already gone. My reading is that part of the rise came from supply chains and energy and went away with them, and that the second episode was cheap because the first one was expensive: after 1982 people expected the Federal Reserve to bring inflation back down, so workers and shops did not have to plan around it. The data fits that reading and cannot prove it.

The rate never came close to the levels of 1981 again, and from the mid-1980s it stayed below 10%. In December 2025 the policy rate was 3.7%, and prices were 2.7% higher than a year earlier, the same as their average yearly rise from 1983 to 2019.

For the next inflation I would watch two things from this story. The first is the policy rate after inflation, which shows whether money is tight at all. The second is the gap between the 10-year yield and current inflation, which shows whether lenders believe the central bank. A gap that widens while inflation falls is what 1981 looked like.

[^recession]: [Federal Reserve History, "Recession of 1981-82"](https://www.federalreservehistory.org/essays/recession-of-1981-82){:target="_blank"}
[^greatinf]: [Federal Reserve History, "The Great Inflation"](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}
[^fedhist]: [Federal Reserve History, "Volcker's Announcement of Anti-Inflation Measures"](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}
[^controls]: [Stacey Schreft, "Credit Controls: 1980", Federal Reserve Bank of Richmond Economic Review, 1990](https://www.richmondfed.org/publications/research/economic_review/1990/er760603){:target="_blank"}
[^mexico]: [Federal Reserve History, "Latin American Debt Crisis of the 1980s"](https://www.federalreservehistory.org/essays/latin-american-debt-crisis){:target="_blank"}

### Data and method

**Source:** the central bank policy rates of the Bank for International Settlements, daily, 1979 to 1982 and 2021 to 2024, and up to December 2025 for the last tab of the last chart; the OECD's monthly consumer price index, long-term interest rate, unemployment rate and quarterly real GDP, 1975 to 1986 and 2021 to 2024 (consumer prices up to December 2025 for the last tab); yearly inflation, unemployment and the misery index from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1970 to 1990; Freddie Mac's weekly 30-year mortgage rate; and the recession months of the National Bureau of Economic Research.

**How the series is built:** for 1979 to 1982 the policy rate is the effective federal funds rate, the average rate of a day's overnight loans between banks. For 2021 to 2024 it is the middle of the Federal Reserve's target range, and in the 1979 to 2025 tab the series switches from the effective rate to the target in 1986. Monthly inflation is the change of the index on the same month a year earlier. Unemployment per quarter is the average of the seasonally adjusted monthly rate. GDP growth is the change on the previous quarter, not at an annual rate.

**What I did to it:** I averaged the daily rate per month, subtracted the twelve-month inflation rate to get the real rate, averaged the weekly mortgage rate per month and built the GDP level from the quarterly growth rates with the fourth quarter of 1979 at 100. The sacrifice ratio is the sum of the yearly unemployment rate above its level of 1979 over 1980 to 1985, divided by the fall in yearly inflation between 1980 and 1983. For the comparison with 2022 each line runs from 12 months before the month with the highest inflation to 30 months after.

**Limits:** the real rate looks back at inflation that has already happened, where a lender cares about the inflation still to come. The sacrifice ratio moves with the base year and the end year, and the usual version in the literature measures lost output against trend inflation. The quarterly unemployment rate peaks at 10.7%, the official monthly rate at 10.8% in the same quarter. My sacrifice ratio comes to 1.3 years of one point of extra unemployment per point of inflation. What was announced on 6 October 1979, the credit controls and Mexico's message to its creditors come from the sources in the notes and are not in the datasets. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Marvin Goodfriend and Robert King, "[The incredible Volcker disinflation](https://ideas.repec.org/a/eee/moneco/v52y2005i5p981-1015.html){:target="_blank"}" (Journal of Monetary Economics, 2005), on why the cost came from a Federal Reserve that was not believed. David Lindsey, Athanasios Orphanides and Robert Rasche, "[The Reform of October 1979: How It Happened and Why](https://www.federalreserve.gov/pubs/feds/2005/200502/200502abs.html){:target="_blank"}" (Federal Reserve Board, 2005), the account of the decision from the Federal Reserve's own records. Laurence Ball, "[What Determines the Sacrifice Ratio?](https://ideas.repec.org/p/nbr/nberwo/4306.html){:target="_blank"}" (NBER Working Paper 4306, 1993), which compares the cost of disinflations across countries.

{% include ft-charts-script.html %}
