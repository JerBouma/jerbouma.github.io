---
title: "Starbucks' 2008 Reset: Fewer New Stores, Five Times the Cash"
seo_title: "Starbucks' 2008 Turnaround: Store Closures, Profits and Shares"
date: 2030-11-12 15:00:00 +0100
last_modified_at: 2031-09-02
permalink: /articles/starbucks-reset-2008
excerpt: "Howard Schultz came back to Starbucks in January 2008, closed hundreds of stores and halved the spending on new ones. It made its first quarterly loss as a listed company, and by fiscal 2010 its free cash flow was about five times that of 2007."
description: "How Starbucks turned around in 2008: Schultz's return, 600 store closures, its first quarterly loss and capital spending halved, with the margin back above 13%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For fifteen years Starbucks grew by opening more coffee shops, and the shares rose with every new one. In 2007 the customers stopped keeping up, and the man who had built the company came back to slow it down."
cover:
  image: /assets/images/articles/starbucks-reset-2008/cover.jpg
  alt: "A small white cup of espresso with a layer of light brown crema, on a white saucer against a plain grey background."
  credit: "A cup of espresso, Berthold Werner, 2010, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Espresso_BW_1.jpg"
  position: "50% 50%"
  creator: "Berthold Werner"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of 26 February 2008 Starbucks locked the doors of its company-run stores across America for three and a half hours. Inside, the baristas were being taught again how to pour an espresso and steam the milk. Howard Schultz, who had built the company and had come back as its chief executive seven weeks earlier, wanted them to "teach, educate and share our love for coffee".[^training] The company had been opening several stores a day. For the people who followed the shares, the training evening was also an admission that the stores it already had were not good enough.

What does it cost a chain to stop growing by opening stores, and what does it get back? Starbucks closed hundreds of shops, made its first quarterly loss as a listed company and cut the money it spent on new stores by more than half. By fiscal 2010 its operating margin was higher than before the trouble, and the cash it kept after investing was about five times as large as in 2007. For anyone reading the accounts of a chain, the story shows how new openings can hide what happens in the old stores. The figures are Starbucks' yearly and quarterly accounts for fiscal 2003 to 2012 and its share price against the S&P 500 from the start of 2006.

## Stores Opened Faster Than Customers Came

Starbucks listed on the stock market in 1992 with fewer than 200 coffee shops. By the autumn of 2007 there were more than 15,000, and in its fiscal 2007 alone it opened more than 1,300 stores of its own, next to the ones run by licensees in airports, supermarkets and abroad.[^tenk] Each new store added its sales to revenue, which rose by about a fifth that year. What that total hid was that fewer people were coming into the stores that were already open.

Schultz, then the chairman, had warned about it a year earlier. In a memo that leaked to the press, he wrote that the push for growth had led "to the watering down of the Starbucks experience", and that automatic espresso machines, bagged coffee and look-alike stores had taken away "much of the romance and theatre" of the old coffee bars.[^memo] Then the American housing market turned, and fewer people were willing to pay four dollars for a latte.

