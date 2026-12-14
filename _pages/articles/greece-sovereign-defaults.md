---
title: "How Many Times Has Greece Defaulted? Six Since 1826"
seo_title: "How Many Times Has Greece Defaulted? Six Times Since 1826"
date: 2027-07-20 15:00:00 +0200
last_modified_at: 2027-07-20
permalink: /articles/greece-sovereign-defaults
excerpt: "Greece defaulted on its foreign debt six times between 1826 and 2012, and spent 88 of the 184 years after its independence in default. Many countries defaulted more often, but few stayed in default as long."
description: "How many times has Greece defaulted? Six times between 1826 and 2012: in 1826, 1843, 1860, 1893, 1932 and 2012. It spent 88 of 184 years since independence in default."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Greece borrowed abroad before it was a state and stopped paying within two years. For most of the century and a half that followed, it was shut out of the bond market."
key_points:
  - "Greece defaulted on its foreign debt in 1826, 1843, 1860, 1893, 1932 and 2012, and was in default in 88 of the 184 years from 1829 to 2012, which is 48%."
  - "Before the default of 1893 the budget was in deficit in each of the 13 years from 1880 to 1892, by 8.2% of GDP on average, and the debt reached 157% of GDP."
  - "The bond exchange of 2012 took €107 billion off the bonds of private holders, and the debt was 180% of GDP a year later, higher than the 175% of 2011, because GDP fell faster than the debt."
cover:
  image: /assets/images/articles/greece-sovereign-defaults/cover.jpg
  alt: "A painting of a large crowd in Greek dress on a beach welcoming a young king on horseback with his officers, with a fortified town on a hill and warships firing a salute in the bay behind them."
  credit: "Peter von Hess, The Entry of King Otto of Greece into Nauplia on 6 February 1833 (1835), Neue Pinakothek, Munich, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Peter_v_Hess_K%C3%B6nig_Otto_v_Griechenland_(1).jpg"
  position: "50% 60%"
  creator: "Peter von Hess"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In March and April 2012 Greece exchanged €199 billion of its government bonds for new ones with a face value that was 53.5% lower. No government had restructured that much debt before. It was the sixth time since 1826 that Greece did not pay its foreign creditors in full, and of the 184 years from its independence in 1829 to 2012 it spent 88 in default.

How many times has Greece defaulted? Six times, in 1826, 1843, 1860, 1893, 1932 and 2012, or four times when the first three are counted as the single unbroken default that they were. Either count is quite ordinary, because 21 other countries had more debt crises over the same two centuries. What sets Greece apart is how long its defaults lasted. A government in default cannot borrow abroad until it has settled with its creditors, and Greece needed 53 years for the first settlement and 33 years for the one after 1932. I use the default dates of Carmen Reinhart and Kenneth Rogoff in "This Time Is Different" (2009), and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the Greek government's debt and budget from 1848 to 2018 and for the debt crises of 63 countries from 1800 to 2012.

## In Default for 87 of Its First 136 Years

Greece was in default before it was a state. The provisional government of the war of independence raised two loans in London, £800,000 in 1824 and £2 million in 1825, and stopped paying interest on them in 1826. The years in default next to the years since independence, and on the second tab the share:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the first and last year of each default on foreign debt, from the data of
# Reinhart and Rogoff (2009)
spells = [(1826, 1878), (1894, 1897), (1932, 1964), (2012, 2012)]

years = range(1829, 2013)
in_default = pd.Series(
    [int(any(first <= year <= last for first, last in spells)) for year in years], index=years
)

data = pd.DataFrame({"Years in default": in_default.cumsum()})
data["Years since independence"] = range(1, len(data) + 1)
data["Share"] = data["Years in default"] / data["Years since independence"]

# the first year of each sovereign debt crisis in the Global Macro Database
economics = Economics(start_date="1800-01-01", end_date="2012-12-31")

