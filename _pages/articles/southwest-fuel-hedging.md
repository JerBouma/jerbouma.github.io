---
title: "Southwest's Fuel Hedges: Cheap Oil Locked In Before 2008"
seo_title: "Southwest Airlines Fuel Hedging: Profits From Oil at $51"
date: 2031-07-22 15:00:00 +0200
last_modified_at: 2032-03-16
permalink: /articles/southwest-fuel-hedging
excerpt: "Southwest Airlines had fixed most of its fuel for 2008 at about $51 a barrel, the year oil passed $130. In 2005 its hedges saved $892 million, more than its profit before tax. When oil fell, they made losses and billions in cash went back to the banks."
description: "Southwest Airlines' fuel hedging, 2005 to 2009: hedge gains against profit, the losses when oil fell in 2008, the collateral that went back, and Cathay Pacific in 2016."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Every airline buys fuel, and few can pass a higher price on to their passengers in time. Southwest decided years in advance what it would pay, and for a few years that decision earned most of its profit."
cover:
  image: /assets/images/articles/southwest-fuel-hedging/cover.jpg
  alt: "Two ground workers in yellow vests refuel an airliner at Fort Lauderdale airport, one on a platform under the wing and one at a yellow hose cart marked Jet A, with a stair truck behind them."
  credit: "Aircraft being fueled at Fort Lauderdale airport, photo by Jelson25, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aircraft_being_fueled.jpg"
  position: "50% 50%"
  creator: "Jelson25"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 2008 a barrel of American crude oil cost more than $130, about four times as much as five years earlier. Airlines that bought their fuel at the market price saw their largest bill grow every month. Southwest Airlines had seen it coming years earlier: at the start of 2008 it had already fixed the price of more than 70% of the fuel it expected to burn that year, at about $51 a barrel.[^k2007]

What did those hedges do for Southwest? From 2005 to 2008 they were worth most of what the airline earned, and in two of those years more than all of it. When oil fell by more than two thirds in the second half of 2008, the same contracts turned into losses, and billions of dollars that the banks had deposited with Southwest as security went back to them. A hedge fixes a price for a few years, so it moves the cost of a price shock to a later date. That is worth knowing for any company that buys a commodity in bulk. The figures are Southwest's yearly and quarterly accounts from 2000 to 2025, its annual reports, and the World Bank's monthly oil price.

## Oil Rose Every Year From 2002 to 2008

A fuel hedge is a contract with a bank or a trader that pays the airline when the price of oil rises above an agreed level, and costs it money when the price falls below it. Southwest bought such contracts several years ahead, even after 9/11, when the large airlines that fly through big hubs were losing money. Those contracts turned out to be cheap, because the average price of oil for the year went up six years in a row:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

wti = economics.get_commodity_prices(commodity="Crude oil WTI")["Crude oil WTI"]
wti.index = wti.index.astype(str)

