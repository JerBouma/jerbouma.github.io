---
title: "Adobe's Subscription Switch: Two Lean Years, Then Growth"
seo_title: "Adobe Subscription Transition: Revenue, Margins and Shares"
date: 2030-01-22 15:00:00 +0100
last_modified_at: 2028-10-03
permalink: /articles/adobe-subscription-switch
excerpt: "When Adobe stopped selling Creative Suite and rented its software by the month instead, revenue stayed below its old level for two years and the operating margin dropped from about 27% to 10%. By fiscal 2018 revenue had doubled."
description: "Adobe's move from Creative Suite licences to Creative Cloud subscriptions: two years of lower revenue and margins, deferred revenue, the share price and Autodesk's later switch."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For twenty years Adobe sold its design software in a box, once every few years. Then it told its customers they would have to rent it, and accepted that its own accounts would look worse for a while."
cover:
  image: /assets/images/articles/adobe-subscription-switch/cover.jpg
  alt: "Pieces of metal printing type sorted into the wooden compartments of a type case, with a composing stick on top that holds a line of set type."
  credit: "Metal movable type, Willi Heidelbach, CC BY 2.5 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Metal_movable_type.jpg"
  position: "50% 50%"
  creator: "Willi Heidelbach"
  license: "https://creativecommons.org/licenses/by/2.5/"
---

On 6 May 2013 Adobe told the designers, photographers and video editors who used its software that there would be no new version of Creative Suite. Photoshop, Illustrator and InDesign would from then on be developed only inside Creative Cloud, a subscription of about $50 a month for all of them.[^suite] Many customers were furious. Within four days a photographer in Pennsylvania had collected more than 4,400 signatures on a petition asking Adobe to keep selling the software the old way.[^petition]

What happens to a company's accounts when it stops selling its product once and starts renting it out instead? For Adobe, revenue stayed below its old level for two years and its operating margin dropped from about a quarter of sales to a tenth, while the money that customers paid in advance piled up on the balance sheet. By fiscal 2018, the year to November 2018, revenue had doubled from where it stood before the switch. I use Adobe's accounts from fiscal 2008 and its share price from November 2011, set against the S&P 500.

## A Box Every Two Years

Creative Suite was sold like most software of its time: a customer paid once for a licence and could use that version for as long as they wanted. The full set of programs cost up to about $2,600, and an upgrade about $1,400.[^fortune] Adobe brought out a new version every year or two and then had to persuade its customers to buy it again. Many skipped a version, and in a recession many skipped several. In fiscal 2009, during the financial crisis, Adobe's revenue fell by almost a fifth.

In November 2011 Adobe told investors in New York that it would move its customers to subscriptions. It also cut 750 jobs, stopped developing Flash for mobile browsers and said it would put more money into software for marketing departments.[^fortune] Its shares fell 8% that day, on a day when the S&P 500 also lost almost 4%. Creative Cloud went on sale in May 2012, and a year later Adobe dropped Creative Suite altogether:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ADBE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# revenue in billions of dollars per fiscal year (ending late November or early December)
revenue = income["Revenue"].loc["2008":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="adb-revenue" src="/assets/data/article-charts.json" label="Revenue of Adobe, fiscal 2008 to 2018 and 2008 to 2025" code=code_revenue mcp="What was the revenue of Adobe (ADBE) in each fiscal year from 2008 to 2025?" %}

**Adobe's revenue fell 8% in fiscal 2013 and was still below its 2012 level a year later.** Most of that comes from the way revenue is counted. A licence brings in all of its revenue on the day it is sold. A subscription brings in a twelfth of a year's fee every month, so every customer who moved from a box to Creative Cloud paid Adobe less in the first year and more over the years after. In fiscal 2013 subscriptions made up about a quarter of Adobe's revenue, and by fiscal 2015 about two thirds.[^10k]

## The Money Came in Ahead of the Revenue

