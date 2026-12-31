---
title: "The FTSE 100's 1999 Peak: 15 Years to Get Back Above It"
seo_title: "FTSE 100 1999 Peak: How Long It Took to Recover, and What Dividends Added"
date: 2037-08-25 15:00:00 +0200
last_modified_at: 2037-08-25
permalink: /articles/ftse-100-lost-decades
excerpt: "The FTSE 100 closed at a record 6,930.2 on 30 December 1999 and did not close higher until February 2015. In December 2025 it was 26% below that record after inflation."
description: "FTSE 100 1999 peak: the index took 15 years to close above 6,930.2 again, went nowhere from 2007 to 2020 without dividends and was 26% below in real terms in 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "London ended the last century with its share index at a record. Anyone who bought the market that week had a long wait ahead, and the dividends were most of what they earned."
cover:
  image: /assets/images/articles/ftse-100-lost-decades/cover.jpg
  alt: "Paternoster Square in the City of London seen from above, with a stone column in the middle of the paved square and pale office blocks around it, the London Stock Exchange's building on the right."
  credit: "Paternoster Square seen from St Paul's Cathedral, January 2005, Grenavitar, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Paternoster_Square.jpg"
  position: "50% 55%"
  creator: "Grenavitar"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Thursday 30 December 1999 the London Stock Exchange traded for a short session before it closed for the millennium weekend. It stayed shut on the Friday, the last day of the year, in case the computers failed at midnight.[^closed] In those few hours the FTSE 100, the index of the 100 largest companies listed in London, closed at 6,930.2, its fourth record close in as many days.[^close] It was the height of the dot-com boom, and the index was about to make room for more internet companies.

How long did it take to get back to that level? It took more than 15 years. The FTSE 100 first closed higher on 24 February 2015, and by the end of 2020 it was below the 1999 record again. This is worth knowing, because it shows how long a broad market can go nowhere when it starts from a peak, and how much of a shareholder's return then comes from dividends instead of prices. The story is told with daily closes of the FTSE 100 and the S&P 500 from 1994 to 2025, an index fund's returns with dividends and UK consumer prices.

## The Index Fell by Half, Twice

In March 2000 the index committee carried out what the Irish Times called probably the biggest shake-up in the index's history. Internet and technology companies such as Freeserve, Baltimore Technologies and Thus came in, and older companies such as the brewer Whitbread and the building materials group Hanson made way for them.[^techs] The newcomers fell on their first day in the index.[^newcomers] That turned out to be a sign of what was coming. The dot-com bubble that had lifted the index [burst in the spring of 2000](/articles/dot-com-bubble-2000), and the fall that followed took three years:

