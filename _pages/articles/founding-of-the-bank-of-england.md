---
title: "The Founding of the Bank of England: A War Loan at 8%"
date: 2033-07-05 15:00:00 +0200
last_modified_at: 2031-03-11
permalink: /articles/founding-of-the-bank-of-england
excerpt: "In 1694 England was at war with France and short of money, and a group of London lenders offered it a loan in return for a royal charter."
description: "The founding of the Bank of England in data: a war loan of £1.2 million at 8% in 1694, public debt up 6.6 times in six years and a borrowing cost of 3% by 1722."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "England needed money for a war with France and offered a group of lenders a company charter in return. What the state got out of that company turned out to be worth far more than the first loan."
cover:
  image: /assets/images/articles/founding-of-the-bank-of-england/cover.jpg
  alt: "A drawing of men in long wigs and seventeenth-century coats gathered around a table, where a seated man presses a seal onto a document while the others look on."
  credit: "Sealing of the Bank of England Charter (1694), Lady Jane Lindsay, 1905, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_England_Charter_sealing_1694.jpg"
  position: "50% 40%"
  creator: "Lady Jane Lindsay"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1694 England had been at war with France for five years, and the money was running out. William III, the Dutch prince who had taken the English throne in the revolution of 1688, was fighting Louis XIV in the Low Countries, and the taxes Parliament voted could not keep up with the cost of the armies and the fleet. On 27 July 1694 a group of London lenders received a royal charter as the Bank of England, and their whole capital went straight to the government as a loan. In the Bank's own words, it was "primarily founded to fund the war effort against France".[^boe]

A loan to a king at war was nothing new, and many such loans had ended badly for the lenders. What made this one different, and what did the state get from the company beyond its first loan? The answers took a century to play out, and they say a lot about why some governments can borrow far more than others. I follow the story in the yearly series of the Bank of England's millennium dataset, from 1689 to 2016, and close with France a century later.

## A Tax Law Created a Bank

The Bank came out of a tax law. The Act of 1694 put new duties on the tonnage of ships and on beer and other liquors, to reward those who would advance money "towards the carrying on the Warr against France".[^act] Most of that money, £1.2 million, was to come from subscribers who would be made into a company, "The Governor and Company of the Banke of England", and Parliament set aside £100,000 a year from the duties to pay them. That came to 8% interest, plus a small fee for managing the loan. The Bank opened its doors a few days after the charter, in a rented hall in the City, since it had no building of its own.

The war was eating money far faster than any one loan could supply it. The debt of the government over the years of the war:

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

**The Bank's loan paid for only a small part of the war, less than a tenth of what the government borrowed for it.** The public debt grew more than six-fold in six years, and by the peace of 1697 the government owed more than £20 million.

What set the Bank apart was the form of its loan. Earlier lenders had depended on the word of the king, and Charles II had stopped repayments to the London goldsmiths in 1672, which ruined several of them. This time Parliament had tied a tax to the interest by law, and the lenders were a company that would still be there the next time the Treasury came asking.

## Lenders Came to Trust the State

The 8% of 1694 was the price of the doubt about being repaid. From the early 1700s the dataset follows the yield the government paid on its long-term loans, next to the rate the Bank itself charged:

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

**Within thirty years of the charter the government borrowed for the long term at 3%, little more than a third of what it paid in 1694.** The way down was not straight. During the War of the Spanish Succession, England's next war with Louis XIV, the yield rose to almost 9% in 1711, when the government borrowed more in one year than ever before. After the Peace of Utrecht ended that war in 1713 it fell quickly, and through the 1720s and 1730s it stayed close to 3%. For a state that already owed tens of millions, the difference between paying 9% and 3% decided how much of its tax income went on interest.

Why lenders came to ask so much less is a question the series cannot answer. The best-known explanation is that of the economists Douglass North and Barry Weingast. After the revolution of 1688 Parliament controlled taxes and spending, so the king could no longer walk away from a debt on his own, and lenders were willing to ask less.[^nw] The Bank fits that story as the place where the creditors were organised and close to the Treasury. That is a reading of the timing, and peace and a growing London money market played their part too.

## The Company Outgrew Its First Loan

The company that was set up around one loan did not stay small. It issued notes, took deposits, bought merchants' bills before they fell due, and kept lending to the government, and within two years Parliament allowed it to almost double its capital. By the 1730s it had become a large part of the economy:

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

**In a generation the Bank grew from a small lender into a company whose assets were worth about a fifth of a year's output.** In 1734 it moved into its own building on Threadneedle Street, where it still stands.[^boe] In the dataset its balance sheet did not reach that size again until the years after the financial crisis of 2008, when the Bank bought government bonds on a large scale.

All that time the Bank was a private company. Its stock belonged to shareholders who received a dividend, and the state only took it over in 1946, after the Second World War.[^boe] For two and a half centuries the government's banker was owned by people who lent to the government. That gave the lenders a seat close to the Treasury, and it gave the Treasury one address for its short-term borrowing.

