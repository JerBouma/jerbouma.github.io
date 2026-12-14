---
title: "Bank of England Independence: What 1997 Did to Gilt Yields"
seo_title: "Bank of England Independence 1997: Inflation and Gilt Yields"
date: 2027-09-14 15:00:00 +0200
last_modified_at: 2027-09-14
permalink: /articles/bank-of-england-independence-1997
excerpt: "On 6 May 1997 the Bank of England was given the power to set interest rates. The inflation priced into 10-year gilts fell from 3.87% to 3.59% that day, the largest one-day fall between 1993 and 2007."
description: "Bank of England independence 1997: the inflation priced into 10-year gilts fell 0.28 points in one day, while inflation itself had been low since 1993."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Inflation in the United Kingdom was already low when the government handed interest rates to the Bank of England. Lenders did not yet believe it would stay low, and their view changed a lot in a single day."
key_points:
  - "On 6 May 1997 the inflation priced into 10-year gilts fell from 3.87% to 3.59%, the largest one-day fall between 1993 and 2007, while the real yield moved 0.03 points."
  - "Inflation itself hardly changed: it averaged 2.4% in 1993 to 1996, under the target of October 1992, and 1.6% in 1997 to 2007."
  - "In 2022 inflation reached 11.1% and implied inflation over 10 years ended no month above 4.27%, but the yield gap with Germany was 2.25 points in December 2024, wider than the 1.77 points of April 1997."
cover:
  image: /assets/images/articles/bank-of-england-independence-1997/cover.jpg
  alt: "The stone front of the Bank of England in London seen from the street below, with six pairs of columns under a pediment, statues above the entrance and a flag on the roof against a blue sky."
  credit: "The front of the Bank of England on Threadneedle Street, London, October 2021, Michael C., CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_England_Facade.jpg"
  position: "50% 40%"
  creator: "Michael C."
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On Tuesday 6 May 1997 the inflation that the gilt market priced in for the next ten years fell from 3.87% to 3.59%. A normal day moved that number by about 0.06 points, and no day between 1993 and 2007 saw a larger fall. That morning Gordon Brown, four days into his job as Chancellor of the Exchequer, had written to the Governor that the Bank of England would set interest rates from then on.

What did independence change? For inflation itself very little, since it had averaged 2.4% in 1993 to 1996 and it averaged 1.6% in 1997 to 2007. The larger change was in what lenders expected for the years ahead. Implied inflation over ten years averaged 4.44% between October 1992 and April 1997 and 2.75% between June 1998 and December 2007. This matters because a government borrows at a rate that pays for the inflation lenders expect, whatever inflation turns out to be. I follow it with the Bank of England's yield curves from 1985, its "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" to 2016 and the OECD's 10-year yields.

## Expected Inflation Fell 0.28 Points in One Day

The yield on a conventional gilt can be split in two with the help of index-linked gilts, which pay a return on top of inflation. The real yield is what the index-linked gilt pays, and implied inflation is the inflation at which both gilts earn the same. The three 10-year numbers in the weeks around the announcement, and implied inflation at every maturity on the trading day before and the day itself:

{% capture code_day %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2007-12-31")

implied = economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="daily")
real = economics.get_real_yield_curve(countries="United Kingdom", period="daily")
nominal = economics.get_long_term_interest_rate(countries="United Kingdom", period="daily")
for data in (implied, real, nominal):
    data.index = data.index.astype(str)
implied = implied["United Kingdom"]
real = real["United Kingdom"]

# the 10-year gilt yield and its two parts, 1 April to 30 June 1997
ten_year = pd.DataFrame(
    {"10-year gilt yield": nominal["United Kingdom"], "Real yield": real["10Y"], "Implied inflation": implied["10Y"]}
).loc["1997-04-01":"1997-06-30"]

# the change on 6 May 1997 (5 May was a bank holiday), and per maturity
change = ten_year.loc["1997-05-06"] - ten_year.loc["1997-05-02"]
per_maturity = implied.loc[["1997-05-02", "1997-05-06"], [f"{years}Y" for years in range(4, 23)]].T

