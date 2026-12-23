---
title: "IBM Buys Red Hat: Debt Up by Half, Shares Flat for Years"
seo_title: "IBM's $34 Billion Red Hat Deal: Debt, Margins and Shares"
date: 2033-05-17 15:00:00 +0200
last_modified_at: 2034-01-17
permalink: /articles/ibm-buys-red-hat
excerpt: "IBM paid $34 billion for Red Hat in 2019 and borrowed much of it: its debt rose by about half in a year, to $68 billion. The shares closed below their level of the day before the deal for the last time in October 2022."
description: "Why IBM bought Red Hat for $34 billion, how it paid for it with debt, what the Kyndryl spin-off changed, and IBM's revenue, margins, debt and shares to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "IBM's sales had been shrinking for years when it found its answer in a software company that gave its code away for free and charged for the support. The answer cost more than anything IBM had bought before."
cover:
  image: /assets/images/articles/ibm-buys-red-hat/cover.jpg
  alt: "Rows of black server and network racks with blue and grey cables on a white raised floor in a data centre room, with one closed black cabinet against a pale yellow wall on the right."
  credit: "Datacenter Server Racks, Carl Lender, 2015, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Datacenter_Server_Racks_(22370909788).jpg"
  position: "50% 50%"
  creator: "Carl Lender"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Sunday 28 October 2018 IBM said it would buy Red Hat, the largest seller of open-source software to companies, for $190 a share in cash, about $34 billion in total. It was by far the largest deal in IBM's history. Ginni Rometty, IBM's chief executive, did not play it down: "The acquisition of Red Hat is a game-changer. It changes everything about the cloud market."[^announce]

What does a company get for $34 billion, much of it borrowed? IBM got a software business that kept growing, and about half again as much debt as it had before. Its shareholders had to wait four years before the shares stayed above where they were on the Friday before the deal. A deal paid for with debt leaves the buyer less room for years, which is why the balance sheet matters as much here as the strategy. The figures are IBM's yearly accounts from 2008 to 2025 and its share price from October 2018 to the end of 2025.

## Seven Years of Shrinking Sales

IBM had been the largest computer company in the world for most of the twentieth century, and by the 2010s most of its money came from running data centres for other companies, from software and from mainframes, its large business computers. Those businesses were losing ground. Companies moved their computing to Amazon, Microsoft and Google, which rented out servers by the hour. As they did, they had less and less need for IBM to run their machines. IBM's sales shrank for most of that decade:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2026-06-30")

income = toolkit.get_income_statement()

# revenue in billions of US dollars; from 2019 the accounts are restated without Kyndryl
revenue = income.loc["Revenue", "2008":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="rht-revenue" src="/assets/data/article-charts.json" label="IBM's revenue per year, 2008 to 2025" code=code_revenue mcp="What was the yearly revenue of IBM (IBM) from 2008 to 2025?" %}

**In 2018 IBM sold about $80 billion of goods and services, a quarter less than at its peak in 2011.** That was the setting for the deal. Red Hat was a far smaller company, with about $3 billion of sales a year, but it grew every year and it sold what IBM was missing. Its Linux operating system and its OpenShift platform let a company run the same programs in its own data centre and in the clouds of Amazon, Microsoft or Google, and move them between those. IBM called this the hybrid cloud, and it wanted to be the company that sold the software that held it together.

The code itself was free. Red Hat made its money on subscriptions, which pay for support, updates and security fixes, and most customers renewed year after year. IBM promised to keep Red Hat as a separate unit within the company, with its own management, so that its customers and the open-source developers it worked with would not walk away.[^close]

## Paid With Cash and Debt

IBM did not have $34 billion lying around. It said it would pay with a combination of cash and new debt, keep its dividend, and stop buying back its own shares in 2020 and 2021 to pay down what it borrowed.[^announce] The deal closed on 9 July 2019, and the balance sheet changed within the year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2026-06-30")

balance = toolkit.get_balance_sheet_statement()

