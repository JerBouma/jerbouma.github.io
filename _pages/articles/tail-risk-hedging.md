---
title: "Tail Risk Hedging Tested: One Crash Paid for 36 Years"
seo_title: "Tail Risk Hedging Tested: S&P 500 Puts, 1990 to 2025"
date: 2037-10-13 15:00:00 +0200
last_modified_at: 2037-10-13
permalink: /articles/tail-risk-hedging
excerpt: "Spending 1% a year on S&P 500 puts 25% below the index left a portfolio level with the index from 1990 to 2025, 10.9% a year against 10.9%. One month, the crash of March 2020, made up for all the other years."
description: "Tail risk hedging tested on the S&P 500, 1990 to 2025: 1% a year on puts 25% below the index kept pace with the index only because of March 2020, and missed the slow bear markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Tail hedgers say a small budget for crash insurance can make a portfolio grow faster, because it softens the losses that hurt compounding most. Thirty-six years of the S&P 500 and its volatility index put that to the test."
key_points:
  - "From 1990 to 2025, a portfolio that spent 1% a year on puts 25% below the S&P 500 returned 10.9% a year, the same as the index, and $1 grew to about $41 against $42."
  - "One month decided it: puts bought in February 2020 were worth about 110 times their price four weeks later. Without 2020 the hedge cost about 0.4 percentage points a year."
  - "The hedge did almost nothing in the slow bear markets of 2000 to 2002, 2007 to 2009 and 2022, and Cboe's traded VIX Tail Hedge Index returned about 1 point a year less than the S&P 500 from 2006 to 2025."
cover:
  image: /assets/images/articles/tail-risk-hedging/cover.jpg
  alt: "Winslow Homer's painting of a rescuer in a breeches buoy carrying an unconscious woman along a rope above heavy grey waves, her red scarf blowing over his face."
  credit: "The Life Line, Winslow Homer, 1884, public domain (Philadelphia Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_Life_Line_(1884).jpg"
  position: "50% 50%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
On 21 February 2020, a three-month put on the S&P 500 with a strike 25% below the index cost about a tenth of a percent of the index's value. Four weeks later, after the pandemic had reached the markets and the index had fallen by almost a third, the same put was worth about 110 times what it cost.

That is the payoff tail hedgers build on. Can a small, fixed budget for insurance against crashes make a portfolio grow faster over the long run? In this test it didn't, but it didn't cost much either: spending 1% of the portfolio a year on such puts left it level with the S&P 500 from 1990 to 2025, at 10.9% a year, and the crash of March 2020 alone made up for the other 35 years. The textbook says insurance costs money on average, because the seller wants paying for the risk, and outside that one month this insurance did. The test uses the S&P 500, the VIX and the Treasury bill rate from 1990 to 2025, with Cboe's traded tail hedge index from 2006 as a check, and it covers puts far below the index, not hedging in general.

## A Small Budget for Insurance That Pays Many Times Over

Mark Spitznagel, who runs the tail hedging fund Universa, asks in *Safe Haven* whether higher returns can come as a result of lowering risk, and argues that good crash insurance should raise a portfolio's compound growth, not lower it.[^sp] The reasoning is about compounding: a loss of 50% needs a gain of 100% to make up for it, so the deepest losses cost a portfolio more growth than their size suggests. An insurance that pays many times its price in exactly those years can therefore be worth more than it costs, even if it expires worthless most of the time.

To test it, the portfolio spends a twelfth of 1% of its value each month on S&P 500 puts that expire three months later, with a strike 25% below the index, and holds the rest in the S&P 500 with dividends. A month later it sells the puts and buys new ones. A put this far below the index trades at a higher implied volatility than the VIX, so I price it with the Black-Scholes formula at the VIX plus 12.5 volatility points, which I come back to below. Over 36 years the two portfolios ended close together:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

prices = {}
for ticker in ["^GSPC", "^SP500TR", "^VIX", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close.squeeze()
data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]

# the monthly expiry: the last trading day on or before the third Friday
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2026-03", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = pd.DatetimeIndex([data.index[data.index <= day][-1] for day in fridays if day <= pd.Timestamp("2025-12-31")])
expiries = list(rolls) + [day for day in fridays if day > pd.Timestamp("2025-12-31")]


