---
title: "Dot-Com Bubble Explained: The Nasdaq's 78% Fall"
date: 2027-11-16 15:00:00 +0100
last_modified_at: 2027-05-25
permalink: /articles/dot-com-bubble-2000
excerpt: "Investors paid for the profits of the internet before they were made, and when that ended the Nasdaq lost close to four-fifths of its value and needed fifteen years to get back."
description: "The dot-com bubble explained with daily data: the Nasdaq rose 6.3 times in five years, lost 77.9% in 647 trading days and needed 15 years for a new record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the late 1990s the internet seemed set to change every business, and the stock market paid for that future years before it arrived."
cover:
  image: /assets/images/articles/dot-com-bubble-2000/cover.jpg
  alt: "Aerial photograph of Silicon Valley: rows of low office buildings and car parks along a motorway in north San Jose, with the towers of the city centre and a range of hills behind them."
  credit: "Silicon Valley, facing southward towards downtown San Jose, 1 June 2014, Coolcaesar, CC BY-SA 3.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Silicon_Valley,_facing_southward_towards_Downtown_San_Jose,_2014.jpg"
  position: "50% 60%"
  creator: "Coolcaesar"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In the second half of the 1990s the internet went from something used at universities to something in millions of offices and homes. The American economy was in the longest expansion it had known,[^nber] inflation was low, and investors were eager to buy into almost any company with a plan for the internet. Most of those young companies were listed on the Nasdaq, an electronic stock market, and its index, the Nasdaq Composite, rose year after year until it reached a record in March 2000. How much of that rise rested on profits, and how long did it take investors to get their money back once it ended? I follow the episode with the daily closes of the Nasdaq Composite from 1971 to 2025, Robert Shiller's monthly data on the earnings and valuation of the S&P 500, and the policy rate of the Federal Reserve.

## The Rise Was Steepest at the End

Many investors believed that computers and the internet would make companies far more productive for years to come, and they wanted to own the companies that would profit from it. The Nasdaq had started in 1971 and needed almost a quarter of a century to reach a thousand points. After that the thousands came much faster, and in the winter of 1999 to 2000 the index went from three thousand to five thousand points in a little over four months. The Nasdaq from 1995 to 2003, with the S&P 500, an index of large American companies, next to it in the second tab:

