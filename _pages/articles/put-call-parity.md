---
title: "Put-Call Parity Tested: Same Payoff, a Gap on Roll Days"
seo_title: "Put-Call Parity Tested: Covered Calls and Put Writing, 2002 to 2025"
date: 2037-06-23 15:00:00 +0200
last_modified_at: 2037-06-23
permalink: /articles/put-call-parity
excerpt: "By put-call parity, a covered call and a sold put backed by cash pay the same. From 2002 to 2025 Cboe's S&P 500 indices of the two were within a point of each other in nine of ten months, and the put index's lead of 1.2 points a year came on roll days."
description: "Put-call parity tested on Cboe's S&P 500 BuyWrite (BXM) and PutWrite (PUT) indices, 2002 to 2025: nearly the same monthly returns, and a gap on roll days."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Owning the index and selling a call pays the same as selling a put and keeping the cash, so the two should earn the same. I tested that on 24 years of traded S&P 500 options."
key_points:
  - "From 2002 to 2025 Cboe's S&P 500 index of covered calls and its index of sold puts were less than one percentage point apart in nine of every ten monthly option cycles."
  - "The put index earned about 1.2 percentage points a year more, 7.2% against 5.9%, and that lead came on the one day a month when both indices roll their options."
  - "Most of the lead came from 2007 to 2012. From 2013 to 2025 it was about half a point a year, which could simply be chance."
cover:
  image: /assets/images/articles/put-call-parity/cover.jpg
  alt: "A painting of two women in white lace ruffs and embroidered gowns sitting up side by side in bed, almost identical, each holding a swaddled baby in red."
  credit: "The Cholmondeley Ladies, British School, about 1600 to 1610, public domain (Tate, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:British_School_17th_century_-_The_Cholmondeley_Ladies_-_Google_Art_Project.jpg"
  position: "50% 30%"
  creator: "Unknown artist, British School"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put into Cboe's S&P 500 PutWrite index in March 2002 grew to about $5.20 by the end of 2025. The same dollar in its BuyWrite index grew to about $3.90. The first index sells a put on the S&P 500 every month and keeps cash to cover it, and the second owns the S&P 500 and sells a call on it.

By the textbook these are the same trade. Put-call parity says a covered call and a sold put backed by cash pay the same at expiry, so they should cost the same and earn the same. If they don't, a trader can buy the cheap one, sell the dear one and lock in a riskless profit. Did the two indices earn the same? Month by month they almost did. In nine of every ten monthly cycles their returns were less than one percentage point apart. The put index's lead of about 1.2 points a year came on the one day a month when both indices swap their old options for new ones. That is the day the two are built differently: for a few hours one holds the shares and the other only its bills.

This matters to anyone who compares a covered call fund with a put writing fund, or reads a backtest of one against the other. The test covers Cboe's two benchmark indices, which are built from options at the prices they really traded at, from March 2002 to December 2025. It doesn't test single option quotes, and the indices have no trading costs.

## A Covered Call and a Sold Put Pay the Same

A covered call owns the S&P 500 and sells a call at a strike near the index. At expiry it holds the index, but never worth more than the strike: every gain above it goes to the buyer of the call. A sold put keeps cash equal to the strike and pays out whatever the index ends below it. At expiry that is also the index, capped at the strike. Hans Stoll set out in 1969 why this fixes the price of a put once the call, the share and the interest rate are known.[^stoll] In the form it is usually written in, a call minus a put at the same strike equals the share, less its dividends, minus the present value of the strike. Avraham Kamara and Thomas Miller tested it on options that can only be exercised at expiry, and found breaks much less frequent and smaller than earlier studies had, which reflected the risk of having to trade at once.[^km]

