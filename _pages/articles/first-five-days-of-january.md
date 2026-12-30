---
title: "The First Five Days of January"
seo_title: "First Five Days of January Tested: S&P 500, 1949 to 2025"
date: 2037-01-20 15:00:00 +0100
last_modified_at: 2037-01-20
permalink: /articles/first-five-days-of-january
excerpt: "From 1949 to 2025 the first five trading days called the S&P 500's year right in 70% of years, less often than saying 'up' every year (74%). A weak start did come before weaker years on average, but any start from four days to a month said the same."
description: "The first five days of January tested on the S&P 500, 1949 to 2025, and in twelve markets: less accurate than always saying up, and moving to cash did not pay."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "When the stock market rises in the first week of January, the year usually follows, says a well-known rule. Most years end higher anyway, and that changes how good the rule looks."
key_points:
  - "From 1949 to 2025 the S&P 500's first five trading days called the full year right in 70% of years, while saying 'up' every year was right in 74%."
  - "The rest of the year rose 12.3% on average after an up start and 3.3% after a down one, but the first four days, the first two weeks or the first month gave about the same gap, and in other markets most of it came from years when the markets moved together."
  - "After a down start the market still beat Treasury bills over the rest of the year in 56% of years, and moving to bills after one earned 11.5% a year from 1949 to 2025, against 11.7% for staying invested."
cover:
  image: /assets/images/articles/first-five-days-of-january/cover.jpg
  alt: "Medieval painting of a New Year's feast: the Duke of Berry in a blue robe sits at a long table laid with gold dishes, while courtiers in red, green and blue robes crowd around him and servants carve the food."
  credit: "January, Très Riches Heures du duc de Berry, Limbourg brothers, about 1412 to 1416, public domain (Musée Condé, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Les_Tr%C3%A8s_Riches_Heures_du_duc_de_Berry_Janvier-2.jpg"
  position: "50% 12%"
  creator: "Limbourg brothers"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1949 to 2025 the S&P 500 rose over the first five trading days of January in 50 years, and 42 of those years ended higher. That is the record behind one of Wall Street's best-known calendar rules: a good first week means a good year.

The first five days tell you less about the rest of the year than that record suggests. Since 1949 the market rose in 74% of all years, so a forecaster who said "up" every year without looking at January was right more often than the five-day rule, which was right in 70%. A weak start did come before a weaker rest of the year on average, but a start of four days, two weeks or a whole month said the same, and an investor who moved to cash after a weak start ended up with about what staying invested earned.

The textbook says shares pay a reward for their risk over cash, and that a pattern everyone can see should not keep working. This test is only about whether the first week says something about the rest of the year. It doesn't question that shares pay off: after weak starts they still rose on average and still beat cash in most years. I use the daily closing prices of the S&P 500 from 1928, those of twelve other stock indices from as far back as Yahoo Finance has them, and Kenneth French's daily US market returns, all to December 2025.

## Saying "Up" Every Year Did Better

The rule comes from the Stock Trader's Almanac, which calls the first five days of January its "early warning system". Its own count from 1949 says that 42 of the 50 up starts were followed by an up year, against 15 of the 27 down starts.[^almanac] The S&P 500's daily data gives exactly the same counts. Setting the rule against a forecast that always says "up":

