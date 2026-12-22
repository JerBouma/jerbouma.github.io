---
title: "Do Stocks Fall When the Fed Raises Rates?"
seo_title: "Stocks During Fed Rate Hikes: 16 Hiking Cycles, 1954 to 2023"
date: 2033-03-15 15:00:00 +0100
last_modified_at: 2033-12-20
permalink: /articles/stocks-during-rate-hikes
excerpt: "In 13 of the Fed's 16 hiking cycles from 1954 to 2023, the S&P 500 was higher at the last hike than at the first. It rose at about 5% a year while the Fed hiked, against about 10% at other times, a gap that could simply be chance."
description: "How did stocks do during Fed rate hikes? From 1954 to 2023 the S&P 500 ended higher in 13 of 16 hiking cycles, while earnings rose and valuations mostly fell."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Higher interest rates make future profits worth less, so a Fed that keeps raising them should be bad news for shares. Seventy years of US hiking cycles show what shares did while it happened."
key_points:
  - "In 13 of the Fed's 16 hiking cycles from 1954 to 2023, the S&P 500 was higher at the last hike than at the first, and in the other three it was less than 3% lower."
  - "Shares rose at about 5% a year while the Fed was hiking and about 10% at other times, a gap that could simply be chance. Earnings rose in 14 of the 16 cycles, while the price paid for them fell in 11."
  - "With dividends and after inflation, shares lost ground in five cycles, four of them in the inflation of the late 1960s and 1970s. The last hike is only known once the Fed starts to cut."
cover:
  image: /assets/images/articles/stocks-during-rate-hikes/cover.jpg
  alt: "A black and white photograph of the Federal Reserve Board's marble building in Washington, with a lawn in front and oak leaves framing the view."
  credit: "Eccles Building, Board of Governors of the Federal Reserve System, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:US_Federal_Reserve_Eccles_Building_1937.jpg"
  position: "50% 45%"
  creator: "Board of Governors of the Federal Reserve System"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 17 March 2022 the Federal Reserve's first rate hike in more than three years took effect. Ten more followed, and by July 2023 the target was 5.25% to 5.5%, up from close to zero. Along the way the S&P 500 fell almost a fifth, but on the day of the last hike it was about 3% higher than on the day of the first.

Do stocks fall when the Fed raises rates? Over a whole hiking cycle, mostly not. In 13 of the 16 US hiking cycles from 1954 to 2023, the S&P 500 was higher at the last hike than at the first, and in the other three it was less than 3% lower. Shares did rise more slowly than at other times, at about 5% a year against about 10%. Rising profits carried them, while the price investors paid for those profits fell in most cycles. The test covers what shares did while the Fed was hiking, so it mixes the hikes with the strong economy that led to them. I use the US policy rate from 1954, the S&P 500's daily closes and Robert Shiller's data on earnings, dividends and inflation, all to December 2025.

## Higher Rates Should Weigh on Share Prices

The textbook view is that higher interest rates are bad for shares. A higher rate makes future profits worth less today and makes bonds a better alternative. Next to that, borrowing gets dearer for companies and households. Ben Bernanke and Kenneth Kuttner measured the effect on the day of a Fed decision in 2005: an unexpected change of a quarter point in the Fed's target moved broad US stock indexes by about 1% the other way.[^bk]

A hiking cycle is a different thing from one surprise. The Fed raises rates when the economy is running strong and inflation is picking up, and those are also years in which company profits grow. A hiking cycle here is a rise in the policy rate that lasted at least six months and ended in a first cut, from the first hike to the last. Before the mid-1980s the Fed didn't announce a target, so for those years it is the rise of the market rate it steered. That gives 16 cycles from 1954 to 2023, which took up about 28 of the 71 years:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")

rate = economics.get_central_bank_policy_rate(countries="United States")["United States"].dropna()

rate.index = pd.to_datetime(rate.index.astype(str))
average = rate.resample("ME").mean()
average.index = average.index.to_period("M")

