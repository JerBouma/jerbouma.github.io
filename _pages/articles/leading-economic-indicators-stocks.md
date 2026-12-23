---
title: "Leading Indicators and the Stock Market: Which Turns First?"
seo_title: "Leading Economic Indicators and Stocks: Which Comes First?"
date: 2034-05-30 15:00:00 +0200
last_modified_at: 2034-05-30
permalink: /articles/leading-economic-indicators-stocks
excerpt: "In eight of the ten US recessions since 1957 the S&P 500 hit its low before the OECD's leading indicator did, usually by a month or two. Share prices are one of the indicator's ingredients, and its revised history makes it look better for shares than it was."
description: "Do leading economic indicators turn before stocks? In eight of ten US recessions since 1957 the S&P 500 hit bottom before the OECD leading indicator did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "A leading indicator is built to warn of turns in the economy months ahead, and share prices are said to do the same. I checked which of the two turned first in every US recession since 1957, and what the indicator said about shares."
key_points:
  - "In eight of the ten US recessions since 1957 the S&P 500 hit its low before the OECD's leading indicator for the US did, usually by a month or two. Both mostly turned before the recession was over."
  - "Until 1990, shares did far better in the months after the indicator had risen than after it had fallen. Since then the gap has been smaller and could simply be chance."
  - "The indicator's history was smoothed with later data and contains share prices, so it flatters the indicator. About two in five of the times it stayed below its long-run average for half a year or more came without a recession."
cover:
  image: /assets/images/articles/leading-economic-indicators-stocks/cover.jpg
  alt: "Photograph of a red metal weather vane in the shape of a rooster on a rusty pole, with the compass letters N, E, S and W below it, against a clear blue evening sky."
  credit: "Cockerel on a weather vane, Nevit Dilmen, 2006, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Wind_vane_05643.jpg"
  position: "50% 35%"
  creator: "Nevit Dilmen"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In October 1974, almost a year into the recession that followed the Arab oil embargo, the S&P 500 reached the low of its worst bear market since the Second World War. The OECD's composite leading indicator for the US, a series built to turn before the economy does, kept falling for three more months, until January 1975.

Which turns first, the stock market or the leading indicators? Usually the stock market. In eight of the ten US recessions since 1957 the S&P 500 hit bottom before the OECD's indicator did, mostly by a month or two. That matters because leading indicators are often read as a guide to markets, while share prices are themselves one of the series the indicator is made of. I use the OECD's indicator for the US from 1955, the daily closes of the S&P 500 and the recession dates of the National Bureau of Economic Research, all to December 2025, with five other countries as a check.

## Shares Hit Bottom Before the Leading Indicator

The idea of a leading indicator goes back to Wesley Mitchell and Arthur Burns at the National Bureau of Economic Research. In May 1938, with the US in a second deep slump, they went through hundreds of series to find the most reliable signs of a revival. Stock prices made their short list, turning about seven months before the economy did.[^mb] They also warned that no single series could be trusted on its own, because each one sometimes turned without the economy following.

The OECD builds its composite leading indicator in that spirit. It combines series that tend to turn early, such as new orders, building, surveys and share prices, into one index that is meant to turn six to nine months before the economy.[^oecd] The index is scaled so that its long-run average is 100: above 100 points to activity above its trend, below 100 to activity below it. If both the index and the stock market run ahead of the economy, the question is which one runs ahead of the other.

For each recession I compared the month in which the S&P 500 hit its low with the month of the indicator's low. In most of them, shares got there first:

{% capture code_low %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1955-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

leading = economics.get_composite_leading_indicator(countries="United States")["United States"].astype(float)
recession = economics.get_recession_indicator()["United States"].astype(float)
close = toolkit.get_historical_data()["Close"]

leading.index = pd.PeriodIndex(leading.index.astype(str), freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()

# NBER recession months: the first and the last month of each recession since 1957
months = recession.loc["1947-01":"2025-12"]
firsts = [m for m in months.index[1:] if months[m] == 1 and months[m - 1] == 0]
lasts = [m for m in months.index[:-1] if months[m] == 1 and months[m + 1] == 0]

rows = {}
for i, (first, last) in enumerate(zip(firsts, lasts)):
    if first < pd.Period("1957-01", "M"):
        continue
    # from the first recession month to two years after the last, or to the next recession
    end = min(last + 24, firsts[i + 1] - 1) if i + 1 < len(firsts) else last + 24
    low = close.loc[first.start_time : end.end_time].idxmin()
    leading_low = leading.loc[first:end].idxmin()
    rows[f"{first - 1} to {last}"] = {
        "Stock low": low.date(),
        "Indicator low": leading_low,
        "Months between": (leading_low - pd.Period(low, "M")).n,
        "S&P 500 above its low": close.loc[: leading_low.end_time].iloc[-1] / close[low] - 1,
    }

print(pd.DataFrame(rows).T)
```
{% endcapture %}
{% include ft-chart.html id="lei-low" src="/assets/data/article-charts.json" label="Months from the S&P 500's recession low to the low of the OECD composite leading indicator for the US, ten recessions since 1957" code=code_low mcp="For each US recession dated by the NBER since 1957, in which month did the S&P 500 have its lowest daily close and in which month did the OECD composite leading indicator for the United States have its lowest reading, from the first recession month to two years after the last, with data to 31 December 2025?" %}

**In eight of the ten US recessions since 1957 the S&P 500 hit its low before the leading indicator, usually by a month or two.** In 2009 both turned in the same month, in the depths of the financial crisis. The indicator came first only in 1982, when shares took off in August as interest rates began to come down.

A month or two is not much, and the OECD smooths out the short wiggles in the indicator, which on its own can push its turns a little later. Still, it gave no earlier sign of the bottom than share prices did. By the time it hit its low, the S&P 500 was typically already about a tenth above its own.

## Both Usually Turned Before the Recession Ended

That is in line with what Mitchell and Burns found for share prices. In most recessions both turned some months before the economy itself began to grow again, as in 1981-82, when the Federal Reserve held interest rates high to break inflation, and in the financial crisis of 2007-09:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1955-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

leading = economics.get_composite_leading_indicator(countries="United States")["United States"].astype(float)
leading.index = pd.PeriodIndex(leading.index.astype(str), freq="M")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()
month_end = close.resample("ME").last()
month_end.index = month_end.index.to_period("M")

# from a year and a half before each recession to a year after the later of the two lows
spans = {"1973-75": ("1972-06", "1976-01"), "1981-82": ("1980-02", "1983-08"), "2001": ("1999-10", "2004-02"), "2007-09": ("2006-07", "2010-03")}
for name, (start, end) in spans.items():
    print(name)
    print(pd.DataFrame({"S&P 500": month_end.loc[start:end], "Leading indicator": leading.loc[start:end]}).round(2))
```
{% endcapture %}
{% include ft-chart.html id="lei-paths" src="/assets/data/article-charts.json" label="The S&P 500 and the OECD composite leading indicator for the US month by month through the recessions of 1973-75, 1981-82, 2001 and 2007-09" code=code_paths mcp="Show the S&P 500 at the end of each month and the OECD composite leading indicator for the United States from July 2006 to March 2010, with data to 31 December 2025. In which month did each reach its low?" %}

**Shares and the indicator usually turned within a few months of each other, and before the recession was over.** The exception was 2001, after the dot-com bubble had burst. Both picked up for a few months around the end of the recession and then fell again, shares to a low almost a year later.

## Shares Rose More After the Indicator Had Risen

A turn at the bottom is one test. The broader claim is that the indicator tells you something about how shares will do in the months ahead. In the textbook view of an efficient market it shouldn't, because public news is in prices as soon as it is out.

To test it, I split the months since 1956 into those in which the indicator rose and those in which it fell, and looked at what the S&P 500 did two months later, which leaves time for each reading to be published. Until 1990 the difference was large:

{% capture code_ret %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1955-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

countries = ["United States", "Germany", "Japan", "United Kingdom", "France", "Canada"]
leading = economics.get_composite_leading_indicator(countries=countries).astype(float)
shares = economics.get_share_prices(countries=countries[1:]).astype(float)
leading.index = pd.PeriodIndex(leading.index.astype(str), freq="M")
shares.index = pd.PeriodIndex(shares.index.astype(str), freq="M")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].dropna()
month_end = close.resample("ME").last()
month_end.index = month_end.index.to_period("M")


def after(price, indicator, start, end):
    # compare the indicator's change in month m with the price change of month m+2, to leave time for publication
    change = price.pct_change().shift(-2)
    rising = indicator.diff().gt(0).where(indicator.diff().notna())
    data = pd.DataFrame({"Change": change, "Rising": rising}).loc[start:end].dropna()
    average = data.groupby("Rising")["Change"].mean()
    return ((1 + average) ** 12 - 1).rename({1.0: "Indicator rose", 0.0: "Indicator fell"}).round(3).to_dict()


for start, end in [("1956-01", "1989-12"), ("1990-01", "2025-12")]:
    print("United States", start, end, after(month_end, leading["United States"], start, end))
for country in countries[1:]:
    print(country, after(shares[country].dropna(), leading[country].dropna(), "1961-01", "2025-12"))
```
{% endcapture %}
{% include ft-chart.html id="lei-ret" src="/assets/data/article-charts.json" label="Average price change of the S&P 500 a year, two months after the OECD composite leading indicator for the US rose or fell, 1956 to 1989 and 1990 to 2025, and of share prices in five other countries" code=code_ret mcp="Using the monthly OECD composite leading indicator and the S&P 500 at the end of each month, what was the average monthly price change of the S&P 500, annualised, two months after a month in which the indicator for the United States rose, and after one in which it fell, from 1956 to 1989 and from 1990 to 2025, with data to 31 December 2025?" %}

**From 1956 to 1989, the S&P 500 rose at a pace of about 16% a year after a month in which the indicator had risen, and was flat after one in which it had fallen.** That gap is too large to be chance. Since 1990 it has been about half as wide, and could simply be chance.

Germany, Japan, the United Kingdom, France and Canada show the same pattern: in all five, shares did far better after their own indicator had risen. On these numbers the indicator looks like a useful guide for shares, but they come from a history of the indicator that was rewritten with later data.

## The Indicator's History Knows Too Much

### Its Past Is Smoothed With Later Data

The OECD smooths out the short wiggles in each series with a filter that works on the whole history at once.[^oecd] For a month in the past, that filter also uses the months that came after it, so the reading for 1974 or 2008 in the data is not the one people saw at the time. A turn is often only clear several months after it happened.

Next to that, the OECD only developed the indicator in the 1970s,[^oecd] so for many of the years before 1990, when the gap in returns was widest, nobody could have read it at all. I don't have the readings of the time, so I can't say how much of the gap would have been left, but it was probably smaller.

### Share Prices Are Part of the Indicator

Share prices are one of the series in the US indicator,[^fred] and the OECD counts them among those that react early because they move on expectations.[^oecd] So part of what the indicator says about the stock market is the stock market itself, with a delay. That also explains why it turned at about the same time as shares in most recessions: it can't turn much earlier than one of its own ingredients.

### Many Warnings Came Without a Recession

As a warning sign the indicator has a more practical problem. Since 1957 it has often stayed below 100 for half a year or more without a recession under way or one following within a year and a half:

{% capture code_false %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

leading = economics.get_composite_leading_indicator(countries="United States")["United States"].astype(float)
recession = economics.get_recession_indicator()["United States"].astype(float)
leading.index = pd.PeriodIndex(leading.index.astype(str), freq="M")
recession.index = pd.PeriodIndex(recession.index.astype(str), freq="M")

# spells of at least six months with the indicator below 100
spells, start = [], None
for month, below in (leading < 100).items():
    if below and start is None:
        start = month
    if not below and start is not None:
        if (month - start).n >= 6:
            spells.append((start, month - 1))
        start = None
# a spell still running at the end of the data
if start is not None and (leading.index[-1] - start).n + 1 >= 6:
    spells.append((start, leading.index[-1]))

for first, last in spells:
    followed = recession.loc[first - 1 : first + 18].max() == 1
    print(first, last, "recession" if followed else "no recession", round(leading.loc[first:last].min(), 1))
```
{% endcapture %}
{% include ft-chart.html id="lei-false" src="/assets/data/article-charts.json" label="The OECD composite leading indicator for the US and NBER recessions, 1957 to 2025" code=code_false mcp="Show the OECD composite leading indicator for the United States every month from 1957 to 2025, with data to 31 December 2025. In which periods did it stay below 100 for six months or more, and was the US in a recession then or within the next 18 months?" %}

**About two in five of those long spells below 100 came without a recession, among them the slowdowns of 1966 and 1995 and the one that began in 2022, as the Federal Reserve raised interest rates quickly.** Share prices give false alarms too: some bear markets in the S&P 500 came without a recession, as the [article on stocks and unemployment](/articles/stock-market-and-unemployment) shows. Combining shares with other early series in one index did not get rid of them.

## What This Means for Reading a Leading Indicator

The textbook view holds up: share prices do turn before the economy, as Mitchell and Burns found in 1938, and so does a leading indicator. But at the bottom of a recession the OECD's indicator for the US usually turned a little after shares. It is a summary of the early signs in the economy, and shares are one of them. That makes it useful for reading where the economy is heading, but it rarely told an investor anything the stock market had not already shown.

I would read a leading indicator next to share prices instead of as a way to get ahead of them, and expect false alarms from both. Any test of it on its revised history flatters it, so a strategy built on it needs the readings as they were first published. Series that are not revised, such as [the yield curve](/articles/yield-curve-inversion-recession), are easier to test honestly.

[^mb]: [Wesley C. Mitchell and Arthur F. Burns, Statistical Indicators of Cyclical Revivals, NBER Bulletin 69, 28 May 1938](https://www.nber.org/chapters/c4251.pdf){:target="_blank"}
[^oecd]: [OECD, OECD System of Composite Leading Indicators, April 2012](https://www.oecd.org/content/dam/oecd/en/data/methods/OECD-System-of-Composite-Leading-Indicators.pdf){:target="_blank"}
[^fred]: [OECD, Leading Indicators OECD: Component Series: Share Prices: Normalised for United States, via FRED](https://fred.stlouisfed.org/series/USALOCOSPNOSTSAM){:target="_blank"}

### Data and method

**Source:** the OECD composite leading indicator, amplitude adjusted, monthly, for the United States from January 1955 and for Germany, Japan, the United Kingdom, France and Canada from the late 1950s or early 1960s, as available in December 2026; the OECD share price indices of those five countries; daily closes of the S&P 500 index (^GSPC) via Yahoo Finance; and the National Bureau of Economic Research's recession months; all to 31 December 2025.

**How the series is built:** the OECD combines several early series per country (such as orders, building, surveys and share prices, depending on the country), takes out their long-run trend and short wiggles with a Hodrick-Prescott filter (as described in the OECD's method note of 2012), scales each one and averages them into an index with a long-run average of 100. Past readings are revised as new data comes in. The OECD share price indices are monthly averages of daily prices in local currency, without dividends.

**What I did to it:** the stock market low of a recession is the lowest daily close from the first recession month to 24 months after the last, or to the month before the next recession; the indicator's low is its lowest reading over the same months. For the returns, a month counts as rising when the indicator was higher than the month before, and I compared it with the price change two months later, to leave time for publication; month-end closes for the S&P 500, from January 1956 to December 2025 (the last reading used is that of October 2025). The gap between months after a rise and after a fall has a t-value of 3.1 from 1956 to 1989 and 1.4 from 1990 to 2025 (Welch), and between 3.7 and 5.9 in the five other countries. A long spell below 100 is one of at least six months in a row; it counts as a warning that came true when a recession was under way or began within 18 months of its start. With 12 months instead, nine of the 17 came without a recession, because the spells of 1989 and 2018 began more than a year before the recessions of 1990 and 2020. The last spell began in June 2022 and was still running at the end of the data.

**Limits:** ten recessions are few, and the split at 1990 was chosen after looking at the data. The readings of the indicator that were available at the time are not in the data, and the OECD developed the indicator in the 1970s, so every test of returns here uses hindsight. The S&P 500's price changes leave out dividends, which doesn't change the comparison between the two groups much because dividends are steady from month to month.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the OECD indicators and share prices, the NBER recession dates and the S&P 500's daily prices ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** G. William Schwert, [Stock Returns and Real Activity: A Century of Evidence](https://doi.org/10.1111/j.1540-6261.1990.tb02434.x){:target="_blank"} (Journal of Finance, 1990), on how far US share prices run ahead of production. [Do stocks bottom before unemployment peaks?](/articles/stock-market-and-unemployment), on a series that turns after shares. [GDP growth and stock returns](/articles/gdp-growth-stock-returns-correlation), on how weakly a year's growth and a year's returns line up.

{% include ft-charts-script.html %}
