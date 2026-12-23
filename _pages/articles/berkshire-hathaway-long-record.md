---
title: "Berkshire Hathaway's Long Record: The Lead Came Before 1998"
seo_title: "Berkshire Hathaway's Long-Term Performance: Book Value and Shares"
date: 2029-10-09 15:00:00 +0200
last_modified_at: 2028-07-25
permalink: /articles/berkshire-hathaway-long-record
excerpt: "From January 1988 to the day it agreed to buy General Re in June 1998, Berkshire Hathaway's share rose about 36% a year, twice the S&P 500 with dividends. From that day to the end of 2025 it did slightly worse than the index."
description: "Berkshire Hathaway's long-term performance: its share price against the S&P 500 with dividends from 1988, book value per share from 1990, and why Buffett dropped it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Warren Buffett bought control of a failing textile company out of irritation and turned it into one of the largest companies in America. Most of the lead it built over the stock market was made in one decade."
cover:
  image: /assets/images/articles/berkshire-hathaway-long-record/cover.jpg
  alt: "An engraving of a large cotton mill with long brick buildings, two smoking chimneys and a horse-drawn tram on the road in front."
  credit: "Berkshire Cotton Manufacturing Company, Adams, Massachusetts, engraving by Mason Machine Works, 1898, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Berkshire_Cotton.jpg"
  position: "50% 50%"
  creator: "Mason Machine Works"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 19 June 1998 Berkshire Hathaway agreed to buy General Re, one of the largest reinsurers in the world, and to pay for it with about $22 billion of its own shares.[^genre] It was the biggest deal Warren Buffett had ever made. That day an A share, the original kind of Berkshire share, closed at $80,900, a price it would not see again for more than five years.

How good was Berkshire's record, and when was it made? From early 1988 to that day the share rose about twice as fast as the stock market. From that day to the end of 2025 it rose a little more slowly than the market. The figures here are Berkshire's accounts from 1990 and the price of its A share from January 1988, set against the S&P 500 with its dividends reinvested.

## A Textile Mill Bought Out of Spite

Berkshire Hathaway was a New England textile maker that had been losing money for years and closing its mills one after the other. Buffett started buying its shares in 1962 because the company used the money from each closed mill to buy back its own shares. In 1964 its manager offered to buy back Buffett's shares at a price an eighth of a dollar below what the two had agreed. Buffett was annoyed, bought more shares instead, and took control of the company in May 1965. He later called it "a monumentally stupid decision".[^fifty]

The mills kept losing money until Buffett closed them in 1985, so Berkshire grew through what Buffett bought with the company's money instead. In 1967 Berkshire paid $8.6 million for National Indemnity, a small insurer in Omaha. An insurer collects its premiums long before it pays the claims, and Buffett invested that money in shares and, later, in whole companies.

His yardstick for all of this was book value per share: what the company owns minus what it owes, divided by its number of shares. For decades it was the first number in his letter to shareholders, because most of what Berkshire owned was shares of other companies, which the accounts value at their market price.

## Twice the Market Until General Re

In 1988 Berkshire started buying a large stake in Coca-Cola, and in 1996 it bought the rest of GEICO, the car insurer. By then one share cost more than $30,000. When promoters planned funds that would sell slices of it to small savers, Berkshire sold a cheaper class of shares itself, the B shares, in May 1996.[^bshares] Up to the summer of 1998 the shares left the market far behind:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# the S&P 500 with dividends reinvested (^SP500TR) starts on 4 January 1988 at Yahoo Finance
toolkit = Toolkit(["BRK-A"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-04", end_date="2025-12-31", benchmark_ticker="^SP500TR", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BRK-A", "Benchmark"]].dropna()

# 4 January 1988 set to 100
price = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="brk-price" src="/assets/data/article-charts.json" label="Share price of Berkshire Hathaway's A share and the S&P 500 with dividends, 4 January 1988 = 100, 1988 to 2003 and 1988 to 2025" code=code_price mcp="What were the closing prices of Berkshire Hathaway (BRK-A) and the S&P 500 total return index (^SP500TR) on 4 January 1988, 19 June 1998, 10 March 2000 and 31 December 2025, from Yahoo Finance?" %}

