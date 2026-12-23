---
title: "Amazon After the Dot-Com Crash: Shares Fell 94%, Sales Doubled"
seo_title: "Amazon After the Dot-Com Crash: Shares Down 94%, Sales Up"
date: 2027-12-28 15:00:00 +0100
last_modified_at: 2027-06-15
permalink: /articles/amazon-dot-com-crash
excerpt: "When the internet bubble burst, Amazon's shares lost almost all of their value while its sales kept growing. They recovered as the business started to pay for itself."
description: "Amazon after the dot-com crash in numbers: the shares fell 94% from 1999 to 2001 while revenue nearly doubled, and free cash flow turned positive in 2002."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "At the end of 1999 Amazon was the best-known company of the internet boom, and its founder was TIME's Person of the Year. Then the boom ended."
cover:
  image: /assets/images/articles/amazon-dot-com-crash/cover.jpg
  alt: "A tall art deco brick building with stepped towers and a newer glass wing on top of a wooded hill in Seattle, under a clear blue sky."
  credit: "The former Marine Hospital on Beacon Hill, Seattle, which housed Amazon's headquarters, Joe Mabel, August 2007, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Seattle_-_Pacific_Medical_Center_06.jpg"
  position: "50% 38%"
  creator: "Joe Mabel"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In the last week of 1999 TIME magazine named Jeff Bezos its Person of the Year.[^time] Five years earlier he had started Amazon in Seattle as a bookshop on the internet, and by then it was selling much more than books, to people who were only just getting used to shopping online. On 10 December 1999 its shares closed at a record, although Amazon lost a lot of money every year.

When the internet bubble burst, Amazon's shares lost almost everything over the next two years, while the company kept selling more. How does a business that keeps growing come so close to being written off by the stock market, and what brought it back? I follow that question through Amazon's share price against the S&P 500 from 1999 to 2003 and its annual accounts from 1997, its first year on the stock market, to 2004.

## The Bubble Burst and Amazon Fell With It

In March 2000 the Nasdaq Composite, the index of the exchange where most internet companies were listed, reached its peak and began to fall. For years investors had bought almost any company with '.com' in its name, on the promise that it would one day earn a lot of money. Now they started to ask when that day would come, and which of these companies would still have the cash to get there. Amazon had grown fast with borrowed money and was still losing a lot of money. Amazon's share price and the S&P 500, both set to 100 at Amazon's record close:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 10 December 1999, Amazon's record close
rebased = prices / prices.loc["1999-12-10"] * 100
first_tab = rebased.loc["1999-01-01":"2003-12-31"]
second_tab = rebased.loc["1999-01-01":"2025-12-31"]

lowest = rebased["AMZN"].loc["2000":"2003"].agg(["min", "idxmin"])
end_of_year = rebased.loc[["2000-12-29", "2001-12-31", "2002-12-31", "2003-12-31"]]
low_to_end_2003 = prices.loc["2003-12-31", "AMZN"] / prices["AMZN"].loc["2000":"2003"].min()
at_index_low = prices.loc["2002-10-09", "AMZN"] / prices["AMZN"].loc["2000":"2003"].min()
back_above_record = prices["AMZN"].loc["2000":].gt(prices.loc["1999-12-10", "AMZN"]).idxmax()

# the years after: the fall of 2022 and the level at the end of 2025
change_2022 = prices.loc["2022-12-30", "AMZN"] / prices.loc["2021-12-31", "AMZN"] - 1
end_2025 = prices.loc["2025-12-31", "AMZN"]
times_record = rebased.loc["2025-12-31"] / 100
```
{% endcapture %}
{% include ft-chart.html id="amz-price" src="/assets/data/article-charts.json" label="Share price of Amazon and the S&P 500, weekly closing prices with 10 December 1999 set to 100, January 1999 to December 2003 and January 1999 to December 2025" code=code_price mcp="What were the daily closing prices of Amazon (AMZN) and the S&P 500 (^GSPC) from 1 January 1999 to 31 December 2025, how far below its close of 10 December 1999 was Amazon at its lowest close and at the end of 2003, on which date did it first close above that level again, and how many times that level was it at the end of 2025?" %}

**Within two years Amazon's shares had lost almost all of their value, while the wider market lost about a quarter.**

Most of the fall came in 2000 itself, as investors turned away from internet companies in general. Early in 2001 Amazon cut jobs and closed one of its distribution centres, in McDonough, Georgia.[^restructuring] Then the American economy slipped into recession, and after the attacks of 11 September the shares reached their lowest close at the end of that month, 94% below the record. I wrote about the wider bubble in [the dot-com crash of 2000](/articles/dot-com-bubble-2000).

## Customers Kept Buying More

Anyone who looked only at Amazon's shop in those years would have seen a very different company. Its revenue and its margins from 1997 to 2004:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2004-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Gross Profit", "Operating Income", "Net Income", "Weighted Average Shares"], "1997":"2004"]

margins = income.loc[["Gross Profit", "Operating Income", "Net Income"]] / income.loc["Revenue"]
revenue_growth = income.loc["Revenue"].pct_change()

# the share price split into sales per share and the price-to-sales ratio
price_to_sales = toolkit.ratios.get_price_to_sales_ratio()
sales_per_share = income.loc["Revenue"] / income.loc["Weighted Average Shares"]
```
{% endcapture %}
{% include ft-chart.html id="amz-revenue" src="/assets/data/article-charts.json" label="Revenue of Amazon in billions of dollars and its gross, operating and net margin per year, 1997 to 2004" code=code_revenue mcp="What were the revenue, gross margin, operating margin and net margin of Amazon (AMZN) in each year from 1997 to 2004, and what was its price-to-sales ratio at the end of each year?" %}