## Every War Added Debt and the Lenders Stayed

The real test came with every new war, and the eighteenth century had five large ones: the War of the Spanish Succession, the War of the Austrian Succession in the 1740s, the Seven Years' War, the American War of Independence and the wars with revolutionary France. Each left the debt a step higher:

{% capture code_century %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
        "Consols / long-term government bond yields",
    ]
)
data.index = data.index.astype(str).astype(int)
data.columns = ["Debt to GDP", "Long-term yield"]

# the third tab runs the yield on to 2025: the long series ends in 2016, the ten-year gilt yield runs from 1960
recent = Economics(start_date="1960-01-01", end_date="2025-12-31")
ten_year = recent.get_long_term_interest_rate(countries=["United Kingdom"], period="yearly")
ten_year.index = ten_year.index.astype(str).astype(int)
yield_to_2025 = pd.DataFrame({"Long-term yield": data["Long-term yield"].loc[1703:2016], "Ten-year gilt yield": ten_year["United Kingdom"].astype(float)}).loc[1703:2025]
high_1974, low_2020, average_2025 = yield_to_2025.loc[1974], yield_to_2025.loc[2020], yield_to_2025.loc[2025]

data = data.loc[1700:1800]

# the debt ratio in the year before each war and in its last year, and the highest yield during the war
wars = {"1702-1713": (1702, 1713), "1740-1748": (1740, 1748), "1756-1763": (1756, 1763), "1775-1783": (1775, 1783), "1793-1800": (1793, 1800)}
for name, (first, last) in wars.items():
    before, after = data["Debt to GDP"][first - 1], data["Debt to GDP"][last]
    highest_yield = data["Long-term yield"].loc[first:last].max()
    print(name, round(before, 3), round(after, 3), round(highest_yield, 4))

