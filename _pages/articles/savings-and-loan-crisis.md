---
title: "The Savings and Loan Crisis Explained: 1,043 Failures"
seo_title: "The Savings and Loan Crisis Explained: 1,043 Failures"
date: 2031-09-09 15:00:00 +0200
last_modified_at: 2029-11-06
permalink: /articles/savings-and-loan-crisis
excerpt: "In 1981 short-term money cost the savings and loans more than their old home loans earned. The real bill came years later, after the government let them stay open to try to grow out of the problem."
description: "The savings and loan crisis explained with data: old mortgages paid 8.6% while short money cost 16.4% in 1981, and 1,043 thrifts failed at a cost of $153 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When interest rates soared around 1980, the lenders that financed America's homes were broke on paper. What happened while Washington waited for them to recover turned out far more expensive."
cover:
  image: /assets/images/articles/savings-and-loan-crisis/cover.jpg
  alt: "President Ronald Reagan sits at a wooden desk in the White House Rose Garden and signs a bill, with men in grey suits standing close behind him."
  credit: "President Reagan signs the Garn-St Germain Depository Institutions Act in the Rose Garden, 15 October 1982, White House Photographic Office, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:President_Ronald_Reagan_at_The_Signing_Ceremony_for_H_R_6267_The_Depository_Institutions_Amendments_Act_of_1982_with_Jake_Garn_Chalmers_Wylie_Don_Regan_Samuel_Pierce_Fernard_St_Germ_-_DPLA_-_8be10149665b433959bfb95e56f5666d.jpg"
  position: "50% 40%"
  creator: "White House Photographic Office"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of the 1970s prices in America were rising by more than a tenth a year, and in the autumn of 1979 the Federal Reserve under its new chairman, Paul Volcker, set out to stop it by letting interest rates go wherever they had to. For most of the country that meant expensive loans and a deep recession, and for one kind of lender the start of a slow collapse. The savings and loan associations had lent the savings of ordinary Americans out as home loans for thirty years at a fixed rate, and when the price of money rose they had no way to follow it.

The collapse took most of a decade. By 1995 more than a thousand of these lenders had failed. How did a problem with interest rates in 1981 become a bill for taxpayers ten years later? The order of events is worth knowing, because any lender that pays for long fixed-rate loans with short-term money carries the same risk. I follow it in Freddie Mac's mortgage rates, the federal funds rate and the OECD's house prices, from the 1970s to 1995.

## Lenders Built for a World of Steady Rates

Savings and loans, also called thrifts, existed to finance houses. Neighbours put their savings in, and the association lent the money to members who wanted to buy a home. By 1980 there were almost 4,000 of them, and they held about half of all home mortgages in the country.[^fed] The business worked as long as rates were steady. Deposits could be taken out at short notice, the loans ran for thirty years, and for decades the federal government also capped what a thrift could pay its savers under a rule known as Regulation Q, which kept its costs low.

What such a lender earns in a given year depends on the years in which its loans were made. I take the average rate on new 30-year mortgages over the previous eight years as a stand-in for that, and the federal funds rate, the rate at which banks lend to each other overnight, as the price of short money, meaning money borrowed for a short time. Inflation pushed short-term rates up long before the income from the old loans could catch up:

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

**From late 1978 until the summer of 1982 short money cost more than the old home loans paid in almost every month.** At the worst point, in January 1981, the gap was about nine percentage points.

The thrifts could not get out of it. New mortgages paid far more by then, but a lender whose money was tied up in loans of the mid-1970s had little left to lend at the new rate. The savers did not wait either. With the rate on deposits capped, they moved their money to places that paid the market rate. In 1980 Congress started to phase out the ceilings. That kept the deposits in, but from then on the thrifts had to pay what everyone else paid.

## A Loss That Never Showed in the Books

In a year in which the old loans earn less than the deposits cost, the lender makes a loss. The larger damage was to what the loans were worth, because the low rate was fixed for the rest of their life. Someone who buys a loan pays for its remaining payments, valued at the rate a new loan would earn, so an old low-rate loan is worth less when rates are higher. A loan made in early 1977, when new mortgages paid under 9%, shows what that did as rates rose:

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

