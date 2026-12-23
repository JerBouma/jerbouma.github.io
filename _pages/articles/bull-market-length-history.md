---
title: "How Long Do Bull Markets Last? About Four Years Since 1942"
seo_title: "Bull Market Length History: Every S&P 500 Bull Market Since 1929"
date: 2034-01-17 15:00:00 +0100
last_modified_at: 2034-01-17
permalink: /articles/bull-market-length-history
excerpt: "From 1942 to 2025 the typical S&P 500 bull market lasted about four years and almost doubled the index. How long it had run said little about when it would end."
description: "Bull market length history: from 1942 to 2025 the typical S&P 500 bull market lasted about four years and almost doubled the index, and how long one had run said little about when it would end."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Markets spend most of their time rising, and every long rise brings the warning that it has gone on too long. Almost a century of daily closes shows how long the rises lasted and whether their age gave anything away."
key_points:
  - "From 1942 to 2025 the S&P 500 had 15 bull markets that ended. The typical one lasted about four years and almost doubled the index."
  - "A bull market's age said little about its end: in most years about one in five of those still running ended within the next year, and the gaps between young and old ones could simply be chance."
  - "The length depends on the 20% line: at 19%, four falls that stopped just short of 20% split the two longest bull markets, and the typical one lasts about two and a half years."
cover:
  image: /assets/images/articles/bull-market-length-history/cover.jpg
  alt: "Painting of a young bull standing in a meadow next to a cow, sheep and a ram, with a farmer leaning on a tree and a flat Dutch landscape behind them."
  credit: "The Bull, Paulus Potter, 1647, public domain (Mauritshuis, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Paulus_Potter_-_The_Bull_-_136_-_Mauritshuis.jpg"
  position: "50% 45%"
  creator: "Paulus Potter"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 24 March 2000, at the top of the dot-com bubble, the S&P 500 closed almost seven times higher than at its low after the crash of October 1987. That rise had lasted more than 12 years, the longest the index has had since 1928. The one that began at the low of the financial crisis in March 2009 came close: almost 11 years, until the pandemic hit in February 2020.

How long does a bull market last? From 1942 to 2025 the S&P 500 had 15 bull markets that ended, and the typical one lasted about four years and almost doubled the index. Before 1942, in the years of the Depression, most were rallies of a few months. Their age gave little away: the record shows no clear link between how long a rise had run and whether it ended in the next year. This matters for anyone who hears that a rise has run "too long", or who sets the length of a good market in a scenario. The length does depend a lot on where the line for a bear market is drawn. I use the daily closes of the S&P 500 from 1928 to 2025, and Robert Shiller's monthly stock prices from 1871 as a check.

## A Bull Market Runs From One Bear Market to the Next

Like a [bear market](/articles/bear-market-history), a bull market has no official definition. I use the common one: a bear market is a fall of 20% or more from a high, and it ends at its lowest close once the index has risen 20% from there. A bull market is everything in between, from the low of one bear market to the high where the next one starts. By that rule the S&P 500 gained at least 20% in every bull market, and it spent about three-quarters of its trading days from 1928 to 2025 in one.

The S&P 500 had 26 bull markets that ended between 1929 and 2025, and one more that started in October 2022 and had not ended by the end of 2025. Before 1942 they were short, and from 1942 they lasted years:

{% capture code_each %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))


def bull_markets(close, down=0.2, up=0.2):
    """Every rise from the low of a bear market to the high of the next one."""
    values, dates, bears = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            bears.append((start, trough))
            state, peak = "bull", i
    rows = [(bears[k - 1][1], bears[k][0], False) for k in range(1, len(bears))]
    if state == "bull":
        rows.append((bears[-1][1], peak, True))  # not ended by the last day of the data
    bulls = pd.DataFrame([(dates[lo], dates[hi], values[hi] / values[lo] - 1, still) for lo, hi, still in rows], columns=["Low", "High", "Gain", "Open"])
    bulls["Years"] = (bulls["High"] - bulls["Low"]).dt.days / 365.25
    return bulls


bulls = bull_markets(close)
ended = bulls[~bulls["Open"]]

