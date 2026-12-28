---
title: "Civil War Greenbacks: How Paper Dollars Paid for a War"
seo_title: "Civil War Greenbacks: Inflation and the Long Road Back to Gold"
date: 2036-02-26 15:00:00 +0100
last_modified_at: 2036-02-26
permalink: /articles/civil-war-greenbacks
excerpt: "In 1862 the Union started paying its soldiers and suppliers in paper dollars that could not be exchanged for gold. Prices almost doubled during the war, and it took until 1879 before a greenback was worth its old amount of gold again."
description: "How the US Civil War greenbacks paid for the war: why the Union printed paper money, how far the dollar and prices moved, and how it got back to gold in 1879."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Nine months into the Civil War the Union had a large army to pay and almost no gold left in the Treasury. Congress answered with a kind of money the United States had never used before, paper dollars backed by nothing but the law that everyone had to accept them."
cover:
  image: /assets/images/articles/civil-war-greenbacks/cover.jpg
  alt: "Oil portrait of Salmon P. Chase in 1861, a balding man with long greying hair at the sides, in a black coat, dark waistcoat and white shirt front, looking to the left against a dark olive background."
  credit: "Salmon P. Chase, oil on canvas by Francis Bicknell Carpenter, 1861, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Salmon_P._Chase_Portrait_by_Carpenter_Wide.jpg"
  position: "50% 15%"
  creator: "Francis Bicknell Carpenter"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 25 February 1862 Abraham Lincoln signed the Legal Tender Act. It allowed the Treasury to print $150 million in notes that could not be exchanged for gold or silver, and it made them legal tender: anyone owed a debt, public or private, had to accept them in payment. Two exceptions were written into the law. Importers still had to pay their customs duties in coin, and the government still paid the interest on its bonds in coin, which in practice meant gold.[^act] The notes were printed in green ink on the back, and people soon called them greenbacks.

How did a country with a gold dollar end up paying for a war with paper, and how did it get back? The Union spent far more than it could raise in taxes or borrow, and printing money filled the gap. Getting back took far longer than the war itself. It needed fourteen years, a long fight in Congress and two Supreme Court rulings before a greenback was worth its old amount of gold again. I follow the episode in the yearly federal debt, consumer prices and output of the Global Macro Database and the dollar-pound rate of the Bank of England's millennium dataset, from 1855 to 1880, and set it next to France after the First World War.

## The Union Ran Out of Gold in the First Winter

When the war started in April 1861 nobody in Washington expected it to last long, and Salmon P. Chase, Lincoln's Treasury Secretary, planned to pay for it mostly with loans. The banks of New York, Boston and Philadelphia lent the government $150 million in gold that summer and autumn, and saw their own reserves drain away. In late December 1861, after a diplomatic quarrel with Britain made a second war look possible, they stopped paying out gold to their customers, and the Treasury had to do the same days later. The army still had to be paid and supplied, and by the start of 1862 Chase told Congress that the Treasury was nearly empty.

Taxes could not close the gap quickly. The federal government lived mostly on customs duties, and an income tax and new excise taxes took time to bring in money. So the debt rose year after year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="1880-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=["United States"])
deficit = economics.get_government_deficit_to_gdp_ratio(countries=["United States"])
```
{% endcapture %}
{% include ft-chart.html id="gbk-debt" src="/assets/data/article-charts.json" label="US federal debt and budget balance as a share of GDP, yearly from 1855 to 1880" code=code_debt mcp="What were the federal government debt and the budget balance of the United States as a share of GDP in each year from 1855 to 1880, from the Global Macro Database?" %}

**Federal debt went from about 1.5% of the economy's output in 1860 to about 30% in 1866.**

Most of that debt was bonds, sold to the public by the banker Jay Cooke through thousands of agents across the North. The greenbacks were a smaller part, about $450 million once Congress had approved two more issues, but they were the part that worked as money. Soldiers were paid in them and the government paid its suppliers with them, and because the law made them legal tender, nobody could refuse them in payment of a debt.

## A Paper Dollar Fell to Half Its Gold Value

Gold did not disappear. It was still needed for customs duties and for trade with other countries, and in New York it was bought and sold for greenbacks every day, first on the Stock Exchange and later in a room of its own. The British pound could still be exchanged for gold throughout, so its price in dollars shows how far the paper dollar stood below gold. Before the war a pound cost about $4.87:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2016-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound.index = pound.index.astype(str)
pound = pound.loc["1855":"1880"]
```
{% endcapture %}
{% include ft-chart.html id="gbk-pound" src="/assets/data/article-charts.json" label="US dollars per pound sterling, yearly averages from 1855 to 1880, with the gold parity" code=code_pound mcp="What was the dollar per pound exchange rate in each year from 1855 to 1880 in the Bank of England's millennium of macroeconomic data, and in which year was the pound most expensive?" %}

