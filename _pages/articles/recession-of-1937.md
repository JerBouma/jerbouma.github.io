---
title: "What Caused the Recession of 1937?"
date: 2030-09-10 15:00:00 +0200
last_modified_at: 2030-09-10
permalink: /articles/recession-of-1937
excerpt: "Between May 1937 and May 1938 the industrial production of the United States fell 32.5%, more than in any twelve months of 1929 to 1933. Money growth had stopped and the federal deficit had gone to 0.1% of GDP from 5.1%, with unemployment at 14.3%."
description: "The recession of 1937 and its cause: US industrial production fell 32.5% in a year and shares 54.5% after money growth stopped and the budget deficit was closed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Four years into the recovery from the Great Depression, the central bank, the Treasury and the budget all tightened within a year. The downturn that followed was short and one of the steepest on record."
key_points:
  - "Industrial production of the United States fell 32.5% between May 1937 and May 1938, and the S&P 500 fell 54.5% between 10 March 1937 and 31 March 1938."
  - "The money supply grew 4.8% in 1937 and shrank 0.1% in 1938, after 11.8% a year from 1934 to 1936. The federal deficit went to 0.1% of GDP in 1938 from 5.1% in 1936, while unemployment was 14.3%."
  - "Policy was reversed in 1938 and industrial production passed its level of May 1937 in October 1939. Unemployment took until 1941 to fall below the 14.3% of 1937, and the S&P 500 until 5 February 1946 to pass its high."
cover:
  image: /assets/images/articles/recession-of-1937/cover.jpg
  alt: "Black-and-white photograph of five men in suits at a large polished table with notepads, below framed line charts of banking and industrial production on the wall."
  credit: "The Board of Governors of the Federal Reserve System meets on the fall in share prices, 19 October 1937, Harris & Ewing, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Discuss_stock_market_situation._Washington,_D.C.,_Oct._19._The_Board_of_governors_of_the_Federal_Reserve_System_met_today_to_discuss_the_current_slump_in_the_stock_market._The_board,_with_LCCN2016872460.jpg"
  position: "50% 40%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between May 1937 and May 1938 the industrial production of the United States fell 32.5%. No twelve months of the Great Depression itself had seen a fall that large. The worst of 1929 to 1933 was 31.2%, in the year to July 1932.

What caused the recession of 1937? The best-supported answer is that policy was tightened on three sides within a year, while the recovery was far from complete. The Federal Reserve doubled the reserves that banks had to hold, the Treasury kept incoming gold out of the money supply, and the federal deficit went to 0.1% of GDP in 1938 from 5.1% in 1936. Unemployment was 14.3% when this happened. The episode is the standard reference for what can go wrong when support is withdrawn because prices are rising while output and jobs have not recovered yet. I follow it through the Federal Reserve's monthly index of industrial production, the daily closes of the S&P 500, Robert Shiller's monthly data on earnings and consumer prices, and the yearly figures of the Global Macro Database, from 1929 to 1942.

## Industrial Production Fell 32.5% in Twelve Months

The recovery before it had been fast. Industrial production, the Federal Reserve's index of what factories, mines and utilities produce, more than doubled between March 1933 and May 1937 and stood 5.4% above its highest month of 1929. Real GDP grew 9.4% a year between 1933 and 1937. The monthly index around the downturn, with yearly real GDP in the second tab:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

production = economics.get_industrial_production_index()
production.index = production.index.astype(str).str[:7]
production = production["United States"].astype(float)

# monthly industrial production with May 1937 at 100
indexed = (production / production.loc["1937-05"] * 100).loc["1933-01":"1941-12"]
fall = production.loc["1938-05"] / production.loc["1937-05"] - 1
autumn = production.loc["1937-12"] / production.loc["1937-08"] - 1
back = production[(production.index > "1938-05") & (production > production.loc["1937-05"])].index[0]

# the largest fall over twelve months in each downturn of the series
twelve_months = production.pct_change(12)
largest_falls = twelve_months.sort_values().head(15)

