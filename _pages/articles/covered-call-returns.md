---
title: "What Did Covered Calls on the S&P 500 Earn?"
seo_title: "Covered Call Strategy Returns: S&P 500, 1990 to 2025"
date: 2033-09-13 15:00:00 +0200
last_modified_at: 2033-09-13
permalink: /articles/covered-call-returns
excerpt: "From 1990 to 2025, $1 in the S&P 500 grew to about $42, and with a call sold every month 2% above the index to about $28. The premiums came to about 11% of the index a year, and the gains given up to about 13%."
description: "Covered call strategy returns on the S&P 500, 1990 to 2025: what selling monthly calls brought in, what it gave up, and how it compares with holding fewer shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Selling a call on shares you own brings in cash every month, which is why covered calls are sold as income. Thirty-six years of traded S&P 500 options show what that cash cost."
key_points:
  - "From 1990 to 2025, $1 in the S&P 500 with dividends grew to about $42, and with a one-month call sold every month 2% above the index to about $28: 9.7% a year against 10.9%."
  - "The calls brought in about 11% of the index a year in premiums and gave up about 13% in gains, and in the best fifth of months they kept the portfolio to about half the rise of the index."
  - "A mix of about four fifths shares and a fifth Treasury bills with the same swings earned 9.4% a year, so the covered calls did about as well as holding fewer shares, a difference that could simply be chance."
cover:
  image: /assets/images/articles/covered-call-returns/cover.jpg
  alt: "A painting of workers on wooden ladders picking olives from two large olive trees on a dry, sunlit field, with a white farmhouse and the sea in the distance."
  credit: "Olive Harvest, Francesco Lojacono, before 1915, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Francesco_Lojacono_Olive_harvest.jpg"
  position: "50% 45%"
  creator: "Francesco Lojacono"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put into the S&P 500 in January 1990 grew to about $42 by December 2025, with dividends reinvested. The same dollar with a call sold on it every month, which hands over whatever the index gains above 102% of its level that day, grew to about $28.

Did the cash from selling those calls make up for the gains they gave away? Over the 36 years it fell a little short. The calls brought in about 11% of the value of the index a year and gave up about 13%, so the covered calls returned 9.7% a year against 10.9%, with smaller swings. That is what the textbook expects: whoever sells the upside of a share takes less risk and should expect less return, and the premium is what the buyer of the call pays for that promise. It isn't extra yield on top of the index. The test uses the S&P 500 and Cboe's indices of covered calls at traded prices from 1990 to 2025, set against a mix of shares and Treasury bills with the same risk.

## Covered Calls Earned Less, With Smaller Swings

A call on the S&P 500 is the right to buy the index at a set price, the strike, until the call expires. Holding the shares and selling a call on them is a covered call, also called a buy-write: the seller keeps the premium, and above the strike every further gain goes to the buyer of the call. The oldest story about an option, Aristotle's of Thales of Miletus, is about a buyer: in winter Thales paid the owners of the olive presses small deposits for the use of their presses at harvest time, and when the large harvest came he rented them out at his own price.[^thales] The press owners had sold their upside for a small, certain sum. In 1978 Robert Merton, Myron Scholes and Mathew Gladstein simulated the returns and risks of portfolios that combine shares with calls,[^msg] and in 2002 Cboe launched an index of the strategy on the S&P 500, the BXM, with a paper by Robert Whaley on its return and risk.[^whaley]

Cboe's S&P 500 2% OTM BuyWrite Index, the BXY, sells a one-month call about 2% above the index on each monthly option expiry, at the prices the calls traded at, and reinvests the premium. Over 36 years it ended well behind the index:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
shares = toolkit.get_historical_data()["Close"]
shares.index = pd.to_datetime(shares.index.astype(str))

# Cboe's covered call indices: calls 2% above the index (BXY) and at the index (BXM)
economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
covered_calls = economics.get_cboe_strategy_index(index=["BXY", "BXM"])
covered_calls.index = pd.to_datetime(covered_calls.index.astype(str))

