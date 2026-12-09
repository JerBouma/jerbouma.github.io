---
title: "What Caused the 2008 Housing Bubble? US Prices in Data"
seo_title: "What Caused the Housing Bubble of 2008? US House Prices in Data"
date: 2027-11-21 09:00:00 +0100
last_modified_at: 2027-11-21
permalink: /articles/us-housing-bubble-2008
excerpt: "US house prices rose 91.3% between early 1997 and early 2007 and then fell 21.3%, or 28.0% after inflation. Rents rose 36.7% in those ten years, and household debt went from 65.3% to 98.4% of GDP."
description: "The US housing bubble in data: house prices rose 91.3% from 1997 to 2007 and fell 21.3%, household debt reached 98.4% of GDP and housing starts fell 79%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For thirty years the national price of an American home had not fallen in any twelve months. Then it fell for four years, and the mortgages written on the way up took the banks with them."
key_points:
  - "US house prices rose 91.3% between the first quarter of 1997 and the first quarter of 2007, while rents rose 36.7%, and then fell 21.3% to the second quarter of 2011."
  - "Household debt went from 65.3% of GDP in early 1997 to 98.4% at the end of 2007, and in 2006 subprime loans were 23.5% of all new mortgages."
  - "Housing starts fell 79% between January 2006 and April 2009, unemployment reached 10.0% in October 2009, and after inflation prices were not back at their 2006 level by the end of 2019."
cover:
  image: /assets/images/articles/us-housing-bubble-2008/cover.jpg
  alt: "Aerial view of rows of near-identical houses with red tile roofs along curving streets, stretching across the desert plain towards the skyline of Las Vegas and the mountains behind it."
  credit: "Housing developments on the edge of Las Vegas, Nevada, photo by Lynn Betts, USDA Natural Resources Conservation Service, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:NRCSNV00020_-_Nevada_(5523)(NRCS_Photo_Gallery).jpg"
  position: "50% 55%"
  creator: "Lynn Betts, USDA Natural Resources Conservation Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the first quarter of 2007 an American home cost 91.3% more than in the first quarter of 1997. Rents had risen 36.7% in the same ten years, and by the second quarter of 2011 the price of that home had fallen 21.3%.

What caused the housing bubble that ended in the financial crisis of 2008? The data points to credit. Mortgage rates fell to their lowest level in more than thirty years, lenders gave loans to people they would have turned away before, and household debt went from 65.3% to 98.4% of GDP. A house bought with borrowed money is only worth what the next buyer can borrow, so the price depended on the lending and fell when the lending stopped. I follow the episode with the house prices and rents of the OECD, Freddie Mac's mortgage rate, the debt figures of the Bank for International Settlements and the housing starts of the Census Bureau, from 1975 to 2019, and compare it with the rise in prices from 2020 to 2022, followed to the end of 2024.

## House Prices Rose 91.3% in Ten Years and Fell 21.3%

Before 1997 there was little to see. After inflation, house prices rose 21.5% in the 22 years from 1975 to 1997, which is less than 1% a year. US house prices in money and after inflation, with the peak quarter at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2019-12-31")

nominal = economics.get_house_prices(countries="United States", quarterly=True)["United States"]
real = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"]

prices = pd.DataFrame({"Nominal": nominal, "After inflation": real})
prices.index = prices.index.astype(str)
prices = prices.loc["1975Q1":"2019Q4"]

# the highest quarter before 2013, the lowest quarter after it and the fall between them
peak_quarter = prices["Nominal"].loc[:"2012Q4"].idxmax()
low_quarter = prices["Nominal"].loc[peak_quarter:].idxmin()
rise = prices["Nominal"].loc[peak_quarter] / prices["Nominal"].loc["1997Q1"] - 1
fall = prices["Nominal"].loc[low_quarter] / prices["Nominal"].loc[peak_quarter] - 1

# the same after inflation
real_peak = prices["After inflation"].loc[:"2012Q4"].idxmax()
real_fall = prices["After inflation"].loc[real_peak:].min() / prices["After inflation"].loc[real_peak] - 1