**In the two years its shares collapsed, Amazon's sales nearly doubled.**

The price-to-sales ratio, the market value of the shares divided by a year's revenue, shows where the fall came from. At the end of 1999 investors paid about 15 times a year's sales for Amazon, and two years later little more than one, so the fall in the share price came from that collapsing ratio. The share price of 1999 only made sense if very fast growth carried on for many years, and in 2001, the year of the recession, growth slowed sharply instead.

Next to that, the business itself got better. Amazon kept a larger part of each sale as gross profit (what is left after paying for the goods) in 2001 than in 1999, and its operating losses shrank quickly as a share of revenue. Part of the losses of those years were charges related to the companies Amazon had bought at the height of the boom and to the restructuring. In 2002 Amazon made an operating profit over a full year for the first time as a listed company, if a small one.

## The Question Was Whether the Cash Would Last

A company that loses money can only keep going as long as its cash lasts, and Amazon owed a lot. It had raised much of its money by borrowing through bonds, most of them convertible notes, which holders could swap for shares. By the end of 2000 its debt was about twice its cash. What came in from the business, what went out on buildings and equipment, and how its cash compared with its debt:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2004-12-31", enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement()
cash_flow = cash_flow.loc[["Operating Cash Flow", "Capital Expenditure", "Free Cash Flow", "Change in Working Capital", "Change in Accounts Payables", "Net Debt Issued", "Net Income"], "1997":"2004"] / 1e9

balance = toolkit.get_balance_sheet_statement()
balance = balance.loc[["Cash and Short Term Investments", "Total Debt", "Total Equity"], "1997":"2004"] / 1e9

interest = toolkit.get_income_statement().loc["Interest Expense", "1997":"2004"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="amz-cash" src="/assets/data/article-charts.json" label="Cash from operations, capital spending and free cash flow of Amazon, and its cash and short-term investments against total debt, per year in billions of dollars, 1997 to 2004" code=code_cash mcp="What were the operating cash flow, capital expenditure and free cash flow of Amazon (AMZN) in each year from 1997 to 2004, and what were its cash and short-term investments, total debt, total equity and interest expense at the end of each year?" %}

**In 2002 Amazon's business began to bring in more cash than it spent.**

Free cash flow is the cash from the business minus the money spent on buildings and equipment, a measure Amazon reported itself.[^fcf] Amazon spent far less on new buildings and equipment after 1999. As its sales grew, so did the money it owed its suppliers, and that cash stayed in the business until the bills were paid. In January 2002 Amazon reported a small net profit for the last quarter of 2001.[^q4] A year later it started paying back its debt.

The shares had reached their low in September 2001, months before the accounts showed a full year of positive free cash flow. My reading is that the cash is what kept the recovery going. Once it came in, the market no longer had to wonder whether Amazon would run out of money and have to raise more on whatever terms it could get. The data shows the timing, not what was in investors' minds.

The shares had started to climb soon after their low, while the S&P 500 kept falling until the autumn of 2002. By the end of 2003 they were many times their low and still well below the record, and only in October 2009, almost ten years after they set it, did they close above it again. From there they went far higher, although they lost half their value in 2022, the year the Federal Reserve raised interest rates quickly to fight inflation. In December 2025 they stood at about 43 times their record close of 1999, against less than five times for the S&P 500.

## Then and Now: Zoom Never Ran Short of Cash

Twenty years later Zoom went through something that looked much the same. In 2020 the pandemic sent office work home and onto video calls, and in October that year Zoom's shares reached their record, before offices and schools opened again. Zoom and the S&P 500 to the end of 2023, and Zoom's revenue and free cash flow per fiscal year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ZM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-04-18", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 19 October 2020, Zoom's record close
rebased = prices.loc["2020-01-01":"2023-12-31"] / prices.loc["2020-10-19"] * 100
end_of_2023 = rebased.loc["2023-12-29"]