**From January 1988 to the day of the General Re deal, Berkshire's share rose about 36% a year, twice as fast as the S&P 500 with its dividends.** Then it lost almost half its value in less than two years. Its low came on 10 March 2000, the day the dot-com boom peaked, when investors wanted technology shares and had no time for an insurer that owned a large stake in Coca-Cola and the chocolate maker See's Candies. The S&P 500 went up by almost 30% over the same months.

In his letter for 1999 Buffett wrote: "We had the worst absolute performance of my tenure and, compared to the S&P, the worst relative performance as well." He gave himself a D for how he had invested the company's money.[^1999] General Re itself ran into problems soon after the deal, enough to make commentators, and briefly Buffett himself, believe he had made a huge mistake.[^fifty] The share passed its 1998 price again only in November 2003.

## Book Value Grew 46 Times, Then Slower

In 1990 Berkshire's shareholders' equity, its total book value, was about $5 billion. By 2025 it was more than $700 billion, and book value per share rose with it:

{% capture code_book %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["BRK-A"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
balance = toolkit.get_balance_sheet_statement().T.astype(float)
income.index = income.index.astype(str)
balance.index = balance.index.astype(str)

# shares in A-share equivalents; the General Re shares came on 21 December 1998, so 1998 uses the 1999 count
shares = income["Weighted Average Shares"].copy()
shares.loc["1998"] = shares.loc["1999"]
book = balance["Total Shareholder Equity"] / shares

# year-end price of an A share
prices = Toolkit(["BRK-A"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"]["BRK-A"].dropna()
close.index = close.index.astype(str)
year_end = close.groupby(close.index.str[:4]).last()

book = pd.DataFrame({"Book value per share": book, "Share price": year_end}).loc["1990":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="brk-book" src="/assets/data/article-charts.json" label="Book value per share and year-end share price of Berkshire Hathaway's A share, 1990 to 2018 and 1990 to 2025" code=code_book mcp="What were the total shareholder equity and weighted average shares of Berkshire Hathaway (BRK-A) in each year from 1990 to 2025, and its last closing price of each year from Yahoo Finance?" %}

**From 1990 to 2018 Berkshire's book value per share rose about 46 times, close to 15% a year, and the share price kept pace with it.** Most of that came early. In the 1990s book value grew by about a quarter a year, and from 2000 to 2018 by about a tenth. A company that earns 10% on $40 billion has $4 billion a year to find new investments for. On $500 billion it has $50 billion, and there are far fewer deals that large.

Buffett said as much in his letter for 2014, Berkshire's fiftieth year. Its gains, he wrote, "cannot be dramatic and will not come close to those achieved in the past 50 years. The numbers have become too big."[^fifty] He expected Berkshire to do better than the average American company, but added that its advantage, if any, "won't be great".

## Book Value Lost Its Place

In the letter of 23 February 2019 the book value table appeared for the last time. Buffett wrote that it had "lost the relevance it once had".[^2018] By then most of Berkshire's value sat in companies it owned outright, and the accounts carry those far below what they are worth, while its shares in other companies are valued at market prices. Next to that, Berkshire was going to buy back its own shares above book value, which lowers book value per share even though each remaining share is worth more. From then on he pointed to the share price.

The price-to-book ratio is the share price divided by book value per share: how much investors pay for each dollar of book value. Investors paid less for that dollar as the company grew:

{% capture code_pb %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["BRK-A"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
balance = toolkit.get_balance_sheet_statement().T.astype(float)
income.index = income.index.astype(str)
balance.index = balance.index.astype(str)

shares = income["Weighted Average Shares"].copy()
shares.loc["1998"] = shares.loc["1999"]
book = balance["Total Shareholder Equity"] / shares

prices = Toolkit(["BRK-A"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-02", end_date="2025-12-31", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"]["BRK-A"].dropna()
close.index = close.index.astype(str)
year_end = close.groupby(close.index.str[:4]).last()

# year-end price divided by book value per share
price_to_book = (year_end / book).loc["1990":"2025"]

# what Berkshire paid for its own shares, in billions of dollars (treasury stock)
buybacks = -balance["Treasury Stock"].loc["2013":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="brk-pb" src="/assets/data/article-charts.json" label="Price to book value of Berkshire Hathaway, 1990 to 2025, and the cost of the shares it bought back, 2013 to 2025" code=code_pb mcp="What were the total shareholder equity, weighted average shares and treasury stock of Berkshire Hathaway (BRK-A) in each year from 1990 to 2025, and its last closing price of each year from Yahoo Finance?" %}

In the 1990s investors at times paid more than twice book value for a Berkshire share. From 2009 on they never paid much more than one and a half times, so the share price grew about as fast as book value. From 2019 to 2024 Berkshire spent about $76 billion on its own shares, most of it by 2021, and in 2025 it bought none.

**At the end of 2025 an A share cost $754,800, about 1.5 times its book value of roughly $499,000.** From the end of 2018, when book value was dropped, to the end of 2025 the share rose about 14% a year, against 17% for the S&P 500 with dividends. Buffett, then 94, had told the annual meeting in May 2025 that he would hand over as chief executive at the end of the year, and the board chose Greg Abel to take over from 1 January 2026.[^abel]

## Then and Now: AutoZone Below Zero

Buybacks above book value can push book value per share down to nothing. AutoZone, the American car parts retailer, spent more on its own shares than it earned in most years from 2000 to 2025, and cut its number of shares from about 138 million in 2000 to about 17 million in 2025. Its shareholders' equity fell below zero in the year to August 2009 and stayed there:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AZO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# shareholders' equity in billions of dollars per fiscal year to August
equity = balance["Total Equity"].loc["2000":"2025"] / 1e9

# share price against the S&P 500 with dividends, 29 August 2008 = 100
prices = Toolkit(["AZO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-02", end_date="2025-12-31", benchmark_ticker="^SP500TR", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["AZO", "Benchmark"]].dropna()
close.index = close.index.astype(str)
price = close.loc["2008-08-29":] / close.loc["2008-08-29"] * 100
```
{% endcapture %}
{% include ft-chart.html id="brk-then-now" src="/assets/data/article-charts.json" label="Shareholders' equity of AutoZone per fiscal year, 2000 to 2025, and its share price against the S&P 500 with dividends, 29 August 2008 to 31 December 2025" code=code_then_now mcp="What were the total equity of AutoZone (AZO) in each fiscal year from 2000 to 2025, and its closing price and that of the S&P 500 total return index (^SP500TR) on 29 August 2008 and 31 December 2025, from Yahoo Finance?" %}

**From the end of August 2008 to the end of 2025 AutoZone's share price rose about 25 times, against about seven and a half times for the S&P 500 with dividends, while AutoZone's book value was below zero for nearly all of that time.** At the end of 2025 investors valued the company at about $57 billion. Its book value said nothing about that, because the money it had earned had gone back to shareholders instead of staying on its balance sheet.

Berkshire kept nearly all its profits, so for decades its book value was a fair record of what it had built, and its later buybacks were small next to what it had kept. Book value measures the money that was put into a company and left there. For a company that hands its profits back, like AutoZone, I would rather look at earnings per share and the price it pays in its buybacks.

[^genre]: [Berkshire Hathaway, annual report on Form 10-K for 1998, filed with the SEC](https://www.sec.gov/Archives/edgar/data/0001067983/000095015099000379/0000950150-99-000379.txt){:target="_blank"}
[^fifty]: [Warren Buffett, letter to the shareholders of Berkshire Hathaway for 2014, 27 February 2015](https://www.berkshirehathaway.com/letters/2014ltr.pdf){:target="_blank"}
[^bshares]: [Warren Buffett, letter to the shareholders of Berkshire Hathaway for 1995](https://www.berkshirehathaway.com/letters/1995.html){:target="_blank"}
[^1999]: [Warren Buffett, letter to the shareholders of Berkshire Hathaway for 1999](https://www.berkshirehathaway.com/letters/1999htm.html){:target="_blank"}
[^2018]: [Warren Buffett, letter to the shareholders of Berkshire Hathaway for 2018, 23 February 2019](https://www.berkshirehathaway.com/letters/2018ltr.pdf){:target="_blank"}
[^abel]: [Al Jazeera, "Warren Buffett to retire as Berkshire Hathaway CEO at end of 2025", 3 May 2025](https://www.aljazeera.com/economy/2025/5/3/warren-buffett-to-retire-as-berkshire-hathaway-ceo-at-end-of-2025){:target="_blank"}

### Data and method

**Source:** the annual accounts of Berkshire Hathaway (ticker BRK-A) from 1990 and of AutoZone (AZO) from the fiscal year to August 2000 are from FinancialModelingPrep. Daily closing prices of Berkshire's A share and the S&P 500 total return index (^SP500TR) from 4 January 1988, and of AutoZone from 2008, are from Yahoo Finance. The General Re deal follows Berkshire's 1998 annual report, Berkshire's early history and Buffett's words follow his letters for 1995, 1999, 2014 and 2018, and the change of chief executive follows Al Jazeera of 3 May 2025.

**How the series is built:** book value per share is shareholders' equity divided by the average number of shares in the year, in A-share equivalents (a B share is 1/1,500 of an A share). Price to book value is the last closing price of the year divided by that year's book value per share. Shares bought back are Berkshire's treasury stock at cost. The S&P 500 line reinvests dividends; Berkshire and AutoZone paid none, so their share prices are what a shareholder earned.

**What I did to it:** the General Re shares were issued on 21 December 1998 and hardly count in that year's average, so for 1998 I used the 1999 share count; without that, book value per share would jump in 1998 and fall in 1999. Prices are set to 100 on 4 January 1988 (Berkshire) and 29 August 2008 (AutoZone). Berkshire's share rose 36.4% a year from 4 January 1988 to 19 June 1998 against 18.3% for the S&P 500 with dividends, 8.4% a year from 19 June 1998 to 31 December 2025 against 8.8%, and 15.5% against 11.4% over the whole period. From 19 June 1998 to 10 March 2000 it fell 48.9% while the index rose 29.7%. Book value per share grew 24.3% a year from 1990 to 2000, 9.0% from 2000 to 2010, 10.4% from 2010 to 2018 and 13.0% from 2018 to 2025; it was $212,106 in 2018 and $498,901 in 2025. Treasury stock rose from $3.1 billion in 2018 to $78.9 billion in 2024 and 2025. AutoZone's average share count fell from 137.9 million in fiscal 2000 to 16.8 million in fiscal 2025; it bought back $38.3 billion of shares over those 26 years against $30.3 billion of net income, more than its net income in 22 of them; its equity was minus $3.41 billion in fiscal 2025, and its share rose to 2,471 against 745 for the index.

**Limits:** prices from FinancialModelingPrep have gaps and stale values for the A share before 2007, so prices come from Yahoo Finance; the statements start in 1990, so Berkshire's first 25 years are only in Buffett's own figures. An average share count spreads a share issue over the year, so 1995 to 1997, when Berkshire issued shares for Blue Chip Stamps, GEICO and the B shares, differ from Buffett's table by a few points. Book value does not say what a company is worth, which is the point of the last two sections.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Andrea Frazzini, David Kabiller and Lasse Heje Pedersen (2018), "[Buffett's Alpha](https://doi.org/10.2469/faj.v74.n4.3){:target="_blank"}", Financial Analysts Journal 74(4), on how much of Berkshire's return came from cheap, safe, high-quality stocks bought with leverage from insurance float. Berkshire Hathaway, "[Letters to shareholders](https://www.berkshirehathaway.com/letters/letters.html){:target="_blank"}", every annual letter from 1977, with the per-share book value table up to 2018.

{% include ft-charts-script.html %}