**By the autumn of 1981 the remaining payments on that loan were worth only about half of what the borrower still owed.**

None of this showed in the accounts, where a loan stays on the books at the amount owed on it. Valued at what a buyer would pay, the industry's mortgages were worth far less than its books said, and according to the Federal Reserve's history of the episode the fall in value essentially wiped out the industry's net worth, which is what is left of everything it owns after subtracting its debts. This kind of loss can heal, though. When rates come down the old loans regain their value, and borrowers who sell their house repay in full. A lender that is insolvent, meaning it owes more than it owns, but only on paper, has to be kept open long enough for that to happen.

## Washington Chose to Wait

Rates did come down. By the late summer of 1982 the old loans paid more than short money again, and in the years after that the thrifts earned a healthy margin on their old loans. But their capital, the money of their own that absorbs losses, was gone, and the government could not afford to close them. In 1983 paying out the insured savers of the failed thrifts would have cost about four times what their insurance fund, the Federal Savings and Loan Insurance Corporation, had in reserve.[^fed]

So the thrifts stayed open, and they were given room to grow out of the hole. The limit on insured deposits had already been raised well above its old level, which let even an insolvent thrift attract money by paying a little more. Congress also allowed federally chartered thrifts to make loans other than home mortgages. It did so in two laws, and on 15 October 1982 President Reagan signed the second, the Garn-St Germain Act, in the Rose Garden. Capital rules were loosened as well, by law and by the regulators.

**Between 1982 and 1985 the thrifts grew more than twice as fast as the banks, with deposits the government had insured.** The Federal Reserve's history calls the strategy "go for broke".[^fed] A thrift with nothing left to lose had every reason to take large risks, since a win would save it and a loss would land on the insurance fund. These open but insolvent lenders became known as zombies.

## The Losses Came From the New Lending

Much of the new money went into commercial property and land, and a large part of it in Texas. When the price of oil collapsed in 1986, [as it did again after June 2014](/articles/oil-price-crash-2014), the Texan economy went with it, and so did the office blocks and housing schemes the thrifts had financed. Across the country, ordinary homes kept their price in dollars:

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

**A lender with ordinary home loans spread over the country did not lose its capital on them.** The losses were where the growth had been. Texas was the centre of the collapse: in 1988, the year with the most failures under the insurance fund, more than four in ten of the thrifts that failed were Texan. In 1987 the fund found it cheaper to burn down unfinished condominiums a failed Texas thrift had financed than to sell them.[^fed]

By then the insurance fund was itself out of money. In August 1989 Congress abolished it and set up the Resolution Trust Corporation, paid for by taxpayers, to close or sell the thrifts that were left. It closed its doors at the end of 1995. Over the ten years to the end of 1995 the closures cost about $153 billion, and taxpayers paid most of it.[^fdic]

The data can't tell how much of that bill goes back to the rates of 1981 and how much to the lending that came after. It does show the order. The rate loss came first. The losses on new lending came later, at lenders that had none of their own money left to lose. That the second followed from the first is my reading; the data shows the timing, not the cause.

## Then and Now: Old Mortgages Paid Less Than Short Money Again in 2023

Forty years later the same squeeze returned, and this time it can be measured directly. The Federal Housing Finance Agency publishes the average rate American homeowners pay on all their mortgages. Many of them had locked in a rate of around 3% in 2020 and 2021, when borrowing was cheap during the pandemic. Then inflation came back and the Federal Reserve raised its rate faster than it had in decades:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="2013-01-01", end_date="2025-12-31")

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
since_2013 = chart.loc["2013Q1":"2025Q4"]
chart = chart.loc["2013Q1":"2024Q4"]

