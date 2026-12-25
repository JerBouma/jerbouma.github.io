---
title: "The Cyprus Bail-In of 2013: Large Depositors Paid"
seo_title: "Cyprus Bail-In 2013: How Depositors Paid for the Banks"
date: 2035-08-14 15:00:00 +0200
last_modified_at: 2035-08-14
permalink: /articles/cyprus-bail-in-2013
excerpt: "In March 2013 Cyprus became the first euro country where bank depositors lost money to save its banks: Laiki Bank was closed and 47.5% of the large deposits at Bank of Cyprus became shares. Unemployment rose to almost 17%."
description: "The Cyprus bail-in of 2013: why depositors above €100,000 paid for two failed banks, how the first deal fell apart, and what it cost the island's economy."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Every euro country that rescued its banks before 2013 had done it with taxpayers' money. Cyprus could no longer borrow that money, and its European partners would not lend it the money for its two largest banks, so the people who had their savings in those banks were asked to pay instead."
cover:
  image: /assets/images/articles/cyprus-bail-in-2013/cover.jpg
  alt: "Looking up at the pale grey stone walls of a modern building with deep, narrow window openings against a clear blue sky."
  credit: "Central Bank of Cyprus, Nicosia, September 2012, photo by Michal Osmenda, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Central_Bank_of_Cyprus_(8132810514).jpg"
  position: "50% 50%"
  creator: "Michal Osmenda"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the early hours of Saturday 16 March 2013, after a night of talks in Brussels, the finance ministers of the euro area and the new government of Cyprus agreed on a rescue of the island's banks. It came with a condition no euro country had accepted before: a one-off levy on every bank deposit in Cyprus, 6.75% on savings below €100,000 and 9.9% on everything above.[^bruegel] That Saturday morning people queued at cash machines across the island, and the banks did not open again for almost two weeks.

How did savers end up paying for the banks of a member of the euro? The two largest banks of Cyprus had lost most of their capital in Greece, and the government that should have rescued them had already lost access to the bond market. The levy was voted down, and a week later a second deal spared every deposit up to €100,000 and put the losses on the large depositors instead. I follow Cyprus from 2005 to 2025 in the yearly series of the Global Macro Database and the monthly unemployment rate of Eurostat, and the share prices of European banks around March 2013 and around the sale of Spain's Banco Popular in June 2017.

## Banks Far Too Large for the Island

Cyprus joined the European Union in 2004 and the euro in 2008, and its banks grew much faster than the economy around them. They paid good rates on deposits, a large part of which came from abroad, and they lent the money to Cypriot households for houses and to firms in Greece. By the European Commission's count the banks of Cyprus, the cooperative banks included, held assets of more than five times the country's output.[^ec]

Greece was where it went wrong. Bank of Cyprus and Laiki Bank, the two largest banks, had lent about as much in Greece as the whole Cypriot economy produced in a year, and they had bought several billion euros of Greek government bonds. In the [Greek debt exchange of 2012](/articles/greece-sovereign-defaults), when private bondholders took a loss of more than half, the Cypriot banks wrote off about three quarters of the face value of their Greek bonds.[^ec] Their Greek loans went bad as the Greek economy shrank, and Laiki had to live on emergency loans from the Central Bank of Cyprus.

In the spring of 2012 the government agreed to put €1.8 billion into Laiki, about a tenth of the country's output, and in June it asked the other euro countries for help. It could no longer borrow from investors and had already taken a loan from Russia to pay its bills for 2012. Its debt had risen quickly:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=["Cyprus", "Ireland"])
debt.index = debt.index.astype(str)

# general government gross debt as a share of GDP, 2005 to 2018 and to 2025
crisis = debt.loc["2005":"2018"]
long_run = debt.loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cyb-debt" src="/assets/data/article-charts.json" label="Government debt of Cyprus and Ireland as a share of GDP, yearly from 2005 to 2018 and to 2025" code=code_debt mcp="In the Global Macro Database, what was the general government debt to GDP ratio of Cyprus and Ireland in each year from 2005 to 2025, and in which year was each country's ratio highest?" %}

