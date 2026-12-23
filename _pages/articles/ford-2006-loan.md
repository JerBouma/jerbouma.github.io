---
title: "How Ford Avoided a Bailout: It Borrowed Two Years Early"
date: 2028-10-17 15:00:00 +0200
last_modified_at: 2027-11-30
permalink: /articles/ford-2006-loan
excerpt: "Ford borrowed against its factories and its logo at the end of 2006, while banks were still lending easily, and that money was most of what it had left when the crisis put General Motors and Chrysler in bankruptcy."
description: "How Ford avoided a bailout: it raised $23.5 billion in December 2006, mostly against its factories and logo, and its car business used $21.2 billion in 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Ford was in trouble before anyone spoke of a financial crisis. Its new chief executive went to the banks with an offer they had never had from Ford."
cover:
  image: /assets/images/articles/ford-2006-loan/cover.jpg
  alt: "An aerial view of a huge factory complex in brown haze, with long cargo ships in a canal between heaps of ore, chimneys and large sheds, and orange smoke in front."
  credit: "Ford's River Rouge complex in Dearborn, Michigan, photo by Joe Clark, June 1973, US National Archives, public domain, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:RIVER_ROUGE_PLANT_OF_THE_FORD_MOTOR_COMPANY_COVERS_1200_ACRES_OF_LAND_IN_DEARBORN_-_NARA_-_549725.jpg"
  position: "50% 50%"
  creator: "Joe Clark"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 2006 Detroit was in trouble, well before anyone spoke of a financial crisis. Japanese carmakers were winning more American buyers every year, the large pickups and SUVs that earned the American carmakers most of their money were selling less, and Ford was heading for a very large loss. In September Bill Ford, the great-grandson of the founder, handed the job of chief executive to an outsider, Alan Mulally, who had run the part of Boeing that builds passenger planes.

Two and a half years later General Motors and Chrysler, the other two of Detroit's big three, were both bankrupt, with the American government as their lender. Ford was not. How did Ford come through on its own? This is the story of a loan that Ford took out at the right moment, and of what it cost the people who owned its shares.

## Ford Pledged Its Factories and Its Logo

Ford needed money for a plan that would make it smaller. It was closing factories and paying workers to leave, and its car business was spending far more cash than it brought in. Late in November, less than three months after Mulally arrived, Ford said it would borrow about $18 billion, for the restructuring and as protection against a recession or another unexpected event.[^announce]

It ended up with more than $23 billion, in the form of a loan, a bond that could be swapped for shares and a credit line it could draw on later. To get it, Ford did something it had never done before. It gave the banks a claim on most of its American factories and on its trademarks, among them the Blue Oval, the logo on every Ford. It also pledged its shares in Ford Credit, its financing arm, and in Volvo, the Swedish carmaker it owned at the time.[^pledge] "We weren't just pledging an asset, we were pledging our heritage," Bill Ford said about it later.[^billford]

With a credit rating as poor as Ford's, the company was in no position to choose its terms, but the timing was on its side. Lenders ask a company for a higher interest rate than they ask the government, and that extra, the credit spread, rises when they get nervous. At the end of 2006 they were hardly nervous at all:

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

**Two years later, lenders asked companies with a decent rating for more than three times as much extra.**

Ford's rating was far below theirs, so a loan like Ford's would have been very hard to get by the end of 2008. By then the debt of Ford's own car business traded at about a third of what Ford owed on it, a sign that many investors expected it to go the way of the other two. I wrote about what that extra yield has paid for over the years in [what credit spreads pay for](/articles/credit-spread-default-history).

## In 2008 the Cushion Was Almost Gone

Ford is really two companies in one. Ford Credit lends to the people who buy a Ford and to its dealers, while the car business designs, builds and sells the cars, and it was the car business where the cash went out. In 2008 the trouble came from several sides. Petrol prices rose to records in the summer, which hurt sales of the large cars Detroit relied on, and after Lehman Brothers collapsed in September, car loans became hard to get for buyers and dealers alike. A carmaker is paid when a car leaves the factory and pays its suppliers a month or more later, so when sales fall the old bills still come in, on top of the losses. The money Ford had put aside shrank fast:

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

**By the end of 2008 Ford had little more cash than the loan and the bond of 2006 had brought in.**

Its operations alone used close to $20 billion that year. Without the loan and the bond of 2006, by simple arithmetic, only about $1.5 billion would have been left. That assumes Ford would have done everything else the same, and without the money it would probably have cut harder and sold Volvo sooner. Still, I don't see how it could have filled a gap of that size in 2008 without the government. Early in 2009 Ford also drew on its credit line, and every bank paid its part except one, a subsidiary of Lehman Brothers, which had gone bankrupt itself.

