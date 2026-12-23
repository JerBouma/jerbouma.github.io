---
title: "Bank of England Independence: What 1997 Did to Gilt Yields"
seo_title: "Bank of England Independence 1997: Inflation and Gilt Yields"
date: 2028-06-20 15:00:00 +0200
last_modified_at: 2027-09-14
permalink: /articles/bank-of-england-independence-1997
excerpt: "In May 1997 a new Chancellor handed interest rates to the Bank of England. Inflation was already low, and what changed was how far lenders trusted it to stay low."
description: "Bank of England independence 1997: the inflation priced into 10-year gilts fell 0.28 points in one day, while inflation itself had been low since 1993."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By the spring of 1997 Britain had brought inflation down, but the people who lent to its government for ten years were not yet convinced. A new Chancellor tried something different within days of taking office."
cover:
  image: /assets/images/articles/bank-of-england-independence-1997/cover.jpg
  alt: "The stone front of the Bank of England in London seen from the street below, with six pairs of columns under a pediment, statues above the entrance and a flag on the roof against a blue sky."
  credit: "The front of the Bank of England on Threadneedle Street, London, October 2021, Michael C., CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_England_Facade.jpg"
  position: "50% 40%"
  creator: "Michael C."
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On Thursday 1 May 1997 Labour won a landslide and ended eighteen years of Conservative government. The country it took over had low inflation for the first time in a generation, but the people who lent to the government for ten years still charged interest as if that might not last. On the Tuesday after the bank holiday weekend, early in the morning, the new Chancellor of the Exchequer, Gordon Brown, sent the Governor of the Bank of England a letter that handed the setting of interest rates to the Bank.

What can a change of rules do when inflation is already where you want it? The gilt market, where the British government borrows, gave a first answer that same day, and a fuller one over the years after.

## A Chancellor Gave Away His Own Lever

Until then the Chancellor decided interest rates himself, after a monthly meeting with the Governor. Brown's letter brought the May meeting forward to eight o'clock on Tuesday 6 May and said it would be the last of its kind. Labour's manifesto had promised monetary policy "free from short-term political manipulation", and from then on the Bank would set rates to meet an inflation target that the government kept for itself. The government kept a power to give the Bank instructions in "extreme economic circumstances", and the Bank's role of selling gilts and managing the government's debt moved to the Treasury.[^letter] Rates went up a quarter point at that same meeting.

How much inflation lenders expected can be read from two kinds of gilts, as British government bonds are called. A conventional gilt pays a fixed rate, an index-linked gilt pays a rate on top of inflation, and the inflation at which both earn the same is called implied inflation. The gilt market had made up its mind by the close:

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

**In one day lenders lowered the inflation they expected over the next ten years by more than a quarter of a point, the largest one-day fall between 1993 and 2007.**

The real yield, what an index-linked gilt pays on top of inflation, hardly moved. Almost the whole fall in the yield of a ten-year gilt that day came from lower expected inflation. The change was also largest for the years furthest away: at twenty years implied inflation fell about twice as much as at five. News about the economy tends to move the next year or two, so this looks like lenders reacting to the new rules. A note of caution is due here, since a new government came with more news that week than this letter alone, and the move of a single day can't separate the two.

## Inflation Had Come Down Five Years Earlier

The Bank did not inherit a crisis. Britain had lived with high inflation through the 1970s and 1980s, and the turn came in 1992. On 16 September of that year, Black Wednesday, the pound was forced out of the European Exchange Rate Mechanism, the system that tied it to the other European currencies. Three weeks later the Chancellor at the time, Norman Lamont, set the country's first inflation target, a range of 1% to 4% a year.[^target] After two decades of high inflation, prices soon rose far more slowly:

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

**In the four years before independence inflation was already down to about 2.4% a year, against close to 9% on average over the two decades before.**

Inflation stayed low in the ten years after independence as well, at about 1.6% a year. How much of that is the Bank's doing is hard to say. Other rich countries had low and steady inflation in the same years, and [China's entry into the WTO made imported goods cheaper](/articles/china-wto-accession). My reading is that the inflation figures of these years say little about independence by itself, and that the bond market tells you far more about it.

## Britain Caught Up With Germany

Yields fell in most countries in the late 1990s, so a lower British yield by itself proves little. The comparison that helps is with Germany, whose central bank, the Bundesbank, had for decades set rates without instructions from the government. In a newsletter of the Federal Reserve Bank of San Francisco, the economist Carl Walsh wrote that September that "the immediate verdict of the financial markets" was that the British reform would lower inflation.[^walsh] Over the next two and a half years the extra interest that Britain paid over Germany all but disappeared:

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

