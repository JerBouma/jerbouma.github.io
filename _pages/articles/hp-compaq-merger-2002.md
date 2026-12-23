---
title: "HP's Compaq Merger: Twice the Sales, a Thinner Margin"
seo_title: "HP and Compaq Merger 2002: Revenue, Margins and Shares"
date: 2030-06-18 15:00:00 +0200
last_modified_at: 2031-02-18
permalink: /articles/hp-compaq-merger-2002
excerpt: "In 2002 Hewlett-Packard bought Compaq after a proxy fight with a founder's son that it won by a few percent of the votes. HP's revenue almost doubled, its gross margin fell from 26% to 23%, and the shares took almost four years to pull ahead of the market for good."
description: "The HP and Compaq merger of 2002: Walter Hewlett's proxy fight, what the deal did to HP's revenue, margins and share price, and Bayer and Monsanto as a later case."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two of the largest computer makers in the world decided to become one. The son of one of HP's founders thought it was a mistake and took the fight to the shareholders."
cover:
  image: /assets/images/articles/hp-compaq-merger-2002/cover.jpg
  alt: "Old Compaq and HP rack servers stacked on a wooden pallet on a blue office carpet, with one beige server on the floor in front and cardboard boxes and filing shelves behind them."
  credit: "Compaq Proliant, HP Proliant decommissioning, photo by Jemimus, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Compaq_Proliant,_HP_Proliant_decomissioning_-_IMG_3602_-_2633433206.jpg"
  position: "50% 45%"
  creator: "Jemimus"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On the evening of 3 September 2001, Labor Day in the United States, Hewlett-Packard said it would buy Compaq Computer. Compaq's shareholders would get 0.6325 of an HP share for each of theirs, about $25 billion at that day's prices, and the two companies together would sell more personal computers than anyone else. Carly Fiorina, HP's chief executive since 1999, would run the combined company. When the market opened the next morning, HP's shares fell by almost a fifth.

Did the deal work? HP got the size it wanted: its sales almost doubled within four years. But the part of each sale left after the direct costs shrank and never came back. It also took a new chief executive and almost four years before the shares pulled ahead of the market for good. For anyone who reads company accounts, the deal shows what can happen when two companies with thin margins merge: more revenue, an even thinner margin and a long wait for the savings. The figures are HP's yearly accounts from 1998 to 2025 and its share price from the last close before the deal to the end of 2007.

## A Founder's Son Took the Board to a Vote

HP and Compaq had the same problem. Personal computers had become a business where Dell, which sold straight to customers and kept almost no stock, set the prices, and everyone else earned little. Compaq had grown into the largest PC maker of the 1990s and had bought Digital Equipment in 1998 to get into large computers and services, but by 2001 its profits were shrinking. HP earned most of its money from printers and ink. Fiorina's case was that together they could cut costs and compete with IBM in selling computers and services to large companies.

Walter Hewlett, the son of co-founder Bill Hewlett and a member of HP's board, did not agree. In November 2001 he said he would vote against the deal, and the Hewlett family, the Packard family and their foundations, which together held close to a fifth of HP's shares, followed him. His argument was simple: HP's shareholders would own a smaller part of the profitable printing business and carry more of the risk of consumer PCs, where margins were thin.[^hewlett] He ran his own proxy campaign against the board, with adverts in newspapers and letters to shareholders, the kind of campaign usually run by an outside investor.

The vote took place on 19 March 2002 and was too close to call for weeks. The count gave the merger about 51% of the votes cast.[^vote] Hewlett went to court in Delaware and claimed that HP had misled investors and pressured Deutsche Bank's fund arm to switch its votes. The judge dismissed the case at the end of April, and the merger was completed on 3 May 2002.

## Twice the Sales, and a Loss to Start

