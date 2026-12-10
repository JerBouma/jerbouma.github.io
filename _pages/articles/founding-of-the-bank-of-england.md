---
title: "The Founding of the Bank of England: A War Loan at 8%"
date: 2029-01-30 15:00:00 +0100
last_modified_at: 2029-01-30
permalink: /articles/founding-of-the-bank-of-england
excerpt: "The Bank of England started in 1694 as a loan of £1.2 million to a government at war, at 8%. By 1722 that government borrowed at 3%, and by 1798 it owed 146.1% of GDP at a yield below 6%."
description: "The founding of the Bank of England in data: a war loan of £1.2 million at 8% in 1694, public debt up 6.6 times in six years and a borrowing cost of 3% by 1722."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "England needed money for a war with France and offered a group of lenders a company charter in return. What the state got out of that company turned out to be worth far more than the first loan."
key_points:
  - "The Bank of England lent its whole capital of £1.2 million to the government in 1694 at 8%, while the public debt grew 6.6 times in six years, from £3.2 million in 1691 to £20.9 million in 1697."
  - "The yield on long-term government loans fell from the 8% of 1694 to 3% in 1722, and at its wartime high of 1798 it was 5.9% with a debt of 146.1% of GDP, against 8.7% in 1711 with a debt below 60%."
  - "The Bank only became a setter of interest rates much later: its rate stood at 5% at the end of every year from 1719 to 1821, and changed in 64 of the 92 years from 1822 to 1913."
cover:
  image: /assets/images/articles/founding-of-the-bank-of-england/cover.jpg
  alt: "A drawing of men in long wigs and seventeenth-century coats gathered around a table, where a seated man presses a seal onto a document while the others look on."
  credit: "Sealing of the Bank of England Charter (1694), Lady Jane Lindsay, 1905, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_England_Charter_sealing_1694.jpg"
  position: "50% 40%"
  creator: "Lady Jane Lindsay"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 27 July 1694 the Bank of England received its royal charter, and its whole capital of £1.2 million went to the government as a loan at 8%. England had been at war with France since 1689, and according to the Bank's [own history](https://www.bankofengland.co.uk/about/history){:target="_blank"} it was "primarily founded to fund the war effort".

What did the state get from this company beyond one loan? It got lenders, and over time it got them cheaply. The public debt grew from £3.2 million in 1691 to £20.9 million in 1697, and by 1722 the government borrowed for the long term at 3%. A century after the charter it owed 146.1% of GDP and paid less than 6%. That matters in any period, because a state that can borrow a lot at a low rate can keep paying for a war long after its taxes have run out. I use the yearly series of the Bank of England's millennium dataset from 1689 to 2016, and for France the long-term yield of the Global Macro Database from 1798 to 1830.

## The Debt Grew From £3.2 Million to £20.9 Million in Six Years

The Bank came out of a tax law. The [Act of 1694](https://www.british-history.ac.uk/statutes-realm/vol6/pp483-495){:target="_blank"} put duties on the tonnage of ships and on beer and other liquors, to reward those who would advance £1.5 million "towards the carrying on the Warr against France". Of that sum, £1.2 million was to come from subscribers who would be made into a company, "The Governor and Company of the Banke of England", and who would receive £100,000 a year out of the duties. That is 8% in interest plus £4,000 for managing the loan.

The money was subscribed in 12 days by 1,268 people, and the Bank opened on 1 August 1694 in the Mercers' Hall. How large that loan was next to everything else the government borrowed in the war:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "Public Sector Net Lending(+)/Borrowing(-)",
        "Nominal GDP of England at market prices",
    ]
)
data.index = data.index.astype(str).astype(int)

# millions of pounds; borrowing with the sign turned around
debt = data["UK Public sector debt"].loc[1691:1720]
borrowed = -data["Public Sector Net Lending(+)/Borrowing(-)"].loc[1689:1720]

