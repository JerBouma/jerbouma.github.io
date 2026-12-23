---
title: "How to Find the Best Month for an Asset: Seasonality"
seo_title: "Seasonality in Python: Find the Best Month for an Asset"
date: 2028-03-28 15:00:00 +0100
last_modified_at: 2028-03-28
permalink: /articles/find-the-best-month-for-an-asset
excerpt: "From 2005 to 2025 gold rose 3.3% in the average January, three times its ordinary month, and it did so in both halves of the period. The S&P 500's best month of the first half, April, lost its lead in the second. Four worked examples in Python of checking an asset's months, weekdays and holidays."
description: "Calculate the seasonality of a stock, ETF or commodity in Python: the average return per month and weekday, how often it rose, and whether the pattern is more than chance."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Risk & Derivatives, Finance How-to]
share: true
standfirst: "Some assets seem to do better in certain months, on certain days or before a holiday. In Python, the average return per month and a test of whether it is more than chance are each one method call. The harder part is knowing when to believe the result."
key_points:
  - "From 2005 to 2025 gold rose 3.3% in the average January against 1.0% in an ordinary month, and its January led in both halves of the period. It still fell in 7 of the 21 Januaries."
  - "The S&P 500 did best in July and November, yet April, its best month from 2005 to 2015, was an ordinary month from 2016 to 2025, and November was only ordinary in the first half."
  - "Of the 36 months of the three assets, five looked strong by the usual test, where luck alone would give about two. The test can't tell you which ones are real."
image: /assets/images/articles/find-the-best-month-for-an-asset/cover.jpg
cover:
  image: /assets/images/articles/find-the-best-month-for-an-asset/cover.jpg
  alt: "A medieval painting of a man on horseback pulling a harrow over a ploughed field while another man sows seed from a sack, with an archer, birds and a white castle with blue towers behind them."
  credit: "October, from the Très Riches Heures du duc de Berry, Limbourg brothers and Barthélemy d'Eyck, about 1412 to 1440, Musée Condé, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Les_Tr%C3%A8s_Riches_Heures_du_duc_de_Berry_octobre_detail.jpg"
  position: "50% 72%"
  creator: "Limbourg brothers"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
From 2005 to 2025 gold rose 3.3% in the average January, more than three times the 1.0% of an ordinary month. Unlike most patterns of this kind, it held up when I split the period in two: January was gold's best month from 2005 to 2015 and again from 2016 to 2025. Even so, gold fell in 7 of the 21 Januaries.

Does an asset really do better in some months, and how do you check? Averaging the returns per calendar month is simple, but one of the twelve months will always be the best, so most of the work is telling a pattern from luck. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, one method call gets you the average return per month or weekday and how often each one was a gain, and another tests the turn of the month or the days before a holiday. Below are four worked examples on the S&P 500, gold and long-dated US Treasury bonds, with prices up to 31 December 2025, retrieved on 20 December 2026. After them comes a section on why a best month found in one decade often isn't the best in the next.

<div class="ca-strip">
  <div><strong>3 assets</strong><span>the S&P 500, gold and long Treasuries</span></div>
  <div><strong>21 years</strong><span>of monthly and daily returns, 2005 to 2025</span></div>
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
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The prices come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, US listings) covers the last five years of each example. The full period from 2005 needs a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance for prices, which is enough for every example in this article. Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The three assets are ETFs that anyone can buy: SPY for the S&P 500, GLD for gold and TLT for US Treasury bonds with more than 20 years to maturity. Their prices are adjusted for dividends, so a month's return includes what the fund paid out.

## Getting the Seasonality

The steps are the same for any stock, ETF, index or commodity:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_seasonality` and `get_calendar_effects` from `toolkit.technicals`.
{: .ca-steps}

GLD started trading at the end of 2004, so every example starts in January 2005. To create a Toolkit for the three ETFs from 2005 to the end of 2025:

```python
from financetoolkit import Toolkit