# both lines with the peak quarter of the nominal index at 100
prices = prices / prices.loc[peak_quarter] * 100
```
{% endcapture %}
{% include ft-chart.html id="hb-prices" src="/assets/data/article-charts.json" label="Nominal and real house prices in the United States from 1975 to 2019, with the first quarter of 2007 at 100" code=code_prices mcp="How did the quarterly OECD house price index of the United States move from the first quarter of 1975 to the fourth quarter of 2019, in nominal terms and after inflation, in which quarter between 1997 and 2012 did it peak, and how far did it fall from that peak to its lowest quarter afterwards?" %}

**Prices rose 91.3% between the first quarter of 1997 and the first quarter of 2007, and fell 21.3% to the second quarter of 2011.** After inflation the rise was 57.4% to a peak a year earlier, in the first quarter of 2006, and the fall was 28.0%. That took real prices back to their level of the year 2000.

The fall itself was the new thing. In every quarter from 1976 to 2006 the national index was higher than a year before. Lenders, rating agencies and buyers had thirty years of data in which a home, on average across the country, had never lost value over twelve months.

Getting back took long. In money, prices passed the old peak in the second quarter of 2016, nine years later. After inflation they were still 0.3% below it at the end of 2019.

## Prices Rose 43.0% Faster Than Rents

A house price can be split in two parts: what it costs to rent the same home, and how many years of rent a buyer is willing to pay for it. The second part is the price-to-rent ratio, the housing version of a price-earnings ratio. House prices against rents and against incomes, with the average of 1975 to 1999 at 100, and prices next to rents in the second tab:

{% capture code_valuation %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2019-12-31")

to_rent = economics.get_house_prices(countries="United States", quarterly=True, measure="price_to_rent")["United States"]
to_income = economics.get_house_prices(countries="United States", quarterly=True, measure="price_to_income")["United States"]

# both ratios with their average of 1975 to 1999 at 100
ratios = pd.DataFrame({"Price to rent": to_rent, "Price to income": to_income})
ratios.index = ratios.index.astype(str)
ratios = ratios.loc["1975Q1":"2019Q4"]
ratios = ratios / ratios.loc["1975Q1":"1999Q4"].mean() * 100

# house prices and rents with the first quarter of 1997 at 100
prices = economics.get_house_prices(countries="United States", quarterly=True)["United States"]
rents = economics.get_rent_prices(countries="United States", quarterly=True)["United States"]
split = pd.DataFrame({"House prices": prices, "Rents": rents})
split.index = split.index.astype(str)
split = split.loc["1997Q1":"2012Q4"]
split = split / split.loc["1997Q1"] * 100

# the rise in prices to the first quarter of 2006 is the rise in rents times the rise in the ratio
price_rise = split["House prices"].loc["2006Q1"] / 100 - 1
rent_rise = split["Rents"].loc["2006Q1"] / 100 - 1
ratio_rise = ratios["Price to rent"].loc["2006Q1"] / ratios["Price to rent"].loc["1997Q1"] - 1
```
{% endcapture %}
{% include ft-chart.html id="hb-valuation" src="/assets/data/article-charts.json" label="House prices against rents and against disposable income per person in the United States from 1975 to 2019, and nominal house prices and rents from 1997 to 2012" code=code_valuation mcp="What were the OECD price-to-rent ratio and price-to-income ratio of house prices in the United States in each quarter from the first quarter of 1975 to the fourth quarter of 2019, in which quarter was each highest, and how much did nominal house prices and the OECD rent price index rise between the first quarter of 1997 and the first quarter of 2006?" %}

**Between the first quarter of 1997 and the first quarter of 2006 prices rose 87.7% and rents 31.2%, so the price-to-rent ratio rose 43.0%.** Rents went up by about 3% a year in those years and kept rising while prices fell, so nearly all of what was unusual about the boom is in the ratio.

At its highest, in the first quarter of 2006, the ratio stood at 134 against the average of 1975 to 1999. The highest value before the boom was 117, in 1979. By the first quarter of 2012 it was back at 97.

Against incomes the picture is milder, with a peak of 115 at the end of 2005 that only matched the high of 1979. However, a new mortgage cost 11.2% on average in 1979 and 5.9% in 2005, so the same income carried a far larger loan.

## The Mortgage Rate Fell to 5.23%

The Federal Reserve cut its policy rate from 6.5% at the end of 2000 to 1% in June 2003, after the fall in technology shares and the recession of 2001, and kept it there for a year. The rate on a new 30-year mortgage, the policy rate and the ten-year government bond yield, with the mortgage rate since 1975 in the second tab:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2009-12-31")

# Freddie Mac's weekly rate on a new 30-year fixed mortgage, averaged per month
mortgage = economics.get_mortgage_rate_30_year()["United States"]
mortgage.index = mortgage.index.astype(str)
mortgage = mortgage.groupby(mortgage.index.str[:7]).mean()

# the Federal Reserve's target for the federal funds rate on the last day of each month
policy = economics.get_central_bank_policy_rate(countries="United States")["United States"]
policy.index = policy.index.astype(str)
policy = policy.groupby(policy.index.str[:7]).last()

