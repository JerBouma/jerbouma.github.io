---
title: "Home Depot vs Lowe's: How Lowe's Won the Housing Boom"
seo_title: "Home Depot vs Lowe's: The Housing Boom and the 2008 Bust"
date: 2029-09-18 15:00:00 +0200
last_modified_at: 2028-07-11
permalink: /articles/home-depot-lowes-housing-bust
excerpt: "From December 2000 to January 2007 Home Depot's share price rose 1% while that of Lowe's more than tripled. Home Depot had raised its margins by cutting costs in its stores, and in the housing bust that followed, its margin overtook that of Lowe's again."
description: "Home Depot and Lowe's from 1985 to 2010: revenue, operating margins, capital spending and share prices through the Nardelli years and the housing bust."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two chains sold the same timber, paint and tools to the same homeowners during the American housing boom of the 2000s. The smaller of the two did far better on the stock market."
cover:
  image: /assets/images/articles/home-depot-lowes-housing-bust/cover.jpg
  alt: "Stacks of timber on grey steel racks in a lumber yard, seen from below against a blue sky with grey clouds."
  credit: "Stacked Lumber, Laramie, Wyoming, photo by Tony Webster, June 2024, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Stacked_Lumber_(53832000192).jpg"
  position: "50% 60%"
  creator: "Tony Webster"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 3 January 2007 Home Depot said that Robert Nardelli, its chief executive for six years, was leaving, with a severance package worth about $210 million.[^nbc] Shareholders had been angry with him for a long time. In his six years Home Depot's shares had gone nowhere, while those of Lowe's, the smaller rival from North Carolina that sold the same things to the same people, had more than tripled.

How could two retailers in the same housing boom end up so far apart? Home Depot spent those years raising its margins by cutting costs in its stores, while Lowe's grew faster and caught up on profit margins anyway. When the boom turned to bust, Home Depot cut its spending first and came out of it earning far more on the money invested in the business. The figures here are the accounts of both companies from the year to January 1986 and their share prices from 1990.

## The Warehouse Store That Passed Lowe's

Bernie Marcus and Arthur Blank started Home Depot in 1978, after both had been fired from a California chain of hardware stores. Their first stores in Atlanta were warehouses, with timber, pipes and paint stacked to the ceiling at low prices, and staff who had often worked in a trade themselves and could tell a customer how to fix a leak.

Lowe's was much older. It began as a hardware store in North Wilkesboro, North Carolina, in 1921, and after the Second World War it focused on building materials, expecting the soldiers who came home to build houses.[^lowes] For decades it sold mostly to builders, from small stores in small towns. That model fell behind once homeowners started doing their own repairs:

{% capture code_revenue %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# both fiscal years end close to 31 January, so the year to January 2026 needs an end date after it
toolkit = Toolkit(["HD", "LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2026-03-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# revenue in billions of dollars per fiscal year, labelled by the year in which it starts
revenue = pd.DataFrame({ticker: income.loc[ticker].T["Revenue"].astype(float) / 1e9 for ticker in ["HD", "LOW"]})
revenue.index = revenue.index.astype(str)
revenue = revenue.loc["1985":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hdl-revenue" src="/assets/data/article-charts.json" label="Revenue of Home Depot and Lowe's in billions of dollars per fiscal year, 1985 to 2025" code=code_revenue mcp="What was the revenue of Home Depot (HD) and Lowe's (LOW) in each fiscal year from 1985 to 2025?" %}

In the year to January 1990 Home Depot sold more than Lowe's for the first time, and in the 1990s it grew its sales about tenfold. Lowe's answered by closing its small stores and opening large ones of its own in the early 1990s, but by the end of the decade it was still less than half the size of its rival.

Lowe's never caught up on size. In the year to January 2026 Home Depot sold $165 billion of goods, almost twice the $86 billion of Lowe's.

## Higher Margins, Emptier Aisles

Robert Nardelli came to Home Depot in December 2000 from General Electric, where he had just lost the race to succeed Jack Welch as chief executive. He had never worked in retail. He ran the stores the way GE ran its factories: he centralised the buying, measured everything, and replaced many of the experienced full-time staff with cheaper part-timers. He also built HD Supply, a wholesaler for builders and contractors, by buying up companies in that trade.

The operating margin is what a retailer keeps of each dollar of sales after paying for the goods, the stores, the staff and the head office, before interest and tax. On that measure the plan worked:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HD", "LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2026-03-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# operating margin per fiscal year, tickers as columns
margin = toolkit.ratios.get_operating_margin().T
margin.index = margin.index.astype(str)
margin = margin.loc["1990":"2010"]
```
{% endcapture %}
{% include ft-chart.html id="hdl-margin" src="/assets/data/article-charts.json" label="Operating profit as a share of sales of Home Depot and Lowe's per fiscal year, 1990 to 2010" code=code_margin mcp="What was the operating margin of Home Depot (HD) and Lowe's (LOW) in each fiscal year from 1990 to 2010?" %}

Customers noticed that there were fewer experienced staff to help them. In 2005 Home Depot scored 67 out of 100 in the American Customer Satisfaction Index, a yearly survey of shoppers, against 78 for Lowe's.[^acsi] Lowe's had spent those years opening large, bright stores aimed as much at homeowners as at contractors, and its sales more than doubled between 2000 and 2005.

**Home Depot's operating margin rose to 11.5% in 2005, but by then Lowe's was almost as profitable, and it was growing much faster.** Home Depot's own growth also leaned on HD Supply. That made it a bigger company, but it did little for the stores that most of its customers visited.

## The Shares Went Nowhere Under Nardelli

Home Depot's shares had peaked on the last trading day of 1999, at the height of the dot-com years, when investors paid almost any price for growth. By the time Nardelli arrived, they had already fallen a long way from that peak, and they never got going again under him:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Home Depot, Lowe's and the S&P 500, fetched ten years at a time
parts = []
for first in range(1990, 2026, 10):
    daily = Toolkit(["HD", "LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{first}-01-01", end_date=f"{min(first + 9, 2025)}-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"][["HD", "LOW", "Benchmark"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)
close = close.loc[:"2025-12-31"]

# 2 January 1990 set to 100
price = close / close.loc["1990-01-02"] * 100
```
{% endcapture %}
{% include ft-chart.html id="hdl-price" src="/assets/data/article-charts.json" label="Daily share price of Home Depot, Lowe's and the S&P 500 with 2 January 1990 set to 100, 1990 to 2010 and 1990 to 2025" code=code_price mcp="What were the closing prices of Home Depot (HD), Lowe's (LOW) and the S&P 500 (^GSPC) on 2 January 1990, 4 December 2000, 3 January 2007, 9 March 2009 and 31 December 2025?" %}

**From the day before Nardelli was named to the day he left, Home Depot's share price rose 1% and that of Lowe's more than tripled.** The S&P 500 rose about 7% over the same years, so Home Depot did not even keep up with the market. It took until March 2013 before its shares closed above their peak of 1999.

Frank Blake, another former GE executive, who had joined Home Depot in 2002, took over just as the housing market turned. American house prices had peaked in 2006. From the end of that year to March 2009, when the stock market hit its low in the worst of the financial crisis, both shares lost more than half their value. That was a little more than the S&P 500 lost.

## In the Bust, Home Depot Spent Less

Home Depot's sales fell by about a sixth between 2006 and 2009, as people stopped renovating houses they could no longer sell. Lowe's kept its sales about level, because it kept opening new stores well into 2008.

Home Depot cut back instead. It sold HD Supply in August 2007 for $8.5 billion to three private equity firms,[^hdsupply] and in January 2009 it closed its EXPO Design Center stores for upmarket kitchens and bathrooms, with 7,000 jobs lost in the United States.[^upi] Its spending on new stores and equipment fell by half in a year:

{% capture code_capex %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["HD", "LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2026-03-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# capital spending in billions of dollars, a positive number, 2000 to 2012
cash = toolkit.get_cash_flow_statement()
capex = pd.DataFrame({ticker: -cash.loc[ticker].T["Capital Expenditure"].astype(float) / 1e9 for ticker in ["HD", "LOW"]})
capex.index = capex.index.astype(str)
capex = capex.loc["2000":"2012"]

# return on invested capital, 2000 to 2025
roic = toolkit.ratios.get_return_on_invested_capital().T
roic.index = roic.index.astype(str)
roic = roic.loc["2000":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hdl-capex" src="/assets/data/article-charts.json" label="Spending on stores and equipment of Home Depot and Lowe's in billions of dollars, 2000 to 2012, and return on capital, 2000 to 2025" code=code_capex mcp="What were the capital expenditure and the return on invested capital of Home Depot (HD) and Lowe's (LOW) in each fiscal year from 2000 to 2025?" %}

The return on invested capital is the operating profit after tax as a share of all the money that shareholders and lenders have put into the business. In 2008 both companies earned about a tenth on their capital. From there they parted: by 2015 Home Depot earned 28% on its capital, about twice as much as Lowe's, whose stores from the boom years had to earn their keep in a far smaller housing market.

**The new stores kept Lowe's sales level through the bust, but they made it a less profitable company for years afterwards.** In the shares the gap was smaller than in the accounts. From the end of 2010 to the end of 2025 both rose almost tenfold, against about fivefold for the S&P 500, all without dividends.

## Then and Now: RH and Williams-Sonoma

The same split showed up in home furnishings after the pandemic. In 2020 and 2021 people who were stuck at home spent heavily on their houses, and two upmarket chains, RH (once Restoration Hardware) and Williams-Sonoma, had the best years in their history. Then mortgage rates rose, and 2023 had the fewest sales of existing homes in the United States since 1995.[^nar] When people stopped moving, RH's margin fell much further than that of Williams-Sonoma:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["RH", "WSM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2026-03-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# operating margin per fiscal year, 2017 to 2025
margin = toolkit.ratios.get_operating_margin().T
margin.index = margin.index.astype(str)
margin = margin.loc["2017":"2025"]

# daily closes with the S&P 500, 31 December 2019 set to 100
prices = Toolkit(["RH", "WSM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
close = prices.get_historical_data()["Close"][["RH", "WSM", "Benchmark"]].dropna()
close.index = close.index.astype(str)
close = close.loc["2019-12-31":"2025-12-31"]
price = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="hdl-then-now" src="/assets/data/article-charts.json" label="Operating profit as a share of sales of RH and Williams-Sonoma per fiscal year, 2017 to 2025, and their share prices against the S&P 500 from 31 December 2019 to 31 December 2025" code=code_then_now mcp="What were the operating margins of RH and Williams-Sonoma (WSM) in each fiscal year from 2017 to 2025, and their closing prices on 31 December 2019 and 31 December 2025?" %}

RH spent about $2.3 billion on its own shares in its 2022 and 2023 financial years, partly with borrowed money.[^rh] Its operating margin fell from about a quarter of sales to about a ninth. Williams-Sonoma, which also bought back shares but kept its debt low, held its margin above 16% through the whole slump.

**From the end of 2019 to the end of 2025 Williams-Sonoma's share price rose almost fivefold, while that of RH ended 16% lower.** As with Home Depot and Lowe's, the two companies sold to the same customers in the same housing market, and in my reading the difference came from what each of them did with its money at the top. In a retailer that lives off housing, I would watch the return on capital and the spending on new stores next to the margin, because a margin earned at the top of a boom says little about how a company will come through the bust.

[^nbc]: [NBC News and the Associated Press, "Home Depot CEO Nardelli quits", 3 January 2007](https://www.nbcnews.com/id/wbna16451112){:target="_blank"}
[^lowes]: [Lowe's, "Our History"](https://corporate.lowes.com/who-we-are/our-history){:target="_blank"}
[^acsi]: [Lowe's, "Consumer Spending Growth Likely to Remain Strong as Customer Satisfaction Hits All-Time High", 20 February 2007, citing the American Customer Satisfaction Index](https://corporate.lowes.com/newsroom/press-releases/consumer-spending-growth-likely-remain-strong-customer-satisfaction-hits-all-time-high-02-20-07){:target="_blank"}
[^hdsupply]: [The Home Depot, "The Home Depot Agrees to Revised Terms of Sale of HD Supply", 28 August 2007 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000354950/000110465907065548/a07-22761_1ex99d1.htm){:target="_blank"}
[^upi]: [UPI, "Home Depot to close stores, cut 7,000 jobs", 26 January 2009](https://www.upi.com/Business_News/2009/01/26/Home-Depot-to-close-stores-cut-7000-jobs/UPI-64561233000199/){:target="_blank"}
[^nar]: [National Association of Realtors, republishing the Associated Press, "2023 Was Slowest Year For US Home Sales In Nearly 30 Years As High Mortgage Rates Frustrated Buyers", 19 January 2024](https://www.nar.realtor/press-releases/in-the-news/2023-was-slowest-year-for-us-home-sales-in-nearly-30-years-as-high-mortgage-rates-frustrated-buyers){:target="_blank"}
[^rh]: [RH, Annual Report on Form 10-K for the fiscal year ended 3 February 2024](https://www.sec.gov/Archives/edgar/data/1528849/000155837024004248/rh-20240203x10k.htm){:target="_blank"}

### Data and method

**Source:** the annual accounts of Home Depot (ticker HD) and Lowe's (LOW) from the fiscal year to January 1986, those of RH and Williams-Sonoma (WSM) from 2017, and the daily share prices of all four and the S&P 500 (^GSPC) are from FinancialModelingPrep. Nardelli's departure and severance follow NBC News and the Associated Press of 3 January 2007, the sale of HD Supply Home Depot's release of 28 August 2007, the EXPO closures UPI of 26 January 2009, the satisfaction scores the American Customer Satisfaction Index as quoted by Lowe's, the 2023 home sales the National Association of Realtors, and RH's share buybacks its annual report for fiscal 2023.

**How the series is built:** all four companies have fiscal years that end on a weekend day close to 31 January, shown under the year in which they start, so 2005 is the year to January 2006. Home Depot's figures from 2006 leave out HD Supply, which it reported as a discontinued business after the sale; 2005 and earlier include it. Operating margin is operating income as a share of revenue. Return on invested capital is operating income taxed at the effective tax rate, divided by the average of shareholders' equity plus total debt at the start and end of the year. Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.

**What I did to it:** revenue and capital spending are in billions of dollars. Home Depot's revenue was $2.76 billion in fiscal 1989 against $2.65 billion for Lowe's, $38.43 billion in 1999 against $3.82 billion in 1990, $79.02 billion in 2006, $66.18 billion in 2009 (16.2% less) and $164.68 billion in 2025; Lowe's had $18.78 billion in 2000, $43.24 billion in 2005, $46.93 billion in 2006, $47.22 billion in 2009 and $86.29 billion in 2025. Operating margins in 2005 were 11.5% for Home Depot and 10.8% for Lowe's. Home Depot's capital spending fell from $3.56 billion in 2007 to $1.85 billion in 2008; Lowe's spent $4.01 billion and $3.27 billion. Return on invested capital was 9.3% for Home Depot and 10.1% for Lowe's in 2008, and 27.7% and 13.8% in 2015. From the close of 4 December 2000 to that of 3 January 2007 the share prices changed by a factor of 1.008 for Home Depot, 3.169 for Lowe's and 1.069 for the S&P 500; from 29 December 2006 to 9 March 2009 by 0.454, 0.439 and 0.477; from 31 December 2010 to 31 December 2025 by 9.82, 9.62 and 5.44. Home Depot's close of 31 December 1999 was first passed on 1 March 2013. RH's operating margin was 24.8% in fiscal 2021 and 11.3% in 2025, Williams-Sonoma's 17.6% and 18.1%; RH bought back $1.00 billion of shares in fiscal 2022 and $1.25 billion in 2023. From 31 December 2019 to 31 December 2025 the share price of Williams-Sonoma changed by a factor of 4.86, that of RH by 0.84 and the S&P 500 by 2.12.

**Limits:** the accounts give the whole company, so sales at existing stores and the number of stores are not in the data, and the part of Lowe's growth that came from new stores rests on its capital spending. From 2019 total debt includes the leases of stores, and large share buybacks left both Home Depot and Lowe's with little or negative equity in some later years, which raises their return on invested capital. Price lines leave out dividends, which understates what a shareholder earned. The reasons for the gap between the two companies are my reading of the events; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Michael Porter (1996), "[What Is Strategy?](https://hbr.org/1996/11/what-is-strategy){:target="_blank"}", Harvard Business Review, on why running a business more efficiently than a rival rarely gives a lasting lead. Knowledge at Wharton (2007), "[Home Unimprovement: Was Nardelli's Tenure at Home Depot a Blueprint for Failure?](https://knowledge.wharton.upenn.edu/podcast/knowledge-at-wharton-podcast/home-unimprovement-was-nardellis-tenure-at-home-depot-a-blueprint-for-failure/){:target="_blank"}", 10 January 2007, Wharton professors on what his methods did to the stores and the staff.

{% include ft-charts-script.html %}
