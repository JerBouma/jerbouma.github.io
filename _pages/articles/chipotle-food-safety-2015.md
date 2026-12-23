---
title: "Chipotle's E. Coli Crisis: A 17% Margin Fell Below 1%"
seo_title: "Chipotle E. Coli Outbreak 2015: Sales, Margins and Shares"
date: 2031-01-14 15:00:00 +0100
last_modified_at: 2031-09-30
permalink: /articles/chipotle-food-safety-2015
excerpt: "In the autumn of 2015 a string of E. coli and norovirus outbreaks kept customers away from Chipotle. Its operating margin fell from 17% to under 1% in a year, and the shares took almost four years to reach their old record."
description: "How the 2015 E. coli and norovirus outbreaks hit Chipotle: sales down by a fifth, the operating margin from 17% to 1%, and the shares two thirds below their record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Chipotle had grown for a decade by promising fresher food than any other fast-food chain. In the autumn of 2015 that food started making its customers ill, and the promise turned against it."
cover:
  image: /assets/images/articles/chipotle-food-safety-2015/cover.jpg
  alt: "A burrito bowl of shredded chicken, rice, lettuce, guacamole and sour cream on a white plate on a wooden restaurant table."
  credit: "Shredded chicken burrito bowl at La Casa Restaurant, Sonoma, Missvain (Sarah Stierch), 2021, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Burrito_Bowl_-_La_Casa_Restaurant_-_Sarah_Stierch_-_2021-09-29.jpg"
  position: "50% 45%"
  creator: "Missvain (Sarah Stierch)"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On Saturday 31 October 2015 Chipotle Mexican Grill closed 43 of its restaurants in Washington state and Oregon. People who had eaten there had fallen ill with E. coli, a bacterium that can cause severe stomach cramps and, in the worst cases, kidney failure. Over the following weeks more cases turned up in other states, and in December more than 120 students of Boston College fell ill with norovirus, a very contagious stomach bug, after eating at a Chipotle near the campus.[^boston] Chipotle's motto was "food with integrity", and on the strength of it the chain charged more than other fast-food chains, so this was about the worst news it could get.

What does a food scare do to a restaurant chain that sells itself on the quality of its food? For Chipotle it took away a fifth of the sales of its existing restaurants in a year and almost all of its profit, because the costs of the restaurants stayed while the customers did not. The shares fell by two thirds from their record, and it took a new chief executive and almost four years before they were back. For anyone who reads the accounts of a restaurant chain, it shows how a business with high fixed costs turns a fall in sales into a much larger fall in profit. The figures are Chipotle's yearly accounts from its listing in 2006 to 2025, its quarterly accounts for 2014 to 2018 and its share price against the S&P 500 from the start of 2015.

## The Outbreaks Kept Coming

Chipotle was founded by Steve Ells in Denver in 1993 and listed on the stock market in January 2006. Its idea was simple: a short menu of burritos, bowls and tacos, made in front of the customer from fresh ingredients, with meat from animals raised without antibiotics. It grew quickly on that idea, from about $800 million of revenue in its first year as a listed company to about $4.5 billion in 2015, and the shares reached a record in the summer of 2015.

The E. coli outbreak made the headlines, but it was not the only one. The US Centers for Disease Control and Prevention counted 55 people in 11 states who had fallen ill with the same strain, 21 of whom went to hospital, and it never found which ingredient had carried it.[^cdc] A norovirus outbreak at a restaurant in Simi Valley, California, had already made customers ill in August, and the one in Boston followed in December. Ells, who was still co-chief executive, apologised in full-page newspaper advertisements: "The fact that anyone has become ill eating at Chipotle is completely unacceptable to me and I am deeply sorry."[^apology] With no single cause to point to, it was hard for the company to say that the problem had been found and fixed.

