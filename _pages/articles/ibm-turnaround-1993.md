---
title: "IBM's $8 Billion Loss in 1993 and Gerstner's Turnaround"
seo_title: "IBM's 1993 Loss and Gerstner's Turnaround in Numbers"
date: 2027-02-23 15:00:00 +0100
last_modified_at: 2027-01-12
permalink: /articles/ibm-turnaround-1993
excerpt: "IBM had never laid off staff and had ruled computing for decades. Then its mainframes became too expensive, and a man from a biscuit and cigarette company was asked to save it."
description: "IBM's 1993 loss in numbers: $8.1 billion on revenue only 9.1% lower, $24.3 billion of restructuring charges, Gerstner's cost cuts and the move from mainframes to services."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "IBM was long known as a safe employer and a safe investment. In the spring of 1993 it was an open question whether it would stay in one piece."
cover:
  image: /assets/images/articles/ibm-turnaround-1993/cover.jpg
  alt: "Black-and-white photo of a mainframe computer room in 1969: an operator types at a console in the foreground, with rows of tape drives and two men standing behind him."
  credit: "An IBM System/360 mainframe at the US Department of Agriculture, 29 October 1969, Warren K. Leffler, public domain (Library of Congress via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Dept_of_Agriculture_Computer_Room.jpg"
  position: "50% 50%"
  creator: "Warren K. Leffler"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On a Tuesday at the end of March 1993, managers at the IBM plants in the Hudson Valley, north of New York, started to call in their people. Thousands of them received a short letter that said they were 'surplus', handed in their badge and were walked out of the building.[^letter] Local officials had asked the gun shops to close for the day. International Business Machines (IBM) had been proud of never laying off a single employee, and in towns such as Poughkeepsie whole families had built their lives around that.

Later that week a new chief executive started, who had never worked in the computer industry. The company he took over was on its way to a loss of more than $8 billion, and the plan on the table was to break it up. How did a company that had been a model for American business get there, and what did it take to get out?

## Customers Found a Cheaper Computer

For decades a large organisation that wanted a computer went to IBM. Banks, insurers, airlines and governments ran on its mainframes, the large central machines that filled a room, and they paid IBM for the software and the maintenance as well. In the 1980s that started to change. Some of that work could now be done on personal computers and on smaller machines from other makers, with chips from Intel and software from Microsoft ([how Microsoft has changed since its listing](/articles/microsoft-financial-history-finance-toolkit)). IBM sold personal computers too, but it earned far less on them. The squeeze showed in IBM's revenue and profit:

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

**IBM kept nine tenths of its sales and lost all of its profit.**

Customers did not walk away all at once. They could compare prices, though, and IBM had to lower the prices of its most profitable machines while its factories, laboratories and offices cost as much as before. A company in that position does not need to lose many sales to get into trouble. In 1993 it sold far more personal computers than the year before, which held up revenue but did little for profit.

## A Job for Life Came to an End

John Akers, the chief executive since 1985, saw the problem. He had joined IBM after serving as a navy pilot and had been promoted 16 times in 23 years. He wanted to split the company into more than a dozen independent businesses that could move faster. What he resisted was laying people off, so for years he offered older employees money to retire early. That reduced the number of employees, but slowly, and every round had to be paid for first. The cost showed in what shareholders owned, in the debt and in the dividend:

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

**Cutting costs was so expensive that it used up more than half of what shareholders owned.**

These bills are called restructuring charges: the expected cost of redundancies, closed factories and written-off equipment, booked in the year of the decision. IBM booked one three years in a row, and each time it turned out that the one before had not been enough. Early in 1993 Akers announced that he would leave, and the dividend was cut twice within the year.

The layoffs in the Hudson Valley came in his last days as chief executive. "There was a feeling it wasn't supposed to happen to this community," a local estate agent said that summer.[^estate] House prices were falling, the school districts worried about their tax income and the United Way, a charity that had received more than half of its donations in the county through IBM, let some of its own staff go. By the end of 1994 the whole company had more than a third fewer employees than three years earlier.

## An Outsider Kept the Company Whole

Louis Gerstner came from RJR Nabisco, a maker of biscuits and cigarettes, and he turned the job down at first.[^gerstner] He did know IBM as a customer. When he worked at American Express, one of its divisions had bought computers from a competitor, and IBM had threatened to stop supporting the IBM machines that division still used.

