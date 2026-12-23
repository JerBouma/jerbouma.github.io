---
title: "Does the 200-Day Moving Average Beat Holding Stocks?"
seo_title: "200-Day Moving Average Strategy: Tested Since 1928"
date: 2030-08-13 15:00:00 +0200
last_modified_at: 2028-01-20
permalink: /articles/200-day-moving-average
excerpt: "Selling US shares whenever they fell below their 200-day moving average roughly halved the worst fall since 1928. Over the whole period it added little return, and since 1987 it earned less than simply holding."
description: "The 200-day moving average strategy tested on US stocks from 1928 to 2025, after costs: it roughly halved the worst fall, but since 1987 it earned less than holding shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Sell when the index drops below its average of the past 200 days and buy when it is back above. The rule is simple and well known, and 97 years of data show what it can do for an investor and what it can't."
key_points:
  - "Over almost a century the rule earned about the same as holding US shares (the small difference could simply be chance), and since 1987 it earned less."
  - "It did lower the risk. Its worst fall was about half as deep, because the market swings far more when it trades below its average."
  - "Most of its lead over the whole period comes from a single exit during the Depression, from 1930 to 1932."
cover:
  image: /assets/images/articles/200-day-moving-average/cover.jpg
  alt: "Painting of a fisherman in a small rowing boat on a rough sea, resting on his oars and looking over his shoulder at a dark bank of fog near a distant ship."
  credit: "Winslow Homer, The Fog Warning, 1885, Museum of Fine Arts, Boston, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_Fog_Warning_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2008, the year Lehman Brothers failed, the US stock market lost 36%. An investor who sold whenever the S&P 500 was below its 200-day moving average, the average of its past 200 closing prices, sat in Treasury bills, which are short loans to the US government, all year and gained 2%. In the ten years after the crisis, though, the same investor earned only about half as much a year as someone who simply held shares.

Has it paid to step out when the market drops below its average? For the return it hardly has. From 1928 to 2025 the rule earned about the same as holding shares after costs (the small difference could simply be chance), and since 1987 it earned less. That fits the textbook: less risk usually comes with less return, and timing the market rarely adds any. What the rule did change is the risk, as its worst fall was about half as deep.

Many investors look at this average when they decide to cut risk, so it matters which of the two they get from it. The test holds the US stock market with dividends on days after the S&P 500 closed above its 200-day average, and one-month Treasury bills on the other days. Each switch costs 0.1%.

## The Rule Halved the Worst Fall but Added Little Return

