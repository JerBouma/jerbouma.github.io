---
title: "Earnings Recessions: One in Three Came Without a Recession"
seo_title: "Earnings Recession: S&P 500 Profit Falls With and Without a Recession"
date: 2034-03-07 15:00:00 +0100
last_modified_at: 2034-03-07
permalink: /articles/earnings-recession
excerpt: "Since 1946 the earnings of the S&P 500 fell by a tenth or more 13 times. Most of those falls came with a US recession, and the ones without a recession stayed smaller: none of them took a fifth off profits."
description: "Earnings recession history: S&P 500 earnings fell 10% or more 13 times from 1946 to 2025, mostly in a US recession; the falls without one never reached a fifth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Falling profits are often read as a sign that a recession is coming. Eight decades of S&P 500 earnings show how often the two went together, and what set the falls without a recession apart."
key_points:
  - "Since 1946 the earnings of the S&P 500 fell by a tenth or more 13 times, about once every six years, and nine of those falls came with a US recession."
  - "The falls without a recession stayed smaller. Every fall of more than a fifth came with a recession."
  - "Share prices fell far less than profits, and in most falls the index stood higher when profits hit bottom than when they started to fall."
  - "The index exaggerates: in the financial crisis its earnings fell more than nine tenths, mostly through write-downs, while the profits of all US corporations fell about a quarter."
cover:
  image: /assets/images/articles/earnings-recession/cover.jpg
  alt: "Engraving of a bare kitchen where thin people share a plate of mussels at a round table, a thin man stirs a pot over the fire and two thin women hold back a fat man who is leaving through the door."
  credit: "The Thin Kitchen, Johannes or Lucas van Doetechum after Pieter Bruegel the Elder, 1587 to 1599, CC0 (Rijksmuseum, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:De_magere_keuken,_RP-P-OB-78.801.jpg"
  position: "50% 40%"
  creator: "Johannes or Lucas van Doetechum, after Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the twelve months to March 2016 the companies of the S&P 500 earned almost a fifth less per share than in the twelve months to September 2014, the year the price of oil started to collapse. The US economy kept growing through all of it, and no recession was ever dated in those years.

Do profits only fall this far in a recession? Mostly they do. Since 1946 the earnings of the S&P 500 fell by a tenth or more 13 times, and nine of those falls came with a recession. The falls without one stayed smaller, and every fall of more than a fifth came with a recession.

That matters for anyone who builds an earnings forecast or a stress scenario. A fall in profits warns that a recession may be coming, but it does not prove one, and how deep the fall goes is what sets the two cases apart. I use Robert Shiller's monthly S&P 500 data from 1871 to 2025 and the recession dates of the National Bureau of Economic Research (NBER), with 1946 as the start of the main test.

## Profits Were Meant to Fall With the Economy

Wesley Mitchell, who later helped found the NBER and its dating of recessions, wrote in 1913 that the hope of profit "is the motive power that drives our business world".[^mitchell] In a recession sales drop faster than costs can be cut, so profits fall much further than the economy as a whole. John Burr Williams added the other half of the idea in 1938: a share is worth "the present worth of all the dividends to be paid upon it".[^williams] A year or two of lower profits is then only a small part of what a share is worth.

"Earnings recession" has no official definition. I use a rule like the one for bear markets, applied to the S&P 500's earnings per share over the past 12 months: a fall starts once they are a tenth below an earlier high, and it ends at the lowest point before they have risen a tenth again. A fall comes with a recession when at least one month between its high and its low is a recession month in the NBER's dates.

Profits rose a long way and fell often on the way:

