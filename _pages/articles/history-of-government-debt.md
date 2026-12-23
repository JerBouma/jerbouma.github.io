---
title: "Wars Built Government Debt and Peace Took It Down"
seo_title: "History of Government Debt: UK and US Debt to GDP Since 1700"
date: 2031-01-21 15:00:00 +0100
last_modified_at: 2029-06-05
permalink: /articles/history-of-government-debt
excerpt: "For three centuries Britain and the United States borrowed to fight their wars and let the peace that followed wear the debt down, until it rose again after 2007 with no large war to explain it."
description: "A history of government debt: UK debt to GDP since 1700 and US debt since 1790. Seven wars added 392 points to Britain's ratio, growth and inflation took it down."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Every large war Britain and the United States fought was paid for with borrowed money. How they got out from under it again, and why that stopped working, is a story of three centuries."
cover:
  image: /assets/images/articles/history-of-government-debt/cover.jpg
  alt: "A painting of a pale three-masted warship without sails being towed up a calm river by a small dark steam tug with a smoking funnel, under a wide sky with a red and yellow sunset on the right."
  credit: "J. M. W. Turner, The Fighting Temeraire tugged to her last berth to be broken up, 1838, painted in 1839, National Gallery, London, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Fighting_Temeraire,_JMW_Turner,_National_Gallery.jpg"
  position: "30% 75%"
  creator: "J. M. W. Turner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1946 Britain had won its second world war in thirty years, and its government owed about two and a half times what the whole country produced in a year. That was the highest the debt had been since at least 1700, and it was not the first time the country had been in this position. Every large war since the end of the seventeenth century had been paid for in the same way, with borrowed money that was paid back, if at all, over the decades of peace that followed.

The United States did much the same from its first years, starting out with the debts of its War of Independence. How do governments get out from under a debt like that, who pays for it in the end, and does the old pattern still hold? I follow the British public debt from 1700 and the American federal debt from 1790, both measured against the size of the economy that has to carry them.

## Britain Borrowed for Every War

The Bank of England was founded in 1694 to act as the government's banker, mainly to pay for the war against France.[^bank] Britain fought seven large wars between 1700 and 1945, from the War of the Spanish Succession to the Second World War, and borrowed for each of them. The debt ratio is the public debt divided by the value of everything the country produced in the same year. It climbed in steps, one for each war:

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
**The war years added far more to the debt than the years of peace could take off again.** Added together, the war years pushed the debt up by almost four years of output, and all the other years together brought it down by a little over three.

In the eighteenth century the peace never lasted long enough. Each of those wars added less than the two world wars would later, even though the world wars were the shortest of the seven, and each gap between them took off less than the war before had added. By the time of the French Revolution the debt was larger than a year of the country's output, where at the start of the century it had been a fifth of it. It took the war against Napoleon to push it far higher, and the long peace after Waterloo to bring it down.

The way down was not smooth. After the war against Napoleon and after the First World War the ratio went on rising for years once the fighting was over, because prices fell and the debt, fixed in pounds, did not.

## Two Different Ways Down

The debt was hardly repaid in either of Britain's two long declines, the one after Waterloo and the one after 1945. A falling ratio can come from a smaller debt, a larger output or higher prices, since the value of what a country produces is the amount it makes times the prices it sells at. So it matters which of the three moved:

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
**In the nineteenth century the economy grew around a debt that stayed put, and after 1946 rising prices did much of the work.** The first decline ran from 1822 to 1913, the last year before the First World War. It started from a peak, because the peace and the return of the pound to gold in 1821 had pushed prices down and the ratio up. Governments in those years ran budgets that covered the interest and a little more, so the debt fell by about a fifth in pounds.[^budgets] Over those nine decades output grew about six times, and that is what made the debt small. I wrote about the start of that peace in [How Britain Outgrew Its Debt After the Napoleonic Wars](/articles/uk-debt-after-napoleonic-wars).

The second decline, from the end of the Second World War to 1990, worked in another way. Output grew faster than in the nineteenth century, but the debt in pounds also grew, about six times over. What brought the ratio down was inflation, together with rules that kept the interest on government bonds low, a policy economists later called financial repression.[^budgets][^liquidation] Without the rise in prices the debt would have been larger than four years of output by the end of it.

Who paid depends on the route. After 1822 the bondholders were paid in money that kept its value, and taxpayers carried the interest for three generations. After 1946 the people who held fixed-rate government bonds were repaid in pounds that had lost most of what they could buy.

## America Paid Off Its Debt Once

The new federal government started in 1790 with the debts of the War of Independence, which came to more than a third of the young country's output. It paid them down in peacetime, and by 1835 the debt was briefly gone altogether, after years of selling federal land and cutting the budget.[^treasury] It did not stay that way. Measured against the economy, the federal debt has gone up and down many times since:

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
**Up to the 1970s the American debt rose with each large war and fell in the peace after it, with one exception.** The Civil War and the First World War each added more than a quarter of a year's output.[^treasury] The exception is the Great Depression of the 1930s. With no war at all, the ratio rose almost as much as in the Civil War, partly because the government borrowed more and partly because the economy it was measured against was about a tenth smaller at the end of the decade than at the start.

The Second World War took the debt to its highest point, a little over a year's output in 1946. In the almost three decades after it the ratio fell, into the high inflation of the 1970s, while the debt itself kept growing in dollars. That story has its own article, [The US Never Paid Off Its Second World War Debt](/articles/us-debt-after-second-world-war). The rise that follows on the chart, in the 1980s and early 1990s, came in peacetime.

## Then and Now: Two Crises Took the Place of a War

