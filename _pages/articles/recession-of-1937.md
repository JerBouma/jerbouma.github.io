---
title: "What Caused the Recession of 1937?"
date: 2030-09-10 15:00:00 +0200
last_modified_at: 2030-09-10
permalink: /articles/recession-of-1937
excerpt: "Four years into the recovery from the Great Depression, Washington tightened money and the budget in the same year. What followed was one of the sharpest downturns the United States has known."
description: "The recession of 1937 and its cause: US industrial production fell 32.5% in a year and shares 54.5% after money growth stopped and the budget deficit was closed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 1937 the United States seemed to be leaving the Great Depression behind, and Washington started to worry about the next boom instead."
cover:
  image: /assets/images/articles/recession-of-1937/cover.jpg
  alt: "Black-and-white photograph of five men in suits at a large polished table with notepads, below framed line charts of banking and industrial production on the wall."
  credit: "The Board of Governors of the Federal Reserve System meets on the fall in share prices, 19 October 1937, Harris & Ewing, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Discuss_stock_market_situation._Washington,_D.C.,_Oct._19._The_Board_of_governors_of_the_Federal_Reserve_System_met_today_to_discuss_the_current_slump_in_the_stock_market._The_board,_with_LCCN2016872460.jpg"
  position: "50% 40%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 1937 the United States had been climbing out of the Great Depression for four years. Factories were producing more than they had before the crash of 1929, share prices had almost doubled in two years and prices in the shops were rising again. In Washington the worry had moved on to the next boom, and how to stop it before it got out of hand. Within a year the country was back in a deep recession. This is the story of what happened in between, and of why economists still argue about it.

## Four Years of Recovery Came to a Halt

When Franklin Roosevelt took office in March 1933, a quarter of the workforce had no job. From there the recovery was fast, and output more than doubled in four years. Industrial production, the Federal Reserve's index of what factories, mines and utilities produce, shows how far the recovery had come and how quickly it was lost:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

production = economics.get_industrial_production_index()
production.index = production.index.astype(str).str[:7]
production = production["United States"].astype(float)

# monthly industrial production with May 1937 at 100, around the recession and up to 2025
indexed = (production / production.loc["1937-05"] * 100).loc["1933-01":"1941-12"]
long_run = (production / production.loc["1937-05"] * 100).loc["1933-01":"2025-12"]
december_2025 = long_run.loc["2025-12"]
record = long_run.idxmax()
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
{% include ft-chart.html id="r37-output" src="/assets/data/article-charts.json" label="Industrial production of the United States, monthly, 1933 to 1941 and 1933 to 2025, with May 1937 at 100, and real GDP in total and per person, 1929 to 1941, with 1929 at 100" code=code_output mcp="What was the Federal Reserve's industrial production index of the United States in each month from January 1937 to December 1939, by how much did it fall between May 1937 and May 1938, and how many times its level of May 1937 was it in December 2025?" %}

**Within a year factories, mines and utilities produced a third less than at the peak.**

Most of the fall came in four months in the autumn of 1937. No year of 1929 to 1933 had seen a fall this steep, and in the whole history of the index only the end of war production after 1945 brought a larger one. Measured over the whole economy the recession looks milder, because farming, services and government swing less than factories, and a fall from the middle of one year to the middle of the next is spread over two yearly averages.

The fall was as short as it was steep. The index turned in the summer of 1938 and was above its peak of 1937 again by the autumn of 1939. Seen from far away, the recession is a sharp notch in a long climb. The index set its record in 2018, and in December 2025 it was about twelve times its level of May 1937.

## Wall Street Turned First

Early in 1937 the S&P 500, the index of large American companies, stood at its highest level since 1930, and it started to fall a few months before the factories did. Share prices from 1935 to 1940, next to what the companies behind them earned:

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

**Within a year shares lost more than half their value.**

The worst day came in October 1937, when the index fell by almost a tenth. The photograph above this article was taken the next day, when the Board of Governors of the Federal Reserve met to talk about the market. The earnings tab shows that the companies' profits halved as well, and dividends were cut, so the fall in prices followed a real fall in profits. Investors valued shares much as before, on half the earnings.

Output came back within two years, but shares did not. The index did not pass its high of 1937 until early 1946, after the Second World War.

## Millions Lost Their Jobs Again

