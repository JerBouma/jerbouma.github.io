---
title: "How Britain Outgrew Its Debt After the Napoleonic Wars"
seo_title: "UK Debt After the Napoleonic Wars: 194% of GDP in 1822"
date: 2027-03-30 15:00:00 +0200
last_modified_at: 2027-03-30
permalink: /articles/uk-debt-after-napoleonic-wars
excerpt: "When the wars with Napoleon ended, Britain owed close to twice what it produced in a year. It kept paying for a century, and grew until the debt looked small."
description: "UK debt after the Napoleonic Wars peaked at 194% of GDP in 1822 and fell to 28% by 1913. Growth did most of it, on a budget that paid 6.5% of GDP in interest."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1815 Britain had won the war and still had to pay for it. How it did so took the better part of a century, and cost some people far more than others."
cover:
  image: /assets/images/articles/uk-debt-after-napoleonic-wars/cover.jpg
  alt: "A hand-coloured print of the Great Hall of the Bank of England in 1808, a high room with tall windows where men and women in coats and bonnets stand at the counters and talk in small groups."
  credit: "Thomas Rowlandson and Augustus Charles Pugin, The Great Hall, Bank of England, 1808, The Metropolitan Museum of Art, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Great_Hall,_Bank_of_England_(Microcosm_of_London,_plate_7)_MET_DP874006.jpg"
  position: "50% 85%"
  creator: "Thomas Rowlandson and Augustus Charles Pugin"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

