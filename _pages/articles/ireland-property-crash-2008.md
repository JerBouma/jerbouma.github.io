---
title: "Irish Property Crash 2008: From Housing Boom to Bailout"
seo_title: "Irish Property Crash 2008 Explained: Housing Boom to Bailout"
date: 2027-11-02 15:00:00 +0100
last_modified_at: 2027-10-31
permalink: /articles/ireland-property-crash-2008
excerpt: "Irish house prices fell 54.3% between the second quarter of 2007 and the first quarter of 2013. Government debt went from 23.7% of GDP in 2006 to 118.9% in 2012, because the state had guaranteed what its banks owed."
description: "The Irish property crash of 2008 in data: house prices fell 54.3%, unemployment rose from 5.0% to 16.1% and government debt went from 23.7% to 118.9% of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 2006 Ireland had a budget surplus and a public debt of less than a quarter of GDP. Four years later it needed a loan from the European Union and the IMF."
key_points:
  - "Irish house prices were 4.9 times their level of early 1995 in the second quarter of 2007, and then fell 54.3% to the first quarter of 2013."
  - "Household debt rose from 50.5% of GDP in early 2002 to 93.9% in mid-2007, and unemployment went from 5.0% in June 2007 to 16.1% in December 2011."
  - "Government debt went from 23.7% of GDP at the end of 2006 to 118.9% at the end of 2012, with a deficit of 32.1% of GDP in 2010, the year the largest sums went into the banks."
cover:
  image: /assets/images/articles/ireland-property-crash-2008/cover.jpg
  alt: "Three newly built houses with boarded-up windows stand on bare ground behind a steel gate and a wire fence, under a blue sky."
  credit: "Unfinished housing estate outside Bridgetown, County Wexford, on 14 April 2012, photo by Terence wiki, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:FencedOff_GhostEstate_Bridgetown_Co_Wexford_Apr2012.JPG"
  position: "50% 45%"
  creator: "Terence wiki"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the second quarter of 2007 a home in Ireland cost 4.9 times what it had cost at the start of 1995. By the first quarter of 2013 the price had fallen 54.3%, back to the level of the year 2000.

How does a fall in house prices bring down a state that had a budget surplus and a debt of 23.7% of GDP? It went through the banks. Irish households and developers had borrowed the money for the boom from Irish banks, the banks had borrowed much of it abroad, and on 30 September 2008 the government guaranteed what the banks owed. From then on the losses on property loans were the taxpayer's, and at the end of 2012 the government owed 118.9% of GDP. A low public debt therefore says little about how safe a state is when its banks owe more than twice the national income and have lent most of it against property. I follow the episode with the house prices of the OECD, the credit data of the Bank for International Settlements, Eurostat's unemployment rate and the public finances in the Global Macro Database, from 1995 to 2016, and compare it with China's property downturn from 2021 to the end of 2024.

## House Prices Fell 54.3% in Six Years

The boom ran for twelve years before it turned. It started with good reasons. The population grew from 3.6 million in 1995 to 4.4 million in 2007, and the ten-year interest rate came down from 8.3% in 1995 to 4.7% in 1999, the year Ireland joined the euro. Irish house prices with the peak quarter at 100, against incomes in the second tab and next to Spain and the United States in the third:

