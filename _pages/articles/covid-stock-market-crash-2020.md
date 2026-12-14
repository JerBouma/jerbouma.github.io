---
title: "Covid Stock Market Crash 2020: 34% Lost in 23 Trading Days"
date: 2027-04-13 15:00:00 +0200
last_modified_at: 2027-04-13
permalink: /articles/covid-stock-market-crash-2020
excerpt: "In early 2020 a new virus closed much of the world and share prices lost a third in five weeks. By the end of that summer they were at a record again, with millions still out of work."
description: "The Covid stock market crash of 2020 in daily data: the S&P 500 lost 33.9% in 23 trading days, faster than in 1929 or 1987, and set a new record 126 days after the old one."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "A pandemic closed large parts of the economy within weeks, and share prices fell faster than in the crash of 1929. Five months later they were at a record, with millions still out of work."
key_points:
  - "When the virus spread from China to Europe and America in early 2020, share prices lost a third in five weeks, faster than in the Wall Street crash of 1929."
  - "The central bank cut its rate to almost zero and Congress sent out support, and by August the index was at a new record."
  - "When inflation returned in 2022 and rates went up, a smaller fall took about two years to make good."
cover:
  image: /assets/images/articles/covid-stock-market-crash-2020/cover.jpg
  alt: "A man with a face mask walks a small dog past the fenced-off front of the New York Stock Exchange, which is hung with American flags, on an otherwise empty street in April 2020."
  credit: "The New York Stock Exchange on 12 April 2020, Anthony Quintano, CC BY 2.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:New_York_City_COVID19_New_York_Stock_Exchange_Face_Mask.jpg"
  position: "50% 60%"
  creator: "Anthony Quintano"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

