---
title: "Straddles Around Earnings: Did Options Price the Move?"
seo_title: "Earnings Straddles Tested: Implied Move and Actual Move, 2011 to 2025"
date: 2037-06-09 15:00:00 +0200
last_modified_at: 2037-06-09
permalink: /articles/earnings-straddles
excerpt: "From 2011 to 2025 the options of five large US companies priced an average move of 4.6% around an earnings report, and the shares moved 4.6%. A straddle held over the report still lost about 3% on average."
description: "Earnings straddles tested on Apple, Amazon, Alphabet, IBM and Goldman Sachs, 2011 to 2025: the move options priced, the move that came, and the straddle return."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Before a company reports, its options get dearer, because the market expects the shares to jump. I tested whether that price was right for five of the largest US companies."
key_points:
  - "From 2011 to 2025 the options of Apple, Amazon, Alphabet, IBM and Goldman Sachs priced an average move of 4.6% over the two days around a report, and the shares moved 4.6%."
  - "A straddle bought the evening before a report and sold the evening after lost 3.2% on average, against 0.3% for the same trade on two ordinary days, and seven in ten lost money."
  - "The loss could be chance from 2011 to 2018 and was larger from 2019 to 2025, but without its ten best trades it doubles: a few large surprises decide the average."
cover:
  image: /assets/images/articles/earnings-straddles/cover.jpg
  alt: "A black and white photograph of traders crowded together on the floor of the Chicago Board of Trade in 1949, one older man in a light suit and patterned tie talking while the men around him hold up their hands."
  credit: "Chicago Board of Trade, Stanley Kubrick for Look magazine, 1949, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Chicago_Board_of_Trade_cph.3d02372.jpg"
  position: "50% 35%"
  creator: "Stanley Kubrick"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2011 to 2025 the options of Apple, Amazon, Alphabet, IBM and Goldman Sachs priced an average move of 4.6% over the two days around an earnings report. The shares then moved 4.6%, up or down.

Did options price the move right? For these five companies they did, on average. Buying a straddle still cost money: bought the evening before a report and sold the evening after, it lost about 3% of its price on average, against 0.3% for the same trade on two ordinary days. That matters to anyone who sizes positions around report dates or reads an implied move as the market's forecast. The textbook view is that options are priced fairly on average, with a small premium paid to the seller for carrying the risk. A 2018 study found the opposite around earnings, with gains for buyers. This test covers five very large companies with some of the most traded options in the world, priced from the Cboe's volatility index of each share. It doesn't cover smaller companies, where that study found its gains, or traded option quotes. The data runs from 2011 to December 2025.

## Options Get Dearer Before a Report and Cheaper After It

A straddle is a call and a put with the same strike, usually the current share price. It pays when the share moves far in either direction, so its price is the size of move the market expects. Before a report that price rises, because the next few weeks now hold a known day of news. Andrew Dubinsky, Michael Johannes and their coauthors measured that expected jump in option prices and found it large, and different from one report to the next.[^djks] The Cboe publishes a volatility index for each of these five shares, built from its options in the way the VIX is built for the S&P 500. On average it climbed into a report and fell back the day after:

{% capture code_vol %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"
SHARES = {"AAPL": "^VXAPL", "AMZN": "^VXAZN", "GOOGL": "^VXGOG", "IBM": "^VXIBM", "GS": "^VXGS"}

toolkit = Toolkit(list(SHARES), api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None)
releases = toolkit.get_earnings_calendar()

# the Cboe volatility index of each share
indices = Toolkit(list(SHARES.values()), api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
volatility = indices.get_historical_data()["Close"] / 100
volatility.index = pd.to_datetime(volatility.index.astype(str))

# the index from 15 trading days before to 10 after each release date (day 0)
paths = {}
for ticker, index in SHARES.items():
    series = volatility[index].dropna()
    days = [series.index.searchsorted(pd.Timestamp(str(date))) for date in releases.loc[ticker].index]
    days = [day for day in days if 30 <= day < len(series) - 11]
    paths[ticker] = np.mean([series.iloc[day - 15 : day + 11].to_numpy() for day in days], axis=0)

around = pd.DataFrame(paths, index=range(-15, 11))
around["Average"] = around.mean(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="esd-vol" src="/assets/data/article-charts.json" label="Implied volatility of Apple, Amazon, Alphabet, IBM and Goldman Sachs from 15 trading days before to 10 after their earnings releases, 2011 to 2025" code=code_vol mcp="Using the earnings calendar of AAPL, AMZN, GOOGL, IBM and GS and the daily closes of their Cboe volatility indices ^VXAPL, ^VXAZN, ^VXGOG, ^VXIBM and ^VXGS from Yahoo Finance, what was the average level of each index from 15 trading days before to 10 trading days after each earnings release date from 2011 to 2025?" %}

**The day after a report the volatility the options priced was about a fifth lower than the day before.**

On average the five indices stood at 33.9% the evening before a report and at 26.8% the evening after. The rise before the report is small in the weeks shown, because a 30-day index already holds the report from about three weeks before it. A month earlier, when the next 30 days held no report, the indices averaged 28.8%. The drop after the report is the market crossing off the day of news it had priced. How large a move did that day of news stand for?

## The Priced Move Matched the Actual Move

The price of a straddle can be turned into the move it expects. Here I take the variance the options priced for the 30 days before a report, take away the variance of a month without one, and turn what is left into the expected size of a move over the two days around the report. Only prices from before the report go into it. Company by company, the priced move and the actual move were close:

{% capture code_move %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"
SHARES = {"AAPL": "^VXAPL", "AMZN": "^VXAZN", "GOOGL": "^VXGOG", "IBM": "^VXIBM", "GS": "^VXGS"}

toolkit = Toolkit(list(SHARES), api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None)
releases = toolkit.get_earnings_calendar()
prices = toolkit.get_historical_data()["Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

indices = Toolkit(list(SHARES.values()), api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
volatility = indices.get_historical_data()["Close"] / 100
volatility.index = pd.to_datetime(volatility.index.astype(str))

rows = []
for ticker, index in SHARES.items():
    data = pd.DataFrame({"price": prices[ticker], "vol": volatility[index]}).dropna()
    for date in releases.loc[ticker].index:
        day = data.index.searchsorted(pd.Timestamp(str(date)))
        if not 30 <= day < len(data) - 11:
            continue
        # the variance priced for the release: the 30-day variance on the day before minus that of
        # about 35 calendar days earlier (no release in the 30 days ahead), plus two ordinary days
        before = data["vol"].iloc[day - 1]
        base = data["vol"].iloc[data.index.searchsorted(data.index[day - 1] - pd.Timedelta(days=35))]
        jump = max(before**2 - base**2, 0) * 30 / 365
        priced = np.sqrt(2 / np.pi) * np.sqrt(jump + base**2 * 2 / 252)
        actual = abs(data["price"].iloc[day + 1] / data["price"].iloc[day - 1] - 1)
        rows.append({"Ticker": ticker, "Priced move": priced, "Actual move": actual})

moves = pd.DataFrame(rows).groupby("Ticker").mean()
```
{% endcapture %}
{% include ft-chart.html id="esd-move" src="/assets/data/article-charts.json" label="Average move priced by options and actual move from the close before to the close after an earnings release, Apple, Amazon, Alphabet, IBM and Goldman Sachs, 2011 to 2025" code=code_move mcp="For AAPL, AMZN, GOOGL, IBM and GS, using their earnings calendars, daily closing prices and the Cboe volatility indices ^VXAPL, ^VXAZN, ^VXGOG, ^VXIBM and ^VXGS from 2011 to 2025, what was the average absolute share price change from the close before each earnings release date to the close after it, and what was the index on the day before each release and about 35 calendar days earlier?" %}

**Across all five companies the options priced an average move of 4.6%, and the shares moved 4.6%.**

Apple and Goldman Sachs moved a little less than their options priced, Alphabet and IBM a little more, and none of the gaps is large next to how much single reports vary. The actual move was larger than the priced one in less than half of the reports, but that alone says nothing: even with a fair price most moves fall short of the average, because a few large ones pull the average up. For these shares the implied move was a fair estimate of the size of the move to come, though not of its direction. A report moves a share far more than two ordinary days do, as [the test of earnings season](/articles/earnings-season-stock-returns) found across the S&P 500, and the options had that priced in.

## Buying the Straddle Still Lost About 3%

What a buyer would have earned is the more direct test. I bought a 30-day straddle at the share price at the close before each report and sold it at the close after, with both prices from Black-Scholes at that day's volatility index. On ordinary days the same trade loses a little, because an option loses some of its value every day it is held. Around reports it lost more:

{% capture code_trade %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

API_KEY = "FINANCIAL_MODELING_PREP_KEY"
SHARES = {"AAPL": "^VXAPL", "AMZN": "^VXAZN", "GOOGL": "^VXGOG", "IBM": "^VXIBM", "GS": "^VXGS"}

toolkit = Toolkit(list(SHARES), api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None)
releases = toolkit.get_earnings_calendar()
prices = toolkit.get_historical_data()["Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

indices = Toolkit([*SHARES.values(), "^IRX"], api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
closes = indices.get_historical_data()["Close"]
closes.index = pd.to_datetime(closes.index.astype(str))


def straddle(price, strike, rate, volatility, years):
    call = black_scholes_model.get_black_scholes(price, strike, rate, volatility, years)
    put = black_scholes_model.get_black_scholes(price, strike, rate, volatility, years, put_option=True)
    return call + put


reports, ordinary = [], []
for ticker, index in SHARES.items():
    volatility = closes[index] / 100
    same = volatility.diff() == 0
    volatility = volatility.mask(same & (same.groupby((~same).cumsum()).transform("sum") >= 4))  # stale quotes
    data = pd.DataFrame({"price": prices[ticker], "vol": volatility, "rate": np.log(1 + closes["^IRX"] / 100)}).dropna()
    days = data.index

    def trade(start, end):
        # a 30-day at-the-money straddle bought at the close of day start and sold at the close of day end
        p0, p1 = data["price"].iloc[start], data["price"].iloc[end]
        passed = (days[end] - days[start]).days
        bought = straddle(p0, p0, data["rate"].iloc[start], data["vol"].iloc[start], 30 / 365)
        sold = straddle(p1, p0, data["rate"].iloc[end], data["vol"].iloc[end], (30 - passed) / 365)
        return sold / bought - 1

    release_days = sorted({days.searchsorted(pd.Timestamp(str(d))) for d in releases.loc[ticker].index})
    release_days = [d for d in release_days if 30 <= d < len(days) - 11]
    near = {d + k for d in release_days for k in range(-6, 7)}
    reports += [trade(d - 1, d + 1) for d in release_days]
    ordinary += [trade(d - 1, d + 1) for d in range(31, len(days) - 1, 2) if d not in near]

reports, ordinary = pd.Series(reports), pd.Series(ordinary)
bands = np.arange(-0.5, 1.0001, 0.05)
around_reports = pd.cut(reports.clip(upper=1.01), [*bands, np.inf]).value_counts(normalize=True, sort=False)
ordinary_days = pd.cut(ordinary.clip(upper=1.01), [*bands, np.inf]).value_counts(normalize=True, sort=False)
```
{% endcapture %}
{% include ft-chart.html id="esd-trade" src="/assets/data/article-charts.json" label="Distribution of the return of a 30-day at-the-money straddle held from the close before to the close after an earnings release, and over two ordinary days, Apple, Amazon, Alphabet, IBM and Goldman Sachs, 2011 to 2025" code=code_trade mcp="Backtest an at-the-money 30-day straddle on AAPL, AMZN, GOOGL, IBM and GS, bought at the close before each earnings release date and sold at the close after it, priced with Black-Scholes at the Cboe volatility indices ^VXAPL, ^VXAZN, ^VXGOG, ^VXIBM and ^VXGS and the 13-week Treasury bill rate, 2011 to 2025. What was the average and median return, what share of the trades lost money, and how does that compare with the same trade on ordinary two-day windows away from releases?" %}

**The straddle lost 3.2% of its price on average over a report, against 0.3% over two ordinary days.**

Seven in ten of the straddles lost money, and the typical one lost about 12%. The few that won could win big: the best, Alphabet in July 2015, when the shares rose by a fifth on its results, almost quadrupled. With the priced move and the actual move so close, the loss comes from the weeks after the report. Once the report was out, the options priced less movement for the month ahead than they had a month before it, 26.8% against 28.8%. The buyer paid for the report and for some of the ordinary unrest before it, and both went away when the news came. That is my reading: the data shows that volatility settled lower, not why. A report may simply answer questions that would otherwise have kept the shares moving.

Chao Gao, Yuhang Xing and Xiaoyan Zhang found the reverse in a large sample of single shares: at-the-money straddles bought three days before a report and held until it "yield a highly significant 3.34% return", which they read as investors who "underestimate the magnitude of uncertainty".[^gxz] Their gains were larger for smaller and more volatile companies with less trading, which are not the companies tested here.

## A Few Large Surprises Decide the Average

Over the whole period the loss is close to the line where it could still be chance. Split in two, the years from 2011 to 2018 lost about 2%, which could be chance, and the years from 2019 to 2025 lost about 4%, too much to be chance. Gao, Xing and Zhang's paper came out in 2018, so in these shares their result didn't show up in either period. Their own window, three days before the price reaction up to its close, lost a little more than mine:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

API_KEY = "FINANCIAL_MODELING_PREP_KEY"
SHARES = {"AAPL": "^VXAPL", "AMZN": "^VXAZN", "GOOGL": "^VXGOG", "IBM": "^VXIBM", "GS": "^VXGS"}
BEFORE_OPEN = {"GS"}  # Goldman Sachs reports before the open, the other four after the close

toolkit = Toolkit(list(SHARES), api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None)
releases = toolkit.get_earnings_calendar()
prices = toolkit.get_historical_data()["Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

indices = Toolkit([*SHARES.values(), "^IRX"], api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
closes = indices.get_historical_data()["Close"]
closes.index = pd.to_datetime(closes.index.astype(str))


def straddle(price, strike, rate, volatility, years):
    call = black_scholes_model.get_black_scholes(price, strike, rate, volatility, years)
    put = black_scholes_model.get_black_scholes(price, strike, rate, volatility, years, put_option=True)
    return call + put


rows, ordinary = [], []
for ticker, index in SHARES.items():
    volatility = closes[index] / 100
    same = volatility.diff() == 0
    volatility = volatility.mask(same & (same.groupby((~same).cumsum()).transform("sum") >= 4))  # stale quotes
    data = pd.DataFrame({"price": prices[ticker], "vol": volatility, "rate": np.log(1 + closes["^IRX"] / 100)}).dropna()
    days = data.index

    def trade(start, end):
        p0, p1 = data["price"].iloc[start], data["price"].iloc[end]
        passed = (days[end] - days[start]).days
        bought = straddle(p0, p0, data["rate"].iloc[start], data["vol"].iloc[start], 30 / 365)
        sold = straddle(p1, p0, data["rate"].iloc[end], data["vol"].iloc[end], (30 - passed) / 365)
        return sold / bought - 1

    release_days = sorted({days.searchsorted(pd.Timestamp(str(d))) for d in releases.loc[ticker].index})
    release_days = [d for d in release_days if 30 <= d < len(days) - 11]
    near = {d + k for d in release_days for k in range(-6, 7)}
    for d in release_days:
        reaction = d if ticker in BEFORE_OPEN else d + 1
        rows.append({
            "Year": days[d].year,
            "Day before to day after": trade(d - 1, d + 1),
            "Three days before to the reaction day": trade(reaction - 3, reaction),
            "Reaction day only": trade(reaction - 1, reaction),
        })
    ordinary += [trade(d - 1, d + 1) for d in range(31, len(days) - 1, 2) if d not in near]

reports = pd.DataFrame(rows)
checks = pd.Series({
    "All, 2011 to 2025": reports["Day before to day after"].mean(),
    "2011 to 2018": reports.loc[reports["Year"] <= 2018, "Day before to day after"].mean(),
    "2019 to 2025": reports.loc[reports["Year"] >= 2019, "Day before to day after"].mean(),
    "Three days to the reaction": reports["Three days before to the reaction day"].mean(),
    "Reaction day": reports["Reaction day only"].mean(),
    "Without the 10 best": reports["Day before to day after"].sort_values().iloc[:-10].mean(),
    "Ordinary days": np.mean(ordinary),
})
```
{% endcapture %}
{% include ft-chart.html id="esd-checks" src="/assets/data/article-charts.json" label="Average return of a 30-day at-the-money straddle around earnings releases of Apple, Amazon, Alphabet, IBM and Goldman Sachs, by period, holding window and without the ten best trades, 2011 to 2025" code=code_checks mcp="Backtest an at-the-money 30-day straddle on AAPL, AMZN, GOOGL, IBM and GS around each earnings release from 2011 to 2025, priced with Black-Scholes at the Cboe volatility indices ^VXAPL, ^VXAZN, ^VXGOG, ^VXIBM and ^VXGS. What was the average return from the close before to the close after the release date for 2011 to 2018 and 2019 to 2025, from three trading days before the reaction day to its close, over the reaction day alone, and without the ten best trades?" %}

**Without its ten best trades the straddle's average loss doubles to 7%.**

That is the first trap of the test. Out of almost 300 reports, ten decide whether the buyer lost 3% or 7%, so the average leans on a handful of surprises that a different 15 years could easily have held more or fewer of. The other side of the trade shows the same thing: a seller of all these straddles made about 3% of their price over two days, and gave a large part of it back on those ten reports.

The second trap is the price itself. These straddles are priced at the Cboe index, a measure built from many strikes, not at the quotes a trader would have paid. The index sits somewhat above the volatility of the at-the-money options, but the same index prices the purchase and the sale, which is why the ordinary days lose only 0.3%. Trading costs are left out. For a seller, the gain of about 3% is gone at a cost of about 3% of the straddle's price to get in and out.

## What This Means for Pricing Earnings Risk

For five of the largest US companies, the options market priced the size of the earnings move about right from 2011 to 2025: 4.6% priced, 4.6% delivered. That makes the implied move a usable estimate of how far a holding may jump on its report, for sizing a position or setting a risk limit around the date, as long as it is read as a size and not a direction. Holding a straddle over the report lost about 3% on average and seven times in ten, so in these shares the options did not underprice the uncertainty of a report, as the broader evidence of 2018 suggested. The price of a straddle also covers the weeks before the report, and that part fades with the news. The result rests on a few large surprises, on five companies, and on prices from a volatility index instead of traded quotes. What would change the reading is a run of reports that move these shares clearly more than their options priced, or the same test on smaller companies, where Gao, Xing and Zhang found their gains.

[^djks]: [Andrew Dubinsky, Michael Johannes, Andreas Kaeck and Norman J. Seeger, Option Pricing of Earnings Announcement Risks, Review of Financial Studies, 2019](https://doi.org/10.1093/rfs/hhy060){:target="_blank"}
[^gxz]: [Chao Gao, Yuhang Xing and Xiaoyan Zhang, Anticipating Uncertainty: Straddles around Earnings Announcements, Journal of Financial and Quantitative Analysis, 2018](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/anticipating-uncertainty-straddles-around-earnings-announcements/7B34877AD5E06304BA3C55FBA3219FDD){:target="_blank"}

### Data and method

**Source:** the earnings release dates and daily share prices of Apple, Amazon, Alphabet (class A), IBM and Goldman Sachs from June 2010 to December 2025, via FinancialModelingPrep, and the Cboe volatility indices of the five shares (VXAPL, VXAZN, VXGOG, VXIBM and VXGS, from January 2011) and the 13-week Treasury bill rate, via Yahoo Finance.

**How the series is built:** 295 releases from April 2011 to October 2025, 59 per company; the first months of 2011 drop out because the priced move needs the index of about 35 days before. Day 0 is the first trading day on or after the release date. Apple, Amazon, Alphabet and IBM report after the close and Goldman Sachs before the open, so the window from the close before day 0 to the close after it holds the price reaction for all five. Ordinary windows are the same two-day trade on every other trading day more than six trading days from a release, 7,399 in all.

**What I did to it:** the priced move is the expected size of a normal two-day move with the variance the options held for the release: the 30-day variance on the day before, minus the 30-day variance of about 35 calendar days earlier, plus two ordinary days. The straddle is a call and a put at the closing share price with 30 days to run, priced with Black-Scholes at the share's index and the bill rate, without dividends, and sold with the same strike and the days left. I masked a stretch of unchanged closes in the IBM index from late January to late February 2018, which falls outside the release windows. Averages are compared with a t-value, and I call an average too large to be chance from a t-value of about 2; the values are in the charts' notes.

**Limits:** five companies with some of the most traded options in the world, so the result says nothing about smaller companies. Prices come from a volatility index and a model, not from traded quotes, and include no trading costs. The index measures 30-day volatility, so it can't separate the report from the days next to it as precisely as options that expire just after the report.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the release dates, the share prices and the volatility indices and prices the options with its [Black-Scholes model](/projects/financetoolkit/docs/options). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Peter Carr and Liuren Wu, [Variance Risk Premiums](https://doi.org/10.1093/rfs/hhn038){:target="_blank"} (Review of Financial Studies, 2009), on why sellers of options earn a premium on average, and [the test of the variance risk premium on the S&P 500](/articles/variance-risk-premium).

{% include ft-charts-script.html %}
