---
title: "The Volcker Shock: 20% Interest Rates to Stop Inflation"
seo_title: "Volcker Shock: Interest Rates Above 20% in 1980 and 1981"
date: 2027-10-05 15:00:00 +0200
last_modified_at: 2027-10-05
permalink: /articles/volcker-shock-1979
excerpt: "On 22 July 1981 the federal funds rate was 22.36%. Consumer prices had risen 14.8% in the year to March 1980 and rose 2.5% in the year to July 1983. In between the United States had 22 months of recession and unemployment of 10.7%."
description: "The Volcker shock in data: US inflation of 14.8% in March 1980, a federal funds rate of 22.36% in July 1981, real rates of 9.5% and unemployment of 10.7% in 1982."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In October 1979 the Federal Reserve stopped setting the price of money and let it go where the market took it. The data shows how high that was, how long it lasted and what it cost in jobs."
key_points:
  - "Consumer prices in the United States rose 14.8% in the year to March 1980. The federal funds rate closed above 20% on 21 days, with a high of 22.36% on 22 July 1981."
  - "After inflation the funds rate stood at 9.5% in June 1981 and averaged 6.1% over 1981 and 1982, against -1.2% from 1975 to 1978."
  - "Inflation was 2.5% in July 1983, but unemployment had gone from 5.7% to 10.7%: 1.3 years of one point of extra unemployment for every point of inflation that went away."
cover:
  image: /assets/images/articles/volcker-shock-1979/cover.jpg
  alt: "Ronald Reagan and Paul Volcker sitting in armchairs on either side of the lit fireplace of the Oval Office, with advisers on the sofas in the foreground."
  credit: "President Ronald Reagan and Paul Volcker discussing monetary policy in the Oval Office, 14 December 1981, White House Photographic Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:President_Ronald_Reagan_Paul_Volcker_Meeting_to_Discuss_Monetary_Policy_with_Paul_Volker_in_Oval_Office_-_DPLA_-_e04117f4897610a724c267cdf855ce73.jpg"
  position: "50% 35%"
  creator: "White House Photographic Office"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 22 July 1981 banks in the United States paid each other 22.36% for money overnight, the highest federal funds rate in a daily series that starts in 1954. On 5 October 1979, the last trading day before the Federal Reserve changed the way it worked, the same rate had been 11.61%.

How did the United States get rid of an inflation of 14.8%? The Federal Reserve under Paul Volcker held the short-term rate far above inflation for three years and accepted two recessions for it. Consumer prices rose 14.8% in the year to March 1980 and 2.5% in the year to July 1983, and unemployment went from 5.7% to 10.7% in between. A central bank can always stop inflation if it is prepared to make money expensive enough, so the question that matters for policy is the price, and this episode is where that price was measured. I follow it from 1975 to 1986 with the daily policy rates of the Bank for International Settlements, the OECD's consumer prices, unemployment and output, and the Global Macro Database.

## Prices Rose 14.8% in the Year to March 1980

Inflation had been building for three years when Volcker became chairman in August 1979. Consumer prices were 4.9% higher than a year earlier in December 1976, 9.0% in December 1978 and 12.2% in September 1979. The twelve-month change of the consumer price index, with the yearly rate next to that of Germany and Japan in the second tab:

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

**In March 1980 consumer prices were 14.8% higher than a year earlier, the highest reading of the monthly series in these twelve years.** The rate was last above 10% in October 1981.

The second tab shows why oil alone doesn't explain it. All three countries paid the same price for a barrel after the revolution in Iran, and over the whole of 1980 prices rose 13.5% in the United States, 7.8% in Japan and 5.4% in Germany. In 1974, after the first oil shock, Japan had been the worst of the three with 23.2%. The usual account is that by 1980 Japan kept the oil bill from running on into wages and other prices, and the United States did not. The price series shows the result and not the reason.

## The Funds Rate Closed Above 20% on 21 Days

