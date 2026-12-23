---
title: "AB InBev's Debt-Fuelled Deals: Beer Bought on Borrowed Money"
seo_title: "AB InBev, Anheuser-Busch and SABMiller: Debt, Dividend and Shares"
date: 2032-03-30 15:00:00 +0200
last_modified_at: 2032-11-23
permalink: /articles/ab-inbev-sabmiller-debt
excerpt: "AB InBev borrowed to buy Anheuser-Busch in 2008 and SABMiller in 2016. After the second deal its net debt passed $110 billion, the dividend was halved, and by the end of 2025 the shares stood at about half their level on the day SABMiller was bought."
description: "AB InBev's purchases of Anheuser-Busch (2008) and SABMiller (2016): net debt, revenue, the 2018 dividend cut and the share price against the Euro Stoxx 50 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A Belgian-Brazilian brewer bought the maker of Budweiser in the middle of the financial crisis and paid back much of the loans within three years. Eight years later it tried the same trick on a far larger scale."
cover:
  image: /assets/images/articles/ab-inbev-sabmiller-debt/cover.jpg
  alt: "A large hall with iron pillars and a wooden roof, where women in long skirts sit at rows of wooden tables packing beer bottles into crates, with bottling machines on the right."
  credit: "Anheuser-Busch, St. Louis, bottling department, colour postcard, around 1910, Missouri History Museum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Anheuser-Busch,_St._Louis_Bottling_Department._Capacity_800,000_Bottles_Daily_(interior_view).jpg"
  position: "50% 55%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of Sunday 13 July 2008 the board of Anheuser-Busch, the St. Louis brewer of Budweiser that the Busch family had run since the nineteenth century, agreed to sell the company to InBev for $70 a share in cash, about $52 billion in total. InBev was a Belgian-Brazilian brewer known for cutting costs hard. Its chief executive, Carlos Brito, had come up under the Brazilian investors Jorge Paulo Lemann, Marcel Telles and Carlos Alberto Sicupira, who were among its largest shareholders. A few weeks earlier the American company had turned down an offer of $65 a share.[^ab]

What happens to a company that buys its largest rivals with borrowed money? AB InBev did it twice. The first time, it paid back much of the loans within three years and the shares did well. The second time, with SABMiller in 2016, the debt was about twice as large, sales hardly grew in the years that followed, and by the end of 2025 the shares were worth about half of what they had been on the day the deal was completed. The figures come from AB InBev's accounts from 2004 to 2025 and its share price in Brussels from July 2008 to the end of 2025.

## A $52 Billion Purchase in the Middle of a Crisis

InBev had itself been formed by a merger in 2004, when Interbrew, the Belgian brewer of Stella Artois, joined with AmBev, the largest brewer in Brazil. Buying Anheuser-Busch gave it about half of the American beer market and Budweiser, one of the best-known brands in the world. The timing was bad. Two months after the agreement Lehman Brothers collapsed, and banks stopped lending to almost anyone. InBev had signed its loans before that happened, and on 18 November 2008 it completed the purchase, financed with a $45 billion bank loan, and renamed itself Anheuser-Busch InBev.[^close2008] It ended the year owing far more than it ever had:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ABI.BR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance_sheet = toolkit.get_balance_sheet_statement()

