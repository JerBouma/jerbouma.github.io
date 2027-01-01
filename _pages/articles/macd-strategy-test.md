---
title: "MACD Crossovers Tested: Sold Before Crashes, Still Trailed"
seo_title: "MACD Crossover Strategy Tested on the S&P 500 Since 1928"
date: 2038-04-13 15:00:00 +0200
last_modified_at: 2038-04-13
permalink: /articles/macd-strategy-test
excerpt: "Holding US shares only while the MACD line was above its signal line earned 8.3% a year from 1928 to 2025, against 10% for holding them. Its lead over a fixed mix of shares and bills was gone from the 1990s."
description: "The MACD crossover tested on the S&P 500 from 1928 to 2025, after costs: it sat out Black Monday, but trailed a mix of shares and bills from the 1990s."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Gerald Appel's MACD turns two moving averages into a signal that is on almost every trading screen. A century of the S&P 500 shows what trading its crossovers was worth, and when that changed."
key_points:
  - "Holding US shares only while the MACD line was above its signal line earned 8.3% a year from 1928 to 2025 after costs, against 10.0% for holding them all the time."
  - "The rule had sold before Black Monday in 1987 and the pandemic crash of 2020, and lost less than 2% in each, while the market lost more than a fifth."
  - "Against a fixed mix of shares and bills its lead lasted through the 1980s. From the 1990s it was behind in every decade, even before costs."
cover:
  image: /assets/images/articles/macd-strategy-test/cover.jpg
  alt: "Impressionist painting of railway tracks running into a station under clouds of steam, with a round signal on a tall post and a railway worker in the foreground."
  credit: "Claude Monet, Train Tracks at the Saint-Lazare Station, 1877, Pola Museum of Art, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Claude_Monet_-_Train_Tracks_at_the_Saint-Lazare_Station.jpg"
  position: "50% 55%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Black Monday, 19 October 1987, the S&P 500 lost a fifth of its value in a single day. Someone who traded on the MACD, one of the most widely used trend signals, was already out. Its two lines had crossed downwards on 8 October, seven trading days earlier, and a rule that followed them lost less than 2% that October while the US stock market lost 23%.

Did it pay to trade on those crossings? Over almost a century it did not beat simply holding shares. From 1928 to 2025 the rule earned 8.3% a year after costs, against 10.0% for holding. It also spent half its time in Treasury bills, so the fairer yardstick is a fixed mix of shares and bills with the same average amount in shares. Against that mix the rule was ahead through the 1980s and behind it in every decade since. That fits two textbook ideas: holding fewer shares means less risk and a lower return, and a pattern in the prices of a large, cheap-to-trade market is hard to turn into a profit once it is well known.

Because so many traders watch the MACD, it matters whether its crossings carry information. I use the S&P 500's daily closes from 1928 and the return of the US stock market with dividends, with one-month Treasury bills as cash and a cost of 0.1% for each switch.

## The Rule Stepped Aside in the Fastest Crashes

Gerald Appel, an American money manager, developed the Moving Average Convergence Divergence in the late 1970s and later set out an advanced version of his method in a trading manual. The MACD line is the gap between a 12-day and a 26-day exponential moving average of the price, averages that give the most weight to the latest days. It rises while a trend gains speed. The signal line is a 9-day average of the MACD line, and the usual trading rule follows their crossings: in shares while the MACD line is above the signal line, out while it is below. The rule I test switches at the close of the day the lines cross, about 19 times a year, and holds shares half of the time. The crashes it avoided stand out:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the MACD line and the signal line of the S&P 500 (12, 26 and 9 days)
macd = toolkit.technicals.get_moving_average_convergence_divergence(close_column="Close").droplevel(1, axis=1)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(macd, days, delay=1):
    """1 while the MACD line closed above the signal line, earning from the close of that day."""
    above = (macd["MACD Line"] > macd["Signal Line"]).astype(float)
    return above.reindex(days).ffill().shift(delay)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


start = "1928-03-01"
held = position(macd, all_market.index).loc[start:]
market, bills = all_market.loc[start:], all_bills.loc[start:]
rule = follow(held, market, bills)