growth_1691_to_1697 = debt[1697] / debt[1691]
borrowed_in_the_war = borrowed.loc[1689:1697].sum()
loan = 1.2
loan_against_borrowing_of_1694 = loan / borrowed[1694]
loan_against_borrowing_of_the_war = loan / borrowed_in_the_war
borrowing_of_1696_to_gdp = borrowed[1696] / data["Nominal GDP of England at market prices"][1696]
```
{% endcapture %}
{% include ft-chart.html id="f94-debt" src="/assets/data/article-charts.json" label="Public debt of England at the end of each year in millions of pounds, 1691 to 1720, and the amount the government borrowed in each year, 1689 to 1720" code=code_debt mcp="What were the UK public sector debt and the public sector net lending or borrowing in millions of pounds in each year from 1689 to 1720 according to the Bank of England's millennium of macroeconomic data?" %}

**The public debt went from £3.2 million in 1691 to £20.9 million in 1697, the year the war ended, which is 6.6 times as much in six years.** The government borrowed £16.0 million over the nine years of the war. In 1696 alone it borrowed £3.5 million, about 5.2% of what England produced in that year.

Set against those sums the Bank's loan was modest. It covered about 70% of what the government borrowed in 1694 and 7.5% of the borrowing of the whole war. The Bank's money alone paid for a small part of the war, and its form is what set it apart from the other lenders. The loan had a tax set aside for its interest by Parliament, and the lenders were a company that would be there the next time the Treasury needed money.

## The Cost of Borrowing Fell From 8% to 3% in 28 Years

The price of the loan of 1694 says how little lenders trusted the state. The same series can be followed from 1703, when the dataset starts with the yield on the government's long-term loans, next to the rate the Bank itself charged:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Consols / long-term government bond yields",
        "Bank Rate",
        "UK Public sector debt",
        "Nominal UK GDP at market prices",
    ]
)
data.index = data.index.astype(str).astype(int)
rates = data.loc[1694:1760, ["Consols / long-term government bond yields", "Bank Rate"]]

long_yield = rates["Consols / long-term government bond yields"]
highest = long_yield.idxmax(), long_yield.max()
first_year_at_3_percent = long_yield[long_yield <= 0.03].index[0]
average_1722_to_1739 = long_yield.loc[1722:1739].mean()

# the interest on the debt of 1713 at the yield of 1711 and at 3%, as a share of GDP
debt_1713 = data["UK Public sector debt"][1713]
gdp_1713 = data["Nominal UK GDP at market prices"][1713]
interest_at_high = debt_1713 * long_yield[1711], debt_1713 * long_yield[1711] / gdp_1713
interest_at_3_percent = debt_1713 * 0.03, debt_1713 * 0.03 / gdp_1713
```
{% endcapture %}
{% include ft-chart.html id="f94-yield" src="/assets/data/article-charts.json" label="Yield on long-term government loans in Great Britain as the average of each year from 1703, and Bank Rate at the end of each year, 1694 to 1760" code=code_yield mcp="What were the yield on consols or long-term government bonds and Bank Rate in the United Kingdom in each year from 1694 to 1760 according to the Bank of England's millennium of macroeconomic data?" %}

**The government paid 8% in 1694 and 3% in 1722, 28 years later.** The road there was not straight. The yield was 6% from 1703 to 1709 and went up to 8.7% in 1711 and 1712, at the height of the War of the Spanish Succession, when the government borrowed £8.0 million in one year. After the peace of 1713 it fell quickly, and from 1722 to 1739 it averaged 3.1%.

For the Treasury this was worth more than any single loan. The debt of 1713 was £49.3 million. At the 8.7% of 1711 the interest on it comes to £4.3 million a year, or 5.8% of GDP, and at 3% to £1.5 million, or 2.0%. That sum is mine and simplifies, because old loans kept their old rate until they were converted, but it shows the size of what was at stake.

Why lenders came to ask so much less is a question the series cannot answer. The best-known explanation is that of Douglass North and Barry Weingast. After the revolution of 1688 Parliament controlled taxes and spending, so the king could no longer walk away from a debt on his own, and lenders priced that in. The Bank fits in that story as the place where the creditors were organised. That is a reading of the timing, and peace and a growing London money market have their part in it too.