Experts quoted in the press said he would have to carry out the break-up.[^breakup] He stopped it. His idea was that customers were better off with one company that could look after all of their systems than with a dozen that each sold a part. "Some of the media thought that I really lost my mind, but [thinking] as a customer, it was an easy decision," he said years later.[^crimson] He also lowered the price of the mainframe, the product IBM depended on, and cut costs once more, with a last charge and further job losses. The cuts showed in how much of each dollar of revenue IBM kept as profit before tax, and in what it spent:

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

**Between 1992 and 1994 IBM cut its running costs by about a fifth, and it made a profit again.**

The lower mainframe prices did not sink the company, because new technology had also made the mainframes cheaper to build. The old margins never returned, since the prices that had paid for them were gone. Growth came from somewhere else: IBM installed, connected and ran computer systems for other companies, whoever had made them. These services went from about a quarter of revenue in 1993 to almost half in 2002.[^services] Services earn less on each dollar than a mainframe did in its best days, but they bring in money for years and need people more than factories. By then IBM was hiring again.

The growth did not last. Revenue reached its highest level in 2011 and then fell for years. In 2021 IBM split off Kyndryl, which manages computer systems for other companies and had been part of the services that carried the recovery. Without it, revenue was about $68 billion in 2025, close to what IBM had sold in 1990, before any of this started, and that is before counting 35 years of inflation.

## The Profits Went Back to Shareholders

By the middle of the 1990s IBM had a new question, which was what to do with the money. It could have rebuilt the reserves it had lost. Instead it started to buy back its own shares, and kept doing so year after year. Much of it went back to shareholders, as dividends and through buybacks that left fewer shares:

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

**In six good years IBM paid out slightly more than it earned.**

With fewer shares, the same profit counts for more per share, so the recovery looked even stronger to shareholders than it was for the company as a whole. The downside is that the equity lost in the bad years did not come back and that debt went up. The accounts can't tell whether this was the best use of the money. They do show how different the company had become: it no longer needed to put as much into factories, and at the end of 2002 it sold its disk drive business to Hitachi.

## Investors Gave Up Just Before the Turn

In the summer of 1987, two months before the stock market crash of Black Monday, IBM shares had been at a record. In the years after the crash the market recovered and IBM did not. Set against the S&P 500, the index of large American companies, the shares fell far behind before Gerstner arrived and shot ahead up to the end of 2002, the year in which he handed over to Sam Palmisano:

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

**When IBM shares reached their low, the new management had already been at work for more than four months.**

By then the shares had lost more than three quarters of their value. The second dividend cut and the last large charge had just been announced, and to anyone reading the news that August it looked like more of the same. With hindsight it was the moment the bill was finally complete. From the day before Gerstner started to the end of 2002 the share price rose to about six times its starting level, and part of that was the technology boom of the late 1990s, which lifted almost every company in the sector.

Not everyone was made whole. Someone who had bought at the top in 1987 needed almost ten years to see the same price again, dividends aside, and had watched the rest of the market go up in the meantime.

## Then and Now: Hitachi Was a 'Sinking Battleship'

Hitachi, the Japanese company that bought those disk drives, went through something similar some years later. It made everything from refrigerators and televisions to nuclear power stations, and its employees used to think of it as an unsinkable battleship. Then the financial crisis of 2008 hit its customers, and the company reported the largest loss a Japanese manufacturer had ever made.[^hitachi] Its revenue and profit per fiscal year:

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

**Ten years later Hitachi earned about six times as much from its operations, on slightly lower revenue.**

The job went to Takashi Kawamura, who was 69 and the chairman of a subsidiary. He was no outsider like Gerstner, but he had been away from head office and was older than most of the managers he had to overrule. In his view the profitable divisions had been hiding the bad ones for years, and nobody had wanted to say so. Hitachi stopped making plasma screens, agreed to sell the disk drives it had bought from IBM and put its money into infrastructure, such as power and railways, and the computer systems that run it.

In both companies the sales figures gave little warning. I would look at the margin on the product that earns the money and at the costs that stay when its price falls. Together they can tell you that a company is in trouble, and later that the repair has been paid for. Whether customers want what it sells afterwards is something the accounts only show in hindsight. At IBM it came down to keeping the company together, which part of the press had called a mistake.