# until November 1985 (no announced target): a cycle runs from the month after a low of the monthly average
# to the next peak, when the rate turns by at least 0.75 points both ways and the peak comes six months or more after the low
cycles, direction, best, best_at, low_at = [], 1, average.iloc[0], average.index[0], average.index[0]
for month, value in average.loc[:"1985-11"].items():
    if direction > 0 and value > best:
        best, best_at = value, month
    elif direction > 0 and best - value >= 0.0075 - 1e-9:
        if (best_at - low_at).n >= 6:
            cycles.append(((low_at + 1).start_time, best_at.start_time))
        direction, best, best_at = -1, value, month
    elif direction < 0 and value < best:
        best, best_at = value, month
    elif direction < 0 and value - best >= 0.0075 - 1e-9:
        direction, best, best_at, low_at = 1, value, month, best_at

# from December 1985, the Fed's target: from the first hike after a cut to the last hike before the next cut,
# when that cut comes six months or more after the first hike and there were at least two hikes
changes = rate.loc["1985-12-19":].diff().dropna()
changes = changes[changes.abs() >= 0.002]
last, hikes = -1, []
for day, change in changes.items():
    if change > 0 and last < 0:
        hikes = []
    if change > 0:
        hikes.append(day)
    if change < 0 and last > 0 and (day - hikes[0]).days >= 182 and len(hikes) >= 2:
        cycles.append((hikes[0], hikes[-1]))
    last = 1 if change > 0 else -1

print(pd.DataFrame(cycles, columns=["First hike", "Last hike"]))
print(average.loc["1954-07":].round(4))
```
{% endcapture %}
{% include ft-chart.html id="hik-rate" src="/assets/data/article-charts.json" label="The US policy rate from 1954 to 2025 with the Fed's hiking cycles shaded" code=code_rate mcp="Take the daily US central bank policy rate from July 1954 to December 2025 and average it per month, with data to 31 December 2025. Between which months did it rise for at least six months before the first cut, from the low to the peak?" %}

The cycles differ a lot. The one that began in 1961 ran for more than five years at a slow pace. The one that began in 1977 took the rate from under 5% to above 17% while inflation ran out of control, and the one of 2022 raised it by more than five percentage points in 16 months.

## Shares Rose Through Most Hiking Cycles

Over each cycle as a whole, the S&P 500 mostly ended higher than where it started:

{% capture code_cycles %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1954-01-04", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

shiller = economics.get_shiller_stock_market_data()["Real Total Return Price"]
close = toolkit.get_historical_data()["Close"]

shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# the first and last hike of each cycle, from the first chart
cycles = [("1954-08-02", "1957-10-01"), ("1958-06-02", "1959-11-02"), ("1961-08-01", "1966-11-01"), ("1967-08-01", "1969-09-02"),
          ("1971-03-01", "1971-08-02"), ("1972-03-01", "1973-09-04"), ("1977-02-01", "1980-04-01"), ("1980-08-01", "1981-01-02"),
          ("1983-03-01", "1984-08-01"), ("1987-04-30", "1987-09-04"), ("1988-03-30", "1989-02-24"), ("1994-02-04", "1995-02-01"),
          ("1999-06-30", "2000-05-16"), ("2004-06-30", "2006-06-29"), ("2015-12-17", "2018-12-20"), ("2022-03-17", "2023-07-27")]

rows = {}
for first, last in cycles:
    first, last = pd.Timestamp(first), pd.Timestamp(last)
    rows[f"{first.year}-{last.year}"] = {
        "Price": close[last] / close[first] - 1,
        "With dividends, after inflation": shiller[pd.Period(last, "M")] / shiller[pd.Period(first, "M")] - 1,
    }

# the annual rate on the days inside and outside the cycles
returns = close.pct_change().loc["1954-08-03":]
hiking = pd.Series(False, index=returns.index)
for first, last in cycles:
    hiking[(hiking.index > first) & (hiking.index <= last)] = True

print(pd.DataFrame(rows).T.round(3))
print((1 + returns[hiking]).prod() ** (252 / hiking.sum()) - 1, (1 + returns[~hiking]).prod() ** (252 / (~hiking).sum()) - 1)
```
{% endcapture %}
{% include ft-chart.html id="hik-cycles" src="/assets/data/article-charts.json" label="Return of the S&P 500 from the first to the last hike of each Fed hiking cycle from 1954 to 2023" code=code_cycles mcp="For each of these Fed hiking cycles, given as first and last hike (1954-08-02 to 1957-10-01, 1958-06-02 to 1959-11-02, 1961-08-01 to 1966-11-01, 1967-08-01 to 1969-09-02, 1971-03-01 to 1971-08-02, 1972-03-01 to 1973-09-04, 1977-02-01 to 1980-04-01, 1980-08-01 to 1981-01-02, 1983-03-01 to 1984-08-01, 1987-04-30 to 1987-09-04, 1988-03-30 to 1989-02-24, 1994-02-04 to 1995-02-01, 1999-06-30 to 2000-05-16, 2004-06-30 to 2006-06-29, 2015-12-17 to 2018-12-20, 2022-03-17 to 2023-07-27), what was the price return of the S&P 500 between the two days, and the change in Shiller's real total return price of the S&P 500 between the two months, with data to 31 December 2025?" %}

