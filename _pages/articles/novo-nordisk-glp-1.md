---
title: "Ozempic and Novo Nordisk: Sales Nearly Tripled, Same Margin"
seo_title: "Novo Nordisk, Ozempic and Wegovy: Sales, Margins and Shares"
date: 2032-01-06 15:00:00 +0100
last_modified_at: 2032-08-31
permalink: /articles/novo-nordisk-glp-1
excerpt: "Ozempic and Wegovy nearly tripled Novo Nordisk's sales from 2017 to 2025 and made it Europe's most valuable company in 2023. Its operating margin hardly moved. The extra cash went into factories, and after it bought three more plants in 2024, Novo Nordisk ended 2025 with about DKK 100 billion of net debt."
description: "Novo Nordisk and the GLP-1 drugs Ozempic and Wegovy, 2017 to 2025: revenue, margins, cash flow, factory spending, net debt and the market value that passed LVMH."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A Danish insulin maker found that its diabetes injection also made people lose weight. Demand outran anything it could produce, and the company had to rebuild itself around making enough of it."
cover:
  image: /assets/images/articles/novo-nordisk-glp-1/cover.jpg
  alt: "White and red lorries parked at the loading bays of a long grey factory hall with green windows under its roof, next to a brick building, with a lawn and an empty yard in front under a clear blue sky."
  credit: "Novo Nordisk, Hillerød, 2024, photo by Toxophilus, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Novo_Nordisk,_Hiller%C3%B8d,_2024.jpg"
  position: "50% 60%"
  creator: "Toxophilus"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 8 August 2023 Novo Nordisk published the first results of a trial with more than 17,000 people who were overweight and had heart disease. Those who took its weight-loss injection Wegovy had a fifth fewer heart attacks, strokes and deaths from heart disease than those on a dummy injection. Novo Nordisk's shares rose about 17% that day.[^select] Three weeks later the Danish company was worth more than LVMH, the French luxury goods group, which made it the most valuable company in Europe.[^lvmh]

What did a weight-loss drug do to the business of a company that had sold insulin for a century? Its sales nearly tripled between 2017 and 2025, while the share of each krone it kept as profit hardly changed. Much of the extra cash went into factories, and buying three more plants in 2024 left it owing far more than it held in cash. The figures are Novo Nordisk's accounts from 2010 to 2025, with its market value and share price from 2017. Those for its rival Eli Lilly also run to 2025.

## An Insulin Maker With a Weekly Injection

Novo Nordisk goes back to the 1920s, when the Danish Nobel laureate August Krogh brought the method for making insulin home from Canada. Two Danish insulin makers, Novo and Nordisk, grew out of that work and merged in 1989. For most of its history it was a steady business: millions of people with diabetes need their insulin every day, and only a handful of companies make it.

The growth came from a newer kind of medicine, the GLP-1 drugs. They copy a hormone from the gut that makes the body release insulin after a meal, slows down the stomach and makes people feel full sooner. Novo Nordisk sold a daily GLP-1 injection, Victoza, from 2010. Its successor, a drug called semaglutide, only had to be taken once a week. It was approved in the United States as Ozempic in December 2017, and after a few slow years revenue took off:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOVO-B.CO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue in billions of Danish kroner per year
revenue = toolkit.get_income_statement().loc["Revenue"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="nvo-revenue" src="/assets/data/article-charts.json" label="Revenue of Novo Nordisk in billions of Danish kroner, 2010 to 2025" code=code_revenue mcp="What was the yearly revenue of Novo Nordisk (NOVO-B.CO) in Danish kroner from 2010 to 2025, from FinancialModelingPrep?" %}

**Novo Nordisk's revenue went from about DKK 112 billion in 2017 to DKK 309 billion in 2025, almost three times as much.** Ozempic alone sold for about DKK 120 billion in 2024, some 40% of the total.[^ar2024] Nearly all of the growth came before 2025, a year in which revenue rose by only about 6%.

## Wegovy Sold Faster Than It Could Be Made

Doctors had noticed early on that patients on these drugs lost weight. Novo Nordisk tested semaglutide at a higher dose for that purpose, and in June 2021 the US regulator approved it as Wegovy, the first new medicine for weight management since 2014.[^wegovy] Within six months the company had to warn that it could not supply enough. A contract manufacturer that filled the syringes for the US pens had stopped delivering because of problems in its production, and Novo Nordisk did not expect to meet American demand in the first half of 2022.[^supply] Shortages of one dose or another kept coming back for several years.

A company that sells so much more of a medicine it already makes might be expected to keep a much larger share of every krone as profit. Novo Nordisk kept about the same share as before:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOVO-B.CO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().astype(float)

