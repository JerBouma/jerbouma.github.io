---
title: "Wars Built Government Debt and Peace Took It Down"
seo_title: "History of Government Debt: UK and US Debt to GDP Since 1700"
date: 2029-06-05 15:00:00 +0200
last_modified_at: 2029-06-05
permalink: /articles/history-of-government-debt
excerpt: "The United Kingdom's public debt rose by 392 percentage points of GDP in 73 war years between 1700 and 1945 and fell by 324 points in the other 243 years. The United States shows the same steps, until both debts rose about 60 points between 2007 and 2024 without a large war."
description: "A history of government debt: UK debt to GDP since 1700 and US debt since 1790. Seven wars added 392 points to Britain's ratio, growth and inflation took it down."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For three centuries the British and American governments borrowed in wartime and let the economy outgrow the debt in peacetime. After 2007 both debts rose as in a large war, without one."
key_points:
  - "The public debt of the United Kingdom rose by 392 percentage points of GDP in the 73 years of seven wars between 1700 and 1945, and fell by 324 points in the other 243 years up to 2016."
  - "Between 1822 and 1913 output grew 6.1 times while the debt fell by a fifth. Between 1946 and 1990 prices rose 20 times while the debt grew 6.0 times."
  - "The pattern ended without a large war: between 2007 and 2024 central government debt rose from 42.2% to 100.7% of GDP in the United Kingdom and from 41.8% to 102.7% in the United States."
cover:
  image: /assets/images/articles/history-of-government-debt/cover.jpg
  alt: "A painting of a pale three-masted warship without sails being towed up a calm river by a small dark steam tug with a smoking funnel, under a wide sky with a red and yellow sunset on the right."
  credit: "J. M. W. Turner, The Fighting Temeraire tugged to her last berth to be broken up, 1838, painted in 1839, National Gallery, London, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Fighting_Temeraire,_JMW_Turner,_National_Gallery.jpg"
  position: "30% 75%"
  creator: "J. M. W. Turner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1946 the public debt of the United Kingdom stood at 259% of GDP, the highest value in a series that starts in 1700. In 1700 it had been 20%, and in 1990 it was 23%.

What moves a government's debt over three centuries? In the British series it is war. The 73 war years in it added 392 percentage points to the debt ratio, and the other 243 years took 324 points off again. The ratio is debt divided by GDP, and the debt did most of the moving in wartime while GDP did most of it in peacetime, before 1914 through more output and after 1946 mostly through higher prices. I follow the United Kingdom from 1700 to 2016 with the [Bank of England's millennium dataset](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}, and the federal debt of the United States from 1790 to 2024 with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}.

## Seven Wars Added 392 Points to Britain's Debt Ratio

Britain fought seven large wars between 1700 and 1945 and borrowed for each of them. The debt ratio is the public debt divided by the nominal GDP of the same year. The ratio per year, and on the second tab the yearly changes added up separately for the war years and for all other years:

{% capture code_uk %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series="UK Public sector debt (as a % of nominal GDP: measure 1)"
)
data.index = data.index.astype(str)
debt_to_gdp = data.iloc[:, 0].astype(float).loc["1700":"2016"]

# the first and the last year of each war
wars = {
    "War of the Spanish Succession": (1702, 1713),
    "War of the Austrian Succession": (1740, 1748),
    "Seven Years' War": (1756, 1763),
    "American War of Independence": (1775, 1783),
    "French Revolutionary and Napoleonic Wars": (1793, 1815),
    "First World War": (1914, 1918),
    "Second World War": (1939, 1945),
}
war_year = debt_to_gdp.index.to_series().astype(int).apply(
    lambda year: any(first <= year <= last for first, last in wars.values())
)

# the change in the ratio over each war, from the year before it to its last year
per_war = {name: debt_to_gdp[str(last)] - debt_to_gdp[str(first - 1)] for name, (first, last) in wars.items()}

# the yearly changes added up for the war years and for all other years
change = debt_to_gdp.diff().fillna(0)
in_war_years = change.where(war_year, 0).cumsum()
in_peace_years = change.where(~war_year, 0).cumsum()

