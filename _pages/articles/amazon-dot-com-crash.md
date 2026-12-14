---
title: "Amazon After the Dot-Com Crash: Shares Fell 94%, Sales Doubled"
seo_title: "Amazon After the Dot-Com Crash: Shares Down 94%, Sales Up"
date: 2027-06-15 15:00:00 +0200
last_modified_at: 2027-06-15
permalink: /articles/amazon-dot-com-crash
excerpt: "Amazon's shares fell 94.4% between 10 December 1999 and 28 September 2001, while its revenue grew from $1.64 billion in 1999 to $3.12 billion in 2001. Its free cash flow turned positive in 2002, and the shares were 8.8 times their low by the end of 2003."
description: "Amazon after the dot-com crash in numbers: the shares fell 94% from 1999 to 2001 while revenue nearly doubled, and free cash flow turned positive in 2002."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Between 1999 and 2001 Amazon sold more every year, while its shares lost almost all of their value. They only turned once the business started to pay for itself."
key_points:
  - "Amazon's shares closed 94.4% below their record of 10 December 1999 on 28 September 2001, when the S&P 500 was 26.5% lower, while its revenue grew from $1.64 billion in 1999 to $3.12 billion in 2001."
  - "Free cash flow went from minus $378 million in 1999 to plus $135 million in 2002, as capital spending fell from $287 million to $39 million and working capital brought in $176 million."
  - "By the end of 2003 the shares were 8.8 times their low and still 51% below the 1999 record, which they only passed again on 23 October 2009."
cover:
  image: /assets/images/articles/amazon-dot-com-crash/cover.jpg
  alt: "A tall art deco brick building with stepped towers and a newer glass wing on top of a wooded hill in Seattle, under a clear blue sky."
  credit: "The former Marine Hospital on Beacon Hill, Seattle, which housed Amazon's headquarters, Joe Mabel, August 2007, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Seattle_-_Pacific_Medical_Center_06.jpg"
  position: "50% 38%"
  creator: "Joe Mabel"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

Amazon's shares closed at $106.69 on 10 December 1999, or $5.33 after its share split of 2022. On 28 September 2001 they closed 94.4% lower, while the S&P 500 had lost 26.5% over the same months.

Amazon did not shrink in those 21 months. Its revenue grew from $1.64 billion in 1999 to $3.12 billion in 2001, close to double, and it grew in every year after that. What the market took away was mostly the price it paid for each dollar of sales, which fell from 15.2 times at the end of 1999 to 1.3 times two years later, while Amazon was still burning cash. The shares only began to recover once the company paid for itself: free cash flow, the cash from operations minus capital spending, turned positive in 2002. I follow the episode through Amazon's daily share price against the S&P 500 from January 1999 to December 2003 and its annual statements for 1997 to 2004.

## The Shares Lost 94% in 21 Months

Amazon's share price fell much further than the market and for longer, first when the internet boom ended in 2000, then with the losses that followed and again in the recession of 2001. Amazon and the S&P 500 from January 1999 to December 2003, both set to 100 at Amazon's record close of 10 December 1999, and in the second tab the same series up to December 2025:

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

**At its lowest close, on 28 September 2001, Amazon was 94.4% below its record, against 26.5% for the S&P 500.** Most of the fall came in the first year. By the end of 2000 the shares were 85.4% below the record, while the index was 6.8% lower. Early in 2001 Amazon announced a restructuring that cut about 1,300 jobs and closed its fulfilment centre in McDonough, Georgia, and the year after that brought the recession and the attacks of 11 September.

The recovery started before the market's. The S&P 500 made its low on 9 October 2002, 45.2% below its level of 10 December 1999, and by then Amazon was already 2.8 times its own low. At the end of 2003 the shares were 8.8 times their low, which still left them 51% below the 1999 record. They closed above it again on 23 October 2009, almost ten years after they set it.

From there the shares went far above the old record, although they halved in 2022 on the way. In December 2025 they ended the month at $230.82, about 43 times the close of 10 December 1999, while the S&P 500 was 4.8 times its level of that day.

## Sales Kept Growing Through the Fall

The revenue line does not look like that of a company that lost 94% of its value. Revenue per year and the three margins from 1997, Amazon's first year as a listed company, to 2004, where the bars climb every year and the margins turn from deep losses to small profits:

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

**Revenue grew from $1.64 billion in 1999 to $3.12 billion in 2001, and the price-to-sales ratio at the end of those years fell from 15.2 to 1.3.** That ratio is the market value of the shares divided by a year's revenue. Between the end of 1999 and the end of 2001 sales per share rose 71% and the ratio fell by more than nine tenths, so the share price, the product of the two, ended 86% lower. Almost the whole fall came from the multiple.

The growth did slow. Revenue rose 68% in 2000 and only 13% in 2001, the slowest year in Amazon's history up to then, and the market had priced in far more. But the margins moved the other way. The gross margin went from 17.7% in 1999 to 25.6% in 2001, and the operating margin from minus 36.9% to minus 13.2%. Part of the losses of 2000 and 2001 were charges for the companies Amazon had bought in 1999 and for the restructuring, which the note to the chart lists. In 2002 the operating margin turned positive, at 1.6%, and growth picked up again to 26%.

## Free Cash Flow Turned Positive in 2002

For a company losing money, the cash matters more than the margin. Amazon's cash from operations, its capital spending and the free cash flow left over, and in the second tab its cash against its debt:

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