# the ten-year government bond yield, monthly average
ten_year = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]
ten_year.index = ten_year.index.astype(str)

rates = pd.DataFrame({"30-year mortgage": mortgage, "Ten-year yield": ten_year, "Policy rate": policy})
boom = rates.loc["2000-01":"2009-12"]
lowest_month = boom["30-year mortgage"].loc[:"2007-12"].idxmin()

# the mortgage rate over the full period, and its average before 2000
since_1975 = rates["30-year mortgage"].loc["1975-01":"2009-12"]
average_before_2000 = since_1975.loc[:"1999-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="hb-rates" src="/assets/data/article-charts.json" label="Rate on a new 30-year fixed mortgage, the Federal Reserve's policy rate and the ten-year government bond yield in the United States from 2000 to 2009, and the mortgage rate from 1975 to 2009" code=code_rates mcp="What was the monthly average of Freddie Mac's 30-year fixed mortgage rate in the United States from January 1975 to December 2009 and in which month between 2000 and 2007 was it lowest, and how did the Federal Reserve's policy rate and the monthly long-term interest rate of the United States move from January 2000 to December 2009?" %}

**The mortgage rate went from 8.52% in May 2000 to 5.23% in June 2003, the lowest monthly average since the series began in 1971.** Between 1975 and 1999 it had averaged 10.2%. On a 30-year loan, the same monthly payment at 5.23% carries a loan about 40% larger than at 8.52%, which follows from the annuity formula and is a good part of the 43.0% above.

What happened next surprised the Fed itself. It raised the policy rate 17 times, from 1% in June 2004 to 5.25% in June 2006, and over those two years the mortgage rate rose only from 6.29% to 6.68%. The ten-year yield went from 4.73% to 5.11%. In February 2005 Alan Greenspan, the Fed's chairman, [told Congress](https://www.federalreserve.gov/boarddocs/hh/2005/february/testimony.htm){:target="_blank"} that this behaviour of bond markets "remains a conundrum".

So the short rate went up 4.25 percentage points and the rate that home buyers paid by 0.39. Why long rates stayed low is something these series can't settle. The usual explanation is the savings of Asia and the oil exporters that were invested in American bonds.

## Household Debt Reached 98.4% of GDP

Low rates explain why people could borrow more, and the lending figures show that they did. Household debt as a share of GDP since 1975, with the share of income that goes to interest and repayments in the second tab:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2019-12-31")

# everything households owe as a share of GDP
debt = economics.get_credit_to_gdp_ratio(countries="United States", borrowers="households")["United States"]
debt.index = debt.index.astype(str)
debt = debt.loc["1975Q1":"2019Q4"]
highest_quarter = debt.idxmax()

# percentage points added before and during the boom
before = (debt.loc["1997Q1"] - debt.loc["1975Q1"]) * 100
during = (debt.loc[highest_quarter] - debt.loc["1997Q1"]) * 100

# interest and repayments as a share of household income, published from 1999
service = economics.get_debt_service_ratio(countries="United States", borrowers="households")["United States"]
service.index = service.index.astype(str)
service = service.loc["1999Q1":"2019Q4"]
```
{% endcapture %}
{% include ft-chart.html id="hb-debt" src="/assets/data/article-charts.json" label="Household debt as a percentage of GDP in the United States from 1975 to 2019, and the household debt service ratio from 1999 to 2019" code=code_debt mcp="What was total credit to households as a share of GDP in the United States in each quarter from the first quarter of 1975 to the fourth quarter of 2019 according to the BIS and in which quarter was it highest, and what was the debt service ratio of US households from the first quarter of 1999 to the fourth quarter of 2019?" %}

**Households owed 65.3% of GDP in the first quarter of 1997 and 98.4% in the fourth quarter of 2007.** That is 33.1 percentage points in under eleven years. The 22 years before had added 21.5 points.

The cost of that debt rose in spite of the low rates. Interest and repayments took 9.5% of household income at the start of 1999 and 11.6% in the middle of 2007.

Much of the new lending went to borrowers who could not have had a mortgage before. The [report of the Financial Crisis Inquiry Commission](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"} counts $600 billion of subprime loans in 2006, which was 23.5% of all new mortgages, and most of them were sold on to investors as securities. The lender who decided on the loan was then no longer the one who lost money when it went wrong.

Many of these loans had a low rate for the first two or three years and a higher one after that. They worked as long as the borrower could refinance or sell at a higher price before the rate went up, which makes the loans themselves a bet on rising prices.

## Housing Starts Fell 79%

Builders noticed first. Housing starts count the homes on which building began in a month, expressed as a yearly pace. Starts from 1990 to 2015, with the unemployment rate in the second tab:

{% capture code_bust %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2015-12-31")

# homes started per month, in thousands at a seasonally adjusted annual rate
starts = economics.get_housing_starts()["United States"]
starts.index = starts.index.astype(str).str[:7]
starts = starts.loc["1990-01":"2015-12"]
fall = starts.min() / starts.max() - 1

# the monthly unemployment rate, seasonally adjusted
unemployment = economics.get_unemployment_rate(countries="United States")["United States"]
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["2000-01":"2015-12"]

# GDP after inflation against the same quarter a year earlier
growth = economics.get_gross_domestic_product_growth(countries="United States", year_over_year=True)["United States"]
growth.index = growth.index.astype(str)
growth = growth.loc["2007Q1":"2010Q4"]
```
{% endcapture %}
{% include ft-chart.html id="hb-bust" src="/assets/data/article-charts.json" label="Housing starts in the United States from January 1990 to December 2015, and the unemployment rate from January 2000 to December 2015" code=code_bust mcp="How many new homes were started in the United States in each month from January 1990 to December 2015 according to the Census Bureau, in which months were housing starts highest and lowest, and what was the monthly unemployment rate of the United States from January 2000 to December 2015?" %}

**Starts fell from a pace of 2.27 million homes a year in January 2006 to 478,000 in April 2009, a fall of 79%.** In the 1990s the average had been 1.37 million. In 2015, six years after the low, builders started 1.11 million homes.

The series turned in a clear order. Starts, real prices and the price-to-rent ratio all peaked in the first quarter of 2006. Prices in money followed a year later and household debt at the end of 2007. Unemployment was still 4.4% in March 2007.

In that month Ben Bernanke, Greenspan's successor, [told Congress](https://www.federalreserve.gov/newsevents/testimony/bernanke20070328a.htm){:target="_blank"} that the impact of the problems in the subprime market on the broader economy and financial markets "seems likely to be contained". The subprime lender New Century filed for bankruptcy in April.

It was not contained, because the losses sat in securities that banks around the world held with borrowed money. Unemployment reached 10.0% in October 2009 and was back at 5.0% only in September 2015. The economy was smaller than a year earlier for four quarters in a row, by 4.0% in the second quarter of 2009. When the commission reported in January 2011, about four million families had lost their homes to foreclosure.

## Then and Now: Prices Rose 40.3% and Did Not Fall After 2022

In 2022 the price-to-rent ratio was higher than in 2006, and the mortgage rate then rose far more than it had during the bubble. House prices from 2015 to 2024, with mortgage rates and household debt in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2024-12-31")

# house prices with the fourth quarter of 2019 at 100
nominal = economics.get_house_prices(countries="United States", quarterly=True)["United States"]
real = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"]
prices = pd.DataFrame({"Nominal": nominal, "After inflation": real})
prices.index = prices.index.astype(str)
prices = prices.loc["2015Q1":"2024Q4"]
prices = prices / prices.loc["2019Q4"] * 100

# the price-to-rent ratio with its average of 1975 to 1999 at 100
to_rent = economics.get_house_prices(countries="United States", quarterly=True, measure="price_to_rent")["United States"]
to_rent.index = to_rent.index.astype(str)
to_rent = to_rent / to_rent.loc["1975Q1":"1999Q4"].mean() * 100

# the rate on a new mortgage and the average rate on all outstanding mortgages
outstanding = economics.get_outstanding_mortgage_rates()
outstanding.index = outstanding.index.astype(str)
mortgage_rates = outstanding[["Market Rate", "Average Rate"]].loc["2015Q1":"2024Q4"]
below_4 = outstanding["Below 3%"] + outstanding["3% to 4%"]

# the monthly average of the weekly rate on a new 30-year mortgage
monthly = economics.get_mortgage_rate_30_year()["United States"]
monthly.index = monthly.index.astype(str)
monthly = monthly.groupby(monthly.index.str[:7]).mean().loc["2019-01":"2024-12"]

# what households owe as a share of GDP, and what the debt costs them
debt = economics.get_credit_to_gdp_ratio(countries="United States", borrowers="households")["United States"]
debt.index = debt.index.astype(str)
debt = debt.loc["2015Q1":"2024Q4"]
service = economics.get_debt_service_ratio(countries="United States", borrowers="households")["United States"]
```
{% endcapture %}
{% include ft-chart.html id="hb-then-now" src="/assets/data/article-charts.json" label="House prices in the United States from 2015 to 2024 in nominal terms and after inflation, the rate on a new mortgage against the average rate on existing mortgages, and household debt as a percentage of GDP" code=code_then_now mcp="How did the quarterly OECD house price index of the United States move from the first quarter of 2015 to the fourth quarter of 2024, in nominal terms and after inflation, what were the market rate on a new 30-year mortgage and the average rate on outstanding mortgages in each quarter according to the National Mortgage Database, and what was total credit to households as a share of GDP over the same quarters?" %}

**Prices rose 40.3% between the fourth quarter of 2019 and the second quarter of 2022, and then fell in one quarter only, by 0.1%.** The rise took ten quarters, where the bubble had needed ten years for 91.3%. The price-to-rent ratio reached 146 on the same base as before, against 134 in 2006.

The rate shock was larger as well. The mortgage rate went from 2.68% in December 2020 to 7.62% in October 2023, after the Fed had raised its policy rate by more than 5 percentage points in the course of [the inflation of 2021 and 2022 and the answer of five central banks to it](/articles/macroeconomic-indicators-finance-toolkit). After inflation, prices fell 2.3% to the first quarter of 2023. At the end of 2024 they were 11.0% higher in money than at the high of 2022.

The debt figures were different in this episode. Households owed 74.4% of GDP in the second quarter of 2022, against 98.4% at the end of 2007, and the ratio went down to 68.9% at the end of 2024. Debt service took at most 8.1% of income, against 11.6%.

The loans were different too. Most American mortgages had a rate fixed for 30 years, so the average rate that owners paid on existing mortgages went from 3.9% at the end of 2021 to 4.3% at the end of 2024, while a new loan cost 7.3% in the last quarter of 2023. In early 2022, 65.2% of all mortgages had a rate below 4%. Nobody's payment went up, so few had to sell, and an owner who moved gave up a cheap loan. My reading is that this kept homes off the market and prices up, but the series only show the rates and the prices.

For anyone judging a housing market, the comparison says that a high price-to-rent ratio is a poor signal by itself, because it was higher in 2022 than in 2006 and nothing like 2008 followed within the period shown. The series that separated the two episodes were household debt against GDP, the share of income going to debt service, and the kind of loan behind them. In 2006 it was housing starts that turned first, a year before prices in money did. A fall in the price of homes becomes a banking problem when owners are forced to sell and lenders lose money on what is left, and the debt figures showed years ahead that this could happen.

### Data and method

**Source:** the OECD's quarterly analytical house price indicators for the United States (nominal and real house prices, rents, price-to-rent and price-to-income), 1975 to 2024, and its monthly long-term interest rate, 2000 to 2009; Freddie Mac's Primary Mortgage Market Survey, weekly, 1975 to 2024; the Bank for International Settlements' policy rates, total credit to households and debt service ratios, 1975 to 2024; the Census Bureau's housing starts, 1990 to 2015; the unemployment rate of the Bureau of Labor Statistics, 2000 to 2015; and the National Mortgage Database of the Federal Housing Finance Agency, 2015 to 2024.

**How the series is built:** the house price index is a seasonally adjusted national average, and the real index divides it by the prices of consumer spending. The rent index is the rent component of the consumer price index. The mortgage rate is what lenders offer on a 30-year fixed-rate loan to a borrower with good credit and a 20% down payment. Household debt counts every loan a household owes, whoever the lender is.

**What I did to it:** I rebased house prices to the first quarter of 2007, their highest quarter before 2013, and to the fourth quarter of 2019 for the later episode, the two ratios to their average of 1975 to 1999, and prices and rents to the first quarter of 1997. I averaged the weekly mortgage rate per month and took the policy rate on the last day of each month. The loan that a fixed monthly payment can carry at two mortgage rates comes from the standard annuity formula for 360 monthly payments.

**Limits:** a national average hides that prices in Nevada, Arizona, Florida and California rose and fell far more, and that large parts of the country had no boom. The index used here follows homes with a standard mortgage. Indices that include homes bought with subprime and very large loans, such as the S&P CoreLogic Case-Shiller index, show a larger rise and a larger fall. The mortgage rate is the rate for a good borrower, so it says nothing about what subprime borrowers paid. Nothing here comes from the accounts of the banks or from the mortgage securities. The subprime figures and the number of foreclosures are taken from the report linked in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Financial Crisis Inquiry Commission, "[The Financial Crisis Inquiry Report](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}" (January 2011), the official account of the lending, the securities and the failures that followed. Karl Case and Robert Shiller, "[Is There a Bubble in the Housing Market?](https://www.brookings.edu/articles/is-there-a-bubble-in-the-housing-market/){:target="_blank"}" (Brookings Papers on Economic Activity, 2003), written three years before the peak, with a survey of what buyers expected prices to do.

{% include ft-charts-script.html %}
