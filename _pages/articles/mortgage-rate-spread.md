---
title: "Mortgage Rate Spread: What US Borrowers Paid Over Treasuries"
seo_title: "Mortgage Rate Spread Over the 10-Year Treasury, 1971 to 2025"
date: 2035-07-24 15:00:00 +0200
last_modified_at: 2035-07-24
permalink: /articles/mortgage-rate-spread
excerpt: "From 1971 to 2025 a US 30-year mortgage cost about 1.75 percentage points more than the 10-year Treasury. The gap was wider in years when bond yields swung, and from 2022 it stayed above 2 points for almost four years, the longest such spell over the 10-year."
description: "Mortgage rate spread over the 10-year Treasury, 1971 to 2025: about 1.75 points on average, wider when yields swung, above 2 points from 2022 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "A US home buyer borrows for 30 years, but the rate is set by the 10-year Treasury plus a gap. Theory says that gap pays for the right to repay early, so it should widen when rates swing. I checked it against 55 years of data."
key_points:
  - "From April 1971 to December 2025 the 30-year fixed mortgage rate was on average about 1.75 percentage points above the 10-year Treasury yield."
  - "The gap was wider when bond yields swung: about 1.5 points in the calmest fifth of months and more than 2 points in the most volatile fifth."
  - "Measured over the 10-year yield, the gap stayed above 2 points for 46 months from March 2022, the longest such spell since 1971, and in 2025 it stayed wide while yields had calmed down."
cover:
  image: /assets/images/articles/mortgage-rate-spread/cover.jpg
  alt: "Aerial colour photograph of a new housing development, with rows of finished houses and empty graded lots along curving streets, next to a highway running through bare hills."
  credit: "Charles O'Rear, Aerial of a new housing development, June 1975, Environmental Protection Agency (Documerica), public domain (U.S. National Archives, Wikimedia Commons, cropped and colour corrected)"
  link: "https://commons.wikimedia.org/wiki/File:AERIAL_OF_A_NEW_HOUSING_DEVELOPMENT._SOME_84_PERCENT_OF_THE_RESIDENTS_IN_THE_STATE_LIVE_WITHIN_30_MILES_OF_THE_COAST..._-_NARA_-_557461.jpg"
  position: "50% 50%"
  creator: "Charles O'Rear"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 2025 a US home buyer with good credit paid on average 6.2% a year for a 30-year fixed-rate mortgage, while the US government paid 4.1% to borrow for ten years. The gap of 2.1 percentage points was wider than its average of about 1.75 points from 1971 to 2025.

What does a mortgage borrower pay for above the government's rate, and does that gap behave the way theory says it should? Theory says it pays for the borrower's right to repay the loan early, which is worth more when rates swing. The data mostly agrees, as the gap was wider in the years when bond yields swung the most. But from 2022 the gap over the 10-year stayed wide for almost four years, the longest such spell since 1971, and in 2025 it stayed wide while yields had calmed down. That matters for anyone who forecasts mortgage rates from Treasury yields, because a fixed gap is the usual assumption. I use Freddie Mac's weekly survey of mortgage rates from April 1971 and the 10-year Treasury yield, up to December 2025.

## A Mortgage Is a Bond the Borrower Can Repay Early

A 30-year mortgage rarely lasts 30 years. People move, and when rates fall they refinance, so the lender gets its money back exactly when it can only lend it out again at a lower rate. In effect the borrower holds an option to repay early, and the lender, or the investor who buys the loan in a mortgage-backed security, wants to be paid for having sold it.

Most US mortgages end up in securities guaranteed by Fannie Mae, Freddie Mac or Ginnie Mae. Their buyers carry no risk of the individual loan defaulting and face only interest rate and prepayment risk, as Andreas Fuster and his co-authors put it in the New York Fed's Economic Policy Review.[^fuster] Next to the option, the borrower pays the fee for that guarantee and the margin of the lender who makes the loan, which the same paper tracks separately. The 10-year Treasury is the usual benchmark, since most mortgages are repaid long before their 30 years are up.

The mortgage rate followed the 10-year yield closely for 55 years, from more than 18% in the autumn of 1981 to below 3% in 2021:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

