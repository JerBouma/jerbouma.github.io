---
title: "The Carry Trade: 3.6% a Year, All of It From Interest"
seo_title: "Currency Carry Trade Returns Since 1990: Interest and Crashes"
date: 2029-04-17 15:00:00 +0200
last_modified_at: 2027-08-12
permalink: /articles/currency-carry-trade-returns
excerpt: "Buying the major currencies with the highest interest rates and borrowing those with the lowest made 3.6% a year from 1990 to 2025, all of it from interest. Most of it was earned before 2008, and October 2008 alone took away almost 16%."
description: "Currency carry trade returns tested on ten major currencies: 3.6% a year since 1990, all of it from interest, with sharp crashes such as October 2008 and hardly any return since then."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Theory says a currency with a high interest rate should fall by enough to cancel the interest. For the major currencies it didn't, until October 2008, when the high-rate currencies fell together."
key_points:
  - "Buying the three major currencies with the highest interest rates and borrowing the three with the lowest made 3.6% a year from 1990 to 2025. All of it came from the interest, and the exchange rates added nothing."
  - "The losses came in a few months. From 2007 to early 2009 the trade lost about a third of its value, which wiped out more than six years of interest."
  - "Since 2008 it has made so little that it could simply be chance, because the interest gap halved and the exchange rates turned against it."
cover:
  image: /assets/images/articles/currency-carry-trade-returns/cover.jpg
  alt: "Painting of an old man with glasses who studies a coin by candlelight, surrounded by piles of papers and account books."
  credit: "The Parable of the Rich Fool, also known as The Money Changer, Rembrandt, 1627, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Rembrandt_-_The_Parable_of_the_Rich_Fool.jpg"
  position: "50% 40%"
  creator: "Rembrandt van Rijn"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In October 2008 a well-known currency trade, the carry trade, lost almost 16% in a single month. It buys the three major currencies with the highest interest rates, with money borrowed in the three with the lowest, and until then it had made more than 5% a year since 1990.

Does the carry trade pay? Over the 36 years to the end of 2025 it did, with 3.6% a year, and all of that came from the interest. Theory says that changes in exchange rates should take the interest away again, and for the major currencies they hardly did. The return came with sharp crashes, though, and most of it was earned before 2008. This matters beyond hedge funds, because anyone who holds foreign bonds without a currency hedge (protection against exchange rate moves) has a similar position. I use the policy rates (the interest rates set by central banks) and exchange rates of the Bank for International Settlements (BIS) for ten major currencies from 1990 to 2025, and for 14 emerging and smaller ones from 2000.

## The Interest Was the Whole Return

The trade is simple. At the end of each month I rank the ten currencies by the interest rate their central bank sets, buy the top three and borrow the bottom three, in equal parts. After a month the result is the interest gap plus or minus the change in the exchange rates. What $1 became with both parts, and with the exchange rates alone:

{% capture code_total %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
rates = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
fx.index, rates.index = fx.index.astype(str), rates.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, rates = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx, rates))
rates["Germany"] = rates["Germany"].where(rates.index < "1999-01", rates["Euro Area"])

major = [
    "Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand", "United States",
]


def places(known, ascending, n=3):
    """1/n in each of the first n currencies; currencies with the same rate share a place."""
    first = known.rank(axis=1, ascending=ascending, method="min")
    size = known.rank(axis=1, ascending=ascending, method="max") - first + 1
    return ((n + 1 - first) / size).clip(0, 1).fillna(0) / n


def carry_trade(currencies, start="1990-01", n=3):
    """Monthly result of buying the highest rates of the month before and borrowing the lowest."""
    known = rates[currencies].shift(1).loc[start:"2025-12"]
    weights = places(known, False, n) - places(known, True, n)
    spot = (fx[currencies].shift(1) / fx[currencies] - 1).loc[start:"2025-12"]
    return pd.DataFrame({
        "Total": (weights * ((1 + spot) * (1 + known / 12) - 1)).sum(axis=1),
        "Exchange rates": (weights * spot).sum(axis=1),
        "Interest": (weights * known / 12).sum(axis=1),
    })


trade = carry_trade(major)

# value of $1 from the end of 1989, with and without interest, and the result per calendar year
value = (1 + trade[["Total", "Exchange rates"]]).cumprod()
per_year = value.iloc[-1] ** (1 / 36) - 1
years = (1 + trade["Total"]).groupby(trade.index.str[:4]).prod() - 1
average_interest = trade["Interest"].mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="cct-total" src="/assets/data/article-charts.json" label="Value of $1 in the carry trade in ten major currencies with and without interest, and its result per year, 1990 to 2025" code=code_total mcp="According to the daily data of the Bank for International Settlements, what were the central bank policy rates of New Zealand, Australia, Switzerland and the United States at the end of each year from 1989 to 2025?" %}

