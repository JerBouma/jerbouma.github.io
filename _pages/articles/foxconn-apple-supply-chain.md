---
title: "Foxconn and the iPhone: Apple Kept the Margin"
seo_title: "Foxconn and Apple: Margins of the iPhone Assembler, 2007 to 2020"
date: 2032-10-26 15:00:00 +0200
last_modified_at: 2033-06-21
permalink: /articles/foxconn-apple-supply-chain
excerpt: "Foxconn's revenue roughly tripled between 2007 and 2020 as it built the iPhone, while its operating margin fell from about 5.5% to about 2%. Apple kept about a fifth to a third of its sales as operating profit."
description: "Foxconn's margins against Apple's, 2007 to 2020: how the iPhone assembler tripled its revenue on a thinner margin, what its shares did, and how Quanta compares with Nvidia."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Apple designed the iPhone and Foxconn built it, by the hundreds of millions, in factory towns across China. Both companies grew enormously, but only one of them got rich on each phone."
cover:
  image: /assets/images/articles/foxconn-apple-supply-chain/cover.jpg
  alt: "The blue main board of an iPhone 3G taken out of the phone, with black chips, small components and gold contact points soldered onto it."
  credit: "iPhone 3G teardown, main board, Raimond Spekking, 2017, cropped, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:IPhone_3G_teardown_-_main_board-3298.jpg"
  position: "50% 50%"
  creator: "Raimond Spekking"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 29 June 2007 the first iPhone went on sale in the United States. Apple had designed it in California, but the phones in the shops were put together in Shenzhen, in southern China, by Hon Hai Precision Industry, a Taiwanese company that trades as Foxconn. Foxconn already built iPods, game consoles and computer parts for many of the best-known brands in electronics, and the iPhone soon became one of the biggest jobs in its factories.

Both companies grew enormously on the back of that phone. Which of them kept the money? Foxconn's revenue roughly tripled between 2007 and 2020, but out of every 100 Taiwan dollars of sales it kept about 5.5 as operating profit in 2007 and about 2 in 2020. Operating profit is what a company earns from its business before interest and tax. Apple kept between a fifth and a third of its sales as operating profit over the same years. The company that owns the design, the software and the brand can choose who builds its product, and the one that builds it competes for that work on price. The figures are the yearly accounts of Foxconn and Apple for 2003 to 2025, and their share prices from the day the iPhone went on sale to the end of 2025.

## Sales Tripled, Operating Profit Did Not

Foxconn won its customers on cost and on speed, with campuses in China that housed hundreds of thousands of workers. The iPhone added a product whose sales grew to more than 200 million phones a year by 2015,[^iphone] and one analyst in Taipei estimated that in 2012 work for Apple made up around 40% of Foxconn's business.[^share]