# a fixed mix with the same average share in the stock market
mix = held.mean() * market + (1 - held.mean()) * bills

returns = pd.DataFrame({"Held all the time": market, "MACD rule": rule, "Fixed mix": mix})
value = 100 * (1 + returns).cumprod()
fall_from_peak = value / value.cummax().clip(lower=100) - 1

falls = {"1929 to 1932": ("1929-09-03", "1932-06-01"), "October 1987": ("1987-10-01", "1987-10-30"), "2000 to 2002": ("2000-03-24", "2002-10-09"),
         "2007 to 2009": ("2007-10-09", "2009-03-09"), "Early 2020": ("2020-02-19", "2020-03-23"), "2022": ("2022-01-03", "2022-10-12")}
in_falls = pd.DataFrame({name: (1 + returns.loc[a:z]).prod() - 1 for name, (a, z) in falls.items()}).T
```
{% endcapture %}
{% include ft-chart.html id="mcx-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in the US stock market held all the time, with the MACD rule and in a fixed mix of shares and Treasury bills, the fall of each from its previous peak, and their returns in six large falls, March 1928 to December 2025" code=code_value mcp="What were the MACD line and the signal line of the S&P 500 ^GSPC on each trading day from 1 October to 20 October 1987, using the Close, and on which day did the MACD line cross below the signal line?" %}

**In the pandemic crash of early 2020 the rule lost less than 1%, while the US stock market lost a third.** From the autumn of 1929 to the summer of 1932 it lost about an eighth, while the market lost more than four fifths. It held shares on about half of those days, but it was out on most of the worst ones. The MACD reacts to a few weeks of prices, so in 1987 it sold a week before the slower [200-day moving average](/articles/200-day-moving-average) did.

The mix is the yardstick that matters here, because much of the rule's safety came simply from holding bills half of the time. A mix with half in shares lost about half as much as the market in 1987 and 2020, with no signal at all. In the long fall after the dot-com bubble, from 2000 to 2002, the rule did worse than that mix, about 30% against 25%. It kept buying back into short rallies and selling again lower down. At its worst the rule had lost 40%, from early 1999 to the summer of 2002, and it only got back to its earlier peak in 2013.

## Its Lead Over a Fixed Mix Ended in the 1990s

Over the whole century the rule earned about a percentage point a year more than the fixed mix, a difference that could simply be chance. That average hides two very different periods. Up to 1978, before Appel's MACD was widely known, the rule earned almost twice as much a year as the mix in the broad US market, far too much to be chance. What happened after that is easier to see decade by decade:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the MACD line and the signal line of the S&P 500 (12, 26 and 9 days)
macd = toolkit.technicals.get_moving_average_convergence_divergence(close_column="Close").droplevel(1, axis=1)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]

held = (macd["MACD Line"] > macd["Signal Line"]).astype(float).reindex(market.index).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def lead(held, market, bills, cost=0.001):
    """The rule's return per year minus a fixed mix with the same average share in shares."""
    mix = held.mean() * market + (1 - held.mean()) * bills
    return per_year(follow(held, market, bills, cost)) - per_year(mix)


decades = {"1928 to 1939": ("1928-03-01", "1939-12-31"), **{f"{d}s": (f"{d}-01-01", f"{d + 9}-12-31") for d in range(1940, 2020, 10)}, "2020 to 2025": ("2020-01-01", "2025-12-31")}
by_decade = pd.DataFrame({
    name: {"Before costs": lead(held[a:z], market[a:z], bills[a:z], 0), "After 0.1% a switch": lead(held[a:z], market[a:z], bills[a:z])}
    for name, (a, z) in decades.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="mcx-decades" src="/assets/data/article-charts.json" label="Return per year of the MACD rule minus a fixed mix of shares and Treasury bills, before and after the cost of each switch, by decade, March 1928 to December 2025" code=code_decades mcp="What was the yearly return of Kenneth French's US market factor plus the risk-free rate, and the risk-free rate itself, from 1928 to 2025?" %}

**The rule stayed ahead of the mix through the 1980s, and from the 1990s it was behind in every decade, even before costs.** From 1979 to 2025 as a whole it earned the same as the mix before costs, 8.7% a year. Costs then turned that tie into a shortfall of about two percentage points a year, because a rule that switches 19 times a year pays for every switch. That shortfall could still be chance, but the lead before costs was gone.

The break came about a decade after Appel developed the MACD. Those were the years in which index funds and index futures made it cheap to trade the whole market in one go, and in which anyone with a personal computer could calculate a moving average. That is my reading. The data shows when the lead went, not why.

## The Early Lead Needed a Trade at the Very Close

Before 1979 the US market as a whole tended to carry a day's move on into the next day. Many smaller shares traded only now and then, so their prices caught up with the news a day late, and a rule that follows the recent trend picks that up. That is the usual explanation. On paper the rule captures it best when it trades at the very close of the day the lines cross, which few people could do before index funds existed. Trading one day later, at the next close, took most of the early lead away:

{% capture code_timing %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the MACD line and the signal line of the S&P 500 (12, 26 and 9 days)
macd = toolkit.technicals.get_moving_average_convergence_divergence(close_column="Close").droplevel(1, axis=1)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
market, bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]

above = (macd["MACD Line"] > macd["Signal Line"]).astype(float).reindex(market.index).ffill()
at_close, day_later = above.shift(1), above.shift(2)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def lead(held, market, bills, cost=0.001):
    mix = held.mean() * market + (1 - held.mean()) * bills
    return per_year(follow(held, market, bills, cost)) - per_year(mix)


parts = {"1928 to 1978": slice("1928-03-01", "1978-12-31"), "1979 to 2025": slice("1979-01-01", "2025-12-31")}
by_timing = pd.DataFrame({
    name: {
        "At the close of the signal": per_year(follow(at_close[part], market[part], bills[part])),
        "One day later": per_year(follow(day_later[part], market[part], bills[part])),
        "Fixed mix": per_year(at_close[part].mean() * market[part] + (1 - at_close[part].mean()) * bills[part]),
    }
    for name, part in parts.items()
})
by_cost = pd.DataFrame({
    f"{cost:.2%}": {name: lead(at_close[part], market[part], bills[part], cost) for name, part in parts.items()}
    for cost in [step / 2000 for step in range(9)]
}).T

# the day-to-day carry-over of the market's moves
carry_over = {name: market[part].autocorr() for name, part in parts.items()}

# the same rule on the S&P 500's own price, without dividends, up to 1978
close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
index_return = close.pct_change().reindex(market.index).fillna(0)
early = parts["1928 to 1978"]
on_the_index = {
    "At the close of the signal": per_year(follow(at_close[early], index_return[early], bills[early])),
    "One day later": per_year(follow(day_later[early], index_return[early], bills[early])),
    "Fixed mix": per_year(at_close[early].mean() * index_return[early] + (1 - at_close[early].mean()) * bills[early]),
}
```
{% endcapture %}
{% include ft-chart.html id="mcx-timing" src="/assets/data/article-charts.json" label="Return per year of the MACD rule trading at the close of the signal and one day later, against a fixed mix, and its lead over the mix by the cost of a switch, 1928 to 1978 and 1979 to 2025" code=code_timing mcp="On which trading days of 2025 did the MACD of the S&P 500 ^GSPC cross its signal line, using the Close, and in which direction?" %}