assets = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)
```

To get the return per calendar month:

```python
seasonality = assets.technicals.get_seasonality()
seasonality.xs("GLD", level=1, axis="columns")
```

Which returns, for gold:

| Month | Average Return | Median Return | Hit Rate | t-Statistic | Observations |
|:--|--:|--:|--:|--:|--:|
| January | 0.0325 | 0.0342 | 0.6667 | 2.9926 | 21 |
| February | 0.0097 | 0.0145 | 0.5714 | 0.9617 | 21 |
| March | 0.0055 | -0.0044 | 0.3810 | 0.6440 | 21 |
| April | 0.0183 | 0.0124 | 0.6190 | 1.8353 | 21 |
| May | -0.0041 | -0.0120 | 0.3810 | -0.4522 | 21 |
| June | -0.0018 | -0.0152 | 0.4286 | -0.1620 | 21 |
| July | 0.0125 | 0.0198 | 0.6190 | 1.3112 | 21 |
| August | 0.0158 | 0.0111 | 0.6190 | 1.5783 | 21 |
| September | 0.0020 | -0.0180 | 0.4286 | 0.1539 | 21 |
| October | 0.0077 | 0.0148 | 0.5714 | 0.7051 | 21 |
| November | 0.0111 | 0.0034 | 0.5238 | 0.8642 | 21 |
| December | 0.0099 | 0.0211 | 0.6190 | 0.9844 | 21 |

Each row is a calendar month, built from 21 returns, one per year, and an average of 0.0325 is a return of 3.25%. The median is the middle one of those 21 returns and the hit rate is the share of years in which the month was a gain. The t-statistic compares the average's distance from zero with how much the month's returns varied: the further that ratio is from zero, the less likely the average is down to chance. The examples below put the t-statistic into words. With `frequency="weekday"` the same table comes per day of the week.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#months"><i class="fas fa-calendar-days" aria-hidden="true"></i>The best month</a>
  <a href="#often"><i class="fas fa-percent" aria-hidden="true"></i>How often it worked</a>
  <a href="#weekdays"><i class="fas fa-calendar-week" aria-hidden="true"></i>Day of the week</a>
  <a href="#turn"><i class="fas fa-rotate" aria-hidden="true"></i>Month ends and holidays</a>
</div>

### Which month was best? {#months}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the average and the median return of SPY, GLD and TLT in each calendar month from 2005 to 2025, and what was the average of all months?<span class="ca-q__tool">Finance Toolkit · momentum · get_seasonality</span></p></div>

A month is only good if it beats the asset's ordinary month, so the comparison is with the average of all 252 months. The median sits next to the average because one extreme year can lift a month's average on its own. To get both per month:

```python
seasonality = assets.technicals.get_seasonality()
seasonality[["Average Return", "Median Return"]]
```

Each asset had a month that stood out, gold most clearly:

{% capture code_months %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)

seasonality = assets.technicals.get_seasonality()

average_return = seasonality["Average Return"]
median_return = seasonality["Median Return"]

# The ordinary month: the average of every monthly return
monthly_returns = assets.get_historical_data(period="monthly")["Return"]
ordinary_month = monthly_returns.loc["2005":"2025"].mean()
```
{% endcapture %}
{% include ft-chart.html id="bestm-months" src="/assets/data/article-charts.json" label="Return per calendar month" code=code_months mcp="What was the average and the median return of SPY, GLD and TLT in each calendar month from 2005 to 2025, and what was the average return of all months?" %}

Gold's January stands out in both measures: an average of 3.3% and a median of 3.4%, against 1.0% in an ordinary month.

The S&P 500 did best in July and November, at 2.6% and 2.4% against 0.9% normally. Long Treasuries earned only 0.3% in an ordinary month and lost 1.6% in the average October.

The median changes the picture for some months. The S&P 500's September was a small loss on average and a gain of 0.8% at the median, because a few bad Septembers, such as 2008, when Lehman Brothers collapsed, pull the average down. A month whose average and median point in different directions rests on a handful of years.

<div class="ca-take"><p>Compare each month with the asset's ordinary month, and check the median before you trust the average.</p></div>

### How often did the month work? {#often}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>In how many of the years from 2005 to 2025 did SPY, GLD and TLT rise in each calendar month, and what was GLD's return in every January?<span class="ca-q__tool">Finance Toolkit · momentum · get_seasonality</span></p></div>

