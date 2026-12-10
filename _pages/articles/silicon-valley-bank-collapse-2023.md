---
title: "Why Did Silicon Valley Bank Fail? A $42 Billion Run in a Day"
seo_title: "Why Did Silicon Valley Bank Fail? The 2023 Run Explained"
date: 2028-03-07 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/silicon-valley-bank-collapse-2023
excerpt: "On 9 March 2023 depositors took $42 billion out of Silicon Valley Bank in one day. The bank held bonds bought at yields of about 1%, the policy rate had risen 4.5 percentage points, and 94% of its deposits were not insured."
description: "Silicon Valley Bank failed in March 2023: its bonds had lost 13% to 18% after rates rose 4.5 points, 94% of deposits were uninsured and $42 billion left in a day."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Silicon Valley Bank owned safe government-backed bonds and had more capital than its peers. It was closed less than two days after it told the market what those bonds had cost it."
key_points:
  - "The Federal Reserve raised its policy rate by 4.5 percentage points between March 2022 and February 2023, and the 2-year Treasury yield reached 5.05% on 8 March 2023, the highest since June 2007."
  - "Funds of the bonds the bank had bought stood 13.2% to 18.3% below their value of the end of 2020, interest included. On 9 March 2023 depositors withdrew $42 billion and the shares fell 60.4%."
  - "A loss on bonds does not close a bank by itself. About 94% of the deposits were above the insured limit, against 41% at comparable banks, and the savings and loans of the 1980s lived with a larger gap for years because their deposits were insured."
cover:
  image: /assets/images/articles/silicon-valley-bank-collapse-2023/cover.jpg
  alt: "The dark grey entrance of the Silicon Valley Bank headquarters in Santa Clara, with two empty flagpoles in front of it and bare trees along the pavement."
  credit: "The headquarters of Silicon Valley Bank in Santa Clara, 13 March 2023, Minh Nguyen, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:3003_West_Tasman_Drive_entrance,_Santa_Clara,_California.jpg"
  position: "50% 55%"
  creator: "Minh Nguyen"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 9 March 2023 the customers of Silicon Valley Bank withdrew $42 billion in a single day. The bank was closed the next morning, with requests for over $100 billion more waiting. In 2008 it had taken 16 days for $19 billion to leave Washington Mutual, according to the Federal Reserve's review of the failure.

Why did Silicon Valley Bank fail? It had put the deposits of its customers into long bonds at yields of about 1%, the Federal Reserve then raised its policy rate by 4.5 percentage points in less than a year, and about 94% of those deposits were too large to be insured. A bank that pays for long bonds with money that can leave in a day depends on that money staying, and it stays only as long as nobody doubts the bank. I follow the failure in the daily yields of the US Treasury from 2021 to 2023, the policy rates of the Bank for International Settlements, the prices of bond funds and bank shares, and the Federal Reserve's own review of the bank.

## The Policy Rate Rose 4.5 Points in Less Than 11 Months

Silicon Valley Bank was the bank of start-ups and of the venture capital funds behind them. In 2020 and 2021 those funds raised and handed out more money than ever, and the companies that received it parked it at their bank. According to the Federal Reserve's review the bank's parent tripled in size between 2019 and 2021, to about $212 billion in assets when it failed. Money was cheap in those two years. The 2-year and 10-year Treasury yields and the policy rate from 2021 to March 2023:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="1990-01-02", end_date="2023-03-31")

treasury = fixedincome.get_treasury_rates()
treasury.index = treasury.index.astype(str)
treasury = treasury[["2 Year", "7 Year", "10 Year"]].astype(float).sort_index()

economics = Economics(start_date="2021-01-01", end_date="2023-03-31")

# the middle of the target range for the federal funds rate
policy_rate = economics.get_central_bank_policy_rate(countries="United States", period="daily")
policy_rate = policy_rate["United States"].dropna().astype(float)
policy_rate.index = policy_rate.index.astype(str)

chart = treasury[["2 Year", "10 Year"]].loc["2021-01-04":"2023-03-31"]
chart["Policy rate"] = policy_rate.reindex(chart.index).ffill()

# the days on which the policy rate changed
steps = policy_rate[policy_rate.diff().fillna(0) != 0]

# when was the 2-year yield last as high as on 8 March 2023?
two_year = treasury["2 Year"].dropna()
earlier = two_year.loc[:"2022-12-31"]
last_time_this_high = earlier[earlier >= two_year.loc["2023-03-08"]].index[-1]

