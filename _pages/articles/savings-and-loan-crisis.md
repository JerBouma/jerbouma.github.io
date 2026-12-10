---
title: "The Savings and Loan Crisis Explained: 1,043 Failures"
seo_title: "The Savings and Loan Crisis Explained: 1,043 Failures"
date: 2029-11-06 15:00:00 +0100
last_modified_at: 2029-11-06
permalink: /articles/savings-and-loan-crisis
excerpt: "Between 1986 and 1995, 1,043 US savings and loans with $519 billion in assets failed, at a cost of $152.9 billion. The loss started years earlier: their old mortgages paid 8.6% and in 1981 short money cost 16.4%."
description: "The savings and loan crisis explained with data: old mortgages paid 8.6% while short money cost 16.4% in 1981, and 1,043 thrifts failed at a cost of $153 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The savings and loans lost their capital to interest rates around 1981. They failed years later, on loans they made after rates had come down again."
key_points:
  - "Between October 1978 and July 1982 the federal funds rate was above the average mortgage rate of the previous eight years in 43 of 46 months, by 9.1 percentage points in January 1981."
  - "A 30-year mortgage made in January 1977 at 8.72% was worth $52.67 per $100 of balance in October 1981, when new loans paid 18.45%."
  - "The margin was positive again from August 1982, but the 1,043 failures came between 1986 and 1995 and cost $152.9 billion, while national house prices never fell by more than 0.3% in a quarter."
cover:
  image: /assets/images/articles/savings-and-loan-crisis/cover.jpg
  alt: "President Ronald Reagan sits at a wooden desk in the White House Rose Garden and signs a bill, with men in grey suits standing close behind him."
  credit: "President Reagan signs the Garn-St Germain Depository Institutions Act in the Rose Garden, 15 October 1982, White House Photographic Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:President_Ronald_Reagan_at_The_Signing_Ceremony_for_H_R_6267_The_Depository_Institutions_Amendments_Act_of_1982_with_Jake_Garn_Chalmers_Wylie_Don_Regan_Samuel_Pierce_Fernard_St_Germ_-_DPLA_-_8be10149665b433959bfb95e56f5666d.jpg"
  position: "50% 40%"
  creator: "White House Photographic Office"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 1986 and 1995, 1,043 savings and loan associations in the United States failed, with $519 billion in assets between them. The Federal Deposit Insurance Corporation (FDIC) puts the cost at $152.9 billion, of which taxpayers paid $123.8 billion. At the start of 1986 there had been 3,234 of these lenders.

What broke them? A savings and loan took in deposits that could leave at short notice and lent them out as 30-year home loans at a fixed rate. The loans made between 1971 and 1978 paid 8.6% on average, and in 1981 short money cost 16.4%. That gap used up the industry's capital years before the first of those failures, and what the lenders did while they were kept open made the bill larger. Any lender that pays for long fixed-rate loans with short money carries the same position, so the order of events is worth knowing. I follow it in Freddie Mac's mortgage rates from 1971, the federal funds rate in the data of the Bank for International Settlements and the OECD's house prices, all to 1995.

## Short Money Cost More Than Old Mortgages in 43 of 46 Months

Savings and loans, also called thrifts, existed to finance houses. In 1980 there were almost 4,000 of them with $600 billion in assets, of which about $480 billion were mortgage loans. According to the Federal Reserve's history of the episode that was half of all home mortgages in the country.

What such a lender earns in a given month is the rate of the years in which its loans were made. I use the average rate on new 30-year mortgages over the previous eight years as a stand-in for that, and the federal funds rate, the overnight rate between banks, for the price of short money. The old loans fell behind short money from October 1978:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1971-01-01", end_date="1995-12-31")

# Freddie Mac's weekly rate on new 30-year fixed-rate mortgages, averaged per month
mortgage = economics.get_mortgage_rate_30_year()["United States"].dropna().astype(float)
mortgage.index = mortgage.index.astype(str)
mortgage = mortgage.groupby(mortgage.index.str[:7]).mean()

# the federal funds rate per day, averaged per month
federal_funds = economics.get_central_bank_policy_rate(countries="United States", period="daily")
federal_funds = federal_funds["United States"].dropna().astype(float)
federal_funds.index = federal_funds.index.astype(str)
federal_funds = federal_funds.groupby(federal_funds.index.str[:7]).mean()

rates = pd.DataFrame({"New 30-year mortgages": mortgage, "Federal funds rate": federal_funds}).loc["1971-04":"1995-12"]

# what a book of old loans paid: the average rate on new loans over the previous eight years
rates["Eight-year average"] = rates["New 30-year mortgages"].rolling(96, min_periods=36).mean()
rates["Margin"] = rates["Eight-year average"] - rates["Federal funds rate"]
chart = rates.loc["1975-01":"1995-12"]

