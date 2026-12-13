---
title: "How Britain Outgrew Its Debt After the Napoleonic Wars"
seo_title: "UK Debt After the Napoleonic Wars: 194% of GDP in 1822"
date: 2027-03-30 15:00:00 +0200
last_modified_at: 2027-03-30
permalink: /articles/uk-debt-after-napoleonic-wars
excerpt: "The UK's public debt peaked at 194% of GDP in 1822 and was 28% in 1913, without a default. The debt itself fell by only a fifth in those 91 years, while the economy grew 5.5 times."
description: "UK debt after the Napoleonic Wars peaked at 194% of GDP in 1822 and fell to 28% by 1913. Growth did most of it, on a budget that paid 6.5% of GDP in interest."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Two decades of war with France left the United Kingdom with a debt close to twice its yearly output. It never defaulted and never inflated the debt away, and the Bank of England's data shows what that took."
key_points:
  - "The public debt of the United Kingdom peaked at 194% of GDP in 1822, seven years after Waterloo, and was 28% of GDP in 1913, without a default."
  - "Between 1822 and 1913 the debt itself fell by a fifth, from £879 million to £707 million, while nominal GDP grew 5.5 times."
  - "It took 91 years and a budget that paid an estimated 6.5% of GDP in interest in 1822 without borrowing. After 1946, inflation cut a debt of 259% of GDP to 23% in 44 years."
cover:
  image: /assets/images/articles/uk-debt-after-napoleonic-wars/cover.jpg
  alt: "A hand-coloured print of the Great Hall of the Bank of England in 1808, a high room with tall windows where men and women in coats and bonnets stand at the counters and talk in small groups."
  credit: "Thomas Rowlandson and Augustus Charles Pugin, The Great Hall, Bank of England, 1808, The Metropolitan Museum of Art, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Great_Hall,_Bank_of_England_(Microcosm_of_London,_plate_7)_MET_DP874006.jpg"
  position: "50% 85%"
  creator: "Thomas Rowlandson and Augustus Charles Pugin"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1822, seven years after the Battle of Waterloo, the public debt of the United Kingdom stood at 194% of GDP. In 1792, the last year of peace before the wars with France, it had been 110.5%.

How did the UK carry its debt after the Napoleonic Wars without a default? Mostly by outgrowing it. By 1913 the debt was 28% of GDP, although the amount owed had fallen by only a fifth, because the economy had grown 5.5 times. That growth only counted because the budget paid the interest in full every year, and the interest rate was higher than the growth rate for the whole period. A government with a large debt can grow out of it, inflate it away or default, and here it did the first for almost a century. I follow the debt, the budget, the yield and the economy from 1700 to 1913 with the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and set it next to the debt the UK had after 1946.

## The Debt Peaked at 194% of GDP, Seven Years After the War

Every war of the eighteenth century left the debt higher than the one before. As a share of GDP it was 20% in 1700, 75% in 1748 after the War of the Austrian Succession, 103% in 1763 after the Seven Years' War and 136% in 1784 after the war in America. Each peace brought it down a little, and never back to where it started. The share of GDP, and on the second tab the debt in pounds:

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

The wars with revolutionary and Napoleonic France lasted from 1793 to 1815, with one short break, and they cost more than all the earlier ones together. The debt went from £267 million in 1792 to £889 million in 1815, which is 3.3 times as much.

Prices and output rose as well during the wars, so against GDP the debt went from 110.5% to 165%.

**The borrowing stopped in 1815, and the debt kept rising against GDP until it reached 194% in 1822.** In pounds it was 1.1% lower in 1822 than in 1815, so the rise came from the other side of the ratio. Nominal GDP fell 16.1% in those seven years, because the GDP deflator, the price of everything produced, fell 22.0%.

That fall in prices was partly a choice. The Bank of England had stopped paying out gold for its notes in 1797, and prices rose during the war. Parliament decided in 1819 to go back to gold at the old rate, and the Bank paid in gold again from 1 May 1821. A debt that had been borrowed in cheap wartime pounds was then owed in pounds that bought more.