peace_years_rising = (change[~war_year] > 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="dh-uk" src="/assets/data/article-charts.json" label="Public debt of the United Kingdom as a share of GDP, 1700 to 2016, and the change in that share in war years and in peace years" code=code_uk mcp="What was the UK public sector debt as a share of nominal GDP (measure 1) in each year from 1700 to 2016 in the Bank of England's millennium of macroeconomic data, and how much did it change over the war years 1702 to 1713, 1740 to 1748, 1756 to 1763, 1775 to 1783, 1793 to 1815, 1914 to 1918 and 1939 to 1945?" %}

**In the 73 war years the ratio rose by 392 percentage points in total, and in the 243 other years it fell by 324.** The two world wars added most, and they were the shortest of the seven.

The First World War added 109 points and the Second 89, against 54 for the 23 years of war with France up to 1815. In the eighteenth century each war added less than that, but the peace in between never lasted long enough.

The four gaps between those wars took between 6 and 18 points off the ratio, each time less than the war before had added. By 1792 the debt was 110.5% of GDP, where it had been 19.0% in 1701.

It took the long peace after Waterloo to bring it down, by 136 points between 1815 and 1913. The way down was uneven. The ratio rose in 89 of the peace years, and after both of the longest wars it went on rising when the fighting was over, to 194% in 1822 and to 186% in 1923, because prices fell and the debt did not.

## Output Grew 6.1 Times After 1822 and Prices Rose 20 Times After 1946

The debt itself was hardly repaid in either of the two long declines. Nominal GDP is output times prices, so a falling ratio can be split into what the debt did, what output did and what prices did. Debt and nominal GDP with 1700 at 100, with output and prices on the second tab:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "Nominal UK GDP at market prices (£mn)",
        "GDP deflator at market prices",
    ]
).astype(float)
data.index = data.index.astype(str)
data.columns = ["Debt", "Nominal GDP", "Deflator"]
data["Real GDP"] = data["Nominal GDP"] / data["Deflator"]
data = data.loc["1700":"2016"]

for first, last in [("1822", "1913"), ("1946", "1990")]:
    change = data.loc[last] / data.loc[first]
    yearly_growth = change ** (1 / (int(last) - int(first))) - 1

    # the share of the fall in the debt ratio that came from output, prices and the debt itself, in logs
    fall = np.log(change["Nominal GDP"]) - np.log(change["Debt"])
    shares = np.log(change[["Real GDP", "Deflator"]]) / fall
    share_debt = -np.log(change["Debt"]) / fall

    # the debt ratio of the last year with the same debt and the prices of the first year
    without_inflation = data["Debt"].loc[last] / (data["Nominal GDP"].loc[first] * change["Real GDP"])
    print(first, last, change, yearly_growth, shares, share_debt, without_inflation)

