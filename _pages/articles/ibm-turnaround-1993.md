---
title: "IBM's $8 Billion Loss in 1993 and Gerstner's Turnaround"
seo_title: "IBM's 1993 Loss and Gerstner's Turnaround in Numbers"
date: 2027-01-12 15:00:00 +0100
last_modified_at: 2027-01-12
permalink: /articles/ibm-turnaround-1993
excerpt: "IBM lost $8,101 million in 1993 on revenue that was only 9.1% below its 1990 peak. Three restructuring charges of $24.3 billion took more than half of the equity, and profit was back in 1994."
description: "IBM's 1993 loss in numbers: $8.1 billion on revenue only 9.1% lower, $24.3 billion of restructuring charges, Gerstner's cost cuts and the move from mainframes to services."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "IBM kept most of its sales in the early 1990s, but the price of its mainframes fell. The accounts show how little revenue has to fall to wipe out a profit, and what the repair cost shareholders and staff."
key_points:
  - "IBM's revenue fell 9.1% between 1990 and 1993, to $62,716 million from $69,018 million, while income before tax went to a loss of $8,797 million from a profit of $10,203 million."
  - "Three restructuring charges added up to $24,325 million, shareholders' equity fell 53.9% in three years to $19,738 million, and the workforce went to 219,839 at the end of 1994 from 344,396 three years earlier."
  - "Running costs fell by $5,769 million in two years, which brought the profit back in 1994. The equity was not rebuilt, because from 1995 to 2000 IBM paid out 105.2% of its net income in buybacks and dividends, and debt rose to $28,576 million."
cover:
  image: /assets/images/articles/ibm-turnaround-1993/cover.jpg
  alt: "Black-and-white photo of a mainframe computer room in 1969: an operator types at a console in the foreground, with rows of tape drives and two men standing behind him."
  credit: "An IBM System/360 mainframe at the US Department of Agriculture, 29 October 1969, Warren K. Leffler, public domain (Library of Congress via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Dept_of_Agriculture_Computer_Room.jpg"
  position: "50% 50%"
  creator: "Warren K. Leffler"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

International Business Machines (IBM) lost $8,101 million in 1993, on revenue of $62,716 million. Three years earlier it had made a profit of $6,020 million on revenue of $69,018 million.

How does a company lose $8 billion when its revenue is only 9.1% lower? The price of its most profitable product, the mainframe computer, fell faster than IBM could bring down its costs, and the bill for bringing those costs down came in three restructuring charges of $24.3 billion in total. Profit returned in 1994, after the last of those charges. A company with high fixed costs and one product that carries the margin can lose its whole profit on a small fall in sales, which is why the cost side deserves as much attention as the revenue line. I follow IBM through its annual statements for 1985 to 2002, its daily share price against the S&P 500 from 1987 to 2002, and the annual reports it filed with the Securities and Exchange Commission (SEC).

## Revenue Fell 9% and Profit Fell by $19 Billion

IBM rented and sold mainframes, the large central computers of banks, insurers, airlines and governments, together with the software and the maintenance that came with them. In 1985 it kept 23.2% of its revenue as income before tax. By the early 1990s customers could do part of the same work on personal computers and on smaller machines from other makers, with chips from Intel and software from Microsoft ([how Microsoft has changed since its listing](/articles/microsoft-financial-history-finance-toolkit)). Revenue, income before tax and net income per year, and in the fourth tab revenue up to 2025:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Income Before Tax", "Net Income"], "1985":"2025"]

# the data has $62,668 million for 1994 and $73,424 million for 1996; these are IBM's annual reports
income.loc["Revenue", "1994"] = 64_052e6
income.loc["Revenue", "1996"] = 75_947e6

# the first three tabs: the years around the turnaround
turnaround = income.loc[:, "1985":"2002"]

revenue_1990_to_1993 = income.loc["Revenue", "1993"] / income.loc["Revenue", "1990"] - 1
swing_before_tax = income.loc["Income Before Tax", "1993"] - income.loc["Income Before Tax", "1990"]