print(bulls)
print(ended.groupby(ended["Low"] >= "1942-01-01")[["Years", "Gain"]].median())
```
{% endcapture %}
{% include ft-chart.html id="bul-each" src="/assets/data/article-charts.json" label="Length in years and gain of each S&P 500 bull market, by the year of its low, 1929 to 2025" code=code_each mcp="What were the daily closes of the S&P 500 index ^GSPC from 1928 to 2025, using Yahoo Finance data?" %}

**From 1942 the typical bull market lasted about four years and almost doubled the index.** The year is a fair place to split: the low came in April 1942, in the first months of the American war after Pearl Harbor, and the run of short, violent swings that began with the Wall Street Crash ended there. Before it, the 11 bull markets lasted about five months in the typical case. Most were sharp rallies inside a falling market, such as the summer of 1932, when the index doubled in three months and then fell back.

A few long rises take up most of the time. The two that ran for more than a decade, from 1987 and from 2009, make up about a third of all the time the index spent in bull markets since 1942.

A rule like this also says something about what a bull market is worth to an investor who waits for proof. It only counts as a bull market once the index is 20% above its low, and 8 of the 26 gained less than a third in total, so little of their rise was left by the time they could be named. That happened mostly in the 1930s. From 1942 it was 3 of 15, among them the short rebounds after the attacks of September 2001 and in the winter of 2008.

## A Bull Market's Age Told Little About Its End

A common worry is that a bull market has gone on too long. The academic work points the other way, if anything. Asger Lunde and Allan Timmermann, in the working paper version of their study, found that "the longer a bull market has lasted, the lower is the probability that it will come to a termination".[^lunde] Adrian Pagan and Kirill Sossounov found that a simple random walk explains the bull and bear markets in share prices about as well as more complex models do, which would mean the age of a rise holds no information at all.[^pagan]

The S&P 500 sides with neither of them clearly. In most years about one in five of the bull markets still running ended within the next year:

{% capture code_age %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))


def bull_markets(close, down=0.2, up=0.2):
    """Every rise from the low of a bear market to the high of the next one."""
    values, dates, bears = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            bears.append((start, trough))
            state, peak = "bull", i
    rows = [(bears[k - 1][1], bears[k][0], False) for k in range(1, len(bears))]
    if state == "bull":
        rows.append((bears[-1][1], peak, True))  # not ended by the last day of the data
    bulls = pd.DataFrame([(dates[lo], dates[hi], values[hi] / values[lo] - 1, still) for lo, hi, still in rows], columns=["Low", "High", "Gain", "Open"])
    bulls["Years"] = (bulls["High"] - bulls["Low"]).dt.days / 365.25
    return bulls


bulls = bull_markets(close)
bulls = bulls[bulls["Low"] >= "1942-01-01"]
years, still = bulls["Years"].to_numpy(), bulls["Open"].to_numpy()

# of the bull markets that had lasted k years, the share whose high came within the next year
for k in range(0, 8):
    alive = ((years >= k) & (~still | (years >= k + 1))).sum()
    ended = ((years >= k) & (years < k + 1) & ~still).sum()
    print(k, alive, ended, ended / alive)
```
{% endcapture %}
{% include ft-chart.html id="bul-age" src="/assets/data/article-charts.json" label="Share of US bull markets that ended within the next year, by the years since their low, S&P 500 from 1942 and Shiller's monthly prices from 1871" code=code_age mcp="Using Robert Shiller's US stock market data, what was the monthly Price of US stocks from 1871 to 2025?" %}

**How long a bull market had run told little about whether it would end within the next year.** In the daily data the share was higher for those past four years, about a quarter to a third against about one in seven for the younger ones, but by then only a handful were left, and the difference could simply be chance. In Shiller's monthly prices from 1871, with more bull markets behind each bar, the share jumps around with no trend at all.

This leaves the professional with a weaker statement than either side makes. Age alone did not mark the end of a rise, but with 15 bull markets since 1942 the data also can't rule out that it matters a little. Looking at the dates, the ends came with other things, such as a recession, a rise in interest rates or a shock like the pandemic. That is my reading, as the test here is only of age.