{% capture code_houses %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2016-12-31")

nominal = economics.get_house_prices(countries=["Ireland", "Spain", "United States"], quarterly=True)
real = economics.get_house_prices(countries="Ireland", quarterly=True, inflation_adjusted=True)["Ireland"]
to_income = economics.get_house_prices(countries="Ireland", quarterly=True, measure="price_to_income")["Ireland"]

# Irish prices with the highest quarter of the nominal index at 100
prices = pd.DataFrame({"Nominal": nominal["Ireland"], "After inflation": real})
prices.index = prices.index.astype(str)
peak_quarter = prices["Nominal"].idxmax()
prices = prices / prices.loc[peak_quarter] * 100

# the fall from the peak to the lowest quarter after it
fall = prices["Nominal"].loc[peak_quarter:].min() / 100 - 1

# prices against income per person, with the average of the period at 100
to_income.index = to_income.index.astype(str)
to_income = to_income / to_income.mean() * 100

# the three countries with the first quarter of 1995 at 100
countries = nominal.copy()
countries.index = countries.index.astype(str)
countries = countries / countries.loc["1995Q1"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ie-houses" src="/assets/data/article-charts.json" label="Nominal and real house prices in Ireland from 1995 to 2016, house prices against disposable income per person, and nominal house prices in Ireland, Spain and the United States" code=code_houses mcp="How did the quarterly OECD house price index of Ireland move from the first quarter of 1995 to the fourth quarter of 2016, in nominal terms and after inflation, in which quarter did it peak and how far did it fall afterwards, what did the price-to-income ratio do, and how do nominal prices in Spain and the United States compare when the first quarter of 1995 is set to 100?" %}

**The index peaked in the second quarter of 2007 and fell 54.3% to the first quarter of 2013.** After inflation the fall was 51.7%, measured from the real peak a quarter earlier. The low was at the level of the second quarter of 2000, so seven years of price rises were undone, and at the end of 2016 prices were 32.2% below the peak.

The comparison with the two other housing busts of those years shows how far Ireland had gone. With early 1995 at 100, Irish prices stood at 491 at their peak and Spanish prices at 343. The falls that followed were 36.5% in Spain and 21.3% in the United States on the same OECD measure.

Incomes had not kept up with any of this. At the start of 2007 a home cost 48.5% more against disposable income per person than on average between 1995 and 2016. Buyers closed that gap with mortgages, and the price they paid depended on how much a bank was willing to lend.

## Fixed Investment Reached 31.0% of GDP

Rising prices made building pay, and Ireland built. Fixed investment is everything a country spends in a year on homes, offices, roads and machines, and in Ireland much of the growth was homes. Investment as a share of GDP in Ireland, Spain and Germany:

{% capture code_building %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2014-12-31")

# gross fixed capital formation as a share of GDP
investment = economics.get_fixed_investment_to_gdp_ratio(countries=["Ireland", "Spain", "Germany"])
investment.index = investment.index.astype(str)
investment = investment.loc["1995":"2014"]
```
{% endcapture %}
{% include ft-chart.html id="ie-building" src="/assets/data/article-charts.json" label="Fixed investment as a percentage of GDP in Ireland, Spain and Germany, 1995 to 2014" code=code_building mcp="What was gross fixed capital formation as a share of GDP in Ireland, Spain and Germany in each year from 1995 to 2014 according to the Global Macro Database, and in which year did the Irish share peak?" %}

**Irish fixed investment went from 18.1% of GDP in 1995 to 31.0% in 2006, and was down to 16.5% in 2011.** Germany invested 19.5% of GDP in 2006. Spain, with its own housing boom, reached 30.1%.

Karl Whelan's [account of the crisis](https://www.karlwhelan.com/Papers/Whelan-IrelandPaper-June2013.pdf){:target="_blank"} counts 93,000 homes completed in 2006, against 50,000 in 2000 and 19,000 in 1990. That was in a country of 4.4 million people.

The workforce moved with it. The [report of Patrick Honohan](https://assets.gov.ie/static/documents/the-irish-banking-crisis-regulatory-and-financial-stability-policy-2003-2008-honohan-r.pdf){:target="_blank"}, then governor of the central bank, puts the share of workers in construction at about 7% in the early and mid-1990s and at over 13% by 2007. The commission of investigation under Peter Nyberg [found](https://assets.gov.ie/static/documents/misjudging-risk-causes-of-the-systemic-banking-crisis-in-ireland-nyberg-report.pdf){:target="_blank"} that construction output was 20% of GDP at the end of 2005.

A fifth of the economy and an eighth of the jobs therefore depended on buyers who kept coming. When they stopped, half-finished estates like the one in the photo above stayed that way, and the builders' jobs, the tax on each sale and the developer's loan were lost together.

## Household Debt Rose From 50.5% to 93.9% of GDP in Five Years

The money for the homes was borrowed. The Bank for International Settlements counts every loan and debt security that households owe, whoever the lender is. Household debt as a share of GDP in Ireland, Spain and the United States, with the debt of companies added in the second tab:

{% capture code_credit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2014-12-31")
countries = ["Ireland", "Spain", "United States"]

# what households owe as a share of GDP, the Irish series starts in 2002
households = economics.get_credit_to_gdp_ratio(countries=countries, borrowers="households")
households.index = households.index.astype(str)
households = households.loc["2002Q1":"2014Q4"]

# households and non-financial companies together
private = economics.get_credit_to_gdp_ratio(countries=countries, borrowers="private")
private.index = private.index.astype(str)
private = private.loc["1995Q1":"2014Q4"]

# the current account: what the country as a whole borrowed from abroad in a year
current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Ireland")
```
{% endcapture %}
{% include ft-chart.html id="ie-credit" src="/assets/data/article-charts.json" label="Household debt as a percentage of GDP in Ireland, Spain and the United States from 2002 to 2014, and the debt of households and non-financial companies together from 1995 to 2014" code=code_credit mcp="What was total credit to households as a share of GDP in Ireland, Spain and the United States in each quarter from the first quarter of 2002 to the fourth quarter of 2014 according to the BIS, and what was total credit to the private non-financial sector in the same countries from the first quarter of 1995?" %}

**Irish households owed 50.5% of GDP in the first quarter of 2002 and 93.9% in the second quarter of 2007, the quarter in which prices peaked.** Spanish households ended those five years at 81.1% and American households at 97.8%. Ireland had started close to Spain and ended close to the United States.

Irish savers did not have that kind of money, so the banks got it elsewhere. The country as a whole had a small surplus on its current account in 2003, which means it lent a little to the rest of the world, and a deficit of 6.5% of GDP in 2007. Honohan's report shows where that went. At the end of 2003 Irish banks owed the rest of the world a net 10% of GDP, and by early 2008 "borrowing, mainly for property, had jumped to over 60 per cent of GDP".

That made the banks depend on lenders who could leave. [Mexico had the same weakness as a government in 1994](/articles/tequila-crisis-1994), with short-term paper that foreign investors stopped renewing. In Ireland the borrowers were private banks and the paper was deposits and bonds, but the effect of a stop was the same.

## Unemployment Went From 5.0% to 16.1%

The building stopped first, and the jobs went with it. The unemployment rate from 2000 to 2016, with the growth of the economy in the second tab:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2016-12-31")

# the monthly unemployment rate, seasonally adjusted
unemployment = economics.get_unemployment_rate(countries="Ireland")["Ireland"]
unemployment.index = unemployment.index.astype(str)
highest = unemployment.max()
before = unemployment.loc["2000-01":"2007-12"].mean()

# GDP after inflation against the same quarter a year earlier
growth = economics.get_gross_domestic_product_growth(countries="Ireland", year_over_year=True)["Ireland"]
growth.index = growth.index.astype(str)
growth = growth.loc["2000Q1":"2014Q4"]
```
{% endcapture %}
{% include ft-chart.html id="ie-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of Ireland from January 2000 to December 2016, and real GDP growth against a year earlier from 2000 to 2014" code=code_jobs mcp="What was the monthly unemployment rate of Ireland from January 2000 to December 2016 according to Eurostat, in which month was it highest, and how did Irish real GDP grow against the same quarter a year earlier from the first quarter of 2000 to the fourth quarter of 2014?" %}

**Unemployment was 5.0% in June 2007 and 16.1% in December 2011.** Between 2000 and 2007 it had averaged 4.7%. It passed 10% in January 2009, four months after the guarantee, and stayed at or above that level until May 2015.

The economy shrank for nine quarters in a row. From the first quarter of 2008 to the first quarter of 2010 GDP was lower than a year earlier in every quarter, and in the last quarter of 2008 it was 9.6% lower.

For the government this was the first of two bills. Fewer people in work meant less income tax and more benefits, and the taxes on property sales disappeared with the sales. The budget went from a surplus of 2.8% of GDP in 2006 to a deficit of 7.0% in 2008, the year of the guarantee and before the state had put capital into a bank.

## Government Debt Went From 23.7% to 118.9% of GDP

The second bill came from the banks. Government debt and the budget balance from 1995 to 2014, with what investors asked on Irish and German ten-year bonds in the third tab:

{% capture code_debt %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2014-12-31")

# gross government debt and the budget balance as a share of GDP
debt = economics.get_government_debt_to_gdp_ratio(countries="Ireland")["Ireland"]
balance = economics.get_government_deficit_to_gdp_ratio(countries="Ireland")["Ireland"]
state = pd.DataFrame({"Debt": debt, "Budget balance": balance})
state.index = state.index.astype(str)
state = state.loc["1995":"2014"]

# the deficits of 2008 to 2012 added up
deficits = state["Budget balance"].loc["2008":"2012"].sum()

# ten-year government bond yields, monthly average, and the gap between them
yields = economics.get_long_term_interest_rate(countries=["Ireland", "Germany"], period="monthly")
yields.index = yields.index.astype(str)
yields = yields.loc["2007-01":"2014-12"]
gap = yields["Ireland"] - yields["Germany"]
```
{% endcapture %}
{% include ft-chart.html id="ie-debt" src="/assets/data/article-charts.json" label="Government debt and budget balance of Ireland as a percentage of GDP from 1995 to 2014, and ten-year government bond yields of Ireland and Germany from 2007 to 2014" code=code_debt mcp="What were the government debt and the government budget balance of Ireland as a share of GDP in each year from 1995 to 2014 according to the Global Macro Database, and what was the monthly long-term interest rate of Ireland and of Germany from January 2007 to December 2014 according to the OECD?" %}

On the night of 29 September 2008, two weeks after Lehman Brothers failed, the government decided to guarantee the deposits and most other liabilities of six Irish banks. Nyberg's report puts the amount at €375 billion, "well over twice GNP". The guarantee kept the banks funded, and it made their losses the state's problem.

Those losses were large. NAMA, the agency set up to take the property loans off the banks, [paid €31.8 billion for loans of €74 billion](https://www.nama.ie/our-work/loan-acquisition){:target="_blank"}, a discount of 57%. By 2011 the state had put €64.2 billion of capital into the banks, according to the [report of the parliamentary inquiry](https://inquiries.oireachtas.ie/banking/wp-content/uploads/2016/01/02106-HOI-BE-Report-Volume1.pdf){:target="_blank"}.

**Government debt went from 23.7% of GDP at the end of 2006 to 118.9% at the end of 2012.** The deficits of 2008 to 2012 add up to 74.9% of GDP, and the economy was 10.6% smaller in euros in 2012 than in 2007, which raises the ratio on its own.

The deficit of 2010 alone was 32.1% of GDP. An [article in the central bank's Quarterly Bulletin](https://www.centralbank.ie/docs/default-source/publications/quarterly-bulletins/quarterly-bulletin-signed-articles/treatment-of-special-bank-interventions.pdf?sfvrsn=4){:target="_blank"} attributes 20 percentage points of it to support for the banks.

Bond investors took a while to see it coming. In 2007 Ireland paid 0.09 percentage points more than Germany to borrow for ten years. The yield went to 8.22% in November 2010, the month Ireland agreed a loan with the European Union and the IMF, and to 12.45% in July 2011, which was 9.71 points above the German yield.

The [loan](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr10496){:target="_blank"} was €85 billion, of which €17.5 billion was Ireland's own cash and pension reserves, and the inquiry report puts the part meant for the banks at some €35 billion. The IMF arrangement [expired on 15 December 2013](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr13507){:target="_blank"}. In that month Ireland paid 3.48% on ten-year bonds.

## Then and Now: China's House Prices Fell 15.9% in Three Years

Fourteen years after the Irish peak, house prices turned in a much larger economy that had built even more. Chinese house prices from 2015 to 2024, with investment and debt in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2024-12-31")

# prices of newly built homes in 70 cities, with the highest quarter at 100
nominal = economics.get_house_prices(countries="China", quarterly=True)["China"]
real = economics.get_house_prices(countries="China", quarterly=True, inflation_adjusted=True)["China"]
prices = pd.DataFrame({"Nominal": nominal, "After inflation": real})
prices.index = prices.index.astype(str)
prices = prices.loc["2015Q1":"2024Q4"]
peak_quarter = prices["Nominal"].idxmax()
prices = prices / prices.loc[peak_quarter] * 100

# gross fixed capital formation as a share of GDP
investment = economics.get_fixed_investment_to_gdp_ratio(countries="China")["China"]

# what households, and households and companies together, owe as a share of GDP
households = economics.get_credit_to_gdp_ratio(countries="China", borrowers="households")["China"]
private = economics.get_credit_to_gdp_ratio(countries="China", borrowers="private")["China"]
debt = pd.DataFrame({"Households": households, "Households and companies": private})
debt.index = debt.index.astype(str)
debt = debt.loc["2008Q1":"2024Q4"]

# the current account: a surplus means the country lends to the rest of the world
current_account = economics.get_current_account_balance_to_gdp_ratio(countries="China")["China"]
```
{% endcapture %}
{% include ft-chart.html id="ie-then-now" src="/assets/data/article-charts.json" label="Prices of newly built homes in China from 2015 to 2024, fixed investment as a percentage of GDP from 2000 to 2024 and debt of households and companies as a percentage of GDP from 2008 to 2024" code=code_then_now mcp="How did the BIS residential property price index of China move from the first quarter of 2015 to the fourth quarter of 2024, in nominal terms and after inflation, in which quarter did it peak, what was gross fixed capital formation as a share of GDP in China from 2000 to 2024, and what was total credit to households and to the private non-financial sector as a share of GDP from the first quarter of 2008 to the fourth quarter of 2024?" %}

In August 2020 the Chinese authorities put limits on what property developers could borrow, known as the three red lines. On 3 December 2021 China Evergrande, one of the largest developers, [told investors](https://www1.hkexnews.hk/listedco/listconews/sehk/2021/1203/2021120302119.pdf){:target="_blank"} it might not have the funds to meet its obligations, and on 29 January 2024 a Hong Kong court [ordered it to be wound up](https://www.hkexnews.hk/listedco/listconews/sehk/2024/0129/2024012900565.pdf){:target="_blank"}. The IMF's [country report of January 2022](https://www.imf.org/-/media/files/publications/cr/2022/english/1chnea2022001.pdf){:target="_blank"} put its liabilities at over $300 billion, and a [later IMF study](https://www.imf.org/-/media/files/publications/cr/2024/english/1chnea2024002.pdf){:target="_blank"} estimates that property-related activity made up about 20% of Chinese GDP.

**Prices of new homes in 70 Chinese cities peaked in the third quarter of 2021 and were 15.9% lower in the fourth quarter of 2024.** After inflation the fall was 18.0%. Irish prices were 36.4% lower thirteen quarters after their own peak, so the Chinese fall was less than half as fast.

The run-up looks familiar. Chinese fixed investment was 41.4% of GDP in 2021, ten points above the Irish peak, and household debt had gone from 18.5% of GDP in early 2008 to 60.1% in the third quarter of 2021.

What differs is who funded it. China ran a current account surplus in every year from 2015 to 2024, 1.6% of GDP in 2021, so its banks lent out savings from home and had no foreign lenders who could leave. Household debt stood at 60.0% of GDP at the end of 2024, almost exactly where it was at the peak, while in Ireland it kept rising for more than two years against a shrinking economy.

My reading is that this explains why the Chinese downturn was slow where the Irish one was sudden, but the series can't show it, and three years is short for a property cycle. The costs also showed up in another place. Chinese government debt went from 72.1% of GDP in 2021 to 90.4% in 2024.

For a country in a property boom I would therefore look past the government's own debt. The Irish numbers that gave a warning were the share of the economy going into investment, household debt against GDP and the current account, and all three had moved years before the peak. The public debt ratio was the last to move and gave no warning at all, because it was at its lowest in the last full year of the boom.

### Data and method

**Source:** the OECD's quarterly analytical house price indicators for Ireland, Spain and the United States, 1995 to 2016, and its monthly long-term interest rates for Ireland and Germany, 2007 to 2014; the Bank for International Settlements' total credit to the non-financial sector, 1995 to 2024, and its residential property prices for China, 2015 to 2024; Eurostat's monthly unemployment rate and quarterly national accounts for Ireland, 2000 to 2016; fixed investment, government debt, the budget balance and the current account as shares of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1995 to 2024.

**How the series is built:** the house price indices are seasonally adjusted national averages, and the real index is deflated with the prices of consumer spending. China's index follows newly built homes in 70 cities, as published by its National Bureau of Statistics. Credit counts every loan and debt security a sector owes, whoever the lender is. Government debt is the gross debt of the whole government at the end of the year.

**What I did to it:** I rebased Irish house prices to the second quarter of 2007 and Chinese prices to the third quarter of 2021, their highest quarters, the price-to-income ratio to its average of 1995 to 2016 and the three-country comparison to the first quarter of 1995. I added up the budget balances of 2008 to 2012 and subtracted the German from the Irish bond yield. The Irish series on investment and the public finances stop in 2014, because from 2015 Irish GDP is raised by the assets multinational companies moved there.

**Limits:** a national house price index hides that Dublin rose and fell more than the rest of the country, and that some unfinished estates had no buyers at any price. Irish GDP includes the profits of multinational companies, so every ratio to GDP flatters Ireland somewhat, also before 2015. Nothing here comes from the banks' own accounts. The size of the guarantee, the cost of the banks, the terms of the loan and the figures on construction are taken from the documents linked in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick Honohan, "[The Irish Banking Crisis: Regulatory and Financial Stability Policy 2003-2008](https://assets.gov.ie/static/documents/the-irish-banking-crisis-regulatory-and-financial-stability-policy-2003-2008-honohan-r.pdf){:target="_blank"}" (report to the Minister for Finance, May 2010), on how supervision and financial stability policy failed up to the guarantee. Commission of Investigation into the Banking Sector in Ireland, "[Misjudging Risk: Causes of the Systemic Banking Crisis in Ireland](https://assets.gov.ie/static/documents/misjudging-risk-causes-of-the-systemic-banking-crisis-in-ireland-nyberg-report.pdf){:target="_blank"}" (March 2011), with the lending data per bank. Karl Whelan, "[Ireland's Economic Crisis: The Good, the Bad and the Ugly](https://www.karlwhelan.com/Papers/Whelan-IrelandPaper-June2013.pdf){:target="_blank"}" (Journal of Macroeconomics, 2014), an overview of the boom, the bust and the public finances.

{% include ft-charts-script.html %}