The recession hit a labour market that had never healed. Even in 1937, the best year since 1930, about one in seven workers had no job. The yearly unemployment rate from 1929 to 1942:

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

**In a single year unemployment went back to almost one in five, undoing two years of progress.**

As factories cut their output they laid off workers, and many of those who had only just found work lost it again. Jobs came back more slowly than output, as they had after 1933. It took until 1941, when the country was arming for war, before unemployment fell below its level of 1937.

## Washington Pulled Three Brakes

Why did this happen in the middle of a recovery? By 1936 policymakers had started to fear the opposite of a depression. Wholesale prices were rising, and some at the Federal Reserve still blamed the Depression on the speculation of the 1920s, which they felt the central bank had done too little to stop.[^velde] Next to that, the banks were sitting on large reserves they did not lend out. As long as that was the case, the Fed thought it had no grip on credit, or in the famous phrase of its chairman Marriner Eccles, it would be "pushing on a string".[^velde]

A banking law of 1935 had given the Fed's Board the power to change how much banks had to hold in reserve, "in order to prevent injurious credit expansion or contraction".[^velde] In three steps from the summer of 1936 to the spring of 1937 it doubled those requirements.[^fedhist] At the end of 1936 the Treasury began to pay for the gold that flowed into the country with borrowed money, so that the gold no longer added to the money in the banks.[^velde] The budget turned as well. The government had borrowed heavily in the first years of the New Deal and now set out to balance the budget again, after a deficit in 1936 that had been swollen by a bonus paid early to veterans of the First World War.[^velde] In 1937 the first Social Security payroll taxes were collected, on top of the higher income taxes of 1935.[^fedhist] How much money people held, how fast prices rose and what the federal government spent and collected:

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

**The money held by the public stopped growing, and the federal deficit all but disappeared.**

The money supply here is M2, the currency and bank deposits that people and companies hold. After years of strong growth it grew far less in 1937 and shrank slightly in 1938. How much of that was the Fed's doing is disputed. Douglas Irwin finds that the higher reserve requirements did not force banks to lend less and puts the weight on the gold policy, since the inflow of gold was what had made money grow.[^irwin] The budget tab shows the third brake. The federal deficit went from about 5% of GDP in 1936 to almost nothing in 1938, which took spending power out of an economy that had not recovered.

The prices tab shows what worried policymakers. Consumer prices rose faster in the spring of 1937 than at any time since 1934. But they were still well below their level of 1929, so a good part of the rise was prices making up lost ground. By the autumn of 1938 they were falling.

## Washington Changed Course in 1938

By early 1938 the depth of the fall forced a turn. The New York Fed had already lowered its discount rate in the autumn of 1937. Early in 1938 the Treasury stopped setting gold aside and released what it had held back, and in the middle of April the Fed lowered reserve requirements in the same week that Roosevelt announced a large new spending programme.[^velde] The recession ended that June.

**The economy turned within weeks of the reversal, which fits the explanation without settling it.**

Economists still divide the blame differently. Milton Friedman and Anna Schwartz saw tight money as what made the decline so severe. Others point at the rise in wages after the labour laws of 1935, when strikes and new unions pushed up pay in industry. François Velde, who weighs these explanations against each other, finds that money and the budget explain well how deep the fall was and most of the recovery, while wages explain little of it.[^velde] That rests on timing and a model, so it can't prove the case, and the data in this article shows the order of events without saying which decision did the most damage.

## Then and Now: The Euro Area Raised Rates in 2011

In 2011 the European Central Bank faced a similar choice. The euro area was coming out of the financial crisis, prices were rising faster than the bank's aim of just under 2%, mostly because of energy, and about one worker in ten had no job. In the spring and summer the bank raised its policy rate twice.[^ecb] The policy rate, unemployment, real GDP and consumer prices of the euro area from 2010 to 2014:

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

**The bank took both rate rises back within the year, and unemployment kept climbing to more than 12%.**

By the end of 2011 output was falling again, and the euro area went through a second recession of a year and a half. Prices went the way they had gone in 1938. Inflation faded, and by the end of 2014, when [the fall in the oil price](/articles/oil-price-crash-2014) came on top of a weak economy, prices were falling.