{% capture code_index %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^IXIC", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2024-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nasdaq = closes["^IXIC"].dropna()
sp500 = closes["^GSPC"].dropna()

index = pd.DataFrame({"Nasdaq Composite": nasdaq, "S&P 500": sp500}).loc["1995-01-03":"2003-12-31"].dropna()

# both with 10 March 1995 at 100
rebased = index / index.loc["1995-03-10"] * 100

# the multiple over every stretch of 1,260 trading days, about five years
five_years = (nasdaq / nasdaq.shift(1260)).dropna()
largest = five_years.agg(["max", "idxmax"])
largest_outside = five_years[(five_years.index < "1996-01-01") | (five_years.index > "2003-12-31")].agg(["max", "idxmax"])

# the first close above each round number, and the rise from the low of 8 October 1998
first_closes = {level: nasdaq[nasdaq >= level].index[0] for level in (1000, 2000, 3000, 4000, 5000)}
from_1998_low = nasdaq.loc["2000-03-10"] / nasdaq.loc["1998-10-08"] - 1
```
{% endcapture %}
{% include ft-chart.html id="dc-index" src="/assets/data/article-charts.json" label="Daily close of the Nasdaq Composite, 1995 to 2003, and the Nasdaq Composite next to the S&P 500" code=code_index mcp="What was the daily close of the Nasdaq Composite (^IXIC) and of the S&P 500 (^GSPC) on 10 March 1995, 10 March 2000 and 9 October 2002, and by how much did each index change between those dates?" %}

**In five years the Nasdaq grew to more than six times its level, while the broad market did not quite triple.** In more than fifty years of Nasdaq data no other five years come close.

Most of the rise came at the very end. In the autumn of 1998 Russia defaulted on its debt, and a large American hedge fund, Long-Term Capital Management, lost so much that the Federal Reserve Bank of New York brought its creditors together to take it over. It feared that a forced sale of the fund's positions would disrupt markets far beyond the fund itself.[^ltcm] Share prices fell sharply that autumn. From that low the Nasdaq more than tripled in the year and a half up to its record, and since the index is weighted by market value, its largest companies largely decided where it went.

## Prices Ran Far Ahead of Profits

A price can rise because profits rise, or because investors pay more for the same profits. Robert Shiller of Yale University measures which of the two it is with his cyclically adjusted price-to-earnings ratio: the price divided by the average earnings of the previous ten years, both after inflation, which evens out the ups and downs of the business cycle. His data covers the S&P 500 and has no earnings for the Nasdaq, so it shows the broad market, where valuations were lower than among the technology companies. The ratio from 1881 to 2003, with the late 1990s far above 1929, the year of the crash that opened the Great Depression:

{% capture code_cape %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "P/E", "CAPE", "Long Interest Rate"]].astype(float)

# price divided by ten years of real earnings
cape = shiller["CAPE"].loc["1881-01":"2003-12"]
record_before_1990 = cape.loc[:"1989-12"].agg(["max", "idxmax"])
average_1881_1994 = cape.loc[:"1994-12"].mean()
first_above_1929 = cape[cape > record_before_1990["max"]].index[0]

# price, twelve-month earnings and their ratio, with December 1994 at 100
parts = shiller.loc["1994-12":"2003-12", ["Price", "Earnings", "P/E"]]
indexed = parts / parts.loc["1994-12"] * 100
change_to_1999 = parts.loc["1999-12"] / parts.loc["1994-12"] - 1

# the earnings yield on ten-year earnings next to the long-term interest rate
earnings_yield = 1 / shiller["CAPE"].loc["1999-12"]
long_rate = shiller["Long Interest Rate"].loc["1999-12"]
```
{% endcapture %}
{% include ft-chart.html id="dc-cape" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio of the S&P 500, 1881 to 2003, and its price and earnings from 1994 to 2003" code=code_cape mcp="According to Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P 500 in September 1929, December 1994, December 1996 and December 1999, and what was its average from 1881 to 1994?" %}

**At the end of 1999 investors paid about three times as much for a dollar of profit as they had on average for more than a century.**

Profits did grow. Between the end of 1994 and the end of 1999 the earnings per share of the S&P 500 rose by more than half, which is a good result for five years. The price of the index more than tripled in the same time, so most of the rise came from investors paying more for each dollar of profit, on the expectation that the internet would deliver far higher profits later.

Some of the warnings came early. In December 1996 Alan Greenspan, the chairman of the Federal Reserve, asked in a speech how a central bank could know "when irrational exuberance has unduly escalated asset values".[^greenspan] In the summer of 1997 the ratio passed its record of 1929, and from there the Nasdaq still more than tripled. An investor who sold on valuation was right in the end, but looked wrong for almost three years.

Bonds made shares look expensive as well. For each dollar invested, a long-term government bond paid more than twice as much a year as the companies of the S&P 500 earned, taking their average earnings of the previous ten years. Shares at that price only made sense if profits would grow much faster than before.

## A Slow Fall With Sharp Rallies

There was no single event that ended the boom. The Federal Reserve had been raising its rate since the summer of 1999, worried that demand was growing faster than the economy could supply, and took its last and largest step in May 2000.[^may2000] Eli Ofek and Matthew Richardson, in a paper under Further reading, point to another pressure: early in 2000 the lock-up periods of many young internet companies ran out, which freed their insiders to sell shares they had been barred from selling since the listing. In the middle of April 2000 the Nasdaq lost a quarter of its value in a single week, which ended with its worst day since Black Monday, the crash of October 1987. The way down from the record, with the days of large moves and the rate of the Federal Reserve in the other tabs:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics, Toolkit

toolkit = Toolkit(["^IXIC", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2024-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nasdaq = closes["^IXIC"].dropna()
sp500 = closes["^GSPC"].dropna()
days = list(nasdaq.index)

# each close as a percentage below the highest close up to that day
below_record = (nasdaq / nasdaq.cummax() - 1).loc["2000-01-03":"2002-12-31"]
fall = nasdaq.loc["2002-10-09"] / nasdaq.loc["2000-03-10"] - 1
trading_days = days.index("2002-10-09") - days.index("2000-03-10")
fall_sp500 = sp500.loc["2002-10-09"] / sp500.loc["2000-03-24"] - 1

# daily moves, and each move in units of the volatility of the 252 moves before it
econometrics = Econometrics(data=nasdaq.to_frame("Nasdaq"))

moves = econometrics.get_move_significance(rounding=6)
change = moves["Return"]["Nasdaq"].astype(float)
change.index = change.index.astype(str)
multiple = moves["Volatility Multiple"]["Nasdaq"].astype(float)
largest_since = moves["Largest Since"]["Nasdaq"]

# trading days per year with a move of 3% or more
large_days = pd.DataFrame({
    "Falls": {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] <= -0.03).sum() for year in range(1995, 2004)},
    "Rises": {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] >= 0.03).sum() for year in range(1995, 2004)},
})