**From 2008 to 2013 the debt of the Cypriot state more than doubled, from under half of the country's output to more than all of it.**

Ireland shows the road Cyprus could not take. When the Irish banks failed in 2008, the state guaranteed their debts and recapitalised them with public money, and its debt went from about a quarter of output to more than all of it. The rescue of the two Cypriot banks needed about €10 billion, more than half of the island's output in a year.[^ec] Lending that to the state would have left it with a debt that the other euro countries and the IMF did not think it could ever repay, so the money had to come from somewhere else.

## A Levy on Every Savings Account

The deal of 16 March tried to spread the cost as thinly as possible. By taking a little from every account it kept the rate low for each saver, and it left the government's own bonds alone. To the people in the queues it looked very different. Deposits below €100,000 were meant to be guaranteed in every country of the European Union, and here was a euro government taking a part of them anyway.

The banks were closed for the Monday and the days after, while the government tried to change the plan so that small savers would be spared. It didn't help. On Tuesday 19 March the Cypriot parliament voted on the levy: 36 members voted against, 19 abstained and not one voted in favour.[^vote] The finance minister flew to Moscow to ask Russia for a loan and came back without one. Two days after the vote the European Central Bank gave Cyprus a deadline: it would keep lending to Laiki through the central bank until Monday 25 March, and after that only if a rescue programme was in place that made the banks solvent.[^ecb] Without that lending Laiki could not open its doors again, and the rest of the banking system would most likely have gone down with it.

## The Large Depositors Paid for Two Banks

The second deal, reached in the night to 25 March, left the small savers alone and was far harder on everyone else. Laiki was closed. Its deposits up to €100,000 were moved to Bank of Cyprus with its loans in Cyprus and Britain, and the deposits above €100,000 stayed behind in what was left of Laiki, to be paid out of whatever its remaining assets would fetch. At Bank of Cyprus the part of each deposit above €100,000 was frozen and more than a third of it was turned into shares straight away. In July 2013 the total was raised to 47.5%.[^boc] Shareholders and bondholders of both banks lost almost everything. The euro countries and the IMF made up to €10 billion available to the state, none of it for these two banks.

When the banks opened again on Thursday 28 March, they did so with capital controls: limits on cash withdrawals, on payments between banks and on money sent abroad. Inside the euro area a euro in a Cypriot bank was suddenly worth less than a euro anywhere else, because it could not be taken out. The controls were eased step by step and lifted completely in April 2015, two years after they were put in place.[^controls]

Investors elsewhere asked the question the deal raised: if large depositors could lose money in Cyprus, could they lose it in Spain or Italy too? European bank shares fell for two weeks:

{% capture code_banks %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["EUFN", "SAN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-03-01", end_date="2013-04-30", benchmark_ticker=None)

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

# closing price of Friday 15 March 2013, before the first deal, at 100
prices = prices / prices.loc["2013-03-15"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cyb-banks" src="/assets/data/article-charts.json" label="Shares of European banks and Banco Santander, daily from 1 March to 30 April 2013, 15 March 2013 = 100" code=code_banks mcp="What were the daily closing prices of EUFN and SAN from 1 March to 30 April 2013, set to 100 on 15 March 2013, and how far did each fall by 27 March 2013?" %}

**At the lowest point, at the end of March, Banco Santander's shares were about 13% below their level before the first deal.**

European banks as a whole fell less, about 7%, and were back above their level of mid-March by the end of April, while Santander had made up about half of its fall. There was no run on banks outside Cyprus. Depositors in the rest of the euro area could read in the second deal that savings below €100,000 were safe, and the capital controls kept the problem inside the island.

## The Island Paid in Jobs

The slump in Cyprus did not start with the bail-in. Output had been falling since 2012 and about one in seven workers was already without a job in January 2013. The bail-in made it far deeper. Firms lost their working capital in the frozen deposits, the controls made it hard to pay suppliers abroad, and the banks that were left lent very little while they worked through their bad loans:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Cyprus"])
gdp.index = gdp.index.astype(str)

# real GDP with 2008, the year before the recession, at 100
output = gdp / gdp.loc["2008"] * 100

unemployment = economics.get_unemployment_rate(countries=["Cyprus"], period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["2008-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="cyb-economy" src="/assets/data/article-charts.json" label="Real GDP of Cyprus, yearly from 2008 to 2025 with 2008 = 100, and its monthly unemployment rate from January 2008 to December 2025" code=code_economy mcp="What was the inflation-adjusted gross domestic product of Cyprus in each year from 2008 to 2025 with 2008 set to 100, and what was its monthly unemployment rate from January 2008 to December 2025, with its highest month?" %}

**Unemployment peaked at almost 17% in the autumn of 2013, more than four times its level of 2008.**

Real output fell by about a ninth from 2011 to 2014 and only passed its level of 2008 again in 2017. Consumer prices fell every year from 2013 to 2016, which made every loan on the island heavier to carry. Cyprus left its programme in March 2016. [Iceland, which let its banks fail in 2008](/articles/iceland-financial-crisis-2008), is the other small island with oversized banks. It let its currency fall, and its unemployment never rose as high as in Cyprus.

The recovery that followed was long. In 2025 the real output of Cyprus was about half as large again as in 2008, and in December 2025 its unemployment rate was 4.0%, about the level of the years before the crisis. Government debt, which had risen to more than all of the country's output, was back at about half of it.

## Then and Now: In 2017 Spain Sold a Failed Bank for One Euro

What Cyprus was pushed into in one weekend was already being written into the law of the European Union. The Bank Recovery and Resolution Directive, which applies to bail-ins from 2016, says that when a bank fails its shareholders and bondholders take the first losses, that deposits up to €100,000 are protected, and that the larger deposits of people and small firms are among the last to lose. The Single Resolution Board, the euro area's authority for failing banks, used it for the first time on Banco Popular, Spain's sixth largest bank, which had lost deposits quickly in the spring of 2017. On Tuesday 6 June the European Central Bank judged that it was failing, and before the markets opened the next morning the board had written off its shares and junior bonds and sold the bank to Banco Santander for one euro.[^popular] No depositor lost anything, and the bank opened as usual:

{% capture code_popular %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SAN", "EUFN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-05-01", end_date="2017-06-30", benchmark_ticker=None)

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

# closing price of 6 June 2017, the evening Banco Popular was resolved, at 100
prices = prices / prices.loc["2017-06-06"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cyb-popular" src="/assets/data/article-charts.json" label="Shares of Banco Santander and European banks, daily from 1 May to 30 June 2017, 6 June 2017 = 100" code=code_popular mcp="What were the daily closing prices of SAN and EUFN from 1 May to 30 June 2017, set to 100 on 6 June 2017, and how much did each change by 9 June 2017?" %}

**In the three days after the sale, Santander's shares rose by about 8% and European bank shares hardly moved.**

The difference with Cyprus is in who carried the loss. Popular's shareholders and the holders of its riskiest bonds took it, and the buyer was a large bank that could put in fresh capital, so the losses stopped there. In Cyprus the hole was so large and the banks had so few bondholders that the losses reached the deposits, and the state behind them could not borrow. The rules also don't decide what happens when a government thinks a failure is too dangerous: when Silicon Valley Bank failed in California in March 2023, the United States protected every deposit, large or small.

For a professional, the figures to watch are the ones that decided Cyprus. The first is how much of a bank's funding is made up of deposits above the guarantee and how much of shares and bonds that can take a loss before those deposits do. The second is the size of the banks against the state that stands behind them, and whether that state can borrow at all when they fail.

[^bruegel]: [Zsolt Darvas, "Cyprus deal: the right intentions but major flaws", Bruegel, 18 March 2013](https://www.bruegel.org/blog-post/cyprus-deal-right-intentions-major-flaws){:target="_blank"}
[^ec]: [European Commission, The Economic Adjustment Programme for Cyprus, Occasional Paper 149, May 2013](https://ec.europa.eu/economy_finance/publications/occasional_paper/2013/pdf/ocp149_en.pdf){:target="_blank"}
[^vote]: [Al Jazeera, "Cypriot MPs reject tax on bank deposits", 20 March 2013](https://www.aljazeera.com/amp/economy/2013/3/20/cypriot-mps-reject-tax-on-bank-deposits){:target="_blank"}
[^ecb]: [European Central Bank, Governing Council decision on Emergency Liquidity Assistance requested by the Central Bank of Cyprus, 21 March 2013](https://www.ecb.europa.eu/press/pr/date/2013/html/pr130321.en.html){:target="_blank"}
[^boc]: [Bank of Cyprus, Recapitalisation through bail-in and resolution exit, announcement of 30 July 2013](https://www.bankofcyprus.com/en-gb/group/news-archive/Recapitalisation-through-Bail-in-and-Resolution-Exit-Bank-of-Cyprus-Announcement){:target="_blank"}
[^controls]: [The Irish Times, "Cyprus to lift all capital controls on Monday", 3 April 2015](https://www.irishtimes.com/business/economy/cyprus-to-lift-all-capital-controls-on-monday-1.2163953){:target="_blank"}
[^popular]: [Single Resolution Board, press release on the resolution of Banco Popular, 7 June 2017](https://www.srb.europa.eu/en/node/315){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the yearly government debt of Cyprus and Ireland and the real GDP of Cyprus from 2005 to 2025, and Eurostat for the monthly unemployment rate of Cyprus from January 2008 to December 2025. Daily share prices of the iShares MSCI Europe Financials ETF (EUFN) and of Banco Santander's shares listed in New York (SAN) for March and April 2013 and for May and June 2017 are from FinancialModelingPrep. The size of the banks, their losses in Greece and the cost of the rescue are from the European Commission's report on the programme of May 2013.

**How the series is built:** government debt is the gross debt of the general government at the end of each year as a share of that year's GDP. Real GDP is total output at constant prices, not output per person. The unemployment rate is monthly and seasonally adjusted. The share prices are closing prices in US dollars, not adjusted for dividends.

**What I did to it:** I set real GDP to 100 in 2008, the year before the global financial crisis reached Cyprus, and the share prices to 100 at the close of Friday 15 March 2013, the last trading day before the first deal, and of Tuesday 6 June 2017, the evening Banco Popular was resolved. The fall of European banks and Santander in 2013 is measured to their lowest close at the end of March, and the move in 2017 to the close of 9 June. I use closing prices without the dividend adjustment, because the adjusted series of Santander jumps by about 8% on 9 April 2013, a day its shares hardly moved, and over two months the dividends make little difference.

**Limits:** the Cypriot banks were closed during the two weeks the article is about and the data has no share prices of Cypriot banks for those weeks, and Banco Popular's own shares were cancelled in its resolution. The yearly series can't separate the effect of the bail-in from the recession that had started in 2012, and the database dates the start of the Cypriot banking crisis to 2011. Ireland and Cyprus differ in more than the way they rescued their banks.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and Eurostat directly ([Economics docs](/projects/financetoolkit/docs/economics)) and share prices from FinancialModelingPrep. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Alexander Michaelides, "[Cyprus: from boom to bail-in](https://doi.org/10.1111/1468-0327.12040){:target="_blank"}" (Economic Policy, 2014, vol. 29, no. 80), on how the banks grew and why the rescue took the form it did. Alexander Michaelides and Athanasios Orphanides (eds.), [The Cyprus Bail-in: Policy Lessons from the Cyprus Economic Crisis](https://doi.org/10.1142/p1059){:target="_blank"} (Imperial College Press, 2016), with chapters on the emergency lending to Laiki and the weekends of March 2013. Stavros Zenios, "[The Cyprus Debt: Perfect Crisis and a Way Forward](https://doi.org/10.2139/ssrn.2233239){:target="_blank"}" (2013), written in the weeks before the bail-in.

{% include ft-charts-script.html %}