{% capture code_eps %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
recession = economics.get_recession_indicator()["United States"].astype(int)

earnings = shiller["Earnings"].astype(float)
earnings.index = pd.PeriodIndex(earnings.index.astype(str), freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")

print(earnings.loc["1946-01":])
print(recession.loc["1946-01":"2025-12"].mean())  # share of months in recession
```
{% endcapture %}
{% include ft-chart.html id="ern-eps" src="/assets/data/article-charts.json" label="S&P 500 12-month earnings per share with US recessions, 1946 to 2025 and 1871 to 2025" code=code_eps mcp="What were the S&P 500 12-month earnings per share in Robert Shiller's data each month from 1946 to 2025, and which months does the NBER recession indicator mark as recession in those years?" %}

**Since 1946 the S&P 500's earnings fell by a tenth or more 13 times, about once every six years.** A typical fall took almost a fifth off earnings and lasted about a year and a half. The deepest by far came in the financial crisis of 2007 to 2009, when earnings fell by more than nine tenths.

## Most Falls Came With a Recession, and the Deep Ones All Did

Most falls lined up with a recession, as Mitchell's idea predicts:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
recession = economics.get_recession_indicator()["United States"].astype(int)

earnings = shiller["Earnings"].astype(float)
earnings.index = pd.PeriodIndex(earnings.index.astype(str), freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")


def turns(values, down=0.10, up=0.10):
    """(high, low) of every fall of 10% from a high, to the lowest point before a rise of 10%."""
    rows, state, peak, trough, start = [], "up", 0, 0, 0
    for i in range(1, len(values)):
        if state == "up":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "down", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((start, trough))
            state, peak = "up", i
    if state == "down":
        rows.append((start, trough))
    return rows


falls = []
for high, low in turns(earnings.to_numpy()):
    h, lo = earnings.index[high], earnings.index[low]
    falls.append({"High": h, "Low": lo, "Fall": earnings.iloc[low] / earnings.iloc[high] - 1, "Recession": recession.loc[h:lo].sum() > 0})
falls = pd.DataFrame(falls)
since_1946 = falls[falls["High"] >= pd.Period("1946-01", "M")]

print(since_1946)
print(len(since_1946), since_1946["Recession"].sum())
```
{% endcapture %}
{% include ft-chart.html id="ern-falls" src="/assets/data/article-charts.json" label="Every fall of 10% or more in S&P 500 earnings with or without a recession, 1946 to 2025" code=code_falls mcp="Using Robert Shiller's monthly S&P 500 earnings and the NBER recession indicator, which falls of 10% or more in 12-month earnings from 1946 to 2025 overlapped a US recession, and how deep was each fall?" %}

**Every fall of more than a fifth came with a recession, and the four falls without one all stayed below that.** Could that be chance? Since 1946 the US was in recession in about one month in eight, so falls as long as these, placed at random, would have overlapped a recession about five times. Nine did, almost twice as many, and a gap that large is very unlikely to be chance.

The four falls without a recession came at very different times: during the Korean War from 1950, with the collapse of the oil price in 1986 and again from 2014, and in 2022, when inflation and interest rates rose fast. Each time the economy as a whole kept growing.

It works the other way round too. Of the twelve recessions from 1948 to 2020, all but three brought a fall of a tenth or more in earnings, and those three were short, each lasting a year or less.

## Shares Fell Far Less Than Profits

By Williams' rule a share should move less than a year's profits, and in most falls it did:

{% capture code_px %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
recession = economics.get_recession_indicator()["United States"].astype(int)

shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")
earnings = shiller["Earnings"].astype(float)
price = shiller["Price"].astype(float)


def turns(values, down=0.10, up=0.10):
    """(high, low) of every fall of 10% from a high, to the lowest point before a rise of 10%."""
    rows, state, peak, trough, start = [], "up", 0, 0, 0
    for i in range(1, len(values)):
        if state == "up":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "down", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            rows.append((start, trough))
            state, peak = "up", i
    if state == "down":
        rows.append((start, trough))
    return rows


rows = []
for high, low in turns(earnings.to_numpy()):
    h, lo = earnings.index[high], earnings.index[low]
    if h < pd.Period("1946-01", "M"):
        continue
    window = price.loc[h:lo]
    rows.append({
        "High": h, "Low": lo, "Recession": recession.loc[h:lo].sum() > 0,
        "Largest fall": (window / window.cummax() - 1).min(),
        "High to low": price[lo] / price[h] - 1,
    })
rows = pd.DataFrame(rows)

print(rows)
print(rows.groupby("Recession")["Largest fall"].median(), (rows["High to low"] > 0).sum())
```
{% endcapture %}
{% include ft-chart.html id="ern-px" src="/assets/data/article-charts.json" label="Largest fall and change in S&P 500 prices during each fall of 10% or more in earnings, 1946 to 2025" code=code_px mcp="For each fall of 10% or more in the S&P 500's 12-month earnings in Robert Shiller's data from 1946 to 2025, how far did the S&P 500 price fall at worst between the earnings high and low, and did that period include an NBER recession?" %}

**While profits fell, the index was at worst about a sixth below its earlier high in a typical fall with a recession, and less than a tenth below it in one without.** In most falls the index even stood higher when earnings hit bottom than when they peaked. Shares look ahead, as Williams' rule predicts, and by the time profits reached their low, prices had usually moved on to the recovery.

Deep falls in profits still hurt shareholders. The index's two largest losses came with the two deepest falls in earnings, after the dot-com bubble in 2000 to 2001 and in the financial crisis of 2007 to 2009, when it fell about half. And the high and the low of earnings are only known afterwards. Someone watching earnings fall in 2008 could not tell whether the fall would stop short of a fifth, like the falls without a recession, or wipe out almost all of the profits.

## Where It Misleads

### Most of the 2008 Fall Was Write-Downs

The S&P 500's earnings are what the companies report, including large one-off losses. In the last three months of 2008 the companies of the index together reported a loss of about $200 billion, about $62 billion of it at AIG alone, mostly through write-downs of assets.[^hodge] The national accounts also measure the profits of all US corporations, listed or not, and leave such write-downs out. Those profits fell far less:

{% capture code_nipa %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1946-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
profits = economics.get_corporate_profits()

earnings = shiller["Earnings"].astype(float)
earnings.index = pd.PeriodIndex(earnings.index.astype(str), freq="M")
earnings = earnings[earnings.index.month % 3 == 0]
earnings.index = earnings.index.asfreq("Q")

# national accounts profits are at annual rates: average them over four quarters to match 12-month earnings
average = profits["Corporate Profits"].astype(float).rolling(4).mean()
average.index = pd.PeriodIndex(average.index.astype(str), freq="Q")

quarters = pd.period_range("2005Q1", "2012Q4", freq="Q")
compare = pd.DataFrame({
    "S&P 500 earnings": earnings.loc[quarters] / earnings.loc["2007Q2"] * 100,
    "All US corporations": average.loc[quarters] / average.loc["2007Q2"] * 100,
})

print(compare)
```
{% endcapture %}
{% include ft-chart.html id="ern-nipa" src="/assets/data/article-charts.json" label="S&P 500 earnings and national accounts profits of all US corporations, 2005 to 2012" code=code_nipa mcp="How did the S&P 500 12-month earnings in Robert Shiller's data compare with US corporate profits of the national accounts, averaged over four quarters, from 2005 to 2012?" %}

**In the financial crisis the profits of all US corporations fell about a quarter, while the S&P 500's earnings fell by more than nine tenths.** Measured this way, profits fell a tenth or more only in recessions from 1947 to 2025. So the falls without a recession belong to the index, with its reported write-downs and the weight of single industries such as oil, more than to the profits of the economy as a whole.

### Before 1946 Almost Every Fall Met a Recession

Before 1946 almost every fall in earnings came with a recession, which looks like an even closer link. In those years, however, the US was in recession about four months in every ten, so almost any long fall overlapped one by chance. Shiller's earnings before 1926 are also yearly figures, which blur the timing. That is why the test starts in 1946.

## What This Means for an Earnings Forecast

Profits moved with the economy, as the theory says. Since 1946 far more of the falls in the S&P 500's earnings came with a recession than chance would give, and a recession was what made a fall deep.

**A fall of 10% in earnings on its own was not proof of a recession: one in three came without one, and those stopped short of a fifth.** For a scenario or a stress test, that makes for two separate cases. Without a recession, profits fell by up to almost a fifth and the index usually stayed less than a tenth below its high. With a recession, more than half of the falls went deeper than a fifth, and the worst wiped out almost all of the profits.

In my reading, what tells the two apart at the time is how broad the fall is, and the national accounts profits are the series to watch next to the index: they fell a tenth or more only in recessions, while the index also fell with the oil price and with write-downs. The record rests on only 13 falls, and it would change if a deep fall in profits ever came without a recession.

[^mitchell]: [Wesley Clair Mitchell, Business Cycles, Memoirs of the University of California, 1913](https://archive.org/details/cu31924003462680){:target="_blank"}
[^williams]: [John Burr Williams, The Theory of Investment Value, Harvard University Press, 1938](https://archive.org/details/in.ernet.dli.2015.225177){:target="_blank"}
[^hodge]: [Andrew W. Hodge, Comparing NIPA Profits With S&P 500 Profits, Survey of Current Business, March 2011](https://apps.bea.gov/scb/pdf/2011/03%20March/0311_profits.pdf){:target="_blank"}

### Data and method

**Source:** Robert Shiller's monthly US stock market data, January 1871 to December 2025 (the S&P Composite's 12-month earnings per share and its price); the NBER's US business cycle dates as a monthly recession indicator; and the US Bureau of Economic Analysis' national accounts corporate profits, quarterly from 1947 to 2025.

**How the series are built:** Shiller's earnings are the reported earnings per share of the index over the last 12 months, spread over the months from quarterly figures from 1926 and from yearly figures before that. The earnings of the last months of 2025 rest on the estimates in his data. His price is the monthly average of the daily closes, without dividends. The national accounts profits include the inventory valuation and capital consumption adjustments and are averaged over four quarters to match the 12-month earnings.

**What I did to it:** a fall starts at a high of the 12-month earnings once they are 10% below it, and ends at the lowest point before they have risen 10% from there. A fall comes with a recession when at least one month from its high to its low is an NBER recession month. The chance figure places windows of each fall's own length at every possible start from 1946 to 2025 and counts how often they overlap a recession: about 4.7 times for the 13 falls. With a threshold of 15% there are 8 falls since 1946, 6 with a recession; with 20% there are 5, all with a recession. After inflation the count stays at 13 falls, 9 with a recession. For each recession I take the largest fall in earnings from a year before its start to 18 months after its end. Over the full sample from 1871 there are 29 falls. Of the 16 before 1946, 14 came with a recession, where chance alone gives about 13, as the US was in recession about four months in ten. Of the 12 recessions from 1948 to 2020, nine brought a fall of 10% or more in earnings.

**Limits:** 13 falls since 1946 are a small sample. The NBER dates are set afterwards, sometimes a year or more after a recession began, and the earnings highs and lows are known only in hindsight. Reported earnings include write-downs, which make the deepest falls look deeper than the fall in the companies' running profits.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data, the NBER recession indicator and the national accounts profits directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [how long US business cycles lasted](/articles/business-cycle-length), [bear markets since 1928](/articles/bear-market-history) and [whether high profit margins revert to the mean](/articles/profit-margins-mean-reversion).

**Further reading:** Wesley Clair Mitchell, [Business Cycles](https://archive.org/details/cu31924003462680){:target="_blank"} (University of California, 1913). John Burr Williams, [The Theory of Investment Value](https://archive.org/details/in.ernet.dli.2015.225177){:target="_blank"} (Harvard University Press, 1938). Andrew W. Hodge, [Comparing NIPA Profits With S&P 500 Profits](https://apps.bea.gov/scb/pdf/2011/03%20March/0311_profits.pdf){:target="_blank"} (Survey of Current Business, 2011).

{% include ft-charts-script.html %}
