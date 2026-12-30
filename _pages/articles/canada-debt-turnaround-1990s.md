---
title: "Canada's 1990s Debt Turnaround: From Deficit to Surplus"
seo_title: "Canada Debt Reduction in the 1990s: How the 1995 Budget Worked"
date: 2036-10-07 15:00:00 +0200
last_modified_at: 2036-10-07
permalink: /articles/canada-debt-turnaround-1990s
excerpt: "In February 1995 Canada's finance minister cut the spending of federal departments by almost a fifth. Three years later the budget was in surplus, and the federal debt, about 65% of GDP at its peak, was more than halved by 2007."
description: "Canada's debt reduction in the 1990s explained: how Paul Martin's 1995 budget turned deficits of 9% of GDP into a surplus and halved the federal debt by 2007."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the winter of 1995 Canada was borrowing for the interest on its own debt, and lenders had started to ask for more. Its finance minister answered with a budget built almost entirely on spending cuts."
cover:
  image: /assets/images/articles/canada-debt-turnaround-1990s/cover.jpg
  alt: "Seven men in dark suits stand in a row in a courtyard with trees and a brick wall behind them: the finance ministers of the G7 with US Treasury Secretary Robert Rubin in the middle and Canada's Paul Martin on the far right, Washington, October 1998."
  credit: "Robert Rubin meets with the G7 ministers at the Blair House, 3 October 1998, US Department of the Treasury, public domain (Wikimedia Commons, resized and cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Robert_Rubin_meets_with_the_G7_ministers_at_the_Blair_house.jpg"
  position: "50% 45%"
  creator: "US Department of the Treasury"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 27 February 1995 Paul Martin, Canada's finance minister, stood up in the House of Commons and told the country that "the debt and deficit are not inventions of ideology. They are facts of arithmetic. The quicksand of compound interest is real."[^speech] He then cut the spending of federal departments by almost a fifth over three years, said that some 45,000 public service jobs would go and reduced what Ottawa paid the provinces for health, education and welfare. Six weeks later Moody's downgraded Canada's debt anyway.[^moodys]

How did a country that had run a deficit every year since the mid-1970s get to a surplus within three years? Mostly by spending less: the share of the economy that governments collected hardly changed, while their spending fell by about a tenth of GDP. Strong growth and falling interest rates did the rest, and the federal debt fell from about 65% of GDP to about 30% in a decade. It matters for any country with a high debt, because it shows what has to come together for a debt ratio to fall in peacetime: a surplus before interest, growth and lower interest rates. I follow it in the government finance data of the Global Macro Database and the OECD's 10-year bond yields, 1965 to 2025.

## Twenty Years of Deficits Left Interest Eating the Budget

The deficits started in the mid-1970s, when the oil shock and slower growth met spending programmes built for the faster growth of the 1960s. Taken together, the federal government, the provinces and the local governments ran a deficit in every year from 1975 to 1996, and it was largest when recessions hit in the early 1980s and early 1990s:

{% capture code_balance %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="2005-12-31")

balance = economics.get_government_deficit_to_gdp_ratio(countries="Canada")
balance = balance.loc["1965":"2000"]

interest = economics.get_government_interest_expenditure_to_revenue_ratio(countries="Canada")
interest = interest.loc["1990Q4":"2005Q4"]
```
{% endcapture %}
{% include ft-chart.html id="cdt-balance" src="/assets/data/article-charts.json" label="Budget balance of all levels of government in Canada as a share of GDP, yearly from 1965 to 2000, and interest paid as a share of government revenue, quarterly from 1990 to 2005" code=code_balance mcp="According to the Global Macro Database, what was the government budget balance of Canada as a percentage of GDP in each year from 1965 to 2000, and what share of government revenue went to interest in each quarter from 1990 to 2005?" %}

**In 1992 the deficit reached about 9% of GDP.**

Every year of borrowing added to the debt, and every addition to the debt added to the interest bill. By the early 1990s about a fifth of all the revenue Canadian governments collected went straight to their lenders. That is the compound interest Martin talked about: part of each new deficit was only there to pay the interest on the old ones. The recession of 1990 and 1991 made it worse, as tax revenue fell and spending on unemployment insurance rose.

The new Liberal government of Jean Chrétien, elected in the autumn of 1993, promised to bring the deficit down to 3% of GDP within three years. Its first budget, in 1994, made only a start, and before the second one the bond market made the case for going further.

## Lenders Asked Canada to Pay More Than America

A government that borrows a lot from abroad depends on the price those lenders ask. The simplest way to see that price is to compare the yield on Canada's 10-year bonds with the yield on American ones, the closest market to compare it with. The gap is what investors asked on top for lending to Canada:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries=["Canada", "United States"], period="monthly")

# the gap in percentage points: what Canada paid above the United States
gap = yields["Canada"] - yields["United States"]
gap_1990s = gap.loc["1990-01":"2000-12"]
```
{% endcapture %}
{% include ft-chart.html id="cdt-yield" src="/assets/data/article-charts.json" label="10-year government bond yield of Canada minus that of the United States, monthly from 1990 to 2000 and from 1990 to 2025" code=code_yield mcp="According to the OECD, what were the 10-year government bond yields of Canada and the United States in each month from January 1990 to December 2025, and how much higher or lower was the Canadian yield in each month?" %}

