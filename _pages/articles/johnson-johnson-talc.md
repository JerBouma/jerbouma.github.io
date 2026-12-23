---
title: "Johnson & Johnson and Talc: Three Bankruptcies That Failed"
seo_title: "Johnson & Johnson's Talc Lawsuits, 2018 to 2025"
date: 2033-10-11 15:00:00 +0200
last_modified_at: 2033-10-11
permalink: /articles/johnson-johnson-talc
excerpt: "Talc lawsuits cost Johnson & Johnson close to $18 billion in charges from 2020 to 2024, and three tries to settle them in bankruptcy failed. Its shares rose 13% from 2018 to 2023, against 63% for health care shares."
description: "How the talc baby powder lawsuits hit Johnson & Johnson's profit, cash and share price from 2018 to 2025, and why its three bankruptcy plans failed in court."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Johnson's Baby Powder was in nurseries for more than a century. Tens of thousands of lawsuits claimed it caused cancer, and the company spent years trying to settle them all at once."
cover:
  image: /assets/images/articles/johnson-johnson-talc/cover.jpg
  alt: "Miners with hats and lanterns working the pale rock walls of an underground talc mine in Australia, about 1950, one of them swinging a pick in a small opening."
  credit: "Miners working a talc mine, Australia, about 1950, Hood Collection, State Library of New South Wales, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Talc_mine_SLNSW_FL20821008.jpg"
  position: "50% 55%"
  creator: "Hood Collection, State Library of New South Wales"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 14 December 2018 Reuters published an investigation saying that Johnson & Johnson had known for decades that the talc in its baby powder had at times contained small amounts of asbestos. Johnson & Johnson called that claim false and said its talc was safe and free of asbestos. Its shares fell 10% that day, their largest fall in a single day since July 2002.

By then the company already faced thousands of lawsuits from women with ovarian cancer and from people with mesothelioma, a cancer linked to asbestos, who blamed the powder. What did talc cost a company with close to $20 billion of pre-tax profit a year? From 2020 to 2024 the costs it booked for talc added up to nearly $18 billion, about a year of profit. Three times it tried to settle every claim at once by putting a subsidiary into bankruptcy, and three times the courts turned it down. The business kept bringing in cash all the same, while the shares fell far behind those of other health care companies. The figures are the company's accounts for 2015 to 2025 and its share price from 2018 to 2025.

## A Household Name in Front of Juries

Johnson's Baby Powder dates from 1894, and for most of the 20th century it was a product few people thought about. That changed in the 2010s, when lawyers began to bring cases about talc, a soft mineral mined from the ground. They argued that it could be contaminated with asbestos and that using the powder for years raised the risk of cancer. Johnson & Johnson won many of the trials, but not all. In July 2018 a jury in St. Louis awarded $4.69 billion to 22 women with ovarian cancer and their families. An appeals court cut the award to about $2.1 billion in 2020, and the US Supreme Court declined to hear the company's appeal in June 2021.[^tenk20][^ca3]

