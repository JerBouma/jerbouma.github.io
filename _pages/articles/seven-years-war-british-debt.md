---
title: "The Seven Years' War and British Debt: £67 Million at 4%"
date: 2031-05-20 15:00:00 +0200
last_modified_at: 2031-05-20
permalink: /articles/seven-years-war-british-debt
excerpt: "Britain's public debt went from £77.2 million in 1755 to £144.2 million in 1763, and the yield on its consols never passed 4%. The tax that was meant to help pay for it in America would have brought in 0.5% of revenue."
description: "The Seven Years' War and British debt in data: debt up from £77.2 million to £144.2 million between 1755 and 1763, a consol yield below 4% and the Stamp Act."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Britain won a war on three continents with borrowed money, and lenders hardly asked more for it. The trouble started afterwards, when the bill had to be divided."
key_points:
  - "Britain's public debt rose from £77.2 million in 1755 to £144.2 million in 1763, which is 1.87 times as much, and from 67.6% to 103.3% of GDP."
  - "Taxes paid for 57% of what the government spent from 1756 to 1763, and the yield on consols went no higher than 4.0%, against 2.9% in the years before the war."
  - "The Stamp Act of 1765 was expected to raise £60,000 a year, about 0.5% of revenue, and the war that followed in America added another £118.9 million to the debt by 1783."
cover:
  image: /assets/images/articles/seven-years-war-british-debt/cover.jpg
  alt: "A painting of a British general in a red coat dying on a battlefield, held by officers under a large flag and dark clouds, with a Native American warrior seated in front and ships on a river in the distance."
  credit: "The Death of General Wolfe, Benjamin West, 1770, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Benjamin_West_005.jpg"
  position: "50% 45%"
  creator: "Benjamin West"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 10 February 1763 the Treaty of Paris ended the Seven Years' War, which Britain had fought against France in Europe, North America and India. At the end of that year the British public debt stood at £144.2 million. In 1755, the last year of peace, it had been £77.2 million.

How did a country of this size pay for such a war, and what did the debt do afterwards? It borrowed most of the extra cost, and lenders went along at a yield that never passed 4%. The hard part came with the peace, when the debt was as large as almost 14 years of government revenue and ministers looked to the American colonies for a contribution. That matters in any period, because cheap borrowing settles how a war is paid for and leaves open who pays the interest in the end. I use the yearly series of the Bank of England's millennium dataset from 1740 to 1785, and the government's revenue and spending from the Global Macro Database from 1750 to 1783.

## The Debt Went From £77 Million to £144 Million in Eight Years

Britain entered the war with a debt that was already large. The War of the Austrian Succession had raised it from £51.2 million in 1739 to £81.1 million in 1748, and the years of peace that followed had taken about £4 million off. The debt in pounds, and on the second tab against the size of the economy:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
    ]
)
data.index = data.index.astype(str).astype(int)
data.columns = ["Debt", "Debt to GDP"]
data = data.loc[1739:1775]

# millions of pounds, and the ratio as a fraction
times_as_much = data["Debt"][1763] / data["Debt"][1755]
added = data["Debt"][1763] - data["Debt"][1755]
ratio_before, ratio_after = data["Debt to GDP"][1755], data["Debt to GDP"][1763]
highest_ratio = data["Debt to GDP"].loc[1755:1765].idxmax(), data["Debt to GDP"].loc[1755:1765].max()
```
{% endcapture %}
{% include ft-chart.html id="syw-debt" src="/assets/data/article-charts.json" label="Public debt of Great Britain at the end of each year from 1740 to 1775, in millions of pounds and as a share of nominal GDP" code=code_debt mcp="What were the UK public sector debt in millions of pounds and the UK public sector debt as a share of nominal GDP (measure 1) in each year from 1740 to 1775 according to the Bank of England's millennium of macroeconomic data?" %}

**The debt went from £77.2 million in 1755 to £144.2 million in 1763, which is 1.87 times as much.** The war added £67.0 million in eight years. Against the economy the debt rose from 67.6% of GDP to 103.3%, with a high of 104.2% in 1762.

It was the first time in this dataset that Britain owed more than it produced in a year. The step was also larger than in the war before it, which had added about £30 million. Each war of the century started from the level the last one had left behind, because in the years of peace the debt was carried and hardly paid off.

## Taxes Paid for 57% of the War

A government at war can raise taxes, borrow or do both. The split between the two shows up when spending and revenue are set next to each other, where revenue is what came in from taxes and other income, without the loans:

{% capture code_budget %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")

budget = pd.DataFrame(
    {
        "Spending": economics.get_government_expenditure(countries=["United Kingdom"])["United Kingdom"],
        "Revenue": economics.get_government_revenue(countries=["United Kingdom"])["United Kingdom"],
        "Spending to GDP": economics.get_government_expenditure_to_gdp_ratio(countries=["United Kingdom"])["United Kingdom"],
        "Revenue to GDP": economics.get_government_revenue_to_gdp_ratio(countries=["United Kingdom"])["United Kingdom"],
    }
)
budget.index = budget.index.astype(str).astype(int)
budget = budget.loc[1750:1770]

# millions of pounds
before = budget.loc[1750:1754].mean()
war = budget.loc[1756:1763]
paid_from_revenue = war["Revenue"].sum() / war["Spending"].sum()
gap = war["Spending"].sum() - war["Revenue"].sum()

# what the war cost on top of the spending of 1750 to 1754, and how much of that extra revenue covered
extra_spending = (war["Spending"] - before["Spending"]).sum()
extra_revenue = (war["Revenue"] - before["Revenue"]).sum()
extra_paid_from_revenue = extra_revenue / extra_spending
spending_against_revenue_1761 = budget["Spending"][1761] / budget["Revenue"][1761]
```
{% endcapture %}
{% include ft-chart.html id="syw-budget" src="/assets/data/article-charts.json" label="Government spending and government revenue of Great Britain in each year from 1750 to 1770, in millions of pounds and as a share of GDP" code=code_budget mcp="What were the government expenditure and the government revenue of the United Kingdom in each year from 1750 to 1770, in millions of pounds and as a share of GDP, according to the Global Macro Database?" %}

