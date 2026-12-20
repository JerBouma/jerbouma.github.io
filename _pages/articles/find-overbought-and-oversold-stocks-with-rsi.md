---
title: "How to Find Overbought and Oversold Stocks with the RSI"
seo_title: "RSI in Python: Find Overbought and Oversold Stocks"
date: 2027-11-09 15:00:00 +0100
last_modified_at: 2027-11-09
permalink: /articles/find-overbought-and-oversold-stocks-with-rsi
excerpt: "After the tariff shock of April 2025 the S&P 500's RSI fell to 22 and the index rose 11% the next month, yet from 2015 to 2025 Nvidia's month after an oversold reading was flat against 5.6% in an ordinary month. Four worked examples in Python with the RSI, its history, the returns after a signal and the other common signals."
description: "Calculate the Relative Strength Index (RSI) in Python, find overbought and oversold stocks, and check what happened after the RSI crossed 70 or 30 for each stock."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Risk & Derivatives, Finance How-to]
share: true
standfirst: "The Relative Strength Index says whether a share has risen or fallen in a one-sided way over the last few weeks. In Python it is one method call, and a second one shows what the stock did after earlier readings like it."
key_points:
  - "From 2015 to 2025 Nvidia's RSI was above 70, the usual overbought line, on about one trading day in six, and in the month after it crossed that line the share rose about as much as in any other month."
  - "Across ten large US companies and the S&P 500, the month after the RSI crossed above 70 was weaker than an ordinary month in nine of the eleven, by almost one percentage point on average, and still a gain in eight."
  - "After the RSI fell below 30 the picture was mixed: better than an ordinary month for seven of the eleven, worse for Nvidia and Exxon Mobil."
image: /assets/images/articles/find-overbought-and-oversold-stocks-with-rsi/cover.jpg
cover:
  image: /assets/images/articles/find-overbought-and-oversold-stocks-with-rsi/cover.jpg
  alt: "A black and white photograph of two teams of athletes pulling on a long rope across a grass field, watched by judges in straw hats, with a stone university building behind them."
  credit: "Greek team against the St. Louis Turners in the tug of war at the 1904 Olympics in St. Louis, Missouri History Museum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Greek_team_vs._St._Louis_Turners_-2_during_the_Tug_of_War_competition_at_the_1904_Olympics.jpg"
  position: "50% 55%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In early April 2025, in the days after the United States announced tariffs on imports from almost every country, the Relative Strength Index of the S&P 500 fell to 22 at its lowest. Anything below 30 counts as oversold, and this time the textbook reading worked: a month after the RSI crossed that line, the index was about 11% higher, after the tariffs were largely paused.

How do you find out whether a stock is overbought or oversold, and whether that tells you anything? The Relative Strength Index, or RSI, compares a share's recent gains with its recent losses on a scale of 0 to 100, and J. Welles Wilder, who introduced it in 1978, read above 70 as overbought and below 30 as oversold. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, the RSI and a summary of what happened after every earlier crossing are each one method call. Below are four worked examples with prices up to 31 December 2025, retrieved on 20 December 2026, and a section on why April 2025 is a poor guide: from 2015 to 2025 Nvidia's month after an oversold reading was flat on average, against a gain of 5.6% in an ordinary month.

<div class="ca-strip">
  <div><strong>1 indicator</strong><span>the RSI, from 0 to 100</span></div>
  <div><strong>11 years</strong><span>of what came after each signal</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, free data plan to start</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The prices come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the last five years of each example. The full period from 2015 needs a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance for prices, which is enough for every example in this article. Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The prices are adjusted for dividends and splits, and the S&P 500 is included as a ticker of its own, through the SPY ETF.

## Getting the RSI

