---
title: "What Caused the 2008 Housing Bubble? US Prices in Data"
seo_title: "What Caused the Housing Bubble of 2008? US House Prices in Data"
date: 2030-02-19 15:00:00 +0100
last_modified_at: 2028-10-24
permalink: /articles/us-housing-bubble-2008
excerpt: "In the ten years to 2007 American house prices almost doubled on cheap mortgages and easy loans. When they fell, the loans made on the way up brought down the banks that held them."
description: "The US housing bubble in data: house prices rose 91.3% from 1997 to 2007 and fell 21.3%, household debt reached 98.4% of GDP and housing starts fell 79%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the early 2000s an American home looked like the safest thing a family could own. Buyers, lenders and the agencies that rated mortgage bonds all built on that, until it stopped being true."
cover:
  image: /assets/images/articles/us-housing-bubble-2008/cover.jpg
  alt: "Aerial view of rows of near-identical houses with red tile roofs along curving streets, stretching across the desert plain towards the skyline of Las Vegas and the mountains behind it."
  credit: "Housing developments on the edge of Las Vegas, Nevada, photo by Lynn Betts, USDA Natural Resources Conservation Service, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:NRCSNV00020_-_Nevada_(5523)(NRCS_Photo_Gallery).jpg"
  position: "50% 55%"
  creator: "Lynn Betts, USDA Natural Resources Conservation Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the late 1990s the United States was in a long boom, with internet shares at the centre of attention. Homes were the quiet part of people's wealth, and a bank that lent against a house rarely had to ask what would happen if prices fell across the whole country. Over the next ten years prices after inflation climbed faster than at any time in the two decades before, and fastest of all in Nevada, Arizona, Florida and California, and lenders found ever easier ways to keep the buying going. Then the climb stopped. This is the story of how a market that was not supposed to fall did fall, and why it brought the banks down with it.

## A Home Was Not Supposed to Lose Value

For a long time American house prices moved slowly. After inflation, prices rose by less than 1% a year in the two decades before 1997. From the late 1990s they started to climb, and they kept climbing for a decade:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

nominal = economics.get_house_prices(countries="United States", quarterly=True)["United States"]
real = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"]

prices = pd.DataFrame({"Nominal": nominal, "After inflation": real})
prices.index = prices.index.astype(str)

# the first tab ends in 2019, the second runs to the end of 2025
to_2025 = prices.loc["1975Q1":"2025Q4"]
prices = prices.loc["1975Q1":"2019Q4"]

# the highest quarter before 2013, the lowest quarter after it and the fall between them
peak_quarter = prices["Nominal"].loc[:"2012Q4"].idxmax()
low_quarter = prices["Nominal"].loc[peak_quarter:].idxmin()
rise = prices["Nominal"].loc[peak_quarter] / prices["Nominal"].loc["1997Q1"] - 1
fall = prices["Nominal"].loc[low_quarter] / prices["Nominal"].loc[peak_quarter] - 1

# the same after inflation
real_peak = prices["After inflation"].loc[:"2012Q4"].idxmax()
real_fall = prices["After inflation"].loc[real_peak:].min() / prices["After inflation"].loc[real_peak] - 1

# where prices stood at the end of 2025 against the nominal and the real peak
nominal_vs_peak = to_2025["Nominal"].loc["2025Q4"] / to_2025["Nominal"].loc[peak_quarter] - 1
real_vs_peak = to_2025["After inflation"].loc["2025Q4"] / to_2025["After inflation"].loc[real_peak] - 1

