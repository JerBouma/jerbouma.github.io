---
title: "Irish Property Crash 2008: From Housing Boom to Bailout"
seo_title: "Irish Property Crash 2008 Explained: Housing Boom to Bailout"
date: 2029-12-18 15:00:00 +0100
last_modified_at: 2028-09-12
permalink: /articles/ireland-property-crash-2008
excerpt: "Through the 2000s Ireland borrowed and built, and when house prices fell, the debts of its banks became the debts of the state."
description: "The Irish property crash of 2008 in data: house prices fell 54.3%, unemployment rose from 5.0% to 16.1% and government debt went from 23.7% to 118.9% of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the middle of the 2000s Ireland had a growing economy, cheap loans and a government that owed very little. A few years later it had to ask Europe and the IMF for help."
cover:
  image: /assets/images/articles/ireland-property-crash-2008/cover.jpg
  alt: "Three newly built houses with boarded-up windows stand on bare ground behind a steel gate and a wire fence, under a blue sky."
  credit: "Unfinished housing estate outside Bridgetown, County Wexford, on 14 April 2012, photo by Terence wiki, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:FencedOff_GhostEstate_Bridgetown_Co_Wexford_Apr2012.JPG"
  position: "50% 45%"
  creator: "Terence wiki"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the middle of the 2000s Ireland was one of the success stories of Europe. The 'Celtic Tiger', as the Irish economy had been called since the 1990s, had grown quickly for more than a decade, and the government ran a budget surplus in most years. In the last years of the boom much of that growth came from building and selling homes. This is the story of how it ended, and of how a fall in house prices brought down a state that had hardly any debt of its own.

## Twelve Years in Which Prices Only Rose

The boom started for good reasons. Ireland's population grew by more than a fifth between 1995 and 2007, and when the country joined the euro in 1999 the interest it paid to borrow fell to close to what Germany paid. More people in work and cheaper loans meant more demand for homes, and prices rose year after year. Irish house prices from 1995, with the highest quarter of the boom at 100:

{% capture code_houses %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2025-12-31")

nominal = economics.get_house_prices(countries=["Ireland", "Spain", "United States"], quarterly=True)
real = economics.get_house_prices(countries="Ireland", quarterly=True, inflation_adjusted=True)["Ireland"]
to_income = economics.get_house_prices(countries="Ireland", quarterly=True, measure="price_to_income")["Ireland"]

# Irish prices with the highest quarter of the nominal index up to 2016 at 100
prices_2025 = pd.DataFrame({"Nominal": nominal["Ireland"], "After inflation": real})
prices_2025.index = prices_2025.index.astype(str)
prices_2025 = prices_2025.loc["1995Q1":"2025Q4"]
peak_quarter = prices_2025["Nominal"].loc[:"2016Q4"].idxmax()
prices_2025 = prices_2025 / prices_2025.loc[peak_quarter] * 100

# the first tab stops in 2016, the second runs to the end of 2025
prices = prices_2025.loc[:"2016Q4"]

# the fall from the peak to the lowest quarter after it, and where prices stood at the end of 2025
fall = prices["Nominal"].loc[peak_quarter:].min() / 100 - 1
end_2025 = prices_2025.loc["2025Q4"]

# prices against income per person, with the average of 1995 to 2016 at 100
to_income.index = to_income.index.astype(str)
to_income = to_income.loc["1995Q1":"2016Q4"]
to_income = to_income / to_income.mean() * 100

# the three countries with the first quarter of 1995 at 100
countries = nominal.copy()
countries.index = countries.index.astype(str)
countries = countries.loc["1995Q1":"2016Q4"]
countries = countries / countries.loc["1995Q1"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ie-houses" src="/assets/data/article-charts.json" label="Nominal and real house prices in Ireland from 1995 to 2016 and from 1995 to 2025, house prices against disposable income per person, and nominal house prices in Ireland, Spain and the United States" code=code_houses mcp="How did the quarterly OECD house price index of Ireland move from the first quarter of 1995 to the fourth quarter of 2025, in nominal terms and after inflation, in which quarter up to 2016 did it peak, how far did it fall afterwards and where did it stand in the fourth quarter of 2025 against that peak, what did the price-to-income ratio do from 1995 to 2016, and how do nominal prices in Spain and the United States compare when the first quarter of 1995 is set to 100?" %}

**By the spring of 2007 a home cost almost five times what it had cost in 1995, and over the next six years it lost more than half of that price.**

Incomes had not kept up with these prices. Measured against what people earned, homes had become far more expensive than usual, and buyers closed the gap with larger mortgages. What a family could pay for a house therefore came to depend on how much a bank was willing to lend, and when the banks stopped lending, prices fell back to where they had been in 2000.

The recovery took a long time. Prices started to climb again in 2013 and passed their old peak in 2022. In the last quarter of 2025 they were about a quarter above their 2007 peak, although after inflation they were still about 5% below that peak.

## Ireland Became a Building Site

Rising prices made building pay, and developers borrowed to put up homes and offices across the country. Fixed investment is everything a country spends in a year on homes, offices, roads and machines. As a share of GDP in Ireland, Spain and Germany:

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

**In 2006 almost a third of Irish GDP went into fixed investment, against about a fifth in Germany.**

Much of it was homes, and the jobs followed. Patrick Honohan, governor of the central bank when he reviewed the crisis in 2010, found that construction employed about one in fourteen workers in the mid-1990s and more than one in eight by 2007.[^honohan]

A large part of the economy therefore depended on buyers who kept coming. When they stopped, half-finished estates like the one in the photo above stayed that way, and at the same time the builders lost their jobs, the government lost the tax on each sale and the banks' loans to developers went bad.

## The Banks Borrowed Abroad to Lend at Home

The money for all of this was borrowed, by families for their homes and by developers for their projects. The Bank for International Settlements counts everything households owe, whoever the lender is. Household debt as a share of GDP in Ireland, Spain and the United States:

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
{% include ft-chart.html id="ie-credit" src="/assets/data/article-charts.json" label="Household debt as a percentage of GDP in Ireland, Spain and the United States from 2002 to 2014, and the debt of households and non-financial companies together from 1995 to 2014" code=code_credit mcp="What was total credit to households as a share of GDP in Ireland, Spain and the United States in each quarter from the first quarter of 2002 to the fourth quarter of 2014 according to the BIS, and what was total credit to the private non-financial sector in the same countries from the first quarter of 1995, and what was the current account balance of Ireland as a share of GDP in each year from 2005 to 2007 according to the Global Macro Database?" %}

**In five years Irish households went from owing about half of a year's GDP to owing almost all of it.**

Irish savers did not have that kind of money, so the banks raised it abroad, from other banks and from investors who bought their bonds. In his report Honohan wrote that by early 2008 the banks' net borrowing from the rest of the world, "mainly for property, had jumped to over 60 per cent of GDP".[^honohan]

That made the banks depend on lenders who could leave at short notice. [Mexico had the same weakness in 1994](/articles/tequila-crisis-1994), when foreign investors stopped renewing the government's short-term debt. In Ireland the borrowers were private banks, but when lenders stop lending, a bank is in the same trouble as a government.

## The Builders Lost Their Jobs First

From the summer of 2007 prices slipped, developers could no longer sell what they had built and the building sites went quiet. Unemployment in Ireland from 2000:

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

**Unemployment went from about one worker in twenty in 2007 to about one in six at the end of 2011.**

From the start of 2008 the economy shrank for more than two years without a break. Many people left the country to find work elsewhere, which the unemployment rate doesn't show, since it only counts those who stayed and were looking.

For the government this was the first bill. Fewer people in work meant less income tax and more spending on benefits, and the taxes on property sales disappeared with the sales. In 2008, before the state had put any capital into a bank, the surplus of the boom years had already turned into a deficit.

## One Night in September 2008

The second bill came from the banks. In the middle of September 2008 Lehman Brothers, an American investment bank, collapsed, and banks around the world stopped lending to each other. The Irish banks had funded their property loans with exactly that kind of borrowing.

**Two weeks after Lehman, on the night of 29 September, the Irish government decided to guarantee what its banks owed.**

The guarantee covered the deposits and most other debts of six banks. The commission of investigation under Peter Nyberg later put the sum at €375 billion, "well over twice GNP".[^nyberg] GNP measures a country's income much as GDP does, but leaves out the profits that foreign companies take out of it. The guarantee kept the banks funded. It also meant that whatever the banks lost on their property loans, the state would have to make good.

How much that was became clear over the next two years. In 2009 the government set up NAMA, an agency that took the largest property loans off the banks, and it paid less than half of what they were worth on paper.[^nama] The banks had to take that loss themselves. To absorb it they needed new capital, and most of that came from the state.

## The Banks' Losses Became the State's Debt

By 2011 the state had put about €64 billion of capital into the banks.[^inquiry] Government debt and the budget balance of Ireland from 1995:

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

**Government debt went from less than a quarter of GDP in 2006 to more than the whole of GDP in 2012.**

The deficit was largest in 2010, the year the most money went into the banks. A shrinking economy made the debt ratio worse on its own, since the same debt weighs more against a smaller GDP.

Bond investors had been relaxed about Ireland for a long time, and in 2007 it borrowed at almost the same rate as Germany. By the autumn of 2010 they asked for a far higher rate, and in November of that year Ireland agreed a rescue loan with the European Union and the IMF.[^imf] Part of the rescue money was Ireland's own cash and pension reserves, and a large part was meant for the banks. When the programme ended, in December 2013, Ireland paid less to borrow for ten years than it had in 2007.

## Then and Now: China Built Even More, With Its Own Savings

About fourteen years after the Irish peak, house prices started to fall in China, a far larger economy that had built even more. In 2020 the Chinese authorities limited how much property developers could borrow, with rules known as the 'three red lines'. Late in 2021 China Evergrande, one of the largest developers, warned investors that it might not be able to pay what it owed.[^evergrande] In early 2024 a court in Hong Kong ordered it to be wound up, which means closed down and its assets sold. By then the IMF estimated that property and the activity around it made up about a fifth of the Chinese economy.[^imfchina] Chinese house prices from 2015, with the highest quarter at 100:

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
{% include ft-chart.html id="ie-then-now" src="/assets/data/article-charts.json" label="Prices of newly built homes in China from 2015 to 2024, fixed investment as a percentage of GDP from 2000 to 2024 and debt of households and companies as a percentage of GDP from 2008 to 2024" code=code_then_now mcp="How did the BIS residential property price index of China move from the first quarter of 2015 to the fourth quarter of 2024, in nominal terms and after inflation, in which quarter did it peak, what was gross fixed capital formation as a share of GDP in China from 2000 to 2024, and what was total credit to households and to the private non-financial sector as a share of GDP from the first quarter of 2008 to the fourth quarter of 2024, and what was the current account balance of China as a share of GDP in each year from 2015 to 2024 according to the Global Macro Database?" %}

**Three years after their peak, Chinese prices had fallen about a sixth, less than half as far as Irish prices in the same time.**

The build-up looks familiar. China invested an even larger share of its GDP than Ireland did at its peak, and its households had more than tripled their debt against GDP in the thirteen years before the peak. China, however, lent more to the rest of the world than it borrowed in every year from 2015 to 2024, so its banks lent out the savings of Chinese families and had no foreign lenders who could leave.

My reading is that this is why the Chinese downturn was slow where the Irish one was sudden, but the data can't prove it, and three years is short for a property cycle. The cost did show up in the debt of the Chinese government, which grew by close to a fifth of GDP from 2021 to 2024.

For a country in a property boom I would therefore look past the government's own debt. In Ireland the warnings were in the share of the economy that went into building, in what households owed and in how much the country borrowed from abroad, and all of them had started to rise years before the peak. The government's debt gave no warning at all, because it was at its lowest in the last full year of the boom.

[^honohan]: [Patrick Honohan, The Irish Banking Crisis: Regulatory and Financial Stability Policy 2003-2008, May 2010](https://assets.gov.ie/static/documents/the-irish-banking-crisis-regulatory-and-financial-stability-policy-2003-2008-honohan-r.pdf){:target="_blank"}
[^nyberg]: [Commission of Investigation into the Banking Sector in Ireland, Misjudging Risk, March 2011](https://assets.gov.ie/static/documents/misjudging-risk-causes-of-the-systemic-banking-crisis-in-ireland-nyberg-report.pdf){:target="_blank"}
[^nama]: [NAMA, loan acquisition](https://www.nama.ie/our-work/loan-acquisition){:target="_blank"}
[^inquiry]: [Houses of the Oireachtas, report of the Joint Committee of Inquiry into the Banking Crisis, volume 1, January 2016](https://inquiries.oireachtas.ie/banking/wp-content/uploads/2016/01/02106-HOI-BE-Report-Volume1.pdf){:target="_blank"}
[^imf]: [IMF, press release on the arrangement with Ireland, December 2010](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr10496){:target="_blank"}
[^evergrande]: [China Evergrande, announcement to the Hong Kong stock exchange, 3 December 2021](https://www1.hkexnews.hk/listedco/listconews/sehk/2021/1203/2021120302119.pdf){:target="_blank"}
[^imfchina]: [IMF, People's Republic of China: country report, February 2024](https://www.imf.org/-/media/files/publications/cr/2024/english/1chnea2024002.pdf){:target="_blank"}

### Data and method

**Source:** the OECD's quarterly analytical house price indicators for Ireland, Spain and the United States, 1995 to 2016, and for Ireland up to the fourth quarter of 2025 in the second tab of the first chart, and its monthly long-term interest rates for Ireland and Germany, 2007 to 2014; the Bank for International Settlements' total credit to the non-financial sector, 1995 to 2024, and its residential property prices for China, 2015 to 2024; Eurostat's monthly unemployment rate and quarterly national accounts for Ireland, 2000 to 2016; fixed investment, government debt, the budget balance and the current account as shares of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1995 to 2024.

**How the series is built:** the house price indices are seasonally adjusted national averages, and the real index is deflated with the prices of consumer spending. China's index follows newly built homes in 70 cities, as published by its National Bureau of Statistics. Credit counts every loan and debt security a sector owes, whoever the lender is. Government debt is the gross debt of the whole government at the end of the year.

**What I did to it:** I rebased Irish house prices to the second quarter of 2007, also in the tab that runs to 2025, and Chinese prices to the third quarter of 2021, their highest quarters, the price-to-income ratio to its average of 1995 to 2016 and the three-country comparison to the first quarter of 1995. I added up the budget balances of 2008 to 2012 and subtracted the German from the Irish bond yield. The Irish series on investment and the public finances stop in 2014, because from 2015 Irish GDP is raised by the assets multinational companies moved there.

**Limits:** a national house price index hides that Dublin rose and fell more than the rest of the country, and that some unfinished estates had no buyers at any price. Irish GDP includes the profits of multinational companies, so every ratio to GDP flatters Ireland somewhat, also before 2015. Nothing here comes from the banks' own accounts. The size of the guarantee, the cost of the banks, the terms of the loan and the figures on construction are taken from the reports and filings listed under Sources.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick Honohan, "[The Irish Banking Crisis: Regulatory and Financial Stability Policy 2003-2008](https://assets.gov.ie/static/documents/the-irish-banking-crisis-regulatory-and-financial-stability-policy-2003-2008-honohan-r.pdf){:target="_blank"}" (report to the Minister for Finance, May 2010), on how supervision and financial stability policy failed up to the guarantee. Commission of Investigation into the Banking Sector in Ireland, "[Misjudging Risk: Causes of the Systemic Banking Crisis in Ireland](https://assets.gov.ie/static/documents/misjudging-risk-causes-of-the-systemic-banking-crisis-in-ireland-nyberg-report.pdf){:target="_blank"}" (March 2011), with the lending data per bank. Karl Whelan, "[Ireland's Economic Crisis: The Good, the Bad and the Ugly](https://www.karlwhelan.com/Papers/Whelan-IrelandPaper-June2013.pdf){:target="_blank"}" (Journal of Macroeconomics, 2014), an overview of the boom, the bust and the public finances.

{% include ft-charts-script.html %}
