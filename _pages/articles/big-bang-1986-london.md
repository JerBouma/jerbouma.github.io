---
title: "Big Bang 1986: What London's Deregulation Did for Shares"
date: 2029-11-27 15:00:00 +0100
last_modified_at: 2028-08-29
permalink: /articles/big-bang-1986-london
excerpt: "In October 1986 London opened up its stock exchange in a single day. The firms of the City changed for good, and British share prices took far less notice."
description: "Big Bang 1986 in London, in daily data: the FTSE 100 rose 0.6% on the day and 155.1% in ten years, against 194.2% for the S&P 500, and lost 21.7% in two days of 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For generations the London Stock Exchange ran as a closed club with fixed prices for its services. Then, on one Monday in October 1986, it opened up all at once."
cover:
  image: /assets/images/articles/big-bang-1986-london/cover.jpg
  alt: "Colour photograph from a gallery of the London Stock Exchange trading floor around 1979, with men in dark suits standing around lit hexagonal dealing booths under a wall map of the world."
  credit: "The trading floor of the London Stock Exchange, around 1979, Gillfoto, CC BY-SA 4.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:London_Stock_Exchange_78gf221.jpg"
  position: "50% 60%"
  creator: "Gillfoto"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the early 1980s the London Stock Exchange still worked much as it had for generations. Its members were partnerships of British brokers and jobbers, and the two never mixed: brokers took orders from clients, jobbers stood on the trading floor and made the prices, and every broker charged the same minimum commission. Since 1979, when exchange controls (the limits on moving money abroad) came to an end, British investors had been free to buy shares abroad. Next to that, the Office of Fair Trading had taken the exchange's rulebook, fixed commissions included, to the Restrictive Practices Court, which judged agreements that limited competition.

The way out was a deal. In July 1983 Cecil Parkinson, Secretary of State for Trade and Industry in Margaret Thatcher's government, told the House of Commons that the case would be dropped if the exchange took apart its minimum commissions by the end of 1986.[^hansard] The exchange chose to make the largest changes on a single day, Monday 27 October 1986, which the City soon called Big Bang. It changed who owned the firms of the City of London and how they worked. Whether it also made British shares worth more is a different question, and the one I follow here.

## A Closed Club Opened Its Doors

The three years from that deal to Big Bang were spent getting ready. From March 1986 an outsider could own a member firm outright, and British, American and European banks bought brokers and jobbers in the run-up. Of just over 200 member firms, more than half became part of a larger group, often one with far more capital than the old partnerships had ever had.[^boe1987] On Big Bang itself the fixed commissions went, a firm could act as broker and market maker at the same time (quoting its own buying and selling prices, as the jobbers had done), and prices were shown on a new screen system instead of being made face to face on the floor. The stock market went through all this calmly, before and on the day:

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

**On the first day of the new rules, share prices hardly noticed.**

The firms noticed far more. The new screen system had trouble handling the demand at first, but dealers trusted it enough to leave the floor for their own offices, where they dealt by telephone with the prices in front of them. More than twice as many firms became market makers as there had been jobbers, and by December perhaps 95% of the business was done away from the floor, a much faster move than anyone had expected.[^boe1987]

Trading also became cheaper for the big players. For a large institutional order the commission roughly halved, while a small investor buying £1,000 of shares mostly paid the same as before. In the last two months of the year trading was about a fifth higher than earlier in 1986.

The rules for the people doing the dealing changed as well. The Financial Services Act of November 1986 was the largest overhaul of the law on investment business in over forty years, and most of its powers went to a new Securities and Investments Board.[^boe1987]

## A Storm, Then a Crash

The first months under the new rules were good ones. Share prices rose by about half from the eve of Big Bang to a record in the summer of 1987. Then a hurricane-force storm swept the south of England on the night before Friday 16 October 1987, and it kept most of the London markets shut that day.[^boe1988] Wall Street fell sharply on that Friday, so London had a lot to catch up on when it opened again on Monday 19 October, Black Monday. Later that day New York, where investors feared rising interest rates and a weaker dollar, lost about a fifth in one session. The months that followed in London:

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

**In two days London lost more than a fifth of its value, and by November every gain since Big Bang was gone.**

