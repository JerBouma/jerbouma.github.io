---
title: "Walmart's 2015 Pay Rise: The Margin Never Came Back"
seo_title: "Walmart's 2015 Wage Increase: Profit Warning, Share Price and Margins"
date: 2033-03-22 15:00:00 +0100
last_modified_at: 2033-11-15
permalink: /articles/walmart-wage-rise-2015
excerpt: "In 2015 Walmart raised pay for half a million workers, and in October a profit warning took 10% off its shares in a day. Its operating margin fell from 5.6% to about 4% and was still 4.2% ten years later."
description: "Walmart's 2015 wage increase: the $1 billion pay rise, the October profit warning that cut the shares by 10%, and what higher pay did to its margins."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The largest private employer in America decided that its stores had been run too lean and that its staff should earn more. Shareholders had to wait until the autumn to hear what it would cost them."
cover:
  image: /assets/images/articles/walmart-wage-rise-2015/cover.jpg
  alt: "A nearly empty Valentine's display in a Walmart store, with one bouquet of red roses on a bare wooden shelf under a price sign."
  credit: "Walmart in Logan, Ohio, dankeck, 2017, cropped, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Walmart_(32936438182).jpg"
  position: "50% 50%"
  creator: "dankeck"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 19 February 2015 Walmart told its American staff that they would get a raise. Every hourly worker in its US stores would earn at least $9 an hour from April and at least $10 by the following February, and about half a million people would see a higher wage within six months. The company put the cost at more than $1 billion in the first year alone.[^q4] Its shares fell 3% that day.

What does it cost a retailer that keeps only a few cents of every dollar of sales to pay its people more? For Walmart the answer came eight months later, in a profit warning that took a tenth off its share price in a single day. Its operating margin, the part of each dollar of sales left as operating profit, fell by about a quarter in three years. It never returned to where it was, even after sales had grown by almost half and profits had passed their old level. To follow this I use Walmart's yearly accounts from 2009 to the year to January 2026 and its share price from 2015 to 2025.

## Stores That Had Been Run Too Lean

By 2014 Walmart had spent years squeezing costs out of its American stores. Meanwhile the economy was recovering and other employers were hiring again. In his letter to staff Doug McMillon, chief executive since early 2014, said it plainly: Walmart had made "a few changes aimed at productivity and efficiency that undermined the feeling of ownership some of you have for your business."[^letter]

The pay rise was the first step in fixing that. Next to the new minimum, department managers would start at $13 and later $15 an hour, and new staff would get a training programme before moving up to the higher wage. On the same morning Walmart reported its yearly results and gave an outlook for earnings that already included the extra pay, so the first year's cost was in the numbers from the start. What investors did not know was how long it would last.

## A Warning in October Cost $21 Billion

In October Walmart held its yearly meeting with investors and presented the bill for the second step. Raising everyone to $10 in February 2016, together with more training, would take about $1.5 billion off operating profit in the following year, and earnings were expected to fall by 6% to 12%.[^talk] It also no longer expected any sales growth for the current year, and it planned to spend more on its online business:[^fortune]

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Walmart and the S&P 500 = 100 at the close of 31 December 2014
rebased = close.loc["2014-12-31":] / close.loc["2014-12-31"] * 100
year_2015 = rebased.loc[:"2015-12-31"]

# market value lost on 14 October 2015, in billions of US dollars
quarterly = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2016-03-31", quarterly=True)
shares = quarterly.get_income_statement().loc["Weighted Average Shares Diluted", "2015Q3"]
lost = shares * (close.loc["2015-10-14", "WMT"] - close.loc["2015-10-13", "WMT"]) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="wwr-price" src="/assets/data/article-charts.json" label="Share price of Walmart against the S&P 500, 31 December 2014 set to 100, 2015 and 2015 to 2025" code=code_price mcp="What were the daily closing prices of Walmart (WMT) and the S&P 500 (^GSPC) from 31 December 2014 to 31 December 2025, rebased to 100 on 31 December 2014?" %}