# the four rallies of 20% or more on the way down
rallies = {
    f"{low} to {high}": nasdaq.loc[high] / nasdaq.loc[low] - 1
    for low, high in (("2000-05-23", "2000-07-17"), ("2001-01-02", "2001-01-24"), ("2001-04-04", "2001-05-22"), ("2001-09-21", "2002-01-04"))
}

# the federal funds target
economics = Economics(start_date="1999-01-01", end_date="2002-12-31")

policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
policy.index = policy.index.astype(str)
policy = policy.reindex(nasdaq.index).ffill().loc["1999-01-04":"2002-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="dc-fall" src="/assets/data/article-charts.json" label="Distance of the Nasdaq Composite to its record close, 2000 to 2002, days with a move of 3 percent or more per year, and the federal funds target" code=code_fall mcp="What was the largest drawdown of the Nasdaq Composite (^IXIC) between 10 March 2000 and 31 December 2002 and on which date was its low, and how unusual was its daily move on 14 April 2000 in units of its trailing one-year volatility?" %}

**By the autumn of 2002 the Nasdaq had lost close to four-fifths of its value, and the broad market about half.**

The fall did not go in a straight line, which made it hard to sit through. Four times the index rallied by a fifth or more, and each rally peaked lower than the one before. Daily moves of 3% or more, which had been rare in the calm of 1995, came on almost one trading day in three in 2000.

Lower interest rates did not stop it. In January 2001 the Federal Reserve cut its rate between two of its scheduled meetings, and the Nasdaq had its best day in the whole series.[^jan2001] By then the economy itself was turning, and a recession started in March 2001. The attacks of 11 September closed the American stock markets for several days, and on the day they reopened the Federal Reserve cut once more.[^sept2001] By the end of that year the Fed's rate had come down to below 2%, and the index still went on falling for another nine months.

Profits had now started to fall as well. So at first investors paid less for the same profits, and later the profits fell as well. Even at the bottom, the ten-year ratio of the broad market was still well above its long-run average.

## The Long Way Back

A fall of close to four-fifths needs the index to grow to four and a half times its low before it is back where it started. A drawdown, the distance of a price to its highest earlier level, shows how long that takes. That is [what volatility leaves out of a fall that runs over months](/articles/risk-exposure-major-indices-finance-toolkit), because volatility only measures how much prices swing. The Nasdaq against its record of March 2000, in dollars and adjusted for consumer prices:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2025-12-31", benchmark_ticker=None)

nasdaq = toolkit.get_historical_data()["Close"].dropna().astype(float)
nasdaq.index = nasdaq.index.astype(str)
days = list(nasdaq.index)

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

consumer_prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)
consumer_prices.index = consumer_prices.index.astype(str)

# each close divided by the consumer prices of its month, with March 2000 at 1
deflator = pd.Series(nasdaq.index.str[:7].map(consumer_prices).to_numpy(), index=nasdaq.index) / consumer_prices.loc["2000-03"]
record = nasdaq.loc["2000-03-10"]
since_record = pd.DataFrame({"In dollars": nasdaq / record - 1, "After consumer prices": nasdaq / deflator / record - 1})
since_to_2025 = since_record.loc["2000-03-10":"2025-12-31"]
since_record = since_to_2025.loc[:"2018-01-31"]

# the first close above the record, in dollars and after consumer prices
first_above = since_record[since_record > 0].apply(lambda column: column.first_valid_index())
days_to_record = days.index(first_above["In dollars"]) - days.index("2000-03-10")
lowest = since_record.agg(["min", "idxmin"])

# where the index closed 2025, as a multiple of the record, in dollars and after consumer prices
end_of_2025 = since_to_2025.iloc[-1] + 1

# every fall of 20% or more from a record close up to 2024, with the trading days to the next record
history = nasdaq.loc[:"2024-12-31"]
highest = history.cummax()
falls = []
start, below = 0, False
for position, level in enumerate(history.to_numpy()):
    if level >= highest.iloc[position]:
        if below:
            low = int(history.iloc[start : position + 1].to_numpy().argmin()) + start
            if history.iloc[low] / history.iloc[start] - 1 <= -0.20:
                falls.append({"Record": days[start], "Low": days[low], "Next record": days[position],
                              "Fall": history.iloc[low] / history.iloc[start] - 1, "Days from record to record": position - start})
        start, below = position, False
    else:
        below = True
