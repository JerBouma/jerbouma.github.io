---
title: "Goldman Sachs' IPO and the Crisis: Back to $53 in 2008"
seo_title: "Goldman Sachs IPO of 1999 and the 2008 Crisis: Profit and Shares"
date: 2031-02-04 15:00:00 +0100
last_modified_at: 2031-12-23
permalink: /articles/goldman-sachs-ipo-crisis
excerpt: "Goldman Sachs sold its first shares at $53 in May 1999. New capital and a lot of borrowing took it to over a trillion dollars in assets, and in November 2008 its shares closed at $52."
description: "How Goldman Sachs went from partnership to listed company in 1999 and to bank holding company in 2008: its balance sheet, profit, return on equity and share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For 130 years Goldman Sachs was owned by its partners. Within ten years of selling shares to the public it had become one of the largest balance sheets on Wall Street, and then a bank."
cover:
  image: /assets/images/articles/goldman-sachs-ipo-crisis/cover.jpg
  alt: "The brown stone facade of a tall office tower with rows of narrow windows, seen from the street below against a blue sky with clouds."
  credit: "85 Broad Street, Kidfly182, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:85_Broad_Street.jpg"
  position: "50% 30%"
  creator: "Kidfly182"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On 4 May 1999 shares of Goldman Sachs traded on the New York Stock Exchange for the first time. The firm had started in 1869 as a small business in commercial paper and had been a partnership ever since, owned and run by a few hundred partners who kept their own money in it. The night before, they had sold part of it to the public at $53 a share. By the end of the first day the shares were worth about a third more.[^gs99]

What did outside money do to Goldman, and what did it cost when the money got scared? With the capital from the listing Goldman grew its balance sheet more than fourfold in eight years, and at the peak it earned about 30 cents a year on each dollar of its shareholders' money. In the autumn of 2008 the same balance sheet nearly sank it, and it came out as a bank that earned far less on its equity than the old Goldman had. For anyone who reads a bank's accounts, it shows how much of a high return comes from borrowing. The figures are Goldman's yearly accounts from 1999 to 2025 and its share price against the S&P 500 from the listing.

## The Listing Let the Firm Grow

A partnership has a weakness that a company doesn't. When a partner retires he takes his capital out, and the firm has to replace it. Goldman's partners had argued for years about selling shares, and a first attempt in the autumn of 1998 was called off when markets were shaken by the rescue of the hedge fund Long-Term Capital Management. Lloyd Blankfein, chief executive in 2008, later said the firm had gone public "recognizing the need for permanent capital to meet the demands of scale".[^gsbhc]

With the money from the listing and the profits it kept in the firm, Goldman's balance sheet grew year after year:

{% capture code_assets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total assets in billions of dollars, fiscal years 1999 to 2007 (years to late November)
total_assets = balance["Total Assets"].loc["1999":"2007"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gsi-assets" src="/assets/data/article-charts.json" label="Total assets of Goldman Sachs, fiscal years 1999 to 2007" code=code_assets mcp="What were the total assets and total equity of Goldman Sachs (GS) for each fiscal year from 1999 to 2007, from FinancialModelingPrep?" %}

**In eight years Goldman's balance sheet grew from about $250 billion to over $1 trillion.** Most of that was not shareholders' money. At the end of 2007 Goldman held about 22 dollars of assets for each dollar of equity, and much of the rest was borrowed for short periods, often overnight, against the securities it held.

The borrowing made the business far more profitable. Goldman advised companies on mergers and sold their shares and bonds, but more and more of its profit came from trading and from investing its own money. The bigger the balance sheet, the more of that it could do.

## The Shares Fell Back to Their Offering Price

In September 2008 the model of a Wall Street firm that borrowed overnight stopped working. Lehman Brothers went bankrupt on 15 September, Merrill Lynch sold itself to Bank of America the same weekend, and hedge funds and other clients started to move their money away from the two investment banks that were left, Goldman and Morgan Stanley. On 21 September Goldman said it would become a bank holding company, supervised by the Federal Reserve and able to borrow from it like any other bank.[^gsbhc] Two days later Warren Buffett's Berkshire Hathaway agreed to put in $5 billion, in return for preferred shares with a high dividend and for warrants, which give the right to buy more shares later at a fixed price. Goldman sold new shares to the public the next day, and a month later the government put in $10 billion more.[^brk]

From its record in October 2007 to the worst of the crisis, the shares gave back everything they had gained since the listing:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-05-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["GS", "Benchmark"]]
close.index = close.index.astype(str)

# Goldman = 100 at its offering price of $53, the S&P 500 = 100 at its close of 3 May 1999
rebased = close.copy()
rebased["GS"] = close["GS"] / 53 * 100
rebased["Benchmark"] = close["Benchmark"] / close.loc["1999-05-03", "Benchmark"] * 100
rebased = rebased.dropna()
```
{% endcapture %}
{% include ft-chart.html id="gsi-price" src="/assets/data/article-charts.json" label="Share price of Goldman Sachs against the S&P 500 with the offering price of May 1999 set to 100, 1999 to 2009 and 1999 to 2025" code=code_price mcp="What were the closing prices of Goldman Sachs (GS) and the S&P 500 (^GSPC) on 3 May 1999, 31 October 2007, 20 November 2008, 31 December 2009 and 31 December 2025, from Yahoo Finance?" %}

**On 20 November 2008 Goldman's shares closed at $52, a dollar below the price at which the partners had sold the first ones.** That was almost 80% below the record of a year earlier. A month later Goldman reported a loss of $2.1 billion for the three months to the end of November, as the value of almost everything it held fell at once.[^q4]

Still, Goldman did better than the investment banks around it: Lehman was gone, Merrill had been sold and Bear Stearns had been taken over in March. The shares were back above $160 by the end of 2009. At the end of 2025 they were worth about 17 times the offering price of 1999, against about five times for the S&P 500 over the same years, without dividends in either.

## A Record Profit a Year Later

Profits came back within a year. With markets recovering and fewer rivals left to compete with, trading was more profitable than ever, and Goldman paid back the government's $10 billion in June 2009:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income applicable to common shareholders in billions of dollars, 1999 to 2025
net_income = income["Net Income"].loc["1999":"2025"] / 1e9
to_2009 = net_income.loc[:"2009"]
```
{% endcapture %}
{% include ft-chart.html id="gsi-profit" src="/assets/data/article-charts.json" label="Yearly net income of Goldman Sachs, 1999 to 2009 and 1999 to 2025" code=code_profit mcp="What was the yearly net income of Goldman Sachs (GS) from 1999 to 2025, from FinancialModelingPrep?" %}

**In 2009 Goldman earned about $12 billion for its shareholders, more than in any year before the crisis.** To many people outside Wall Street that looked wrong. A bank that had been saved with public money a year earlier set aside billions for bonuses. In April 2010 the Securities and Exchange Commission charged Goldman with fraud over a mortgage bond it had sold in 2007: buyers had not been told, the SEC said, that a hedge fund betting against the bond had helped pick the mortgage securities in it. Goldman settled in July 2010 for $550 million, without admitting or denying the charges, at the time the largest penalty the SEC had ever had a Wall Street firm pay.[^sec]

After 2009 the profit settled at a lower level for most of a decade. It did not pass the 2009 figure until 2021, when trading and deal-making boomed after the pandemic. In 2025 Goldman earned about $16 billion for its shareholders.

## From 20 Cents to 8 on Each Dollar of Equity

The clearest change shows up in the return on equity: the profit of a year divided by the money the shareholders have in the firm. It tells you how hard each dollar of the owners' money works. Before the crisis Goldman could make that dollar work very hard, because it carried so much borrowed money on top of it. As a bank holding company it had to hold far more capital against the same assets, under the Federal Reserve's stress tests and the new international Basel rules for banks:

{% capture code_roe %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# net income over average total equity, fiscal years 2000 to 2025
return_on_equity = toolkit.ratios.get_return_on_equity()

# total assets per dollar of total equity at the end of each year
balance = toolkit.get_balance_sheet_statement().T.astype(float)
assets_per_dollar_of_equity = balance["Total Assets"] / balance["Total Equity"]
```
{% endcapture %}
{% include ft-chart.html id="gsi-roe" src="/assets/data/article-charts.json" label="Return on equity of Goldman Sachs and its assets per dollar of equity, fiscal years 1999 to 2025" code=code_roe mcp="What was the return on equity of Goldman Sachs (GS) for each year from 2000 to 2025, and its total assets and total equity, from FinancialModelingPrep?" %}

**Before the crisis Goldman earned about 20 cents a year on each dollar of equity, and in the ten years after it about 8 cents.** The balance sheet hardly grew in those years, while the equity under it kept rising. Assets per dollar of equity fell from about 22 at the end of 2007 to around 10 by the middle of the 2010s, and the return followed.

In 2025 Goldman's return on equity was about 13%, with almost 15 dollars of assets for each dollar of equity. That is better than most of the decade after the crisis, and still well below the Goldman of 2006 and 2007. The lower return was the price of being able to borrow from the Federal Reserve when markets froze.

## Then and Now: Bank of America and Buffett's Money

Three years later Buffett did the same deal again. In the summer of 2011 Bank of America was struggling with lawsuits over the mortgages of Countrywide, the lender it had bought in 2008, and its shares had fallen below $7 as investors worried about how much capital it would need. On 25 August Berkshire agreed to put in $5 billion, for preferred shares paying 6% a year and warrants to buy its shares at about $7.14 each.[^bac] Bank of America's shares against the S&P 500, from the last close before the deal:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-03", end_date="2017-12-29", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BAC", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 24 August 2011, the last before Berkshire Hathaway's investment
rebased = close / close.loc["2011-08-24"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gsi-then-now" src="/assets/data/article-charts.json" label="Share price of Bank of America against the S&P 500 with 24 August 2011 set to 100, 2011 to 2017" code=code_then_now mcp="What were the closing prices of Bank of America (BAC) and the S&P 500 (^GSPC) on 24 August 2011, 25 August 2011, 19 December 2011, 30 June 2017 and 29 December 2017, from Yahoo Finance?" %}

**Bank of America's shares rose about 9% on the day of the deal, and by December 2011 they had fallen to $5 anyway.** Buffett's money gave the bank time, and the recovery came from the slow work of the years after: settling the mortgage cases and building up capital. On 30 June 2017 Berkshire said it would use its warrants, paying with the preferred shares, and by the end of that year Bank of America's shares were worth about four times their level before the deal, against a little over twice for the S&P 500.[^brk17]

Both deals show what a firm pays for money in a panic: a high dividend, and warrants that hand part of the recovery to the investor. When a bank needs money in a panic, the figures I would watch are the share price against the market in the weeks after, the price of the new shares or warrants against the share price, and how much equity the bank has to hold for each dollar of assets once the panic is over. At Goldman it was the last of these that shaped the years after 2008.

[^gs99]: [The Goldman Sachs Group, Annual report on Form 10-K for the fiscal year ended 26 November 1999](https://www.sec.gov/Archives/edgar/data/886982/000095012300001143/0000950123-00-001143.txt){:target="_blank"}
[^gsbhc]: [Goldman Sachs, "Goldman Sachs to Become the Fourth Largest Bank Holding Company", 21 September 2008](https://www.sec.gov/Archives/edgar/data/886982/000095012308011279/y71449exv99w1.htm){:target="_blank"}
[^brk]: [Goldman Sachs, "Berkshire Hathaway to Invest $5 Billion in Goldman Sachs", 23 September 2008, and the common stock offering of 24 September 2008 (Form 8-K)](https://www.sec.gov/Archives/edgar/data/886982/000095012308011720/y71480exv3w1.htm){:target="_blank"}
[^q4]: [Goldman Sachs, "Goldman Sachs Reports Earnings per Common Share of $4.47 for 2008", 16 December 2008](https://www.sec.gov/Archives/edgar/data/886982/000095012308017636/y73259exv99w1.htm){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, "Goldman Sachs to Pay Record $550 Million to Settle SEC Charges Related to Subprime Mortgage CDO", 15 July 2010](https://www.sec.gov/news/press/2010/2010-123.htm){:target="_blank"}
[^bac]: [Bank of America, "Berkshire Hathaway to Invest $5 Billion in Bank of America", 25 August 2011](https://www.sec.gov/Archives/edgar/data/70858/000119312511232422/dex991.htm){:target="_blank"}
[^brk17]: [Berkshire Hathaway, news release of 30 June 2017 on its Bank of America warrants](https://www.berkshirehathaway.com/news/jun3017.pdf){:target="_blank"}

### Data and method

**Source:** Goldman Sachs' (ticker GS) yearly accounts for fiscal 1999 to 2025 are from FinancialModelingPrep. Daily closing prices of Goldman from its listing on 4 May 1999 to 31 December 2025, of Bank of America (BAC) for 2011 to 2017 and of the S&P 500 (^GSPC) are from Yahoo Finance. The offering price, the terms of the 2008 and 2011 investments and the course of events follow the company releases and filings above.

**How the series is built:** Goldman's fiscal year ended on the last Friday of November up to 2008, so the 2008 figures cover the year to 28 November 2008. From 2009 the fiscal year is the calendar year; December 2008 was a one-month transition period, with a net loss of $780 million, and is in none of the yearly figures. Net income is net income applicable to common shareholders, after preferred dividends: $2.71 billion in 1999, $11.41 billion in 2007, $2.04 billion in 2008, $12.19 billion in 2009, $21.15 billion in 2021 and $16.30 billion in 2025. The 2009 figure is lowered by the cost of repaying the government's preferred shares and the 2011 figure by the premium paid on Berkshire's.

Berkshire's Goldman preferred shares paid 10% a year and its warrants allowed it to buy $5 billion of shares at $115; Goldman sold $5 billion of new shares at $123 on 24 September 2008. Berkshire's Bank of America warrants were for 700 million shares at $7.142857.

**What I did to it:** Goldman's shares are set to 100 at the offering price of $53 and the S&P 500 at its close of 3 May 1999; Bank of America and the S&P 500 at their closes of 24 August 2011. The long price tab shows the last close of each week; the numbers in the text come from daily closes. Goldman's record close before the crisis was $247.92 on 31 October 2007 and its low $52.00 on 20 November 2008, 79.0% lower, the only close under $53 in 2008 and 2009. It closed at $168.84 at the end of 2009 and $879.00 at the end of 2025 (1,659 on the chart, against 505 for the S&P 500). Return on equity is net income applicable to common shareholders over the average of total equity at the start and end of the year, preferred shares included; it averaged 20.2% for 2000 to 2007, 8.3% for 2010 to 2019 and was 13.2% in 2025. Total assets were $250.5 billion in 1999 and $1,119.8 billion in 2007, and assets per dollar of equity 22.4 at the end of 2007, 9.9 at the end of 2015 and 14.5 at the end of 2025. Bank of America rose 9.4% on 25 August 2011 (S&P 500 -1.6%), closed at its low of $4.99 on 19 December 2011 and stood at 422 on 29 December 2017, against 227 for the S&P 500.

**Limits:** the return on equity here includes the preferred shares in equity, so it is lower than the return on common equity Goldman reports (4.9% for 2008, where this measure gives 3.8%). Total assets also moved with accounting rules for netting derivatives and with what Goldman held for clients, so the leverage figure is a rough guide. The share prices leave out dividends.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([return on equity docs](/projects/financetoolkit/docs/ratios/return-on-equity-roe)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the Financial Crisis Inquiry Commission's [final report](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"} (2011), with chapters on the run on the investment banks in September 2008; and Charles D. Ellis, *The Partnership: The Making of Goldman Sachs* (2008), on the long debate among the partners about going public.

{% include ft-charts-script.html %}