# the monthly expiry: the last trading day on or before the third Friday
data = pd.concat([shares.rename("S&P 500"), covered_calls], axis=1).ffill().dropna(subset=["S&P 500", "BXY"])
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

growth = rolls[["S&P 500", "BXY"]] / rolls[["S&P 500", "BXY"]].iloc[0]
returns = rolls.pct_change().dropna(how="all")
print(growth.tail())
print((1 + returns[["S&P 500", "BXY"]]).prod() ** (12 / len(returns)) - 1)
print(returns.std() * 12 ** 0.5)
```
{% endcapture %}
{% include ft-chart.html id="cvc-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the S&P 500 with dividends and in Cboe's covered call indices, 1990 to 2025" code=code_growth mcp="Using the S&P 500 total return index ^SP500TR and Cboe's S&P 500 2 percent OTM BuyWrite Index BXY from January 1990 to December 2025, measured on each monthly option expiry, what did 1 dollar grow to in each, what was the compounded return per year and how volatile were the monthly returns?" %}

**With the calls $1 grew to about $28, against about $42 without them: 9.7% a year against 10.9%.** The covered calls were also calmer. Their volatility, how widely the monthly return swings around its average, was about 13% a year against about 17% for the index.

The path there wasn't even. For most of the first 18 years the covered calls kept up with the index or ran ahead of it, and at the end of 2007 they were ahead, about $7 against $6. The whole shortfall came from 2008 on, mostly in the long rise after the crisis, when the calls kept handing over the gains. Less risk for less return is still the trade the textbook describes. The second tab shows Cboe's at-the-money index, the BXM, from 2002, the first year of its daily history: selling the call right at the index gave up more of the gains, and the gap to the S&P 500 grew to about 4 points a year. Whether 1.2 points a year was a fair price for the calmer ride depends on what the same calm would have cost another way, which the comparison with shares and Treasury bills further on answers.

## The Gains Given Up Were Larger Than the Premiums

A covered call earns the index, plus the premiums, minus whatever the index ends above the strike. The premiums can be backed out of Cboe's index, and the gains given up follow from the index itself. The premiums came in every month, the gains given up in fewer but larger amounts:

{% capture code_income %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

prices = {}
for ticker in ["^GSPC", "^SP500TR"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
bxy = economics.get_cboe_strategy_index(index="BXY")
bxy.index = pd.to_datetime(bxy.index.astype(str))

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"], "BXY": bxy}).ffill().dropna()
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

# what the index ended above the strike, and the premium that BXY's return implies
given_up = (np.maximum(rolls["index"].shift(-1) - 1.02 * rolls["index"], 0) / rolls["index"]).iloc[:-1]
shares = (rolls["total_return"].shift(-1) / rolls["total_return"]).iloc[:-1]
covered = (rolls["BXY"].shift(-1) / rolls["BXY"]).iloc[:-1]
premium = 1 - (shares - given_up) / covered

flows = pd.DataFrame({"Premiums received": premium.values, "Gains given up": given_up.values}, index=rolls.index[1:])
print(flows.groupby(flows.index.year).sum())
print(flows.mean() * 12, flows["Premiums received"].median())
```
{% endcapture %}
{% include ft-chart.html id="cvc-income" src="/assets/data/article-charts.json" label="Premiums received and gains given up by covered calls 2 percent above the S&P 500, per year, 1990 to 2025" code=code_income mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR and Cboe's S&P 500 2 percent OTM BuyWrite Index BXY from January 1990 to December 2025, on each monthly option expiry, how much did the index end above 102 percent of its level a month earlier, and what premium does the return of BXY imply? Sum both per year as a share of the index." %}

**The calls brought in about 11% of the index a year and gave up about 13%.** In a typical month the premium was about 0.7% of the portfolio. Paid every month, that looks like a generous income. But the index rose past the strike in about two of every five months, and in two of every three years the gains given up were the larger of the two.

The year 2020 shows how this works. The premiums were high that year, because options were dear after the crash of March, when the pandemic reached the markets. The rebound that followed was faster still, and the calls handed over almost twice what they had brought in. That is what the word 'income' leaves out, since the cash paid for gains that would otherwise have gone to the portfolio.

## Good Months Were Cut, Bad Months Barely Cushioned

The two sides of a covered call aren't the same size. A premium of under 1% softens a bad month by under 1%, while a strike 2% above the index cuts off everything beyond it in a good month. Sorting the 431 months from the worst for the S&P 500 to the best makes the difference plain:

{% capture code_shape %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
shares = toolkit.get_historical_data()["Close"]
shares.index = pd.to_datetime(shares.index.astype(str))

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
bxy = economics.get_cboe_strategy_index(index="BXY")
bxy.index = pd.to_datetime(bxy.index.astype(str))

data = pd.DataFrame({"S&P 500": shares, "Covered calls": bxy}).ffill().dropna()
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
returns = data.loc[[data.index[data.index <= day][-1] for day in fridays]].pct_change().dropna()

# the average month in each fifth, sorted on the index, and the fall from the previous high
fifths = pd.qcut(returns["S&P 500"], 5, labels=["Worst fifth", "Second", "Middle", "Fourth", "Best fifth"])
print(returns.groupby(fifths).mean())
wealth = (1 + returns).cumprod()
drawdown = wealth / wealth.cummax() - 1
print(drawdown.min(), drawdown.loc["2020-02":"2020-04"].min())
```
{% endcapture %}
{% include ft-chart.html id="cvc-shape" src="/assets/data/article-charts.json" label="Average monthly return of the S&P 500 and of covered calls 2 percent above it, by fifth of the months, and the fall from the previous high, 1990 to 2025" code=code_shape mcp="Using the S&P 500 total return index ^SP500TR and Cboe's S&P 500 2 percent OTM BuyWrite Index BXY from January 1990 to December 2025, measured on each monthly option expiry, sort the months into fifths on the return of the S&P 500. What was the average return of each in every fifth, and what was the largest fall from a previous high of each?" %}

**In the best fifth of months the index rose about 6.7% on average and the covered calls about 3.8%, while in the worst fifth they fell about 5.7% and 4.8%.** The calls took almost half of the best months and gave back less than a point in the worst.

The same shows in the falls from a previous high, in the second tab. In early 2020, when the pandemic reached the markets, the S&P 500 fell about 31% from its high and the covered calls about 29%. The crash came within weeks, and a month's premium did little against it. In the slower falls the covered calls lost clearly less than the index, because a premium came in every month of the slide: about 39% against 48% in the crisis of 2008, when Lehman Brothers failed. That gap is about what holding a fifth less in shares gives, which is the comparison that matters next.

## Holding Fewer Shares Did About as Well

Set against the index alone, any strategy with less risk looks like it costs money, because part of the lost return is simply the lower risk. The fair benchmark is a portfolio with the same risk bought another way. Holding about 78% in the S&P 500 and 22% in Treasury bills gives monthly returns that swing as widely as those of the covered calls:

{% capture code_check %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

prices = {}
for ticker in ["^SP500TR", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
bxy = economics.get_cboe_strategy_index(index="BXY")
bxy.index = pd.to_datetime(bxy.index.astype(str))

data = pd.DataFrame({"shares": prices["^SP500TR"], "bill": prices["^IRX"] / 100, "covered_calls": bxy}).ffill().dropna()
fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("1990-01", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
returns = pd.DataFrame({
    "Shares": rolls["shares"].pct_change().shift(-1),
    "Covered calls": rolls["covered_calls"].pct_change().shift(-1),
    "Bills": (1 + rolls["bill"]) ** years - 1,
}).dropna()
returns.index = rolls.index[1:]

# shares and Treasury bills mixed so that the monthly returns swing as widely as the covered calls
weight = returns["Covered calls"].std() / returns["Shares"].std()
returns["Shares and bills"] = weight * returns["Shares"] + (1 - weight) * returns["Bills"]

for start, end in [("1990", "2025"), ("1990", "2001"), ("2002", "2025")]:
    part = returns.loc[start:end]
    print(start, end, ((1 + part).prod() ** (12 / len(part)) - 1).round(4).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="cvc-check" src="/assets/data/article-charts.json" label="Growth of 1 dollar in covered calls 2 percent above the S&P 500 and in a mix of shares and Treasury bills with the same swings, 1990 to 2025" code=code_check mcp="From January 1990 to December 2025, measured on each monthly option expiry, what was the compounded return per year of Cboe's S&P 500 2 percent OTM BuyWrite Index BXY, and of a mix of 78 percent S&P 500 total return ^SP500TR and 22 percent 13-week Treasury bills ^IRX rebalanced each month, over the whole period, 1990 to 2001 and 2002 to 2025?" %}

**The mix of shares and bills earned about 9.4% a year, against 9.7% for the covered calls, a difference that could simply be chance.** For the same risk, selling calls did about as well as holding fewer shares. The risk wasn't the same kind, though. In the slow falls the two lost about as much, but in the fast crash of early 2020 the mix fell about 24% against 29% for the covered calls.

The result also depends on when the test starts. Until 2001 the covered calls were about 2 points a year ahead of the mix, with the full return of the index at less risk. Those early years are calculated back, since Cboe only launched this index in 2009; the at-the-money version launched in 2002, the year Whaley's paper came out. From 2002 to 2025 the covered calls were about 0.4 points a year behind the mix. Neither gap is large enough to rule out chance. Roni Israelov and Lars Nielsen describe a covered call as shares plus a short position in volatility, plus a timing effect that adds exposure to the market after it falls and removes it after it rises, which they found adds risk without a reward.[^in15]

## Priced at the VIX, the Backtest Beats the Market

The first trap is the backtest itself. Many tests of option strategies price the options with the Black-Scholes formula at the VIX, the volatility that S&P 500 options price in for the coming 30 days, because traded option prices are hard to get. For covered calls that flatters the result by a wide margin:

{% capture code_model %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit
from financetoolkit.options.pricing import black_scholes_model

prices = {}
for ticker in ["^GSPC", "^SP500TR", "^VIX", "^IRX"]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-01-02", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
    close = toolkit.get_historical_data()["Close"]
    close.index = pd.to_datetime(close.index.astype(str))
    prices[ticker] = close

economics = Economics(start_date="2002-01-01", end_date="2025-12-31")
bxm = economics.get_cboe_strategy_index(index="BXM")
bxm.index = pd.to_datetime(bxm.index.astype(str))

data = pd.DataFrame({"index": prices["^GSPC"], "total_return": prices["^SP500TR"]}).dropna()
data["vix"] = (prices["^VIX"] / 100).reindex(data.index).ffill()
data["bill"] = (prices["^IRX"] / 100).reindex(data.index).ffill()
data["dividend_yield"] = (np.log(data["total_return"]).diff(252) - np.log(data["index"]).diff(252)).clip(lower=0)
data["BXM"] = bxm.reindex(data.index).ffill()
data = data.loc["2002-04-01":]

fridays = [pd.Timestamp(m.year, m.month, 1) for m in pd.period_range("2002-04", "2025-12", freq="M")]
fridays = [day + pd.Timedelta(days=(4 - day.weekday()) % 7 + 14) for day in fridays]
rolls = data.loc[[data.index[data.index <= day][-1] for day in fridays]]

# a one-month call at the index, sold at the price Black-Scholes gives at the VIX
years = pd.Series(rolls.index, index=rolls.index).diff().shift(-1).dt.days / 365
call = black_scholes_model.get_black_scholes(rolls["index"], rolls["index"], np.log(1 + rolls["bill"]), rolls["vix"], years.fillna(30 / 365), rolls["dividend_yield"], put_option=False)
given_up = np.maximum(rolls["index"].shift(-1) - rolls["index"], 0)
shares = rolls["total_return"].shift(-1) / rolls["total_return"]

returns = pd.DataFrame({
    "S&P 500": shares - 1,
    "Calls priced at the VIX": (shares * rolls["index"] - given_up) / (rolls["index"] - call) - 1,
    "Calls at traded prices (BXM)": rolls["BXM"].pct_change().shift(-1),
}).dropna()

print((1 + returns).cumprod().tail())
print((1 + returns).prod() ** (12 / len(returns)) - 1)
```
{% endcapture %}
{% include ft-chart.html id="cvc-model" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the S&P 500 and in covered calls at the index, priced at the VIX and at traded prices, 2002 to 2025" code=code_model mcp="Using the daily closes of the S&P 500 ^GSPC, the S&P 500 total return index ^SP500TR, the VIX ^VIX and the 13-week Treasury bill rate ^IRX from April 2002 to December 2025, price a one-month call with a strike at the S&P 500 with Black-Scholes at the VIX on each monthly option expiry. What would 1 dollar have grown to holding the index with dividends and selling these calls, against Cboe's S&P 500 BuyWrite Index BXM over the same dates?" %}

**Priced at the VIX, calls sold at the index returned about 11.3% a year from 2002 to 2025, more than the S&P 500.** Cboe's index of the same calls at traded prices returned 6.0%, and the index itself 10.0%. The VIX averages the prices of options at many strikes, including the puts below the index that investors pay up for as crash insurance. Calls at and above the index trade at a lower implied volatility than that. The model only comes close to Cboe's index with the volatility set 3 to 4 points below the VIX. For puts below the index the same shortcut errs the other way and makes them look cheaper than they were, as in [the cost of protective puts](/articles/protective-put-cost).

The second trap is the word income. A fund that pays out its premiums every month shows a high payout, but as the second section showed, the premiums were paid for gains the fund gave away. Israelov and Nielsen list this among the myths about covered calls: a covered call only earns more to the extent that it sells something mispriced or something that carries a risk premium.[^in14] For covered calls that is volatility, since options on the S&P 500 have mostly been priced for more volatility than followed, as in [the VIX and future volatility](/articles/variance-risk-premium). That gap is the part of the premium a seller really earns.

The third trap is the measure of risk. Volatility counts a missed rally the same as a loss, so a strategy that removes the best months looks calmer than its falls are. Measured by its worst fall, the covered calls were about as risky as the mix of shares and bills, and in a fast crash riskier.

## What This Means for an Income Mandate

The textbook holds up. Selling calls on the S&P 500 lowered the swings of the portfolio and its return with them: 9.7% a year against 10.9% from 1990 to 2025, at about three quarters of the volatility. Selling calls is a way to hold less equity risk, paid for by giving up the best months.

For a professional the comparison that matters is with the plain way to the same risk. Over the full 36 years the covered calls did about as well as holding about a fifth less in shares, ahead before 2002 and a little behind after it, and both could be chance. Where they differ is the shape of the risk. The covered calls gave away the best months and kept most of a fast crash, where fewer shares took a little off every month. So a covered call mandate is best judged against a lower equity weight, with traded option prices rather than the VIX, and on its falls rather than only its volatility. The premium a seller can expect to earn is the gap between the volatility options price in and the volatility that follows, which is worth checking before calling the payout a yield.

[^thales]: [Aristotle, Politics, Book 1, 1259a, translated by H. Rackham (Perseus Digital Library)](https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0058%3Abook%3D1%3Asection%3D1259a){:target="_blank"}
[^msg]: [Robert C. Merton, Myron S. Scholes and Mathew L. Gladstein, The Returns and Risk of Alternative Call Option Portfolio Investment Strategies, Journal of Business, 1978](https://doi.org/10.1086/295995){:target="_blank"}
[^whaley]: [Robert E. Whaley, Return and Risk of CBOE Buy Write Monthly Index, Journal of Derivatives, 2002](https://doi.org/10.3905/jod.2002.319194){:target="_blank"}
[^in15]: [Roni Israelov and Lars N. Nielsen, Covered Calls Uncovered, Financial Analysts Journal, 2015](https://doi.org/10.2469/faj.v71.n6.1){:target="_blank"}
[^in14]: [Roni Israelov and Lars N. Nielsen, Covered Call Strategies: One Fact and Eight Myths, Financial Analysts Journal, 2014](https://doi.org/10.2469/faj.v70.n6.3){:target="_blank"}
[^cboe]: [Cboe Global Indices, Cboe BuyWrite Indices: Methodology](https://cdn.cboe.com/api/global/us_indices/governance/BXM_Methodology.pdf){:target="_blank"}

### Data and method

**Source:** daily closes of the S&P 500 (^GSPC) and the S&P 500 Total Return index (^SP500TR) from S&P Dow Jones Indices, the Cboe Volatility Index (^VIX) and the 13-week Treasury bill rate (^IRX), all via Yahoo Finance, January 1990 to December 2025. Cboe's S&P 500 2% OTM BuyWrite Index (BXY) over the same dates, and its S&P 500 BuyWrite Index (BXM) from 22 March 2002, the start of Cboe's daily history of it.

**How the series is built:** both Cboe indices hold the S&P 500 with dividends and sell a one-month call on the index on the third Friday of each month and reinvest the premium.[^cboe] The call is priced at its average traded price in a window from 11:30 a.m. on the roll day, half an hour for BXY and, for BXM, half an hour from May 2004 and two hours from November 2010. BXM sells the listed call nearest at or above the index, BXY one about 2% above it. Cboe launched BXM in March 2002 and BXY in September 2009; their values before those dates are calculated back by Cboe. All returns here are measured from one roll date to the next (the last trading day on or before the third Friday), 431 months from 19 January 1990 to 19 December 2025, and 284 months from April 2002 for BXM.

**What I did to it:** the VIX and the bill rate are carried forward over days on which only the stock market traded. Returns per year are compounded over the months. The premiums and the gains given up are split out of BXY's monthly return with a strike of exactly 102% of the closing level on the roll date, so single months are rough and only the averages are used. The mix of shares and bills holds 78% in the total return index and 22% in Treasury bills, rebalanced each month, the share that gives it the same volatility of monthly returns as BXY over 1990 to 2025. The model in the last chart prices a call at the index with Black-Scholes at the VIX, the bill rate as a continuously compounded rate and the dividend yield of the past year (the total return index against the price index).

**Limits:** the Cboe indices have no commissions, taxes or fund fees, and a fund that follows them earns less. With 36 years of monthly returns the differences against the mix of shares and bills could simply be chance, over the whole period and in each half. The split at 2002 is one choice; the covered calls were also ahead of the mix from 1990 to 2007 and behind from 2008 to 2025.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the index, the VIX and the bill rate and prices each call with its Black-Scholes formula ([options docs](/projects/financetoolkit/docs/options)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** [Black-Scholes and the volatility smile](/articles/volatility-smile-skew), on why options at different strikes trade at different implied volatilities, the reason the VIX overprices calls at and above the index. Joshua D. Coval and Tyler Shumway, [Expected Option Returns](https://doi.org/10.1111/0022-1082.00352){:target="_blank"} (Journal of Finance, 2001), on why selling S&P 500 options earned more than their market risk alone would explain.

{% include ft-charts-script.html %}
