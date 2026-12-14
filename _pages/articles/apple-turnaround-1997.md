---
title: "Apple's 1997 Turnaround: Profit Came Back Before Sales Did"
seo_title: "Apple's 1997 Turnaround in Numbers: Losses, Cash and Shares"
date: 2026-12-29 15:00:00 +0100
last_modified_at: 2026-12-29
permalink: /articles/apple-turnaround-1997
excerpt: "In the summer of 1997 Apple was running out of time, and one rival said he would shut it down. Steve Jobs made it profitable within a year, but the growth took far longer to come back."
description: "Apple's 1997 turnaround in numbers: a $1,045 million loss, Microsoft's $150 million, a profit of $309 million in 1998 on lower sales, and no growth until the iPod."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 1997 many people in the computer industry had given up on Apple. The rescue is remembered for a cheque from Microsoft and a colourful computer, and much of it happened in places nobody was looking at."
cover:
  image: /assets/images/articles/apple-turnaround-1997/cover.jpg
  alt: "Side view of an iMac G3 computer from 1998 with a translucent blue-green and white plastic case, photographed against a white background."
  credit: "The original iMac G3 in Bondi Blue, introduced in August 1998, Stephen Hackett, CC BY-SA 4.0 (Wikimedia Commons, background extended)"
  link: "https://commons.wikimedia.org/wiki/File:Imac_G3_Bondi_Blue_side.jpg"
  position: "50% 50%"
  creator: "Stephen Hackett"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In October 1997 Michael Dell, whose company sold more and more computers every year, was asked on a stage what he would do with Apple. "[I'd shut it down and give the money back to the shareholders](https://www.cnet.com/tech/tech-industry/dell-apple-should-close-shop/){:target="_blank"}", he said. It was a harsh thing to say about a competitor, and he was far from alone in doubting the company. Apple had just lost more than $1 billion in a year, its chief executive had left in the summer, and Steve Jobs, who had helped to found the company, was filling in until somebody else could be found.

Nobody else was found, and Apple did not shut down. What did Jobs and the people around him do in those first months, and why did it take so many more years before Apple was a growing company again?

## A World That Ran on Windows

Apple did something few other computer makers did: it built the machine and wrote the operating system that ran on it. In the early 1990s people paid extra for that, and the company grew. However, most computers ran on Microsoft's Windows, and those were made by dozens of companies that competed on price. As Windows improved, the [difference with a Macintosh became smaller](https://www.sec.gov/Archives/edgar/data/320193/0001047469-97-006960.txt){:target="_blank"}, and Apple had to lower its own prices to keep up. Revenue and net income per fiscal year, which at Apple ends in September, and in the third tab revenue up to fiscal 2026:

{% capture code_sales %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2026-12-31")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Net Income"], "1990":"2026"]

# the first two tabs: the years around the turnaround
turnaround = income.loc[:, "1990":"2007"]

change_1995_to_1998 = income.loc["Revenue", "1998"] / income.loc["Revenue", "1995"] - 1
losses_1996_and_1997 = income.loc["Net Income", "1996":"1997"].sum()
multiple_of_1995 = income.loc["Revenue", "2026"] / income.loc["Revenue", "1995"]