Most subscribers paid for a year at a time. Adobe could only count a month of that as revenue once the month had passed, so the rest sat on its balance sheet as deferred revenue: money customers had paid or been billed for, for software Adobe still owed them. On paper it is a debt to customers, which a software company pays off by keeping the software running and updated.

That pile kept growing while revenue dipped:

{% capture code_deferred %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["ADBE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
cash = toolkit.get_cash_flow_statement().T.astype(float)
income = toolkit.get_income_statement().T.astype(float)

# billions of dollars per fiscal year; deferred revenue at the end of each year
years = pd.DataFrame({
    "Deferred revenue": balance["Deferred Revenue"] + balance["Deferred Revenue Non Current"].fillna(0),
    "Revenue": income["Revenue"],
    "Cash from operations": cash["Cash Flow from Operations"],
}).loc["2008":"2018"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="adb-deferred" src="/assets/data/article-charts.json" label="Deferred revenue, revenue and cash from operations of Adobe, fiscal 2008 to 2018" code=code_deferred mcp="What were the deferred revenue, revenue and operating cash flow of Adobe (ADBE) in each fiscal year from 2008 to 2018?" %}

**Adobe's deferred revenue almost doubled in the two years to fiscal 2014, and by fiscal 2018 it was five times the level of 2012.** Net income fell by about two thirds in fiscal 2013, while the cash the business brought in fell by only about a quarter, because subscribers paid up front for revenue that Adobe would book later. From fiscal 2015 to 2018 cash from operations rose every year, and by the end it was more than twice its level before the switch.

## The Margin Fell to a Tenth, Then Passed Its Old Level

The operating margin is the share of every dollar of sales that is left after all the costs of running the business: making and delivering the software, research, marketing and administration. Those costs did not shrink when customers paid by the month. Adobe still paid the same engineers and the same sales staff, and on top of that it had to run the servers behind Creative Cloud. With less revenue to spread them over, the margin fell sharply:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ADBE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# gross and operating margin per fiscal year
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2008":"2025"]
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["2008":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="adb-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Adobe, fiscal 2008 to 2018 and 2008 to 2025" code=code_margins mcp="What were the gross margin and operating margin of Adobe (ADBE) in each fiscal year from 2008 to 2025?" %}

**Adobe's operating margin fell from about 27% in fiscal 2012 to 10% in fiscal 2013 and 2014, and by fiscal 2018 it was above 31%.** The gross margin, which only takes off the cost of delivering the software, moved far less: from about 89% to 85%. Most of the fall came from costs that stayed where they were while revenue dipped. Once subscribers made up most of the customer base, every new one added revenue without adding many costs, and the margin went past where it had been in the licence years.

In fiscal 2025, the year to November 2025, Adobe's revenue was about $24 billion, more than five times its level of fiscal 2012, and its operating margin was about 37%.

## Investors Paid Before the Profits Came

Shareholders bought in long before the accounts recovered. From the day before the meeting in New York to the end of 2014, when profits were at their lowest, Adobe's shares climbed to almost two and a half times their starting level, against about one and a half times for the S&P 500:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ADBE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-11-08", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["ADBE", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 8 November 2011, the day before Adobe's meeting with investors, set to 100
price = close / close.iloc[0] * 100

# the record close
record = close["ADBE"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="adb-price" src="/assets/data/article-charts.json" label="Share price of Adobe and the S&P 500, 8 November 2011 = 100, 2011 to 2018 and 2011 to 2025" code=code_price mcp="What were the closing prices of Adobe (ADBE) and the S&P 500 (^GSPC) on 8 November 2011, 31 December 2014, 31 December 2018, 19 November 2021 and 31 December 2025, from Yahoo Finance?" %}

**By the end of 2018 Adobe's share price was more than seven times its level of November 2011, while the S&P 500 had about doubled.** Investors were paying for revenue that customers were already committed to, and for the higher margin they expected once the dip was over. Next to that, a subscription business is easier to forecast: most of next year's revenue is already in the customer base at the start of the year.

The rise carried on until November 2021, when the shares closed at a record of about $688. On 31 December 2025 they were at $350, about half that record and still more than eleven times their level of November 2011, against a little over five times for the S&P 500. Adobe's market value was then about $150 billion.

## Then and Now: Autodesk Took the Same Dip

Autodesk, which makes AutoCAD and other software for architects and engineers, made the same move a few years later. In February 2015 it said that new customers of most of its standalone programs could only buy a subscription from February 2016, and later that year it did the same for most of its suites.[^autodesk] Its revenue fell by almost a fifth in the first full year, and in that year and the next it made an operating loss of about a quarter of its revenue:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["ADSK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
cash = toolkit.get_cash_flow_statement().T.astype(float)

# Autodesk's fiscal year ends on 31 January; "2016" is the year to January 2017 (fiscal 2017)
years = pd.DataFrame({"Revenue": income["Revenue"], "Free cash flow": cash["Free Cash Flow"]}) / 1e9
years.index = [f"FY{int(str(year)[:4]) + 1}" for year in years.index]
years = years.loc["FY2014":"FY2021"]

# daily share price against the S&P 500, 30 January 2015 = 100
prices = Toolkit(["ADSK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-30", end_date="2020-01-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["ADSK", "Benchmark"]].dropna()
price = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="adb-then-now" src="/assets/data/article-charts.json" label="Revenue and free cash flow of Autodesk, fiscal 2014 to 2021, and its share price against the S&P 500, January 2015 to January 2020" code=code_then_now mcp="What were the revenue and free cash flow of Autodesk (ADSK) in each fiscal year from the year to January 2014 to the year to January 2021, and its closing price and that of the S&P 500 (^GSPC) on 30 January 2015 and 31 January 2020?" %}

**In the year to January 2018 Autodesk's free cash flow was below zero, and two years later it was about $1.4 billion, more than twice its level before the switch.** Its revenue passed the old peak in the year to January 2019. The shares went the same way as Adobe's. They more than doubled in the two years to January 2018, when Autodesk was losing money, and by the end of January 2020 they stood at more than three and a half times their level of five years earlier, against about one and a half times for the S&P 500.

Both companies gave up revenue and profit for two years in exchange for customers who paid for a subscription, and in both cases the market paid for that before the accounts showed it. A professional looking at a company in the middle of such a switch would watch deferred revenue and the cash from operations rather than the profit, since those show whether customers are coming along. The other thing to watch is how long the dip lasts. For Adobe and Autodesk it was about two years, and a margin that is still falling after that points to customers who are not following.

[^suite]: [Megan Lavey-Heaton, "Adobe to go subscription-only with Creative Cloud software", Engadget, 6 May 2013](https://www.engadget.com/2013/05/06/adobe-to-go-subscription-only-with-creative-cloud-software/){:target="_blank"}
[^petition]: [Gregg Keizer, "Backlash begins against Adobe's subscription-only plan", Computerworld, 10 May 2013](https://www.computerworld.com/article/2497273/backlash-begins-against-adobe-s-subscription-only-plan.html){:target="_blank"}
[^fortune]: [Kevin Kelleher, "Will Adobe's new cloud strategy pay off?", Fortune, 10 December 2012](https://fortune.com/2012/12/10/will-adobes-new-cloud-strategy-pay-off/){:target="_blank"}
[^10k]: [Adobe, annual report on Form 10-K for fiscal 2015, filed with the SEC in January 2016](https://www.sec.gov/Archives/edgar/data/796343/000079634316000224/adbe10kfy15.htm){:target="_blank"}
[^autodesk]: [Kenneth Wong, "Autodesk Will Only Sell Subscription Licenses for Desktop Products After February 1, 2016", Digital Engineering 24/7, 4 February 2015](https://www.digitalengineering247.com/article/autodesk-will-only-sell-subscription-licenses-for-desktop-products-after-february-1-2016/virtual-desktop){:target="_blank"}

### Data and method

**Source:** the annual accounts of Adobe (ticker ADBE) for fiscal 2008 to 2025 and of Autodesk (ADSK) for the years to January 2014 to January 2021 are from FinancialModelingPrep. Daily closing prices of Adobe and the S&P 500 (^GSPC) from 8 November 2011 to 31 December 2025, and of Autodesk from 30 January 2015 to 31 January 2020, are from Yahoo Finance. The events follow Engadget, Computerworld, Fortune, Digital Engineering 24/7 and Adobe's 10-K for fiscal 2015, which also gives the share of subscriptions in revenue.

**How the series is built:** Adobe's fiscal year ends on the Friday closest to 30 November, and the data labels each year by the calendar year it ends in. Autodesk's fiscal year ends on 31 January, and FinancialModelingPrep labels it by the year it starts in, so its "2016" is Autodesk's fiscal 2017, the year to January 2017; the charts use the companies' own names. Deferred revenue is the current and non-current amount at the end of each year added together. Free cash flow is cash from operations minus capital spending. Prices are closing prices adjusted for splits; neither company paid a dividend in these years.

**What I did to it:** Adobe's revenue was $4.40 billion in fiscal 2012, $4.06 billion in fiscal 2013 (-7.9%), $4.15 billion in fiscal 2014, $9.03 billion in fiscal 2018 (2.05 times fiscal 2012) and $23.77 billion in fiscal 2025 (5.4 times). Subscriptions were 28% of revenue in fiscal 2013, 50% in fiscal 2014 and 67% in fiscal 2015, by Adobe's 10-K. Deferred revenue was $0.62 billion at the end of fiscal 2012, $1.16 billion at the end of fiscal 2014 and $3.05 billion at the end of fiscal 2018. Net income was $833 million in fiscal 2012 and $290 million in fiscal 2013; cash from operations $1.50 billion, $1.15 billion and, in fiscal 2018, $4.03 billion. The operating margin was 26.8% in fiscal 2012, 10.4% in fiscal 2013, 10.0% in fiscal 2014, 31.5% in fiscal 2018 and 36.6% in fiscal 2025; the gross margin 89.0% in fiscal 2012 and 84.5% in fiscal 2015. Prices are set to 100 on 8 November 2011 ($30.42). On 9 November 2011 Adobe fell 7.7% and the S&P 500 3.7%. By 31 December 2014 Adobe stood at 2.39 times its starting level and the S&P 500 at 1.61 times; by 31 December 2018 at 7.44 and 1.96 times. The record close was $688.37 on 19 November 2021; on 31 December 2025 Adobe closed at $349.99, 49.2% below it and 11.51 times its starting level (S&P 500 5.37 times), a market value of about $149 billion at the fiscal 2025 diluted share count. Autodesk's revenue was $2.50 billion in fiscal 2016, $2.03 billion in fiscal 2017 and $2.57 billion in fiscal 2019; its operating margin was -24.6% in fiscal 2017 and -24.8% in fiscal 2018, and its free cash flow -$0.05 billion in fiscal 2018 and $1.36 billion in fiscal 2020. Its shares closed at $54.01 on 30 January 2015, $46.82 on 29 January 2016, $115.62 on 31 January 2018 and $196.85 on 31 January 2020: 3.64 times the starting level, against 1.62 times for the S&P 500.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation. Adobe's accounts in these years also hold its marketing software business, which it built up with acquisitions, so not every change in revenue or margin comes from Creative Cloud. Fiscal 2024 holds the $1 billion fee Adobe paid when it gave up its purchase of Figma. Market values from the share count of a fiscal year differ a little from the figures quoted on the day.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Adobe, [annual report on Form 10-K for fiscal 2015](https://www.sec.gov/Archives/edgar/data/796343/000079634316000224/adbe10kfy15.htm){:target="_blank"}, with Adobe's own account of the move to subscriptions, its revenue split by subscription, product and services, and the number of paid Creative Cloud subscriptions (6.2 million at the end of fiscal 2015).

{% include ft-charts-script.html %}