# from 2019 the revenue leaves out Kyndryl, which IBM split off in 2021
highest_revenue = income.loc["Revenue"].agg(["max", "idxmax"])
pre_tax_margin_2025 = income.loc["Income Before Tax", "2025"] / income.loc["Revenue", "2025"]
```
{% endcapture %}
{% include ft-chart.html id="ibm-profit" src="/assets/data/article-charts.json" label="Revenue, income before tax and net income of IBM per year, 1985 to 2002, and revenue from 1985 to 2025" code=code_profit mcp="What were the revenue, the income before tax and the net income of IBM in each year from 1985 to 2025, and how much did revenue fall between 1990 and 1993?" %}

**Revenue fell 9.1% between 1990 and 1993, and income before tax fell by $19,000 million, to a loss of $8,797 million from a profit of $10,203 million.** The fall in profit was three times the fall in revenue of $6,302 million. A company with costs that move with its sales would have lost roughly a tenth of its profit.

The annual report of 1993 shows where the difference went. Revenue from processors, which are mostly mainframes, fell 27.6% in that year alone, which the report puts down to price pressure. The gross margin on all hardware, revenue less the cost of making it as a share of revenue, was 49.9% in 1991 and 32.3% in 1993. Revenue from personal systems rose 23.3% in 1993, at a much lower margin, so IBM replaced part of the revenue it lost and none of the profit.

Revenue reached its highest level in 2011, at $106,916 million, and then fell for six years in a row. In November 2021 IBM split off Kyndryl, the part of its services business that manages the computer systems of other companies, and the revenue from 2019 onwards leaves it out. Without Kyndryl revenue rose every year after 2020. In 2025 it was $67,536 million, and income before tax was $10,328 million, or 15.3% of revenue.

## Three Charges of $24.3 Billion Halved the Equity

The costs of IBM were built for the revenue and the prices of the 1980s. At the end of 1991 it had 344,396 employees, many of them with the expectation of a job for life. Bringing that down cost money first. A restructuring charge is the expected cost of redundancies, closed factories and offices, and written-off equipment, booked as one amount in the year of the decision. Equity, debt and the dividend through those years:

{% capture code_equity %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-01", end_date="2002-12-31")

balance = toolkit.get_balance_sheet_statement().loc[:, "1988":"2002"]
equity = balance.loc["Total Shareholder Equity"]
debt = balance.loc["Short Term Debt"] + balance.loc["Long Term Debt"]

cash_flow = toolkit.get_cash_flow_statement().loc[:, "1989":"2002"]
dividends_paid = -cash_flow.loc["Dividends Paid"]

equity_1990_to_1993 = equity["1993"] / equity["1990"] - 1

# the restructuring charges of 1991, 1992 and 1993 from the annual reports, against the equity of 1990
charges = 3_735e6 + 11_645e6 + 8_945e6
share_of_equity = charges / equity["1990"]
```
{% endcapture %}
{% include ft-chart.html id="ibm-equity" src="/assets/data/article-charts.json" label="Shareholders' equity and debt of IBM at the end of each year, 1988 to 2002, and dividends paid per year" code=code_equity mcp="What were the total shareholder equity, the short-term debt and the long-term debt of IBM at the end of each year from 1988 to 2002, and how much did it pay in dividends in each of those years?" %}

**IBM booked restructuring charges of $3,735 million in 1991, $11,645 million in 1992 and $8,945 million in 1993, together $24,325 million, which is 56.8% of the equity it had at the end of 1990.** Without those charges income before tax would have been $3,856 million, $2,619 million and $148 million. The business itself went from a large profit to break-even in three years, and the charges turned that into the losses in the chart.

Shareholders saw their equity fall 53.9%, to $19,738 million at the end of 1993 from $42,832 million at the end of 1990. Next to that, IBM cut its dividend twice in 1993, in January and in July, to $0.25 a quarter from $1.21. It had paid $2,765 million in dividends in 1992, a year with a loss of $4,965 million, and paid $662 million in 1994.

For employees the cuts went further. The number at IBM and its wholly owned subsidiaries fell to 219,839 at the end of 1994, which is 36.2% lower than three years earlier. The 1993 report puts the count at the end of that year more than 150,000 below the peak of 1986.

The management changed halfway. In January 1993 the chief executive, John Akers, announced that he would leave, and in April 1993 Louis Gerstner took over. He came from RJR Nabisco, a food and tobacco company, and was the first chief executive of IBM from outside the company. The largest part of the cuts was decided before he came, and the charge of 1993, which was taken in the second quarter, was his.

## Costs Fell by $5.8 Billion in Two Years

Profit came back in 1994, and it came from the cost side. Income before tax was $5,155 million in that year, on revenue that was 2.1% higher than in 1993. The pre-tax margin is income before tax as a share of revenue. The running costs in the second tab are selling, general and administrative expenses plus research and development, so everything between gross profit and operating profit except the restructuring charges:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2002-12-31")

income = toolkit.get_income_statement().loc[:, "1985":"2002"]