When Napoleon was beaten at Waterloo in June 1815, Britain had been at war with France for more than twenty years, with one short break. Victory made it the strongest power in Europe. At home the peace began badly: the economy slumped, there was [unrest in the country](https://lawliberty.org/reforming-a-fiscal-revolution/){:target="_blank"}, and the government had to pay for bringing its army and navy home while it already owed more than it ever had.

States in that position have often refused to pay, or paid in money that was worth much less. Britain did neither, and it took until the eve of the First World War before the debt was a small one. This is the story of how that happened and who paid for it, and of a later war debt that ended in a very different way.

## A War Fought on Borrowed Money

Borrowing for wars was an old habit. All through the eighteenth century each war left the debt higher than the one before, and each peace brought it down only a little. The wars with France were of another size. By 1797, four years in, [war spending and people hoarding coins](https://www.bankofengland.co.uk/museum/online-collections/blog/james-gillray-drawing-from-the-economy){:target="_blank"} had drained so much gold that the Bank of England was allowed to stop exchanging its notes for it. The cartoonist James Gillray drew the prime minister, William Pitt, courting an old lady in a dress of banknotes while he [reached for the gold in her pocket](https://www.bankofengland.co.uk/explainers/who-is-the-old-lady-of-threadneedle-street){:target="_blank"}, and the Bank has been the Old Lady of Threadneedle Street ever since. The debt as a share of GDP, which is what the country produced in a year, and on the second tab in pounds:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
        "Nominal UK GDP at market prices (£mn)",
        "GDP deflator at market prices",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Debt", "Debt to GDP", "Nominal GDP", "Deflator"]

peak_year = data["Debt to GDP"].loc["1700":"1913"].idxmax()

# what happened between the end of the wars and the peak
after_war = data.loc["1822"] / data.loc["1815"] - 1

data = data.loc["1700":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="nd-debt" src="/assets/data/article-charts.json" label="Public sector debt of the United Kingdom as a share of GDP and in millions of pounds, 1700 to 1913" code=code_debt mcp="How did the public sector debt of the United Kingdom change from 1700 to 1913 in the Bank of England's millennium of macroeconomic data, as a share of nominal GDP (measure 1) and in millions of pounds, and in which year was it highest against GDP?" %}

**The burden was at its heaviest seven years after the last shot, at almost twice what the country produced in a year.**

In pounds the debt had not grown at all in those seven years, but the value of money had changed. Prices had risen a great deal during the war, and afterwards they came down again, by about a fifth, so the same debt had to be paid out of an economy that was worth less in pounds. Part of this was a choice. In 1819 a committee of the House of Commons saw [no reason to put off preparing the return to gold](https://api.parliament.uk/historic-hansard/commons/1819/may/06/second-report){:target="_blank"} at the old rate from before the war, and two years later the Bank was paying out gold again. How much of the fall in prices came from that decision, and how much from the end of the war itself, these figures can't separate. For the lenders it was good news either way. They had lent in cheap wartime pounds and were now paid in pounds that bought more.

## Parliament Voted Its Best Tax Away

Someone had to pay the interest. During the war Pitt had introduced an income tax, [as an emergency measure](https://lawliberty.org/reforming-a-fiscal-revolution/){:target="_blank"}, and it made the wealthy carry a larger part of the cost than they had for more than a century. The prime minister in 1816, Lord Liverpool, wanted to keep it for a while, although his government had promised to drop it when the war was over.

People hated the tax, also because they had to tell an official what they earned. Henry Brougham, an opposition politician, campaigned in the provincial cities to have them send petitions to Parliament. Every petition led to a debate, and the newspaper reports of those debates brought in new petitions. When the vote came, [crowds stood outside waiting for the result](https://lawliberty.org/reforming-a-fiscal-revolution/){:target="_blank"}, and the government lost. The budget balance, which is what the state takes in minus what it spends, and on the second tab the balance before interest is paid:

{% capture code_budget %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)",
        "Central Government Gross Debt (Financial year end, market value £mn)",
        "Consols / long-term government bond yields",
        "Nominal UK GDP at market prices (£mn)",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Balance", "Market value", "Consol yield", "Nominal GDP"]

# a consol is a perpetual bond, so its yield times its market price is the coupon paid on it
data["Interest"] = data["Market value"] * data["Consol yield"] / data["Nominal GDP"]
data["Before interest"] = data["Balance"] + data["Interest"]

war = data["Balance"].loc["1793":"1815"]
peace = data["Balance"].loc["1816":"1898"]
war_average, peace_average = war.mean(), peace.mean()
surplus_years = (peace > 0).sum()

data = data.loc["1790":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="nd-budget" src="/assets/data/article-charts.json" label="Budget balance of the United Kingdom, the estimated interest on the debt and the balance before interest as a share of GDP, 1790 to 1913" code=code_budget mcp="Using the Bank of England's millennium of macroeconomic data, what was the public sector net lending or borrowing of the United Kingdom as a share of nominal GDP in each year from 1790 to 1913, and what were the consol yield and the market value of central government gross debt in those years?" %}

**After 1816 the British state came close to balancing its books for most of the century, with the interest included.**

That is harder than it sounds, because in the first years after the war the interest alone took [more than half of all tax revenue](https://doi.org/10.1017/S1053837200004697){:target="_blank"}. Liverpool cut the army, the navy and even the court of the Prince Regent. What remained was paid largely from taxes on things people bought, which [weighed on workers and the poor](https://lawliberty.org/reforming-a-fiscal-revolution/){:target="_blank"}, and the money went to those who had been able to lend to the state. The economist David Ricardo had another idea. He wanted to clear the debt "[by one great effort](https://doi.org/10.1017/S1053837200004697){:target="_blank"}", with a single tax on all property in the country. In the House of Commons another member called it "[the wildest of them all](https://api.parliament.uk/historic-hansard/commons/1823/mar/11/national-debt-reduction-bill){:target="_blank"}" and asked how anyone could divide it fairly over land, houses and goods. Nothing came of it. The income tax itself returned in 1842, when Robert Peel brought it back as a temporary measure.

Most of the larger deficits in the chart are wars, such as the one in the Crimea in the 1850s and the Boer War around 1900. The one of 1835 is of another kind. Parliament had abolished slavery in most of the empire, and the state borrowed to compensate the slave owners, while [the freed people received nothing](https://fullfact.org/economy/slavery-abolition-act-loan/){:target="_blank"}. What was left of that loan later became part of another bond, which was repaid in 2015.

## A Promise to the Lenders Was Kept

Much of the debt was in consols, government bonds that paid a fixed amount of interest every year and had no date on which the loan would be repaid. Whoever bought one had to trust governments that did not exist yet. The yield on consols, which is the yearly interest as a share of the price, and on the second tab consumer prices:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consols / long-term government bond yields", "Consumer price index"]
)
data.index = data.index.astype(str)
data.columns = ["Consol yield", "Consumer prices"]

average_yield = data["Consol yield"].loc["1822":"1913"].mean()
lowest_year = data["Consol yield"].loc["1790":"1913"].idxmin()
yearly_inflation = (data["Consumer prices"].loc["1913"] / data["Consumer prices"].loc["1822"]) ** (1 / 91) - 1

# consumer prices as an index with 1815 at 100
data["Consumer prices"] = data["Consumer prices"] / data["Consumer prices"].loc["1815"] * 100
data = data.loc["1790":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="nd-yields" src="/assets/data/article-charts.json" label="Yield on consols and the consumer price index of the United Kingdom, 1790 to 1913" code=code_yields mcp="What was the yield on consols in each year from 1790 to 1913 in the Bank of England's millennium of macroeconomic data, and how did the consumer price index of the United Kingdom change over those years, as an index with 1815 at 100?" %}

**To lend to the British state for ever, investors asked for little more than 3% a year.**

They could be satisfied with that because money kept its value. Prices went up and down with harvests and trade, but on the eve of the First World War they were somewhat lower than at the time of Waterloo.

The state did pay less interest over time, and it was careful about how. When it could borrow more cheaply, it gave the holders of an expensive bond a choice between a lower rate and their money back. In 1822 this was put to [more than 100,000 holders](https://api.parliament.uk/historic-hansard/commons/1822/feb/25/navy-five-per-cents){:target="_blank"} of bonds that paid 5%, half of them with small amounts. They had two weeks to object, which some members of Parliament thought far too short, and hardly anyone did. Those who refused [were paid off](https://api.parliament.uk/historic-hansard/commons/1888/mar/09/committee){:target="_blank"}.

The last great round came in 1888. The Chancellor, George Goschen, told Parliament that the bondholders thought their bonds were too large a sum for any government to repay. In his words, their answer was "[we smile at you; we defy you](https://api.parliament.uk/historic-hansard/commons/1888/mar/09/committee){:target="_blank"}". He offered them a lower rate as well, and it went down once more in 1903. Nobody could call it a default, since the bonds had always allowed the state to repay them.

## The Debt Stood Still While the Country Grew

After a century of careful budgets you would expect that a large part of the debt had been paid off. The debt and the size of the economy in pounds, both set to 100 in 1822, and on the second tab output and prices:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "Nominal UK GDP at market prices (£mn)",
        "GDP deflator at market prices",
        "Consols / long-term government bond yields",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Debt", "Nominal GDP", "Deflator", "Consol yield"]
data["Real GDP"] = data["Nominal GDP"] / data["Deflator"]

change = data.loc["1913"] / data.loc["1822"]
yearly_growth = change ** (1 / 91) - 1

# the share of the fall in the debt ratio that came from GDP and from repayment, in logs
fall = np.log(change["Nominal GDP"]) - np.log(change["Debt"])
share_growth, share_repayment = np.log(change["Nominal GDP"]) / fall, -np.log(change["Debt"]) / fall

# the debt ratio of 1913 had nothing been repaid after 1822
without_repayment = data["Debt"].loc["1822"] / data["Nominal GDP"].loc["1913"]

# as an index with 1822 at 100
index = data[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
index = (index / index.loc["1822"] * 100).loc["1822":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="nd-growth" src="/assets/data/article-charts.json" label="Public sector debt, nominal GDP, real GDP and the GDP deflator of the United Kingdom, 1822 to 1913" code=code_growth mcp="Using the Bank of England's millennium of macroeconomic data, how did the public sector debt, nominal GDP and the GDP deflator of the United Kingdom change from 1822 to 1913, each as an index with 1822 at 100?" %}

**In the 91 years after the peak the debt shrank by only a fifth, while the economy became more than five times as large.**

These were the decades in which Britain built its railways and its cotton mills grew into a world industry. All of that growth was in what the country made, since prices ended a little lower than they began. The debt that had weighed on the generation of Waterloo was an ordinary sum for its great-grandchildren.

Waiting for growth would not have been enough. The interest rate was higher than the growth of the economy, so if the government had borrowed the money for its interest, the debt would have grown faster than the country. Economic historians therefore [give the budgets most of the credit](https://www.economicsobservatory.com/what-can-we-learn-past-about-how-pay-crisis){:target="_blank"} for the nineteenth century. Growth made the debt small, and it could do so because taxpayers paid the interest year after year.

## Then and Now: After 1945 the Savers Paid

The Second World War left Britain with an even larger debt, more than two and a half times what it produced in a year. The government of 1946 had a country to rebuild and a health service to set up. The debt after both peaks, with the period after 1946 in more detail on the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
        "Nominal UK GDP at market prices (£mn)",
        "GDP deflator at market prices",
        "Consols / long-term government bond yields",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Debt", "Debt to GDP", "Nominal GDP", "Deflator", "Consol yield"]
data["Real GDP"] = data["Nominal GDP"] / data["Deflator"]

# the debt ratio by years since each peak
after_1822 = data["Debt to GDP"].loc["1822":"1913"].reset_index(drop=True)
after_1946 = data["Debt to GDP"].loc["1946":"1990"].reset_index(drop=True)
years_to_halve = [(series < series.iloc[0] / 2).idxmax() for series in (after_1822, after_1946)]

change = data.loc["1990"] / data.loc["1946"]

# as an index with 1946 at 100
index = data[["Debt", "Real GDP", "Deflator"]]
index = (index / index.loc["1946"] * 100).loc["1946":"1990"]
consol_yield = data["Consol yield"].loc["1946":"1990"]

# the debt ratio up to 2025: the millennium data ends in 2016, the Global Macro Database carries on
millennium_ratio = data["Debt to GDP"].loc["1946":"2016"]
recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
recent_ratio = recent.get_government_debt_to_gdp_ratio(countries="United Kingdom")
```
{% endcapture %}
{% include ft-chart.html id="nd-then-now" src="/assets/data/article-charts.json" label="Public sector debt of the United Kingdom as a share of GDP after 1822 and after 1946, with debt, real GDP, the GDP deflator and the consol yield from 1946 to 1990, and the debt ratio from 1946 to 2025" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did the public sector debt of the United Kingdom as a share of nominal GDP (measure 1) change from 1946 to 1990 compared with 1822 to 1913, and how did the debt in pounds, the GDP deflator and the consol yield change from 1946 to 1990? And what was the government debt to GDP ratio of the United Kingdom in each year from 2016 to 2025 in the Global Macro Database?" %}

**This time it took half as long to make the debt small, and prices rose twentyfold along the way.**

The economy grew faster than it had in the nineteenth century, and for a long time the budgets helped as well. What was new was how the lenders were treated. Savers were not free to take their money abroad, and banks were [made to hold large amounts of government debt](https://warwick.ac.uk/fac/soc/economics/research/centres/cage/news/01-07-20-rebuilding_after_the_second_world_war_what_lessons_for_today/){:target="_blank"}, so the state could borrow at rates that barely kept up with prices. Then inflation ran away in the 1970s, with the oil embargo of 1973 as one of the blows. Someone who had bought a consol just after the war, as safe an investment as their grandparents had known, had lost most of their money by then. The state paid every penny it had promised, in pounds that bought very little.

The years after the First World War show that careful budgets alone may not do it. The government ran surpluses before interest then as well, but [prices fell and the economy was weak](https://www.economicsobservatory.com/what-can-we-learn-past-about-how-pay-crisis){:target="_blank"}, and the debt stayed high.

After 1990 the debt rose again, first with the financial crisis of 2008 and then with the pandemic. In 2025 it was 102% of GDP, about as much as the country produced in a year.

So when a government is deep in debt, I would ask who is going to carry it before I look at the size. After Waterloo it was mostly the taxpayer, and after 1945 to a large extent the saver. The first way took a growing economy and three generations of people willing to pay for a war they had not seen. I think it also took peace, because one more war on the scale of the one with Napoleon would have undone decades of careful budgets.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1700 to 1913 and 1946 to 1990 (the debt ratio up to 2016): public sector debt, nominal GDP, the GDP deflator, the consumer price index, public sector net lending, the consol yield and the market value of central government debt. For 2016 to 2025, the government debt to GDP ratio of the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"}, yearly.

**How the series is built:** the debt is counted at face value and the ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. GDP before 1870 is reconstructed from output per sector. The consol yield is the coupon divided by the yearly average market price, of the 3% consol until 1888 and of its lower-coupon successors after that.

**What I did to it:** I took 1822 as the starting point because it is the year with the highest debt ratio before the twentieth century. Real GDP is nominal GDP divided by the deflator, so that it covers the same borders as the ratio. The split between growth and repayment is in logarithms, where the two add up exactly. The interest is estimated as the market value of the central government's debt times the consol yield, which for a perpetual bond is the coupon, and the balance before interest is net lending plus that estimate. Yearly rates are compound rates between the first and the last year.

**Limits:** the interest charge is an estimate and not a figure from the public accounts. It treats all debt as consols and combines a yearly average yield with a market value at the end of the financial year. The dataset's second debt measure differs before 1817 and puts 1816 at 214% of GDP, above the 194% of 1822. With 1815 as the starting year, the debt fell 20.4% up to 1913 and nominal GDP grew 4.6 times. The dates of the conversions, the return to gold and the income tax are from the historical literature and are not in the dataset.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barro, "[Government spending, interest rates, prices, and budget deficits in the United Kingdom, 1701-1918](https://ideas.repec.org/a/eee/moneco/v20y1987i2p221-247.html){:target="_blank"}" (Journal of Monetary Economics, 1987), which ties the deficits of two centuries to military spending. Martin Ellison and Andrew Scott, "[Managing the UK National Debt 1694-2018](https://www.aeaweb.org/articles?id=10.1257/mac.20180263){:target="_blank"}" (American Economic Journal: Macroeconomics, 2020), built on a dataset of every bond the government issued.

{% include ft-charts-script.html %}