## The Bank's Balance Sheet Grew From 5% to 20% of GDP

The company that was set up around one loan did not stay small. It issued notes, took deposits, discounted bills for merchants and kept lending to the government, and an Act of 1696 already allowed it to raise its capital to over £2.2 million. Its total assets against the size of the economy:

{% capture code_balance %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series="Bank of England Balance sheet (% of nominal GDP)"
)
data.index = data.index.astype(str).astype(int)
balance_sheet = data.iloc[:, 0]

century = balance_sheet.loc[1701:1800]
average_1701_to_1708 = century.loc[1701:1708].mean()
average_1727_to_1750 = century.loc[1727:1750].mean()
highest = century.idxmax(), century.max()
next_year_above_that = balance_sheet.loc[1733:][balance_sheet.loc[1733:] > century.max()].index[0]
```
{% endcapture %}
{% include ft-chart.html id="f94-balance" src="/assets/data/article-charts.json" label="Total assets of the Bank of England as a share of nominal GDP, 1701 to 1800" code=code_balance mcp="What was the balance sheet of the Bank of England as a share of nominal GDP in each year from 1701 to 1800 according to the Bank of England's millennium of macroeconomic data?" %}

**The balance sheet averaged 5.2% of GDP from 1701 to 1708 and 19.2% from 1727 to 1750.** It reached 20.7% in 1732, and in 1734 the Bank moved into its own building on Threadneedle Street. The share of 1732 was the highest of the century. In this dataset the balance sheet was not that large again until 2013, when it stood at 24.1% after the Bank had bought government bonds on a large scale.

All this time the Bank was a private company. Its stock belonged to shareholders, who received a dividend, and it stayed that way until the state took over the stock on 1 March 1946. For the first 252 years the government's banker was therefore owned by the people who lent to the government. That gave lenders a seat close to the Treasury, and it gave the Treasury one address for its short-term borrowing.

## The Debt Reached 146% of GDP at a Yield Below 6%

The test of this arrangement came with every new war, and the eighteenth century had five large ones. The debt against GDP, and on the second tab the yield over the same century:

{% capture code_century %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
        "Consols / long-term government bond yields",
    ]
)
data.index = data.index.astype(str).astype(int)
data = data.loc[1700:1800]
data.columns = ["Debt to GDP", "Long-term yield"]

# the debt ratio in the year before each war and in its last year, and the highest yield during the war
wars = {"1702-1713": (1702, 1713), "1740-1748": (1740, 1748), "1756-1763": (1756, 1763), "1775-1783": (1775, 1783), "1793-1800": (1793, 1800)}
for name, (first, last) in wars.items():
    before, after = data["Debt to GDP"][first - 1], data["Debt to GDP"][last]
    highest_yield = data["Long-term yield"].loc[first:last].max()
    print(name, round(before, 3), round(after, 3), round(highest_yield, 4))

highest_debt = data["Debt to GDP"].idxmax(), data["Debt to GDP"].max()
```
{% endcapture %}
{% include ft-chart.html id="f94-century" src="/assets/data/article-charts.json" label="Public debt of Great Britain as a share of nominal GDP, 1700 to 1800, and the yield on long-term government loans and consols, 1703 to 1800" code=code_century mcp="What were the UK public sector debt as a share of nominal GDP (measure 1) and the yield on consols or long-term government bonds in each year from 1700 to 1800 according to the Bank of England's millennium of macroeconomic data?" %}

**In 1711 the yield was 8.7% with a debt below 60% of GDP, and in 1798 it was 5.9% with a debt of 146.1%.** The debt went up in steps, one for each war. It stood at 19.7% of GDP in 1700 and 59.2% in 1713, passed 100% in the Seven Years' War and reached 128.4% at the end of the American war in 1783.