falls = pd.DataFrame(falls)
```
{% endcapture %}
{% include ft-chart.html id="dc-recovery" src="/assets/data/article-charts.json" label="The Nasdaq Composite as a percentage above or below its close of 10 March 2000, in dollars and adjusted for consumer prices, 2000 to January 2018 and 2000 to 2025" code=code_recovery mcp="On which date did the Nasdaq Composite (^IXIC) first close above its record close of 10 March 2000, how many trading days was that after the record, how far below that record did it close on 31 October 2007 and on 9 March 2009, and how many times that record was its close on 31 December 2025, in dollars and adjusted for consumer prices with Robert Shiller's data?" %}

**It took until the spring of 2015 for the Nasdaq to close above its record of March 2000 again.** Between 1971 and 2024 no other fall of the index came close to that.

The first recovery did not get far. By the autumn of 2007 the index had made up only part of the loss, and in the financial crisis that followed, when Lehman Brothers went bankrupt and banks around the world had to be rescued, it fell back almost to its low of 2002.

Prices in the shops had risen by more than a third over those fifteen years, so the record of 2015 was a record in dollars only. Adjusted for consumer prices, the index first closed above its level of March 2000 early in 2018, almost eighteen years after the peak.

From there it went much further. In December 2025 the Nasdaq closed at more than four and a half times its record of March 2000, or almost two and a half times once adjusted for consumer prices.

## Then and Now: The Fall After 2021 Was Over Quickly

Two decades later the Nasdaq had a run that looked much like the one of the late 1990s. Technology shares led the market through the pandemic years, and in November 2021 the index set a record at about three times its level of five years before, while the ten-year ratio of the broad market was at its highest since 2000. Then the Federal Reserve began to raise its rate to fight inflation, and the index lost more than a third over the following year. Both falls day by day from their record, with the profits and the valuation of the S&P 500 in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-02-05", end_date="2024-12-31", benchmark_ticker=None)

nasdaq = toolkit.get_historical_data()["Close"].dropna().astype(float)
nasdaq.index = nasdaq.index.astype(str)
days = list(nasdaq.index)

# the change since each record close, by trading day, the second one up to its next record
paths = {}
for label, record, next_record in (("2000", "2000-03-10", None), ("2021", "2021-11-19", "2024-02-29")):
    position = days.index(record)
    end = days.index(next_record) + 1 if next_record else position + 1001
    paths[label] = pd.Series((nasdaq.iloc[position:end] / nasdaq.iloc[position] - 1).to_numpy())
paths = pd.DataFrame(paths)

fall_2022 = nasdaq.loc["2022-12-28"] / nasdaq.loc["2021-11-19"] - 1
days_to_low = days.index("2022-12-28") - days.index("2021-11-19")
days_to_record = days.index("2024-02-29") - days.index("2021-11-19")
five_years_before = nasdaq.loc["2021-11-19"] / nasdaq.iloc[days.index("2021-11-19") - 1260]

# earnings and valuation of the S&P 500 over the 36 months after each record
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Earnings", "CAPE", "Long Interest Rate"]].astype(float)
months = list(shiller.index)

after = {}
for label, month in (("2000", "2000-03"), ("2021", "2021-11")):
    position = months.index(month)
    after[f"Earnings {label}"] = (shiller["Earnings"].iloc[position : position + 37] / shiller["Earnings"].iloc[position] * 100).to_numpy()
    after[f"CAPE {label}"] = shiller["CAPE"].iloc[position : position + 37].to_numpy()
after = pd.DataFrame(after)

long_rates = shiller["Long Interest Rate"].loc[["2000-03", "2021-11"]]
```
{% endcapture %}
{% include ft-chart.html id="dc-then-now" src="/assets/data/article-charts.json" label="The Nasdaq Composite after its record closes of 10 March 2000 and 19 November 2021, with the earnings and valuation of the S&P 500 after each" code=code_then_now mcp="How far did the Nasdaq Composite (^IXIC) fall from its record close of 19 November 2021 to its low of 28 December 2022, on which date did it first close above that record again, and how does that compare with its fall from 10 March 2000 to 9 October 2002?" %}

**This time the index was back at a record after a little over two years.** Its low came about a year after the record, when the index of 2000 still had more than a year of falling ahead of it.