**In 1864 a pound cost about $10 on average, twice its price before the war, so a greenback was worth about half its face value in gold.**

The price moved with the war. Union victories made it more likely that the government would one day pay its notes in gold, and the greenback rose, while defeats and every new issue pushed it down. The worst moment came in July 1864, when General Grant's campaign in Virginia had stalled and Confederate troops reached the edge of Washington. On 11 July a hundred gold dollars cost about 285 greenback dollars.[^mitchell] After the war ended in April 1865 the greenback recovered part of the way, but it stayed well below its gold value for more than a decade.

## Prices Almost Doubled in Five Years

A dollar that bought less gold also bought less of everything else. Inflation is the yearly change in the average level of consumer prices, and in the North it reached about a quarter a year in 1863 and 1864:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

cpi = economics.get_consumer_price_index(countries=["United States"], period="yearly")
inflation = economics.get_inflation_rate(countries=["United States"], period="yearly")
cpi.index = cpi.index.astype(str)
inflation.index = inflation.index.astype(str)

# the price level with 1860, the last year before the war, at 100
price_level = cpi.loc["1855":"1880"] / cpi.loc["1860"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gbk-prices" src="/assets/data/article-charts.json" label="US consumer prices with 1860 = 100 and yearly inflation, from 1855 to 1880 and from 1855 to 2025" code=code_prices mcp="What was the US consumer price index in each year from 1855 to 1880 with 1860 set to 100, and what was the yearly US inflation rate from 1855 to 2025, from the Global Macro Database?" %}

**By 1865 consumer prices in the United States were almost twice as high as in 1860.**

Wages did not keep up. The economist Wesley Clair Mitchell, who collected the wages and prices of the war years half a century later, found that pay rose far more slowly than prices, so that most workers could buy less with what they earned until well after the war.[^mitchell] Anyone owed a fixed sum, such as a lender or a widow living on a pension, lost even more. Those who owed money gained, and so did the government, whose debts in greenbacks shrank in value.

The Confederacy printed its own paper money with far less to back it, and prices in the South rose much further than in the North. Those prices are not in this series, which follows the Union. Once the dollar was tied to gold again, US prices were about the same in 1913 as in 1879. In 2025 US consumer prices rose by 2.7%, and they were about 32 times their level of 1879.

## The Economy Grew Into Its Paper Money

After the war the question was how to get back to gold. Hugh McCulloch, Treasury Secretary from 1865, wanted to take greenbacks out of circulation so that prices would fall and the paper dollar would climb back to its gold value. Congress allowed him to do so in April 1866, but falling prices hurt farmers and others in debt, and in early 1868 Congress stopped the withdrawals. The greenback was now a political question, and in 1870 it came before the Supreme Court. Chase, by then Chief Justice, wrote the majority opinion that the greenbacks could not be forced on lenders for debts made before 1862, a ruling against the notes he had issued himself. A year later, with two new justices, the Court reversed it.[^court]

In January 1875 Congress settled it with the Specie Resumption Act: from 1 January 1879 the Treasury would exchange greenbacks for gold coin at the old rate.[^resumption] John Sherman, Treasury Secretary from 1877, sold bonds for gold to build up a reserve. In the meantime the economy did most of the work:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="1880-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["United States"])
cpi = economics.get_consumer_price_index(countries=["United States"], period="yearly")
gdp.index = gdp.index.astype(str)
cpi.index = cpi.index.astype(str)

# real GDP and consumer prices with 1865, the last year of the war, at 100
growth = pd.DataFrame({
    "Real GDP": gdp.loc["1865":"1880", "United States"] / gdp.loc["1865", "United States"] * 100,
    "Consumer prices": cpi.loc["1865":"1880", "United States"] / cpi.loc["1865", "United States"] * 100,
})
```
{% endcapture %}
{% include ft-chart.html id="gbk-growth" src="/assets/data/article-charts.json" label="US real GDP and consumer prices, yearly from 1865 to 1880, 1865 = 100" code=code_growth mcp="What were the inflation-adjusted GDP and the consumer price index of the United States in each year from 1865 to 1880, with 1865 set to 100, from the Global Macro Database?" %}

**Between 1865 and 1879 consumer prices fell by about 40% while the economy's real output grew by about 70%.**

The amount of money in circulation shrank a little after the war, while the country using it got much larger. Railways reached the West, farms and factories produced more, and the same money had far more work to do, which pushed prices down. The long fall in prices of the 1870s, after the [Panic of 1873](/articles/panic-of-1873), was hard on farmers and debtors, and it is told in the article on the [long deflation](/articles/long-deflation-1873-1896). By December 1878 a greenback was worth its full face value in gold, and when the Treasury opened its doors on 2 January 1879 few people came to swap their notes. Now that a note could be swapped for gold at any time, most people saw no reason to do it.

One thing did not come back. The exchange rate returned to its pre-war level, but prices did not: in 1879 they were still about a fifth higher than in 1860, while prices in Britain were a little lower than in 1860. The old gold rate came back without the old prices, and the data shows that gap, not what made it possible.

## Then and Now: France Chose a Fifth of the Old Value

France faced the same choice after the First World War. It had paid for the war with loans from the Bank of France and with paper money that could not be exchanged for gold, and by the mid-1920s the franc was falling fast. Britain chose to go back to its old gold rate in 1925, as it had [after the Napoleonic wars](/articles/bank-restriction-act-1797), and [paid for it](/articles/churchill-gold-standard-1925) with years of high unemployment. France did not. Raymond Poincaré, who returned as prime minister in July 1926, steadied the franc that year, and the law of 25 June 1928 tied it to gold again at about a fifth of its pre-war value.[^franc] Counted from the last year before each war:

{% capture code_franc %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2016-12-31")

pound = economics.get_millennium_of_macroeconomic_data(series="$/£ exchange rate")
pound.index = pound.index.astype(str)

france = Economics(start_date="1913-01-01", end_date="1932-12-31")

franc = france.get_exchange_rates(countries=["France"], period="yearly", gmdb_source=True, rounding=8)
franc.index = franc.index.astype(str)

# each currency's value against gold, the last year before the war = 100:
# the dollar against the pound's gold parity of $4.8665 from 1860, the franc against the dollar from 1913
dollar = 4.8665 / pound.loc["1860":"1879", "$/£ exchange rate"] * 100
french_franc = franc.loc["1913", "France"] / franc.loc["1913":"1932", "France"] * 100
paper = pd.DataFrame({"US dollar from 1860": dollar.values, "French franc from 1913": french_franc.values}, index=range(20))
```
{% endcapture %}
{% include ft-chart.html id="gbk-franc" src="/assets/data/article-charts.json" label="Value of the US dollar from 1860 and the French franc from 1913 against a currency tied to gold, by years from the year before each war, year 0 = 100" code=code_franc mcp="What was the dollar per pound exchange rate from 1860 to 1879 in the Bank of England's millennium of macroeconomic data, and the yearly French franc per US dollar rate from 1913 to 1932 from the Global Macro Database, each as an index with its first year at 100?" %}

**At its lowest the greenback was worth about half its old gold value and the franc about a sixth, and in the end the dollar went back to 100 while France settled at about 20.**

France's choice meant that those who had lent to the state in francs lost four fifths of their money in gold, while its exports became cheap and its economy grew well in the late 1920s. The United States asked fourteen years of patience instead, and its lenders were paid back in full. Both choices had a cost. The data shows who carried it in each country, but it can't say which choice was better.

For a professional, the episode shows what a return to an old exchange rate asks of a country. Its prices have to come down against those of the anchor, and that is far less painful when output grows fast at the same time, as American output did in the 1870s. Next to the market rate against the old one, I would watch prices against those of the anchor country and how fast output grows while the amount of money stands still.

[^act]: [An Act to authorize the Issue of United States Notes, 25 February 1862, 12 Stat. 345 (govinfo)](https://www.govinfo.gov/link/statute/12/345){:target="_blank"}
[^mitchell]: [Wesley Clair Mitchell, A History of the Greenbacks (University of Chicago Press, 1903)](https://www.archive.org/download/historyofgreenba00mitcuoft/historyofgreenba00mitcuoft.pdf){:target="_blank"}
[^court]: [Hepburn v. Griswold, 75 U.S. 603 (1870)](https://www.law.cornell.edu/supremecourt/text/75/603){:target="_blank"}, and [Legal Tender Cases (Knox v. Lee), 79 U.S. 457 (1871)](https://www.law.cornell.edu/supremecourt/text/79/457){:target="_blank"}
[^resumption]: [Specie Payment Resumption Act of 14 January 1875, text (World Gold Council)](https://www.gold.org/sites/default/files/documents/1875jan14.pdf){:target="_blank"}
[^franc]: [French Monetary Law of 25 June 1928, text (World Gold Council)](https://www.gold.org/sites/default/files/documents/1928jun25.pdf){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for US federal debt and the budget balance as a share of GDP, consumer prices, inflation and real GDP, 1855 to 2025, and for the franc per US dollar, 1913 to 1932; the Bank of England's A millennium of macroeconomic data (version 3.1, Thomas and Dimsdale) for the dollar per pound, 1855 to 1880. The events come from the sources listed above.

**How the series is built:** debt and the budget balance are those of the federal government, as a share of output in the same year. Consumer prices are a yearly index, built for the war years mainly from prices in the Northern states, with the values of 1860, 1872 and 1879 carried forward from the year before. The exchange rates are yearly averages, so they smooth out the extremes of single weeks such as July 1864. Real GDP is total output at constant prices, not output per person.

**What I did to it:** I set consumer prices to 100 in 1860 and, for the years after the war, real GDP and prices to 100 in 1865. For the comparison with France I turned each exchange rate into the value of the currency against gold: the gold parity of $4.8665 per pound divided by the dollar price of a pound, and the franc price of a dollar in 1913 divided by its price in each year, with the dollar from 1860 and the franc from 1913, the last year before each war, at 100.

**Limits:** the price and output figures for the 1860s are reconstructions from scattered records and are less precise than modern statistics. They cover the Union, not the Confederacy. The value of the dollar against gold is measured through the pound, which also moved a little within its gold points.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Wesley Clair Mitchell, [A History of the Greenbacks](https://www.archive.org/download/historyofgreenba00mitcuoft/historyofgreenba00mitcuoft.pdf){:target="_blank"} (1903), on the issues, the gold price and what they did to wages and prices. Charles W. Calomiris, "[Greenback Resumption and Silver Risk: The Economics and Politics of Monetary Regime Change in the United States, 1862-1900](https://www.nber.org/papers/w4166){:target="_blank"}" (NBER Working Paper 4166, 1992), on how the expected return to gold drove the greenback's value.

{% include ft-charts-script.html %}
