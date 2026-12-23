---
title: "The Seven Years' War and British Debt: £67 Million at 4%"
date: 2033-08-09 15:00:00 +0200
last_modified_at: 2031-05-20
permalink: /articles/seven-years-war-british-debt
excerpt: "Britain fought France on three continents with borrowed money and won. Paying the interest afterwards started a quarrel with its American colonies."
description: "The Seven Years' War and British debt in data: debt up from £77.2 million to £144.2 million between 1755 and 1763, a consol yield below 4% and the Stamp Act."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1750s Britain and France fought over North America, and the war spread to Europe and India. Britain won it with borrowed money, and the trouble started when the bill had to be divided."
cover:
  image: /assets/images/articles/seven-years-war-british-debt/cover.jpg
  alt: "A painting of a British general in a red coat dying on a battlefield, held by officers under a large flag and dark clouds, with a Native American warrior seated in front and ships on a river in the distance."
  credit: "The Death of General Wolfe, Benjamin West, 1770, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Benjamin_West_005.jpg"
  position: "50% 45%"
  creator: "Benjamin West"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1754 Britain and France both claimed the upper Ohio valley, the land west of the American colonies. A force of colonial troops under a young lieutenant colonel, George Washington, tried to push the French out and was beaten.[^war] The Duke of Newcastle, who led the British government, wanted a quick strike in return. Within two years the quarrel had grown into a war that was fought in North America, Europe, the Caribbean and India. It became known as the Seven Years' War.

Britain came out of it as the winner. Its armies took Quebec in 1759, and the conquest of Canada was complete when Montreal surrendered in September 1760.[^amherst] The Treaty of Paris of 1763 gave Britain all French land east of the Mississippi as well as Spanish Florida.[^war] The war had also been enormously expensive, and most of it was paid with borrowed money. This is the story of how Britain raised that money, what lenders asked for it and why the bill ended in a quarrel with its own colonies. I follow it in the yearly series of the Bank of England's millennium dataset from 1740 to 1783, and the government's revenue and spending from the Global Macro Database.

## Britain Went to War Already in Debt

Britain was no stranger to borrowing for a war. The War of the Austrian Succession, which ended in 1748, had raised the debt by more than half, and in the few years of peace after it hardly any of that was paid back. From there the debt climbed with every year of fighting:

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

**By the end of the war the debt had almost doubled, and for the first time in this dataset Britain owed more than it produced in a year.**

Each war of the century started from the level the last one had left behind. In peacetime Britain mostly just carried the debt: the interest was paid every year and only a little of the loans themselves was repaid. That only worked as long as people were willing to hold the debt.

## Taxes Rose, Spending Ran Far Ahead

A government at war can raise taxes, borrow or do both. Britain did raise taxes, and its revenue, what came in from taxes and other income, grew by more than two fifths during the war. Spending grew far faster, with an army and a navy fighting on several continents at once:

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

**About four fifths of what the war added to spending was paid with loans.**

For a finance minister the borrowing made sense. Paying for the war in cash would have meant more than doubling taxes within a few years. Borrowing spread the cost over the decades after the war, and taxes only had to cover the interest, as long as lenders kept lending.

## Lenders Hardly Asked More

Most of the debt was in consols, government loans without an end date that paid 3% a year on their face value. Their yield is the £3 a year paid on every £100 of face value, divided by the price at which that £100 traded. It shows what the government had to offer for new money. While the government borrowed more each year, that rate rose only a little:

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

**At the height of the borrowing, lenders asked about one percentage point more than before the war.**

