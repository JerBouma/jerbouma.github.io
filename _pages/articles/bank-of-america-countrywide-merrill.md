---
title: "Bank of America Buys Countrywide and Merrill: Shares Fell 92%"
seo_title: "Bank of America, Countrywide and Merrill Lynch: The 2008 Deals"
date: 2034-06-06 15:00:00 +0200
last_modified_at: 2034-06-06
permalink: /articles/bank-of-america-countrywide-merrill
excerpt: "In 2008 Bank of America bought the largest US mortgage lender and then Merrill Lynch. Fourteen months after the first deal its shares had lost 92% of their value, and the mortgage bills kept coming until 2014."
description: "How Bank of America's 2008 purchases of Countrywide and Merrill Lynch hit its share price, profits and share count, and what the settlements cost until 2014."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 2008 Bank of America bought two of the companies the crisis was about to break. One made the loans at the heart of the housing bust, the other had packaged them into bonds."
cover:
  image: /assets/images/articles/bank-of-america-countrywide-merrill/cover.jpg
  alt: "An old mattress and a bed frame leaning against the wall of an empty house with a dry, overgrown lawn in front of it."
  credit: "Foreclosure, mortgage crisis, deserted house, Joguldi, August 2008, CC BY 2.0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Foreclosure_Deserted_House.jpeg"
  position: "50% 55%"
  creator: "Joguldi"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 11 January 2008 Bank of America agreed to buy Countrywide Financial for about $4 billion in its own shares. Countrywide had been the largest mortgage lender in the United States, and by then it was also the best-known name of the subprime bust: its loans were going bad and its funding was drying up. Bank of America, run by Ken Lewis, said the deal would make it the largest mortgage lender and servicer in the country.[^cw] Eight months later, on the weekend that Lehman Brothers failed, he agreed to buy Merrill Lynch as well.

What did two rescue deals in one year do to the bank that made them? Within fourteen months of the Countrywide agreement Bank of America's shares had lost 92% of their value, far more than the banks around it, and the mortgages it had bought kept producing settlements for six more years. That matters beyond one bank, because a buyer in a crisis takes on the losses nobody has counted yet. The figures are Bank of America's yearly accounts for 2005 to 2025 and its share price against the S&P 500 and an index of US banks from January 2008 to December 2025.

## Merrill Lynch Came on the Weekend of Lehman

When the Countrywide deal closed on 1 July 2008, Bank of America's own shares had fallen so far that the shares it paid with were worth only about three fifths of what they had been in January. In September the crisis reached Wall Street. Lehman Brothers could not find a buyer, and Merrill Lynch, the largest broker in the country, looked like the next to go. Over the weekend of 13 and 14 September Lewis agreed to buy it for $29 a share, paid in Bank of America shares, about $50 billion in all.[^ml] Lehman filed for bankruptcy on the Monday.

Merrill's losses grew through the autumn. In December Lewis told the Treasury he was thinking of walking away from the deal. The Treasury and the Federal Reserve pressed him to go on, and it closed on New Year's Day 2009. Two weeks later Bank of America reported a fourth-quarter loss at Merrill of about $15 billion, together with $20 billion of new government capital on top of the $25 billion it had received in October, and a government guarantee against losses on a large pool of its assets. The market drew its own conclusion:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAC", "^BKX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["BAC", "Benchmark", "^BKX"]]
close = close.loc["2008-01-10":]

# all = 100 on 10 January 2008, the last day before the Countrywide agreement
rebased = close / close.iloc[0] * 100
month_end = rebased.groupby(rebased.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="bac-price" src="/assets/data/article-charts.json" label="Share price of Bank of America against the S&P 500 and the KBW Bank Index, 10 January 2008 = 100, to 2014 and to 2025" code=code_price mcp="What were the daily closing prices of Bank of America (BAC), the KBW Bank Index (^BKX) and the S&P 500 (^GSPC) from Yahoo Finance from 10 January 2008 to 31 December 2025, each rebased to 100 on 10 January 2008?" %}

**On 6 March 2009 Bank of America's shares closed at $3.14, 92% below the day before it agreed to buy Countrywide.** The banks as a group had lost about three quarters of their value over the same time, and the S&P 500 about half. The worst days came right after the deals: a fifth of the bank's value went on the day Lehman failed, and in the week of the Merrill loss the shares fell by more than a third. The question for investors had become whether the losses of Merrill and Countrywide would use up the bank's capital.

The shares recovered with the market in 2009, then fell back below $5 in December 2011, when the mortgage cases were piling up. At the end of December 2025 they stood at $55, about two fifths above where they were before the Countrywide deal. The S&P 500 was almost five times as high, with dividends left out of both.

## The Mortgages Kept Sending Bills

