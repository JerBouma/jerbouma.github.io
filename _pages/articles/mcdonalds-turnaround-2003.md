---
title: "McDonald's 2003 Turnaround: It Built Fewer Restaurants"
seo_title: "McDonald's 2003 Turnaround: The First Loss and the Plan to Win"
date: 2028-02-08 15:00:00 +0100
last_modified_at: 2028-02-08
permalink: /articles/mcdonalds-turnaround-2003
excerpt: "In January 2003 McDonald's reported the first quarterly loss in its history. Its new chief executive cut capital spending by a third and built far fewer restaurants, and from the low that March the shares rose almost fivefold by the end of 2007."
description: "McDonald's 2003 turnaround: the first quarterly loss, the Plan to Win, capital spending cut by a third and a share price up almost fivefold by 2007."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For thirty years McDonald's grew by opening more restaurants. By the end of 2002 the restaurants it already had were losing customers, and the company had to decide what it was for."
cover:
  image: /assets/images/articles/mcdonalds-turnaround-2003/cover.jpg
  alt: "A cheeseburger with a sesame seed bun, a slice of melted cheese and lettuce, on a white background."
  credit: "Cheeseburger, photo by Renee Comet, 1994, public domain (National Cancer Institute, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cheeseburger.jpg"
  position: "50% 50%"
  creator: "Renee Comet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 23 January 2003 McDonald's told its shareholders that it had lost $344 million in the last three months of 2002. In the almost forty years since it had listed its shares, it had never lost money in a quarter.[^loss] The loss came from closing hundreds of restaurants, pulling out of three countries and writing off a computer system it had spent years building. Its chief executive, Jack Greenberg, had already announced his retirement, and the man who replaced him on New Year's Day was a 59-year-old who had left the board only months before.

How does a company that has always grown by getting bigger learn to grow by getting better? McDonald's did it by building far fewer restaurants and spending the money on the ones it had, and the cash that freed up went back to shareholders. Within a year the shares had doubled from their low, and by the end of 2007 they were worth almost five times as much. The figures are McDonald's share prices and annual and quarterly accounts from 1985 to 2025, against the S&P 500.

## Growth Came From New Restaurants

Through the 1990s McDonald's opened restaurants faster than any other chain, many of them outside the United States, and even in 2002 it added more than a thousand, net of the ones it closed.[^plan] Each new restaurant added sales, so total revenue kept rising while the restaurants that already existed were struggling. Customers complained about slow service, cold food and dirty restaurants. Sales in restaurants that had been open for more than a year, the measure the industry watches most closely, fell in 2002.[^tenk]

Investors saw it before the accounts did. The shares had peaked in November 1999, and they kept falling after the rest of the market had stopped. In December 2002 Greenberg announced he would retire at the end of the year, and the board brought back Jim Cantalupo, who had joined McDonald's as a controller in 1974 and built up its business outside the United States.