**In the spring of 1997 Britain paid almost two points a year more than Germany to borrow for ten years, and by the end of 1999 the difference was about a quarter of a point.**

Much of the fall in British yields was shared. Between April 1997 and the end of 1998 German yields came down too, and about a third of the drop in British yields was Britain's own. For a government that keeps refinancing a large debt, a lower long-term rate on every new gilt is worth far more than the quarter points by which the Bank moves its own rate. From 1999 the comparison is less clean, because German rates became those of the [euro area](/articles/euro-introduction-1999).

## The Promise Became Law

The Bank of England Act, which came into force in June 1998, turned the letter into law.[^act] It set up the Monetary Policy Committee, nine people with one vote each: the Governor, his two deputies, two others from the Bank and four outside experts appointed by the Chancellor. If inflation ended up more than a point away from the target, the Governor had to explain why in an open letter. The change in what lenders asked for turned out to last:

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

# both series up to December 2007 and up to December 2025
priced = pd.DataFrame({"Implied inflation, 10 years": implied, "CPI inflation": inflation})
to_2007 = priced.loc["1985-01":"2007-12"]
to_2025 = priced.loc["1985-01":"2025-12"]

# the average since 2008 and both numbers at the end
since_2008 = implied.loc["2008-01":"2025-12"].mean()
at_the_end = priced.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="boe-implied" src="/assets/data/article-charts.json" label="Implied inflation over 10 years and consumer price inflation in the United Kingdom, 1985 to 2025" code=code_implied mcp="What was the implied inflation of 10-year UK gilts at the end of each month from January 1985 to December 2025, according to the Bank of England's implied inflation curve, and what was its average from October 1992 to April 1997, from June 1998 to December 2007 and from January 2008 to December 2025?" %}

**Under the target of 1992 lenders still asked to be paid for about 4.4% inflation a year, and after the Act came into force that fell to about 2.75%.**

Inflation had run at a little over 2% for almost five years under that target, while lenders kept charging for around two points more. Independence narrowed that gap. Apparently a target set by a Chancellor, who could change it or miss it in the run-up to an election, was not enough for someone tying up money for ten years, least of all so soon after a government had dropped its promise on the pound. Once the decision sat with a committee that had to explain itself in public, the price of that doubt came down.

Since the financial crisis of 2008 the inflation priced in for ten years has averaged a little more, about 3%, and in December 2025 it stood just under 3%, with consumer price inflation at 3.4%.

## Then and Now: Inflation Returned and Lenders Stayed Calm

The hardest test came after the pandemic. Economies reopened, people started spending again, and after Russia invaded Ukraine in 2022 the price of energy shot up. Consumer price inflation in Britain went from almost nothing at the end of 2020 to 11.1% in October 2022, the highest since the monthly series started in 1989. What lenders made of it:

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

# the rise in the 10-year real yield and implied inflation of both countries since December 2020
rises = {}
for name, curve in (("Real yield", economics.get_real_yield_curve), ("Implied inflation", economics.get_breakeven_inflation_expectations)):
    data = curve(countries=["United Kingdom", "Germany"], period="monthly").xs("10Y", axis=1, level=1)
    data.index = data.index.astype(str)
    rises[name] = data.loc["2024-12"] - data.loc["2020-12"]