# the mortgage rate comes from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1971-01-01", end_date="2025-12-31")

# Freddie Mac's weekly 30-year fixed rate, averaged per month
weekly = economics.get_mortgage_rate_30_year()["United States"]
mortgage = weekly.groupby(weekly.index.asfreq("M")).mean()

# the 10-year Treasury yield, monthly average
treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]

mortgage.index = mortgage.index.astype(str)
treasury.index = treasury.index.astype(str)

spread = (mortgage - treasury).dropna()
average = spread.mean()

# the rise from the low of 2020 to the peak of 2023, split in two parts
low, high = mortgage.loc["2020-01":"2021-12"].idxmin(), mortgage.loc["2022-01":"2023-12"].idxmax()
rise_mortgage = mortgage[high] - mortgage[low]
rise_treasury = treasury[high] - treasury[low]
rise_spread = spread[high] - spread[low]
```
{% endcapture %}
{% include ft-chart.html id="msp-rates" src="/assets/data/article-charts.json" label="US 30-year mortgage rate and the 10-year Treasury yield, 1971 to 2025" code=code_rates mcp="What were the US 30-year fixed mortgage rate at the end of each month and the monthly 10-year Treasury yield from April 1971 to December 2025, and what was the average gap between them?" %}

**On average the mortgage rate was about 1.75 percentage points above the 10-year Treasury yield.** The gap was far from fixed. It was narrowest in the mid-1970s and the spring of 1984, at about half a point, and widest in 1982, just after the Federal Reserve under Paul Volcker had pushed interest rates to [record highs to break inflation](/articles/volcker-shock-1979). That year it averaged about 3 points.

Most of what borrowers felt still came from Treasury yields. From the end of 2020 to the autumn of 2023, when the Fed raised rates at the fastest pace since the early 1980s, the mortgage rate rose by about 5 percentage points. The 10-year yield carried about 4 of those and the wider gap about 1.

## The Gap Was Wider When Yields Swung

If the gap pays for an option, it should be larger when rates move a lot, because an option is worth more when its price swings. To measure the swings I take the typical change of the 10-year yield from one month to the next within a year (its standard deviation). In a calm year that was about 10 basis points, and in 1980 and 1981 it was 70 or more. Years with larger swings mostly had a wider gap:

{% capture code_swings %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

# the mortgage rate comes from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1971-01-01", end_date="2025-12-31")

weekly = economics.get_mortgage_rate_30_year()["United States"]
mortgage = weekly.groupby(weekly.index.asfreq("M")).mean()
treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]

mortgage.index = mortgage.index.astype(str)
treasury.index = treasury.index.astype(str)
spread = (mortgage - treasury).dropna()
treasury = treasury.loc[spread.index]

# per year from 1972: the average gap and the typical monthly move of the 10-year yield, in basis points
years = spread.loc["1972-01":].index.str[:4]
gap = spread.loc["1972-01":].groupby(years).mean()
swing = treasury.diff().loc["1972-01":].groupby(years).std() * 10000
correlation = gap.corr(swing)

# by month: the gap in the calmest and the most volatile fifth of months (moves over the past 12 months)
moves = treasury.diff().rolling(12).std().dropna()
fifths = pd.qcut(moves, 5, labels=False)
by_fifth = spread.loc[moves.index].groupby(fifths).mean()

# how much a gap in the widest fifth had narrowed a year later
change = spread.shift(-12) - spread
wide = spread > spread.quantile(0.8)
narrower = (change[wide].dropna() < 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="msp-vol" src="/assets/data/article-charts.json" label="Mortgage spread against the swings of the 10-year yield, 1972 to 2025" code=code_swings mcp="For each year from 1972 to 2025, what was the average gap between the US 30-year fixed mortgage rate at the end of each month and the monthly 10-year Treasury yield, and the standard deviation of the monthly changes of the 10-year yield in that year?" %}

**In the calmest fifth of months the gap averaged about 1.5 points, and in the most volatile fifth more than 2.** That is what the option view predicts, but the link is loose. A good part of it comes from the early 1980s, and without 1980 to 1982 the years line up far less neatly. A wide gap also did not last as a rule. When it was in its widest fifth, above about 2.1 points, it was narrower a year later in four cases out of five.

The years from 2022 to 2025 are the exception. The gap rose above 2 points in March 2022 and stayed there for the 46 months up to December 2025, the longest such spell since 1971. The one in the early 1980s lasted 27 months. In 2022 and 2023 yields did swing, so that fits the option view. In 2025 they had calmed down, with smaller monthly moves than in most years since 1972, yet the gap still averaged about 2.3 points. My reading is that fewer buyers wanted mortgage-backed securities after the Federal Reserve stopped adding to its holdings in 2022, but the data shows the timing, not the cause. The Fed's holdings also shrank in 2018, and that year the gap was below its average.

## Where the Spread Misleads

The first trap is the benchmark. A mortgage tends to be repaid after five to ten years, and in most months of 2022 and 2023 the yield on a 5-year Treasury was above the 10-year yield, as the [curve was inverted](/articles/yield-curve-inversion-recession). Measured against the 10-year, the gap may then look wider than the cost a lender really faced. Against the 5-year, the years from 2022 still stand out, but they are no longer the widest:

{% capture code_bench %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

# the mortgage rate comes from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1971-01-01", end_date="2025-12-31")

weekly = economics.get_mortgage_rate_30_year()["United States"]
mortgage = weekly.groupby(weekly.index.asfreq("M")).mean()
treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]

# the 5-year zero-coupon yield of the Federal Reserve Board's fitted Treasury curve, daily, averaged per month
fixedincome = FixedIncome(start_date="1971-01-01", end_date="2025-12-31")

curve = fixedincome.get_federal_reserve_yield_curve(maturity_years=[5], period="daily")
five_year = curve["5Y"].groupby(curve.index.asfreq("M")).mean()

mortgage.index = mortgage.index.astype(str)
treasury.index = treasury.index.astype(str)
five_year.index = five_year.index.astype(str)

over_ten = (mortgage - treasury).dropna()
over_five = (mortgage - five_year).reindex(over_ten.index)

# how far 2022 to 2025 was above the average of each
above_ten = over_ten.loc["2022-01":].mean() - over_ten.mean()
above_five = over_five.loc["2022-01":].mean() - over_five.mean()

# yearly averages for the chart, from 1972
yearly_ten = over_ten.loc["1972-01":].groupby(over_ten.loc["1972-01":].index.str[:4]).mean()
yearly_five = over_five.loc["1972-01":].groupby(over_five.loc["1972-01":].index.str[:4]).mean()
```
{% endcapture %}
{% include ft-chart.html id="msp-bench" src="/assets/data/article-charts.json" label="Mortgage rate over the 10-year and the 5-year Treasury yield, 1971 to 2025" code=code_bench mcp="What was the gap between the US 30-year fixed mortgage rate at the end of each month and the monthly 5-year Treasury yield of the Federal Reserve Board's fitted yield curve from April 1971 to December 2025, next to the gap over the monthly 10-year Treasury yield, and how far above their averages were both from 2022 to 2025?" %}