Cboe runs an index of each trade. The BuyWrite index (BXM) holds the S&P 500 with its dividends and sells a one-month call each month, and the PutWrite index (PUT) sells a one-month put and holds Treasury bills worth the strike.[^cboebxm][^cboeput] Both use the prices at which the options really traded. Over the 24 years they stayed close, and both fell well behind the index:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# Cboe's S&P 500 BuyWrite (BXM) and PutWrite (PUT) indices
economics = Economics(start_date="2002-03-22", end_date="2025-12-31")
indices = economics.get_cboe_strategy_index(index=["BXM", "PUT"])
indices.index = pd.to_datetime(indices.index.astype(str))

# the S&P 500 with dividends, and the PUT index before Cboe's daily history of it starts in 2007
toolkit = Toolkit(["^PUT", "^SP500TR"], api_key=API_KEY, start_date="2002-03-22", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = pd.DataFrame({
    "S&P 500": prices["^SP500TR"],
    "Put writing": pd.concat([prices["^PUT"].loc[:"2006-12-31"], indices["PUT"].loc["2007-01-01":]]),
    "Covered calls": indices["BXM"],
}).dropna()

# the value of $1 invested on 22 March 2002, at month ends
growth = data.resample("ME").last()
growth.iloc[0] = data.iloc[0]
growth = growth / data.iloc[0]
```
{% endcapture %}
{% include ft-chart.html id="pcp-growth" src="/assets/data/article-charts.json" label="Growth of $1 in Cboe's S&P 500 PutWrite and BuyWrite indices and in the S&P 500 with dividends, 2002 to 2025" code=code_growth mcp="Using Cboe's S&P 500 BuyWrite index BXM and PutWrite index PUT and the S&P 500 total return index ^SP500TR, what was $1 invested on 22 March 2002 worth at each month end to December 2025, and what did each return a year?" %}

**Over almost 24 years the put writing index returned 7.2% a year and the covered call index 5.9%, against 9.9% for the S&P 500.**

That both earned less than the index, with smaller swings, is what the textbook expects. Whoever sells an option on the index gives away its best months for a premium, takes less risk and should expect less return, which is what [the test of covered calls](/articles/covered-call-returns) found over 36 years. The question here is the gap between the two indices: parity says it should be close to zero.

## Month by Month the Two Moved Almost as One

The cleanest comparison is one option cycle at a time, from one monthly expiry to the next, when both indices start with a fresh option. If parity holds, the covered call and the sold put should end each cycle with about the same return. Most cycles ended close to level, and the larger gaps went both ways:

{% capture code_cycles %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="2002-03-22", end_date="2025-12-31")
indices = economics.get_cboe_strategy_index(index=["BXM", "PUT"])
indices.index = pd.to_datetime(indices.index.astype(str))

toolkit = Toolkit(["^PUT"], api_key=API_KEY, start_date="2002-03-22", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
put_before_2007 = toolkit.get_historical_data()["Close"]
put_before_2007.index = pd.to_datetime(put_before_2007.index.astype(str))

data = pd.DataFrame({
    "BXM": indices["BXM"],
    "PUT": pd.concat([put_before_2007.loc[:"2006-12-31"].squeeze(), indices["PUT"].loc["2007-01-01":]]),
}).dropna()

# the roll dates: the last trading day on or before the third Friday of each month
rolls = []
for month in pd.period_range("2002-04", "2025-12", freq="M"):
    day = pd.Timestamp(month.year, month.month, 1)
    day += pd.Timedelta(days=(4 - day.weekday()) % 7 + 14)
    rolls.append(data.index[data.index <= day][-1])

cycles = data.loc[rolls].pct_change().dropna()
gap = cycles["PUT"] - cycles["BXM"]
within_one_point = (gap.abs() < 0.01).mean()
```
{% endcapture %}
{% include ft-chart.html id="pcp-cycles" src="/assets/data/article-charts.json" label="Return of Cboe's S&P 500 PutWrite index minus its BuyWrite index in each monthly option cycle, April 2002 to December 2025" code=code_cycles mcp="Using Cboe's S&P 500 BuyWrite index BXM and PutWrite index PUT from April 2002 to December 2025, what was the return of each from one monthly option expiry to the next, the difference between the two in each cycle, and the share of cycles in which they were less than one percentage point apart?" %}

**In nine of every ten monthly cycles the two returns were less than one percentage point apart.**

Their cycle returns moved together almost perfectly, with a correlation of 0.98 on a scale where 1 means they always move together. In the cycle that ended in the week Lehman Brothers collapsed, in September 2008, the put index came out about two points ahead. In December 2024 the covered call index was about two points ahead. Months like these were rare.

The interest rate is a second check. The put index earns interest on its Treasury bills and the covered call index does not, so if call prices left the interest out, the put index would pull ahead by the bill rate every year, and it didn't. In the cycles that began with the bill rate above 2%, the put index's lead was no larger than in the years of rates near zero after 2008, so the interest that parity puts into the call price was there.

## The Put Index's Lead Came on Roll Days

Small as the monthly gaps were, they leaned one way. Over all 284 cycles the put index earned about 1.2 points a year more, too much to be simply chance. Splitting the days shows where it came from. On the third Friday of each month the expiring options settle at the morning's opening prices, usually before 11 a.m., and the new option is sold at its average traded price later in the day.[^cboeput] In those hours the put index holds only its bills, while the covered call index holds the shares with no call sold against them.[^cboebxm] The lead was built on those days:

{% capture code_roll %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="2002-03-22", end_date="2025-12-31")
indices = economics.get_cboe_strategy_index(index=["BXM", "PUT"])
indices.index = pd.to_datetime(indices.index.astype(str))

toolkit = Toolkit(["^PUT"], api_key=API_KEY, start_date="2002-03-22", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
put_before_2007 = toolkit.get_historical_data()["Close"]
put_before_2007.index = pd.to_datetime(put_before_2007.index.astype(str))

data = pd.DataFrame({
    "BXM": indices["BXM"],
    "PUT": pd.concat([put_before_2007.loc[:"2006-12-31"].squeeze(), indices["PUT"].loc["2007-01-01":]]),
}).dropna()

rolls = []
for month in pd.period_range("2002-04", "2025-12", freq="M"):
    day = pd.Timestamp(month.year, month.month, 1)
    day += pd.Timedelta(days=(4 - day.weekday()) % 7 + 14)
    rolls.append(data.index[data.index <= day][-1])

# the daily gap in log returns, added up on roll days and on all other days
daily = np.log(data).diff().dropna()
gap = daily["PUT"] - daily["BXM"]
on_roll = gap.index.isin(rolls)

lead = pd.DataFrame({
    "All days": gap.cumsum(),
    "Roll days": gap.where(on_roll, 0).cumsum(),
    "Other days": gap.where(~on_roll, 0).cumsum(),
})
lead = np.exp(lead.resample("ME").last()) - 1
```
{% endcapture %}
{% include ft-chart.html id="pcp-roll" src="/assets/data/article-charts.json" label="Cumulative lead of Cboe's S&P 500 PutWrite index over its BuyWrite index, on monthly roll days and on all other days, 2002 to 2025" code=code_roll mcp="Using the daily closes of Cboe's S&P 500 BuyWrite index BXM and PutWrite index PUT from 22 March 2002 to 31 December 2025, what is the cumulative difference between their daily returns on the monthly option roll days, the last trading day on or before each third Friday, and on all other days?" %}

**On the roll days the put index gained about 1.7 points a year on the covered call index, and on all other days it lost about half a point.**

The half point lost on other days could simply be chance, so the whole lead sits on the roll days. Roni Israelov traced it to the hours between the settlement and the new sale, about four a month, when the put index is out of the market and the covered call index fully in it.[^isr] He found that the S&P 500 fell on average on expiry mornings, which the covered call index took in full and the put index missed. Daily closes can't show those hours, but they fit: on roll days when the S&P 500 fell between the open and the close, the put index came out about a third of a point ahead, and when it rose the two ended about level. Most of the average lead lies in hours that daily data doesn't cover, so I lean on his measurement for it. On ordinary days, when traders can test parity every hour, neither index pulled ahead.

## Most of the Lead Came Before 2013

The put index's lead was not spread evenly over the years. It was largest from 2007 to 2012, the years of the financial crisis and the euro crisis, when options were dear. From 2013 to 2025 it shrank to about half a point a year:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

economics = Economics(start_date="2002-03-22", end_date="2025-12-31")
indices = economics.get_cboe_strategy_index(index=["BXM", "PUT"])
indices.index = pd.to_datetime(indices.index.astype(str))

toolkit = Toolkit(["^PUT", "^IRX"], api_key=API_KEY, start_date="2002-03-22", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
prices = toolkit.get_historical_data()["Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

data = pd.DataFrame({
    "BXM": indices["BXM"],
    "PUT": pd.concat([prices["^PUT"].loc[:"2006-12-31"], indices["PUT"].loc["2007-01-01":]]),
}).dropna()
bill = prices["^IRX"].reindex(data.index).ffill() / 100

rolls = []
for month in pd.period_range("2002-04", "2025-12", freq="M"):
    day = pd.Timestamp(month.year, month.month, 1)
    day += pd.Timedelta(days=(4 - day.weekday()) % 7 + 14)
    rolls.append(data.index[data.index <= day][-1])

cycles = data.loc[rolls].pct_change().dropna()
gap = cycles["PUT"] - cycles["BXM"]
bill_at_start = bill.loc[rolls].shift(1).reindex(gap.index)
ordered = gap.sort_values()

checks = pd.Series({
    "All cycles, 2002 to 2025": gap.mean() * 12,
    "2002 to 2006": gap.loc["2002":"2006"].mean() * 12,
    "2007 to 2012": gap.loc["2007":"2012"].mean() * 12,
    "2013 to 2025": gap.loc["2013":"2025"].mean() * 12,
    "Without the 10 largest gaps either way": ordered.iloc[10:-10].mean() * 12,
    "Bill rate above 2%": gap[bill_at_start > 0.02].mean() * 12,
    "Bill rate below 0.5%": gap[bill_at_start < 0.005].mean() * 12,
})
```
{% endcapture %}
{% include ft-chart.html id="pcp-checks" src="/assets/data/article-charts.json" label="Lead of Cboe's S&P 500 PutWrite index over its BuyWrite index a year, by period, without the largest gaps and by Treasury bill rate, 2002 to 2025" code=code_checks mcp="Using Cboe's S&P 500 BuyWrite index BXM and PutWrite index PUT and the 13-week Treasury bill rate ^IRX from April 2002 to December 2025, what was the average difference between the two indices' returns per monthly option cycle, times 12, for 2002 to 2006, 2007 to 2012 and 2013 to 2025, without the ten largest gaps in either direction, and in cycles that began with the bill rate above 2 and below 0.5?" %}

**From 2013 to 2025 the put index led by about half a point a year, a gap that could simply be chance.**

A few extreme months don't make the lead. Without the ten largest gaps in either direction it stays at about 1.3 points a year. But it does depend on the years. Someone who compared the two indices up to 2012 would have seen a lead of almost 3 points a year in the crisis years and might have expected it to last, and from 2013 it mostly didn't.

The strikes are a second trap. The covered call index sells the call nearest at or above the index, and the put index the put nearest at or below it, so the two never sell exactly the same strike. Parity holds for the same strike, so the two indices can only be close, not equal. The gaps are small because the strikes are a few points apart on an index in the thousands.

Next to that, both indices are calculated without commissions, fees or the spread between bid and ask, and a fund that follows either one earns less. A difference of a point a year between two indices can disappear in the gap between two funds' fees and trading.

## What This Means for Comparing Option-Selling Funds

From 2002 to 2025 put-call parity held up well in Cboe's S&P 500 indices of covered calls and of sold puts. They moved together month after month, the interest that parity puts into the call price was there, and the one lasting difference came on the day the two indices roll their options, in the hours when one holds shares and the other cash. For a portfolio manager choosing between a covered call fund and a put writing fund on the same index, that makes them close to the same exposure. The choice comes down to costs, taxes and how each fund rolls its options, and a backtest that shows put writing ahead of covered calls is mostly showing what happened on roll days. What would change this reading is a lead for one side on the days without a roll that is too large to be chance, or a lead that grows with the interest rate, and neither showed up in these 24 years.

[^stoll]: [Hans R. Stoll, The Relationship Between Put and Call Option Prices, Journal of Finance, 1969](https://doi.org/10.1111/j.1540-6261.1969.tb01694.x){:target="_blank"}
[^km]: [Avraham Kamara and Thomas W. Miller Jr., Daily and Intradaily Tests of European Put-Call Parity, Journal of Financial and Quantitative Analysis, 1995](https://doi.org/10.2307/2331275){:target="_blank"}
[^cboebxm]: [Cboe Global Indices, Cboe BuyWrite Indices: Methodology](https://cdn.cboe.com/api/global/us_indices/governance/BXM_Methodology.pdf){:target="_blank"}
[^cboeput]: [Cboe Global Indices, Cboe S&P 500 PutWrite Indices: Methodology](https://cdn.cboe.com/api/global/us_indices/governance/Cboe_SP_500_PutWrite_Indices_Methodology.pdf){:target="_blank"}
[^isr]: [Roni Israelov, PutWrite versus BuyWrite: Yes, Put-Call Parity Holds Here Too, SSRN working paper, 2017](https://doi.org/10.2139/ssrn.2894610){:target="_blank"}

### Data and method

**Source:** Cboe's S&P 500 BuyWrite Index (BXM) from 22 March 2002, its launch date and the start of Cboe's daily history of it, and its S&P 500 PutWrite Index (PUT) from January 2007, launched on 20 June 2007 with earlier values calculated back by Cboe, both from Cboe's daily history files; PUT from March 2002 to December 2006 (^PUT), the S&P 500 Total Return index (^SP500TR), the S&P 500's daily open and close (^GSPC) and the 13-week Treasury bill rate (^IRX) via Yahoo Finance. Data to 31 December 2025.

**How the series is built:** BXM holds the S&P 500 with dividends and sells a one-month call with the strike nearest at or above the index, PUT sells a one-month put with the strike nearest at or below the index and holds one-month and three-month Treasury bills worth the strike. Both roll on the third Friday of each month (the business day before when it is a holiday): the old option settles at the Special Opening Quotation of the S&P 500, built from the opening prices of its shares, and the new one is sold at its average traded price from 11:30 a.m. Eastern time. A cycle runs from the last trading day on or before one third Friday to the next, 284 cycles from April 2002 to December 2025; the roll days are those 285 days.

**What I did to it:** the Yahoo Finance values of PUT before 2007 match Cboe's own published values on the days Cboe has them to within about half a percent. Returns a year are the average cycle difference times 12; the split by day adds up the daily differences in log returns on the days both indices have a close. Roll days with a stale opening price of the S&P 500 (the open equal to the previous close: 61 of the 285, 51 of them before 2007) are left out of the comparison of days on which the index fell or rose after the open, so that check mostly covers 2007 to 2025. The bill rate of a cycle is the rate on the roll day it starts. Averages are compared with a t-value, and I call a difference too large to be chance from a t-value of about 2; the values are in the charts' notes.

**Limits:** two indices built from traded prices, not a test of individual option quotes against each other, and without trading costs. The strikes of the two indices differ by a few index points, so parity makes them close, not equal. Daily closes don't show the hours between the settlement and the new sale, so part of the roll-day lead is left unexplained.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches Cboe's indices, the S&P 500 and the bill rate. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert E. Whaley, [Return and Risk of CBOE Buy Write Monthly Index](https://doi.org/10.3905/jod.2002.319194){:target="_blank"} (Journal of Derivatives, 2002), the paper that came with the launch of BXM, and [the test of covered calls on the S&P 500](/articles/covered-call-returns), on what the calls gave up against simply holding fewer shares.

{% include ft-charts-script.html %}