## Where It Misleads

### Four Falls Stopped Just Short of 20%

The 20% line is a round number, and the two longest bull markets owe their length to it. Six times from 1942 the S&P 500 fell by between 19% and 20% and turned, and four of those falls came inside the two longest rises: in 1990, when Iraq invaded Kuwait; in 1998, after Russia's default; in 2011, during the euro debt crisis and the downgrade of US government debt; and in the autumn of 2018, while the Fed raised rates. Draw the line at 19% instead, and the rise from 1987 and the rise from 2009 each fall into three. Moved only that little, the typical bull market since 1942 lasts about two and a half years instead of four:

{% capture code_line %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = toolkit.get_historical_data(period="daily")
close = prices["Close"].astype(float)
close.index = pd.to_datetime(close.index.astype(str))


def bull_markets(close, down=0.2, up=0.2):
    """Every rise from the low of a bear market to the high of the next one."""
    values, dates, bears = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            bears.append((start, trough))
            state, peak = "bull", i
    rows = [(bears[k - 1][1], bears[k][0], False) for k in range(1, len(bears))]
    if state == "bull":
        rows.append((bears[-1][1], peak, True))  # not ended by the last day of the data
    bulls = pd.DataFrame([(dates[lo], dates[hi], values[hi] / values[lo] - 1, still) for lo, hi, still in rows], columns=["Low", "High", "Gain", "Open"])
    bulls["Years"] = (bulls["High"] - bulls["Low"]).dt.days / 365.25
    return bulls


# the same rule with other lines for the fall that ends a bull market and the rise that starts one
for line in [0.15, 0.19, 0.20, 0.25, 0.30]:
    bulls = bull_markets(close, line, line)
    ended = bulls[~bulls["Open"] & (bulls["Low"] >= "1942-01-01")]
    print(line, len(ended), ended["Years"].median(), ended["Years"].max())
```
{% endcapture %}
{% include ft-chart.html id="bul-line" src="/assets/data/article-charts.json" label="Median length in years of S&P 500 bull markets since 1942 for falls of 15, 19, 20, 25 and 30 percent" code=code_line mcp="What were the daily closes of the S&P 500 index ^GSPC from January 1928 to December 2025, using Yahoo Finance data?" %}

A wider line works the other way: at 30%, few falls are large enough to end a bull market, and the typical one since 1942 lasts more than a decade. Any statement of the form "the average bull market lasts X years" is a statement about the line as much as about the market. For a portfolio, a fall of 19% hurt as much as one of 20%.

### Inflation Cut the 1970s Into Pieces

The index is a price, without dividends and before inflation. In Shiller's monthly prices, which go back to 1871, the rule finds about the same typical length in price and after inflation, close to three years. But single bull markets change. The rise from the end of 1974 ran to the summer of 1987 in price. After inflation, which reached double digits in the late 1970s after the second oil shock, it ended in 1976, and the real value of shares only began a long rise in 1982:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.to_datetime(shiller.index.astype(str))


def bull_markets(close, down=0.2, up=0.2):
    """Every rise from the low of a bear market to the high of the next one."""
    values, dates, bears = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        elif values[i] < values[trough]:
            trough = i
        elif values[i] >= values[trough] * (1 + up):
            bears.append((start, trough))
            state, peak = "bull", i
    rows = [(bears[k - 1][1], bears[k][0], False) for k in range(1, len(bears))]
    if state == "bull":
        rows.append((bears[-1][1], peak, True))  # not ended by the last month of the data
    return pd.DataFrame([(dates[lo], dates[hi], still) for lo, hi, still in rows], columns=["Low", "High", "Open"])


for column in ["Price", "Real Price"]:
    bulls = bull_markets(shiller[column].astype(float))
    bulls["Years"] = ((bulls["High"].dt.year - bulls["Low"].dt.year) * 12 + bulls["High"].dt.month - bulls["Low"].dt.month) / 12
    print(column, len(bulls), bulls.loc[~bulls["Open"], "Years"].median())
    print(bulls)
```
{% endcapture %}
{% include ft-chart.html id="bul-real" src="/assets/data/article-charts.json" label="Length in years of each bull market in Robert Shiller's monthly US stock prices, in price and after inflation, 1877 to 2025" code=code_real mcp="Using Robert Shiller's US stock market data, what were the monthly Price and Real Price of US stocks from 1871 to 2025?" %}

Monthly averages also smooth the fastest falls away, so the fall of early 2020 and several shorter bear markets, such as those of 1957 and 1966, do not end a bull market in Shiller's data. That is why the monthly bull markets after the war look longer than the daily ones, because the rule sees fewer falls.

### The Last One Had Not Ended

The rise that began in October 2022 had lasted more than three years by the end of 2025 and almost doubled the index. It is left out of the typical length, because its end is not known. Leaving out the rises that are still running makes the typical length look a little shorter than it is, because the longest rises are the most likely to be running at any given moment.

## What This Means for a Market Outlook

Shares rise over long periods, and bull markets are where they do it: the S&P 500 spent about three-quarters of its trading days from 1928 to 2025 in one. From 1942 the typical bull market lasted about four years and almost doubled the index, but the range runs from a few months to more than 12 years.

**A bull market's age is a weak argument for its end: in the data since 1942 there is no clear sign that old rises ended sooner than young ones.** "This rally has gone on too long" is not supported by the record, and neither is the academic finding that old bull markets are the safest. For a scenario, the length of the good market is better treated as uncertain, with the typical case at two and a half to four years, depending on the line, and a long tail of rises of a decade or more.

The finding would change with a run of bull markets that all ended at a similar age, which the record has not shown. More useful than the age of a rise are the things that came with the past ends: the recession indicators, the path of interest rates, and how far the index stands from its last 20% fall.

[^lunde]: [Asger Lunde and Allan Timmermann, Duration Dependence in Stock Prices: An Analysis of Bull and Bear Markets, Econometric Society World Congress 2000 working paper (published in the Journal of Business & Economic Statistics, 2004)](https://ideas.repec.org/p/ecm/wc2000/1216.html){:target="_blank"}
[^pagan]: [Adrian Pagan and Kirill Sossounov, A simple framework for analysing bull and bear markets, Journal of Applied Econometrics 18(1), 2003](https://ideas.repec.org/a/jae/japmet/v18y2003i1p23-46.html){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 index (^GSPC) from Yahoo Finance, 30 December 1927 to 31 December 2025, and Robert Shiller's monthly US stock market data, January 1871 to December 2025.

**How the series are built:** the S&P 500 is a price index without dividends. Before March 1957, when the 500-stock index began, the daily series is its smaller predecessor. Shiller's price is the monthly average of the daily closes, and his real price divides it by the consumer price index.

**What I did to it:** a bear market starts at a high once the index has closed 20% below it, and ends at the lowest close before the index has risen 20% from it. A bull market runs from that low to the high of the next bear market. The rise into 1929 is left out because its low comes before the data starts, and the rise from October 2022, which had not ended by 31 December 2025, runs to its highest close up to that date and is left out of the medians. Lengths are in years of 365.25 days from the low to the high. The age test takes, for each year since the low, the bull markets that had lasted that long and counts those that ended within the next year; a logit of that on the age is in the chart's note. The other lines use the same rule with falls and rises of 15% to 30%.

**Limits:** 15 bull markets since 1942 are a small sample, and the share for the oldest ones rests on three or four. The 20% line is a convention, and the length changes a lot with it. The index leaves out dividends, which were large before the 1960s, and inflation.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the S&P 500's prices and Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Adrian Pagan and Kirill Sossounov, [A simple framework for analysing bull and bear markets](https://ideas.repec.org/a/jae/japmet/v18y2003i1p23-46.html){:target="_blank"} (Journal of Applied Econometrics, 2003). Asger Lunde and Allan Timmermann, [Duration Dependence in Stock Prices: An Analysis of Bull and Bear Markets](https://ideas.repec.org/a/bes/jnlbes/v22y2004p253-273.html){:target="_blank"} (Journal of Business & Economic Statistics, 2004).

{% include ft-charts-script.html %}