**One dollar became about $3.60 with the interest and slightly less than $1 without it.** The high-rate currencies paid about 3.7% a year more interest than the low-rate ones, and the exchange rates took almost none of that back.

Economists expect something else, a rule called uncovered interest parity. If a bank in New Zealand pays 5% and one in Japan pays nothing, the New Zealand dollar should lose about 5% a year against the yen, or everybody would move their money there. By that rule the trade makes nothing on average. A return of 3.6% a year over 36 years is too large to be chance, so it needs an explanation.

## High-Rate Currencies Didn't Fall by Enough

The rule can be checked one currency at a time. Each one's interest rate compared with the US rate, next to how its value in dollars changed per year:

{% capture code_currencies %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
rates = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
fx.index, rates.index = fx.index.astype(str), rates.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, rates = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx, rates))
rates["Germany"] = rates["Germany"].where(rates.index < "1999-01", rates["Euro Area"])

major = [
    "Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand", "United States",
]

# average gap with the US rate, and the change per year of each currency in US dollars
known = rates[major].shift(1).loc["1990-01":"2025-12"]
table = pd.DataFrame({
    "Gap with US rate": known.mean() - known["United States"].mean(),
    "Change in dollars": (fx.loc["1989-12", major] / fx.loc["2025-12", major]) ** (1 / 36) - 1,
}).drop("United States")
table = table.sort_values("Gap with US rate")
```
{% endcapture %}
{% include ft-chart.html id="cct-currencies" src="/assets/data/article-charts.json" label="Average policy rate above the US rate and yearly change against the US dollar of nine currencies, 1990 to 2025" code=code_currencies mcp="What were the exchange rates of Japan, Switzerland, the United Kingdom, Australia and New Zealand per US dollar at the end of 1989 and at the end of 2025, according to the Bank for International Settlements?" %}

Take the two extremes. The yen paid about 2 percentage points less interest than the dollar, so by the rule it should have gained about 2% a year against it. The New Zealand dollar paid about 2 points more and should have lost that much. **Both ended 36 years almost where they started against the dollar.**

The rule did work for some currencies. The Swiss franc paid less interest than the dollar and rose by even more than that gap, so borrowing in francs ended up more expensive than borrowing in dollars. The trade lives off the places where the rule failed, and most of the time it borrowed yen and bought New Zealand dollars.

## The Losses Came in a Few Months

Why would such a gain be left on the table for decades? The best known answer is from Markus Brunnermeier, Stefan Nagel and Lasse Pedersen, who wrote in 2008 that [carry traders are subject to crash risk](https://www.fmg.ac.uk/sites/default/files/2020-08/M-Brunnermeier.pdf){:target="_blank"}. Traders say that these exchange rates go up by the stairs and down by the elevator. The positions are paid for with borrowed money, so a loss forces traders to sell, which makes the loss bigger. How far the trade fell below its previous high:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
rates = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
fx.index, rates.index = fx.index.astype(str), rates.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, rates = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx, rates))
rates["Germany"] = rates["Germany"].where(rates.index < "1999-01", rates["Euro Area"])

major = [
    "Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand", "United States",
]


def places(known, ascending, n=3):
    """1/n in each of the first n currencies; currencies with the same rate share a place."""
    first = known.rank(axis=1, ascending=ascending, method="min")
    size = known.rank(axis=1, ascending=ascending, method="max") - first + 1
    return ((n + 1 - first) / size).clip(0, 1).fillna(0) / n


def carry_trade(currencies, start="1990-01", n=3):
    """Monthly result of buying the highest rates of the month before and borrowing the lowest."""
    known = rates[currencies].shift(1).loc[start:"2025-12"]
    weights = places(known, False, n) - places(known, True, n)
    spot = (fx[currencies].shift(1) / fx[currencies] - 1).loc[start:"2025-12"]
    return pd.DataFrame({
        "Total": (weights * ((1 + spot) * (1 + known / 12) - 1)).sum(axis=1),
        "Exchange rates": (weights * spot).sum(axis=1),
        "Interest": (weights * known / 12).sum(axis=1),
    })


trade = carry_trade(major)

# distance from the highest month-end value before, starting with $1 at the end of 1989
value = pd.concat([pd.Series({"1989-12": 1.0}), (1 + trade["Total"]).cumprod()])
distance = value / value.cummax() - 1
worst_months = trade["Total"].nsmallest(5)
largest_moves = trade["Total"].loc[trade["Total"].abs().nlargest(10).index]

# yen per Australian dollar, per day and at the end of each week
daily = economics.get_exchange_rates(countries=["Japan", "Australia"], period="daily", rounding=8).astype(float)
pair = (daily["Japan"] / daily["Australia"]).dropna()
pair.index = pair.index.to_timestamp()
weekly = pair["2006-01-01":"2009-12-25"].resample("W-FRI").last()
fall_2008 = pair["2009-02-02"] / pair["2008-07-21"] - 1
fall_2024 = pair["2024-08-05"] / pair["2024-07-11"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cct-falls" src="/assets/data/article-charts.json" label="Distance of the carry trade from its previous peak, 1990 to 2025, and the Australian dollar in yen, 2006 to 2009" code=code_falls mcp="What were the month-end exchange rates of Japan and Australia per US dollar from June 2008 to February 2009, and how many yen was an Australian dollar worth in each month?" %}

**From June 2007 to January 2009 the trade lost about a third of its value, which wiped out more than six years of interest.** It took until April 2013 to get back to its old high. October 2008 was the worst month by far, and most of the trade's largest monthly moves were losses.

A single pair of currencies can move even more sharply. Between July 2008 and February 2009 the Australian dollar lost almost half of its value in yen. It happened again on a smaller scale in the summer of 2024, when the Australian dollar lost about a sixth against the yen in less than a month.

Volatility, the usual measure of how much a result swings around its average, makes the trade look calm, at about 8% a year. By that measure a month like October 2008 should almost never happen, which makes volatility a poor guide to the size of the risk.

## It Loses When Shares Lose

The timing of these losses is the second part of the explanation. The VIX measures how much fear is priced into options on the S&P 500, and it jumps when shares fall. The average result per month of the trade and of the S&P 500, grouped by how much the VIX moved in that month:

{% capture code_vix %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
rates = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
fx.index, rates.index = fx.index.astype(str), rates.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, rates = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx, rates))
rates["Germany"] = rates["Germany"].where(rates.index < "1999-01", rates["Euro Area"])

major = [
    "Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand", "United States",
]


def places(known, ascending, n=3):
    """1/n in each of the first n currencies; currencies with the same rate share a place."""
    first = known.rank(axis=1, ascending=ascending, method="min")
    size = known.rank(axis=1, ascending=ascending, method="max") - first + 1
    return ((n + 1 - first) / size).clip(0, 1).fillna(0) / n


def carry_trade(currencies, start="1990-01", n=3):
    """Monthly result of buying the highest rates of the month before and borrowing the lowest."""
    known = rates[currencies].shift(1).loc[start:"2025-12"]
    weights = places(known, False, n) - places(known, True, n)
    spot = (fx[currencies].shift(1) / fx[currencies] - 1).loc[start:"2025-12"]
    return pd.DataFrame({
        "Total": (weights * ((1 + spot) * (1 + known / 12) - 1)).sum(axis=1),
        "Exchange rates": (weights * spot).sum(axis=1),
        "Interest": (weights * known / 12).sum(axis=1),
    })


trade = carry_trade(major)

toolkit = Toolkit(
    ["^VIX", "^GSPC"],
    start_date="1989-12-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
    benchmark_ticker=None,
)
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)
month = prices.ffill().groupby(prices.index.str[:7]).last()

data = pd.DataFrame({"Carry trade": trade["Total"], "S&P 500": month["^GSPC"].pct_change(), "VIX": month["^VIX"].diff()}).dropna()

# five groups of months by the change in the VIX
labels = ["Largest fall", "Fall", "Little change", "Rise", "Largest rise"]
averages = data.groupby(pd.qcut(data["VIX"], 5, labels=labels), observed=False)[["Carry trade", "S&P 500"]].mean()
correlation = {
    "1990-2007": data.loc[:"2007-12", "Carry trade"].corr(data.loc[:"2007-12", "S&P 500"]),
    "2008-2025": data.loc["2008-01":, "Carry trade"].corr(data.loc["2008-01":, "S&P 500"]),
}
bear_markets = {
    f"{start} to {end}": (1 + data.loc[start:end, ["Carry trade", "S&P 500"]]).prod() - 1
    for start, end in [("2000-09", "2002-09"), ("2007-11", "2009-02"), ("2022-01", "2022-09")]
}
```
{% endcapture %}
{% include ft-chart.html id="cct-vix" src="/assets/data/article-charts.json" label="Average monthly result of the carry trade and the S&P 500 by change in the VIX, 1990 to 2025" code=code_vix mcp="What were the closing values of the VIX and the S&P 500 at the end of each month from August 2008 to March 2009?" %}