Countrywide had sold most of its loans to investors, packaged into mortgage bonds, with promises about how good the loans were. When the loans failed, the buyers of those bonds, the government-backed mortgage companies Fannie Mae and Freddie Mac, and the government itself came to collect, and they collected from Bank of America. In June 2011 it agreed to pay $8.5 billion to the investors in hundreds of Countrywide bond trusts.[^bny] In August 2014 it agreed to pay $16.65 billion to the Justice Department and several states over mortgage bonds and loans sold by Bank of America, Countrywide and Merrill Lynch before the crisis, the largest civil settlement with a single company in American history.[^doj] Between them came a deal with Fannie Mae and many smaller ones. The profits show how long it lasted:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income as reported, before dividends on preferred shares, in billions of US dollars
net_income = income.loc["Net Income before Deductions", "2005":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="bac-income" src="/assets/data/article-charts.json" label="Net income of Bank of America per year, 2005 to 2015 and to 2025" code=code_income mcp="What was the yearly net income of Bank of America (BAC) from 2005 to 2025, based on the income statements of FinancialModelingPrep?" %}

**In the six years from 2009 to 2014 Bank of America earned about $27 billion in total, less than in its two best years before the crisis.** It made a loss in 2010, partly because of a write-down on its card business, and barely a profit in 2011, the year of the bond settlement. The dip in 2014 is the Justice Department. Only from 2015, when most of the mortgage cases were behind it, did profits return to the level of the years before the deals.

The bank had paid about $4 billion for Countrywide. Its legal bills for Countrywide's loans came to many times that, spread over six years and booked well after the deal. A buyer in a crisis takes that risk, because the price is low exactly when nobody can yet count what the seller did wrong. In 2025 Bank of America earned $30.5 billion, the most in its history.

## More Shares for the Same Bank

The deals also changed who owned the bank. Merrill was paid for in new shares, and when Bank of America repaid the government's $45 billion in December 2009, it raised much of the money by selling more shares.[^tarp] At the low point of the shares that meant selling a slice of the bank very cheaply:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# weighted average number of common shares per year, in billions
shares = income.loc["Weighted Average Shares", "2005":"2025"] / 1e9

