---
title: "Northern Rock: The Bank Run That Began in the Money Market"
seo_title: "Northern Rock Bank Run Explained: Funding Before Deposits"
date: 2028-05-09 15:00:00 +0200
last_modified_at: 2028-05-09
permalink: /articles/northern-rock-bank-run-2007
excerpt: "In September 2007 banks in London paid 0.90 percentage points over Bank Rate to borrow for three months, against 0.25 points before. Northern Rock got over 75% of its funding from markets, and savers only queued after the Bank of England had stepped in."
description: "The Northern Rock bank run explained: in September 2007 the interbank rate stood 0.90 points over Bank Rate and over 75% of the bank's funding came from markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The queues outside the branches in September 2007 were the last part of the run. The lenders who mattered most had started to leave weeks earlier, without standing in line."
key_points:
  - "Banks in London paid 6.65% to borrow for three months in September 2007, 0.90 percentage points above Bank Rate, against an average gap of 0.25 points from January 2006 to June 2007."
  - "Lending secured on homes grew from £364 billion in 1997 to £931 billion in 2007, 2.6 times as much, and over 75% of Northern Rock's funding came from markets."
  - "House prices only peaked a quarter after the run and then fell 16.7%. The Bank of England's loan reached £27 billion before the bank was nationalised in February 2008."
cover:
  image: /assets/images/articles/northern-rock-bank-run-2007/cover.jpg
  alt: "About twenty people stand in line on the pavement in front of the stone facade and the door of a bank branch, next to a bus shelter."
  credit: "Customers outside the Northern Rock branch in North Street, Brighton, on 14 September 2007, photo by Dominic Alves, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Northern_Rock_Queue.jpg"
  position: "50% 60%"
  creator: "Dominic Alves"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Friday 14 September 2007 the Bank of England said it would lend to Northern Rock, a mortgage bank from Newcastle, and within hours savers stood in line outside its branches. That month banks in London paid 6.65% to borrow from each other for three months, 0.90 percentage points above the Bank of England's own rate of 5.75%. Over the year and a half before, that gap had averaged 0.25 points.

Why did a bank that its regulator judged to be solvent need the central bank? The run had started five weeks earlier in the money market, where Northern Rock got over 75% of its funding and where, from August 2007, lenders would only lend for ever shorter periods. The savers came last, after the rescue was made public. A bank can therefore fail on its funding while its loans are fine, and deposit insurance does nothing for that side of the balance sheet. I follow the episode with the OECD's interbank rates and house prices, the daily policy rates of the Bank for International Settlements, the Bank of England's millennium dataset and the banking crisis years of the Global Macro Database, from 1987 to 2016, and compare it with the US regional banks of 2023.

## Banks Paid 0.90 Points Over Bank Rate to Borrow for Three Months

The price of three-month money shows when the trouble began. The interbank rate is what banks ask each other for a loan without collateral, and it normally sits just above Bank Rate, the rate the Bank of England sets. Both rates from 2006 to 2009, with the gap between them in the second tab:

{% capture code_funding %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2009-12-31")

# what banks in London asked each other for three months, monthly average
interbank = economics.get_short_term_interest_rate(period="monthly")["United Kingdom"].dropna()
interbank.index = interbank.index.astype(str)

# Bank Rate on each day, averaged per month
bank_rate = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"].dropna()
bank_rate.index = pd.to_datetime(bank_rate.index.astype(str))
bank_rate = bank_rate.resample("ME").mean()
bank_rate.index = bank_rate.index.strftime("%Y-%m")

rates = pd.DataFrame({"Interbank": interbank, "Bank Rate": bank_rate}).loc["2006-01":"2009-12"]
rates["Gap"] = rates["Interbank"] - rates["Bank Rate"]

usual_gap = rates["Gap"].loc["2006-01":"2007-06"].mean()
```
{% endcapture %}
{% include ft-chart.html id="nr-funding" src="/assets/data/article-charts.json" label="Three-month interbank rate and Bank Rate in the United Kingdom from 2006 to 2009, and the gap between them" code=code_funding mcp="What was the monthly average three-month interbank rate of the United Kingdom in the OECD data from January 2006 to December 2009, what was the Bank of England policy rate according to the BIS over the same months, and how large was the gap between the two in September 2007?" %}

Until July 2007 the two lines moved together. Bank Rate went up four times between January 2006 and June 2007, the interbank rate went up with it, and the gap averaged 0.25 percentage points.

In August the lines came apart. Bank Rate stayed at 5.75% and the interbank rate rose to 6.42%, and to 6.65% in September. The Bank of England's [Financial Stability Report](https://www.bankofengland.co.uk/-/media/boe/files/financial-stability-report/2007/october-2007.pdf){:target="_blank"} of October 2007 dates the break to early August, when money funds of BNP and AXA could not value their holdings of US mortgage securities. After that, it writes, funding costs in money markets "increased sharply and maturities shortened significantly".

**In September 2007 a bank paid 0.90 percentage points over Bank Rate for three-month money, against 0.25 points in an ordinary month.** For most banks that was a higher cost. For Northern Rock it was worse than that, because the lenders asking this price were the ones it depended on. In the first half of 2007 it had raised £10.7 billion by selling packaged mortgages to investors, and by mid-September, in the words of the same report, the longer-term funding markets were closed to it and its short loans were renewed "at shorter and shorter maturities".

## Mortgage Debt Had Grown 2.6 Times in Ten Years

Northern Rock needed those markets because of how fast it had grown, and it had grown with the whole mortgage market. What British households owed on loans secured on their homes, against the size of the economy and in pounds:

{% capture code_lending %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1987-01-01", end_date="2012-12-31")

boe = economics.get_millennium_of_macroeconomic_data(series=["Secured credit", "Nominal UK GDP at market prices (£mn)", "Broad Money"])
boe.index = boe.index.astype(str)

# lending secured on homes, in millions of pounds, and as a share of GDP
secured = boe["Secured credit"]
gdp = boe["Nominal UK GDP at market prices (£mn)"]
share_of_gdp = (secured / gdp).loc["1987":"2012"]
in_billions = (secured / 1000).loc["1987":"2012"]

# how much larger each was in 2007 than in 1997
lending_times = secured.loc["2007"] / secured.loc["1997"]
money_times = boe["Broad Money"].loc["2007"] / boe["Broad Money"].loc["1997"]
gdp_growth = gdp.loc["2007"] / gdp.loc["1997"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nr-lending" src="/assets/data/article-charts.json" label="Lending secured on homes in the United Kingdom as a percentage of GDP and in billions of pounds, 1987 to 2012" code=code_lending mcp="How large was secured credit to households in the Bank of England millennium of macroeconomic data at the end of each year from 1987 to 2012, in pounds and as a share of nominal UK GDP, and how many times larger was it in 2007 than in 1997?" %}

**Lending secured on homes went from £364 billion at the end of 1997 to £931 billion at the end of 2007, 2.6 times as much.** GDP in pounds grew 63% over those ten years, so mortgage debt rose from 38.7% to 60.8% of GDP.

Deposits did not keep up. Broad money, which is mostly what households and companies hold at banks, became 2.1 times as large over the same years. Somebody other than savers had to fund the difference, and at Northern Rock that was most of the balance sheet.

The bank had been a building society funded by its savers until 1 October 1997. According to the Financial Stability Report it then went from 3.6% of new mortgage lending in the United Kingdom in the first half of 1999 to 9.7% in the first half of 2007, and paid for it with mortgage-backed notes and other market borrowing. Ian Plenderleith's [review for the Bank of England](https://www.bankofengland.co.uk/-/media/boe/files/news/2012/november/the-provision-of-emergency-liquidity-assistance-in-2008-9){:target="_blank"} puts the result at over 75% of its funding from wholesale markets.

## House Prices Were Rising When the Queues Formed

A bank run is usually told as a story about bad loans. Here the loans turned bad afterwards. House prices with the quarter of the run at 100, and against incomes in the second tab:

{% capture code_houses %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2012-12-31")

nominal = economics.get_house_prices(countries="United Kingdom", quarterly=True)["United Kingdom"]
real = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)["United Kingdom"]
to_income = economics.get_house_prices(countries="United Kingdom", quarterly=True, measure="price_to_income")["United Kingdom"]

# prices with the third quarter of 2007 at 100
prices = pd.DataFrame({"Nominal": nominal, "After inflation": real})
prices.index = prices.index.astype(str)
prices = prices.loc["1995Q1":"2012Q4"]
prices = prices / prices.loc["2007Q3"] * 100

# the fall from the highest quarter to the lowest one after it
fall = prices["Nominal"].loc["2007Q4":].min() / prices["Nominal"].max() - 1

# prices against income per person, with the average of the period at 100
to_income.index = to_income.index.astype(str)
to_income = to_income.loc["1995Q1":"2012Q4"]
to_income = to_income / to_income.mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="nr-houses" src="/assets/data/article-charts.json" label="Nominal and real house prices in the United Kingdom from 1995 to 2012, and house prices against disposable income per person" code=code_houses mcp="How did the quarterly OECD house price index of the United Kingdom move from the first quarter of 1995 to the fourth quarter of 2012, in nominal terms and after inflation, in which quarter did it peak and how far did it fall afterwards, and what did the price-to-income ratio do over the same period?" %}

**House prices peaked in the fourth quarter of 2007, a quarter after the run, and then fell 16.7% to the second quarter of 2009.** After inflation the fall was 20.2%. In the summer of 2007 none of that had happened. The Financial Stability Report records that the regulator, the Financial Services Authority, judged Northern Rock to be solvent, above its capital requirements and holding a good quality loan book.

Lenders had reasons to worry all the same. Against incomes, homes were 35% more expensive at the end of 2007 than on average between 1995 and 2012, and prices had nearly tripled in ten years. A lender deciding in August 2007 whether to renew a three-month loan to a mortgage bank did not need losses to have arrived. It was enough that nobody could say where they would land, and not renewing cost the lender nothing.

## Bank Rate Stayed at 5.75% for Twelve More Weeks

The authorities treated this as the funding problem of one bank. Bank Rate from 2007 to 2009, and the size of the Bank of England's balance sheet in the second tab:

{% capture code_response %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2016-12-31")

# Bank Rate on each day, and the days on which it changed
bank_rate = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"].dropna()
bank_rate.index = bank_rate.index.astype(str)
bank_rate = bank_rate.loc["2007-01-02":"2009-12-31"]
steps = bank_rate[bank_rate.diff() != 0]

# total assets of the Bank of England as a share of GDP
balance_sheet = economics.get_millennium_of_macroeconomic_data(series="Bank of England Balance sheet (% of nominal GDP)")
balance_sheet.index = balance_sheet.index.astype(str)
balance_sheet = balance_sheet.loc["1990":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="nr-response" src="/assets/data/article-charts.json" label="Bank Rate from January 2007 to December 2009, and total assets of the Bank of England as a percentage of GDP from 1990 to 2016" code=code_response mcp="On which days did the Bank of England change its policy rate between 2 January 2007 and 31 December 2009 according to the BIS, and how large was the balance sheet of the Bank of England as a share of nominal GDP in each year from 1990 to 2016 in the millennium of macroeconomic data?" %}

The [statement of 14 September](https://www.bankofengland.co.uk/news/2007/september/liquidity-support-facility-for-northern-rock-plc){:target="_blank"} offered a loan "against appropriate collateral and at an interest rate premium". Plenderleith's review gives the premium as 150 basis points over Bank Rate, which is the classic recipe for a lender of last resort.

It didn't calm savers. The news that the bank needed the loan told them how bad things were, and the compensation scheme [covered at most £31,700](https://www.fscs.org.uk/what-we-cover/banks-building-societies-credit-unions/){:target="_blank"} per person. The Financial Stability Report, where it sums up a speech by the governor, says that without a well-developed insurance scheme "once the queues started outside Northern Rock, other depositors faced every incentive to join them". The government guaranteed all deposits on the evening of Monday 17 September, the fourth day.

**Bank Rate stayed at 5.75% until 6 December 2007, twelve weeks after the rescue.** The loan did not stay small in the meantime. It peaked at £27 billion at the end of December 2007, the attempts to find a private buyer failed, and on 17 February 2008 the government announced that it would take the bank into public ownership.

The funding strain outlasted the rescue, and the gap between the interbank rate and Bank Rate reached 1.52 percentage points in October 2008. Bank Rate was at 0.5% by 5 March 2009, and the Bank of England's balance sheet went from 5.3% of GDP in 2007 to 10.8% in 2009.

## Twelve Crisis Years Since 1800 and Three After 1914

Queues outside a British bank were something from the history books. The Global Macro Database marks each year in which a country had a banking crisis, and for the United Kingdom the record starts in 1800. Each crisis year, with the number of years since the one before:

{% capture code_crises %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2023-12-31")

# 1 in a year the database marks as a banking crisis
crisis = economics.get_banking_crisis(countries="United Kingdom")["United Kingdom"].dropna()
crisis_years = [int(str(year)) for year, flag in crisis.items() if flag == 1]

# the number of years between each crisis year and the one before
years_between = pd.Series({year: year - before for before, year in zip(crisis_years[:-1], crisis_years[1:])})
```
{% endcapture %}
{% include ft-chart.html id="nr-crises" src="/assets/data/article-charts.json" label="Years between the banking crises of the United Kingdom from 1825 to 2008" code=code_crises mcp="Which years between 1800 and 2023 does the Global Macro Database mark as a banking crisis for the United Kingdom, and how many years lie between each crisis year and the one before?" %}

**The database marks twelve crisis years between 1800 and 2023, and only three of them come after 1914.** In the nineteenth century they came at a steady pace. The eight from 1811 to 1890 lie 11 years apart on average, and one of them is 1866, the year the discount house Overend Gurney failed. After 1914 it took 59 years to the next one.

Jon Cunliffe, then a deputy governor of the Bank of England, said in a [speech in 2017](https://www.bankofengland.co.uk/-/media/boe/files/speech/2017/ten-years-on-lessons-from-northern-rock.pdf){:target="_blank"} that Northern Rock was "the first major run on a bank since the failure of Overend Gurney in 1866" and that the United Kingdom had seen no bank runs in the twentieth century. The crisis years of 1973 and 1991 were, in his account, handled by other banks or too small to matter for the system. "We had been lulled into a false sense of security", he said. My reading is that this explains the low compensation limit and the absence of a plan better than any single decision in 2007 does, but the crisis years can't show that.

## Then and Now: In 2023 the Run Took One Day

Sixteen years later the same thing happened to a bank in California, and much faster. The shares of US regional banks in the first half of 2023, with the Federal Reserve's balance sheet and policy rate in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

# a fund of US regional banks and a fund of the S&P 500, with dividends
toolkit = Toolkit(["KRE", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-03", end_date="2023-06-30", benchmark_ticker=None)

funds = toolkit.get_historical_data()["Adj Close"].dropna().astype(float)
funds.index = funds.index.astype(str)
funds = funds.loc["2023-02-01":"2023-06-30"]
funds = funds / funds.loc["2023-03-08"] * 100

economics = Economics(start_date="2022-01-01", end_date="2023-06-30")

# total assets of the Federal Reserve on each Wednesday, from millions of dollars to dollars
fed = economics.get_central_bank_balance_sheet(countries="United States")["United States"].dropna() * 1_000_000
fed.index = [str(week).split("/")[0] for week in fed.index]
fed.index = (pd.to_datetime(fed.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
fed = fed.loc["2023-01-04":"2023-06-28"]

# the middle of the target range for the federal funds rate
policy_rate = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2022-01-03":"2023-06-30"]
```
{% endcapture %}
{% include ft-chart.html id="nr-then-now" src="/assets/data/article-charts.json" label="US regional bank shares and the S&P 500 from February to June 2023, total assets of the Federal Reserve from January to June 2023 and the federal funds target from January 2022 to June 2023" code=code_then_now mcp="How did the dividend-adjusted prices of the regional bank ETF KRE and the S&P 500 ETF SPY move from 1 February 2023 to 30 June 2023 when 8 March 2023 is set to 100, what were the total assets of the Federal Reserve each week from January to June 2023, and what was the US policy rate according to the BIS from 3 January 2022 to 30 June 2023?" %}

Silicon Valley Bank lost over $40 billion of deposits on 9 March 2023 and expected to lose over $100 billion more the next morning, according to the Federal Reserve's [review of the failure](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}. It was closed on 10 March, before a queue could have formed.

This was a run by depositors and Northern Rock's a run by markets, but the two look alike. About 94% of Silicon Valley Bank's deposits were above the insured limit and belonged to technology companies and their investors, who behaved like the money market lenders of 2007. They were few and knew each other, and leaving cost them nothing.

**A fund of US regional bank shares lost 23.0% between 8 and 13 March 2023 and stood 36.9% lower on 4 May, while the S&P 500 never fell more than 3.4%.** On 30 June 2023 the regional bank fund was still 28.0% below its level of 8 March.

The authorities moved faster than in 2007. On Sunday 12 March all depositors of the failed bank were protected and the Federal Reserve [opened a lending programme](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm){:target="_blank"} for other banks, and its balance sheet grew by $297 billion in a week.

Both banks had funding that could leave within days and was not covered by any guarantee, and both had grown much faster than the banks around them. [Mexico had the same weakness as a government in 1994](/articles/tequila-crisis-1994), with short-term paper that investors stopped renewing. For a bank I would therefore look first at the share of funding that falls due within three months and isn't insured, and at who holds it. For the system, the gap between the three-month interbank rate and the policy rate gave a warning in August 2007, five weeks before the first queue. Northern Rock's capital ratio gave no warning at all, because it was above the requirement on the day the queues formed.

### Data and method

**Source:** the OECD's monthly three-month interbank rate for the United Kingdom, 2006 to 2009, and its quarterly house price indicators, 1995 to 2012; the daily central bank policy rates of the Bank for International Settlements, 2006 to 2009 and 2022 to June 2023; the Bank of England's "A millennium of macroeconomic data for the UK" (version 3.1) for secured credit, GDP, broad money and the Bank's balance sheet, 1987 to 2016; the banking crisis years of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1800 to 2023; the Federal Reserve's weekly total assets and daily fund prices for the first half of 2023.

**How the series is built:** the interbank rate is a monthly average of daily rates for unsecured three-month loans between banks in sterling. Secured credit is the stock of loans to households secured on homes at the end of the year. The house price indices are seasonally adjusted, and the real one is deflated with the prices of consumer spending. A banking crisis year is a year with bank runs, closures, takeovers or large-scale government help, dated in the manner of Reinhart and Rogoff.

**What I did to it:** I averaged the daily Bank Rate per month and subtracted it from the interbank rate, divided secured credit by GDP and converted it from millions to billions of pounds, rebased house prices to the third quarter of 2007 and the price-to-income ratio to its average of 1995 to 2012, counted the years between crisis years, and rebased the two funds to 8 March 2023.

**Limits:** monthly averages hide the days on which the interbank market moved most, and part of the gap in any month is the expected path of Bank Rate. Nothing here comes from Northern Rock's own accounts. Its funding shares, the size of the loan and the dates are taken from the Bank of England documents linked in the text. The crisis years are a yes or no per year and say nothing about how large a crisis was. The database dates the crisis of these years to 2008.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[Financial Stability Report](https://www.bankofengland.co.uk/-/media/boe/files/financial-stability-report/2007/october-2007.pdf){:target="_blank"}" (October 2007), whose Box A describes the funding of Northern Rock and the weeks before the run. Hyun Song Shin, "[Reflections on Northern Rock: The Bank Run That Heralded the Global Financial Crisis](https://www.aeaweb.org/articles?id=10.1257/jep.23.1.101){:target="_blank"}" (Journal of Economic Perspectives, 2009), on leverage and short-term funding from institutional investors as the cause. Board of Governors of the Federal Reserve System, "[Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}" (April 2023), for the run of 2023.

{% include ft-charts-script.html %}
