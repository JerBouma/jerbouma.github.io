---
title: "The Carry Trade: 3.6% a Year, All of It From Interest"
seo_title: "Currency Carry Trade Returns Since 1990: Interest and Crashes"
date: 2027-08-12 15:00:00 +0200
last_modified_at: 2027-08-12
permalink: /articles/currency-carry-trade-returns
excerpt: "Buying the three major currencies with the highest interest rates and borrowing the three with the lowest made 3.6% a year from 1990 to 2025. The exchange rates added nothing, and October 2008 alone took away 15.6%."
description: "Currency carry trade returns tested on ten major currencies: 3.6% a year from 1990 to 2025, all from interest, a 15.6% loss in October 2008 and 1.0% a year since 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Theory says a currency with a high interest rate should fall by enough to cancel the interest. The major currencies with the widest interest gaps didn't, until October 2008, when the ones with high rates fell together."
key_points:
  - "From 1990 to 2025 the carry trade in ten major currencies made 3.6% a year. Interest brought in 3.7% a year, and the exchange rates alone would have turned $1 into $0.93."
  - "The trade lost 15.6% in October 2008 and 35.6% from June 2007 to January 2009, which took it back to its value of late 2002."
  - "The return was 6.3% a year until 2007 and 1.0% from 2008 to 2025, so little that it could simply be chance. The interest gap halved, and the exchange rates turned against the trade."
cover:
  image: /assets/images/articles/currency-carry-trade-returns/cover.jpg
  alt: "Painting of an old man with glasses who studies a coin by candlelight, surrounded by piles of papers and account books."
  credit: "The Parable of the Rich Fool, also known as The Money Changer, Rembrandt, 1627, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Rembrandt_-_The_Parable_of_the_Rich_Fool.jpg"
  position: "50% 40%"
  creator: "Rembrandt van Rijn"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In October 2008, buying the three major currencies with the highest interest rates with money borrowed in the three lowest lost 15.6%. The same trade had made 6.3% a year from 1990 to 2007.

Does the carry trade pay? Over the 36 years to the end of 2025 it did, with 3.6% a year, and all of that was interest. In theory the exchange rates should have taken the interest away again, and they took back very little. The return came with crashes, though, and most of it was earned before 2008. This matters beyond hedge funds, because anyone who holds foreign bonds without a currency hedge, or pays for one, has the same position in some form. I use the policy rates and exchange rates of the Bank for International Settlements (BIS) for ten major currencies from 1990 to 2025, and for 14 emerging and smaller ones from 2000.

## The Interest Was the Whole Return

The trade is simple. At the end of each month I rank the ten currencies by the policy rate of their central bank, buy the top three and borrow the bottom three, in equal parts. The result after a month is the interest gap plus or minus the change in the exchange rates. The value of $1 with both parts, and with the exchange rates alone:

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

**One dollar became $3.58 with the interest and $0.93 without it.** The interest gap averaged 3.7% a year, and the exchange rates took back very little of it. The trade made money in 27 of the 36 years, with a volatility of 8.2%.

Economists have a rule for what should happen, called uncovered interest parity. If a bank in New Zealand pays 5% and one in Japan pays nothing, investors should expect the New Zealand dollar to lose 5% against the yen, or everybody would move their money. By that rule the trade makes nothing on average. The 3.6% is too much to be simply chance, so it needs an explanation.

## High-Rate Currencies Didn't Fall by Enough

The rule can be checked per currency. Each one's average interest gap with the United States, next to the yearly change of its value in dollars:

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

The yen had a policy rate 2.2 percentage points below that of the United States. It should have risen by about that much a year, and it lost 0.2%. The New Zealand dollar was the opposite, with a rate 2.1 points above the US one and a loss of 0.1% a year. **Two currencies at either end of the interest table went through 36 years with nearly the same change against the dollar.**

The Swiss franc did what the theory says, and a bit more. Its rate was 1.5 points below the US rate and it gained 1.9% a year, so a loan in francs ended up more expensive than one in dollars. The Swedish krona and the Norwegian krone fell by more than their extra interest. The rule holds in some places, and the trade lives off the places where it doesn't: the yen was on the borrowing side in 99% of the months, and the New Zealand dollar on the buying side in 82%.