The yield tells the other half. In the wars of the 1740s and the Seven Years' War it never passed 4%, and in the American war its high was 5.2%. Lenders asked less of a state that owed 146% of its yearly output than they had asked of the same state when it owed under 60%. A plain rule of credit says the opposite, that more debt makes a borrower dearer. In this century the record of paying counted for more than the amount.

The caution is that the wars also show the limit. In every one of them the yield rose, in the American war from 3.4% in 1774 to 5.2% in 1781, and in 1797 the Bank had to stop paying gold for its notes.

## Bank Rate Stood at 5% for 103 Years Before It Began to Move

The rate at which the Bank itself lent played almost no part in all this. Over the first century and a quarter it hardly changed, and the Bank Rate that later steered the economy only shows up in the nineteenth century:

{% capture code_bankrate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series="Bank Rate")
data.index = data.index.astype(str).astype(int)
bank_rate = data.iloc[:, 0].loc[1694:2016]

# years in which the rate ended at another level than the year before
changed = bank_rate.diff().ne(0) & bank_rate.diff().notna()
changes_1695_to_1821 = changed.loc[1695:1821].sum()
changes_1822_to_1913 = changed.loc[1822:1913].sum()
at_5_percent = (bank_rate.loc[1719:1821] == 0.05).all()
range_1822_to_1913 = bank_rate.loc[1822:1913].min(), bank_rate.loc[1822:1913].max()
lowest, highest = bank_rate.idxmin(), bank_rate.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="f94-bankrate" src="/assets/data/article-charts.json" label="Bank Rate of the Bank of England at the end of each year, 1694 to 2016" code=code_bankrate mcp="What was Bank Rate in the United Kingdom at the end of each year from 1694 to 2016 according to the Bank of England's millennium of macroeconomic data?" %}