# yearly real GDP, in total and per person, with 1929 at 100
real_gdp = economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)
per_person = economics.get_real_gross_domestic_product_per_capita(countries=["United States"])
per_person.index = per_person.index.astype(str)

real_gdp = real_gdp["United States"].astype(float)
per_person = per_person["United States"].astype(float)
change = real_gdp.pct_change().loc["1934":"1941"]
real_gdp = (real_gdp / real_gdp.loc["1929"] * 100).loc["1929":"1941"]
per_person = (per_person / per_person.loc["1929"] * 100).loc["1929":"1941"]
```
{% endcapture %}
{% include ft-chart.html id="r37-output" src="/assets/data/article-charts.json" label="Industrial production of the United States, monthly, 1933 to 1941, with May 1937 at 100, and real GDP in total and per person, 1929 to 1941, with 1929 at 100" code=code_output mcp="What was the Federal Reserve's industrial production index of the United States in each month from January 1937 to December 1939, and by how much did it fall between May 1937 and May 1938?" %}

**Industrial production fell 32.5% between May 1937 and May 1938, and most of that came in four months.** Between August and December 1937 the index lost 26.4%. In the whole series from 1919 to 2024 only one fall over twelve months is larger, the 33.7% to February 1946, when war production was wound down.

The fall was as short as it was steep. The index turned in June 1938, was 24.8% above its low by December and passed its level of May 1937 in October 1939.

Measured over the whole economy the recession looks milder. Real GDP fell 3.3% in 1938 and was above its level of 1937 again in 1939. Part of that is the calendar, because a fall from the middle of one year to the middle of the next is spread over two yearly averages. The rest is that farming, services and government swing less than factories.

## Share Prices Fell 54.5% in a Year

Shares turned before output did. The S&P 500 closed at 18.67 on 10 March 1937, which was 96.3% above its first close of 1935 and its highest close since October 1930. The daily closes from 1935 to 1940, with company earnings and dividends in the second tab:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="1950-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)

# five closes that jump 6% to 10% and are back the next day: errors in the series
sp500 = sp500.drop(["1931-01-07", "1935-04-16", "1935-05-16", "1935-08-16", "1938-10-10"])

index = sp500.loc["1935-01-02":"1940-12-31"]
rise = sp500.loc["1937-03-10"] / sp500.loc["1935-01-02"] - 1
fall = sp500.loc["1938-03-31"] / sp500.loc["1937-03-10"] - 1
largest_daily_falls = sp500.pct_change().loc["1937-01-01":"1938-12-31"].sort_values().head(5)
next_higher_close = sp500[(sp500.index > "1937-03-10") & (sp500 > sp500.loc["1937-03-10"])].index[0]

# earnings and dividends per share over the previous twelve months
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
profits = shiller.loc["1935-01":"1940-12", ["Earnings", "Dividend"]].astype(float)
earnings_fall = profits["Earnings"].loc["1938-09"] / profits["Earnings"].loc["1937-09"] - 1
dividend_fall = profits["Dividend"].loc["1938-12"] / profits["Dividend"].loc["1937-06"] - 1
```
{% endcapture %}
{% include ft-chart.html id="r37-shares" src="/assets/data/article-charts.json" label="S&P 500, daily closes, 1935 to 1940, and the earnings and dividends per share of the S&P Composite over the previous twelve months" code=code_shares mcp="What were the daily closes of the S&P 500 (^GSPC) from 1 January 1937 to 31 December 1938, on which days were the highest and the lowest close, and how large was the fall between them?" %}

**The S&P 500 fell 54.5% between 10 March 1937 and 31 March 1938, to a close of 8.50.** The largest fall on one day was 9.1% on 18 October 1937. The photograph above this article was taken a day later, when the Board of Governors of the Federal Reserve met to discuss the market.

The earnings tab shows that profits fell about as much as prices. Earnings per share over the previous twelve months went to $0.62 in September 1938 from $1.22 a year earlier, which is 49.2% less, and dividends were cut by 39.3%. Shares were valued roughly as before, on half the earnings.