The hit rate adds how often the month ended with a gain, as a share of all years. Half of the years is what a coin toss gives, and since all three assets rose over the period, most months are above half. To get the hit rate:

```python
seasonality["Hit Rate"]
```

The S&P 500's July was the most reliable month of the three assets:

{% capture code_often %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)

seasonality = assets.technicals.get_seasonality()

hit_rate = seasonality["Hit Rate"]

# Gold's return in every January
monthly_returns = assets.get_historical_data(period="monthly")["Return"]
gold_january = monthly_returns.loc[monthly_returns.index.month == 1, "GLD"].loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="bestm-often" src="/assets/data/article-charts.json" label="How often a month was a gain" code=code_often mcp="In how many of the years from 2005 to 2025 did SPY, GLD and TLT have a positive return in each calendar month, and what was the return of GLD in every January from 2005 to 2025?" %}

The S&P 500 rose in 17 of the 21 Julys, and gold in 14 of the 21 Januaries. Long Treasuries fell in 15 of the 21 Octobers, more often than any other month of the three assets.

Year by year, gold's average of 3.3% hides very different Januaries. The best ones, 2008 and 2012, each added more than 10%, while it fell in seven, three of them since 2021. Anyone who bought gold at the end of every December to hold it through January would have lost money in one year out of three.

<div class="ca-take"><p>Read the hit rate and the single years next to the average. A strong month can still lose money one year in three.</p></div>

### Does the day of the week matter? {#weekdays}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the average daily return of SPY, GLD and TLT on each day of the week from 2005 to 2025, and can the test reject that all five weekdays have the same average?<span class="ca-q__tool">Finance Toolkit · momentum · get_calendar_effects</span></p></div>

The same question can be asked of the five trading days. Daily returns are noisier than monthly ones, and calm and turbulent days come in clusters, so the calendar effects method allows for that when it tests them. It also tests the five days together: could all of them share one average? To get the day-of-week effect:

```python
assets.technicals.get_calendar_effects(effect="day_of_week")
```

Gold's Friday was far ahead of its other days:

{% capture code_weekdays %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)

day_of_week = assets.technicals.get_calendar_effects(effect="day_of_week")

average_per_weekday = day_of_week["Average Return"]

# The test of whether all five weekdays share one average
equal_means = day_of_week.loc["Equal Means", "p-Value"]
```
{% endcapture %}
{% include ft-chart.html id="bestm-weekdays" src="/assets/data/article-charts.json" label="Average return per day of the week" code=code_weekdays mcp="What was the average daily return of SPY, GLD and TLT on each day of the week from 2005 to 2025, and what is the p-value of the test that all five weekdays have the same average return?" %}

Gold gained 0.11% on the average Friday and between 0.01% and 0.06% on the other days. Taken alone, Friday looks too strong to be chance. However, the joint test finds that for all three assets the differences between the five days could simply be chance, gold included. When you pick the best of five days after seeing the data, one of them is bound to look special.

For the S&P 500, Monday was an ordinary day. A weak Monday was one of the best-known patterns in US shares until the 1980s, and [since 1990 it has gone](/articles/monday-effect).

<div class="ca-take"><p>Test the days together. The best of five days looks strong on its own almost by definition.</p></div>

### What about month ends and holidays? {#turn}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>From 2005 to 2025, did SPY, GLD and TLT earn more on the last trading day of a month and the first three of the next, or on the trading day before a market holiday, than on other days, and is the difference more than chance?<span class="ca-q__tool">Finance Toolkit · momentum · get_calendar_effects</span></p></div>

Two shorter windows have their own history. The turn of the month, the last trading day of one month and the first three of the next, once carried most of the US market's gain. The day before a holiday also did far more than its share: [Robert Ariel](https://doi.org/10.1111/j.1540-6261.1990.tb03731.x){:target="_blank"} found that over a third of the market's return from 1963 to 1982 came on the eight trading days a year before a holiday. The same method compares those days with all others. To get both:

```python
assets.technicals.get_calendar_effects(effect="turn_of_month")
assets.technicals.get_calendar_effects(effect="pre_holiday")
```

The turn of the month was ordinary for all three, while the day before a holiday was strong for the S&P 500 and gold:

{% capture code_turn %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

assets = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)

turn_of_month = assets.technicals.get_calendar_effects(effect="turn_of_month")
pre_holiday = assets.technicals.get_calendar_effects(effect="pre_holiday")

turn_of_month_return = turn_of_month.loc[["Turn of Month", "Other Days"], "Average Return"]
pre_holiday_return = pre_holiday.loc[["Pre-Holiday", "Other Days"], "Average Return"]

# Whether the difference is more than chance
turn_of_month_p_value = turn_of_month.loc["Difference", "p-Value"]
pre_holiday_p_value = pre_holiday.loc["Difference", "p-Value"]
```
{% endcapture %}
{% include ft-chart.html id="bestm-turn" src="/assets/data/article-charts.json" label="The turn of the month and the day before a holiday" code=code_turn mcp="From 2005 to 2025, what was the average daily return of SPY, GLD and TLT on the four days around the turn of the month and on the trading day before a market holiday, compared with all other days, and what are the p-values of the differences?" %}