The largest difference was in the profits. Within two years of the record of 2000 the earnings of the S&P 500 had roughly halved. After the record of 2021 they fell by less than a tenth, then recovered, and three years on they were higher than at the record. The valuation followed: after 2000 the ten-year ratio fell by half, while after 2021 it fell for a while and then came back close to where it had been.

My reading of these two episodes is that a high valuation says how far prices can fall, and little about when or whether they will. Two episodes are a small sample, though. What I would watch next to a high ratio is the profits underneath it. In 2000 a large part of the price rested on profits that had yet to be made, and when they did not come, the way back took most of a generation. In 2021 the profits were there, and after a small dip they grew again. The ten-year ratio, the twelve-month earnings and the long-term interest rate show which of these two situations a market is in, though only the profits of the years after can settle it.

[^nber]: [National Bureau of Economic Research, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}
[^ltcm]: [Alan Greenspan, testimony on Long-Term Capital Management, 1 October 1998](https://www.federalreserve.gov/boarddocs/testimony/1998/19981001.htm){:target="_blank"}
[^greenspan]: [Alan Greenspan, speech on central banking in a democratic society, 5 December 1996](https://www.federalreserve.gov/boarddocs/speeches/1996/19961205.htm){:target="_blank"}
[^may2000]: [Federal Reserve, statement of 16 May 2000](https://www.federalreserve.gov/boarddocs/press/general/2000/20000516/){:target="_blank"}
[^jan2001]: [Federal Reserve, statement of 3 January 2001](https://www.federalreserve.gov/boarddocs/press/general/2001/20010103/){:target="_blank"}
[^sept2001]: [Federal Reserve, statement of 17 September 2001](https://www.federalreserve.gov/boarddocs/press/general/2001/20010917/){:target="_blank"}

### Data and method

**Source:** the daily closes of the Nasdaq Composite from 5 February 1971 to 31 December 2025 and of the S&P 500 from that day to 31 December 2024, from Nasdaq and S&P Dow Jones Indices via FinancialModelingPrep. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, 1881 to 2025: price, earnings, consumer prices, the long-term interest rate and the cyclically adjusted price-to-earnings ratio of the S&P 500. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1999 to 2002.

**How the series is built:** both indices are price indices without dividends. The Nasdaq Composite holds every share listed on the Nasdaq exchange, weighted by market value, and started at 100 on 5 February 1971. Shiller's price is the average of the daily closes in a month, his earnings are the reported earnings per share of the previous twelve months, interpolated between quarters, and his ten-year ratio divides the real price by the average real earnings of the previous ten years. The policy rate is the federal funds target on the day a change took effect.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record, and days are trading days, with the record as day 0. A five-year multiple is the close divided by the close 1,260 trading days earlier. Daily moves are percentage changes of the close, and the volatility a move is compared with is the standard deviation of the 252 changes before it. For the series after consumer prices I divided each close by the consumer price index of its month, with March 2000 at 1. In the last chart the earnings of the S&P 500 are set at 100 in the month of each Nasdaq record.

**Limits:** the valuation and the earnings are those of the S&P 500, because there is no long earnings series for the Nasdaq Composite, where valuations were higher and many companies had no earnings at all. The index of 2015 was not the index of 2000, as companies that failed dropped out and new ones came in, so the recovery of the index is not the recovery of a portfolio bought at the peak. Monthly consumer prices are applied to daily closes. What the Fed did comes from the sources named in the text, and its effect can't be measured from the prices.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Econometrics docs](/projects/financetoolkit/docs/econometrics), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Campbell and Robert Shiller, "[Valuation Ratios and the Long-Run Stock Market Outlook](https://doi.org/10.3905/jpm.24.2.11){:target="_blank"}" (The Journal of Portfolio Management, 1998), which used the ten-year ratio two years before the peak to argue that returns would be poor. Eli Ofek and Matthew Richardson, "[DotCom Mania: The Rise and Fall of Internet Stock Prices](https://doi.org/10.1111/1540-6261.00560){:target="_blank"}" (The Journal of Finance, 2003), on the valuation of internet shares and the part that expiring lock-ups played in the turn. Markus Brunnermeier and Stefan Nagel, "[Hedge Funds and the Technology Bubble](https://doi.org/10.1111/j.1540-6261.2004.00690.x){:target="_blank"}" (The Journal of Finance, 2004), which shows that hedge funds held technology shares on the way up instead of betting against them.

{% include ft-charts-script.html %}