Output was back within 17 months of its low, but shares were not. The index ended 1940 at 10.58, 43.3% below the close of March 1937, and the first close above 18.67 came on 5 February 1946.

## Unemployment Went Back to 19%

The recession started from a labour market that had not healed. The unemployment rate had come down from 24.9% in 1933 to 14.3% in 1937, which was its lowest yearly average since 1930 and more than four times the 3.2% of 1929. The yearly unemployment rate from 1929 to 1942:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly", gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"].astype(float).loc["1929":"1942"]

rise = unemployment.loc["1938"] - unemployment.loc["1937"]
first_below_1937 = unemployment[(unemployment.index > "1937") & (unemployment < unemployment.loc["1937"])].index[0]
```
{% endcapture %}
{% include ft-chart.html id="r37-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of the United States, yearly average, 1929 to 1942" code=code_jobs mcp="According to the Global Macro Database, what was the yearly unemployment rate of the United States in each year from 1933 to 1942, and how much did it rise between 1937 and 1938?" %}

**The unemployment rate rose to 19.0% in 1938 from 14.3% in 1937, a rise of 4.7 percentage points in one year.** That undid the progress of two years, since the rate of 1938 lies between those of 1935 and 1936.

Jobs came back more slowly than output, as they had after 1933. The rate was 17.2% in 1939 and 14.6% in 1940, and it fell below the level of 1937 in 1941, at 9.9%, when the country was arming. Output per person tells the same story from the other side. It was within 0.3% of its level of 1929 in 1937, fell 4.1% in 1938 and passed 1929 in 1939, with one worker in six without a job.

## Money Stopped Growing and the Deficit Was Closed

Three decisions came together. Between 1936 and 1937 the Federal Reserve doubled the share of deposits that banks had to hold as reserves. The aim was to take away the unused reserves that banks had built up before these could feed a credit boom. From December 1936 the Treasury paid for the gold that flowed into the country with borrowed money, so that the inflow no longer added to bank reserves. The budget tightened as well. The payroll tax for Social Security was collected for the first time in 1937, on top of the income tax increase of the Revenue Act of 1935. The growth of the money supply, with consumer prices and the federal budget in the other tabs:

{% capture code_policy %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

# yearly growth of the money supply M2
money = economics.get_money_supply(countries=["United States"])
money.index = money.index.astype(str)
money.columns = [column[0] for column in money.columns]
growth = money["M2"].astype(float).pct_change().loc["1930":"1941"]
average_1934_1936 = growth.loc["1934":"1936"].mean()

# consumer prices against twelve months earlier
shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
consumer_prices = shiller["Consumer Price Index"].astype(float)
inflation = consumer_prices.pct_change(12).loc["1934-01":"1940-12"]
below_1929 = consumer_prices.loc["1937-05"] / consumer_prices.loc["1929-09"] - 1

# spending, revenue and balance of the federal government as a share of GDP
spending = economics.get_government_expenditure_to_gdp_ratio(countries=["United States"], level="central")
revenue = economics.get_government_revenue_to_gdp_ratio(countries=["United States"], level="central")
balance = economics.get_government_deficit_to_gdp_ratio(countries=["United States"], level="central")

budget = pd.DataFrame({
    "Spending": spending["United States"],
    "Revenue": revenue["United States"],
    "Balance": balance["United States"],
}).astype(float)
budget.index = budget.index.astype(str)
budget = budget.loc["1933":"1941"]
```
{% endcapture %}
{% include ft-chart.html id="r37-policy" src="/assets/data/article-charts.json" label="Growth of the money supply M2 of the United States, 1930 to 1941, consumer prices against twelve months earlier, 1934 to 1940, and federal spending, revenue and balance as a share of GDP, 1933 to 1941" code=code_policy mcp="According to the Global Macro Database, what was the money supply M2 of the United States in each year from 1933 to 1941, and how much did it grow in each year?" %}