**On 14 October 2015 Walmart's shares fell 10%, their worst day since January 1988, and about $21 billion of market value was gone by the close.** Even before that day they had lost about a fifth since the start of the year, while the S&P 500 was close to flat.

It took a long time to win that back. Only in October 2017, more than two and a half years later, were the shares back above where they stood the day before the pay rise was announced. After that they did far better. Sales grew again, and so did the online business. By the end of December 2025 its shares were worth about five times their close on the day before the warning, against well over three times for the S&P 500.

## The Raise Came Out of the Margin

A retailer has two ways to pay for higher wages. It can raise its prices, which shows up as a higher gross margin, the share of sales left after paying for the goods. Or it can accept that its running costs take a larger share of each dollar. These are the wages, rent and other costs of keeping the stores open. Walmart sells on low prices, so it had little room for the first:

{% capture code_costs %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2026-06-30")

income = toolkit.get_income_statement()

# fiscal years from February to January, shown under the year in which they start
revenue = income.loc["Revenue", "2009":"2018"]
gross_margin = income.loc["Gross Profit", "2009":"2018"] / revenue
running_costs = income.loc["Selling, General and Administrative Expenses", "2009":"2018"] / revenue
```
{% endcapture %}
{% include ft-chart.html id="wwr-costs" src="/assets/data/article-charts.json" label="Walmart's gross margin and running costs as a share of revenue, fiscal years 2009 to 2018" code=code_costs mcp="What were the revenue, gross profit and selling, general and administrative expenses of Walmart (WMT) in each fiscal year from 2009 to 2018, and the gross margin and expenses as a share of revenue?" %}

**Walmart's running costs went from about 19% of its sales in the year to January 2015 to more than 21% three years later, while its gross margin stayed close to 25%.** Two percentage points of sales sounds small. For a company that kept less than six cents of operating profit on each dollar of sales, it was about a third of the profit.

Walmart's own annual report puts the rise in running costs down mainly to higher wages, along with more hours for its staff.[^ar] It was also spending on its website and on remodelled stores, but about three quarters of the extra $1.5 billion in the second year went to the step up to $10 an hour.[^talk] My reading is that the pay rise set the size of the squeeze and the other spending decided how long it lasted.

## Sales Grew, the Margin Stayed Lower

The operating margin is operating profit as a share of sales. It shows what a business keeps from its sales after paying for the goods and all its running costs, but before interest and tax:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2026-06-30")

income = toolkit.get_income_statement()

# the year to January 2026 needs an end date after it; fiscal years are shown under the year in which they start
revenue = income.loc["Revenue", "2009":"2025"]
operating_margin = income.loc["Operating Income", "2009":"2025"] / revenue
revenue_billions = revenue / 1e9
```
{% endcapture %}
{% include ft-chart.html id="wwr-margin" src="/assets/data/article-charts.json" label="Walmart's operating margin and revenue, fiscal years 2009 to 2025" code=code_margin mcp="What were the revenue and operating income of Walmart (WMT) in each fiscal year from 2009 to 2025, and its operating margin?" %}

**Walmart's operating margin fell from 5.6% in the year to January 2015 to 4.1% three years later, and in the year to January 2026 it was 4.2%.** From the year to January 2018 onwards it never got above 4.6%. Higher pay had become part of what it costs to run a Walmart store.

What did change was the size of the business. Sales grew from about $480 billion in the year of the first raise to more than $710 billion in the year to January 2026. Operating profit passed its level from before the pay rise in the year to January 2025, ten years later. In the end that growth made up for the lower margin, for the shareholders at least. The earlier history of the company is in [Walmart's growth over the decades](/articles/walmart-growth-decades).

## Then and Now: Dollar General's Extra Store Hours

Eight years later another discount chain went through something similar. Dollar General runs small discount shops in American towns, with more than 170,000 people working in them. In March 2023 its chief executive, Jeff Owen, said the company would spend nearly $100 million on more working hours in its stores that year, to bring them up to a consistent standard. It chose hours rather than pay because, as he put it, "we've been paying competitive wages for many years."[^dghours] The shares had a bad year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Dollar General and the S&P 500 = 100 at the close of 30 December 2022
rebased = close.loc["2022-12-30":] / close.loc["2022-12-30"] * 100

# operating margin per fiscal year (Dollar General's year ends around 1 February and is named after the year in which it starts)
statements = Toolkit(["DG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2026-06-30")
income = statements.get_income_statement()
operating_margin = income.loc["Operating Income", "2018":"2025"] / income.loc["Revenue", "2018":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="wwr-then-now" src="/assets/data/article-charts.json" label="Share price of Dollar General against the S&P 500, 30 December 2022 set to 100, 2023 and 2023 to 2025, and its operating margin for fiscal years 2018 to 2025" code=code_then_now mcp="What were the daily closing prices of Dollar General (DG) and the S&P 500 (^GSPC) from 30 December 2022 to 31 December 2025, rebased to 100 on 30 December 2022, and Dollar General's operating margin in each fiscal year from 2018 to 2025?" %}

**By October 2023 Dollar General's shares had lost almost three fifths of their value since the start of the year, and its operating margin fell from 8.8% in 2022 to 4.2% in 2024.** The shares fell a fifth on one day in June, when the company cut its outlook, and another eighth at the end of August, when it cut it again. In October the board brought back Todd Vasos, the chief executive before Owen, and by the end of the year the extra labour had grown to about $150 million, with more staff moved to the checkouts.[^dgstaff] In 2025 the margin recovered to 5.2%, and at the end of December 2025 the shares were still about half their level of three years earlier.

The labour bill was only a small part of Dollar General's fall. The extra hours cost about 0.4% of sales, while the margin lost about four and a half percentage points. More of the damage came from theft, damaged goods and price cuts, and from customers who bought more food and fewer of the goods that earn the shop more.[^dgjune] What the two cases share is the order of events: a discount chain decided its stores needed more staff, and the cost came straight out of a thin margin. For a retailer like this I would watch running costs as a share of sales next to the gross margin. When the first rises and the second can't follow, the shareholders are the ones paying for the better stores.

[^q4]: [Walmart, "Walmart announces Q4 underlying EPS of $1.61 and additional strategic investments in people & e-commerce", 19 February 2015](https://corporate.walmart.com/news/2015/02/19/walmart-announces-q4-underlying-eps-of-1-61-and-additional-strategic-investments-in-people-e-commerce-walmart-u-s-comp-sales-increased-1-5-percent){:target="_blank"}
[^letter]: [Walmart, "In Letter to Associates, Walmart CEO Doug McMillon Announces Higher Pay", 19 February 2015](https://corporate.walmart.com/news/2015/02/19/in-letter-to-associates-walmart-ceo-doug-mcmillon-announces-higher-pay){:target="_blank"}
[^talk]: [Talk Business & Politics, "Wal-Mart drops earnings outlook 6% to 12%, share price falls", 14 October 2015](https://talkbusiness.net/?p=39218){:target="_blank"}
[^fortune]: [Fortune, "Walmart takes $20 billion hit as weak forecast scares investors", 14 October 2015](https://fortune.com/2015/10/14/walmart-weak-sales/){:target="_blank"}
[^dghours]: [Retail TouchPoints, "Dollar General Commits $100M to Increasing Employee Hours as Labor Competition Continues", 20 March 2023](https://www.retailtouchpoints.com/news/dollar-general-commits-100m-to-increasing-employee-hours-as-labor-competition-continues/129035/){:target="_blank"}
[^dgjune]: [CNBC, "Dollar General stock plunges as 'challenging' economic backdrop drives dismal earnings report", 1 June 2023](https://www.cnbc.com/2023/06/01/dollar-general-dg-q1-earnings-report-2023.html){:target="_blank"}
[^ar]: [Walmart, Annual Report for the fiscal year ended 31 January 2017 (exhibit 13 to Form 10-K)](https://www.sec.gov/Archives/edgar/data/104169/000010416917000021/wmtars-1312017.htm){:target="_blank"}
[^dgstaff]: [CX Dive, "Dollar General boosts front-end staff to improve shopping experience", 8 December 2023](https://www.customerexperiencedive.com/news/dollar-general-q3-staffing-smart-teams-experience-investment/702044/){:target="_blank"}

### Data and method

**Source:** daily closing prices of Walmart (WMT) and the S&P 500 (^GSPC) from 31 December 2014 to 31 December 2025 and of Dollar General (DG) from 30 December 2022 to 31 December 2025; Walmart's yearly income statements for the fiscal years 2009 to 2025 and its diluted share count for the quarter to October 2015; Dollar General's yearly income statements for the fiscal years 2018 to 2025; all from FinancialModelingPrep. The pay rise, the October 2015 outlook and Dollar General's labour hours, outlook cuts and change of chief executive follow the sources above.

**How the series is built:** Walmart's fiscal year runs from February to January and is shown under the year in which it starts, so 2015 is February 2015 to January 2016 and 2025 is the year to January 2026; Walmart itself calls these fiscal 2016 and fiscal 2026. Dollar General's year ends on the Friday nearest to 31 January and carries the name of the year in which it starts. Running costs are selling, general and administrative expenses, which hold wages, benefits, rent and the other costs of the stores and head office. Operating profit is as reported, after one-off charges. Prices are adjusted for share splits (Walmart split three for one in February 2024) and leave out dividends; the S&P 500 is a price index.

**What I did to it:** the share prices are set to 100 at the close of 31 December 2014 for Walmart and of 30 December 2022 for Dollar General; the long tabs show the last close of each week. Walmart fell 3.20% on 19 February 2015 and 10.03% on 14 October 2015, the largest fall since 8 January 1988 (10.26%) in its price history from 1972; with the diluted share count of the quarter to October 2015 (9.66 billion after the split) the fall on 14 October was $21.5 billion. With 31 December 2014 as 100, Walmart stood at 77.7 on 13 October 2015, 65.7 at its low of 13 November 2015 and 71.4 at the end of 2015, against 99.3 for the S&P 500; it closed above its level of 18 February 2015 again on 13 October 2017, and on 31 December 2025 it was 5.0 times its close of 13 October 2015, against 3.4 times for the S&P 500. Running costs were 19.24% of revenue in fiscal 2014, 20.13% in 2015, 20.96% in 2016 and 21.29% in 2017; the gross margin was 24.83%, 25.13%, 25.65% and 25.37%. The operating margin was 5.59% in fiscal 2014, 4.08% in 2017 and 4.18% in 2025, and at most 4.53% from 2017 to 2025. Revenue was $482.1 billion in fiscal 2015 and $713.2 billion in 2025; operating profit $27.15 billion in 2014, $27.01 billion in 2023 and $29.35 billion in 2024. Dollar General fell 19.51% on 1 June 2023 and 12.15% on 31 August 2023; with 30 December 2022 as 100 it stood at 41.4 on 12 October 2023 and 53.9 on 31 December 2025. Its operating margin was 8.79% in fiscal 2022, 6.32% in 2023, 4.22% in 2024 and 5.16% in 2025, on revenue of $38.7 billion in 2023; the $150 million of labour hours is 0.4% of that.

**Limits:** share prices move on many things at once. The pay rise was announced on the same day as Walmart's yearly results, and the October warning also covered flat sales and online spending, so neither day measures the price of higher wages alone. The accounts show when the margin moved, not why; Walmart does not report its wage bill separately, and its running costs for the year to January 2016 include a charge of about $0.9 billion for the stores it closed that January.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Walmart's [annual report for the year to January 2016](https://www.sec.gov/Archives/edgar/data/104169/000010416916000079/wmtars-1312016.htm){:target="_blank"}, with the first year of the new wage structure and the store closures of January 2016 in its discussion of operating expenses; and Walmart's [Form 10-K for the year to January 2018](https://www.sec.gov/Archives/edgar/data/104169/000010416918000028/wmtform10-kx1312018.htm){:target="_blank"}, which covers the year the margin fell to 4.1%.

{% include ft-charts-script.html %}
