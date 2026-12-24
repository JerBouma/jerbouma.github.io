---
title: "Harley-Davidson After Its 1986 Listing: Shares Rose 220-Fold"
seo_title: "Harley-Davidson After Its 1986 Listing, 1985 to 2025"
date: 2034-09-19 15:00:00 +0200
last_modified_at: 2034-09-19
permalink: /articles/harley-davidson-1986-listing
excerpt: "Harley-Davidson came within days of bankruptcy at the end of 1985 and listed its shares in July 1986. By its record in November 2006 the shares had risen about 220-fold, against about six times for the S&P 500."
description: "How Harley-Davidson went from near bankruptcy in 1985 and its 1986 listing to a premium brand: revenue, net margin, debt and the share price from 1985 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the early 1980s the last American motorcycle maker was losing its market to Japan and its bank was losing patience. A small group of managers bet that people would pay more for a Harley if it was built well again."
cover:
  image: /assets/images/articles/harley-davidson-1986-listing/cover.jpg
  alt: "A long row of motorcycles on wooden stands in a factory hall, with workers in caps fitting parts by the light of tall windows."
  credit: "Assembling room of the Harley-Davidson factory in Milwaukee, about 1917, US War Department, public domain (National Archives, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:1917_Harley-Davidson_Motorcycle_Factory_Building-_Assembling_Room.jpg"
  position: "50% 55%"
  creator: "Harley-Davidson Motor Co. for the US War Department"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 1981 thirteen managers, led by Vaughn Beals and Willie G. Davidson, a grandson of one of the founders, bought Harley-Davidson from the conglomerate AMF for about $80 million, almost all of it borrowed. Their motorcycles leaked oil and broke down, and Honda, Yamaha, Kawasaki and Suzuki were taking the American market with bikes that were cheaper and more reliable. Four years later the company's main lender, Citicorp, wanted its money back. "They tried to put us in bankruptcy in December of 1985," Richard Teerlink, then the finance chief, later recalled.[^teerlink] Heller Financial took over the loans in the last days of that year, and in the summer of 1986 Harley-Davidson sold shares to the public.

What did the people who bought those shares get? From the first day of trading in July 1986 to the record of November 2006, the shares rose about 220-fold, while the S&P 500 rose about six times. Profits grew faster than sales, and the net margin went from close to nothing to almost a fifth of every dollar sold. When buyers are willing to wait for a product and pay the full price, each extra sale adds more to profit, and the share price followed the profit. The figures are Harley-Davidson's yearly accounts from 1985 to 2025 and its share price against the S&P 500 from 8 July 1986 to the end of 2025.

## The Listing Paid Off the Rescue

The managers did not have much time. They copied the methods of the Japanese factories they were losing to, built parts only when the line needed them and gave the workers the job of checking quality. In 1983 they started the Harley Owners Group, a club for the people who already rode the bikes, and in 1984 came the Evolution engine, the first new engine in years, which did not leak. Washington helped too. In April 1983 President Reagan put a tariff on large imported motorcycles, starting at 45% and meant to fall over five years.[^tariff]

None of that had yet shown up in the accounts when the bank wanted out. The shares sold in 1986, at $11 each, together with $70 million of bonds, gave the company a cushion of its own capital, and in December it used the money and more borrowing to buy Holiday Rambler, a maker of motorhomes.[^ipo] Measured by how much the owners had in the company against what it owed, the next four years were the real rescue:

{% capture code_rescue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HOG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="1990-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()

# millions of US dollars at the end of each year
debt = balance.loc["Total Debt", "1985":"1990"] / 1e6
equity = balance.loc["Total Equity", "1985":"1990"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="hog-rescue" src="/assets/data/article-charts.json" label="Total debt and equity of Harley-Davidson, 1985 to 1990" code=code_rescue mcp="What were the yearly total debt and total equity of Harley-Davidson (HOG) from 1985 to 1990, from FinancialModelingPrep?" %}

**At the end of 1985 Harley-Davidson owed about twelve times what its owners had in it, and by 1990 its debt was about a third of its equity.** The new shares and the profits that followed built up the equity, and most of the debt was paid back. In 1987 the company itself asked for the tariff to end early, and that October the President ended it, half a year before it was due to run out.[^tariff] Reagan had visited the factory in York, Pennsylvania, in May and told the workers that "like America, Harley is back and standing tall."[^reagan]

## Revenue Grew Twentyfold in Twenty Years

The jump in 1987 is Holiday Rambler, which sold motorhomes and not motorcycles. It never fitted, and Harley-Davidson sold it in 1996 to Monaco Coach.[^k96] From then on the company was a motorcycle maker again, and its sales kept growing:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HOG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# revenue in billions of US dollars, calendar years
revenue = income.loc["Revenue", "1985":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hog-revenue" src="/assets/data/article-charts.json" label="Revenue of Harley-Davidson, 1985 to 2006 and 1985 to 2025" code=code_revenue mcp="What was the yearly revenue of Harley-Davidson (HOG) from 1985 to 2025, from FinancialModelingPrep?" %}

**Revenue rose from about $300 million in 1986 to $5.8 billion in 2006, about twenty times as much.** Most of the growth in the second decade came from selling more motorcycles. The company shipped almost 120,000 Harleys in 1996 and almost 350,000 in 2006, about three times as many.[^k96][^ship06] For years buyers had to put their names on waiting lists, and dealers could sell a new bike at or above the list price. Next to that came parts, accessories and clothing, sold to the same riders.

The growth stopped in 2006. The riders who had come back to Harley in the 1980s and 1990s were getting older, and fewer young buyers took their place. In 2025 revenue was $4.5 billion, about a fifth below 2006, even though from 2008 it also counts the interest the company's lending arm earns on loans to buyers and dealers.

## The Margin Rose to Almost a Fifth

More sales would not have made the shares worth 220 times as much on their own. What made the difference is how much of every dollar of sales was left as profit:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HOG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income as a share of revenue
net_margin = income.loc["Net Income", "1985":"2025"] / income.loc["Revenue", "1985":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hog-margin" src="/assets/data/article-charts.json" label="Net margin of Harley-Davidson, 1985 to 2006 and 1985 to 2025" code=code_margin mcp="What was the yearly net profit margin of Harley-Davidson (HOG), net income divided by revenue, from 1985 to 2025, from FinancialModelingPrep?" %}

**Harley-Davidson kept 1.5 cents of every dollar of sales as profit in 1986 and 18 cents in 2006.** A full factory spreads its fixed costs over more bikes, and a brand with a waiting list does not have to give discounts, which for twenty years both pushed the margin up. The one loss, in 1993, came from a write-off on Holiday Rambler and a change in how the company booked the health care of its retired workers, not from the motorcycles.

The margin fell back after 2006. In 2009, during the financial crisis, Harley-Davidson made its first full-year loss since 1993, partly because its lending arm had to set money aside for loans that buyers could no longer repay. In 2025 the net margin was 7.6%.

## Shares Rose About 220-Fold to the 2006 Record

The shares started slowly. After the crash of October 1987 they fell for a few weeks below their first price, and at the end of 1987 they were worth less than a fifth more than in July 1986. After that the company split them in two five times between 1990 and 2000, so that one share bought in 1986 had become 32:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HOG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-07-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["HOG", "Benchmark"]]

# both = 100 on 8 July 1986, the first day of trading
close = close.loc["1986-07-08":]
rebased = close / close.iloc[0] * 100

# diluted earnings per share in 1986 and 2006
statements = Toolkit(["HOG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2006-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

eps = statements.get_income_statement().loc["EPS Diluted", ["1986", "2006"]]
```
{% endcapture %}
{% include ft-chart.html id="hog-price" src="/assets/data/article-charts.json" label="Share price of Harley-Davidson against the S&P 500, 8 July 1986 = 100, 1986 to 2006 and 1986 to 2025" code=code_price mcp="What were the daily closing prices of Harley-Davidson (HOG) and the S&P 500 (^GSPC) from Yahoo Finance from 8 July 1986 to 31 December 2025, rebased to 100 on 8 July 1986?" %}

**On 22 November 2006 Harley-Davidson closed at $75.50, about 220 times its first price in July 1986, while the S&P 500 had risen about six times.** Most of that came from the business. Earnings per share rose about 130 times between 1986 and 2006, and the rest came from investors paying more for each dollar of profit: roughly 11 times the year's earnings at the first price, against about 19 times at the record.

The shares fell just as hard when the business turned. By March 2009 they had lost almost 90% from the record. At the end of December 2025 they closed at $20.49, about 73% below the 2006 record. Measured from July 1986 they were about 60 times their first price, against about 28 times for the S&P 500, both without dividends.

## Then and Now: Ferrari Kept Its Cars Scarce

Ferrari was never close to failing, but it is the clearest later case of a vehicle maker whose owners are paid for scarcity. Fiat Chrysler sold part of it on the New York Stock Exchange on 21 October 2015, at $52 a share.[^ferrari] An old rule at Ferrari is to build one car fewer than the market wants, and the company has kept its deliveries low on purpose, with waiting lists for its models:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["RACE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-10-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

# share price against the S&P 500, = 100 on 21 October 2015, the first day of trading
close = toolkit.get_historical_data()["Close"][["RACE", "Benchmark"]]
close = close.loc["2015-10-21":]
rebased = close / close.iloc[0] * 100

# operating margin, operating income divided by revenue (euros)
statements = Toolkit(["RACE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = statements.get_income_statement()
operating_margin = income.loc["Operating Income", "2015":"2025"] / income.loc["Revenue", "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hog-race" src="/assets/data/article-charts.json" label="Share price of Ferrari against the S&P 500 from 21 October 2015, and its operating margin from 2015 to 2025" code=code_then_now mcp="What were the daily closing prices of Ferrari (RACE) and the S&P 500 (^GSPC) from Yahoo Finance from 21 October 2015 to 31 December 2025, rebased to 100 on 21 October 2015, and the yearly operating margin of Ferrari from 2015 to 2025 from FinancialModelingPrep?" %}

**By the end of 2025 Ferrari's shares were worth almost seven times their first close, against less than three and a half times for the S&P 500.** Its operating margin, the profit from the business before interest and taxes as a share of revenue, rose from about 17% in 2015 to 29% in 2025. As at Harley-Davidson in the 1990s, more of every sale was left as profit in almost every year while demand stayed ahead of supply.

Harley-Davidson shows what can come after that. When demand for its bikes slowed after 2006, it had built its factories and its lending business for more growth, and the margin fell with the volume. For a company sold on its brand, I would watch two things: whether new buyers keep coming in as the old ones age, and whether the margin holds when the waiting lists get shorter. At Harley-Davidson both had started to turn in 2007, a year before the financial crisis made it worse.

[^teerlink]: [PBS Frontline, interview with Richard Teerlink, "Does America Still Work?"](https://www.pbs.org/wgbh/pages/frontline/america/interviews/teerlink1.html){:target="_blank"}
[^tariff]: [President Ronald Reagan, Proclamation 5727, "Termination of Import Relief on Certain Heavyweight Motorcycles", 9 October 1987 (The American Presidency Project)](https://www.presidency.ucsb.edu/documents/proclamation-5727-termination-import-relief-certain-heavyweight-motorcycles){:target="_blank"}
[^reagan]: [Ronald Reagan Presidential Library, "Remarks to Harley-Davidson Company Employees in York, Pennsylvania", 6 May 1987](https://www.reaganlibrary.gov/archives/speech/remarks-harley-davidson-company-employees-york-pennsylvania){:target="_blank"}
[^ipo]: [Encyclopedia.com, "Harley-Davidson Inc.", International Directory of Company Histories, with the 1986 offering of shares and bonds and the purchase of Holiday Rambler](https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/harley-davidson-inc){:target="_blank"}
[^k96]: [Harley-Davidson, annual report on Form 10-K for 1996, with the sale of Holiday Rambler and the motorcycle shipments (SEC filing)](https://www.sec.gov/Archives/edgar/data/793952/000091205797011157/0000912057-97-011157.txt){:target="_blank"}
[^ship06]: [Harley-Davidson, results for the fourth quarter and full year 2006, 18 January 2007 (SEC filing)](https://www.sec.gov/Archives/edgar/data/793952/000089706907000112/cmw2508a.htm){:target="_blank"}
[^ferrari]: [Ferrari, stock information, with the initial public offering of 21 October 2015](https://ferrari.com/en-EN/corporate/stock-info){:target="_blank"}

### Data and method

**Source:** yearly income statements and balance sheets of Harley-Davidson (HOG) for 1985 to 2025 and income statements of Ferrari (RACE) for 2015 to 2025, from FinancialModelingPrep. Daily closing prices of Harley-Davidson, Ferrari and the S&P 500 (^GSPC) from Yahoo Finance, from 8 July 1986 and 21 October 2015 to 31 December 2025. Shipments and the dates of the deals are from the filings and reports in the sources.

**How the series is built:** revenue and net income are as reported. Holiday Rambler is in the figures from 1987 to 1994; the figures from 1995 leave it out, after it was put up for sale in January 1996. Until 2007 revenue leaves out the income of Harley-Davidson Financial Services, which the company showed on a separate line, and from 2008 it includes it; net income includes the lending arm's profit in every year, so the margins before 2008 are a little higher than they would be on the later basis. Total debt is short-term borrowings plus long-term debt at the end of the year. Prices are adjusted for share splits (five splits of two for one, the last in April 2000) and leave dividends out. Ferrari's figures are in euros and its share price is the New York listing in US dollars.

**What I did to it:** the price charts are rebased to 100 on the first day of trading, 8 July 1986 for Harley-Davidson and 21 October 2015 for Ferrari, and use month-end closes; the Harley-Davidson chart has a log scale. Harley-Davidson closed at $0.34 on 8 July 1986 after adjusting for splits ($11 before them), at $0.30 on 7 December 1987, its low after the crash, at $75.50 on 22 November 2006 (21,960, against 582 for the S&P 500), at $8.20 on 5 March 2009 (89.1% below the record) and at $20.49 on 31 December 2025 (5,960, against 2,834 for the S&P 500, 72.9% below the record). Total debt was $54.4 million and equity $4.6 million at the end of 1985; at the end of 1990 they were $72.2 million and $198.8 million. Revenue was $0.295 billion in 1986, $5.80 billion in 2006 (19.6 times as much) and $4.47 billion in 2025 (22.9% below 2006). Net income was $4.3 million in 1986 and $1,043 million in 2006, and diluted earnings per share $0.03 (rounded in the data, so the multiple of about 130 and the 1986 price-to-earnings ratio of about 11 are rough) and $3.93, which puts the record close at 19.2 times 2006 earnings; the net margin was 1.5% in 1986, 18.0% in 2006 and 7.6% in 2025. Shipments were 118,771 Harley-Davidson motorcycles in 1996 and 349,196 in 2006. Ferrari first closed at $55.00 and stood at 672, against 339 for the S&P 500, on 31 December 2025; its operating margin was 16.5% in 2015 and 29.3% in 2025.

**Limits:** FinancialModelingPrep's statements for Harley-Davidson start in 1985, so the years of the buyout are not in the charts. Its operating income for 2003 does not agree with the net income of that year, so the margin chart uses net income. Yahoo Finance's prices start on 8 July 1986, the first day in its data. That the brand and the full factories, more than the tariff, drove the rise in the margin is my reading of the timing; the data shows when the margin rose, not why.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Peter Reid (1990), *Well Made in America: Lessons from Harley-Davidson on Being the Best*, McGraw-Hill, the turnaround of the 1980s from inside the company; [Apple's turnaround of 1997](/articles/apple-turnaround-1997), on another company that came back from the edge on the strength of its brand; and [the Tylenol recall of 1982](/articles/tylenol-recall-1982), on a brand that kept its buyers through a crisis.

{% include ft-charts-script.html %}