## The Losses Came in a Few Months

Why would such a gain be left on the table for decades? The best known answer is from Markus Brunnermeier, Stefan Nagel and Lasse Pedersen, who wrote in 2008 that [carry traders are subject to crash risk](https://www.fmg.ac.uk/sites/default/files/2020-08/M-Brunnermeier.pdf){:target="_blank"}. They quote a saying among traders that exchange rates go up by the stairs and down by the elevator. Their reading is that these positions are paid for with borrowed money, so a loss forces traders to sell, which makes the loss bigger. How far the trade was below its previous peak, and one of its popular pairs in the second tab:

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

**From June 2007 to January 2009 the trade lost 35.6%, and it took until April 2013 to earn that back.** The losses returned it to its value of November 2002, so more than six years of interest were gone. October 2008 had the worst month by far. The next one, March 1995, was a loss of 7.3%. The other long fall in the chart, 27.2% from August 1992 to July 1993, fell in the year in which the pound left the European exchange rate mechanism.

A single pair moves faster. An Australian dollar bought 104.3 yen on 21 July 2008 and 56.1 yen on 2 February 2009, a fall of 46%. In October 1998 the dollar went from 132.7 to 116.9 yen in two days. In the summer of 2024 the Australian dollar lost 16% against the yen in 25 days, and the BIS put the size of these positions at [about $250 billion](https://www.bis.org/publ/bisbull90.pdf){:target="_blank"} beforehand, with the warning that it is hard to measure.

Compared with a share index the trade looks calm most of the time, which makes volatility a poor guide to its size. Of the ten largest monthly moves, seven were losses.

## It Loses When Shares Lose

The timing of these losses is the second part of the explanation. The average result per month of the trade and of the S&P 500, grouped by what the VIX did in the same month:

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

**In the fifth of months in which the VIX rose the most, the carry trade lost 0.9% on average, and in the other months it made 0.6%.** Lukas Menkhoff and his co-authors found the same with the volatility of exchange rates themselves, which [explains more than 90%](https://openaccess.city.ac.uk/id/eprint/3391/1/CTVOL_R3_v4_paper.pdf){:target="_blank"} of the differences in return between portfolios of high and low-rate currencies. In their view the return is payment for a risk. That makes the trade look a lot like [selling insurance against volatility](/articles/variance-risk-premium), with a small premium in most months and a large claim now and then.

The link with shares hasn't always been there. The correlation between the trade and the S&P 500 was 0.13 until 2007, which is hardly a link, and 0.57 after. When shares fell by 46% between September 2000 and September 2002, the trade gained 23%. It also held up in the first nine months of 2022, with a gain of 2% against a loss of 25% for shares. My reading is that a fall in shares with forced selling, like 2008, is the one that hurts.

## After 2007 the Interest Halved

The best known papers on the carry trade use data that ends in 2009 at the latest. What each part of the trade contributed before and after, with a wider set of currencies in the second tab:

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

**The trade made 6.3% a year from 1990 to 2007 and 1.0% from 2008 to 2025.** A return that small could simply be chance. Both parts got worse. The interest gap fell from 5.0% to 2.5% a year, because most central banks of rich countries kept rates close to zero for much of the 2010s. The exchange rates went from a gain of 1.4% a year to a loss of 1.1%.

Can emerging markets make up for that? They did until 2007. With 14 more currencies, from the Brazilian real to the Turkish lira, the interest gap since 2008 was 11.1% a year, more than four times that of the major currencies. The exchange rates took back 7.9%, and after compounding the trade made 2.5% a year. The lira shows why: the Turkish policy rate was above 5% for most of these years and reached 50% in 2024, and the currency lost 97% of its value in dollars. There the theory did most of its work.

A wider gap among the major currencies is no guarantee either. In 2025 it averaged 3.4%, and the trade in those ten still lost 1.0%. The US dollar was one of the three currencies it had bought, and it fell against the Swiss franc and the Swedish krona, which the trade had borrowed.

## Three Choices Move the Answer

The first one is a single month. Without October 2008 the trade made 4.1% a year over the whole period and 1.9% since 2008. A test that ended in the summer of 2008 would have had no crash of this size in it, and it would have put the return at more than 6% a year.

The second one is the number of currencies. I bought three and borrowed three. With two on each side the return was 4.6% a year, and with five, which uses all ten currencies, 1.8%. Since 2008 these numbers were 3.2% and -0.4%, so the choice decides whether the trade still paid. I wouldn't read much into one version of it.

The third one is the interest rate. Policy rates are what central banks set, and a trader gets the market rate. With three-month interbank rates the return hardly changes, with 3.5% a year. The loss in October 2008 becomes 10.5%, because the ranking puts other currencies on both sides. Trading costs matter less, because the ranking changes slowly: at 0.1% per trade they take less than 0.2 points a year.

There is also the question of what I left out. Argentina and Russia had high policy rates for years, at which foreign investors couldn't freely get their money in and out. Turkey's policy rate starts in February 2002, a year after the lira was let go in a crisis. A test on published rates misses such losses.

## What This Means for a Currency Position

The gap in interest rates is the income of the position, and it is known in advance. A forecast that the exchange rate will move against it by the same amount was wrong for the major currencies and mostly right for the emerging ones after 2007. For a return assumption I would count part of the gap for major currencies, and for a currency with high inflation next to nothing.

In a risk model the trade belongs with shares and credit. A volatility of 8.2% suggests that a loss of 15.6% in a month is close to impossible, so a stress test with the moves of October 2008 says more. I would also look at positions that aren't called a carry trade, such as foreign bonds held without a hedge because the hedge costs interest.

Two things are worth watching: the gap between the three highest and the three lowest rates, and the VIX. With a gap of 5%, the average until 2007, a month like October 2008 costs about three years of interest. With the 2.5% since then it costs more than six. My conclusion would change if the trade got through a recession with forced selling without a large loss, or if the exchange rates of the major currencies started to follow the interest gap as the theory says.

### Data and method

**Source:** the Bank for International Settlements, [bilateral exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"}, daily to 31 December 2025. The VIX and the S&P 500 come from Yahoo Finance, and the three-month interbank rates in the sensitivity check from the OECD.

**How the series is built:** the ten currencies are the US, Canadian, Australian and New Zealand dollars, the yen, the Swiss franc, the pound, the Swedish krona, the Norwegian krone, and the German mark until 1998 and the euro since. The exchange rates are in units per US dollar, and I use the last value of each month.

**What I did to it:** the ranking uses the policy rates at the end of the month before, so it only uses what was known. Currencies with the same rate share a place. The result is per dollar of currencies bought, in US dollars, and leaves out interest on collateral. Where a central bank published no rate, as in Japan for parts of 1999 to 2006 and from 2013 to 2016, I kept the last one. The contributions of interest and exchange rates are simple averages, and returns per year are compounded.

**Limits:** policy rates are overnight rates, and in a currency crisis they can be far from what an investor gets. The Swedish rate was 40% at the end of September 1992, for example. Costs are left out except where I mention them. One crash dominates the period, so the average return is uncertain: its t-statistic is 2.8 for the whole period and 0.7 since 2008, where about 2 is needed to rule out chance.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Markus Brunnermeier, Stefan Nagel and Lasse Pedersen, [Carry Trades and Currency Crashes](https://www.fmg.ac.uk/sites/default/files/2020-08/M-Brunnermeier.pdf){:target="_blank"} (preliminary version, 2008). Hanno Lustig, Nick Roussanov and Adrien Verdelhan, [Common Risk Factors in Currency Markets](https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/0908.pdf){:target="_blank"} (working paper, 2009). Lukas Menkhoff, Lucio Sarno, Maik Schmeling and Andreas Schrimpf, [Carry Trades and Global Foreign Exchange Volatility](https://openaccess.city.ac.uk/id/eprint/3391/1/CTVOL_R3_v4_paper.pdf){:target="_blank"} (Journal of Finance, 2012).

{% include ft-charts-script.html %}