The steps are the same for every stock:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_relative_strength_index` from `toolkit.technicals`, and the summary and signals from the same module.
{: .ca-steps}

The three examples are far apart on purpose: Nvidia, a chipmaker whose shares rose more than a hundredfold over the period; Coca-Cola, a share that moves slowly; and SPY, an ETF that tracks the S&P 500. To create a Toolkit for them from 2015 to the end of 2025:

```python
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "KO", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None)
```

To get the 14-day RSI on every trading day:

```python
assets.technicals.get_relative_strength_index()
```

Which returns, for the last five trading days of 2025:

| | Nvidia | Coca-Cola | S&P 500 |
|:--|--:|--:|--:|
| 24 December 2025 | 56.89 | 48.52 | 61.85 |
| 26 December 2025 | 58.69 | 46.60 | 61.76 |
| 29 December 2025 | 55.68 | 49.21 | 58.67 |
| 30 December 2025 | 54.80 | 48.42 | 57.61 |
| 31 December 2025 | 53.39 | 46.98 | 51.53 |

Each number is on a scale of 0 to 100: 100 means every day of the last 14 was a gain, 0 that every day was a loss, and 50 that the gains and the losses were about the same size. All three ended 2025 in the neutral middle. With `window=` you set another number of days, and with `period="weekly"` the RSI is calculated on weekly closes.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#rsi"><i class="fas fa-gauge-high" aria-hidden="true"></i>Overbought or oversold</a>
  <a href="#history"><i class="fas fa-clock-rotate-left" aria-hidden="true"></i>Against its own history</a>
  <a href="#after"><i class="fas fa-forward" aria-hidden="true"></i>What came next</a>
  <a href="#signals"><i class="fas fa-bell" aria-hidden="true"></i>Other signals</a>
</div>

### Is it overbought or oversold? {#rsi}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the 14-day Relative Strength Index of Nvidia, Coca-Cola and the S&P 500 on every trading day of 2025, and mark the days above 70 and below 30.<span class="ca-q__tool">Finance Toolkit · momentum · get_relative_strength_index</span></p></div>

The RSI takes the average daily gain and the average daily loss over the last 14 trading days and turns their ratio into a number between 0 and 100. A share that rose on most days, and by more than it fell on the others, ends up above 70. To get it for 2025:

```python
relative_strength_index = assets.technicals.get_relative_strength_index()
relative_strength_index.loc["2025"]
```

The tariff sell-off of early April pushed the S&P 500 and Nvidia deep into the oversold zone within a few days:

{% capture code_rsi %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "KO", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None)

relative_strength_index = assets.technicals.get_relative_strength_index()
rsi_2025 = relative_strength_index.loc["2025"]

days_above_70 = (rsi_2025 > 70).sum()
days_below_30 = (rsi_2025 < 30).sum()
```
{% endcapture %}
{% include ft-chart.html id="rsihow-rsi" src="/assets/data/article-charts.json" label="Relative Strength Index" code=code_rsi mcp="Give the 14-day Relative Strength Index of Nvidia (NVDA), Coca-Cola (KO) and SPY on every trading day of 2025, and count the days above 70 and below 30." %}

The S&P 500 was below 30 on five days in 2025, all of them in March and April, and above 70 on 18 days, mostly in the summer and early autumn as it climbed to new records. Nvidia was above 70 on 28 days, more often than the index, because a share that rises fast fills the 14-day window with gains. Coca-Cola never fell below 30 in 2025.

That last point is how to read the RSI. It measures how one-sided the recent moves were, not how large they were, so a slow share and a fast share can both reach 70. Whether 70 is unusual for that share is a separate question.

<div class="ca-take"><p>The RSI says how one-sided the last 14 days were. A reading above 70 or below 30 is a reason to look closer.</p></div>

### How unusual is the reading for this stock? {#history}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For Nvidia, Coca-Cola and the S&P 500 from 2015 to 2025, how many days was the 14-day RSI above 70 and below 30, and where does its value at the end of 2025 rank in its own history?<span class="ca-q__tool">Finance Toolkit · momentum · get_indicator_summary</span></p></div>

The indicator summary puts the whole history of the RSI in one row per stock: the latest value and where it ranks, the lowest and highest readings, how many days the RSI spent beyond each line and how often it crossed it. To get it with the usual lines of 70 and 30:

```python
assets.technicals.get_indicator_summary("get_relative_strength_index", below=30, above=70, forward_periods=[21])
```

Nvidia spent far more of the eleven years in the overbought zone than the other two:

{% capture code_history %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "KO", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None)

summary = assets.technicals.get_indicator_summary("get_relative_strength_index", below=30, above=70, forward_periods=[21])