## The Budget Paid 6.5% of GDP in Interest and Still Balanced

A debt of this size had to be serviced out of taxes that the war had already pushed up. The budget balance is what the public sector takes in minus what it spends, interest included, so a surplus means that the interest was paid without new borrowing. The balance as a share of GDP, and on the second tab my estimate of the interest and of the balance before interest:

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

During the wars the budget was in deficit in every one of the 23 years from 1793 to 1815, by 5.0% of GDP on average and by 12.8% in 1797.

In 1816 the deficit was 0.4% of GDP and in 1818 there was a small surplus. From 1816 to 1898 the balance averaged 0.0% of GDP, with a surplus in 51 of the 83 years.

**A balanced budget meant a great deal with this debt, because the interest came to about 6.5% of GDP in 1822.** That is my estimate, £29.4 million, from the market value of the debt and the yield on it. Before interest the budget therefore ran a surplus of about 7.2% of GDP in that year, and in none of the years from 1816 to 1898 was it in deficit before interest.

Parliament made this harder for itself. It voted the wartime income tax away in 1816, and the tax did not come back until 1842, so for a generation the interest was paid from duties on things like tea, sugar, beer and tobacco. The economist David Ricardo, who sat in Parliament from 1819, proposed to pay off the debt in one go with a levy on property, and found no support for it.

The larger deficits have clear causes. The deficit of 2.8% of GDP in 1835 is the loan that paid the compensation to slave owners under the Slavery Abolition Act of 1833. The one of 2.4% in 1855 is the Crimean War, and the largest, 4.2% in 1901, is the Boer War.

## Creditors Were Paid in Money That Kept Its Value

The other way to get rid of a debt is to pay it back in money that is worth less. Most of the debt was in consols, which were perpetual government bonds: they paid a fixed coupon and had no redemption date. The yield on consols, and on the second tab consumer prices with 1815 at 100:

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

The yield was 5.0% in 1815 and 3.8% in 1822, and after that year it did not rise above 4% again up to 1913. Its lowest point was 2.3% in 1897. Investors who lend for ever at less than 4% to a state that owes almost twice its GDP expect their interest to be paid, in money that keeps its value.

**From 1822 to 1913 the consol yield averaged 3.1%, and consumer prices rose 0.1% a year.** In 1913 prices were 11.8% lower than in 1815. Almost the whole yield was a real return, so the bondholders were paid in full, by taxpayers who mostly owned no bonds.

The government did lower its interest bill, but it did so by the rules. When yields had fallen below the coupon of a stock, it offered the holders a lower coupon or their money back at face value. In 1822 the 5% stock was converted to 4% that way, and in 1888 the Chancellor George Goschen converted the 3% consols to 2.75%, with a further step to 2.5% in 1903. A holder who did not like the new coupon could take the cash, which is why none of this counts as a default.

## The Economy Grew 5.5 Times and the Debt Fell by a Fifth

With no default and no inflation, the debt ratio could only fall through repayment or through growth. The ratio is the debt divided by nominal GDP, so its fall can be split exactly into the two. Debt and nominal GDP with 1822 at 100, and on the second tab nominal GDP split into output and prices:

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

**Between 1822 and 1913 the debt fell 19.5%, from £879 million to £707 million, and nominal GDP grew 5.5 times.**

In logs, growth accounts for 89% of the fall in the ratio and repayment for 11%. Had not a pound been repaid, the debt would have been 35% of GDP in 1913, where it was 28%.

All of that growth was real. Output at constant prices grew 6.1 times, which is 2.0% a year, while the deflator ended 10.1% lower than in 1822. These were the decades of the railways, steam and the cotton mills, and the tax base grew with them.

Growth could only do this because the interest was paid, which kept the debt from growing. Nominal GDP grew 1.9% a year and the consol yield averaged 3.1%. A government that had borrowed its interest would have seen the debt grow faster than the economy and the ratio rise year after year. So the 89% for growth understates the part played by the budget, which used 91 years of taxes to keep a debt that cost 3.1% from compounding.