# what the losses took from the equity of the end of 1995
balance = toolkit.get_balance_sheet_statement()
equity = balance.loc["Total Shareholder Equity", "1995":"1997"]
```
{% endcapture %}
{% include ft-chart.html id="aap-sales" src="/assets/data/article-charts.json" label="Revenue and net income of Apple per fiscal year, 1990 to 2007, and revenue from 1990 to 2026" code=code_sales mcp="What were the revenue and net income of Apple (AAPL) in each fiscal year from 1990 to 2026, and how much did revenue fall between 1995 and 1998?" %}

**In three years Apple lost almost half of its sales.**

A shrinking computer maker has a problem that feeds on itself. [Fewer customers meant fewer companies writing programs for the Macintosh](https://csmonitor.com/1997/0808/080897.econ.econ.1.html){:target="_blank"}, and fewer programs gave the next customer a reason to buy something else. By the summer of 1997 about nine in ten personal computers ran on Windows.

Apple's own attempt at a modern operating system, Copland, had failed as well. Gilbert Amelio, the chief executive since early 1996, [gave up on it and bought NeXT instead](https://tidbits.com/1997/07/14/amelio-hancock-resign-from-apple/){:target="_blank"}, a small software company run by Steve Jobs. That brought Jobs back into the building as an adviser. In July 1997 Amelio resigned, and within weeks Jobs was on the board and in practice in charge.

## Boos for Bill Gates

In early August Apple's most loyal customers packed a hall in Boston to hear what he was going to do. Jobs told them that Apple had found a partner, and it was the company many of them saw as the enemy. Then the face of Bill Gates, the head of Microsoft, appeared on a giant screen above the stage, and [the hisses and boos drowned out his first sentences](https://csmonitor.com/1997/0808/080897.econ.econ.1.html){:target="_blank"}. Jobs later called it his "[worst and stupidest staging mistake](https://fortune.com/2011/10/24/steve-jobs-my-worst-and-stupidest-staging-event/){:target="_blank"}", because it made Apple look small.

Microsoft [bought $150 million of Apple shares without voting rights](https://www.sec.gov/Archives/edgar/data/320193/0001047469-97-006960.txt){:target="_blank"}, and it promised to keep making its Office programs for the Macintosh for five years. Apple would ship its computers with Microsoft's internet browser, and the two companies put their long fight over patents aside. The money became the famous part of the story. Cash and debt at the end of each fiscal year:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2007-12-31")

balance = toolkit.get_balance_sheet_statement()
balance = balance.loc[["Cash and Short Term Investments", "Total Debt", "Total Shareholder Equity"], "1990":"2007"]

microsoft_share_of_cash = 150_000_000 / balance.loc["Cash and Short Term Investments", "1997"]

# cash in months of that year's revenue
income = toolkit.get_income_statement().loc[:, "1990":"2007"]
months_of_revenue = balance.loc["Cash and Short Term Investments"] / income.loc["Revenue"] * 12

# cash from operations in the year after the agreement
cash_flow = toolkit.get_cash_flow_statement()
cash_from_operations_1998 = cash_flow.loc["Cash Flow from Operations", "1998"]
```
{% endcapture %}
{% include ft-chart.html id="aap-cash" src="/assets/data/article-charts.json" label="Cash and short-term investments and total debt of Apple Computer at the end of each fiscal year, 1990 to 2007" code=code_cash mcp="What were the cash and short-term investments and the total debt of Apple (AAPL) at the end of each fiscal year from 1990 to 2007?" %}

**The cheque was worth about a tenth of the cash Apple already had.**

So it was welcome, but it can't have saved the company by itself. The promise about Office was worth more, I think. A school or a business that is about to buy computers wants to know that the programs everybody uses will run on them a few years later, and Microsoft had just told them so. An analyst at Goldman Sachs [saw it in a similar way that week](https://csmonitor.com/1997/0808/080897.econ.econ.1.html){:target="_blank"}, calling it a comfort to people thinking of buying a Macintosh. The accounts can't confirm it, since they only show the money.

## Fewer Products and Empty Warehouses

With the customers somewhat reassured, Jobs turned to the company itself. "[Apple is executing wonderfully on many of the wrong things](https://tidbits.com/1997/08/11/boston-macworld-less-flash-less-trash-more-questions/){:target="_blank"}", he had said in Boston, and over the next year most of those things were stopped. [Out of 19 products, 15 disappeared](https://www.industryweek.com/leadership/companies-executives/article/21960994/whats-really-driving-apples-recovery){:target="_blank"}, among them the printers and the Newton, a handheld computer that sold slowly. Apple also ended the licences that let other companies [make and sell computers with its operating system](https://www.sec.gov/Archives/edgar/data/320193/0001047469-97-006960.txt){:target="_blank"}, since the programme cost it more than it brought in.

For the people who worked there it was a hard year. Plants were closed and thousands of them lost their jobs, on top of cuts that had started under Amelio.

Other than that, there was a problem few customers ever saw. Apple was bad at guessing how many computers it would sell, so it either had too few of a popular model or warehouses full of one nobody wanted. In 1998 Jobs hired Tim Cook from Compaq, the largest maker of personal computers, to run the factories and the supply of parts. "[The product gets stale as fast as milk](https://www.industryweek.com/leadership/companies-executives/article/21960994/whats-really-driving-apples-recovery){:target="_blank"}", Cook said of computers, because the parts get cheaper every week and the next model is always on its way. He handed much of the manufacturing to outside companies and had suppliers hold standard parts until Apple needed them. Margins, and the inventory at the end of each year:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2007-12-31")

income = toolkit.get_income_statement().loc[:, "1990":"2007"]
balance = toolkit.get_balance_sheet_statement().loc[:, "1990":"2007"]

gross_margin = income.loc["Gross Profit"] / income.loc["Revenue"]
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]

# research, selling, administration and restructuring charges
costs_below_gross_profit = income.loc["Gross Profit"] - income.loc["Operating Income"]

