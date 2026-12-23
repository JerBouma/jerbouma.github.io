---
title: "How Many Times Has Greece Defaulted? Six Since 1826"
seo_title: "How Many Times Has Greece Defaulted? Six Times Since 1826"
date: 2028-03-07 15:00:00 +0100
last_modified_at: 2027-07-20
permalink: /articles/greece-sovereign-defaults
excerpt: "Greece borrowed abroad before it was a state, stopped paying within two years and spent much of the next century and a half shut out of foreign lending."
description: "How many times has Greece defaulted? Six times between 1826 and 2012: in 1826, 1843, 1860, 1893, 1932 and 2012. It spent 88 of 184 years since independence in default."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1820s Greek rebels fighting the Ottoman Empire raised money in London. It was the start of a long and uneasy relationship with foreign creditors."
cover:
  image: /assets/images/articles/greece-sovereign-defaults/cover.jpg
  alt: "A painting of a large crowd in Greek dress on a beach welcoming a young king on horseback with his officers, with a fortified town on a hill and warships firing a salute in the bay behind them."
  credit: "Peter von Hess, The Entry of King Otto of Greece into Nauplia on 6 February 1833 (1835), Neue Pinakothek, Munich, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Peter_v_Hess_K%C3%B6nig_Otto_v_Griechenland_(1).jpg"
  position: "50% 60%"
  creator: "Peter von Hess"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the early 1820s the Greeks rose against the Ottoman Empire, which had ruled them for nearly four centuries, and in London their cause was popular. Supporters there arranged two loans for the provisional government in 1824 and 1825, before there was a Greek state to repay them. Within two years the rebels had stopped paying.[^rt]

That first default set a pattern. By the count of Carmen Reinhart and Kenneth Rogoff, Greece stopped paying its foreign creditors six times between 1826 and 2012: in 1826, 1843, 1860, 1893, 1932 and 2012.[^rr] The defaults of 1843 and 1860 came while the first one was still unsettled. This is the story of those defaults, of why some were over in a few years while others lasted a generation, and of what the last one, inside the euro, changed.

## A State Born in Debt

The terms of those first loans were poor even for the time. They were sold far below their face value, and after commissions and interest kept back in advance, less than half of the money reached Greece. When the new state offered in 1829 to repay what it had actually received, the bondholders refused and held out for the full amount with interest.[^rt]

Britain, France and Russia had helped to win the war, and they chose a king for the new country: Otto, a seventeen-year-old prince from Bavaria, who landed at Nauplia in 1833. They also guaranteed a new loan for him. Less than a third of it reached the Greek treasury, and the rest went on fees, a payment to the Ottoman Empire and the cost of installing his regency, including a corps of Bavarian soldiers. When the first large repayments fell due in a downturn, the three powers demanded budget cuts over the objections of the king and of the population. Greece stopped paying in 1843, the year a revolt in Athens forced Otto to grant a constitution. His governments would not even negotiate about the loans of the 1820s, arguing that they were raised before Greece existed, and talks only picked up after he was deposed in 1862.[^rt]

Year after year the old default simply ran on:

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

**For half a century Greece was shut out of foreign lending, and in the end the bondholders got back about as much as had reached Greece.**

In 1878 they settled for roughly the sum that had reached Greece in the 1820s and gave up more than 50 years of unpaid interest. A default of this kind cost little while nobody would lend anyway. It became expensive once Greece wanted railways, roads and a navy, and the year after the settlement it sold bonds abroad again.

## Railways on Borrowed Money

The 1880s were a decade of building. Under prime minister Charilaos Trikoupis the state laid railways and roads and spent on the army and navy, and with the old debt settled, investors in Paris, Berlin and London were willing to pay for it. Within ten years Greece borrowed more than a year's GDP abroad.[^rt] The money went out faster than taxes came in:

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

**The budget was in deficit in every year from 1880 to 1892, by about 8% of GDP on average.**

By the early 1890s the new loans were mostly paying the interest on the old ones. In December 1893 Trikoupis's government told the creditors it could not pay and cut the interest on the foreign bonds to 30% of what was due. The debt ratio rose further after the default. My reading is that this was the drachma: the bonds were owed in gold francs, so as the drachma fell, they weighed more and more on an economy that earned drachmas. The data shows the jump, but not what caused it.

