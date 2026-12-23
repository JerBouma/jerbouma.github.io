---
title: "Northern Rock: The Bank Run That Began in the Money Market"
seo_title: "Northern Rock Bank Run Explained: Funding Before Deposits"
date: 2029-06-12 15:00:00 +0200
last_modified_at: 2028-05-09
permalink: /articles/northern-rock-bank-run-2007
excerpt: "In the summer of 2007 the lenders behind a British mortgage bank quietly stopped lending to it, and the savers who queued in September were the last to leave."
description: "The Northern Rock bank run explained: in September 2007 the interbank rate stood 0.90 points over Bank Rate and over 75% of the bank's funding came from markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In September 2007 savers stood in line outside the branches of a British bank to take their money out. The lenders that mattered most had left weeks before, without standing in any line."
cover:
  image: /assets/images/articles/northern-rock-bank-run-2007/cover.jpg
  alt: "About twenty people stand in line on the pavement in front of the stone facade and the door of a bank branch, next to a bus shelter."
  credit: "Customers outside the Northern Rock branch in North Street, Brighton, on 14 September 2007, photo by Dominic Alves, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Northern_Rock_Queue.jpg"
  position: "50% 60%"
  creator: "Dominic Alves"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

By the summer of 2007 Britain had gone a long time without a recession, house prices had risen almost every year for a decade and mortgage lending had grown year after year. One of the fastest growing lenders was Northern Rock, a former building society from Newcastle. On Friday 14 September 2007 the Bank of England announced that it would lend to the bank, and within hours there were queues outside its branches.

Why would a growing mortgage bank need the central bank at all, in a year when British homeowners were still paying their mortgages? The answer starts weeks before the queues, in a market most of those savers had never heard of. I follow the episode from the first signs of strain to the rescue, look at how rare such a run had become in Britain, and compare it with the run on Silicon Valley Bank in 2023.

## Lenders Stopped Lending in August

Banks lend to each other all the time, often for a few months and without any collateral. The rate they charge, the interbank rate, normally sits just above Bank Rate, the rate the Bank of England sets, because a loan to another bank carries almost no risk. In August 2007 that changed within days:

{% capture code_funding %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

# what banks in London asked each other for three months, monthly average
interbank = economics.get_short_term_interest_rate(period="monthly")["United Kingdom"].dropna()
interbank.index = interbank.index.astype(str)

# Bank Rate on each day, averaged per month
bank_rate = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"].dropna()
bank_rate.index = pd.to_datetime(bank_rate.index.astype(str))
bank_rate = bank_rate.resample("ME").mean()
bank_rate.index = bank_rate.index.strftime("%Y-%m")

all_months = pd.DataFrame({"Interbank": interbank, "Bank Rate": bank_rate}).loc["2006-01":"2025-12"]
all_months["Gap"] = all_months["Interbank"] - all_months["Bank Rate"]

# the first two tabs: 2006 to 2009; the third tab: the gap up to December 2025
rates = all_months.loc["2006-01":"2009-12"]
gap_to_2025 = all_months["Gap"]

usual_gap = rates["Gap"].loc["2006-01":"2007-06"].mean()
```
{% endcapture %}
{% include ft-chart.html id="nr-funding" src="/assets/data/article-charts.json" label="Three-month interbank rate and Bank Rate in the United Kingdom from 2006 to 2009, and the gap between them from 2006 to 2009 and to 2025" code=code_funding mcp="What was the monthly average three-month interbank rate of the United Kingdom in the OECD data from January 2006 to December 2025, what was the Bank of England policy rate according to the BIS over the same months, and how large was the gap between the two in September 2007, October 2008 and December 2025?" %}

**Within weeks, banks were paying a real premium to borrow from each other.**

The trigger came from America. Early in August money funds run by BNP Paribas and AXA said they could no longer put a value on their holdings of US mortgage securities. At the same time more and more American homeowners with weak credit were falling behind on their loans. Nobody knew which banks held how much of those securities, so banks became careful about lending to any of them. According to the Bank of England, funding costs "increased sharply and maturities shortened significantly".[^fsr] In other words, money cost more and had to be paid back sooner. For most banks that meant paying more for a while. For Northern Rock it meant something far worse, because it lived on the money of these lenders. By mid-September the longer-term markets were closed to it, and its short loans were only renewed "at shorter and shorter maturities".[^fsr]

The gap came and went over the next year and a half. It was at its widest in the autumn of 2008, when the failure of the American bank Lehman Brothers made banks everywhere distrust each other. It widened sharply again in the autumn of 2022. The Bank of England was then raising its rate quickly against inflation, and the price of a three-month loan already included the rises that lenders expected over those months. In December 2025 banks lent each other three-month money at 3.75% on average. The Bank of England had cut its rate to that same level in the middle of the month, so the interbank rate was slightly below the month's average Bank Rate, because lenders had counted on the cut before it came. In November they had already charged 3.84% while Bank Rate was still 4%.

## A Building Society Became a Bank Built on Borrowed Money

Northern Rock had been a building society, owned by its savers and lending out what they deposited, until it became a bank listed on the stock exchange in October 1997. From then on it grew much faster than its savers' deposits could pay for. In the first half of 2007 it made close to a tenth of all new mortgages in the United Kingdom, more than two and a half times its share of eight years before.[^fsr] It was growing in a market that was itself racing ahead of the economy:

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

**In the ten years to 2007, what British households owed on their homes went from about two fifths of the economy's yearly output to three fifths.**

Northern Rock's deposits did not keep up with its lending. Somebody other than savers had to fund the difference, and Northern Rock did it by bundling its mortgages into notes sold to investors and by borrowing in the money markets. In the summer of 2007 over three quarters of its funding came from those markets.[^plenderleith] That worked well as long as investors kept buying and lenders kept renewing. It was exactly this money that disappeared in August.

## The Loans Had Not Gone Bad Yet

A bank run is usually told as a story about bad loans, but at Northern Rock the losses on loans came later. The regulator, the Financial Services Authority, judged the bank to be solvent (worth more than it owed), with more capital than the rules required and a good quality loan book.[^fsr] House prices were still rising when the queues formed:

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

**British house prices only turned after the run, and then fell for a year and a half.**

From their peak at the end of 2007 they lost about a sixth by the spring of 2009, and more after inflation. Lenders had reasons to worry all the same. Against incomes, homes had not been as expensive at any time since 1995, and prices had nearly tripled in a decade. A lender deciding that summer whether to renew a three-month loan to a mortgage bank did not need losses to have arrived. It was enough that nobody could say where the losses would land, and not renewing cost the lender nothing.

## The Rescue Sent the Savers to the Branches

The Treasury, the Bank of England and the Financial Services Authority shared the job of dealing with a failing bank, and none of them had clear powers to wind one up.[^cunliffe] They chose the textbook answer: a loan from the central bank "against appropriate collateral and at an interest rate premium",[^boe] the recipe Walter Bagehot had written down in the 1870s for a central bank acting as lender of last resort. Savers read the news differently. If the bank needed the central bank, it had to be in serious trouble, and the deposit insurance of the time covered only the first £2,000 of a deposit in full and part of the rest.[^cunliffe] Anyone with more had every reason to get their money out first. The Bank of England later wrote that once the queues started, "other depositors faced every incentive to join them".[^fsr] On the following Monday the Chancellor guaranteed all Northern Rock deposits.

The Bank of England kept its own rate where it was until December:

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

**The authorities treated it as the trouble of one bank, and for three months they kept Bank Rate unchanged.**

The loan kept growing in the meantime. By the end of 2007 it had reached £27 billion, and when the attempts to find a private buyer failed, the government took the bank into public ownership in February 2008.[^plenderleith] A year later, with the whole banking system in trouble, Bank Rate was at its lowest in the Bank of England's history, and the Bank's balance sheet had about doubled against the size of the economy.

## Britain Had Forgotten What a Bank Run Looked Like

Queues outside a British bank were something from the history books. In the nineteenth century a banking crisis came along about once a decade. One of them came in 1866, when the London discount house Overend Gurney failed and set off a panic in the City. Then they almost stopped:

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

**From the First World War to 1973 Britain went almost sixty years without a banking crisis.**

The crises that did come were handled quietly. In the secondary banking crisis of 1973, when a property boom collapsed and smaller lenders ran into trouble, the Bank of England persuaded the large banks to support a rescue "lifeboat". The failure of the Bank of Credit and Commerce International (BCCI) in 1991 was too small to threaten the system. Jon Cunliffe, then a deputy governor of the Bank of England, said ten years after Northern Rock that it was "the first major run on a bank since the failure of Overend Gurney in 1866" and that "we had been lulled into a false sense of security".[^cunliffe] My reading is that this long calm explains the thin deposit insurance and the missing plan better than any single decision in 2007 does, but the crisis years alone can't show that.

## Then and Now: In 2023 the Run Took One Day

Sixteen years later the same thing happened to a bank in California, only much faster. Silicon Valley Bank lost over $40 billion of deposits in a single day in March 2023 and expected to lose far more the next morning. It was closed on 10 March, before a queue could have formed.[^svb] Shares of other American regional banks fell with it:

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

**Shares of American regional banks lost more than a third of their value within two months, while the wider market hardly moved.**

This was a run by depositors and Northern Rock's was a run by lenders in the markets, but they look alike. Almost all of Silicon Valley Bank's deposits were above the insured limit and belonged to technology companies and their investors, who behaved like the money market lenders of 2007. They were few and knew each other, and leaving cost them nothing.[^svb] This time the authorities moved within a weekend: all depositors of the failed bank were protected and the Federal Reserve opened a lending programme for other banks.[^fed]

Both banks had grown far faster than the banks around them, on funding that could leave within days and that no guarantee covered. [Mexico had the same weakness as a government in 1994](/articles/tequila-crisis-1994), with short-term paper that investors stopped renewing. For a bank I would therefore look first at how much of its funding falls due within a few months without any insurance, and at who holds it. For the system as a whole, the price banks charge each other gave a warning in August 2007, five weeks before the first queue, while the capital ratios, the cushion against losses that regulators watched, gave none.

[^fsr]: [Bank of England, Financial Stability Report, October 2007](https://www.bankofengland.co.uk/-/media/boe/files/financial-stability-report/2007/october-2007.pdf){:target="_blank"}
[^plenderleith]: [Ian Plenderleith, The provision of Emergency Liquidity Assistance in 2008-09, Bank of England, 2012](https://www.bankofengland.co.uk/-/media/boe/files/news/2012/november/the-provision-of-emergency-liquidity-assistance-in-2008-9){:target="_blank"}
[^boe]: [Bank of England, liquidity support facility for Northern Rock, 14 September 2007](https://www.bankofengland.co.uk/news/2007/september/liquidity-support-facility-for-northern-rock-plc){:target="_blank"}
[^cunliffe]: [Jon Cunliffe, Ten years on: lessons from Northern Rock, Bank of England, 2017](https://www.bankofengland.co.uk/-/media/boe/files/speech/2017/ten-years-on-lessons-from-northern-rock.pdf){:target="_blank"}
[^svb]: [Federal Reserve, Review of the supervision and regulation of Silicon Valley Bank, April 2023](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}
[^fed]: [Federal Reserve, statement of 12 March 2023](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm){:target="_blank"}

### Data and method

**Source:** the OECD's monthly three-month interbank rate for the United Kingdom, 2006 to 2025, and its quarterly house price indicators, 1995 to 2012; the daily central bank policy rates of the Bank for International Settlements, 2006 to 2025 for the United Kingdom and 2022 to June 2023 for the United States; the Bank of England's "A millennium of macroeconomic data for the UK" (version 3.1) for secured credit, GDP, broad money and the Bank's balance sheet, 1987 to 2016; the banking crisis years of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1800 to 2023; the Federal Reserve's weekly total assets and daily fund prices for the first half of 2023.

**How the series is built:** the interbank rate is a monthly average of daily rates for unsecured three-month loans between banks in sterling. Secured credit is the stock of loans to households secured on homes at the end of the year. The house price indices are seasonally adjusted, and the real one is deflated with the prices of consumer spending. A banking crisis year is a year with bank runs, closures, takeovers or large-scale government help, dated in the manner of Reinhart and Rogoff.

**What I did to it:** I averaged the daily Bank Rate per month and subtracted it from the interbank rate, divided secured credit by GDP and converted it from millions to billions of pounds, rebased house prices to the third quarter of 2007 and the price-to-income ratio to its average of 1995 to 2012, counted the years between crisis years, and rebased the two funds to 8 March 2023.

**Limits:** monthly averages hide the days on which the interbank market moved most, and part of the gap in any month is the expected path of Bank Rate. Nothing here comes from Northern Rock's own accounts. Its funding shares, the size of the loan and the dates are taken from the Bank of England documents named in the notes. The crisis years are a yes or no per year and say nothing about how large a crisis was. The database dates the crisis of these years to 2008.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[Financial Stability Report](https://www.bankofengland.co.uk/-/media/boe/files/financial-stability-report/2007/october-2007.pdf){:target="_blank"}" (October 2007), whose Box A describes the funding of Northern Rock and the weeks before the run. Hyun Song Shin, "[Reflections on Northern Rock: The Bank Run That Heralded the Global Financial Crisis](https://www.aeaweb.org/articles?id=10.1257/jep.23.1.101){:target="_blank"}" (Journal of Economic Perspectives, 2009), on leverage and short-term funding from institutional investors as the cause. Board of Governors of the Federal Reserve System, "[Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}" (April 2023), for the run of 2023.

{% include ft-charts-script.html %}