The share price from the end of 1999 to the end of 2007, with Greenberg's retirement, the new plan and Cantalupo's death marked:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of McDonald's and the S&P 500, fetched two years at a time
parts = []
for start, end in [("1998-01-01", "1999-12-31"), ("2000-01-01", "2001-12-31"), ("2002-01-01", "2003-12-31"), ("2004-01-01", "2005-12-31"), ("2006-01-01", "2007-12-31")]:
    toolkit = Toolkit(["MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 31 December 1999 set to 100
price = close.loc["1999-12-31":"2007-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mcd-price" src="/assets/data/article-charts.json" label="Daily closing price of McDonald's and the S&P 500 with 31 December 1999 set to 100, to 31 December 2007" code=code_price mcp="What were the closing prices of McDonald's (MCD) and the S&P 500 (^GSPC) on 31 December 1999, 5 December 2002, 12 March 2003, 7 April 2003, 19 April 2004 and 31 December 2007?" %}

**By March 2003 McDonald's shares had lost about three quarters of their value since the peak.** Part of that was the market: the dot-com crash took the S&P 500 down by about 40% over the same years. McDonald's had very little to do with the internet, though, and its shares fell much further than the index.

## The First Loss Cleared the Ground

Cantalupo's first results were the bad news, all at once. The company would close 719 restaurants, mostly in the United States and Japan, stop operating in three Latin American countries and write off a technology project. Together those charges came to $810 million before tax, which turned a normal quarter into the loss.[^results]

Net income quarter by quarter from 2001 to 2005, with the loss marked:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-01-01", end_date="2005-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# net income per quarter in billions of dollars
net_income = income.loc["2001Q1":"2005Q4", "Net Income"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mcd-quarters" src="/assets/data/article-charts.json" label="Quarterly net income of McDonald's in billions of dollars, 2001 to 2005" code=code_quarters mcp="What was the net income of McDonald's (MCD) in each quarter from 2001 to 2005?" %}

Taking all the charges in one quarter put the bad news behind the company in one go. The shares still fell a few percent on the day and kept sliding for another seven weeks, to their low in March 2003, a week before the war in Iraq began, when the whole market was close to its lows. **Within two years McDonald's earned more in a quarter than it ever had before.**

## The Money Went to the Restaurants It Had

In April 2003 Cantalupo explained the new plan to investors in New York. "Growth comes from being better, not just expanding to have more restaurants," he said, and he set out what that meant in money: capital spending in 2003 would be about $800 million lower than in 2002, and the company would open about a third as many restaurants, net of closings, as the year before.[^plan] The cash freed up would pay down debt and go back to shareholders. Later that year the company gave the strategy a name, the Plan to Win.[^letter]

The rest of the plan was about the restaurant itself: faster service, cleaner kitchens and a menu with salads for people who had stopped coming. Next to that, in September 2003 the company replaced its advertising around the world with one campaign, "i'm lovin' it". By the end of that year sales in the American restaurants that had been open for more than a year had risen more than in any year since 1987.[^tenk]

What McDonald's spent on new and rebuilt restaurants, the cash that was left over, and what it paid out, from 1995 to 2010:

{% capture code_cash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2010-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash = toolkit.get_cash_flow_statement().T
cash.index = cash.index.astype(str)

# billions of dollars per year, spending and payouts as positive numbers
flows = pd.DataFrame({
    "Capital spending": -cash["Capital Expenditure"] / 1e9,
    "Free cash flow": cash["Free Cash Flow"] / 1e9,
    "Payouts": -(cash["Dividends Paid"] + cash["Common Stock Purchased"]) / 1e9,
}).loc["1995":"2010"]
```
{% endcapture %}
{% include ft-chart.html id="mcd-cash" src="/assets/data/article-charts.json" label="Capital expenditure, free cash flow and dividends and buybacks of McDonald's in billions of dollars, 1995 to 2010" code=code_cash mcp="What were the capital expenditure, free cash flow, dividends paid and common stock purchased of McDonald's (MCD) in each year from 1995 to 2010?" %}

**Free cash flow went from about $0.3 billion in 2002 to $1.6 billion in 2003.** Through the late 1990s McDonald's had spent almost every dollar its restaurants earned on building new ones, and paid for its buybacks by borrowing. Once the building slowed, the same restaurants threw off far more cash than the company needed, and the dividend went up by two thirds in the first year alone.

## The Plan Outlived Two Chief Executives

The turnaround was barely a year old when Cantalupo died of a heart attack at the company's franchisee convention in Orlando, in April 2004. The board named Charlie Bell, his second in command, chief executive the same day.[^death] Seven months later Bell stepped down to fight cancer, and Jim Skinner took over. Losing two chief executives in a year could easily have stopped the turnaround. The shares hardly moved, though: by then the whole company knew what the plan was, and Skinner kept to it.

He also took it further. McDonald's sold the businesses that had nothing to do with hamburgers: it took the burrito chain Chipotle to the stock market in 2006 and later that year swapped the rest of its stake for McDonald's shares held by its own shareholders, and it sold Boston Market in 2007. In Latin America it sold all its restaurants to a franchisee. More and more, McDonald's owned the land and the buildings and collected rent and royalties from the people who ran the kitchens.

What that did to the business, from 1985 to 2025, with the plan marked:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MCD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# operating income as a share of revenue, and revenue in billions of dollars
margin = income["Operating Income"] / income["Revenue"]
revenue = income["Revenue"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mcd-margin" src="/assets/data/article-charts.json" label="Operating margin and revenue of McDonald's, 1985 to 2025" code=code_margin mcp="What were the revenue, operating income and operating margin of McDonald's (MCD) in each year from 1985 to 2025?" %}

**McDonald's kept 14 cents of every dollar of revenue as operating profit in 2002, and 46 cents in 2025.** Much of that came from franchising. Each restaurant sold to a franchisee took its sales out of revenue and left the rent and royalties, which cost McDonald's very little to collect. In 2025 its revenue was $26.9 billion, less than in 2013, and its net income $8.6 billion.

## Then and Now: Starbucks Closed Six Hundred Stores

Five years later a different chain went through the same thing. Starbucks had opened stores at a pace that matched McDonald's in the 1990s, sometimes several in one street, and by late 2007 fewer customers were coming into its American stores. On 7 January 2008 Howard Schultz, who had built the company and stepped back as chief executive eight years before, took the job again.[^schultz] That summer Starbucks said it would close about 600 stores in the United States.[^closures] Within two years it had cut its capital spending by more than half.

Starbucks against the S&P 500 from the summer of 2007, set to 100 at the last close before Schultz came back, with his return and the closures marked:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Starbucks and the S&P 500, fetched two years at a time
parts = []
for start, end in [("2007-01-01", "2008-12-31"), ("2009-01-01", "2010-12-31"), ("2011-01-01", "2012-12-31")]:
    toolkit = Toolkit(["SBUX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# July 2007 to December 2012, with 4 January 2008 set to 100
price = close.loc["2007-07-02":"2012-12-31"]
price = price / price.loc["2008-01-04"] * 100
```
{% endcapture %}
{% include ft-chart.html id="mcd-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Starbucks and the S&P 500 with 4 January 2008 set to 100, July 2007 to December 2012" code=code_then_now mcp="What were the closing prices of Starbucks (SBUX) and the S&P 500 (^GSPC) on 2 July 2007, 4 January 2008, 1 July 2008, 20 November 2008 and 31 December 2012?" %}

**By the end of 2012 Starbucks' shares were worth about three times as much as before Schultz came back, while the S&P 500 was where it had started.** The first year was worse than for McDonald's, because the financial crisis hit at the same time and the shares lost about 60% by November 2008. After that the pattern is the same one: fewer new stores, more cash and, by 2012, a higher operating margin than before the trouble.

Both companies had confused opening new outlets with growth. From the outside the two look much alike for years, because total revenue keeps rising either way. The difference shows up in the sales of the existing outlets and in how much of the cash from operations goes into building new ones, and when those two move the wrong way at the same time, I would look at the expansion first.

[^loss]: [The Irish Times, "McDonald's posts first-ever quarterly loss", 24 January 2003](https://www.irishtimes.com/news/mcdonald-s-posts-first-ever-quarterly-loss-1.458033){:target="_blank"}
[^tenk]: [McDonald's Corporation, annual report on Form 10-K for 2003](https://www.sec.gov/Archives/edgar/data/0000063908/000119312504035282/d10k.htm){:target="_blank"}
[^results]: [McDonald's, "McDonald's Reports Global Results For 2002", 23 January 2003](https://mcdonalds.mediaroom.com/2003-01-23-McDonalds-Reports-Global-Results-For-2002){:target="_blank"}
[^plan]: [McDonald's, "McDonald's Announces Plans to Revitalize Its Worldwide Business and Sets New Financial Targets", 7 April 2003](https://mcdonalds.mediaroom.com/2003-04-07-McDonalds-Announces-Plans-to-Revitalize-Its-Worldwide-Business-and-Sets-New-Financial-Targets){:target="_blank"}
[^letter]: [McDonald's, letter to shareholders of 29 October 2003 (SEC filing)](https://www.sec.gov/Archives/edgar/data/63908/000104746903035700/a2121466zex-99.htm){:target="_blank"}
[^death]: [NBC News (AP), "McDonald's CEO dies of heart attack", 19 April 2004](https://www.nbcnews.com/news/amp/wbna4778305){:target="_blank"}
[^schultz]: [Starbucks Corporation, Form 8-K on the return of Howard Schultz, 7 January 2008](https://www.sec.gov/Archives/edgar/data/0000829224/000089102008000009/v36971e8vk.htm){:target="_blank"}
[^closures]: [Starbucks, press release on closing about 600 company-operated stores in the US, 1 July 2008](https://www.sec.gov/Archives/edgar/data/0000829224/000095013408012236/v41893exv99w1.htm){:target="_blank"}

### Data and method

**Source:** the share prices and annual and quarterly accounts of McDonald's (ticker MCD) and Starbucks (SBUX) are from FinancialModelingPrep, the S&P 500 from S&P Dow Jones Indices through the same provider. The charges, closings and spending plans follow McDonald's press releases of January and April 2003, and the sales of existing restaurants its annual report for 2003.

**How the series is built:** prices are adjusted for share splits and leave out dividends. Revenue is the sales of the restaurants McDonald's runs itself plus the rent, royalties and fees from franchisees. Free cash flow is cash from operations minus capital expenditure. Starbucks' fiscal year ends around 30 September.

**What I did to it:** prices are set to 100 at the start of each chart, for Starbucks at the last close before Schultz came back. The low of McDonald's was on 12 March 2003 at $12.38, 74.4% below the close of 12 November 1999, while the S&P 500 fell 42.4% between the same days. From that low to 31 December 2007 the shares rose 4.76 times. Free cash flow was $0.34 billion in 2002 and $1.59 billion in 2003; capital expenditure $2.55 billion and $1.68 billion; dividends paid $0.30 billion and $0.50 billion. The operating margin was 13.7% in 2002 and 46.1% in 2025. Starbucks closed 4 January 2008 to 31 December 2012 at 296 against 101 for the S&P 500, with a low of 39.6 on 20 November 2008.

**Limits:** the accounts don't separate sales of existing restaurants from those of new ones, so the comparable sales come from the annual report and not from the data. Operating income in 2002 and 2007 carries large charges for closings and the sale of the Latin American restaurants, and net income in 2006 the gain on Chipotle. The S&P 500 is a price index, so neither line includes dividends.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Michael Porter, "[What Is Strategy?](https://hbr.org/1996/11/what-is-strategy){:target="_blank"}", Harvard Business Review (1996), on the difference between running the same business better and choosing a different one. Michael Jensen, "[Agency Costs of Free Cash Flow, Corporate Finance, and Takeovers](https://www.jstor.org/stable/1818789){:target="_blank"}", American Economic Review (1986), on why managers spend free cash flow on growth rather than paying it out.

{% include ft-charts-script.html %}