## Then and Now: After 1946, Inflation Did in 44 Years What Growth Did in 91

The dataset has one higher peak. In 1946, after the Second World War, the debt of the United Kingdom was 259% of GDP. The two declines by years since the peak, with the debt, output and prices after 1946 on the second tab, the consol yield on the third and the debt ratio up to 2025 on the fourth:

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

By 1990 the debt was 23% of GDP, the lowest value after 1946. The ratio had halved within 10 years, where it took 38 years after 1822, and 44 years after that first peak it was at 76%.

**Between 1946 and 1990 the debt in pounds grew 6.0 times, and the price level rose 20 times.**

Real GDP grew 3.4 times, or 2.8% a year, which is faster than in the nineteenth century but explains only a small part of a ratio that fell to a tenth. The budget was in surplus in only 10 of the 45 years.

This time it was the creditors who paid. The consol yield went from 2.6% in 1946 to 15.2% in 1974, so the market price of a consol bought in 1946 fell 83%, and what was left was paid in pounds that bought less every year. After 1822 the holder of a consol kept both the capital and its purchasing power.

After 1990 the ratio rose again. It was 37% of GDP in 2007, before the financial crisis, and 88% in 2016, where the Bank of England's data ends. The Global Macro Database has 105% for 2020, the year of the pandemic, and in 2025 the debt was 102% of GDP.

For anyone who looks at a highly indebted government, the debt ratio therefore says little about who will carry it. The series to put next to it are the yield on the debt against the growth of nominal GDP, the budget balance before interest, and the price level. After 1822 taxpayers carried the debt for three generations through surpluses before interest, with yields above growth and stable prices. After 1946 the bondholders carried it, through inflation. The first route needs an economy that keeps growing and a Parliament that keeps taxing for as long as it takes. It also needs peace, I think, because the surpluses of 83 years are small next to the deficits of one war like the one that ended in 1815.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1700 to 1913 and 1946 to 1990, with the debt ratio up to 2016: public sector debt, nominal GDP, the GDP deflator, the consumer price index, public sector net lending, the consol yield and the market value of central government debt. For 2016 to 2025, the government debt to GDP ratio of the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"}, yearly.

**How the series is built:** the debt is counted at face value and the ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. GDP before 1870 is reconstructed from output per sector. The consol yield is the coupon divided by the yearly average market price, of the 3% consol until 1888 and of its lower-coupon successors after that.

**What I did to it:** I took 1822 as the starting point because it is the year with the highest debt ratio before the twentieth century. Real GDP is nominal GDP divided by the deflator, so that it covers the same borders as the ratio. The split between growth and repayment is in logarithms, where the two add up exactly. The interest is estimated as the market value of the central government's debt times the consol yield, which for a perpetual bond is the coupon, and the balance before interest is net lending plus that estimate. Yearly rates are compound rates between the first and the last year.

**Limits:** the interest charge is an estimate and not a figure from the public accounts. It treats all debt as consols and combines a yearly average yield with a market value at the end of the financial year. The dataset's second debt measure differs before 1817 and puts 1816 at 214% of GDP, above the 194% of 1822. With 1815 as the starting year, the debt fell 20.4% up to 1913 and nominal GDP grew 4.6 times. The dates of the conversions, the return to gold and the income tax are from the historical literature and are not in the dataset.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barro, "[Government spending, interest rates, prices, and budget deficits in the United Kingdom, 1701-1918](https://ideas.repec.org/a/eee/moneco/v20y1987i2p221-247.html){:target="_blank"}" (Journal of Monetary Economics, 1987), which ties the deficits of two centuries to military spending. Martin Ellison and Andrew Scott, "[Managing the UK National Debt 1694-2018](https://www.aeaweb.org/articles?id=10.1257/mac.20180263){:target="_blank"}" (American Economic Journal: Macroeconomics, 2020), built on a dataset of every bond the government issued.

{% include ft-charts-script.html %}