## A Lost War Brought a Foreign Commission

The default of 1893 lasted only about four years, and a war brought it to an end. In 1897 Greece went to war with the Ottoman Empire over Crete, was beaten within a month and needed money for the indemnity of the peace treaty. The great powers arranged a guaranteed loan, and Germany in particular insisted on a condition: an International Financial Commission with a delegate from each of six powers. It supervised the revenue of the state monopolies, the tobacco and stamp duties and the customs of Piraeus, and the bondholders were paid from that money first. The Greek government protested against this loss of sovereignty, but it had no real choice. The commission stayed until the German and Italian occupation of the Second World War.[^rt]

**With foreign officials collecting part of its revenue, Greece could borrow again, and its debt came down a long way before the First World War.**

The next default came from outside. In the 1920s Greece took in a large wave of refugees from Asia Minor and borrowed under the League of Nations to settle them. The Depression reached Greece late, but when Britain left the gold standard in September 1931, the drachma came under heavy pressure. Greece gave up gold in April 1932 and a month later stopped paying its foreign debt.[^laz] War, occupation and a civil war followed, and the settlement with the bondholders came only in 1964, more than thirty years later.

## Many Countries Defaulted More Often

Six defaults sounds like a lot, but over the same two centuries many countries stopped paying more often than Greece. Most of them are in Latin America, where young republics borrowed in London soon after independence, much as Greece did:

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

**Twenty-one of the 63 countries that the Global Macro Database follows from 1800 to 2012 had more debt crises than Greece.**

Argentina, Ecuador and Mexico had ten each. Germany and Austria, both among Greece's creditors in 2012, had six and seven. The database gives Greece four, because it takes the long default of the 19th century as one.

What sets Greece apart is how long its defaults lasted. A government in default cannot borrow abroad until it settles with its creditors, and the loss on a bond grows with every year in which nothing is paid. For a lender, the length of a default and the way it ends tell more than the count, which also depends on what one calls a default: a forced exchange of bonds counts, while a rescue loan that arrives before a payment is missed does not.

## Then and Now: a Record Exchange Left the Debt Higher

After the settlement of 1964 Greece paid its creditors for more than four decades, the longest stretch in its history. It joined the euro in 2001 and could borrow at rates close to Germany's. Late in 2009 a new government revealed that the budget deficit was far larger than had been reported, lenders took fright, and in 2010 Greece turned to the euro area and the IMF. Their loans came with conditions, set by the 'troika' of the European Commission, the European Central Bank and the IMF.

In the spring of 2012 private bondholders exchanged about €200 billion of Greek bonds for new ones worth less than half as much at face value, the largest debt restructuring any government had made.[^psi] Yet a year later the debt weighed more on the economy than before:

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

**The debt fell to 164% of GDP in 2012 and was back at 180% a year later.**

Private holders gave up about €107 billion, but the government borrowed from the euro area and the IMF to pay for the exchange and to rescue the Greek banks, which held many of the bonds, so the debt itself fell by far less. At the same time the economy kept shrinking, and it shrank faster than the debt.

What the exchange did change was the price of borrowing. Ten-year bonds yielded close to 30% in the month before the exchange and about 4% in August 2018, when the last of three loan programmes ended. By then most of the debt was owed to other governments, at low rates and over decades, so its size said little about what Greece paid each year.

The ratio peaked in 2020, the year of the pandemic, at about 209% of GDP, and then fell in each of the next five years, to 146% in 2025, its lowest since 2009. The debt itself hardly changed over those years, so the fall came from an economy that grew larger in euros, higher prices included.

The two short defaults, those of 1893 and 2012, went much the same way. Other governments lent the money to get through and put their own people next to the Greek treasury, in the form of a commission in 1898 and of the troika from 2010. The first default had neither, and it lasted more than 50 years. This is why, for any government, I would look past the number of its defaults, to how long the earlier ones took to settle and to who stands behind the borrower. Where other governments are willing to lend, a default is short or does not happen at all, as in [the Tequila crisis of 1994, when loans from the United States and the IMF kept Mexico paying](/articles/tequila-crisis-1994), although those governments then set the terms.