# profit for common shareholders per share
earnings_per_share = income.loc["Net Income", "2005":"2025"] / income.loc["Weighted Average Shares", "2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="bac-shares" src="/assets/data/article-charts.json" label="Average number of shares of Bank of America per year, 2005 to 2015 and to 2025" code=code_shares mcp="What was the yearly weighted average number of shares of Bank of America (BAC) from 2005 to 2025, based on the income statements of FinancialModelingPrep?" %}

**The number of shares grew from about 4.6 billion in 2008 to about 10.7 billion in 2012.** Each old share owned less than half as much of the bank as before. Bank of America has bought many of them back since 2015, but at the end of 2025 there were still about 7.4 billion, more than half again the number before Merrill.

This is why a record profit was not a record for shareholders. Profit for common shareholders per share was about $3.95 in 2025, still below the $4.66 of 2006, when the bank earned a third less in total. Ken Lewis left at the end of 2009 and Brian Moynihan, who took over on 1 January 2010, spent most of his first five years settling the cases.

## Then and Now: UBS Paid Little for Credit Suisse

Fifteen years later another bank was asked to buy a failing rival over a weekend. On Sunday 19 March 2023, with the Swiss government and central bank behind the talks, UBS agreed to buy Credit Suisse for about CHF 3 billion in its own shares, a fraction of what Credit Suisse's own accounts said it was worth.[^ubs] As with Merrill, the seller's problems were known only in part, and its legal cases came with it. The terms were different: UBS paid far less than the value in Credit Suisse's books, and it had protection against part of the losses. Investors liked the terms:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBSG.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-03-01", end_date="2025-12-31", benchmark_ticker="^SSMI", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["UBSG.SW", "Benchmark"]].dropna()
close = close.loc["2023-03-17":]

# both = 100 on 17 March 2023, the last trading day before the agreement
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bac-then-now" src="/assets/data/article-charts.json" label="Share price of UBS against the SMI, 17 March 2023 = 100, to 30 December 2025" code=code_then_now mcp="What were the daily closing prices of UBS Group (UBSG.SW) and the SMI (^SSMI) from Yahoo Finance from 17 March 2023 to 31 December 2025, each rebased to 100 on 17 March 2023?" %}

**By 30 December 2025 UBS's shares had more than doubled since the Friday before the deal, against a rise of a quarter for the Swiss market.** Because it paid so much less than Credit Suisse's book value, UBS booked a gain that made 2023 its most profitable year, with a net profit of about $28 billion. In 2024, with the costs of merging the two banks, it earned about $5 billion. Credit Suisse's old cases went on costing money, but they came out of a business bought cheaply enough to absorb them.

Both banks bought a rival in a panic, and both took on losses that were not yet known. The difference was in the price. Bank of America paid Merrill's shareholders far more than their shares had been worth the Friday before, and it bought Countrywide before anyone knew what its loans would cost, so every later bill came out of its own shareholders. UBS paid so little that the gain covered the surprises. For a deal like these I would look first at the price against the seller's book value, and then at who carries the legal cases from the years before the sale.

[^cw]: [Bank of America, press release on the agreement to buy Countrywide Financial, 11 January 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/25191/000089882208000052/exhibit991.htm){:target="_blank"}
[^ml]: [Bank of America, current report on Form 8-K on the agreement to buy Merrill Lynch, 15 September 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000070858/000089882208000889/body8k.htm){:target="_blank"}
[^bny]: [Bank of America, quarterly report on Form 10-Q for the second quarter of 2011, on the BNY Mellon settlement (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000070858/000095012311072937/g27236e10vq.htm){:target="_blank"}
[^doj]: [US Department of Justice, "Bank of America to Pay $16.65 Billion in Historic Justice Department Settlement for Financial Fraud Leading up to and During the Financial Crisis", 21 August 2014](https://www.justice.gov/opa/pr/bank-america-pay-1665-billion-historic-justice-department-settlement-financial-fraud-leading){:target="_blank"}
[^tarp]: [US Treasury, "Treasury Receives $45 Billion in Repayments from Wells Fargo and Bank of America", press release, December 2009](https://home.treasury.gov/news/press-releases/tg436){:target="_blank"}
[^ubs]: [UBS, "UBS to acquire Credit Suisse", press release, 19 March 2023](https://www.ubs.com/global/en/media/display-page-ndp/en-20230319-tree.html){:target="_blank"}

### Data and method

**Source:** yearly income statements of Bank of America (BAC) for 2005 to 2025 and of UBS Group (UBS) for 2020 to 2025, from FinancialModelingPrep; daily closing prices of Bank of America, the KBW Bank Index (^BKX) and the S&P 500 (^GSPC) from 10 January 2008 to 31 December 2025, and of UBS Group in Zurich (UBSG.SW) and the SMI (^SSMI) from 17 March 2023 to 30 December 2025, from Yahoo Finance. The terms of the deals, the settlements and the repayment of the government's capital are from the filings and press releases in the sources.

**How the series is built:** net income is the reported figure before dividends on preferred shares; the profit for common shareholders per share divides net income after those dividends by the weighted average number of common shares, without options and convertibles. Countrywide is in the accounts from 1 July 2008 and Merrill Lynch from 1 January 2009. Prices leave out dividends.

**What I did to it:** the share prices are rebased to 100 on 10 January 2008, the last trading day before the Countrywide agreement, and on 17 March 2023 for UBS; the long tab of the first chart uses month-end closes on a log scale. Bank of America closed at $39.30 on 10 January 2008, $23.81 on 1 July 2008, $3.14 on 6 March 2009, $4.99 on 19 December 2011 and $55.00 on 31 December 2025. On 6 March 2009 it stood at 8.0, the KBW Bank Index at 22.2 and the S&P 500 at 48.1 (10 January 2008 = 100); on 31 December 2025 at 139.9, 196.0 and 482.0. It fell 21.3% on 15 September 2008, 13.7% on 16 January 2009 and 29.0% on 20 January 2009. Net income was $21.13 billion in 2006, $4.01 billion in 2008, $6.28 billion in 2009, a loss of $2.24 billion in 2010, $1.45 billion in 2011, $4.19 billion in 2012, $11.43 billion in 2013, $5.52 billion in 2014 (as restated), $15.91 billion in 2015 and $30.51 billion in 2025; the total for 2009 to 2014 was $26.6 billion. The weighted average number of shares was 4.59 billion in 2008, 10.75 billion in 2012 and 7.36 billion in 2025, and profit for common shareholders per share $4.66 in 2006 and $3.95 in 2025. UBS closed at CHF 17.11 on 17 March 2023 and CHF 36.96 on 30 December 2025 (216.0, against 125.0 for the SMI); its net income was $27.85 billion in 2023, $5.08 billion in 2024 and $7.77 billion in 2025.

**Limits:** the accounts don't separate what Countrywide and Merrill cost from the rest of the bank, and the settlements were booked as provisions over several years, so the cost of the deals is read from the timing of the totals rather than added up. Part of the weakness of 2010 and 2011 came from the card business and from new rules after the crisis. That the deals explain most of the gap between Bank of America and other banks is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the Financial Crisis Inquiry Commission (2011), [*The Financial Crisis Inquiry Report*](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}, on Countrywide, Merrill Lynch and the mortgage bonds behind the crisis; [The US Housing Bubble of 2008](/articles/us-housing-bubble-2008), on the house prices that broke the loans; and [Citigroup's 2008 Bailout](/articles/citigroup-2008-bailout), a bank the government rescued directly.

{% include ft-charts-script.html %}