The two episodes differ a lot. A small rise in the policy rate is far less than a doubling of reserve requirements, and the euro area was in a government debt crisis in which several countries were cutting their budgets at the same time. So neither recession can be put down to the central bank alone. What they share is how the data was read beforehand: in both, rising prices after a deep fall were taken as a sign of an economy running hot, while unemployment said the opposite.

My reading is that unemployment is the better guide of the two at such a moment. Prices can rise for a year because they are recovering from a fall or because oil got dearer, and neither says much about how much room the economy has left. When support is withdrawn after a deep downturn, I would look at how far jobs and output are from their level before it, whether the money held by the public keeps growing, and whether the central bank and the budget are tightening in the same year. In 1937 all three pointed the same way.

[^velde]: [François Velde, "The Recession of 1937: A Cautionary Tale", Economic Perspectives, Federal Reserve Bank of Chicago, 2009](https://www.chicagofed.org/publications/economic-perspectives/2009/4qtr2009-part2-velde){:target="_blank"}
[^fedhist]: [Patricia Waiwood, "Recession of 1937-38", Federal Reserve History, 2013](https://www.federalreservehistory.org/essays/recession-of-1937-38){:target="_blank"}
[^irwin]: [Douglas Irwin, "Gold Sterilization and the Recession of 1937-1938", Financial History Review, 2012](https://doi.org/10.1017/S0968565012000236){:target="_blank"}
[^ecb]: [European Central Bank, monetary policy decisions of 7 April 2011](https://www.ecb.europa.eu/press/pr/date/2011/html/pr110407.en.html){:target="_blank"}

### Data and method

**Source:** the Federal Reserve's [industrial production index](https://www.federalreserve.gov/releases/g17/){:target="_blank"} (G.17 release), monthly, 1919 to 2025, with the third tab of the first chart running to December 2025. The daily closes of the S&P 500 from 30 December 1927 to 31 December 1950, from S&P Dow Jones Indices via FinancialModelingPrep. Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly, for earnings, dividends and the consumer price index. The [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen (NBER Working Paper 33714, 2025), yearly, 1929 to 1942: real GDP in total and per person, the unemployment rate, the money supply M2 and the spending, revenue and balance of the federal government. For the euro area from 2010 to 2014, the policy rate from the Bank for International Settlements and unemployment, consumer prices and GDP growth from Eurostat.

**How the series is built:** industrial production is seasonally adjusted and covers manufacturing, mining and utilities. The index of share prices held 90 shares in the 1930s. Shiller's earnings and dividends are those of the previous twelve months, interpolated to months. The yearly figures for the 1930s are estimates made afterwards, since national accounts and a monthly labour force survey did not exist in 1937, and the budget figures are by fiscal year to June.

**What I did to it:** I set industrial production at 100 in May 1937, with a logarithmic scale in the tab up to 2025, and real GDP at 100 in 1929. Five daily closes that jump 6% to 10% and are back the next day are left out as errors in the series. Money growth is the change of M2 on the year before, and inflation the change of the consumer price index on twelve months earlier. Real GDP of the euro area is built from its quarterly growth rates and set at 100 in the third quarter of 2011. Changes in rates and in shares of GDP are in percentage points. Nothing else is adjusted.

**Limits:** the dates of the reserve requirements, the gold policy, the taxes and the reversal of 1938 come from the sources below and can't be read from these series. The data shows the order of events, not which decision caused how much of the fall. Yearly averages blur a recession that ran from mid-1937 to mid-1938, and the unemployment series counts people on government work programmes as unemployed. Quarterly growth of the euro area comes rounded to one decimal, so the fall of 1.8% is approximate.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patricia Waiwood, "[Recession of 1937-38](https://www.federalreservehistory.org/essays/recession-of-1937-38){:target="_blank"}" (Federal Reserve History, 2013), a short account of the decisions and their reversal. François Velde, "[The Recession of 1937: A Cautionary Tale](https://www.chicagofed.org/publications/economic-perspectives/2009/4qtr2009-part2-velde){:target="_blank"}" (Economic Perspectives, Federal Reserve Bank of Chicago, 2009), which reviews the competing explanations for the recession. Douglas Irwin, "[Gold Sterilization and the Recession of 1937-1938](https://doi.org/10.1017/S0968565012000236){:target="_blank"}" (Financial History Review, 2012), which finds that the Treasury's gold policy was a strong contractionary force and that the higher reserve requirements did not bind the banks.

{% include ft-charts-script.html %}