# both lines with the peak quarter of the nominal index at 100
prices = prices / prices.loc[peak_quarter] * 100
to_2025 = to_2025 / to_2025.loc[peak_quarter] * 100
```
{% endcapture %}
{% include ft-chart.html id="hb-prices" src="/assets/data/article-charts.json" label="Nominal and real house prices in the United States from 1975 to 2019 and from 1975 to 2025, with the first quarter of 2007 at 100" code=code_prices mcp="How did the quarterly OECD house price index of the United States move from the first quarter of 1975 to the fourth quarter of 2025, in nominal terms and after inflation, in which quarter between 1997 and 2012 did it peak, how far did it fall from that peak to its lowest quarter afterwards, and how far above that peak was it in the fourth quarter of 2025?" %}

**Prices nearly doubled in ten years, and then fell for four.**

The fall was the new part. Not once between the mid-1970s and 2006 had the national index been lower than a year before. Lenders, buyers and the agencies that rated mortgage bonds had all lived through thirty years in which a home, on average across the country, did not lose value, and much of the lending of the next years assumed it would stay that way. After inflation, the fall took prices back to where they had been in 2000.

Getting back took a long time. In money, prices passed their old high in 2016. After inflation it took until early 2020, just before the pandemic set off the next rise, which I come back to at the end. In the fourth quarter of 2025 a home cost almost twice as much in money as at the peak of 2007. After inflation it cost close to 30% more than at the high of 2006.

## Buyers Paid More Years of Rent

The simplest test of whether homes have become expensive is to compare them with rents. A rent is what a home is worth to the person who lives in it, with no hope of a gain, so when prices run far ahead of rents, buyers are paying for something else: the price they expect to sell at. In 2003, three years before the peak, Karl Case and Robert Shiller asked recent buyers in four cities what they expected, and many counted on prices rising quickly for the next ten years.[^caseshiller] House prices measured against rents and against incomes:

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

**Rents went up at their usual pace, so almost all of the boom was buyers paying more years of rent for the same home.**

At its height in early 2006 the ratio of prices to rents was about a third above its average of 1975 to 1999. That was well above its earlier high of 1979, which came at the end of a decade of high inflation. Against incomes the boom looked milder and only matched the 1979 high. However, in 1979 a new mortgage cost almost twice as much in interest as in 2005, so the same income carried a far larger loan.

## The Fed Cut Rates and Mortgages Followed

The story of cheap money starts with [the end of the internet bubble](/articles/dot-com-bubble-2000). After technology shares fell and the economy went into recession in 2001, the Federal Reserve cut its interest rate step by step to 1% in the summer of 2003 and kept it there for a year. The rate on a 30-year mortgage came down with it, lower than at any time since Freddie Mac began its survey in 1971:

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

**When the Fed started to raise rates again in 2004, the rate that home buyers paid hardly moved.**

A lower rate means a larger loan for the same monthly payment, which is how cheaper money turned into higher prices. The Fed then raised its rate at every meeting for two years, by more than 4 percentage points in all, and to its own surprise the mortgage rate barely went up. Alan Greenspan, the Fed's chairman, told Congress in early 2005 that this behaviour of the bond market "remains a conundrum".[^greenspan]

These figures can't settle why long-term rates stayed low. The usual explanation is that Asia and the oil exporters had large savings, which were invested in American government and mortgage bonds and kept their yields down.

## Loans for People Who Had Been Turned Away

Low rates explain why people could borrow more, and they did. Households took on debt much faster than the economy grew:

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

**In ten years households added more debt, measured against the size of the economy, than in the twenty years before.**

Even at those low rates, interest and repayments took a growing share of household income. Much of the new lending went to people who could not have had a mortgage before. In 2006 almost a quarter of all new mortgages were subprime loans, made to borrowers with a weak credit record, and most of them were sold on to investors as mortgage bonds.[^fcic] The lender who approved the loan was then no longer the one who lost money when it went wrong. The report of the commission that later investigated the crisis describes how this made lenders less careful.

Many of these loans also had a low 'teaser' rate for the first two or three years and a higher one after that. They worked as long as the borrower could refinance or sell at a higher price before the rate went up. In that sense the loans were themselves a bet that prices would keep rising.

## Builders Stopped First

The first to notice were the builders. Housing starts count the new homes on which work began, and they turned before anything else:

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

**Building fell by four fifths in three years, and the rest of the economy followed.**

The turn came in a clear order. Building, prices after inflation and prices against rents all peaked early in 2006, and prices in money a year later. Unemployment was still low in the spring of 2007, when Ben Bernanke, Greenspan's successor, told Congress that the effect of the problems in the subprime market on the wider economy "seems likely to be contained".[^bernanke] A few days later the subprime lender New Century filed for bankruptcy, and by the end of the year most of the others had failed or been taken over.

It was not contained, because the losses sat in mortgage bonds that banks around the world held with borrowed money. When [Lehman Brothers failed in September 2008](/articles/lehman-brothers-2008-financial-crisis), the trouble in housing had become a crisis of the whole financial system. Unemployment reached 10% a year later. By the time the commission reported, in early 2011, about four million families had lost their homes to foreclosure.[^fcic]

## Then and Now: A Second Boom Without a Bust

During the pandemic prices rose again, and in a single year faster than in any year of the bubble:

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
{% include ft-chart.html id="hb-then-now" src="/assets/data/article-charts.json" label="House prices in the United States from 2015 to 2024 in nominal terms and after inflation, the rate on a new mortgage against the average rate on existing mortgages, and household debt as a percentage of GDP" code=code_then_now mcp="How did the quarterly OECD house price index of the United States move from the first quarter of 2015 to the fourth quarter of 2024, in nominal terms and after inflation, what were the market rate on a new 30-year mortgage and the average rate on outstanding mortgages in each quarter according to the National Mortgage Database, what was total credit to households as a share of GDP over the same quarters, and where did the OECD price-to-rent ratio stand in the first quarter of 2006 and the second quarter of 2022 with its average of 1975 to 1999 at 100?" %}

**This time prices barely fell, because few owners were forced to sell.**

On paper 2022 looked worse than 2006. Prices against rents went higher than at the peak of the bubble, and when [inflation took off in 2021 and 2022 and the central banks answered it](/articles/macroeconomic-indicators-finance-toolkit), the mortgage rate went from under 3% to more than 7%. Yet prices in money dipped for one quarter only.

The difference was the debt. Households owed far less against the size of the economy than in 2007, and the loans were of another kind. Most American mortgages have a rate fixed for 30 years, and in early 2022 about two thirds of them cost less than 4%. For these owners the payment didn't go up, so few had to sell, and an owner who moved would give up a cheap loan. My reading is that this kept homes off the market and prices up, but these figures only show the rates and the prices.

For anyone judging a housing market, a high price against rents is a poor warning by itself, since it was higher in 2022 than in 2006 and nothing like 2008 followed. A fall in house prices becomes a banking problem when owners are forced to sell and lenders lose money on what is left, and the debt figures showed years ahead that this could happen.

[^greenspan]: [Alan Greenspan, testimony to Congress, 16 February 2005](https://www.federalreserve.gov/boarddocs/hh/2005/february/testimony.htm){:target="_blank"}
[^bernanke]: [Ben Bernanke, testimony to Congress, 28 March 2007](https://www.federalreserve.gov/newsevents/testimony/bernanke20070328a.htm){:target="_blank"}
[^fcic]: [Financial Crisis Inquiry Commission, The Financial Crisis Inquiry Report, January 2011](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}
[^caseshiller]: [Karl Case and Robert Shiller, Is There a Bubble in the Housing Market?, Brookings Papers on Economic Activity, 2003](https://www.brookings.edu/articles/is-there-a-bubble-in-the-housing-market/){:target="_blank"}

### Data and method

**Source:** the OECD's quarterly analytical house price indicators for the United States (nominal and real house prices, rents, price-to-rent and price-to-income), 1975 to 2025, and its monthly long-term interest rate, 2000 to 2009; Freddie Mac's Primary Mortgage Market Survey, weekly, 1975 to 2024; the Bank for International Settlements' policy rates, total credit to households and debt service ratios, 1975 to 2024; the Census Bureau's housing starts, 1990 to 2015; the unemployment rate of the Bureau of Labor Statistics, 2000 to 2015; and the National Mortgage Database of the Federal Housing Finance Agency, 2015 to 2024.

**How the series is built:** the house price index is a seasonally adjusted national average, and the real index divides it by the prices of consumer spending. The rent index is the rent component of the consumer price index. The mortgage rate is what lenders offer on a 30-year fixed-rate loan to a borrower with good credit and a 20% down payment. Household debt counts every loan a household owes, whoever the lender is.

**What I did to it:** I rebased house prices to the first quarter of 2007, their highest quarter before 2013, and to the fourth quarter of 2019 for the later episode, the two ratios to their average of 1975 to 1999, and prices and rents to the first quarter of 1997. I averaged the weekly mortgage rate per month and took the policy rate on the last day of each month. The loan that a fixed monthly payment can carry at two mortgage rates comes from the standard annuity formula for 360 monthly payments.

**Limits:** a national average hides that prices in Nevada, Arizona, Florida and California rose and fell far more, and that large parts of the country had no boom. The index used here follows homes with a standard mortgage. Indices that include homes bought with subprime and very large loans, such as the S&P CoreLogic Case-Shiller index, show a larger rise and a larger fall. The mortgage rate is the rate for a good borrower, so it says nothing about what subprime borrowers paid. Nothing here comes from the accounts of the banks or from the mortgage securities. The subprime figures and the number of foreclosures are taken from the report of the Financial Crisis Inquiry Commission in the sources.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Financial Crisis Inquiry Commission, "[The Financial Crisis Inquiry Report](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}" (January 2011), the official account of the lending, the securities and the failures that followed. Karl Case and Robert Shiller, "[Is There a Bubble in the Housing Market?](https://www.brookings.edu/articles/is-there-a-bubble-in-the-housing-market/){:target="_blank"}" (Brookings Papers on Economic Activity, 2003), written three years before the peak, with a survey of what buyers expected prices to do.

{% include ft-charts-script.html %}