crises = economics.get_sovereign_debt_crisis(countries="Greece")
crisis_years = crises.index[crises["Greece"] == 1]
```
{% endcapture %}
{% include ft-chart.html id="gr-years" src="/assets/data/article-charts.json" label="The number of years Greece spent in default on its foreign debt against the years since its independence, and the share, 1829 to 2012" code=code_years mcp="In which years between 1800 and 2012 did a sovereign debt crisis start in Greece according to the Global Macro Database?" %}

**From 1829 to 1964 Greece was in default in 87 of 136 years, which is 64%.** The flat parts of the line are the only years in which it could borrow abroad: from 1879 to 1893, and from 1898 to 1931.

The first three defaults are really one long one. The loans of 1824 and 1825 were sold at less than 60% of their face value, so that Greece owed £2.8 million and received less than £1.3 million of it, after commissions and interest paid in advance. They stayed unpaid for more than 50 years.

Britain, France and Russia then made Otto of Bavaria king of Greece and guaranteed a new loan of 60 million francs for him, which was arranged in 1833. Greece stopped paying on that one in 1843, and the three powers had to pay the bondholders themselves. Reinhart and Rogoff date one more default in 1860, and their data has Greece in default without a break from 1826 to 1878.

A default of this kind costs little while a government cannot borrow anyway. It became expensive once Greece wanted railways and a navy and needed foreign money for them. In 1878 the holders of the old London loans settled for £1.2 million and gave up more than £10 million of unpaid interest, and Greece sold bonds abroad again the year after.

## Deficits of 8% of GDP Led to the Default of 1893

The debt was already large when the borrowing began. In 1848, the first year of the series, the government owed 4.3 times GDP, most of it unpaid loans with their arrears, and growth had brought that down to 138% by 1879. Debt against GDP, with the budget balance from 1880 on the second tab and revenue and spending on the third:

{% capture code_debt %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="1939-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries="Greece")
balance = economics.get_government_deficit_to_gdp_ratio(countries="Greece")
revenue = economics.get_government_revenue_to_gdp_ratio(countries="Greece")
spending = economics.get_government_expenditure_to_gdp_ratio(countries="Greece")

data = pd.DataFrame(
    {
        "Debt to GDP": debt["Greece"],
        "Balance": balance["Greece"],
        "Revenue": revenue["Greece"],
        "Spending": spending["Greece"],
    }
)
data.index = data.index.astype(str)

average_deficit = data["Balance"].loc["1880":"1892"].mean()
years_in_deficit = (data["Balance"].loc["1880":"1892"] < 0).sum()
average_revenue = data["Revenue"].loc["1880":"1892"].mean()
average_spending = data["Spending"].loc["1880":"1892"].mean()

debt_to_gdp = data["Debt to GDP"].loc["1848":"1939"]
budget = data[["Balance", "Revenue", "Spending"]].loc["1880":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="gr-debt" src="/assets/data/article-charts.json" label="Government debt of Greece as a share of GDP, 1848 to 1939, and the budget balance, revenue and spending of the government as a share of GDP, 1880 to 1913" code=code_debt mcp="What were the government debt to GDP ratio of Greece from 1848 to 1939 and the government deficit, revenue and expenditure of Greece as a share of GDP from 1880 to 1913, according to the Global Macro Database?" %}

**The budget was in deficit in each of the 13 years from 1880 to 1892, by 8.2% of GDP on average.**

The government spent 22.3% of GDP a year in that period and collected 14.0%, and foreign loans covered the gap. By 1893 the debt was 157% of GDP, and the new loans were needed to pay the interest on the old ones.

In December 1893 the government of Charilaos Trikoupis declared that the country could not pay, and cut the interest on its foreign bonds to 30% of what was due. The debt ratio went up after the default, to 211% of GDP in 1894. My reading is that this is the drachma: the bonds were owed in gold francs, and a currency that falls makes them larger against an economy measured in drachmas. The data shows the jump, but not what caused it.

This default was short because the creditors got supervision over part of the Greek revenue, which the bondholders of 1826 never had. Greece lost a war against the Ottoman Empire in 1897 and needed a loan for the indemnity, which is the spending of 51.7% of GDP in 1898. Six European powers arranged a guaranteed loan of 150 million gold francs, on the condition that an International Financial Commission with a delegate from each of them supervised the revenue of the state monopolies, the tobacco and stamp duties and the customs of Piraeus, and that the bondholders were paid from it first. Greece could borrow again, and the debt fell to 61% of GDP in 1913.

The fifth default came with the Depression. The debt was back at 100% of GDP in 1931, the year Britain left gold, and on 1 May 1932 Greece suspended its payments. A war, an occupation and a civil war followed, and the settlement with the bondholders came in 1964.

## Twenty-One Countries Had More Debt Crises

Other countries defaulted more often than Greece. The Global Macro Database marks for each country the first year of every sovereign debt crisis. The countries with six or more between 1800 and 2012, and Greece:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2012-12-31")

crises = economics.get_sovereign_debt_crisis()
crises.index = crises.index.astype(str)

# only the countries that the database follows over the whole period
crises = crises.loc["1800":"2012"]
crises = crises.loc[:, crises.notna().all()]

count = crises.sum().astype(int).sort_values(ascending=False, kind="stable")
countries_with_more = (count > count["Greece"]).sum()
countries_without = (count == 0).sum()

shown = count[(count >= 6) | (count.index == "Greece")]
```
{% endcapture %}
{% include ft-chart.html id="gr-countries" src="/assets/data/article-charts.json" label="The number of sovereign debt crises that started between 1800 and 2012 in the countries with six or more, and in Greece" code=code_countries mcp="How many sovereign debt crises started between 1800 and 2012 in Greece, Argentina, Ecuador, Mexico, Turkey, Germany and Austria according to the Global Macro Database?" %}

