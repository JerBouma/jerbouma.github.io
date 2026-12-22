---
title: "What Did Protective Puts on the S&P 500 Cost?"
seo_title: "The Cost of Protective Puts: S&P 500, 1990 to 2025"
date: 2033-08-23 15:00:00 +0200
last_modified_at: 2033-08-23
permalink: /articles/protective-put-cost
excerpt: "From 1990 to 2025, $1 in the S&P 500 grew to about $42, and with a monthly put 5% below the index to about $21 at model prices and $14 at traded prices. The puts halved the losses of sudden crashes, but holding fewer shares did better."
description: "The cost of protective puts on the S&P 500, 1990 to 2025: monthly puts 5% below the index cost 2 to 3 points of return a year, against holding fewer shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A put lets an investor keep the shares and still cap the loss. Thirty-six years of the S&P 500 and the prices of its options show what that insurance cost, and in which falls it paid."
key_points:
  - "From 1990 to 2025, $1 in the S&P 500 with dividends grew to about $42, and with a one-month put 5% below the index bought every month to about $21 at model prices and about $14 at traded prices."
  - "The puts cut the fall of early 2020 from about 31% to 5% and the fall of autumn 2008 by half, but saved almost nothing in 2022, when the index lost a fifth over the year."
  - "A mix of three quarters shares and a quarter Treasury bills with the same swings earned 9.2% a year, more than the puts at model prices (8.9%) and at the traded prices of Cboe's index (7.7%)."
cover:
  image: /assets/images/articles/protective-put-cost/cover.jpg
  alt: "Hiroshige's woodblock print of people with straw hats and umbrellas hurrying across a wooden bridge in a sudden heavy rain, with a raftsman poling on the river behind them."
  credit: "Sudden Shower over Shin-Ōhashi Bridge and Atake, Utagawa Hiroshige, 1857, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hiroshige,_Sudden_shower_over_Shin-%C5%8Chashi_bridge_and_Atake,_1857.jpg"
  position: "50% 55%"
  creator: "Utagawa Hiroshige"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put into the S&P 500 in January 1990 grew to about $42 by December 2025, with dividends reinvested. The same dollar with a put bought every month, which pays out whatever the index falls below 95% of its level on the day the put was bought, grew to about $21.

What did that insurance cost? About 2 percentage points of return a year, 8.9% against 10.9%, with each put priced by the Black-Scholes formula at the VIX, and about 3 points at the prices traded puts really fetched. In exchange the puts cut the losses of sudden crashes by half or more, and did little when the index fell slowly. Holding fewer shares lowered the risk just as much, for the same cost or less. Insurance is meant to cost money, and a portfolio with less risk is expected to earn less, so the question is how much it cost and what it bought. The test uses the S&P 500, the VIX and the Treasury bill rate from 1990 to 2025, and Cboe's index of the same strategy with traded puts.

## At Model Prices the Puts Cost About 2 Points a Year

A put on the S&P 500 is the right to sell the index at a set price, the strike, until the put expires. Holding the shares and buying a put on them is a protective put: below the strike every further fall of the index is paid back by the put. Fischer Black and Myron Scholes gave the price of such an option in 1973,[^bs] and in 1982 Robert Merton, Myron Scholes and Mathew Gladstein simulated what portfolios that combine shares with puts would have returned.[^msg]

Theory sets the expectation. A fairly priced put lowers the risk of the portfolio and its expected return with it, like holding fewer shares does. Whoever sells the put carries the crash risk and wants to be paid for it, so the buyer may pay a little more than the fair price on top. Here the portfolio buys a one-month put 5% below the index at each monthly expiry, priced at the VIX, the volatility that S&P 500 options price in for the coming 30 days, and pays for it out of the portfolio. Over 36 years the two portfolios drifted far apart:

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
    prices[ticker] = close

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]

# the monthly expiry: the last trading day on or before the third Friday
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

# a one-month put 5% below the index, priced with Black-Scholes at the VIX
years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
strike = 0.95 * rolls["index"]
put = black_scholes_model.get_black_scholes(rolls["index"], strike, np.log(1 + rolls["bill"]), rolls["vix"], years.fillna(30 / 365), rolls["dividend_yield"], put_option=True)
payout = np.maximum(strike - rolls["index"].shift(-1), 0)
shares = rolls["total_return"].shift(-1) / rolls["total_return"]

