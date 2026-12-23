---
title: "Why Did Silicon Valley Bank Fail? A $42 Billion Run in a Day"
seo_title: "Why Did Silicon Valley Bank Fail? The 2023 Run Explained"
date: 2030-12-31 15:00:00 +0100
last_modified_at: 2029-05-22
permalink: /articles/silicon-valley-bank-collapse-2023
excerpt: "In March 2023 the bank of America's start-ups lost its depositors in a day, after a year in which its safest assets had quietly lost value."
description: "Silicon Valley Bank failed in March 2023: its bonds had lost 13% to 18% after rates rose 4.5 points, 94% of deposits were uninsured and $42 billion left in a day."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Silicon Valley Bank owned bonds backed by the US government, and by the rules it had more capital than its peers. In the spring of 2023 its customers stopped trusting it all the same."
cover:
  image: /assets/images/articles/silicon-valley-bank-collapse-2023/cover.jpg
  alt: "The dark grey entrance of the Silicon Valley Bank headquarters in Santa Clara, with two empty flagpoles in front of it and bare trees along the pavement."
  credit: "The headquarters of Silicon Valley Bank in Santa Clara, 13 March 2023, Minh Nguyen, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:3003_West_Tasman_Drive_entrance,_Santa_Clara,_California.jpg"
  position: "50% 55%"
  creator: "Minh Nguyen"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

Early in March 2023 the technology industry around San Francisco had been through a hard year. Money for young companies had dried up, and many of them were living on the cash they had raised in better times. Much of that cash sat at one bank in Santa Clara. Silicon Valley Bank had been set up in nearby San Jose in 1983, and it had grown with the technology companies of the area, which brought it most of its deposits.

On the evening of 8 March the bank made an announcement about its finances. Less than two days later it was closed, the largest American bank to fail since Washington Mutual in 2008. This is the story of how bonds that could not default brought down a bank, and of why the end came so fast.

## Start-Up Money Poured In While It Was Cheap

In 2020 and 2021 interest rates were close to zero, and investors looking for a return poured money into young technology companies through venture capital funds. The start-ups parked it at their bank. The parent company of Silicon Valley Bank tripled in size in those years, according to the Federal Reserve's review of the failure.[^review] Then inflation came back, the fastest rise in prices in forty years, and the Federal Reserve set out to stop it by raising interest rates. The yields on US government bonds and the Federal Reserve's policy rate from 2021:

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

**In less than a year the Federal Reserve took its rate from almost zero to more than four and a half percent.**

For a bank, the yield at which it bought a bond, the interest it earns at the price paid, matters more than the yield on any later day. A government bond with seven years to run paid about 1% in 2020 and 2021, the years in which most of the new deposits came in. By March 2023 a new one paid more than 4%. Whatever had been locked in at the old rates would go on paying them for years, while the money to fund it had become far more expensive.

## The Deposits Went Into Bonds That Could Not Default

Start-ups that have just raised money hardly need to borrow, so the bank had few loans to make and bought bonds instead. By the end of 2022 securities were more than half of its assets, about twice the share at comparable banks. Most of them were mortgage-backed securities, bonds backed by home loans and guaranteed by US government agencies, which carry next to no risk that the money is not paid back. They paid a fixed rate for many years, though, and during 2022 the bank removed its hedges, contracts that would have made money as rates rose, to support its profit in the short run.[^review] Two funds that hold the same kind of bonds, with the interest they paid counted in:

{% capture code_bonds %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

# iShares MBS (agency mortgage-backed securities) and iShares 7-10 Year Treasury Bond
toolkit = Toolkit(["MBB", "IEF"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-12-31", end_date="2025-12-31", benchmark_ticker=None)

funds = toolkit.get_historical_data()["Adj Close"].dropna().astype(float)
funds.index = funds.index.astype(str)
funds = funds / funds.loc["2020-12-31"] * 100

# the first tab ends on 31 March 2023, the second on 31 December 2025
to_2023 = funds.loc[:"2023-03-31"]
lowest_to_2023 = to_2023.agg(["min", "idxmin"])
lowest_to_2025 = funds.agg(["min", "idxmin"])
on_8_march_2023 = funds.loc["2023-03-08"]
on_31_december_2025 = funds.loc["2025-12-31"]

# the rule of thumb: the price falls by about the duration times the rise in the yield
fixedincome = FixedIncome(start_date="2020-01-02", end_date="2023-03-31")

seven_year = fixedincome.get_treasury_rates()["7 Year"].dropna().astype(float)
seven_year.index = seven_year.index.astype(str)
rise_in_yield = seven_year.loc["2023-03-08"] - seven_year.loc["2020-01-01":"2021-12-31"].mean()
price_fall = 6.2 * rise_in_yield
```
{% endcapture %}
{% include ft-chart.html id="svb-bonds" src="/assets/data/article-charts.json" label="Value of a fund of agency mortgage-backed securities and a fund of 7- to 10-year Treasury bonds with interest reinvested, daily, 31 December 2020 to 31 March 2023 and to 31 December 2025" code=code_bonds mcp="How did the dividend-adjusted prices of the mortgage-backed securities ETF MBB and the 7-10 year Treasury ETF IEF move from 31 December 2020 to 31 December 2025 when 31 December 2020 is set to 100, on which days were they lowest, and where did they stand on 8 March 2023 and 31 December 2025?" %}

**On the eve of the run, bonds like these were worth between an eighth and almost a fifth less than at the end of 2020.**

Almost none of it showed in the accounts. A bank may label a bond as held to maturity, which means it intends to wait until the bond pays back in full, and such a bond stays in the books at what was paid for it. Most of Silicon Valley Bank's bonds had that label. The loss sat in the notes to the accounts, and at the end of 2022 it was larger than all of the bank's capital, the money of its own that a bank holds against losses. That is according to the Federal Deposit Insurance Corporation (FDIC), the agency that insures deposits and winds up failed banks.[^fdic] Silicon Valley Bank was an extreme case of something common, since American banks together held about $620 billion of such losses that year.

A holder who never had to sell got much of the loss back over the following years. The bonds fell further after the bank was gone, until the autumn of 2023, and then recovered as rates came down. In December 2025, with the interest counted in, the mortgage fund was back at its value of the end of 2020 and the Treasury fund was still almost a tenth below it. A fund reinvests its interest at the higher yields of the day, so these lines look better than the bank's own bonds would have.

## The Market Had Its Doubts Before the Depositors

With its customers spending their cash, deposits were falling and the bank needed money. On 8 March 2023 it announced that it had sold most of the bonds it could sell, at a loss of $1.8 billion, and that it wanted to raise new capital from investors.[^fdic] The share price of its parent, SVB Financial Group, against a fund of American regional banks:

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

**The day after the announcement the shares lost more than half their value.**

Investors had seen part of it coming. From their peak late in 2021, at the height of the technology boom, the shares had already lost about two thirds by the evening of the announcement, three times as much as the regional banks over the same time. By asking for new capital in a hurry, a bank tells everyone it has a problem, and on 9 March the people with money in the bank heard it too.

## Large Depositors Who Knew Each Other Left Together

**In a single day customers took $42 billion out of Silicon Valley Bank, and far more was waiting for the next morning.**

Deposits in the United States are insured up to $250,000 per customer and bank. A company that keeps its payroll at a bank has far more than that, and at Silicon Valley Bank more than nine dollars in ten were above the limit.[^review] Those depositors had every reason to be first out of the door, because whoever left early got everything and whoever waited might get only part. Many were backed by the same venture capital funds, some of which urged their companies on social media to move their money out.[^fdic] The Federal Reserve's review speaks of depositors who withdrew their money "in a coordinated manner at an unprecedented rate".[^review] When Washington Mutual failed in 2008, its depositors took more than two weeks to withdraw less than half of what left Silicon Valley Bank in that one day.

No bank can pay that out. On the morning of 10 March California's banking regulator closed Silicon Valley Bank and handed it to the FDIC.[^fdic] By the measure the rules used it had never been short of capital, because those rules let a bank of its size leave the losses on its bonds out of that measure.

## Washington Guaranteed Every Deposit Over a Weekend

Every company with more than the insured amount at a bank with the same kind of bonds now had reason to wonder whether its money was safe, and it had a weekend to think about it. On Sunday 12 March the Treasury, the Federal Reserve and the FDIC announced that all depositors of Silicon Valley Bank would get their money, insured or not. New York's regulator closed Signature Bank that same day, another bank whose deposits were mostly above the limit, and its depositors got the same promise.[^joint] The Federal Reserve also opened a programme that lent to banks for up to a year against their government bonds, valued at their full face value and not at their lower market price. Bank shares, the 2-year yield and the Federal Reserve's balance sheet over the rest of 2023:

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

**In three days the 2-year yield fell by a full percentage point, more than in the days after the attacks of September 2001.**

My reading of the timing is that the bond market concluded the Federal Reserve could not go on raising rates while banks were failing. The Federal Reserve kept going all the same. It raised its rate three more times that year and lent to the banks at the same time, which shows as the jump in its balance sheet in March. The guarantee stopped the run on deposits, but bank shares kept falling into May. First Republic Bank, which also had many large depositors and loans at low fixed rates, saw its share price more than halve on the Monday after the weekend and was sold to JPMorgan Chase at the start of May.

## Then and Now: Savings and Loans Lived With a Larger Gap for Years

The same problem had sunk a whole industry forty years earlier. The savings and loan associations of the United States took in the savings of households and lent them out as 30-year home loans at a fixed rate. Then interest rates rose to levels nobody had seen before, because the Federal Reserve under Paul Volcker set out in 1979 to break the inflation of the 1970s. The rate on new 30-year mortgages and the federal funds rate, the overnight rate between banks, from 1971 to 1985:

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

**In 1981 short-term money cost about twice what the mortgages of the 1970s paid.**

For most of them there was no run all the same. Their depositors were mostly households with small savings insured by the federal government, and in 1980 Congress raised the insured limit further. An insured saver has no reason to be first out of the door, so the losses stayed hidden in the books and the associations stayed open. Many tried to earn the loss back with riskier loans, which made the bill larger. The exception came in 1985 in Ohio and Maryland, where savers did run on associations insured by private funds instead.[^rose] In the end an agency set up for that purpose in 1989 closed hundreds of associations, at a cost to taxpayers estimated at up to $124 billion.[^robinson]

In both episodes the loss came from the rise in rates, and who the depositors were decided how long it took to surface. With insured savers, the savings and loans had about a decade. With large uninsured companies, Silicon Valley Bank had less than two days. Money that can leave at short notice and is not insured is the same kind of funding that [Mexico's government could no longer renew in December 1994](/articles/tequila-crisis-1994). For a bank I would therefore look at two things together: the loss on its fixed-rate bonds and loans against its capital, and the share of its deposits above the insured limit. Either one alone says little. Many uninsured deposits and no losses give depositors nothing to run from, and a large loss funded by insured savers can wait for the bonds to pay back. Silicon Valley Bank had a great deal of both.

[^review]: [Federal Reserve, Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank, April 2023](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}
[^fdic]: [FDIC, Martin Gruenberg, testimony on recent bank failures, 27 March 2023](https://www.fdic.gov/news/speeches/2023/spmar2723.html){:target="_blank"}
[^joint]: [Joint statement by the Treasury, the Federal Reserve and the FDIC, 12 March 2023](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312b.htm){:target="_blank"}
[^rose]: [Federal Reserve Bank of St. Louis, Jonathan Rose, "The Speed of Discount Window Lending: A Look Back at 1985", 23 May 2024](https://www.stlouisfed.org/on-the-economy/2024/may/speed-discount-window-lending-look-back-1985){:target="_blank"}
[^robinson]: [Federal Reserve History, Kenneth Robinson, Savings and Loan Crisis](https://www.federalreservehistory.org/essays/savings-and-loan-crisis){:target="_blank"}

### Data and method

**Source:** the [daily par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} of the US Department of the Treasury, 2 January 1990 to 29 December 2023. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements for the United States, 1971 to 1985 and 2021 to 2023. Daily prices with dividends of SVB Financial Group, First Republic Bank and four funds (iShares MBS, iShares 7-10 Year Treasury Bond, SPDR S&P Regional Banking and SPDR S&P 500), 31 December 2020 to 29 December 2023, and of the two bond funds up to 31 December 2025 for the second tab of the bond chart. The Federal Reserve's weekly total assets in 2023, and Freddie Mac's weekly [rate on 30-year fixed-rate mortgages](https://www.freddiemac.com/pmms){:target="_blank"}, April 1971 to December 1985. The facts about the bank itself come from the Federal Reserve's review and the FDIC's testimony listed under Further reading, those about the savings and loans from the Federal Reserve's history essay, and the runs of 1985 from the Federal Reserve Bank of St. Louis.

**How the series is built:** a par yield is the coupon at which a new Treasury security of a given maturity would trade at 100. The policy rate in the BIS series is the middle of the target range for the federal funds rate from 2008, and the federal funds rate itself before that. The fund prices are adjusted for dividends, so they include the interest the bonds paid.

**What I did to it:** I rebased the bond funds to 31 December 2020 in both tabs, the shares to 4 January 2021 and the funds of 2023 to 8 March 2023, the last close before the run. Changes in the 2-year yield are counted over trading days. The mortgage rate and the federal funds rate are averaged per month. The price fall of about 20% multiplies the duration of 6.2 years by the difference between the 7-year yield on 8 March 2023 and its average over 2020 and 2021.

**Limits:** the two bond funds stand in for the bank's portfolio and are not that portfolio. Its bonds were bought over several years and its mortgage-backed securities became longer as rates rose, because homeowners stopped repaying early. Duration times the rise in the yield is a rule of thumb that overstates the loss for a rise this large. The average mortgage rate of 1971 to 1978 is the rate on new loans in those years and not what any one association earned on its book. The cause I give for the fall in the 2-year yield is a reading of its timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Board of Governors of the Federal Reserve System, "[Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}" (April 2023), the source for the bank's growth, its portfolio, its deposits and the days of the run. Martin Gruenberg, "[Recent Bank Failures and the Federal Regulatory Response](https://www.fdic.gov/news/speeches/2023/spmar2723.html){:target="_blank"}" (FDIC, testimony to the US Senate, March 2023), for the $42 billion, the losses against capital and the weekend of 12 March. Kenneth Robinson, "[Savings and Loan Crisis](https://www.federalreservehistory.org/essays/savings-and-loan-crisis){:target="_blank"}" (Federal Reserve History, 2013), for the 1980s.

{% include ft-charts-script.html %}