**In the months in which fear rose the most, the carry trade lost money on average, and in each of the other groups of months it made money on average.** Lukas Menkhoff and his co-authors found the same when they looked at the swings of exchange rates themselves, which [explain more than 90%](https://openaccess.city.ac.uk/id/eprint/3391/1/CTVOL_R3_v4_paper.pdf){:target="_blank"} of the gap in return between high- and low-rate currencies. In their view the return is payment for carrying that risk. That makes the trade look a lot like [selling insurance against volatility](/articles/variance-risk-premium): a small premium in most months and a large claim now and then.

The link with shares hasn't always been there. Until 2007 the trade and the S&P 500 hardly moved together, and after that they did move together, quite closely. When shares fell by almost half between 2000 and 2002, the trade made money. My reading is that a fall in shares with forced selling, like the one in 2008, is the kind that hurts.

## Since 2008 the Trade Has Hardly Paid

The best-known papers on the carry trade use data that ends in 2009 at the latest. How much the interest and the exchange rates added before and after 2008:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
rates = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
fx.index, rates.index = fx.index.astype(str), rates.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, rates = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx, rates))
rates["Germany"] = rates["Germany"].where(rates.index < "1999-01", rates["Euro Area"])

major = [
    "Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand", "United States",
]


def places(known, ascending, n=3):
    """1/n in each of the first n currencies; currencies with the same rate share a place."""
    first = known.rank(axis=1, ascending=ascending, method="min")
    size = known.rank(axis=1, ascending=ascending, method="max") - first + 1
    return ((n + 1 - first) / size).clip(0, 1).fillna(0) / n