# gross and operating profit as a share of revenue
gross_margin = income.loc["Gross Profit"] / income.loc["Revenue"]
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="nvo-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Novo Nordisk, 2010 to 2025" code=code_margins mcp="What were the yearly gross margin and operating margin of Novo Nordisk (NOVO-B.CO) from 2010 to 2025?" %}

The operating margin is what is left of each krone of sales after paying for making the drugs, research, marketing and running the company. **Novo Nordisk's operating margin stayed between about 42% and 44% of revenue from 2017 to 2024.** Novo Nordisk was already very profitable before Wegovy, because a medicine costs little to make once it has been found. The new sales also came with more spending on research, on selling the drugs in more countries and on building up production.

The gross margin is what is left after paying only for making the drugs. It tells the same story until 2025, when it fell from about 85% to 81%. That was the first full year with three large factories that Novo Nordisk had bought, and my reading is that this was the cost of running them. The data shows the timing, not the cause.

## The Cash Went Into Factories

What did change was where the money went. Making semaglutide is slow: the medicine is grown in yeast, purified and then filled into pens, and every step needs factories that take years to build. In November 2023 Novo Nordisk announced more than DKK 42 billion for new production in Kalundborg, the Danish town with its largest factory.[^kalundborg] Three months later it agreed to buy three filling plants in Italy, Belgium and the United States for $11 billion. This was part of a larger deal in which Novo Holdings, the investment arm of the foundation that controls Novo Nordisk, bought the contract manufacturer Catalent.[^catalent] The purchase was completed in December 2024, and that year the money going out was far more than the money coming in:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOVO-B.CO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().astype(float) / 1e9
balance = toolkit.get_balance_sheet_statement().astype(float) / 1e9

# billions of Danish kroner per year; spending shown as positive numbers
operating_cash_flow = cash_flow.loc["Cash Flow from Operations"]
factories_and_acquisitions = -cash_flow.loc["Capital Expenditure"] - cash_flow.loc["Acquisitions"].clip(upper=0)
dividends_and_buybacks = -cash_flow.loc["Dividends Paid"] - cash_flow.loc["Common Stock Purchased"]
net_debt = balance.loc["Net Debt"]
```
{% endcapture %}
{% include ft-chart.html id="nvo-cash" src="/assets/data/article-charts.json" label="Operating cash flow, spending on factories and acquisitions, dividends and buybacks, and net debt of Novo Nordisk in billions of Danish kroner, 2015 to 2025" code=code_cash mcp="What were the yearly cash flow from operations, capital expenditure, acquisitions, dividends paid, common stock purchased and net debt of Novo Nordisk (NOVO-B.CO) in Danish kroner from 2015 to 2025?" %}

**Novo Nordisk spent about DKK 60 billion on factories and equipment in 2025, almost ten times as much as in 2021 and about a fifth of its revenue.** Up to 2023 the cash from its business was largely enough to pay for the new factories, a rising dividend and buying back its own shares, as it had been for years. In 2024 the Catalent plants came on top of that, and Novo Nordisk borrowed about DKK 70 billion to pay for them. At the end of 2017 it had still held more cash than it owed. By the end of 2025 its debt was about DKK 100 billion larger than its cash, and it had all but stopped buying back shares.

For a business like this, I think, that was the real cost of the boom. The patients were there and the profit per pen stayed high, but every extra pen first needed factory space, paid for years before the sales came in.

## Europe's Most Valuable Company

Novo Nordisk's shares had been rising since Ozempic came out. The heart trial added the hope that health insurers and governments, which often refused to pay for a weight-loss drug, would pay for one that also protected the heart. After passing LVMH the shares kept rising for almost another year:

{% capture code_value %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOVO-B.CO", "MC.PA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# daily market value in Danish kroner (Novo Nordisk) and euros (LVMH)
market_cap = toolkit.ratios.get_market_cap(show_daily=True)
market_cap.index = market_cap.index.astype(str)

# exchange rates: Danish kroner per US dollar and US dollars per euro
currencies = Toolkit(["DKK=X", "EURUSD=X"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="YahooFinance")
rates = currencies.get_historical_data()["Close"]
rates.index = rates.index.astype(str)
rates = rates.reindex(market_cap.index).ffill()

# market value in billions of US dollars
novo_nordisk = market_cap["NOVO-B.CO"] / rates["DKK=X"] / 1e9
lvmh = market_cap["MC.PA"] * rates["EURUSD=X"] / 1e9

# share price against the OMX Copenhagen 25, 29 December 2017 = 100
prices = Toolkit(["NOVO-B.CO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", benchmark_ticker="^OMXC25", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["NOVO-B.CO", "Benchmark"]].dropna()
close.index = close.index.astype(str)
rebased = close.loc["2017-12-29":] / close.loc["2017-12-29"] * 100
```
{% endcapture %}
{% include ft-chart.html id="nvo-value" src="/assets/data/article-charts.json" label="Market value of Novo Nordisk and LVMH in billions of US dollars, and the share price of Novo Nordisk against the OMX Copenhagen 25, 2017 to 2025" code=code_value mcp="What was the daily market cap of Novo Nordisk (NOVO-B.CO) and LVMH (MC.PA) in US dollars from 2017 to 2025, and what were the closing prices of Novo Nordisk and the OMX Copenhagen 25 (^OMXC25) on 29 December 2017, 25 June 2024 and 30 December 2025?" %}

