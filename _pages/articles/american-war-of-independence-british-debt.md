---
title: "The American Revolutionary War and British Debt"
date: 2034-01-31 15:00:00 +0100
last_modified_at: 2034-01-31
permalink: /articles/american-war-of-independence-british-debt
excerpt: "Britain borrowed heavily to keep its American colonies and lost them anyway. The debt rose from 83% to 138% of GDP, and lenders asked more for it than at any time in sixty years."
description: "The American Revolutionary War and British debt in data: public debt from £139 million to £258 million, debt at 138% of GDP in 1785 and consol yields above 5%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Britain went to war in 1775 to keep its thirteen American colonies. It lost them eight years later, and the loans it had taken out to fight stayed behind."
cover:
  image: /assets/images/articles/american-war-of-independence-british-debt/cover.jpg
  alt: "A painting of a British officer in a red coat walking between two lines of soldiers, with an American general on a white horse behind him, French troops and a white flag on the left and American troops under the Stars and Stripes on the right."
  credit: "Surrender of Lord Cornwallis, John Trumbull, 1820, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Surrender_of_Lord_Cornwallis.jpg"
  position: "50% 55%"
  creator: "John Trumbull"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In October 1781 a British army marched out of Yorktown in Virginia and laid down its arms in front of American and French troops. In London the news brought down the government of Lord North a few months later, and in 1783 the peace of Paris recognised the independence of the United States.[^treaty] Britain had gone to war to keep its colonies, partly over who should pay for the debt of [the Seven Years' War](/articles/seven-years-war-british-debt). It came out without the colonies and with a much larger debt.

What did losing the war cost Britain in debt and in what it paid to borrow? The debt almost doubled between 1775 and 1783, and the yield on government bonds rose from under 3.5% to above 5%, the highest in more than sixty years. Yet within ten years the government borrowed as cheaply as before the war, a sign of how much a long record of paying its debts was worth to a state that had just lost a war. I follow it in the yearly series of the Bank of England's millennium dataset from 1760 to 1800, with the government's revenue and spending from the Global Macro Database.

## A Colonial War Became a War With France and Spain

The fighting started at Lexington and Concord in April 1775, and for the first years it was a war against rebels in America. The government expected to win it quickly and borrowed modest sums. That changed when France signed an alliance with the Americans in early 1778, and Spain joined the war the year after.[^alliance] Britain now had to defend the Caribbean, Gibraltar and the Channel as well, and the borrowing grew with every year of the wider war:

{% capture code_borrowing %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Public Sector Net Lending(+)/Borrowing(-)",
        "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)",
    ]
)
data.index = data.index.astype(str).astype(int)
data.columns = ["Borrowed", "Borrowed to GDP"]

# the sign turned around, so a positive number is money borrowed (millions of pounds)
borrowed = -data.loc[1770:1795]

war = borrowed.loc[1776:1783]
borrowed_in_the_war = war["Borrowed"].sum()
largest_year = war["Borrowed"].idxmax(), war["Borrowed"].max(), war["Borrowed to GDP"].max()
```
{% endcapture %}
{% include ft-chart.html id="awi-borrowing" src="/assets/data/article-charts.json" label="What the British government borrowed in each year from 1770 to 1795, in millions of pounds and as a share of nominal GDP" code=code_borrowing mcp="What was the UK public sector net lending or borrowing in millions of pounds and as a share of nominal GDP in each year from 1770 to 1795 according to the Bank of England's millennium of macroeconomic data?" %}

**In 1782, the last full year of fighting, the government borrowed about a twelfth of everything the economy produced.**

Taxes covered only a part of the war. The rest came from loans, as in every British war of the century, and the loans had to be sold to lenders who could see that the war was going badly.

## Lenders Wanted £175 of Stock for £100

The government mostly borrowed in consols, loans without an end date that paid 3% a year on their face value. Their yield, the £3 of interest divided by the price of £100 of face value, shows what lenders asked for new money. Before the war it was below 3.5%. Once France joined, it rose quickly:

{% capture code_yield %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Consols / long-term government bond yields"])
data = data["Consols / long-term government bond yields"]
data.index = data.index.astype(str).astype(int)
consol_yield = data.loc[1760:1800]

# a 3% consol is priced at 3 divided by its yield
price_1775, price_1784 = 3 / consol_yield[1775], 3 / consol_yield[1784]

# up to 2025: the millennium data ends in 2016, then the OECD's yearly 10-year gilt yield
recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
gilt_yield = recent.get_long_term_interest_rate(period="yearly")["United Kingdom"]
gilt_yield.index = gilt_yield.index.year
to_2025 = pd.concat([data.loc[1760:2016], gilt_yield.loc[2017:2025]])

gilt_yield_december_2025 = recent.get_long_term_interest_rate(period="monthly")["United Kingdom"].iloc[-1]
```
{% endcapture %}
{% include ft-chart.html id="awi-yield" src="/assets/data/article-charts.json" label="Yield on British consols as the average of each year from 1760 to 1800, and the yield on long-term British government bonds from 1760 to 2025" code=code_yield mcp="What was the yield on consols or long-term government bonds in the United Kingdom in each year from 1760 to 2016 according to the Bank of England's millennium of macroeconomic data, and what was the UK long-term interest rate from the OECD in each year from 2017 to 2025 and in December 2025?" %}

