---
title: "How Ford Avoided a Bailout: It Borrowed Two Years Early"
date: 2027-11-30 15:00:00 +0100
last_modified_at: 2027-11-30
permalink: /articles/ford-2006-loan
excerpt: "Ford raised $23.5 billion in December 2006, most of it with its factories and its logo as security. Two years later its car business had used $21.2 billion of cash in a single year, and the market where it had borrowed was all but closed."
description: "How Ford avoided a bailout: it raised $23.5 billion in December 2006, mostly against its factories and logo, and its car business used $21.2 billion in 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "General Motors and Chrysler went bankrupt in 2009 with the government as their lender. Ford had gone to the banks in 2006, when they were still happy to lend, and gave them its logo as security."
key_points:
  - "Ford raised $23.5 billion in December 2006, of which $18.5 billion was secured by its American factories, its stake in Ford Credit and its trademarks."
  - "Its car business went from $34.6 billion of cash at the end of 2007 to $13.4 billion a year later. Take off the $12 billion it had received in 2006 and, by simple arithmetic, about $1.5 billion is left."
  - "Ford had 84% more shares in 2010 than in 2006, which made each share worth a smaller part of the company. Its financing arm also had $7 billion of debt with the Federal Reserve at the end of 2008."
cover:
  image: /assets/images/articles/ford-2006-loan/cover.jpg
  alt: "An aerial view of a huge factory complex in brown haze, with long cargo ships in a canal between heaps of ore, chimneys and large sheds, and orange smoke in front."
  credit: "Ford's River Rouge complex in Dearborn, Michigan, photo by Joe Clark, June 1973, US National Archives, public domain, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:RIVER_ROUGE_PLANT_OF_THE_FORD_MOTOR_COMPANY_COVERS_1200_ACRES_OF_LAND_IN_DEARBORN_-_NARA_-_549725.jpg"
  position: "50% 50%"
  creator: "Joe Clark"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2008 Ford's car business went through $21.2 billion of cash, more than 60% of what it had at the start of that year. General Motors and Chrysler ran out of money at about the same time, and both had filed for bankruptcy by June 2009, which Ford never did.

So what did Ford have that the other two didn't? Mostly $23.5 billion that it had raised in December 2006, when the banks were still lending easily. Without the part it received right away, I get to about $1.5 billion of cash at the end of 2008 for a car business with $129 billion of revenue. I use Ford's annual reports and statements from 2004 to 2025, its share price and the yields on corporate bonds.

## Ford Pledged Its Factories and Its Logo

Ford needed the money anyway. Its car business used $5.6 billion of cash in 2006, and it was closing factories and paying people to leave. Alan Mulally had become chief executive in September, and on 27 November the company announced that it would borrow about $18 billion. It said the money was for the restructuring, and for protection against a recession or another unexpected event.

It ended up with more. There was a loan of $7 billion, a convertible bond of $4.95 billion, which the holders could exchange for shares, and a credit line of $11.5 billion that Ford could draw on later. The loan and the credit line were secured, for the first time in the history of the company according to a spokeswoman. The banks got a claim on most of the American factories, on the shares of Ford Credit and Volvo, and on trademarks such as the Blue Oval, the logo on every Ford. "We weren't just pledging an asset, we were pledging our heritage," Bill Ford said about it later.

Ford already had a very low credit rating, so it couldn't be picky about the terms. The moment was a good one though, as you can see in what the market asked for lending to companies in general:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2004-01-01", end_date="2010-12-31")