The shares fell with every new report:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CMG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CMG", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 30 October 2015, the last before the 43 restaurants were shut
rebased = close / close.loc["2015-10-30"] * 100
to_2018 = rebased.loc[:"2018-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="cmg-price" src="/assets/data/article-charts.json" label="Share price of Chipotle against the S&P 500 with 30 October 2015 set to 100, 2015 to 2018 and 2015 to 2025" code=code_price mcp="What were the closing prices of Chipotle (CMG) and the S&P 500 (^GSPC) on 5 August 2015, 30 October 2015, 13 February 2018, 14 February 2018, 15 July 2019 and 31 December 2025, from Yahoo Finance?" %}

**From its record in August 2015 to February 2018 Chipotle's share price fell by about two thirds, while the S&P 500 rose by more than a quarter.** More than a third of the value was gone by the end of 2015, and there was no quick bounce. In January 2016 Chipotle said a federal grand jury had sent it a subpoena, a legal order to hand over information, in a criminal investigation into the Simi Valley outbreak, and in the summer of 2017 norovirus at a restaurant in Sterling, Virginia, sent the shares down again.

## Customers Stayed Away

Chipotle kept opening more than 200 restaurants a year through the crisis, and the sales of the new ones hid part of the damage. A better measure is comparable restaurant sales, the sales of the restaurants that had been open for more than a year. In the first quarter of 2016 those sales were almost 30% lower than a year earlier.[^tenk] Total revenue fell less, but it still showed the damage:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CMG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2019-06-30", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in millions of dollars, first quarter of 2014 to fourth quarter of 2018
revenue = income["Revenue"].loc["2014Q1":"2018Q4"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="cmg-quarters" src="/assets/data/article-charts.json" label="Quarterly revenue of Chipotle, first quarter of 2014 to fourth quarter of 2018" code=code_quarters mcp="What was the quarterly revenue of Chipotle (CMG) for each quarter from 2014 to 2018, from FinancialModelingPrep?" %}

**In the first quarter of 2016 Chipotle's revenue was almost a quarter lower than a year earlier.** Chipotle's revenue had grown every year since it listed, and 2016 became the first year in which it fell. On 8 February 2016 Chipotle kept all of its restaurants closed until the afternoon so that its staff could be told about the new food safety rules. Through the year it spent more than twice as much of its revenue on advertising and promotions, such as coupons for free food, as it had in the years before. Sales came back slowly, and over the whole of 2016 the sales of existing restaurants were about a fifth lower than in 2015.

## Almost All of the Profit Was Gone

The operating margin is what is left of each dollar of sales after the cost of the food, the staff, the rent and the head office. For a restaurant chain most of those costs don't fall when fewer people come in, because the restaurant still has to be open, staffed and paid for:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CMG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# operating income as a share of revenue, 2006 to 2018 and 2006 to 2025
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["2006":"2025"]
to_2018 = operating_margin.loc["2006":"2018"]
```
{% endcapture %}
{% include ft-chart.html id="cmg-margin" src="/assets/data/article-charts.json" label="Operating margin of Chipotle, 2006 to 2018 and 2006 to 2025" code=code_margin mcp="What was the operating margin of Chipotle (CMG) for each year from 2006 to 2025, from FinancialModelingPrep?" %}

**Chipotle's operating margin fell from about 17% in 2015 to under 1% in 2016.** Revenue had fallen by about an eighth, but net profit by more than nine tenths. This is operating leverage, the reason a business with high fixed costs sees its profit swing far more than its sales, in both directions. On top of it came the costs of the new food safety rules and the extra advertising.

Chipotle had no debt, which gave it time. It even bought back more of its own shares in 2016 than in any year before, for about $840 million. That was more than twice the cash the business brought in that year, and it paid for the shares out of the cash and investments it had built up. The margin stayed low after that, at around 5 to 6% in 2017 and 2018.

## A New Chief Executive Brought the Customers Back

At the end of 2017 Ells said he would step aside as chief executive once a successor was found, and on 13 February 2018 Chipotle named Brian Niccol, who had run Taco Bell.[^niccol] The shares rose by about 15% the next day. Niccol put more money into advertising, online ordering and delivery. In April 2020 Chipotle agreed to pay a $25 million fine to settle the criminal case over the outbreaks, the largest ever in a US food safety case.[^doj]

The recovery shows best in the revenue:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CMG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars, 2006 to 2025
revenue = income["Revenue"].loc["2006":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="cmg-revenue" src="/assets/data/article-charts.json" label="Revenue of Chipotle, 2006 to 2025" code=code_revenue mcp="What was the yearly revenue of Chipotle (CMG) from 2006 to 2025, from FinancialModelingPrep?" %}

**By 2019 Chipotle's revenue was about a quarter above its 2015 level, and in July 2019 the shares closed above their 2015 record for the first time.** The margin took much longer, and only got back to its 2015 level in 2024. In August 2024 Niccol left to become chief executive of Starbucks, a company that had gone through [its own reset in 2008](/articles/starbucks-reset-2008).

In 2025 Chipotle's revenue was about $11.9 billion, more than two and a half times as much as in 2015, and its operating margin was about 16%, close to where it had been before the outbreaks. The shares had a bad 2025, falling by almost 40%. Even so, at the end of that year they were close to three times their level of 30 October 2015, while the S&P 500 was more than three times its level.

## Then and Now: McDonald's and the Quarter Pounder

On 22 October 2024 the Centers for Disease Control and Prevention said that an E. coli outbreak had been linked to the Quarter Pounder at McDonald's. The investigation later found that the slivered onions on the burger were the likely source, and by December it counted 104 people in 14 states who had fallen ill.[^mcd] McDonald's took the Quarter Pounder off the menu in the affected restaurants, stopped using the onions and brought the burger back within weeks.

The shares reacted at once:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-10-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MCD", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 22 October 2024, the last before the news of the outbreak
rebased = close.loc["2024-10-22":"2025-12-31"] / close.loc["2024-10-22"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cmg-then-now" src="/assets/data/article-charts.json" label="Share price of McDonald's against the S&P 500 with 22 October 2024 set to 100, to 31 December 2025" code=code_then_now mcp="What were the closing prices of McDonald's (MCD) and the S&P 500 (^GSPC) on 22 October 2024, 23 October 2024, 16 January 2025 and 31 December 2025, from Yahoo Finance?" %}

**McDonald's shares fell by about 5% the day after the news, and at the end of 2025 they were about 3% below where they had been before it, while the S&P 500 had risen by about 17%.** In the last three months of 2024 the sales of its existing American restaurants were 1.4% lower than a year earlier.[^mcdq4] That is a much smaller fall than Chipotle's, although how much of the weaker share price came from the outbreak is hard to say. A single outbreak with a known cause, fixed within weeks, does far less harm than a string of outbreaks without one at a chain whose whole promise was its food.

For a restaurant chain hit by a food scare, the figures I would watch are the sales of its existing restaurants, the operating margin against the margin before the scare, and the cash it has to sit it out. Total revenue shows the damage last and least, because the chain keeps opening new restaurants.

[^boston]: [NPR, "Chipotle Faces Another Foodborne Illness Outbreak, This Time In Boston", 9 December 2015](https://www.npr.org/sections/thesalt/2015/12/09/459056550/chipotle-faces-another-foodborne-illness-outbreak-this-time-in-boston){:target="_blank"}
[^cdc]: [Centers for Disease Control and Prevention, "Escherichia coli O26 Infections Linked to Chipotle Mexican Grill Restaurants (Final Update)", 1 February 2016](https://archive.cdc.gov/www_cdc_gov/ecoli/2015/o26-11-15/index.html){:target="_blank"}
[^apology]: [Fortune, "Chipotle's Founder Just Issued Another Very Public Apology", 16 December 2015](https://fortune.com/2015/12/16/chipotle-ad-apology-safety/){:target="_blank"}
[^tenk]: [Chipotle Mexican Grill, annual report on Form 10-K for 2016](https://www.sec.gov/Archives/edgar/data/1058090/000105809017000009/cmg-20161231x10k.htm){:target="_blank"}
[^niccol]: [Fortune, "Chipotle Poaches Taco Bell Boss to Be Its New CEO", 13 February 2018](https://fortune.com/2018/02/13/chipotle-ceo-taco-bell/){:target="_blank"}
[^doj]: [CBS News, "Chipotle to pay $25 million to settle criminal charges linked to norovirus outbreaks", 21 April 2020](https://www.cbsnews.com/news/chipotle-mexican-grill-norovirus-outbreaks-criminal-charges-settle-25-million){:target="_blank"}
[^mcd]: [Centers for Disease Control and Prevention, "Investigation Update: E. coli Outbreak, Onions Served at McDonald's", 3 December 2024](https://www.cdc.gov/ecoli/outbreaks/investigation-update-e-coli-o157-2024.html){:target="_blank"}
[^mcdq4]: [McDonald's, "McDonald's Reports Fourth Quarter and Full Year 2024 Results", 10 February 2025](https://mcdonalds.mediaroom.com/2025-02-10-McDONALDS-REPORTS-FOURTH-QUARTER-AND-FULL-YEAR-2024-RESULTS){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Chipotle Mexican Grill (ticker CMG) for 2006 to 2025 and its quarterly accounts for 2014 to 2018 are from FinancialModelingPrep. Daily closing prices of Chipotle from 2 January 2015, McDonald's (MCD) from 1 October 2024 and the S&P 500 (^GSPC), all to 31 December 2025, are from Yahoo Finance. Comparable restaurant sales, the outbreaks and the settlement follow Chipotle's filings and the sources above, and McDonald's comparable sales its results for the fourth quarter of 2024.

**How the series is built:** Chipotle's fiscal year is the calendar year. Operating margin is operating income divided by revenue. Prices are adjusted for Chipotle's 50-for-1 share split of June 2024.

**What I did to it:** prices are set to 100 at the last close before each outbreak became news: 30 October 2015 for Chipotle and 22 October 2024 for McDonald's. The longer price chart shows the last close of each week; the numbers in the text come from daily closes. Chipotle's record close was $15.16 (split-adjusted) on 5 August 2015 and its low $5.03 on 13 February 2018, 66.8% lower; the next day the shares rose 15.4%. Against 30 October 2015, Chipotle closed at 39 and the S&P 500 at 128 on 13 February 2018, at 471 and 283 on 31 December 2024, and at 289 and 329 on 31 December 2025, when Chipotle closed at $37.00. The shares first closed above the 2015 record on 15 July 2019. Revenue was $4.50 billion in 2015, $3.90 billion in 2016, $5.59 billion in 2019 and $11.93 billion in 2025; in the first quarter of 2016 it was $835 million against $1,089 million a year earlier, 23.4% less. The operating margin was 17.0% in 2015, 0.9% in 2016, 6.0% in 2017, 5.3% in 2018, 16.9% in 2024 and 16.2% in 2025; net income was $476 million in 2015 and $23 million in 2016. Chipotle bought back shares for $838 million in 2016, when its cash from operations was $349 million. McDonald's closed at $314.69 on 22 October 2024, $298.57 the next day (5.1% lower) and $305.63 on 31 December 2025 (97 against 117 for the S&P 500).

**Limits:** the accounts don't split sales between existing and new restaurants, so comparable sales come from Chipotle's results, not from the data. The yearly margin of 2016 to 2018 carries the costs of the outbreaks, the free food and the marketing that followed, and 2020 the pandemic. The S&P 500 is a price index, so neither line includes dividends. What part of McDonald's weaker share price came from the outbreak and what part from other news can't be separated in the share price.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Baruch Lev (1974), "[On the Association Between Operating Leverage and Risk](https://doi.org/10.2307/2329764){:target="_blank"}", Journal of Financial and Quantitative Analysis, on why a company with high fixed costs has more volatile profits and shares; and Chipotle's [annual report for 2016](https://www.sec.gov/Archives/edgar/data/1058090/000105809017000009/cmg-20161231x10k.htm){:target="_blank"}, which sets out the comparable sales by quarter, the marketing spending and the food safety programme after the outbreaks.

{% include ft-charts-script.html %}