# the months in which short money cost more than the old loans paid
below_zero = chart["Margin"].loc["1978-10":"1982-07"] < 0
months_below_zero = (int(below_zero.sum()), len(below_zero))
widest = chart["Margin"].agg(["min", "idxmin"])
per_year = chart.groupby(chart.index.str[:4]).mean()

# the loans of 1971 to 1978 against short money in 1981
old_loans = rates["New 30-year mortgages"].loc["1971-04":"1978-12"].mean()
short_money_1981 = rates["Federal funds rate"].loc["1981-01":"1981-12"].mean()
margin_1983_1989 = chart["Margin"].loc["1983-01":"1989-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="snl-rates" src="/assets/data/article-charts.json" label="Monthly average rate on new 30-year fixed-rate mortgages in the United States, its average over the previous eight years and the federal funds rate, January 1975 to December 1995" code=code_rates mcp="What was the 30-year mortgage rate in the United States in each week from January 1979 to December 1982, in which week was it highest, and what was the federal funds rate in that week?" %}

**Between October 1978 and July 1982 the federal funds rate was above the eight-year average mortgage rate in 43 of 46 months.** The gap was widest in January 1981, at 9.1 percentage points.

Over 1981 as a whole the old loans paid 10.4% and short money cost 16.4%. From 1975 to 1977 the margin had been about 2.9 points in the lender's favour.

The Federal Reserve under Paul Volcker had let the federal funds rate rise that far, to 19.1% in July 1981, to bring inflation down. For the thrifts the problem was that their income could not follow. New mortgages paid 18.45% in October 1981, but a lender whose money is tied up in the loans of 1975 has little left to lend at the new rate.

The cost of deposits did not follow at once either. A federal rule known as Regulation Q capped the rate a thrift could pay its savers, which held its costs down and sent the savers elsewhere for a better rate. Congress started to phase the ceilings out in 1980, and from then on the thrifts paid what the market paid.

## A Mortgage of 1977 Was Worth $53 per $100 in October 1981

A margin below zero is a loss for that year. The loss in value is larger, because the low rate is fixed for the rest of the loan's life. What a loan is worth to a buyer is its remaining payments, discounted at the rate a new loan pays. Take a 30-year mortgage made in January 1977 at 8.72%, the average rate of that month, and value it each month at the rate on new mortgages:

{% capture code_value %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1977-01-01", end_date="1990-12-31")

# Freddie Mac's weekly rate on new 30-year fixed-rate mortgages, averaged per month
mortgage = economics.get_mortgage_rate_30_year()["United States"].dropna().astype(float)
mortgage.index = mortgage.index.astype(str)
mortgage = mortgage.groupby(mortgage.index.str[:7]).mean().loc["1977-01":"1990-12"]


def loan_value(rate_at_start, market_rate, months_left):
    """Remaining level payments discounted at the market rate, per 100 of outstanding balance."""
    old, new = rate_at_start / 12, market_rate / 12
    payments_at_old_rate = (1 - (1 + old) ** -months_left) / old
    payments_at_new_rate = (1 - (1 + new) ** -months_left) / new
    return payments_at_new_rate / payments_at_old_rate * 100


# a 30-year loan made in January 1977, valued at the rate on new loans of each month
value = pd.Series(
    [loan_value(mortgage.iloc[0], rate, 360 - month) for month, rate in enumerate(mortgage)],
    index=mortgage.index,
)

lowest = value.agg(["min", "idxmin"])
months_below_80 = value[value < 80].index
at_the_end_of_1986 = value.loc["1986-12"]
```
{% endcapture %}
{% include ft-chart.html id="snl-value" src="/assets/data/article-charts.json" label="Value of a 30-year mortgage made in January 1977 per 100 dollars of outstanding balance, with its remaining payments discounted at the rate on new 30-year mortgages, monthly, January 1977 to December 1990" code=code_value mcp="What was the 30-year mortgage rate in the United States in each week of January 1977 and of October 1981, and how far apart were the two months on average?" %}

**In October 1981, with new mortgages at 18.45%, the remaining payments of that loan were worth $52.67 for every $100 the borrower owed.** It was worth less than $80 for 73 months, from October 1979 to October 1985, and $95.88 at the end of 1986.

None of this showed in the accounts, where a loan is carried at the amount owed on it. But valued at $80 per $100, mortgage loans of $480 billion come out $96 billion short, and according to the Federal Reserve's history the fall in value essentially wiped out the industry's net worth. The $96 billion is an illustration. The thrifts held loans of many different years, and a borrower who sold the house repaid the loan at $100.

A loss of this kind heals when rates fall, which is what the line shows after 1982. A lender that is insolvent on paper only has to be left open long enough.

## 1,043 Lenders Failed Without a National Fall in House Prices

Rates did fall. From August 1982 the old loans paid more than short money again, and between 1983 and 1989 the margin averaged 4.7 points. The capital was gone by then. In 1983 it would have cost roughly $25 billion to pay off the insured depositors of the failed institutions, and the thrifts' insurance fund, the FSLIC, had $6 billion. There was no money to close them, so they stayed open.

They were also given room to earn the loss back. The limit on deposit insurance had been raised to $100,000 from $40,000, so an insolvent thrift could go on attracting deposits. Federally chartered thrifts got the right to make loans other than home mortgages, and on 15 October 1982 President Reagan signed the Garn-St Germain Act, the second of the two laws that widened what they could do. Between 1982 and 1985 the industry's assets grew 56%, against 24% at banks.

The new lending was riskier, in commercial property among other things, and much of it was in Texas, where the oil price fell to about a third of its peak in 1986, [as it did again after June 2014](/articles/oil-price-crash-2014). The national housing market shows almost none of this:

{% capture code_houses %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1995-12-31")

# the OECD's house price index, in dollars and divided by the deflator of consumer spending
in_dollars = economics.get_house_prices(countries="United States", quarterly=True)["United States"]
after_inflation = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"]

houses = pd.DataFrame({"In dollars": in_dollars, "After inflation": after_inflation}).dropna().astype(float)
houses.index = houses.index.astype(str)
houses = houses.loc["1975Q1":"1995Q4"]
houses = houses / houses.loc["1979Q1"] * 100

# the largest fall from an earlier high, per series
largest_fall = (houses / houses.cummax() - 1).agg(["min", "idxmin"])
real_fall_1979_1982 = houses.loc["1982Q3", "After inflation"] / houses.loc["1979Q1", "After inflation"] - 1
real_fall_1989_1993 = houses.loc["1993Q1", "After inflation"] / houses.loc["1989Q4", "After inflation"] - 1
```
{% endcapture %}
{% include ft-chart.html id="snl-houses" src="/assets/data/article-charts.json" label="House prices in the United States in dollars and after inflation, quarterly, first quarter of 1975 to fourth quarter of 1995, first quarter of 1979 = 100" code=code_houses mcp="How did nominal and real house prices in the United States move per quarter from 1975 to 1995, and what were the largest falls of the real index between 1979 and 1993?" %}

**In dollars the national house price index never fell by more than 0.3% in a quarter between 1975 and 1995, and at the end of 1989 it stood 87% above its level of early 1979.** After inflation, prices fell 9.1% between the first quarter of 1979 and the third quarter of 1982, and 5.8% between the end of 1989 and early 1993. A lender with ordinary home loans spread over the country did not lose its capital on them.

The losses were where the growth had been. In 1988, the year with the most failures under the FSLIC, more than 40% of the failed thrifts were in Texas.

The insurance fund itself was insolvent by the end of 1986. At that point 441 thrifts with $113 billion in assets were insolvent by their own books, and 533 more had capital of no more than 2% of their assets. Together they held 47% of the industry's assets.

The closures came in two rounds. The FSLIC closed or sold 296 thrifts between 1986 and 1989, 185 of them in 1988. In August 1989 Congress abolished it and set up the Resolution Trust Corporation with taxpayers' money. That agency closed another 747 by 1995, 318 of them in 1989 alone.

At the end of 1995 there were 1,645 federally insured thrifts left of the 3,234. These series can't tell how much of the $152.9 billion goes back to the rates of 1981 and how much to the lending after it. They do show the order. The rate loss came first, and the fall in rates after 1982 repaired it for a lender that could wait. The losses on new lending came second, at lenders that had none of their own capital left to lose. That the second followed from the first is my reading; the data shows the timing, not the cause.

## Then and Now: Old Mortgages Paid Less Than Short Money Again in 2023

The same gap opened 40 years later, and for that episode it can be measured directly. The Federal Housing Finance Agency publishes the average rate that American homeowners pay on all mortgages outstanding, per quarter from 2013. In 2020 and 2021 many of them took out new loans at rates around 3%. The average rate on the outstanding loans, the rate on new ones and the policy rate of the Federal Reserve, to the end of 2024:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="2013-01-01", end_date="2024-12-31")

# the average rate on all mortgages outstanding and the quarterly average rate on new 30-year loans
outstanding = economics.get_outstanding_mortgage_rates()
outstanding.index = outstanding.index.astype(str)

# the middle of the target range for the federal funds rate, averaged per quarter
policy_rate = economics.get_central_bank_policy_rate(countries="United States", period="daily")
policy_rate = policy_rate["United States"].dropna().astype(float)
policy_rate.index = pd.PeriodIndex(pd.to_datetime(policy_rate.index.astype(str)), freq="Q").astype(str)
policy_rate = policy_rate.groupby(level=0).mean()

chart = pd.DataFrame(
    {
        "Outstanding mortgages": outstanding["Average Rate"].astype(float),
        "New 30-year mortgages": outstanding["Market Rate"].astype(float),
    }
)
chart["Policy rate"] = policy_rate.reindex(chart.index)
chart = chart.loc["2013Q1":"2024Q4"]

margin = chart["Outstanding mortgages"] - chart["Policy rate"]
widest = margin.agg(["min", "idxmin"])
quarters_below_zero = margin[margin < 0].index
```
{% endcapture %}
{% include ft-chart.html id="snl-then-now" src="/assets/data/article-charts.json" label="Average rate on mortgages outstanding in the United States, quarterly average rate on new 30-year fixed-rate mortgages and quarterly average policy rate of the Federal Reserve, first quarter of 2013 to fourth quarter of 2024" code=code_then_now mcp="What was the average interest rate on outstanding mortgages in the United States in each quarter from 2013 to 2024, next to the rate on new 30-year mortgages, and in which quarter was the outstanding rate lowest?" %}

**In the fourth quarter of 2023 the policy rate averaged 5.38% and the average outstanding mortgage paid 4.1%, a gap of 1.3 percentage points.** The outstanding rate had fallen to 3.8% in the first half of 2022, and the policy rate was above it in all eight quarters of 2023 and 2024.

In January 1981 the gap had been 9.1 points, and a gap of about a seventh of that was still enough to close banks. Silicon Valley Bank had put its deposits into mortgage securities at low fixed rates, and it failed in March 2023. That there were only a few such cases has to do with who held the loans. In 1980 half of all home mortgages sat with lenders that owned little else and paid for them with deposits. By 2023 most mortgages had been packaged into securities and were spread over banks, funds, foreign investors and the Federal Reserve itself, so no single industry carried them the way the thrifts had.

For a lender with long fixed-rate assets I would put two series next to each other, as the first chart does: what the existing book pays and what its funding costs, both as averages over the whole book, because the rate on new business says little about either. Next to that I would look at what happens to a lender once that margin is below zero. The rate loss of the thrifts had largely healed by 1986. The bill of $152.9 billion came after years in which insolvent lenders were kept open and grew on insured deposits.

### Data and method

**Source:** Freddie Mac's weekly [rate on 30-year fixed-rate mortgages](https://www.freddiemac.com/pmms){:target="_blank"}, April 1971 to December 1995. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements for the United States, 1971 to 1995 and 2013 to 2024. The OECD's quarterly analytical house price indicators for the United States, nominal and real, 1975 to 1995. The National Mortgage Database of the Federal Housing Finance Agency, first quarter of 2013 to fourth quarter of 2024. The counts of thrifts, their assets, the failures and the cost come from the FDIC study and the Federal Reserve's history essay listed under Further reading.

**How the series is built:** Freddie Mac surveys lenders each week on the rate they offer on a new 30-year fixed-rate home loan. The policy rate in the BIS series is the federal funds rate itself until 2008 and the middle of its target range after that. The OECD's real house price index is the nominal index divided by the deflator of consumer spending. The outstanding mortgage rate is the average contract rate of all home loans in the database at the end of a quarter.

**What I did to it:** I averaged the weekly mortgage rate and the daily federal funds rate per month, and the daily policy rate of 2013 to 2024 per quarter. The eight-year average is the mean of the monthly mortgage rate over the previous 96 months, or over the months since April 1971 before March 1979. The margin is that average minus the federal funds rate. The loan value discounts the remaining level payments of a 30-year loan at 8.72% at each month's rate on new loans and divides by the outstanding balance. House prices are rebased to the first quarter of 1979.

**Limits:** the eight-year average is a stand-in for a thrift's mortgage book and not the yield any thrift reported, and the federal funds rate was above what thrifts paid on deposits while Regulation Q held. The loan value assumes no early repayment, which overstates the loss. The national house price index hides the regional falls, in Texas above all. Which part of the final cost goes back to the rate loss is not something these series can settle.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Timothy Curry and Lynn Shibut, "[The Cost of the Savings and Loan Crisis: Truth and Consequences](https://www.fdic.gov/analysis/archived-research/banking-review/br2000v13n2.pdf){:target="_blank"}" (FDIC Banking Review, volume 13, number 2, December 2000), the source for the 1,043 failures, their assets per year and the cost of $152.9 billion. Kenneth J. Robinson, "[Savings and Loan Crisis](https://www.federalreservehistory.org/essays/savings-and-loan-crisis){:target="_blank"}" (Federal Reserve History, November 2013), for the size of the industry in 1980, the insurance fund in 1983, the growth of 1982 to 1985 and Texas.

{% include ft-charts-script.html %}