**The database counts four Greek debt crises between 1800 and 2012, and 21 of the 63 countries it follows over the whole period had more.**

Argentina, Ecuador and Mexico had ten each. Germany and Austria, which were among the creditors in 2012, had six and seven. The database dates the Greek ones in 1826, 1894, 1932 and 2012. It does not count 1843 and 1860 separately, because they fall inside the default that began in 1826.

So the number of defaults says little about a borrower. Greece had four or six, depending on the count, and two of them shut the country out of foreign lending for more than a generation. For a lender the length matters more than the count, because the loss on a bond in default grows with every year in which nothing is paid. The count also depends on what one calls a default. A missed coupon counts, and so does a forced exchange such as that of 2012, while a loan from other governments that arrives before a payment is missed does not.

## Then and Now: the 2012 Exchange Lowered the Debt Ratio for One Year

Greece then paid for 46 years, from 1965 to 2011, the longest stretch in its history. The default of 2012 came inside the euro, and it was settled within two months. Debt against GDP from 2000 to 2018, with the same ratio up to 2025 on the second tab, debt and GDP in euros on the third and the bond yield on the fourth:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries="Greece")
debt = economics.get_government_debt(countries="Greece")
gdp = economics.get_gross_domestic_product(countries="Greece")

# debt and GDP in billions of euros
data = pd.DataFrame(
    {
        "Debt to GDP": debt_to_gdp["Greece"],
        "Debt": debt["Greece"] / 1000,
        "GDP": gdp["Greece"] / 1000,
    }
)
data.index = data.index.astype(str)

# 2000 to 2018 for the first and third tab, the whole period for the second
until_2018 = data.loc["2000":"2018"]
peak_year = data["Debt to GDP"].idxmax()

change_2011_to_2013 = data.loc["2013"] / data.loc["2011"] - 1

# the monthly yield on 10-year government bonds
yields = economics.get_long_term_interest_rate(countries="Greece")
yields.index = yields.index.astype(str)
yields = yields.loc["2008-01":"2018-12"]
highest_yield = yields["Greece"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="gr-then-now" src="/assets/data/article-charts.json" label="Government debt of Greece as a share of GDP, 2000 to 2018 and 2000 to 2025, and in billions of euros next to GDP, 2000 to 2018, and the yield on 10-year Greek government bonds, 2008 to 2018" code=code_then_now mcp="What were the government debt to GDP ratio, the government debt and the gross domestic product of Greece in each year from 2000 to 2025, and the long-term interest rate of Greece in each month from 2008 to 2018?" %}

**The debt fell from 175% of GDP in 2011 to 164% in 2012 and was 180% in 2013.**

Private holders gave up about €107 billion in the exchange, but the debt itself fell by €51 billion in 2012, because the government borrowed from the euro area and the IMF to pay for the exchange and to recapitalise the Greek banks, which held many of the bonds. Between 2011 and 2013 the debt fell 9.8% and GDP fell 12.5%, so the ratio ended higher than where it started.