**In 13 of the 16 hiking cycles from 1954 to 2023, the S&P 500 was higher at the last hike than at the first.** Two of the 13 were practically flat, 1967 to 1969 and 1994 to 1995, and in the other three, in 1971, 1972 to 1973 and 1977 to 1980, it was less than 3% lower. Several cycles came with large gains: from 2015 to 2018, nine hikes coincided with a rise of about a fifth.

The hikes did leave a mark. Added together, the days inside the cycles gave the S&P 500 a gain of about 5% a year, against about 10% on the days outside them, so shares did rise more slowly while the Fed was hiking. With only 16 cycles, and stock returns as volatile as they are, that gap could simply be chance. With dividends and after inflation, shares lost ground in five of the 16 cycles. Four of those came in the late 1960s and 1970s, when prices rose fast, and the worst was 1977 to 1980, a loss of about an eighth while inflation reached double digits.

## Profits Rose While Valuations Fell

The reason shares held up shows when the price change is split in two: the change in earnings per share, and the change in the price-earnings ratio, the price investors paid for each dollar of those earnings. In most cycles the two moved in opposite directions:

{% capture code_sources %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()

shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
price_earnings = shiller["Price"] / shiller["Earnings"]

# the months of the first and last hike of each cycle, from the first chart
cycles = [("1954-08", "1957-10"), ("1958-06", "1959-11"), ("1961-08", "1966-11"), ("1967-08", "1969-09"), ("1971-03", "1971-08"),
          ("1972-03", "1973-09"), ("1977-02", "1980-04"), ("1980-08", "1981-01"), ("1983-03", "1984-08"), ("1987-04", "1987-09"),
          ("1988-03", "1989-02"), ("1994-02", "1995-02"), ("1999-06", "2000-05"), ("2004-06", "2006-06"), ("2015-12", "2018-12"),
          ("2022-03", "2023-07")]

rows = {}
for first, last in cycles:
    first, last = pd.Period(first, "M"), pd.Period(last, "M")
    rows[f"{first.year}-{last.year}"] = {
        "Earnings per share": shiller["Earnings"][last] / shiller["Earnings"][first] - 1,
        "Price-earnings ratio": price_earnings[last] / price_earnings[first] - 1,
    }

print(pd.DataFrame(rows).T.round(3))
```
{% endcapture %}
{% include ft-chart.html id="hik-sources" src="/assets/data/article-charts.json" label="Change in S&P 500 earnings per share and in the price-earnings ratio during each Fed hiking cycle from 1954 to 2023" code=code_sources mcp="Using Shiller's US stock market data, how much did S&P 500 earnings per share and the price-earnings ratio (price over earnings) change between the first and last month of each of these Fed hiking cycles: 1954-08 to 1957-10, 1958-06 to 1959-11, 1961-08 to 1966-11, 1967-08 to 1969-09, 1971-03 to 1971-08, 1972-03 to 1973-09, 1977-02 to 1980-04, 1980-08 to 1981-01, 1983-03 to 1984-08, 1987-04 to 1987-09, 1988-03 to 1989-02, 1994-02 to 1995-02, 1999-06 to 2000-05, 2004-06 to 2006-06, 2015-12 to 2018-12 and 2022-03 to 2023-07, with data to 31 December 2025?" %}

**Earnings rose in 14 of the 16 cycles, while the price-earnings ratio fell in 11.** In the typical cycle, earnings grew by about a third and the ratio fell by about a sixth. The year of hikes that began in February 1994, which [caught the bond market by surprise](/articles/bond-market-crash-1994), shows it most clearly: earnings rose by about two fifths, the ratio fell by more than a quarter, and the S&P 500 ended where it began.

Here the data agrees with the textbook: the ratio fell in 11 of the 16 cycles, as theory expects when rates rise. In eight of those 11, the growth in profits that came with a strong economy was larger, and shares still ended higher. The cycle of 2022 to 2023 went the other way, as the only one in which earnings clearly fell: the ratio rose instead, and shares still ended about 3% higher.

## The Last Hike Is Only Known Afterwards

The test runs from the first hike to the last, and that is its first trap. Nobody knew at the time which hike would be the last, because a cycle only ends once the Fed starts to cut, which since 1986 came two to 15 months later. A fairer test for an investor is a fixed window, the 12 months after the first hike, when the Fed has just begun. The year after the last hike shows what the end of the cycle leaves out:

{% capture code_windows %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1954-01-04", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# the first and last hike of each cycle, from the first chart
cycles = [("1954-08-02", "1957-10-01"), ("1958-06-02", "1959-11-02"), ("1961-08-01", "1966-11-01"), ("1967-08-01", "1969-09-02"),
          ("1971-03-01", "1971-08-02"), ("1972-03-01", "1973-09-04"), ("1977-02-01", "1980-04-01"), ("1980-08-01", "1981-01-02"),
          ("1983-03-01", "1984-08-01"), ("1987-04-30", "1987-09-04"), ("1988-03-30", "1989-02-24"), ("1994-02-04", "1995-02-01"),
          ("1999-06-30", "2000-05-16"), ("2004-06-30", "2006-06-29"), ("2015-12-17", "2018-12-20"), ("2022-03-17", "2023-07-27")]


def next_year(day):
    day = pd.Timestamp(day)
    return close.loc[: day + pd.DateOffset(months=12)].iloc[-1] / close[day] - 1


table = pd.DataFrame({f"{pd.Timestamp(first).year}-{pd.Timestamp(last).year}": {"After the first hike": next_year(first), "After the last hike": next_year(last)} for first, last in cycles}).T
typical = pd.Series([next_year(day) for day in close.loc["1954-08-02":"2024-12-31"].index]).mean()

print(table.round(3))
print(table.mean().round(3), round(typical, 3))
```
{% endcapture %}
{% include ft-chart.html id="hik-windows" src="/assets/data/article-charts.json" label="Return of the S&P 500 in the 12 months after the first and after the last hike of each Fed hiking cycle from 1954 to 2023" code=code_windows mcp="What was the price return of the S&P 500 over the 12 months after each of these days, the first hikes of Fed hiking cycles (1954-08-02, 1958-06-02, 1961-08-01, 1967-08-01, 1971-03-01, 1972-03-01, 1977-02-01, 1980-08-01, 1983-03-01, 1987-04-30, 1988-03-30, 1994-02-04, 1999-06-30, 2004-06-30, 2015-12-17, 2022-03-17) and the last hikes (1957-10-01, 1959-11-02, 1966-11-01, 1969-09-02, 1971-08-02, 1973-09-04, 1980-04-01, 1981-01-02, 1984-08-01, 1987-09-04, 1989-02-24, 1995-02-01, 2000-05-16, 2006-06-29, 2018-12-20, 2023-07-27), with data to 31 December 2025?" %}

**In the year after the first hike, the S&P 500 rose in 12 of the 16 cycles, by about 5% on average, a little less than the 9% of a typical year.** It fell by more than a tenth in the first year of the cycles that began in 1961, 1977 and 2022. The year after the last hike was no safer: shares rose by about 8% on average, but fell in six of the 16. The worst was the year after September 1973, when the Arab oil embargo began a month later and the S&P 500 lost about a third. The last hike of 1987 came six weeks before the crash of Black Monday, 19 October 1987.

The second trap is the definition of a cycle. Five short rises in the 1960s, 1970s and early 1980s lasted less than six months and count as other times. Counted as hiking instead, they make the gap wider, about 4% a year while the Fed hiked against 11% at other times. Leaving out the first cycle, which starts with the data in 1954 and has the largest gain, gives about 5% against 10%.

The third check is the period. Before 1986, when the data still follow a market rate and not the Fed's announced target, shares rose about 5% a year in the cycles and 9% at other times. From 1986 it was about 6.5% against 10%. Each split gives the same direction, slower while the Fed hiked, and in none of them is the gap large enough to rule out chance.

## What This Means for Reading a Hiking Cycle

The textbook view holds where it can be measured: other things equal, higher rates lower the price investors pay for profits, and from 1954 to 2023 the price-earnings ratio fell in most hiking cycles. But other things were rarely equal when the Fed hiked. It raised rates in a strong economy with growing profits, and in 13 of 16 cycles the S&P 500 ended the cycle higher, although it rose more slowly than at other times and the gap could simply be chance.

For a professional, a first hike on its own said little about the year ahead for shares: in most cycles the S&P 500 rose in that year, and in three it fell by more than a tenth. A hiking cycle is better read as a squeeze on valuations that growing profits usually offset, and a stress test that assumes shares fall when the Fed starts hiking is assuming something these 16 cycles rarely showed. Two cautions stay. With dividends and after inflation, shares lost ground in five cycles, most of them in the inflation of the 1970s. And the end of a cycle is only known in hindsight, while the year after the last hike held falls of up to a third.

[^bk]: [Ben S. Bernanke and Kenneth N. Kuttner, What Explains the Stock Market's Reaction to Federal Reserve Policy?, Journal of Finance, 2005](https://doi.org/10.1111/j.1540-6261.2005.00760.x){:target="_blank"}

### Data and method

**Source:** the US central bank policy rate of the Bank for International Settlements, daily from July 1954; daily closes of the S&P 500 index (^GSPC) via Yahoo Finance; and Robert Shiller's US stock market data for earnings per share, the consumer price index and the S&P 500 with dividends after inflation; all to 31 December 2025.

**How the series is built:** until the Fed's target begins in the data in December 1985, the policy rate is the effective federal funds rate, the rate banks paid each other overnight; from then on it is the Fed's target, and from December 2008 the midpoint of the target range. Shiller's earnings are the S&P 500's reported earnings per share over the past 12 months, and his prices are monthly averages of daily closes.

**What I did to it:** a hiking cycle is a rise in the policy rate that lasted at least six months and ended in a first cut, the mirror of [the first cuts after hikes](/articles/stocks-after-first-rate-cut). Before December 1985 I used the monthly average of the effective rate: a cycle runs from the month after a low to the month of the next peak, where the rate turns by at least 0.75 percentage points each way and the peak comes at least six months after the low, with returns between the first trading days of those months. From December 1985 it runs from the first hike after a cut to the last hike before the next cut, on the days the changes took effect, when that cut came at least six months after the first hike. The single hike of March 1997 is left out, and the five rises that lasted less than six months (1961, 1974, 1975, 1981 and early 1982) count as other times. That gives 16 cycles. Returns are price returns before inflation unless they are marked as with dividends after inflation, which use Shiller's monthly data. The annual rates inside and outside the cycles join all days of each kind from August 1954 to December 2025. The gap between them is not statistically significant (a t-value of -1.1 in a test of daily returns that allows the two groups different variances; -1.7 with the short rises counted as hiking). The typical year is the average 12-month return from every trading day from 1954 to 2024.

**Limits:** sixteen cycles are few, and they overlap with what the economy did, so the test can't separate the hikes from the reasons for them. Before the mid-1980s the dates are turns in a market rate, not announced decisions, and another threshold would move some of them by a month or two. The last hike is known only in hindsight.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the policy rates of the BIS, Shiller's data and the S&P 500's daily prices ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Ben S. Bernanke and Kenneth N. Kuttner, [What Explains the Stock Market's Reaction to Federal Reserve Policy?](https://doi.org/10.1111/j.1540-6261.2005.00760.x){:target="_blank"} (Journal of Finance, 2005), which splits the reaction of shares to a surprise in Fed policy into its sources. [How stocks did after the Fed's first rate cut](/articles/stocks-after-first-rate-cut), on the other end of the cycle. [Stocks during inflation](/articles/stocks-during-inflation), on why high inflation cut real returns.


{% include ft-charts-script.html %}