**From 1756 to 1763 the government spent £130.7 million and received £74.2 million, so revenue paid for 57% of it.** The other £56.4 million was borrowed. Spending went from an average of £6.6 million a year between 1750 and 1754 to £21.6 million in 1761, which was 17.3% of GDP and 2.1 times the revenue of that year.

Revenue did rise, from £7.3 million in 1755 to £10.5 million in 1763. Next to the cost of the war that was small. Measured against the peacetime level of 1750 to 1754, the war cost an extra £78.1 million, and extra revenue covered 18% of that. Roughly four fifths of the war itself was paid with loans.

For a finance minister this is a choice with a logic to it. Paying for the war in cash would have meant collecting more than twice as much in tax within a few years. Borrowing spread the cost over the decades after it, as long as lenders were willing.

## The Yield Never Passed 4%

Lenders were willing, and at a low price. Most of the debt was in consols, government annuities without an end date that paid 3% on their face value. Their yield, the 3% divided by the market price, is what the state had to offer on new long-term money. The yield through the war, and on the second tab the amount borrowed in each year:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Consols / long-term government bond yields",
        "Public Sector Net Lending(+)/Borrowing(-)",
        "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)",
    ]
)
data.index = data.index.astype(str).astype(int)
data.columns = ["Consol yield", "Borrowed", "Borrowed to GDP"]

# borrowing with the sign turned around, in millions of pounds
data[["Borrowed", "Borrowed to GDP"]] = -data[["Borrowed", "Borrowed to GDP"]]
war = data.loc[1756:1763]

average_before = data["Consol yield"].loc[1750:1754].mean()
highest = war["Consol yield"].idxmax(), war["Consol yield"].max()
borrowed_in_the_war = war["Borrowed"].sum()
largest_year = war["Borrowed"].idxmax(), war["Borrowed"].max(), war["Borrowed to GDP"].max()
yield_of_1711 = data["Consol yield"][1711]

