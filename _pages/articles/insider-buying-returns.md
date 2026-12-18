---
title: "Does Insider Buying Predict Returns? 22 Years of the S&P 500"
seo_title: "Insider Buying and Stock Returns Tested on the S&P 500 Since 2004"
date: 2028-04-20 15:00:00 +0200
last_modified_at: 2028-04-20
permalink: /articles/insider-buying-returns
excerpt: "From 2004 to 2025, S&P 500 companies whose insiders had just bought shares returned about 11% a year, the same as the companies where nobody bought. Insiders bought most after prices fell, and their buying did not time the market either."
description: "Insider buying tested on S&P 500 companies from 2004 to 2025: firms whose insiders bought earned about 11% a year afterwards, the same as the rest of the index."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "When a chief executive buys shares of their own company with their own money, it is read as a sign that the shares are cheap. The research agrees, mostly for small companies. I looked at what an investor could have done with that signal in the S&P 500 over 22 years."
key_points:
  - "In an average quarter from 2004 to 2025, insiders bought shares on the open market at about a fifth of S&P 500 companies, and at about a third after the collapse of Lehman Brothers, in the summer of 2011 and at the start of the pandemic."
  - "Bought each quarter after the purchases were public, the companies whose insiders bought returned 10.9% a year and the rest 11.0%, with more ups and downs for the buyers."
  - "First purchases, repeated purchases and purchases without sales did no better beyond what could be chance, and the share of companies with insider buying said nothing about the index in the year after."
cover:
  image: /assets/images/articles/insider-buying-returns/cover.jpg
  alt: "Portrait of a young merchant in a black cap and red silk sleeves at a table with a patterned carpet, opening a letter, with notes, scales and a seal pinned to the green wall of his office."
  credit: "The Merchant Georg Gisze, Hans Holbein the Younger, 1532, Gemäldegalerie Berlin, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hans_Holbein_der_J%C3%BCngere_-_Der_Kaufmann_Georg_Gisze_-_Google_Art_Project.jpg"
  position: "50% 25%"
  creator: "Hans Holbein the Younger"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2004 to 2025, the insiders of an average S&P 500 company bought shares on the open market in about one quarter out of five. Those purchases are public within two business days of the trade, and a whole industry of newsletters and screens follows them.

Does insider buying predict returns? In the S&P 500 it did not. Held from the end of each quarter in which their insiders had bought, those companies returned 10.9% a year from 2004 to 2025, and the companies where nobody bought returned 11.0%. That matters for anyone who uses insider buying as a reason to look closer at a large company, because the signal that the research found in the whole market left little behind in its largest names.

The textbook claim is that insiders know more about their company than anyone outside it, and that their purchases have been followed by higher returns. This test does not overturn that. It covers large companies only, where the research already found the effect weakest, and it uses what an outside investor sees: the count of purchases per quarter, from the members of the S&P 500 at the time, including the companies that left the index later.

## Insiders Know More, Mostly About Small Companies

Insiders are the officers, directors and large shareholders of a company. In the US they report their trades in its shares to the Securities and Exchange Commission on Form 4. Whether those trades carry information is an old question. Jeffrey Jaffe tested it in 1974 on the monthly official summary of insider trades, after earlier studies had found that shares rose more than the market in the months after several insiders bought.[^jaffe]

The most cited test is that of Josef Lakonishok and Inmoo Lee, who studied the insider trades in all companies on the New York, American and Nasdaq exchanges from 1975 to 1995.[^lakonishok] Purchases predicted returns and sales did not, which fits the reasons people trade: an insider sells to pay for a house or to spread their wealth, but buys for one reason only. The effect came from smaller companies. They also found that insiders as a group are contrarians, who buy after prices have fallen, and that they called the market's moves better than a simple contrarian rule.

That last point is the first thing the S&P 500 shows. Insider buying came in waves, and the waves came after sharp falls:

{% capture code_share %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every quarter-end, with the companies that left the index later
quarters = pd.period_range("2004Q1", "2025Q4", freq="Q")
members = {quarter: set(discovery.get_index_constituents("S&P 500", date=str(quarter.end_time.date())).index) for quarter in quarters}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31")

# open market purchases and sales by insiders per company and quarter (SEC Form 4)
insiders = toolkit.get_insider_trade_statistics().reset_index()
insiders.columns = ["Ticker", "Quarter"] + list(insiders.columns[2:])
insiders["Quarter"] = pd.PeriodIndex(insiders["Quarter"].astype(str), freq="Q")

# a quarter without a row between a company's first and last row had no reported trades
insiders = insiders.set_index(["Ticker", "Quarter"])[["Total Purchases", "Total Sales"]]
insiders = pd.concat(
    group.droplevel("Ticker").reindex(pd.period_range(group.index[0][1], group.index[-1][1], freq="Q"), fill_value=0).assign(Ticker=ticker)
    for ticker, group in insiders.groupby(level="Ticker")
).rename_axis("Quarter").reset_index()

# only members at the quarter-end
insiders = insiders[[t in members.get(q, ()) for t, q in zip(insiders["Ticker"], insiders["Quarter"])]]
insiders["Buyer"] = insiders["Total Purchases"] > 0

share = insiders.groupby("Quarter")["Buyer"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ins-share" src="/assets/data/article-charts.json" label="Share of S&P 500 companies whose insiders bought shares on the open market, by quarter, 2004 to 2025" code=code_share mcp="For the S&P 500 members at each quarter-end from 2004 to 2025, including companies that left the index later, give per quarter the share of companies whose insiders made at least one open market purchase, from the insider trade statistics." %}

**In an average quarter, insiders bought at about a fifth of S&P 500 companies, and at about a third in three quarters: at the end of 2008, in the summer of 2011 and at the start of 2020.** Those were the quarters after Lehman Brothers collapsed, after Standard & Poor's cut the credit rating of the United States while the euro crisis spread, and in which the pandemic closed much of the economy.

The companies themselves followed the same pattern. Over the year before a purchase, the median buyer's shares had risen about 4%, against about 13% for the companies where nobody bought. Insiders in large companies bought shares that had fallen behind, as Lakonishok and Lee found for the whole market.

## Buyers and Non-Buyers Earned the Same

The simplest way to use the signal is to hold the companies whose insiders bought. At the end of every quarter I split the members into those with at least one insider purchase in that quarter, about 70 companies in a typical quarter, and the rest. Each group is held with equal weights over the next quarter, by which time every purchase was public, and then rebuilt:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every quarter-end, with the companies that left the index later
quarters = pd.period_range("2004Q1", "2025Q3", freq="Q")
members = {quarter: set(discovery.get_index_constituents("S&P 500", date=str(quarter.end_time.date())).index) for quarter in quarters}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31")

# open market purchases by insiders per company and quarter (SEC Form 4)
insiders = toolkit.get_insider_trade_statistics().reset_index()
insiders.columns = ["Ticker", "Quarter"] + list(insiders.columns[2:])
insiders["Quarter"] = pd.PeriodIndex(insiders["Quarter"].astype(str), freq="Q")

# a quarter without a row between a company's first and last row had no reported trades
insiders = insiders.set_index(["Ticker", "Quarter"])[["Total Purchases", "Total Sales"]]
insiders = pd.concat(
    group.droplevel("Ticker").reindex(pd.period_range(group.index[0][1], group.index[-1][1], freq="Q"), fill_value=0).assign(Ticker=ticker)
    for ticker, group in insiders.groupby(level="Ticker")
).rename_axis("Quarter").reset_index()
insiders = insiders[[t in members.get(q, ()) for t, q in zip(insiders["Ticker"], insiders["Quarter"])]]

# the return of each company over the next quarter, dividends included
prices = toolkit.get_historical_data(period="quarterly")["Adj Close"]
prices.index = pd.PeriodIndex(prices.index, freq="Q")
following = prices.pct_change(fill_method=None).shift(-1).stack().rename("Next quarter")
insiders = insiders.join(following, on=["Quarter", "Ticker"])

# equal-weighted groups of buyers and the rest, rebuilt every quarter
insiders["Buyer"] = insiders["Total Purchases"] > 0
returns = insiders.groupby(["Quarter", "Buyer"])["Next quarter"].mean().unstack()
growth = (1 + returns).cumprod()
per_year = growth.iloc[-1] ** (4 / len(returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="ins-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in S&P 500 companies with and without insider purchases, rebuilt every quarter, 2004 to 2025" code=code_growth mcp="For the S&P 500 members at each quarter-end from 2004 to 2025, split the companies into those whose insiders made an open market purchase in the quarter and the rest, hold each group with equal weights over the next quarter with dividends, and give the growth of 1 dollar and the return per year of both groups." %}

**From the spring of 2004 to the end of 2025, the companies whose insiders bought returned 10.9% a year, and the companies without an insider purchase 11.0%.** The buyers led in just under half of the quarters, and a gap this small could simply be chance. Their ups and downs were larger: in 2008 and again in 2020 they fell further and rose faster.

An investor would have felt the difference along the way. The buyers were heavy in shares that had just fallen, so the group swung more with the cycle: in the last quarter of 2008 it lost 28% against 25% for the rest, and in the spring of 2009 it gained 32% against 22%. Over 22 years those swings added up to the same result as holding the rest of the index.

## Neither Repeated Buys Nor First Buys Did Better

A purchase can mean little. A new director buys a few shares to show commitment, or an executive buys every year in the same month. Lauren Cohen, Christopher Malloy and Lukasz Pomorski separated such routine trades from opportunistic ones. The routine trades were followed by essentially no extra return, and all of the information sat in the opportunistic ones.[^cohen] The quarterly counts here can't follow one insider, but they can pick out the companies that bought for the first time in two years, those with several purchases, and those where insiders bought without anyone selling.

Held the same way, none of them pulled clearly ahead of the companies without purchases:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every quarter-end, with the companies that left the index later
quarters = pd.period_range("2004Q1", "2025Q3", freq="Q")
members = {quarter: set(discovery.get_index_constituents("S&P 500", date=str(quarter.end_time.date())).index) for quarter in quarters}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2002-01-01", end_date="2025-12-31")

# open market purchases and sales by insiders per company and quarter (SEC Form 4)
insiders = toolkit.get_insider_trade_statistics().reset_index()
insiders.columns = ["Ticker", "Quarter"] + list(insiders.columns[2:])
insiders["Quarter"] = pd.PeriodIndex(insiders["Quarter"].astype(str), freq="Q")

# a quarter without a row between a company's first and last row had no reported trades
insiders = insiders.set_index(["Ticker", "Quarter"])[["Total Purchases", "Total Sales"]]
insiders = pd.concat(
    group.droplevel("Ticker").reindex(pd.period_range(group.index[0][1], group.index[-1][1], freq="Q"), fill_value=0).assign(Ticker=ticker)
    for ticker, group in insiders.groupby(level="Ticker")
).rename_axis("Quarter").reset_index()
insiders = insiders.sort_values(["Ticker", "Quarter"])
insiders["Before"] = insiders.groupby("Ticker")["Total Purchases"].transform(lambda x: x.shift(1).rolling(8).sum())
insiders = insiders[[t in members.get(q, ()) for t, q in zip(insiders["Ticker"], insiders["Quarter"])]]

# the return of each company over the quarter before and the quarter after, dividends included
prices = toolkit.get_historical_data(period="quarterly")["Adj Close"]
prices.index = pd.PeriodIndex(prices.index, freq="Q")
quarterly = prices.pct_change(fill_method=None)
insiders = insiders.join(quarterly.shift(-1).stack().rename("Next quarter"), on=["Quarter", "Ticker"])
insiders = insiders.join((prices / prices.shift(4) - 1).stack().rename("Past year"), on=["Quarter", "Ticker"])

buyer = insiders["Total Purchases"] > 0
rest = insiders[~buyer].groupby("Quarter")["Next quarter"].mean()
groups = {
    "Any insider purchase": buyer,
    "First purchase in two years": buyer & (insiders["Before"] == 0),
    "Three or more purchases": insiders["Total Purchases"] >= 3,
    "Purchases, no sales": buyer & (insiders["Total Sales"] == 0),
}

# return per year above the companies without an insider purchase
gaps = {name: (insiders[mask].groupby("Quarter")["Next quarter"].mean() - rest).mean() * 4 for name, mask in groups.items()}

# the same comparison within fifths of the return over the year before
insiders["Fifth"] = insiders.groupby("Quarter")["Past year"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
within = insiders.assign(Buyer=buyer).groupby(["Quarter", "Fifth", "Buyer"])["Next quarter"].mean().unstack()
gaps["Same fall in the year before"] = (within[True] - within[False]).mean() * 4
```
{% endcapture %}
{% include ft-chart.html id="ins-checks" src="/assets/data/article-charts.json" label="Return per year of S&P 500 companies with insider purchases above those without, for several kinds of purchase and periods, 2004 to 2025" code=code_checks mcp="For the S&P 500 members at each quarter-end from 2004 to 2025, compare the equal-weighted return over the next quarter of companies whose insiders bought for the first time in two years, made three or more open market purchases, or bought without any insider sales, with the companies without an insider purchase, and give each gap per year." %}

**The largest gap, for companies where insiders bought and nobody sold, was 1.8 points a year, and like every other gap here it could simply be chance.** The first purchases in two years, closest to Cohen and his co-authors' opportunistic trades, did slightly worse than the companies without purchases.

Comparing buyers with companies whose shares had fallen as much in the year before changes nothing either, so the contrarian timing doesn't hide a gain. Insider sales, which the research expects to say little, said little: the fifth of members with the most insider sales earned about the same as those with none.

## Where It Misleads: Insiders Bought Early in 2008

Insider buying is also read as a signal for the market as a whole: when many insiders buy at once, the market should be near a low, and Lakonishok and Lee found that insiders as a group did call the market's moves in 1975 to 1995. The three peaks of buying did come shortly before strong years. But the same signal was flashing a year earlier, when the fall had only begun:

{% capture code_market %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every quarter-end, with the companies that left the index later
quarters = pd.period_range("2004Q1", "2024Q4", freq="Q")
members = {quarter: set(discovery.get_index_constituents("S&P 500", date=str(quarter.end_time.date())).index) for quarter in quarters}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31")

# the share of members with an open market purchase by insiders in the quarter
insiders = toolkit.get_insider_trade_statistics().reset_index()
insiders.columns = ["Ticker", "Quarter"] + list(insiders.columns[2:])
insiders["Quarter"] = pd.PeriodIndex(insiders["Quarter"].astype(str), freq="Q")

# a quarter without a row between a company's first and last row had no reported trades
insiders = insiders.set_index(["Ticker", "Quarter"])[["Total Purchases", "Total Sales"]]
insiders = pd.concat(
    group.droplevel("Ticker").reindex(pd.period_range(group.index[0][1], group.index[-1][1], freq="Q"), fill_value=0).assign(Ticker=ticker)
    for ticker, group in insiders.groupby(level="Ticker")
).rename_axis("Quarter").reset_index()
insiders = insiders[[t in members.get(q, ()) for t, q in zip(insiders["Ticker"], insiders["Quarter"])]]
share = (insiders["Total Purchases"] > 0).groupby(insiders["Quarter"]).mean()

# the return of SPY with dividends over the 12 months after each quarter-end
spy = Toolkit(["SPY"], api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31", benchmark_ticker=None)
prices = spy.get_historical_data(period="quarterly")["Adj Close"]
prices.index = pd.PeriodIndex(prices.index, freq="Q")
next_year = (prices.shift(-4) / prices - 1).reindex(share.index)

correlation = share.corr(next_year)
```
{% endcapture %}
{% include ft-chart.html id="ins-market" src="/assets/data/article-charts.json" label="Share of S&P 500 companies with insider purchases against the return of the S&P 500 in the year after, by quarter, 2004 to 2024" code=code_market mcp="For each quarter from 2004 to 2024, give the share of S&P 500 members whose insiders made an open market purchase and the return of SPY with dividends over the 12 months after the quarter-end, and the correlation between the two." %}

**Across the quarters, the share of companies with insider buying said nothing about the year after: the correlation between the two was zero.** At the end of 2007 insiders bought at more than a quarter of the companies, and the index fell 37% in the year that followed. A year later the share was about a third and the index rose 26%. Insiders were right that prices had become low, but they were early by a year in 2008.

Next to that, the data counts purchases, not their size. A director's purchase of a few thousand dollars counts the same as a chief executive's purchase of millions. A test on the dollar value per company might find more. The quarterly counts also start the clock at the quarter-end, up to three months after a trade. Lakonishok and Lee found that prices moved little around the trades and the reports themselves, so the delay should cost little, but an investor who follows each filing would buy sooner.

The sensitivity check splits the 22 years in two halves. From 2004 to 2014 the buyers led by half a point a year, and from 2015 to 2025 by 0.15 points. Both halves point the same way, with a gap close to zero.

## What This Means for an Insider Signal

In large US companies, the insider purchases an outside investor can see did not lead to higher returns from 2004 to 2025. The companies whose insiders bought earned what the rest of the S&P 500 earned, with larger swings, because insiders bought what had fallen. That holds for first purchases, repeated purchases and purchases without sales, in both halves of the period.

For a professional, insider buying in a large company says something about the people running it. It shows that the board is willing to put its own money in after a fall, which can matter for a credit view or an engagement. In the S&P 500 it was not something the price had missed, so on its own it did not add return. Where the research found the effect, in smaller and less followed companies, the signal is worth testing on its own terms, with the size of each purchase and the date of each filing.

The number to watch is the share of companies with insider buying. A rise towards a third has marked the deepest falls of the period, but it came both before and after the low, so it tells you that prices have fallen a lot, and very little about whether they have stopped falling.

[^jaffe]: [Jaffe (1974), Special Information and Insider Trading, Journal of Business 47(3)](https://doi.org/10.1086/295655){:target="_blank"}
[^lakonishok]: [Lakonishok and Lee (2001), Are Insider Trades Informative?, Review of Financial Studies 14(1)](https://doi.org/10.1093/rfs/14.1.79){:target="_blank"}
[^cohen]: [Cohen, Malloy and Pomorski (2012), Decoding Inside Information, Journal of Finance 67(3)](https://doi.org/10.1111/j.1540-6261.2012.01740.x){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from 2004 to 2025 come from the dated index changes published by FinancialModelingPrep. For each member, the quarterly statistics of its insiders' trades, summed from their SEC Form 4 filings, and its daily prices adjusted for splits and dividends come from the same publisher, as do the prices of SPY. Data to 31 December 2025.

**How the series is built.** A company counts in a quarter when it was a member at the quarter-end and the data holds insider statistics for it: from 270 companies a quarter in 2004 to close to 500 in the last years. A purchase is an open market purchase by an officer, director or large shareholder, as counted by the publisher from the Form 4 filings. The test starts in 2004: the data holds few insider statistics before it, and from mid-2003 every Form 4 had to be filed electronically.

**What I did to it.** A quarter without a row between a company's first and last row in the data counts as a quarter without trades. Each group is equal-weighted and held for the quarter after the purchases, and a company that leaves the data while held keeps its last price. I removed daily price errors the same way as in [the post-earnings drift test](/articles/post-earnings-announcement-drift): stale prices that jump, jumps undone within a week and impossible moves. "First purchase in two years" means no insider purchase at the company in the eight quarters before. "Same fall in the year before" compares buyers and non-buyers within fifths of the members sorted on their return over the year before. The gaps are averages of quarterly differences times four. Whether a gap could be chance is judged with its t-value over the 87 quarters, given in the chart notes.

**Limits.** About a quarter of the 940 companies that were members in these years have no insider statistics in the data, almost all of them companies that left the index later, and those earned less on average. The comparison is between buyers and non-buyers among the companies with data, but the sample leans towards companies that survived, most in the early years. The data counts trades per quarter and company, not their dollar value or who made them. The test covers large US companies only, before costs.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the insider trade statistics and the prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Lakonishok, J., and Lee, I. (2001). [Are Insider Trades Informative?](https://doi.org/10.1093/rfs/14.1.79){:target="_blank"} Review of Financial Studies, 14(1), 79-111.
- Cohen, L., Malloy, C., and Pomorski, L. (2012). [Decoding Inside Information](https://doi.org/10.1111/j.1540-6261.2012.01740.x){:target="_blank"}. Journal of Finance, 67(3), 1009-1043.

{% include ft-charts-script.html %}