That is a small price for borrowing on this scale. Half a century earlier, in the War of the Spanish Succession, the same state had paid more than twice as much. By the 1750s lenders had seen the interest arrive on time through several wars, with a tax set aside by Parliament for each loan. I describe elsewhere [how that arrangement began with the Bank of England's first loan](/articles/founding-of-the-bank-of-england). The data shows the low yield, and the record of paying is my reading of why.

For those who had lent before the war, the rise in the yield still hurt. A consol bought in the early 1750s had lost about a quarter of its market value by the last years of the fighting.

## The Peace Left a Bill for the Colonies

The peace left the Treasury with a different problem. The interest on the debt had to be paid out of revenue, every year, so the weight of the debt is best measured against what the government received. Measured that way, the war had made the debt far heavier:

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

# the same measure up to 2025: revenue to 2016, the year the millennium data ends,
# then the Global Macro Database's debt to GDP divided by its revenue to GDP
longer = Economics(start_date="1700-01-01", end_date="2016-12-31")
revenue_to_2016 = longer.get_government_revenue(countries=["United Kingdom"])["United Kingdom"].astype(float)
revenue_to_2016.index = revenue_to_2016.index.astype(str).astype(int)
revenue_to_2016[1847] = float("nan")  # less than half the revenue of the years around it

recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
debt_ratio = recent.get_government_debt_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]
revenue_ratio = recent.get_government_revenue_to_gdp_ratio(countries=["United Kingdom"])["United Kingdom"]
debt_ratio.index = debt_ratio.index.astype(str).astype(int)
revenue_ratio.index = revenue_ratio.index.astype(str).astype(int)
years_of_revenue_to_2025 = pd.concat(
    [(data["Debt"] / revenue_to_2016).loc[1750:2016], (debt_ratio / revenue_ratio).astype(float).loc[2017:2025]]
)
debt_to_gdp_2025, revenue_to_gdp_2025 = debt_ratio[2025], revenue_ratio[2025]