**The yield went above 5%, and a consol bought before the war lost more than a third of its price.**

Next to the higher yield, the terms of the loans got worse. Up to 1780 the loans were usually sold at par, with lottery tickets or small annuities added to make them attractive.[^bastable] After that the government could no longer find lenders on those terms. For the loan of 1781, everyone who paid in £100 received £150 of 3% stock and £25 of 4% stock.[^bastable] Britain raised £12 million that year and added £21 million to its debt, a debt it would pay interest on for as long as it stood.

Over the whole war the government borrowed about £73 million in cash, while the debt at face value grew by about £119 million. Loans like that of 1781 explain a part of that gap.

For a state that had paid every coupon for almost a century, this was a steep rise. Lenders still lent in every year of the war, only at a higher price. In December 2025 the British government's 10-year bonds yielded about 4.5%, a little below what Lord North paid in the worst years of the war.

## The Debt Peaked After the Peace

The debt did not stop growing with the fighting. Soldiers and sailors still had to be paid off, the unpaid bills of the army and navy had to be settled, which kept the debt rising for two more years. Against the size of the economy it rose from about four fifths of a year's GDP to far more than a full year:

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
data = data.loc[1765:1800]

# millions of pounds, and the ratio as a fraction
added_in_the_war = data["Debt"][1783] - data["Debt"][1775]
times_as_much = data["Debt"][1783] / data["Debt"][1775]
peace = data["Debt to GDP"].loc[1775:1792]
ratio_1775, ratio_peak = data["Debt to GDP"][1775], (peace.idxmax(), peace.max())
```
{% endcapture %}
{% include ft-chart.html id="awi-debt" src="/assets/data/article-charts.json" label="Public debt of Great Britain at the end of each year from 1765 to 1800, as a share of nominal GDP and in millions of pounds" code=code_debt mcp="What were the UK public sector debt in millions of pounds and the UK public sector debt as a share of nominal GDP (measure 1) in each year from 1765 to 1800 according to the Bank of England's millennium of macroeconomic data?" %}

**By 1785 the debt was 138% of GDP, the highest in the dataset up to that point.**

The yield peaked at the same time, in 1784, a year after the peace. That looks odd at first, since the war was over. My reading is that lenders were looking at the budget, not the battlefield. The war was lost, the government still spent far more than it received, and there was a run of weak ministries in London. Nobody could yet say when the borrowing would stop.

## Pitt Raised Taxes and Stopped Borrowing

The man who stopped it was William Pitt the Younger, who became prime minister at 24 in December 1783. He fought smuggling, added new taxes and cut spending once the forces were paid off. In 1786 he set up a new sinking fund, a sum set aside every year to buy back debt.[^bastable] Within a few years the government no longer needed to borrow:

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
    }
)
budget.index = budget.index.astype(str).astype(int)
budget = budget.loc[1775:1795]

# millions of pounds
revenue_growth = budget["Revenue"][1791] / budget["Revenue"][1783] - 1
spending_1786_against_1784 = budget["Spending"][1786] / budget["Spending"][1784]
```
{% endcapture %}
{% include ft-chart.html id="awi-budget" src="/assets/data/article-charts.json" label="Government spending and government revenue of Great Britain in each year from 1775 to 1795, in millions of pounds" code=code_budget mcp="What were the government expenditure and the government revenue of the United Kingdom in millions of pounds in each year from 1775 to 1795 according to the Global Macro Database?" %}

**Revenue rose by almost half in eight years, and from 1787 the government received more than it spent.**

The yield followed. It fell from above 5% in 1784 to about 4% in 1786 and to 3.3% in 1792, slightly below where it had been before the war. The debt in pounds hardly moved in those years, so it was not paid down by much. It shrank against GDP, to about 110% in 1792, because the economy grew while the debt stood still.

Pitt's sinking fund is often given the credit, but the timing in the data fits the surpluses better. The largest fall in the yield came between 1785 and 1786, before the fund could have bought back much. That the surpluses and the end of the borrowing mattered more is my reading; the data shows the timing, not the cause. Later economists were harsh on the sinking fund itself: it only works when there is a real surplus to put into it, and in the war with France from 1793 there was not.[^bastable]

## Then and Now: After 1918 the Yield Took Fifteen Years

Britain had the same problem after the First World War, with a much larger debt. I describe elsewhere [how Britain paid for that war](/articles/how-britain-paid-for-first-world-war). Measured from the year of the peace, the yield on consols came down much more slowly the second time:

{% capture code_two_peaces %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series=["Consols / long-term government bond yields", "Bank Rate"])
data.index = data.index.astype(str).astype(int)
data.columns = ["Consol yield", "Bank Rate"]

# both peaces by years since the peace, 1783 (up to the war with France of 1793) and 1918
years = range(16)
two_peaces = pd.DataFrame(
    {
        "From 1783": [data["Consol yield"][1783 + n] if n <= 10 else None for n in years],
        "From 1918": [data["Consol yield"][1918 + n] for n in years],
    }
)

before_the_wars = data["Consol yield"][1775], data["Consol yield"][1913]
bank_rate_1932 = data["Bank Rate"][1932]
```
{% endcapture %}
{% include ft-chart.html id="awi-two-peaces" src="/assets/data/article-charts.json" label="Consol yield by years since the peace, from 1783 to 1793 and from 1918 to 1933" code=code_two_peaces mcp="What was the yield on consols in the United Kingdom in each year from 1783 to 1793 and from 1918 to 1933 according to the Bank of England's millennium of macroeconomic data?" %}

**After 1783 the yield was back at its pre-war level in nine years, after 1918 it took fifteen.**

The way back was also different. In the 1780s the government ran a surplus and lenders slowly trusted it again. In the 1920s prices fell in most years, which made the debt heavier against GDP, and the yield stayed above 4% for more than a decade. It only came down in 1932, when the Bank of England cut its rate to 2% and the government converted the largest war loan from 5% to 3.5%.[^conversion] The second time, policy pushed the borrowing cost down, where in the 1780s surpluses had earned it back.

For a professional, both peaces point to the same two series: the yield on long-term government debt after a war, and the budget balance next to it. A yield that stays high after the fighting has stopped says that lenders are waiting to see the borrowing end. In the 1780s it took a few years of surpluses before they believed it.

[^treaty]: [Office of the Historian, US Department of State, the Treaty of Paris, 1783](https://history.state.gov/milestones/1776-1783/treaty){:target="_blank"}
[^alliance]: [Office of the Historian, US Department of State, the French alliance, 1778](https://history.state.gov/milestones/1776-1783/french-alliance){:target="_blank"}
[^bastable]: [C. F. Bastable, Public Finance, book V, chapter III, "The History of the English Debt"](https://www.econlib.org/book-chapters/chapter-bk-vch-iii/){:target="_blank"}
[^conversion]: [Hansard, House of Commons, "Five Per Cent. War Loan (Conversion)", 30 June 1932](https://api.parliament.uk/historic-hansard/commons/1932/jun/30/me-chamberlains-statement){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the public sector debt and the debt as a share of nominal GDP from 1765 to 1800, public sector net borrowing from 1770 to 1795, the yield on consols and long-term government bonds from 1760 to 2016, and Bank Rate for 1932. The government's revenue and spending from 1775 to 1795 are from the Global Macro Database, and the 10-year gilt yield from 2017 to December 2025 from the OECD. The terms of the loan of 1781, the loans at par up to 1780 and the sinking fund of 1786 are from Bastable, the dates of the French alliance, Spain's entry and the peace from the Office of the Historian of the US Department of State, and the conversion of 1932 from Hansard.

**How the series is built:** the debt is counted at face value at the end of the year, and net borrowing is the cash shortfall of the year. The yield is the average of the year: that of the 3% consols in the eighteenth century, consols after their conversion of 1888 and long-dated gilts in recent decades. GDP before 1870 is reconstructed from output per sector, and the debt ratio is the dataset's first measure.

**What I did to it:** I turned the sign of net borrowing around, so that a positive number is money borrowed. The borrowing of the war is the sum over 1776 to 1783. The price of a consol is £3 divided by its yield. For the yield up to 2025 I joined the Bank of England's series up to 2016 to the OECD's yearly average of the 10-year gilt yield from 2017; part of the step between those two years comes from the change of series. In the comparison of the two peaces, year 0 is 1783 and 1918, and the line from 1783 stops at 1793, when war with France broke out again.

**Limits:** older counts of the debt differ from the dataset. Bastable gives almost £130 million in 1775 and over £238 million at the peace, against £139 million and £258 million here. He also says the sinking fund had bought back about £10 million of debt by 1793, which the series of the debt at face value hardly shows. The borrowing and the growth of the debt come from different accounts and do not match to the pound. Yearly averages hide the lowest prices within a year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick O'Brien, "[The political economy of British taxation, 1660-1815](https://ideas.repec.org/a/bla/ehsrev/v41y1988i1p1-32.html){:target="_blank"}" (Economic History Review, 1988), on how the state's taxes kept up with its wars. C. F. Bastable, "[The History of the English Debt](https://www.econlib.org/book-chapters/chapter-bk-vch-iii/){:target="_blank"}" (Public Finance, book V, chapter III), with the loans war by war. The history of the consol itself is in [263 years of Britain's perpetual bond](/articles/consols-history).

{% include ft-charts-script.html %}