**Through 1995 Canada paid between about 1.4 and 1.8 percentage points more than the United States to borrow for ten years.**

The winter of 1994 and 1995 was a bad time to be a heavy borrower. American rates had jumped during the year ([the bond market crash of 1994](/articles/bond-market-crash-1994)), and in December the Mexican peso collapsed after a devaluation that investors had not seen coming ([the Tequila crisis](/articles/tequila-crisis-1994)). Investors started to look harder at every government that needed a lot of foreign money, and Canada was one of them. When Moody's cut its rating in April, the Department of Finance put out a statement that it disagreed. Next to that, there was Quebec. On 30 October 1995 the province voted on leaving Canada, and the No side won with 50.58% of the vote.[^referendum] The gap only started to close after the vote, and then it closed quickly.

By the end of 1996 Canada borrowed for ten years at about the same rate as the United States, and from then on it often paid less. The lower rates fed back into the budget, because every bond that came due could be refinanced more cheaply. In December 2025 Canada paid 3.39% for ten years and the United States 4.14%, about three quarters of a point less.

## The Cuts Came From Spending, Not Taxes

The 1995 budget delivered about $29 billion of savings over three years, of which $25 billion came from spending and only a small part from higher taxes.[^speech] It came out of a year-long review of the programmes of every federal department, which asked of each one whether Ottawa should still be doing it. Business subsidies were to fall by more than half, the old subsidies for shipping grain and freight were ended, and the railway CN was put up for sale. The transfers for provinces' health, education and welfare were folded into one block, the Canada Health and Social Transfer, from 1996, and the cash in it was cut.[^chst] Unemployment insurance was tightened and renamed Employment Insurance the same year.

The provinces had deficits of their own and cut as well, so the shift shows up across all levels of government:

{% capture code_spend %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2007-12-31")

revenue = economics.get_government_revenue_to_gdp_ratio(countries="Canada")
spending = economics.get_government_expenditure_to_gdp_ratio(countries="Canada")
revenue = revenue.loc["1985":"2007"]
spending = spending.loc["1985":"2007"]
```
{% endcapture %}
{% include ft-chart.html id="cdt-spend" src="/assets/data/article-charts.json" label="Government revenue and spending of Canada as a share of GDP, all levels of government, yearly from 1985 to 2007" code=code_spend mcp="According to the Global Macro Database, what were government revenue and government expenditure of Canada as a percentage of GDP in each year from 1985 to 2007?" %}

**Spending fell from about 52% of GDP in 1992 to about 41% in 2000, while revenue stayed close to 43%.**

The two lines meet in 1997, when Canadian governments together took in as much as they spent, and the federal budget showed a surplus for the fiscal year that ended in March 1998. Part of the fall in spending came on its own: as the economy grew, the same budget was a smaller share of a larger GDP, and lower rates cut the interest bill. Next to that, federal programme spending really fell in dollars, from about $120 billion in the year before the budget to a planned $108 billion three years later, which rich countries rarely manage in peacetime.

The cuts were felt in the provinces, which had to run hospitals, schools and welfare on less federal money, and by the public servants who lost their jobs. Even so, the government was re-elected in 1997. I think the way Martin did it helped: the deficit was presented as a national problem with a deadline, and the budgets rested on what he called very prudent economic assumptions, so the targets were met and then beaten.

## The Federal Debt Was Halved in About a Decade

With the budget in surplus and the economy growing, the federal debt shrank against GDP year after year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2024-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries="Canada", level="central")
debt_to_2008 = debt.loc["1970":"2008"]
debt_to_2024 = debt.loc["1970":"2024"]

# the same debt in millions of Canadian dollars
debt_dollars = economics.get_government_debt(countries="Canada", level="central")
```
{% endcapture %}
{% include ft-chart.html id="cdt-debt" src="/assets/data/article-charts.json" label="Federal government debt of Canada as a share of GDP, yearly from 1970 to 2008 and from 1970 to 2024" code=code_debt mcp="According to the Global Macro Database, what was the debt of Canada's central government as a percentage of GDP in each year from 1970 to 2024?" %}

**From about 65% of GDP in 1996 the federal debt fell to about 30% in 2007.**

Only a small part of that came from paying debt back. In dollars the federal debt fell by about a sixth between 1996 and 2007, while the economy it is measured against kept growing. That is how most countries have brought a high debt down in peacetime (see [how wars built government debt and peace took it down](/articles/history-of-government-debt)), and it only works while the budget does not add new debt faster than the economy grows.

The financial crisis of 2008 and the pandemic of 2020 pushed the ratio back up, to about 61% in 2020. In 2024, the last year in the data, the federal debt was about 52% of GDP, still below the peak of 1996.

## Then and Now: Jamaica Halved Its Debt the Slow Way

Canada's turnaround was helped by an economy that grew fast and by interest rates that fell around the world. Jamaica showed in the 2010s that a heavy debt can also be halved without much growth, but only with years of large surpluses. After decades of borrowing, its central government owed about one and a half times the size of its economy in 2012. In May 2013 the IMF lent it about $930 million under a four-year programme,[^imf] and the government kept its budget before interest in a surplus of more than 6% of GDP a year for over a decade.[^jamaica] Set side by side from each country's peak, the two debt ratios fell in much the same way:

{% capture code_jamaica %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2024-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=["Canada", "Jamaica"], level="central")

# twelve years from each country's peak: Canada from 1996, Jamaica from 2012
canada = debt["Canada"].loc["1996":"2008"].reset_index(drop=True)
jamaica = debt["Jamaica"].loc["2012":"2024"].reset_index(drop=True)
```
{% endcapture %}
{% include ft-chart.html id="cdt-jamaica" src="/assets/data/article-charts.json" label="Central government debt of Jamaica from 2012 to 2024 and of Canada from 1996 to 2008 as a share of GDP, by years from each country's peak" code=code_jamaica mcp="According to the Global Macro Database, what was the debt of the central government of Canada as a percentage of GDP in each year from 1996 to 2008, and of Jamaica in each year from 2012 to 2024?" %}

**Jamaica's central government debt fell from about 147% of GDP in 2012 to about 70% in 2024, a little over half, as Canada's had from 1996 to 2007.**

The difference is in how. Canada's economy grew fast enough to carry much of the work, so after a few years of deep cuts, steady surpluses and growth kept the debt ratio falling. Jamaica's economy grew slowly, and the 2020 pandemic set it back, so the surpluses had to do nearly all of it and had to be kept up year after year. For a country with a high debt, the series I would watch are the budget balance before interest, nominal growth against the interest rate the government pays on its debt, and the gap between its bond yields and those of a comparable neighbour. In 1995 Canada was on the wrong side of all three, and by 2000 it was on the right side of all of them.

[^speech]: [Department of Finance Canada, Budget Speech, Paul Martin, 27 February 1995](https://www.budget.canada.ca/archives/budget95/speech/speech.pdf){:target="_blank"}
[^moodys]: [Department of Finance Canada, Minister of Finance disagrees with Moody's assessment of Canada's fiscal prospects, news release 95-033, 12 April 1995](https://bac-lac.wayback.archive-it.org/web/20061130003936/http://www.fin.gc.ca/news95/95-033e.html){:target="_blank"}
[^referendum]: [Élections Québec, 1995 referendum on Québec's accession to sovereignty](https://www.electionsquebec.qc.ca/en/results-and-statistics/1995-referendum-on-quebecs-accession-to-sovereignty/){:target="_blank"}
[^chst]: [Department of Finance Canada, History of Health and Social Transfers](https://www.canada.ca/en/department-finance/programs/federal-transfers/history-health-social-transfers.html){:target="_blank"}
[^imf]: [IMF, Press Release No. 13/150, IMF Executive Board approves US$932.3 million arrangement under the Extended Fund Facility for Jamaica, 1 May 2013](https://www.imf.org/external/np/sec/pr/2013/pr13150.htm){:target="_blank"}
[^jamaica]: [IMF, Finance & Development, Debt reduction lessons from Jamaica, March 2026](https://www.imf.org/en/publications/fandd/issues/2026/03/debt-reduction-lessons-from-jamaica){:target="_blank"}

### Data and method

**Source:** the budget balance, revenue, spending and government debt of Canada and Jamaica are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly. The interest paid as a share of revenue is quarterly from the end of 1990. The 10-year government bond yields of Canada and the United States are monthly averages from the OECD's long-term interest rates.

**How the series is built:** the budget balance, revenue and spending cover all levels of government together: federal, provincial and local governments and the public pension plans. The debt is the gross debt of the central government, in Canada the federal government, as a share of nominal GDP. All of it is by calendar year, while Canada's federal budget runs from April to March.

**What I did to it:** the yield gap is the Canadian yield minus the American one, in percentage points. For the comparison with Jamaica I set both debt ratios side by side by years from their peak, 1996 for Canada and 2012 for Jamaica, and kept twelve years of each.

**Limits:** the general government debt of Canada also counts the provinces and the liabilities of the public pension plans, and on that measure the ratio in 2024 was higher than in 1996; the federal measure follows the budget the article is about. The data shows the timing of the turnaround, not how much of it came from the cuts and how much from growth and lower rates.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the OECD's interest rates directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Paul Martin's [Budget Plan of 27 February 1995](https://www.budget.canada.ca/archives/budget95/binb/brief.pdf){:target="_blank"}, the Department of Finance's own summary of the cuts. Karl Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen, "[The Global Macro Database: A New International Macroeconomic Dataset](https://www.nber.org/papers/w33714){:target="_blank"}" (NBER Working Paper 33714, 2025), on how the government finance series are put together.

{% include ft-charts-script.html %}