# Moody's Baa yield minus the 10-year Treasury yield, monthly averages
spreads = fixedincome.get_moodys_corporate_bond_yields(period="monthly", spread=True, rounding=8)
baa = spreads["Baa"]
```
{% endcapture %}
{% include ft-chart.html id="f06-spread" src="/assets/data/article-charts.json" label="The yield on Moody's Baa corporate bonds minus the 10-year US Treasury yield, monthly, 2004 to 2010" code=code_spread mcp="What was the spread of Moody's Baa corporate bonds over the 10-year US Treasury every month from January 2004 to December 2010?" %}

**In December 2006 companies rated Baa paid 1.7 percentage points more than the US government, and two years later 6.0 points.** Those are companies with a much better rating than Ford. The rest of that story is in [what credit spreads pay for](/articles/credit-spread-default-history), and for Ford it meant that a loan like this one would have been very hard to get by the end of 2008. The debt of its own car business was worth about a third of what Ford owed on it.

## By the End of 2008 the Money Was Needed

Ford is two companies in one. Ford Credit borrows to lend to people who buy a Ford, and its debt is far larger than that of the car business. The cash went out in the car business, so this is only that part:

{% capture code_cash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# Automotive sector, billions of dollars, from Ford's annual reports for 2006 to 2012
years = ["2005", "2006", "2007", "2008", "2009", "2010", "2011", "2012"]
cash = pd.Series([25.1, 33.9, 34.6, 13.4, 25.5, 20.5, 22.9, 24.3], index=years)
debt = pd.Series([17.9, 30.0, 26.9, 25.8, 34.4, 19.1, 13.1, 14.3], index=years)
cash_flow = pd.Series({"2004": 1.2, "2005": -1.3, "2006": -5.6, "2007": 0.4, "2008": -19.5, "2009": -0.3, "2010": 4.4, "2011": 5.6})

# cash at the end of 2008 without the convertible bond and the loan of December 2006
without_borrowing = cash["2008"] - 4.95 - 7.0

# the whole company, which includes the loans of Ford Credit
toolkit = Toolkit(["F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2012-12-31", enforce_source="FinancialModelingPrep")
balance = toolkit.get_balance_sheet_statement()
total_debt = balance.loc["Total Debt"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="f06-cash" src="/assets/data/article-charts.json" label="Cash and debt of Ford's car business at the end of each year from 2005 to 2012, and its operating cash flow per year from 2004 to 2011, in billions of dollars" code=code_cash mcp="What was the total debt of Ford, including Ford Credit, at the end of each year from 2005 to 2012?" %}

Car sales collapsed in 2008 and Ford's operations alone used $19.5 billion. A carmaker gets paid when a car leaves the factory, but pays its suppliers a month or more later. When sales fall, the old bills still have to be paid, and that comes on top of the losses.

**Ford had $13.4 billion left at the end of the year, not much more than the $12 billion it had received in December 2006.** The loan also required it to have at least $4 billion available at all times. On 3 February 2009 Ford drew $10.1 billion from the credit line as well. The only bank that didn't pay its part was a subsidiary of Lehman Brothers, which had gone bankrupt itself.

The $1.5 billion I get to without the borrowing is simple arithmetic, and it assumes Ford would have done everything else the same. Without that money it would probably have cut harder and sold Volvo sooner. Still, I don't see how it could have filled a gap like that in 2008 without the government.

Ford did get help from the government, only a lot less than GM, which received about $51 billion from the Treasury. Ford Credit had $7 billion of short-term debt with the Federal Reserve at the end of 2008, and in 2009 the Department of Energy agreed to lend Ford up to $5.9 billion for more efficient cars.

In December 2008 Mulally also asked Congress for a credit line of $9 billion, in case things got worse. Ford never got that line and in the end didn't need it. He supported help for his two competitors as well, because they shared 80% of their suppliers with Ford and their collapse could have taken Ford with it.

## The First Profit Came From Cheap Debt

Ford lost $30 billion from 2006 to 2008. Then it made a profit in 2009, while its revenue fell by another 21%. The second bar shows where that came from:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars per year, for the shareholders of Ford
income = toolkit.get_income_statement().T / 1e9
income.index = income.index.astype(str)
net_income = income["Net Income before Deductions"]
net_income["2004"], net_income["2005"] = 3.038, 1.440  # as restated in the annual report for 2006

# without the gains on paying off debt in 2009, from the annual report
without_gains = net_income.copy()
without_gains["2009"] -= 4.663

losses = net_income.loc["2006":"2008"].sum()
revenue = income["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="f06-profit" src="/assets/data/article-charts.json" label="Ford's net income per year in billions of dollars, with and without the gains on paying off debt in 2009, 2004 to 2012 and 2004 to 2025" code=code_profit mcp="What were the revenue and the net income before deductions of Ford in each year from 2006 to 2025?" %}

In the spring of 2009 Ford's debt was cheap, because many investors expected it to go bankrupt too. So Ford bought back $5.6 billion of its loan and bonds for $2.2 billion, and gave most holders of the convertible bond shares and a bit of cash.

Debt that you pay off for less than you owe is booked as a gain. **Without those gains of $4.7 billion the profit of $2.7 billion would have been a loss of about $1.9 billion.**

The real recovery came in 2010, with $6.6 billion of profit and a car business that brought in more cash than it spent. The $20.2 billion of 2011 looks even better, but $12.4 billion of it is a tax benefit. Ford paid off the rest of the loan that year, and on 22 May 2012 it had a good enough credit rating at a second agency to get its logo back.

In 2025 Ford had $187.3 billion of revenue and a net loss of $8.2 billion, its largest since 2008. The main reason was a write-down on electric cars, and most of that was not cash.

## Shareholders Kept Their Shares, but a Smaller Part of Ford

GM's management said in 2009 that nothing would be left for its shareholders. Ford's shareholders had a rough time, but they did get something back:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes, fetched in blocks of years
blocks = [("2006-01-01", "2010-12-31"), ("2011-01-01", "2017-12-31"), ("2018-01-01", "2025-12-31")]
parts = []
for start, end in blocks:
    toolkit = Toolkit(["F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts)
close.index = close.index.astype(str)
rebased = close.loc["2006-11-24":] / close.loc["2006-11-24"] * 100

# billions of shares, average per year
statements = Toolkit(["F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2012-12-31", enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T / 1e9
income.index = income.index.astype(str)
shares = income["Weighted Average Shares"]

# the rise in the value of the whole company is that of the price times that of the number of shares
price_rise = close.loc["2010-12-31", "F"] / close.loc["2006-11-24", "F"]
value_rise = price_rise * shares["2010"] / shares["2006"]
```
{% endcapture %}
{% include ft-chart.html id="f06-price" src="/assets/data/article-charts.json" label="Ford's share price and the S&P 500 with 24 November 2006 set to 100, to December 2010 and to December 2025, and the number of Ford shares per year from 2005 to 2012" code=code_price mcp="What were the closing prices of Ford and the S&P 500 (^GSPC) on 24 November 2006, 19 November 2008, 31 December 2010 and 31 December 2025?" %}