**Up to 1978 the rule earned about 10% a year trading at the close of the signal, but only about 6% trading a day later, close to the 5.6% of the fixed mix.** That smaller lead could simply be chance. Traded on the S&P 500's own price, where this carry-over was much weaker, the rule's lead was smaller even at the close and could be chance, and one day later it fell behind the mix. The rule's edge was also thin against costs. Trading at the close it came out equal to the mix at about 0.3% a switch, and a day later at about 0.15%. Buying and selling a whole market's worth of shares cost far more than that before index funds and futures.

From 1979 neither version beat the mix, although a weaker carry-over lasted into the 1990s, so it can't be the whole story. From about 2000 the market's daily moves tended to partly reverse, as in the [short-term reversal](/articles/short-term-reversal) of single shares. For a rule that buys after a few good days, that is the worst case.

## Other Settings Gave the Same Answer

The first trap is the one day the rule is best known for. Black Monday alone was worth about a fifth of a percentage point a year against the mix from 1979. Without that one day, the tie before costs turns into a small shortfall. The rule's best-known day is what keeps it level with the mix since 1979.

The second trap is the setting. Appel's 12, 26 and 9 days are the standard, but they could have been picked to make the rule look good or bad. Other settings, and trading on the MACD line crossing zero, which is the same as the two averages crossing, give much the same result. Four other stock markets give a more mixed one:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# Kenneth French's daily US market return with dividends, and the Treasury bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
all_market, all_bills = factors["Mkt-RF"] + factors["RF"], factors["RF"]


