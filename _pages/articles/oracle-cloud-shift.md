---
title: "Oracle's Cloud Shift: Buybacks First, Then Data Centres"
seo_title: "Oracle Cloud Transition: Revenue, Capital Spending and Debt"
date: 2030-01-01 15:00:00 +0100
last_modified_at: 2028-09-19
permalink: /articles/oracle-cloud-shift
excerpt: "Oracle spent about $130 billion on its own shares while its sales stood still, then turned to building data centres. In fiscal 2025 capital spending took 37% of its revenue, against about 4% ten years earlier."
description: "Oracle's move from software licences to cloud: flat sales and $130 billion of buybacks, then data centres that took 37% of revenue in fiscal 2025, and the share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Oracle made its money selling software that customers ran on their own computers. When they started renting it instead, Oracle first handed its cash back to shareholders and then spent it on concrete and chips."
cover:
  image: /assets/images/articles/oracle-cloud-shift/cover.jpg
  alt: "A row of server racks in a computer room, lit in green, blue and pink by the lights of the equipment, with a black cabinet at the end of the row."
  credit: "NOIRLab HQ Server Racks, NOIRLab/NSF/AURA/T. Slovinský, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:NOIRLab_HQ_Server_Racks_(6V6A0375-CC).jpg"
  position: "50% 50%"
  creator: "NOIRLab/NSF/AURA/T. Slovinský"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In September 2008, at a meeting with financial analysts, Larry Ellison made fun of cloud computing. "We've redefined 'cloud computing' to include everything we currently do," said the founder of Oracle, and he could not see what his company would do differently "other than change the wording on some of our ads."[^cio] Oracle sold databases and business software as licences: a customer paid once, then a yearly fee for support and updates, and ran the software on its own servers.

On 10 September 2025 Oracle's share price rose by more than a third, its best day since 1992, because Oracle reported that customers had signed contracts for hundreds of billions of dollars of cloud computing. How did the company that laughed at the cloud end up building data centres for it? It went in two steps. First came seven years of flat sales, in which Oracle spent all its spare cash and a good deal of borrowed money on buying back its own shares. Then came a building programme that by fiscal 2025 used up all the cash the business made. The figures here are Oracle's accounts from fiscal 2013 and its share price from 2014, set against the S&P 500.

## Seven Years of Flat Sales