The Reuters report came a few months after that verdict, and more news followed. In October 2019 the US Food and Drug Administration said it had found traces of asbestos in a sample from one bottle, and Johnson & Johnson recalled that batch, while saying its own tests showed no asbestos.[^fda] In May 2020 it stopped selling the talc powder in the United States and Canada, saying demand had fallen, and in 2023 it stopped selling it everywhere. On the stock market, the company fell behind the rest of its sector:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ", "XLV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Johnson & Johnson, health care shares (XLV) and the S&P 500 = 100 at the close of 2 January 2018
rebased = close / close.loc["2018-01-02"] * 100
to_2023 = rebased.loc[:"2023-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="jjt-price" src="/assets/data/article-charts.json" label="Share price of Johnson & Johnson against health care shares and the S&P 500, 2 January 2018 set to 100, 2018 to 2023 and 2018 to 2025" code=code_price mcp="What were the daily closing prices of Johnson & Johnson (JNJ), the Health Care Select Sector SPDR fund (XLV) and the S&P 500 (^GSPC) from 2 January 2018 to 31 December 2025, rebased to 100 on 2 January 2018?" %}

**From the start of 2018 to the end of 2023, Johnson & Johnson's shares rose 13%, while health care shares as a group rose 63%.** Talc was not the only reason. The company also faced lawsuits over opioids, it lost sales of older drugs to cheaper copies, and its Covid vaccine sold far less than those of its rivals. Still, on the days the shares moved most, the news was often about talc, and about whether the bill could be capped.

## The Texas Two-Step

In October 2021 Johnson & Johnson tried to cap the bill. Using a Texas law that lets a company divide itself in two, it split its consumer business. All the talc claims went into a new subsidiary, LTL Management, together with a promise from Johnson & Johnson to pay what they would cost. Two days later LTL filed for bankruptcy in North Carolina. In bankruptcy every lawsuit stops, and the claims are settled through one plan and one trust. Johnson & Johnson set aside about $2 billion for that trust.[^ca3]

Lawyers called the move the Texas two-step, and the claimants fought it. In January 2023 an appeals court threw the case out: a company that could draw on the money of Johnson & Johnson was not in the financial distress that bankruptcy is meant for.[^ca3] In April 2023 LTL filed again with an offer of $8.9 billion, paid over 25 years, and the shares rose 4.5% the next day. In July 2023 a bankruptcy court dismissed that case too.[^tenk24] The cost of the offer stayed in the accounts all the same:

{% capture code_charges %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()

# Everything between operating profit and pre-tax profit, the talc charges among it
other_income_expense = income.loc["Total Other Income Expenses", "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="jjt-charges" src="/assets/data/article-charts.json" label="Other income and expense of Johnson & Johnson, 2015 to 2025" code=code_charges mcp="What was the yearly total other income and expenses of Johnson & Johnson (JNJ) from 2015 to 2025?" %}

**In 2023 Johnson & Johnson booked a talc charge of about $7 billion, its largest.** Accounting rules make a company book an expected settlement as a cost as soon as it is likely and can be estimated, so the offer of April 2023 went into the accounts at once, even though the courts never approved it and the money was to be paid over decades.

## A Third Try, and $7 Billion Written Back

In September 2024 Johnson & Johnson tried a third time, this time in Houston, through a subsidiary called Red River Talc. The plan covered only the ovarian cancer claims and would be paid over 25 years. Its present value, what those payments were worth as a single sum at the start, was about $6.5 billion. To fund it the company once more raised its reserve, the money set aside in its accounts for the claims, with a charge of about $5 billion in 2024. On 31 March 2025 the judge rejected the plan. Johnson & Johnson said it would not appeal, would go back to fighting the claims case by case, and would release about $7 billion of its reserve, which means adding that amount back to profit.[^rr] The next day the shares fell 7.6%, their largest fall since December 2018.

Most of the money behind those charges had not been paid yet, and the business kept earning as before:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

pre_tax_profit = income.loc["Income Before Tax", "2015":"2025"]
cash_from_operations = cash_flow.loc["Cash Flow from Operations", "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="jjt-cash" src="/assets/data/article-charts.json" label="Pre-tax profit and cash from operations of Johnson & Johnson, 2015 to 2025" code=code_cash mcp="What were the yearly income before tax and cash flow from operations of Johnson & Johnson (JNJ) from 2015 to 2025?" %}

**Cash from operations, the cash the business itself brought in, stayed between $21 billion and $25 billion a year through all of it.** In 2023, the year of the largest charge, pre-tax profit fell to about $15 billion, while the cash the business brought in was close to $23 billion, about the same as before. The dividend rose every year. The year 2025, on the other hand, looks better than it was: the release of the reserve lifted pre-tax profit to about $33 billion, of which about $7 billion was the reversal of earlier charges.

In 2025 Johnson & Johnson's revenue was about $94 billion. Its shares reached a record in December 2025 and ended the year 43% higher than they started it, but over the eight years from January 2018 they had still risen less than health care shares as a group. My reading of the rise in 2025 is that investors were relieved that the company stopped spending years on a plan the courts would not accept, but the share price also rose on its new drugs, and the data can't separate the two.

At the end of 2025 the talc reserve was about $3.4 billion, and the claims were back in the courts, where juries kept returning large verdicts, among them $966 million for one woman in Los Angeles in October 2025. In July 2026 the company offered $5.5 billion for the remaining ovarian cancer claims, on condition that at least 95% of them took part.[^offer]

## Then and Now: Kenvue and the Talc Abroad

When Johnson & Johnson split off its consumer health business as Kenvue in 2023, the two companies divided the talc claims by country. Johnson & Johnson kept those in the United States and Canada, and Kenvue took those for powder sold everywhere else.[^kvue] For two years that barely mattered. Then, in October 2025, a group of up to 3,000 people in Britain sued Johnson & Johnson and Kenvue's British business in the High Court in London, claiming the powder had caused their cancers.[^uk] Kenvue's shares were already down by then, after the US president and health officials had linked the use of its best-known product, the painkiller Tylenol, during pregnancy to autism in September:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KVUE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-05-04", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"].loc["2024-12-31":"2025-12-31"]

# Kenvue and the S&P 500 = 100 at the close of 31 December 2024
rebased = close / close.loc["2024-12-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="jjt-then-now" src="/assets/data/article-charts.json" label="Share price of Kenvue against the S&P 500, 31 December 2024 set to 100, to 31 December 2025" code=code_then_now mcp="What were the daily closing prices of Kenvue (KVUE) and the S&P 500 (^GSPC) from 31 December 2024 to 31 December 2025, rebased to 100 on 31 December 2024?" %}

**On 16 October 2025, after the British claim was reported, Kenvue's shares fell 13%, their largest fall of the year.** Most of the year's fall had come before that, and the shares won back 8% the next day. The British claim was put at about £1 billion, small next to Kenvue's yearly sales of about $15 billion. The case showed that responsibility for talc had gone where the separation agreement of 2023 put it. In November 2025 Kimberly-Clark agreed to buy Kenvue, and Kenvue ended the year about a fifth below where it started, while the S&P 500 rose 16%.

For a company facing claims like these, I would compare the size of the possible bill with a year of cash from operations. I would also check whether a court has accepted a way to cap it and, after a split or a sale, which company carries it. At Johnson & Johnson the charges were close to a year of profit but less than a year of cash, and the shares reacted more to whether the bill could be capped than to its size.

[^tenk20]: [Johnson & Johnson, Form 10-K for the fiscal year ended 3 January 2021, Note 19 Legal proceedings](https://www.sec.gov/Archives/edgar/data/200406/000020040621000008/jnj-20210103.htm){:target="_blank"}
[^fda]: [US Food and Drug Administration, "Baby powder manufacturer voluntarily recalls product for asbestos", 18 October 2019](https://www.fda.gov/food/hfp-constituent-updates/baby-powder-manufacturer-voluntarily-recalls-product-asbestos){:target="_blank"}
[^ca3]: [US Court of Appeals for the Third Circuit, In re LTL Management LLC, opinion of 30 January 2023](https://www2.ca3.uscourts.gov/opinarch/222003p.pdf){:target="_blank"}
[^tenk24]: [Johnson & Johnson, Form 10-K for the fiscal year ended 29 December 2024, Note 19 Legal proceedings](https://www.sec.gov/Archives/edgar/data/200406/000020040625000038/jnj-20241229.htm){:target="_blank"}
[^rr]: [Johnson & Johnson, "Johnson & Johnson to Return to Tort System to Defeat Meritless Talc Claims", 31 March 2025](https://www.jnj.com/media-center/press-releases/johnson-johnson-to-return-to-tort-system-to-defeat-meritless-talc-claims){:target="_blank"}
[^kvue]: [Kenvue Inc., prospectus of 3 May 2023 (Form 424B4)](https://www.sec.gov/Archives/edgar/data/1944048/000162828023015837/kenvue424b4.htm){:target="_blank"}
[^offer]: [Johnson & Johnson, "Johnson & Johnson Announces a Proposed Resolution of Ovarian Talc Litigation", 27 July 2026](https://www.jnj.com/media-center/press-releases/johnson-johnson-announces-a-proposed-resolution-of-ovarian-talc-litigation){:target="_blank"}
[^uk]: [Claims Journal, "J&J Faces First UK Lawsuits Alleging Its Baby Powder Caused Cancer", 17 October 2025](https://www.claimsjournal.com/news/national/2025/10/17/333562.htm){:target="_blank"}

### Data and method

**Source:** Johnson & Johnson's (JNJ) yearly income statements and cash flow statements for 2015 to 2025; daily closing prices of Johnson & Johnson, the Health Care Select Sector SPDR fund (XLV) and the S&P 500 (^GSPC) from 2 January 2018 to 31 December 2025, and of Kenvue (KVUE) from 31 December 2024 to 31 December 2025; all from FinancialModelingPrep. The talc charges, the reserve and the bankruptcy cases follow Johnson & Johnson's annual reports for 2020 to 2025 and the sources above; the reserve of about $3.4 billion at the end of 2025 is from the [annual report for 2025](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm){:target="_blank"}. The $2 billion trust of October 2021 is from Johnson & Johnson's [announcement of 14 October 2021](https://s203.q4cdn.com/636242992/files/doc_news/2021/10/News-Release-10-14-2021-1690579493334203.pdf){:target="_blank"}.

**How the series is built:** other income and expense is the data provider's gap between operating profit and pre-tax profit, so it holds interest, investment gains and losses and litigation charges besides talc, and it does not equal the line in Johnson & Johnson's own accounts. Revenue and profit from 2021 are restated without Kenvue, which left in 2023; 2015 to 2020 include it. Share prices leave out dividends, and the S&P 500 is a price index. Health care shares are the XLV fund, which holds the health care companies of the S&P 500, Johnson & Johnson among them.

**What I did to it:** share prices are rebased to 100 on the first day of each chart. Johnson & Johnson closed at $147.84 on 13 December 2018 and at $133.00 on 14 December, 10.0% lower; in its prices since 1980 only 19 October 1987 and 19 July 2002 were worse. From 2 January 2018 to 29 December 2023 it rose 12.6%, health care shares 63.1% and the S&P 500 76.9%; to 31 December 2025 the figures were 48.6%, 85.1% and 153.9%. It rose 4.5% on 5 April 2023, fell 4.0% on 31 July 2023 (the first trading day after the second dismissal) and fell 7.6% on 1 April 2025. Its highest close was $214.17 on 15 December 2025 and it closed 2025 at $206.95. Pre-tax profit was $15.06 billion in 2023 and $32.58 billion in 2025; cash from operations was $22.79 billion in 2023 and $24.53 billion in 2025. Revenue was $94.19 billion in 2025. The talc charges of about $4.0 billion (2020), $1.6 billion (2021), $7.0 billion (2023) and $5 billion (2024) add up to about $17.6 billion. Kenvue closed at $21.35 on 31 December 2024, $16.26 on 15 October 2025, $14.11 on 16 October 2025 (13.2% lower that day) and $17.25 on 31 December 2025, 19.2% below the start of the year, while the S&P 500 rose 16.4%.

**Limits:** the share price moved for more reasons than talc, among them opioid lawsuits, drug patents, the Covid vaccine and the separation of Kenvue, and the data can't say how much of the gap with other health care shares each one caused. The talc reserve is an estimate of claims that were still open at the end of 2025. The Red River plan is given at its present value as stated in the 2024 annual report.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the [opinion of the Third Circuit of 30 January 2023](https://www2.ca3.uscourts.gov/opinarch/222003p.pdf){:target="_blank"}, on why a company backed by its parent's money was not in financial distress.

{% include ft-charts-script.html %}