It was the first real test of the new way of dealing. The Bank of England later found that the exchange stayed open throughout and that the market makers bought what their customers were selling, but also that the market makers' prices were missing for long stretches and that some were "tardy in answering telephones".[^boe1988] Market makers dealt with their own money, and within days the amounts they were willing to trade at their quoted prices had halved compared with the week before. London also fell further than New York in those weeks, and at the end of the year it was about twice as far below its mid-October level as New York was.

The index got back to its record only at the start of 1990, more than two years after setting it. That is how long a [drawdown can last](/articles/risk-exposure-major-indices-finance-toolkit), a fall from a peak that lasts until prices are back there, even in a decade that ends well.

## New York Did Better Without a Big Bang

If cheaper trading and foreign capital made London a better place to own shares, its prices should have pulled ahead of those of a market that left its rules alone. New York is the obvious comparison, since it had abolished its own fixed commissions back in 1975 and had no reform of this size in these years. The two markets from the Friday before Big Bang:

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

# where it stands: both indices to December 2025, from Yahoo Finance, which has the FTSE 100 from 1984
long_toolkit = Toolkit(["^FTSE", "^GSPC"], start_date="1984-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

long_closes = long_toolkit.get_historical_data()["Close"].astype(float)
long_closes.index = long_closes.index.astype(str)
since = pd.DataFrame({"FTSE 100": long_closes["^FTSE"], "S&P 500": long_closes["^GSPC"]}).loc["1986-10-24":"2025-12-31"].ffill()
since = since / since.loc["1986-10-24"] * 100
month_ends = since.index.to_series().groupby(since.index.str[:7]).last()
since = since.loc[["1986-10-24"] + list(month_ends)]
```
{% endcapture %}
{% include ft-chart.html id="bb-decade" src="/assets/data/article-charts.json" label="The FTSE 100 and the S&P 500 from 24 October 1986 to 25 October 1996, with 24 October 1986 at 100, their change per calendar year, and both to December 2025" code=code_decade mcp="Using Yahoo Finance data, what was the close of the FTSE 100 (^FTSE) and of the S&P 500 (^GSPC) on 24 October 1986, 25 October 1996 and 31 December 2025, and how much did each index rise from 24 October 1986 to each of the two later dates?" %}

**Ten years on, London's shares were worth about two and a half times as much as before Big Bang, and New York's almost three times.**

So it was a good decade for British shares and a somewhat better one for American shares. Both indices leave out dividends and each is in its own currency, so the gap says little about which investor ended up richer. What it does say is that the reform did not make British share prices rise faster than those of a market without such a reform.

The gap grew much wider after that. The FTSE 100 took until 2015 to get back above its peak of the last days of 1999, the height of the internet bubble, while American shares went on to far higher records. In December 2025 the FTSE 100 stood at a little over six times its level before Big Bang, and the S&P 500 at almost 29 times its own.

## The Rise Had Started a Decade Earlier

The other comparison is with London's own past. The FTSE 100 only started in 1984, so for this I use the Bank of England's yearly share prices and divide them by consumer prices, since a pound of 1976 bought far more than a pound of 1996. British share prices after inflation since the mid-1960s:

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

**After inflation, British shares rose much faster in the ten years before Big Bang than in the ten years after it.**

The years before had the wind at their backs. In 1976 Britain had to borrow from the International Monetary Fund and inflation was running at about 16%. By 1986 inflation was close to 3%, and the yield on long-term government bonds had come down too. A lower yield raises what investors are willing to pay for a pound of profit. After 1986 this went into reverse for a while: inflation came back, the Bank of England raised its rate to almost 15% by the end of 1989 to fight it, and only in the 1990s did rates fall again.

The starting point flatters the earlier decade, though. In the crash of 1973 and 1974, when the oil embargo and a banking crisis hit Britain at once, shares lost about three quarters of their value after inflation, so much of the rise up to 1986 was a recovery. Whichever year the comparison starts in, the line does not bend upwards at Big Bang.

## Then and Now: Tokyo Borrowed the Name

Ten years after London, Japan tried the same. In November 1996 Prime Minister Ryutaro Hashimoto told his ministers to treat reform of the financial system as one of the most important tasks of his cabinet, and a few days later the finance ministry set 2001 as the date to finish it.[^mof] It soon became known as Japan's Big Bang. The two markets in the ten years after each reform:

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

**Ten years after its Big Bang, the Nikkei 225 was almost a quarter lower than before it.**

At its low, in the spring of 2003, it was down nearly two thirds. The two reforms were much alike, but what share prices did after them was very different. London's reform came in the middle of a long rise in profits and a fall in inflation. Tokyo's came seven years after the bursting of Japan's bubble in shares and property, with banks full of bad loans and the index at about half its peak of 1989. The fall in Tokyo is no more a verdict on Japan's reform than the rise in London is on Britain's.

That is my reading of two episodes, and two is a small sample. What I take from them is to judge a market reform where it works: the cost of a trade, the turnover and who owns the dealing firms. In London all three had changed by the end of 1986. For the level of share prices I would keep watching what moved them before and after: profits, inflation and the yield on long-term bonds. I would have to change my mind if a market that deregulated pulled clearly ahead of a similar one that changed nothing.

[^hansard]: [House of Commons, statement on the Stock Exchange by Cecil Parkinson, 27 July 1983](https://api.parliament.uk/historic-hansard/commons/1983/jul/27/stock-exchange){:target="_blank"}
[^boe1987]: [Bank of England, Change in the Stock Exchange and regulation of the City, February 1987](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1987/change-in-the-stock-exchange-and-regulation-of-the-city.pdf){:target="_blank"}
[^boe1988]: [Bank of England, The equity market crash, February 1988](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1988/the-equity-market-crash){:target="_blank"}
[^mof]: [Ministry of Finance of Japan, chronology of the financial system reform, 1996](https://www.fsa.go.jp/p_mof/english/big-bang/ebb6.htm){:target="_blank"}


### Data and method

**Source:** the daily closes of the FTSE 100 (FTSE Russell, from its start on 3 January 1984), the S&P 500 (S&P Dow Jones Indices) and the Nikkei 225 (Nikkei), all to 31 December 2006, via FinancialModelingPrep, and the FTSE 100 and the S&P 500 to 31 December 2025 via Yahoo Finance for the third tab of the third chart. The Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly from 1965 to 2000: share prices, the consumer price index and its inflation rate, Bank Rate and the yield on long-term government bonds.

**How the series is built:** the three indices are price indices without dividends, each in its own currency. The Bank's share price series is a spliced index with one value per year, which follows the level at the end of the year, and its Bank Rate is the rate at the end of the year.

**What I did to it:** changes over the decade after Big Bang run from the close of Friday 24 October 1986, the last session under the old rules, to Friday 25 October 1996. Daily moves are percentage changes of the close, and the yearly volatility is the standard deviation of those changes times the square root of 252. Share prices after consumer prices are the Bank's share price series divided by its consumer price index, with 1986 set at 100. The third tab of the third chart reads the last close of each month. In the last chart each index is set at 100 on the last close before its reform and then read once a month, at the last close on or before the same day of the month.

**Limits:** without dividends the price indices understate what shareholders earned, and by more in London than in New York or Tokyo. The comparison between markets is in local currency, so an investor who had to convert saw a different result. The figures on commissions, turnover and the firms come from the sources in the notes and are not in the charts. One reform and one later namesake can't separate the effect of the rules from the profits, inflation and interest rates of the same years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** D H A Ingram, "[Change in the Stock Exchange and regulation of the City](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1987/change-in-the-stock-exchange-and-regulation-of-the-city.pdf){:target="_blank"}" (Bank of England Quarterly Bulletin, February 1987), with the Bank's survey of commissions, turnover and dealing costs in the first weeks. Bank of England, "[The equity market crash](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1988/the-equity-market-crash){:target="_blank"}" (Quarterly Bulletin, February 1988), on how the new market held up in October 1987. Eric Clemons and Bruce Weber, "[London's Big Bang: A Case Study of Information Technology, Competitive Impact, and Organizational Change](https://jmis-web.org/articles/231){:target="_blank"}" (Journal of Management Information Systems, 1990), on what the screens did to the firms.

{% include ft-charts-script.html %}
