---
title: "General Electric's Decline: The Bank Inside the Company"
seo_title: "General Electric's Decline in Numbers: Debt, Losses, Breakup"
date: 2027-01-26 15:00:00 +0100
last_modified_at: 2027-01-26
permalink: /articles/general-electric-decline
excerpt: "General Electric's shares ended 2024 at 42.0% below their record of August 2000, while the S&P 500 stood at 3.9 times its level. In between, debt reached $524 billion, five times the equity."
description: "General Electric's decline in numbers: $524 billion of debt in 2008, a $22.8 billion loss in 2018, the split in three, and shares 42% below their 2000 record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For two decades General Electric reported the profits of a manufacturer that never had a bad year. A large part of them came from a lender that borrowed five dollars for every dollar of equity."
key_points:
  - "General Electric's net income rose 74.2% in seven years, to $22,208 million in 2007 from $12,746 million in 2000, on a return on assets of 2.7% and assets of 7.1 times the shareholders' equity."
  - "Debt reached $523.8 billion at the end of 2008, five times the equity, and $193.7 billion of it was due within a year. In 2009 the quarterly dividend was cut to $0.10 from $0.31."
  - "The losses of 2017 to 2019 added up to $37.2 billion, and on 31 December 2024, after the split in three, the shares stood 42.0% below their record of 28 August 2000."
cover:
  image: /assets/images/articles/general-electric-decline/cover.jpg
  alt: "Black-and-white photograph of a long, pale factory building with three smoking chimneys behind it and a large car park full of 1940s cars in front."
  credit: "General Electric's turbine plant in Schenectady, New York, 1949, Gottscho-Schleisner Collection, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:General_Electric_turbine_plant,_Schenectady,_New_York._LOC_gsc.5a16169.jpg"
  position: "50% 45%"
  creator: "Gottscho-Schleisner, Inc."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 31 December 2024 the shares of General Electric closed 42.0% below their level of 28 August 2000, the day of their record. The S&P 500 ended that day at 3.9 times its level of August 2000.

How did a company that the stock market valued at about $600 billion in August 2000, more than any other, lose that much ground in 24 years? General Electric had a lender inside it, GE Capital, and its debt rose to $523.8 billion at the end of 2008, five times the shareholders' equity. When that funding was tested in the autumn of 2008 the company had to raise capital and cut its dividend, and it spent the next 15 years getting smaller. In the net income line, profits made with borrowed money look the same as any other profits until the lenders are asked to renew. I follow General Electric through its annual statements for 1990 to 2024, its daily share price against the S&P 500 from 2000 to 2025, and the reports it filed with the Securities and Exchange Commission (SEC).

## Profit Rose 74% in Seven Years

General Electric made jet engines, power turbines, medical scanners, locomotives and light bulbs, and it owned the television network NBC. Under Jack Welch, chief executive from 1981 until 7 September 2001, it became known for profits that rose almost every year. His successor, Jeffrey Immelt, kept that record going. Net income per year:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31")

income = toolkit.get_income_statement()
net_income = income.loc["Net Income", "1990":"2024"]