# a 3% consol is priced at 3 divided by its yield
price_change = average_before / highest[1] - 1
```
{% endcapture %}
{% include ft-chart.html id="syw-yield" src="/assets/data/article-charts.json" label="Yield on British consols as the average of each year from 1750 to 1770, and the amount the government borrowed in each year in millions of pounds" code=code_yield mcp="What were the yield on consols and the public sector net lending or borrowing in millions of pounds in the United Kingdom in each year from 1750 to 1770 according to the Bank of England's millennium of macroeconomic data?" %}

**The yield averaged 2.9% from 1750 to 1754 and reached its wartime high of 4.0% in 1762.** In 1761 the government borrowed £11.3 million, 9.7% of GDP in a single year, and the yield of that year was 3.9%. With the peace of 1763 it fell back to 3.4%.

About one percentage point is a small price for borrowing on that scale. Half a century earlier, in the War of the Spanish Succession, the same state had paid 8.7% in 1711 with a debt below 60% of GDP. By the 1750s lenders had seen the interest arrive on time through several wars, with a tax set aside by Parliament for each loan, and I describe elsewhere [how that arrangement began with the Bank of England's first loan](/articles/founding-of-the-bank-of-england). The data shows the low yield, and the record of paying is my reading of why.

The rise from 2.9% to 4.0% was not free either. Every new loan of those years carried the higher rate, and a consol bought before the war lost about a quarter of its market value on the way.

## The Debt Was Worth Almost 14 Years of Revenue

The peace left the Treasury with a different problem. Lenders were paid out of revenue, so the weight of the debt is best measured against what the government received. The debt divided by one year of revenue:

{% capture code_burden %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

millennium = Economics(start_date="1086-01-01")
data = millennium.get_millennium_of_macroeconomic_data(
    series=["UK Public sector debt", "Consols / long-term government bond yields", "Nominal UK GDP at market prices"]
)
data.index = data.index.astype(str).astype(int)
data.columns = ["Debt", "Consol yield", "GDP"]

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")
revenue = economics.get_government_revenue(countries=["United Kingdom"])["United Kingdom"]
revenue.index = revenue.index.astype(str).astype(int)

# the debt in years of revenue
years_of_revenue = (data["Debt"] / revenue).loc[1750:1775]

# my own sum: the interest on the debt of 1763 at the consol yield of that year
interest_1763 = data["Debt"][1763] * data["Consol yield"][1763]
interest_to_revenue_1763 = interest_1763 / revenue[1763]

# the Stamp Act and the army in America against the revenue of 1765, in millions of pounds
stamp_act_to_revenue = 0.06 / revenue[1765]
army_to_revenue = 0.35 / revenue[1765]

# the twelve years of peace
debt_change = data["Debt"][1775] - data["Debt"][1763]
gdp_growth = data["GDP"][1775] / data["GDP"][1763] - 1
```
{% endcapture %}
{% include ft-chart.html id="syw-burden" src="/assets/data/article-charts.json" label="Public debt of Great Britain divided by the government revenue of the same year, 1750 to 1775" code=code_burden mcp="What were the UK public sector debt in millions of pounds according to the Bank of England's millennium of macroeconomic data and the government revenue of the United Kingdom according to the Global Macro Database in each year from 1750 to 1775?" %}

**The debt was 10.5 times the revenue of the year in 1755 and 13.7 times in 1763.** At the consol yield of 1763 the interest on £144.2 million comes to £4.8 million a year, which is 46% of that year's revenue of £10.5 million. That sum is mine and simplifies, because each loan kept its own rate, but it shows how little was left for the army, the navy and everything else.