# the monthly average price, in US dollars per barrel
wti = wti.loc["2000-01":"2009-12"]
```
{% endcapture %}
{% include ft-chart.html id="swh-oil" src="/assets/data/article-charts.json" label="Price of a barrel of WTI crude oil, monthly average, 2000 to 2009" code=code_oil mcp="What was the monthly price of WTI crude oil from 2000 to 2009 in the World Bank commodity price data?" %}

**The average price of a barrel rose from about $26 in 2002 to about $100 in 2008.** Demand from China and other fast-growing economies rose faster than new supply came on. For 2006 Southwest had more than 70% of its fuel fixed at about $36 a barrel,[^k2005] and for 2008 the same share at about $51, while the market price in 2008 averaged about twice that.

## The Hedges Carried Most of the Profit

A hedge that pays out shows up in the accounts as a lower fuel bill, so the profit looks better while the airline flies the same planes. Southwest's profit held up through 2007 even as oil kept rising:

{% capture code_net_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income in billions of US dollars per calendar year
net_income = income.loc["Net Income"].astype(float) / 1e9
net_income.index = net_income.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="swh-net-income" src="/assets/data/article-charts.json" label="Net income of Southwest Airlines, 2000 to 2009 and 2000 to 2025" code=code_net_income mcp="What was the net income of Southwest Airlines (LUV) in each year from 2000 to 2025, from FinancialModelingPrep?" %}

**In 2005 the hedges lowered Southwest's fuel bill by $892 million, more than its whole profit before tax of $779 million.**[^k2005] In 2006 and 2007 they were worth about two thirds or more of the profit before tax. In 2008 their net gain was about $1.1 billion, while the profit before tax was less than $300 million.[^k2008] On these figures Southwest would have lost money in 2005 and 2008 without them.

Southwest still flew at lower costs than the large network airlines, and it made money on flying in the years before oil took off. The hedges added something else on top: for a few years, next to running an airline, it held a large and very profitable position in oil, and that position was where much of its profit came from.

Its profit grew far larger in the second half of the 2010s, when oil was much cheaper again, and fell after the pandemic. In 2025 Southwest earned about $0.44 billion, less than 2 cents on each dollar of revenue. By then it had also stopped buying new protection: in its annual report for 2024 it wrote that it did not intend to add new hedging positions, given the market, the higher cost of the contracts over time and the cost cuts it was making.[^k2024]

## When Oil Fell, the Hedges Turned Against It

From the summer of 2008 the financial crisis took the demand for oil down with it, and by December a barrel cost about $41, less than a third of its price in June. A hedge that fixes a price works in both directions. When the market price falls below the agreed level the airline pays the difference, and contracts for later years lose value long before any fuel is bought with them:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2009-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income in millions of US dollars per quarter
net_income = income.loc["Net Income"].astype(float) / 1e6
net_income.index = net_income.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="swh-quarters" src="/assets/data/article-charts.json" label="Net income of Southwest Airlines by quarter, 2006 to 2009" code=code_quarters mcp="What was the quarterly net income of Southwest Airlines (LUV) from the first quarter of 2006 to the fourth quarter of 2009, from FinancialModelingPrep?" %}

**Southwest lost $120 million in the third quarter of 2008, and lost money again in the two quarters after it.**[^q3] The fuel it burned in those months was still cheaper thanks to the hedges. But the contracts for 2009 and later had been bought at higher prices, about $66 a barrel for most of its fuel in 2009,[^q2] and they fell in value with every drop in oil.

In the last months of 2008 Southwest decided to cut its position. It sold new contracts that offset the old ones, which fixed the size of the losses it had already made, and for each year from 2009 to 2013 it kept hedges on only about a tenth of the fuel it expected to use.[^k2008] The same willingness to buy oil years ahead that had paid so well from 2005 now cost it money.

## The Cash Went Back to the Banks

Hedge contracts come with collateral, which is money or assets put up as security. When the contracts gain value, the bank on the other side deposits cash with the airline as security, and when they lose value, the cash goes back. At the end of June 2008 Southwest held $4.4 billion of such deposits from its banks, and it could use that cash as it liked until it had to give it back:[^q2]

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LUV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2010-12-31", enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement()

# cash flow from operations in billions of US dollars per calendar year
operations = cash_flow.loc["Cash Flow from Operations"].astype(float) / 1e9
operations.index = operations.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="swh-cash" src="/assets/data/article-charts.json" label="Cash flow from operations of Southwest Airlines, 2003 to 2010" code=code_cash mcp="What was the cash flow from operations of Southwest Airlines (LUV) in each year from 2003 to 2010, from FinancialModelingPrep?" %}

**In 2008 Southwest's operations used about $1.5 billion of cash, after bringing in about $2.8 billion the year before.** The airline still made a profit that year. The difference was the deposits: at the end of 2008 Southwest held none at all, and had instead put $240 million of its own cash with one of its banks.[^k2008] In January 2009 it agreed to pledge 20 of its Boeing 737-700s as collateral instead of cash, so that a further fall in oil would not take more money out of the company.

In the good years those deposits made Southwest's cash pile look larger than it was, as the money was in effect the banks'. That money went back within a few months, at a time when credit markets were closed to most companies. Southwest could still borrow, and took on about $1.4 billion of debt in 2008, net of repayments. An airline with more debt and the same hedges could have run short of cash because of a contract that was meant to protect it.

## Then and Now: Cathay Pacific's Hedges Ran the Other Way

Cathay Pacific, Hong Kong's main airline, went through something similar a few years later. It had bought fuel hedges when oil was far more expensive, and from the middle of 2014 to early 2016 the price of a barrel fell from about $105 to about $32. Cheaper fuel should have helped it, but by 2016 it was making a loss:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["0293.HK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2019-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income in billions of Hong Kong dollars per calendar year
net_income = income.loc["Net Income"].astype(float) / 1e9
net_income.index = net_income.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="swh-then-now" src="/assets/data/article-charts.json" label="Net income of Cathay Pacific, 2012 to 2019" code=code_then_now mcp="What was the net income of Cathay Pacific (0293.HK) in each year from 2012 to 2019, from FinancialModelingPrep?" %}

**In 2016 Cathay Pacific lost HK$575 million, its first yearly loss since 2008, after fuel hedging losses of about HK$8.5 billion.**[^cathay] Those losses added more than 40% to what the fuel itself had cost, and the airline wrote that they came largely from hedges put in place when the fuel price was much higher. It lost money again in 2017 and returned to a profit in 2018.

Southwest in 2005 and Cathay Pacific in 2016 held the same kind of contract. Each had bought it before a large move in the price of oil, but the price moved in opposite directions. In both cases the effect lasted until the contracts ran out. For an airline that hedges, I would look at the share of next year's fuel that is fixed, the price it is fixed at compared with the market, and how much cash the collateral terms could ask for if the price moves the wrong way. Southwest's reports gave all three, and in 2008 those three explained more of its results than the number of passengers it flew.

[^k2005]: [Southwest Airlines, Annual report on Form 10-K for 2005, 1 February 2006](https://www.sec.gov/Archives/edgar/data/92380/000095013406001553/d32370e10vk.htm){:target="_blank"}
[^k2007]: [Southwest Airlines, Annual report on Form 10-K for 2007, 4 February 2008](https://www.sec.gov/Archives/edgar/data/92380/000095013408001572/d53331e10vk.htm){:target="_blank"}
[^q2]: [Southwest Airlines, Quarterly report on Form 10-Q for the second quarter of 2008, 28 July 2008](https://www.sec.gov/Archives/edgar/data/92380/000009238008000014/form10q.htm){:target="_blank"}
[^q3]: [Southwest Airlines, Quarterly report on Form 10-Q for the third quarter of 2008, 20 October 2008](https://www.sec.gov/Archives/edgar/data/92380/000009238008000018/form10q.htm){:target="_blank"}
[^k2008]: [Southwest Airlines, Annual report on Form 10-K for 2008, 2 February 2009](https://www.sec.gov/Archives/edgar/data/92380/000119312509015591/d10k.htm){:target="_blank"}
[^k2024]: [Southwest Airlines, Annual report on Form 10-K for 2024, 7 February 2025](https://www.sec.gov/Archives/edgar/data/92380/000009238025000024/luv-20241231.htm){:target="_blank"}
[^cathay]: [Cathay Pacific Airways, Annual Report 2016](https://www.hkexnews.hk/listedco/listconews/sehk/2017/0405/ltn20170405729.pdf){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Southwest Airlines (LUV) for 2000 to 2025, its quarterly accounts for 2006 to 2009 and the yearly accounts of Cathay Pacific (0293.HK) for 2012 to 2019 are from FinancialModelingPrep. The price of oil is West Texas Intermediate from the World Bank's monthly commodity prices (The Pink Sheet), 2000 to 2009. The hedge gains, the hedged shares and prices, the collateral and the decisions of 2008 and 2024 follow Southwest's annual and quarterly reports above, and Cathay Pacific's fuel costs follow its annual report for 2016.

**How the series is built:** the accounts are in US dollars for Southwest and in Hong Kong dollars for Cathay Pacific, by calendar year or quarter. Net income is after tax. Cash flow from operations includes the change in the collateral Southwest held from its banks, which it booked under accounts payable and accrued liabilities. The oil price is the average of each month in US dollars per barrel.

**What I did to it:** I divided the figures by a billion or a million and took the yearly average of the oil price: $26.1 in 2002, $99.6 in 2008 and $64.9 in 2025, with a monthly peak of $133.9 in June 2008, $41.4 in December 2008 and $57.9 in December 2025. Southwest's hedge gains are its own figures: a lower fuel and oil expense of $892 million in 2005, $634 million in 2006 and $686 million in 2007, and cash settlements of $1.3 billion in 2008, all before tax, against income before tax of $779 million, $790 million, $1,058 million and $278 million (net income of $548 million, $499 million, $645 million and $178 million). For 2008 the net gain on all fuel contracts in the income statement was $1.1 billion. Its net margin in 2025 is net income of $441 million divided by revenue of $28.1 billion. Cathay Pacific's fuel hedging losses of HK$8,456 million in 2016 compare with a fuel cost before hedging of HK$19,497 million.

**Limits:** FinancialModelingPrep does not split out Southwest's fuel expense, so the hedge gains come from the annual reports and not from the data. I compare the hedge gains with profit before tax, as both are before tax. A hedge's gain depends on the price at which it was bought, which the annual reports give only roughly, in crude oil per barrel, while Southwest burned jet fuel.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** David Carter, Daniel Rogers and Betty Simkins (2006), "[Does Hedging Affect Firm Value? Evidence from the US Airline Industry](https://doi.org/10.1111/j.1755-053X.2006.tb00131.x){:target="_blank"}", Financial Management 35(1), on what fuel hedging was worth to US airlines; and Adriano Rampini, Amir Sufi and S. Viswanathan (2014), "[Dynamic Risk Management](https://doi.org/10.1016/j.jfineco.2013.10.003){:target="_blank"}", Journal of Financial Economics 111(2), on why airlines hedge less as they get closer to distress.

{% include ft-charts-script.html %}