**From the end of 2017 to its record on 25 June 2024 Novo Nordisk's share price rose about sixfold, while the main Danish share index rose by about three quarters.** At its peak the company was worth about $665 billion.

It did not stay that high. Eli Lilly's rival drug won patients in the United States, a new obesity drug disappointed in a trial in December 2024, and in 2025 Novo Nordisk lowered its forecast and replaced its chief executive. On 30 December 2025 it was worth about $230 billion, about a third of what it had been worth at the peak and once again less than LVMH. I wrote about that fall, and why a high valuation can come down while profits keep growing, in the article on [Coca-Cola's 1998 peak](/articles/coca-cola-1998-peak). The business itself was still larger than ever. In 2025 Novo Nordisk kept about a third of its sales as net profit.

## Then and Now: Eli Lilly and Mounjaro

Eli Lilly went through the same thing a few years later, with a medicine of its own. Its tirzepatide, which acts on GLP-1 and a second gut hormone, was approved for diabetes as Mounjaro in May 2022 and for weight loss as Zepbound in November 2023. Lilly's revenue more than doubled from 2021 to 2025, from about $28 billion to $65 billion, and on 21 November 2025 it became the first drug maker to be valued at $1 trillion:[^lilly]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["LLY", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both set to 100 at their close on 31 December 2021
rebased = close.loc["2021-12-31":] / close.loc["2021-12-31"] * 100