Revenue climbed almost every year, while operating profit moved far less:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2317.TW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2020-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue and operating profit of Hon Hai Precision (Foxconn), 2007 = 100, 2003 to 2020
growth = income[["Revenue", "Operating Income"]].loc["2003":"2020"]
growth = growth / growth.loc["2007"] * 100
```
{% endcapture %}
{% include ft-chart.html id="fox-growth" src="/assets/data/article-charts.json" label="Revenue and operating profit of Foxconn, 2007 set to 100, 2003 to 2020" code=code_growth mcp="What were the yearly revenue and operating income of Hon Hai Precision Industry (2317.TW) in Taiwan dollars (TWD) from 2003 to 2020, from FinancialModelingPrep?" %}

**Between 2007 and 2020 Foxconn's revenue grew to about three times its size, and its operating profit by about a fifth.** Profit did catch up for a while, and by 2016 it was almost twice as high as in 2007, but it fell back from 2017, the first full year in which Foxconn's accounts included Sharp, the Japanese maker of screens and televisions it had taken over.

Part of the reason the margin, the share of sales kept as profit, is so thin lies in how an assembler books its sales. The chips, screens and other parts that go into a phone pass through Foxconn's revenue, and its own work is a small fee on top of that large bill of parts. That keeps the margin low even when the business is doing well, but it doesn't explain why the margin got thinner as the work grew.

## Apple Kept a Third, Foxconn Under Three Percent

The gross margin, what is left of sales after the cost of the goods sold, shows the two sides of the deal most plainly. From 2007 to 2020 Foxconn kept fewer than 10 of every 100 dollars of sales after paying for parts and labour, and Apple around 40. The operating margin, after running costs as well, tells the same story:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2317.TW", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

operating_margin = toolkit.ratios.get_operating_margin()
gross_margin = toolkit.ratios.get_gross_margin()

# yearly margins of Foxconn (years to 31 December) and Apple (years to late September), 2003 to 2025
operating_margin = operating_margin.loc[:, "2003":"2025"].T
gross_margin = gross_margin.loc[:, "2003":"2025"].T
```
{% endcapture %}
{% include ft-chart.html id="fox-margins" src="/assets/data/article-charts.json" label="Operating and gross margins of Apple and Foxconn, 2003 to 2020 and 2003 to 2025" code=code_margins mcp="What were the yearly operating margin and gross margin of Apple (AAPL) and Hon Hai Precision Industry (2317.TW) from 2003 to 2025?" %}

In the year to September 2012, when the iPhone 4S and iPhone 5 sold in record numbers, Apple's operating margin reached 35%. Foxconn's was below 3% that year, about half of what it had been before the iPhone. Apple could set the terms because Foxconn needed the volume more than Apple needed Foxconn, and other assemblers in Taiwan and China could build the same phone. My reading is that most of the value of each phone sat in what Apple owned, the design, the software, the App Store and the brand, and very little in putting it together. The accounts show the margins, not the contracts behind them, so I can't split Foxconn's margin into work for Apple and work for everyone else.

Foxconn has since found work that pays a little better. In 2025 its revenue was almost five times that of 2007, and its operating margin 3.2%, against 32% at Apple. In the last months of that year servers for cloud companies and for artificial intelligence brought in more revenue than phones and other consumer electronics for the first time.[^fy25]

## The Pay Rises of 2010

In the first half of 2010 about ten young workers at Foxconn's largest campus, in Shenzhen, took their own lives. The deaths drew worldwide attention to the long hours in the factories that made most of the world's phones and computers. Foxconn raised the pay of its production workers in Shenzhen by 30% in June 2010, and a week later announced a second rise, to 2,000 yuan a month, two thirds more than they earned after the first one.[^pay]

The margin fell again in 2010 and 2011, to less than 3%. The pay rises were only one part of it: Foxconn's margin had already fallen sharply in 2008, the year of the financial crisis and also the year in which companies in Taiwan began to book employee bonuses as a cost. Wages across coastal China were rising too, and Foxconn moved much of its work inland, to cities such as Zhengzhou and Chengdu, where labour was cheaper. The accounts do show who carried the higher costs: Apple's margin rose in 2010 and 2011 while Foxconn's fell.

## The Shares Ended 2020 Below Where They Started