# how that day compares with every other day from 1993 to 2007
daily_change = implied["10Y"].dropna().diff()
normal_day = daily_change.loc["1993-01-01":"1997-05-02"].std()
largest_falls = daily_change.sort_values().head(5)
```
{% endcapture %}
{% include ft-chart.html id="boe-day" src="/assets/data/article-charts.json" label="The 10-year gilt yield, the real yield and implied inflation in the United Kingdom from April to June 1997, and implied inflation per maturity on 2 and 6 May 1997" code=code_day mcp="What was the implied inflation of UK gilts with a maturity of 5, 10 and 20 years on each day from 28 April 1997 to 16 May 1997, according to the Bank of England's implied inflation curve, and what was the real yield of 10-year index-linked gilts on those days?" %}

**The 10-year gilt yield fell from 7.41% to 7.12% on 6 May 1997, and 0.28 of those 0.29 points were implied inflation.**

The real yield went from 3.48% to 3.45%. So the market's view of the real cost of money hardly moved, while it expected a good deal less inflation. That happened on a day when the Bank raised its rate to 6.25%, which by itself pushes yields up.

The second tab shows where the change was largest. Implied inflation over five years fell 0.18 points and over twenty years 0.40 points, from 3.91% to 3.51%. The further away the year, the more the market changed its mind. News about the next year or two moves the short maturities most, so this looks like a reaction to the change of rules.

The fall also went on after the day itself. By the end of 1997 implied inflation over ten years was 3.09%. One caution is due here: implied inflation holds a premium for the risk that inflation surprises, so part of the fall can be lenders asking less for that risk. For the Treasury both come down to the same thing, a lower rate on new debt.

## Inflation Was Already Low Before 1997

For inflation itself the large fall came five years earlier. On 16 September 1992 sterling left the European Exchange Rate Mechanism, and in October the government set the country's first inflation target, a range of 1% to 4%. Consumer price inflation per year from 1970, and per month on the second tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

inflation = economics.get_millennium_of_macroeconomic_data(series="Consumer price inflation")
inflation.index = inflation.index.astype(str)
inflation = inflation["Consumer price inflation"].loc["1970":"2016"]

# the average and the standard deviation of three periods
periods = {
    f"{start} to {end}": (inflation.loc[start:end].mean(), inflation.loc[start:end].std())
    for start, end in [("1970", "1992"), ("1993", "1996"), ("1997", "2007")]
}

# per month, the Consumer Prices Index of the Office for National Statistics
economics = Economics(start_date="1989-01-01", end_date="2007-12-31")

monthly = economics.get_inflation_rate(countries="United Kingdom", period="monthly")
monthly.index = monthly.index.astype(str)
monthly = monthly["United Kingdom"]

# the months outside 1% to 3% from December 2003, when the target became 2% on this index
cpi_target = monthly.loc["2003-12":"2007-12"]
outside = cpi_target[(cpi_target < 0.01) | (cpi_target > 0.03)]
```
{% endcapture %}
{% include ft-chart.html id="boe-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United Kingdom per year from 1970 to 2016 and per month from 1989 to 2007" code=code_inflation mcp="What was the consumer price inflation of the United Kingdom in each year from 1970 to 2016 according to the Bank of England's millennium of macroeconomic data, and what was the average of 1970 to 1992, of 1993 to 1996 and of 1997 to 2007?" %}

Between 1970 and 1992 inflation averaged 8.9% a year, with 22.7% in 1975 as the highest.

**In 1993 to 1996, the four years before independence, it averaged 2.4%, and in 1997 to 2007 it averaged 1.6%.** The step from the first period to the second is 6.5 points and the step that followed independence 0.8 points.

Under the arrangement of 1992 the Chancellor went on deciding the rate, after a monthly meeting with the Governor. The 1997 arrangement left the target with the government, at 2.5% and from December 2003 at 2% on the Consumer Prices Index (CPI), and gave the decision to a committee of nine at the Bank. When inflation was more than a point away from the target the Governor had to explain why in an open letter. Between December 2003 and December 2007 that happened once, after the 3.1% of March 2007.

How much of the 1.6% is the Bank's doing is hard to say. Other rich countries had low and steady inflation in the same years, and [China's entry into the WTO made imported goods cheaper](/articles/china-wto-accession). My reading is that the low inflation of these years says little about independence by itself, and that the bond market tells you more about it.

## The Gap With German Yields Closed in Under Three Years

Yields fell in most countries in the late 1990s, so the British yield alone proves little. The comparison that helps is with Germany, where the Bundesbank had set rates without instructions from the government since 1957. The 10-year yields of both countries, and the gap between them on the second tab:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2007-12-31")

yields = economics.get_long_term_interest_rate(countries=["United Kingdom", "Germany"], period="monthly")
yields.index = yields.index.astype(str)
yields["Gap"] = yields["United Kingdom"] - yields["Germany"]

# the fall between April 1997 and December 1998, per country
fall = yields.loc["1997-04"] - yields.loc["1998-12"]