This is where the colonies come in. After the war Britain kept an army in North America, at a cost of about £350,000 a year according to the [Lilly Library's account of the Stamp Act](https://collections.libraries.indiana.edu/lilly/exhibitions/exhibits/show/americanhistorydocs/stampact){:target="_blank"}. Parliament had put duties on the colonies' trade in 1764, and on 22 March 1765 it passed the Stamp Act, a duty on legal papers, newspapers and other printed matter in America. Its [text](https://avalon.law.yale.edu/18th_century/stamp_act_1765.asp){:target="_blank"} says the money was meant "towards further defraying the expences of defending, protecting, and securing" the colonies.

The Act was expected to raise £60,000 a year. Against the revenue of 1765 that is about 0.5%, and the army it was meant to help pay for cost about 3.1%. So the tax would not have paid the interest on the debt, and was never meant to. It was a way to keep one new cost of the peace off a budget that had very little room. The colonies resisted it, and Parliament repealed the Act on 18 March 1766 before it had brought in much at all.

The debt meanwhile hardly came down. Between 1763 and 1775 it fell by £5.6 million to £138.6 million. The ratio to GDP did fall, from 103.3% to 83.2%, because the economy grew 17.8% in money terms over those twelve years.

## Then and Now: The American War Added £118.9 Million at a Yield Above 5%

The dispute over taxes ended in a second war, and that one can be set next to the first in the same dataset. Fighting in America started in 1775 and the peace was signed in 1783. The debt in both wars with the last year of peace at 100, and on the second tab the yield:

{% capture code_two_wars %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "Consols / long-term government bond yields",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
    ]
)
data.index = data.index.astype(str).astype(int)
data.columns = ["Debt", "Consol yield", "Debt to GDP"]

# both wars by years since the last year of peace, 1755 and 1775
years = range(9)
debt = pd.DataFrame(
    {
        "1755 to 1763": [data["Debt"][1755 + n] / data["Debt"][1755] * 100 for n in years],
        "1775 to 1783": [data["Debt"][1775 + n] / data["Debt"][1775] * 100 for n in years],
    }
)
consol_yield = pd.DataFrame(
    {
        "1755 to 1763": [data["Consol yield"][1755 + n] for n in years],
        "1775 to 1783": [data["Consol yield"][1775 + n] for n in years],
    }
)

added_in_the_american_war = data["Debt"][1783] - data["Debt"][1775]
ratio_1775, ratio_1783 = data["Debt to GDP"][1775], data["Debt to GDP"][1783]
highest_yield = data["Consol yield"].loc[1775:1783].idxmax(), data["Consol yield"].loc[1775:1783].max()
```
{% endcapture %}
{% include ft-chart.html id="syw-two-wars" src="/assets/data/article-charts.json" label="Public debt of Great Britain by years since the last year of peace, 1755 to 1763 and 1775 to 1783, with the last year of peace at 100, and the consol yield over the same years" code=code_two_wars mcp="What were the UK public sector debt in millions of pounds and the yield on consols in each year from 1755 to 1763 and from 1775 to 1783 according to the Bank of England's millennium of macroeconomic data?" %}

**The debt rose from £138.6 million in 1775 to £257.5 million in 1783, an increase of £118.9 million.** In proportion the two wars were almost the same. Eight years in, the debt stood at 186.7 in the Seven Years' War and at 185.8 in the American war, each against 100 in its last year of peace. The debt ratio went from 83.2% of GDP to 128.4%.

The yield is where they differ. In the first war it went no higher than 4.0%, and in the second it reached 5.2% in 1781. Lenders asked more of a state that started from a higher debt, and my reading is that a war going badly added to it. Set against the £60,000 a year the Stamp Act was meant to bring in, the £118.9 million shows how far the cost of the dispute ran ahead of the sum it began with.

For a professional, both wars point to the same two series. The first is the yield on the government's long debt while it borrows heavily, since a small rise there means lenders expect to be paid as before. The second is the debt against revenue rather than against GDP, because interest is paid out of what the Treasury collects. Britain's yield said in 1763 that the debt could be carried. The 13.7 years of revenue said that somebody would have to pay more tax for it, and the fight over who that would be cost more than the first war had.

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the public sector debt and the debt as a share of nominal GDP from 1739 to 1783, public sector net borrowing and the yield on consols from 1750 to 1783, and nominal GDP for 1763 and 1775. The government's revenue and spending from 1750 to 1783, in pounds and as a share of GDP, are from the Global Macro Database. The dates and wording of the Stamp Act and its repeal are from the texts of the Acts at Yale's Avalon Project, the date of the Treaty of Paris from its text there, and the £60,000 and £350,000 from the Lilly Library of Indiana University.

**How the series is built:** the debt is counted at face value at the end of the year. The yield is that on the 3% perpetual annuities up to 1753 and on consols from 1756, as the average of the year. GDP before 1870 is reconstructed from output per sector. The debt ratio is the dataset's first measure, on the GDP of the United Kingdom within its borders of the time.

**What I did to it:** I turned the sign of net borrowing around, so that a positive number is money borrowed. The change over a war runs from its last year of peace, 1755 and 1775, to the year of the treaty. The extra cost of the war is spending minus the average spending of 1750 to 1754, summed over 1756 to 1763, and the same for revenue. The debt in years of revenue divides a series from one dataset by a series from the other. The interest of 1763 is the debt times the consol yield of that year and is my own sum. The fall in the market value of a consol follows from the yearly average yields of 2.9% and 4.0%.

**Limits:** older counts of the debt differ somewhat. Bastable gives £72.2 million at the start of the war, and a funded debt of £122.6 million with about £14 million of short-term debt at its end. On the dataset's second measure of GDP the debt is 77.4% in 1755 and 118.7% in 1763. Yearly averages hide the lowest prices within a year. The revenue and spending of the eighteenth century are reconstructed from Treasury accounts and do not match the borrowing series to the pound. The data cannot say what the Stamp Act would have raised, since it was repealed within months of taking effect on 1 November 1765.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick O'Brien, "[The political economy of British taxation, 1660-1815](https://ideas.repec.org/a/bla/ehsrev/v41y1988i1p1-32.html){:target="_blank"}" (Economic History Review, 1988), on how much of the eighteenth-century state was paid for with taxes on goods. C. F. Bastable, "[The History of the English Debt](https://www.econlib.org/book-chapters/chapter-bk-vch-iii/){:target="_blank"}" (Public Finance, book V, chapter III), with the debt war by war. The text of "[The Stamp Act, March 22, 1765](https://avalon.law.yale.edu/18th_century/stamp_act_1765.asp){:target="_blank"}" at the Avalon Project of Yale Law School.

{% include ft-charts-script.html %}