# as an index with 1700 at 100
index = data[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
index = index / index.loc["1700"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dh-growth" src="/assets/data/article-charts.json" label="Public debt, nominal GDP, real GDP and the GDP deflator of the United Kingdom, 1700 to 2016" code=code_growth mcp="Using the Bank of England's millennium of macroeconomic data, how did the UK public sector debt, nominal UK GDP at market prices and the GDP deflator at market prices change from 1822 to 1913 and from 1946 to 1990?" %}

**Between 1822 and 1913 output grew 6.1 times while the debt fell by a fifth, and between 1946 and 1990 prices rose 20 times while the debt grew 6.0 times.** On the first tab the debt climbs in steps, one for each war, and runs almost flat in between while GDP keeps rising.

In the first decline the price level did nothing for the Treasury. The pound was fixed to gold, and the GDP deflator, the price of everything produced, was 10.1% lower in 1913 than in 1822. Growth of 2.0% a year did the work, and it needed 91 years.

The second decline took 44 years. Output grew 3.4 times in it, or 2.8% a year, which is faster than in the nineteenth century, but the debt grew faster than that. Without the rise in prices the debt of 1990 would have been 458% of GDP.

Who paid depends on the route. After 1822 the bondholders were paid in money that kept its value, and the taxpayers carried the interest for three generations. After 1946 the holders of fixed-rate bonds were repaid in pounds that had lost most of their value.

## The United States Paid Its Debt Off in 1835 and Owed 110.7% of GDP in 1946

The federal debt of the United States shows the same steps from a much lower base. The new government started in 1790 with the debts of the War of Independence, and paid them down in peacetime. The federal debt as a share of GDP per year:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1780-01-01", end_date="2024-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries="United States", level="central")
debt_to_gdp.index = debt_to_gdp.index.astype(str)
debt_to_gdp = debt_to_gdp["United States"].astype(float).loc["1790":"2024"]

civil_war = debt_to_gdp["1866"] - debt_to_gdp["1860"]
first_world_war = debt_to_gdp["1919"] - debt_to_gdp["1916"]
depression = debt_to_gdp["1939"] - debt_to_gdp["1929"]
second_world_war = debt_to_gdp["1946"] - debt_to_gdp["1940"]

# nominal GDP in 1939 against 1929
gdp = economics.get_gross_domestic_product(countries="United States")["United States"].astype(float)
gdp.index = gdp.index.astype(str)
gdp_change = gdp["1939"] / gdp["1929"] - 1
```
{% endcapture %}
{% include ft-chart.html id="dh-us" src="/assets/data/article-charts.json" label="Federal debt of the United States as a share of GDP, 1790 to 2024" code=code_us mcp="What was the central government debt of the United States as a share of GDP in each year from 1790 to 2024 according to the Global Macro Database, in which year was it highest, and in which year was it lowest?" %}

**The ratio fell from 38.1% in 1790 to zero in 1835, and reached its highest value, 110.7%, in 1946.** Every large rise before 1946 but one belongs to a war.

The Civil War lifted the ratio from 1.4% in 1860 to 29.5% in 1866, and the First World War from 6.9% in 1916 to 32.6% in 1919. The exception is the Depression.

Between 1929 and 1939 the ratio went from 14.3% to 39.5%, a rise of 25 points without a war, which is almost as much as the Civil War had added. Here the bottom of the fraction moved as well, because nominal GDP was 10.6% lower in 1939 than in 1929.

The Second World War added 73 points between 1940 and 1946. After that the ratio fell for 28 years, to 27.5% in 1974, with a debt that kept growing in dollars. The rise that follows on the chart, to 57.4% in 1993, came in peacetime.

## Then and Now: From 2007 to 2024 Both Debts Rose About 60 Points Without a Large War

At the end of both series the debt rises as in a war, and none of the wars of those years was on the scale of the seven before. Central government debt in both countries as a share of GDP from 1990 to 2024, with the debt, output and prices of each country after 2007 on the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2024-12-31")
countries = ["United Kingdom", "United States"]

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries=countries, level="central")
debt = economics.get_government_debt(countries=countries, level="central")
nominal_gdp = economics.get_gross_domestic_product(countries=countries)
real_gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True)
deflator = economics.get_gross_domestic_product_deflator(countries=countries)

for country in countries:
    data = pd.DataFrame(
        {
            "Debt to GDP": debt_to_gdp[country],
            "Debt": debt[country],
            "Nominal GDP": nominal_gdp[country],
            "Real GDP": real_gdp[country],
            "Deflator": deflator[country],
        }
    ).astype(float)
    data.index = data.index.astype(str)

    rise = data["Debt to GDP"].loc["2024"] - data["Debt to GDP"].loc["2007"]
    change = data.loc["2024"] / data.loc["2007"]
    yearly_growth = change ** (1 / 17) - 1

    # as an index with 2007 at 100
    index = data[["Debt", "Real GDP", "Deflator"]]
    index = (index / index.loc["2007"] * 100).loc["2007":"2024"]
    print(country, rise, change, yearly_growth)
```
{% endcapture %}
{% include ft-chart.html id="dh-then-now" src="/assets/data/article-charts.json" label="Central government debt of the United Kingdom and the United States as a share of GDP, 1990 to 2024, with debt, real GDP and the GDP deflator of each country from 2007 to 2024" code=code_then_now mcp="Using the Global Macro Database, what was the central government debt of the United Kingdom and of the United States as a share of GDP in each year from 2007 to 2024, and how did the debt in national currency, real GDP and the GDP deflator of each country change between 2007 and 2024?" %}

**Between 2007 and 2024 the ratio rose 58.5 percentage points in the United Kingdom and 60.9 in the United States, to about 100% of GDP in both.** Both started near 42%. In the British series only the two world wars added more.

Most of it came in two bursts, after the banking crisis of 2008 and in the pandemic of 2020. The British ratio rose 32.7 points in the three years to 2010 and another 20.2 in 2020 alone. In the nine years between them it rose another 9.8 points.

The split shows why. The debt became 4.4 times as large in pounds and 5.0 times in dollars, while output grew 20.5% in the United Kingdom and 39.3% in the United States. Prices rose about half in both countries, so nominal GDP roughly doubled and the debt ran far ahead of it.

For anyone who looks at a government's debt, the series to watch is the growth of the debt next to the growth of nominal GDP, and how much of the latter is prices. Between 1946 and 1990 the British debt grew 4.2% a year and nominal GDP 10.1%. Between 2007 and 2024 the debt grew 9.2% a year and nominal GDP 3.7%. Both debts are in the country's own currency, which is what lets growth and inflation work on them at all. A debt that follows the dollar gets no such help, as [Mexico's dollar-linked bills showed in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

That wars are the cause of the earlier rises is my reading of the timing, since the data has the debt per year and not what the money was spent on. The declines after 1822 and 1946 each needed decades in which the economy grew faster than the debt, and up to 2024 neither country had started on one.

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1700 to 2016: public sector debt, its share of nominal GDP, nominal GDP and the GDP deflator. The [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: central government debt of the United States from 1790 to 2024 and of the United Kingdom from 1990 to 2024, with nominal GDP, real GDP and the GDP deflator of both from 2007 to 2024.

**How the series is built:** the British debt is counted at face value and the ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. GDP before 1870 is reconstructed from output per sector. The American debt is that of the central government, the federal government without states and municipalities, divided by the nominal GDP of the year.

**What I did to it:** a war year is a calendar year between the first and the last year of one of seven wars, 73 years in all, and every other year from 1701 to 2016 counts as peace. The change over a war runs from the year before it to its last year. Real GDP of the United Kingdom is nominal GDP divided by the deflator. The split between output, prices and the debt is in logarithms, where the three add up exactly, and yearly rates are compound rates between the first and the last year. For the United States I measured each rise from the lowest year before it to the highest year after it.

**Limits:** the list of wars is my choice. Smaller wars, such as the Crimean War and the Boer War, count as peace, and the cost of a war does not stop in its last year. The American budget year ended in June until 1976, so the calendar-year split is not made for the United States. The Global Macro Database's central government debt of the United Kingdom is higher than the Bank of England's public sector debt, 42.2% against 36.7% of GDP in 2007, so the last chart is not a continuation of the first. The dates of the wars, the banking crisis and the pandemic are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barro, "[On the Determination of the Public Debt](https://ideas.repec.org/a/ucp/jpolec/v87y1979i5p940-71.html){:target="_blank"}" (Journal of Political Economy, 1979), the argument for borrowing in a war and spreading the taxes over the peace. Martin Ellison and Andrew Scott, "[Managing the UK National Debt 1694-2018](https://www.aeaweb.org/articles?id=10.1257/mac.20180263){:target="_blank"}" (American Economic Journal: Macroeconomics, 2020), built on a dataset of every bond the government issued. George Hall and Thomas Sargent, "[Interest Rate Risk and Other Determinants of Post-WWII US Government Debt/GDP Dynamics](https://www.aeaweb.org/articles?id=10.1257/mac.3.3.192){:target="_blank"}" (American Economic Journal: Macroeconomics, 2011).

{% include ft-charts-script.html %}