# Zoom's fiscal year ends on 31 January: the year labelled 2023 runs to January 2024
revenue = toolkit.get_income_statement().loc["Revenue", "2019":"2023"] / 1e9
free_cash_flow = toolkit.get_cash_flow_statement().loc["Free Cash Flow", "2019":"2023"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="amz-then-now" src="/assets/data/article-charts.json" label="Share price of Zoom and the S&P 500, weekly closing prices with 19 October 2020 set to 100, January 2020 to December 2023, and Zoom's revenue and free cash flow per fiscal year to January, 2020 to 2024" code=code_then_now mcp="What were the daily closing prices of Zoom (ZM) and the S&P 500 (^GSPC) from 1 January 2020 to 31 December 2023, how far below its close of 19 October 2020 was Zoom at the end of 2023, and what were its revenue and free cash flow in each fiscal year from 2020 to 2024?" %}

**By the end of 2023 Zoom's shares had lost close to nine tenths of their value, while the S&P 500 had risen.**

Over the three fiscal years to January 2024 Zoom's revenue still grew by about 70%, and its free cash flow stayed above a billion dollars a year. As with Amazon, the price paid for each dollar of sales collapsed, and growth could not make up for it. However, the story after that was quite different. Amazon's shares recovered as its cash flow turned positive, and its growth picked up again in 2002 and 2003. Zoom never had a cash problem to solve, and by its fiscal year to January 2024 its revenue was barely growing, so nothing in its accounts gave the market a reason to pay more. Based on these two cases, I would look at three things together: free cash flow, the growth of revenue and the price-to-sales ratio against its own history. None of them says what the shares are worth.

[^time]: [TIME, Person of the Year 1999: Jeffrey Preston Bezos, 27 December 1999](https://content.time.com/time/subscriber/article/0,33009,992927,00.html){:target="_blank"}
[^restructuring]: [Amazon, annual report on Form 10-K for 2001](https://www.sec.gov/Archives/edgar/data/1018724/000103221002000059/d10k405.htm){:target="_blank"}
[^q4]: [Amazon, results for the fourth quarter of 2001, 22 January 2002](https://www.sec.gov/Archives/edgar/data/1018724/000103221002000059/dex991.htm){:target="_blank"}
[^fcf]: [Amazon, annual report on Form 10-K for 2002](https://www.sec.gov/Archives/edgar/data/1018724/000095014903000355/v87419ore10vk.htm){:target="_blank"}

### Data and method

**Source:** the daily closing prices of Amazon and Zoom on Nasdaq and of the S&P 500, and the annual statements of Amazon for 1997 to 2004 and of Zoom for its fiscal years to January 2020 to 2024, all from FinancialModelingPrep. The restructuring of early 2001, the charges for goodwill, impairments and restructuring, and the bond issues are from Amazon's [annual report on Form 10-K for 2001](https://www.sec.gov/Archives/edgar/data/1018724/000103221002000059/d10k405.htm){:target="_blank"}. The profit of the fourth quarter of 2001 is from [Amazon's results release of 22 January 2002](https://www.sec.gov/Archives/edgar/data/1018724/000103221002000059/dex991.htm){:target="_blank"}, and Amazon's own definition of free cash flow, operating cash flow less purchases of fixed assets, from its [10-K for 2002](https://www.sec.gov/Archives/edgar/data/1018724/000095014903000355/v87419ore10vk.htm){:target="_blank"}.

**How the series is built:** the share prices are in dollars, adjusted for splits; neither company paid dividends in these years, and the S&P 500 is a price index. Amazon's fiscal year is the calendar year, and Zoom's ends on 31 January. Free cash flow is the cash from operations minus capital spending.

**What I did to it:** the share prices are set to 100 on 10 December 1999 for Amazon and on 19 October 2020 for Zoom, and the charts show the last close of each week. The margins divide gross profit, operating income and net income by revenue. To split the fall in the share price into sales and valuation, I use the price-to-sales ratio at the end of 1999 and 2001 and revenue per share, based on the weighted average number of shares of each year. Zoom's fiscal years are labelled by the year in which they end.

**Limits:** the daily prices of Amazon in the source start on 15 May 1997, its first day of trading, and its statements start in 1997. Amazon's accounts for these years are as reported then, with a yearly write-off of goodwill (what it paid for companies above the value of their assets) that accounting rules dropped from 2002, so the operating losses of 1999 to 2001 include charges a later company would not show. The reason I give for the recovery of the shares is a reading the numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-sales ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eli Ofek and Matthew Richardson, "[DotCom Mania: The Rise and Fall of Internet Stock Prices](https://doi.org/10.1111/1540-6261.00560){:target="_blank"}" (Journal of Finance, 2003), on how short selling limits and lock-up expiries shaped the prices of internet shares. Ľuboš Pástor and Pietro Veronesi, "[Was There a Nasdaq Bubble in the Late 1990s?](https://doi.org/10.1016/j.jfineco.2005.05.009){:target="_blank"}" (Journal of Financial Economics, 2006), on how uncertainty about future profitability raises the value of young firms. Amazon, [annual report on Form 10-K for 2002](https://www.sec.gov/Archives/edgar/data/1018724/000095014903000355/v87419ore10vk.htm){:target="_blank"}, the first year of positive free cash flow.

{% include ft-charts-script.html %}