def carry_trade(currencies, start="1990-01", n=3):
    """Monthly result of buying the highest rates of the month before and borrowing the lowest."""
    known = rates[currencies].shift(1).loc[start:"2025-12"]
    weights = places(known, False, n) - places(known, True, n)
    spot = (fx[currencies].shift(1) / fx[currencies] - 1).loc[start:"2025-12"]
    return pd.DataFrame({
        "Total": (weights * ((1 + spot) * (1 + known / 12) - 1)).sum(axis=1),
        "Exchange rates": (weights * spot).sum(axis=1),
        "Interest": (weights * known / 12).sum(axis=1),
    })


trade = carry_trade(major)

emerging = [
    "Brazil", "Chile", "Colombia", "Czech Republic", "Hungary", "Iceland", "India", "Israel", "Mexico", "Philippines", "Poland",
    "South Africa", "South Korea", "Turkey",
]
wide = carry_trade(major + emerging, start="2000-01")


def contributions(result):
    """Average per year of the two parts, and the compound return per year."""
    parts = result[["Interest", "Exchange rates"]].mean() * 12
    return parts.to_dict() | {"Per year": (1 + result["Total"]).prod() ** (12 / len(result)) - 1}


spans = [("1990-01", "1998-12"), ("1999-01", "2007-12"), ("2008-01", "2015-12"), ("2016-01", "2025-12")]
by_period = pd.DataFrame({f"{start[:4]}-{end[:4]}": contributions(trade[start:end]) for start, end in spans}).T
by_set = pd.DataFrame({
    "Ten, 2000-2007": contributions(trade["2000-01":"2007-12"]),
    "Ten, 2008-2025": contributions(trade["2008-01":]),
    "All 24, 2000-2007": contributions(wide[:"2007-12"]),
    "All 24, 2008-2025": contributions(wide["2008-01":]),
}).T