**Free cash flow went from minus $378 million in 1999 to plus $135 million in 2002.** Capital spending fell from $287 million to $39 million over those years. Next to that, the money Amazon owed its suppliers grew with its sales: its accounts payable rose by $157 million in 2002 alone, and that money stayed in the business until it was paid. In total, working capital brought in $176 million in 2002, more than the net loss of $149 million, so the business produced cash a year before it reported a profit.

The debt explains why the cash mattered so much. Amazon had borrowed through three bond issues between May 1998 and February 2000, most of it convertible notes, and its total debt stood at $2.14 billion at the end of 2000, against $1.10 billion of cash and short-term investments. Interest cost it $131 million that year and $143 million in 2002, and its shareholders' equity was below zero from the end of 2000 to the end of 2004. A company in that position that keeps burning cash has to raise more, on the market's terms. On 22 January 2002 Amazon reported a net profit of $5 million for the fourth quarter of 2001, and in 2003 it paid back $495 million more debt than it took on.

My reading is that this is what turned the shares around: in 2002 the market stopped asking whether Amazon would run out of money. The data shows the timing of the cash flow and the recovery, not what was in investors' minds.

I wrote about the bubble around it in [the dot-com crash of 2000](/articles/dot-com-bubble-2000), when the Nasdaq Composite lost 78%.

## Then and Now: Zoom Kept Its Cash and Lost 87%

Zoom later went through something similar, with a share price that fell by about nine tenths while the business kept growing. Its shares closed at a record of $568.34 on 19 October 2020, seven months into a pandemic that moved a large part of office work onto video calls. Zoom and the S&P 500 to the end of 2023, and its revenue and free cash flow per fiscal year:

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

**Zoom's shares ended 2023 87.3% below their record, while the S&P 500 was 39.2% higher.** Over the same years revenue grew from $2.65 billion in the fiscal year to January 2021 to $4.53 billion in the year to January 2024, 71% more, and free cash flow stayed between $1.19 billion and $1.47 billion a year.

In both cases the price paid for each dollar of sales collapsed, and growth in sales could not make up for it. However, what came after was quite different. Amazon's shares turned once its cash flow did, and its growth picked up again to 26% and 34% in 2002 and 2003. Zoom never had a cash problem to solve, and its revenue growth slowed to 3% in its fiscal year to January 2024, so nothing in its accounts gave the market a reason to pay more. From these two cases, the series I would read together are free cash flow, the growth of revenue and the price-to-sales ratio against its own history. None of them says what the shares are worth.

### Data and method

**Source:** the daily closing prices of Amazon and Zoom on Nasdaq and of the S&P 500, and the annual statements of Amazon for 1997 to 2004 and of Zoom for its fiscal years to January 2020 to 2024, all from FinancialModelingPrep. The restructuring of early 2001, the charges for goodwill, impairments and restructuring, and the bond issues are from Amazon's [annual report on Form 10-K for 2001](https://www.sec.gov/Archives/edgar/data/1018724/000103221002000059/d10k405.htm){:target="_blank"}. The profit of the fourth quarter of 2001 is from [Amazon's results release of 22 January 2002](https://www.sec.gov/Archives/edgar/data/1018724/000103221002000059/dex991.htm){:target="_blank"}, and Amazon's own definition of free cash flow, operating cash flow less purchases of fixed assets, from its [10-K for 2002](https://www.sec.gov/Archives/edgar/data/1018724/000095014903000355/v87419ore10vk.htm){:target="_blank"}.

**How the series is built:** the share prices are in dollars, adjusted for splits; neither company paid dividends in these years, and the S&P 500 is a price index. Amazon's fiscal year is the calendar year, and Zoom's ends on 31 January. Free cash flow is the cash from operations minus capital spending.

**What I did to it:** the share prices are set to 100 on 10 December 1999 for Amazon and on 19 October 2020 for Zoom, and the charts show the last close of each week. The margins divide gross profit, operating income and net income by revenue. The split of the share price uses the price-to-sales ratio at the end of 1999 and 2001 and revenue per share over the weighted average number of shares of each year. Zoom's fiscal years are labelled by the year in which they end.

**Limits:** the daily prices of Amazon in the source start on 15 May 1997, its first day of trading, and its statements in 1997. Amazon's accounts for these years are as reported then, with the amortisation of goodwill that was dropped from 2002, so the operating losses of 1999 to 2001 include charges a later company would not show. The reason I give for the recovery of the shares is a reading the numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-sales ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eli Ofek and Matthew Richardson, "[DotCom Mania: The Rise and Fall of Internet Stock Prices](https://doi.org/10.1111/1540-6261.00560){:target="_blank"}" (Journal of Finance, 2003), on how short selling limits and lock-up expiries shaped the prices of internet shares. Ľuboš Pástor and Pietro Veronesi, "[Was There a Nasdaq Bubble in the Late 1990s?](https://doi.org/10.1016/j.jfineco.2005.05.009){:target="_blank"}" (Journal of Financial Economics, 2006), on how uncertainty about future profitability raises the value of young firms. Amazon, [annual report on Form 10-K for 2002](https://www.sec.gov/Archives/edgar/data/1018724/000095014903000355/v87419ore10vk.htm){:target="_blank"}, the first year of positive free cash flow.

{% include ft-charts-script.html %}