[^rt]: [Carmen Reinhart and Christoph Trebesch, The Pitfalls of External Dependence: Greece, 1829-2015 (Brookings Papers on Economic Activity, 2015)](https://www.brookings.edu/wp-content/uploads/2015/09/ReinhartTextFall15BPEA.pdf){:target="_blank"}
[^rr]: [Carmen Reinhart and Kenneth Rogoff, This Time Is Different: A Panoramic View of Eight Centuries of Financial Crises (NBER, 2008)](https://doi.org/10.3386/w13882){:target="_blank"}
[^laz]: [Sophia Lazaretou, Greece: from 1833 to 1949 (South-Eastern European Monetary and Economic Statistics, 2014)](https://www.nbs.rs/export/sites/NBS_site/documents/publikacije/konferencije/seemhn_dctf/III._GREECE.pdf){:target="_blank"}
[^psi]: [Jeromin Zettelmeyer, Christoph Trebesch and Mitu Gulati, The Greek Debt Restructuring: An Autopsy (Peterson Institute, 2013)](https://www.piie.com/sites/default/files/publications/wp/wp13-8.pdf){:target="_blank"}

### Data and method

**Source:** the default dates and the years in default are from Carmen Reinhart and Kenneth Rogoff, "This Time Is Different: Eight Centuries of Financial Folly" (Princeton University Press, 2009) and the data published with it. The tables are also in their working paper "[This Time Is Different: A Panoramic View of Eight Centuries of Financial Crises](https://doi.org/10.3386/w13882){:target="_blank"}" (NBER, 2008). The government debt, deficit, revenue, spending and GDP of Greece, yearly from 1848 to 2025, and the sovereign debt crises of 63 countries from 1800 to 2012 are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The bond yield is the OECD's monthly long-term interest rate.

**How the series is built:** a default runs from the first missed payment to the settlement with the creditors. In the data of Reinhart and Rogoff, Greece is in default on its foreign debt from 1826 to 1878, from 1894 to 1897, from 1932 to 1964 and in 2012. The Global Macro Database combines historical sources into one series per country. Its crisis variable takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that, and marks only the first year of a crisis.

**What I did to it:** I counted the years in default from 1829, the year Reinhart and Rogoff use for independence, to 2012. The country comparison keeps the 63 countries with a value in every year from 1800 to 2012. Debt and GDP after 2000 are converted from millions to billions of euros.

**Limits:** the share of years in default depends on the start and end dates of each default, which differ between authors. Reinhart and Rogoff give 50.6% for the years to 2006, where their yearly data counted from 1829 gives me 48.9%, and their tables date the fourth default in 1893 where the data starts it in 1894. Reinhart and Trebesch (2015) count four defaults and no separate ones in 1843 and 1860. Greek GDP in the 19th century is a reconstruction, and the debt series has breaks around 1884 and 1927. The amounts and terms of the loans, the events of 1893, 1898 and 1932 and the figures of the 2012 exchange are from the literature below and are not in the database.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the OECD directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carmen Reinhart and Christoph Trebesch, "[The Pitfalls of External Dependence: Greece, 1829-2015](https://www.brookings.edu/articles/the-pitfalls-of-external-dependence-greece-1829-2015/){:target="_blank"}" (Brookings Papers on Economic Activity, 2015), on each default, its length and what the creditors lost. Jeromin Zettelmeyer, Christoph Trebesch and Mitu Gulati, "[The Greek Debt Restructuring: An Autopsy](https://www.piie.com/sites/default/files/publications/wp/wp13-8.pdf){:target="_blank"}" (Peterson Institute working paper 13-8, 2013), on the exchange of 2012. Sophia Lazaretou, "[Greece: from 1833 to 1949](https://www.nbs.rs/export/sites/NBS_site/documents/publikacije/konferencije/seemhn_dctf/III._GREECE.pdf){:target="_blank"}" (South-Eastern European Monetary and Economic Statistics from the Nineteenth Century to World War II, 2014), on the drachma, the loans and the data.

{% include ft-charts-script.html %}