# goodwill and total debt at the end of each year, in billions of US dollars
goodwill = balance.loc["Goodwill", "2014":"2025"] / 1e9
total_debt = balance.loc["Total Debt", "2014":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="rht-debt" src="/assets/data/article-charts.json" label="IBM's goodwill and total debt at the end of each year, 2014 to 2025" code=code_debt mcp="What were the goodwill and total debt of IBM (IBM) at the end of each year from 2014 to 2025?" %}

**IBM's total debt rose by about half in 2019, from $46 billion to $68 billion.** Goodwill rose almost as much. Goodwill is the part of a purchase price that is paid above the value of the assets on the target's balance sheet: it is what a buyer pays for customers, people and the expectation of growth. Most of the $34 billion was goodwill and other intangible assets, and at the end of 2019 IBM's goodwill alone was close to three times the shareholders' equity, which is what the company owns minus what it owes.

That is not a problem as long as the business bought keeps earning what was paid for it. If it doesn't, the goodwill has to be written down and the loss goes through the income statement. For IBM the debt meant that the next years had to bring in the cash to pay it down. Next to that, there was little room left for a second large deal.

## Kyndryl Left, Software Stayed

Rometty handed over to Arvind Krishna in April 2020, in the first weeks of the pandemic. Krishna had run IBM's cloud and software business and was one of the main architects of the Red Hat deal.[^chair] Six months later he announced that IBM would move the business that ran other companies' data centres and IT systems into a separate company. That business had almost $19 billion of yearly sales.[^newco] It was listed in New York as Kyndryl in November 2021, and IBM's shareholders got one Kyndryl share for every five IBM shares they held.[^kyndryl]

The IBM that was left was smaller and made far more of its money on software. Gross margin, the share of revenue left after the direct cost of what was sold, shows the difference, because software costs little to deliver once it is written:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2026-06-30")

income = toolkit.get_income_statement()

# gross profit as a share of revenue; from 2019 the accounts are restated without Kyndryl
gross_margin = income.loc["Gross Profit", "2008":"2025"] / income.loc["Revenue", "2008":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="rht-margin" src="/assets/data/article-charts.json" label="IBM's gross margin, 2008 to 2025" code=code_margin mcp="What was the gross profit margin of IBM (IBM) in each year from 2008 to 2025?" %}

**Leaving Kyndryl out of the accounts lifted IBM's gross margin from about 46% in 2018 to 55% in 2019.** Most of that jump is the low-margin data centre work dropping out, and only a small part is Red Hat. From there the margin rose slowly, apart from a dip in 2021 and 2022, as software, with Red Hat as its fastest-growing part, became a larger share of sales.

In 2025 IBM sold about $68 billion of goods and services, at a gross margin of 58%. That is still less than IBM sold in 2018, when Kyndryl was part of it, but the sales came at much higher margins. Software made up about 44% of revenue, more than consulting and more than the infrastructure business with the mainframes.

## Investors Took Four Years to Come Round