# what the bonds of 2020 and 2021 paid
average_yields_2020_2021 = treasury.loc["2020-01-01":"2021-12-31"].mean()
```
{% endcapture %}
{% include ft-chart.html id="svb-rates" src="/assets/data/article-charts.json" label="2-year and 10-year US Treasury yields and the policy rate of the Federal Reserve, daily, 4 January 2021 to 31 March 2023" code=code_rates mcp="What were the 2-year, 7-year and 10-year US Treasury yields on each day from 4 January 2021 to 31 March 2023, and on which day was the 2-year yield highest?" %}

**Between March 2022 and February 2023 the Federal Reserve raised the target range for its policy rate in eight steps, to a range of 4.50% to 4.75% from 0% to 0.25%, which is 4.5 percentage points in less than 11 months.** The 2-year Treasury yield, which moves with the policy rate the market expects, was 0.13% at the end of 2020 and 5.05% on 8 March 2023. It had not been that high since 15 June 2007.

What matters for a bank is the yield at which it bought. The 7-year Treasury yield averaged 0.96% over 2020 and 2021, the two years in which most of the new deposits came in, and on 8 March 2023 it was 4.19%. Whatever was bought in those two years with a fixed rate and a long maturity paid about 1% for years to come, while new money cost more than 4%.

## Bonds Bought at the End of 2020 Had Lost 13% to 18%

The bank did not lend most of the new deposits out. Start-ups that have just raised money borrow little, so it bought bonds instead. At the end of 2022 securities were 55% of the parent's assets, against 25% at comparable large banks, according to the review. Most of them were mortgage-backed securities guaranteed by US government agencies, which carry no credit risk to speak of and pay a fixed rate for a long time. Two funds that hold that kind of bond, with interest reinvested:

{% capture code_bonds %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

# iShares MBS (agency mortgage-backed securities) and iShares 7-10 Year Treasury Bond
toolkit = Toolkit(["MBB", "IEF"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-12-31", end_date="2023-03-31", benchmark_ticker=None)

funds = toolkit.get_historical_data()["Adj Close"].dropna().astype(float)
funds.index = funds.index.astype(str)
funds = funds / funds.loc["2020-12-31"] * 100

lowest = funds.agg(["min", "idxmin"])
on_8_march_2023 = funds.loc["2023-03-08"]

# the rule of thumb: the price falls by about the duration times the rise in the yield
fixedincome = FixedIncome(start_date="2020-01-02", end_date="2023-03-31")

seven_year = fixedincome.get_treasury_rates()["7 Year"].dropna().astype(float)
seven_year.index = seven_year.index.astype(str)
rise_in_yield = seven_year.loc["2023-03-08"] - seven_year.loc["2020-01-01":"2021-12-31"].mean()
price_fall = 6.2 * rise_in_yield
```
{% endcapture %}
{% include ft-chart.html id="svb-bonds" src="/assets/data/article-charts.json" label="Value of a fund of agency mortgage-backed securities and a fund of 7- to 10-year Treasury bonds with interest reinvested, daily, 31 December 2020 to 31 March 2023" code=code_bonds mcp="How did the dividend-adjusted prices of the mortgage-backed securities ETF MBB and the 7-10 year Treasury ETF IEF move from 31 December 2020 to 31 March 2023 when 31 December 2020 is set to 100, and on which days were they lowest?" %}

**On 8 March 2023 the fund of mortgage-backed securities stood 13.2% below its value of the end of 2020 and the fund of Treasury bonds 18.3%, with all interest received in between counted in.** Their lows were in October 2022, at 17.4% and 20.9% below.

The size of the loss can be estimated from the duration of the bonds. Duration is the average time until a bond pays its money back, and the price of a bond falls by about its duration times the rise in the yield. The review puts the duration of the bank's largest portfolio at 6.2 years. With the 7-year yield 3.2 percentage points above its average of 2020 and 2021, that gives a price fall of about 20%. During 2022 the bank had also removed the interest rate hedges that would have covered part of it, according to the review, to keep its profit up in the short run.

Almost none of this showed in the accounts. A bank may label a bond as held to maturity, and such a bond stays in the books at what was paid for it. At Silicon Valley Bank 78% of the securities had that label. The losses were only in the notes to the accounts, and at the end of 2022 they were 104% of the bank's capital according to the Federal Deposit Insurance Corporation (FDIC), the agency that insures deposits and takes over failed banks. Silicon Valley Bank was an extreme case of a general position. The FDIC counted $620 billion of such unrealised losses at all US banks together at the end of 2022.