# the twelve years of peace
debt_change = data["Debt"][1775] - data["Debt"][1763]
gdp_growth = data["GDP"][1775] / data["GDP"][1763] - 1
```
{% endcapture %}
{% include ft-chart.html id="syw-burden" src="/assets/data/article-charts.json" label="Public debt of Great Britain divided by the government revenue of the same year, 1750 to 1775, and of the United Kingdom from 1750 to 2025" code=code_burden mcp="What were the UK public sector debt in millions of pounds according to the Bank of England's millennium of macroeconomic data and the government revenue of the United Kingdom according to the Global Macro Database in each year from 1750 to 2016, and what were the government debt to GDP ratio and the government revenue to GDP ratio of the United Kingdom in the Global Macro Database from 2017 to 2025?" %}

**By 1763 the debt was as large as almost fourteen years of the government's revenue.**

At the yield of that year the interest alone would have taken almost half of what came in. That is a rough sum of my own, since each loan kept its own rate, but it shows how little was left for the army, the navy and everything else.

This is where the colonies come in. The war in America had been fought partly to protect them, and after the peace Britain kept an army there, at a cost of about £350,000 a year.[^lilly] George Grenville, who led the government, lowered the duties on sugar and molasses that the colonies imported but enforced them far more strictly. In the spring of 1765 Parliament passed the Stamp Act, a duty on legal papers, newspapers and other printed matter in America, with almost no debate.[^taxation] The Act itself said the money was meant "towards further defraying the expences of defending, protecting, and securing" the colonies.[^stamp]

The Act was expected to raise £60,000 a year, about a sixth of what the army cost.[^lilly] It would never have paid the interest on the debt, and it was not meant to. Its aim was to keep one new cost of the peace off a budget that had very little room.

The colonies saw it very differently. They elected no one to Parliament, and many colonists held that Englishmen could only be taxed by representatives of their own choosing.[^lilly] The Virginia House of Burgesses passed resolutions denying Parliament the right to tax the colonies, and in Boston a crowd destroyed the house of the official who was to hand out the stamps. In the autumn delegates from nine colonies met to petition against it. Americans also stopped buying British goods, and with a recession on top of that, British merchants began to lobby for repeal.[^taxation] Parliament repealed the Act in the spring of 1766, within months of it taking effect, because that was easier than enforcing it.

Two and a half centuries later the same measure looks very different. In 2025 the British debt was again about as large as a year's GDP, much as in 1763, but that was only about two and a half years of revenue, because the state collects a far larger share of the economy in taxes than it did then.

## Then and Now: The Second War Cost More to Borrow For

The repeal did not settle the dispute. Fighting broke out in America in 1775 and went on until the peace of 1783, when Britain accepted the independence of the United States. In proportion, the debt grew almost exactly as fast as in the first war:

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

**This time lenders asked for more, and the yield went above 5%.**

The state started this war from a higher debt, and my reading is that a war going badly added to what lenders asked. By the end of the war the debt was worth about nineteen years of revenue, and the colonies whose contribution had started the quarrel were gone.

For a professional, both wars point to the same two series: the yield on the government's long-term debt while it borrows heavily, and the debt compared with its revenue. A small rise in the yield means lenders still expect to be paid as before. In 1763 Britain's yield said that the debt could be carried. The debt compared with revenue said that somebody would have to pay more tax for it, and the fight over who that would be cost more than the Seven Years' War had.

[^war]: [Office of the Historian, US Department of State, the French and Indian War](https://history.state.gov/milestones/1750-1775/french-indian-war){:target="_blank"}
[^amherst]: [Dictionary of Canadian Biography, Jeffery Amherst](https://www.biographi.ca/en/bio/amherst_jeffery_4E.html){:target="_blank"}
[^taxation]: [Office of the Historian, US Department of State, Parliamentary taxation of the colonies](https://history.state.gov/milestones/1750-1775/parliamentary-taxation){:target="_blank"}
[^lilly]: [Lilly Library, Indiana University, the Stamp Act](https://collections.libraries.indiana.edu/lilly/exhibitions/exhibits/show/americanhistorydocs/stampact){:target="_blank"}
[^stamp]: [Avalon Project, Yale Law School, the Stamp Act of 22 March 1765](https://avalon.law.yale.edu/18th_century/stamp_act_1765.asp){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the public sector debt and the debt as a share of nominal GDP from 1739 to 1783, public sector net borrowing and the yield on consols from 1750 to 1783, and nominal GDP for 1763 and 1775. The government's revenue and spending from 1750 to 1783, in pounds and as a share of GDP, are from the Global Macro Database, as are the revenue in pounds up to 2016 and the government debt and revenue as shares of GDP from 2017 to 2025. The dates and wording of the Stamp Act and its repeal are from the texts of the Acts at Yale's Avalon Project, the date of the Treaty of Paris from its text there, the £60,000 and £350,000 from the Lilly Library of Indiana University, the course of the war and the colonial protests from the Office of the Historian of the US Department of State, and the surrender of Montreal from the Dictionary of Canadian Biography.

**How the series is built:** the debt is counted at face value at the end of the year. The yield is that on the 3% perpetual annuities up to 1753 and on consols from 1756, as the average of the year. GDP before 1870 is reconstructed from output per sector. The debt ratio is the dataset's first measure, on the GDP of the United Kingdom within its borders of the time.

**What I did to it:** I turned the sign of net borrowing around, so that a positive number is money borrowed. The change over a war runs from its last year of peace, 1755 and 1775, to the year of the treaty. The extra cost of the war is spending minus the average spending of 1750 to 1754, summed over 1756 to 1763, and the same for revenue. The debt in years of revenue divides a series from one dataset by a series from the other. After 2016, where the Bank of England's dataset ends, it is the Global Macro Database's debt to GDP divided by its revenue to GDP, and I left out 1847, where that database's revenue is less than half that of the years around it. The interest of 1763 is the debt times the consol yield of that year and is my own sum. The fall in the market value of a consol follows from the yearly average yields of 2.9% and 4.0%.

**Limits:** older counts of the debt differ somewhat. Bastable gives £72.2 million at the start of the war, and a funded debt of £122.6 million with about £14 million of short-term debt at its end. On the dataset's second measure of GDP the debt is 77.4% in 1755 and 118.7% in 1763. Yearly averages hide the lowest prices within a year. The revenue and spending of the eighteenth century are reconstructed from Treasury accounts and do not match the borrowing series to the pound. The data cannot say what the Stamp Act would have raised, since it was repealed within months of taking effect on 1 November 1765.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick O'Brien, "[The political economy of British taxation, 1660-1815](https://ideas.repec.org/a/bla/ehsrev/v41y1988i1p1-32.html){:target="_blank"}" (Economic History Review, 1988), on how much of the eighteenth-century state was paid for with taxes on goods. C. F. Bastable, "[The History of the English Debt](https://www.econlib.org/book-chapters/chapter-bk-vch-iii/){:target="_blank"}" (Public Finance, book V, chapter III), with the debt war by war. The text of "[The Stamp Act, March 22, 1765](https://avalon.law.yale.edu/18th_century/stamp_act_1765.asp){:target="_blank"}" at the Avalon Project of Yale Law School.

{% include ft-charts-script.html %}