```
{% endcapture %}
{% include ft-chart.html id="boe-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation, implied inflation over 10 years and the 10-year yield gap with Germany for the United Kingdom, 2019 to 2024" code=code_then_now mcp="What was the monthly consumer price inflation of the United Kingdom from January 2019 to December 2024, and what was the implied inflation of 10-year UK gilts at the end of each of those months according to the Bank of England's implied inflation curve?" %}

**Inflation rose above 11%, but the inflation lenders priced in for the next ten years never rose by more than about a point.**

In the previous spell of high inflation lenders had acted very differently. In 1990 Britain joined the Exchange Rate Mechanism to get inflation under control. In April of that year consumer prices were a little over 6% higher than a year before, and the gilt market priced in more than 8% for the decade ahead, more than inflation itself.

The yield gap with Germany tells another story. By the end of 2024 Britain again paid more than two points over Germany, a wider gap than in the spring of 1997. At the end of 2020 the gap had been about one point. It widened because of the real yield. Between the end of 2020 and the end of 2024 that rose by about four points on ten-year index-linked gilts and by about two on their German equivalents, while the inflation lenders priced in rose by less in Britain than in Germany. The British real yield moved with the Bank's own interest rate (Bank Rate), with how much debt the government had to sell and with the sell-off of gilts that followed the budget of unfunded tax cuts in September 2022. So I would judge a central bank's credibility on the inflation priced in for long maturities, and see the level of yields or the gap with another country as a poor stand-in for it. These are two episodes that differ in more ways than one, so I would not call it a law. A year like 1990, in which the inflation priced in for ten years follows actual inflation up, would be the sign that this credibility is gone.

[^letter]: [HM Treasury, Gordon Brown's letter to the Governor on the new monetary policy framework, May 1997](https://www.dmo.gov.uk/media/bbyht2vt/hmt060597b.pdf){:target="_blank"}
[^target]: [Luca Benati, "The inflation-targeting framework from an historical perspective", Bank of England Quarterly Bulletin, Summer 2005](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2005/the-inflation-targeting-framework-from-an-historical-perspective.pdf){:target="_blank"}
[^walsh]: [Carl Walsh, "The Old Lady of Threadneedle Street Gets Her Independence", FRBSF Economic Letter, September 1997](https://www.frbsf.org/research-and-insights/publications/economic-letter/1997/09/the-old-lady-of-threadneedle-street-gets-her-independence/){:target="_blank"}
[^act]: [Bank of England Act 1998, legislation.gov.uk](https://www.legislation.gov.uk/ukpga/1998/11/contents){:target="_blank"}

### Data and method

**Source:** the Bank of England's [yield curve archive](https://www.bankofengland.co.uk/statistics/yield-curves){:target="_blank"} for the real and implied inflation spot curves of gilts (daily, from 1985) and the nominal par yield of 10-year gilts, ending on 31 December 2025 for implied inflation in the long chart and on 31 December 2024 elsewhere. Yearly consumer price inflation from 1970 to 2016 comes from the Bank's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), monthly CPI inflation from 1989 from the Office for National Statistics, the German 10-year real and implied inflation yields of 2020 and 2024 from the Deutsche Bundesbank's inflation-linked federal securities, and the monthly 10-year yields of the United Kingdom and Germany from the OECD's financial market statistics.

**How the series is built:** the Bank fits a curve through the prices of index-linked gilts for the real yield and takes the difference with its curve of conventional gilts as implied inflation, both as spot rates. Index-linked gilts pay the Retail Prices Index, while German inflation-linked bonds pay euro area consumer prices. The OECD yields are monthly averages of daily rates.

**What I did to it:** I took the 10-year point of each curve, per day around the announcement and on the last trading day of the month for the long charts. The change on 6 May 1997 is measured against Friday 2 May, because Monday 5 May was a bank holiday, and the "normal day" is the standard deviation of the daily change from January 1993 to 2 May 1997. The periods are October 1992 to April 1997 for the first target, June 1998 to December 2007 for the years after the Bank of England Act came into force, and January 2008 to December 2025 for the years since. The gap with Germany is the British yield minus the German one.

**Limits:** implied inflation is measured on the Retail Prices Index and holds premiums for inflation risk and for the lower liquidity of index-linked gilts, so it is not a forecast. The 10-year gilt yield is a par yield and the two curves are spot rates, so the split of the day is close and not exact. The inflation series show consumer prices, while the target before December 2003 was on retail prices excluding mortgage interest. One event on one day can't separate independence from the other news of that week, which included a new government. The comparison with Germany stops being clean in 1999, when German rates became those of the euro area.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mark Spiegel, "[Central bank independence and inflation expectations: evidence from British index-linked gilts](https://ideas.repec.org/a/fip/fedfer/y1998p3-14n1.html){:target="_blank"}" (Federal Reserve Bank of San Francisco Economic Review, 1998), an event study of the same announcement. Refet Gürkaynak, Andrew Levin and Eric Swanson, "[Does Inflation Targeting Anchor Long-Run Inflation Expectations? Evidence from the U.S., UK, and Sweden](https://ideas.repec.org/a/tpr/jeurec/v8y2010i6p1208-1242.html){:target="_blank"}" (Journal of the European Economic Association, 2010), who find that far-ahead British inflation compensation stopped reacting to economic news after 1997. Mervyn King, "[Changes in UK monetary policy: Rules and discretion in practice](https://ideas.repec.org/a/eee/moneco/v39y1997i1p81-97.html){:target="_blank"}" (Journal of Monetary Economics, 1997), on the arrangement of 1992 to 1997. Alberto Alesina and Lawrence Summers, "[Central Bank Independence and Macroeconomic Performance: Some Comparative Evidence](https://ideas.repec.org/a/mcb/jmoncb/v25y1993i2p151-62.html){:target="_blank"}" (Journal of Money, Credit and Banking, 1993).

{% include ft-charts-script.html %}