share_above_70 = summary["Periods Above"] / summary["Observations"]
share_below_30 = summary["Periods Below"] / summary["Observations"]
rank_at_end_of_2025 = summary["Percentile"]
```
{% endcapture %}
{% include ft-chart.html id="rsihow-zones" src="/assets/data/article-charts.json" label="Time spent overbought and oversold" code=code_history mcp="For Nvidia (NVDA), Coca-Cola (KO) and SPY from 2015 to 2025, summarise the 14-day RSI with 70 and 30 as the lines: the number of days above 70 and below 30 and the percentile of its value at the end of 2025 in its own history." %}

Nvidia's RSI was above 70 on about one trading day in six, against one in eleven for the S&P 500 and one in sixteen for Coca-Cola. All three were below 30 on only one or two days in a hundred, because shares rise on more days than they fall. So a reading of 70 is ordinary for Nvidia and rare for Coca-Cola.

The second view ranks the last reading of 2025 against all the earlier ones. Coca-Cola's RSI of 47 was lower than on about 70% of the days since 2015, which sounds weak until you see that 47 sits close to the middle of the scale. The rank is most useful at the extremes, where it tells you whether a low reading is low for this share.

<div class="ca-take"><p>Judge a reading against the stock's own history. A share in a long rise spends much of its time above 70.</p></div>

### What happened after it crossed the line? {#after}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For Nvidia, Coca-Cola and the S&P 500 from 2015 to 2025, what was the average return over the 21 trading days after the RSI crossed above 70 or below 30, next to the average 21-day return of any day?<span class="ca-q__tool">Finance Toolkit · momentum · get_indicator_summary</span></p></div>

If overbought means a share is due for a fall, the month after the RSI crosses 70 should be weaker than an ordinary month, and the month after it crosses 30 stronger. The same summary measures this with `forward_periods`: the return over the next 21 trading days, about a month, from every crossing, next to the same return from any day. To get it:

```python
assets.technicals.get_indicator_summary("get_relative_strength_index", below=30, above=70, forward_periods=[21])
```

For Nvidia the overbought line meant almost nothing, and the oversold line pointed the wrong way:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "KO", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None)

summary = assets.technicals.get_indicator_summary("get_relative_strength_index", below=30, above=70, forward_periods=[21])

return_after_crossing = summary[["Average 21-Period Return After Crossing Above", "Average 21-Period Return After Crossing Below", "Average 21-Period Return"]]

# Every crossing with its own return over the next 21 trading days
crossings = assets.technicals.get_indicator_summary("get_relative_strength_index", below=30, above=70, forward_periods=[21], show_crossings=True)
```
{% endcapture %}
{% include ft-chart.html id="rsihow-after" src="/assets/data/article-charts.json" label="Return in the month after a crossing" code=code_after mcp="For Nvidia (NVDA), Coca-Cola (KO) and SPY from 2015 to 2025, give the average return over the 21 trading days after the 14-day RSI crossed above 70 and after it crossed below 30, and the average 21-day return of any day." %}

In the month after its RSI crossed above 70, Nvidia rose 5.4% on average, about the same as the 5.6% of any month. In the month after it fell below 30 it was about flat, so buying Nvidia when it looked oversold did worse than buying it on a random day. Coca-Cola is the one that behaved as Wilder described: its month after an overbought reading was a small loss, against a small gain normally.

Always compare the return after a crossing with the stock's own ordinary month, not with zero. Nvidia's flat month after an oversold reading looks harmless on its own and is a poor result next to its usual gain. The averages rest on 16 to 93 crossings per stock, and crossings close together share most of their month, so a gap of a percentage point or two for one stock could simply be chance.

<div class="ca-take"><p>Test the signal on the stock itself. Look at the return after a crossing next to the return of an ordinary month.</p></div>

### Which signals fired, and how often? {#signals}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which trading signals fired for Nvidia, Coca-Cola and the S&P 500 in 2025: the RSI entering the zones above 70 and below 30, MACD and moving average crossovers, breaks of the Bollinger Bands and 52-week highs and lows?<span class="ca-q__tool">Finance Toolkit · momentum · get_signals</span></p></div>

Next to the RSI, traders watch a handful of other lines: the MACD crossing its signal line, the 50-day average crossing the 200-day one (the golden and death cross), the price breaking out of its Bollinger Bands and new 52-week highs or lows. The signals method marks each of them as 1 or -1 on the day a line is crossed. To get them for 2025:

```python
assets.technicals.get_signals(signals_only=True)
```

The RSI fired far less often than the other signals in 2025:

{% capture code_signals %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["NVDA", "KO", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2025-01-01", end_date="2025-12-31", benchmark_ticker=None)

signals = assets.technicals.get_signals(signals_only=True)

# The days each signal fired: entering a zone, an upward cross or a break, a new high or low
fired = (signals == 1).sum().unstack()
fired.loc["RSI Oversold"] = (signals["RSI Oversold"] == -1).sum()
fired.loc["Lower Bollinger Band"] = (signals["Lower Bollinger Band"] == -1).sum()
fired.loc["New High/Low"] = (signals["New High/Low"] != 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="rsihow-signals" src="/assets/data/article-charts.json" label="Signals in 2025" code=code_signals mcp="Which trading signals fired for Nvidia (NVDA), Coca-Cola (KO) and SPY in 2025? Count the days the RSI entered the zone above 70 or below 30, the MACD and the 50 and 200 day moving averages crossed upwards, the price broke out of the Bollinger Bands and made a new 52-week high or low." %}

The RSI entered the overbought zone seven times for Nvidia and for the S&P 500 and twice for Coca-Cola, and the oversold zone only in March and April, when tariff worries shook markets. The MACD crossed upwards about once a month, and the S&P 500 closed at a new 52-week high on 43 days. The 50-day and 200-day averages crossed only once or twice, which is why a golden cross gets headlines.

Next to each other, the signals show what the RSI alone misses. In the summer of 2025 the RSI kept flagging Nvidia and the S&P 500 as overbought while both were making one new high after another, which is what a strong trend looks like.

<div class="ca-take"><p>Count how often a signal fires before you act on it. One that fires every few days is noise, one that fires once a year is rarely tested.</p></div>

## Overbought Stocks Kept Rising, Only a Little Slower

Anyone who uses the RSI knows that in a strong trend it can stay above 70 for weeks, and research on stock returns points both ways. Over a single month, shares that rose most tend to give a little back, while over three to twelve months the winners tend to keep winning. To see which of the two the RSI picks up, the same summary for ten large US companies from different sectors and the S&P 500 compares the month after each crossing with that stock's ordinary month:

{% capture code_eleven %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["AAPL", "MSFT", "NVDA", "AMZN", "JPM", "JNJ", "KO", "PG", "XOM", "WMT", "SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None)

summary = companies.technicals.get_indicator_summary("get_relative_strength_index", below=30, above=70, forward_periods=[21])

gap_after_70 = summary["Average 21-Period Return After Crossing Above"] - summary["Average 21-Period Return"]
gap_after_30 = summary["Average 21-Period Return After Crossing Below"] - summary["Average 21-Period Return"]

# The average gap with and without Nvidia
average_gap = gap_after_30.mean()
average_gap_without_nvidia = gap_after_30.drop("NVDA").mean()
```
{% endcapture %}
{% include ft-chart.html id="rsihow-eleven" src="/assets/data/article-charts.json" label="The month after a crossing against an ordinary month" code=code_eleven mcp="For AAPL, MSFT, NVDA, AMZN, JPM, JNJ, KO, PG, XOM, WMT and SPY from 2015 to 2025, give the average 21-day return after the 14-day RSI crossed above 70 and after it crossed below 30, and the average 21-day return of any day." %}

The overbought reading did carry a little information. In nine of the eleven the month after the RSI crossed above 70 was weaker than an ordinary month, by almost one percentage point on average. **Yet in eight of the eleven that month was still a gain, so an overbought reading pointed to a slower rise.** For a single stock the gap could simply be chance, but it points the same way in nearly all of them, which fits the short-term giving back that the research describes.

The oversold reading held up less well. The month after the RSI fell below 30 was better than an ordinary month for seven of the eleven, and much worse for Nvidia and Exxon Mobil. Averaged over all eleven, the month after an oversold reading was only 0.1 percentage point better than usual. Leave Nvidia out and the gap rises to 0.7 points, so the result for the whole group rests on a single stock.

Two more things to keep in mind. The crossings come in clusters: Nvidia crossed above 70 six times between May and July 2025, and those months overlap, so they are closer to one episode than to six. And the eleven are large companies that were listed for the whole period, chosen with knowledge of today, which leaves out every share that fell from favour and never came back. An RSI test on a list of today's winners flatters the oversold signal.

## Tips for Using the RSI

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-ruler-horizontal" aria-hidden="true"></i><p class="ca-card-title">Pick the window</p><p><code>window=14</code> is Wilder's choice. A shorter window, such as 2 or 5 days, reaches the extremes far more often.</p></div>
  <div><i class="ca-icon fas fa-calendar-week" aria-hidden="true"></i><p class="ca-card-title">Use weekly closes</p><p><code>period="weekly"</code> calculates the RSI on weekly prices, which filters out the swings of single days.</p></div>
  <div><i class="ca-icon fas fa-arrows-up-down" aria-hidden="true"></i><p class="ca-card-title">Move the lines</p><p>Set <code>above=80</code> and <code>below=20</code> in the summary for a share that is often above 70, so only its real extremes count.</p></div>
  <div><i class="ca-icon fas fa-list-ol" aria-hidden="true"></i><p class="ca-card-title">See every crossing</p><p><code>show_crossings=True</code> gives a row per crossing with its date, the RSI at the time and the return after it.</p></div>
  <div><i class="ca-icon fas fa-shapes" aria-hidden="true"></i><p class="ca-card-title">Try a variant</p><p><code>method="connors"</code> gives the ConnorsRSI, a short-term version, and <code>method="laguerre"</code> a smoother one.</p></div>
  <div><i class="ca-icon fas fa-chart-line" aria-hidden="true"></i><p class="ca-card-title">Summarise any indicator</p><p>The summary works for other indicators too, such as <code>"get_stochastic_oscillator"</code> or <code>"get_williams_percent_r"</code>.</p></div>
</div>

## Not a Python User?

The same calculations are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

For a slower trend signal tested on US shares since 1928, see [what the 200-day moving average did](/articles/200-day-moving-average), and to value a company from its cash flows instead of its price, see [how to build a DCF valuation in Python](/articles/build-a-dcf-valuation-in-python). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily prices adjusted for dividends and splits of Nvidia (NVDA), Coca-Cola (KO), the SPY ETF for the S&P 500, and of Apple, Microsoft, Amazon, JPMorgan Chase, Johnson & Johnson, Procter & Gamble, Exxon Mobil and Walmart, via Financial Modeling Prep, for 2015 to 2025, retrieved on 20 December 2026.

**How the series is built:** the RSI is Wilder's, on 14 trading days: 100 minus 100 divided by one plus the ratio of the average gain to the average loss, both smoothed with Wilder's moving average. The Toolkit calculates it from a year of prices before the start date, so the first days of 2015 have their full history. A crossing above 70 is the day the RSI rises above it, a crossing below 30 the day it falls below it. The return after a crossing runs from that day's close to the close 21 trading days later, and is compared with the same 21-day return averaged over every trading day. The signals use the Toolkit's defaults: 50 and 200 days for the moving averages, 12, 26 and 9 days for the MACD, 20 days and two standard deviations for the Bollinger Bands and 252 trading days for a new high or low.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than dividing the days beyond each line by the number of days, subtracting the ordinary 21-day return from the return after a crossing, and counting for each signal the days it fired in 2025 (entering a zone, an upward cross, a break of a band or a new high or low).

**Limits:** the crossings of one stock overlap in time and are not independent, so the averages carry less information than their count suggests. The ten companies are large and were listed for the whole period, which flatters any rule that buys after a fall. No trading costs are included, and the returns are not adjusted for the market or for risk. Three stocks, eleven companies and eleven years are an illustration of the method, not a test of the RSI.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Relative Strength Index docs](/projects/financetoolkit/docs/technicals/relative-strength-index-rsi)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Narasimhan Jegadeesh (1990), [Evidence of Predictable Behavior of Security Returns](https://doi.org/10.1111/j.1540-6261.1990.tb05110.x){:target="_blank"}, The Journal of Finance 45(3), the reversal of monthly stock returns. Narasimhan Jegadeesh and Sheridan Titman (1993), [Returns to Buying Winners and Selling Losers](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x){:target="_blank"}, The Journal of Finance 48(1), momentum over three to twelve months. William Brock, Josef Lakonishok and Blake LeBaron (1992), [Simple Technical Trading Rules and the Stochastic Properties of Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04681.x){:target="_blank"}, The Journal of Finance 47(5), a test of moving average and breakout rules on the Dow Jones from 1897 to 1986.

{% include ft-charts-script.html %}