HP's fiscal year ends in October, so its year to October 2002 held six months of Compaq and the year to October 2003 was the first full one. Even with only half a year of Compaq, the new company was much larger:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HPQ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# revenue and net income in billions of dollars per fiscal year to 31 October
revenue = income["Revenue"].loc["1998":"2025"] / 1e9
net_income = income["Net Income"].loc["1998":"2007"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hpc-revenue" src="/assets/data/article-charts.json" label="Revenue and net income of HP per fiscal year to October, 1998 to 2007, and revenue to 2025, in billions of dollars" code=code_revenue mcp="What were the revenue and net income of HP (HPQ) in each fiscal year from 1998 to 2025?" %}

**HP's revenue went from $45 billion in the year to October 2001 to $73 billion two years later, and in between it made a loss.** The loss of 2002 came from the cost of the merger itself: thousands of jobs cut, factories and offices closed, and two product lines of servers, PCs and handhelds folded into one. Most of the extra revenue was simply Compaq's, added to HP's. The test of the deal was what HP would earn on it.

HP went on to sell more than IBM, and in 2015 it split in two: Hewlett Packard Enterprise took the servers, storage and services, and HP Inc. kept the PCs and printers. In its fiscal year to October 2025, HP Inc. had revenue of $55 billion, almost all of it from printers and PCs, the combination Walter Hewlett had warned about.

## The Gross Margin Never Came Back

The gross margin is the share of revenue left after the direct cost of the goods and services sold. A company has to pay for research, sales and administration out of it before there is any profit. A printer maker that sells ink for years after the printer has a high one. A PC maker that buys its processor from Intel and its software from Microsoft has a low one. With Compaq, more of HP's sales came from the second kind of business:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HPQ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2010-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# operating income and gross profit as a share of revenue, fiscal 1998 to 2010
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["1998":"2010"]
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["1998":"2010"]
```
{% endcapture %}
{% include ft-chart.html id="hpc-margin" src="/assets/data/article-charts.json" label="Operating and gross margin of HP per fiscal year to October, 1998 to 2010" code=code_margin mcp="What were the operating margin and gross margin of HP (HPQ) in each fiscal year from 1998 to 2010?" %}

**HP's gross margin held at about 26% in the first full year with Compaq, then fell to 24% in 2004 and never got back.** The data shows the timing, not the cause: the margin had already dropped in 2001, before the deal, and the second drop came two years after it, while prices of PCs kept falling.

The operating margin, the share of revenue left after the running costs as well, did recover. In February 2005 the board removed Fiorina, as the merger had not lifted profits and Dell had taken the lead in PCs.[^fiorina] Her successor, Mark Hurd, cut 14,500 jobs that summer, about a tenth of the staff.[^cuts] By 2007 HP's operating margin was back at 8%, about where it had been in 2000.

That is the pattern of a merger in a low-margin business. The savings in running costs did come, late and only after a second round of cuts. Nothing could change how little a PC earns compared with an ink cartridge.

## The Shares Took Almost Four Years

Investors had made up their minds on the first day, and HP's shares fell 18% the morning after the announcement. The further fall had more to do with the market than with the deal: a week later came the attacks of 11 September, and the bear market after the dot-com bubble ran until October 2002:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HPQ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-08-31", end_date="2007-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["HPQ", "Benchmark"]].dropna()

# both = 100 at the close of 31 August 2001, the last trading day before the deal
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="hpc-price" src="/assets/data/article-charts.json" label="Share price of HP against the S&P 500, 31 August 2001 to 31 December 2007" code=code_price mcp="What were the closing prices of HP (HPQ) and the S&P 500 (^GSPC) on 31 August 2001, 4 September 2001, 9 October 2002, 9 February 2005 and 31 December 2007, from Yahoo Finance?" %}

**By October 2002 HP's shares had lost more than half their value, and only in the summer of 2005 did they catch up with the market for good.** On the day Fiorina left they rose about 7%. By the end of 2007 they were worth more than twice as much as before the deal, against about 30% more for the S&P 500.

That the shares waited for the margins to recover is my reading of the timing. The data shows that the shares rose once the margins recovered, but not how much of the rise came from the merger, the cost cuts under Hurd, the growth of printing and services, or the buybacks HP paid for in those years.

## Then and Now: Bayer Bought Monsanto

In September 2016 Bayer, the German maker of medicines and crop chemicals, agreed to buy Monsanto, the American seed company, and the deal was completed in June 2018.[^monsanto] With Monsanto came Roundup, a weedkiller that, according to tens of thousands of people in the US, had given them cancer, and two months later a jury in San Francisco awarded the first of them hundreds of millions of dollars. In April 2019 most of Bayer's shareholders voted against approving the management's actions of the year before, the first time a chief executive of a company in the DAX, Germany's main share index, had lost such a vote.[^agm] In June 2020 Bayer agreed to pay up to $10.9 billion to settle most of the claims:[^roundup]

{% capture code_bayer %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAYN.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-09-13", end_date="2020-12-30", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BAYN.DE", "Benchmark"]].dropna()

# both = 100 at the close of 13 September 2016, the day before the agreement
rebased = close / close.iloc[0] * 100

# net income in billions of euros, 2015 to 2020
statements = Toolkit(["BAYN.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2020-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
net_income = statements.get_income_statement().T.astype(float)["Net Income"].loc["2015":"2020"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hpc-bayer" src="/assets/data/article-charts.json" label="Share price of Bayer against the DAX from 13 September 2016 to 30 December 2020, and its net income per year, 2015 to 2020" code=code_bayer mcp="What were the closing prices of Bayer (BAYN.DE) and the DAX (^GDAXI) on 13 September 2016 and 30 December 2020, and the net income of Bayer in each year from 2015 to 2020?" %}

**By the end of 2020 Bayer's shares were worth about half as much as the day before the deal, while the DAX was up about a third.** In 2020 the company lost €10.5 billion.

Both boards bought a large company to be stronger together, and both met shareholders who voted against them. HP could not change what a PC earns, and Bayer had not priced in the claims against Roundup. For a company that makes a large purchase, a professional would watch the margin of the combined business against that of the buyer alone, the cost of the savings that were promised, what was paid above the book value of the target, and whether the shareholders who must approve it agree.

[^hewlett]: [Computerworld, report on Walter Hewlett's campaign against the merger, 17 January 2002](https://www.computerworld.com/article/1406849/hewlett-urges-no-vote-on-merger.html){:target="_blank"}
[^vote]: [CBS News (AP), "Compaq Acquisition Approved", 30 April 2002](https://www.cbsnews.com/news/compaq-acquisition-approved){:target="_blank"}
[^fiorina]: [NPR, report on the board's removal of Carly Fiorina, 9 February 2005](https://www.npr.org/2005/02/09/4492784/hewlett-packard-board-ousts-ceo-fiorina){:target="_blank"}
[^cuts]: [NBC News (AP), "Hewlett-Packard to cut 14,500 jobs", 19 July 2005](https://www.nbcnews.com/id/wbna8625485){:target="_blank"}
[^monsanto]: [Bayer, "Bayer closes Monsanto acquisition", press release, 7 June 2018](https://www.bayer.com/media/en-us/bayer-closes-monsanto-acquisition/){:target="_blank"}
[^agm]: [Fortune, "Bayer CEO's 9 Month Window to Beat Shareholder Rebuke of Monsanto Deal", 30 April 2019](https://fortune.com/2019/04/30/bayer-werner-baumann-shareholder-meeting/){:target="_blank"}
[^roundup]: [Bayer, "Bayer announces agreements to resolve major legacy Monsanto litigation", press release, 24 June 2020](https://www.bayer.com/media/en-us/bayer-announces-agreements-to-resolve-major-legacy-monsanto-litigation/){:target="_blank"}

### Data and method

**Source:** the yearly accounts of HP (ticker HPQ) for its fiscal years to October 1998 to 2025 and of Bayer (BAYN.DE) for 2015 to 2020 are from FinancialModelingPrep. Daily closing prices of HP and the S&P 500 (^GSPC) from 31 August 2001 to 31 December 2007, and of Bayer and the DAX (^GDAXI) from 13 September 2016 to 30 December 2020, are from Yahoo Finance. The terms of the deal, the vote and the later events follow the reports and press releases in the sources.

**How the series is built:** HP's fiscal year ends on 31 October and is labelled by the year it ends in; Bayer's year ends on 31 December. Gross margin is gross profit divided by revenue, and operating margin is operating income, before interest and tax, divided by revenue. Up to 2013 the figures are those of the whole of Hewlett-Packard; from 2014 they are those of HP Inc., as restated after the split of 1 November 2015.

**What I did to it:** the share prices are set to 100 at the close of 31 August 2001 (HP and the S&P 500) and 13 September 2016 (Bayer and the DAX). HP's revenue was $45.23 billion in the year to October 2001, $56.59 billion in 2002, $73.06 billion in 2003 and $55.30 billion (HP Inc.) in 2025; its net income $0.41 billion in 2001 and -$0.90 billion in 2002. Its gross margin was 28.8% in 2000, 26.5% in 2001, 26.3% in 2003, 23.9% in 2004 and 23.4% in 2005, and its operating margin 8.2% in 2000, -1.8% in 2002 and 8.4% in 2007. HP's shares closed 4 September 2001 at 81.9, 9 October 2002 at 48.1 and the end of 2007 at 217.5, against 99.9, 68.5 and 129.5 for the S&P 500. Bayer's shares ended 2020 at 52.4 against 132.1 for the DAX, and its net income was -€10.49 billion in 2020.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation, and its balance sheet for HP shows no goodwill before 2005, although HP booked a large amount for Compaq in 2002, so goodwill is left out here. HP's prices are adjusted for the spin-off of Hewlett Packard Enterprise and do not show the prices traded at the time. The price lines are without dividends, while the DAX includes them. Old Compaq and Dell shares are not in the data, so HP is set against the market and not against its rivals.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Sara B. Moeller, Frederik P. Schlingemann and René M. Stulz (2005), "Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the Recent Merger Wave", *Journal of Finance* 60(2), 757-782, on the losses of buyers' shareholders in the large deals around 2000; Gregory Andrade, Mark Mitchell and Erik Stafford (2001), "New Evidence and Perspectives on Mergers", *Journal of Economic Perspectives* 15(2), 103-120, on what shareholders of buyers earn from large mergers; and Peter Burrows (2003), *Backfire: Carly Fiorina's High-Stakes Battle for the Soul of Hewlett-Packard*, Wiley.

{% include ft-charts-script.html %}