## The Shares Fell 60.4% on the Day of the Run

A loss that is not booked does no harm as long as the bonds can be held until they pay out, and that takes depositors who stay. Through 2022 the start-ups raised little new money and spent what they had, so deposits were falling. On 8 March 2023, after the market closed, the bank announced that it had sold $21 billion of bonds at a loss of $1.8 billion after tax and wanted to raise $2.25 billion of new capital. The share price of the parent, SVB Financial Group, against a fund of US regional banks:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# SVB Financial Group and the SPDR S&P Regional Banking fund
toolkit = Toolkit(["SIVB", "KRE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2023-03-10", benchmark_ticker=None)

shares = toolkit.get_historical_data()["Adj Close"].astype(float)
shares.index = shares.index.astype(str)
shares = shares.loc["2021-01-04":"2023-03-09"].dropna()

high = shares["SIVB"].agg(["max", "idxmax"])
from_the_high_to_8_march = shares.loc["2023-03-08"] / shares.loc[high["idxmax"]] - 1
on_9_march = shares.loc["2023-03-09"] / shares.loc["2023-03-08"] - 1

chart = shares / shares.loc["2021-01-04"] * 100
```
{% endcapture %}
{% include ft-chart.html id="svb-shares" src="/assets/data/article-charts.json" label="Share price of SVB Financial Group and a fund of US regional bank shares with dividends, daily, 4 January 2021 to 9 March 2023" code=code_shares mcp="What were the dividend-adjusted closing prices of SVB Financial Group (SIVB) and the regional bank ETF KRE on each day from 4 January 2021 to 9 March 2023, on which day did SIVB close highest, and how much did it lose on 9 March 2023?" %}

**On 9 March 2023 the shares of SVB Financial Group fell 60.4%, to $106.04 from $267.83, and trading was halted the next morning.** The market had seen part of it coming. From their highest close of $755.03 on 3 November 2021 the shares had already lost 64.5% by 8 March 2023, while the fund of regional banks had lost 20.8% over the same period.

The depositors moved on the same day. Deposits in the United States are insured up to $250,000 per customer and bank, and a company that keeps its payroll at a bank has far more than that. About 94% of the deposits at Silicon Valley Bank were above the limit, against 41% at comparable banks. These depositors were few and large, and they knew each other through the venture capital funds that financed them. The review describes withdrawals made in a coordinated manner and fuelled by social media. By the end of 9 March $42 billion had left, and the bank told its supervisors to expect over $100 billion more the next day. Together that was about 85% of all deposits.

No bank can pay that out. California's banking regulator closed the bank on the morning of 10 March 2023 and appointed the FDIC as receiver. Capital had not been the problem as the rules measure it. The parent's capital ratio was 12% at the end of 2022, two points above that of its peers, because the capital rules for a bank of its size left the unbooked losses out.

## The 2-Year Yield Fell 102 Basis Points in Three Days

The run did not stop at one bank. Every depositor above $250,000 at a bank with the same kind of bonds had reason to ask the same question that weekend. On Sunday 12 March 2023 the Treasury, the Federal Reserve and the FDIC announced that all depositors of the failed bank would get their money, insured or not, and New York's regulator closed Signature Bank, which had $110.4 billion in assets. The Federal Reserve also opened the Bank Term Funding Program, which lent to banks for up to a year against government bonds valued at 100 and not at the lower market price. Bank shares, the 2-year yield and the Federal Reserve's balance sheet over the rest of 2023:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome, Toolkit

# the SPDR S&P Regional Banking fund, a fund of the S&P 500 and First Republic Bank
toolkit = Toolkit(["KRE", "SPY", "FRC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-02-01", end_date="2023-12-29", benchmark_ticker=None)

prices = toolkit.get_historical_data()["Adj Close"].astype(float)
prices.index = prices.index.astype(str)
funds = prices[["KRE", "SPY"]].dropna()
funds = funds / funds.loc["2023-03-08"] * 100

lowest = funds.loc["2023-03-08":].agg(["min", "idxmin"])
first_republic = prices["FRC"].dropna()
first_republic_on_13_march = first_republic.loc["2023-03-13"] / first_republic.loc["2023-03-10"] - 1

fixedincome = FixedIncome(start_date="1990-01-02", end_date="2023-12-29")

two_year = fixedincome.get_treasury_rates()["2 Year"].dropna().astype(float)
two_year.index = two_year.index.astype(str)
two_year = two_year.sort_index()

# the largest falls in one and in three trading days since 1990
largest_falls_in_a_day = two_year.diff().sort_values().head(3)
largest_falls_in_three_days = two_year.diff(3).sort_values().head(3)
chart_yield = two_year.loc["2023-02-01":"2023-12-29"]

economics = Economics(start_date="2023-01-01", end_date="2023-12-31")

# total assets of the Federal Reserve on each Wednesday, from millions of dollars to dollars
fed = economics.get_central_bank_balance_sheet(countries="United States")["United States"].dropna() * 1_000_000
fed.index = [str(week).split("/")[0] for week in fed.index]
fed.index = (pd.to_datetime(fed.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
fed = fed.loc["2023-01-04":"2023-12-27"]

growth_in_two_weeks = fed.loc["2023-03-22"] - fed.loc["2023-03-08"]
```
{% endcapture %}
{% include ft-chart.html id="svb-after" src="/assets/data/article-charts.json" label="US regional bank shares and the S&P 500 from February to December 2023, the daily 2-year Treasury yield and the weekly total assets of the Federal Reserve in 2023" code=code_after mcp="What was the 2-year US Treasury yield on each day from 1 February 2023 to 29 December 2023, and what were its largest falls over one trading day since 1990?" %}

**The 2-year Treasury yield fell to 4.03% on 13 March 2023 from 5.05% on 8 March, which is 102 basis points, or 1.02 percentage points, in three trading days.** In the Treasury's daily data from 1990 there is no larger fall over three days. The 57 basis points of 13 March alone are the largest fall in one day, ahead of the 54 basis points of 13 September 2001, the first day of trading after the attacks of 11 September.

The bond market concluded within days that the Federal Reserve could not go on raising rates with banks failing. That is my reading of the move, and the Federal Reserve did not follow it. It raised the policy rate three more times, to a range of 5.25% to 5.50% in July 2023, and it lent to the banks at the same time. Its balance sheet grew by $297 billion in the week to 15 March and by $392 billion in the two weeks to 22 March.

The guarantee stopped the run on deposits, and the shares took longer. The fund of regional banks was 23.0% below its level of 8 March on 13 March and 36.9% below it on 4 May 2023, while the S&P 500 was never more than 3.4% lower. First Republic Bank, with $229.1 billion in assets and the same mix of large depositors and low fixed rates, lost 61.8% of its share price on 13 March and was sold to JPMorgan Chase on 1 May. At the end of 2023 the regional bank fund was 5.9% below its level of 8 March and the 2-year yield was 4.23%.

## Then and Now: Savings and Loans Lived With a Larger Gap for Years

The same position had sunk a whole industry 40 years earlier. The savings and loan associations of the United States took in deposits and made 30-year home loans at a fixed rate. In 1980 there were almost 4,000 of them with $600 billion in assets, according to the Federal Reserve's history of the episode. The rate on new 30-year mortgages and the federal funds rate, the overnight rate between banks, from 1971 to 1985:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1971-01-01", end_date="1985-12-31")

# Freddie Mac's weekly rate on new 30-year fixed-rate mortgages, averaged per month
mortgage = economics.get_mortgage_rate_30_year()["United States"].dropna().astype(float)
mortgage.index = mortgage.index.astype(str)
mortgage = mortgage.groupby(mortgage.index.str[:7]).mean()

# the federal funds rate per day, averaged per month
federal_funds = economics.get_central_bank_policy_rate(countries="United States", period="daily")
federal_funds = federal_funds["United States"].dropna().astype(float)
federal_funds.index = federal_funds.index.astype(str)
federal_funds = federal_funds.groupby(federal_funds.index.str[:7]).mean()

chart = pd.DataFrame({"30-year mortgage rate": mortgage, "Federal funds rate": federal_funds}).loc["1971-04":"1985-12"]

# what the loans made before 1979 paid, against what short money cost after it
old_loans = chart["30-year mortgage rate"].loc[:"1978-12"].mean()
highest_month = chart["Federal funds rate"].agg(["max", "idxmax"])
average_1981 = chart["Federal funds rate"].loc["1981-01":"1981-12"].mean()
months_above = (chart["Federal funds rate"].loc["1979-01":] > old_loans).sum()
```
{% endcapture %}
{% include ft-chart.html id="svb-then-now" src="/assets/data/article-charts.json" label="Monthly average rate on new 30-year fixed-rate mortgages and monthly average federal funds rate in the United States, April 1971 to December 1985" code=code_then_now mcp="What was the average 30-year mortgage rate in the United States in each month from April 1971 to December 1985, and what was its average from April 1971 to December 1978?" %}

**New 30-year mortgages paid 8.6% on average between April 1971 and December 1978, and in 1981 the federal funds rate averaged 16.4%, which is 7.8 percentage points more.** Short money cost more than those old loans paid in 69 of the 84 months from 1979 to 1985, and the federal funds rate reached 19.1% in July 1981. At Silicon Valley Bank the gap between the policy rate on 8 March 2023 and the average 7-year yield of 2020 and 2021 was about 3.7 points.

The savings and loans had the larger gap and had it for years, and there was no run. Their deposits were small and insured, and in 1980 Congress raised the limit to $100,000 from $40,000. An insured depositor has no reason to be first out of the door, so the losses stayed hidden in the books and the associations stayed open. By 1983 it would have cost about $25 billion to pay off the insured depositors of the failed ones, and their insurance fund held $6 billion. Many of them tried to earn the loss back with riskier loans, and the bill grew. In the end 747 associations with over $407 billion in assets were closed by the agency set up for it in 1989, at a cost to taxpayers estimated at up to $124 billion.

In both episodes the loss came from the rise in rates, and who the depositors were decided how long it took. Insured savers gave the savings and loans a decade. Uninsured companies gave Silicon Valley Bank less than two days from its announcement to its closure. It was the same kind of short and uninsured funding that [Mexico's government could no longer renew in December 1994](/articles/tequila-crisis-1994). For a bank I would therefore put two numbers next to each other: the unbooked loss on fixed-rate assets as a share of capital, and the share of deposits above the insured limit. Either one alone says little. A high share of uninsured deposits with no losses gives depositors nothing to run from, and a large loss funded by insured deposits can wait for the bonds to mature. At Silicon Valley Bank the first was 104% and the second 94%.

### Data and method

**Source:** the [daily par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} of the US Department of the Treasury, 2 January 1990 to 29 December 2023. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements for the United States, 1971 to 1985 and 2021 to 2023. Daily prices with dividends of SVB Financial Group, First Republic Bank and four funds (iShares MBS, iShares 7-10 Year Treasury Bond, SPDR S&P Regional Banking and SPDR S&P 500), 31 December 2020 to 29 December 2023. The Federal Reserve's weekly total assets in 2023, and Freddie Mac's weekly [rate on 30-year fixed-rate mortgages](https://www.freddiemac.com/pmms){:target="_blank"}, April 1971 to December 1985. The facts about the bank itself come from the Federal Reserve's review and the FDIC's testimony listed under Further reading, and those about the savings and loans from the Federal Reserve's history essay.

**How the series is built:** a par yield is the coupon at which a new Treasury security of a given maturity would trade at 100. The policy rate in the BIS series is the middle of the target range for the federal funds rate from 2008, and the federal funds rate itself before that. The fund prices are adjusted for dividends, so they include the interest the bonds paid.

**What I did to it:** I rebased the bond funds to 31 December 2020, the shares to 4 January 2021 and the funds of 2023 to 8 March 2023, the last close before the run. Changes in the 2-year yield are counted over trading days. The mortgage rate and the federal funds rate are averaged per month. The price fall of about 20% multiplies the duration of 6.2 years by the difference between the 7-year yield on 8 March 2023 and its average over 2020 and 2021.

**Limits:** the two bond funds stand in for the bank's portfolio and are not that portfolio. Its bonds were bought over several years and its mortgage-backed securities became longer as rates rose, because homeowners stopped repaying early. Duration times the rise in the yield is a rule of thumb that overstates the loss for a rise this large. The average mortgage rate of 1971 to 1978 is the rate on new loans in those years and not what any one association earned on its book. The cause I give for the fall in the 2-year yield is a reading of its timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Board of Governors of the Federal Reserve System, "[Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}" (April 2023), the source for the bank's growth, its portfolio, its deposits and the days of the run. Martin Gruenberg, "[Recent Bank Failures and the Federal Regulatory Response](https://www.fdic.gov/news/speeches/2023/spmar2723.html){:target="_blank"}" (FDIC, testimony to the US Senate, March 2023), for the $42 billion, the losses against capital and the weekend of 12 March. Kenneth Robinson, "[Savings and Loan Crisis](https://www.federalreservehistory.org/essays/savings-and-loan-crisis){:target="_blank"}" (Federal Reserve History, 2013), for the 1980s.

{% include ft-charts-script.html %}