Investors were far less sure than Rometty. They worried about the price IBM paid and the debt it took on for a business that would add only a few percent to its sales:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# IBM and the S&P 500 = 100 at the close of 26 October 2018, the last close before the deal
rebased = close.loc["2018-10-26":] / close.loc["2018-10-26"] * 100
to_2021 = rebased.loc[:"2021-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="rht-price" src="/assets/data/article-charts.json" label="Share price of IBM against the S&P 500, 26 October 2018 set to 100, 2018 to 2021 and 2018 to 2025" code=code_price mcp="What were the daily closing prices of IBM (IBM) and the S&P 500 (^GSPC) from 26 October 2018 to 31 December 2025, rebased to 100 on 26 October 2018?" %}

IBM's shares fell 4% on the Monday after the announcement and another 3.5% on the Tuesday. They recovered by the time the deal closed, but then went sideways. Three years after the announcement, in late 2021, they were about where they had started, while the S&P 500 had risen by about three quarters. In the first weeks of the pandemic they were a quarter below their level before the deal. **IBM's shares closed below their level of the Friday before the deal for the last time in October 2022, four years after it.**

From there they rose much faster. At the end of December 2025 IBM's shares were about two and a half times their level before the deal, close to the S&P 500 over the same seven years. These prices leave out the dividend, which mattered for IBM: it paid out close to $6 billion a year and never cut it. The share price shows the timing, not the cause, but the rise came once the smaller IBM was growing again and its software sales were rising, and it is hard to say how much of that was Red Hat.

## Then and Now: Broadcom Buys VMware

Four years later another large technology company paid for software with borrowed money. On 26 May 2022 Broadcom, which made most of its money on chips, agreed to buy VMware, whose software lets companies run many virtual computers on one physical server. The offer, in cash and Broadcom shares, valued VMware at about $61 billion, and on top of that Broadcom took over $8 billion of VMware's net debt (its debt minus its cash).[^avgo] The deal closed on 22 November 2023, after a year and a half of reviews by regulators around the world.[^avgoclose] Broadcom's balance sheet showed the same jump as IBM's:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AVGO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2026-06-30")

balance = toolkit.get_balance_sheet_statement()
income = toolkit.get_income_statement()

# fiscal years ending around 1 November, in billions of US dollars
goodwill = balance.loc["Goodwill", "2019":"2025"] / 1e9
total_debt = balance.loc["Total Debt", "2019":"2025"] / 1e9
revenue = income.loc["Revenue", "2019":"2025"] / 1e9
operating_income = income.loc["Operating Income", "2019":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="rht-then-now" src="/assets/data/article-charts.json" label="Broadcom's goodwill and total debt, and its revenue and operating profit, fiscal years 2019 to 2025" code=code_then_now mcp="What were the goodwill, total debt, revenue and operating income of Broadcom (AVGO) in each fiscal year from 2019 to 2025?" %}

**In the first year with VMware, Broadcom's goodwill more than doubled, to about $98 billion, and its debt rose by about $28 billion.** Broadcom moved faster than IBM had. It cut VMware's costs hard and moved its customers to subscriptions, and in the year to November 2025 its operating profit was about $25 billion, half as much again as in the year before the deal, helped also by the chips it sold for AI data centres. Its net debt fell by about $9 billion in that second year.

The two deals had the same shape. In each, a company known for its hardware bought a software company to change what it was, paid for much of it with debt and booked most of the price as goodwill.

After such a deal I would watch net debt against EBITDA, the yearly profit before interest, tax, depreciation and amortisation. It shows roughly how many years of that profit it would take to pay off the debt. For Broadcom it went from about 2.4 in the first year with VMware to 1.4 a year later. IBM paid down part of its debt by 2022, and Kyndryl took some with it, but by the end of 2025 its debt was back at the level of 2019, after new purchases such as HashiCorp.

[^announce]: [IBM and Red Hat, "IBM to Acquire Red Hat, Completely Changing the Cloud Landscape and Becoming World's #1 Hybrid Cloud Provider", 28 October 2018](https://www.redhat.com/en/about/press-releases/ibm-acquire-red-hat-completely-changing-cloud-landscape-and-becoming-worlds-1-hybrid-cloud-provider){:target="_blank"}
[^close]: [IBM and Red Hat, "IBM Closes Landmark Acquisition of Red Hat for $34 Billion; Defines Open, Hybrid Cloud Future", 9 July 2019](https://www.redhat.com/en/about/press-releases/ibm-closes-landmark-acquisition-red-hat-34-billion-defines-open-hybrid-cloud-future){:target="_blank"}
[^chair]: [IBM, "Arvind Krishna Elected IBM Chairman", 16 December 2020](https://newsroom.ibm.com/2020-12-16-Arvind-Krishna-Elected-IBM-Chairman){:target="_blank"}
[^newco]: [IBM, "Accelerating Our Future and Growth Strategy", 8 October 2020](https://newsroom.ibm.com/Accelerating-our-future-and-growth-strategy){:target="_blank"}
[^kyndryl]: [IBM, "IBM Completes the Separation of Kyndryl", 3 November 2021](https://newsroom.ibm.com/2021-11-03-IBM-Completes-the-Separation-of-Kyndryl){:target="_blank"}
[^avgo]: [Broadcom, "Broadcom to Acquire VMware for Approximately $61 Billion in Cash and Stock", 26 May 2022](https://www.broadcom.com/company/news/product-releases/60271){:target="_blank"}
[^avgoclose]: [Broadcom, "Broadcom Completes Acquisition of VMware", 22 November 2023](https://www.broadcom.com/company/news/product-releases/61541){:target="_blank"}

### Data and method

**Source:** IBM's yearly income statements and balance sheets for 2008 to 2025 and its revenue by segment for 2021 and 2023 to 2025; daily closing prices of IBM (IBM) and the S&P 500 (^GSPC) from 26 October 2018 to 31 December 2025; Broadcom's (AVGO) yearly income statements and balance sheets for its fiscal years 2019 to 2025; all from FinancialModelingPrep. The deal terms, the spin-off and the Broadcom deal follow the sources above.

**How the series is built:** after the Kyndryl spin-off IBM restated its accounts without that business back to 2019, so the years from 2019 are without Kyndryl and the years up to 2018 as first reported, with it; the two are separate series in the revenue and gross margin charts. Total debt includes the debt of IBM's financing arm and lease obligations as reported. Broadcom's fiscal year ends on the Sunday nearest to 31 October and is shown under the year in which it ends. Prices are adjusted for share splits and for the Kyndryl distribution and leave out dividends; the S&P 500 is a price index.

**What I did to it:** the share prices are set to 100 at the close of 26 October 2018; the long tab shows the last close of each week. IBM fell 4.12% on 29 October 2018 and 3.54% on 30 October, stood at 111.7 on 9 July 2019 and at 75.9 at its low of 23 March 2020, when the S&P 500 stood at 84.2; the S&P 500 was at 175.3 on 3 November 2021, when IBM was at 101.9. IBM's last close below 100 was on 12 October 2022; on 31 December 2025 IBM stood at 248.3 and the S&P 500 at 257.5 ($119.30 and $296.21 a share). With dividends reinvested, using the adjusted close, IBM stood at 341.1. Revenue was $106.9 billion in 2011, $79.6 billion in 2018, $57.7 billion in 2019 (restated) and $67.5 billion in 2025; the gross margin was 46.4% in 2018, 54.6% in 2019 and 58.2% in 2025. Software revenue was $30.0 billion in 2025, 44.4% of revenue. Total debt was $45.8 billion at the end of 2018 and $68.2 billion at the end of 2019, goodwill $36.3 billion and $58.2 billion, and equity $21.0 billion at the end of 2019. Broadcom's goodwill was $43.7 billion in fiscal 2023 and $97.9 billion in fiscal 2024, total debt $39.7 billion and $67.6 billion, net debt $58.2 billion in 2024 and $49.0 billion in 2025, and operating income $13.5 billion in 2024 and $25.5 billion in 2025; net debt to EBITDA was 2.44 in 2024 and 1.41 in 2025.

**Limits:** IBM does not report Red Hat as a segment of its own, so its growth inside IBM can't be separated from the rest of the software business in this data, and the segment names in the data change over the years. The restatement means the years before and after 2019 are not the same company, so the change between 2018 and 2019 is not growth or decline. Share prices move on many things at once.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** IBM's [annual report for 2019](https://www.ibm.com/annualreport/assets/downloads/IBM_Annual_Report_2019.pdf){:target="_blank"}, the first with Red Hat in it, with the purchase price allocation; and Broadcom's [annual report on Form 10-K for fiscal 2024](https://investors.broadcom.com/financial-information/annual-reports){:target="_blank"}, with the VMware purchase price allocation.

{% include ft-charts-script.html %}