Through the 2010s the software that companies used moved off their own servers. They rented their sales and personnel systems from Salesforce and Workday, paid per user per month, and rented computing power by the hour from Amazon Web Services, the business that [carried Amazon's profits](/articles/amazon-aws-profits). Microsoft moved its own software the same way in those years ([Microsoft under Satya Nadella](/articles/microsoft-under-nadella)). Oracle still earned most of its money from licences and the support contracts that came with them. Customers kept paying for that support for years, but Oracle sold few new licences on top. The hardware business it had taken over with Sun Microsystems in 2010 got smaller almost every year.

Oracle answered by buying cloud software companies. The largest was NetSuite, a maker of accounting software for smaller firms, which it bought for $9.3 billion in 2016.[^netsuite] Its total sales hardly moved for the rest of the decade:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ORCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

segments = toolkit.get_revenue_product_segmentation().T.astype(float)

# Oracle's fiscal year ends on 31 May; "2024" is the year to May 2025 (fiscal 2025)
segments.index = [f"FY{int(str(year)[:4]) + 1}" for year in segments.index]
segments = segments.loc["FY2013":"FY2025"] / 1e9

# until fiscal 2021 cloud is reported together with licences and support
cloud_and_licences = segments["Cloud And License Business"].fillna(segments["Cloud"] + segments["Software"])
hardware = segments["Hardware Business"].fillna(segments["Hardware"])
services = segments["Services Business"].fillna(segments["Services"])
```
{% endcapture %}
{% include ft-chart.html id="ocs-mix" src="/assets/data/article-charts.json" label="Revenue of Oracle by business, fiscal 2013 to 2025" code=code_mix mcp="What was the revenue of Oracle (ORCL) by product segment in each fiscal year from the year to May 2013 to the year to May 2025?" %}

**From fiscal 2014 to fiscal 2021 Oracle's revenue stayed between $37 billion and $41 billion a year.** Cloud was growing inside those figures, but Oracle only started reporting it on its own in fiscal 2022. Over the next three years it went from about a quarter of revenue to more than two fifths, while licences and support stayed where they were. The growth from fiscal 2023 also includes Cerner, the maker of hospital record systems that Oracle bought in June 2022.

## Buybacks Took the Cash, and Then Some

The business behind those flat sales was still very profitable. Oracle's customers kept paying for support, its costs were low, and up to fiscal 2021 it had about $12 billion to $14 billion of cash left over every year after its spending on equipment. It gave all of that back to shareholders, and more. From fiscal 2015 to fiscal 2022 it spent about $130 billion on buying its own shares, more than three years of its revenue, and borrowed to do it.

Debt went up while the equity on the balance sheet went down:

{% capture code_balance %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["ORCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
cash = toolkit.get_cash_flow_statement().T.astype(float)
income = toolkit.get_income_statement().T.astype(float)

# billions of dollars per fiscal year; "2024" is the year to May 2025 (fiscal 2025)
years = pd.DataFrame({
    "Buybacks": -cash["Common Stock Purchased"],
    "Dividends": -cash["Dividends Paid"],
    "Debt": balance["Total Debt"],
    "Equity": balance["Total Shareholder Equity"],
}) / 1e9
years.index = [f"FY{int(str(year)[:4]) + 1}" for year in years.index]
years = years.loc["FY2013":"FY2025"]

# diluted share count, billions
shares = income["Weighted Average Shares Diluted"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ocs-balance" src="/assets/data/article-charts.json" label="Buybacks, debt and shareholders' equity of Oracle, fiscal 2013 to 2025" code=code_balance mcp="What were the share buybacks, dividends paid, total debt and total shareholder equity of Oracle (ORCL) in each fiscal year from the year to May 2013 to the year to May 2025?" %}

**Oracle bought back about two fifths of its shares in eight years, and by May 2022 the equity on its balance sheet was below zero.** That does not mean the company was bust. Equity is what shareholders put in plus the profits kept, and Oracle had paid out more than that. Its operating profit hardly grew in those years, but because it was split over far fewer shares, the profit per share did.

The buybacks almost stopped when Oracle needed the money for something else. Cerner cost $28 billion in cash, and by May 2023, a year after the deal, Oracle's debt had passed $90 billion. That was the debt it carried into its largest building programme.

## The Cloud Costs More to Deliver

A licence costs almost nothing to deliver once the software is written. A cloud service is the same software running in a data centre that the seller pays for: the buildings, the servers, the power and the people who keep it running. The gross margin, what is left of each dollar of sales after the cost of delivering it, is where that shows first.

For a decade about four fifths of every dollar of sales was left after that cost, and then the share started to fall:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ORCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# gross and operating margin per fiscal year; "2024" is the year to May 2025 (fiscal 2025)
gross_margin = income["Gross Profit"] / income["Revenue"]
operating_margin = income["Operating Income"] / income["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="ocs-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Oracle, fiscal 2013 to 2025" code=code_margins mcp="What were the gross margin and operating margin of Oracle (ORCL) in each fiscal year from the year to May 2013 to the year to May 2025?" %}

**Oracle's gross margin fell from about 80% to about 70% in the three years from fiscal 2022.** Not all of that is the cloud. Cerner's services and hospital systems had always earned less than Oracle's licences, and they came in during the same years. The rest is the cost of running data centres, which grew with the cloud business.

The operating margin, which also takes off research, sales and administration, held up better. It dipped in fiscal 2022 because of $4.7 billion of charges for lawsuits,[^lawsuit] and stayed low the year after because of the costs of the Cerner deal. By fiscal 2025 it was back at about 31%, a little below the levels of the licence years.

## Data Centres Took All the Cash

Oracle had built its own cloud for renting out computing power, and from 2023 the developers of artificial intelligence wanted all the computing power they could get, in data centres full of Nvidia chips. Oracle offered to build those data centres. For most of the decade it had spent little on buildings and equipment, and then that spending rose fast:

{% capture code_capex %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["ORCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash = toolkit.get_cash_flow_statement().T.astype(float)
income = toolkit.get_income_statement().T.astype(float)

# billions of dollars per fiscal year; "2024" is the year to May 2025 (fiscal 2025)
years = pd.DataFrame({
    "Capital spending": -cash["Capital Expenditure"],
    "Free cash flow": cash["Free Cash Flow"],
}) / 1e9
years.index = [f"FY{int(str(year)[:4]) + 1}" for year in years.index]
years = years.loc["FY2013":"FY2025"]

# capital spending as a share of revenue
share_of_revenue = -cash["Capital Expenditure"] / income["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="ocs-capex" src="/assets/data/article-charts.json" label="Capital spending and free cash flow of Oracle, fiscal 2013 to 2025" code=code_capex mcp="What were the capital expenditure, free cash flow and revenue of Oracle (ORCL) in each fiscal year from the year to May 2013 to the year to May 2025?" %}

**In fiscal 2025 Oracle spent 37% of its revenue on data centres and equipment, against about 4% ten years earlier, and its free cash flow turned negative.** Free cash flow had not been negative once since at least fiscal 2009. A software company that had paid out more than it earned for most of a decade needed more cash that year than it made.

In return Oracle had signed contracts. In September 2025 Oracle said its remaining performance obligations, the revenue that customers had signed for but that it had not yet earned, had risen to $455 billion. This is usually called the backlog. "We signed four multi-billion-dollar contracts with three different customers in Q1," said Safra Catz, its chief executive.[^q1] One of them, the Wall Street Journal reported, was OpenAI, which had agreed to buy about $300 billion of computing power over roughly five years from 2027.[^openai] That revenue only arrives once the data centres stand, so Oracle had to build them first.

## A Record Day, Two Fifths Lower by December

For most of the years of flat sales the market was not impressed. From June 2014 to May 2022 Oracle's share price rose about 70%, while the S&P 500 more than doubled. The cloud contracts changed that within three years:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ORCL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-06-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["ORCL", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 2 June 2014, the first trading day of Oracle's fiscal 2015, set to 100
price = close / close.iloc[0] * 100

# the record close and the largest one-day rise
record = close["ORCL"].idxmax()
best_day = close["ORCL"].pct_change().idxmax()
```
{% endcapture %}
{% include ft-chart.html id="ocs-price" src="/assets/data/article-charts.json" label="Share price of Oracle and the S&P 500, 2 June 2014 = 100, 2014 to 2022 and 2014 to 2025" code=code_price mcp="What were the closing prices of Oracle (ORCL) and the S&P 500 (^GSPC) on 2 June 2014, 31 May 2022, 9 September 2025, 10 September 2025 and 31 December 2025, from Yahoo Finance?" %}

On the day after the contracts were announced Oracle was worth more than $900 billion. The doubts came over the autumn: about how much of the backlog depended on one customer that was itself losing money, and about the debt that building for it required. In December Oracle said it expected to spend about $50 billion on capital in the year to May 2026, $15 billion more than it had said in September, and the shares fell 11% the next day.[^dec]

**On 31 December 2025 Oracle's share price was $195, about two fifths below the record of September.** That was still more than four and a half times its level of June 2014, against about three and a half times for the S&P 500. All of Oracle's lead over the index had come after May 2022.

## Then and Now: CoreWeave Built on Borrowed Money

CoreWeave, which rents out Nvidia chips in its own data centres, went through the same mechanism in a shorter time. It sold its shares on Nasdaq in March 2025 at $40, below the price it had hoped for.[^coreweave] Its customers are a few large developers of artificial intelligence, who sign multi-year contracts, and CoreWeave borrows to buy the chips that serve them. Its share price more than quadrupled in less than three months, and then lost most of the gain:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["CRWV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2025-03-28", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CRWV", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 28 March 2025, CoreWeave's first day of trading, set to 100
price = close / close.iloc[0] * 100

# revenue, capital spending and debt in billions of dollars per year
statements = Toolkit(["CRWV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T.astype(float)
cash = statements.get_cash_flow_statement().T.astype(float)
balance = statements.get_balance_sheet_statement().T.astype(float)
years = pd.DataFrame({"Revenue": income["Revenue"], "Capital spending": -cash["Capital Expenditure"], "Debt": balance["Total Debt"]}) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ocs-then-now" src="/assets/data/article-charts.json" label="Share price of CoreWeave and the S&P 500, 28 March 2025 = 100, and its revenue, capital spending and debt, 2023 to 2025" code=code_then_now mcp="What were the closing prices of CoreWeave (CRWV) and the S&P 500 (^GSPC) on 28 March 2025, 20 June 2025 and 31 December 2025, and the revenue, capital expenditure and total debt of CoreWeave in 2023, 2024 and 2025?" %}

**CoreWeave's revenue rose to about $5 billion in 2025, and its debt to about $30 billion.** At the end of the year its shares were about 60% below the record of June, though still well above the listing price. It was the same bet Oracle made, with far less behind it. CoreWeave had no licence business that paid for support every year, only its contracts and the loans taken out to deliver them.

Both companies turned contracts into a reason to borrow and build, and in both cases the market first paid for the backlog and then started to count the debt. A backlog is only as good as the customers who signed it. The figures I would watch for a company like this are capital spending against the cash its operations bring in, the debt it takes on to cover the difference, and how much of the backlog comes from a single customer.

[^cio]: [CIO Insight, "Larry Ellison Sounds Off on Cloud Computing", 26 September 2008](https://cioinsight.com/enterprise-apps/larry-ellison-sounds-off-on-cloud-computing){:target="_blank"}
[^netsuite]: [Barb Darrow, "Oracle Is Buying NetSuite for $9.3 Billion", Fortune, 28 July 2016](https://fortune.com/2016/07/28/oracle-netsuite-merger/){:target="_blank"}
[^lawsuit]: [Oracle, "Oracle Announces Fiscal 2022 Second Quarter Financial Results", 9 December 2021](https://investor.oracle.com/investor-news/news-details/2021/Oracle-Announces-Fiscal-2022-Second-Quarter-Financial-Results/default.aspx){:target="_blank"}
[^q1]: [Oracle, "Oracle Announces Fiscal Year 2026 First Quarter Financial Results", 9 September 2025](https://investor.oracle.com/investor-news/news-details/2025/Oracle-Announces-Fiscal-Year-2026-First-Quarter-Financial-Results/default.aspx){:target="_blank"}
[^openai]: [Rebecca Szkutak, "OpenAI and Oracle reportedly ink historic cloud computing deal", TechCrunch, 10 September 2025](https://techcrunch.com/2025/09/10/openai-and-oracle-reportedly-ink-historic-cloud-computing-deal/){:target="_blank"}
[^dec]: [Fortune, "Oracle slides by most since January on mounting AI spending", 11 December 2025](https://fortune.com/2025/12/11/oracle-earnings-stock-falls-11-percent-why-investors-disappointed-data-centers-cloud/){:target="_blank"}
[^coreweave]: [CoreWeave, "CoreWeave Announces Pricing of Initial Public Offering", 27 March 2025](https://investors.coreweave.com/news/news-details/2025/CoreWeave-Announces-Pricing-of-Initial-Public-Offering/default.aspx){:target="_blank"}

### Data and method

**Source:** the annual accounts and revenue by business of Oracle (ticker ORCL) for fiscal 2013 to 2025 and of CoreWeave (CRWV) for 2023 to 2025 are from FinancialModelingPrep. Daily closing prices of Oracle and the S&P 500 (^GSPC) from 2 June 2014, and of CoreWeave from 28 March 2025, are from Yahoo Finance. The events follow Oracle's results releases of 9 December 2021 and 9 September 2025, CIO Insight, Fortune, TechCrunch and CoreWeave's pricing release of 27 March 2025.

**How the series is built:** Oracle's fiscal year ends on 31 May, and FinancialModelingPrep labels each year by the calendar year it starts in, so its "2024" is the year to May 2025; the charts use Oracle's own names (fiscal 2025). Until fiscal 2021 Oracle reported cloud services, licences and licence support as one business, and from fiscal 2022 cloud on its own; the first tab of the revenue chart adds the two newer lines together for every year. Free cash flow is cash from operations minus capital spending. In FinancialModelingPrep's figures it was positive in every year from fiscal 2009 to fiscal 2024, between $5.0 billion and $14.3 billion. Debt is total borrowing including leases at the end of the year. Prices are closing prices adjusted for splits, without dividends.

**What I did to it:** Oracle's revenue was $38.3 billion in fiscal 2014, $40.5 billion in fiscal 2021 and $57.4 billion in fiscal 2025; cloud was 25.5% of revenue in fiscal 2022 and 42.7% in fiscal 2025. Buybacks from fiscal 2015 to fiscal 2022 add up to $129.8 billion, $36.6 billion of it in fiscal 2019, and the diluted share count fell 39.5% from fiscal 2014 to fiscal 2022. Equity was -$6.2 billion at the end of fiscal 2022; debt was $42.0 billion at the end of fiscal 2015, $75.9 billion at the end of fiscal 2022, $90.5 billion a year later and $104.1 billion at the end of fiscal 2025. The gross margin was 79.1% in fiscal 2022 and 70.5% in fiscal 2025; the operating margin was 25.7% in fiscal 2022 (36.8% without the $4.7 billion of litigation charges) and 30.8% in fiscal 2025. Capital spending was $1.4 billion (3.6% of revenue) in fiscal 2015 and $21.2 billion (37.0%) in fiscal 2025, when free cash flow was -$0.4 billion. Prices are set to 100 on 2 June 2014 ($41.97); by 31 May 2022 Oracle was at 1.71 times that level and the S&P 500 at 2.15 times. On 10 September 2025 Oracle rose 35.9% to its record close of $328.33, the largest one-day rise in its prices from 1990 apart from 23 December 1992; at the fiscal 2025 diluted share count that was a market value of about $941 billion. On 31 December 2025 it closed at $194.91, 40.6% below the record and 4.64 times its level of June 2014 (S&P 500 3.56 times). CoreWeave closed at $40.00 on its first day, at a record $183.58 on 20 June 2025 and at $71.61 on 31 December 2025, 61.0% below the record; its revenue was $1.92 billion in 2024 and $5.13 billion in 2025, capital spending $10.31 billion in 2025 and debt $29.82 billion at the end of 2025.

**Limits:** the split of revenue by business changed in fiscal 2022, so the cloud share can't be followed further back. FinancialModelingPrep's figures can differ a little from Oracle's own presentation, for example in how leases count towards debt. Market values from the share count of a fiscal year differ a little from the figures quoted on the day. The cost of delivering cloud services and of Cerner's business are not reported separately, so the split of the fall in the gross margin between the two is a reading, not a measurement.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Oracle, [annual report on Form 10-K for the fiscal year ended 31 May 2025](https://www.sec.gov/Archives/edgar/data/1341439/000095017025087926/orcl-20250531.htm){:target="_blank"}, filed with the SEC on 18 June 2025, with Oracle's own account of its cloud infrastructure business, its contracted backlog and its plans for capital spending.

{% include ft-charts-script.html %}