def put_value(day, strike, expiry, skew=0.5):
    # Black-Scholes at the VIX plus 0.5 volatility points for every 1% the strike lies below the index
    row = data.loc[day]
    volatility = row["vix"] + skew * np.maximum(1 - strike / row["index"], 0)
    years = max((expiry - day).days / 365, 1e-6)
    return black_scholes_model.get_black_scholes(row["index"], strike, np.log(1 + row["bill"]), volatility, years, row["dividend_yield"], put_option=True)


# each month: a twelfth of 1% of the portfolio in a three-month put 25% below the index, sold a month later
rows = []
for i in range(len(rolls) - 1):
    buy, sell, expiry = rolls[i], rolls[i + 1], expiries[i + 3]
    strike = 0.75 * data.loc[buy, "index"]
    multiple = put_value(sell, strike, expiry) / put_value(buy, strike, expiry)
    shares = data.loc[sell, "total_return"] / data.loc[buy, "total_return"]
    rows.append({"date": sell, "S&P 500": shares - 1, "With tail hedge": (1 - 0.01 / 12) * shares + 0.01 / 12 * multiple - 1, "multiple": multiple})
returns = pd.DataFrame(rows).set_index("date")

growth = (1 + returns[["S&P 500", "With tail hedge"]]).cumprod()
print(growth.tail())
print((1 + returns[["S&P 500", "With tail hedge"]]).prod() ** (12 / len(returns)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="tlh-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the S&P 500 with and without a tail hedge of puts 25% below the index, 1990 to 2025" code=code_growth mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, run a tail hedge backtest: on each monthly option expiry spend one twelfth of 1 percent of the portfolio on a three-month put with a strike at 0.75 times the S&P 500, priced with Black-Scholes at the VIX plus 12.5 volatility points, and sell it at the next expiry. What would 1 dollar have grown to with dividends, with and without the hedge?" %}

**With the hedge, $1 grew to about $41, against about $42 without it, or 10.9% a year for both.** The hedged portfolio was a little calmer, but its worst fall was almost as deep. So the claim that crash insurance raises long-run growth gets no support here, and neither does the opposite fear that it eats a large part of the return.

## One Month Paid for 36 Years

The puts expired or were sold for less than they cost in almost every month. They gained value in about one month in nine, and in about three months in ten they lost more than 90% of their price. Year by year the cost added up to a steady loss, with a single exception:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

prices = {}
for ticker in ["^GSPC", "^SP500TR", "^VIX", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close.squeeze()
data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2026-03", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = pd.DatetimeIndex([data.index[data.index <= day][-1] for day in fridays if day <= pd.Timestamp("2025-12-31")])
expiries = list(rolls) + [day for day in fridays if day > pd.Timestamp("2025-12-31")]


def put_value(day, strike, expiry, skew=0.5):
    row = data.loc[day]
    volatility = row["vix"] + skew * np.maximum(1 - strike / row["index"], 0)
    years = max((expiry - day).days / 365, 1e-6)
    return black_scholes_model.get_black_scholes(row["index"], strike, np.log(1 + row["bill"]), volatility, years, row["dividend_yield"], put_option=True)


rows = []
for i in range(len(rolls) - 1):
    buy, sell, expiry = rolls[i], rolls[i + 1], expiries[i + 3]
    strike = 0.75 * data.loc[buy, "index"]
    multiple = put_value(sell, strike, expiry) / put_value(buy, strike, expiry)
    shares = data.loc[sell, "total_return"] / data.loc[buy, "total_return"]
    rows.append({"date": sell, "S&P 500": shares - 1, "With tail hedge": (1 - 0.01 / 12) * shares + 0.01 / 12 * multiple - 1, "multiple": multiple})
returns = pd.DataFrame(rows).set_index("date")

# the return with the hedge minus the return of the S&P 500, per calendar year
yearly = (1 + returns[["S&P 500", "With tail hedge"]]).groupby(returns.index.year).prod() - 1
print(yearly["With tail hedge"] - yearly["S&P 500"])

# how often the puts gained value, and the result without 2020
print((returns["multiple"] > 1).mean(), (returns["multiple"] < 0.1).mean())
without_2020 = returns[returns.index.year != 2020]
print((1 + without_2020[["S&P 500", "With tail hedge"]]).prod() ** (12 / len(without_2020)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="tlh-years" src="/assets/data/article-charts.json" label="Yearly return with the tail hedge minus the return of the S&P 500, 1990 to 2025" code=code_years mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, run a tail hedge backtest: on each monthly option expiry spend one twelfth of 1 percent of the portfolio on a three-month put with a strike at 0.75 times the S&P 500, priced with Black-Scholes at the VIX plus 12.5 volatility points, and sell it at the next expiry. Per calendar year, how much did the hedged portfolio return more or less than the S&P 500, and what were both returns per year without 2020?" %}

**In a typical year the hedge trailed by about 0.7 percentage points, and in 2020 it was about 15 points ahead.** The puts bought in February 2020 did almost all of that in one month. Without 2020 the hedged portfolio returned 10.3% a year against 10.8% for the index, about the price of insurance that was rarely used.

A tail hedge works like that by design, with a small, steady cost and a large payout in rare years. Over 36 years only one such year came, so the result rests on a single crash, and a different 36 years could have had none or three.

## The Slow Bear Markets Went Unhedged

A put 25% below the index pays only when the index falls that far before the put is sold, or when the fear of such a fall drives its price up. Each month the new put's strike is reset 25% below the new level, so a fall spread over a year or two never reaches it. How deep the portfolio fell in four bear markets:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

prices = {}
for ticker in ["^GSPC", "^SP500TR", "^VIX", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close.squeeze()
data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2026-03", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = pd.DatetimeIndex([data.index[data.index <= day][-1] for day in fridays if day <= pd.Timestamp("2025-12-31")])
expiries = list(rolls) + [day for day in fridays if day > pd.Timestamp("2025-12-31")]


def put_value(day, strike, expiry, skew=0.5):
    row = data.loc[day]
    volatility = row["vix"] + skew * np.maximum(1 - strike / row["index"], 0)
    years = max((expiry - day).days / 365, 1e-6)
    return black_scholes_model.get_black_scholes(row["index"], strike, np.log(1 + row["bill"]), volatility, years, row["dividend_yield"], put_option=True)


def backtest(budget=0.01):
    rows = []
    for i in range(len(rolls) - 1):
        buy, sell, expiry = rolls[i], rolls[i + 1], expiries[i + 3]
        strike = 0.75 * data.loc[buy, "index"]
        multiple = put_value(sell, strike, expiry) / put_value(buy, strike, expiry)
        shares = data.loc[sell, "total_return"] / data.loc[buy, "total_return"]
        rows.append({"date": sell, "S&P 500": shares - 1, "With tail hedge": (1 - budget / 12) * shares + budget / 12 * multiple - 1})
    return pd.DataFrame(rows).set_index("date")


returns = backtest()
# the fall from the previous high in each bear market
for start, end in [("2007-10", "2009-06"), ("2020-01", "2020-12"), ("2000-03", "2002-12"), ("2022-01", "2022-12")]:
    episode = pd.concat([pd.DataFrame([[1.0, 1.0]], columns=returns.columns), (1 + returns.loc[start:end]).cumprod()])
    print(start, end, (episode / episode.cummax() - 1).min().round(3).to_dict())

# a budget of 3.33% a year, against shares and Treasury bills mixed to the same volatility
large = backtest(budget=0.0333)
weight = large["With tail hedge"].std() / returns["S&P 500"].std()
years = pd.Series(rolls[1:] - rolls[:-1], index=returns.index).dt.days / 365
bills = (1 + data.loc[rolls[:-1], "bill"].values) ** years - 1
mix = weight * returns["S&P 500"] + (1 - weight) * bills
print(weight, (1 + large["With tail hedge"]).prod() ** (12 / len(large)) - 1, (1 + mix).prod() ** (12 / len(mix)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="tlh-falls" src="/assets/data/article-charts.json" label="Fall from the previous high of the S&P 500 with and without a tail hedge in four bear markets, 2000 to 2022" code=code_falls mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, run a tail hedge backtest: on each monthly option expiry spend one twelfth of 1 percent of the portfolio on a three-month put with a strike at 0.75 times the S&P 500, priced with Black-Scholes at the VIX plus 12.5 volatility points, and sell it at the next expiry. What was the largest fall from a previous high with and without the hedge from 2000 to 2002, from 2007 to 2009, in 2020 and in 2022?" %}

**In early 2020 the hedge cut the fall from about 31% to 22%, and in the other three bear markets it made almost no difference.** From 2007 to 2009, when the housing bust turned into a banking crisis, the portfolio lost about 47% with the hedge and 48% without it. Even the weeks after Lehman Brothers failed, in the autumn of 2008, lifted the puts only about tenfold, and a tenfold gain on a twelfth of 1% of the portfolio is less than 1%. The dot-com bust of 2000 to 2002 and the rate rises of 2022 came month by month, so the puts never came close to their strikes.

A larger budget gave more of the same. At 3.33% a year the worst fall shrank only from 48% to 46%, and the return fell to 10.6% a year. Holding about 90% shares and 10% Treasury bills gave the same volatility, returned 10.2% and fell less, to 44%. The hedge came out ahead of that mix only because of 2020. Without that year it trailed by about 0.7 points a year.

## Cboe's Traded Tail Hedge Lagged by a Point a Year

A backtest prices its own options, and the price of options this far below the index is the weakest part of it. Cboe's VIX Tail Hedge Index is a check at traded prices.[^vxth] It holds the S&P 500 and buys one-month call options on the VIX, which rise when fear spikes, with a weight that Cboe varies at each monthly roll with the expected level of the VIX. Since its history began in 2006 it has done what a tail hedge is meant to do in the two big crashes:

{% capture code_traded %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-03-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
sp500 = toolkit.get_historical_data()["Close"].squeeze()
sp500.index = pd.to_datetime(sp500.index.astype(str))

# Cboe's VIX Tail Hedge Index: the S&P 500 plus one-month VIX calls bought at traded prices
economics = Economics(start_date="2006-03-31", end_date="2025-12-31")
vxth = economics.get_cboe_strategy_index(index="VXTH")
vxth.index = pd.to_datetime(vxth.index.astype(str))

monthly = pd.DataFrame({"S&P 500": sp500, "VIX Tail Hedge Index": vxth}).dropna().resample("ME").last()
returns = monthly.pct_change().dropna()
print(monthly / monthly.iloc[0])
print((1 + returns).prod() ** (12 / len(returns)) - 1)
without_2020 = returns[returns.index.year != 2020]
print((1 + without_2020).prod() ** (12 / len(without_2020)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="tlh-traded" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the S&P 500 and in Cboe's VIX Tail Hedge Index, 2006 to 2025" code=code_traded mcp="From the end of March 2006 to December 2025, what was the compounded return per year of Cboe's VIX Tail Hedge Index VXTH and of the S&P 500 total return index ^SP500TR, at month-ends, with and without the year 2020, and what was the largest fall of each?" %}

**From 2006 to 2025 the index returned 10.1% a year, against 10.9% for the S&P 500, with a worst fall of 37% instead of 51%.** It lost about a fifth in 2008 while the S&P 500 lost more than a third, and in 2020 it more than doubled. In most other years the calls expired worthless and it fell behind, often by 8 points or more. Without 2020 it returned about 6% a year, against about 10.5% for the S&P 500.

At traded prices the pattern was the same as in the backtest and more expensive, with real protection in sudden crashes and a steady loss in the years between them. It held up better in 2008 than the puts did, because a VIX call pays as soon as fear jumps, without the index first having to fall 25%.

## A Few Volatility Points and One Date Decide the Verdict

The first trap is the price of the puts. Options far below the index trade at a much higher implied volatility than the VIX, the skew described in [Black-Scholes and the volatility smile](/articles/volatility-smile-skew), and nobody outside the market has a long record of what these exact puts cost. The same hedge, with the puts priced at the VIX plus more or fewer volatility points:

{% capture code_skew %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.options.pricing import black_scholes_model

prices = {}
for ticker in ["^GSPC", "^SP500TR", "^VIX", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close.squeeze()
data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]


def schedule(month_end=False):
    if month_end:
        days = list(pd.date_range("1990-01-31", "2026-03-31", freq="ME"))
    else:
        days = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2026-03", freq="M")]
        days = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in days]
    rolls = pd.DatetimeIndex(sorted({data.index[data.index <= day][-1] for day in days if day <= pd.Timestamp("2025-12-31")}))
    return rolls, list(rolls) + [day for day in days if day > pd.Timestamp("2025-12-31")]


def put_value(day, strike, expiry, skew):
    row = data.loc[day]
    volatility = row["vix"] + skew * np.maximum(1 - strike / row["index"], 0)
    years = max((expiry - day).days / 365, 1e-6)
    return black_scholes_model.get_black_scholes(row["index"], strike, np.log(1 + row["bill"]), volatility, years, row["dividend_yield"], put_option=True)


def gap(skew=0.5, month_end=False):
    # yearly return with the hedge minus the yearly return of the S&P 500
    rolls, expiries = schedule(month_end)
    hedged, shares_only = [], []
    for i in range(len(rolls) - 1):
        buy, sell, expiry = rolls[i], rolls[i + 1], expiries[i + 3]
        strike = 0.75 * data.loc[buy, "index"]
        multiple = put_value(sell, strike, expiry, skew) / put_value(buy, strike, expiry, skew)
        shares = data.loc[sell, "total_return"] / data.loc[buy, "total_return"]
        hedged.append((1 - 0.01 / 12) * shares + 0.01 / 12 * multiple)
        shares_only.append(shares)
    return np.prod(hedged) ** (12 / len(hedged)) - np.prod(shares_only) ** (12 / len(shares_only))


# 0.5 volatility points per 1% below the index is 12.5 points for a new put 25% below
for skew in [0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
    print(f"VIX + {skew * 25:g} points", gap(skew))
print("at the VIX itself", gap(0.0))
print("bought and sold at month-ends", gap(0.5, month_end=True))
```
{% endcapture %}
{% include ft-chart.html id="tlh-skew" src="/assets/data/article-charts.json" label="Yearly return with the tail hedge minus the S&P 500 for different prices of the puts, 1990 to 2025" code=code_skew mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, run a tail hedge backtest: on each monthly option expiry spend one twelfth of 1 percent of the portfolio on a three-month put with a strike at 0.75 times the S&P 500 and sell it at the next expiry. With the puts priced by Black-Scholes at the VIX plus 7.5, 10, 12.5, 15, 17.5 and 20 volatility points, how much more or less than the S&P 500 did the hedged portfolio return per year?" %}

**At 10 points above the VIX the hedge came out about 0.4 points a year ahead, and at 15 points about 0.3 points behind.** A put this far below the index is so cheap that a few points of volatility change its price several times over, and with it how many puts the budget buys. At the VIX itself the backtest returns an impossible 144% a year, which is why a test of tail hedging that prices its puts at an at-the-money volatility tells you nothing.

The second trap is the date of the sale. The puts bought in February 2020 were sold on 20 March, one trading day before the S&P 500 hit its low of that crash. Bought and sold at the end of each month instead, the same hedge trailed the index by about half a point a year, because by 31 March the index had already bounced and the VIX had come down. Held to its expiry in May, the February put would have expired worthless: its strike was about 2,500 and the index stood at about 2,860.

Together the two traps show what the backtest can and can't say. Within the range of prices that traded puts plausibly fetched, the hedge cost somewhere between a little and nothing, and whether it paid hung on one month and on the day it was sold. Over the full 36 years the gap between the hedge and the index could simply be chance. The steady cost in the years without a crash could not: it is a real effect.

## What This Means for a Tail Hedge

The textbook holds up. Insurance against crashes cost money in most years, and over 36 years it did not raise the portfolio's growth. It kept pace with the index only because the one sudden crash in the data came at a good moment for a hedge that was sold every month. Puts and VIX calls did soften sudden crashes such as March 2020, which is what they are built for, and that has real value for a portfolio that can't afford to sell at the bottom.

For a professional, the first question about a tail hedge is which fall it is meant to cover. Puts far below the index helped in a crash that came within weeks and did little in bear markets that took a year or more, where holding fewer shares did more. A backtest of such a hedge is only as good as the volatility it uses for options far below the index, so a result is best quoted with a range of prices, or checked against a traded index. And the gain of a crash month is only kept if the puts are sold before the recovery, so the rule for selling them belongs in the mandate. A hedge that relies on one or two crashes in 36 years is a bet on their timing, and the budget for it is best set against what a lower equity weight would cost for the same risk.

[^sp]: [Mark Spitznagel, Safe Haven: Investing for Financial Storms, Wiley, 2021](https://www.wiley.com/en-us/Safe+Haven%3A+Investing+for+Financial+Storms-p-9781119401797){:target="_blank"}
[^vxth]: [Cboe Global Indices, Cboe VIX Tail Hedge Index (VXTH): Methodology](https://cdn.cboe.com/api/global/us_indices/governance/Cboe_VIX_Tail_Hedge_Index_Methodology.pdf){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 (^GSPC) and the S&P 500 Total Return index (^SP500TR) from S&P Dow Jones Indices, the Cboe Volatility Index (^VIX) and the 13-week Treasury bill rate (^IRX), all via Yahoo Finance, January 1990 to December 2025, and Cboe's VIX Tail Hedge Index (VXTH) from 31 March 2006 to 31 December 2025.

**How the series is built:** on the last trading day on or before the third Friday of each month, from 19 January 1990, the portfolio holds the S&P 500 with dividends and spends a twelfth of 1% of its value on a European put on the index that expires three monthly expiries later, with a strike 25% below the index. At the next expiry it sells the put at its new value and buys a new one. Each put is valued with the Black-Scholes formula at the VIX plus 0.5 volatility points for every 1% its strike lies below the index (12.5 points when it is bought, fewer when the index has fallen towards the strike), the 13-week Treasury bill rate as a continuously compounded rate, and the dividend yield of the past year (the total return index against the price index). The last put is sold on 19 December 2025, so the backtest covers 431 months.

**What I did to it:** the VIX and the bill rate are carried forward over days on which only the stock market traded. Returns per year are compounded over the 431 months. The checks rerun the backtest with 7.5 to 20 volatility points above the VIX, at the VIX itself, with the puts bought and sold on the last trading day of each month, without 2020, and with a budget of 3.33% a year. The mix of shares and bills holds 90% in the total return index and 10% in Treasury bills, rebalanced at each expiry, the share that gives it the same volatility of monthly returns as the hedge with a 3.33% budget. The VIX Tail Hedge Index is compared with the total return index at month-ends.

**Limits:** the VIX measures 30-day volatility across many strikes, not the price of a three-month put 25% below the index, and the skew of 0.5 points per 1% is an assumption, which is why the result is shown for a range of prices. A fixed skew ignores that the smile changes shape in a crash. No bid-ask spread, commissions or taxes, which weigh more on cheap options than on the index. Only one sudden crash, early 2020, falls in the backtest, so the result rests on very few events. Over all 431 months the monthly difference between the hedge and the index has a t-value of -0.7, so it can't be told from zero. Without 2020 it is -6.4, a steady cost. The VIX Tail Hedge Index buys VIX calls, not S&P 500 puts, so it checks the idea at traded prices, not the same strategy.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the index, the VIX and the bill rate and prices each put with its Black-Scholes formula ([options docs](/projects/financetoolkit/docs/options)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Antti Ilmanen, Ashwin Thapar, Harsha Tummala and Dan Villalon, [Tail Risk Hedging: Contrasting Put and Trend Strategies](https://www.aqr.com/Insights/Research/White-Papers/Tail-Risk-Hedging-Contrasting-Put-and-Trend-Strategies){:target="_blank"} (Journal of Systematic Investing, 2021), which compares put protection with trend following and ends up preferring trend. Roni Israelov, [Pathetic Protection: The Elusive Benefits of Protective Puts](https://doi.org/10.3905/jai.2018.1.066){:target="_blank"} (Journal of Alternative Investments, 2019). [What did protective puts on the S&P 500 cost?](/articles/protective-put-cost), on puts 5% below the index bought every month.

{% include ft-charts-script.html %}