At the end of both series the debt rises as it used to in a large war, yet no war of those years came close in scale to the seven before. This time it was the banking crisis of 2008 and the pandemic of 2020:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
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

    # the share of GDP up to 2025 for the second tab (the British series ends in 2024), and up to 2024 for the first
    debt_to_gdp_latest = data["Debt to GDP"].loc["1990":"2025"]
    data = data.loc[:"2024"]

    rise = data["Debt to GDP"].loc["2024"] - data["Debt to GDP"].loc["2007"]
    change = data.loc["2024"] / data.loc["2007"]
    yearly_growth = change ** (1 / 17) - 1

    # as an index with 2007 at 100
    index = data[["Debt", "Real GDP", "Deflator"]]
    index = (index / index.loc["2007"] * 100).loc["2007":"2024"]
    print(country, rise, change, yearly_growth)
```
{% endcapture %}
{% include ft-chart.html id="dh-then-now" src="/assets/data/article-charts.json" label="Central government debt of the United Kingdom and the United States as a share of GDP, 1990 to 2025, with debt, real GDP and the GDP deflator of each country from 2007 to 2024" code=code_then_now mcp="Using the Global Macro Database, what was the central government debt of the United Kingdom and of the United States as a share of GDP in each year from 2007 to 2025, and how did the debt in national currency, real GDP and the GDP deflator of each country change between 2007 and 2024?" %}
**Between 2007 and 2024 the debt of both countries went from about two fifths of a year's output to about a full year.** In the British series only the two world wars added more. Most of it came in two bursts, in the years after the banks failed and during the pandemic, when governments paid wages and supported businesses while much of the economy was closed.[^treasury]

The same split as before shows why it stuck. The debt became between four and five times as large in pounds and in dollars, while the value of each economy roughly doubled, with prices up by about half. In 2025, the latest year in the data, the federal debt of the United States was about 103% of GDP, slightly higher again than a year earlier. The British central government series ends in 2024, at just over 100%.

For anyone who looks at a government's debt, the thing to watch is how fast the debt grows next to how fast the economy grows in money terms, before inflation is taken out, and how much of that growth is just higher prices. The British and American debts are in each country's own currency, which is what lets growth and inflation work on them at all. A debt tied to another currency gets no such help, as [Mexico's dollar-linked bills showed in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

That wars caused the earlier rises is my own reading of the timing. The data shows the debt year by year, not what the money was spent on. The declines after 1822 and 1946 each needed decades in which the economy grew faster than the debt, and at the end of the data neither country had started on one.

[^bank]: [Bank of England, our history](https://www.bankofengland.co.uk/about/history){:target="_blank"}
[^budgets]: [Economics Observatory, what can we learn from the past about how to pay for a crisis](https://www.economicsobservatory.com/what-can-we-learn-past-about-how-pay-crisis){:target="_blank"}
[^liquidation]: [Carmen Reinhart and Belen Sbrancia, The Liquidation of Government Debt, NBER Working Paper 16893](https://ideas.repec.org/p/nbr/nberwo/16893.html){:target="_blank"}
[^treasury]: [US Treasury, Fiscal Data, America's finance guide: national debt](https://fiscaldata.treasury.gov/americas-finance-guide/national-debt/){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1700 to 2016: public sector debt, its share of nominal GDP, nominal GDP and the GDP deflator. The [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: central government debt of the United States from 1790 to 2025 and of the United Kingdom from 1990 to 2024, the last year it has for the United Kingdom, with nominal GDP, real GDP and the GDP deflator of both from 2007 to 2024.

**How the series is built:** the British debt is counted at face value and the ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. GDP before 1870 is reconstructed from output per sector. The American debt is that of the central government, the federal government without states and municipalities, divided by the nominal GDP of the year.

**What I did to it:** a war year is a calendar year between the first and the last year of one of seven wars, 73 years in all, and every other year from 1701 to 2016 counts as peace. The change over a war runs from the year before it to its last year. Real GDP of the United Kingdom is nominal GDP divided by the deflator. The split between output, prices and the debt is in logarithms, where the three add up exactly, and yearly rates are compound rates between the first and the last year. For the United States I measured each rise from the lowest year before it to the highest year after it. The last chart's second tab runs the same share of GDP up to 2025.

**Limits:** the list of wars is my choice. Smaller wars, such as the Crimean War and the Boer War, count as peace, and the cost of a war does not stop in its last year. The American budget year ended in June until 1976, so the calendar-year split is not made for the United States. The Global Macro Database's central government debt of the United Kingdom is higher than the Bank of England's public sector debt, 42.2% against 36.7% of GDP in 2007, so the last chart is not a continuation of the first. The dates of the wars, the banking crisis and the pandemic are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barro, "[On the Determination of the Public Debt](https://ideas.repec.org/a/ucp/jpolec/v87y1979i5p940-71.html){:target="_blank"}" (Journal of Political Economy, 1979), the argument for borrowing in a war and spreading the taxes over the peace. Martin Ellison and Andrew Scott, "[Managing the UK National Debt 1694-2018](https://www.aeaweb.org/articles?id=10.1257/mac.20180263){:target="_blank"}" (American Economic Journal: Macroeconomics, 2020), built on a dataset of every bond the government issued. George Hall and Thomas Sargent, "[Interest Rate Risk and Other Determinants of Post-WWII US Government Debt/GDP Dynamics](https://www.aeaweb.org/articles?id=10.1257/mac.3.3.192){:target="_blank"}" (American Economic Journal: Macroeconomics, 2011).

{% include ft-charts-script.html %}