For the S&P 500 the four days around the turn of the month earned the same as any other day, which fits how [that effect faded](/articles/turn-of-the-month-effect) after it was published in the late 1980s. The day before a holiday earned 0.13% against 0.04% on other days, a gap that could simply be chance over 193 holidays. Gold's gap before a holiday was larger, 0.18% against 0.04%, and passes the usual test. Long Treasuries did slightly worse on both kinds of day.

The amounts are small. Over the nine or so holidays in a year, gold's lead adds up to a little over one percentage point, before any trading costs.

<div class="ca-take"><p>Compare the marked days with all other days, and go by the test of their difference.</p></div>

## A Best Month Often Changes from One Decade to the Next

Research on calendar patterns agrees on two things. Most are small next to how much an asset moves in a month, and many fade or vanish once they are published, as McLean and Pontiff found for nearly a hundred return patterns. A pattern you find in your own data has the same weakness, and a simple check is to split the period in two and see whether the best month stays the best:

{% capture code_halves %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

first_half = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2015-12-31", benchmark_ticker=None)
second_half = Toolkit(["SPY", "GLD", "TLT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", benchmark_ticker=None)

first_half_return = first_half.technicals.get_seasonality()["Average Return"]
second_half_return = second_half.technicals.get_seasonality()["Average Return"]

best_month_first_half = first_half_return.idxmax()
best_month_second_half = second_half_return.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="bestm-halves" src="/assets/data/article-charts.json" label="The same months in two periods" code=code_halves mcp="What was the average return of SPY, GLD and TLT in each calendar month from 2005 to 2015, and from 2016 to 2025?" %}

Gold's January passed, with 3.7% in the first half and 2.8% in the second, the best month in both. **For the S&P 500 and long Treasuries, the best month of the first half was close to an ordinary month in the second.** The S&P 500's best month from 2005 to 2015 was April, at 2.4%, and from 2016 to 2025 April earned 1.2%, about an ordinary month. November went the other way, from 0.7% to 4.3%.

Long Treasuries' October was a loss in both halves. The Octobers of 2022 to 2024, when US bond yields rose sharply as inflation stayed high, account for much of the loss in the second half. Leave those three years out and the average October is still a loss of 0.9%, so the pattern doesn't rest on them alone, yet nothing in the data says why October should be bad for bonds.

Next to that, three assets with twelve months each give 36 averages, and five of them pass the usual test of being more than chance: gold's January, the S&P 500's July and November, and long Treasuries' October and November. With 36 tries about two would pass by luck alone, so some of the five may be real, and the test can't say which. Twenty-one returns per month are also few: a single October like that of 2008, when the S&P 500 lost 16.5% in the financial crisis, moves the month's average by almost a percentage point.

Seasons do exist where there is a reason for them and decades of data behind them. Grain and gas prices [follow the harvest and the heating season](/articles/commodity-seasonality), and the winter half of the year has led US shares [since 1950](/articles/sell-in-may). A best month found in two decades of one ETF is a lead to check, and splitting the period is the cheapest way to check it.

## Tips for Using Seasonality

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar-week" aria-hidden="true"></i><p class="ca-card-title">Switch to weekdays</p><p><code>frequency="weekday"</code> gives the same table per day of the week, with the hit rate and the number of days.</p></div>
  <div><i class="ca-icon fas fa-arrows-left-right" aria-hidden="true"></i><p class="ca-card-title">Widen the turn of the month</p><p><code>days_before=</code> and <code>days_after=</code> set how many days around the month end count, one and three by default.</p></div>
  <div><i class="ca-icon fas fa-scissors" aria-hidden="true"></i><p class="ca-card-title">Split the period</p><p>Run the same call with two sets of <code>start_date</code> and <code>end_date</code> and keep only the months that lead in both.</p></div>
  <div><i class="ca-icon fas fa-scale-balanced" aria-hidden="true"></i><p class="ca-card-title">Keep the benchmark</p><p>Leave out <code>benchmark_ticker=None</code> and the S&amp;P 500 comes along as the Benchmark, to compare your asset's months with.</p></div>
  <div><i class="ca-icon fas fa-tag" aria-hidden="true"></i><p class="ca-card-title">Prices without dividends</p><p><code>close_column="Close"</code> uses the price alone, without the dividends that the adjusted close includes.</p></div>
  <div><i class="ca-icon fas fa-clock" aria-hidden="true"></i><p class="ca-card-title">Use a long history</p><p>An index such as <code>^GSPC</code> goes back decades further than its ETF, which gives each month far more years.</p></div>
</div>

## Not a Python User?

The same calculations are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

For a test since 1928 of the best-known calendar pattern in stocks, see [whether January really is special](/articles/january-effect), and for a signal based on recent prices instead of the calendar, see [how to find overbought and oversold stocks with the RSI](/articles/find-overbought-and-oversold-stocks-with-rsi). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily and monthly prices adjusted for dividends of the SPY ETF for the S&P 500, the GLD ETF for gold and the TLT ETF for US Treasury bonds with more than 20 years to maturity, via Financial Modeling Prep, from January 2005 to December 2025, retrieved on 20 December 2026.

**How the series is built:** a monthly return runs from the last close of one month to the last close of the next, which gives 21 returns per calendar month. The hit rate is the share of those returns above zero. The day-of-week, turn-of-the-month and pre-holiday effects are regressions of the daily returns on calendar dummies with Newey-West standard errors, which allow for the clustering of volatility and for autocorrelation. The turn of the month is the last trading day of a month and the first three of the next. A pre-holiday day is the last trading day before a weekday on which the market was closed, read from the fund's own trading days.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than averaging all monthly returns for the ordinary month, counting the losing Januaries of gold and the months that pass the usual test (a t-statistic above 2 in absolute terms), and repeating the monthly averages for 2005 to 2015 and 2016 to 2025.

**Limits:** 21 returns per month is a short history, and the three assets were picked as examples of stocks, gold and bonds, not for their patterns. The 36 monthly averages are tested one by one, without a correction for the number of tests. No trading costs or taxes are included, and the returns are not adjusted for risk. Three ETFs and 21 years only illustrate the method and do not test whether calendar patterns exist.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([technical indicators docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Michael Rozeff and William Kinney (1976), [Capital Market Seasonality: The Case of Stock Returns](https://doi.org/10.1016/0304-405X(76)90028-3){:target="_blank"}, Journal of Financial Economics 3(4), the January effect in US shares. Sven Bouman and Ben Jacobsen (2002), [The Halloween Indicator, "Sell in May and Go Away": Another Puzzle](https://doi.org/10.1257/000282802762024683){:target="_blank"}, American Economic Review 92(5), the winter half of the year in 37 stock markets. Steven Heston and Ronnie Sadka (2008), [Seasonality in the Cross-Section of Stock Returns](https://doi.org/10.1016/j.jfineco.2007.02.003){:target="_blank"}, Journal of Financial Economics 87(2), shares that repeat their return in the same month a year later. R. David McLean and Jeffrey Pontiff (2016), [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"}, The Journal of Finance 71(1), how return patterns shrink after publication.

{% include ft-charts-script.html %}