returns = pd.DataFrame({
    "S&P 500": shares - 1,
    "S&P 500 with puts": (shares * rolls["index"] + payout) / (rolls["index"] + put) - 1,
}).dropna()

growth = (1 + returns).cumprod()
print(growth.tail())
print((1 + returns).prod() ** (12 / len(returns)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="ppt-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the S&P 500 with and without a monthly put 5% below the index, 1990 to 2025" code=code_growth mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, price a one-month put with a strike at 0.95 times the S&P 500 with Black-Scholes at the VIX on each monthly option expiry. What would 1 dollar have grown to with dividends, with and without buying these puts each month?" %}

**With the puts $1 grew to about $21, against about $42 without them: 8.9% a year against 10.9%.** The portfolio with puts was also calmer. Its volatility, how widely the monthly return swings around its average, was about 13% a year against about 17% for the index alone.

This is the trade the textbook describes: less risk and less return. Whether 2 points a year was a fair price for that, or too much, depends on what the same reduction in risk would have cost another way, which the comparison with shares and Treasury bills further on answers.

## About Two Thirds of the Premiums Came Back

Insurance costs the premiums minus what the policy pays out. In the average year the puts cost about 7% of the value of the index, and they paid out about 4.5%. The payouts came in bursts:

{% capture code_cost %}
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
    prices[ticker] = close

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]

fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
strike = 0.95 * rolls["index"]
put = black_scholes_model.get_black_scholes(rolls["index"], strike, np.log(1 + rolls["bill"]), rolls["vix"], years.fillna(30 / 365), rolls["dividend_yield"], put_option=True)
payout = np.maximum(strike - rolls["index"].shift(-1), 0)

# premiums and payouts as a share of the index, summed per year of expiry
flows = pd.DataFrame({"Premiums paid": (put / rolls["index"]).values[:-1], "Payouts": (payout / rolls["index"]).values[:-1]}, index=rolls.index[1:])
print(flows.groupby(flows.index.year).sum())
print(flows.mean() * 12, (flows["Payouts"] > 0).sum())
```
{% endcapture %}
{% include ft-chart.html id="ppt-cost" src="/assets/data/article-charts.json" label="Premiums paid for a monthly put 5% below the S&P 500 and its payouts, per year, 1990 to 2025" code=code_cost mcp="Using the daily closes of the S&P 500 ^GSPC, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, price a one-month put with a strike at 0.95 times the S&P 500 with Black-Scholes at the VIX on each monthly option expiry. Per year, what did the puts cost and what did they pay out, both as a share of the index?" %}

**About two thirds of every dollar paid in premiums came back as payouts.** A put paid out in 37 of the 431 months, about one month in twelve, and in only five years did the payouts beat the premiums: 2001, when shares fell after the [September 11 attacks](/articles/stock-market-after-9-11), 2002, when the dot-com bust ran on, 2008, when Lehman Brothers failed, 2018, when shares sold off in the last months of the year, and 2020, when the pandemic reached the markets. In all the other years the insurance only cost money.

The missing third is what sellers of puts earn. The VIX was higher than the volatility the index then showed in about five of every six months, so puts priced at the VIX were priced for a rougher market than the one that came. That gap is the subject of [the VIX and future volatility](/articles/variance-risk-premium). Joshua Coval and Tyler Shumway found that traded S&P 500 puts returned less than Treasury bills, as theory predicts. Option positions with no market risk at all also lost money week after week, a sign that buyers pay for more than market risk.[^cs]

## Protection Cost Most Right After a Fall

The premium is not fixed. A put's price rises with the volatility the market expects, and that expectation jumps once a fall has started:

{% capture code_price %}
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
    prices[ticker] = close

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]

fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
put = black_scholes_model.get_black_scholes(rolls["index"], 0.95 * rolls["index"], np.log(1 + rolls["bill"]), rolls["vix"], years.fillna(30 / 365), rolls["dividend_yield"], put_option=True)

# the price of each put on the day it was bought, as a share of the index
price = (put / rolls["index"]).iloc[:-1]
print(price.median(), price[rolls["vix"].iloc[:-1] < 0.15].median())
print(price.loc["2008-09":"2008-11"], price.loc["2020-02":"2020-03"])
```
{% endcapture %}
{% include ft-chart.html id="ppt-price" src="/assets/data/article-charts.json" label="Price of a one-month put 5% below the S&P 500 on each monthly purchase date, 1990 to 2025" code=code_price mcp="Using the daily closes of the S&P 500 ^GSPC, the VIX ^VIX and the 13-week Treasury bill rate ^IRX, price a one-month put with a strike at 0.95 times the S&P 500 with Black-Scholes at the VIX on each monthly option expiry from September to November 2008 and from February to March 2020. What did each put cost as a share of the index?" %}

**A month of protection usually cost about 0.4% of the portfolio, and after the fall of October 2008 it cost more than 6%.** In September 2008, the week Lehman Brothers failed, the next month's put still cost about 1.5%. A month later, with the index already far lower, it cost four times as much. The same happened in 2020: about 0.3% in February, before the pandemic hit the markets, and about 5% a month later.

Protection bought in calm markets was cheap, and protection bought once a fall was under way was priced for more of the same. A hedge that is only switched on after the first bad weeks therefore pays the highest price of the whole cycle.

## Sudden Crashes Were Covered, Slow Ones Much Less

How well the insurance worked depended on the speed of the fall. A drawdown, the fall from the previous high, shows it:

{% capture code_drawdown %}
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
    prices[ticker] = close

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]

fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
strike = 0.95 * rolls["index"]
put = black_scholes_model.get_black_scholes(rolls["index"], strike, np.log(1 + rolls["bill"]), rolls["vix"], years.fillna(30 / 365), rolls["dividend_yield"], put_option=True)
payout = np.maximum(strike - rolls["index"].shift(-1), 0)
shares = rolls["total_return"].shift(-1) / rolls["total_return"]

returns = pd.DataFrame({
    "S&P 500": shares - 1,
    "S&P 500 with puts": (shares * rolls["index"] + payout) / (rolls["index"] + put) - 1,
}).dropna()
returns.index = rolls.index[1:]

# the fall from the previous high, and the largest fall within each episode
wealth = (1 + returns).cumprod()
drawdown = wealth / wealth.cummax() - 1
for start, end in [("2000-03", "2002-10"), ("2008-09", "2008-12"), ("2020-02", "2020-04"), ("2022-01", "2022-10")]:
    episode = pd.concat([pd.DataFrame([[1.0, 1.0]], columns=returns.columns), (1 + returns.loc[start:end]).cumprod()])
    print(start, end, (episode / episode.cummax() - 1).min().round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="ppt-drawdown" src="/assets/data/article-charts.json" label="Fall from the previous high of the S&P 500 with and without a monthly put 5% below the index, 1990 to 2025" code=code_drawdown mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from January 1990 to December 2025, price a one-month put with a strike at 0.95 times the S&P 500 with Black-Scholes at the VIX on each monthly option expiry. What was the largest fall from a previous high with and without the puts from 2000 to 2002, in the autumn of 2008, in early 2020 and in 2022?" %}

**In early 2020 the puts turned a fall of about 31% into one of about 5%, but in 2022 the portfolio with puts lost about 19%, hardly less than the index.** The fall of 2020 came within a single month, between the expiries of February and March, so one put covered almost all of it. In the autumn of 2008, when the index fell hardest in the weeks after Lehman failed, the puts halved the loss.

The slow falls are another matter. In 2022, when the Federal Reserve raised rates through the year, the index lost ground month after month, mostly by less than 5% at a time. Every month the new put had its strike 5% below the new, lower level, so each month's first 5% fell on the portfolio, and the premium came on top. The bear market of 2000 to 2002, after the dot-com bubble burst, was a mix of both: a long slide with a few sharp months, such as the weeks after the September 11 attacks, in which the puts paid out. They cut that fall from about 42% to about 31%.

## Holding Fewer Shares Did as Well or Better

The first trap is the comparison. Set against the index alone, any hedge looks expensive, because part of the lost return is simply the lower risk. The fair benchmark is a portfolio with the same risk bought another way. Holding about three quarters in the S&P 500 and a quarter in Treasury bills gives monthly returns that swing as widely as those of the portfolio with puts:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit
from financetoolkit.options.pricing import black_scholes_model

prices = {}
for ticker in ["^GSPC", "^SP500TR", "^VIX", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0).bfill()
data = data.loc["1990-01-02":]

fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
strike = 0.95 * rolls["index"]
put = black_scholes_model.get_black_scholes(rolls["index"], strike, np.log(1 + rolls["bill"]), rolls["vix"], years.fillna(30 / 365), rolls["dividend_yield"], put_option=True)
payout = np.maximum(strike - rolls["index"].shift(-1), 0)
shares = rolls["total_return"].shift(-1) / rolls["total_return"] - 1
bills = (1 + rolls["bill"]) ** years - 1
with_puts = ((1 + shares) * rolls["index"] + payout) / (rolls["index"] + put) - 1

# shares and Treasury bills mixed so that the monthly returns swing as widely as with the puts
weight = with_puts.std() / shares.std()

# Cboe's S&P 500 5% Put Protection Index, the same strategy at traded prices
economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
pput = economics.get_cboe_strategy_index(index="PPUT")
pput.index = pd.to_datetime(pput.index.astype(str))

returns = pd.DataFrame({
    "Puts at the VIX": with_puts,
    "Traded puts (Cboe)": pput.reindex(data.index).ffill().loc[rolls.index].pct_change().shift(-1),
    "Shares and bills": weight * shares + (1 - weight) * bills,
}).dropna()

print(weight, (1 + returns).prod() ** (12 / len(returns)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="ppt-check" src="/assets/data/article-charts.json" label="Growth of 1 dollar with puts priced at the VIX, with Cboe's index of traded puts and in a mix of shares and Treasury bills with the same swings, 1990 to 2025" code=code_check mcp="From January 1990 to December 2025, what was the compounded return per year of Cboe's S&P 500 5% Put Protection Index PPUT, and of a mix of 76 percent S&P 500 total return ^SP500TR and 24 percent 13-week Treasury bills ^IRX, rebalanced on each monthly option expiry?" %}

**The mix of shares and bills earned about 9.2% a year, a little more than the 8.9% of the puts priced at the VIX, with almost the same worst fall.** Measured against the same risk, the puts cost about nothing extra at these prices, and from 2000 to 2002 the mix fell about as far as the portfolio with puts. What the puts bought was a different shape of protection: in early 2020 the mix lost about 23% while the puts held the loss to about 5%, and in 2022 the mix lost less. Roni Israelov made the same comparison, with simulations and with Cboe's index of traded puts, and found that the puts did little to reduce falls against simply holding fewer shares unless they were timed just right.[^isr]

The second trap is the price. Puts this far below the index usually trade at a higher implied volatility than the VIX, and they are bought at the ask. Cboe's S&P 500 5% Put Protection Index buys the same monthly puts at the prices they traded at,[^cboe] and it returned about 7.7% a year, more than a point less than the puts priced at the VIX. At traded prices the puts were about a point and a half a year behind the mix of shares and bills, so how dear the puts really were decides the verdict.

The third trap is the calendar. With so few payouts, the day the puts are bought matters. Bought at each month-end instead of each monthly expiry, the same puts returned about 7.0% a year, because several crashes, among them those of October 2008 and March 2020, were then split over two puts that each covered only part of the fall. For the same reason the cost was uneven over time: about 3 points a year from 1990 to 2007, and about 1 point from 2008 to 2025, the period with those two crashes.

## What This Means for a Hedging Budget

The textbook holds up. The puts lowered the risk of the portfolio, cut its largest fall from about 48% to about 39%, and cost return in exchange, about 2 points a year at prices set by the VIX and about 3 points at traded prices. Insurance against falls in the stock market is real, and so is its price.

For a professional the comparison that matters is with the cheaper way to the same risk. At model prices a monthly put did about as well as simply holding fewer shares, and at traded prices about a point and a half a year worse. The puts earned their keep in falls that came within a month, such as the autumn of 2008 and early 2020. In the long slide of 2000 to 2002 a smaller share of equities did about as well, and in the year of rate rises in 2022 better. So a hedging budget is best set against what a lower equity weight would cost, priced at traded prices rather than at the VIX, and fixed in advance, since protection bought after a fall began cost many times what it cost in a calm month. Next to that, a backtest of monthly puts depends on the day they are bought, which is worth checking before a result is quoted.

[^bs]: [Fischer Black and Myron Scholes, The Pricing of Options and Corporate Liabilities, Journal of Political Economy, 1973](https://doi.org/10.1086/260062){:target="_blank"}
[^msg]: [Robert C. Merton, Myron S. Scholes and Mathew L. Gladstein, The Returns and Risks of Alternative Put-Option Portfolio Investment Strategies, Journal of Business, 1982](https://doi.org/10.1086/296153){:target="_blank"}
[^cs]: [Joshua D. Coval and Tyler Shumway, Expected Option Returns, Journal of Finance, 2001](https://doi.org/10.1111/0022-1082.00352){:target="_blank"}
[^isr]: [Roni Israelov, Pathetic Protection: The Elusive Benefits of Protective Puts, Journal of Alternative Investments, 2019](https://doi.org/10.3905/jai.2018.1.066){:target="_blank"}
[^cboe]: [Cboe Global Indices, Cboe S&P 500 Put Protection Indices: Methodology](https://cdn.cboe.com/api/global/us_indices/governance/PPUT_Methodology.pdf){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 (^GSPC) and the S&P 500 Total Return index (^SP500TR) from S&P Dow Jones Indices, the Cboe Volatility Index (^VIX) and the 13-week Treasury bill rate (^IRX), all via Yahoo Finance, January 1990 to December 2025, and Cboe's S&P 500 5% Put Protection Index (PPUT) over the same dates.

**How the series is built:** on the last trading day on or before the third Friday of each month, from 19 January 1990, the portfolio holds the S&P 500 with dividends and buys a European put on the index that expires on the next such day, with a strike 5% below the index. The put is valued with the Black-Scholes formula at the VIX, the 13-week Treasury bill rate (as a continuously compounded rate) and the dividend yield of the past year (the total return index against the price index), and paid for out of the portfolio. At expiry the put pays what the index ended below its strike. The last put expires on 19 December 2025, so the backtest covers 431 months.

**What I did to it:** the VIX and the bill rate are carried forward over days on which only the stock market traded. Returns per year are compounded over the 431 months. The mix of shares and bills holds 76% in the total return index and 24% in Treasury bills, rebalanced at each expiry, the share that gives it the same volatility of monthly returns as the portfolio with puts. The Cboe index is read on the same expiry dates, and its monthly returns move almost one for one with the backtest (a correlation of 0.99). The checks rerun the backtest with the VIX 2 points higher and lower, and with the puts bought on the last trading day of each month.

**Limits:** the VIX is a measure of 30-day volatility across many strikes, not the price of a put 5% below the index, which usually trades higher, and Cboe's index gives the result at traded prices. Priced at the VIX plus 2 points of volatility the backtest returns about 7.1% a year, at the VIX minus 2 points about 10.5%. No bid-ask spread, commissions or taxes in the backtest. With 37 payouts in 431 months a handful of crashes decide the result, and the day of the month on which the puts are bought moves it by about 2 points a year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the index, the VIX and the bill rate and prices each put with its Black-Scholes formula ([options docs](/projects/financetoolkit/docs/options)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Gurdip Bakshi and Nikunj Kapadia, [Delta-Hedged Gains and the Negative Market Volatility Risk Premium](https://doi.org/10.1093/rfs/hhg002){:target="_blank"} (Review of Financial Studies, 2003), on why buying S&P 500 options and hedging them with the index lost money, a sign that options are priced above the volatility that follows. [Black-Scholes and the volatility smile](/articles/volatility-smile-skew), on why puts below the index are priced above the at-the-money volatility.


{% include ft-charts-script.html %}