# net debt (borrowing minus cash) in billions of dollars, 2004 to 2025
net_debt = balance_sheet.loc["Net Debt"].astype(float) / 1e9
net_debt = net_debt.loc["2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="abi-debt" src="/assets/data/article-charts.json" label="Net debt of AB InBev in billions of dollars, 2004 to 2025" code=code_debt mcp="What was the net debt of AB InBev (ABI.BR) at the end of each year from 2004 to 2025, in US dollars, from FinancialModelingPrep?" %}

**AB InBev's net debt rose about sevenfold in 2008, from about $8 billion to $59 billion.** Net debt is what a company has borrowed minus the cash it holds. The new owners did what they had promised the banks. They sold Anheuser-Busch's theme parks and its breweries in South Korea and Central Europe. Next to that, they closed offices, cut jobs in St. Louis and used the cash that was left to pay down the loans. By the end of 2011 net debt was down to about $35 billion.

That record gave AB InBev the trust of lenders and shareholders. In 2013 it bought the rest of Grupo Modelo, the Mexican brewer of Corona, in which Anheuser-Busch had long owned a large stake. The debt rose again, but only slightly, and stayed at a level the company could carry.

## Twice the Debt, Hardly More Sales

In September 2015 AB InBev made an approach to SABMiller, the second-largest brewer in the world. SABMiller had grown out of South African Breweries, owned brands from Peroni to Grolsch and was strong in Africa and Latin America. After several raised offers the two sides agreed a price in October 2015, and on 10 October 2016 AB InBev completed a purchase that valued SABMiller at about £79 billion, more than $100 billion.[^sab] To get the deal past competition authorities, it sold SABMiller's share of MillerCoors in the United States to Molson Coors and several of its European beers to Asahi. Net debt went from about $43 billion to $114 billion. The question was whether the larger company would earn enough to carry that. The usual measure of those earnings is EBITDA, the yearly profit before interest, tax, depreciation and amortisation, which is roughly the cash the business brings in before paying for its loans and investment. The first full year with SABMiller lifted sales, and then they stalled:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ABI.BR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income_statement = toolkit.get_income_statement()

# revenue and EBITDA in billions of dollars, 2004 to 2025
revenue_ebitda = income_statement.loc[["Revenue", "EBITDA"]].astype(float) / 1e9
revenue_ebitda = revenue_ebitda.loc[:, "2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="abi-revenue" src="/assets/data/article-charts.json" label="Revenue and EBITDA of AB InBev in billions of dollars, 2004 to 2025" code=code_revenue mcp="What were the revenue and the EBITDA of AB InBev (ABI.BR) for each year from 2004 to 2025, in US dollars, from FinancialModelingPrep?" %}

**Revenue went from about $55 billion in 2017, the first full year with SABMiller, to $59 billion in 2025, a rise of less than a tenth in eight years.** The Anheuser-Busch purchase had been followed by years of growing sales. This time the company had paid for growth in Africa and Latin America, where beer sales were expected to grow fastest, but that beer is sold in rand, pesos and reais. Those currencies fell against the dollar, while AB InBev reports in dollars and owed most of its debt in dollars and euros. So the same amount of beer brought in fewer dollars to pay the loans with.

## A Halved Dividend and Shares Worth Half

A common way to judge a company's debt is to compare it with its EBITDA. In 2017 AB InBev's net debt was about five times its EBITDA. The company aimed to bring that down to twice its EBITDA, and its shares had been falling since late 2015:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ABI.BR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-07-01", end_date="2025-12-31", benchmark_ticker="^STOXX50E", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["ABI.BR", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 11 July 2008, the last trading day before the Anheuser-Busch agreement
rebased = close.loc["2008-07-11":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="abi-price" src="/assets/data/article-charts.json" label="Share price of AB InBev against the Euro Stoxx 50, 11 July 2008 = 100, 2008 to 2025" code=code_price mcp="What were the daily closing prices of AB InBev (ABI.BR) and the Euro Stoxx 50 (^STOXX50E) from 11 July 2008 to 31 December 2025?" %}

On 25 October 2018 AB InBev halved its dividend so that more of its cash could go to paying back debt, and the shares fell about 10% that day.[^dividend] **From their record in November 2015 to the end of 2019, before the pandemic, AB InBev's shares lost about two fifths of their value, while the Euro Stoxx 50 rose.** After the Anheuser-Busch purchase the shares had gone up more than fourfold. This time investors judged the deal to be expensive and expected it to take years to pay off.

Then the pandemic closed bars and restaurants around the world, and in March 2020 the shares had fallen to about a quarter of their record. AB InBev cut its dividend again and completed the sale of its Australian brewer, Carlton & United, to Asahi for about $11 billion, which went almost entirely into paying down debt.[^cub]

By the end of 2025 net debt was about $61 billion, a little over half its peak and about three times EBITDA. The shares stood at roughly half their level on the day SABMiller was bought, while the Euro Stoxx 50 had almost doubled over the same years.

## Then and Now: Takeda and Shire

Takeda, the largest drug maker in Japan, made the same kind of bet. In March 2018 it said it was considering an offer for Shire, a drug maker listed in London with a large business in rare diseases. In January 2019 it completed the purchase for about ¥6.2 trillion, the largest purchase of a foreign company by a Japanese company to that date.[^takeda] It paid partly in new shares and partly in cash, most of it borrowed. In the financial year to March 2019 Takeda's net debt went from about ¥0.7 trillion to ¥5.4 trillion:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["4502.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-03-01", end_date="2024-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["4502.T", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 27 March 2018, before Takeda said it was considering an offer for Shire
rebased = close.loc["2018-03-27":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="abi-then-now" src="/assets/data/article-charts.json" label="Share price of Takeda against the Nikkei 225, 27 March 2018 = 100, 2018 to 2024" code=code_then_now mcp="What were the daily closing prices of Takeda (4502.T) and the Nikkei 225 (^N225) from 27 March 2018 to 31 December 2024?" %}

**At the end of 2024 Takeda's shares were about a quarter below where they had been before it went after Shire, while the Nikkei 225 had almost doubled.** Takeda sold parts of its business and brought its debt down, but at the end of March 2025 net debt was still about ¥4.9 trillion, more than six times what it had been before the deal.

Both companies bought a rival with loans that were large next to what they earned, and in both cases the years after went to paying those loans back. For a company that borrows for a large purchase, I would watch its net debt against its EBITDA, the currencies its sales come in compared with the currencies it owes its debt in, and whether the dividend still fits in the cash that is left.

[^ab]: [NPR, "Anheuser-Busch Agrees To InBev's Buyout Offer", 14 July 2008](https://www.npr.org/2008/07/14/92510370/anheuser-busch-agrees-to-inbevs-buyout-offer){:target="_blank"}
[^close2008]: [BevNET, "InBev Completes Acquisition of Anheuser-Busch", 19 November 2008](https://www.bevnet.com/news/2008/11-19-2008-ab_inbev_complete_acquisition.asp){:target="_blank"}
[^sab]: [BeverageDaily, "AB InBev completes takeover of SABMiller", 11 October 2016](https://www.beveragedaily.com/Article/2016/10/11/AB-InBev-completes-takeover-of-SABMiller){:target="_blank"}
[^dividend]: [Reuters (via Business Standard), "AB InBev halves dividend as beer sales notch up", 25 October 2018](https://www.business-standard.com/article/reuters/ab-inbev-halves-dividend-as-beer-sales-notch-up-118102500384_1.html){:target="_blank"}
[^cub]: [BeverageDaily, "AB InBev completes sale of Carlton & United Breweries to Asahi", 1 June 2020](https://www.beveragedaily.com/Article/2020/06/01/AB-InBev-completes-sale-of-Carlton-United-Breweries-to-Asahi){:target="_blank"}
[^takeda]: [The Japan Times, "Takeda completes buyout of Shire to become top 10 global pharmaceutical firm", 8 January 2019](https://www.japantimes.co.jp/news/2019/01/08/business/corporate-business/takeda-completes-buyout-shire-become-top-10-global-pharmaceutical-firm/){:target="_blank"}

### Data and method

**Source:** AB InBev's (ABI.BR) yearly accounts for 2004 to 2025 and its daily closing prices in Brussels from 11 July 2008 to 30 December 2025, with the Euro Stoxx 50 (^STOXX50E), are from FinancialModelingPrep. So are Takeda's (4502.T) yearly accounts and its daily closing prices from 27 March 2018 to 30 December 2024, with the Nikkei 225 (^N225). The offers, the loans, the dividend cut and the sales of businesses follow the sources above.

**How the series is built:** AB InBev has reported in dollars since 2009 and its financial year is the calendar year; InBev's earlier years, reported in euros, are in dollars as FinancialModelingPrep gives them. Anheuser-Busch counts from 18 November 2008 and SABMiller from 10 October 2016. Net debt is total debt minus cash. EBITDA includes one-off costs and gains, so it is lifted in 2013 by a gain of about $6.4 billion on the Grupo Modelo stake AB InBev already held, and lowered in 2016 by the costs of the SABMiller deal and in 2020 by the pandemic. Takeda's financial year ends on 31 March. Prices are without dividends and as adjusted by FinancialModelingPrep for changes in the number of shares.

**What I did to it:** net debt was $8.4 billion at the end of 2007, $58.9 billion at the end of 2008, $34.8 billion at the end of 2011, $42.5 billion at the end of 2015, $114.2 billion at the end of 2016 and $61.4 billion at the end of 2025. Net debt to EBITDA was 5.4 in 2017 and 2.9 in 2025; I leave out 2008 and 2016, when EBITDA holds only a few weeks of the company that was bought. Revenue was $54.86 billion in 2017 and $59.32 billion in 2025. Dividends paid were $9.28 billion in 2017 and $1.80 billion in 2020. The shares fell 10.4% on 25 October 2018, while the Euro Stoxx 50 rose 1.1%. Their record close was €123.25 on 26 November 2015, 443.0 against 109.4 for the index (11 July 2008 = 100); on 31 December 2019 they stood at €72.71 (261.4 against 117.2), their lowest close of 2020 was €30.97 on 18 March, and on 30 December 2025 they closed at €54.92 (197.4 against 181.3). From the close of 10 October 2016 to 30 December 2025 the shares fell 51.5% and the Euro Stoxx 50 rose 90.9%. Takeda's net debt was ¥0.74 trillion at 31 March 2018, ¥5.38 trillion at 31 March 2019 and ¥4.85 trillion at 31 March 2025; on 30 December 2024 its shares stood at 74.1 and the Nikkei 225 at 187.1 (27 March 2018 = 100). The price charts show the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, in dollars for a company that sells in dozens of currencies, so part of every change in revenue and debt is the exchange rate. Prices are without dividends, which AB InBev paid every year, so a shareholder's total return was higher than the price alone shows. A share price moves with the market, beer volumes and currencies as much as with the debt, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** AB InBev's [annual report on Form 20-F for 2016](https://www.sec.gov/Archives/edgar/data/0001668717/000119312517092177/d259136d20f.htm){:target="_blank"}, the first after the SABMiller purchase, which sets out how the deal was paid for and the businesses that were sold, and its [2013 financial report](https://www.ab-inbev.com/content/dam/universaltemplate/ab-inbev/investors/reports-and-filings/annual-and-hy-reports/2013/ABI_AR13_EN_Financials.pdf){:target="_blank"}, with the Grupo Modelo purchase and the revaluation of the stake it already held.

{% include ft-charts-script.html %}