change_2000_to_2007 = net_income["2007"] / net_income["2000"] - 1
years_with_a_rise = (net_income.diff().loc["1992":"2007"] > 0).sum()
losses_2017_to_2019 = net_income.loc["2017":"2019"].sum()
```
{% endcapture %}
{% include ft-chart.html id="ge-income" src="/assets/data/article-charts.json" label="Net income of General Electric per calendar year, 1990 to 2024" code=code_income mcp="What was the net income of General Electric (GE) in each year from 1990 to 2024, and how much did it rise between 2000 and 2007?" %}

**Net income rose to $22,208 million in 2007 from $12,746 million in 2000, which is 74.2% in seven years.** It rose in 14 of the 16 years from 1992 to 2007, through the recession of 2001 and the fall in air travel after it.

A manufacturer rarely manages that, and General Electric was only partly a manufacturer. GE Capital had started as the unit that financed the sale of the company's own appliances and equipment. By 2007 it leased aircraft, lent to companies, issued credit cards, wrote mortgages in several countries and owned commercial property. In that year the financial services arm earned $10,301 million, according to the annual report, which is 46.4% of the net income of the whole group. In 2000 it had been 40.8%.

A lender can steer its profit from quarter to quarter far more easily than a factory can. It decides when to sell an asset at a gain and how much to set aside for loans that go bad. That is my reading of how the profit line stayed so smooth.

## Debt Reached Five Times Equity in 2008

Lending needs funding, and General Electric funded GE Capital with borrowed money. The group could borrow cheaply because it carried the highest credit rating, AAA, which it owed to the reputation of its industrial businesses. Debt and shareholders' equity at the end of each year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31")

balance = toolkit.get_balance_sheet_statement()
balance = balance.loc[["Total Debt", "Short Term Debt", "Total Shareholder Equity", "Total Assets"], "1990":"2024"]

debt_to_equity = balance.loc["Total Debt"] / balance.loc["Total Shareholder Equity"]

# return on equity is the return on assets times the assets per dollar of equity
income = toolkit.get_income_statement()
net_income = income.loc["Net Income", "1990":"2024"]
return_on_equity = net_income / balance.loc["Total Shareholder Equity"]
return_on_assets = net_income / balance.loc["Total Assets"]
assets_to_equity = balance.loc["Total Assets"] / balance.loc["Total Shareholder Equity"]
```
{% endcapture %}
{% include ft-chart.html id="ge-debt" src="/assets/data/article-charts.json" label="Total debt and shareholders' equity of General Electric at the end of each year, 1990 to 2024, and debt as a multiple of equity" code=code_debt mcp="What were the total debt, the short-term debt, the total assets and the total shareholder equity of General Electric (GE) at the end of each year from 1990 to 2024?" %}

**General Electric ended 2008 with $523.8 billion of debt against $104.7 billion of shareholders' equity, which is 5.0 times.** At the end of 2000 the debt had been $201.3 billion, so it grew 160% in eight years. Of the debt of 2008, $193.7 billion was due within a year. That is almost twice the equity, and it had to be borrowed again every year.

The debt explains the profit. In 2007 General Electric earned 19.2% on its shareholders' equity and 2.7% on its assets, and it held $7.07 of assets for every dollar of equity. Those are the ratios of a lender, and that works for as long as the borrowing can be renewed at a low rate.

In September 2008 it could not be taken for granted any more. After Lehman Brothers failed on 15 September, the market for commercial paper, the short-term notes that GE Capital sold to fund itself, stopped working for most borrowers. On 1 October 2008 General Electric announced that it would sell $3 billion of preferred shares to Berkshire Hathaway, at a dividend of 10% a year, and at least $12 billion of ordinary shares to the public. A week later it had sold 547.8 million shares at $22.25 each. On 12 November 2008 the Federal Deposit Insurance Corporation approved GE Capital for its Temporary Liquidity Guarantee Program, under which the government guaranteed new debt.

The company did not default and did not report a loss. Net income was $17,335 million in 2008 and $10,725 million in 2009. However, it lost the standing that had made the borrowing cheap. On 27 February 2009 it cut the quarterly dividend to $0.10 a share from $0.31, and on 12 March 2009 Standard & Poor's lowered its rating to AA+ from AAA.

## $52 Billion Went to Shareholders Before the Losses

After 2008 General Electric went the other way. Debt fell every year, and on 10 April 2015 the company announced that it would sell most of GE Capital. By the end of 2016 the debt was $136.2 billion, 74.0% less than in 2008. What the company did with its cash in those years shows in the dividends and the share buybacks:

{% capture code_payout %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2024-12-31")

cash_flow = toolkit.get_cash_flow_statement()
dividends = -cash_flow.loc["Dividends Paid", "2005":"2024"]
buybacks = -cash_flow.loc["Common Stock Purchased", "2005":"2024"]

paid_out_2015_to_2017 = (dividends + buybacks).loc["2015":"2017"].sum()

income = toolkit.get_income_statement()
net_income_2015_to_2017 = income.loc["Net Income", "2015":"2017"].sum()

balance = toolkit.get_balance_sheet_statement()
equity = balance.loc["Total Shareholder Equity", "2014":"2019"]
```
{% endcapture %}
{% include ft-chart.html id="ge-payout" src="/assets/data/article-charts.json" label="Dividends paid and shares bought back by General Electric per calendar year, 2005 to 2024" code=code_payout mcp="How much did General Electric (GE) pay in dividends and spend on buying back its own shares in each year from 2005 to 2024?" %}

**In 2015, 2016 and 2017 General Electric paid $51.8 billion to its shareholders in dividends and buybacks, and over those three years it lost $8.2 billion.** The largest single item was the buyback of 2016, $21.4 billion, in the year after the sale of GE Capital's assets began.

General Electric was about to need that money. With GE Capital mostly gone, the profit had to come from the industrial businesses, and the largest of them was in trouble. On 2 November 2015 General Electric had completed the purchase of the power and grid businesses of the French company Alstom for €9.2 billion. In 2018 it wrote off $22.0 billion of goodwill in its power business.

Next to that, GE Capital had reinsured long-term care policies, which pay for nursing care in old age, and the claims on them turned out far higher than expected. On 16 January 2018 General Electric took an after-tax charge of $6.2 billion for them and said it would put $15 billion into its insurance reserves over seven years.

The losses of 2017, 2018 and 2019 added up to $37.2 billion, of which $22.8 billion in 2018 alone. Shareholders' equity fell to $28.3 billion at the end of 2019 from $128.2 billion at the end of 2014. The dividend went the same way: to $0.12 a quarter from $0.24 in November 2017 and to $0.01 in October 2018. General Electric paid $649 million in dividends in 2019, against $12,408 million in 2008.

The chief executives changed as well. Immelt retired as chief executive on 31 July 2017 and was followed by John Flannery, who was replaced by Lawrence Culp on 30 September 2018. On 26 June 2018 General Electric was removed from the Dow Jones Industrial Average, of which it had been a member without interruption since 1907.

## The Shares Ended 2024 at 42% Below Their Record

The share price went through all of this in three falls. Each low was close to the one before, and the last one came 20 years after the record. The shares against the S&P 500, with the record of 28 August 2000 set to 100, and in the third tab the same series up to December 2025:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
prices = history["Close"]
prices.index = prices.index.astype(str)
prices = prices.loc["2000-01-03":"2025-12-31"].dropna()

# both set to 100 on the highest close of General Electric
rebased = prices.loc["2000-08-28":] / prices.loc["2000-08-28"] * 100

# the first two tabs: to the end of 2009 and to the end of 2024
to_2009 = rebased.loc[:"2009-12-31"]
to_2024 = rebased.loc[:"2024-12-31"]

# where it stood at the end of 2025, and the first close above the record
end_of_2025 = rebased.loc["2025-12-31"]
change_in_2025 = prices.loc["2025-12-31"] / prices.loc["2024-12-31"] - 1
first_close_above_record = rebased.index[rebased["GE"] > 100][0]

lowest_close = prices["GE"].agg(["min", "idxmin"])
lows = rebased.loc[["2009-03-05", "2018-12-12", "2020-05-15", "2024-12-31"]]

# the same period with dividends reinvested
with_dividends = history["Adj Close"]["GE"]
with_dividends.index = with_dividends.index.astype(str)
total_return = with_dividends.loc["2024-12-31"] / with_dividends.loc["2000-08-28"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ge-shares" src="/assets/data/article-charts.json" label="Share price of General Electric and the S&P 500, daily closing prices with 28 August 2000 set to 100, to the end of 2009, of 2024 and of 2025" code=code_shares mcp="What were the daily closing prices of General Electric (GE) and the S&P 500 from 28 August 2000 to 31 December 2025 when 28 August 2000 is set to 100, on which day did General Electric close lowest, and when did it first close above 100 again?" %}

**On 31 December 2024 General Electric's shares stood at 58.0 with the record of 28 August 2000 at 100, a fall of 42.0%, and the S&P 500 stood at 388.5.** With the dividends reinvested, a shareholder of General Electric was 6.0% ahead after those 24 years.

The first fall ended on 5 March 2009 at 11.1, which is 88.9% below the record. The S&P 500 stood at 45.1 that day, so the market had halved and General Electric had lost almost nine-tenths. The shares then recovered to 54.9 by 19 July 2016, the year of the large buyback.

The second fall took them to 11.2 on 12 December 2018, a loss of 79.6% in less than two and a half years in which the S&P 500 rose. The shares that General Electric had bought back in 2016 had cost it more than four times that price. The third fall, in the first months of the Covid-19 pandemic, when airlines stopped flying, ended at 9.5 on 15 May 2020. That was the lowest close of the 24 years.

By then Culp was selling businesses to pay off debt, and debt fell to $38.0 billion at the end of 2021 from $94.5 billion two years before. On 9 November 2021 General Electric announced that it would split into three listed companies. GE HealthCare was handed to shareholders on 3 January 2023 and GE Vernova, the power and wind business, on 2 April 2024. What remained made jet engines and took the name GE Aerospace.

From the low of May 2020 to the end of 2024 the shares rose to 6.1 times their level, and they were not back at the record. The company that closed 2024 had $20.4 billion of debt and $125.8 billion of assets, against $822.4 billion of assets in 2008.

The record of August 2000 lasted 25 years. General Electric, by then the jet engine business alone, rose 84.7% in 2025 and first closed above it on 16 September of that year. On 31 December 2025 the shares stood at 107.1, which is 7.1% above the record, and the S&P 500 stood at 452.1.

## Then and Now: Siemens Split in Three at 0.7 Times Equity

Siemens, the German maker of trains, turbines, factory automation and medical scanners, was the closest European counterpart of General Electric, and it split itself in three in the same years. It listed its medical business, Siemens Healthineers, on 16 March 2018 and handed 55% of Siemens Energy, its power business, to its shareholders on 28 September 2020. Debt as a multiple of equity at both companies, and the debt and net income of Siemens:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SIE.DE", "GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2024-12-31", convert_currency=False)

balance = toolkit.get_balance_sheet_statement()
income = toolkit.get_income_statement()

# Siemens: fiscal years to 30 September, in billions of euros
debt = balance.loc[("SIE.DE", "Total Debt"), "2005":"2024"] / 1e9
equity = balance.loc[("SIE.DE", "Total Shareholder Equity"), "2005":"2024"] / 1e9
net_income = income.loc[("SIE.DE", "Net Income"), "2005":"2024"] / 1e9

debt_to_equity = balance.xs("Total Debt", level=1).loc[:, "2005":"2024"] / balance.xs("Total Shareholder Equity", level=1).loc[:, "2005":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="ge-then-now" src="/assets/data/article-charts.json" label="Debt as a multiple of shareholders' equity at Siemens and General Electric, and the debt, equity and net income of Siemens per fiscal year to 30 September, 2005 to 2024" code=code_then_now mcp="What were the total debt, the total shareholder equity and the net income of Siemens (SIE.DE) in euros in each fiscal year from 2005 to 2024, and how does its debt to equity compare with that of General Electric (GE)?" %}

**Siemens had debt of 0.71 times its shareholders' equity on 30 September 2018, the year it listed Healthineers, against 3.34 times at General Electric at the end of that year.** Its highest multiple between 2005 and 2024 was 1.22, in 2020, the year of the Siemens Energy spin-off, in which the equity fell by €11.7 billion.

Siemens made a profit in each of the 20 fiscal years from 2005 to 2024, including €4.0 billion in the year of the spin-off and €1.7 billion in the year to 30 September 2008. It could choose when to split and in which order. General Electric came to the same structure after it had sold what it could to pay its lenders, and Siemens Energy and GE Vernova, the two power businesses, both ended up as separate listed companies.

The two companies made much the same products, and the difference was on the liabilities side of the balance sheet. It decided how much room each had, much as [the cash on hand decided what Apple had to give up in 1997](/articles/apple-turnaround-1997). For an industrial company with a finance arm I would therefore read four lines next to the net income: debt as a multiple of equity, the debt due within a year against the equity, the return on assets next to the return on equity, and what is paid out against what is earned. At General Electric in 2007 the first was 4.45, the second was 1.69, and a return on equity of 19.2% stood on a return on assets of 2.7%. Those lines show how much of the profit depends on lenders renewing the debt, which at General Electric was almost half, but they cannot say when the lenders will stop.

### Data and method

**Source:** the annual income statements, balance sheets and cash flow statements of General Electric for 1990 to 2024 and of Siemens for the fiscal years 2005 to 2024, and the daily closing prices of the S&P 500 from 2000 to 2025, all from FinancialModelingPrep. The daily closing prices of General Electric from 2000 to 2025 are from Yahoo Finance. The dated events, the profit of GE Capital, the terms of the share sales of October 2008, the charges of 2018 and the dividends per share come from General Electric's reports and press releases filed with the SEC, listed under Further reading. The value of about $600 billion in August 2000 is from a [Bloomberg report](https://www.fa-mag.com/news/ge-s--500-billion-market-loss-is-like-erasing-facebook-41120.html){:target="_blank"}. The dates of the Siemens transactions come from the press releases of [Siemens Healthineers](https://www.siemens-healthineers.com/press/releases/pr-2018030202coen.html){:target="_blank"} and [Siemens](https://assets.new.siemens.com/siemens/assets/api/uuid:3f251b8e-9078-4f9c-b952-d48a8352ca78/HQCOPR202009276009EN.pdf){:target="_blank"}.

**How the series is built:** General Electric's fiscal year is the calendar year, and Siemens' ends on 30 September. Net income is the amount attributed to ordinary shareholders, and some years carry the restated figure of a later annual report. The balance sheet is that of the whole group, with GE Capital consolidated. The share price is adjusted for the 1-for-8 reverse split of 30 July 2021 and for the two spin-offs, and not for dividends, except in the one figure where I say so. The dividends per share in the text are the amounts as declared at the time.

**What I did to it:** debt is short-term and long-term borrowing together, and debt to equity divides it by the shareholders' equity without minority interests. Return on equity and return on assets are the net income of a year divided by the equity and the assets at the end of that year. Dividends and buybacks are the cash amounts of the cash flow statement with the sign turned. Both share price lines are set to 100 on 28 August 2000. Siemens' figures are converted to billions of euros. I left revenue out, because the revenue of later years is restated without the businesses that were sold and cannot be compared with the earlier years.

**Limits:** the statements do not split General Electric into its industrial part and GE Capital, so the share of GE Capital in the profit comes from the annual report and the leverage is that of the group. The buybacks leave out the exchange of GE shares for shares of Synchrony Financial in November 2015, in which no cash was paid and which retired $20.4 billion of shares. The spin-off adjustment assumes that the value of the new shares stayed in General Electric, which is one of several ways to treat it. The explanation I give for the smooth profit line is a reading and cannot be tested with annual numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** General Electric, "[Annual Report on Form 10-K for the fiscal year ended December 31, 2008](https://www.sec.gov/Archives/edgar/data/40545/000004054509000012/frm10k.htm){:target="_blank"}" (February 2009), with the earnings and borrowings of the financial services arm. General Electric, "[GE to Create Simpler, More Valuable Industrial Company by Selling Most GE Capital Assets](https://www.sec.gov/Archives/edgar/data/40545/000004054515000036/ge8kex99apr10.htm){:target="_blank"}" (press release, 10 April 2015), for the plan to sell GE Capital and the buyback of up to $50 billion. General Electric, "[Annual Report on Form 10-K for the fiscal year ended December 31, 2018](https://www.sec.gov/Archives/edgar/data/40545/000004054519000014/ge10-k2018.htm){:target="_blank"}" (February 2019), for the goodwill write-off, the insurance charge and the dividend.

{% include ft-charts-script.html %}