**Measured against the 5-year yield, the gap from 2022 to 2025 was still about half a point above its long average, against three quarters of a point for the 10-year.** So the inverted curve explains only a small part of the wide gap after 2022. But the benchmark changes which spell looks longest. Against the 5-year, the gap stayed above 2 points for ten years from 2007 to 2017, when short yields were close to zero and the curve was steep, while over the 10-year it stayed close to its average. Which spell counts as unusual depends on the maturity a lender really funds with, and the data can't settle that.

The second trap is timing. Lenders change their rates a little later than the bond market moves, and Freddie Mac's survey averages the rates of a whole week. In a month in which Treasury yields fall fast, the gap then looks wide for a while. Its two widest months, April 1980 and November 1981, were both months in which the 10-year yield fell by more than a full percentage point. Monthly extremes say more about that lag than about what the option was worth.

The third is what the rate leaves out. It is the rate for a borrower with good credit and a 20% down payment, without the points and fees paid at the start, and many borrowers paid more. Next to that, the gap is more than the lender's profit. For loans guaranteed by Fannie Mae, Freddie Mac or Ginnie Mae it pays for the option, the guarantee and the costs and margin of the lender, and hardly for the risk of default.

## What This Means for Rate and Mortgage Forecasts

A mortgage rate forecast built as the 10-year yield plus a fixed 1.75 points got the average right over 55 years, and it was close in calm markets. It was too low in the years when yields swung, and from 2022 to 2025 it was too low by about half a point to a full point for almost four years. In 2025 calmer yields were not enough to bring the gap back, which points to something other than volatility.