# the sensitivity check: other numbers of currencies, and the result without October 2008
other_numbers = {n: contributions(carry_trade(major, n=n))["Per year"] for n in (1, 2, 4, 5)}
other_numbers_since_2008 = {n: contributions(carry_trade(major, n=n)["2008-01":])["Per year"] for n in (1, 2, 4, 5)}
without_october_2008 = contributions(trade.drop("2008-10"))["Per year"]
```
{% endcapture %}
{% include ft-chart.html id="cct-periods" src="/assets/data/article-charts.json" label="Contribution of interest and exchange rates to the carry trade per period, for ten and for 24 currencies" code=code_periods mcp="What were the central bank policy rates of Brazil, Turkey, South Africa and Mexico at the end of each year from 2007 to 2025, and how did their exchange rates against the US dollar change over those years?" %}

**Since 2008 the trade has made so little, about 1% a year, that it could simply be chance.** Both parts got worse. The interest gap halved, because most central banks of rich countries kept rates close to zero for much of the 2010s, and the exchange rates turned against the trade.

Emerging markets don't make up for it. With 14 more currencies, from the Brazilian real to the Turkish lira, the interest gap since 2008 was more than four times as large, but the exchange rates took most of it back. The lira shows why: the Turkish policy rate reached 50% in 2024, and the currency lost almost all of its value in dollars. For these currencies the theory largely held.

## Three Choices Move the Answer

The first is a single month. Without October 2008 the return since 2008 roughly doubles, though it stays small. A test that ended in the summer of 2008 would have found no crash of this size at all.

The second is the number of currencies. I bought three and borrowed three. Since 2008, two on each side still made about 3% a year, and five on each side lost money. So the choice decides whether the trade still paid, and I wouldn't read much into any one version of it.

The third is the interest rate. Central banks set the policy rate, but a trader pays and earns the market rate. With market rates the return hardly changes, and trading costs matter even less, because the ranking changes slowly. Some losses are missing from any test like this, though. For years Argentina and Russia had high rates, but foreign investors couldn't freely move their money at those rates, so I left both countries out. Turkey's rate also only starts after the lira's crisis of 2001.

## What This Means for a Currency Position

The interest gap is the income of the position, and it is known in advance. For the major currencies, the forecast that the exchange rate will take it back was wrong, and for emerging currencies after 2007 it was mostly right. When assuming a future return, I would count part of the gap for a major currency, and next to nothing for a currency with high inflation.

In a risk model the trade belongs with shares and credit, because it loses when they do. Its volatility says a loss like October 2008 is close to impossible, so a stress test, which applies the moves of that month to today's positions, says more. I would also look at positions that aren't called a carry trade, such as foreign bonds held without a hedge because the hedge costs interest.

Two things are worth watching: the interest gap between the highest and the lowest rates, and the VIX. With the interest gap as it was before 2008, a month like October 2008 cost about three years of interest, and with the smaller gap since then it costs more than six. My conclusion would change if the trade got through a crash with forced selling without a large loss, or if the major currencies started to follow the interest gap as the theory says.

### Data and method

**Source:** the Bank for International Settlements, [bilateral exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"}, daily to 31 December 2025. The VIX and the S&P 500 come from Yahoo Finance, and the three-month interbank rates in the sensitivity check from the OECD.

**How the series is built:** the ten currencies are the US, Canadian, Australian and New Zealand dollars, the yen, the Swiss franc, the pound, the Swedish krona, the Norwegian krone, and the German mark until 1998 and the euro since. The exchange rates are in units per US dollar, and I use the last value of each month.

**What I did to it:** the ranking uses the policy rates at the end of the month before, so it only uses what was known. Currencies with the same rate share a place. The result is per dollar of currencies bought, in US dollars, and leaves out interest on collateral. Where a central bank published no rate, as in Japan for parts of 1999 to 2006 and from 2013 to 2016, I kept the last one. The contributions of interest and exchange rates are simple averages, and returns per year are compounded.

**Limits:** policy rates are overnight rates, and in a currency crisis they can be far from what an investor gets. The Swedish rate was 40% at the end of September 1992, for example. Costs are left out except where I mention them. Without October 2008 the trade made 4.1% a year over the whole period and 1.9% since 2008. With two currencies on each side it made 4.6% a year (3.2% since 2008), with five 1.8% (-0.4% since 2008), and with three-month interbank rates 3.5%, with a loss of 10.5% in October 2008. Trading costs of 0.1% per trade take less than 0.2 points a year. One crash dominates the period, so the average return is uncertain: its t-statistic is 2.8 for the whole period and 0.7 since 2008, where about 2 is needed to rule out chance.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Markus Brunnermeier, Stefan Nagel and Lasse Pedersen, [Carry Trades and Currency Crashes](https://www.fmg.ac.uk/sites/default/files/2020-08/M-Brunnermeier.pdf){:target="_blank"} (preliminary version, 2008). Hanno Lustig, Nick Roussanov and Adrien Verdelhan, [Common Risk Factors in Currency Markets](https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/0908.pdf){:target="_blank"} (working paper, 2009). Lukas Menkhoff, Lucio Sarno, Maik Schmeling and Andreas Schrimpf, [Carry Trades and Global Foreign Exchange Volatility](https://openaccess.city.ac.uk/id/eprint/3391/1/CTVOL_R3_v4_paper.pdf){:target="_blank"} (Journal of Finance, 2012).

{% include ft-charts-script.html %}