[^letter]: [The American Prospect, "System Crash", January 1994](https://prospect.org/1994/01/01/system-crash/){:target="_blank"}
[^estate]: [Christian Science Monitor on the Hudson Valley layoffs, 22 July 1993](https://www.csmonitor.com/1993/0722/22081.html){:target="_blank"}
[^gerstner]: [The Register, obituary of Louis Gerstner, 29 December 2025](https://www.theregister.com/on-prem/2025/12/29/former-ibm-ceo-lou-gerstner-passes-aged-83/2847525){:target="_blank"}
[^breakup]: [Christian Science Monitor on IBM's choice of a chief executive, 29 March 1993](https://www.csmonitor.com/1993/0329/29091.html){:target="_blank"}
[^crimson]: [The Harvard Crimson, Gerstner on the rescue of IBM, 21 November 2002](https://www.thecrimson.com/article/2002/11/21/former-ibm-chief-shares-rescue-recipe/){:target="_blank"}
[^services]: [IBM, annual report on Form 10-K for 2002](https://www.sec.gov/Archives/edgar/data/51143/0001047469-03-008194.txt){:target="_blank"}
[^hitachi]: [IndustryWeek, "Hitachi Posts Biggest Loss for Japanese Manufacturer"](https://www.industryweek.com/leadership/companies-executives/article/21944404/hitachi-posts-biggest-loss-for-japanese-manufacturer){:target="_blank"}

### Data and method

**Source:** the annual income statements, balance sheets and cash flow statements of IBM for 1985 to 2002, with its income statements up to 2025, and of Hitachi for the fiscal years to March 2006 to March 2019, and the daily closing prices of IBM and the S&P 500 from 1986 to 2002, all from FinancialModelingPrep. The restructuring charges, the reported net losses, the number of employees, the revenue and gross margin per category, the dividend per share and the dated events come from IBM's annual reports on Form 10-K, listed under Further reading. Gerstner's term as chief executive, April 1993 to March 2002, is from IBM's own [history page on Louis Gerstner](https://www.ibm.com/history/louis-gerstner){:target="_blank"}, and the date of the split from Kyndryl from its [Form 10-Q for the third quarter of 2021](https://www.sec.gov/Archives/edgar/data/51143/000155837021014734/ibm-20210930x10q.htm){:target="_blank"}. The steps Hitachi took come from its annual reports on Form 20-F for the years to [March 2009](https://www.sec.gov/Archives/edgar/data/47710/0001193125-09-155317.txt){:target="_blank"} and [March 2011](https://www.sec.gov/Archives/edgar/data/47710/0001193125-11-172867.txt){:target="_blank"}. The other events come from the pages linked in the text.

**How the series is built:** IBM's fiscal year is the calendar year, and Hitachi's ends on 31 March. The statements are as reported at the time, except that 2001 leaves out the disk drive business that was sold in 2002, 2012 and 2013 are as restated in the 2014 report, and 2019 and 2020 leave out Kyndryl. The share prices are adjusted for the share splits of 1997 and 1999 and not for dividends.

**What I did to it:** the pre-tax margin is income before tax divided by revenue. Running costs are selling, general and administrative expenses plus research and development. Debt is short-term plus long-term debt, because the total in the data for 1993 includes other payables. Buybacks are the shares bought back less the shares issued. For 1994 and 1996 the revenue in the data is 2.2% and 3.3% below IBM's annual reports, so I replaced those two values with the reported $64,052 million and $75,947 million. The share price lines are set to 100 on 20 August 1987 and on 31 March 1993, and the second one is drawn from every fifth trading day. Hitachi's figures are converted to billions of yen, and its fiscal years are named after the year in which they end.

**Limits:** the revenue of 2018 and that of 2019 can't be compared, because the second is without Kyndryl. IBM reported $77,147 million for 2019 before the split and $57,714 million after it. The net income in the data differs from the reported net loss in two years. For 1991 it leaves out an accounting charge for retiree health benefits, and for 1993 it is after preferred dividends, so the chart shows a loss of $8,148 million where IBM reported $8,101 million. The data splits running costs from restructuring charges only from 1992, so the cost comparison starts there. The services of 1993 and the Global Services segment of 2002 are not defined in exactly the same way. Share prices without dividends understate the return on IBM before 1993, when its dividend was high.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Business Machines, "[Annual Report on Form 10-K for the year ended December 31, 1993](https://www.sec.gov/Archives/edgar/data/51143/0000950112-94-000794.txt){:target="_blank"}" (March 1994), with the loss, the three restructuring charges, the fall in hardware margins and the number of employees. International Business Machines, "[Annual Report on Form 10-K for the year ended December 31, 1994](https://www.sec.gov/Archives/edgar/data/51143/0000950112-95-000774.txt){:target="_blank"}" (March 1995), for the return to profit. International Business Machines, "[Annual Report on Form 10-K for the year ended December 31, 2002](https://www.sec.gov/Archives/edgar/data/51143/0001047469-03-008194.txt){:target="_blank"}" (March 2003), for the revenue per segment and the sale of the disk drive business.

{% include ft-charts-script.html %}