The bond yield changed far more than the debt ratio. Bonds of ten years yielded 29.2% in February 2012, the month before the exchange, and 4.2% in August 2018, when the last of three loan programmes ended. By then most of the debt was owed to other governments, at low rates and over decades, and the debt ratio of 189% in 2018 said little about what Greece paid each year.

The ratio went on to a peak of 209% of GDP in 2020 and then fell in each of the next five years, to 146% in 2025, its lowest since 2009. The debt itself rose from €351 billion to €363 billion between 2020 and 2025, so the fall came from a much larger GDP in euros, which includes higher prices.

The two short defaults, those of 1893 and 2012, went much the same way. In both, the creditors wrote off less than the headline suggests, other governments lent the money to get through, and they put their own people next to the Greek treasury, as a commission in 1898 and as the 'troika' of the European Commission, the European Central Bank and the IMF from 2010. The default of 1826 went differently, with no supervision and no foreign lending for 53 years. This is why I would look past the number of defaults of a government and at how long the earlier ones took to settle, and at who stands behind the borrower. Where other governments are willing to lend, a default is short or does not happen at all, as in [the Tequila crisis of 1994, when loans from the United States and the IMF kept Mexico paying](/articles/tequila-crisis-1994), although those governments then set the terms.


### Data and method

**Source:** the default dates and the years in default are from Carmen Reinhart and Kenneth Rogoff, "This Time Is Different: Eight Centuries of Financial Folly" (Princeton University Press, 2009) and the data published with it. The tables are also in their working paper "[This Time Is Different: A Panoramic View of Eight Centuries of Financial Crises](https://doi.org/10.3386/w13882){:target="_blank"}" (NBER, 2008). The government debt, deficit, revenue, spending and GDP of Greece, yearly from 1848 to 2025, and the sovereign debt crises of 63 countries from 1800 to 2012 are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The bond yield is the OECD's monthly long-term interest rate.

**How the series is built:** a default runs from the first missed payment to the settlement with the creditors. In the data of Reinhart and Rogoff, Greece is in default on its foreign debt from 1826 to 1878, from 1894 to 1897, from 1932 to 1964 and in 2012. The Global Macro Database combines historical sources into one series per country. Its crisis variable takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that, and marks only the first year of a crisis.

**What I did to it:** I counted the years in default from 1829, the year Reinhart and Rogoff use for independence, to 2012. The country comparison keeps the 63 countries with a value in every year from 1800 to 2012. Debt and GDP after 2000 are converted from millions to billions of euros.

**Limits:** the share of years in default depends on the start and end dates of each default, which differ between authors. Reinhart and Rogoff give 50.6% for the years to 2006, where their yearly data counted from 1829 gives me 48.9%, and their tables date the fourth default in 1893 where the data starts it in 1894. Reinhart and Trebesch (2015) count four defaults and no separate ones in 1843 and 1860. Greek GDP in the 19th century is a reconstruction, and the debt series has breaks around 1884 and 1927. The amounts and terms of the loans, the events of 1893, 1898 and 1932 and the figures of the 2012 exchange are from the literature below and are not in the database.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the OECD directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carmen Reinhart and Christoph Trebesch, "[The Pitfalls of External Dependence: Greece, 1829-2015](https://www.brookings.edu/articles/the-pitfalls-of-external-dependence-greece-1829-2015/){:target="_blank"}" (Brookings Papers on Economic Activity, 2015), on each default, its length and what the creditors lost. Jeromin Zettelmeyer, Christoph Trebesch and Mitu Gulati, "[The Greek Debt Restructuring: An Autopsy](https://www.piie.com/sites/default/files/publications/wp/wp13-8.pdf){:target="_blank"}" (Peterson Institute working paper 13-8, 2013), on the exchange of 2012. Sophia Lazaretou, "[Greece: from 1833 to 1949](https://www.nbs.rs/export/sites/NBS_site/documents/publikacije/konferencije/seemhn_dctf/III._GREECE.pdf){:target="_blank"}" (South-Eastern European Monetary and Economic Statistics from the Nineteenth Century to World War II, 2014), on the drachma, the loans and the data.

{% include ft-charts-script.html %}