In November and December 2008 the chief executives of the three companies went to Washington to ask Congress for help. Mulally asked for a credit line as a safety net, in case things got worse, which Ford never received and in the end never needed. He supported help for GM and Chrysler as well, because the three shared most of their suppliers. If the other two went down, their fall could have taken those suppliers, and then Ford, down with them.[^senate] GM ended up with about $51 billion from the Treasury.[^gm] Ford's help from the government was far smaller and less direct: the Federal Reserve held part of the short-term debt of Ford Credit, and in 2009 the Department of Energy agreed to lend Ford money to build more efficient cars.

## The First Profit Came From Its Own Debt

Ford lost about $30 billion over 2006, 2007 and 2008, and in 2009, a year in which its revenue fell again, it reported a profit. In the spring of 2009 its debt was cheap, because many investors expected Ford to end up in bankruptcy like the other two. So Ford bought back part of its loan and bonds for well under half of what it owed, and gave most holders of the convertible bond shares and a bit of cash instead. Paying off a debt for less than you owe counts as a gain in the accounts, and that year it made all the difference:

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

**Without the gains on its own debt, 2009 would have been another loss.**

The real recovery came a year later, when Ford earned more than $6 billion and its car business brought in more cash than it spent. The even larger profit of 2011 came mostly from a tax benefit, the losses of the bad years that Ford now expected to use against future tax. That year it also paid off the rest of the loan, and in May 2012, once a second rating agency had called its debt investment grade, Ford got its logo back.

In 2025 Ford made its largest loss since 2008, mostly by writing down what it had spent on electric cars, and most of that loss was not cash.[^loss]

## Shareholders Kept Their Shares, but a Smaller Part of Ford

When GM filed for bankruptcy in 2009, its management said that nothing would be left for its shareholders. Ford's shareholders kept their company, although they went through a lot. In the week the three chief executives were in Washington, a Ford share closed at little more than a dollar. From there it climbed quickly:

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

**By the end of 2010 a Ford share was worth almost twice as much as before the loan, while the S&P 500 was still lower.**

Much of that rise went to people who had only just come in. In the spring of 2009 Ford issued hundreds of millions of new shares, to the holders of the convertible bond and to raise cash at less than five dollars each. In 2010 there were nearly twice as many Ford shares as in 2006, so each share of 2006 held a far smaller part of the company.

Over a longer stretch the picture is worse. At the end of 2025, 19 years after the loan, the shares were about half as much again as before it, without dividends, and the S&P 500 was almost five times as high. Ford survived, but the shareholders of 2006 would have done far better with the index.

## Then and Now: United Pledged Its Miles

In the spring of 2020 the pandemic emptied the planes, and United Airlines had Ford's problem of 2008, with hardly any income and bills that kept coming. It also had something that lenders liked better than its planes, which was MileagePlus, its programme for frequent flyers. In July it borrowed $6.8 billion against it.[^united] United came out of the pandemic with far more debt than it went in with:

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

**United's debt almost doubled in two years.**

The difference with Ford is the timing. Ford borrowed before its crisis and United in the middle of one, when its shares had already lost more than half their value. United paid for that with an interest rate of 6.5% on the bonds, at a time when the American government borrowed for ten years at less than 1%, and it got government money first, to keep paying its staff. At the end of 2025 its debt was still about half as much again as before the pandemic.

I think Ford was partly lucky. It needed cash for its restructuring anyway, and that happened to be at a moment when lenders were easy to find. Two years later the same plan would probably have ended with the government. For a company with high fixed costs I would look at how many bad months its cash and its unused credit lines can cover, and at what it still has left to pledge.