{% capture code_calls %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# Yahoo Finance has the index from December 1927, further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"]
close.index = close.index.to_timestamp()

# the change over the first five trading days, the rest of the year after them and the full year
rows = []
for year in range(1949, 2026):
    start, this_year = close[: f"{year - 1}-12-31"].iloc[-1], close[str(year)]
    fifth, end = this_year.iloc[4], this_year.iloc[-1]
    rows.append((year, fifth / start - 1, end / fifth - 1, end / start - 1))
years = pd.DataFrame(rows, columns=["Year", "First five days", "Rest", "Full year"]).set_index("Year")

# how often the first five days called it right, against saying "up" every year
signal = years["First five days"] > 0
print("full year", (signal == (years["Full year"] > 0)).mean(), (years["Full year"] > 0).mean())
print("rest of the year", (signal == (years["Rest"] > 0)).mean(), (years["Rest"] > 0).mean())
print("up years after an up start", (years["Full year"][signal] > 0).sum(), "of", signal.sum())
print("up years after a down start", (years["Full year"][~signal] > 0).sum(), "of", (~signal).sum())
```
{% endcapture %}
{% include ft-chart.html id="ffd-calls" src="/assets/data/article-charts.json" label="Share of years in which the S&P 500's first five trading days matched the full year or the rest of the year, against saying up every year, 1949 to 2025" code=code_calls mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1948 and December 2025, in what share of years did the sign of the change over the first five trading days of January match the sign of the full-year change and of the change from the fifth trading day to the end of December, and in what share of years did the index rise?" %}

**From 1949 to 2025 the first five days called the full year right in 70% of years, while saying "up" every year was right in 74%.**

The 42 out of 50 sounds strong because most years are good years. In the 27 years with a weak start, the market still ended higher 15 times, so the warning was wrong more often than right. The full year also includes the five days themselves, which gives the rule a small head start. Measured only over the part of the year it is meant to forecast, from the sixth trading day to December, it was right in 66% of years against 70% for always saying "up".

## A Weak Start Came Before a Weaker Year

A forecast can be right less often and still be useful, if the years it warns about turn out much worse. On average they did. Splitting the years since 1949 into two halves:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"]
close.index = close.index.to_timestamp()

rows = []
for year in range(1949, 2026):
    start, this_year = close[: f"{year - 1}-12-31"].iloc[-1], close[str(year)]
    rows.append((year, this_year.iloc[4] / start - 1, this_year.iloc[-1] / this_year.iloc[4] - 1))
years = pd.DataFrame(rows, columns=["Year", "First five days", "Rest"]).set_index("Year")

# the rest of the year after an up start and after a down start
for first, last in [(1949, 2025), (1949, 1987), (1988, 2025)]:
    x = years.loc[first:last]
    up = x["First five days"] > 0
    print(first, last, x["Rest"][up].mean(), x["Rest"][~up].mean())
```
{% endcapture %}
{% include ft-chart.html id="ffd-periods" src="/assets/data/article-charts.json" label="Average S&P 500 price change from the fifth trading day to December after up and down starts, 1949 to 2025 and its two halves" code=code_periods mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1948 and December 2025, what was the average change from the fifth trading day of January to the end of December in years when the first five trading days rose and in years when they fell, for 1949 to 2025, 1949 to 1987 and 1988 to 2025?" %}

**From 1949 to 2025 the S&P 500 rose 12.3% over the rest of the year after an up start and 3.3% after a down one, a gap just large enough not to be chance.**

The gap was there in both halves, and larger in the first, when the rest of the year after a down start was close to flat. From 1988 a weak start was followed by a rise of about 6% on average, and the gap with the up starts could simply be chance. Before 1949 the data can't settle it. The New York Stock Exchange also traded on Saturdays until 1952, the daily price history leaves those sessions out, and counting them or not turns the result for the 1930s and 1940s around.

## Any Start of the Year Said About the Same

If five days carry something special, a shorter or a longer window should do worse. Counting anything from the first trading day to the first twenty, and doing the same test with the first five days of every month:

{% capture code_length %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"]
close.index = close.index.to_timestamp()

# the first 1 to 20 trading days of January as the signal for the rest of the year
by_days = {}
for days in range(1, 21):
    rows = []
    for year in range(1949, 2026):
        start, this_year = close[: f"{year - 1}-12-31"].iloc[-1], close[str(year)]
        rows.append((this_year.iloc[days - 1] / start - 1, this_year.iloc[-1] / this_year.iloc[days - 1] - 1))
    x = pd.DataFrame(rows, columns=["Signal", "Rest"])
    up = x["Signal"] > 0
    by_days[days] = x["Rest"][up].mean() - x["Rest"][~up].mean()

# the first five trading days of every month as the signal for the 245 trading days after them
by_month = {}
for month in range(1, 13):
    rows = []
    for year in range(1949, 2026):
        pos = np.where((close.index.year == year) & (close.index.month == month))[0]
        if len(pos) < 5 or pos[4] + 245 >= len(close):
            continue
        start, fifth, after = close.iloc[pos[0] - 1], close.iloc[pos[4]], close.iloc[pos[4] + 245]
        rows.append((fifth / start - 1, after / fifth - 1))
    x = pd.DataFrame(rows, columns=["Signal", "After"])
    up = x["Signal"] > 0
    by_month[month] = x["After"][up].mean() - x["After"][~up].mean()

print(pd.Series(by_days).round(3).to_dict())
print(pd.Series(by_month).round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="ffd-length" src="/assets/data/article-charts.json" label="Gap in the S&P 500's later return between up and down starts, by number of January trading days counted and by month, 1949 to 2025" code=code_length mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1948 and December 2025, for the first 1 to 20 trading days of January, what was the average change from the last of those days to the end of December when they rose minus when they fell?" %}

**Counting the first four days, two weeks or the whole month of January gave about the same gap of 5 to 11 percentage points, so five days was one choice among many.** Only the first one or two days said nothing, and three days little.

A simpler reading fits better: a weak start of the year is often part of a weak stretch for the market, whatever number of days you count. That is my reading; the data shows the gaps, not why they are there. It also means the first week adds little to the [January barometer](/articles/january-barometer), the same rule for the whole month, which the first five days are part of.

The month does seem to matter. Of the first five days of the twelve months, January's came before the largest gap, with February next, and in most other months the gap was small or went the other way. With twelve months to choose from, one of them is bound to stand out, so January's lead is less special than it looks.

## Other Markets Moved With the Same Bad Years

A habit of investors at the start of the year should show up outside the US as well. In twelve other stock markets, from Toronto to Sydney, each over all the years Yahoo Finance has for it:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN", "^AXJO"]
toolkit = Toolkit(indices, start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")

results = {}
for index in indices:
    close = historical["Close"][index].dropna()
    close.index = close.index.to_timestamp()
    # leave out local holidays, on which the last price is repeated
    close = close[close.diff() != 0]
    rows = []
    for year in range(close.index[0].year + 1, 2026):
        start, this_year = close[: f"{year - 1}-12-31"].iloc[-1], close[str(year)]
        rows.append((this_year.iloc[4] / start - 1, this_year.iloc[-1] / this_year.iloc[4] - 1))
    years = pd.DataFrame(rows, columns=["First five days", "Rest"])
    up = years["First five days"] > 0
    results[index] = {
        "Gap": years["Rest"][up].mean() - years["Rest"][~up].mean(),
        "Called right": (up == (years["Rest"] > 0)).mean(),
        "Always up": (years["Rest"] > 0).mean(),
    }
results = pd.DataFrame(results).T.sort_values("Gap")
```
{% endcapture %}
{% include ft-chart.html id="ffd-markets" src="/assets/data/article-charts.json" label="Rest-of-year price change after an up start minus after a down start in twelve stock indices, from each index's first full year to 2025" code=code_markets mcp="Using the daily closing prices from Yahoo Finance of the FTSE 100 ^FTSE, the DAX ^GDAXI, the Nikkei 225 ^N225, the S&P/TSX ^GSPTSE and the S&P/ASX 200 ^AXJO up to December 2025, what was the average change from the fifth trading day of January to the end of December after the first five trading days rose and after they fell?" %}

**In nine of the twelve markets the rest of the year did better after an up start, but compared within the same year the gap was about one and a half percentage points, a difference that could simply be chance.**

The Dutch, Spanish and Japanese markets showed a gap too large to be chance on their own, and India leaned the other way. Most of these histories start in the 1980s or 1990s and share the same bad years. In 2000, as the dot-com bubble burst, ten of the twelve markets started the year weak and most of them kept falling, and in 2008, the year of the financial crisis, eleven started weak and all twelve fell. Set against the other markets in the same year, a market with a good first week did about as well afterwards as one with a bad first week, so the gap comes from the bad years the markets shared. As a forecast it did better than always saying "up" only in Spain.

## Moving to Cash After a Weak Start Came Out Even

Someone who acts on a weak start sells and holds cash until the end of the year, so the test that counts for them is the market against Treasury bills, short-term loans to the US government that pay close to the interest rate of the day. Including dividends and the interest on the bills:

{% capture code_cash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1947-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the signal: did the S&P 500 fall over its first five trading days?
close = toolkit.get_historical_data(period="daily")["Close"]
close.index = close.index.to_timestamp()

# Kenneth French's daily US market return, with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
factors.index = factors.index.to_timestamp()
market = factors["Mkt-RF"] + factors["RF"]
bills = factors["RF"]

rows = []
for year in range(1949, 2026):
    this_year = close[str(year)]
    fifth_day, up = this_year.index[4], this_year.iloc[4] > close[: f"{year - 1}-12-31"].iloc[-1]
    m, b = market[str(year)], bills[str(year)]
    first = (1 + m[m.index <= fifth_day]).prod()
    rest, rest_bills = (1 + m[m.index > fifth_day]).prod(), (1 + b[b.index > fifth_day]).prod()
    held = first * rest - 1
    switched = first * (rest if up else rest_bills) - 1
    # an assumed cost of 0.25% per switch, out after the fifth day and back in at the end of December
    after_costs = first * (rest if up else rest_bills * 0.995) - 1
    rows.append((year, up, rest - rest_bills, held, switched, after_costs))
years = pd.DataFrame(rows, columns=["Year", "Up start", "Above bills", "Held", "Bills after a down start", "After costs"]).set_index("Year")

for first, last in [(1949, 2025), (1949, 1987), (1988, 2025)]:
    x = years.loc[first:last]
    beat_bills = (x["Above bills"][~x["Up start"]] > 0).mean()
    per_year = (1 + x[["Held", "Bills after a down start", "After costs"]]).prod() ** (1 / len(x)) - 1
    print(first, last, beat_bills, per_year.round(4).to_dict())
growth = (1 + years[["Held", "Bills after a down start"]]).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="ffd-cash" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the US stock market held all year and with Treasury bills for the rest of the year after a down start, 1948 to 2025" code=code_cash mcp="Using Kenneth French's daily US market return and Treasury bill rate and the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the yearly return from 1949 to 2025 of holding the market all year, against holding bills from the sixth trading day to the end of December in years when the S&P 500 fell over its first five trading days?" %}

**From 1949 to 2025 moving to bills after a weak start earned 11.5% a year, against 11.7% for staying in the market all year.** It did so with smaller swings from year to year, because it sat out some of the worst years, such as 1974, in the bear market that followed the oil embargo, and 2008.

The two halves went different ways. Up to 1987 switching came out ahead, by about half a percentage point a year. From 1988 it fell behind by about one point a year, because the market beat bills after seven in ten weak starts. Over the whole period the market beat bills after 56% of the weak starts, so the rule gave up the stock market's return in more years than it saved it. After an assumed cost for selling and buying back, and before taxes on the sales, switching fell a little further behind.

## Two Years Show How Little It Takes

The rule treats every fall as a warning, however small, and a few years decide the averages. In each of the 27 years with a weak start, the S&P 500 over the rest of the year:

{% capture code_down %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1947-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="daily")
close = historical["Close"]
close.index = close.index.to_timestamp()

rows = []
for year in range(1949, 2026):
    start, this_year = close[: f"{year - 1}-12-31"].iloc[-1], close[str(year)]
    fifth, end = this_year.iloc[4], this_year.iloc[-1]
    rows.append((year, fifth / start - 1, end / fifth - 1, end / start - 1))
years = pd.DataFrame(rows, columns=["Year", "First five days", "Rest", "Full year"]).set_index("Year")

# every year with a down start, and the gap with and without 2008
down = years[years["First five days"] <= 0]
print(down.round(3))
for x in [years, years.drop(2008)]:
    up = x["First five days"] > 0
    print(x["Rest"][up].mean() - x["Rest"][~up].mean())

# leaving out starts that moved less than 1% either way
big = years[years["First five days"].abs() >= 0.01]
print(((big["First five days"] > 0) == (big["Full year"] > 0)).mean(), (big["Full year"] > 0).mean())
```
{% endcapture %}
{% include ft-chart.html id="ffd-down" src="/assets/data/article-charts.json" label="S&P 500 price change from the fifth trading day to December in each year the first five trading days fell, 1949 to 2025" code=code_down mcp="Using the daily closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1948 and December 2025, in which years did the index fall over the first five trading days of January, and what was its change from the fifth trading day to the end of December in each of those years?" %}

**The worst year after a weak start was 2008, when the S&P 500 lost another 35% after the first week; without it the gap between up and down starts shrinks from 9 to about 7.5 percentage points.** That leaves it right on the line between a real effect and chance, so the result hangs on a handful of bad years.

At the other end, in 2024 the first five days fell by about a tenth of a percent, the rule gave a warning, and the market went on to rise by almost a quarter. Leaving out the years in which the first week moved less than 1% either way doesn't help the rule either: it then called the year right in 70% of cases, still less often than saying "up" every year.

## What This Means for a Market Outlook

The first five days of January look like a good forecast mainly because the stock market rises in most years. Since 1949 a weak first week did come before a weaker rest of the year on average, but any start from four days to a month said the same, the gap in other markets came from the years they shared, and acting on it cost about as much as it saved. For a professional it is no reason to change an allocation or a return assumption in the second week of January: after weak starts shares still beat cash in most years. The figure to watch is how the rest of the year goes after weak starts in each new decade, and whether the gap from 1988 holds up or fades as more years come in.

[^almanac]: [Jeffrey Hirsch and Christopher Mistal, January Trifecta Update: First Five Days Positive – Tune Out the Noise, Stock Trader's Almanac, 8 January 2026](https://stocktradersalmanac.com/Alert/20260108_1.aspx){:target="_blank"}

### Data and method

**Source:** the daily closing prices of the S&P 500 from December 1927 to December 2025 and those of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35, Nikkei 225, Hang Seng, KOSPI, Sensex and S&P/ASX 200 from the first day Yahoo Finance has for each, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1928 to December 2025.

**How the series is built:** the index returns are price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** for each year I took the price change from the last close of the previous year to the fifth trading day and the change from the fifth trading day to the end of December, and compared the second after starts that rose and fell, with a t-value that allows for different variances; I call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. A call is right when the first five days and the period after them moved the same way. The count starts in 1949, as the Almanac's does, and I split it into two halves of 39 and 38 years. For the other indices I left out the days on which Yahoo Finance repeats the last price because the market was closed. For the other months I measured the 245 trading days after each month's fifth day, which overlap. For cash I compounded French's daily returns from the day after the S&P 500's fifth trading day, held bills to the end of December after a down start and assumed a cost of 0.25% per switch, which is not a measured cost.

**Limits:** 77 years in the S&P 500 and 28 to 60 per market are few, and since 1988 there were only 13 down starts. Before 1952 the NYSE also traded on Saturdays, which the daily price history leaves out. From 1949 to 1952 counting them changes no start, but before 1949 it changes four, so those years are left out of the main count. The rule, its length and its month were chosen after others had looked at the data. Index returns are before costs and taxes. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and French's files ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Cooper, John McConnell and Alexei Ovtchinnikov, [The Other January Effect](https://doi.org/10.1016/j.jfineco.2006.03.001){:target="_blank"} (Journal of Financial Economics, 2006), on January's return as a forecast of the rest of the year. Martin Bohl and Christian Salm, [The Other January Effect: International Evidence](https://doi.org/10.1080/13518470903037953){:target="_blank"} (European Journal of Finance, 2010). For the turn of the year itself, [the Santa Claus rally](/articles/santa-claus-rally), and for January's own return, [the January effect](/articles/january-effect).

{% include ft-charts-script.html %}