At the start of 2020 share prices in the United States had never been higher. The economy had been growing for more than ten years and few Americans who wanted a job were without one. A new virus had appeared in the Chinese city of Wuhan, and when China [sealed off the city](https://www.who.int/news/item/08-04-2020-who-timeline---covid-19){:target="_blank"} late in January, most investors still treated it as China's problem. Within two months the shops, schools and offices of much of the Western world were closed, and the S&P 500 had lost a third of its value.

This Covid stock market crash was the fastest fall of its size on record, and it was also over remarkably soon. By the end of that summer share prices were at a new high, while millions of people were still out of work. How does that go together? The short answer is that the loss came from the virus and the recovery from the reaction to it, above all from the American central bank and from Congress.

## A Virus in China Became a Crash in Five Weeks

For a few weeks the news from China did little to share prices. The mood turned in late February, when the virus turned out to be [spreading fast in the north of Italy](https://www.cnbc.com/2020/02/24/italy-stocks-plummet-as-coronavirus-prompts-shutdown.html){:target="_blank"}, far from Wuhan. If it could get there, it could get anywhere, and investors started to ask what would happen to companies whose customers were told to stay at home. The index over the first eight months of 2020, with its distance to the record in the second tab and the years up to 2025 in the third:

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

**In five weeks the S&P 500 lost a third of its value.**

The bad news came from every side at once. Italy locked down the whole country, the World Health Organization [called the outbreak a pandemic](https://www.who.int/news/item/08-04-2020-who-timeline---covid-19){:target="_blank"}, and Russia and Saudi Arabia started a [price war over oil](/articles/oil-price-crash-2014) in the same days. Flights were cancelled, restaurants closed their doors and American states told people to stay home. Nobody could say how long it would last or how many companies would still be there at the end of it, and in that situation many investors simply wanted cash.

The turn came late in March, and it came just as abruptly. By August the index was back where it had started.

## No Fall of This Size Had Come So Fast

Crashes are part of the history of the stock market, but they usually take their time. To compare, I looked up every large fall since the late 1920s and counted how long it took the index to drop 30% below its record. The three fastest are the crash of 1929, which opened the Great Depression, the crash of 1987 and the one of 2020:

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

**The crash of 2020 got there faster than the crash of 1929 and the crash of 1987.**

In 1929 share prices had been bid up for years, often with borrowed money, and the fall started slowly before it turned into a panic. In 1987 the worst of it was one single day, Black Monday, when selling by computer programs fed on itself. Other large falls, such as the one after the internet bubble or during the financial crisis of 2008, took a year or more. What set 2020 apart is that a market at its highest level ever went straight into a fall of this size. There was no slow build-up of worry, because a few weeks earlier there had been nothing to worry about.

## Some Days Moved More Than a Normal Year

In a calm year like 2019 the index did not move as much as 4% on any day. In March 2020 that became ordinary. The daily changes over the first half of the year, and in the second tab the same changes compared with how restless the market had been before:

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

**For two weeks in March the market swung up and down almost every day.**

One Monday in the middle of March was the third worst day for the index since the 1920s, behind Black Monday and the worst day of the 1929 crash. Some of the best days in years fell in the same weeks, as investors reacted to each new announcement, first about the spread of the virus and then about what the government would do. For someone watching a pension or a savings account, it was hard to tell whether the worst was over or still to come.

## The Economy Fell After the Market Did

Share prices move on what investors expect, and the economic figures came later. In February the American unemployment rate was as low as it had been in decades. The rate since the early 1980s:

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

**Within two months unemployment went from about 3.5% to almost 15%.**

No month in this series had ever seen anything like it, not even the aftermath of the financial crisis. Shops, hotels, restaurants and airlines let people go almost at once, since they had no customers and did not know when they would return. By the time the worst figures were published in May, share prices were already well on their way back. Investors were no longer looking at what was happening that month, but at what the economy would look like a year or two later.

## Investors Paid More for Lower Profits

How can shares be at a record with so many people out of work? The price of a share depends on what the company earns and on what investors are willing to pay for those earnings. The price of the index, its earnings and the ratio of the two:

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

**Profits fell by about a third in 2020, and share prices still ended the year higher.**

There are two explanations for that, and they fit together. The first is that investors saw the lost year as temporary, a gap that would close once the shops opened again, and they turned out to be right. The second is what happened to interest rates. The Federal Reserve, the American central bank, [cut its rate](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm){:target="_blank"} early in March and then [to almost zero](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm){:target="_blank"}. On the day the market reached its low, it promised to buy government and mortgage bonds "[in the amounts needed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200323a.htm){:target="_blank"}", which told investors that it would not let the financial system seize up. A few days later Congress passed the [CARES Act](https://home.treasury.gov/policy-issues/coronavirus/about-the-cares-act){:target="_blank"}, which sent money to households, added to unemployment pay and supported businesses.

When savings and bonds pay close to nothing, shares look more attractive, and profits that lie years ahead count for more. I read the timing of the low as a sign that these measures turned the market, although prices alone can't prove it.

## Then and Now: In 2022 Rising Rates Worked the Other Way

Two years later the market had another large fall, and it was a very different one. The economy had reopened, people were spending again, and prices in the shops rose faster than they had in forty years, made worse by the war in Ukraine and its effect on energy. This time the central bank raised its rate to slow things down. Both falls up to their next record, with the interest rates in the other tabs:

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

**The fall of 2022 was smaller than the one of 2020, and it took four times as long to make good.**

There were few dramatic days in 2022. Prices ground lower over most of a year, and it took about two years before the index was at a record again. The difference with 2020 is that nobody came to the rescue, since the high inflation was the problem the central bank was trying to solve.

So when share prices fall, I would look at what interest rates do alongside them before I look at the size of the first days. In 2020 falling rates carried prices through a year of lost profits, and in 2022 rising rates held them back. These are two episodes and they differ in more than the interest rate, so I would not call it a law.


### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, and up to 31 December 2025 for the third tab of the first chart, from S&P Dow Jones Indices via FinancialModelingPrep. The monthly [unemployment rate](https://data-explorer.oecd.org/){:target="_blank"} of the OECD, 1983 to 2021. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, December 2019 to December 2021. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements and the daily "[par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"}" of the US Treasury, 2019 to 2024.

**How the series is built:** the S&P 500 is a price index without dividends, and before 1957 its history is that of the S&P Composite of 90 shares. Shiller's price is the average of the daily closes in a month, and his earnings are the reported earnings per share of the previous twelve months, interpolated between quarters. The policy rate is the midpoint of the federal funds target range on the day a change took effect.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record, and I kept the 12 falls of 20% or more. Days are trading days, with the record as day 0. Daily changes are percentage changes of the close, and the volatility multiple is a day's change divided by the standard deviation of the 252 changes before it. The changes in the policy rate and the yield are differences in percentage points, with the rates filled forward on days without a reading.

**Limits:** with dividends included the falls would be slightly smaller and the recoveries slightly quicker. Closing prices leave out the moves within a day. A trailing price-to-earnings ratio overstates the valuation in a year in which earnings fall and are expected to come back. What the Fed and Congress did comes from the sources named in the text, and their effect can't be measured from the prices.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Scott Baker, Nicholas Bloom, Steven Davis, Kyle Kost, Marco Sammon and Tasaneeya Viratyosin, "[The Unprecedented Stock Market Reaction to COVID-19](https://doi.org/10.1093/rapstu/raaa008){:target="_blank"}" (The Review of Asset Pricing Studies, 2020), which compares the daily moves of 2020 with earlier pandemics back to 1900. Niels Gormsen and Ralph Koijen, "[Coronavirus: Impact on Stock Prices and Growth Expectations](https://doi.org/10.1093/rapstu/raaa013){:target="_blank"}" (The Review of Asset Pricing Studies, 2020), which uses dividend futures to split the fall into expected growth and discount rates. Valentin Haddad, Alan Moreira and Tyler Muir, "[When Selling Becomes Viral: Disruptions in Debt Markets in the COVID-19 Crisis and the Fed's Response](https://doi.org/10.1093/rfs/hhaa145){:target="_blank"}" (The Review of Financial Studies, 2021), on the corporate bond market in March 2020 and how it reacted to the Fed's announcements.

{% include ft-charts-script.html %}