For a forecast or a stress scenario that means treating the gap as a variable of its own. It rises with the volatility of rates, so in a scenario with large rate moves the mortgage rate should rise by more than the Treasury yield. It also depends on who buys mortgage-backed securities, which a model based on the yield curve alone does not see. The series to watch are the gap itself, the swings of the 10-year yield and the holdings of the Fed and the banks. Over the 55 years the gap ranged from about half a point in single months of 1975 and 1984 to about 3 points over the whole of 1982, and a scenario should cover that range.

[^fuster]: [Andreas Fuster, Laurie Goodman, David Lucca, Laurel Madar, Linsey Molloy and Paul Willen, The Rising Gap between Primary and Secondary Mortgage Rates, Federal Reserve Bank of New York Economic Policy Review, December 2013](https://www.newyorkfed.org/medialibrary/media/research/epr/2013/1113fust.pdf){:target="_blank"}

### Data and method

**Source:** [Freddie Mac's Primary Mortgage Market Survey](https://www.freddiemac.com/pmms){:target="_blank"}, the weekly average 30-year fixed mortgage rate from 2 April 1971, via FRED. The US long-term interest rate from the OECD's Main Economic Indicators, the monthly average of the 10-year constant-maturity Treasury yield. The daily 5-year zero-coupon Treasury yield from the Federal Reserve Board's fitted yield curve of Gürkaynak, Sack and Wright. All data to 31 December 2025.

**How the series is built:** Freddie Mac surveyed lenders until 17 November 2022 and since then uses the rates in loan applications submitted to it, for conventional, conforming loans to buy a home, with good credit and 20% down. The rate excludes the points and fees paid at the start.

**What I did to it:** I averaged the weekly mortgage rate and the daily 5-year yield per calendar month and subtracted the monthly average 10-year yield or the 5-year yield, from April 1971. The swings of the 10-year yield are the standard deviation of its monthly changes, within each calendar year for the chart (1972 to 2025, as 1971 is incomplete) and over the past 12 months for the fifths of months. The yearly correlation between the gap and the swings is 0.55, and 0.30 without 1980 to 1982. As a check I used the ICE BofA MOVE index of Treasury option prices from November 2002 in place of the swings, and the gap was again about 0.5 points wider in the most volatile fifth of months than in the calmest. A wide gap is one in the widest fifth of all months (above 2.06 points), so the share that narrowed a year later, 83% of 121 months, is a pattern seen afterwards and not a signal that was known at the time.

**Limits:** monthly averages of weekly rates hide the lag between bond yields and mortgage rates in fast markets. The 10-year and 5-year yields come from different datasets, a par yield and a zero-coupon yield. The data can't separate the parts of the gap: the option, the guarantee fee and the lender's margin are not in these series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the mortgage rate and the 10-year yield in its [economics module](/projects/financetoolkit/docs/economics) and the Federal Reserve Board's yield curve in its [fixed income module](/projects/financetoolkit/docs/fixedincome). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Nina Boyarchenko, Andreas Fuster and David Lucca, [Understanding Mortgage Spreads](https://ideas.repec.org/a/oup/rfinst/v32y2019i10p3799-3850..html){:target="_blank"} (Review of Financial Studies, 2019), who find that the swings of the spread over time come mostly from risks other than prepayment. Diana Hancock and Wayne Passmore, [Did the Federal Reserve's MBS Purchase Program Lower Mortgage Rates?](https://ideas.repec.org/a/eee/moneco/v58y2011i5p498-514.html){:target="_blank"} (Journal of Monetary Economics, 2011), who find that it did.

{% include ft-charts-script.html %}