def position(macd, days, line="Signal Line"):
    """1 while the MACD line closed above the signal line (or above zero), earning from the close of that day."""
    above = macd["MACD Line"] > (0 if line == "zero" else macd[line])
    return above.astype(float).reindex(days).ffill().shift(1)


def follow(held, market, bills, cost=0.001):
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def per_year(returns):
    days = (returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1
    return (1 + returns).prod() ** (365.25 / days) - 1


def lead(held, market, bills, cost=0.001):
    mix = held.mean() * market + (1 - held.mean()) * bills
    return per_year(follow(held, market, bills, cost)) - per_year(mix)


# other settings: the rule minus a fixed mix after 0.1% a switch
parts = {"1928 to 1978": slice("1928-03-01", "1978-12-31"), "1979 to 2025": slice("1979-01-01", "2025-12-31")}
settings = {}
for short, long, signal in ((12, 26, 9), (8, 17, 9), (5, 35, 5), (19, 39, 9)):
    macd = toolkit.technicals.get_moving_average_convergence_divergence(close_column="Close", short_window=short, long_window=long, signal_window=signal).droplevel(1, axis=1)
    for line, label in (("Signal Line", ""), ("zero", " zero")):
        held = position(macd, all_market.index, line)
        settings[f"{short}/{long}/{signal}{label}"] = {name: lead(held[part], all_market[part], all_bills[part]) for name, part in parts.items()}
settings = pd.DataFrame(settings).T

# Black Monday left out, from 1979, before costs
held = position(toolkit.technicals.get_moving_average_convergence_divergence(close_column="Close").droplevel(1, axis=1), all_market.index).loc["1979-01-01":]
keep = held.index != pd.Period("1987-10-19", freq="D")
without_black_monday = lead(held[keep], all_market.loc["1979-01-01":][keep], all_bills.loc["1979-01-01":][keep], 0)

# five markets from 1990, price returns in their own currency, cash without interest
markets = {}
for ticker in ("^GSPC", "^N225", "^FTSE", "^GDAXI", "^HSI"):
    index = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    price = index.get_historical_data(period="daily")["Close"].squeeze().dropna()
    macd = index.technicals.get_moving_average_convergence_divergence(close_column="Close").droplevel(1, axis=1).reindex(price.index)
    returns = price.pct_change().loc["1990-01-01":]
    held = position(macd, price.index).loc[returns.index]
    markets[ticker] = {"Before costs": lead(held, returns, returns * 0, 0), "After 0.1% a switch": lead(held, returns, returns * 0)}
markets = pd.DataFrame(markets).T
```
{% endcapture %}
{% include ft-chart.html id="mcx-checks" src="/assets/data/article-charts.json" label="Return of the MACD rule minus a fixed mix for four settings, trading on the signal line or on zero, and in five stock markets from 1990, to December 2025" code=code_checks mcp="What were the MACD line and the signal line of the Hang Seng ^HSI at the end of each month of 2025, using the Close?" %}

**All eight versions were ahead of the mix up to 1978 and behind it from 1979, after costs.** The fastest one, with 5- and 35-day averages, switched more than 30 times a year and did worst of all from 1979. The zero line trades less often, but it gave up its lead as well.

From 1990 the rule trailed the mix after costs in the United States, Britain and Germany, by three to four percentage points a year. In Japan it was about level, and in Hong Kong it was ahead by almost two points a year, a difference that could simply be chance.

## What This Means for a Trend Signal

I would read a MACD crossing as a description of the last few weeks and would not use it as a reason to trade a stock index in or out. On the US market its record after costs rests on the years before the 1990s, when the market's moves carried on from one day to the next and when trading the whole market was far more expensive than the backtest assumes.

The crashes it sidestepped are real, and for a fund that cannot afford a sudden fall of a fifth that may be worth something. But a fixed mix with fewer shares gave much of that protection without any signal, and it did better in the long, grinding fall of 2000 to 2002. The slower trend rules, such as the [200-day moving average](/articles/200-day-moving-average) and the [trend following](/articles/trend-following-history) of futures funds, have a different record, as they hold on to moves of months rather than weeks.

The research points the same way for moving average rules on the US market. [Brock, Lakonishok and LeBaron](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html){:target="_blank"} found that simple moving average rules worked on the Dow Jones Industrial Average from 1897 to 1986, and [Bessembinder and Chan](https://ideas.repec.org/a/fma/fmanag/bessembinder98.html){:target="_blank"} found that such rules did forecast prices, but not by enough to cover trading costs. On 60 years of the British FT30 index, [Chong and Ng](https://ideas.repec.org/a/taf/apeclt/v15y2008i14p1111-1114.html){:target="_blank"} found that MACD rules beat buying and holding in most cases, so the verdict is not the same for every market and period. What would change my mind is a period after 1990 in which the rule, trading a day after the crossing, beats a fixed mix after costs.

### Data and method

**Source:** daily closes of the S&P 500 and the index it grew out of, from December 1927, and of the Nikkei 225, FTSE 100, DAX and Hang Seng from January 1989, via Yahoo Finance. The returns of the US stock market and of one-month Treasury bills come from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}. All data runs to 31 December 2025.

**How the series is built:** the MACD line is the 12-day exponential moving average of the index's close minus the 26-day one, and the signal line is the 9-day exponential moving average of the MACD line, as Appel defined them. French's market return covers all US shares on the main exchanges, weighted by market value and with dividends. The other markets are price indices without dividends, in their own currency.

**What I did to it:** the rule is in the US stock market from the close of a day on which the MACD line of the S&P 500 closed above its signal line, and in Treasury bills from the close of a day on which it closed below. The version "one day later" switches at the next day's close. The test starts in March 1928, once the averages have settled. Each switch costs 0.1%, and the fixed mix holds the rule's average share in shares every day without costs. In the other markets the rule holds cash without interest when it is out. When I say that a difference could be chance, its t-value is below 2, and the values are in the notes of the charts.

**Limits:** returns are before taxes and inflation, and costs are the same in every year, although trading was far more expensive before index funds and futures. The signal is taken from the S&P 500 and applied to the whole US market. Before 1979 the broad market carried its daily moves over to the next day far more than the S&P 500 did, which flatters the early result. Appel's other uses of the MACD, such as divergences between the price and the line and the histogram, are not tested.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Moving Average Convergence Divergence](/projects/financetoolkit/docs/technicals/moving-average-convergence-divergence-macd) with other averages and settings. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Gerald Appel, [The Moving Average Convergence-Divergence Trading Method (Advanced Version)](https://openlibrary.org/works/OL6438358W){:target="_blank"} (Traders Press, 1985), his own description of the method. William Brock, Josef Lakonishok and Blake LeBaron, [Simple Technical Trading Rules and the Stochastic Properties of Stock Returns](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html){:target="_blank"} (Journal of Finance, 1992), the classic test of moving average rules on a century of the Dow. Hendrik Bessembinder and Kalok Chan, [Market Efficiency and the Returns to Technical Analysis](https://ideas.repec.org/a/fma/fmanag/bessembinder98.html){:target="_blank"} (Financial Management, 1998), on whether such rules survive trading costs.

{% include ft-charts-script.html %}