The shares fell 4% on the day of the announcement, from $8.52 to $8.16. On 19 November 2008, with the three chief executives in Washington to ask for help, they closed at $1.26. By the end of 2010 they were at $16.79, almost double the price from before the loan, and the S&P 500 was still 10% lower.

The company as a whole did better than its shares. In April and May 2009 it issued more than 800 million new shares, for the convertible bond and to raise cash, and the ones it sold went for $4.75 each. **The average number of shares was 84% higher in 2010 than in 2006.** Price and number of shares together made Ford worth about 3.6 times as much, so a large part of the recovery went to people who came in during the crisis.

It looks less good over a longer period. At the end of 2025 the shares closed at $13.12, which is 54% above the price from before the loan after 19 years, without dividends. The S&P 500 was almost five times as high. Ford survived, but the shareholders of 2006 would have done far better with the index.

## Then and Now: United Pledged Its Miles

In the summer of 2020 United Airlines had the same problem, with hardly any passengers and bills that kept coming. It also had something that banks liked better than planes, which was MileagePlus, its programme for frequent flyers. On 2 July 2020 it raised $6.8 billion against it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

# billions of dollars at the end of each year
balance = toolkit.get_balance_sheet_statement().T / 1e9
cash_and_debt = balance[["Cash and Short Term Investments", "Total Debt"]]

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)
rebased = close.loc["2019-12-31":] / close.loc["2019-12-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="f06-then-now" src="/assets/data/article-charts.json" label="United Airlines' cash and debt in billions of dollars at the end of each year from 2017 to 2025, and its share price and the S&P 500 with 31 December 2019 set to 100" code=code_then_now mcp="What were the cash and short-term investments and the total debt of United Airlines (UAL) at the end of each year from 2017 to 2025?" %}

The difference is the timing. Ford borrowed before the crisis and United in the middle of it, when its shares had already lost more than half their value. United paid for that with 6.5% on the bonds, while the US government borrowed for ten years at less than 1%. It also got government money first, as it expected about $5 billion in April 2020 to keep paying its staff.

**United's debt went from $20.5 billion at the end of 2019 to $39.4 billion two years later.** It paid off the last $1.8 billion of the MileagePlus loan in July 2024, three years early, and part of the bonds was still open at the end of that year.

At the end of 2025 United had $31.0 billion of debt, still half as much again as before the pandemic, and its shares were 27% above the price of 2019.

I think Ford was partly lucky. It was already losing money and needed cash for its restructuring, and that happened to be at a moment when lenders were easy to find. Two years later the same plan would probably have ended with the government. For a company with high fixed costs I would look at how many bad months its cash and its undrawn credit lines can cover, and at what it has left to pledge.

### Data and method

**Source:** the share prices, the index and the statements of Ford and United are from FinancialModelingPrep, and the bond yields are from Moody's and the Federal Reserve, via FRED. The cash, debt and cash flow of the car business and the terms of the loans are in Ford's annual reports for [2006](https://www.sec.gov/Archives/edgar/data/37996/000095012407001201/k12522e10vk.htm){:target="_blank"}, [2008](https://www.sec.gov/Archives/edgar/data/37996/000114036109005071/form10k.htm){:target="_blank"}, [2009](https://www.sec.gov/Archives/edgar/data/37996/000115752310001218/a6182308.htm){:target="_blank"} and [2012](https://www.sec.gov/Archives/edgar/data/37996/000003799613000014/f12312012-10k.htm){:target="_blank"}, and the announcement of November 2006 is described by [IndustryWeek](https://www.industryweek.com/software-amp-systems/ford-seeks-financing-restructuring){:target="_blank"}. Mulally's request is in the [hearing of the Senate](https://www.govinfo.gov/content/pkg/CHRG-110shrg50420/html/CHRG-110shrg50420.htm){:target="_blank"} of 4 December 2008, the one of 19 November was in the [House](https://www.govinfo.gov/content/pkg/CHRG-110hhrg46594/html/CHRG-110hhrg46594.htm){:target="_blank"}, and Bill Ford is quoted by [Michigan Public](https://www.michiganpublic.org/auto/2012-05-22/ford-gets-investment-grade-credit-rating-blue-oval-back){:target="_blank"}. The support for GM is from the [US Treasury](https://home.treasury.gov/data/troubled-assets-relief-program/automotive-programs/overview){:target="_blank"}, what its management said about the shares from [FINRA](https://www.finra.org/rules-guidance/notices/09-37){:target="_blank"}, and the loss of 2025 is explained by [Just Auto](https://www.just-auto.com/news/ford-slips-full-year-loss-2025/){:target="_blank"}. For United I used its announcements of the [MileagePlus bonds](https://united.mediaroom.com/2020-07-02-United-Announces-Completion-of-MileagePlus-Senior-Secured-Notes-Offering){:target="_blank"} and the [government support](https://united.mediaroom.com/2020-04-15-United-Airlines-Expects-to-Receive-5-0-Billion-Through-Payroll-Support-Program-Under-CARES-Act){:target="_blank"}, and its annual report for [2024](https://www.sec.gov/Archives/edgar/data/319687/000010051725000046/ual-20241231.htm){:target="_blank"}.

**How the series is built:** both companies have fiscal years that end on 31 December. The figures of the car business are those that Ford first reported for each year, typed over from its annual reports, because the statements of data providers add Ford Credit to them. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** prices are set to 100 on a start date and shown per week or per month. The cash of 2008 without the borrowing is $13.4 billion minus the bond of $4.95 billion and the loan of $7 billion. The value of the company is the rise in the share price (1.97) times the rise in the average number of shares (1.84).

**Limits:** nobody knows what Ford would have done without the money, and the calculation leaves out the interest it paid on it. Old GM and Chrysler have no share prices in the data, so the comparison with them is in the text only.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data. For the car business, which no data provider shows separately, the question returns the debt of the whole company.

**Further reading:** Ford, "[Form 10-K for 2006](https://www.sec.gov/Archives/edgar/data/37996/000095012407001201/k12522e10vk.htm){:target="_blank"}", for everything that was pledged (note 15). US Senate, "[Examining the State of the Domestic Automobile Industry, Part II](https://www.govinfo.gov/content/pkg/CHRG-110shrg50420/html/CHRG-110shrg50420.htm){:target="_blank"}", the hearing where the three chief executives explained how much money they had left.

{% include ft-charts-script.html %}