**The money supply M2, the currency and bank deposits held by the public, grew 4.8% in 1937 and shrank 0.1% in 1938, after growing 11.8% a year from 1934 to 1936.** How much of that came from the reserve requirements is disputed. One reading is that banks wanted a margin of reserves above the legal minimum and rebuilt it by lending less. Douglas Irwin's study of the episode finds that the higher requirements did not bind the banks and puts the weight on the gold policy, since the inflow of gold was what had made money grow.

The budget tab shows the third decision. The federal deficit was 5.1% of GDP in 1936, 2.4% in 1937 and 0.1% in 1938. Revenue rose to 7.1% of GDP from 5.4% in one year and spending fell to 7.9% from 10.1% in two. A swing of 5.0 percentage points of GDP in two years took spending power out of an economy with one worker in seven unemployed.

The prices tab shows why it was done. Consumer prices were 5.1% higher in May 1937 than a year earlier, the fastest rise since 1934, and share prices had almost doubled in two years. Policymakers who remembered the boom of the 1920s read that as the start of the next one. But the index was 16.8% below its level of September 1929 in that month, so prices were still recovering lost ground. By October 1938 they were falling 4.1% a year.

The reversal came in 1938. The Federal Reserve lowered reserve requirements again, the Treasury released the gold it had set aside since December 1936 and the government went back to spending more. Industrial production turned in June 1938, M2 grew 8.4% in 1939 and the deficit was back at 3.1% of GDP in that year. The timing fits the explanation on the way down and on the way up. It does not settle which of the three decisions did most. Economists who have studied the episode divide the blame differently between money and the budget, and some add the rise in wages after the labour laws of 1935 to 1937.

## Then and Now: The Euro Area Raised Rates With Unemployment at 10.1%

In 2011 the European Central Bank faced what the Federal Reserve had faced in 1937, rising prices in an economy that had not recovered. Consumer prices in the euro area were 2.8% higher in April 2011 than a year earlier, above the bank's aim of just under 2%, mostly through energy. The unemployment rate was 10.1%. The bank raised its policy rate to 1.25% on 13 April 2011 and to 1.50% on 13 July 2011. The policy rate, unemployment, real GDP and consumer prices from 2010 to 2014:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2009-01-01", end_date="2014-12-31")

# the policy rate of the European Central Bank and the days it changed
policy_rate = economics.get_central_bank_policy_rate(countries=["Euro Area"])
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate["Euro Area"].dropna().astype(float).loc["2010-01-01":"2014-12-31"]
changes = policy_rate[policy_rate.diff() != 0]

