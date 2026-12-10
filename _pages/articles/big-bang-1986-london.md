---
title: "Big Bang 1986: What London's Deregulation Did for Shares"
date: 2027-10-26 15:00:00 +0200
last_modified_at: 2027-10-26
permalink: /articles/big-bang-1986-london
excerpt: "On 27 October 1986, the day of London's Big Bang, the FTSE 100 rose 0.6%. Ten years later it was 155.1% higher, while the S&P 500 had risen 194.2% over the same days."
description: "Big Bang 1986 in London, in daily data: the FTSE 100 rose 0.6% on the day and 155.1% in ten years, against 194.2% for the S&P 500, and lost 21.7% in two days of 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In one day the London Stock Exchange gave up fixed commissions, its closed membership and, within weeks, most of the business on its trading floor. The prices of British shares took far less notice than the firms that traded them."
key_points:
  - "On 27 October 1986 the FTSE 100 closed at 1,586.2, 0.6% above the Friday before. Ten years later it stood at 4,022.4, a rise of 155.1%, while the S&P 500 rose 194.2% over the same days."
  - "A year after Big Bang, on 19 and 20 October 1987, the index lost 21.7% in two days. Its low of 9 November 1987 was 0.8% below the last close under the old rules."
  - "After consumer prices, British shares were 2.54 times their level of 1976 in 1986 and 1.63 times their level of 1986 in 1996, so the reform marks no break in prices. Japan's Big Bang of November 1996 was followed by a fall of 23.5% in ten years."
cover:
  image: /assets/images/articles/big-bang-1986-london/cover.jpg
  alt: "Colour photograph from a gallery of the London Stock Exchange trading floor around 1979, with men in dark suits standing around lit hexagonal dealing booths under a wall map of the world."
  credit: "The trading floor of the London Stock Exchange, around 1979, Gillfoto, CC BY-SA 4.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:London_Stock_Exchange_78gf221.jpg"
  position: "50% 60%"
  creator: "Gillfoto"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Monday 27 October 1986, the day the London Stock Exchange dropped its fixed commissions and started quoting prices on screens, the FTSE 100 closed at 1,586.2. That was 0.6% above the close of the Friday before, a little less than the 0.7% the index moved on an average day of that year.

What did Big Bang do for British shares? Much less than it did for the firms that traded them. Over the ten years that followed the FTSE 100 rose 155.1%, while the S&P 500 rose 194.2% over the same days, and after consumer prices British shares had risen faster in the ten years before the reform than in the ten years after it. A change in how a market is organised shows up in commissions, in turnover and in who owns the dealers, while the level of share prices keeps following profits, inflation and interest rates. I follow the episode with the daily closes of the FTSE 100, the S&P 500 and the Nikkei 225 from 1984 to 2006 and with the share prices, consumer prices and interest rates of the Bank of England's millennium dataset from 1965 to 2000.

## The Index Rose 0.6% on the Day