On the evening of Saturday 6 October 1979 Volcker [told a press conference](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"} that the Federal Reserve would stop managing the level of the federal funds rate from day to day. It would aim at the amount of reserves in the banking system, and with that at the growth of money. The federal funds rate is what banks pay each other for those reserves overnight. From then on it went where the market took it. The rate on each day from 1979 to 1982, with its monthly average next to inflation in the second tab:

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

The line shows a policy that started twice. The rate was 13.86% on 9 October 1979, the first trading day after the announcement, and 19.96% on 3 April 1980. Then the economy fell into a recession, helped along by the controls on consumer credit that the Carter administration [introduced in March 1980](https://www.richmondfed.org/publications/research/economic_review/1990/er760603){:target="_blank"}. The rate was down to 7.65% on 6 August, in a month in which prices were still 12.9% higher than a year earlier.

**The second attempt took the rate above 20% on 21 days between 11 December 1980 and 23 July 1981, with a high of 22.36% on 22 July 1981.** Over a whole month it never got that far: the highest monthly average is 19.1%, in July 1981. The other change is how much the rate moved. The standard deviation of its change from one day to the next was 0.21 percentage points in 1978 and 0.91 points in 1980. That was the cost of aiming at a quantity: anybody who borrowed short in those years did not know what money would cost next week.

## After Inflation, Money Cost 9.5%

A rate of 19% says little without the inflation next to it. The real rate here is the funds rate of a month minus the rise in consumer prices over the twelve months before, which is what a lender kept after inflation. That rate from 1975 to 1986, with the yield on 10-year government bonds and the mortgage rate in the second tab:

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

**In June 1981 the funds rate stood 9.5 percentage points above inflation, and over 1981 and 1982 the gap averaged 6.1 points, against -1.2 from 1975 to 1978.** Before October 1979 a bank could borrow overnight for less than prices were rising, and the real rate was below zero in seven months of 1979. It went back there in the summer of 1980, down to -5.0% in June, which is why I count the first attempt as a failed one.

The long rates show how little the Federal Reserve was believed. The yield on 10-year government bonds averaged 15.3% in September 1981, a year and a half after inflation had peaked, and a new 30-year mortgage cost 18.63% in the week of 9 October 1981. In December 1983 the bond still yielded 11.8% with inflation at 3.8%. Investors asked 8 points above current inflation to lend to the government for ten years, which I read as the price of a decade in which inflation had come back each time it was declared beaten. The data shows the gap, and the explanation is mine.

## Unemployment Reached 10.7%

What that did to the economy is the other half of the account. The National Bureau of Economic Research dates two recessions in these years, from January to July 1980 and from July 1981 to November 1982: 22 months of recession in three years. The unemployment rate per quarter from 1978 to 1986, with the growth and the level of real GDP in the other tabs:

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

**Unemployment averaged 10.7% in the fourth quarter of 1982, against 5.7% in the second quarter of 1979, and it was 1987 before it was back at 6%.** Output stood still for three years: real GDP in the fourth quarter of 1982 was 0.2% below its level of the fourth quarter of 1979, after a fall of 2.5% from the third quarter of 1981.

Economists put the two sides in one number, the sacrifice ratio, which sets what was lost against each point of inflation that went away. My version uses unemployment. From 1980 to 1985 the yearly unemployment rate was above its 5.9% of 1979 in every year, by 13.7 points when the six years are added up. Inflation fell 10.3 points between 1980 and 1983. That is 1.3 years of one point of extra unemployment for every point of inflation. The number depends on the year I compare with, and it leaves out what was lost abroad. In August 1982 Mexico [told its creditors](https://www.federalreservehistory.org/essays/latin-american-debt-crisis){:target="_blank"} that it could no longer service a debt of $80 billion, and dollar debt met rising US rates again in [Mexico's peso crisis of 1994](/articles/tequila-crisis-1994).

## The Misery Index Fell From 20.7% to 8.9%

The Federal Reserve let go in the summer of 1982. The funds rate was 14.58% on 30 June and 8.75% on 20 August, with inflation at 6.4% in July and on its way to 3.8% in December. Whether the trade had been worth it can be read from the misery index, the unemployment rate of a year plus its inflation rate. Both parts from 1970 to 1990, with the index in the second tab:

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

**The misery index was 20.7% in 1980 and 8.9% in 1986, the lowest since 1972.** The first three years only swapped one kind of misery for the other. Between 1980 and 1983 the inflation part fell by 10.3 points and the unemployment part rose by 2.4, from 7.2% to 9.6%.

The gain came afterwards, when unemployment fell and inflation did not come back: the monthly rate averaged 3.2% from 1983 to 1986, against 7.3% from 1975 to 1978. It did not come back with easy money. The real funds rate averaged 5.3% from 1983 to 1986, not far below the 6.1% of the two hardest years. So the shock lasted longer than the days above 20% suggest, because money stayed expensive for years after inflation was gone.

## Then and Now: In 2022 Inflation Fell Without a Recession

Four decades later the United States had its highest inflation since Volcker's time, and it went away at a fraction of the cost. Inflation, the Federal Reserve's policy rate and unemployment from 2021 to 2024, with both episodes from the month in which inflation peaked in the other tabs:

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
```
{% endcapture %}
{% include ft-chart.html id="vk-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation, the Federal Reserve's policy rate and the unemployment rate of the United States from 2021 to 2024, and inflation and the real policy rate around the peaks of March 1980 and June 2022" code=code_then_now mcp="What were the change on a year earlier of the OECD monthly consumer price index of the United States, the monthly average of its daily BIS central bank policy rate and its monthly unemployment rate in each month from January 2021 to December 2024, in which month was inflation highest, and does the NBER recession indicator mark any of those months as a recession?" %}

**Consumer prices rose 9.1% in the year to June 2022 and 2.9% in the year to December 2024, and the unemployment rate never went above 4.2%.** The National Bureau of Economic Research dates no recession in those years.

Thirty months after its peak, inflation had fallen by 6.2 points, against 9.7 points over the same stretch after March 1980. Unemployment rose 0.8 points from its low of 3.4% in April 2023, where it had risen 5 points in Volcker's years.

The third tab shows that money never got as expensive. The Federal Reserve raised its target range from 0% to 0.25% in early March 2022 to 5.25% to 5.5% in July 2023, and the real policy rate reached 2.8% in August 2024, against the 9.5% of June 1981. It only turned positive in May 2023, eleven months after the peak, when inflation was already down to 4.0%. So the first five points went away while money still cost less than nothing after inflation. My reading is that part of the rise came from supply chains and energy and went away with them, and that the second episode was cheap because the first was expensive: after 1982 people expected the Federal Reserve to bring inflation back down. The data fits that reading and cannot prove it.

For the next inflation I would therefore watch three series from this article. The real policy rate shows whether money is tight at all, and it was below zero in most of 1979 and in all of 2022. The gap between the 10-year yield and current inflation shows whether lenders believe the central bank, and a gap that widens while inflation falls is the pattern of 1981. The third is unemployment against its low of the year before, which is where the cost shows up: 0.8 points in one episode and 5 points in the other.


### Data and method

**Source:** the central bank policy rates of the Bank for International Settlements, daily, 1979 to 1982 and 2021 to 2024; the OECD's monthly consumer price index, long-term interest rate, unemployment rate and quarterly real GDP, 1975 to 1986 and 2021 to 2024; yearly inflation, unemployment and the misery index from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1970 to 1990; Freddie Mac's weekly 30-year mortgage rate; and the recession months of the National Bureau of Economic Research.

**How the series is built:** for 1979 to 1982 the policy rate is the effective federal funds rate, the average rate of a day's overnight loans between banks. For 2021 to 2024 it is the middle of the Federal Reserve's target range. Monthly inflation is the change of the index on the same month a year earlier. Unemployment per quarter is the average of the seasonally adjusted monthly rate. GDP growth is the change on the previous quarter, not at an annual rate.

**What I did to it:** I averaged the daily rate per month, subtracted the twelve-month inflation rate to get the real rate, averaged the weekly mortgage rate per month and built the GDP level from the quarterly growth rates with the fourth quarter of 1979 at 100. The sacrifice ratio is the sum of the yearly unemployment rate above its level of 1979 over 1980 to 1985, divided by the fall in yearly inflation between 1980 and 1983. For the comparison with 2022 each line runs from 12 months before the month with the highest inflation to 30 months after.

**Limits:** the real rate looks back at inflation that has already happened, where a lender cares about the inflation still to come. The sacrifice ratio moves with the base year and the end year, and the usual version in the literature measures lost output against trend inflation. The quarterly unemployment rate peaks at 10.7%, the official monthly rate at 10.8% in the same quarter. What was announced on 6 October 1979, the credit controls and Mexico's message to its creditors come from the sources linked in the text and are not in the datasets. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Marvin Goodfriend and Robert King, "[The incredible Volcker disinflation](https://ideas.repec.org/a/eee/moneco/v52y2005i5p981-1015.html){:target="_blank"}" (Journal of Monetary Economics, 2005), on why the cost came from a Federal Reserve that was not believed. David Lindsey, Athanasios Orphanides and Robert Rasche, "[The Reform of October 1979: How It Happened and Why](https://www.federalreserve.gov/pubs/feds/2005/200502/200502abs.html){:target="_blank"}" (Federal Reserve Board, 2005), the account of the decision from the Federal Reserve's own records. Laurence Ball, "[What Determines the Sacrifice Ratio?](https://ideas.repec.org/p/nbr/nberwo/4306.html){:target="_blank"}" (NBER Working Paper 4306, 1993), which compares the cost of disinflations across countries.

{% include ft-charts-script.html %}