# the data has $62,668 million for 1994 and $73,424 million for 1996; these are IBM's annual reports
income.loc["Revenue", "1994"] = 64_052e6
income.loc["Revenue", "1996"] = 75_947e6

pre_tax_margin = income.loc["Income Before Tax"] / income.loc["Revenue"]

# the data splits these costs from the restructuring charges from 1992
running_costs = income.loc["Selling, General and Administrative Expenses"] + income.loc["Research and Development Expenses"]
running_costs = running_costs.loc["1992":"2002"]

fall_1992_to_1994 = running_costs["1994"] - running_costs["1992"]
share_of_revenue = running_costs / income.loc["Revenue", "1992":"2002"]
```
{% endcapture %}
{% include ft-chart.html id="ibm-margin" src="/assets/data/article-charts.json" label="Income before tax as a share of revenue of IBM, 1985 to 2002, and its selling, administrative and research costs, 1992 to 2002" code=code_margin mcp="What were the income before tax, the revenue, the selling, general and administrative expenses and the research and development expenses of IBM in each year from 1985 to 2002?" %}

**Running costs fell by $5,769 million between 1992 and 1994, to $20,279 million from $26,048 million, which is 22.1% in two years.** As a share of revenue they went to 31.7% from 40.4%.

The gross margin did little in that year. It was 39.5% in 1994 against 38.5% in 1993, according to the annual report, so prices had stopped falling and had not recovered. The profit of 1994 came from the lower costs and from the absence of a new charge.

The costs stayed down when sales came back. Revenue passed its 1990 level in 1995 and was 26.8% higher in 2002 than in 1994, while running costs were 15.8% higher. The pre-tax margin reached 13.4% in 1999. In no year to 2002 did it come near the 23.2% of 1985, because the prices that had earned that margin were gone.

Growth came from services. Under Akers IBM had been turning its divisions into autonomous units, which the 1993 report calls 'an emerging federation of companies'. In 1993 that changed to 'remaining an integrated provider of information technology', so one company that sells hardware, software and the people to make them work together. In 1993 services including maintenance were $17,006 million, or 27.1% of revenue, and hardware was 48.8%. In 2002 the Global Services segment had revenue of $36,360 million, which was 44.8% of the total, and hardware had fallen to 33.8%.

Services earn less on each dollar than mainframes did. The gross margin of Global Services was 26.3% in 2002, and that of the whole company was 37.3%, against 45.6% in 1992. A services contract does bring revenue for years with little capital, and it needs people more than factories. IBM had 315,889 employees at the end of 2002. That is 43.7% more than in 1994, on revenue that was 26.8% higher.

## Buybacks and Dividends Took 105% of Profit

IBM did not use the profits of the recovery to rebuild the equity it had lost. In 1995 it started to buy back its own shares, and it kept doing so every year. Net income against what went back to shareholders, and the number of shares:

{% capture code_payout %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2002-12-31")

income = toolkit.get_income_statement().loc[:, "1985":"2002"]
cash_flow = toolkit.get_cash_flow_statement().loc[:, "1989":"2002"]

net_income = income.loc["Net Income", "1989":"2002"]
buybacks = -cash_flow.loc["Net Common Stock Issued"]  # shares bought back less shares issued
dividends = -cash_flow.loc["Dividends Paid"]
shares = income.loc["Weighted Average Shares"]

paid_out = (buybacks["1995":"2000"].sum() + dividends["1995":"2000"].sum()) / net_income["1995":"2000"].sum()

# growth of net income, of the number of shares and of net income per share
net_income_growth = net_income["2000"] / net_income["1995"] - 1
share_count_change = shares["2000"] / shares["1995"] - 1
per_share_growth = (net_income["2000"] / shares["2000"]) / (net_income["1995"] / shares["1995"]) - 1
```
{% endcapture %}
{% include ft-chart.html id="ibm-payout" src="/assets/data/article-charts.json" label="Net income, net share buybacks and dividends of IBM per year, 1989 to 2002, and its average number of shares, 1985 to 2002" code=code_payout mcp="What were the net income, the net common stock issued, the dividends paid and the weighted average number of shares of IBM in each year from 1989 to 2002?" %}

**From 1995 to 2000 IBM earned $37,671 million and paid out $39,629 million, of which $34,907 million in buybacks and $4,722 million in dividends, which is 105.2% of its net income.** The buybacks are net of the shares issued to employees. Equity was $20,624 million at the end of 2000, lower than at the end of 1994, and debt had risen to $28,576 million from $22,118 million.

The growth per share has two parts. Net income rose 96.1% between 1995 and 2000. The average number of shares fell 22.6%, so net income per share rose 153.4%. More than a third of the growth per share came from the lower share count.