Big Bang was the last step of a deal made three years earlier. In July 1983 the government dropped its case against the Stock Exchange in the Restrictive Practices Court, and the exchange [promised to dismantle its minimum commissions](https://api.parliament.uk/historic-hansard/commons/1983/jul/27/stock-exchange){:target="_blank"} by 31 December 1986. On 1 March 1986 outsiders were allowed to own up to 100% of a member firm, where the ceiling had been 29.9%. On 27 October the fixed commissions went, together with the rule that kept brokers, who dealt for clients, apart from jobbers, who made the prices, and the quotes moved to a screen system called SEAQ. The Bank of England's [account of February 1987](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1987/change-in-the-stock-exchange-and-regulation-of-the-city.pdf){:target="_blank"} describes each step.

The FTSE 100 had no trouble before the change. It started on 3 January 1984 and by Friday 24 October 1986, the last session under the old rules, it had risen 58.1%. The index from its start to its record of July 1987, with the daily changes around Big Bang in the second tab:

{% capture code_day %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2006-12-31", benchmark_ticker=None)

ftse = toolkit.get_historical_data()["Close"].dropna().astype(float)
ftse.index = ftse.index.astype(str)

index = ftse.loc["1984-01-03":"1987-07-16"]
change = ftse.pct_change()

# the day of Big Bang, the week of it and an average day of 1986
big_bang = change.loc["1986-10-27"]
first_week = ftse.loc["1986-10-31"] / ftse.loc["1986-10-24"] - 1
average_move_1986 = change.loc["1986-01-01":"1986-12-31"].abs().mean()
since_start = ftse.loc["1986-10-24"] / ftse.loc["1984-01-03"] - 1
to_record = ftse.loc["1987-07-16"] / ftse.loc["1986-10-24"] - 1

# the changes per trading day around it
around = change.loc["1986-10-01":"1986-11-28"]
```
{% endcapture %}
{% include ft-chart.html id="bb-day" src="/assets/data/article-charts.json" label="Daily close of the FTSE 100 from January 1984 to July 1987 and its change per trading day in October and November 1986" code=code_day mcp="What was the daily close of the FTSE 100 (^FTSE) on 24 October, 27 October and 31 October 1986, and how much did it change on each trading day of that week?" %}

**On 27 October 1986 the FTSE 100 closed at 1,586.2, which was 0.6% higher than the 1,577.1 of the Friday before.** By the end of that week it was 3.5% higher, and nothing in the daily changes of October and November sets the day apart from the ones around it.

The firms noticed it at once. According to the Bank's account, the commission on an institutional deal of £100,000 to £1 million fell to about 0.2% from about 0.4%, and daily customer turnover in equities was some 21% higher between 27 October and the end of the year than in the first ten months of 1986, helped by the sale of British Gas. For a small investor little changed: the commission on a deal of £1,000 stayed at 1.65% in most cases.

The trade itself was reorganised as well. Where there had been 13 jobbers, 31 firms started making markets on the first day, and by December perhaps 95% of the business was done away from the floor. Of just over 200 member firms, more than half had become part of a larger group, and British, American and European banks were among the new owners.

## A Year Later the Index Lost 21.7% in Two Days

The first nine months under the new rules were the best of the decade. From the last close before Big Bang the index rose 54.9% to a record of 2,443.4 on 16 July 1987. Three months later the new market met its first crash. The index from Big Bang to its next record, with its largest daily falls and the comparison with New York in the other tabs:

{% capture code_crash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2006-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
ftse = closes["^FTSE"].dropna()
sp500 = closes["^GSPC"].dropna()
days = list(ftse.index)

round_trip = ftse.loc["1986-10-24":"1990-01-03"]
two_days = ftse.loc["1987-10-20"] / ftse.loc["1987-10-16"] - 1
record_to_low = ftse.loc["1987-11-09"] / ftse.loc["1987-07-16"] - 1
low_against_big_bang = ftse.loc["1987-11-09"] / ftse.loc["1986-10-24"] - 1
next_record = ftse[(ftse.index > "1987-07-16") & (ftse > ftse.loc["1987-07-16"])].index[0]
trading_days = days.index(next_record) - days.index("1987-07-16")

# the ten largest falls on one day, 1984 to 2000
largest_falls = ftse.pct_change().loc[:"2000-12-29"].sort_values().head(10)

# London next to New York, with the Friday before the crash at 100
autumn = pd.DataFrame({"FTSE 100": ftse, "S&P 500": sp500}).loc["1987-10-01":"1987-12-31"].ffill()
autumn = autumn / autumn.loc["1987-10-16"] * 100
```
{% endcapture %}
{% include ft-chart.html id="bb-crash" src="/assets/data/article-charts.json" label="Daily close of the FTSE 100 from October 1986 to January 1990, its ten largest falls on one day between 1984 and 2000, and the FTSE 100 next to the S&P 500 in the autumn of 1987" code=code_crash mcp="What was the daily close of the FTSE 100 (^FTSE) on 16 July, 16 October, 19 October, 20 October and 9 November 1987, and on which date did it first close above its close of 16 July 1987?" %}

**On 19 and 20 October 1987 the FTSE 100 fell to 1,801.6 from 2,301.9, a loss of 21.7% in two days.** It fell 10.8% on the Monday and 12.2% on the Tuesday, and of its ten largest falls on one day between 1984 and 2000, six came in that autumn.

The low came on 9 November 1987, at 1,565.2. That was 35.9% below the record of July and 0.8% below the last close under the old rules, so a little over a year after Big Bang the whole rise since the reform was gone. A fall of 20% from a record is the usual threshold for a bear market, and how long such a [drawdown lasts says more than its volatility](/articles/risk-exposure-major-indices). This one lasted until 3 January 1990, 642 trading days after the record.

London did worse than New York in those weeks. The S&P 500 lost 20.5% on 19 October and won part of it back the next day, which left it 16.2% lower over the two days. At the end of December the FTSE 100 was 25.5% below its close of 16 October and the S&P 500 12.6%.

It was also the first test of the new way of dealing, in which market makers at their screens had taken the place of jobbers on a floor. The Bank of England's [review of the crash](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1988/the-equity-market-crash){:target="_blank"} found that the exchange stayed open throughout and that the market makers took on net customer sales of over £250 million on 19 October. It also recorded complaints that their quotes were not available for significant periods and that some were "tardy in answering telephones". By 21 October the average size of a quote was half that of a week before.

## Ten Years On: 155.1% in London, 194.2% in New York

A reform that made London cheaper to trade in and brought in foreign capital could be expected to lift its share prices against those of other markets. The market to compare with is New York, which had no Big Bang in those years. Both indices from the last close before Big Bang, with the change per calendar year in the second tab:

{% capture code_decade %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2006-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
ftse = closes["^FTSE"].dropna()
sp500 = closes["^GSPC"].dropna()

# both indices with the last close before Big Bang at 100
decade = pd.DataFrame({"FTSE 100": ftse, "S&P 500": sp500}).loc["1986-10-24":"1996-10-25"].ffill()
decade = decade / decade.loc["1986-10-24"] * 100
total = decade.loc["1996-10-25"] / 100 - 1
per_year = (1 + total) ** (1 / 10) - 1

# the change per calendar year
year_ends = pd.DataFrame({"FTSE 100": ftse, "S&P 500": sp500}).ffill()
year_ends = year_ends.groupby(year_ends.index.str[:4]).last()
calendar_years = year_ends.pct_change().loc["1987":"1996"]

# the standard deviation of the daily changes, on a yearly basis
volatility = pd.Series({
    "FTSE 100": ftse.pct_change().loc["1986-10-27":"1996-10-25"].std() * np.sqrt(252),
    "S&P 500": sp500.pct_change().loc["1986-10-27":"1996-10-25"].std() * np.sqrt(252),
})
```
{% endcapture %}
{% include ft-chart.html id="bb-decade" src="/assets/data/article-charts.json" label="The FTSE 100 and the S&P 500 from 24 October 1986 to 25 October 1996, with 24 October 1986 at 100, and their change per calendar year" code=code_decade mcp="What was the close of the FTSE 100 (^FTSE) and of the S&P 500 (^GSPC) on 24 October 1986 and on 25 October 1996, and how much did each index rise between those two dates?" %}

**On 25 October 1996 the FTSE 100 closed at 4,022.4, which was 155.1% above the last close before Big Bang, and the S&P 500 had risen 194.2% over the same days.** That is 9.8% a year in London against 11.4% in New York.

The FTSE 100 had the better calendar year in four of the ten, and the two indices moved about as much from day to day: the standard deviation of the daily changes comes to 14.7% a year for London and 15.4% for New York. So the decade was a good one for British shares, and a slightly better one for American shares that had no Big Bang. Each index is in its own currency and neither counts dividends, so the gap says little about which investor ended up richer. What it does say is that the reform did not make British share prices rise faster than those of a market that left its rules alone.

## After Consumer Prices the Decade Before Was Better

The other comparison is with London's own past. For that the FTSE 100 is too young, and I use the yearly share prices of the Bank of England's dataset, divided by its consumer prices, because a pound of 1976 bought far more than a pound of 1996. UK share prices after consumer prices from 1965 to 2000, with their change over each ten years and the interest rates of the period in the other tabs:

{% capture code_long %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2016-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=["Share prices", "Consumer price index", "Consumer price inflation", "Bank Rate", "Consols / long-term government bond yields"]
)
millennium.index = millennium.index.astype(str)
millennium = millennium.astype(float)

# share prices divided by consumer prices, with 1986 at 100
real = millennium["Share prices"] / millennium["Consumer price index"]
level = (real / real.loc["1986"] * 100).loc["1965":"2000"]

# the ten years before and after Big Bang, and the change over every ten years
before = real.loc["1986"] / real.loc["1976"]
after = real.loc["1996"] / real.loc["1986"]
ten_years = (real / real.shift(10) - 1).loc["1975":"2000"]

# the same from 1972, before the fall of 1973 and 1974
from_1972 = real.loc["1986"] / real.loc["1972"] - 1
low_1974 = real.loc["1974"] / real.loc["1972"] - 1

# Bank Rate at the end of the year, the long-term bond yield and inflation
rates = millennium.loc["1975":"2000", ["Bank Rate", "Consols / long-term government bond yields", "Consumer price inflation"]]
```
{% endcapture %}
{% include ft-chart.html id="bb-long" src="/assets/data/article-charts.json" label="UK share prices after consumer prices from 1965 to 2000, their change over each ten years, and Bank Rate, the long-term bond yield and inflation from 1975 to 2000" code=code_long mcp="According to the Bank of England's millennium of macroeconomic data, what were UK share prices and the consumer price index in 1976, 1986 and 1996, and how much did share prices rise after consumer prices between 1976 and 1986 and between 1986 and 1996?" %}

**After consumer prices, British shares were 2.54 times their level of 1976 in 1986, and 1.63 times their level of 1986 in 1996.** That is 9.8% a year in the ten years before Big Bang and 5.0% a year in the ten years after it.

The years before had the wind behind them. Inflation fell to 3.3% in 1986 from 15.7% in 1976, and the yield on long-term government bonds fell to 9.5% from 14.2%, which raises what investors pay for a pound of profit.

After 1986 that went into reverse for a while. Bank Rate stood at 14.88% at the end of 1989 against 10.88% at the end of 1986, inflation was back at 7.5% in 1991, and only after that did rates come down, to 5.94% at the end of 1996.

How much better the earlier decade looks depends on where it starts, and 1976 is a kind starting point. Shares had lost 76.7% of their purchasing power between 1972 and 1974, so a large part of the rise to 1986 was a recovery. Counted from 1972, shares were 9.4% lower in 1986 after consumer prices, and they passed the level of 1972 only in 1989. For that reason I read the chart more modestly. Whichever starting year is taken, the line does not bend upwards in 1986. The climb that Big Bang falls in began in the middle of the 1970s and ran on through it.

## Then and Now: Japan's Big Bang Came With a 23.5% Fall

Ten years after London, Tokyo borrowed the name. On 11 November 1996 Prime Minister Hashimoto [told his ministers](https://www.fsa.go.jp/p_mof/english/big-bang/ebb6.htm){:target="_blank"} to reform Japan's financial system by 2001, a plan that became known as the Japanese Big Bang. As in London, fixed brokerage commissions were part of it, and by October 1999 they were [fully liberalised](https://www.fsa.go.jp/p_mof/english/big-bang/ebb34.htm){:target="_blank"}. The FTSE 100 after October 1986 and the Nikkei 225 after November 1996, each over the ten years that followed, with the three markets from 1996 to 2006 in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE", "^GSPC", "^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2006-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
ftse = closes["^FTSE"].dropna()
sp500 = closes["^GSPC"].dropna()
nikkei = closes["^N225"].dropna()


def monthly_path(series, start, months=120):
    """The last close on or before the same day of each month after start, with start at 100."""
    dates = pd.to_datetime(series.index)
    path = [series.iloc[dates.searchsorted(pd.Timestamp(start) + pd.DateOffset(months=month), side="right") - 1] for month in range(months + 1)]
    return pd.Series(path) / series.loc[start] * 100


# ten years after the last close before each reform
after = pd.DataFrame({
    "FTSE 100 from October 1986": monthly_path(ftse, "1986-10-24"),
    "Nikkei 225 from November 1996": monthly_path(nikkei, "1996-11-08"),
})

# the three markets over the ten years after 8 November 1996
since_1996 = pd.DataFrame({name: monthly_path(series, "1996-11-08") for name, series in (("Nikkei 225", nikkei), ("FTSE 100", ftse), ("S&P 500", sp500))})

ten_years = nikkei.loc["2006-11-08"] / nikkei.loc["1996-11-08"] - 1
lowest = nikkei.loc["1996-11-08":"2006-11-08"].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="bb-then-now" src="/assets/data/article-charts.json" label="The FTSE 100 in the ten years after 24 October 1986 next to the Nikkei 225 in the ten years after 8 November 1996, and the Nikkei 225, FTSE 100 and S&P 500 from November 1996 to November 2006" code=code_then_now mcp="What was the close of the Nikkei 225 (^N225) on 8 November 1996 and on 8 November 2006, and what was its lowest daily close between those two dates?" %}

**On 8 November 2006 the Nikkei 225 closed at 16,215.74, which was 23.5% below its 21,201.04 of 8 November 1996, the last close before the plan was announced.**

On the way it had been 64.1% lower, at 7,607.88 on 28 April 2003. Over the same ten years the FTSE 100 rose 59.5% and the S&P 500 rose 89.6%.

The two reforms were much alike and the share prices after them were not. London's came in the middle of a long rise in profits and a fall in inflation. Tokyo's came seven years after the Nikkei's record of 38,915.87 in December 1989, with the index at a little over half that level and no recovery in sight in the years that followed. The 23.5% is no more a verdict on Japan's reform than the 155.1% is on London's.

That is my reading of two episodes, and two is a small sample. What I take from them is to measure a market reform where it works. The cost of a trade, the turnover and the owners of the dealing firms all changed within weeks of October 1986, and those are the series that show whether a reform of this kind did what it was meant to do. For the level of share prices I would keep watching what moved it before and after: profits, inflation and the yield on long-term bonds. The reading would be wrong if a deregulated market pulled ahead of a comparable one that changed nothing, and between 1986 and 1996 London did not.


### Data and method

**Source:** the daily closes of the FTSE 100 (FTSE Russell, from its start on 3 January 1984), the S&P 500 (S&P Dow Jones Indices) and the Nikkei 225 (Nikkei), all to 31 December 2006, via FinancialModelingPrep. The Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly from 1965 to 2000: share prices, the consumer price index and its inflation rate, Bank Rate and the yield on long-term government bonds.

**How the series is built:** the three indices are price indices without dividends, each in its own currency. The Bank's share price series is a spliced index with one value per year, which follows the level at the end of the year, and its Bank Rate is the rate at the end of the year.

**What I did to it:** changes over the decade after Big Bang run from the close of Friday 24 October 1986, the last session under the old rules, to Friday 25 October 1996. Daily moves are percentage changes of the close, and the yearly volatility is the standard deviation of those changes times the square root of 252. Share prices after consumer prices are the Bank's share price series divided by its consumer price index, with 1986 set at 100. In the last chart each index is set at 100 on the last close before its reform and then read once a month, at the last close on or before the same day of the month.

**Limits:** without dividends the price indices understate what shareholders earned, and by more in London than in New York or Tokyo. The comparison between markets is in local currency, so an investor who had to convert saw a different result. The figures on commissions, turnover and the firms come from the sources linked in the text and are not in the charts. One reform and one later namesake can't separate the effect of the rules from the profits, inflation and interest rates of the same years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** D H A Ingram, "[Change in the Stock Exchange and regulation of the City](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1987/change-in-the-stock-exchange-and-regulation-of-the-city.pdf){:target="_blank"}" (Bank of England Quarterly Bulletin, February 1987), with the Bank's survey of commissions, turnover and dealing costs in the first weeks. Bank of England, "[The equity market crash](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1988/the-equity-market-crash){:target="_blank"}" (Quarterly Bulletin, February 1988), on how the new market held up in October 1987. Eric Clemons and Bruce Weber, "[London's Big Bang: A Case Study of Information Technology, Competitive Impact, and Organizational Change](https://jmis-web.org/articles/231){:target="_blank"}" (Journal of Management Information Systems, 1990), on what the screens did to the firms.

{% include ft-charts-script.html %}