Jeremy Siegel tested the 200-day average in his book *Stocks for the Long Run*, on the Dow Jones Industrial Average from 1886. Mebane Faber, who calls it the most cited long-term measure of trend, [sums up the result](https://mebfaber.com/wp-content/uploads/2016/05/SSRN-id962461.pdf){:target="_blank"}: after all costs, timing returned less than holding, but more for the amount of risk it took. The risk I look at first is the worst fall: the largest drop from an earlier high to a later low, which is what an investor who bought at the top would have sat through. From 1928 the rule kept its investors out of the worst of the Depression:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500 and its average of the past 200 closes
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
average = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(close, average, days):
    """1 the day after a close above the average, 0 the day after a close below it."""
    above = (close > average).astype(float).where(average.notna())
    return above.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-11-01"
held = position(close, average, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

# a fixed mix with the same average share in the stock market
mix = held.mean() * market + (1 - held.mean()) * bills

returns = pd.DataFrame({"Held all the time": market, "200-day rule": rule, "Fixed mix": mix})
value = 100 * (1 + returns).cumprod()
fall_from_peak = value / value.cummax() - 1

summary = pd.DataFrame({
    "Return per year": returns.apply(per_year),
    "Volatility": returns.std() * (len(returns) / 97.17) ** 0.5,
    "Largest fall": fall_from_peak.min(),
})
```
{% endcapture %}
{% include ft-chart.html id="dma-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held all the time, with the 200-day moving average rule and in a fixed mix of shares and Treasury bills, and the fall of each from its previous peak, November 1928 to December 2025" code=code_value mcp="Using Kenneth French's daily US market return and Treasury bill rate, what were the compound return per year, the volatility and the largest fall of the US stock market from November 1928 to December 2025, and of holding it only on days after the S&P 500 closed above its 200-day moving average, with Treasury bills on the other days?" %}

**The worst fall was 46% for the rule and 84% for holding.** The rule held shares on only two days in three, and holding fewer shares lowers the risk by itself, without any signal. A fairer comparison is therefore a fixed mix that always keeps two thirds in shares and a third in bills. That mix still lost more than two thirds of its value in the Depression, so the rule's smaller fall also came from the signal, and not only from holding fewer shares.

## It Helped Most in Long Falls

A moving average is slow by design. The 200-day one covers about ten months of prices, so the index has to fall for a while before the rule sells, and how much that matters depends on how long the fall lasts. Since 1928 the market lost more than a fifth of its value sixteen times:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500 and its average of the past 200 closes
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
average = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(close, average, days):
    """1 the day after a close above the average, 0 the day after a close below it."""
    above = (close > average).astype(float).where(average.notna())
    return above.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-11-01"
held = position(close, average, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

value = pd.DataFrame({"Market": market, "200-day rule": rule}).add(1).cumprod()
depth = value["Market"] / value["Market"].cummax() - 1

# every stretch between two records in which the market fell more than 20%
falls = {}
for _, spell in depth.groupby((depth == 0).cumsum()):
    if spell.min() < -0.2:
        peak, low = spell.index[0], spell.idxmin()
        falls[f"{peak} to {low}"] = value.loc[low] / value.loc[peak] - 1
falls = pd.DataFrame(falls).T
```
{% endcapture %}
{% include ft-chart.html id="dma-falls" src="/assets/data/article-charts.json" label="Return of the US stock market and of the 200-day moving average rule in sixteen falls of more than 20%, from the peak to the low, November 1928 to December 2025" code=code_falls mcp="What were the close and the 200-day moving average of the S&P 500 ^GSPC at the end of each month from January 2007 to December 2009, and in which months was the index below its average?" %}

**In the falls that took more than a year the market lost about half its value on average and the rule only 6%.** In the shorter falls the gap was smaller, but the rule lost less every time.

In early 2020, while the pandemic spread, the market fell by a third in five weeks and the rule by about half as much. It only bought back at the end of May, well after the low.

In October 1987 the rule was lucky. The index closed below its average on the Thursday before Black Monday, the day on which [the S&P 500 fell by a fifth](/articles/black-monday-1987). Had the signal come two trading days later, the rule would have taken the full loss.

## After 1986 the Signal Said Nothing About Returns

Can an average of old prices say anything about what comes next? In 1992 William Brock, Josef Lakonishok and Blake LeBaron tested simple rules like this one in [the Journal of Finance](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html){:target="_blank"}, on the Dow from 1897 to 1986, and found that returns after buy signals were higher, and swung less, than after sell signals. Their data ends in 1986, so the years since then are a fair test of what they found:

{% capture code_states %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500 and its average of the past 200 closes
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
average = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(close, average, days):
    """1 the day after a close above the average, 0 the day after a close below it."""
    above = (close > average).astype(float).where(average.notna())
    return above.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-11-01"
held = position(close, average, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

above = held == 1
parts = {"Up to 1986": slice(start, "1986-12-31"), "From 1987": slice("1987-01-01", "2025-12-31")}
average_return, volatility = {}, {}
for name, part in parts.items():
    daily, up = market.loc[part], above.loc[part]
    years = ((daily.index[-1].to_timestamp() - daily.index[0].to_timestamp()).days + 1) / 365.25
    days = len(daily) / years
    average_return[name] = {"Above": daily[up].mean() * days, "Below": daily[~up].mean() * days, "Bills": bills.loc[part].mean() * days}
    volatility[name] = {"Above": daily[up].std() * days**0.5, "Below": daily[~up].std() * days**0.5}

# the rule and holding, decade by decade
decades = [("1929", "1939"), *[(str(year), str(year + 9)) for year in range(1940, 2020, 10)], ("2020", "2025")]
by_decade = pd.DataFrame({
    f"{first} to {last}": {"Held all the time": per_year(market.loc[first:last]), "200-day rule": per_year(rule.loc[first:last])}
    for first, last in decades
}).T
```
{% endcapture %}
{% include ft-chart.html id="dma-states" src="/assets/data/article-charts.json" label="Average return and volatility of the US stock market on days after a close above or below the 200-day moving average, up to 1986 and from 1987, and the return of the rule by decade" code=code_states mcp="Using Kenneth French's daily US market return, what were the average return and the volatility per year on days after the S&P 500 closed above and below its 200-day moving average, from November 1928 to December 1986 and from January 1987 to December 2025?" %}

**Up to 1986 shares did far better on days above their average than below it, and since 1987 they have done equally well on both sides.** Before 1987 the gap was too large to be chance. Since then shares earned about 12% a year whether they were above or below the average, so an investor who stepped out missed as much return as on any other day.

Ryan Sullivan, Allan Timmermann and Halbert White saw the same in [a paper from 1999](https://econpapers.repec.org/RePEc:bla:jfinan:v:54:y:1999:i:5:p:1647-1691){:target="_blank"}: the best of almost 8,000 trading rules beat the market up to 1986, but not in the ten years after. The data can't say whether investors had learned the rule or trading had become cheaper.

What didn't change is that volatility, how much the market swings from day to day, was higher below the average. Since 1987 the market swung about twice as much below its average as above it. [Volatility comes in clusters](/articles/volatility-clustering-garch) and falling markets are restless ones, so a rule that sells after a fall avoids many of the wildest days, the good ones included. That is why it kept lowering the risk after it had stopped adding return.

## Seven in Ten Purchases Lost Money

The rule has a price that doesn't show in the yearly returns. Most of the time when the index crosses its average, it crosses back within days:

{% capture code_costs %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500 and its average of the past 200 closes
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
average = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(close, average, days):
    """1 the day after a close above the average, 0 the day after a close below it."""
    above = (close > average).astype(float).where(average.notna())
    return above.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-11-01"
held = position(close, average, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

# the same rule, but looking only at the last close of each month
month_end = close.groupby(close.index.asfreq("M")).tail(1).index
monthly = position(close.loc[month_end], average.loc[month_end], all_market.index).loc[start:]

costs = [step / 2000 for step in range(11)]
by_cost = pd.DataFrame({
    cost: {
        "Checked every day": per_year(follow(held, market, bills, cost)),
        "Checked at month-end": per_year(follow(monthly, market, bills, cost)),
        "Held all the time": per_year(market),
    }
    for cost in costs
}).T

# the result of every stay in the market, after 0.1% to buy and 0.1% to sell
stays = held.groupby((held.diff().fillna(0) != 0).cumsum())
trades = pd.Series([(1 + market[stay.index]).prod() * 0.999**2 - 1 for _, stay in stays if stay.iloc[0] == 1])
share_with_a_loss = (trades < 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="dma-costs" src="/assets/data/article-charts.json" label="Return per year of the 200-day moving average rule checked every day and at month-end, by the cost of a switch, against holding the US stock market, November 1928 to December 2025" code=code_costs mcp="What were the daily closes of the S&P 500 ^GSPC and its 200-day moving average in 2000, and how often did the index cross that average during the year?" %}

**Seven in ten of the rule's purchases ended in a loss.** Those losses were small, usually around 1%, and a few long rises paid for all of them. Someone who follows the rule has to accept being wrong most of the time, and in 2000, when the dot-com bubble burst, that meant a switch every two or three weeks.

At a cost of about 0.2% per switch the lead over holding is gone. Charles Jones estimated in [A Century of Stock Market Liquidity and Trading Costs](https://business.columbia.edu/faculty/research/century-stock-market-liquidity-and-trading-costs){:target="_blank"} that buying or selling shares on the New York Stock Exchange cost 0.84% on average from 1925 to 2000, and at that cost the rule would have fallen far behind holding. So the rule's results show what the signal was worth on paper, and hardly anyone could have earned it before index funds and futures made trading cheap.

Checking the average only at the end of each month, as Faber does, cut the number of switches to about a quarter for almost the same return. Its worst fall was slightly deeper, since a month is a long wait when prices drop quickly.

## One Exit in 1930 Carries the Whole Lead

The first trap is the starting year. In April 1930, half a year after the crash of 1929, the rule sold and stayed out until August 1932, while the market lost two thirds of its value. Had the rule stayed in shares that one time, it would have ended behind holding over the whole period. Measured from 1940 it is behind holding as well, but its worst fall was less than half as deep, so the lower risk doesn't depend on the Depression.

The second trap is the choice of 200 days and of the US market, which could both have been picked because they worked:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the S&P 500 and its average of the past 200 closes
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
average = toolkit.technicals.get_moving_average(window=200, close_column="Close").squeeze()

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(close, average, days):
    """1 the day after a close above the average, 0 the day after a close below it."""
    above = (close > average).astype(float).where(average.notna())
    return above.reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-11-01"
held = position(close, average, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

# other lengths of the average, as the lead of the rule over holding
parts = {"Up to 1986": slice("1929-05-01", "1986-12-31"), "From 1987": slice("1987-01-01", "2025-12-31")}
windows = {}
for window in (50, 100, 150, 200, 250, 300):
    other = position(close, close.rolling(window).mean(), all_market.index)
    windows[window] = {
        name: per_year(follow(other.loc[part], all_market.loc[part], all_bills.loc[part])) - per_year(all_market.loc[part])
        for name, part in parts.items()
    }
windows = pd.DataFrame(windows).T

# three other markets in US dollars, each with the 200-day average of its own value
since = "1991-07-01"
markets = {}
markets["United States"] = {
    "Held all the time": per_year(market.loc[since:]),
    "200-day rule": per_year(follow(held.loc[since:], market.loc[since:], bills.loc[since:])),
}
for region in ("Europe", "Japan", "Asia Pacific ex Japan"):
    data = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], region=region).loc[:"2025-12-31"]
    total = data["Mkt-RF"] + data["RF"]
    value = (1 + total).cumprod()
    there = position(value, value.rolling(200).mean(), total.index).loc[since:]
    followed = follow(there, total.loc[since:], data["RF"].loc[since:])
    markets[region] = {"Held all the time": per_year(total.loc[since:]), "200-day rule": per_year(followed)}
markets = pd.DataFrame(markets).T

# the rule without its one exit from April 1930 to August 1932
stayed = held.copy()
stayed.loc["1930-04-25":"1932-08-08"] = 1
without_that_exit = per_year(follow(stayed, market, bills))
```
{% endcapture %}
{% include ft-chart.html id="dma-checks" src="/assets/data/article-charts.json" label="Lead of the moving average rule over holding the US stock market for averages of 50 to 300 days, and the return and largest fall of the 200-day rule in the United States, Europe, Japan and Asia Pacific ex Japan, to December 2025" code=code_checks mcp="What were the daily closes of the Nikkei 225 ^N225 and its 200-day moving average from January 2015 to December 2016, and how often did the index cross that average?" %}

**Since 1987 every average between 50 and 300 days earned less than holding, and before then every one of them earned more.** So neither the early gain nor its disappearance depends on the choice of 200 days.

Outside the United States the record is mixed. From 1991 to 2025 the rule came out ahead in the Asian and Pacific markets outside Japan and slightly behind in Europe. In Japan, where shares moved sideways for decades after [the bubble of the 1980s](/articles/japan-bubble-economy-1989), it kept switching, earned less than holding and fell about as far at its worst. A market that goes nowhere with a lot of movement is the worst case for a moving average, and you only know afterwards that you were in one.

## What This Means for a Drawdown Limit

I would treat the 200-day average as a way to limit losses and would not count on any extra return from it in a plan. Since 1987 it earned about two percentage points a year less than holding shares. It did about as well as the fixed mix with two thirds in shares, which needs no signal, and its worst fall was much smaller. For a fund that gets into trouble at a loss of 30% or 40%, giving up return for that protection can be a fair price. Someone who can sit out a fall has much less use for it.

The protection is also not something to count on in a stress test. It depends on a fall that takes its time, and a drop like the one of October 1987 can come before the signal. Next to that it needs someone who keeps following it through a decade like the 2010s, when it earned about half as much a year as holding did.

What would change my mind is seeing the gap in returns above and below the average come back in new data. The difference in how much the market swings has been there both before and after 1987, and that is the part I would build on.

### Data and method

**Source:** daily closes of the S&P 500 and the index it grew out of, from December 1927, via Yahoo Finance. The returns of the US stock market, Treasury bills and the three other markets come from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The signal uses the price of the S&P 500, as investors do. With the 200-day average of French's own market value as the signal, dividends included, the rule returns 10.6% a year. The other markets are in US dollars and use the average of their own value.

**What I did to it:** a close above the average means shares on the next trading day, and a close at or below it means Treasury bills. The test starts in November 1928, after the first 200 closes. Until 1952 the exchange also traded on Saturdays, which the index data leaves out, so the last signal is kept on those days. Acting one day later lowers the return to 10.0% a year. A version that only switches when the index is 1% above or below its average returns 10.4% with 250 switches. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes, which would hurt the rule more because it sells often, and before inflation. Costs are the same in every year. The daily bill rate in French's file is rounded, which changes the returns by at most 0.1 points a year. From 1987 the rule still earned more per unit of market risk than holding, but that advantage could also be chance, with a t-value of 1.9.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [moving average](/projects/financetoolkit/docs/technicals/moving-average) in many variants. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** William Brock, Josef Lakonishok and Blake LeBaron, [Simple Technical Trading Rules and the Stochastic Properties of Stock Returns](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html){:target="_blank"} (Journal of Finance, 1992), the test up to 1986. Ryan Sullivan, Allan Timmermann and Halbert White, [Data-Snooping, Technical Trading Rule Performance, and the Bootstrap](https://econpapers.repec.org/RePEc:bla:jfinan:v:54:y:1999:i:5:p:1647-1691){:target="_blank"} (Journal of Finance, 1999), on what is left after counting all the rules that were tried. Mebane Faber, [A Quantitative Approach to Tactical Asset Allocation](https://mebfaber.com/wp-content/uploads/2016/05/SSRN-id962461.pdf){:target="_blank"} (Journal of Wealth Management, 2007, updated in 2013), on the monthly version for several asset classes.

{% include ft-charts-script.html %}
