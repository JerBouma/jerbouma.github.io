---
title: "Covid Stock Market Crash 2020: 34% Lost in 23 Trading Days"
date: 2027-04-13 15:00:00 +0200
last_modified_at: 2027-04-13
permalink: /articles/covid-stock-market-crash-2020
excerpt: "When the pandemic hit in early 2020 the S&P 500 lost 33.9% in 23 trading days, and by that summer it was back at a record. In daily closes from 1928 to 2024 no fall of that size came as fast or was made good as fast."
description: "The Covid stock market crash of 2020 in daily data: the S&P 500 lost 33.9% in 23 trading days, faster than in 1929 or 1987, and set a new record 126 days after the old one."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "A pandemic closed large parts of the economy within weeks, and share prices fell faster than in 1929. Five months later they were at a record, with one worker in twelve out of a job."
key_points:
  - "The S&P 500 fell 33.9% in five weeks in early 2020, while the pandemic spread. It was 30% below its record after 22 trading days, against 31 in the Wall Street crash of 1929 and 38 in the Black Monday crash of 1987."
  - "By August 2020 the index was at a new record, 126 trading days after the old one. The next shortest round trip after a fall of 20% or more took 310 trading days."
  - "The recovery came from a higher valuation. Over the year 2020 earnings per share fell 32.5% and the price rose 16.3%. In 2022, with interest rates rising, a fall of 25.4% took 513 trading days to make good."
cover:
  image: /assets/images/articles/covid-stock-market-crash-2020/cover.jpg
  alt: "A man with a face mask walks a small dog past the fenced-off front of the New York Stock Exchange, which is hung with American flags, on an otherwise empty street in April 2020."
  credit: "The New York Stock Exchange on 12 April 2020, Anthony Quintano, CC BY 2.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:New_York_City_COVID19_New_York_Stock_Exchange_Face_Mask.jpg"
  position: "50% 60%"
  creator: "Anthony Quintano"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In February 2020, as the new coronavirus was spreading beyond China, the S&P 500 closed at a record of 3,386.15. Five weeks later, after 23 trading days, it closed at 2,237.40, which is 33.9% lower.

Was the Covid stock market crash of 2020 the fastest on record, and why was it over so soon? In the daily closes from 1928 to 2024 no other fall of 30% from a record came as quickly, and no fall of 20% or more was made good as quickly: the index set a new record that August, 126 trading days after the old one. The speed came from both sides. The pandemic closed large parts of the economy within weeks, and the central bank and the government answered within those same weeks, so that investors could look past a year of lost earnings. I follow the episode with the daily closes of the S&P 500, the OECD's monthly unemployment rate and Robert Shiller's earnings data for the index.

## The S&P 500 Lost 33.9% in 23 Trading Days

At its record in February the index was 4.8% above its level at the end of 2019. The fall started the next day. Six trading days after the record the index was more than 10% below it, the usual threshold for a correction, and three weeks after the record it passed 20%, the threshold for a bear market. The index over the first eight months of 2020, with its distance to the record in the second tab and the daily closes up to the end of 2025 in the third:

{% capture code_index %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna().astype(float)
close.index = close.index.astype(str)

# each close as a percentage below the highest close up to that day
from_record = close / close.cummax() - 1

index = close.loc["2020-01-02":"2020-08-31"]
since_2020 = close.loc["2020-01-02":"2025-12-31"]
from_record = from_record.loc["2020-01-02":"2020-08-31"]

# the fall from the record to the low, and the rise from the low to the next record
fall = close.loc["2020-03-23"] / close.loc["2020-02-19"] - 1
rise = close.loc["2020-08-18"] / close.loc["2020-03-23"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cv-index" src="/assets/data/article-charts.json" label="Daily close of the S&P 500 and its distance to the record, January to August 2020, and the daily close from 2020 to 2025" code=code_index mcp="What was the daily close of the S&P 500 (^GSPC) on 19 February 2020, 23 March 2020 and 18 August 2020, and what was its largest drawdown between 1 January and 31 August 2020, and at what level did it close on 31 December 2025?" %}

**From 3,386.15 at the February record to 2,237.40 at the March low the index lost 33.9% in 23 trading days, which is 33 days on the calendar.**

The way back started just as abruptly. Three trading days after the low the index was 17.6% higher, and by the middle of April, after 15 trading days, it had regained half of the points it had lost.

The second half took much longer. The first close above the February record came in August, which is 103 trading days after the low. A loss of 33.9% needs a gain of 51.5% to undo it, so in percentages the rise from the low was larger than the fall, and it took more than four times as long.

The index went on to rise well beyond that. In December 2025 it closed the year at 6,845.50, which is 102% above the record of February 2020 and just over three times the low of March 2020.

## No Fall of 30% From a Record Came Faster

How fast is 23 trading days? Between 1928 and 2024 the index fell 20% or more from a record close 12 times, and seven of those falls went on to 30%. For each of them I counted the trading days from the record to the first close 30% below it. The three fastest, over the 60 trading days after their record:

{% capture code_speed %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna().astype(float)
close.index = close.index.astype(str)
days = list(close.index)

# every fall of 20% or more from a record close: the record, the low and the next record
record = close.cummax()
falls = []
start, below = 0, False
for position, level in enumerate(close.to_numpy()):
    if level >= record.iloc[position]:
        if below:
            low = int(close.iloc[start : position + 1].to_numpy().argmin()) + start
            fall = close.iloc[low] / close.iloc[start] - 1
            if fall <= -0.20:
                path = close.iloc[start : low + 1] / close.iloc[start] - 1
                falls.append({
                    "Record": days[start], "Low": days[low], "Next record": days[position], "Fall": fall,
                    # trading days from the record to the first close 20% and 30% below it
                    "Days to -20%": int((path.to_numpy() <= -0.20).argmax()),
                    "Days to -30%": int((path.to_numpy() <= -0.30).argmax()) if fall <= -0.30 else None,
                    "Days from low to record": position - low, "Days from record to record": position - start,
                })
        start, below = position, False
    else:
        below = True
falls = pd.DataFrame(falls)

# the 60 trading days after the records of 1929, 1987 and 2020
paths = pd.DataFrame({
    year: (close.iloc[days.index(day) : days.index(day) + 61] / close.loc[day] - 1).to_numpy()
    for year, day in (("1929", "1929-09-16"), ("1987", "1987-08-25"), ("2020", "2020-02-19"))
})

# the largest fall over any 16 trading days
largest_16_days = (close / close.shift(16) - 1).nsmallest(5)
```
{% endcapture %}
{% include ft-chart.html id="cv-speed" src="/assets/data/article-charts.json" label="The S&P 500 over the 60 trading days after its record closes of 1929, 1987 and 2020" code=code_speed mcp="How far had the S&P 500 (^GSPC) fallen from its record close 22 trading days later, for the record closes of 16 September 1929, 25 August 1987 and 19 February 2020, and on which date did each fall first reach 30 percent?" %}

**In 2020 the index was 30% below its record after 22 trading days, against 31 in the Wall Street crash of 1929 and 38 in the Black Monday crash of 1987.**

The other four falls of that size, which ended in the recession of 1970, the oil crisis in 1974, the aftermath of the internet bubble in 2002 and the financial crisis in 2009, needed between 250 and 373 trading days to get there. The order is the same at 20%, which took 16 trading days in 2020 and 30 in 1929. In 1987 the index crossed both thresholds on one day, 19 October.

So 2020 holds the record for speed from a peak, but 1929 holds another one. That autumn the index drifted lower for a month after its record and then lost 38.8% in 16 trading days that ended in the middle of November 1929. No stretch of 16 days in 2020 comes close to that. What was new in 2020 is that a market at its highest level ever went straight into a fall of this size, without the weeks of weakness that came first in 1929 and 1987.

In terms of the round trip, 2020 stands even further apart from the rest. From record to record took 126 trading days, and the next shortest of the 12 was 310 days, from February 1966 to May 1967. After 1987 it took 485 trading days, and after the 1929 crash it took until 1954, a quarter of a century later.

Counted from the low alone, 2020 does not come first. After the low of the summer of 1982, when high interest rates had pushed the economy into recession, the index needed 58 trading days for a new record, against 103 in 2020, but that fall had been 27.1% and had taken 430 trading days.

## Twelve of the 23 Days Moved 4% or More

The fall did not come as a steady slide. In the whole of 2019 the index had not moved 4% on a single day, and its largest daily move that year was 3.4%. One way to judge a daily move is to divide it by the volatility of the moves before it, here the standard deviation of the 252 daily changes that preceded it. The daily changes over the first half of 2020, and the same changes in units of volatility in the second tab:

{% capture code_moves %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna().astype(float)
close.index = close.index.astype(str)

econometrics = Econometrics(data=close.to_frame("S&P 500"))

moves = econometrics.get_move_significance(rounding=6)

change = moves["Return"]["S&P 500"].astype(float)
multiple = moves["Volatility Multiple"]["S&P 500"].astype(float)
largest_since = moves["Largest Since"]["S&P 500"]

# the days of 4% or more between the record and the low, and the largest falls in the series
fall = change.loc["2020-02-20":"2020-03-23"]
large_days = {"down": (fall <= -0.04).sum(), "up": (fall >= 0.04).sum(), "all": len(fall)}
largest_falls = change.nsmallest(5)

# days of 4% or more per year
per_year = {year: (change.loc[f"{year}-01-01":f"{year}-12-31"].abs() >= 0.04).sum() for year in (2008, 2019, 2020)}

change = change.loc["2020-01-02":"2020-06-30"]
multiple = multiple.loc["2020-01-02":"2020-06-30"]
```
{% endcapture %}
{% include ft-chart.html id="cv-moves" src="/assets/data/article-charts.json" label="Daily changes in the S&P 500, January to June 2020" code=code_moves mcp="How unusual were the daily moves of the S&P 500 (^GSPC) on 9, 12, 13 and 16 March 2020, measured in units of its trailing one-year volatility, and when was the last move at least as large in the same direction before each of them?" %}

**During the fall the index moved 4% or more on 12 of the 23 trading days, seven times down and five times up.**

In the second and third weeks of March it changed direction every day for eight trading days, and the smallest of those moves was 4.9%. On the Monday after [the talks between OPEC and Russia on oil output had failed](/articles/oil-price-crash-2014), it fell 7.6%. The 9.5% fall on the Thursday of that week was the largest since 1987, and it kept that place for two trading days.

The fall of 12.0% on the Monday after is the third largest in the series, after the 20.5% of Black Monday in 1987 and the 12.9% of the worst day of the 1929 crash.

The rises were of the same order. The index gained 9.3% on one day in the middle of March and 9.4% the day after the low, and both were the largest rises since October 2008, in the middle of the financial crisis.

In units of volatility the picture is different. The worst day of 2020 was 8.3 times the volatility of the year before it, against 9.2 times for the worst day of the 1929 crash and 19.4 times for Black Monday. The day in 1987 came out of a market that had been fairly calm. In March 2020 the large days came one after another, and each was measured against a volatility that the earlier ones had already raised. A risk estimate built on trailing volatility needed about two weeks to catch up, and by then most of the loss had been made.

## Unemployment Rose to 14.8% in Two Months

The economy turned after the market did. The unemployment rate, the share of the labour force without work and looking for it, was 3.5% in February 2020, which equals the lowest reading in the OECD's monthly series since its start in 1983. The rate from 1983 to 2021:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1983-01-01", end_date="2024-12-31")

unemployment = economics.get_unemployment_rate(period="monthly")["United States"].dropna()
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1983-01":"2021-12"]

# the rise in two months, and the highest rate before 2020
rise = unemployment.loc["2020-04"] - unemployment.loc["2020-02"]
highest_before = unemployment.loc[:"2020-02"].agg(["max", "idxmax"])
```
{% endcapture %}
{% include ft-chart.html id="cv-jobs" src="/assets/data/article-charts.json" label="US unemployment rate, monthly, 1983 to 2021" code=code_jobs mcp="What was the monthly unemployment rate of the United States from January 2020 to December 2021 according to the OECD, and what was its highest level between 1983 and 2019?" %}

**The rate went from 3.5% in February to 14.8% in April 2020, a rise of 11.3 percentage points in two months.**

The highest reading before that was 10.4%, in January 1983, and after the financial crisis of 2008 the peak was 10.0%, in October 2009. The Bureau of Labor Statistics reported in its first estimate that [payrolls had fallen by 20.5 million in April](https://www.bls.gov/news.release/archives/empsit_05082020.htm){:target="_blank"}.

When you put this next to the share prices, the order of events stands out. The low in the index came late in March, before one month of this was in the statistics. When the April report came out in May, the index was 30.9% above its low. Unemployment came down quickly as well, but not quickly enough to explain the market. In August 2020, the month of the new record, the rate was 8.4%. In the 37 years of the series before the pandemic it had been that high in 45 months, all of them in or just after the recessions of the early 1980s and of 2008.

## Earnings Fell 32.5% and the Index Rose 16.3%

How can shares be at a record with 8.4% of the labour force out of work? The price of the index is its earnings per share times what investors pay for a dollar of those earnings, the price-to-earnings ratio. I use the reported earnings of the previous twelve months, so the ratio is a trailing one. The monthly average price, the earnings and the ratio, with December 2019 at 100:

{% capture code_earnings %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1983-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller.loc["2019-12":"2021-12", ["Price", "Earnings", "P/E"]].astype(float)

# as an index with December 2019 at 100
indexed = shiller / shiller.loc["2019-12"] * 100

# the change over 2020 and over the two years
change_2020 = shiller.loc["2020-12"] / shiller.loc["2019-12"] - 1
change_2021 = shiller.loc["2021-12"] / shiller.loc["2019-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cv-earnings" src="/assets/data/article-charts.json" label="Price, twelve-month earnings and price-to-earnings ratio of the S&P 500, December 2019 to December 2021" code=code_earnings mcp="According to Robert Shiller's US stock market data, what were the monthly price, the twelve-month earnings and the price-to-earnings ratio of the S&P 500 in December 2019, December 2020 and December 2021?" %}

**Between December 2019 and December 2020 the earnings per share of the index fell 32.5%, to 94.13 from 139.47, and its monthly average price rose 16.3%.**

The ratio of the two went to 39.3 from 22.8. In other words, investors paid more for lower earnings, and the whole recovery of 2020 came from valuation.

There are two readings of that, and they don't exclude each other. The first is that investors looked past a loss they took to be temporary, and the data bears them out. Earnings were back above their level of December 2019 in May 2021, and in December 2021 they were 41.9% higher, with the ratio at 23.6, close to where it had started. A ratio on forward earnings would have shown a much smaller jump, because the fall in earnings was expected to reverse.

The second reading is the discount rate. The Federal Reserve [cut its target range by half a point at the start of March](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm){:target="_blank"} and [to 0% to 0.25% less than two weeks later](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm){:target="_blank"}, and on the day the index made its low it said it would buy Treasury and mortgage securities "[in the amounts needed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200323a.htm){:target="_blank"}". The 10-year Treasury yield went from 1.56% at the February record to 0.52% in August. Congress added its support with the CARES Act, which was [signed at the end of March](https://home.treasury.gov/policy-issues/coronavirus/about-the-cares-act){:target="_blank"}. That is the timing, and I read it as the cause, but the prices can't prove that.

## Then and Now: In 2022 a Smaller Fall Took 513 Days to Make Good

The next fall of more than 20% shows what the interest rate did in 2020. The index closed at a record of 4,796.56 at the start of 2022 and made its low that October, 25.4% lower and 195 trading days later. Both falls up to their next record, with the policy rate and the 10-year yield in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna().astype(float)
close.index = close.index.astype(str)
days = list(close.index)

economics = Economics(start_date="2019-01-01", end_date="2024-12-31")

policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
policy.index = policy.index.astype(str)
policy = policy.reindex(close.index).ffill()

fixedincome = FixedIncome(start_date="2019-01-01", end_date="2024-12-31")

ten_year = fixedincome.get_treasury_rates()["10 Year"]
ten_year.index = ten_year.index.astype(str)
ten_year = ten_year.reindex(close.index).ffill()

# each fall from its record close to the next record close, by trading day
paths = {}
for label, record, next_record in (("2020", "2020-02-19", "2020-08-18"), ("2022", "2022-01-03", "2024-01-19")):
    span = days[days.index(record) : days.index(next_record) + 1]
    paths[f"S&P 500 {label}"] = pd.Series((close.loc[span] / close.loc[record] - 1).to_numpy())
    paths[f"Policy rate {label}"] = pd.Series((policy.loc[span] - policy.loc[record]).to_numpy())
    paths[f"10-year yield {label}"] = pd.Series((ten_year.loc[span] - ten_year.loc[record]).to_numpy())
paths = pd.DataFrame(paths)

# the largest daily fall between the record and the low of 2022
changes = close.pct_change().loc["2022-01-04":"2022-10-12"]
largest_fall = changes.agg(["min", "idxmin"])
days_of_4_percent = (changes.abs() >= 0.04).sum()
```
{% endcapture %}
{% include ft-chart.html id="cv-then-now" src="/assets/data/article-charts.json" label="The S&P 500, the federal funds target and the 10-year Treasury yield after the record closes of 19 February 2020 and 3 January 2022" code=code_then_now mcp="By how much did the BIS policy rate of the United States and the 10-year US Treasury par yield change between 19 February 2020 and 23 March 2020, and between 3 January 2022 and 12 October 2022, and how far did the S&P 500 (^GSPC) fall over the same two periods?" %}

**The fall of 2022 was smaller, 25.4% against 33.9%, and took four times as long to make good: 513 trading days from record to record, against 126.**

It was also a much quieter fall. In those 195 days the index moved 4% or more on two days, and its largest daily fall was 4.3%.

The interest rate went the other way. In 2020 the Fed lowered its target by 1.5 percentage points within 18 trading days of the record, and the 10-year yield fell with it.

In 2022 the Fed was raising rates against inflation. On the day of the low the target was 3 percentage points higher than at the record and the 10-year yield stood at 3.91%, up from 1.63%.

The increases went on until July 2023, to 5.25 points in all, and the yield peaked at 4.98% in October 2023, three months before the index was back at a record.

So when share prices fall, I would look at what interest rates do alongside them before I look at the size of the first days. In 2020 a lower discount rate carried prices through a year of falling earnings, and in 2022 a higher one weighed on them until the increases had stopped. Three series show which of the two is at work: the policy rate, the long yield, and the price-to-earnings ratio next to earnings. These are two episodes, and they differ in more than the interest rate. The loss of earnings in 2020 came from a closure that everyone expected to end, and no series here can separate that from what the Fed did.


### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, and up to 31 December 2025 for the third tab of the first chart, from S&P Dow Jones Indices via FinancialModelingPrep. The monthly [unemployment rate](https://data-explorer.oecd.org/){:target="_blank"} of the OECD, 1983 to 2021. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, December 2019 to December 2021. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements and the daily "[par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"}" of the US Treasury, 2019 to 2024.

**How the series is built:** the S&P 500 is a price index without dividends, and before 1957 its history is that of the S&P Composite of 90 shares. Shiller's price is the average of the daily closes in a month, and his earnings are the reported earnings per share of the previous twelve months, interpolated between quarters. The policy rate is the midpoint of the federal funds target range on the day a change took effect.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record, and I kept the 12 falls of 20% or more. Days are trading days, with the record as day 0. Daily changes are percentage changes of the close, and the volatility multiple is a day's change divided by the standard deviation of the 252 changes before it. The changes in the policy rate and the yield are differences in percentage points, with the rates filled forward on days without a reading.

**Limits:** with dividends included the falls would be slightly smaller and the recoveries slightly quicker. Closing prices leave out the moves within a day. A trailing price-to-earnings ratio overstates the valuation in a year in which earnings fall and are expected to come back. What the Fed and Congress did comes from the sources named in the text, and their effect can't be measured from the prices.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Scott Baker, Nicholas Bloom, Steven Davis, Kyle Kost, Marco Sammon and Tasaneeya Viratyosin, "[The Unprecedented Stock Market Reaction to COVID-19](https://doi.org/10.1093/rapstu/raaa008){:target="_blank"}" (The Review of Asset Pricing Studies, 2020), which compares the daily moves of 2020 with earlier pandemics back to 1900. Niels Gormsen and Ralph Koijen, "[Coronavirus: Impact on Stock Prices and Growth Expectations](https://doi.org/10.1093/rapstu/raaa013){:target="_blank"}" (The Review of Asset Pricing Studies, 2020), which uses dividend futures to split the fall into expected growth and discount rates. Valentin Haddad, Alan Moreira and Tyler Muir, "[When Selling Becomes Viral: Disruptions in Debt Markets in the COVID-19 Crisis and the Fed's Response](https://doi.org/10.1093/rfs/hhaa145){:target="_blank"}" (The Review of Financial Studies, 2021), on the corporate bond market in March 2020 and how it reacted to the Fed's announcements.

{% include ft-charts-script.html %}