{% capture code_index %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-01-03", end_date="2020-12-31", benchmark_ticker=None)

ftse = toolkit.get_historical_data()["Close"]

# the record, the two lows and the first close above the record
record = ftse.loc["1999-12-30"]
low_2003 = ftse.loc["2000-01-01":"2004-12-31"].min()
low_2009 = ftse.loc["2008-01-01":"2010-12-31"].min()
back_above = ftse.loc["2000-01-04":][ftse.loc["2000-01-04":] > record].index[0]
```
{% endcapture %}
{% include ft-chart.html id="f99-index" src="/assets/data/article-charts.json" label="Daily close of the FTSE 100 from January 1994 to December 2020" code=code_index mcp="What was the daily close of the FTSE 100 (^FTSE) from January 1994 to December 2020, what were its lowest closes in 2003 and 2009, and on which date did it first close above its close of 30 December 1999?" %}

**By March 2003, just over a week before the invasion of Iraq, the FTSE 100 had lost more than half its value.**

Then it climbed for four years, and in the summer of 2007 it came within a few percent of the record. The financial crisis took that away. British banks had lent heavily on property and borrowed in the money markets, and when those markets closed, the run on Northern Rock in September 2007 and the rescue of the largest banks a year later followed. By March 2009 the index had again lost about half its value. It needed six more years to close above 6,930.2, and over the next five years it fell back below that level more than once.

## The S&P 500 Got Back Two Years Sooner

The bubble burst on both sides of the Atlantic, so the American market is the natural comparison. The S&P 500 of the 500 largest US companies also lost about half its value by 2002, and it also came back to its high just before the financial crisis. After that the two markets went their own way:

{% capture code_sp %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-12-01", end_date="2020-12-31", convert_currency=False, benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"][["^FTSE", "^GSPC"]]

# both indices set to 100 at the close of 30 December 1999, each in its own currency
both = close.loc["1999-12-30":].ffill()
both = both / both.loc["1999-12-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="f99-sp" src="/assets/data/article-charts.json" label="The FTSE 100 and the S&P 500 from 30 December 1999 to December 2020, both set to 100 on 30 December 1999" code=code_sp mcp="What were the daily closes of the FTSE 100 (^FTSE) and the S&P 500 (^GSPC) from 30 December 1999 to 31 December 2020, both set to 100 on 30 December 1999?" %}

**The S&P 500 passed its high of 2000 for good in March 2013, and by the end of 2020 it was two and a half times its level of December 1999, while the FTSE 100 was below it.**

The difference lies mostly in what the two indices hold. At the end of 2019 more than a fifth of the FTSE 100 was banks, insurers and other financial companies, and about 14% oil and gas, against 1% in technology. The S&P 500 had almost a quarter of its value in technology.[^ii] In my reading this explains most of the gap. The industries that grew fastest after 2009 hardly existed in the London index, while the ones it did hold were hit by the financial crisis and by [the fall of the oil price in 2014](/articles/oil-price-crash-2014). The data shows the gap, not its cause.

## Dividends Did the Work

A price index such as the FTSE 100 counts only share prices. The companies in it paid out a large part of their profits as dividends, and an investor who put those back into the market earned far more than the index shows. A fund that holds the index's shares makes that visible, from the end of 2007, just after the high before the financial crisis:

{% capture code_dividends %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE", "ISF.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-03-16", end_date="2025-12-31", convert_currency=False, benchmark_ticker=None)

historical = toolkit.get_historical_data()

# the index and the fund with its dividends reinvested, last close of each month, December 2007 = 100
index = historical["Close"]["^FTSE"].dropna().resample("M").last().loc["2007-12":]
with_dividends = historical["Adj Close"]["ISF.L"].dropna().resample("M").last().loc["2007-12":]

index = index / index.iloc[0] * 100
with_dividends = with_dividends / with_dividends.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="f99-div" src="/assets/data/article-charts.json" label="The FTSE 100 with and without dividends from December 2007 to December 2025, December 2007 = 100" code=code_dividends mcp="What was the monthly close of the FTSE 100 (^FTSE) and the adjusted close of the iShares Core FTSE 100 UCITS ETF (ISF.L), with dividends reinvested, from December 2007 to December 2025, both set to 100 in December 2007?" %}

**From the end of 2007 to the end of 2020 the FTSE 100 ended where it started, while an investor who reinvested the dividends had 60% more.**

The dividends came to almost 4% of the price in an average year. That is the other side of the same make-up: banks, oil companies, miners and tobacco groups earn steady cash and have few new projects to spend it on, so they pay it out. It is also why the FTSE 100 looks worse than it was. Next to that, the dividends were not safe either. In March 2020, early in the pandemic, the large British banks suspended theirs at the request of the Bank of England,[^pra] and a month later Shell cut its dividend for the first time since the Second World War.[^shell]

## After Inflation It Never Got Back

The record of 2015 was a record in pounds, and a pound bought less in 2015 than in 1999. Prices in Britain rose by about 2.5% a year on average after 1999, so the index needed to rise just to stand still. When it first closed above the 1999 record in 2015, its level after inflation was about a quarter lower:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^FTSE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-12-01", end_date="2025-12-31", benchmark_ticker=None)
economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

ftse = toolkit.get_historical_data()["Close"].dropna().resample("M").last()
prices = economics.get_consumer_price_index(countries="United Kingdom", period="monthly")["United Kingdom"]

# the index in pounds and after UK inflation, December 1999 = 100
nominal = ftse / ftse.loc["1999-12"] * 100
real = (ftse / prices.reindex(ftse.index)) / (ftse.loc["1999-12"] / prices.loc["1999-12"]) * 100
```
{% endcapture %}
{% include ft-chart.html id="f99-real" src="/assets/data/article-charts.json" label="The FTSE 100 in pounds and after UK inflation, December 1999 = 100, to December 2020 and to December 2025" code=code_real mcp="What was the monthly close of the FTSE 100 (^FTSE) from December 1999 to December 2025, and what was it after UK consumer price inflation, both set to 100 in December 1999?" %}

**In December 2025 the FTSE 100 closed the year at 9,931, 43% above its 1999 record in pounds and about a quarter below it after inflation.**

British prices almost doubled from the end of 1999 to the end of 2025, so the index would have had to close above 13,000 to be back at the old record in real terms. The best month after inflation came in the summer of 2000, before the fall began. With dividends the picture is far better: from the end of 2007 to the end of 2025 the fund with its dividends reinvested grew about 70% more than prices did. Without them, the record of 1999 had not been beaten in real terms 26 years later.

## Then and Now: The 2018 Record Took Five Years

The FTSE 100 set its next record on 22 May 2018, at 7,877.45. Britain had voted to leave the European Union two years earlier, and the fall of the pound after the vote had lifted the index, because most of what its companies earn comes from abroad and is worth more in pounds when the pound is weak.[^abroad] Then came the long negotiations over the terms of leaving, and in March 2020 the pandemic, which took the index more than a third below the 2018 record. The second wait was shorter, but it followed the same path:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^FTSE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-12-01", end_date="2025-12-31", benchmark_ticker=None)

ftse = toolkit.get_historical_data()["Close"].dropna()
months = ftse.resample("M").last()


def from_record(month, record, length=184):
    """End-of-month closes from the month of the record, record close = 100."""
    path = months.loc[month:] / record * 100
    path.iloc[0] = 100.0
    return path.reset_index(drop=True).iloc[:length]


after_1999 = from_record("1999-12", ftse.loc["1999-12-30"])
after_2018 = from_record("2018-05", ftse.loc["2018-05-22"])
```
{% endcapture %}
{% include ft-chart.html id="f99-tan" src="/assets/data/article-charts.json" label="The FTSE 100 by months from its records of 30 December 1999 and 22 May 2018, record close = 100" code=code_then mcp="What was the monthly close of the FTSE 100 (^FTSE) in each month after its record close of 30 December 1999 and after its record close of 22 May 2018, as a share of each record close, and on which dates did it first close above each record?" %}

**The FTSE 100 first closed above its 2018 record on 3 February 2023, after almost five years, against more than 15 years after 1999.**

In my reading, what brought it back was again the make-up of the index. In 2022 the war in Ukraine pushed up the prices of oil, gas and metals, and rising interest rates helped the banks, while technology shares fell across the world. For once the old industries that had held the FTSE 100 back were the ones in demand. By December 2025 the index was about a quarter above the 2018 record.

For a professional, the two waits point to the same series to watch: what an index is made of, and how much of its return comes from dividends. An index heavy in banks, energy and mining follows interest rates and commodity prices more than the wider economy, and its price says little about what its owners earned. The 1999 record was set at the top of a bubble in technology and telecoms shares, and an index that starts from such a peak can take a very long time to grow back into it.

[^closed]: [London Stock Exchange, Christmas and New Year arrangements 1999-2000, notice of 16 December 1999 (Mondo Visione)](https://mondovisione.com/news/lse-christmas-and-new-year-arrangements-1999-2000-2011124){:target="_blank"}
[^close]: [Irish Times, Finishing flourish takes FTSE to new high, 31 December 1999](https://www.irishtimes.com/business/finishing-flourish-takes-ftse-to-new-high-1.265873){:target="_blank"}
[^techs]: [Irish Times, Techs set to invade Footsie, 3 March 2000](https://www.irishtimes.com/business/techs-set-to-invade-footsie-1.251733){:target="_blank"}
[^newcomers]: [Irish Times, Footsie newcomers fail to inspire City dealers, 21 March 2000](https://www.irishtimes.com/business/footsie-newcomers-fail-to-inspire-city-dealers-1.258032){:target="_blank"}
[^ii]: [Tom Bailey, Why the FTSE 100 and FTSE All-Share are underperforming, interactive investor, 12 August 2020](https://ii.co.uk/analysis-commentary/why-ftse-100-and-ftse-all-share-are-underperforming-ii513175){:target="_blank"}
[^pra]: [Bank of England, PRA statement on deposit takers' approach to dividend payments, share buybacks and cash bonuses, 31 March 2020](https://www.bankofengland.co.uk/prudential-regulation/publication/2020/pra-statement-on-deposit-takers-approach-to-dividend-payments-share-buybacks-and-cash-bonuses){:target="_blank"}
[^shell]: [NBC News, Oil major Shell slashes dividend for the first time since World War II, 30 April 2020](https://www.nbcnews.com/news/world/oil-major-shell-slashes-dividend-first-time-world-war-ii-n1196216){:target="_blank"}
[^abroad]: [David Brett, Why the FTSE 100 rises when sterling falls, explained in two charts, City AM, 15 March 2017](https://www.cityam.com/why-ftse-100-rises-sterling-falls-explained-two-charts/){:target="_blank"}

### Data and method

**Source:** daily closes of the FTSE 100 (^FTSE) and the S&P 500 (^GSPC) from FinancialModelingPrep, from January 1994 to 31 December 2025; daily prices and dividends of the iShares Core FTSE 100 UCITS ETF (ISF.L), from March 2007; the UK consumer price index, monthly, from the Bank for International Settlements.

**How the series is built:** both indices are price indices that leave out dividends, each in its own currency. The fund's adjusted close adds back the dividends it paid, as if they were reinvested on the day they were paid, after the fund's running costs. Days on which the exchange was closed repeat the last close.

**What I did to it:** I set the indices to 100 at the close of 30 December 1999, and the fund and the index to 100 at the end of December 2007. For the monthly charts I took the last close of each month. The index after inflation is each month's close divided by that month's consumer price index. For the records of 1999 and 2018 I counted months from the month of the record, with the record close itself as 100.

**Limits:** the fund's prices in this source start in March 2007, so the return with dividends before that is not shown. The FTSE 100's history in this source begins in January 1994. The reasons for the gap with the S&P 500 are my reading of the index weights, which the data does not test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data docs](/projects/financetoolkit/docs/toolkit), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Elroy Dimson, Paul Marsh and Mike Staunton, [Triumph of the Optimists](https://press.princeton.edu/books/hardcover/9780691091945/triumph-of-the-optimists){:target="_blank"} (Princeton University Press, 2002), a century of returns in Britain and fifteen other markets, with the part dividends played. Aizhan Anarkulova, Scott Cederburg and Michael O'Doherty, "[Stocks for the Long Run? Evidence from a Broad Sample of Developed Markets](https://doi.org/10.1016/j.jfineco.2021.06.040){:target="_blank"}" (Journal of Financial Economics, 2022), on how often stock markets lost money over long periods.

{% include ft-charts-script.html %}