[^announce]: [IndustryWeek on Ford's plan to borrow, November 2006](https://www.industryweek.com/software-amp-systems/ford-seeks-financing-restructuring){:target="_blank"}
[^pledge]: [Ford, annual report on Form 10-K for 2006, note 15](https://www.sec.gov/Archives/edgar/data/37996/000095012407001201/k12522e10vk.htm){:target="_blank"}
[^billford]: [Michigan Public on Ford getting its logo back, 22 May 2012](https://www.michiganpublic.org/auto/2012-05-22/ford-gets-investment-grade-credit-rating-blue-oval-back){:target="_blank"}
[^senate]: [US Senate, hearing on the automobile industry of 4 December 2008](https://www.govinfo.gov/content/pkg/CHRG-110shrg50420/html/CHRG-110shrg50420.htm){:target="_blank"}
[^gm]: [US Treasury, overview of the automotive programmes](https://home.treasury.gov/data/troubled-assets-relief-program/automotive-programs/overview){:target="_blank"}
[^loss]: [Just Auto on Ford's loss for 2025](https://www.just-auto.com/news/ford-slips-full-year-loss-2025/){:target="_blank"}
[^united]: [United Airlines, completion of the MileagePlus notes, 2 July 2020](https://united.mediaroom.com/2020-07-02-United-Announces-Completion-of-MileagePlus-Senior-Secured-Notes-Offering){:target="_blank"}

### Data and method

**Source:** the share prices, the index and the statements of Ford and United are from FinancialModelingPrep, and the bond yields are from Moody's and the Federal Reserve, via FRED. The cash, debt and cash flow of the car business and the terms of the loans are in Ford's annual reports for [2006](https://www.sec.gov/Archives/edgar/data/37996/000095012407001201/k12522e10vk.htm){:target="_blank"}, [2008](https://www.sec.gov/Archives/edgar/data/37996/000114036109005071/form10k.htm){:target="_blank"}, [2009](https://www.sec.gov/Archives/edgar/data/37996/000115752310001218/a6182308.htm){:target="_blank"} and [2012](https://www.sec.gov/Archives/edgar/data/37996/000003799613000014/f12312012-10k.htm){:target="_blank"}, and the announcement of November 2006 is described by [IndustryWeek](https://www.industryweek.com/software-amp-systems/ford-seeks-financing-restructuring){:target="_blank"}. Mulally's request is in the [hearing of the Senate](https://www.govinfo.gov/content/pkg/CHRG-110shrg50420/html/CHRG-110shrg50420.htm){:target="_blank"} of 4 December 2008, the one of 19 November was in the [House](https://www.govinfo.gov/content/pkg/CHRG-110hhrg46594/html/CHRG-110hhrg46594.htm){:target="_blank"}, and Bill Ford is quoted by [Michigan Public](https://www.michiganpublic.org/auto/2012-05-22/ford-gets-investment-grade-credit-rating-blue-oval-back){:target="_blank"}. The support for GM is from the [US Treasury](https://home.treasury.gov/data/troubled-assets-relief-program/automotive-programs/overview){:target="_blank"}, what its management said about the shares from [FINRA](https://www.finra.org/rules-guidance/notices/09-37){:target="_blank"}, and the loss of 2025 is explained by [Just Auto](https://www.just-auto.com/news/ford-slips-full-year-loss-2025/){:target="_blank"}. For United I used its announcements of the [MileagePlus bonds](https://united.mediaroom.com/2020-07-02-United-Announces-Completion-of-MileagePlus-Senior-Secured-Notes-Offering){:target="_blank"} and the [government support](https://united.mediaroom.com/2020-04-15-United-Airlines-Expects-to-Receive-5-0-Billion-Through-Payroll-Support-Program-Under-CARES-Act){:target="_blank"}, and its annual report for [2024](https://www.sec.gov/Archives/edgar/data/319687/000010051725000046/ual-20241231.htm){:target="_blank"}.

**How the series is built:** both companies have fiscal years that end on 31 December. The figures of the car business are those that Ford first reported for each year, typed over from its annual reports, because the statements of data providers add Ford Credit to them. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** prices are set to 100 on a start date and shown per week or per month. The cash of 2008 without the borrowing is $13.4 billion minus the bond of $4.95 billion and the loan of $7 billion. The rise in the value of the company is the rise in the share price (1.97) times the rise in the average number of shares (1.84).

**Limits:** nobody knows what Ford would have done without the money, and the calculation leaves out the interest it paid on it. Old GM and Chrysler have no share prices in the data, so the comparison with them is in the text only.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data. For the car business, which no data provider shows separately, the question returns the debt of the whole company.

**Further reading:** Ford, "[Form 10-K for 2006](https://www.sec.gov/Archives/edgar/data/37996/000095012407001201/k12522e10vk.htm){:target="_blank"}", for everything that was pledged (note 15). US Senate, "[Examining the State of the Domestic Automobile Industry, Part II](https://www.govinfo.gov/content/pkg/CHRG-110shrg50420/html/CHRG-110shrg50420.htm){:target="_blank"}", the hearing where the three chief executives explained how much money they had left.

{% include ft-charts-script.html %}