# the average gap under the target of 1992 and after the Bank of England Act came into force
before = yields["Gap"].loc["1992-10":"1997-04"].mean()
after = yields["Gap"].loc["1998-06":"2007-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="boe-spread" src="/assets/data/article-charts.json" label="10-year government bond yields of the United Kingdom and Germany from 1990 to 2007, and the gap between them" code=code_spread mcp="What were the monthly 10-year government bond yields of the United Kingdom and Germany from January 1990 to December 2007 according to the OECD, and how large was the gap between the two in April 1997, December 1998 and December 1999?" %}

**In April 1997 the United Kingdom paid 7.64% for ten years and Germany 5.87%, a gap of 1.77 points, and in December 1999 the gap was 0.24 points.**

The gap had averaged 1.31 points under the target of 1992. Between June 1998, when the Bank of England Act came into force, and December 2007 it averaged 0.56 points.

The German yield also shows how much of the fall was Britain's own. Between April 1997 and December 1998 the British yield came down 3.12 points to 4.52%. The German yield fell 2.01 points over the same months, so 1.11 points belonged to the United Kingdom alone. For a government that keeps refinancing its debt, a point on the long rate is worth far more than the quarter points the Bank moved its own rate by.

## Lenders Priced 4.4% Before 1997 and 2.75% After

The day in May was the start of a longer change. Implied inflation over ten years from 1985, next to CPI inflation as it came in:

{% capture code_implied %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

implied = economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="monthly")
implied.index = implied.index.astype(str)
implied = implied["United Kingdom"]["10Y"]

inflation = economics.get_inflation_rate(countries="United Kingdom", period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation["United Kingdom"]

# before the first target, under the target of 1992 and after the Bank of England Act
periods = {
    f"{start} to {end}": (implied.loc[start:end].mean(), inflation.loc[start:end].mean())
    for start, end in [("1985-01", "1992-09"), ("1992-10", "1997-04"), ("1998-06", "2007-12")]
}
lowest_and_highest = implied.loc["1998-06":"2007-12"].agg(["min", "idxmin", "max", "idxmax"])

# both series up to December 2007 for the first tab, and up to December 2025 for the second
priced = pd.DataFrame({"Implied inflation, 10 years": implied, "CPI inflation": inflation})
to_2007 = priced.loc["1985-01":"2007-12"]
to_2025 = priced.loc["1985-01":"2025-12"]

# the average since 2008 and both numbers at the end
since_2008 = implied.loc["2008-01":"2025-12"].mean()
at_the_end = priced.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="boe-implied" src="/assets/data/article-charts.json" label="Implied inflation over 10 years and consumer price inflation in the United Kingdom, 1985 to 2007 and 1985 to 2025" code=code_implied mcp="What was the implied inflation of 10-year UK gilts at the end of each month from January 1985 to December 2025, according to the Bank of England's implied inflation curve, and what was its average from October 1992 to April 1997, from June 1998 to December 2007 and from January 2008 to December 2025?" %}

Between January 1985 and September 1992 the gilt market priced in 6.07% a year on average. Under the target of 1992 that came down to 4.44%, while CPI inflation in those months averaged 2.4%. Lenders saw low inflation for almost five years and kept asking to be paid for two points more. Apparently a target that a Chancellor could drop or miss before an election was not enough for someone lending for ten years.

**Between June 1998 and December 2007 implied inflation over ten years averaged 2.75%, and it stayed between 2.15% and 3.42%.**

Index-linked gilts pay the Retail Prices Index, which ran above the CPI, so 2.75% sits close to a target of 2.5% and later 2%.

CPI inflation averaged 1.6% in these months, which brings the difference between what was priced and what came in from 2.1 points to 1.2, and part of what is left is the difference between the two price indices.

From January 2008 to December 2025 implied inflation over ten years averaged 3.15%, which is higher than in the years after the Act and well below the 4.44% under the target of 1992. In December 2025 it was 2.96%, with CPI inflation at 3.4%.

## Then and Now: Inflation Reached 11.1% and Ten-Year Pricing Rose One Point

The arrangement was tested hardest between 2021 and 2024. CPI inflation went from 0.6% in December 2020 to 11.1% in October 2022, the highest of the monthly series, which starts in 1989. Inflation and implied inflation over ten years from January 2019 to December 2024, and the yield gap with Germany on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2024-12-31")

implied = economics.get_breakeven_inflation_expectations(countries="United Kingdom", period="monthly")
implied.index = implied.index.astype(str)
implied = implied["United Kingdom"]["10Y"]

inflation = economics.get_inflation_rate(countries="United Kingdom", period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation["United Kingdom"]

yields = economics.get_long_term_interest_rate(countries=["United Kingdom", "Germany"], period="monthly")
yields.index = yields.index.astype(str)
gap = yields["United Kingdom"] - yields["Germany"]

# the highest month of both between January 2021 and December 2024, and the rise since December 2020
highest_inflation = inflation.loc["2021-01":"2024-12"].agg(["max", "idxmax"])
highest_implied = implied.loc["2021-01":"2024-12"].agg(["max", "idxmax"])
rise = highest_implied["max"] - implied.loc["2020-12"]

# the same two numbers in April 1990, before there was a target
in_1990 = implied.loc["1990-04"], inflation.loc["1990-04"]

# the gap with Germany at the start and the end
gap_start_and_end = gap.loc[["2020-12", "2024-12"]]
```
{% endcapture %}
{% include ft-chart.html id="boe-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation, implied inflation over 10 years and the 10-year yield gap with Germany for the United Kingdom, 2019 to 2024" code=code_then_now mcp="What was the monthly consumer price inflation of the United Kingdom from January 2019 to December 2024, and what was the implied inflation of 10-year UK gilts at the end of each of those months according to the Bank of England's implied inflation curve?" %}

**With inflation at 11.1%, implied inflation over ten years ended no month above 4.27%, about one point more than the 3.21% of December 2020.**

In December 2024 it was 3.48%, with inflation back at 2.5%.

In the previous spell of high inflation the market had behaved very differently. In April 1990 CPI inflation was 6.4% and the gilt market priced in 8.11% for the ten years ahead, more than inflation itself.

The yield gap with Germany points the other way. It went from 0.94 points in December 2020 to 2.25 points in December 2024, wider than the 1.77 points of April 1997.

This time the difference was in the real yield, which rose from -2.98% to 1.09% for ten years, and a real yield moves with Bank Rate, with the amount of debt on offer and with who is left to buy it.

On the measure that independence changed in 1997, the Bank passed the test of 2022, although the yield gap went the other way. For anyone who wants to judge a central bank's credibility, the series to watch is implied inflation at long maturities, and the level of yields or the gap with another country is a poor stand-in for it. The pattern would be broken by a year like 1990, in which the ten-year number follows inflation up.


### Data and method

**Source:** the Bank of England's [yield curve archive](https://www.bankofengland.co.uk/statistics/yield-curves){:target="_blank"} for the real and implied inflation spot curves of gilts (daily, from 1985) and the nominal par yield of 10-year gilts, ending on 31 December 2025 for implied inflation in the long chart and on 31 December 2024 elsewhere. Yearly consumer price inflation from 1970 to 2016 comes from the Bank's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), monthly CPI inflation from 1989 from the Office for National Statistics, and the monthly 10-year yields of the United Kingdom and Germany from the OECD's financial market statistics.

**How the series is built:** the Bank fits a curve through the prices of index-linked gilts for the real yield and takes the difference with its curve of conventional gilts as implied inflation, both as spot rates. Index-linked gilts pay the Retail Prices Index. The OECD yields are monthly averages of daily rates.

**What I did to it:** I took the 10-year point of each curve, per day around the announcement and on the last trading day of the month for the long charts. The change on 6 May 1997 is measured against Friday 2 May, because Monday 5 May was a bank holiday, and the "normal day" is the standard deviation of the daily change from January 1993 to 2 May 1997. The periods are October 1992 to April 1997 for the first target June 1998 to December 2007 for the years after the Bank of England Act came into force, and January 2008 to December 2025 for the years since. The gap with Germany is the British yield minus the German one.

**Limits:** implied inflation is measured on the Retail Prices Index and holds premiums for inflation risk and for the lower liquidity of index-linked gilts, so it is not a forecast. The 10-year gilt yield is a par yield and the two curves are spot rates, so the split of the day is close and not exact. The inflation series show consumer prices, while the target before December 2003 was on retail prices excluding mortgage interest. One event on one day can't separate independence from the other news of that week, which included a new government. The comparison with Germany stops being clean in 1999, when German rates became those of the euro area.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mark Spiegel, "[Central bank independence and inflation expectations: evidence from British index-linked gilts](https://ideas.repec.org/a/fip/fedfer/y1998p3-14n1.html){:target="_blank"}" (Federal Reserve Bank of San Francisco Economic Review, 1998), an event study of the same announcement. Refet Gürkaynak, Andrew Levin and Eric Swanson, "[Does Inflation Targeting Anchor Long-Run Inflation Expectations? Evidence from the U.S., UK, and Sweden](https://ideas.repec.org/a/tpr/jeurec/v8y2010i6p1208-1242.html){:target="_blank"}" (Journal of the European Economic Association, 2010), who find that far-ahead British inflation compensation stopped reacting to economic news after 1997. Mervyn King, "[Changes in UK monetary policy: Rules and discretion in practice](https://ideas.repec.org/a/eee/moneco/v39y1997i1p81-97.html){:target="_blank"}" (Journal of Monetary Economics, 1997), on the arrangement of 1992 to 1997. Alberto Alesina and Lawrence Summers, "[Central Bank Independence and Macroeconomic Performance: Some Comparative Evidence](https://ideas.repec.org/a/mcb/jmoncb/v25y1993i2p151-62.html){:target="_blank"}" (Journal of Money, Credit and Banking, 1993).

{% include ft-charts-script.html %}