Investors noticed before the accounts did:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SBUX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["SBUX", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of Friday 4 January 2008, before Schultz came back
rebased = close / close.loc["2008-01-04"] * 100
to_2010 = rebased.loc[:"2010-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="sbx-price" src="/assets/data/article-charts.json" label="Share price of Starbucks against the S&P 500 with 4 January 2008 set to 100, 2006 to 2010 and 2006 to 2025" code=code_price mcp="What were the closing prices of Starbucks (SBUX) and the S&P 500 (^GSPC) on 5 May 2006, 31 December 2007, 4 January 2008, 20 November 2008, 31 December 2010 and 31 December 2025, from Yahoo Finance?" %}

**From its record in May 2006 to the end of 2007, Starbucks' share price fell by about half, while the S&P 500 rose by about a tenth.** The business was still growing, and net income for fiscal 2007 was higher than the year before. What fell was the belief that the growth could go on at the same pace. The share price had assumed that it would, so it had a long way to fall.

## Schultz Came Back and Closed Stores

On 7 January 2008 Starbucks said that Schultz would take over again as chief executive from Jim Donald, who had run the company since 2005.[^schultz] The shares rose by about 8% the next day. Schultz slowed the openings in America and closed the stores for that evening of training.

The bigger step came that summer. On 1 July 2008 Starbucks said it would close about 600 of its weakest American stores and set aside more than $300 million for the leases, write-offs and severance.[^closures] The costs were booked from the quarter that had just ended:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SBUX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2011-06-30", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income in millions of dollars, labelled by the calendar quarter in which each quarter
# ends: 2008Q2 is the quarter to 29 June 2008, Starbucks' third fiscal quarter of 2008
net_income = income["Net Income"].loc["2006Q4":"2010Q4"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="sbx-quarters" src="/assets/data/article-charts.json" label="Quarterly net income of Starbucks, quarters ending December 2006 to December 2010" code=code_quarters mcp="What was the quarterly net income of Starbucks (SBUX) for each quarter from the end of 2006 to the end of 2010, from FinancialModelingPrep?" %}

**In the quarter to June 2008 Starbucks lost $6.7 million, its first quarterly loss since it listed in 1992.**[^loss] Without the closures it would still have made a profit, but a smaller one than a year earlier. Then the financial crisis hit, and in the autumn of 2008 the shares were more than four fifths below their 2006 record. Revenue fell in fiscal 2009 for the first time in the company's history as a listed company, so Schultz had to cut costs in a recession on top of the closures.

## Spending on New Stores Was Cut by More Than Half

The change that saved the most cash was one that customers hardly saw: Starbucks built far fewer new stores. Capital expenditure is the money a company spends on buildings, fittings and machines, and for a coffee chain most of it goes into new shops. Cash from operations is the money the stores bring in once the coffee, staff and rent are paid. What is left after both is the free cash flow, the cash a company can use to pay off debt, pay dividends or buy back shares:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SBUX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T.astype(float)
cash_flow.index = cash_flow.index.astype(str)

# fiscal years 2003 to 2012, billions of dollars
cash_from_operations = cash_flow["Cash Flow from Operations"].loc["2003":"2012"] / 1e9
capital_expenditure = -cash_flow["Capital Expenditure"].loc["2003":"2012"] / 1e9
free_cash_flow = cash_from_operations - capital_expenditure
```
{% endcapture %}
{% include ft-chart.html id="sbx-cash" src="/assets/data/article-charts.json" label="Cash from operations and capital expenditure of Starbucks, fiscal years 2003 to 2012" code=code_cash mcp="What were the cash flow from operations, the capital expenditure and the free cash flow of Starbucks (SBUX) for each fiscal year from 2003 to 2012, from FinancialModelingPrep?" %}

**Starbucks' capital expenditure fell from about $1.1 billion in fiscal 2007 to under half a billion in fiscal 2009, and by fiscal 2010 its free cash flow was about five times what it had been in 2007.** The cash from the stores hardly dipped, even in the recession, because the shops that were left were the better ones. In 2007 about four fifths of that cash had gone straight back into stores and equipment. Three years later most of it was left over.

McDonald's had done the same thing five years earlier, when [it stopped building so many restaurants in 2003](/articles/mcdonalds-turnaround-2003) and put the money into the ones it had. In both cases total revenue had kept rising during the bad years, because every new outlet added sales. The trouble only showed in the sales of the existing ones.

## The Margin Came Back Higher Than Before

The operating margin is what is left of each dollar of sales after the cost of the coffee, the staff, the rent and the head office. For a chain, it is one of the best signs of whether the stores it already has are earning their keep:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SBUX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# operating income as a share of revenue, fiscal years 2003 to 2012 and 2003 to 2025
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["2003":"2025"]
to_2012 = operating_margin.loc["2003":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="sbx-margin" src="/assets/data/article-charts.json" label="Operating margin of Starbucks, fiscal years 2003 to 2012 and 2003 to 2025" code=code_margin mcp="What was the operating margin of Starbucks (SBUX) for each fiscal year from 2003 to 2025, from FinancialModelingPrep?" %}

**Starbucks' operating margin fell from about 11% in fiscal 2007 to under 5% in fiscal 2008, and by fiscal 2010 it was above 13%, higher than in any year before the trouble.** Part of that came from the closures, which removed the stores that lost money, and part from cuts at the head office and changes in the way the stores were run. The recovery in the margin came before the recovery in sales: revenue only passed its 2008 level again in fiscal 2010.

The shares followed. By the end of 2010 they were about three quarters above their level before Schultz came back, while the S&P 500 was still about a tenth below its own.

Starbucks grew for a long time after that. In fiscal 2025, the year to September 2025, its revenue was about $37 billion, more than three times that of 2008. Its operating margin, though, was about 8%, half that of the year before. In that year Starbucks again announced store closures, together with about 900 job cuts, this time under Brian Niccol, who had become chief executive in 2024.[^niccol] Even so, at the end of 2025 the shares were about nine times their level of early January 2008, against almost five times for the S&P 500.

## Then and Now: Under Armour's Founder Came Back

On 13 March 2024 Under Armour, the sportswear company from Baltimore, said that Kevin Plank, who had founded it in 1996 and run it until the start of 2020, would take over again as chief executive from Stephanie Linnartz.[^plank] Like Starbucks, it had chased growth, in its case by selling more and more of its clothes at a discount, and the brand had lost its pull. Plank set out to sell fewer of its clothes at a discount and to cut costs, and in the year to March 2025 its revenue fell by almost a tenth.

Under Armour against the S&P 500 from the last close before the news:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UAA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["UAA", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 13 March 2024, the last before the news of Plank's return
rebased = close.loc["2024-03-13":"2025-12-31"] / close.loc["2024-03-13"] * 100

statements = Toolkit(["UAA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars; the data labels the year to March 2024 as 2023 and the
# year to March 2025 as 2024
revenue = income["Revenue"].loc["2023":"2024"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="sbx-then-now" src="/assets/data/article-charts.json" label="Share price of Under Armour against the S&P 500 with 13 March 2024 set to 100, to 31 December 2025" code=code_then_now mcp="What were the closing prices of Under Armour (UAA) and the S&P 500 (^GSPC) on 13 March 2024, 14 March 2024, 7 November 2024, 20 November 2025 and 31 December 2025, from Yahoo Finance?" %}

**By the end of 2025 Under Armour's shares were about 40% below where they had been before Plank's return was announced, while the S&P 500 had risen by about a third.** The shares fell by about a tenth the day after the news. They rose well above their old level in the autumn of 2024 and then fell back as sales kept shrinking. Starbucks' recovery took about two years to show; at the end of 2025 Plank had been back for less than two.

Both men started by giving up sales to protect the brand. That shows up in the accounts quickly, in lower revenue and in the costs of closing stores or clearing stock. Whether it works shows up later. The figures I would watch are the sales of the existing stores or of full-price goods, capital expenditure against cash from operations, and the margin once the one-off costs have gone.

[^training]: [ABC News, "Starbucks Shut Down 3.5 Hours for Training", 26 February 2008](https://abcnews.com/WN/story?id=4350603){:target="_blank"}
[^tenk]: [Starbucks Corporation, annual report on Form 10-K for the fiscal year ended 30 September 2007](https://www.sec.gov/Archives/edgar/data/829224/000095013407024667/v33834e10vk.htm){:target="_blank"}
[^memo]: [CNBC (Reuters), "Starbucks chairman says chain has lost its romance", 24 February 2007](https://www.cnbc.com/2007/02/24/starbucks-chairman-says-chain-has-lost-its-romance.html){:target="_blank"}
[^schultz]: [Starbucks Corporation, Form 8-K on the return of Howard Schultz, 7 January 2008](https://www.sec.gov/Archives/edgar/data/0000829224/000089102008000009/v36971e8vk.htm){:target="_blank"}
[^closures]: [Starbucks, "Starbucks Increases Number of U.S. Company-Operated Store Closures as Part of Transformation Strategy", 1 July 2008](https://www.sec.gov/Archives/edgar/data/0000829224/000095013408012236/v41893exv99w1.htm){:target="_blank"}
[^loss]: [NBC News (AP), "Starbucks posts its first quarterly loss", 30 July 2008](https://www.nbcnews.com/news/amp/wbna25936619){:target="_blank"}
[^niccol]: [NBC News, "Starbucks to cut 900 jobs, close some underperforming stores", 25 September 2025](https://www.nbcnews.com/business/consumer/starbucks-layoffs-store-closures-rcna233647){:target="_blank"}
[^plank]: [Under Armour, "Under Armour Announces Leadership Transition", 13 March 2024 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1336917/000119312524066880/d790474dex991.htm){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Starbucks (ticker SBUX) for fiscal 2003 to 2025 and its quarterly accounts for the quarters ending December 2006 to December 2010 are from FinancialModelingPrep. Daily closing prices of Starbucks from 3 January 2006, Under Armour's class A shares (UAA) from 2 January 2024 and the S&P 500 (^GSPC), all to 31 December 2025, are from Yahoo Finance. Store numbers, the closures and their costs follow Starbucks' filings above, and Under Armour's revenue its yearly accounts from the same provider.

**How the series is built:** Starbucks' fiscal year ends on the Sunday closest to 30 September, and the data labels each year by the calendar year in which it ends, so fiscal 2008 is the year to 28 September 2008. The quarterly data labels each quarter by the calendar quarter in which it ends, and the chart names it by that month; the quarter to June 2008 is Starbucks' third fiscal quarter of 2008. Operating margin is operating income divided by revenue, and free cash flow is cash from operations minus capital expenditure. Under Armour's fiscal year ends on 31 March.

**What I did to it:** prices are set to 100 on 4 January 2008 for Starbucks, the Friday before Schultz came back, and on 13 March 2024 for Under Armour, the last close before the news of Plank's return. They are adjusted for splits and not for dividends. The longer price chart shows the last close of each week; the numbers in the text come from daily closes. Starbucks' record close was $19.82 (split-adjusted) on 5 May 2006 and its low $3.59 on 20 November 2008, 81.9% lower. From the record to 31 December 2007 the shares fell 48.3% while the S&P 500 rose 10.8%. Against 4 January 2008, Starbucks closed at 177 and the S&P 500 at 89 on 31 December 2010, and at 930 and 485 on 31 December 2025, when Starbucks closed at $84.21. Capital expenditure was $1.08 billion in fiscal 2007, $0.98 billion in 2008, $0.45 billion in 2009 and $0.44 billion in 2010; free cash flow $0.25 billion in 2007 and $1.26 billion in 2010. The operating margin was 11.2% in fiscal 2007, 4.9% in 2008, 5.7% in 2009, 13.3% in 2010, 15.0% in 2024 and 7.9% in 2025, when revenue was $37.18 billion. Under Armour closed at $8.10 on 13 March 2024 and $4.97 on 31 December 2025 (61 against 132 for the S&P 500), with a high of 137 on 7 November 2024; its revenue fell from $5.69 billion in the year to March 2024 to $5.17 billion in the year to March 2025, 9.3% less.

**Limits:** the accounts don't split sales between existing and new stores, so the fall in customers before 2008 comes from the company and the press, not from the data, and the data has no store counts. Net income in the quarters to June and September 2008 and to March 2009 carries the costs of the closures and job cuts. Fiscal 2013 shows an operating loss because of a charge of about $2.8 billion after an arbitration ruling in favour of Kraft, and fiscal 2020 the pandemic. The S&P 500 is a price index, so neither line includes dividends.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Howard Schultz with Joanne Gordon (2011), [*Onward: How Starbucks Fought for Its Life without Losing Its Soul*](https://search.worldcat.org/search?q=Onward+How+Starbucks+Fought+for+Its+Life+without+Losing+Its+Soul){:target="_blank"}, Rodale, on the return and the closures told by Schultz himself; and Michael Jensen (1986), "[Agency Costs of Free Cash Flow, Corporate Finance, and Takeovers](https://www.jstor.org/stable/1818789){:target="_blank"}", American Economic Review, on why managers tend to spend free cash flow on growth instead of paying it out.

{% include ft-charts-script.html %}