margin = chart["Outstanding mortgages"] - chart["Policy rate"]
widest = margin.agg(["min", "idxmin"])
quarters_below_zero = margin[margin < 0].index
end_of_2025 = since_2013.loc["2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="snl-then-now" src="/assets/data/article-charts.json" label="Average rate on mortgages outstanding in the United States, quarterly average rate on new 30-year fixed-rate mortgages and quarterly average policy rate of the Federal Reserve, first quarter of 2013 to fourth quarter of 2024 and of 2025" code=code_then_now mcp="What was the average interest rate on outstanding mortgages in the United States in each quarter from 2013 to 2025, next to the rate on new 30-year mortgages, and in which quarter was the outstanding rate lowest?" %}

**At its widest the gap was a little over one percentage point, about a seventh of the gap of 1981.**

Even that was enough to close banks. Silicon Valley Bank had put much of its deposits into mortgage securities and government bonds at low fixed rates, and when its depositors rushed to take their money out in March 2023 it failed within days.[^svb] There were only a few such cases, and the reason lies in who held the loans. In 1980 half of all home mortgages sat with lenders that owned little else and paid for them with deposits. By 2023 most mortgages had been packaged into securities and spread over banks, funds, foreign investors and the Federal Reserve itself, so no single industry carried them the way the thrifts had. The gap closed again as the Federal Reserve lowered its rate. In the fourth quarter of 2025 the average outstanding mortgage paid 4.4% and the policy rate averaged 3.9%.

For a lender with long fixed-rate loans I would watch two things side by side: what all its existing loans pay on average and what its funding costs on average, because the rate on new business says little about either. Next to that I would look at what happens to a lender once its loans pay less than its funding costs.

[^fed]: [Kenneth J. Robinson, Savings and Loan Crisis, Federal Reserve History (2013)](https://www.federalreservehistory.org/essays/savings-and-loan-crisis){:target="_blank"}
[^fdic]: [Timothy Curry and Lynn Shibut, The Cost of the Savings and Loan Crisis, FDIC Banking Review (2000)](https://www.fdic.gov/analysis/archived-research/banking-review/br2000v13n2.pdf){:target="_blank"}
[^svb]: [Federal Reserve, Review of the Supervision and Regulation of Silicon Valley Bank (April 2023)](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf){:target="_blank"}

### Data and method

**Source:** Freddie Mac's weekly [rate on 30-year fixed-rate mortgages](https://www.freddiemac.com/pmms){:target="_blank"}, April 1971 to December 1995. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements for the United States, 1971 to 1995 and 2013 to 2025. The OECD's quarterly analytical house price indicators for the United States, nominal and real, 1975 to 1995. The National Mortgage Database of the Federal Housing Finance Agency, first quarter of 2013 to fourth quarter of 2025. The counts of thrifts, their assets, the failures and the cost come from the FDIC study and the Federal Reserve's history essay listed under Further reading.

**How the series is built:** Freddie Mac surveys lenders each week on the rate they offer on a new 30-year fixed-rate home loan. The policy rate in the BIS series is the federal funds rate itself until 2008 and the middle of its target range after that. The OECD's real house price index is the nominal index divided by the deflator of consumer spending. The outstanding mortgage rate is the average contract rate of all home loans in the database at the end of a quarter.

**What I did to it:** I averaged the weekly mortgage rate and the daily federal funds rate per month, and the daily policy rate of 2013 to 2025 per quarter. The eight-year average is the mean of the monthly mortgage rate over the previous 96 months, or over the months since April 1971 before March 1979. The margin is that average minus the federal funds rate. The loan value discounts the remaining level payments of a 30-year loan at 8.72% at each month's rate on new loans and divides by the outstanding balance. House prices are rebased to the first quarter of 1979.

**Limits:** the eight-year average is a stand-in for a thrift's mortgage book and not the yield any thrift reported, and the federal funds rate was above what thrifts paid on deposits while Regulation Q held. The loan value assumes no early repayment, which overstates the loss. The national house price index hides the regional falls, in Texas above all. Which part of the final cost goes back to the rate loss is not something these series can settle.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Timothy Curry and Lynn Shibut, "[The Cost of the Savings and Loan Crisis: Truth and Consequences](https://www.fdic.gov/analysis/archived-research/banking-review/br2000v13n2.pdf){:target="_blank"}" (FDIC Banking Review, volume 13, number 2, December 2000), the source for the 1,043 failures, their assets per year and the cost of $152.9 billion. Kenneth J. Robinson, "[Savings and Loan Crisis](https://www.federalreservehistory.org/essays/savings-and-loan-crisis){:target="_blank"}" (Federal Reserve History, November 2013), for the size of the industry in 1980, the insurance fund in 1983, the growth of 1982 to 1985 and Texas.

{% include ft-charts-script.html %}