# unemployment and consumer prices, monthly
unemployment = economics.get_unemployment_rate(countries=["Euro Area"], period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["Euro Area"].astype(float).loc["2010-01":"2014-12"]

inflation = economics.get_inflation_rate(countries=["Euro Area"], period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation["Euro Area"].astype(float).loc["2010-01":"2014-12"]

# real GDP from its quarterly growth, with the third quarter of 2011 at 100
growth = economics.get_gross_domestic_product_growth(countries=["Euro Area"])
growth.index = growth.index.astype(str)
real_gdp = (1 + growth["Euro Area"].dropna().astype(float)).cumprod()
real_gdp = (real_gdp / real_gdp.loc["2011Q3"] * 100).loc["2010Q1":"2014Q4"]
```
{% endcapture %}
{% include ft-chart.html id="r37-then-now" src="/assets/data/article-charts.json" label="Policy rate of the European Central Bank, unemployment rate, real GDP and consumer price inflation of the euro area, 2010 to 2014" code=code_then_now mcp="What was the policy rate of the European Central Bank on each date it changed between January 2010 and December 2014, and what was the monthly unemployment rate of the euro area over the same period?" %}

**The euro area's unemployment rate was 10.1% when rates were raised in April 2011, and it reached 12.3% in early 2013.** The two rate rises lasted five months. The bank took the first one back on 9 November 2011 and the second on 14 December 2011. By then output had turned. Real GDP fell in each of the six quarters from the fourth quarter of 2011 to the first quarter of 2013, by 1.8% in total, and passed its level of the third quarter of 2011 again in the second quarter of 2014.

Inflation went the same way as in 1938. It stayed at 3.0% until November 2011 and then fell for three years, to -0.2% in December 2014, when [the fall in the oil price of 2014](/articles/oil-price-crash-2014) came on top of a weak economy. The policy rate was 0.05% by then.

The two episodes differ in size and in what else was going on. Half a percentage point on the policy rate is far less than a doubling of reserve requirements, and the euro area was in a government debt crisis in which several member states were cutting their budgets at the same time. So the recession of 2011 to 2013 can't be put down to the rate rises alone, any more than that of 1937 can be put down to the Federal Reserve alone. What they share is the reading of the data that came before. In both, a rise in prices that came from energy and commodities was treated as a sign of an economy running hot, while unemployment said the opposite.

My reading is that the level of unemployment is the better guide of the two at such a moment. A price index can rise 3% to 5% in a year because it is recovering from a fall or because oil got dearer, and neither says much about spare capacity. What I would watch when support is withdrawn after a deep downturn is how far unemployment and output per person are from their level before it, whether the money held by the public keeps growing, and whether the central bank and the budget are tightening in the same year. In 1937 all three pointed the same way.


### Data and method

**Source:** the Federal Reserve's [industrial production index](https://www.federalreserve.gov/releases/g17/){:target="_blank"} (G.17 release), monthly, 1919 to 2024. The daily closes of the S&P 500 from 30 December 1927 to 31 December 1950, from S&P Dow Jones Indices via FinancialModelingPrep. Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly, for earnings, dividends and the consumer price index. The [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen (NBER Working Paper 33714, 2025), yearly, 1929 to 1942: real GDP in total and per person, the unemployment rate, the money supply M2 and the spending, revenue and balance of the federal government. For the euro area from 2010 to 2014, the policy rate from the Bank for International Settlements and unemployment, consumer prices and GDP growth from Eurostat.

**How the series is built:** industrial production is seasonally adjusted and covers manufacturing, mining and utilities. The index of share prices held 90 shares in the 1930s. Shiller's earnings and dividends are those of the previous twelve months, interpolated to months. The yearly figures for the 1930s are estimates made afterwards, since national accounts and a monthly labour force survey did not exist in 1937, and the budget figures are by fiscal year to June.

**What I did to it:** I set industrial production at 100 in May 1937 and real GDP at 100 in 1929. Five daily closes that jump 6% to 10% and are back the next day are left out as errors in the series. Money growth is the change of M2 on the year before, and inflation the change of the consumer price index on twelve months earlier. Real GDP of the euro area is built from its quarterly growth rates and set at 100 in the third quarter of 2011. Changes in rates and in shares of GDP are in percentage points. Nothing else is adjusted.

**Limits:** the dates of the reserve requirements, the gold policy, the taxes and the reversal of 1938 come from the sources below and can't be read from these series. The data shows the order of events, not which decision caused how much of the fall. Yearly averages blur a recession that ran from mid-1937 to mid-1938, and the unemployment series counts people on government work programmes as unemployed. Quarterly growth of the euro area comes rounded to one decimal, so the fall of 1.8% is approximate.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patricia Waiwood, "[Recession of 1937-38](https://www.federalreservehistory.org/essays/recession-of-1937-38){:target="_blank"}" (Federal Reserve History, 2013), a short account of the decisions and their reversal. François Velde, "[The Recession of 1937: A Cautionary Tale](https://www.chicagofed.org/publications/economic-perspectives/2009/4qtr2009-part2-velde){:target="_blank"}" (Economic Perspectives, Federal Reserve Bank of Chicago, 2009), which reviews the competing explanations for the recession. Douglas Irwin, "[Gold Sterilization and the Recession of 1937-1938](https://doi.org/10.1017/S0968565012000236){:target="_blank"}" (Financial History Review, 2012), which finds that the Treasury's gold policy was a strong contractionary force and that the higher reserve requirements did not bind the banks.

{% include ft-charts-script.html %}