The accounts do not show whether that was the best use of the money, but they do say something about the business that came out of the restructuring. A company that pays out more than it earns for six years and keeps growing needs little new capital, and services and software need less of it than factories for mainframes and disk drives do. On 31 December 2002 IBM sold its disk drive business to Hitachi.

## The Shares Fell 77% and Then Rose Sixfold

The share price shows how late the cuts came for investors, and how early the recovery was visible. The first tab runs from the highest close before the losses to the month in which Gerstner started, the second from there to the end of 2002, the year in which he handed over to Sam Palmisano:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-12-31", end_date="2002-12-31", benchmark_ticker="^GSPC")

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)
prices = prices.loc["1986-12-31":"2002-12-31"].dropna()

# set to 100 on the highest close before the losses, and on the last close before Gerstner started
before = prices.loc["1987-08-20":"1993-03-31"] / prices.loc["1987-08-20"] * 100
after = prices.loc["1993-03-31":] / prices.loc["1993-03-31"] * 100

lowest_close = prices["IBM"].loc[:"1993-12-31"].agg(["min", "idxmin"])
fall_to_the_low = prices.loc["1993-08-16"] / prices.loc["1987-08-20"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ibm-shares" src="/assets/data/article-charts.json" label="Share price of IBM and the S&P 500 without dividends, from 20 August 1987 to 31 March 1993 and from 31 March 1993 to 31 December 2002, each set to 100 at the start" code=code_shares mcp="What were the daily closing prices of IBM and the S&P 500 from 20 August 1987 to 31 December 2002, and how much did each change between 20 August 1987 and 16 August 1993 and between 31 March 1993 and 31 December 2002?" %}

**On 16 August 1993 IBM's shares closed 76.5% below their level of 20 August 1987, and the S&P 500 was 35.1% higher over the same six years.** The low came four and a half months after Gerstner started, and 19.4% below the close of 31 March 1993. It came within weeks of the second dividend cut and the last restructuring charge.

At the end of 1994, the first year with a profit, they stood 44.5% above the level of 31 March 1993, and the S&P 500 1.7%. They passed their high of 1987 on 21 May 1997, almost ten years after it. On 13 July 1999 they reached 10.8 times the level of March 1993, in the years in which almost every technology share rose.

At the end of 2002 the shares stood at 6.1 times the level of 31 March 1993, against 1.9 times for the S&P 500. They had lost 43.8% from the high of 1999. An investor who bought at the high of 1987 and held to the end of 2002 had 77.4% more in price after more than fifteen years, and the index had risen to 2.6 times its level over that period.

## Then and Now: Hitachi Earned Six Times as Much on 5% Less Revenue

Hitachi went through the same sequence between 2009 and 2019. In the year to 31 March 2009 it lost ¥787 billion, on revenue of ¥10,000 billion. Like IBM it was a company with many products, and several of them, such as televisions, displays and disk drives, had prices that kept falling. Revenue, operating income and net income per fiscal year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["6501.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2019-12-31", convert_currency=False)

income = toolkit.get_income_statement()
balance = toolkit.get_balance_sheet_statement()

# the columns carry the calendar year in which the fiscal year starts: 2008 is the year to 31 March 2009
revenue = income.loc["Revenue"] / 1e9
operating_income = income.loc["Operating Income"] / 1e9
net_income = income.loc["Net Income"] / 1e9
equity = balance.loc["Total Shareholder Equity"] / 1e9

revenue_2009_to_2019 = revenue["2018"] / revenue["2008"] - 1
operating_margin = operating_income / revenue
losses_in_four_years = net_income["2006":"2009"].sum()
```
{% endcapture %}
{% include ft-chart.html id="ibm-then-now" src="/assets/data/article-charts.json" label="Revenue, operating income and net income of Hitachi per fiscal year to 31 March, 2006 to 2019, in billions of yen" code=code_then_now mcp="What were the revenue, the operating income and the net income of Hitachi (6501.T) in yen in each fiscal year from the year to March 2006 to the year to March 2019?" %}

**Hitachi's operating income rose to ¥755 billion in the year to 31 March 2019 from ¥127 billion ten years earlier, on revenue that was 5.2% lower.** The operating margin went to 8.0% from 1.3%. The four years of losses to March 2010 added up to ¥985 billion, and equity halved in the year to March 2009 alone, to ¥1,050 billion.

The repair looked like IBM's. Takashi Kawamura became chairman, president and chief executive in April 2009. In the year that followed Hitachi spent ¥255.6 billion on buying out the outside shareholders of five listed subsidiaries, closed its factories for plasma display panels, and in March 2011 agreed to sell its disk drive business to Western Digital, according to its annual reports to the SEC. That was the business it had bought from IBM. It expanded what the reports call its Social Innovation Business, which is infrastructure together with the information technology that runs it.

In both companies the revenue line said little. IBM's revenue fell 9.1% on the way down and Hitachi's fell 5.2% on the way up, and in both cases profit moved by billions. For a company in this position I would read three lines next to revenue: the gross margin of the product that carries the profit, running costs as a share of revenue, and the restructuring charges against equity. At IBM the first fell to 32.3% from 49.9% in two years, and the third reached 56.8% of the equity before the second started to fall. Those lines show when the repair has been paid for, but I can't read from them whether customers will want what the company sells afterwards. At IBM that depended on the choice for services, and at Hitachi on the choice for infrastructure.

### Data and method

**Source:** the annual income statements, balance sheets and cash flow statements of IBM for 1985 to 2002, with its income statements up to 2025, and of Hitachi for the fiscal years to March 2006 to March 2019, and the daily closing prices of IBM and the S&P 500 from 1986 to 2002, all from FinancialModelingPrep. The restructuring charges, the reported net losses, the number of employees, the revenue and gross margin per category, the dividend per share and the dated events come from IBM's annual reports on Form 10-K, listed under Further reading. Gerstner's term as chief executive, April 1993 to March 2002, is from IBM's own [history page on Louis Gerstner](https://www.ibm.com/history/louis-gerstner){:target="_blank"}, and the date of the split from Kyndryl from its [Form 10-Q for the third quarter of 2021](https://www.sec.gov/Archives/edgar/data/51143/000155837021014734/ibm-20210930x10q.htm){:target="_blank"}. The steps Hitachi took come from its annual reports on Form 20-F for the years to [March 2009](https://www.sec.gov/Archives/edgar/data/47710/0001193125-09-155317.txt){:target="_blank"} and [March 2011](https://www.sec.gov/Archives/edgar/data/47710/0001193125-11-172867.txt){:target="_blank"}.

**How the series is built:** IBM's fiscal year is the calendar year, and Hitachi's ends on 31 March. The statements are as reported at the time, except that 2001 leaves out the disk drive business that was sold in 2002, 2012 and 2013 are as restated in the 2014 report, and 2019 and 2020 leave out Kyndryl. The share prices are adjusted for the share splits of 1997 and 1999 and not for dividends.

**What I did to it:** the pre-tax margin is income before tax divided by revenue. Running costs are selling, general and administrative expenses plus research and development. Debt is short-term plus long-term debt, because the total in the data for 1993 includes other payables. Buybacks are the shares bought back less the shares issued. For 1994 and 1996 the revenue in the data is 2.2% and 3.3% below IBM's annual reports, so I replaced those two values with the reported $64,052 million and $75,947 million. The share price lines are set to 100 on 20 August 1987 and on 31 March 1993, and the second one is drawn from every fifth trading day. Hitachi's figures are converted to billions of yen, and its fiscal years are named after the year in which they end.

**Limits:** the revenue of 2018 and that of 2019 can't be compared, because the second is without Kyndryl. IBM reported $77,147 million for 2019 before the split and $57,714 million after it. The net income in the data differs from the reported net loss in two years. For 1991 it leaves out an accounting charge for retiree health benefits, and for 1993 it is after preferred dividends, so the chart shows a loss of $8,148 million where IBM reported $8,101 million. The data splits running costs from restructuring charges only from 1992, so the cost comparison starts there. The services of 1993 and the Global Services segment of 2002 are not defined in exactly the same way. Share prices without dividends understate the return on IBM before 1993, when its dividend was high.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Business Machines, "[Annual Report on Form 10-K for the year ended December 31, 1993](https://www.sec.gov/Archives/edgar/data/51143/0000950112-94-000794.txt){:target="_blank"}" (March 1994), with the loss, the three restructuring charges, the fall in hardware margins and the number of employees. International Business Machines, "[Annual Report on Form 10-K for the year ended December 31, 1994](https://www.sec.gov/Archives/edgar/data/51143/0000950112-95-000774.txt){:target="_blank"}" (March 1995), for the return to profit. International Business Machines, "[Annual Report on Form 10-K for the year ended December 31, 2002](https://www.sec.gov/Archives/edgar/data/51143/0001047469-03-008194.txt){:target="_blank"}" (March 2003), for the revenue per segment and the sale of the disk drive business.

{% include ft-charts-script.html %}