**Bank Rate was 5% at the end of every year from 1719 to 1821, which is 103 years in a row.** Between 1695 and 1821 it ended a year at a new level only four times. From 29 September 1714 the [usury law](https://statutes.org.uk/site/the-statutes/eighteenth-century/1713-12-anne-session-2-c-17-the-usury-act/){:target="_blank"} allowed no more than 5% on a loan, so the Bank could not charge more, and it did not charge less. A rate that cannot go up is of little use for steering anything.

After 1822 the picture changes. Between 1822 and 1913 the rate ended the year at another level in 64 of the 92 years, anywhere between 2% and 8%. By then the Bank used its rate to protect its gold reserve, and through that it moved every other short rate in London. Over the full series the year-end rate runs from 0.25% in 2016 to 17% in 1979.

So the function that the Bank is known for came about 130 years after the charter and was nowhere in the Act of 1694. The formal step came even later. On 6 May 1997 the government handed the Bank the responsibility for setting the rate, and I describe elsewhere [what that decision did to gilt yields](/articles/bank-of-england-independence-1997).

## Then and Now: France Founded Its Bank in 1800 and Its Yield Fell From 34% to 6%

A century after London, Paris went through the same sequence with a much worse start. On 30 September 1797 a French law paid off two thirds of the public debt in paper that soon lost its value and kept only one third on the books. On 18 January 1800 the Banque de France was founded with private capital, at the wish of Napoleon Bonaparte, and in 1803 it received the sole right to issue notes in Paris. The French yield next to the British one:

{% capture code_france %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1790-01-01", end_date="1830-12-31")

french = economics.get_long_term_interest_rate(countries=["France"], period="yearly", gmdb_source=True)
french.index = french.index.astype(str).astype(int)

millennium = Economics(start_date="1086-01-01")
british = millennium.get_millennium_of_macroeconomic_data(series="Consols / long-term government bond yields")
british.index = british.index.astype(str).astype(int)

yields = pd.DataFrame({"France": french["France"], "Britain": british.iloc[:, 0]}).loc[1798:1830]

# the French yield minus the British one, in percentage points
gap = (yields["France"] - yields["Britain"]) * 100
smallest_gap_to_1825 = gap.loc[1798:1825].idxmin(), gap.loc[1798:1825].min()
```
{% endcapture %}
{% include ft-chart.html id="f94-france" src="/assets/data/article-charts.json" label="Yield on long-term government debt in France and in Britain in each year from 1798 to 1830" code=code_france mcp="What was the long-term interest rate of France in each year from 1798 to 1830 according to the Global Macro Database, and what was the yield on consols in the United Kingdom in those years according to the Bank of England's millennium of macroeconomic data?" %}

**The French yield was 34.0% in 1799, 20.2% in 1800, 10.4% in 1801 and 6.1% in 1808.** France got in nine years what had taken England 28, and from a far higher starting point.

Britain paid 5.1% in 1799, so the gap between the two governments was 28.9 percentage points. By 1808 it was 1.6 points.

The bank was not the only thing that changed in those years. Bonaparte had taken power two months before it was founded, and the whole of the public finances was reorganised under him. The data shows the timing and cannot tell these apart. What it does show is how long a default is remembered. In every year up to 1825 France paid at least 1.3 percentage points more than Britain, although Britain carried a debt of well over 100% of its GDP in those years.

Both cases leave a professional with the same things to watch. The first is the gap between the yield of a government and that of the borrower lenders trust most, since that gap is the price of doubt about being paid. The second is who stands between the Treasury and its lenders, and whether taxes are set aside for the interest. England in 1694 and France in 1800 changed those arrangements first and saw the yield follow over years. The debt itself kept growing in both countries, and the lenders went along with it as long as the interest came in on time.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the public sector debt from 1691 and net borrowing from 1689, the debt as a share of nominal GDP from 1700, the yield on long-term government loans and consols from 1703, Bank Rate at the end of each year from 1694 to 2016 and the Bank's balance sheet as a share of GDP from 1701. The French long-term yield from 1798 to 1830 is from the Global Macro Database. The terms of the loan are from the Act of 1694 (5 & 6 William and Mary, chapter 20) and the dates of the charter, the opening and the move to Threadneedle Street from the Bank of England's history pages.

**How the series is built:** the debt is counted at face value. The yield is that on new long-term loans from 1703 to 1726, on the 3% perpetual annuities from 1727 to 1753 and on consols from 1756. GDP before 1870 is reconstructed from output per sector. The debt ratio is the dataset's first measure, on the GDP of the United Kingdom within its borders of the time.

**What I did to it:** I turned the sign of net borrowing around, so that a positive number is money borrowed. The borrowing of 1696 is set against the nominal GDP of England, because the series for the United Kingdom starts in 1700. The change over a war runs from the year before it to its last year. The interest on the debt of 1713 is the debt times a yield and is my own sum. A change in Bank Rate is a year that ended at another level than the year before. The gap between France and Britain is the difference between the two yearly yields.

**Limits:** the 8% of 1694 is the rate of one loan and the series from 1703 is a yield on several, so the two are not the same measure. On the dataset's second measure of GDP the debt is 22.4% in 1700 and 169.5% in 1798. Yearly figures hide what happened within a year, and for Bank Rate that leaves out most changes after 1822. The French and British yields come from different datasets and the French one covers only the third of the debt that was kept in 1797.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Douglass North and Barry Weingast, "[Constitutions and Commitment: The Evolution of Institutions Governing Public Choice in Seventeenth-Century England](https://www.cambridge.org/core/journals/journal-of-economic-history/article/constitutions-and-commitment-the-evolution-of-institutions-governing-public-choice-in-seventeenthcentury-england/2E0D2B2D3490BE5C556D836ACB096362){:target="_blank"}" (Journal of Economic History, 1989), on why lenders trusted the English state after 1688. The text of the "[Act of 1694](https://www.british-history.ac.uk/statutes-realm/vol6/pp483-495){:target="_blank"}" in the Statutes of the Realm (British History Online), with the loan, the duties and the terms of the company. The Bank of England's "[history timeline](https://www.bankofengland.co.uk/about/history){:target="_blank"}", from the charter of 1694 onwards.

{% include ft-charts-script.html %}