# revenue, operating margin and capital expenditure, 2021 to 2025
statements = Toolkit(["LLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().astype(float)
revenue = income.loc["Revenue"] / 1e9
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
capital_expenditure = -statements.get_cash_flow_statement().loc["Capital Expenditure"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="nvo-then-now" src="/assets/data/article-charts.json" label="Share price of Eli Lilly against the S&P 500, 31 December 2021 = 100, 2022 to 2025" code=code_then_now mcp="What were the daily closing prices of Eli Lilly (LLY) and the S&P 500 (^GSPC) from 31 December 2021 to 31 December 2025?" %}

**Eli Lilly's share price rose almost fourfold from the end of 2021 to the end of 2025, against a rise of about 44% for the S&P 500.** Unlike Novo Nordisk's, Lilly's operating margin did rise with the new sales, from about 22% in 2021 to 46% in 2025, partly because it started from a lower level. Its spending on factories went up almost fourfold over the same years.

Both companies show the same mechanism. A new kind of drug that works for a very common condition turns a steady drug maker into one of the largest companies in its market within a few years. After that, its sales are held back less by demand than by how fast it can build factories. For a company in that position, the numbers I would watch are spending on factories as a share of revenue and net debt next to sales growth: they show how much of the boom is still being paid for in advance.

[^select]: [CNBC, "Novo Nordisk shares pop after key trial data shows Wegovy cuts risk of heart attack or stroke by 20%", 8 August 2023](https://www.cnbc.com/2023/08/08/wegovy-novo-nordisk-shares-pop-after-trial-data-exceeds-expectations.html){:target="_blank"}
[^lvmh]: [Fortune, "Weight loss drugs are such big sellers now that Ozempic's maker has overtaken LVMH as Europe's most valuable company", 1 September 2023](https://fortune.com/2023/09/01/ozempic-novo-nordisks-lvmh-most-valuable-european-company/){:target="_blank"}
[^ar2024]: [Novo Nordisk, Annual Report 2024, "Financials"](https://annualreport.novonordisk.com/2024/strategic-aspirations/financials.html){:target="_blank"}
[^wegovy]: [US Food and Drug Administration, "FDA Approves New Drug Treatment for Chronic Weight Management, First Since 2014", 4 June 2021](https://content.govdelivery.com/accounts/USFDA/bulletins/2e2adc7){:target="_blank"}
[^supply]: [Novo Nordisk, "Novo Nordisk announces supply challenges for Wegovy in the US", 17 December 2021](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=92023){:target="_blank"}
[^kalundborg]: [Novo Nordisk, "Novo Nordisk invests more than 42 billion Danish kroner in expansion of manufacturing facilities in Kalundborg, Denmark", 10 November 2023](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166342){:target="_blank"}
[^catalent]: [Novo Nordisk, "Novo Nordisk to acquire three fill-finish sites from Novo Holdings A/S in connection with the Catalent, Inc. transaction", 5 February 2024 (form 6-K, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/353278/000117184324000577/f6k_020524.htm){:target="_blank"}
[^lilly]: [Al Jazeera, "Eli Lilly becomes first pharma firm to join $1 trillion club", 21 November 2025](https://www.aljazeera.com/economy/2025/11/21/eli-lilly-becomes-first-pharma-firm-to-join-1-trillion-club){:target="_blank"}

### Data and method

**Source:** Novo Nordisk's (NOVO-B.CO) yearly accounts for 2010 to 2025 and Eli Lilly's (LLY) for 2019 to 2025 are from FinancialModelingPrep. Daily market values of Novo Nordisk and LVMH (MC.PA) and the daily prices of Eli Lilly and the S&P 500 (^GSPC) are from FinancialModelingPrep; the exchange rates and Novo Nordisk's share price against the OMX Copenhagen 25 (^OMXC25) are from Yahoo Finance, because FinancialModelingPrep has neither the Danish krone rate nor that index. Ozempic's sales follow Novo Nordisk's annual report, and the events follow the filings and reports above.

**How the series is built:** Novo Nordisk reports in Danish kroner and its financial year is the calendar year, as is Lilly's. The gross margin is revenue minus the cost of goods sold, and the operating margin is operating income, both as a share of revenue. Capital spending is capital expenditure from the cash flow statement; acquisitions are the cash paid for businesses and sites bought, and buybacks the cash paid for its own shares (common stock purchased). Net debt is total debt, leases included, minus cash and cash equivalents. Market value is the daily close times the weighted average diluted shares of that year, Novo Nordisk's unlisted A shares included.

**What I did to it:** I turned the market values into US dollars at each day's exchange rate and kept the last value of each week. Revenue was DKK 111.7 billion in 2017, DKK 290.4 billion in 2024 and DKK 309.1 billion in 2025; Ozempic sold DKK 120.3 billion in 2024. The operating margin was 43.8% in 2017, 42.2% in 2018, 44.2% in 2024 and 41.3% in 2025, the gross margin 84.7% in 2024 and 81.0% in 2025. Capital expenditure was DKK 6.3 billion in 2021 and DKK 60.1 billion in 2025 (19.5% of revenue), operating cash flow DKK 55.0 billion and DKK 119.1 billion, dividends paid DKK 21.5 billion and DKK 51.8 billion, share buybacks DKK 29.9 billion in 2023, DKK 20.2 billion in 2024 and DKK 1.4 billion in 2025, and the cash paid for acquisitions DKK 82.2 billion in 2024. In 2024 spending on factories and acquisitions (DKK 129.3 billion) and dividends and buybacks (DKK 64.3 billion) came to DKK 72.7 billion more than the operating cash flow, and net new borrowing was DKK 73.1 billion. Net debt went from -DKK 17.2 billion at the end of 2017 to DKK 104.5 billion at the end of 2025. Net income was DKK 102.4 billion in 2025, 33.1% of revenue. Novo Nordisk's shares rose 17.3% on 8 August 2023. On 1 September 2023 Novo Nordisk was worth $430 billion and LVMH $423 billion; on these figures Novo Nordisk was first worth more on 23 August 2023. From 29 December 2017 to 25 June 2024 its share price rose 514.6% and the OMX Copenhagen 25 74.2%; it was worth $664.9 billion on 25 June 2024 and $228.8 billion on 30 December 2025, when LVMH was worth $376.1 billion, and its share price fell 68.4% between those two days. Eli Lilly's revenue was $28.3 billion in 2021 and $65.2 billion in 2025, its operating margin 22.4% and 45.6%, and its capital expenditure $2.0 billion and $7.8 billion. Its shares closed at $276.22 on 31 December 2021 and $1,074.68 on 31 December 2025 (389.1, against 143.6 for the S&P 500).

**Limits:** the accounts are those FinancialModelingPrep reports, restated in some years and not in others. Market values built from the weighted average shares of a year differ a little from those quoted at the time, which use the shares outstanding on the day. Prices are without dividends. A share price moves with the market and with expectations for the whole industry, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([market cap docs](/projects/financetoolkit/docs/ratios/market-capitalization)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Michael Lincoff and others (2023), ["Semaglutide and Cardiovascular Outcomes in Obesity without Diabetes"](https://doi.org/10.1056/NEJMoa2307563){:target="_blank"}, New England Journal of Medicine, the full results of the heart trial, and John Wilding and others (2021), ["Once-Weekly Semaglutide in Adults with Overweight or Obesity"](https://doi.org/10.1056/NEJMoa2032183){:target="_blank"}, New England Journal of Medicine, the trial behind Wegovy's approval.

{% include ft-charts-script.html %}