# inventory at the end of the year in days of that year's cost of sales
days_of_inventory = balance.loc["Inventory"] / income.loc["Cost of Goods Sold"] * 365
```
{% endcapture %}
{% include ft-chart.html id="aap-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Apple Computer and its inventory in days of cost of sales, fiscal years 1990 to 2007" code=code_margins mcp="What were the gross margin and the operating margin of Apple (AAPL) in each fiscal year from 1990 to 2007, and what were its inventory and cost of goods sold in those years?" %}

**By the autumn of 1998 Apple held six days of inventory, where three years earlier it had held more than two months.**

Every computer that didn't sit in a warehouse was money back in the bank, and one less to write off later. Next to that, the costs of research, sales and offices fell sharply. Part of that fall was on paper, because the purchase of NeXT had been charged to the year before. Even so, Apple was profitable again within a year of Dell's advice, on lower sales than in the year of the loss.

The iMac, a rounded computer in see-through blue-green plastic, is often given the credit. It reached the shops in August 1998, when that financial year had only weeks left to run, so most of the repair was done before anyone could buy one. After that it sold faster than Apple could make it, [800,000 of them in the first four and a half months](https://www.industryweek.com/leadership/companies-executives/article/21960994/whats-really-driving-apples-recovery){:target="_blank"}.

## The Long Wait for Something New

Sales picked up with the iMac, and these were also the years in which investors would pay almost any price for [a company that had something to do with the internet](/articles/dot-com-bubble-2000). Apple's shares rose along with the rest. The share price against the S&P 500, the index of the large American companies:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2007-12-31", benchmark_ticker="^GSPC")

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)
prices = prices.loc["1995-01-03":"2007-12-31"].dropna()

# both set to 100 on the last close before the agreement with Microsoft
rebased = prices.loc["1997-08-05":] / prices.loc["1997-08-05"] * 100

daily_change = prices["AAPL"].pct_change().dropna()
largest_rises = daily_change.sort_values().tail(3)
largest_falls = daily_change.sort_values().head(3)

lowest_close = prices["AAPL"].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="aap-shares" src="/assets/data/article-charts.json" label="Share price of Apple and the S&P 500, daily closing prices with 5 August 1997 set to 100, to the end of 2003 and to the end of 2007" code=code_shares mcp="What were the daily closing prices of Apple (AAPL) and the S&P 500 from 5 August 1997 to 31 December 2007 when 5 August 1997 is set to 100, and on which days did Apple rise and fall most?" %}

**In September 2000 the shares lost half of their value in a single day.**

The evening before, Apple had warned that [sales in September had been disappointing, above all to schools](https://www.apple.com/newsroom/2000/09/28Apple-to-Report-Lower-than-Expected-Fourth-Quarter-Earnings/){:target="_blank"}, one of the markets it depended on. The year that followed ended in a loss again. Apple had become a healthy company, but it was a small one in a market that belonged to others, and no further round of cuts was going to change that.

However, it had put money aside since 1998, which paid for a few years of building with hardly any profit. In May 2001 it [opened its first two shops](https://www.apple.com/newsroom/2001/05/15Apple-to-Open-25-Retail-Stores-in-2001/){:target="_blank"}, where people could try a computer before they bought it. In October of that year Jobs showed a small group of journalists [a music player called the iPod](https://www.macworld.com/article/1053499/ipodtimeline.html){:target="_blank"}.

It was no instant success. The first iPod was expensive and [worked only with a Macintosh](https://fortune.com/2007/04/10/the-myth-of-the-instant-ipod-revolution/){:target="_blank"}, which left out nearly everyone, and some people at Apple saw it mainly as a way to sell more computers. That changed step by step. A version for Windows came in 2002, and in the next year [a shop that sold songs for 99 cents each](https://www.apple.com/newsroom/2003/04/28Apple-Launches-the-iTunes-Music-Store/){:target="_blank"} opened, first for Apple's own customers and then for Windows users as well. The company that had nearly gone under against Windows now grew by selling to the people who used it.

Only in 2005, eight years after Jobs came back, did Apple sell more than it had in its best year before the crisis. By 2007 the iPod brought in [about a third of all revenue](https://www.sec.gov/Archives/edgar/data/320193/000104746907009340/0001047469-07-009340.txt){:target="_blank"}, and in January of that year Jobs [presented the iPhone](https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/){:target="_blank"}. In the fiscal year that ended in September 2026 Apple's revenue was about $479 billion, 43 times what it had been in 1995.

## Then and Now: Nintendo Could Afford to Wait

A Japanese company went through a similar dry spell with far less drama. Around 2008 Nintendo could hardly have done better, with the Wii, a console that went on to sell more than 100 million times. Its successor, the Wii U, came out in 2012 without [the big new games people were waiting for](https://www.nbcnews.com/tech/video-games/dismal-wii-u-sales-prompt-pay-cuts-nintendo-execs-n18881){:target="_blank"}, and Nintendo sold [fewer than one for every seven Wiis](https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html){:target="_blank"}. Revenue, operating income and cash per fiscal year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7974.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2019-12-31", convert_currency=False)

income = toolkit.get_income_statement()
balance = toolkit.get_balance_sheet_statement()

# the columns carry the calendar year in which the fiscal year starts: 2008 is the year to 31 March 2009
revenue = income.loc["Revenue"] / 1e9
operating_income = income.loc["Operating Income"] / 1e9
cash = balance.loc["Cash and Short Term Investments"] / 1e9

fall_to_the_low = revenue["2016"] / revenue["2008"] - 1
losses_in_three_years = operating_income["2011":"2013"].sum()
cash_in_months_of_revenue = cash / revenue * 12
```
{% endcapture %}
{% include ft-chart.html id="aap-then-now" src="/assets/data/article-charts.json" label="Revenue, operating income and cash and short-term investments of Nintendo per fiscal year to 31 March, 2006 to 2019, in billions of yen" code=code_then_now mcp="What were the revenue, the operating income and the cash and short-term investments of Nintendo (7974.T) in yen in each fiscal year from the year to March 2006 to the year to March 2019?" %}