highest_debt = data["Debt to GDP"].idxmax(), data["Debt to GDP"].max()
```
{% endcapture %}
{% include ft-chart.html id="f94-century" src="/assets/data/article-charts.json" label="Public debt of Great Britain as a share of nominal GDP, 1700 to 1800, the yield on long-term government loans and consols, 1703 to 1800, and the long-term yield and ten-year gilt yield up to 2025" code=code_century mcp="What were the UK public sector debt as a share of nominal GDP (measure 1) and the yield on consols or long-term government bonds in each year from 1700 to 1800 according to the Bank of England's millennium of macroeconomic data, how did that yield continue up to 2016, and what was the yearly long-term interest rate of the United Kingdom from 1960 to 2025?" %}

**Late in the century Britain owed almost one and a half times its yearly output and still borrowed at less than 6%.** In 1711, when it owed less than 60% of a year's output, it had paid more. A plain rule of lending says that the more a borrower owes, the more it has to pay. In the eighteenth century a long record of paying on time counted for more than the size of the debt.

The wars also show the limits of that trust. In every one of them the yield rose, and in 1797, with French troops landing in Wales and a run on its gold, the Bank had to stop paying out gold for its notes, which I describe in [the Bank Restriction Act of 1797](/articles/bank-restriction-act-1797).

The yield on long British loans went much higher in the twentieth century, to about 15% in 1974, when inflation took off after the first oil crisis, and much lower, to well under 1% for the ten-year gilt in 2020, when the pandemic closed the economy. In 2025 the ten-year gilt yielded about 4.6% on average, more than the 3% that a government at peace paid in the 1720s.

## A Rate That Did Not Move for a Century

The rate at which the Bank itself lent played almost no part in all of this. For more than a century it hardly changed, and the Bank Rate that later steered the economy only appears in the nineteenth century:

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

**From 1719 to 1821 Bank Rate stood at 5% at the end of every single year.** A law of 1714 allowed no more than 5% on a loan, so the Bank could not charge more, and it did not charge less.[^usury] A rate that cannot go up is of little use for steering anything.

That changed after the wars with Napoleon, once the Bank was back on gold. In the decades up to the First World War it moved its rate often, between 2% and 8%, to protect its gold reserve, and with it the other short-term rates in London. The job the Bank is best known for, steering the economy with that rate, came more than a century after the charter and was nowhere in the Act of 1694. The formal step came later still, in 1997, when the government handed the Bank the task of setting the rate, and I describe elsewhere [what that decision did to gilt yields](/articles/bank-of-england-independence-1997).

## Then and Now: France Followed After a Default

A century after London, Paris went through the same sequence from a much worse start. In 1797 the French republic, bankrupt after years of revolution and war, paid off two thirds of its debt in paper that soon lost its value and kept only one third on the books. Two years later Napoleon Bonaparte took power, and early in 1800 a group of bankers founded the Banque de France at his urging, with private capital. In 1803 it received the right to issue notes in Paris.[^bdf] The French yield next to the British one:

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

**France got its borrowing cost down in less than a decade, from more than a third a year to about 6%.** England had needed close to thirty years to go from 8% to 3%, but France started from a default that had left lenders expecting the worst.

The Banque de France was not the only change of those years. The whole of the public finances was reorganised under Bonaparte, and the data shows the timing but cannot separate the effects. What it does show is how long a default is remembered: in every year up to 1830 France paid more than Britain, even though Britain owed well over 100% of its GDP at the time.

Both cases leave a professional with the same things to watch. The first is the gap between the yield of a government and that of the borrower lenders trust most, since that gap is the price of doubt about being paid. The second is who stands between the Treasury and its lenders, and whether a tax is set aside for the interest. England in 1694 and France in 1800 changed those arrangements first, and the yield followed over the years. The debt itself kept growing in both countries, and the lenders went along with it as long as the interest came in on time.

[^boe]: [Bank of England, our history](https://www.bankofengland.co.uk/about/history){:target="_blank"}
[^act]: [Act of 1694, 5 & 6 William and Mary, chapter 20, Statutes of the Realm (British History Online)](https://www.british-history.ac.uk/statutes-realm/vol6/pp483-495){:target="_blank"}
[^nw]: [Douglass North and Barry Weingast, Constitutions and Commitment, Journal of Economic History, 1989](https://www.cambridge.org/core/journals/journal-of-economic-history/article/constitutions-and-commitment-the-evolution-of-institutions-governing-public-choice-in-seventeenthcentury-england/2E0D2B2D3490BE5C556D836ACB096362){:target="_blank"}
[^usury]: [The Usury Act of 1714, 12 Anne session 2, chapter 16](https://statutes.org.uk/site/the-statutes/eighteenth-century/1713-12-anne-session-2-c-17-the-usury-act/){:target="_blank"}
[^bdf]: [Banque de France, the founding history of the Banque de France](https://www.banque-france.fr/en/banque-de-france/institution-rooted-history/founding-history-banque-de-france){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the public sector debt from 1691 and net borrowing from 1689, the debt as a share of nominal GDP from 1700, the yield on long-term government loans and consols from 1703, Bank Rate at the end of each year from 1694 to 2016 and the Bank's balance sheet as a share of GDP from 1701. The French long-term yield from 1798 to 1830 is from the Global Macro Database, and the ten-year gilt yield from 1960 to 2025 is the OECD's yearly long-term interest rate for the United Kingdom. The terms of the loan are from the Act of 1694 (5 & 6 William and Mary, chapter 20) and the dates of the charter, the opening, the move to Threadneedle Street and the nationalisation from the Bank of England's history pages, and the founding of the Banque de France from its own history pages.

**How the series is built:** the debt is counted at face value. The yield is that on new long-term loans from 1703 to 1726, on the 3% perpetual annuities from 1727 to 1753 and on consols from 1756. GDP before 1870 is reconstructed from output per sector. The debt ratio is the dataset's first measure, on the GDP of the United Kingdom within its borders of the time.

**What I did to it:** I turned the sign of net borrowing around, so that a positive number is money borrowed. The borrowing of 1696 is set against the nominal GDP of England, because the series for the United Kingdom starts in 1700. The change over a war runs from the year before it to its last year. The interest on the debt of 1713 is the debt times a yield and is my own sum. A change in Bank Rate is a year that ended at another level than the year before. The gap between France and Britain is the difference between the two yearly yields.

**Limits:** the 8% of 1694 is the rate of one loan and the series from 1703 is a yield on several, so the two are not the same measure. On the dataset's second measure of GDP the debt is 22.4% in 1700 and 169.5% in 1798. The millennium yield ends in 2016, and the ten-year gilt that continues it is a shorter loan that usually yields a little less, so the two are shown side by side and not joined. Yearly figures hide what happened within a year, and for Bank Rate that leaves out most changes after 1822. The French and British yields come from different datasets and the French one covers only the third of the debt that was kept in 1797.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Douglass North and Barry Weingast, "[Constitutions and Commitment: The Evolution of Institutions Governing Public Choice in Seventeenth-Century England](https://www.cambridge.org/core/journals/journal-of-economic-history/article/constitutions-and-commitment-the-evolution-of-institutions-governing-public-choice-in-seventeenthcentury-england/2E0D2B2D3490BE5C556D836ACB096362){:target="_blank"}" (Journal of Economic History, 1989), on why lenders trusted the English state after 1688. The text of the "[Act of 1694](https://www.british-history.ac.uk/statutes-realm/vol6/pp483-495){:target="_blank"}" in the Statutes of the Realm (British History Online), with the loan, the duties and the terms of the company. The Bank of England's "[history timeline](https://www.bankofengland.co.uk/about/history){:target="_blank"}", from the charter of 1694 onwards.

{% include ft-charts-script.html %}