From the day the iPhone went on sale, the two share prices went their separate ways:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2317.TW", "AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-06-01", end_date="2025-12-31", benchmark_ticker="^TWII", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["2317.TW", "AAPL", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Foxconn, Apple and the TAIEX = 100 at their closes on 29 June 2007, the day the iPhone went on sale
close = close.loc["2007-06-29":].dropna()
rebased = close / close.iloc[0] * 100
to_2020 = rebased.loc[:"2020-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="fox-price" src="/assets/data/article-charts.json" label="Share prices of Foxconn and Apple against the TAIEX, 29 June 2007 set to 100, 2007 to 2020 and 2007 to 2025" code=code_price mcp="What were the closing prices of Hon Hai Precision Industry (2317.TW), Apple (AAPL) and the TAIEX (^TWII) on 29 June 2007, 31 December 2020 and 31 December 2025, from FinancialModelingPrep?" %}

**At the end of 2020 Foxconn's share price was about a fifth below where it stood on the day the iPhone went on sale, while Apple's had risen thirtyfold.** The Taiwanese stock market as a whole, measured by the TAIEX, rose by about two thirds over the same years. Foxconn paid out much of its profit as dividends, and with those added back a shareholder still made only about 13% in thirteen and a half years. Investors seemed to value Foxconn as a company with a lot of revenue and little room to raise its prices.

It took a different kind of work to change that. Foxconn's shares reached a record in October 2025, as its server business grew, and ended that year at about twice their level of June 2007.

## Then and Now: Quanta and Nvidia's AI Servers

In 2023 the boom in artificial intelligence turned Nvidia's chips into the scarcest product in technology, and the story of the iPhone played out again with servers. Quanta Computer, another Taiwanese assembler and for years one of the largest makers of laptops, builds complete server racks around Nvidia's chips for cloud companies such as Google, Amazon and Alibaba.[^qct] In March 2025 it shipped its first rack of Nvidia's GB200 system, 72 of its newest chips in one cabinet.[^gb200]

The chips decided where the profit went:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2382.TW", "NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

operating_margin = toolkit.ratios.get_operating_margin()

# Quanta's years end on 31 December; Nvidia's in late January, shown under the year they mostly cover
operating_margin = operating_margin.loc[:, "2019":"2024"].T
```
{% endcapture %}
{% include ft-chart.html id="fox-then-now" src="/assets/data/article-charts.json" label="Operating margins of Nvidia and Quanta Computer, 2019 to 2024" code=code_then_now mcp="What were the yearly operating margins of Nvidia (NVDA) and Quanta Computer (2382.TW) from 2019 to 2024, with Nvidia's fiscal year to January 2025 shown as 2024?" %}

**In the year to January 2025 Nvidia kept 62% of its revenue as operating profit, and Quanta kept 4.4% in 2024.** The relationship isn't quite the same as the one between Apple and Foxconn. Quanta sells its servers to the cloud companies and buys the chips from Nvidia, so Nvidia is its supplier rather than its customer. Quanta's margin also rose during the boom, from less than 2% in 2019, and in 2025 its revenue grew by another half. Even so, the split looks much like the one with the iPhone, as the company that owns the part nobody else can make keeps most of the profit, and the one that assembles it earns a few percent on a far larger flow of money. For an assembler I would watch the gross margin more than the revenue, how much of its sales go to one customer, and whether that customer could move its orders to a rival.

[^iphone]: [Apple, annual report on Form 10-K for the year to September 2016](https://www.sec.gov/Archives/edgar/data/320193/000162828016020309/a201610-k9242016.htm){:target="_blank"}
[^share]: [International Business Times, "Analyst Suggests Foxconn Sales Dip Could Reflect Badly on iPhone Sales", 10 April 2013](https://www.ibtimes.co.uk/foxconn-sales-drop-reflect-badly-apple-iphone-455689){:target="_blank"}
[^fy25]: [Hon Hai Technology Group (Foxconn), results for 2025 and the fourth quarter of 2025, 16 March 2026](https://www.foxconn.com/en-us/press-center/press-releases/latest-news/1978){:target="_blank"}
[^pay]: [ITPro, "Foxconn announces two pay rises after factory suicides", 7 June 2010](https://www.itpro.com/624058/foxconn-announces-two-pay-rises-after-factory-suicides){:target="_blank"}
[^qct]: [Taipei Times (Bloomberg), Quanta's cloud unit and its customers, 1 September 2023](https://www.taipeitimes.com/News/biz/archives/2023/09/01/2003805566){:target="_blank"}
[^gb200]: [QCT, "QCT Announces First Shipment of its NVIDIA GB200 NVL72 System", 27 May 2025](https://www.qct.io/Press-Releases/index/PR/Server/QCT-Announces-First-Shipment-of-its-NVIDIA-GB200-NVL72-System/1/){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Hon Hai Precision Industry (2317.TW) and Apple (AAPL) for 2003 to 2025 and of Quanta Computer (2382.TW) and Nvidia (NVDA) for 2019 to 2024, and the daily closing prices of Hon Hai, Apple and the TAIEX (^TWII) from 29 June 2007 to 31 December 2025, all from FinancialModelingPrep. Apple's iPhone unit sales, the analyst's estimate of Apple's share of Foxconn's business, the pay rises of 2010, Foxconn's revenue by product in 2025 and Quanta's customers and shipments follow the sources above.

**How the series is built:** Hon Hai reports in Taiwan dollars for years to 31 December, and its accounts include the companies it controls, such as Sharp from August 2016. Apple reports in US dollars for years that end in late September, Nvidia for years that end in late January, and Quanta in Taiwan dollars for years to 31 December. Operating profit is revenue minus the cost of the goods sold and the running costs; the margins divide it, or the gross profit, by revenue. Taiwanese companies have booked employee bonuses as a cost since 2008, so Foxconn's operating profit before 2008 is not fully comparable with the years after it. Share prices are adjusted for splits, Hon Hai's dividends paid in shares and its capital reduction of 2018, and leave out cash dividends.

**What I did to it:** Foxconn's revenue and operating profit are set to 100 in 2007. Revenue went from 1.70 trillion Taiwan dollars in 2007 to 5.36 trillion in 2020 (3.15 times) and 8.10 trillion in 2025; operating profit from 93.5 billion to 110.8 billion (1.19 times), with a high of 174.9 billion in 2016. With 2008 as the base, revenue grew 2.75 times to 2020 and operating profit 1.57 times. Foxconn's operating margin was 5.5% in 2007, 3.6% in 2008, 2.9% in 2010, 2.4% in 2011, 2.1% in 2020 and 3.2% in 2025; Apple's 18.4% in 2007, 35.3% in 2012, 24.1% in 2020 and 32.0% in 2025. Gross margins were 9.8% and 34.0% in 2007, 6.4% and 43.9% in 2012. The share prices are set to 100 at their closes on 29 June 2007; on 31 December 2020 Hon Hai stood at 79.3, Apple at 3,043 and the TAIEX at 165.8, and on 31 December 2025 at 198.7, 6,235 and 326.0. Hon Hai's adjusted close with cash dividends rose 13.4% from 29 June 2007 to 31 December 2020. Its record close was on 30 October 2025. Nvidia's year to 26 January 2025 is shown as 2024; its operating margin was 15.7% in the year to January 2023, 54.1% a year later and 62.4% in the year to January 2025. Quanta's was 1.8% in 2019 and 4.4% in 2024, and in 2025 its revenue was 2.12 trillion Taiwan dollars, 51% more than in 2024, at a margin of 4.1%. The price chart shows the last close of each week.

**Limits:** Hon Hai doesn't report its revenue by customer, so the share of Apple in its business is an analyst's estimate and the margins are those of the whole group, not of the iPhone. The margins show how the money was split, not why: costs, prices and the mix of products all moved at once. Prices in Taiwan dollars and US dollars are each rebased in their own currency.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jason Dedrick, Kenneth L. Kraemer and Greg Linden (2010), "[Who profits from innovation in global value chains?: a study of the iPod and notebook PCs](https://doi.org/10.1093/icc/dtp032){:target="_blank"}", Industrial and Corporate Change 19(1), on how the value of an Apple product is split between the brand, the parts makers and the assemblers; and Yuqing Xing and Neal Detert (2010), "[How the iPhone Widens the United States Trade Deficit with the People's Republic of China](https://ideas.repec.org/p/ris/adbiwp/0257.html){:target="_blank"}", ADBI Working Paper 257, on how little of an iPhone's cost is assembly in China.

{% include ft-charts-script.html %}