**Nintendo lost almost three quarters of its revenue, a deeper fall than Apple's, and it could still wait for its next console.**

The reason is in the third tab. At its lowest point Nintendo had almost two years of revenue in the bank, where Apple in 1997 had about two and a half months and large debts next to it. When the losses came, its president Satoru Iwata [halved his own pay for five months](https://www.ibtimes.co.uk/nintendo-boss-cuts-salary-save-jobs-lower-paid-workers-1434268){:target="_blank"} to spare the jobs of the people below him, and Nintendo kept working on what came next. That was the Switch, which went on sale in March 2017 and more than doubled Nintendo's sales within a year.

In both cases it was a new product that brought the growth back, and the cash decided how much had to be given up before it arrived. So when a company's sales are falling, I would look first at how long it can keep paying its bills, and then at whether its warehouses are filling up. Those two say a lot about whether it will survive. They say nothing about whether the next product will be an iPod or a Wii U.

### Data and method

**Source:** the annual income statements, balance sheets and cash flow statements of Apple for the fiscal years 1990 to 2007, with its income statements up to fiscal 2026, and of Nintendo for the fiscal years to March 2006 to March 2019, and the daily closing prices of Apple and the S&P 500 from 1995 to 2007, all from FinancialModelingPrep. The terms of the agreement with Microsoft and the sales of the iPod ($8,305 million in fiscal 2007) come from Apple's annual reports on Form 10-K, listed under Further reading, and the other events from the sources linked in the text. The number of consoles sold (101.63 million of the Wii and 13.56 million of the Wii U) comes from Nintendo's [dedicated video game sales units](https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html){:target="_blank"}.

**How the series is built:** Apple's fiscal year ends on the last Saturday of September, and Nintendo's on 31 March. The statements are as reported at the time. The share prices are adjusted for the later share splits and not for dividends. Apple paid none between 1996 and 2007.

**What I did to it:** margins are gross profit and operating income divided by revenue. The costs of research, sales, offices and restructuring are gross profit less operating income: $2,438 million in fiscal 1997 and $1,218 million in fiscal 1998. Days of inventory is the inventory at the end of the fiscal year divided by that year's cost of sales, times 365. Cash in months of revenue is cash and short-term investments divided by the revenue of that year, times 12. Both share price lines are set to 100 on 5 August 1997. Nintendo's figures are converted to billions of yen, and its fiscal years are named after the year in which they end.

**Limits:** annual statements show the result of the cuts and not which cut did what. The costs of research, sales, offices and restructuring in 1997 include a write-off of $375 million for the purchase of NeXT, so the fall between 1997 and 1998 overstates the fall in running costs. Inventory at the end of a year is one day's count and can differ from the average of the year. The reason I give for the importance of the Office commitment is a reading and cannot be tested with these numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Apple Computer, "[Annual Report on Form 10-K for the fiscal year ended September 26, 1997](https://www.sec.gov/Archives/edgar/data/320193/0001047469-97-006960.txt){:target="_blank"}" (December 1997), with the loss, the agreement with Microsoft, the purchase of NeXT and the change of chief executive. Apple Computer, "[Annual Report on Form 10-K for the fiscal year ended September 25, 1998](https://www.sec.gov/Archives/edgar/data/320193/0001047469-98-044981.txt){:target="_blank"}" (December 1998), for the return to profit, the inventory and the iMac. Apple Inc., "[Annual Report on Form 10-K for the fiscal year ended September 29, 2007](https://www.sec.gov/Archives/edgar/data/320193/000104746907009340/0001047469-07-009340.txt){:target="_blank"}" (November 2007), for the sales of the iPod.

{% include ft-charts-script.html %}
